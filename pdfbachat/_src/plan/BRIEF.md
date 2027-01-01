# Builder brief: PDFBachat, one round of five

PDFBachat is a live site of 100+ PDF tools that run fully in the browser. Code: `pdfbachat/` in your worktree. You build ONE feature. Other builders work at the same time in their own worktrees.

## Read first
- `assets/lib/ui.js` (dropzone, fields, results, runner, handTo, busy), `assets/lib/core.js` (el, L loaders, intake, embedPic, drawLine, toBytes), `assets/tool.js` (how a tool mounts), `assets/site.css`, one existing module close to yours, and `_src/tools.mjs` (entry format).
- The idea entry for your feature is in your task text.
- The designer's notes: the notes file named in your task: your section and the shared rules. Follow them. If a note cannot work, do the nearest thing and say so in your report.
- Newest tools to match in feel: `assets/lib/sheet.js`, `words.js`, `find.js`, `cover.js` (+ .css). Use `details.plus` for "More ways to adjust", `toDesk()` for "Put on the desk", `toast(msg, {label, run})` for undo.

## Rules
- Own code only. No new library, no code from GitHub or other sites, no outside service or API. Name no other PDF site anywhere. Files never leave the device.
- Honest wording. Nothing that promises acceptance by a form, or legal, tax or security safety. Never invent official limits: the user types them.
- Look: the desk theme through the existing classes and CSS tokens (`.plate .work .step .fld .btn .run .acts .note .small`). The main action goes in `section.step.run` so it stays on screen. No hard-coded theme colours except on pictures of paper. Must read well in light and dark.
- 360 px phone with no sideways scroll, 44 px touch targets, everything possible by keyboard (each drag has a button or arrow-key version), visible labels, errors in plain words through `UserError` / `meter.fail`.
- Copy: short plain English for non-technical people, sentence case, no exclamation marks, no em dashes.
- Match the repo's compact code style, with a short comment at the top of each new file.

## Files
- Edit only the files your task names. Never edit `site.css`, `build.mjs`, or anything outside `pdfbachat/`.
- All styles end up in one file. Give your module a short class name nobody else has (`grep -rn "\.xx\b" pdfbachat/assets --include=*.css` finds nothing); the build stops if two modules share one.
- Builders of new tools: you need a `T(...)` line in `_src/tools.mjs` and Hindi/Hinglish words in its `hindi` map to test. Add them in your worktree but do NOT commit `_src/tools.mjs`; give the exact lines in your report. Put its id also into one group's `has` list at the top of that file, or the build stops (say in the report which group and place). In an answer, `[[tool-id]]` becomes a link to that tool. Use icon names that exist in `_src/icons.mjs`.
- Run `node pdfbachat/_src/build.mjs` to test. Do NOT commit what it generates. Commit only your own source files (`git add` by name), on your worktree's branch. Never push, never merge, no pull request.
- Commit message ends with:
  `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`
  `Claude-Session: https://claude.ai/code/session_01JbQBspx5sZo9JvtN3VGVqp`

## Test for real
- Serve your worktree root: `python3 -m http.server <your port> & echo $! > <pidfile in your scratch folder>`. Stop only that pid at the end.
- Playwright: `require('playwright')` works anywhere, no install, no options. One browser at a time (the builders share the machine). Run every browser script through `/tmp/claude-0/s/941905390207/scratchpad/build/slot node x.js`, which allows 3 at once. Keep each command under a minute.
- Drive the feature end to end and check the saved FILE, not only the screen (python3 has pypdf and PIL). Cover: the normal path, wrong or odd input, 360 px and 1280 px, dark, keyboard only. Zero page errors.
- Look at your own screenshots with Read and fix what looks off.
- Sample files: `/tmp/claude-0/s/941905390207/scratchpad/` has a.pdf (4 pages, mixed directions), b.pdf, scan.pdf, locked.pdf (password pw), sc-1.png, md.docx. Make others yourself.

## Learned in earlier rounds, check yours for these
- Opening a second file must clear the result and text of the first at once.
- Say only what was done. After hand edits, do not claim everything was found or removed.
- Test with samples you did not tune on, and with files passed from the desk (`home.js` papers, then a tool).
- An upgrade of an existing tool must leave its normal path, saved data and backups working. Old saved data must still open.
- New stored data needs a key in `assets/lib/clean.js` (NAMES and the right group). Give the line in your report, do not edit it. Money or customer records belong with bills and invoices: protected, with a backup and restore.
- File details read: name, size, then pages or pixels.

## Report (under 250 words)
What works and how you checked it (real numbers), what you did not test, known limits, commit hash and branch, worktree path, the tools.mjs lines, which file kinds the tool opens (pdf, pic, word, ...), and paths of 2 screenshots (one phone, one desktop). Do not claim anything you did not run. Do not spawn other agents.
