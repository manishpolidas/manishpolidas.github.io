"""The translation engine: one Table per language, applied to a page's HTML at build time (tr_html) and written into the
language's script (table_json) so the browser applies the same table to what the calculators write.

A Table has three parts:
  E  exact text -> translation (a label, a sentence, a run of inline HTML);
  W  fragments: a piece captured by a P regex ("new", a month, a state) -> translation;
  P  ordered (regex, template) pairs for text with numbers in it. $1.. in the template are the captured pieces, each
     translated again (W, then the whole table, up to 8 levels deep), so a captured "new" or date comes out translated.
     The first regex that matches wins, so order matters: a page's own patterns go before the catch-alls.

Lookup order for a piece of text: E, then P in order. Text with no entry stays in English. Numbers keep Latin digits
and Indian grouping (₹12,00,000) in every language.

Speed: each regex's literal prefix (the text before its first special character) is indexed by its first character,
so a string is tried only against the regexes that could match it, in their original order; results are cached. The
cache is cleared by add(); change a table only through add() once it is built."""
import functools
import html
import json
import re

# One run of text with at most one level of inline tags, between block tags.
RUN = re.compile(r"(?<=>)((?:[^<>]|<(?:a|b|em|strong|span|i)\b[^>]*>[^<>]*</(?:a|b|em|strong|span|i)>)+)(?=<)")
ATTR = re.compile(r'\b(placeholder|aria-label|data-label|title)="([^"]*)"')
BLOCK_ATTR = re.compile(r'\b(data-wa)="([^"]*)"')  # text a script sends as it is (WhatsApp): translated as a block
TEXTAREA = re.compile(r"(<textarea\b[^>]*>)(.*?)(</textarea>)", re.S)  # hidden copy sources ("Copy the prompt")
_URL_TAIL = re.compile(r"^(.*?)(\s+https?://\S+)$", re.S)
SEG = re.compile(r"(<[^>]*>)")
_SPECIAL = set(".^$*+?{}[]|()")


def inr(n):
    """₹1,50,000: Indian grouping, as on the English pages (Latin digits in every language)."""
    s = str(int(n))
    if len(s) > 3:
        s = re.sub(r"(\d)(?=(\d\d)+$)", r"\1,", s[:-3]) + "," + s[-3:]
    return "₹" + s


def _top_alternation(rx):
    """True when rx has a | outside any group or character class (then it has no single literal prefix)."""
    depth, i, cls = 0, 0, False
    while i < len(rx):
        c = rx[i]
        if c == "\\":
            i += 2
            continue
        if cls:
            cls = c != "]"
        elif c == "[":
            cls = True
            if rx[i + 1:i + 2] == "]":
                i += 1
        elif c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
        elif c == "|" and depth == 0:
            return True
        i += 1
    return False


def literal_prefix(rx):
    """The text every match of rx (matched at the start of a string) must begin with; "" when there is none."""
    if _top_alternation(rx):
        return ""
    s = rx[1:] if rx.startswith("^") else rx
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            nx = s[i + 1:i + 2]
            if not nx or nx.isalnum() or nx == "_":
                break  # \d, \b, \1 and the like
            lit, step = nx, 2
        elif c in _SPECIAL:
            break
        else:
            lit, step = c, 1
        q = s[i + step:i + step + 1]
        if q and q in "*?{":
            break  # this character is optional
        out.append(lit)
        if q == "+":
            break
        i += step
    return "".join(out)


class Table:
    """A language's merged table. e_parts and w_parts are dicts merged in order (a later key overwrites the value but
    keeps the first position, as dict.update does); p_parts are lists concatenated in order."""

    def __init__(self, e_parts=(), w_parts=(), p_parts=()):
        self.E, self.W, self.P = {}, {}, []
        for d in e_parts:
            self.E.update(d)
        for d in w_parts:
            self.W.update(d)
        for p in p_parts:
            self.P += p
        self._index = None
        self._cached_tr = functools.lru_cache(maxsize=None)(self._tr)
        self._cached_tr_s = functools.lru_cache(maxsize=None)(self._tr_s)

    def add(self, key, value):
        """A late entry (e.g. build.py's season strip); clears the caches."""
        self.E[key] = value
        self.clear()

    def clear(self):
        self._index = None
        self._cached_tr.cache_clear()
        self._cached_tr_s.cache_clear()

    # ---- the regex index
    def _build_index(self):
        rows = [(i, literal_prefix(rx), re.compile(rx), t) for i, (rx, t) in enumerate(self.P)]
        free = [r for r in rows if not r[1]]
        by = {}
        for r in rows:
            if r[1]:
                by.setdefault(r[1][0], []).append(r)
        # Each bucket keeps the table's order: a first character's own regexes merged with those that have no prefix.
        self._index = ({c: sorted(v + free) for c, v in by.items()}, free)

    def _candidates(self, t):
        if self._index is None:
            self._build_index()
        by, free = self._index
        return by.get(t[:1], free)

    # ---- lookup
    def _grp(self, g, depth):
        W = self.W
        if g in W:
            return W[g]
        if g.strip() in W:
            return W[g.strip()]
        if depth < 8:
            r = self._cached_tr(g.strip(), depth + 1)
            if r is not None:
                return r
        return g

    def _tr(self, t, depth=0):
        if t in self.E:
            return self.E[t]
        for _, pre, rx, tpl in self._candidates(t):
            if not t.startswith(pre):
                continue
            m = rx.match(t)
            if m:
                return re.sub(r"\$(\d)", lambda k: self._grp(m.group(int(k.group(1))) or "", depth), tpl)
        return None

    def _tr_s(self, s):
        t = s.strip()
        if not t or not re.search(r"[A-Za-z]{2}", t):
            return s
        r = self._cached_tr(html.unescape(t) if "&" in t and t not in self.E else t, 0)
        return s if r is None else s[:len(s) - len(s.lstrip())] + r + s[len(s.rstrip()):]

    def tr(self, s):
        """The translation of the text or inline HTML s, or s unchanged when the table has nothing for it."""
        return self._cached_tr_s(s)

    def _run(self, m):
        s = m.group(1)
        r = self.tr(s)
        if r != s or "<" not in s:
            return r
        return "".join(x if x.startswith("<") else self.tr(x) for x in SEG.split(s))

    def tr_line(self, line):
        """One line of copied or shared text: the whole line; else the label before its first ": " and the rest (a
        link at the end kept as it is), each through the table."""
        r = self.tr(line)
        if r != line or ": " not in line:
            return r
        head, tail = line.split(": ", 1)
        m = _URL_TAIL.match(tail)
        body, url = (m.group(1), m.group(2)) if m else (tail, "")
        return self.tr(head) + ": " + self.tr(body) + url

    def tr_block(self, s):
        """A block of plain text (a prompt to copy, a WhatsApp message): the whole block, else line by line (tr_line)."""
        r = self.tr(s)
        return r if r != s else "\n".join(self.tr_line(x) for x in s.split("\n"))

    def tr_html(self, h):
        """A page's HTML with each text run, and each placeholder, aria-label and similar, translated where the table
        has it; the text a script copies or shares as it is (data-wa, a <textarea>'s text) as blocks (tr_block)."""
        h = RUN.sub(self._run, h)
        h = ATTR.sub(lambda m: f'{m.group(1)}="{self.tr(m.group(2))}"', h)
        esc = lambda t: html.escape(t, quote=False)
        h = BLOCK_ATTR.sub(lambda m: f'{m.group(1)}="{html.escape(self.tr_block(html.unescape(m.group(2))))}"', h)
        return TEXTAREA.sub(lambda m: m.group(1) + esc(self.tr_block(html.unescape(m.group(2)))) + m.group(3), h)

    def table_json(self):
        """The table for the browser script (assets/i18n/<code>.js, read by static/i18n.js: {"e", "w", "p"})."""
        return json.dumps({"e": self.E, "w": self.W, "p": self.P}, ensure_ascii=False, separators=(",", ":"))

    def coverage(self, texts):
        """Share of the texts (each with at least two Latin letters) that the table translates: 0.0 to 1.0."""
        xs = [x for x in texts if re.search(r"[A-Za-z]{2}", x.strip())]
        return 1.0 if not xs else sum(self.tr(x) != x for x in xs) / len(xs)


# ---- coverage and the English fallback, on a built page
# A page's visible text is cut into tokens (the text between two tags; <script>, <style>, <textarea> and comments are
# skipped). A token counts as translated when it has a letter of a script other than Latin (any letter past U+02FF),
# and as untranslated when it has Latin words and no such letter. Not counted at all: tokens with no letters, tokens
# inside an element marked lang="en..." (text the page keeps in English on purpose, such as source names), and tokens
# whose Latin words are all legal terms or names that stay in English in every language (KEEP_WORDS, all-capital
# words such as HRA, ITR, CCD, file names such as llms.txt) or that the language lists in its KEEP.
KEEP_WORDS = {"TaxBachat"}
MISS = '<span lang="en-IN" data-i18n-miss>'
_TOKEN = re.compile(r"<(script|style|textarea)\b[^>]*>.*?</\1\s*>|<!--.*?-->|<[^>]*>", re.S | re.I)
_NAME = re.compile(r"</?([A-Za-z][\w-]*)")
_LANG = re.compile(r'\blang="([^"]*)"')
_VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
_NOWRAP = {"option", "optgroup", "select", "datalist", "title", "svg", "math"}  # a <span> may not go inside these
_FILE = re.compile(r"[\w./-]+\.(?:txt|json|md|xml|csv|ics|js|css|pdf)|https?://\S+|[\w.+-]+@[\w-]+\.[\w.]+")


def native(s):
    """True when s has a letter of a script other than Latin (Devanagari, Arabic, Greek ...)."""
    return any(c.isalpha() and ord(c) > 0x2FF for c in s)


def neutral(s, keep=()):
    """True for a token that stays in English in every language and so is not counted: names, codes, file names."""
    if s in keep:
        return True
    words = re.findall(r"[A-Za-z]+", _FILE.sub(" ", s))
    return all(len(w) < 2 or w.isupper() or w in KEEP_WORDS for w in words)


def audit(h, keep=(), mark=True):
    """Coverage of the HTML h (a page's <body>, or a part of it): (html, translated, counted, misses). With mark,
    each untranslated token (outside the elements a <span> may not go in) is wrapped in
    <span lang="en-IN" data-i18n-miss>, so it is read as English and can be found; nothing else in h changes."""
    out, pos, stack, ok, n, misses = [], 0, [], 0, 0, []

    def text(t):
        nonlocal ok, n
        s = html.unescape(t).strip()
        if not any(c.isalpha() for c in s) or next((lg for _, lg in reversed(stack) if lg), "").lower().startswith("en"):
            return t
        if native(s):
            ok, n = ok + 1, n + 1
            return t
        if neutral(s, keep):
            return t
        n += 1
        misses.append(s)
        if not mark or any(nm in _NOWRAP for nm, _ in stack):
            return t
        a, b = len(t) - len(t.lstrip()), len(t.rstrip())
        return t[:a] + MISS + t[a:b] + "</span>" + t[b:]

    for m in _TOKEN.finditer(h):
        if m.start() > pos:
            out.append(text(h[pos:m.start()]))
        tag, pos = m.group(0), m.end()
        out.append(tag)
        if m.group(1) or tag.startswith("<!"):
            continue
        nm = _NAME.match(tag)
        if not nm:
            continue
        name = nm.group(1).lower()
        if tag.startswith("</"):
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][0] == name:
                    del stack[i:]
                    break
        elif name not in _VOID and not tag.endswith("/>"):
            lg = _LANG.search(tag)
            stack.append((name, lg.group(1) if lg else None))
    if pos < len(h):
        out.append(text(h[pos:]))
    return "".join(out), ok, n, misses


def coverage(h, keep=()):
    """Share of the visible text of the HTML h that is translated (see audit): 0.0 to 1.0."""
    _, ok, n, _ = audit(h, keep, mark=False)
    return 1.0 if not n else ok / n
