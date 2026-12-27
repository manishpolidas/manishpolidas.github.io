"""Deadline dates written as text match the site's deadline data, and dated text does not name a passed deadline.

    python3 taxbachat/_src/tests/deadline_text.py          (run by tests/all.py; reads the built pages)
    python3 taxbachat/_src/tests/deadline_text.py --list   every date tied to a deadline, page by page
    python3 taxbachat/_src/tests/deadline_text.py --draft  print allowlist entries for the current failures

Dates are typed out all over the site ("File by 31 July 2027", "the 15 March instalment"), on built pages and in the
page scripts. The deadlines themselves are data: config.DEADLINES (the rail) and tools/tax_calendar.py items() and
monthly_events() (the calendar). This test reads the text of every built page (scripts and styles left out) and
every script in static/ and static/t/, splits it into clauses, and finds each date written as "31 July 2027",
"31 July", "15 Mar" or "July 31, 2027". A date is tied to a deadline word in its clause within that deadline's
window (deadlines() below: advance tax, return due dates, late, revised and updated returns, audit report, transfer
pricing, Form 16 / Form 130, TDS returns and deposits, GST returns, Form 121 / 15G / 15H, the 80C cut-off, PPF and
Sukanya, the end of the tax year): the nearest word whose deadline falls on that day, else the nearest word. Not
read as deadlines: dates before OLDEST, dates after "from", "since", "read", "updated", "age on" and the like
(NOT_DEADLINE), either end of a range ("1 October to 31 December"), and a date alone in brackets (a source's date).
Two checks:

1. Right date. The day and month must be one that deadline falls on, read from the calendar data (the days of the
   items whose kind and title match) and config.DEADLINES; where the clause names one tax year ("2026-27") the
   year must fit it too (return for 2026-27 in 2027, a late return on 31 December 2027, advance tax June to
   December 2026 and March 2027).
2. Not passed. At three dates (today, 2027-04-02, 2027-08-02) a page is read as site.js dated() leaves it: an
   element under data-until="D" is gone after D, one under data-from="D" is shown from D, one with both only
   between them (a calendar row, li.cal-i, is read as data-until its data-iso: static/t/cal-page.js hides past
   rows). Text that would then show (no other `hidden`) must not name a deadline, with its year, that is
   already behind that date, unless the clause says so ("was due", "passed", "ended", "closed", "missed", "late",
   ...), or the build already lints it on that day: a STALE_TEXT row for the page (a folder of its path) with
   that last day, or a break / state row whose "ends" is that day and whose text holds the clause (build.py shows
   its ended note from the next day). Text the page scripts write is not simulated here: tests/date_edges.js and tests/clock.js cover that.

A date that is right for its text but is not that deadline (history, an example, the day a law took effect, a
scheme's own date, a page that lists past dates as a record) goes in tests/deadline_text_ok.json:
{"check": "date" | "passed", "deadline", "date" (as written), "context" (a piece of the clause that picks it out),
"reason"}. One entry covers every page with that clause. An entry nothing matches fails, so the list stays current.
"""
import collections
import datetime as dt
import html.parser
import json
import os
import re
import sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.dirname(SRC)
sys.path[:0] = [SRC]
import config as C  # noqa: E402
from tools import tax_calendar as TC  # noqa: E402

OK_FILE = os.path.join(SRC, "tests", "deadline_text_ok.json")
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
          "november", "december"]
MON = {m[:3]: i + 1 for i, m in enumerate(MONTHS)}
MON["sept"] = 9
_MRX = r"(January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sept|Sep|Oct|Nov|Dec)"
# "31 July 2027", "31 July", "15 Mar"; "July 31, 2027". A day of the month only ("by the 7th") is not read.
DATE = re.compile(r"(?<![\w₹.,])(\d{1,2})(?:st|nd|rd|th)?\s+" + _MRX + r"\b\.?(?:,?\s+(\d{4})\b)?"
                  r"|\b" + _MRX + r"\s+(\d{1,2})(?:st|nd|rd|th)?\b(?:,\s*(\d{4})\b)?")
CLAUSE = re.compile(r"(?<=[.;!?:])\s+|(?<=[a-z0-9)][.!?])(?=[A-Z])|\n+|\s*[•|·]\s*")
# A date after one of these is a start, a source date or a birthday, not a deadline: "from 1 April 2026",
# "read 17 December 2026", "age on 31 March". A date that starts or ends a range ("1 October to 31 December") is a
# period, and a date alone in brackets ("(1 December 2026)") is a source's date.
NOT_DEADLINE = re.compile(r"(?:\b(?:from|since|after|read|updated|notified|dated|issued|born on|age on|NAV on|"
                          r"covers|between|effective|starting|began|begins|opened on|opens on|as on|as of)|"
                          + r"\d{1,2}\s+[A-Z][a-z]+(?:\s+\d{4})?\s+(?:to|and|–|-))\s*$", re.I)
RANGE_START = re.compile(r"^\s*(?:to|–|-)\s*\d{1,2}\s+[A-Z]")
OLDEST = 2025  # a date with an earlier year is history (court rulings, the 2018 grandfathering), not a deadline
TAXYEAR = re.compile(r"(?<![\d-])(20\d\d)-(\d\d)(?![\d-])")
PAST = re.compile(r"\b(?:was|were|had|has been|have been|passed|ended|is over|are over|closed|missed|expired|"
                  r"gone|earlier|last year|previous|old date|late|belated|after the due|already|before it was)\b",
                  re.I)
TODAY = dt.date.fromisoformat(os.environ["TB_TODAY"]) if os.environ.get("TB_TODAY") else dt.date.today()  # all.py --date
SIM_DATES = [TODAY, dt.date(2027, 4, 2), dt.date(2027, 8, 2)]


def _days(kind=None, title=None, ids=None):
    """(day, month) of the calendar items picked out by kind / a title regex / an id regex."""
    out = set()
    for x in TC.items():
        if kind and x["kind"] != kind:
            continue
        if title and not re.search(title, x["title"], re.I):
            continue
        if ids and not re.search(ids, x["id"]):
            continue
        d = dt.date.fromisoformat(x["iso"])
        out.add((d.day, d.month))
    return out


def _monthly(prefix):
    return {(int(e["iso"][8:]), int(e["iso"][5:7])) for e in TC.monthly_events() if e["id"].startswith(prefix)}


def _dl(*keys):
    return {(dt.date.fromisoformat(C.DEADLINES[k]["iso"]).day, dt.date.fromisoformat(C.DEADLINES[k]["iso"]).month)
            for k in keys}


def deadlines():
    """[(name, word regex, allowed (day, month) set, window, year rule)] in order of precedence on a tie."""
    # Tax paid by 31 March still counts as advance tax (the 90% test of 234B), so the year end is an advance-tax date.
    adv = _days(kind="advance") | _dl("dec15", "mar15") | _dl("mar31")
    ret = _days(kind="return", ids=r"^itr") | _dl("itr", "itrbiz")
    belated = _days(ids=r"^belated") | _dl("dec31")
    revised = _days(ids=r"^revised")
    tdsret = _days(kind="tds", title=r"quarterly")
    tdsdep = _monthly("tds-") | _monthly("tcs-") | _days(kind="tds", ids=r"^tds-march")
    gstr1 = _monthly("gstr1-")
    gstr3b = _monthly("gstr3b-")
    yearend = _dl("mar31") | _days(ids=r"^mar31")
    # Text about audits names both the audit dates and the no-audit return and late-return dates it contrasts them with.
    audit = _days(ids=r"^audit-report|^itr-audit") | ret | belated
    t = [
        ("advance tax", r"advance tax|instal+ments?|\b(?:208|211|234C|section 408)\b", adv, 60, "adv"),
        ("updated return", r"updated return|\bITR-U\b|\b139\(8A\)", {(31, 3)}, 60, None),
        ("revised return", r"\brevis(?:e|ed|ing|ion)\b", revised | belated, 60, "rev"),
        ("late return", r"\bbelated\b|late return|late filing|file (?:it )?late|filed late|\b139\(4\)", belated, 60, "late"),
        ("audit", r"tax audit|audit report|audit cases?|\bForm 26\b|3CA|3CB|3CD|\b44AB\b|needs? an audit", audit, 60, None),
        ("transfer pricing", r"transfer pricing|Form 3CEB|\b92E\b", _days(ids=r"^itr-tp"), 60, None),
        ("Form 16", r"Form 16(?!A)\b|Form 130\b", _days(kind="form", ids=r"^f130"), 50, None),
        ("TDS return", r"TDS returns?|TDS statements?|\b24Q\b|\b26Q\b|\b27Q\b|Form 138|Form 140|quarterly (?:TDS )?return",
         tdsret, 60, None),
        ("TDS deposit", r"deposit (?:the )?(?:TDS|TCS)|(?:TDS|TCS) (?:\w+ ){0,4}deposit", tdsdep, 50, None),
        ("GSTR-1", r"GSTR-1\b|\bIFF\b", gstr1 | {(13, m) for m in range(1, 13)}, 40, None),
        ("GSTR-3B", r"GSTR-3B", gstr3b | {(22, m) for m in range(1, 13)} | {(24, m) for m in range(1, 13)}, 40, None),
        ("CMP-08", r"CMP-08", _days(ids=r"^cmp08") | {(18, m) for m in (1, 4, 7, 10)}, 40, None),
        ("GSTR-4", r"GSTR-4\b", _days(ids=r"^gstr4"), 40, None),
        ("GSTR-9", r"GSTR-9C?\b|annual GST return", _days(ids=r"^gstr9"), 40, None),
        ("Form 121", r"Form 121|\b15G\b|\b15H\b", _days(ids=r"^apr1-forms"), 40, None),
        ("80C cut-off", r"\b80C\b(?!C|D|E)|\b80D\b|\b80CCD|\bELSS\b|tax-saver|section 123\b|to count for", yearend, 50, "ye"),
        ("PPF / Sukanya", r"\bPPF\b|Sukanya|\bSSY\b", yearend | {(5, m) for m in range(1, 13)}, 50, "ye"),
        ("return due", r"\bITR\b|ITR-[1-7]\b|(?:file|filing|filed) (?:\w+ ){0,3}returns?|returns? (?:is |are |was )?due|"
         r"due date|\breturn by\b|\bfile by\b|\bfiling season\b", ret | belated | revised, 45, "ret"),
        ("year end", r"tax year ends|end of (?:the )?(?:tax |financial )?year|year[- ]end|financial year", yearend, 40, "ye"),
    ]
    return [(n, re.compile(r, re.I if n not in ("80C cut-off",) else 0), a, w, y) for n, r, a, w, y in t]


def dates_in(clause):
    """(start, end, day, month, year or None, as written)."""
    out = []
    for m in DATE.finditer(clause):
        if m.group(1):
            day, mon, yr = int(m.group(1)), m.group(2), m.group(3)
        else:
            mon, day, yr = m.group(4), int(m.group(5)), m.group(6)
        mo = MON[mon.lower()[:4] if mon.lower().startswith("sept") else mon.lower()[:3]]
        if not 1 <= day <= 31 or (yr and int(yr) < OLDEST) or NOT_DEADLINE.search(clause[:m.start()]) \
                or RANGE_START.match(clause[m.end():]) or clause[m.start() - 1:m.end() + 1] == "(" + m.group(0) + ")":
            continue
        out.append((m.start(), m.end(), day, mo, int(yr) if yr else None,
                    " ".join(m.group(0).split()).rstrip(".")))
    return out


def nearest(clause, d, dls):
    """The deadline the date is tied to: of the deadline words within their window, the nearest one whose days
    include the date; if none does, the nearest one (and the date is then wrong for it). None if no word is near."""
    s, e = d[0], d[1]
    best = None
    for i, (name, rx, allowed, win, yr) in enumerate(dls):
        for m in rx.finditer(clause):
            dist = s - m.end() if m.end() <= s else (m.start() - e if m.start() >= e else 0)
            key = ((d[2], d[3]) not in allowed, dist, i)
            if dist <= win and (best is None or key < best[0]):
                best = (key, name, allowed, yr)
    return best


def year_ok(rule, d, clause):
    """Where the clause names exactly one tax year, the date's year must fit it."""
    if not rule or d[4] is None:
        return True
    tys = {int(a) for a, b in TAXYEAR.findall(clause) if (int(a) + 1) % 100 == int(b)}
    if len(tys) != 1 or re.search(r"\bAY\b|assessment year", clause):
        return True
    y0 = tys.pop()
    day, mo, yr = d[2], d[3], d[4]
    exp = {"adv": {y0 + (1 if mo <= 3 else 0)} if mo in (6, 9, 12, 3) else None,
           "late": {y0 + 1},
           "rev": {y0 + 1, y0 + 2},
           "ret": {y0 + 1, y0 + 2},
           "ye": {y0 + 1} if (day, mo) == (31, 3) else None}[rule]
    return exp is None or yr in exp


# ---------- reading the site ----------

SKIP_TAGS = {"script", "style", "noscript", "template", "svg"}
BLOCK = {"p", "li", "td", "th", "tr", "div", "section", "article", "h1", "h2", "h3", "h4", "h5", "h6", "dt", "dd",
         "summary", "details", "blockquote", "option", "figcaption", "caption", "label", "button", "ul", "ol", "table",
         "header", "footer", "nav", "aside", "main", "br", "form", "fieldset", "legend", "select"}
VOID = {"br", "img", "input", "meta", "link", "hr", "wbr", "source", "area", "col", "embed", "param", "track"}


class Page(html.parser.HTMLParser):
    """Text runs of a page, each with its show window: (from, until, hidden by something else)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []      # (tag, from, until, hidden)
        self.runs = []       # [text, from, until, hidden]
        self.skip = 0

    def _state(self):
        f, u, h = None, None, False
        for _, ff, uu, hh in self.stack:
            f = max(f, ff) if f and ff else (ff or f)
            u = min(u, uu) if u and uu else (uu or u)
            h = h or hh
        return f, u, h

    def _brk(self):
        self.runs.append(["\n", None, None, False])

    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS:
            self.skip += 1
            return
        if tag in BLOCK:
            self._brk()
        if tag in VOID:
            return
        a = dict(attrs)
        f, u = a.get("data-from"), a.get("data-until")
        if a.get("data-iso") and "cal-i" in (a.get("class") or "").split():
            u = a["data-iso"]  # a calendar row: static/t/cal-page.js hides it after its day unless "show past" is ticked
        self.stack.append((tag, f, u, "hidden" in a and not f and not u))

    def handle_endtag(self, tag):
        if tag in SKIP_TAGS:
            self.skip = max(0, self.skip - 1)
            return
        if tag in BLOCK:
            self._brk()
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self.skip or not data.strip():
            return
        f, u, h = self._state()
        self.runs.append([data, f, u, h])

    def clauses(self):
        """(clause text, from, until, hidden): runs inside one block joined, then split into clauses. A clause takes
        the narrowest window of the runs in it."""
        out, cur = [], []

        def flush():
            if not cur:
                return
            text = "".join(r[0] for r in cur)
            pos = 0
            spans = []
            for r in cur:
                spans.append((pos, pos + len(r[0]), r))
                pos += len(r[0])
            idx = 0
            for part in CLAUSE.split(text):
                start = text.find(part, idx)
                end = start + len(part)
                idx = end
                if not part.strip():
                    continue
                fs = [r[1] for a, b, r in spans if a < end and b > start and r[1]]
                us = [r[2] for a, b, r in spans if a < end and b > start and r[2]]
                hs = any(r[3] for a, b, r in spans if a < end and b > start)
                out.append((part.strip(), max(fs) if fs else None, min(us) if us else None, hs))
            cur.clear()

        for r in self.runs:
            if r[0] == "\n":
                flush()
            else:
                cur.append(r)
        flush()
        return out


def shown(f, u, h, day):
    if h:
        return False
    iso = day.isoformat()
    return (f is None or f <= iso) and (u is None or iso <= u)


def pages():
    for root, dirs, files in os.walk(SITE):
        dirs[:] = sorted(d for d in dirs if d not in ("_src", ".git") and not d.startswith("."))
        for fn in sorted(files):
            if fn.endswith(".html"):
                yield os.path.relpath(os.path.join(root, fn), SITE)


def scripts():
    for sub in ("static", os.path.join("static", "t")):
        d = os.path.join(SRC, sub)
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".js") and fn != "tax.js":
                yield os.path.join("_src", sub, fn)


def script_clauses(path):
    with open(os.path.join(SITE, path), encoding="utf-8") as fh:
        src = fh.read()
    # String literals only, joined where a sentence is built with +.
    lits = re.findall(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'', src)
    text = "\n".join(a or b for a, b in lits)
    text = re.sub(r"<[^>]+>", " ", text)
    return [(c.strip(), None, None, False) for c in CLAUSE.split(text) if c.strip()]


def scan():
    dls = deadlines()
    rows = []
    srcs = [(p, None) for p in pages()] + [(s, "js") for s in scripts()]
    for path, kind in srcs:
        if kind == "js":
            cl = script_clauses(path)
        else:
            pg = Page()
            with open(os.path.join(SITE, path), encoding="utf-8") as fh:
                # a card's "Added <date>" (build.py) is a publish date, never a deadline
                pg.feed(re.sub(r"<i>Added <time [^>]*>[^<]*</time></i>", "", fh.read()))
            cl = pg.clauses()
        for clause, f, u, h in cl:
            for d in dates_in(clause):
                hit = nearest(clause, d, dls)
                if not hit:
                    continue
                _, name, allowed, rule = hit
                ok_dm = (d[2], d[3]) in allowed
                ok_y = year_ok(rule, d, clause)
                rows.append(dict(path=path, js=kind == "js", deadline=name, date=d[5], day=d[2], month=d[3],
                                 year=d[4], ok=ok_dm and ok_y, why="" if ok_dm else "day", whyy="" if ok_y else "year",
                                 clause=clause, f=f, u=u, h=h))
    return rows


def _strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from _strings(v)
    elif isinstance(x, (list, tuple)):
        for v in x:
            yield from _strings(v)


def stale_rows():
    """What the build already lints on its last day: {(slug, last day)} of build.STALE_TEXT, and {last day: [text]}
    of the breaks and state rows with an "ends" field (they also get a note shown from the next day, build.py
    end_note())."""
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        import build
    rows = {(r[0], r[2]) for r in build.STALE_TEXT}
    ends = collections.defaultdict(list)
    for b in build.BR:
        if b.get("ends"):
            ends[b["ends"]] += [" ".join(t.split()) for t in _strings(b)]
    for st in build.S.values():
        for r in st.get("rows", []):
            if r.get("ends"):
                ends[r["ends"]] += [" ".join(t.split()) for t in _strings(r)]
    return rows, ends


def passed_rows(rows):
    """Rows shown at a simulated date after the deadline they name, with no past wording, and no STALE_TEXT row
    for the page on that very day (those the build lints)."""
    stale, ends = stale_rows()
    out = []
    for r in rows:
        if r["js"] or r["year"] is None:
            continue
        try:
            when = dt.date(r["year"], r["month"], r["day"])
        except ValueError:
            continue
        if PAST.search(r["clause"]):
            continue
        parts = r["path"].split(os.sep)[:-1] or ["home"]
        flat = " ".join(r["clause"].split())
        if any((p, when.isoformat()) in stale for p in parts) or any(flat in t for t in ends.get(when.isoformat(), [])):
            r["linted"] = True
            continue
        for day in SIM_DATES:
            if when < day and shown(r["f"], r["u"], r["h"], day):
                out.append(dict(r, sim=day.isoformat()))
                break
    return out


def main():
    rows = scan()
    bad_date = [r for r in rows if not r["ok"]]
    bad_pass = passed_rows(rows)
    if "--list" in sys.argv:
        for r in rows:
            print("%-4s %-16s %-14s %-40s %s" % ("ok" if r["ok"] else "BAD", r["deadline"], r["date"], r["path"][:40],
                                                r["clause"][:110]))
    with open(OK_FILE, encoding="utf-8") as fh:
        ok = json.load(fh)
    used = collections.Counter()
    problems = []
    for e in ok:
        if not e.get("reason", "").strip():
            problems.append("allowlist entry %s / %s / %r has no reason" % (e["deadline"], e["date"], e["context"]))

    def listed(check, r):
        for i, e in enumerate(ok):
            if e["check"] == check and e["deadline"] == r["deadline"] and e["date"] == r["date"] \
                    and e["context"] in r["clause"]:
                used[i] += 1
                return True
        return False

    fails = collections.OrderedDict()
    for r in bad_date:
        if not listed("date", r):
            fails.setdefault(("date", r["deadline"], r["date"], r["clause"]), []).append(r["path"])
    for r in bad_pass:
        if not listed("passed", r):
            fails.setdefault(("passed", r["deadline"], r["date"], r["clause"], r["sim"]), []).append(r["path"])
    if "--draft" in sys.argv:
        seen, out = set(), []
        for k in fails:
            key = k[:3] + (k[3][:70],)
            if key in seen:
                continue
            seen.add(key)
            out.append({"check": k[0], "deadline": k[1], "date": k[2], "context": k[3][:70], "reason": ""})
        print(json.dumps(out, indent=1, ensure_ascii=False))
        return
    for k, paths in fails.items():
        if k[0] == "date":
            problems.append("%s: %s tied to %s is not a day that deadline falls on%s (%d page(s): %s)\n      %s"
                            % (k[0], k[2], k[1], "", len(paths), ", ".join(sorted(set(paths))[:3]), k[3][:160]))
        else:
            problems.append("passed: %s (%s) is shown on %s without past wording (%d page(s): %s)\n      %s"
                            % (k[2], k[1], k[4], len(paths), ", ".join(sorted(set(paths))[:3]), k[3][:160]))
    for i, e in enumerate(ok):
        if not used[i]:
            problems.append("allowlist entry %s / %s / %s / %r matches nothing; remove it"
                            % (e["check"], e["deadline"], e["date"], e["context"]))
    per = collections.Counter(r["deadline"] for r in rows)
    print("%d dates tied to a deadline (%s); %d wrong-day/year, %d passed-and-shown at %s; %d allowlist entries"
          % (len(rows), ", ".join("%s %d" % kv for kv in per.most_common()), len(bad_date), len(bad_pass),
             "/".join(d.isoformat() for d in SIM_DATES), len(ok)))
    if problems:
        print("\nFAIL deadline_text:\n  " + "\n  ".join(problems))
        print("Fix the date (config.DEADLINES / tools/tax_calendar.py are the source), mark the text with "
              "data-until / data-from or past wording, or add it to tests/deadline_text_ok.json with a reason.")
        sys.exit(1)
    print("PASS deadline_text")


if __name__ == "__main__":
    main()
