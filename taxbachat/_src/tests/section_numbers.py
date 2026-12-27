"""An old (1961 Act) section number on a built English page comes with its 2025 Act number.

    python3 taxbachat/_src/tests/section_numbers.py          (run by tests/all.py; reads the built pages)
    python3 taxbachat/_src/tests/section_numbers.py --list   every old number found, page by page, and where its
                                                              new number was found (card, section, page, nowhere)
    python3 taxbachat/_src/tests/section_numbers.py --draft  allowlist entries for the current failures

The Income-tax Act, 2025 replaced the 1961 Act from 1 April 2026 and renumbered almost every section. Readers still
know the old numbers (80C, 80D, 24(b), 87A, 234B), so the site writes both: "section 123 (old 80C)", "Sec 80D, now
126". This test reads the visible text of every built English page (scripts and styles left out; the translated
pages under the language folders are not read) and finds each old number it knows (SHAPE below). Link text is not
read for old numbers: it names the page it leads to ("Health insurance 80D calculator"), and that page gives both.
Each old number must have one of its 2025 Act numbers on the same page: in the same card (the innermost block that
holds it, a paragraph, list item, table cell, heading, or one of the two blocks around that), in the section around
the card, or elsewhere on the page, where it is written as a section number and not inside an amount ("section 123",
"now 126", "(old 80C)"), or as a range of sections that holds it ("80C, 80D and the rest (now sections 123 to 154)").
--list shows where each was found; most are in the same card, and new text should keep them there.

The map from old to new comes from the site's own data first: every break (data/*.py, the fields "old" and "new",
the same rows the section finder at /sections/ shows) whose "old" is one section and whose "new" is filled in. Old
numbers that no single break pins down are in EXTRA below, each confirmed in the Gazette text of the Act (page and
heading noted). EXTRA must not contradict a break. Numbers in the site's text that look like old sections but are
in neither (a new spelling, a typo) are printed as "unmapped" and fail the run, so they get a mapping.

Text that should stay old-only goes in tests/section_numbers_ok.json: {"page" (path of the page, "" for every page),
"old", "context" (a piece of the text around it that picks it out; "" for every mention on that page), "reason"}.
For example: a page for tax year 2025-26 and earlier, which is still under the 1961 Act; a quote from a 1961-era
document; a form's or a topic's name. An entry nothing matches fails, so the list stays current.
"""
import collections
import html.parser
import importlib
import json
import os
import re
import sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.dirname(SRC)
sys.path[:0] = [SRC]
from tools import i18n  # noqa: E402

OK_FILE = os.path.join(SRC, "tests", "section_numbers_ok.json")
LANG_DIRS = {x["code"] for x in i18n.LANGS if x["code"] != "en"}

# Old numbers no single break pins down, with their 2025 Act numbers. Each is confirmed in the Gazette text of the
# Income-tax Act, 2025 (Gazette of India Extraordinary, Part II Section 1, No. 35 of 2025, 21 August 2025): the
# section's heading (shortened) and the Gazette page it starts on.
EXTRA = {
    # ---- BEGIN round-79 nri-sportsperson-entertainer-tax
    "115BBA": ["211"],      # 211, "Tax on non-resident sportsmen or sports associations", p. 247
    # ---- END round-79 nri-sportsperson-entertainer-tax
    # Chapter VIII deductions
    "80CCD": ["124"],       # 124, "Deduction in respect of employer and assessee contribution to pension scheme", p. 160
    "80CCD(1)": ["124"],
    "80G(5)": ["133"],      # 133, donations, p. 167
    "80GG": ["134"],        # 134, "Deductions in respect of rents paid", p. 170
    "80-IA": ["138"],       # 138, "Deductions in respect of profits and gains from industrial undertakings or
                            #      enterprises engaged in infrastructure development", p. 171 (it names "section 80-IA")
    # Exemptions under the old section 10: section 11 and its Schedules (II p. 498, III p. 504, IV p. 516)
    "10(5)": ["Sch. III"],          # leave travel concession (Rule 278)
    "10(10C)": ["19"],              # 19, "Deductions from salaries", p. 41 (voluntary retirement compensation)
    "10(10CC)": ["Sch. III"],       # tax on perquisites paid by the employer
    "10(10D)": ["Sch. II"],         # life insurance proceeds, Schedule II
    "10(11)": ["Sch. II", "123"],   # provident fund / PPF: Schedule II; deposits under 123, p. 159
    "10(11A)": ["Sch. II", "123"],  # Sukanya Samriddhi
    "10(12)": ["Sch. II", "123"],   # recognised provident fund, Schedule II (Table: Sl. No. 4)
    "10(12BA)": ["Sch. III"],       # NPS Vatsalya withdrawals
    "10(12C)": ["Sch. II"],         # Agniveer Corpus Fund, Schedule II, p. 501
    "10(13A)": ["Sch. III"],        # house rent allowance (Rule 279)
    "10(14)": ["Sch. III"],         # special allowances (Rule 280)
    "10(15)": ["Sch. II", "Sch. IV"],  # exempt interest; 10(15)(iv)(fa) (FCNR(B)) is Schedule IV, Sl. No. 14, p. 519
    "10(18)": ["Sch. III"],         # gallantry awards and pensions
    "10(19)": ["Sch. III"],         # family pension of armed forces killed on duty (Rule 281)
    "10(6)": ["Sch. IV"],           # short-stay foreign employees, Schedule IV (Table: Sl. No. 3)
    "10(30)": ["Sch. III"],
    "10(31)": ["Sch. III"],
    "10(4)": ["Sch. IV"],           # NRE account interest, Schedule IV (Table: Sl. No. 1), p. 516
    "10(43)": ["Sch. III"],         # reverse mortgage
    # House property, capital gains, special rates
    "24(b)": ["22"],        # 22, "Deductions from income from house property", p. 47
    "54G": ["87"],          # 87, shifting of an industrial undertaking from an urban area, p. 131
    "54GA": ["88"],         # 88, shifting to a Special Economic Zone, p. 133
    "50C": ["78"],          # 78, "Special provision for full value of consideration", p. 125
    "111A": ["196"],        # 196, "Tax on short-term capital gains in certain cases", p. 220
    "112": ["197"],         # 197, "Tax on long-term capital gains", p. 221
    "115BAA": ["200"],      # 200, "Tax on income of certain domestic companies", p. 224
    "115BBE": ["195"],      # 195, "Tax on income referred to in sections 102 to 106" (60%), p. 220
    "115BBH": ["194"],      # 194, "Tax on certain incomes" (its Table holds virtual digital assets), p. 216
    # Returns, assessment, interest and fees
    "139(1)": ["263"],      # 263, "Return of income", p. 290
    "139(4)": ["263"],
    "139(5)": ["263"],
    "139(9)": ["263"],
    "143(1)": ["270"],      # 270, "Assessment", p. 304
    "234A": ["423"],        # 423, interest for default in furnishing return of income, p. 443
    "234B": ["424"],        # 424, interest for default in payment of advance tax, p. 445
    "234C": ["425"],        # 425, interest for deferment of advance tax, p. 447
    "234E": ["427"],        # 427, "Fee for default in furnishing statements", p. 449
    "234F": ["428"],        # 428, "Fee for default in furnishing return of income", p. 449
    "269SS": ["185"],       # 185, "Mode of taking or accepting certain loans, deposits and specified sum", p. 212
    "269ST": ["186"],       # 186, "Mode of undertaking transactions", p. 213
    "44AA": ["62"],         # 62, "Maintenance of books of account", p. 96
    "44AB": ["63"],         # 63, "Tax audit", p. 97
    # TDS and TCS: the 194 series is the Table in section 393
    "192A": ["392", "393"],  # 392, "Salary and accumulated balance due to an employee", p. 396
    "194": ["393"],         # 393, "Tax to be deducted at source", p. 398
    "195": ["393"],
    "197": ["395"],         # 395, "Certificates", p. 419
    "206AA": ["397"],       # 397, "Compliance and reporting", p. 420
    "206AB": ["397"],
    "206CC": ["397"],
    "206C": ["394"],        # 394, "Collection of tax at source", p. 417
}
# ---- BEGIN round-64 compliance-penalty-finder
EXTRA["234H"] = ["430"]  # 430, "Fee for default relating to intimation of Aadhaar number", p. 449
# ---- END round-64 compliance-penalty-finder
# ---- BEGIN round-65 company-mat-calculator
EXTRA["115JAA"] = ["206"]  # 206, "Special provision for minimum alternate tax and alternate minimum tax", p. 232; old credit in 206(3) as substituted by the Finance Act, 2026
# ---- END round-65 company-mat-calculator
# ---- BEGIN round-92 ask-page-size: numbers in the Ask answers, now read here because they are in the page's HTML
EXTRA["10(23FD)"] = ["Sch. V"]  # Schedule V, Sl. No. 5, "Any distributed income referred to in section 223", p. 520
EXTRA["115BAB"] = ["201"]  # 201, "Tax on income of new manufacturing domestic companies", p. 225
EXTRA["115JB"] = EXTRA["115JC"] = EXTRA["115JD"] = ["206"]  # 206, as for 115JAA above, p. 232
EXTRA["115UA"] = ["223"]  # 223, income of a business trust's unit holders, p. 254
EXTRA["234G"] = ["429"]  # 429, "Fee for default relating to statement or certificate", p. 449
# 80PA (producer companies) has no counterpart in the 2025 Act, and the Ask answer that names it says so.
NO_NEW = {"80PA"}
# ---- END round-92 ask-page-size
# The 194 series (194A, 194-IA, 194J ...), 192A and the TCS sub-sections are read as their base section.
SERIES = re.compile(r"^(194|206C)")

# Old numbers as written: 80C, 80CCD(1B), 80-IAC, 10(13A), 24(b), 54EC, 87A, 112A, 115BAC, 139(8A), 143(1)(a),
# 194-IA, 234B, 44ADA, 269ST, 206C(1G). The letters after a number are what make it old: a 2025 Act number is digits
# with bracketed sub-sections. "section 54" and "section 112" are read only after the word "section" or "sec".
SHAPE = (r"80(?:-I[A-Z]*|[A-HJ-Z][A-Z]{0,4})(?:\((?:\d+[A-Z]?)\))?"
         r"|10\(\d+[A-Z]{0,3}\)|24\([ab]\)|54(?:B|D|EC|EE|F|GA|G|H)|87A|89A|111A|112A|115[A-Z]{2,4}"
         r"|139\((?:1|4|4A|5|8A|9)\)|143\(1\)|194-?[A-Z]{1,3}|192A|206(?:AA|AB|CC|C)(?:\(\w+\))?|234[A-H]"
         r"|44A[A-Z]{1,2}|269S[ST]|50C|43B\(h\)")
OLD_RX = re.compile(r"(?<![\w(./₹-])(?:" + SHAPE + r")(?![\w])")
BARE_RX = re.compile(r"\b(?:[Ss]ec(?:tion|tions|\.)?|u/s)\s+((?:54|139))\b(?![(\w])")
NOT_SECTION = re.compile(r"(?:Form|Forms|Form No\.?|ITR|Rule|Rules|Schedule|Sch\.|Sl\.|Table|Chapter)\s*$", re.I)
RANGE = re.compile(r"\b(?:sections|now)\s+(?:\d{1,3}(?:,| and)\s+)*(\d{1,3}) to (\d{1,3})\b")
NEW_PART = re.compile(r"Sch\. [IVXL]+|\d{1,3}")

SKIP_TAGS = {"script", "style", "noscript", "template", "svg", "title", "textarea"}  # a hidden textarea holds the copy text
BLOCK = {"p", "li", "td", "th", "tr", "div", "section", "article", "h1", "h2", "h3", "h4", "h5", "h6", "dt", "dd",
         "summary", "details", "blockquote", "option", "figcaption", "caption", "label", "button", "ul", "ol", "table",
         "header", "footer", "nav", "aside", "main", "form", "fieldset", "legend", "select", "dl", "figure"}
INLINE = {"b", "i", "em", "strong", "abbr", "sup", "sub", "u", "s", "code", "kbd", "mark", "q", "cite", "dfn", "nobr"}
VOID = {"br", "img", "input", "meta", "link", "hr", "wbr", "source", "area", "col", "embed", "param", "track"}


def breaks():
    out = []
    for f in sorted(os.listdir(os.path.join(SRC, "data"))):
        if f.endswith(".py") and not f.startswith("_"):
            out += getattr(importlib.import_module("data." + f[:-3]), "B", [])
    return out


def new_parts(new):
    """'11, Sch. III, Rule 279' -> ['11', 'Sch. III']; '393(1), 393(6)' -> ['393']. Rules are left out."""
    out = []
    for p in re.split(r",\s*", new):
        p = p.strip()
        if p.startswith("Rule"):
            continue
        m = NEW_PART.match(p)
        if m and m.group() not in out:
            out.append(m.group())
    return out


def mapping():
    """{old number: [2025 Act numbers]} from the breaks and EXTRA, and the problems found building it."""
    got, bad = collections.defaultdict(list), []
    for b in breaks():
        old, new = (b.get("old") or "").strip(), (b.get("new") or "").strip()
        if not new or not OLD_RX.fullmatch(old) and not re.fullmatch(r"\d{2,3}", old):
            continue
        for n in new_parts(new):
            if n not in got[old]:
                got[old].append(n)
    for old, news in EXTRA.items():
        if old in got and not set(news) & set(got[old]):
            bad.append(f"EXTRA {old} -> {news} but the breaks say {got[old]}")
        for n in news:
            if n not in got[old]:
                got[old].append(n)
    return dict(got), bad


def lookup(m, old):
    """The 2025 Act numbers for an old number as written, or None."""
    if old in m:
        return m[old]
    base = re.sub(r"\([^)]*\)$", "", old)          # 80G(2) -> 80G, 206C(1G) -> 206C
    if base != old and base in m:
        return m[base]
    s = SERIES.match(old)
    if s:
        return m.get(s.group(1))
    return None


def has_new(text, news):
    """Is one of the 2025 Act numbers written in the text, as a section number and not part of an amount?"""
    t = text.replace("Schedule ", "Sch. ")
    # "80C, 80D and the rest (now sections 123 to 154)": a range of 2025 sections covers each number in it.
    for a, b in RANGE.findall(t):
        if any(n.isdigit() and int(a) <= int(n) <= int(b) for n in news):
            return True
    for n in news:
        if n.startswith("Sch."):
            if re.search(re.escape(n) + r"(?![IVXL])", t):
                return True
        elif re.search(r"(?<![\d.₹/-])(?<!\d,)" + n + r"(?!\d|[,.]\d|\s*(?:%|per cent|lakh|crore|days?|months?|years?))", t):
            return True
    return False


class Page(html.parser.HTMLParser):
    """Blocks of a page: each with its own text (not inside a nested block), its whole text and its parent."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.nodes = [{"tag": "root", "parent": None, "own": "", "full": ""}]
        self.stack = [0]
        self.skip = 0
        self.link = 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS:
            self.skip += 1
            return
        if tag == "a":
            self.link += 1
        if tag not in INLINE:
            self.handle_data(" ")  # a label and its hint are separate words on screen
        if tag in BLOCK and tag not in VOID:
            self.nodes.append({"tag": tag, "parent": self.stack[-1], "own": "", "full": ""})
            self.stack.append(len(self.nodes) - 1)

    def handle_endtag(self, tag):
        if tag in SKIP_TAGS:
            self.skip = max(0, self.skip - 1)
            return
        if tag == "a":
            self.link = max(0, self.link - 1)
        if tag not in INLINE:
            self.handle_data(" ")
        if tag in BLOCK:
            for i in range(len(self.stack) - 1, 0, -1):
                if self.nodes[self.stack[i]]["tag"] == tag:
                    for j in self.stack[i:]:
                        self.nodes[j]["full"] += " "
                    del self.stack[i:]
                    break

    def handle_data(self, data):
        if self.skip:
            return
        # A link's words name the page it leads to ("Health insurance 80D calculator"), and that page gives both
        # numbers: they count for the new number around them but are not read for old ones.
        self.nodes[self.stack[-1]]["own"] += " " * len(data) if self.link else data
        for i in self.stack:
            self.nodes[i]["full"] += data


def pages():
    for root, dirs, files in os.walk(SITE):
        rel = os.path.relpath(root, SITE)
        dirs[:] = sorted(d for d in dirs if d not in ("_src", ".git") and not d.startswith(".")
                         and not (rel == "." and d in LANG_DIRS))
        for fn in sorted(files):
            if fn.endswith(".html"):
                yield os.path.relpath(os.path.join(root, fn), SITE)


def olds_in(text):
    """[(old number as written, start, end)] in a piece of text."""
    out = []
    for m in OLD_RX.finditer(text):
        if NOT_SECTION.search(text[max(0, m.start() - 12):m.start()]):
            continue
        out.append((m.group(), m.start(), m.end()))
    for m in BARE_RX.finditer(text):
        out.append((m.group(1), m.start(1), m.end(1)))
    return out


def scan(m):
    """[(page, old, where the new number is: card / section / page / None, context)], and unmapped numbers."""
    rows, unmapped = [], collections.defaultdict(set)
    for path in pages():
        with open(os.path.join(SITE, path), encoding="utf-8") as fh:
            p = Page()
            p.feed(fh.read())
        page_text = p.nodes[0]["full"]
        for node in p.nodes:
            own = re.sub(r"\s+", " ", node["own"])
            for old, a, b in olds_in(own):
                news = lookup(m, old)
                ctx = own[max(0, a - 70):b + 50].strip()
                if old in NO_NEW:
                    continue
                if news is None:
                    unmapped[old].add(path)
                    continue
                # The card: this block and the two around it (the row, the list, the card that holds a heading and
                # its paragraph). Then the section the card sits in (up to three blocks more), then the page.
                up, i, where = [], node, None
                while i is not None and len(up) < 6:
                    up.append(i)
                    i = p.nodes[i["parent"]] if i["parent"] is not None else None
                if any(has_new(x["full"], news) for x in up[:3]):
                    where = "card"
                elif any(has_new(x["full"], news) for x in up[3:]):
                    where = "section"
                elif has_new(page_text, news):
                    where = "page"
                rows.append((path, old, where, ctx))
    return rows, unmapped


def page_of(path):
    return "" if path == "index.html" else path[:-len("index.html")] if path.endswith("/index.html") else path


def main():
    m, bad = mapping()
    rows, unmapped = scan(m)
    ok = json.load(open(OK_FILE, encoding="utf-8")) if os.path.exists(OK_FILE) else []
    used = [0] * len(ok)
    fails = []
    for path, old, where, ctx in rows:
        if where:
            continue
        hit = [i for i, e in enumerate(ok) if e["old"] == old and e["context"] in ctx
               and (not e["page"] or e["page"] == page_of(path))]
        for i in hit:
            used[i] += 1
        if not hit:
            fails.append((path, old, where, ctx))

    if "--list" in sys.argv:
        for path, old, where, ctx in rows:
            print(f"{page_of(path) or '/'}  {old} -> {'/'.join(lookup(m, old))}  [{where or 'nowhere'}]  {ctx}")
    if "--draft" in sys.argv:
        print(json.dumps([{"page": page_of(p), "old": o, "context": c[-60:] if len(c) > 60 else c,
                           "reason": "TODO"} for p, o, _, c in fails], indent=1, ensure_ascii=False))
        return 0

    problems = list(bad)
    for old in sorted(unmapped):
        problems.append(f"unmapped old number {old} (add it to EXTRA, checked in the Act): "
                        + ", ".join(sorted(page_of(x) or "/" for x in unmapped[old])[:5]))
    for path, old, where, ctx in fails:
        problems.append(f"{page_of(path) or '/'}: {old} without its 2025 number {'/'.join(lookup(m, old))}"
                        f"{' in the same card (it is elsewhere on the ' + where + ')' if where else ''}: …{ctx}…")
    for e, n in zip(ok, used):
        if not n:
            problems.append(f"allowlist entry matches nothing: {e['page'] or '(any page)'} {e['old']} “{e['context']}”")
    counts = collections.Counter(w for _, _, w, _ in rows)
    print(f"section_numbers: {len(rows)} old numbers on {len({r[0] for r in rows})} pages, {len(m)} mapped; "
          f"new number in the card {counts['card']}, allowlisted {sum(used)}; {len(problems)} problems")
    for x in problems:
        print("  " + x)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
