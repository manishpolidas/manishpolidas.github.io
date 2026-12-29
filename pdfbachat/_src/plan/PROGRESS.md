# The 200 ideas: where we are

The owner wants all 200 built, five a round (rounds.json), without waiting for a new OK each time. Each round:
1. The designer (`genz-designer`) writes notes for the features.
2. Up to 5 agents at once build them, following BRIEF.md.
3. Join on `claude/exciting-fermat-wah5bu`, run `node pdfbachat/_src/build.mjs`, test every page and tool.
4. The designer uses the result. Fix what they find.
5. Merge main in, push to main, check "pages build and deployment", tell the owner with computer and phone pictures.

Rules: our own code only, no outside service, no other PDF site named, no pull requests, files stay on the device.

- Rounds 1 to 8: live (47179361). 113 tools, 43 ideas.
- Hindi letters fix went live on its own (f3f5ec62).
- Round 9: 37, 38, 54, 62 (e0f6278a) and 135 (39fcaa6f) are live. 115 tools, 48 ideas.
- Round 10: 40, 42, 63, 65 are live. 117 tools, 52 ideas.
- 188 (phone sharing) is built but HELD for the owner: held/188-phone-sharing.patch. If the service worker is gone while the app is installed, a shared file is sent to the web host, which breaks "nothing leaves this device". Do not join without a clear yes. Once live, sw.js must never be rolled back.
- Round 11: 43, 66, 67, 85 are live. 120 tools, 56 ideas.
- Round 12: 79, 86, 88, 102, 104, 120 are live. 123 tools, 62 ideas.
- Round 13: 89, 108, 121, 142, 145 are live. 126 tools, 67 ideas.
- Round 14: 119, 139, 147, 156, 162 are live. 127 tools, 72 ideas.
- Round 15: 126, 158, 164, 167, 174 are live. 130 tools, 77 ideas.
- Round 16: notes ready. 176 built, 172 and 9 being built, then 175, 128 and the new home drawers. More languages for reading scans being built.
- 29 Dec 2026: the owner wants a new name (Foldzi, Papoodle, Fixapage, Foldadoc, Docmuffin were offered, .com free that day) and an international market. No choice yet. New designs must work in every country.
- Rounds 7 to 12: designer notes in notes/.

Designer ideas outside the 200, waiting for the owner: read my form's rules, what changed on my form, signature size check, two-person check, paper to calendar, call-out mode, hand-over slip, explain this file name, mixed photo sheet, words to message, saved searches, matches as a table, leaving reminder, doubtful numbers first, one total across several statements, one saved list of people, roll-call sheet, printed collection round.
Small designer extras not done yet: Repair starts by itself when opened from a fix button, study sheet colour buttons in one scrolling row on phones, month and year side by side in repeat invoice.
Home page: at about 120 tools, replace the file-type drawers with jobs (Forms and ID, Shop and bills, Study, Print, Home papers, Fix a PDF).

## Open a ZIP (the owner's own idea, before round 10)
Live. Left for later: 12 tools in "All tools" have no drawing; two names that differ only in capitals are renamed without telling; "Keep them" system files are not counted on the "Zipped up" card; an added picture could start smaller and in an empty place. Not tested on a real phone or in Safari.

## More languages for reading scans (needed for an international site, not one of the 200)
Reading knows only English and seven Indian languages. The same source and kind of data (npm `@tesseract.js-data/<code>`, folder 4.0.0_best_int) exists for spa fra deu por ita nld pol tur rus ukr ara ind vie chi_sim jpn kor, 0.7 to 3 MB each, loaded only when chosen. To build: `LANGS` in core.js and every list that uses it, the hidden text layer for non-Latin letters, right-to-left, a sensible first choice from the browser's language.
