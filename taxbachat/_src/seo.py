"""SEO helpers used by build.py: title and description fitting, and structured data (JSON-LD).

Everything here works from the page's own HTML, so the markup cannot drift from what the page shows:
FAQ pairs are read from the rendered FAQ blocks (dated text as shown on the build date, India time), breadcrumbs from the visible breadcrumb nav.
"""
import datetime
import re
from html.parser import HTMLParser

import config as C

ORIGIN = C.SITE[:len(C.SITE) - len(C.BASE.rstrip("/"))]
TITLE_MAX, DESC_MIN, DESC_MAX = 60, 70, 160
_SUFFIX = f" | {C.SITE_NAME}"
_Y = re.escape(C.TAX_YEAR)
# ---- BEGIN seo-titles OP-1/OP-2: the old Act's year label goes first, then the year phrase ("FY 2026-27" too)
_AY = re.escape(C.AY_OLD)
_TITLE_CUTS = [rf" \({_AY}\)", rf": what it saves in {_Y}", rf"(?:,| for|:)? (?:FY )?{_Y}", rf" \((?:FY )?{_Y}\)", r" in India"]
# ---- END seo-titles OP-1/OP-2
_DROP = {"of", "the", "a", "an", "on", "to", "in", "and", "with", "for", "or", "at", "by", "is", "are", "from", "as"}
_PADS = [f" Free on {C.SITE_NAME}.", f" Tax year {C.TAX_YEAR}.", " No sign-up.", " Information, not advice."]


def word_cut(s, n):
    """At most n characters, cut at a word boundary, with no dangling small word at the end."""
    if len(s) <= n:
        return s
    s = s[:n + 1]
    s = s[:s.rfind(" ")] if " " in s else s[:n]
    s = s.rstrip(" ,;:-")
    while True:
        w = s.rsplit(" ", 1)
        if len(w) == 2 and w[1].lower() in _DROP:
            s = w[0].rstrip(" ,;:-")
        else:
            return s


def fit_title(title):
    """At most 60 characters: drop the year phrase, then the brand, then trim at a word boundary."""
    if len(title) <= TITLE_MAX:
        return title
    brand = title.endswith(_SUFFIX)
    main = title[:-len(_SUFFIX)] if brand else title
    yr = C.FY_LABEL if C.FY_LABEL in main else ""  # seo-titles OP-1: a clause cut keeps the year when it fits
    for pat in [None] + _TITLE_CUTS:
        if pat:
            main = re.sub(pat, "", main, count=1)
        if brand and len(main + _SUFFIX) <= TITLE_MAX:
            return main + _SUFFIX
        if len(main) <= TITLE_MAX and not (pat is None and brand):  # seo-titles OP-1: the "(AY ...)" goes before the brand
            return main
    cut = title_cut(main, brand)
    bare = cut[:-len(_SUFFIX)] if cut.endswith(_SUFFIX) else cut
    sep = " " if bare.endswith("?") else ", "
    if yr and yr not in bare and len(f"{bare}{sep}{yr}") <= TITLE_MAX:
        bare = f"{bare}{sep}{yr}"
        return bare + _SUFFIX if brand and len(bare + _SUFFIX) <= TITLE_MAX else bare
    return cut


# ---- BEGIN seo-titles OP-2: a cut title ends at a clause, never mid-phrase
# A cut title may not end on one of these words, a bare number or an open bracket, and its brackets balance.
TITLE_BAD_END = _DROP | {"section", "sections", "old", "under", "than", "per", "vs", "into", "before", "after", "up",
                         "till", "until", "within", "over", "your", "my", "its", "their", "how", "what", "when",
                         "which", "who", "if", "but", "not", "no", "can", "be", "will", "&", "between", "about",
                         "without", "through", "against", "while", "where", "whether", "only", "each", "every", "form", "rule",
                         "isn’t", "aren’t", "doesn’t", "don’t", "can’t", "won’t", "isn't", "doesn't", "don't"}
_NUM_OK = {"section", "sections", "form", "forms", "rule", "schedule", "itr", "gstr", "january", "february", "march",
           "april", "may", "june", "july", "august", "september", "october", "november", "december"}  # "section 395" is a name, not a cut
# a bare number, or a rupee figure cut before its "lakh" ("₹25", "₹1.5"); "₹15,000" is whole
_NUM_END = r"\(?(?:\d[\d,.]*|₹\d+(?:\.\d+)?)"
_NATIVE = re.compile(r"[\u0900-\u0DFF\u0600-\u06FF\uABC0-\uABFF\u1C50-\u1C7F]")
_CLAUSE = re.compile(r"[:,;?]\s|\s[–—-]\s")


def title_bad_end(s):
    """Why a cut title's end is wrong ("" when it is fine): a dangling small word, "section", "old", a bare number,
    an open bracket or unbalanced brackets."""
    t = s.rstrip()
    if t.count("(") != t.count(")") or t.count("[") != t.count("]"):
        return "unbalanced brackets"
    if re.search(r"[(\[:,;–—-]$", t):
        return "ends in punctuation or an open bracket"
    w = re.split(r"\s+", t)[-1] if t else ""
    if w.lower() in TITLE_BAD_END:
        return f"ends in {w!r}"
    ws = t.split()
    if re.fullmatch(_NUM_END, w) and not (len(ws) > 1 and (ws[-2].lower() in _NUM_OK or re.search(r"\d\)?,$", ws[-2]))):
        return f"ends in the number {w}"
    return ""


def tidy_end(s):
    """Trim a cut title until title_bad_end() has nothing to say: an unclosed bracket goes with what follows it, then
    trailing punctuation, small words and bare numbers."""
    while True:
        s = s.rstrip(" ,;:-–—/")
        if s.count("(") > s.count(")"):
            s = s[:s.rfind("(")]
            continue
        if s.count("[") > s.count("]"):
            s = s[:s.rfind("[")]
            continue
        w = s.rsplit(None, 1)
        if len(w) == 2 and title_bad_end(s) and (w[1].lower() in TITLE_BAD_END or re.fullmatch(_NUM_END, w[1])):
            s = w[0]
            continue
        return s


def title_cut(main, brand=False, n=TITLE_MAX):
    """main (no brand) shortened to fit: trailing "(...)" groups dropped, else cut at the last clause boundary (":",
    ",", ";", "?" or a dash) that fits, else at a word boundary; then tidy_end(). The brand is added back if it fits."""
    def done(t):
        return t + _SUFFIX if brand and len(t + _SUFFIX) <= n else t
    m = main
    while re.search(r"\s*\([^()]*\)\s*$", m):  # "Name (old 80D)" -> "Name"
        m = re.sub(r"\s*\([^()]*\)\s*$", "", m)
        if len(m) <= n and not title_bad_end(m):
            return done(m)
    best = ""
    if _NATIVE.search(main):  # a language title: cut at a word, brackets closed (a clause cut can make two languages' titles equal)
        return done(tidy_end(word_cut(main, n)))
    for k in _CLAUSE.finditer(main):
        nxt = _CLAUSE.split(main[k.end():], 1)[0]
        if main[k.start()] == "," and re.search(r"\b(?:and|or)\b", nxt):  # a comma inside a list: "hourly, daily and monthly"
            continue
        cut = main[:k.start() + (1 if main[k.start()] == "?" else 0)]
        cut = tidy_end(cut)
        if len(cut) <= n and len(cut) > len(best) and not title_bad_end(cut):
            best = cut
    if len(best) >= 20:
        return done(best)
    return done(tidy_end(word_cut(main, n)))
# ---- END seo-titles OP-2


def fit_desc(desc):
    """70 to 160 characters: trim at a sentence or word boundary, or add a short plain tail."""
    d = " ".join(desc.split())
    if len(d) > DESC_MAX:
        out = ""
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9₹“‘\"(])|(?<=[।॥۔])\s+", d):
            if len((out + " " + s).strip()) > DESC_MAX:
                break
            out = (out + " " + s).strip()
        if len(out) < DESC_MIN and re.search(r"[\u0900-\u0DFF\u0600-\u06FF\uABC0-\uABFF\u1C50-\u1C7F]", d):
            # translated page whose first sentence is too long: end at the last clause that fits, with a full stop
            end = "।" if "।" in d else "۔" if "۔" in d else "."
            cut = d[:DESC_MAX - 1]
            i = max(cut.rfind(", "), cut.rfind("; "), cut.rfind("، "))
            if i >= DESC_MIN:
                out = cut[:i].rstrip(" ,;،") + end
        d = out if len(out) >= DESC_MIN else word_cut(d, DESC_MAX - 1).rstrip(".,") + "…"
    for p in _PADS:
        if len(d) >= DESC_MIN:
            break
        if len(d + p) <= DESC_MAX:
            d += p
    return d


def india_today():
    """Today's date in India: the build date that dated text ([data-until] / [data-from]) is read at."""
    return (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=330)).date().isoformat()


def dated_off(a, today):
    """True if an element with these attributes is not shown on `today` (site.js dated(): data-until shown up to and
    including its day, data-from from its day on, both only between them)."""
    u, f = a.get("data-until"), a.get("data-from")
    return bool((u and today > u) or (f and today < f))


_BLOCK = ("div", "dl", "nav", "details", "section", "ul", "ol", "table", "aside", "article", "main")


class Scan(HTMLParser):
    """Reads a page body: FAQ pairs as shown, the breadcrumb, and the first h1."""

    def __init__(self, today=None):
        super().__init__(convert_charrefs=True)
        self.faq, self.crumbs, self.h1 = [], [], ""
        self.today = today or india_today()
        self.off = None        # [tag, depth] of dated text not shown at build date: its text is left out
        self.depth = 0
        self.faqat = self.qaat = None
        self.det = None        # [question, answer parts, inside summary]
        self.dt = None         # [question parts, answer parts]
        self.cur = None
        self.in_crumb, self.in_h1, self.seen_h1 = False, False, False
        self.href, self.label = None, ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.off is not None:
            if tag == self.off[0]:
                self.off[1] += 1
            return
        if dated_off(a, self.today) and tag not in ("br", "img", "input", "hr", "wbr", "meta", "link"):
            self.off = [tag, 1]
            return
        cls = (a.get("class") or "").split()
        if tag in _BLOCK:
            self.depth += 1
        if tag == "div" and "faq" in cls and self.faqat is None:
            self.faqat = self.depth
        elif tag == "dl" and "qa" in cls and self.qaat is None:
            self.qaat = self.depth
        elif tag == "details" and self.faqat is not None and not cls and self.det is None:
            self.det = ["", [], False]
        elif tag == "summary" and self.det is not None:
            self.det[2] = True
        elif tag == "dt" and self.qaat is not None:
            self.dt = [[], []]
            self.cur = self.dt[0]
        elif tag == "dd" and self.dt is not None:
            self.cur = self.dt[1]
        elif tag == "nav" and "crumb" in cls:
            self.in_crumb = True
        elif self.in_crumb and tag == "a":
            self.href, self.label = a.get("href"), ""
        elif self.in_crumb and tag == "span":
            self.label = ""
        elif tag == "h1" and not self.seen_h1:
            self.in_h1 = self.seen_h1 = True

    def handle_endtag(self, tag):
        if self.off is not None:
            if tag == self.off[0]:
                self.off[1] -= 1
                if not self.off[1]:
                    self.off = None
            return
        if tag == "summary" and self.det is not None:
            self.det[2] = False
        elif tag == "details" and self.det is not None:
            self.faq.append((" ".join(self.det[0].split()), " ".join(" ".join(self.det[1]).split())))
            self.det = None
        elif tag == "dd" and self.dt is not None:
            self.faq.append((" ".join("".join(self.dt[0]).split()), " ".join("".join(self.dt[1]).split())))
            self.dt = self.cur = None
        elif tag == "a" and self.in_crumb and self.href is not None:
            self.crumbs.append((self.href, " ".join(self.label.split())))
            self.href = None
        elif tag == "span" and self.in_crumb and self.label.strip() not in ("", "/"):
            self.crumbs.append((None, " ".join(self.label.split())))
            self.label = ""
        elif tag == "h1":
            self.in_h1 = False
        if tag in _BLOCK:
            if tag == "nav":
                self.in_crumb = False
            if tag == "div" and self.faqat == self.depth:
                self.faqat = None
            if tag == "dl" and self.qaat == self.depth:
                self.qaat = None
            self.depth -= 1

    def handle_data(self, d):
        if self.off is not None:
            return
        if self.det is not None:
            if self.det[2]:
                self.det[0] += d
            else:
                self.det[1].append(d)
        elif self.cur is not None:
            self.cur.append(d)
        if self.in_crumb:
            self.label += d
        if self.in_h1:
            self.h1 += d


def scan_body(body):
    s = Scan()
    s.feed(body)
    seen, faq = set(), []
    for q, a in s.faq:
        if q and a and q not in seen:
            seen.add(q)
            faq.append((q, a))
    return faq, s.crumbs, " ".join(s.h1.split())


def _abs(href):
    return href if href.startswith("http") else ORIGIN + href


# ---- BEGIN seo-schema S5 organization, S3 share image, S6 generic answers, S4 checked date
ORG_ID = C.SITE + "/#org"          # the one Organization node; every author/publisher points at it
SITE_ID = C.SITE + "/#website"
ABOUT_URL = C.SITE + "/about/"     # who runs the site, how it is checked, how corrections are made
CORRECTIONS_URL = ABOUT_URL + "#corrections"   # seo-eeat OP-8: the corrections section of the about page
REPO_URL = "https://github.com/manishpolidas/manishpolidas.github.io"   # the site's public source: its only sameAs
LOGO_URL = C.SITE + "/assets/icon-512.png"
OG_IMAGE = C.SITE + "/assets/og-default.png"   # static/og-default.png, drawn by icons.py og (1200 x 630)
OG_W, OG_H = 1200, 630
OG_ALT = f"{C.SITE_NAME}: Every income-tax break, free and private"
ORG = {"@type": "Organization", "@id": ORG_ID, "name": C.SITE_NAME, "url": C.SITE + "/", "logo": LOGO_URL,
       "description": "Free information on income-tax breaks in India, with calculators that run in your browser. "
                      "Information, not advice; not affiliated with the Income Tax Department.",
       "publishingPrinciples": ABOUT_URL, "correctionsPolicy": CORRECTIONS_URL, "sameAs": [REPO_URL]}
ORG_REF = {"@id": ORG_ID}
# FAQ answers that say nothing on their own (a break with no figure: build.py build_break(), and its Hindi version).
# They stay on the page but are left out of the FAQPage markup (tests/seo_check.py compares with the same rule).
GENERIC_ANSWERS = {"It depends on your numbers.", "यह आपके आँकड़ों पर निर्भर है।"}
_HUB = re.compile(r"(?:calculators/(?:[a-z0-9-]+/)?|topics/(?:[a-z0-9-]+/)?|guides/|states/|languages/|sections/)?")
_CHECKED = re.compile(r"\b[Cc]hecked(?: on)?(?: <b>)? ?(\d{1,2} (?:January|February|March|April|May|June|July|August|"
                      r"September|October|November|December) 20\d\d)\b")


def is_hub(rel):
    """A page that is mainly a list of links to other pages: CollectionPage rather than WebPage."""
    return bool(_HUB.fullmatch(rel))


def checked_dates(body):
    """The ISO dates a page says it was checked on ("checked on 10 December 2026"), in <main>."""
    a = body.find("<main")
    m = body[a:body.find("</main>", a)] if a >= 0 else body
    return sorted({datetime.datetime.strptime(d, "%d %B %Y").date().isoformat() for d in _CHECKED.findall(m)})


def checked_date(body):
    """The page's own checked date when it shows exactly one, else None: its dateModified and sitemap lastmod."""
    d = checked_dates(body)
    return d[0] if len(d) == 1 else None
# ---- END


def graph(url, title, desc, body, kind, modified, extra, lang="en-IN", published=None, hub=False):
    """The page's JSON-LD: one @graph with WebApplication or Article, FAQPage and BreadcrumbList as they apply.
    lang: the page's language (inLanguage); published: its first-published date (data/published.json); hub: a page of
    links, marked up as a CollectionPage when nothing else on it carries a date."""
    faq, crumbs, h1 = scan_body(body)
    org = ORG_REF
    published = min(published or modified, modified)
    g = [dict(ORG)]
    if kind == "tool":
        g.append({"@type": "WebApplication", "name": h1 or title, "url": url, "description": desc,
                  "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "isAccessibleForFree": True,
                  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "inLanguage": lang,
                  "datePublished": published, "dateModified": modified, "publisher": org})
    elif kind in ("break", "guide"):
        g.append({"@type": "Article", "headline": word_cut(h1 or title, 110), "description": desc, "url": url,
                  "mainEntityOfPage": url, "image": OG_IMAGE, "datePublished": published, "dateModified": modified,
                  "inLanguage": lang, "author": org, "publisher": org})
    faq = [(q, a) for q, a in faq if a not in GENERIC_ANSWERS]
    if faq:
        g.append({"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    # a breadcrumb item without a link is only allowed last (the current page)
    items = [(h, l) for i, (h, l) in enumerate(crumbs) if h or i == len(crumbs) - 1]
    if items:
        g.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": l, "item": _abs(h) if h else url}
            for i, (h, l) in enumerate(items)]})
    g += [{k: v for k, v in e.items() if k != "@context"} for e in extra]
    # ---- BEGIN seo-schema S2/S4/S5 language, WebPage date, publisher references
    for n in g[1:]:
        if "inLanguage" in n:
            n["inLanguage"] = lang
        if n.get("@type") == "WebSite":
            n.setdefault("@id", SITE_ID)
            n.setdefault("publisher", ORG_REF)
    if not any("dateModified" in n for n in g):
        g.append({"@type": "CollectionPage" if hub else "WebPage", "url": url, "name": title, "description": desc,
                  "inLanguage": lang, "datePublished": published,
                  "dateModified": modified, "publisher": ORG_REF})
    # ---- END
    return {"@context": "https://schema.org", "@graph": g} if g else None


def page_kind(rel):
    if re.fullmatch(r"guides/[a-z0-9-]+/", rel) or rel.endswith("-guide/"):
        return "guide"
    return None


# ---- BEGIN seo-titles OP-1: "FY 2026-27" in English titles and descriptions (build.py _render, English pages only)
# The money pages people search with the year: their titles carry "FY 2026-27 (AY 2027-28)" when it fits in 60.
TOP_YEAR_PAGES = {"income-tax-calculator/", "old-vs-new/", "hra-calculator/", "in-hand-salary-calculator/",
                  "income-tax-slab-calculator/", "advance-tax-calculator/", "capital-gains-exemption-calculator/",
                  "property-capital-gains-calculator/", "tds-rate-finder/", "property-purchase-tds-calculator/",
                  "health-insurance-80d-calculator/", "section-80c/", "health-insurance-80d/",
                  "home-loan-tax-calculator/", "income-tax-on-salary/"}
_BARE_Y = rf"(?<![Tt]ax year )(?<!FY )(?<!AY )(?<![\w-]){_Y}(?![\w-])"


def year_title(rel, title, kind=None):
    """A bare "2026-27" in the title becomes "FY 2026-27" (a doubled ", 2026-27, 2026-27" once), "FY 2026-27 (AY
    2027-28)" on TOP_YEAR_PAGES; a calculator or break title with no year gets ", FY 2026-27". A title about last year
    (2025-26) is left to its page."""
    brand = title.endswith(_SUFFIX)
    main = title[:-len(_SUFFIX)] if brand else title
    top = rel in TOP_YEAR_PAGES
    py = C.prev_year()
    if py in main:  # "2025-26 return: your options today, 2026-27": last year's page, named as that year
        if C.fy_ay(py) not in main:
            main = re.sub(rf"(?:,| for|:) (?:FY )?{_Y}$", "", main)
            main = re.sub(rf"(?<!FY ){re.escape(py)}", C.fy_ay(py), main, count=1)
        return main + (_SUFFIX if brand else "")
    m = re.search(_BARE_Y + rf"(?:, {_Y})?", main)
    if m:
        lab = C.FY_AY if top and main[m.start() - 1:m.start()] != "(" else C.FY_LABEL
        main = main[:m.start()] + lab + main[m.end():]
        main = re.sub(rf"(?:,| for|:)? \(?(?<!FY ){_Y}\)?$", "", main)  # "FY 2026-27 return: ..., 2026-27": the year once
    elif top and C.FY_LABEL in main and C.AY_OLD not in main:
        main = main.replace(C.FY_LABEL, C.FY_AY, 1)
    elif kind in ("tool", "break") and C.TAX_YEAR not in main:
        main += (" " if main.endswith("?") else ", ") + (C.FY_AY if top else C.FY_LABEL)
        brand = True
    return main + (_SUFFIX if brand else "")


# ---- BEGIN seo-titles-data OP-1: a bare current year in a calculator's or break's description is labelled FY
def fy_bare_desc(desc):
    """"Alternate minimum tax for 2026-27 under ..." -> "... for FY 2026-27 under ...": the first bare current year (not
    "tax year 2026-27", "AY 2026-27" or the end of a range such as "2001-02 to 2026-27") gets its FY label, when it fits."""
    d = " ".join(desc.split())
    m = re.search(rf"(?<!\d to )(?<!\d and )(?<!\d-\d\d, ){_BARE_Y}", d)
    x = d[:m.start()] + C.FY_LABEL + d[m.end():] if m else d
    return x if len(x) <= DESC_MAX else d
# ---- END seo-titles-data OP-1


def year_desc(desc, kind=None):
    """A calculator's or break's description with no year in it ends with " For FY 2026-27." when that fits."""
    d = fit_desc(fy_bare_desc(desc) if kind in ("tool", "break") else desc)  # seo-titles-data OP-1
    if kind in ("tool", "break") and not re.search(r"\b20\d\d-\d\d\b", d):
        add = f" For {C.FY_LABEL}."
        parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9₹“‘\"(])", d)
        while len(" ".join(parts) + add) > DESC_MAX and len(parts) > 1 and len(" ".join(parts[:-1])) >= 100:
            parts.pop()  # a later sentence makes room for the year
        x = " ".join(parts)
        if len(x + add) <= DESC_MAX and x.endswith((".", "?", "!")):
            d = x + add
    return d
# ---- END seo-titles OP-1
