# tools/i18n: the site in Indian languages

TaxBachat is written in English. A translated page keeps the English page's form, scripts and calculation, and only
swaps the words: a language's table is applied to the page's HTML at build time, and the same table is written into a
browser script (today `static/hi.js`, built to `assets/hi.js`) that translates what the calculator writes. So every
figure on a translated page is the one the English page works out.

## Files

- `__init__.py`: `LANGS`, the registry of English and the 22 languages of the Eighth Schedule: code (ISO 639-1 where
  one exists, else ISO 639-3), BCP 47 tag, English name, native name, script, direction (`rtl` for Urdu, Sindhi and
  Kashmiri, which are written here in Perso-Arabic script; Manipuri in Meetei Mayek, Santali in Ol Chiki) and
  `enabled`. Helpers `get(code)` and `enabled()`.
- `engine.py`: `Table` (E, W, P; `tr`, `tr_html`, `table_json`, `coverage`) and `inr()`.
- `rx.py`: pieces of the English-side regexes (amount, date, month, ...), the same for every language.
- `site.py`: builds every built language's pages for build.py (see "Build" below).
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
   Nothing else is needed for the build: pages, hreflang, sitemap, llms.txt and the picker's list follow. The browser
   script `static/<code>.js` (Hindi: `static/hi.js`) is optional; build.py writes the table into it.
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
- **Tests.** tests/i18n_build.py builds the site into a temporary folder with two made-up languages (TB_I18N_TEST=1,
  packages in tests/i18n_fake/: `xx`, tag `qaa`, ltr; `xr`, tag `qab-Arab`, rtl) and checks all of the above.

## Rules for every language

- Numbers: Latin digits with Indian grouping (₹12,00,000; `engine.inr()`), never native-script digits, so figures
  match the English page and the tests.
- Legal terms stay as in English: section numbers (80C, 80CCD(1B), 234C), form names (ITR-2, Form 16, Form 26AS),
  Act names and years. A local term may come first with the English term in brackets.
- Every page says it is information, not advice, and that the English page prevails if the two differ.
- Fonts: system fonts only. No web fonts, CDNs or external URLs; a reader whose device has no font for the script
  sees the page in the browser's fallback.
- Direction: `dir` from `LANGS` (`rtl` for ur, sd, ks); numbers and amounts stay left-to-right inside rtl text.
- Hindi files are still reached through `tools/_hi_ui.py` and `tools/calc_hi.py` (thin shims) by build.py and other
  modules; new code should import `tools.i18n` directly. `hi/pages.py` is left empty: site.py builds the pages.
