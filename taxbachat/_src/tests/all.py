"""Runs every check, keeps going after a failure, prints a table and exits 1 if anything failed.

    python3 taxbachat/_src/tests/all.py [--fast] [--date YYYY-MM-DD] [--strict]

Order: build.py alone (its "Stale soon" / "STALE" / "Warning" lines are listed at the end), then validate.py,
links.py, seo_check.py, seo_new.py (hreflang, JSON-LD shape, llms.txt), seo_schema.py (JSON-LD language, Organization, dates, share image), maintaining_doc.py (MAINTAINING.md names still exist), guide_links.py, rate_quarter.py (the
small-savings quarter matches config.RATE_QTR everywhere) and config_literals.py (Budget figures copied out of
TB.tax.L / config.py are listed in tests/config_literals_ok.json) and break_figures.py (figures in a break's prose
match TB.tax.L / config.py / the scheme data, or are listed in tests/break_figures_ok.json) and states_audit.py (state rows carry refs, checked and ends, or are listed in tests/states_audit_ok.json), then the browser and node tests four at a time: run.js, every tests/*.js (found by
name; serve.js and clock.js are helpers), smoke.js and salary_pages_all.js.
  --fast    smoke.js on key pages only, layout.js on key pages only (--pages --open --quick), no OCR check.
            Full mode: smoke.js on every page, layout.js on every page with sections open (--pages --open),
            slip_decoder_ocr.js. The header sweep (layout.js --header) is left to be run by hand: it is long.
  --date    pins the browser clock to noon IST on that day (env TB_TODAY, see tests/clock.js). Tests that set
            their own clock keep it. Default: the real clock.
  --strict  a STALE or Warning line from build.py fails the run.
  --retry   a failed browser/node test is run once more alone (no other test loading the machine); if it then
            passes it counts as a pass, marked "(retried alone: passed)". Used by tests/release_gate.py.
  --json F  also write the results (name, ok, seconds, retried, last output lines) and build notes to file F.
Timings go to tests/.last_run.txt."""
import json
import argparse
import concurrent.futures as cf
import datetime
import os
import re
import subprocess
import sys
import time

TESTS = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(TESTS)
HELPERS = {"serve.js", "clock.js"}
HELPERS.add("en_cache.js")  # shared English readings for lang_*.js, not a test
HELPERS.add("i18n_lib.js")  # i18n A4: shared helpers of the language tests, not a test (add-only)
# fast-mode smoke pages (smoke.js matches part of a path): the main calculators, the tools most people open, Hindi
SMOKE_KEY = ["income-tax-slab-calculator/", "hra-calculator/", "which-regime-quiz/", "capital-gains-calculator/",
             "advance-tax-calculator/", "calendar/", "ask/", "refund-estimator/", "salary-slip-decoder/",
             "hi/old-vs-new/"]


def run(name, cmd, env):
    t = time.time()
    p = subprocess.run(cmd, cwd=SRC, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return name, p.returncode == 0, time.time() - t, p.stdout


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fast", action="store_true")
    ap.add_argument("--date")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--retry", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args()
    env = dict(os.environ)
    if a.date:
        datetime.date.fromisoformat(a.date)
        env["TB_TODAY"] = a.date
    py, node = sys.executable, "node"
    t0 = time.time()
    results = []

    name, ok, secs, out = run("build.py", [py, "build.py"], env)
    notes = [l for l in out.splitlines() if re.search(r"Stale soon|STALE|Warning", l)]
    if a.strict and any(re.search(r"STALE|Warning", l) for l in notes):
        ok = False
    results.append((name, ok, secs, out))
    print(("PASS " if ok else "FAIL ") + name, flush=True)

    for f in ["validate.py", "tests/links.py", "tests/seo_check.py", "tests/seo_new.py", "tests/seo_schema.py", "tests/maintaining_doc.py", "tests/guide_links.py", "tests/rate_quarter.py",
              "tests/config_literals.py", "tests/break_figures.py", "tests/states_audit.py", "tests/deadline_text.py",
              "tests/whats_new.py", "tests/glossary.py",
              "tests/seo_px9.py",  # seo-perf PX9: site.js / site-extra.js split
              "tests/i_just.py",  # R60 F15 i-just: add-only
              "tests/i18n_build.py",  # i18n A2 build integration (test languages, own temporary build): add-only
              "tests/css_logical.py",  # i18n A3: no new physical left/right CSS (rtl pages mirror): add-only
              "tests/i18n_coverage.py",  # i18n A4: per-language coverage of the built pages, runtime keys: add-only
              "tests/next_links_audit.py",  # R62 next-links audit (onward-link labels, orphans, script links): add-only
              "tests/seo_links.py",  # seo-links: inbound content links, salary pages, hub lastmod, llms.txt split: add-only
              ]:
        results.append(run(os.path.basename(f), [py, f], env))
        print(("PASS " if results[-1][1] else "FAIL ") + results[-1][0], flush=True)

    # --- add-only block (break_sources): every break and calculator cites official, recently checked sources ---
    for f in ["tests/break_sources.py"]:
        results.append(run(os.path.basename(f), [py, f], env))
        print(("PASS " if results[-1][1] else "FAIL ") + results[-1][0], flush=True)
    # --- end break_sources block ---
    # --- add-only block (page_figures): ₹ figures and rates on every other English page match tax.js; year pages agree ---
    for f in ["tests/page_figures.py"]:
        results.append(run(os.path.basename(f), [py, f], env))
        print(("PASS " if results[-1][1] else "FAIL ") + results[-1][0], flush=True)
    # --- end page_figures block ---
    # --- add-only block (budget-day): next year's figures stay off until filled, and are marked when filled (budget_day.js is found by name) ---
    for f in ["tests/budget_day.py"]:
        results.append(run(os.path.basename(f), [py, f], env))
        print(("PASS " if results[-1][1] else "FAIL ") + results[-1][0], flush=True)
    # --- end budget-day block ---

    # --- add-only block (seo_perf): fonts, no old looks, i18n first pass, SW shell, no assets/hi.js ---
    for f in ["tests/seo_perf.py"]:
        results.append(run(os.path.basename(f), [py, f], env))
        print(("PASS " if results[-1][1] else "FAIL ") + results[-1][0], flush=True)
    # --- end seo_perf block ---

    # --- add-only block (section_numbers, R62): an old 1961 Act section on a page comes with its 2025 number ---
    for f in ["tests/section_numbers.py"]:
        results.append(run(os.path.basename(f), [py, f], env))
        print(("PASS " if results[-1][1] else "FAIL ") + results[-1][0], flush=True)
    # --- end section_numbers block ---

    jobs = [("run.js", [node, "tests/run.js"])]
    for f in sorted(os.listdir(TESTS)):
        if not f.endswith(".js") or f in HELPERS or f == "run.js":
            continue
        cmd = [node, "tests/" + f]
        if f == "smoke.js" and a.fast:
            cmd += SMOKE_KEY
        elif f == "layout.js":
            cmd += ["--pages", "--open"] + (["--quick"] if a.fast else [])
        elif f == "slip_decoder_ocr.js" and a.fast:
            continue
        # --- add-only block (golive_sweep): every page at 320/375/768px takes 6 to 18 min, so full runs only ---
        elif f == "golive_sweep.js" and a.fast:
            continue
        # --- end golive_sweep block ---
        # --- add-only block (a11y_all): WCAG checks on every page, several minutes: full runs (and release_gate.py) only ---
        elif f == "a11y_all.js" and a.fast:
            continue
        # --- end a11y_all block ---
        jobs.append((" ".join([f] + cmd[2:])[:40], cmd))
    with cf.ThreadPoolExecutor(4) as pool:
        for r in pool.map(lambda j: run(j[0], j[1], env), jobs):
            results.append(r)
            print(("PASS " if r[1] else "FAIL ") + r[0], flush=True)

    retried = {}
    if a.retry:
        cmds = dict(jobs)
        for i, r in enumerate(results):
            if r[1] or r[0] not in cmds:
                continue
            print("RETRY " + r[0] + " (alone)", flush=True)
            r2 = run(r[0], cmds[r[0]], env)
            retried[r[0]] = r2[1]
            print(("PASS " if r2[1] else "FAIL ") + r[0] + " (retry)", flush=True)
            if r2[1]:
                results[i] = r2

    total = time.time() - t0
    failed = [r for r in results if not r[1]]
    mode = ("fast" if a.fast else "full") + ", date " + (a.date or "today (real clock)") + (", strict" if a.strict else "")
    lines = ["%-42s %-4s %7.1fs%s" % (n, "PASS" if ok else "FAIL", s, "  (retried alone: " + ("passed)" if retried[n] else "failed again)") if n in retried else "")
             for n, ok, s, _ in results]
    lines.append("%d passed, %d failed, %.0fs in all (%s)" % (len(results) - len(failed), len(failed), total, mode))
    print("\n" + "\n".join(lines))
    if notes:
        print("\nbuild.py notes:\n  " + "\n  ".join(notes))
    for n, _, _, out in failed:
        print("\n--- " + n + " (last 8 lines)\n" + "\n".join(out.rstrip().splitlines()[-8:]))
    if a.json:
        with open(a.json, "w") as fh:
            json.dump({"mode": mode, "seconds": round(total), "notes": notes,
                       "results": [{"name": n, "ok": ok, "seconds": round(s, 1), "retried": n in retried,
                                    "tail": out.rstrip().splitlines()[-8:]} for n, ok, s, out in results]}, fh, indent=1)
    with open(os.path.join(TESTS, ".last_run.txt"), "w") as fh:
        fh.write(datetime.datetime.now().isoformat(timespec="seconds") + "\n" + "\n".join(lines) + "\n")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
