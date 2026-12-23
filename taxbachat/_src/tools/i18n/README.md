# tools/i18n: the site in Indian languages

TaxBachat is written in English. A translated page keeps the English page's form, scripts and calculation, and only
swaps the words: a language's table is applied to the page's HTML at build time, and the same table is written into
`assets/i18n/<code>.js`, which the browser runtime `static/i18n.js` applies to what the calculator writes. So every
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
- `<code>/`: one package per language. Hindi (`hi/`) is the only one so far.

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

## Adding a language

1. Copy the layout of `hi/`:
   - `__init__.py`: `ENABLED = False`, `STATUS = "draft"`, `SCOPE` (which pages), `SLUGS`, `P_ORDER`, and the `TABLE`
     built from the files below, as `hi/__init__.py` does.
   - `words.py`: W (fragments: regime names, months, states).
   - `ui.py`: E shared by every page (panel, buttons, helpers, menu and footer).
   - `runtime.py`: P shared by every page.
   - `calc/<slug>.py`, one per calculator (slug with `-` as `_`): `PAGE` (name, title, desc, blurb, h1, lede, small,
     secs) and the E, W, P only that calculator writes. Put a calculator's strings here, not in the shared files.
   - `REVIEW.md`: the checklist for a native-speaker reviewer (copy Hindi's, in terms of the new language).
   - In `__init__.py` too: `CHROME`, the words around a calculator page (keys `more`, `tail`, `noscript`, `sources`,
     `sources_p` with `{date}`, `no_ca`), and `EMPTY`, `PAGES` (slug -> PAGE).
   - Optional, for pages other than calculators (each may add its own E, W, P; site.py adds them to the table):
     `home.py` (the home page, at `/<code>/`), `hubs.py` and `guide.py` (`RELS`: English rels such as `calculators/`
     or `guides/<slug>/`), `breaks/<slug>.py` (a break page; `REL` if the slug differs).
   - Optional: `MIN_COVERAGE` (default 0.97, or by `STATUS`), `KEEP` (texts that stay in English and are not
     counted), `add_season()` (the filing-season strip in the language).
   Start from Hindi's English keys and regexes (the English is the same for every language) and translate the values
   and templates.
2. Set `enabled=True` in `LANGS` and `ENABLED = True` in the package only when the pages are ready (both are needed).
   Nothing else is needed for the build: pages, hreflang, sitemap, llms.txt, the picker and the browser table
   (`assets/i18n/<code>.js`) follow. If the script needs its own font stack or line height, add it to
   `static/i18n.css` (most scripts are there already).
3. Coverage: a page publishes only when its table covers at least **0.97** of the English texts on it and of what its
   calculator writes for the test inputs (`Table.coverage()`; the rest stays in English). Add the page's input sets
   to the language's figure-match test, as `tests/hindi.js` does for Hindi.
4. STATUS stays `"draft"` until a native speaker has gone through `REVIEW.md`; then `"reviewed"`.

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
- **The picker's list (for the header language picker).** Every page with versions has `data-langs` on `<html>`: a
  JSON array (HTML-escaped in the attribute; `JSON.parse(document.documentElement.dataset.langs)`) of the published
  versions in LANGS order, English first, each
  `{"code": "hi", "tag": "hi", "native": "हिन्दी", "dir": "ltr", "url": "/taxbachat/hi/hra-calculator/"}` (url with
  `data-base`, so it works on any host). The current page is the entry whose `tag` equals `<html lang>`. A page
  without `data-langs` is in English only; the picker can then offer `languages/` (the language guides) instead.
- **Picker data.** The same list, as Python, is what `picker.html(versions, current)` renders: `versions` is
  `[{"code", "native", "url"}]` (`site.picker_versions()`, built from the cluster's members), `current` the page's
  code. build.py `page()` puts it last in the header bar of every page of the cluster and marks the bar
  `has-lng` (static/i18n.css makes room for it). Nothing is rendered for a page in one language only. The markup:
  `<details class="lng" id="tb-lang">`, a `<summary>` with a visually hidden "Language: " (the table's entry for
  `Language`, else English marked `lang="en-IN"`) and the current native name, then `<ul class="lgl" lang="en-IN">`
  of `<a href hreflang data-lang>` (the current one `aria-current="page"`), each native name in a
  `<span lang="<tag>">` (with `dir="rtl"` for rtl scripts) and the English name after it (`.lge`). site.js reads only
  that markup: it keeps the page's `?query` on the links, saves a click in localStorage `tb-lang` (and clears
  `tb-lang-off`), and on an English page whose list has the saved language shows a dismissible offer
  (`#tb-lang-offer`; dismissing sets `tb-lang-off` to that code). Nothing redirects. A page that has `data-langs`
  but no rendered picker (none today) gets one from `data-langs` in site.js, at the end of the bar.
- **Tests.** tests/i18n_build.py builds the site into a temporary folder with two made-up languages (TB_I18N_TEST=1,
  packages in tests/i18n_fake/: `xx`, tag `qaa`, ltr; `xr`, tag `qab-Arab`, rtl) and checks all of the above.

## Runtime (static/i18n.js)

A page in a language loads, after its calculator scripts, `assets/i18n/<code>.js` (`window.TB_I18N = {code, dir,
table}`, written by build.py from `site.table(code)`) and then `assets/i18n.js`. The runtime does what
`engine.Table.tr` does, line for line (E, then P with the prefix-free order; `$n` through W and the table, 8 levels;
`&amp;` and the like unescaped first), and:
- walks the page once and then every change (MutationObserver; an element whose children changed is tried whole
  first), translating text, `placeholder`, `aria-label`, `title` and `data-label`; it never enters
  `lang="en-IN"`, scripts, inputs or SVG;
- sets `TB.lang` (the code), `TB.t(s)` (one text) and `TB.msg(s)` (a block of result text: each line, or the label
  before a line's ": "; what Copy result copies). site.js sets `TB.lang` from `<html lang>` and `TB.t`/`TB.msg` to
  identity on English pages, so callers need no check. `TB.hi.tr` and `TB.hiText` are kept as older names.
- A page may add entries in `<script type="application/json" id="tb-i18n">{"e":{},"w":{},"p":[]}</script>`.
Figures are never touched: Latin digits with Indian grouping in every language.
`static/hi.js` (the Hindi-only runtime it replaced) is still built to `assets/hi.js` for tests/i18n_runtime.js, which
opens every Hindi page with each runtime for every input set in tests/hindi.js and requires the same DOM; delete both
when that check is no longer wanted.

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
