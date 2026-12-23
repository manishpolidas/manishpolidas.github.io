#!/usr/bin/env python3
"""Dated facts that need a look: everything that has ended or ends soon, and every check that has grown old.

    python3 taxbachat/_src/tools/stale_report.py                      # today, India time (or TB_TODAY if set)
    python3 taxbachat/_src/tools/stale_report.py --today 2027-01-01   # as on another day
    python3 taxbachat/_src/tools/stale_report.py --age 90 --soon 30   # the defaults
    python3 taxbachat/_src/tools/stale_report.py --strict             # exit 1 if anything has ended

A report for the maintainer, not a test; build.py's stale_lint() is the 14-day warning in every build. This one looks
further ahead and also lists old checks. Sections:

  ENDED      a last-day date before today: an ends / until / end date, a STALE_TEXT row, config.RATE_QTR, or a
             config.DEADLINES date (the wording around it switches by itself; the date itself needs rolling on);
  ENDS SOON  the same, on or before today + --soon days;
  OLD CHECK  a checked / verified / as-of date more than --age days before today.

Where the dates come from:
  - build.py: STALE_TEXT rows, each break's "ends" and "checked" (data/*.py), each state row's "ends" and "checked"
    (data/states.py), config.RATE_QTR["end"] and config.DEADLINES (importing build.py builds nothing);
  - a line scan of config.py, build.py, tools/**/*.py and static/**/*.js (not data/, which the above covers) for
    checked / CHECKED / verified / VERIFIED / asof (age) and ends / until / next_until / end, data-until="..."
    and until("...") (last day), each as a quoted YYYY-MM-DD.
Dates written in words ("read 18 December 2026") are not found: keep dated facts in one of the forms above."""
import argparse
import contextlib
import datetime
import glob
import io
import os
import re
import sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [SRC, os.path.join(SRC, "tools")]

ISO = r"""["'](20\d\d-\d\d-\d\d)["']"""
AGE_RE = re.compile(r"""\b(checked|CHECKED|verified|VERIFIED|asof|as_of)\b["']?\s*[=:]\s*""" + ISO)
END_RE = re.compile(r"""\b(ends|until|next_until|end)\b["']?\s*[=:]\s*""" + ISO
                    + r"""|data-until=\\?["'](20\d\d-\d\d-\d\d)|\buntil(?:_text)?\(\s*""" + ISO)


def tools(ui):
    """build.py loads every module in tools/ for calculators; this one has none."""
    return []


def india_today():
    if os.environ.get("TB_TODAY"):
        return datetime.date.fromisoformat(os.environ["TB_TODAY"])
    return (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=330)).date()


def where_slug(slug):
    """data/<file>.py:<line> of a break's slug="..." line."""
    for f in sorted(glob.glob(os.path.join(SRC, "data", "*.py"))):
        for n, line in enumerate(open(f, encoding="utf-8"), 1):
            if re.search(r"""slug\s*=\s*["']""" + re.escape(slug) + r"""["']""", line):
                return f"{os.path.relpath(f, SRC)}:{n}"
    return "data/"


def collect():
    """[(kind, iso, where, what)], kind "end" (a last day) or "age" (a checked date)."""
    with contextlib.redirect_stdout(io.StringIO()):  # build.py's import prints notes
        import build
    C = build.C
    out = []
    for slug, what, iso in build.STALE_TEXT:
        out.append(("end", iso, f"build.py STALE_TEXT {slug}", what))
    out.append(("end", C.RATE_QTR["end"], "config.py RATE_QTR", f"small-savings rates for {C.RATE_QTR['label']}"))
    for k, d in C.DEADLINES.items():
        if d.get("iso"):
            out.append(("end", d["iso"], f"config.py DEADLINES {k}", d.get("rail") or d.get("long", "")))
    for b in build.BR:
        if b.get("ends"):
            out.append(("end", b["ends"], where_slug(b["slug"]), f"break {b['slug']}: ends"))
        if b.get("checked"):
            out.append(("age", b["checked"], where_slug(b["slug"]), f"break {b['slug']}: checked"))
    for code, st in build.S.items():
        name = build.state_slug(C.STATES[code])
        for r in st.get("rows", []):
            if r.get("ends"):
                out.append(("end", r["ends"], f"data/states.py {name}", f"state row {r['name']!r}: ends"))
            if r.get("checked"):
                out.append(("age", r["checked"], f"data/states.py {name}", f"state row {r['name']!r}: checked"))
    files = [os.path.join(SRC, "config.py"), os.path.join(SRC, "build.py")]
    files += sorted(glob.glob(os.path.join(SRC, "tools", "**", "*.py"), recursive=True))
    files += sorted(glob.glob(os.path.join(SRC, "static", "**", "*.js"), recursive=True))
    me = os.path.abspath(__file__)
    for f in files:
        if os.path.abspath(f) == me:
            continue
        rel = os.path.relpath(f, SRC)
        for n, line in enumerate(open(f, encoding="utf-8"), 1):
            if rel == "build.py" and "STALE_TEXT" not in line and re.match(r'\s*\("[^"]+", "', line):
                continue  # STALE_TEXT rows, already listed by slug
            if rel == "config.py" and line.startswith("RATE_QTR"):
                continue  # listed above as config.py RATE_QTR
            for m in AGE_RE.finditer(line):
                out.append(("age", m.group(2), f"{rel}:{n}", f"{m.group(1)} = {m.group(2)}"))
            for m in END_RE.finditer(line):
                iso = next(g for g in m.groups()[1:] if g)
                key = m.group(1) or ("data-until" if "data-until" in m.group(0) else "until()")
                out.append(("end", iso, f"{rel}:{n}", f"{key} = {iso}: {line.strip()[:90]}"))
    return out


def report(items, today, age, soon):
    ended, ending, old = [], [], []
    seen = set()
    for kind, iso, where, what in items:
        try:
            d = datetime.date.fromisoformat(iso)
        except ValueError:
            ended.append((iso, where, f"bad date {iso!r}: {what}"))
            continue
        if (kind, iso, where, what) in seen:
            continue
        seen.add((kind, iso, where, what))
        n = (d - today).days
        if kind == "end" and n < 0:
            ended.append((iso, where, what))
        elif kind == "end" and n <= soon:
            ending.append((iso, where, what))
        elif kind == "age" and (today - d).days > age:
            old.append((iso, where, what))
    lines = [f"Stale report as on {today.isoformat()} (ended; ending within {soon} days; checked more than {age} days ago)"]
    for title, rows in ((f"ENDED ({len(ended)})", ended), (f"ENDS SOON ({len(ending)})", ending),
                        (f"OLD CHECK ({len(old)})", old)):
        lines.append("")
        lines.append(title)
        for iso, where, what in sorted(rows):
            lines.append(f"  {iso}  {where}  {what}")
        if not rows:
            lines.append("  none")
    return ended, ending, old, "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--today", help="YYYY-MM-DD (default: TB_TODAY, else today in India)")
    ap.add_argument("--age", type=int, default=90, help="list checks older than this many days (90)")
    ap.add_argument("--soon", type=int, default=30, help="list last days within this many days (30)")
    ap.add_argument("--strict", action="store_true", help="exit 1 if anything has ended")
    a = ap.parse_args(argv)
    today = datetime.date.fromisoformat(a.today) if a.today else india_today()
    ended, _, _, text = report(collect(), today, a.age, a.soon)
    print(text)
    return 1 if a.strict and ended else 0


if __name__ == "__main__":
    sys.exit(main())
