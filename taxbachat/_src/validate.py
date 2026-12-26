"""Check data files against the schema in config.py.

    python3 validate.py              # all data modules
    python3 validate.py salary more  # only these modules
"""
import importlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import config as C  # noqa: E402

BREAK_MODULES = ["salary", "savings", "basics", "health_family", "home_invest", "business", "more", "extra"]
REQUIRED = ["slug", "name", "short", "line", "topic", "kind", "by", "regime", "upto", "basis",
            "dl", "who", "old", "new", "src", "steps", "need", "watch"]
ALLOWED = set(REQUIRED) | {"lede", "rate", "newflag", "changed", "status", "refs", "checked", "ends", "ended_text", "ended_link", "meta", "seo_meta"}


def load(names):
    out = []
    for n in names:
        p = HERE / "data" / f"{n}.py"
        if not p.exists():
            continue
        m = importlib.import_module(f"data.{n}")
        for b in m.B:
            out.append((n, b))
    return out


def check_breaks(items):
    errs = []
    seen = {}
    for mod, b in items:
        s = b.get("slug", "?")
        where = f"{mod}:{s}"
        for k in REQUIRED:
            if k not in b:
                errs.append(f"{where}: missing {k}")
        for k in b:
            if k not in ALLOWED:
                errs.append(f"{where}: unknown key {k}")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", s):
            errs.append(f"{where}: bad slug")
        if "meta" in b and not (70 <= len(b["meta"]) <= 160 and b["meta"].endswith(".")):
            errs.append(f"{where}: meta (the search description) must be 70 to 160 characters ending in a full stop")
        if "seo_meta" in b and not (70 <= len(b["seo_meta"]) <= 160 and b["seo_meta"].endswith(".")):  # seo-titles-data
            errs.append(f"{where}: seo_meta (the English page's shorter description) must be 70 to 160 characters ending in a full stop")
        if s in seen:
            errs.append(f"{where}: duplicate slug (also in {seen[s]})")
        seen[s] = mod
        if b.get("topic") not in C.TOPICS:
            errs.append(f"{where}: bad topic {b.get('topic')}")
        if b.get("kind") not in C.KINDS:
            errs.append(f"{where}: bad kind {b.get('kind')}")
        if b.get("by") not in C.BY:
            errs.append(f"{where}: bad by {b.get('by')}")
        if b.get("regime") not in C.REGIMES:
            errs.append(f"{where}: bad regime {b.get('regime')}")
        if b.get("dl") not in list(C.DEADLINES) + [""]:
            errs.append(f"{where}: bad dl {b.get('dl')}")
        if b.get("src") not in C.SOURCES:
            errs.append(f"{where}: bad src {b.get('src')}")
        for w in b.get("who", []):
            if w not in C.WHO:
                errs.append(f"{where}: bad who {w}")
        if not b.get("who"):
            errs.append(f"{where}: empty who")
        if not isinstance(b.get("upto"), int) or b["upto"] < 0:
            errs.append(f"{where}: upto must be a non-negative int")
        if b.get("upto") and not b.get("basis"):
            errs.append(f"{where}: upto without basis")
        if len(b.get("line", "")) > 300:
            errs.append(f"{where}: line is {len(b['line'])} chars (max 300)")
        if len(b.get("short", "")) > 44:
            errs.append(f"{where}: short is too long")
        st = b.get("steps", [])
        if not (2 <= len(st) <= 6) or not all(isinstance(x, tuple) and len(x) == 2 for x in st):
            errs.append(f"{where}: steps must be 2-6 (title, detail) tuples")
        if not (1 <= len(b.get("need", [])) <= 4):
            errs.append(f"{where}: need must have 1-4 items")
        if not (1 <= len(b.get("watch", [])) <= 4):
            errs.append(f"{where}: watch must have 1-4 items")
        if b.get("newflag") and not b.get("changed"):
            errs.append(f"{where}: newflag without changed")
        if b.get("status", "open") not in ("open", "ended"):
            errs.append(f"{where}: bad status")
        # refs: the official pages that back it up, [(name, https url)]; checked: the day they were last read
        refs = b.get("refs", [])
        if not isinstance(refs, list) or not all(isinstance(r, tuple) and len(r) == 2 and str(r[1]).startswith("https://")
                                                 for r in refs):
            errs.append(f"{where}: refs must be a list of (name, https link) tuples")
        if b.get("checked") and not re.fullmatch(r"20\d\d-\d\d-\d\d", b["checked"]):
            errs.append(f"{where}: checked must be YYYY-MM-DD")
        if refs and not b.get("checked"):
            errs.append(f"{where}: refs without checked")
        for k in ("line", "name", "lede", "basis", "changed"):
            v = b.get(k) or ""
            if "$" in v or "Rs." in v or "INR" in v:
                errs.append(f"{where}: use ₹ in {k}")
    return errs


def check_states():
    errs = []
    p = HERE / "data" / "states.py"
    if not p.exists():
        return errs
    m = importlib.import_module("data.states")
    for code in C.STATES:
        if code not in m.S:
            errs.append(f"states: missing {code}")
    for code, st in m.S.items():
        if code not in C.STATES:
            errs.append(f"states: unknown code {code}")
        for k in st:
            if k not in ("summary", "rows", "notes"):
                errs.append(f"states:{code}: unknown key {k}")
        for r in st.get("rows", []):
            for k in ("name", "line", "kind"):
                if not r.get(k):
                    errs.append(f"states:{code}: row missing {k}")
            if r.get("dl", "") not in list(C.DEADLINES) + [""]:
                errs.append(f"states:{code}: bad dl")
    return errs


def check_myths():
    errs = []
    p = HERE / "data" / "myths.py"
    if not p.exists():
        return errs
    m = importlib.import_module("data.myths")
    for i, x in enumerate(m.M):
        for k in ("claim", "truth", "law"):
            if not x.get(k):
                errs.append(f"myths[{i}]: missing {k}")
    return errs


if __name__ == "__main__":
    names = sys.argv[1:] or BREAK_MODULES
    items = load([n for n in names if n in BREAK_MODULES])
    errs = check_breaks(items)
    if not sys.argv[1:] or "states" in names:
        errs += check_states()
    if not sys.argv[1:] or "myths" in names:
        errs += check_myths()
    # cross-check state notes point at real slugs when all breaks are loaded
    if not sys.argv[1:]:
        slugs = {b["slug"] for _, b in items}
        try:
            m = importlib.import_module("data.states")
            for code, st in m.S.items():
                for s in st.get("notes", {}):
                    if s not in slugs:
                        errs.append(f"states:{code}: note for unknown slug {s}")
        except ModuleNotFoundError:
            pass
    if not sys.argv[1:] and (HERE.parent / "sitemap.xml").exists():   # SEO checks run on the built site
        sys.path.insert(0, str(HERE / "tests"))
        import seo_check
        errs += ["seo: " + e for e in seo_check.check()[0]]
    print(f"{len(items)} breaks checked")
    for e in errs:
        print("ERR", e)
    sys.exit(1 if errs else 0)
