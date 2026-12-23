"""Right-to-left pages (Urdu, Sindhi, Kashmiri) mirror by themselves only if the CSS says start and end, not left and
right. Fails on a physical left/right declaration that is not in the allowlist:
  margin-left/right, padding-left/right, border-left/right(-color|-width|-style), border-*-left/right-radius,
  left:/right: (use inset-inline-start/end), text-align:left/right (use start/end), float/clear:left/right.

Checked: every stylesheet in static/ and static/skins/ (no allowlist: these are all logical now), and the CSS written
inside build.py, tools/**/*.py and static/**/*.js (inline <style> blocks and style attributes), where what was there
when this test was added is listed in tests/css_logical_ok.json as {"file|declaration": count}. A count over the
listed one fails; under it prints FIXED? (lower the count or drop the entry).
    python3 taxbachat/_src/tests/css_logical.py            --update rewrites css_logical_ok.json from the files"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

SRC = Path(__file__).resolve().parents[1]
OK = Path(__file__).with_name("css_logical_ok.json")
PROP = (r"(?:(?:margin|padding)-(?:left|right)|border-(?:left|right)(?:-(?:color|width|style))?"
        r"|border-(?:top|bottom)-(?:left|right)-radius|left|right)")
# A declaration: the property after {, ; or the opening quote of a style attribute (so "margin-left" inside a selector
# or a value such as "transition: left" is not one).
DECL = re.compile(r"(?:(?<=[{;\"'])|(?<=[{;]\s))\s*(" + PROP + r")\s*:\s*([^;}\"'<>\n,]{0,40})")
VAL = re.compile(r"\b(text-align|float|clear)\s*:\s*(left|right)\b")


def found(text):
    out = [f"{m.group(1)}:{m.group(2).strip()}" for m in DECL.finditer(text)]
    out += [f"{m.group(1)}:{m.group(2)}" for m in VAL.finditer(text)]
    return out


def files():
    sheets = sorted((SRC / "static").glob("*.css")) + sorted((SRC / "static" / "skins").glob("*.css"))
    inline = [SRC / "build.py"] + sorted((SRC / "tools").rglob("*.py")) + sorted((SRC / "static").rglob("*.js"))
    inline = [f for f in inline if "vendor" not in f.parts and "__pycache__" not in f.parts]
    return sheets, inline


def main():
    sheets, inline = files()
    errs = []
    for f in sheets:
        for d in found(f.read_text("utf-8")):
            errs.append(f"{f.relative_to(SRC)}: {d} (use the logical property: inline-start/end, start/end)")
    cur = Counter()
    for f in inline:
        t = f.read_text("utf-8")
        for d in found(t):
            cur[f"{f.relative_to(SRC).as_posix()}|{d}"] += 1
    if "--update" in sys.argv:
        OK.write_text(json.dumps(dict(sorted(cur.items())), indent=1, ensure_ascii=False) + "\n", "utf-8")
        print(f"wrote {OK.name}: {len(cur)} entries, {sum(cur.values())} declarations")
        return 0
    ok = json.loads(OK.read_text("utf-8")) if OK.exists() else {}
    for k, n in sorted(cur.items()):
        if n > ok.get(k, 0):
            f, d = k.split("|", 1)
            errs.append(f"{f}: {d} ({n} here, {ok.get(k, 0)} allowed; use the logical property, or list it in {OK.name})")
    for k, n in sorted(ok.items()):
        if cur.get(k, 0) < n:
            print(f"FIXED? {k}: {cur.get(k, 0)} left of {n} allowed")
    for e in errs:
        print("FAIL " + e)
    print(f"css_logical: {len(sheets)} stylesheets and {len(inline)} files with inline CSS checked, "
          f"{sum(cur.values())} allowlisted physical declarations, {len(errs)} problems")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
