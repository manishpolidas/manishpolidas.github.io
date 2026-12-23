# Maintaining TaxBachat

For whoever keeps the site current. How to write a page is in TOOLS.md; this file is the calendar and the checklists.
Every name in backticks below is checked by `tests/maintaining_doc.py` (run by `tests/all.py`): rename one in the code
and the test fails until this file is updated.

## Quick start

```
cd taxbachat/_src
python3 build.py                          # build the site; prints "Stale soon" / "STALE" / "Warning" lines
python3 tests/all.py --fast               # everything, key pages only (a minute or two)
python3 tests/all.py                      # full: every page, full layout pass, OCR check
python3 tests/all.py --date 2027-04-10    # pin the browser clock to that day (tests/clock.js)
python3 tests/all.py --strict             # a STALE or Warning line from the build fails the run
```

The last line of `tests/all.py` is the summary ("N passed, M failed ..."); timings go to `tests/.last_run.txt`.

## Every quarter: small-savings rates

The rates (PPF, Sukanya, SCSS, NSC, KVP, the 5-year post-office deposit and the NSC-linked RBI bond) are reset each quarter.

1. Read the new rates from the sources the site already cites: India Post and the National Savings Institute
   (`RATE_CHECK` in `config.py`), and the Department of Economic Affairs page cited in `tools/schemes_retire.py`.
2. Set `RATE_QTR` in `config.py` (label, span, end). Every page reads the quarter from it; after `end`, site.js shows
   a note that these were last quarter's rates and the next quarter's are not on the site yet (`rate_note()` in
   `build.py`; the PPF page and the RBI bond page add their own "not on this site yet" line).
   `tests/rate_quarter.py` (run by `tests/all.py`) fails if any rate page, Hindi page or source file names another
   quarter, or if the `RFRB` coupon period or the PPF "next" note is behind `RATE_QTR`; fix what it lists.
3. If a rate changed, update every file that holds it. Found by grep for the rates next to the scheme names:
   - `tools/schemes_save.py` (`RATES`, the main table; `mis` is the Monthly Income Scheme, read by `tools/pomis.py`)
   - `tools/schemes_retire.py` (PPF, SCSS, and the "PPF next" line)
   - `tools/schemes_more.py` (`RFRB` coupon = NSC + 0.35, `ELSS` PPF comparison)
   - `tools/goals.py`, `tools/pro_retire.py`, `tools/verify_page.py` (defaults and sentences)
   - `static/t/ssav-calc.js`, `static/t/sret-ppf.js`, `static/t/smore-elss.js`, `static/t/goal-savings.js`,
     `static/t/goal-retirement.js` (`static/t/pro-retire.js` and `static/t/pro-invest.js` read PPF and Sukanya from
     `RATES` through the page data, and show the quarter note)
   - the matching `tests/*.json` cases
   A grep such as `grep -rnE "\b(7\.1|8\.2|7\.7|7\.5)\b" tools static/t data` (with the old rates) finds strays.
4. Move the `STALE_TEXT` rows for the quarter (small-savings-rates, ppf-calculator, rbi-floating-rate-bonds-calculator).

## Every year: the new tax year

What exists today (2026-27 is the current year):

- `TAX_YEAR` in `config.py`.
- New-regime slabs by year: `YEARS` in `static/tax.js` (slabs, standard deduction, rebate). Add the new year's entry
  only from the Finance Act or an official source, and add cases to the tax tests.
- The header year picker: the `tb-yr` select in `build.py` (its options are written out by hand) and `YRS` in
  `static/site.js`. Both must list the same years, newest first.
- The season strip: `season_strip()` in `build.py` shows "Tax year 2026-27 has ended" between `SEASON_FROM` and
  `SEASON_UNTIL`. Once the next year's slabs are in the calculators, set `NEXT_YEAR_RATES` to True in `config.py`
  and the strip is no longer built.
- 31 March wording: `MAR31_UNTIL` / `MAR31_FROM` in `build.py` hide and show text either side of 31 March;
  `year_end_note()` switches the guides' note.
- Then work through the `STALE_TEXT` table below: each row names the file to change.

After a Budget changes slabs, the rebate, the standard deduction, deduction caps or capital-gains rates:

- Change them only in `static/tax.js` (`YEARS`, `L`, `SPECIAL`). Pages read them from there; build-time Python reads
  them through `taxjs.py` (it runs `static/tax.js` under node).
- `tests/config_literals.py` fails if a copy of one of these figures is typed into page code; whitelisted copies are in
  `tests/config_literals_ok.json`, each with its reason.
- The salary pages' hand-written sentences in `tools/_spg_content.py` can't follow by themselves: the build warns when
  `static/tax.js` no longer matches `WRITTEN_FOR`. Reread those sentences, then update `WRITTEN_FOR`.
- Change the new-regime rebate limit and its maximum together (`rebateUpto`, `rebateMax` in `YEARS`): with a maximum
  below the slab tax at the limit, income just under the limit pays more than income just over it.
- Then run every `tests/*_crosscheck.js` (`ls taxbachat/_src/tests/*_crosscheck.js`; `tests/all.py` runs them all). Their gross points, income levels and deduction amounts are worked out from
  `static/tax.js` (rebate limit, standard deduction, `TB.tax.L` caps), so they follow a Budget; only the surcharge
  points are fixed. A failure there is a page that did not follow.
- Each July the CBDT notifies the next Cost Inflation Index. It is held in one place, `TB.CII` and `TB.CII_LATEST` in
  `static/t/cii.js`: add the year there and rebuild. The property, gold and exemption pages (`static/t/prop-lib.js`)
  and the inflation calculator (`static/t/goal-inflation.js`) read it in the browser, and the tables
  `tools/property.py` and `tools/goals.py` print read it at build time through `taxjs.cii()`.
  `tests/property_cg_crosscheck.js` fails if a page does not follow it or a second copy of the table turns up in
  `static/`, `tools/` or `data/`. Then update the dated wording that names the notification (the "2026-27 figure of
  384 was notified" lines in `tools/property.py` and `tools/goals.py`) and the "sales up to 31 March 2027" checks in
  `static/t/prop-sale.js` and `static/t/prop-gold.js`.

## The STALE_TEXT lint

`STALE_TEXT` in `build.py` lists dated wording the build can't check. Each row is `(slug, what and where, last day it is
right)`, the date as YYYY-MM-DD. `stale_lint()` prints "Stale soon" 14 days ahead and "STALE" after, India time.
It also reads two other sources of dates:

- a break's `ends` field in `data/*.py` (with `ended_text` / `ended_link` for the note shown after it);
- a state row's `ends` field in `data/states.py`.

Update or remove a row once its text is updated. Rows marked "lint only" do not switch by themselves.

What expires when (from `STALE_TEXT` as of this writing; the list in `build.py` is the one that counts):

| Last day right | Slug | What to update |
|---|---|---|
| 2026-12-31 | small-savings-rates | config.RATE_QTR, October to December 2026 |
| 2026-12-31 | rbi-floating-rate-bonds-calculator | tools/schemes_more.py RFRB coupon for 1 July to 31 December 2026 |
| 2026-12-31 | ppf-calculator | tools/schemes_retire.py PPF next: rate for January to March 2027 due by 31 December 2026 |
| 2027-03-15 | guides | build.py year_end_note(): 15 March 2027 guides switch to the 2027-28 note |
| 2027-03-15 | biz-freelancer.js | static/t/biz-freelancer.js: 'Advance tax, all by 15 March 2027' switches to 'was due by 15 March 2027' |
| 2027-03-15 | biz-presumptive.js | static/t/biz-presumptive.js: 'All by 15 March 2027 on presumptive tax' switches to 'Was due by 15 March 2027' |
| 2027-03-31 | home | build.py: home lede and button, menu item, salary simulator list (MAR31_UNTIL / MAR31_FROM) |
| 2027-03-31 | guides | build.py year_end_note(): 31 March 2027 guides switch to the 2027-28 note |
| 2027-03-31 | home_prompt | build.py home_prompt(): breaks for tax year 2026-27, many end on 31 March 2027 |
| 2027-03-31 | adv-core.js | static/t/adv-core.js: months left and the revised-return line for tax year 2026-27 |
| 2027-03-31 | before-31-march-checklist | tools/year_end_checklist.py: tax year 2026-27 checklist; dates from config.DEADLINES mar15 / mar31 and tools/tax_calendar.py |
| 2027-03-31 | biz-common.js | static/t/biz-common.js: instalment dates roll with the year; the tax worked out is 2026-27's |
| 2027-03-31 | fguide-lib.js | static/t/fguide-lib.js: 2026-27 forms note switches to 'check the e-filing portal for the forms for 2026-27': confirm the forms are out |
| 2027-07-31 | fguide-lib.js | static/t/fguide-lib.js: step 'File by 31 July 2027' switches to the late-return step (until 31 December 2027) |
| 2027-07-31 | sim.js | static/sim.js: 'choose it when you file by 31 July 2027' switches to the past form |
| 2027-07-31 | adv-core.js | static/t/adv-core.js nextDate(): 'Your 2026-27 return is due' switches to 'was due on 31 July 2027' |
| 2027-07-31 | pay-first.js | static/t/pay-first.js: 'The deadline is 31 July 2027' and 'File your return by 31 July 2027' switch to the late-return form |
| 2027-07-31 | qw-march.js | static/t/qw-march.js: '(usually due 31 July 2027)' switches to the late-return form |
| 2027-07-31 | itax-advance.js | static/t/itax-advance.js: 'by 31 July 2027, and no interest runs' and 'by the time you file on 31 July/August 2027' switch |
| 2027-07-31 | struct-two.js | static/t/struct-two.js: pay-date table row '31 July 2027, the due date' and 234A row (labels of fact; no switch) |
| 2027-07-31 | family-returns | tools/family_returns.py: due-date rows for tax year 2026-27 (31 July to 31 December 2027); lint only |
| 2027-07-31 | guides | tools/guides.py: guide steps 'File by 31 July 2027' / 'by 31 August 2027'; lint only |
| 2027-08-31 | fguide-lib.js | static/t/fguide-lib.js: business step 'File by 31 August 2027' switches to the audit / late-return step |
| 2027-08-31 | biz-common.js | static/t/biz-common.js B.fileBy(): 'by 31 August 2027' (freelancer, presumptive) switches to the late-return form |
| 2027-08-31 | biz-audit.js | static/t/biz-audit.js: 'Return due 31 August 2027' rows and note switch to 'was due' |
| 2027-08-31 | trade-lib.js | static/t/trade-lib.js: 'file your return by 31 August 2027 to keep it' and the ITR-3 row switch |
| 2027-08-31 | guides | tools/guides.py: guide steps 'by 31 August 2027'; lint only |
| 2027-09-30 | biz-audit.js | static/t/biz-audit.js and trade-lib.js: 'Form 26 by 30 September 2027' switches to 'was due' |
| 2027-10-31 | biz-audit.js | static/t/biz-audit.js, biz-common.js, trade-lib.js: '31 October 2027' (audit cases) switches to 'was due' |
| 2027-12-31 | season | build.py season_strip(): 2026-27 filing-season strip; add 2027-28 slabs, then set NEXT_YEAR_RATES |
| 2027-12-31 | fguide-lib.js | static/t/fguide-lib.js, biz-common.js, pay-first.js, trade-lib.js, adv-core.js: late-return wording 'until 31 December 2027' |
| 2027-12-31 | calendar | tools/tax_calendar.py: the 2027 rows run to the late return on 31 December 2027; add 2028 rows; lint only |

## VERIFY.md

Facts on the site that are not yet confirmed from an official source. Rows are
`| # | Claim as shown on the site | Where (page slug, file:line) | What to check it against | Status |`, grouped by topic.
Status is **open** or **resolved** (with the date and the source that settled it); keep the "Count" section at the
end in step. A fact read on the e-filing portal that no row covers goes under a dated "Confirmed on the e-filing
portal" heading, with the quote, the URL and the pages it is on. A fact that is still hedged on the site stays hedged
until a row is resolved.

## Adding a tool or guide

- A calculator is a dict from a module in `tools/` plus its script in `static/t/`; see TOOLS.md "Files". Its `group`
  must be a key of `GROUPS` in `build.py`.
- A guide is a dict in `data/*.py`. If one calculator works out the guide's very figure, add the pair to `GUIDE_CALC`;
  if a calculator lists the guide but doesn't answer it, add it to `GUIDE_CALC_SKIP`. `calc_link_check()` warns otherwise.
- Ask: `tools/assistant.py` prints "Ask coverage" for guides with no curated answer. Add an answer, or the topic to
  `ASK_COVERAGE_SKIP_TOPICS`. A new calculator Ask may link to goes in `PLANNED`. The break index Ask searches is built into
  `static/t/ask-index.js` (a cached script, not the page), so new breaks don't grow the Ask page.
  An answer that cites a 1961 section gives its 2025 number too, "section 123 (old 80C)" (`tests/ask_citations.js`;
  new numbers from the breaks' `new` fields, confirmed in the Act). Each answer shows the day it was last checked:
  `CHECKED` in `tools/assistant.py`, or `ck="YYYY-MM-DD"` on an answer checked on another day.
- Hindi: a Hindi calculator page (`PAGE` and its own words in `tools/i18n/hi/calc/<slug>.py`, the slug added to `SLUGS`
  and `P_ORDER` in `tools/i18n/hi/__init__.py`; see `tools/i18n/README.md`) needs input sets in `tests/hindi.js`, which
  checks the figures match the English page.
- Languages: `tools/i18n/site.py` builds every enabled language's pages from the English ones; a page is published
  only at coverage 0.97 or more (the build prints an `i18n <code>` line per language), and `sitemap.xml` is an index of
  one sitemap per language. `tests/i18n_build.py` checks this on two test languages; see `tools/i18n/README.md`.
- Tests: a `tests/<tool>.json` file of hand-worked cases for `tests/run.js`, including the cases at and either side of
  each limit, cap and date the tool uses.
- Sources: official pages only; anything not confirmed is hedged on the page and gets a VERIFY.md row.

## Before putting a batch live

Run `python3 tests/release_gate.py` (an hour and a half on a busy machine; it runs `tests/all.py` four times, one after another, since each
run rebuilds the site). It builds once and fails if the built pages differ from that fresh build (a source change was
not built), runs the full suite at today's date, then the fast suite with `--date` 2027-01-01, 2027-03-16 and
2027-04-01. Each suite runs with `--retry`: a failed browser test is run once more alone before it counts, and the
summary names any test that was retried. The last lines are one PASS/FAIL per part with the failing test names, and
the build's "STALE" and "Stale soon" lines. Put the batch live only on PASS, and with every STALE line dealt with.

## Release checklist

1. `python3 build.py` shows no STALE or Warning line you didn't expect.
   Then `python3 tools/stale_report.py` (add `--today YYYY-MM-DD` to look ahead; `--strict` exits 1 if anything has
   ended): it lists every dated fact that has ended or ends in the next 30 days (`STALE_TEXT` rows, break and state-row
   `ends`, `RATE_QTR`, `DEADLINES`, and `data-until` / `until_text()` / `ends` / `next_until` dates in `tools/`, `static/`,
   `config.py` and `build.py`) and every `checked` / `verified` date more than 90 days old, each with its file. Deal
   with ENDED and ENDS SOON before going live; re-check the OLD CHECK rows when you can and update their dates.
2. `python3 tests/all.py` (full) passes; for dated wording, also run it with `--date` on the day after each switch.
3. New or changed facts: source cited on the page; VERIFY.md updated.
4. `config.py` `UPDATED` / `UPDATED_WORDS` set if the change is user-visible.
5. Look at changed pages at 390px and 1280px wide.
