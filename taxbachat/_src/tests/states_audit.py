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
sitemap.xml and a link in llms.txt, and so does the states/ index. And no two state pages are near-duplicates: the
Jaccard similarity of the 5-word shingles of their <main> text is under 0.5 for every pair (seo-tech T6).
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


# ---- BEGIN seo-tech T6: state pages must not be near-duplicates
SHINGLE, MAX_SIM = 5, 0.5


def page_words(path):
    """The words of a page's <main>, lower case, without tags, scripts or styles."""
    import html as _html
    h = open(path, encoding="utf-8").read()
    m = re.search(r"<main\b.*?</main>", h, re.S)
    h = re.sub(r"<(script|style)\b.*?</\1>", " ", m.group(0) if m else h, flags=re.S)
    return re.findall(r"[\w₹%’'.,-]+", _html.unescape(re.sub(r"<[^>]+>", " ", h)).lower())


def shingles(words, k=SHINGLE):
    return {tuple(words[i:i + k]) for i in range(len(words) - k + 1)}


def audit_similarity():
    """(errors, the most similar pair) over every pair of built state pages."""
    sh = {}
    for n in C.STATES.values():
        p = os.path.join(SITE_DIR, "states", slug(n), "index.html")
        if os.path.isfile(p):
            sh[n] = shingles(page_words(p))
    errs, top = [], (0.0, "", "")
    names = sorted(sh)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            u = sh[a] | sh[b]
            j = len(sh[a] & sh[b]) / len(u) if u else 1.0
            top = max(top, (j, a, b))
            if j >= MAX_SIM:
                errs.append(f"state pages {a} and {b} are near-duplicates: 5-word-shingle similarity {j:.2f} (must be under {MAX_SIM})")
    return errs, top
# ---- END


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
    sim_errs, top = audit_similarity()   # seo-tech T6
    errs += sim_errs
    print(f"state pages: most similar pair {top[1]} / {top[2]} at {top[0]:.2f} (limit {MAX_SIM})")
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
