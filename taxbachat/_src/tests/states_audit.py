"""Every state row in data/states.py carries its sources, when it was checked, and an end date if it is time-limited.

    python3 taxbachat/_src/tests/states_audit.py          (run by tests/all.py; reads the built site, run build.py first)
    python3 taxbachat/_src/tests/states_audit.py --draft  print allowlist entries for the current gaps (merge by hand)

For each row of S in data/states.py (key "CODE: row name"):
  - source:  refs, a list of (title, url) with an http(s) url;
  - checked: a YYYY-MM-DD date, not in the future;
  - ends:    a YYYY-MM-DD date on any time-limited row: wording such as "until", "till", "for now", "extended",
             "runs to", "due to end", "limited period", or a year that is not a start ("from April 2026",
             "since 2011", "in 2011", "EV Policy 2025" are starts);
  - figures: a row whose text (name or line) states an amount (₹...) or a percentage (5%, 2 percentage points)
             must have refs.
A gap the owner has to fill (no source to hand, an end date nobody has published) goes in tests/states_audit_ok.json:
{"CODE: row name": {"source"|"checked"|"ends"|"figures": "reason"}}. Every entry is printed as "needs owner".
A gap not in the list fails; a listed gap that is no longer a gap fails too (drop it from the list).

Then the built site: every state and union territory in config.STATES has states/<slug>/index.html, a <loc> in
sitemap.xml and a link in llms.txt, and so does the states/ index.
"""
import datetime
import importlib
import json
import os
import re
import sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_DIR = os.path.dirname(SRC)
sys.path[:0] = [SRC]
import config as C  # noqa: E402

OK_FILE = os.path.join(SRC, "tests", "states_audit_ok.json")
CHECKS = ("source", "checked", "ends", "figures")
TIME_WORDS = re.compile(r"\b(until|till|for now|extended|runs to|due to end|limited period)\b", re.I)
YEAR = re.compile(r"\b(?:19|20)\d\d\b")
START = re.compile(r"\b(from|since|in|policy)\s+(\d{1,2}\s+)?([A-Z][a-z]+\s+)?$", re.I)
FIGURE = re.compile(r"₹\s?\d|\d\s?%|\d\s+percentage points?\b|\b\d[\d,.]*\s+(lakh|crore)\b")
ISO = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def time_limited(text):
    if TIME_WORDS.search(text):
        return True
    return any(not START.search(text[:m.start()]) for m in YEAR.finditer(text))


def is_date(v):
    if not isinstance(v, str) or not ISO.match(v):
        return False
    try:
        datetime.date.fromisoformat(v)
        return True
    except ValueError:
        return False


def row_gaps(r, today):
    """(check, detail) for each gap in one row."""
    out = []
    text = r.get("name", "") + " " + r.get("line", "")
    refs = r.get("refs") or []
    good = [x for x in refs if isinstance(x, (list, tuple)) and len(x) == 2 and str(x[1]).startswith(("http://", "https://"))]
    if len(good) != len(refs):
        out.append(("source", "refs must be (title, url) pairs with an http(s) url"))
    elif not good:
        out.append(("source", "no refs"))
    c = r.get("checked")
    if not c:
        out.append(("checked", "no checked date"))
    elif not is_date(c) or c > today:
        out.append(("checked", f"bad checked date {c!r}"))
    if time_limited(r.get("line", "")):
        e = r.get("ends")
        if not e:
            out.append(("ends", "time-limited wording but no ends date"))
        elif not is_date(e):
            out.append(("ends", f"bad ends date {e!r}"))
    elif r.get("ends") and not is_date(r["ends"]):
        out.append(("ends", f"bad ends date {r['ends']!r}"))
    if FIGURE.search(text) and not good:
        out.append(("figures", "states an amount or percentage with no source on the row"))
    return out


def audit_rows(today):
    S = importlib.import_module("data.states").S
    gaps, seen = {}, set()
    for code in sorted(S):
        for r in S[code].get("rows", []):
            key = f"{code}: {r.get('name', '')}"
            if key in seen:
                gaps.setdefault(key, []).append(("source", "duplicate row name in this state; the allowlist can't tell them apart"))
            seen.add(key)
            for g in row_gaps(r, today):
                gaps.setdefault(key, []).append(g)
    return gaps


def audit_site():
    errs = []
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import sitemaps
        sm = sitemaps.text(SITE_DIR)
        llms = open(os.path.join(SITE_DIR, "llms-full.txt"), encoding="utf-8").read()  # the full map (seo-links T3)
    except OSError as e:
        return [f"site not built ({e}); run python3 build.py first"]
    pages = [("states/", "the states index")] + [(f"states/{slug(n)}/", n) for n in C.STATES.values()]
    for path, label in pages:
        if not os.path.isfile(os.path.join(SITE_DIR, path, "index.html")):
            errs.append(f"{label}: {path}index.html not built")
        url = f"{C.SITE}/{path}"
        if f"<loc>{url}</loc>" not in sm:
            errs.append(f"{label}: {url} not in sitemap.xml")
        if f"({url})" not in llms:
            errs.append(f"{label}: {url} not in llms-full.txt")
    return errs


def main():
    today = os.environ.get("TB_TODAY") or datetime.date.today().isoformat()
    gaps = audit_rows(today)
    if "--draft" in sys.argv:
        print(json.dumps({k: {c: "TODO reason" for c, _ in v} for k, v in gaps.items()}, indent=2, ensure_ascii=False))
        return 0
    ok = json.load(open(OK_FILE, encoding="utf-8")) if os.path.exists(OK_FILE) else {}
    errs, owner = [], []
    for key, lst in gaps.items():
        for check, detail in lst:
            reason = ok.get(key, {}).get(check)
            if reason:
                owner.append(f"needs owner: {key} [{check}] {reason}")
            else:
                errs.append(f"{key} [{check}]: {detail}")
    for key, checks in ok.items():
        for check in checks:
            if check not in CHECKS:
                errs.append(f"states_audit_ok.json: {key}: unknown check {check!r}")
            elif check not in {c for c, _ in gaps.get(key, [])}:
                errs.append(f"states_audit_ok.json: {key} [{check}] is no longer a gap; drop it from the list")
            elif not str(checks[check]).strip():
                errs.append(f"states_audit_ok.json: {key} [{check}] needs a reason")
    errs += audit_site()
    rows = sum(len(v.get("rows", [])) for v in importlib.import_module("data.states").S.values())
    keys = {o.split(" [")[0] for o in owner}
    print("\n".join(owner))
    print(f"{rows} state rows; {len(keys)} rows ({len(owner)} gaps) need the owner; {len(C.STATES)} state pages checked")
    if errs:
        print("FAIL\n  " + "\n  ".join(errs))
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
