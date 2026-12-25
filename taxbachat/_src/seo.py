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
_TITLE_CUTS = [rf": what it saves in {_Y}", rf"(?:,| for|:) {_Y}", rf" \({_Y}\)", r" in India"]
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
    for pat in [None] + _TITLE_CUTS:
        if pat:
            main = re.sub(pat, "", main, count=1)
        if brand and len(main + _SUFFIX) <= TITLE_MAX:
            return main + _SUFFIX
        if len(main) <= TITLE_MAX:
            return main
    return word_cut(main, TITLE_MAX)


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


def graph(url, title, desc, body, kind, modified, extra):
    """The page's JSON-LD: one @graph with WebApplication or Article, FAQPage and BreadcrumbList as they apply."""
    faq, crumbs, h1 = scan_body(body)
    org = {"@type": "Organization", "name": C.SITE_NAME, "url": C.SITE + "/"}
    g = []
    if kind == "tool":
        g.append({"@type": "WebApplication", "name": h1 or title, "url": url, "description": desc,
                  "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "isAccessibleForFree": True,
                  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "inLanguage": "en-IN",
                  "dateModified": modified, "publisher": org})
    elif kind in ("break", "guide"):
        g.append({"@type": "Article", "headline": word_cut(h1 or title, 110), "description": desc, "url": url,
                  "mainEntityOfPage": url, "datePublished": modified, "dateModified": modified, "inLanguage": "en-IN",
                  "author": org, "publisher": org})
    if faq:
        g.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    # a breadcrumb item without a link is only allowed last (the current page)
    items = [(h, l) for i, (h, l) in enumerate(crumbs) if h or i == len(crumbs) - 1]
    if items:
        g.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": l, "item": _abs(h) if h else url}
            for i, (h, l) in enumerate(items)]})
    g += [{k: v for k, v in e.items() if k != "@context"} for e in extra]
    return {"@context": "https://schema.org", "@graph": g} if g else None


def page_kind(rel):
    if re.fullmatch(r"guides/[a-z0-9-]+/", rel) or rel.endswith("-guide/"):
        return "guide"
    return None
