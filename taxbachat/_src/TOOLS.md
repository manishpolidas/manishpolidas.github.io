# Adding calculators and pages to TaxBachat

TaxBachat is a free, static site for Indian taxpayers: every tax break, plus calculators, for tax year 2026-27
(1 April 2026 to 31 March 2027; returns filed in 2027). It is served by GitHub Pages at
`https://manishpolidas.github.io/taxbachat/`. There is no server, no login and no tracking. Everything a person
types stays in their browser. Every page says: information, not advice.

`build.py` turns `_src/` into the site. Calculators are plug-ins: one Python module in `_src/tools/` describes the
pages, and one script in `_src/static/t/` does the sums. You never touch the generator to add one.
`tools/core.py` and `static/t/slab.js` (the income tax slab calculator) are the reference: copy their shape.

## The law you are writing about

- The **Income-tax Act, 2025** replaced the 1961 Act from 1 April 2026 and renumbered almost every section
  (80C is now 123, 80D is 126, 87A is 156). People still search for the old numbers, so name both where it helps:
  "section 80C (now 123)". Check the new number in `data/*.py` (the `old` and `new` fields of each break) or the
  official text; if you can't confirm it, give only the old number.
- Form 16 is now **Form 130**; Form 26AS is still used; the AIS is the Annual Information Statement.
- The **new regime** is the default: slabs 0 to ₹4L nil, then 5% steps every ₹4L to 30% above ₹24L; ₹75,000
  standard deduction on salary; rebate so residents pay nothing up to ₹12L of taxable income, with marginal relief
  above it. The **old regime** keeps the deductions: ₹2.5L basic exemption (₹3L at 60, ₹5L at 80, residents only),
  ₹50,000 standard deduction, rebate up to ₹12,500 up to ₹5L.
- Capital gains (from 23 July 2024): listed equity short-term 20% (111A), long-term 12.5% above ₹1.25L (112A),
  other long-term 12.5% without indexation (112), crypto 30% flat.
- **Never compute income tax yourself.** Use `TB.tax` (below): it has the slabs for 2023-24 to 2026-27, special
  rates, rebate, surcharge with its 15% cap on gains, marginal relief and cess, and is tested in `tests/tax.json`.

## Accuracy is the product

1. Check every rate, limit, date and rule against an official source before you use it: incometaxindia.gov.in,
   incometax.gov.in, the Act and Rules on indiacode.nic.in or egazette.gov.in, CBDT circulars, cbic.gov.in and
   gst.gov.in for GST, rbi.org.in, nsiindia.gov.in (small savings rates), pfrda.org.in, epfindia.gov.in,
   sebi.gov.in. Use web search and fetch to read them. Secondary sites (ClearTax, CA blogs) can point you to the rule
   but are not the source.
2. List what you checked in the tool's `sources` (name, https link to the most specific page you can) and set
   `verified` to the date you checked (YYYY-MM-DD). Small-savings rates change every quarter: say which quarter.
3. If you can't confirm something, leave it out or say plainly on the page that it should be checked. Never invent a
   figure, a section number or a form number. Report what you couldn't confirm.
4. Say what the calculator assumes and what it leaves out (in `assume`, the small print, or a section), and
   when someone should see a chartered accountant.
5. Write tests from hand-worked examples (do the sums yourself, in the case name), not from what the code returns.
6. Budget figures (slabs, rebate, standard deduction, deduction caps, capital-gains rates) are never typed into a
   page: read them from `static/tax.js` (`TB.tax.L`, `TB.tax.slabsFor`, `TB.tax.SPECIAL`) in a script, or through
   `taxjs.py` (`from taxjs import F, rupees`) in Python. `tests/config_literals.py` and `tests/break_figures.py` fail
   on a copy that is not listed with a reason.
7. Section numbers: the 2025 Act's number, confirmed in the Act text, next to the old one. A source that cites the
   Gazette gives the page as a number. `tests/break_sources.py` checks every break and calculator: official hosts
   only, `checked` / `verified` no more than a year old, the new number wherever an old one is named, no url twice.
8. Deadlines are read from `config.DEADLINES` or `tools/tax_calendar.py`, and text that stops being right on a day
   switches by itself (`ui.until`, `data-until` / `data-from`) or gets a `STALE_TEXT` row in `build.py`.
   `tests/deadline_text.py` fails a date that is not the deadline's, or one that still reads as to come after it
   has passed.

## Voice

Plain Indian English for a salaried person who isn't a tax expert. Short sentences, "you", active voice, sentence
case headings. Lead with the answer: the verdict is the headline ("You keep ₹14,20,000 a year"). Amounts in rupees
with Indian grouping (₹1,50,000), lakh and crore in words ("₹12 lakh"). "Tax year 2026-27", not FY or AY, unless
you are explaining those words. No exclamation marks, emoji, hype, "simply", "just", "AI", or "we recommend".
Explain jargon the first time. Python strings get curly apostrophes automatically; in JS, type ’ yourself.

## Files

```
_src/tools/<area>.py        def tools(ui): return [dict(...), ...]          your calculators
                            def pages(ui): return [dict(...), ...]          optional: other pages
                            def files(ui): return [(path, text), ...]       optional: .ics .json .txt .md .csv files
_src/static/t/<name>.js     TB.tool({ calc: function (v) { ...; return r; } })
_src/tests/<area>.json      cases for node tests/run.js
```

### A calculator: the dict `tools(ui)` returns

| key | |
|---|---|
| `slug` | URL: `/taxbachat/<slug>/`. Lowercase words and hyphens, unique across breaks, tools and pages. Name it what people search: `hra-calculator`, `gratuity-calculator`. |
| `group` | one of `tax`, `salary`, `invest`, `schemes`, `filing`, `business`, `nri`, `family`, `money` (the hub's sections); `also` lists more groups it should show in |
| `name`, `blurb` | card title and one line (under 140 characters) on the hub |
| `h1`, `lede` | the page heading and one or two sentences under it |
| `form` | HTML built with the `ui` helpers below |
| `script` | your script, relative to `static/`, e.g. `t/hra.js`; `scripts` adds extra ones loaded before it |
| `example` | `{field: value}` that shows a typical result; the smoke test opens the page with these |
| `sections` | `[(heading, html)]` under the calculator: how it works, the rules, a worked example, questions |
| `related` | slugs of breaks in `data/*.py` it touches (shown as links with their worth) |
| `next` | `[(slug, label)]` of calculators to try after this one, shown as "What next" under the result only when there is one (not when the result has its own `.nx` next steps); each slug must be in tools.json |
| `rbar` | `True` for a long calculator whose result is far below the form on a phone: at 600px wide or less, a bar at the bottom repeats the headline (`.verdict`) with a "See result" link while the headline is below the screen (`static/rbar.js`, checked by `tests/mobile_result_bar.js`). Needs the standard result panel or a `.out` with a `.verdict`; the Hindi page follows |
| `sources`, `verified` | see Accuracy. Both required. |
| `keywords` | words people might search for on the hub (`["80gg", "rent receipts"]`) |
| `order` | 1 to 99, lower comes first in its group (default 50) |
| `assume` | one or two sentences on what it assumes, shown in the small print |
| `empty`, `out_title`, `small` | text before anything is typed (default "Enter your numbers to see the result."), the result panel's heading (default "Tax year 2026-27"), and the small print |
| `layout` | `"stack"` puts the result under the form, for wide results |
| `data` | anything JSON-able; your script reads it with `TB.T.data()` (rates tables, lists) |
| `css` | extra CSS for this page only (see Layout) |
| `title`, `desc` | override the page title and meta description |
| `who` | keys of `config.WHO` it is for |

### Form helpers (`ui.`)

Every field gets a label; `small` is a hint under it. Amount fields accept "15l", "15 lakh", "1.2 cr", "75k" and
"15,00,000", and are formatted with Indian commas when you leave them.

Amount in words (site.js `TB.amtWords`, every page that has `.fld` fields): under each rupee field a small readout says
the amount in the largest Indian unit with up to 2 decimals ("₹15 lakh", "₹1.25 lakh", "₹2.3 crore", "₹5 thousand";
"about ₹12.35 crore" when 2 decimals don't hold it exactly), and nothing for blank, 0 or text it can't read. A rupee
field is a `ui.fld` amount (no `dec`, not `kind="text"`, id not ending in `age`) whose label doesn't ask for a count
(days, months, years, children, members, shares, an age); add `data-nowords` to an input to leave it out. It is the
field's `aria-describedby`, not a live region, and sits over the row's rule, so it never moves the page. Hindi pages
get हज़ार / लाख / करोड़ from the Hindi package (tools/i18n/hi/). Tested by tests/amount_words.js.

```
ui.fld(id, label, small="", ph="0", dec=False, neg=False, p=None, val="", kind="num")
        an amount (v[id] is a number; blank is 0). dec keeps decimals (rates, years, days), neg allows a minus
        (losses), kind="text" for words, val a default, p a profile key
ui.seg(name, label, [(value, text), ...], small="", p=None, pick=0)   buttons, one pressed; v[name] is its value
ui.sel(id, label, [(value, text), ...], small="", p=None, pick=None)  a select; v[id] is the value
ui.chk(id, label, small="", on=False, p=None)                         a checkbox; v[id] is true or false
ui.date(id, label, small="", val="")                                  a date; v[id] is "YYYY-MM-DD" or ""
ui.area(id, label, small="", ph="", rows=6)                           a textarea for pasted text; not put in links
ui.fs(legend, inner, note="")            a group of fields with a heading
ui.opt(summary, inner, small="Optional") a group that starts closed (it opens by itself when it has values)
ui.rep(key, legend, inner, label="Row", add="Add another", least=1, most=30, note="")
        rows the user can add (trades, trips, properties). Ids inside end in _{i}: ui.fld("amt_{i}", ...).
        In your script: TB.T.list(v, key) -> [{amt: 1000, _i: 1}, ...]
```

Content helpers: `ui.steps([(title, text)])`, `ui.bullets([html])`, `ui.table(head, rows)`,
`ui.faq([(question, answer)])`, `ui.brk(slug)` (link to a break), `ui.tool(slug, text)` (link to a calculator or
page), `ui.crumb((href, label), ..., (None, "This page"))`, `ui.hl(breaks)`, `ui.E(text)` (escape),
`ui.inr(n)`, `ui.lakh(n)`. Data: `ui.BYSLUG` (breaks by slug), `ui.BR` (all breaks), `ui.TOOLS` (all calculators,
for `pages()`), `ui.DEADLINES`, `ui.C` (config), `ui.BASE` (`/taxbachat/`), `ui.SITE`, `ui.TAX_YEAR`.

Profile keys (`p=`) let one tool fill another: `salary` (gross salary a year), `basic` (basic pay a year), `hra`
(HRA a year), `rent` (rent a year), `city` (`metro` or `other`), `age`, `regime` (`new` or `old`), `home`
(home-loan interest a year), `prin` (principal a year), `epf` (your EPF a year), `res` (`res` or `nr`), `state`
(two-letter code from `config.STATES`). Use these names and value formats exactly; add no others.

### The script

```js
(function () {
  var T = TB.T;
  TB.tool({
    calc: function (v) {
      if (!v.salary) return { empty: true, emptySub: "Enter your salary to start." };
      var t = TB.tax.compute({ regime: v.regime, salary: v.salary, age: v.age });
      return { verdict: "Your tax: <em>" + T.money(t.total) + "</em>", rows: [["Tax", t.total]], n: { total: t.total } };
    }
  });
})();
```

`v` holds every field: numbers for amounts, strings for `seg`, `sel`, `date` and text, booleans for `chk`;
`v._given[id]` says whether an amount was typed. `calc` must be a pure function of `v`: no DOM, no storage.
It returns `r` (every key optional):

| key | shows |
|---|---|
| `empty`, `emptySub` | nothing to show yet, and a line saying what to enter (or what's wrong with the input) |
| `verdict` | the headline, HTML; wrap the key figure in `<em>` |
| `sub` | one line under it |
| `cmp` | two or three boxes side by side: `[{label, value, rows: [[k, v]], win: true, bar: 0..1}]` |
| `rows` | `[[label, value]]`, figures in a list; `null` entries are skipped |
| `table` | `{head, rows, foot}`; a row can be `{cls: "hi" or "mu", cells: [...]}` |
| `html` | any other block (e.g. `T.bars(...)`) |
| `hint` | a note with an orange rule |
| `work` | `[[step, how, amount]]` for "How we worked it out": show every step of the sum |
| `notes` | `[html]` small print under the result |
| `next` | html: the result's own next steps (links onward), shown after the working and the small print; don't put them in `html`, `sub` or `hint` (`tests/result_consistency.js`) |
| `n` | `{name: number}`: the figures your tests check |
| `text`, `share` | text for "Copy result" and WhatsApp (both have sensible defaults) |
| `csv` | `[[...]]` rows for "Download CSV for Excel" and "Download Excel (.xlsx)" (the second button is added by tools.js) |

Numbers in `rows`, `table`, `cmp` and `work` are shown as rupees; pass strings for anything else ("7.1%", "2031",
"45 days"). Escape anything the user typed with `TB.esc()` before it goes into HTML.

Hooks, if you need them: `init(ctx)` once at the start, `render(r, v, ctx)` after each result is drawn (for a
chart or extra controls; `ctx.update()` recalculates), `prepare(saved, ctx)` before saved or shared values are
filled in, `reset(ctx)` on "Start again". The framework does the rest: saving in this browser, "Copy link" with the
values (except text areas), WhatsApp, print to PDF, CSV, favourites, the profile, and recently used on the hub.

Helpers in `TB.T`: `money(n)` ₹1,50,000; `lakh(n)` ₹1.5 lakh; `pct(0.0712)` 7.12%; `val(x)`; `table(t)`;
`bars([[label, value, share 0..1, "win"|"acc"|"mu"]])`; `list(v, key)`; `csv(rows, name)`; `data()`;
`strip(html)`; `xlsx(rows, filename, sheetTitle)` (a real .xlsx of the same rows). Also `TB.xlsx(sheets, filename)`
(`sheets` is `[{name, rows}]`; money strings like "₹1,23,456" become numbers, first row bold; `TB.xlsx.build(sheets)` returns the
bytes), `TB.esc`, `TB.inr`, `TB.ics(events, filename)` (calendar file, see `site.js`), `TB.profile`.

### The tax engine: `TB.tax`

```
TB.tax.compute({ regime: "new"|"old", year: "2026-27" (or 2025-26, 2024-25, 2023-24), age, resident: true,
  salary,              gross salary; the standard deduction comes off (override with std)
  hp,                  income from house property; a loss is allowed only in the old regime, up to ₹2 lakh
  other,               other income at slab rates (interest, rent after 30%, business profit)
  div,                 dividends (slab rates; surcharge capped at 15%)
  ded, dedOld, dedNew  deductions (80C and the rest); dedOld/dedNew per regime
  stcg111a, ltcg112a (before the ₹1.25 lakh exemption), ltcg112, ltcg112idx, vda, lottery })
-> { total, ti (total income), normal (slab income), slabTax, specialTax, specialBy, rebate, surcharge, surRate,
     relief, cess, avg, std, gross, ded, lines: [[label, amount]] }
TB.tax.both(o) -> { new: {...}, old: {...}, best: "new"|"old", diff }
TB.tax.total(income, regime, age)      tax on slab income only (fast)
TB.tax.marginal(o, step)               rate on the next `step` rupees of slab income, cess included
TB.tax.slabsFor(regime, age, resident, year) -> [{from, to, rate}]
TB.tax.parse(text, {dec, neg})         "15l" -> 1500000
TB.tax.L                               shared 2026-27 limits (c80 150000, nps1b 50000, home24b 200000, ...)
```

`lines` is ready to use as `work` (map it to `[label, "", amount]`). If you need something the engine doesn't do,
work it out in your own script on top of `compute()` and say so in your report.

### Share card, scenarios and the privacy line (site-wide)

```
TB.card({title, big, sub, lines: [...], regime: "new"|"old", text})   opens a preview of a PNG (1080x1080 or 1200x630) with
        Share / Download PNG and copy-text buttons. Pass only a saving and a regime: the card draws exactly the strings given.
TB.card.saving(rupees, "by choosing the New regime", "new")         the card options for a saving, or null when it is 0 or less
TB.card.draw(o, "sq"|"wide") -> canvas;  TB.card.text(o, "wa"|"li"|"x");  TB.card.mount(el, o)
TB.T.saveScenario(slug, name, {v, inputs, facts, summary})          writes one named scenario to tb-scenarios ({v:1, list})
```

Every tool page gets a "Save as scenario" button under the result (tools.js); scenarios are listed and compared two at a time
on `my/` (functions `TB.my.scenarios`, `addScenario`, `renameScenario`, `deleteScenario`, `scenarioFrom`, `compare` in
`t/my-core.js`). Every `.plate.out` gets a "Runs in your browser" line linking to `privacy/` (site.js); the footer has it too.

### Other pages: `pages(ui)` and `files(ui)`

```python
def pages(ui):
    return [dict(rel="calendar/", title="Tax calendar 2026-27 | TaxBachat", desc="...",
                 body=f'<article class="bp">{ui.crumb((None, "Tax calendar"))}<h1>...</h1>...</article>',
                 scripts=("t/calendar.js",), css="", data={...}, lang="en-IN")]
```

`body` goes inside `<main class="w">`; the header and footer are added. `rel` must not clash with a break, a
calculator or a page. A page in another language sets `lang` ("hi", "ta", ...). `files(ui)` returns
`[("calendar/taxbachat-2026-27.ics", text)]` for downloadable files.

## Layout

- Use the site's classes: `plate`, `fld`, `seg`, `fs`, `opt2`, `steps`, `bullets`, `tt` (tables), `tdl`, `cmp2`,
  `hint`, `bars`, `tcards`, `prose`, `sp`, `btn`, `btn ghost`, `lnk`, `pill`, `ok` and `bad` (green and red text).
- Extra CSS goes in the tool's or page's `css` field, with class names that start with your own prefix
  (`.cg-...`). Never edit `site.css`.
- Colours only from the variables: `--bg`, `--face`, `--paper` (input background), `--ink`, `--onInk` (text on
  ink), `--muted`, `--rule`, `--hair`, `--acc` (burnt orange button fill), `--onAcc` (text on it),
  `--accText` (orange text), `--green` (savings), `--red`, `--warn`. A dark theme swaps
  them, so a literal colour will look wrong.
- Phones first: check at 390px wide. Nothing may scroll sideways; wide tables go through `T.table` / `ui.table`,
  which scroll inside themselves. Tap targets at least 40px high.
- Charts: inline SVG or `T.bars`, labelled with the figures, readable without colour.

## Titles, descriptions and structured data

`build.py` fits every page generically (`seo.py`): a title over 60 characters loses ": what it saves in 2026-27", then
the year, then " in India", then " | TaxBachat", then is cut at a word boundary; a description is cut at a sentence
(or word) boundary to 160 and padded with a short tail to 70. The h1 is never touched, so don't shorten titles by hand.
JSON-LD is added to every page from its own HTML: FAQPage from `ui.faq` blocks (and a break's Questions), BreadcrumbList
from the `ui.crumb` nav, WebApplication for calculators, Article for breaks and guides. Keep FAQs in `ui.faq` and
write the crumb with `ui.crumb` or they are not picked up. `python3 tests/seo_check.py` checks it all (validate.py runs it).
`python3 tests/seo_new.py` adds hreflang, JSON-LD shape, one sitemap per page and thin pages: an indexed page needs 120
words of text in `<main>`, or a line saying why not in `tests/seo_thin_ok.json`.

Page weight: `node tests/page_budgets.js` weighs every page (HTML plus the site scripts it loads) against a budget for
its class (calculator, break, hub, language page) in `tests/page_budgets.json`, and lists scripts a page loads but never
uses. Load only the scripts your page calls: a shared `t/*-common.js` or `*-lib.js` is not needed unless your script uses
what it defines.

## Privacy and safety

- No requests to other sites: no CDNs, fonts, analytics, APIs or iframes. Reading the site's own files
  (`/taxbachat/breaks.json`, `tools.json`) is fine. Links out to official sites are fine.
- Files someone picks (a PDF, a CSV) are read in the browser (`FileReader`) and never uploaded. Say so next to the
  picker. Personal text goes in `ui.area` fields, which stay out of share links.
- No `eval`, no `innerHTML` with unescaped user text.
- Don't imitate the Income Tax Department or any brand: no logos, no "official". Link to the real portal for
  anything that must be done there (refund status, PAN-Aadhaar link, e-verification).

## Build and test

```
cd taxbachat/_src
python3 build.py && python3 validate.py        # build the whole site; the loader checks your dicts
node tests/run.js <part-of-your-test-file>     # your cases (and node tests/run.js tax for the engine)
node tests/smoke.js <slug> <slug> ...           # your pages on a phone and a desktop: errors, sideways scroll
python3 tests/links.py                          # every link in the built site
```

`tests/serve.js` serves the site on a free port for your own Playwright checks (`require("playwright")` works from
any folder). Look at your pages at 390px and 1280px wide before you finish.

Before you finish, also run the checks your change touches: `python3 tests/config_literals.py`,
`python3 tests/break_figures.py`, `python3 tests/break_sources.py`, `python3 tests/deadline_text.py` (after a build),
`python3 tests/seo_new.py` and `python3 tests/maintaining_doc.py`. Each prints what to fix, and the allowlist file it
reads (`tests/*_ok.json`) takes an entry only with a reason.

Keeping the site current (quarterly rates, the yearly switch, the STALE_TEXT lint, VERIFY.md, release checklist):
see [MAINTAINING.md](MAINTAINING.md). Putting a batch live: [GOLIVE.md](GOLIVE.md) and [DEPLOY.md](DEPLOY.md).

## Checklists: a calculator, a break, a cross-check, a language

The full checklists are in MAINTAINING.md ("How to add a calculator", "How to add a break", "How to add a
cross-check", "How to add a language", "Ask blocks", "VERIFY rows and the verification page"). In short:

- **A calculator**: `tools/<area>.py` dict and `static/t/<name>.js`; figures from `TB.tax`; official `sources` and
  `verified`; deadlines from `config.DEADLINES`; hand-worked `tests/<area>.json` cases; `GUIDE_CALC` in `build.py`
  if it answers a break's figure; an Ask answer naming it in `tl`, inside your own Ask block. New calculators
  are built in English first (from 26 Dec 2026); a translation, when added, is a
  `tools/i18n/<code>/calc/<slug>.py` in each package with the slug added to that package's `SLUGS` and `P_ORDER` in a
  marked block, input sets in `tests/i18n_cases_<slug>.json`, and `tests/i18n_parity.js --lang <code> <slug>` passing.
  A "What next" link from a translated page to a page that is English only carries a third value `"en"`, so it is
  marked `lang="en-IN"`.
- **A break**: a dict in a `B` list of `data/*.py` with every key `validate.py` requires, `old` and `new` section
  numbers, official `refs` and `checked`, figures built from `taxjs.F`, `ends` / `ended_text` if it ends.
- **A cross-check**: `tests/<area>_crosscheck.js`, found by `tests/all.py` by name; expected figures worked from
  `TB.tax`, a pinned date, known disagreements as FIXME entries that report SKIP until fixed.
- **A language**: a package `tools/i18n/<code>/` laid out like `tools/i18n/hi/`, enabled in `LANGS` and in the
  package; a page publishes only at coverage 0.97 or more (`tools/i18n/README.md`).
- **Ask blocks**: add `Q(...)` answers to `tools/assistant.py` only between `# ---- BEGIN round-NN <topic>` and
  `# ---- END round-NN <topic>` lines of your own; the same for additions to `GUIDE_CALC` in `build.py`.
- **Something unconfirmed**: hedge it on the page and add a VERIFY.md row. If it goes on the public
  `verification-status` page (`ITEMS` in `tools/verify_page.py`), update the counts in VERIFY.md "Count" and in
  `tests/verify_page.json`.

Everything at once: `python3 tests/all.py --fast` (a minute or two; drop `--fast` for every page, the full layout pass
and OCR). `--date 2027-04-10` pins the browser clock to that day (tests/clock.js); a JSON case file or case can set
`"today"`. `--strict` fails on STALE or Warning lines from the build. Timings go to tests/.last_run.txt.

## Git

- Edit and commit only the files your brief names. Never edit `build.py`, `config.py`, `validate.py`, `site.css`,
  `site.js`, `tax.js`, `tools.js`, `hub.js`, `data/`, `TOOLS.md` or another agent's files. If you need a change to
  them, work around it in your own files and describe the change in your report.
- The built site outside `_src/` is never committed by you: `git add` your files by name, never `git add -A`.
- Commit on the branch you are on; don't push, merge, rebase or switch branches. End each commit message with the attribution lines your brief gives you.

## Planned calculators and pages

Agents are building these at the same time, each in their own worktree. Link to them by these slugs only
(`ui.tool("hra-calculator", "HRA calculator")`). In your worktree `tests/links.py` reports links to the ones you
aren't building as broken: that is expected, and they resolve once everything is merged. Any other broken link is
yours to fix.

| group | slugs |
|---|---|
| tax | `income-tax-slab-calculator` (built), `old-vs-new` (built), `income-tax-calculator`, `advance-tax-calculator`, `interest-234-calculator`, `marginal-relief-calculator`, `tax-by-year-comparison`, `missing-tax-benefits`, `deduction-checker`, `tax-saving-plan` |
| salary | `salary-simulator` (built), `in-hand-salary-calculator`, `bonus-tax-calculator`, `salary-hike-calculator`, `compare-job-offers`, `first-job-tax-calculator`, `salary-structure-optimiser`, `two-employers-tax-calculator`, `payslip-checker`, `hra-calculator`, `rent-to-parents-calculator`, `employer-nps-calculator`, `company-car-perquisite-calculator`, `gratuity-calculator`, `leave-encashment-calculator`, `full-and-final-settlement-calculator`, `salary-arrears-relief-calculator`, `epf-withdrawal-tax-calculator` |
| invest | `share-capital-gains-calculator`, `mutual-fund-tax-calculator`, `sip-capital-gains-calculator`, `tax-loss-harvesting-calculator`, `dividend-tax-calculator`, `capital-gains-statement-analyser`, `property-capital-gains-calculator`, `capital-gains-exemption-calculator`, `gold-tax-calculator`, `crypto-tax-calculator`, `esop-tax-calculator`, `rsu-tax-calculator`, `foreign-shares-tax-calculator`, `intraday-tax-calculator`, `fo-tax-calculator` |
| schemes | `ppf-calculator`, `epf-calculator`, `nps-calculator`, `nps-vatsalya-calculator`, `sukanya-samriddhi-calculator`, `scss-calculator`, `nsc-calculator`, `kvp-calculator`, `tax-saver-fd-calculator`, `elss-calculator`, `rbi-floating-rate-bonds-calculator`, `atal-pension-yojana-calculator` |
| filing | `sections` (built), `which-itr-form`, `income-heads-finder`, `pre-filing-checklist`, `refund-estimator`, `late-filing-fee-calculator`, `updated-return-calculator`, `revised-return-checker`, `notice-explainer`, `intimation-143-1-checker`, `form-16-reader`, `tds-reconciliation`, `documents-checklist` |
| business | `gst-calculator`, `gst-registration-checker`, `gst-composition-calculator`, `gst-itc-calculator`, `gst-due-dates`, `e-invoice-e-way-bill-checker`, `gst-export-checker`, `presumptive-tax-calculator`, `tax-audit-checker`, `freelancer-tax-calculator`, `msme-payment-tracker` |
| nri | `residential-status-calculator`, `india-days-tracker`, `rnor-calculator`, `nre-nro-calculator`, `foreign-tax-credit-calculator`, `schedule-fa-helper`, `nri-property-tds-calculator`, `repatriation-calculator` |
| family | `couple-tax-planner`, `child-income-clubbing-calculator`, `gift-tax-calculator`, `huf-tax-calculator`, `health-insurance-80d-calculator`, `education-loan-80e-calculator`, `senior-citizen-tax-calculator`, `family-pension-tax-calculator`, `parents-tax-planner` |
| money | `home-loan-tax-calculator`, `rent-vs-buy-calculator`, `home-loan-prepayment-calculator`, `car-loan-tax-calculator`, `ev-tax-benefit-calculator`, `emi-calculator`, `retirement-corpus-calculator`, `goal-savings-calculator`, `emergency-fund-calculator`, `life-insurance-cover-calculator`, `inflation-calculator`, `fd-vs-debt-fund-calculator`, `tds-rate-finder`, `tcs-calculator`, `form-15g-15h-checker`, `pan-aadhaar-link-guide`, `rental-income-tax-calculator`, `multiple-properties-tax-calculator` |

Pages: `my/` (your saved calculations, profiles and tracker), `ask/` (questions answered from the site),
`quiz/`, `myths/`, `tips/`, `calendar/` (every deadline, with calendar files), `changes/` (what changed in the law),
`guides/` (guides for IT employees, first jobs, freelancers, NRIs coming home, seniors and more), and simple guides
in Indian languages at `hi/`, `ta/`, `te/`, `bn/`, `mr/`, `gu/`, `kn/`, `ml/`.

## Offline and install (N4)
`build.py` `build_pwa()` writes `manifest.webmanifest` and `sw.js` (from `_src/sw.template.js`; the cache name is a hash of every asset address and the build date). Icons are drawn by `_src/icons.py` (pure Python PNG). `site.js` registers the worker with scope `/taxbachat/` only, shows "Available offline" in the footer and an "Install app" button when `beforeinstallprompt` fires. `tools/offline.py` is the `/offline/` page (noindex, not in the sitemap). Tests that do not test the worker open pages with `serviceWorkers: "block"`; `node tests/offline.js` tests it.
