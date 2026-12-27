"""Every break and every calculator cites official sources, checked recently, with the 2025 Act's section numbers.

    python3 taxbachat/_src/tests/break_sources.py          (run by tests/all.py; no build needed, imports build.py)
    python3 taxbachat/_src/tests/break_sources.py --list   every source, page by page, with its host
    python3 taxbachat/_src/tests/break_sources.py --draft  print allowlist entries for the current gaps (merge by hand)

A break (the B lists in data/*.py) cites its sources in "refs", a list of (title, url), and the day they were last
read in "checked"; a calculator (tools/*.py, through build.TOOLS) has "sources" and "verified". For each page:
  - source:   a break has at least one ref (build.py already makes a calculator have sources);
  - checked:  "checked" (a break) or "verified" (a calculator) is a real YYYY-MM-DD date, not after today and not
              more than MAX_AGE days before today (TB_TODAY, set by all.py --date, moves "today" for the age check;
              "not after" is always against the real date, so a pinned past date doesn't fail every page);
  - host:     every url is https on a host in OFFICIAL (or a subdomain of one). A url anywhere else (a commentary
              site, a copy of a Gazette text, a software licence page) needs an entry with a reason;
  - new:      a break whose "old" gives a section of the 1961 Act has the 2025 Act's number in "new" (a section or
              a Schedule, not only a rule), and every part of "new" is well formed (a section up to LAST_SECTION,
              "Sch. III", "Rule 280"). GST, Finance Act and omitted sections are left out, as build.law_kind does;
  - title:    a source whose title names an old-Act section ("80C", "10(10AA)", "234B", "the 1961 Act") names the
              2025 number too, or another source on the same page does;
  - dup:      no url twice on one page (two sections of one Act PDF, or two pages of one site home, need an entry);
  - gazette:  a title that cites a "Gazette page" gives the page as a number (page 124, pages 217 to 218), from 1 to
              MAX_PAGE.
Gaps the owner has to fill go in tests/break_sources_ok.json: {"break:<slug>" or "tool:<slug>": {check: reason}},
and {"url:<url>": {"host": reason}} for an unofficial url, which then passes on every page that cites it. A gap not in
the list fails; a listed gap that is no longer a gap fails too (drop it from the list), and every entry needs a reason.
"""
import collections
import contextlib
import datetime
import importlib
import io
import json
import os
import re
import sys
import urllib.parse

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [SRC]

OK_FILE = os.path.join(SRC, "tests", "break_sources_ok.json")
CHECKS = ("source", "checked", "host", "new", "title", "dup", "gazette")
MAX_AGE = 365   # days: a page whose sources were last read more than a year ago fails
WARN_AGE = 180  # days: counted and reported, not failed
LAST_SECTION = 536  # the Income-tax Act, 2025 ends at section 536 (repeal of the 1961 Act)
MAX_PAGE = 999

# Official hosts: the host itself or any subdomain of it (www., wm., taxinformation., tutorial. ...).
OFFICIAL = {
    # Income tax: the department, the e-filing portal, the Gazette and the statute book
    "incometax.gov.in", "incometaxindia.gov.in", "egazette.gov.in", "indiacode.nic.in", "indiacode.gov.in",
    # Finance ministry, Budget documents and press releases
    "indiabudget.gov.in", "dea.gov.in", "finmin.gov.in", "pib.gov.in",
    # Regulators and scheme operators
    "rbi.org.in", "dicgc.org.in", "sebi.gov.in", "irdai.gov.in", "pfrda.org.in", "npstrust.org.in",
    "nsiindia.gov.in", "indiapost.gov.in", "epfindia.gov.in", "labour.gov.in", "startupindia.gov.in",
    # GST: CBIC, the GST portal and the GST Council
    "cbic.gov.in", "cbic-gst.gov.in", "gst.gov.in", "gstcouncil.gov.in", "ewaybillgst.gov.in",
    # State and city governments (professional tax, state GST, property tax)
    "mahagst.gov.in", "ctax.kar.nic.in", "wbcomtax.gov.in", "commercialtax.gujarat.gov.in",
    "chennaicorporation.gov.in",
    "indiacode.gov.in",  # round-85: India Code moved here; indiacode.nic.in redirects to it (seen 27 Dec 2026)
}

ISO = re.compile(r"\d{4}-\d{2}-\d{2}")
# A section of the 1961 Act, written the old way: a letter suffix or a clause of section 10, or a named old section.
OLD_SEC = re.compile(
    r"(?<!Form )(?<!Forms )(?<![\w(/-])(?:80(?:-I)?[A-Z]{1,5}(?:\(\w+\))*|10\(\d+[A-Z]*\)(?:\(\w+\))*|24\(b\)|87A"
    r"|5[04](?:[A-Z]{1,3})|44A[A-Z]{1,3}|43B(?:\(\w\))?|234[A-F]|244A|115B[A-Z]{1,3}|11[12]A|194[A-Z]{1,3}"
    r"|269S[ST]|139\(\d+[A-Z]?\)|119\(2\)\(b\))(?![\w])|\b1961\b")
# The 2025 Act's numbering in a title: a plain section number, "now 393", a Schedule, or the Act itself named.
NEW_SEC = re.compile(r"\bsections? \d{1,3}(?![\dA-Z])|\bnow \d{1,3}\b|\bto \d{1,3}\b|Schedule [IVX]+\b"
                     r"|Income-tax Act,? 2025|2025 Act|\bis section \d{1,3}\b")
GAZ_PAGE = re.compile(r"Gazette (pages?)\b\s*([^)]*)", re.I)
PAGE_NUMS = re.compile(r"^(\d{1,3})(?:\s*(?:to|-|–|and)\s*(\d{1,3}))?\b")
NEW_PART = re.compile(r"\d{1,3}(?:-\d{1,3})?(?:\(\w+\))*|Sch\. [IVXL]+(?:\(\w+\))*(?: \(Sl\. [\w.]+\))?"
                      r"|Rules? \d{1,3}")


def breaks():
    """[(module, break)] for every data module with a B list."""
    out = []
    for f in sorted(os.listdir(os.path.join(SRC, "data"))):
        if f.endswith(".py") and not f.startswith("_"):
            mod = importlib.import_module("data." + f[:-3])
            out += [(f, b) for b in getattr(mod, "B", [])]
    return out


def tools():
    with contextlib.redirect_stdout(io.StringIO()):
        import build
    return build.TOOLS


def official(host):
    return any(host == h or host.endswith("." + h) for h in OFFICIAL)


def law_kind(b):
    """As build.law_kind: only "sec" breaks need a 2025 section number."""
    o = b.get("old", "")
    if o.startswith(("CGST", "IGST", "SGST")):
        return "gst"
    if o.startswith("Finance Act"):
        return "finance"
    if not o:
        return "none"
    if "omitted" in o:
        return "omitted"
    return "sec"


def check_new(b):
    """Problems with "old"/"new", or []."""
    out = []
    o, n = b.get("old", "").strip(), b.get("new", "").strip()
    parts = [p.strip() for p in n.split(",") if p.strip()]
    for p in parts:
        if not NEW_PART.fullmatch(p):
            out.append("new %r: %r is not a section, Schedule or rule" % (n, p))
        m = re.match(r"(\d+)(?:-(\d+))?", p)
        for num in (m.groups() if m else ()):
            if num and int(num) > LAST_SECTION:
                out.append("new %r: section %s is past %d, the last section of the 2025 Act" % (n, num, LAST_SECTION))
    if law_kind(b) == "sec":
        has_sec = any(re.match(r"\d|Sch\.", p) for p in parts)
        old_sec = any(re.match(r"\d", p.strip()) for p in o.split(","))
        if not parts:
            out.append("old %r is given but new is empty" % o)
        elif old_sec and not has_sec:
            out.append("old %r is a section but new %r has no section or Schedule of the 2025 Act" % (o, n))
    return out


def date_problems(d, today, real_today):
    if not d:
        return "no date"
    if not ISO.fullmatch(d):
        return "%r is not YYYY-MM-DD" % d
    try:
        day = datetime.date.fromisoformat(d)
    except ValueError:
        return "%r is not a real date" % d
    if day > real_today:
        return "%s is in the future" % d
    if (today - day).days > MAX_AGE:
        return "%s is %d days old (more than %d): read the sources again" % (d, (today - day).days, MAX_AGE)
    return None


def audit(today, real_today):
    """({key: [(check, detail)]}, {url: [key]} of unofficial urls, stats)."""
    gaps = collections.defaultdict(list)
    offsite = collections.defaultdict(list)
    st = collections.Counter()
    pages = [("break:" + b["slug"], b.get("refs", []), b.get("checked"), b) for _, b in breaks()]
    pages += [("tool:" + t["slug"], t["sources"], t["verified"], None) for t in tools()]
    for key, refs, when, b in pages:
        st["break" if b else "tool"] += 1
        st["refs"] += len(refs)
        if b is not None and not refs:
            gaps[key].append(("source", "no refs: cite at least one source"))
        p = date_problems(when, today, real_today)
        if p:
            gaps[key].append(("checked", p))
        elif (today - datetime.date.fromisoformat(when)).days > WARN_AGE:
            st["older"] += 1
        if b is not None:
            for p in check_new(b):
                gaps[key].append(("new", p))
        urls = collections.Counter(u for _, u in refs)
        for u, c in urls.items():
            if c > 1:
                gaps[key].append(("dup", "%s cited %d times" % (u, c)))
        has_new = any(NEW_SEC.search(t) for t, _ in refs)
        for t, u in refs:
            pu = urllib.parse.urlparse(u)
            if pu.scheme != "https":
                gaps[key].append(("host", "%s is not https" % u))
            elif not official(pu.hostname or ""):
                offsite[u].append(key)
            if "egazette.gov.in" in u:
                st["gazette"] += 1
                if re.search(r"\bsections? \d", t) and not GAZ_PAGE.search(t):
                    st["gazette_no_page"] += 1
            for m in GAZ_PAGE.finditer(t):
                nums = PAGE_NUMS.match(m.group(2).strip())
                bad = not nums or any(x and not 1 <= int(x) <= MAX_PAGE for x in nums.groups())
                if not bad and nums.group(2) and int(nums.group(2)) < int(nums.group(1)):
                    bad = True
                if bad:
                    gaps[key].append(("gazette", "%r: give the Gazette page as a number" % t[:100]))
            if OLD_SEC.search(t) and not NEW_SEC.search(t):
                st["title_old_only"] += 1
                if not has_new:
                    gaps[key].append(("title", "%r names an old-Act section and no source on the page gives "
                                               "the 2025 number" % t[:100]))
    return gaps, offsite, st


def main():
    real_today = datetime.date.today()
    today = datetime.date.fromisoformat(os.environ["TB_TODAY"]) if os.environ.get("TB_TODAY") else real_today
    gaps, offsite, st = audit(today, real_today)
    if "--list" in sys.argv:
        for _, b in breaks():
            for t, u in b.get("refs", []):
                print("%-45s %-28s %s" % (b["slug"][:45], urllib.parse.urlparse(u).hostname, t[:90]))
        for t in tools():
            for n, u in t["sources"]:
                print("%-45s %-28s %s" % ("tool:" + t["slug"][:40], urllib.parse.urlparse(u).hostname, n[:90]))
    if "--draft" in sys.argv:
        d = {k: {c: "TODO reason" for c, _ in v} for k, v in sorted(gaps.items())}
        d.update({"url:" + u: {"host": "TODO reason"} for u in sorted(offsite)})
        print(json.dumps(d, indent=1, ensure_ascii=False))
        return 0
    ok = json.load(open(OK_FILE, encoding="utf-8")) if os.path.exists(OK_FILE) else {}
    errs, owner = [], collections.Counter()
    for key, lst in sorted(gaps.items()):
        for check, detail in lst:
            if str(ok.get(key, {}).get(check, "")).strip():
                owner[check] += 1
            else:
                errs.append("%s [%s]: %s" % (key, check, detail))
    for u, keys in sorted(offsite.items()):
        if str(ok.get("url:" + u, {}).get("host", "")).strip():
            owner["host"] += len(keys)
        else:
            errs.append("%s: %s is not on an official host (cited by %s)" % (keys[0], u, ", ".join(sorted(keys))))
    for key, checks in sorted(ok.items()):
        for check, reason in checks.items():
            if check not in CHECKS:
                errs.append("break_sources_ok.json: %s: unknown check %r" % (key, check))
            elif not str(reason).strip() or "TODO" in str(reason):
                errs.append("break_sources_ok.json: %s [%s] needs a reason" % (key, check))
            elif key.startswith("url:"):
                if check != "host" or key[4:] not in offsite:
                    errs.append("break_sources_ok.json: %s is no longer cited off an official host; drop it" % key)
            elif check not in {c for c, _ in gaps.get(key, [])}:
                errs.append("break_sources_ok.json: %s [%s] is no longer a gap; drop it from the list" % (key, check))
    print("%d breaks and %d calculators, %d sources; %d unofficial urls (%d citations) listed; "
          "%d pages last checked more than %d days ago (fail at %d); %d Gazette sources, %d naming a section "
          "with no page; %d titles name an old section only; listed gaps: %s"
          % (st["break"], st["tool"], st["refs"], len(offsite), owner["host"], st["older"], WARN_AGE, MAX_AGE,
             st["gazette"], st["gazette_no_page"], st["title_old_only"],
             ", ".join("%s %d" % kv for kv in sorted(owner.items()) if kv[0] != "host") or "none"))
    if errs:
        print("\nFAIL break_sources:\n  " + "\n  ".join(errs))
        print("Fix the source in data/*.py or tools/*.py, or add the gap to tests/break_sources_ok.json "
              "with a reason.")
        return 1
    print("PASS break_sources")
    return 0


if __name__ == "__main__":
    sys.exit(main())
