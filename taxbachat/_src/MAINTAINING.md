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

## Colours

One look ("Ledger"), light and dark. All colours are variables at the top of `static/site.css`; use them, never a
literal colour. Main ones: `--bg` cream page, `--face`/`--paper` cards and fields, `--ink`, `--muted`, `--rule` (field
borders), `--hair` (dividers), `--edge` (card outlines), `--accent`/`--accent-ink` (buttons), `--accText` (orange text),
`--save`/`--save-ink` (green), `--focus`. The same in light and dark: `--band`, `--band-ink`, `--band-muted`,
`--band-rule`, `--band-acc` (near-black bands) and `--save-band`, `--save-band-ink` (green result bar). The dark values
are written twice there (chosen, and by the device). If `--bg` changes, change it in `THEME_META` and the manifest in
build.py and in `paintMeta()` in static/site.js too. `node tests/skins.js` checks the contrast of every pair, the page
background in those places, and that a colour theme saved in the past is dropped with the dark or light choice kept.

## Budget day

One block holds next year's figures: `BUDGET` in `static/tax.js`, between the `budget-day` markers. While it is empty the
site offers no 2027-28 anywhere. Filled, the income tax calculator, the income tax slab calculator and "What changed for
me" offer 2027-28, marked "(proposed)" until you set it to enacted. 2026-27 stays the default, and no other calculator changes,
except that the April lines under the answer on `salary-hike-calculator` are worked again on the 2027-28 rates (`april()` in
`static/t/pay-hike.js`). From 1 February 2027 until the block is filled, those lines say the page does not have the rates yet.
Also, months from April 2027 on `first-job-tax-calculator` (`rates()` in `static/t/pay-first.js`) are an estimate on 2026-27 rates
until then, and use the block once it is filled.
`static/t/pay-hike.js`), and `bonus-tax-calculator` works a bonus paid from April on them (`later()` in `static/t/pay-bonus.js`).
From 1 February 2027 until the block is filled, both say the page does not have the rates yet.
Round 107: `senior-citizen-tax-calculator` (its "Which year’s income?" choice, and a table of the year once the block is filled) and
`salary-arrears-relief-calculator` (a receipt date from 1 April 2027) do the same, through `static/t/next-year.js`.
The translated income tax pages offer it too, with the "proposed" wording and any note in English.

**Before the day** (any time in January): `python3 tests/budget_day.py --build` does a whole trial build with made-up
figures in a temporary folder. It takes several minutes and changes nothing here. Fix whatever it lists.

**On the day (1 February 2027)**

1. Open the Finance Bill, 2027 and its Memorandum on indiabudget.gov.in. Use only these, not the speech, news or notes.
   The rates are in the First Schedule and the clause on rates of income-tax; the rebate and the standard deduction are
   in clauses that amend the 2025 Act. Take the rates for tax year 2027-28: the Bill also prints other years' rates.
2. Fill every line of `BUDGET`. Rates are fractions (`0.05`), money is in rupees, the last band ends at `Infinity`.
   - `status: "proposed"`, `date: "2027-02-01"`, `source` (the document's name) and `url` (its own page).
   - New regime: `slabs`, `std`, `rebateUpto`, `rebateMax`. Old regime: `oldSlabs`, for ages 0, 60 and 80.
   - `surcharge` (both regimes, and `cap`, the most on gains and dividends) and `cess`.
   - `special`: capital-gains, crypto and winnings rates that changed. `limits`: deduction limits that changed.
   - Read a figure and found it unchanged? Write `"same"`. Never leave one blank and never guess: a blank or a
     mistyped figure stops the build and says which line.
3. Read the block against the Bill once more, line by line. Better, ask someone else to.
4. `python3 build.py`. Read any "Warning: BUDGET block" line: the rebate is smaller than the tax it should cancel.
5. Run the checks:

   ```
   python3 tests/budget_day.py               # the block is complete and the pages are marked
   node tests/budget_day.js                  # 2026-27 answers have not moved; 2027-28 is offered
   node tests/run.js slab; node tests/run.js income_tax; node tests/run.js what_changed
   python3 tests/page_figures.py; python3 validate.py; python3 tests/links.py; node tests/hindi.js
   ```
6. Open the three pages. Pick 2027-28 on the first two. Work one salary by hand from the Bill and compare. If the Bill
   has its own example, try that. Check that "Proposed, not law" shows, and that a fresh visit still opens on 2026-27.
7. Update the wording that says the rates are not known: `grep -rnE "2027-28|February( 2027)? Budget" tools static/t`.
   On 28 December 2026 that was `tools/april_path.py`, `static/t/april-path.js` and `tools/assistant.py`.
   `tools/pay.py`, `static/t/pay-hike.js` and `static/t/pay-first.js` turn up too, but switch by themselves. Then remove the `budget-day` row from `STALE_TEXT`, and publish as usual.
   `tools/pay.py`, `static/t/pay-hike.js` and `static/t/pay-bonus.js` turn up too, but switch by themselves. Then remove the `budget-day` row from `STALE_TEXT`, and publish as usual.

**What the block does not cover.** Limits outside `NEXT_LIMITS` in `taxjs.py` (employer NPS, family pension, professional
tax) and new kinds of rule, such as a new deduction or a changed test for the rebate. If the Bill changes one, those two
calculators would be wrong for 2027-28: change `static/t/itax-income.js`, or do not switch 2027-28 on until you have.

**When the Bill changes, or becomes the Act** (usually by the end of March): read the Finance Act in the Gazette, correct any
figure, set `status: "enacted"`, and set `date` (the assent), `source` and `url`. Rebuild and repeat steps 5 and 6. "Proposed"
goes from every page by itself.

**To switch it off again**, set `status`, `date`, `source` and `url` back to `""` and every figure to `null`, then rebuild.

Leave `NEXT_YEAR_RATES` in `config.py` False: it is for when every calculator has moved. Until then the strip shown from
1 April says which pages have the new rates. Moving the whole site to 2027-28 is the next section.

## Every year: the new tax year

What exists today (2026-27 is the current year):

- `TAX_YEAR` in `config.py`.
- New-regime slabs by year: `YEARS` in `static/tax.js` (slabs, standard deduction, rebate). Add the new year's entry
  only from the Finance Act or an official source, and add cases to the tax tests. If the Budget-day block is enacted,
  copy its figures from there, then empty `BUDGET` and move its `year` on by one.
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
| 2027-03-31 | small-savings-rates | config.RATE_QTR, January to March 2027 |
| 2027-03-31 | rbi-floating-rate-bonds-calculator | tools/schemes_more.py RFRB coupon for 1 January to 30 June 2027; April to June NSC rate |
| 2027-01-31 | budget-day | static/tax.js BUDGET block: fill it from the Finance Bill ("Budget day" above) |
| 2027-03-31 | ppf-calculator | tools/schemes_retire.py PPF next: rate for April to June 2027 due by 31 March 2027 |
| 2027-03-15 | guides | build.py year_end_note(): 15 March 2027 guides switch to the 2027-28 note |
| 2027-03-15 | biz-freelancer.js | static/t/biz-freelancer.js: 'Advance tax, all by 15 March 2027' switches to 'was due by 15 March 2027' |
| 2027-03-15 | biz-presumptive.js | static/t/biz-presumptive.js: 'All by 15 March 2027 on presumptive tax' switches to 'Was due by 15 March 2027' |
| 2027-03-31 | home | build.py: home lede and button, menu item, salary simulator list (MAR31_UNTIL / MAR31_FROM) |
| 2027-03-31 | guides | build.py year_end_note(): 31 March 2027 guides switch to the 2027-28 note |
| 2027-03-31 | home_prompt | build.py home_prompt(): breaks for tax year 2026-27, many end on 31 March 2027 |
| 2027-03-31 | adv-core.js | static/t/adv-core.js: months left and the revised-return line for tax year 2026-27 |
| 2027-03-31 | before-31-march-checklist | tools/year_end_checklist.py: rolls to its 2027-28 list by itself (no rates or limits in it); tax year 2026-27 checklist; dates from config.DEADLINES mar15 / mar31 and tools/tax_calendar.py |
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
| 2028-03-31 | first-job-tax-calculator | static/t/pay-first.js months(): the month list ends at March 2028; move the page on to the next tax year |

## VERIFY.md

Facts on the site that are not yet confirmed from an official source. Rows are
`| # | Claim as shown on the site | Where (page slug, file:line) | What to check it against | Status |`, grouped by topic.
Status is **open** or **resolved** (with the date and the source that settled it); keep the "Count" section at the
end in step. A fact read on the e-filing portal that no row covers goes under a dated "Confirmed on the e-filing
portal" heading, with the quote, the URL and the pages it is on. A fact that is still hedged on the site stays hedged
until a row is resolved.

## How to add a calculator

TOOLS.md has the dict, the form helpers and the script; this is the checklist of what the tests now hold you to.

1. Files: a dict from a module in `tools/` and its script in `static/t/`; see TOOLS.md "Files". Its `group` must be a
   key of `GROUPS` in `build.py`; its slug must not clash with a break or a page (`RESERVED` in `build.py`).
2. Figures: never type a Budget figure. In a page script read `TB.tax.L` (the shared limits), `TB.tax.slabsFor`,
   `TB.tax.SPECIAL` and the rest of `static/tax.js`; in Python read them through `taxjs.py` (`from taxjs import F,
   rupees`). `tests/config_literals.py` fails on a copy; a copy that must stay goes in
   `tests/config_literals_ok.json` with its count and a reason (a reason starting "FIXME" is reported, not failed).
3. Sources: `sources` (official pages only, the most specific page) and `verified` (YYYY-MM-DD, the day you read
   them). `tests/break_sources.py` holds calculators to the same rules as breaks (below): official hosts, a date no
   older than `MAX_AGE` days, and the 2025 Act's number wherever a title names an old section.
4. Dates: a deadline comes from `DEADLINES` in `config.py` or `tools/tax_calendar.py`, never typed afresh. Text that
   stops being right on a day is wrapped so it switches (`ui.until()`, `until_text()`, `data-until` / `data-from`) or
   gets a `STALE_TEXT` row. `tests/deadline_text.py` reads every date written next to a deadline word on the built
   pages and in `static/`: the day must be that deadline's, and it must not show as still to come once it has
   passed (at today, 2027-04-02 and 2027-08-02). A date that is right but is not that deadline goes in
   `tests/deadline_text_ok.json` with a reason.
5. Tests: `tests/<area>.json` cases for `tests/run.js`, worked by hand, at and either side of every limit, cap and
   date the tool uses. A cross-check if it repeats a figure another page works out (below).
6. Links: `next` slugs must be in tools.json. If the calculator answers a break's figure, add the pair to `GUIDE_CALC`
   in `build.py`; if it lists the break but does not answer it, `GUIDE_CALC_SKIP`. `calc_link_check()` warns
   otherwise. Shared files are edited only inside a marked block (see "Ask blocks").
7. Ask: add at least one `Q(...)` in `tools/assistant.py` whose `tl` lists the new slug, in an Ask block (below).
   `tests/ask_crosscheck.js` checks Ask's figures against the calculators, `tests/ask_break_audit.js` that each break
   is found by the questions people type. An answer that cites a 1961 section gives its 2025 number too, "section 123
   (old 80C)" (`tests/ask_citations.js`). Each answer shows the day it was last checked: `CHECKED` in
   `tools/assistant.py`, or `ck="YYYY-MM-DD"` on an answer checked on another day.
8. Hindi page (optional): `PAGE` and the page's own E, W, P in `tools/i18n/hi/calc/<slug>.py`, the slug added to
   `SLUGS` and `P_ORDER` in `tools/i18n/hi/__init__.py`, input sets in `tests/hindi.js` (the figures must match the
   English page). The page is published only if its coverage is at least the gate (see "How to add a language").
   Do not add Hindi strings to `tools/_hi_ui.py`; it is a shim.
9. Anything not confirmed is hedged on the page and gets a VERIFY.md row (below).

## How to add a path page

A path page ("someone died", "I lost my job") is a few easy questions and one dated checklist, in order, with only the
steps that apply. The layout is `tools/life_path.py` and the script `static/t/life-path.js`: do not copy or edit them for
one page. Copy `tools/death_path.py` (a list only) or `tools/job_loss_path.py` (a list and a sum).

1. A module `tools/<name>_path.py` with `STEPS = [step(...), ...]` and `tools(ui)` returning `[path(ui, slug=..., steps=STEPS, ...)]`.
   At most 6 questions, one of them a date: `base` is its field id, and every `days=` counts from it.
2. A step is `step(id, title, one plain sentence, (slug, link text), when=..., days=...)`. Never repeat a rule or figure
   the linked page holds. Ids are what the ticks are saved under: do not rename or reuse one.
   - `when={"job": True}` shows it only for that answer; `["a", "b"]` any of these, `"!a"` not this, `"given"` filled in;
     a list of dicts means any of them.
   - Date: `days=30` (add `frm="field"` to count from another date), `val="retIso"` (a hook value) or `iso=`. It is shown
     as our suggestion unless `law=True`, which is only for a legal last date. `say="When you join"` replaces the date;
     `gone=` is shown for that step once its suggested date has passed.
   - `q={"exit": "$last"}` carries an answer to a field of the linked page. Only fields that page has, never a name.
3. A sum or a derived answer goes in a hook, `static/t/<name>-path.js`, passed as `hook=`: `TB.path["slug"] = function (v, U, D,
   today) {...}` returns `vals` (usable in `when`, `val`, `q` and as `{name}` in a step's words) and, if there is a main
   answer, `verdict`, `sub`, `rows`, `hint`, `notes`, `n`. `U` has the date helpers; `U.returnBy(year, business, today)`
   gives the return date from the tax calendar (`RETURNS` in `tools/life_path.py`: add the new tax year there).
   A library the hook needs is prepended to the returned tool's `scripts` (see `tools/home_purchase_path.py`). Never give a
   hook value the same name as the `base` field: it breaks the page.
4. `bands` are the headings by days from the base date; the last one is `(None, "Later")`. `now` is shown in place of a
   suggested date that has passed.
5. The rest is as for any calculator: `tests/<name>_path.json` (check `n.ids`, `n.dates` and each edge), two links in, an
   Ask answer, a VERIFY.md row. `tests/life_path.js` checks every path page by itself: linked pages exist, carried fields exist
   there, ticks are kept and cleared, and the calendar file.

## How to add a break

A break is a dict in one of the `B` lists of `data/*.py` (the modules in `BREAK_MODULES`, `validate.py`).

1. Keys: `REQUIRED` in `validate.py` (slug, name, short, line, topic, kind, by, regime, upto, basis, dl, who, old,
   new, src, steps, need, watch), plus `refs`, `checked` and, where it fits, `meta` (70 to 160 characters, for a long
   `line`), `seo_meta` (the English page's description only, up to 144 characters so " For FY 2026-27." fits, when
   neither the title nor `meta` has room for the year; the language versions keep translating `meta`), `lede`,
   `rate`, `ends` / `ended_text` / `ended_link`. `python3 validate.py` checks the values against
   `config.py` (`TOPICS`, `KINDS`, `WHO`, `DEADLINES`, `SOURCES`).
2. `old` and `new`: the 1961 and 2025 section numbers. Confirm the new number in the Act text before you use it.
   `tests/break_sources.py` fails a break whose `old` names a 1961 section and whose `new` is empty or malformed (a
   section up to `LAST_SECTION`, "Sch. III", "Rule 280").
3. `refs`: (title, url) pairs, https on an `OFFICIAL` host (`tests/break_sources.py`), no url twice on one page, a
   title that names an old section names the new one too, and a Gazette page given as a number ("Gazette page 124").
   `checked` is the day you read them. A gap that cannot be closed yet goes in `tests/break_sources_ok.json` with a
   reason; an entry that is no longer a gap fails, so remove it.
4. Figures in the prose: build them from `taxjs.F` (`rupees(F.rebate_upto)`) where they are Budget figures.
   `tests/break_figures.py` checks every ₹ amount and percentage next to a topic word ("80C", "rebate",
   "long-term", "PPF") against `static/tax.js`, `config.py` and the scheme data; a figure that is right but not the
   topic's goes in `tests/break_figures_ok.json`.
5. Dates: a break that ends gets `ends` (YYYY-MM-DD) and an `ended_text`; `stale_lint()` and
   `tools/stale_report.py` list it. Deadline dates in its prose follow `tests/deadline_text.py` (above).
6. Calculator links (`GUIDE_CALC`, above) and an Ask answer in `tools/assistant.py` whose `br` names it, or the
   "Ask coverage" line of the build lists it (`ASK_COVERAGE_SKIP_TOPICS` for topics that need none).

## How to add a cross-check

A cross-check is `tests/<area>_crosscheck.js`: it opens the built pages in a browser and checks that every page that
works out the same figure gives the same answer. `tests/all.py` runs every `tests/*.js` by name, so nothing has to
be registered.

- Start from `tests/money_crosscheck.js` or `tests/regime_crosscheck.js`. The header comment lists the pages and
  scripts covered, what the other cross-checks already cover, the checks, and the command
  (`node taxbachat/_src/tests/<area>_crosscheck.js [-v]`, build first).
- Pin the clock (a `TODAY` constant in tax year 2026-27) and serve the site with `tests/serve.js`.
- Work the expected figures from `static/tax.js` (`TB.tax.L`, the rebate limit, the standard deduction) and the
  page data, not typed-out numbers, so the test follows a Budget.
- A known disagreement is a FIXME entry: reported as SKIP, not a failure; once it passes the test says so and the
  entry is removed. Fix the page rather than adding FIXMEs where you can.
- Include blank, zero and cleared fields: no NaN, Infinity, "undefined" or "−₹0".

## How to add a language

`tools/i18n/README.md` "Adding a language" is the full recipe. In short:

- A package `tools/i18n/<code>/` laid out like `tools/i18n/hi/`: `tools/i18n/hi/__init__.py` (with `SLUGS`, `P_ORDER`,
  `TABLE`, `CHROME`, `PAGES`), `tools/i18n/hi/words.py`, `tools/i18n/hi/ui.py`, `tools/i18n/hi/runtime.py`, one
  `calc/<slug>.py` per calculator, and `tools/i18n/hi/REVIEW.md`.
- It is built only when it is enabled in `LANGS` (`tools/i18n/__init__.py`) and its package sets `ENABLED = True`.
  Pages, hreflang, the sitemap (`sitemap.xml` is an index of one sitemap per language), llms-full.txt (the full map;
  llms.txt is the short one) and the language
  picker then follow by themselves (`tools/i18n/site.py`).
- Coverage gate: a page is published only when its table covers at least `MIN_COVERAGE` (0.97) of its visible texts
  and of what its calculator writes for the test inputs. The build prints an `i18n <code>` line per language with
  the pages held back. `tests/i18n_build.py` checks the machinery on two made-up languages.
- Latin digits with Indian grouping, legal terms (section and form numbers) as in English, system fonts only, the
  information-not-advice line, and `STATUS = "draft"` until a native speaker has gone through the package's REVIEW.md.
- Add the language's figure-match test, as `tests/hindi.js` does for Hindi.

## Ask blocks

`tools/assistant.py` (and other shared files such as `build.py` `GUIDE_CALC`) is edited by many agents at once.
Add answers only inside a marked block of your own, so merges do not collide:

```
# ---- BEGIN round-62 <topic> (what the block is for, with the sections)
Q("id", "category", "Question?", "Answer, with figures that are on the linked pages.", br=[...], tl=[...], alt=[...], kw="...", s=["itd"])
# ---- END round-62 <topic>
```

Each `Q` repeats only figures that are in `data/*.py` or names in `s` where else it was checked; every slug in
`tl` must be built or in `PLANNED`, every page in `pg` a key of `PAGES`.

## VERIFY rows and the verification page

- A claim on the site that is not confirmed from an official source gets a VERIFY.md row (format below), with the
  next free number, and stays hedged on the page.
- If the point matters to visitors, add it to `ITEMS` in `tools/verify_page.py` (id, topic, plain words, links,
  status "open"); the `verification-status` page lists the open items. Then update the counts: the "Count" section of
  VERIFY.md (open and resolved rows, and how many points the public page shows) and the number of items and the topic
  counts in `tests/verify_page.json`.
- When a row is resolved, set its status with the date and the source, set the item's status to "resolved" (it then
  leaves the page) and update the same counts.

## Structured data and share image

- `seo.py` `graph()` writes each page's JSON-LD: one Organization node (`seo.ORG`, the about page as its publishingPrinciples and its `#corrections` section as its correctionsPolicy, the
  GitHub repository as its only sameAs) that every author and publisher points at, `inLanguage` from the page's
  language, and a WebPage (CollectionPage for hubs, `seo.is_hub()`) on pages with no Article or WebApplication.
- `data/published.json` holds each page's first-published date (datePublished). The build adds new pages with their
  first build's date and never changes an existing one: commit it with the page. dateModified is the page's checked
  date: a page that shows one "checked on" date uses it when no `modified` is given.
- The share image is `static/og-default.png`; redraw it with `python3 icons.py og` (needs Pillow) and commit it.
- `tests/seo_schema.py` checks all of this on the built site.
- The about page (`build_about()`) is the site's trust page: what it is, how figures are checked, the corrections
  policy (`id="corrections"`), no ads or tracking, not the Income Tax Department. It names no person and no email
  address until the owner adds one (see the TODO there). The English home page and every footer link to it.
  `tests/seo_eeat.py` checks this.
## Internal links and the agent maps

- Every indexable English page needs a link from the `<main>` of another page (the menu and footer do not count);
  each salary page needs at least five. `tests/seo_links.py` checks this and the rest of this section.
- Links that only the English page should carry (English words on a page that has language versions) go through
  `en_only()` in `build.py`; `_seo_links_setup()` adds the "Tax on a common salary" strip (`SALARY_STRIP`) and each
  break's "By state" list (`states_for_break()`, `STATE_ROW_BREAK`). State pages list their neighbours from
  `STATE_NEIGHBOURS` (kept symmetric by an assert).
- A break page names its Markdown file in the head (`<link rel="alternate" type="text/markdown">`), not in the body.
- Hub pages (home, `all/`, `calculators/`, topics, who-it's-for, states, deadlines, `guides/`) take their lastmod
  from the pages they list (`hub_lastmod()`), never the build date.
- `llms.txt` is a short map (under `LLMS_MAX` bytes; `LLMS_KEY`, `LLMS_TOP`); `llms-full.txt` lists every page.

## Before putting a batch live

Run `python3 tests/release_gate.py` (an hour and a half on a busy machine; it runs `tests/all.py` four times, one after another, since each
run rebuilds the site). It builds once and fails if the built pages differ from that fresh build (a source change was
not built), runs the full suite at today's date, then the fast suite with `--date` 2027-01-01, 2027-03-16 and
2027-04-01. Each suite runs with `--retry`: a failed browser test is run once more alone before it counts, and the
summary names any test that was retried. The last lines are one PASS/FAIL per part with the failing test names, and
the build's "STALE" and "Stale soon" lines. Put the batch live only on PASS, and with every STALE line dealt with.
The go-live steps for the rounds 58 to 62 batch (the switch to GitHub Actions, the live checks, rolling back, and the
owner's dated items from 1 January 2027) are in GOLIVE.md; the deploy workflow is described in DEPLOY.md.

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
