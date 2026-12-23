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
   Start from Hindi's English keys and regexes (the English is the same for every language) and translate the values
   and templates.
2. Set `enabled=True` in `LANGS` and `ENABLED = True` in the package only when the pages are ready (both are needed).
   Build integration (pages, script, hreflang, picker) is done once per language in later phases, not here.
3. Coverage: a page publishes only when its table covers at least **0.97** of the English texts on it and of what its
   calculator writes for the test inputs (`Table.coverage()`; the rest stays in English). Add the page's input sets
   to the language's figure-match test, as `tests/hindi.js` does for Hindi.
4. STATUS stays `"draft"` until a native speaker has gone through `REVIEW.md`; then `"reviewed"`.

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
  modules; new code should import `tools.i18n` directly.
