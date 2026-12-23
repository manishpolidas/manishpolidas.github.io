"""Release gate: run before putting a batch live. Prints one PASS/FAIL summary; exits 1 on FAIL.

    python3 taxbachat/_src/tests/release_gate.py

Parts, one after another (each tests/all.py run rebuilds the site, so nothing runs in parallel):
  1. fresh build   build.py once; the built pages must be byte-for-byte what was there before, i.e. no source change
                   is left unbuilt. Its "STALE" and "Stale soon" lines are listed in the summary (not a failure).
  2. full suite    tests/all.py (full) at today's real date. This includes tests/golive_sweep.js (every page at 320,
                   375 and 768px: sideways scroll, unwrapped wide tables, 24px tap targets, errors, outside requests;
                   6 to 18 minutes alone), which tests/all.py --fast leaves out.
                   It also includes tests/a11y_all.js (WCAG checks on every page, several minutes; not in the fast runs).
  3-5. fast suite  tests/all.py --fast --date 2027-01-01, 2027-03-16, 2027-04-01 (the days after the year's switches).
Every tests/all.py run is given --retry: a failed browser/node test is run once more alone before it counts as a
failure, and the summary says which tests were retried. The last build is at today's date, as the site ships."""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

TESTS = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(TESTS)
OUT = os.path.dirname(SRC)
DATES = ["2027-01-01", "2027-03-16", "2027-04-01"]
JSON = os.path.join(TESTS, ".gate_part.json")


def snapshot():
    """sha1 of every built file (everything under taxbachat/ except _src)."""
    h = {}
    for root, dirs, files in os.walk(OUT):
        if root == OUT and "_src" in dirs:
            dirs.remove("_src")
        for f in files:
            p = os.path.join(root, f)
            with open(p, "rb") as fh:
                h[os.path.relpath(p, OUT)] = hashlib.sha1(fh.read()).hexdigest()
    return h


def fresh_build():
    before = snapshot()
    t = time.time()
    p = subprocess.run([sys.executable, "build.py"], cwd=SRC, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    after = snapshot()
    notes = [l for l in p.stdout.splitlines() if re.match(r"(STALE|Stale soon):", l)]
    diff = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
    fails = []
    if p.returncode:
        fails.append("build.py exited %d: %s" % (p.returncode, " | ".join(p.stdout.rstrip().splitlines()[-3:])))
    if diff:
        fails.append("%d built file(s) differ from a fresh build (source changed but not built and committed), e.g. %s"
                     % (len(diff), ", ".join(diff[:5])))
    return {"name": "1. fresh build", "ok": not fails, "seconds": time.time() - t, "fails": fails, "retried": [],
            "notes": notes}


def suite(label, args):
    t = time.time()
    if os.path.exists(JSON):
        os.remove(JSON)
    print("\n=== " + label + ": tests/all.py " + " ".join(args), flush=True)
    p = subprocess.run([sys.executable, "tests/all.py", "--retry", "--json", JSON] + args, cwd=SRC,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    progress = p.stdout.split("\n\n")[0].splitlines()  # the PASS/FAIL lines all.py prints as it goes
    print("\n".join(l for l in progress if l.startswith(("FAIL", "RETRY"))) or "(no failures)", flush=True)
    if not os.path.exists(JSON):
        tail = " | ".join(p.stdout.rstrip().splitlines()[-3:])
        return {"name": label, "ok": False, "seconds": time.time() - t, "fails": ["tests/all.py crashed: " + tail],
                "retried": []}
    with open(JSON) as fh:
        r = json.load(fh)
    os.remove(JSON)
    fails = []
    for x in r["results"]:
        if not x["ok"]:  # the failing cases if the test names them (run.js prints "FAIL <case>"), else its last line
            why = [l.strip() for l in x["tail"] if l.lstrip().startswith("FAIL")] or x["tail"][-1:]
            fails.append(x["name"].strip() + ": " + " | ".join(why)[:300])
    retried = ["%s (%s)" % (x["name"].strip(), "passed alone" if x["ok"] else "failed again")
               for x in r["results"] if x["retried"]]
    n = len(r["results"])
    return {"name": label, "ok": p.returncode == 0 and not fails, "seconds": time.time() - t, "fails": fails,
            "retried": retried, "count": "%d/%d" % (n - len(fails), n)}


def main():
    t0 = time.time()
    parts = [fresh_build()]
    print(("PASS " if parts[0]["ok"] else "FAIL ") + parts[0]["name"], flush=True)
    parts.append(suite("2. full suite, today", []))
    for i, d in enumerate(DATES):
        parts.append(suite("%d. fast suite, %s" % (i + 3, d), ["--fast", "--date", d]))
    # leave the tree built at today's date, as it ships
    subprocess.run([sys.executable, "build.py"], cwd=SRC, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    ok = all(p["ok"] for p in parts)
    print("\n" + "=" * 70 + "\nRELEASE GATE: " + ("PASS" if ok else "FAIL") + "  (%.0f min)" % ((time.time() - t0) / 60))
    for p in parts:
        print("  %-4s %-28s %6.0fs  %s" % ("PASS" if p["ok"] else "FAIL", p["name"], p["seconds"], p.get("count", "")))
        for f in p["fails"]:
            print("         failed: " + f)
        for r in p["retried"]:
            print("         retried alone: " + r)
    notes = parts[0]["notes"]
    stale = [n for n in notes if n.startswith("STALE")]
    soon = [n for n in notes if n.startswith("Stale soon")]
    print("\nSTALE (%d)%s" % (len(stale), ":" if stale else ""))
    for n in stale:
        print("  " + n)
    print("Stale soon (%d)%s" % (len(soon), ":" if soon else ""))
    for n in soon:
        print("  " + n)
    print("=" * 70)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
