# tools/i18n: the site in Indian languages

TaxBachat is written in English. A translated page keeps the English page's form, scripts and calculation, and only
swaps the words: a language's table is applied to the page's HTML at build time, and the same table is written for the browser (a
common part in `assets/i18n/<code>.js` and one chunk per page in `assets/i18n/<code>/<page>.js`), which the runtime
`static/i18n.js` applies to what the calculator writes. So every
figure on a translated page is the one the English page works out.

## Files

- `__init__.py`: `LANGS`, the registry of English and the 22 languages of the Eighth Schedule: code (ISO 639-1 where
  one exists, else ISO 639-3), BCP 47 tag, English name, native name, script, direction (`rtl` for Urdu, Sindhi and
  Kashmiri, which are written here in Perso-Arabic script; Manipuri in Meetei Mayek, Santali in Ol Chiki) and
  `enabled`. Helpers `get(code)` and `enabled()`.
- `engine.py`: `Table` (E, W, P; `tr`, `tr_html`, `table_json`, `coverage`) and `inr()`.
- `rx.py`: pieces of the English-side regexes (amount, date, month, ...), the same for every language.
- `site.py`: builds every built language's pages for build.py (see "Build" below).
- `picker.py`: the language picker in the header (see "Picker data" below).
- `../../static/i18n.js`: the browser runtime, the same for every language (see "Runtime" below).
- `../../static/i18n.css`: script font stacks, line heights, rtl, the picker (appended to site.css by build.py).
- `<code>/`: one package per language (Hindi, `hi/`, is the reference).

## How a table works

- **E**, exact: a whole text (label, sentence, a run of inline HTML) to its translation.
- **W**, fragments: a piece a P regex captured ("new", a month, a state) to its translation.
- **P**, ordered patterns: `(regex, template)` for text with numbers in it. The first regex that matches wins; `$1`..
  in the template are the captured pieces, each translated again (W first, then the whole table). Regexes use only
  syntax both Python and JavaScript accept, and match the English text exactly as the calculator writes it (curly
  apostrophes, `−` for minus, `₹` amounts).

The language package merges: E = `ui.E`, then each page's E in `SLUGS` order; W = `words.W`, then each page's W;
P = each page's P in `P_ORDER` (later pages first), then `runtime.P` (the shared patterns and catch-alls last).
Text with no entry stays in English.

## Adding a language (the recipe)

Work only in `tools/i18n/<code>/` and in test files named after your code (`tests/i18n_known/<code>.json`, and
`tests/i18n_cases_<code>.json` if you add input sets). Shared code (`__init__.py`, `engine.py`, `site.py`,
`picker.py`, build.py, `static/*`, `tools/i18n/hi/`, shared tests) belongs to the coordinator: if it blocks you,
write down exactly what you need instead of editing it.

1. **Package.** Copy the layout of `hi/` (the interface below is stable: names may be added, never renamed):
   - `__init__.py`:
     - `ENABLED = True` (the build also needs `enabled=True` in `LANGS`, which the coordinator sets at merge),
       `STATUS = "draft"`, `SCOPE` (a word on which pages, for people);
     - `SLUGS`: the calculator slugs, in the order of the "more calculators" list (`old-vs-new` is build.py's
       calculator page); `P_ORDER`: the slugs whose `calc/<slug>.py` has P, newest first (a page's patterns go before
       older catch-alls); every slug with P must be in it;
     - `TABLE = engine.Table(e_parts=[ui.E] + [CALC[s].E ...], w_parts=[words.W] + [CALC[s].W ...],
       p_parts=[CALC[s].P for s in P_ORDER] + [runtime.P])`, exactly as Hindi builds it; keep `ui`, `words` and
       `runtime` imported as module attributes (site.py reads `ui.E` and `words.W` to tell shared entries from a
       page's);
     - `CHROME` (keys `more`, `tail`, `noscript`, `sources`, `sources_p` with `{date}`, `no_ca`), `EMPTY` (the
       empty result panel: `ui.EMPTY`), `PAGES` (slug -> `PAGE`);
     - optional: `MIN_COVERAGE`, `KEEP` (texts that stay in English and are not counted), `add_season(en, nobiz, biz)`
       (the filing-season strip, through `TABLE.add`).
   - `words.py`: `W`, the fragments a P captures (regime names, months, states, "new"/"old").
   - `ui.py`: `E` shared by every page: the result panel, buttons, helpers, menu, footer, and **every text of
     `site.RUNTIME_KEYS`** (what the shared scripts write: "Skip to calculator", "Result", "See result", "Yes", "No",
     "(file now)", "Your inputs", "Printed on {day}", the print footer sentences; `{day}` and `{year}` are slots the
     script fills after translating; keep them in the translation).
   - `runtime.py`: `P` shared by every page (amounts, dates, "₹X lakh", the catch-alls).
   - `calc/__init__.py` with `load(slug)`, and `calc/<slug>.py` per calculator (slug with `-` as `_`): `PAGE` (name,
     title, desc, blurb, h1, lede, small, secs) and the `E`, `W`, `P` that **only that calculator writes**. These
     go into the page's own browser chunk (below); put a text in `ui.py` when many calculators write it.
   - Optional pages besides calculators, each with its own `E`, `W`, `P`: `home.py` (the home page at `/<code>/`),
     `hubs.py` and `guide.py` (`RELS`: English rels such as `calculators/` or `guides/<slug>/`), `breaks/<slug>.py`
     (a break page; `REL` if the slug differs).
   - `REVIEW.md`: what a native speaker must check (copy Hindi's, in terms of your language).
   Start from Hindi's files: the English keys and regexes are the same for every language; translate the values and
   templates. Keep the English text of a key exactly as the page or script writes it (curly apostrophes, `−`, `₹`).
2. **Rules** (below): Latin digits with Indian grouping; section numbers, form names and Act names as in English;
   figures never typed into a translation (they come through `$1`..); plain everyday language; information, not
   advice.
3. **Build and test with your language on** (enable it locally without committing: set `enabled=True` for your code
   in `LANGS`, then `git update-index --assume-unchanged tools/i18n/__init__.py`, or `git checkout` the file before
   you commit):
   ```
   python3 taxbachat/_src/build.py                 # log line: i18n <code> (<Name>): N of M pages published ...
   python3 taxbachat/_src/tests/i18n_coverage.py --lang <code> --all     # coverage per page, runtime keys
   node taxbachat/_src/tests/i18n_parity.js --lang <code>     # figures = English page, no English in the result,
                                                               # copy/WhatsApp text, <html lang>/dir, menu, footer
   node taxbachat/_src/tests/i18n_fuzz.js --lang <code>       # odd input in every field: no NaN, no English runs
   node taxbachat/_src/tests/share_all.js <code>/            # shared links keep your path and inputs
   node taxbachat/_src/tests/offline_new.js <code>/          # pages work offline; offline/<code>/ fallback
   node taxbachat/_src/tests/smoke.js <code>/                # no script errors, no sideways scroll
   python3 taxbachat/_src/tests/css_logical.py && python3 taxbachat/_src/tests/seo_new.py
   ```
   Each test takes slugs after the options to run a few pages (`i18n_parity.js --lang bn hra-calculator`).
4. **Input sets.** `i18n_parity.js` fails for a translated calculator with no input set: they are in
   `tests/i18n_cases.json` (shared by every language; `"@example"` = the calculator's example values in tools.json),
   plus the `CASES` of `tests/hindi*.js` and any `tests/i18n_cases_<name>.json` (add-only; use your own file).
5. **Known gaps** you cannot fix (an English sentence the calculator writes only for unusual input, say) go in
   `tests/i18n_known/<code>.json` with a reason: `"parity|<slug>|<query>|<check>"` (check: figures, english, copy,
   whatsapp, error, chrome) or `"fuzz|<slug>|<field>|<value>|<check>"`; `*` matches any part. They print SKIP, and
   FIXED? once they no longer happen. A figure mismatch is never a known gap.
6. **Coverage gate.** A page is published only at coverage ≥ 0.97 (`MIN_COVERAGE`); below it, the build keeps the
   English page only and the log says `not published: <code>/<rel> coverage 0.9xx`. `STATUS` stays `"draft"` until
   a native speaker has gone through `REVIEW.md`; then `"reviewed"`.
7. If the script needs its own font stack or line height, it goes in `static/i18n.css` (most scripts are there):
   ask the coordinator.

## Build (site.py and build.py)

- **Pages.** When build.py writes an English page, `site.versions()` gives that page's version in each built language
  (`i18n.built()`: enabled in LANGS and ENABLED in the package): a calculator in `SLUGS` from its `PAGE`, any other
  page in the scope of home.py, hubs.py, guide.py or breaks/ as the English page with the table applied. A version is
  at `/<code>/<English rel>/`; its links to pages the language also has point at those (and back to English, after
  the build, where that page was not published). With home.py, the language guide of tools/languages.py moves from
  `/<code>/` to `/<code>/guide/` (`site.guide_rel()`).
- **Coverage gate.** `engine.audit()` cuts the whole page (header, menu and footer included) into its visible texts;
  a text with a letter of a non-Latin script counts as translated, one with only Latin words as not; texts under an
  element with `lang="en..."`, texts with no letters, and names and codes (all-capital words such as HRA or ITR,
  file names, TaxBachat, `KEEP`) are not counted. The title and description count as two more. A version is written
  only when the share is at least `MIN_COVERAGE` (0.97). The build log has one line per language:
  `i18n hi (Hindi): 16 of 16 pages published (coverage at least 0.97; lowest 0.986 hi/tax-year-converter/)`, then a
  `not published:` line for each page held back.
- **English fallback.** Every text left in English on a page in a language (its versions and `offline/<code>/`) is
  wrapped in `<span lang="en-IN" data-i18n-miss>` (not inside `<option>`, `<select>`, `<svg>` and the like).
- **Root tag.** `<html lang>` is the language's BCP 47 `tag`, with `dir="rtl"` for rtl languages. The language guides
  keep `en-IN` on the root tag (their article carries the language).
- **hreflang.** Every page with versions (the English page and each published version) lists all of them, in LANGS
  order, codes from `tag`, then `x-default` = the English page.
- **Sitemaps.** `sitemap.xml` is a sitemap index (the URL robots.txt names) of `sitemap-en.xml` and
  `sitemap-<code>.xml` for each built language. A page goes in its language's sitemap (a language guide too, once its
  language is built; English otherwise). tests/sitemaps.py reads them for the tests.
- **llms.txt** has a Languages section: for each built language, its hub (`/<code>/`, when a page is there) and its
  published pages.
- **The picker's list (for the header language picker).** Every page with versions has
  `<script type="application/json" id="tb-langs">` in `<head>` (after `<meta charset>`, which must stay in the first
  1024 bytes, so the list is not an attribute of `<html>`): a JSON array
  (`JSON.parse(document.getElementById("tb-langs").textContent)`) of the published versions in LANGS order, English
  first, each
  `{"code": "hi", "tag": "hi", "native": "हिन्दी", "dir": "ltr", "url": "/taxbachat/hi/hra-calculator/"}` (url with
  `data-base`, so it works on any host). The current page is the entry whose `tag` equals `<html lang>`. A page
  without `#tb-langs` is in English only; the picker can then offer `languages/` (the language pages) instead.
- **Picker data.** The same list, as Python, is what `picker.html(versions, current)` renders: `versions` is
  `[{"code", "native", "url"}]` (`site.picker_versions()`, built from the cluster's members), `current` the page's
  code. build.py `page()` puts it before the dark-mode button in the header bar of every page of the cluster and marks the bar
  `has-lng` (static/i18n.css makes room for it). Nothing is rendered for a page in one language only. The markup:
  `<details class="lng" id="tb-lang">`, a `<summary>` with a visually hidden "Language: " (the table's entry for
  `Language`, else English marked `lang="en-IN"`) and the current native name, then `<ul class="lgl" lang="en-IN">`
  of `<a href hreflang data-lang>` (the current one `aria-current="page"`), each native name in a
  `<span lang="<tag>">` (with `dir="rtl"` for rtl scripts) and the English name after it (`.lge`). site.js reads only
  that markup: it keeps the page's `?query` on the links, saves a click in localStorage `tb-lang` (and clears
  `tb-lang-off`), and on an English page whose list has the saved language shows a dismissible offer
  (`#tb-lang-offer`; dismissing sets `tb-lang-off` to that code). Nothing redirects. A page that has `#tb-langs`
  but no rendered picker (none today) gets one from `#tb-langs` in site.js, at the end of the bar.
- **Language pages at `/<code>/`.** tools/languages.py builds one for every built language: its guide (the eight with
  `tools/_lang_<code>.py`) or a home listing its calculators (names and blurbs from `PAGES`), unless the package
  mirrors the English home (home.py). They are rendered in the language (`<html lang>`, dir, header and footer through
  the table), form one hreflang cluster with `languages/`, and are level 2 of the breadcrumb of every page in the
  language (calculators and mirrored pages such as Hindi's breaks).
- **Tests.** tests/i18n_build.py builds the site into a temporary folder with two made-up languages (TB_I18N_TEST=1,
  packages in tests/i18n_fake/: `xx`, tag `qaa`, ltr; `xr`, tag `qab-Arab`, rtl) and checks all of the above.

## Runtime (static/i18n.js)

The whole table is applied to each page's HTML at build time, so the browser needs only what scripts write once the
page is open. site.py `runtime_tables(code)` splits the table:
- `assets/i18n/<code>.js`, the **common table** (`window.TB_I18N = {code, dir, table}`): everything that is not one
  page module's: `ui.E`, `words.W` (all of W), `runtime.P`, the patterns that start with a figure or a group
  (`^(\d+) months?$`, dates: fragments any page writes), and any page-module entry a shared script writes
  (`SHARED_SCRIPTS`: site.js, tools.js, tax.js, rbar.js, calc.js; found by the key, or a long piece of it, being a
  string literal there). sw.js saves it with the first page opened in that language (`LANG_TABLES`; it is not in
  the install shell, so a visitor does not download all 22).
- `assets/i18n/<code>/<key>.js`, **one chunk per page module** (key: the calculator slug; `home`, `hubs`, `guide`,
  `b-<slug>` for the others): its own E and P, plus entries of other pages' modules that this calculator's own
  scripts write (the same literal test). It adds itself to `TB_I18N.table`; each pattern carries its place in the
  merged table (`[regex, template, place]`), and the chunk's patterns are merged into the common ones by it, so a
  page sees exactly the merged table restricted to its parts. Loaded only on its pages, after the common table and
  before the runtime; sw.js saves it when the page is opened. A module with nothing for the browser has no chunk.
So the common table does not grow as calculators are translated. A text that one calculator writes and only another
page's module translates (built from pieces the literal test does not see) stays English at runtime:
tests/i18n_parity.js and tests/hindi.js show it as English left in the result; put it in that page's module too, or
in `ui.py`. tests/i18n_runtime.js proves the split loses nothing for Hindi (every page with the split tables against
static/hi.js with the whole table, which the test puts together from the built tables; it is not published).

Then `assets/i18n.js` does what `engine.Table.tr` does, line for line (E, then P with the prefix-free order; `$n`
through W and the table, 8 levels; `&amp;` and the like unescaped first), and:
- walks the page once and then every change (MutationObserver; an element whose children changed is tried whole
  first), translating text, `placeholder`, `aria-label`, `title` and `data-label`; it never enters
  `lang="en-IN"`, scripts, inputs or SVG;
- sets `TB.lang` (the code), `TB.t(s)` (one text) and `TB.msg(s)` (a block of result text: each line, or the label
  before a line's ": "; what Copy result and the WhatsApp message send), then fires `tb-i18n` on `document` (site.js
  repaints labels it wrote before the runtime ran). site.js sets `TB.lang` from `<html lang>`, `TB.t`/`TB.msg` to
  identity on English pages, `TB.tf(s, {day, year})` (TB.t, then the `{slots}` filled) and `TB.dateLong(d)` (a
  date in the page's language with Latin digits), so callers need no language check. `TB.hi.tr` and `TB.hiText` are
  kept as older names. No shared script tests for a language code: every word goes through the table.
- A page may add entries in `<script type="application/json" id="tb-i18n">{"e":{},"w":{},"p":[]}</script>`.
- At build, `engine.tr_html` also translates the text a script copies or shares as it is: `data-wa` (WhatsApp) and
  the text of each `<textarea>` (hidden "Copy the prompt" sources), as blocks (`tr_block`: the whole text, else line
  by line, else the label before ": " and the rest, a link at the end kept). Each `<label for>` of a translated page
  keeps its English in `data-en`, which site.js reads to tell rupee fields from counts (the amount-in-words line).
Figures are never touched: Latin digits with Indian grouping in every language.
`static/hi.js` (the Hindi-only runtime it replaced) is no longer published; tests/i18n_runtime.js fills in its table
and serves it to itself. Delete both when that check is no longer wanted.

## Offline

Each built language has an offline page, `offline/<code>/` (tools/offline.py's own for Hindi; otherwise build.py
writes the English offline page through the language's table), precached by sw.js (every language's: they are small), which shows it for an unopened
address under `/<code>/` when there is no network.

## Tests

- `tests/i18n_build.py`: the build integration on two made-up languages (see "Build").
- `tests/i18n_coverage.py [--lang c] [--all]`: per-language, per-page coverage of the built site; fails on a
  published page below the gate, a missing runtime key or a missing table file (in tests/all.py).
- `tests/i18n_parity.js [--lang c] [slug ...]`: every built language's calculators against the English page with the
  input sets of `tests/i18n_lib.js cases()`. With no `--lang` Hindi is left to tests/hindi.js.
- `tests/i18n_fuzz.js [--lang c] [slug ...] [--list]`: odd input in every field (tests/hindi_fuzz.js runs it for
  Hindi). Known gaps of both: `tests/i18n_known/<code>.json`.
- `tests/i18n_runtime.js`, `tests/i18n_picker.js`, `tests/hindi.js`: Hindi's runtime, the picker, Hindi's pages.
- `tests/i18n_lib.js`: their helpers (built languages, pages, cases, the English-left checks); not a test.
- smoke.js, share_all.js and offline_new.js include every built language's pages (`<code>/` as a filter).

## Rules for every language

- Numbers: Latin digits with Indian grouping (₹12,00,000; `engine.inr()`), never native-script digits, so figures
  match the English page and the tests.
- Legal terms stay as in English: section numbers (80C, 80CCD(1B), 234C), form names (ITR-2, Form 16, Form 26AS),
  Act names and years. A local term may come first with the English term in brackets.
- Every page says it is information, not advice, and that the English page prevails if the two differ.
- Fonts: system fonts only. No web fonts, CDNs or external URLs; a reader whose device has no font for the script
  sees the page in the browser's fallback. Stacks per script are in `static/i18n.css` (`--fDeva`, `--fBeng`, ...);
  a page or element in a language gets `--f`/`--c` with its script's stack after Barlow, so figures stay in Barlow.
- Direction: `dir` from `LANGS` (`rtl` for ur, sd, ks); numbers and amounts stay left-to-right inside rtl text. The
  site's CSS uses logical properties (`margin-inline-start`, `inset-inline-end`, `text-align: start`) so a page
  mirrors by itself; tests/css_logical.py fails on a new `left`/`right` property outside its allowlist.
- Hindi files are still reached through `tools/_hi_ui.py` and `tools/calc_hi.py` (thin shims) by build.py and other
  modules; new code should import `tools.i18n` directly. `hi/pages.py` is left empty: site.py builds the pages.
