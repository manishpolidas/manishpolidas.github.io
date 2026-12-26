# Skins (looks): the contract for skin authors

A visitor picks a look in the header (the palette button) or on My TaxBachat. The choice is saved in
localStorage `tb-skin` and sets `<html data-skin="calm|editorial|soft">`. Classic (the current design) has
NO attribute and must stay pixel-identical. Light/dark is separate (`data-theme`, or the device setting).
`TB.skin()`, `TB.setSkin(name)` and a `tb-skin` event live in static/site.js beside `TB.setTheme`.
The browser-bar colour is read from computed `--bg`, so a skin never lists it.

## Files and how they ship
- One file per skin: `static/skins/calm.css`, `editorial.css`, `soft.css`.
- build.py writes each `static/skins/NAME.css` (followed by `static/i18n.css` again, so the rule order is base, skin,
  i18n as before) to `assets/skins/NAME.css`. It is not in `site.css`: classic visitors never download a skin. The
  inline script right after the site.css link (`skin_css_js()` in build.py) writes the saved look's stylesheet in
  before first paint, so a skin still loads after the base rules (equal-or-higher specificity wins) with no flash;
  `TB.setSkin` in static/site.js adds the stylesheet of a look picked later.
- Add a skin: (1) create `static/skins/NAME.css`; (2) add NAME to `SKINS` in static/site.js, to the two
  checks in `THEME_JS` and to `LOOKS` (label and 3 swatch colours) in build.py; (3) add the Hindi label to
  `tools/_hi_ui.py`; (4) add NAME to tests/skins.js. Rebuild and run the chain.

## Rules
1. Every rule is scoped under `:root[data-skin=NAME]`, or is a descendant selector of it
   (`:root[data-skin=NAME] .plate{...}`). Nothing may leak to classic or to other skins.
2. Light variables: `:root[data-skin=NAME]{...}`.
3. Dark variables go in BOTH `:root[data-skin=NAME][data-theme=dark]{...}` and
   `@media(prefers-color-scheme:dark){:root[data-skin=NAME]:not([data-theme=light]){...}}` (same values).
4. No external URLs (no CDN, no @import, no remote images). Fonts: the site's Barlow only. `data:` URIs are fine.
5. Keep WCAG AA contrast (4.5:1 text, 3:1 borders and focus) in light and dark; keep 44px tap targets on phones.
6. No horizontal overflow at 390px. Do not hide content or change meaning; style only.
7. Do not edit site.css, markup or JS to make a skin work; if a hook is missing, ask for it here.

## Custom properties in :root (override these first)
`--bg` page, `--face` card/panel, `--ink` text, `--muted` secondary text, `--rule` borders, `--hair` thin
dividers, `--acc` accent fill, `--accText` accent used as text, `--green` good/winner, `--red` error,
`--paper` input fields and raised surfaces, `--onInk` text on ink, `--onAcc` text on accent, `--r` radius
(6px), `--chev` select arrow (a data: SVG: redo its stroke colour when `--ink` changes), `--f` body font,
`--c` condensed heading font. `color-scheme` is set per mode: set it in your dark block too.

## Main components (selectors used across pages)
- `body`, `main`, `.w` content wrapper (max width and side padding), `h1`, `h2`, `.lede` intro paragraph, `.crumb` breadcrumb.
- Header: `header`, `.bar` bar row, `.logo`, `nav.links` (links, `a.mine`, `.yr` year select), `details.menu`
  (`summary`, `.mp` mega panel), `.theme` dark switch, `.skip` skip link.
- Look picker: `details.look#look` (`summary` with `.lkg` glyph), `.lp` popover, `.lklist` radio group,
  `label.lk` option (`.sw` swatch with three `i`, `.lkn` name); also inside `#my-look` on My TaxBachat.
- Buttons: `.btn` (`.acc` primary, `.ghost`, `.small`), `.lnk` text button, `.pill`, `.seg` toggle group, `.tog`.
- Forms: `.fld` row (label + input; `.sg`, `.ar`, `.ck` variants), `.fs` fieldset, `input[type=text]`,
  `select`, `textarea`, `.hint`, `.fhint`, `.fx`.
- Cards and panels: `.plate` bordered card, `.panel`, `.sheet`, `.how`, `.facts`, `.flags`.
- Calculator: `.calc` two-column grid (`form` left), `.out` sticky result column, `.res` result line and
  actions, `.vs` old-vs-new comparison (`.grid`), `.verdict`, `.hl` highlighted figure, `.bars`/`.dial` charts.
- Tables: `.tscroll` scroll wrapper, `table`, `.tfoot`, `.tdl` definition list, `.datasheet`.
- Lists and hubs: `.tcards` calculator hub grid (`a > b, span, i`), `.tgrp` group, `.sec` section with `h2`,
  `.it` / `.nm` / `.ds` break list item, `.strow`, `.topics` and `.who` filter rails, `.tags`, `.faq`/`.myths`
  (`details`), `.steps`, `.bullets`, `.prose`.
- Home: `.hero` (big `h1`), `.band`, `.find` search, `.jump`, `.rail`, `.countdown`.
- My TaxBachat: `.my-app`, `.my-sec`, `.my-chips`, `#my-look`.
- Footer: `footer` (links, `.tb-priv` privacy line), `#tb-notice` toast, `.yrnote` year banner.
- Markup you must not rely on: generated class names inside `static/t/*.js` output may change; prefer the above.
