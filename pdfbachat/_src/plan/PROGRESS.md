# The 200 ideas: where we are

The 200 ideas are paused (see the last line). When they go on: five a round (rounds.json). Each round:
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
- Round 16: 9, 128, 172, 175, 176 are live, with 24 languages for reading scans and 12 home page groups by job. 131 tools, 82 ideas.
- Round 17: 12, 15, 146, 177, 178 are live. 135 tools, 87 ideas.
- Round 18: 16, 21, 150, 180, 181 are live. 136 tools, 92 ideas.
- Round 19: 25, 39, 50, 183 are live. 139 tools, 96 ideas. 152 goes live with round 20.
- Round 20: 51, 64, 80 are live. 141 tools, 99 ideas.
- Round 21, first part: 71, 75, 152 are live. 142 tools, 102 ideas.
- Round 21, second part, with 115 and 194 of round 22: 87, 115, 189, 192, 194 are live. 143 tools, 107 ideas.
- Rounds 21 to 23, third part: 82, 95, 101, 114, 124 are live. 144 tools, 112 ideas.
- Rounds 22 and 23, fourth part: 122, 129, 137 are live. 146 tools, 115 ideas.
- Rounds 23 to 25, with four themes (Lilac, Midnight, Sky, Writer; Desk stays the default): 99, 138, 140, 161, 168, 170, 200 are live. 150 tools, 122 ideas.
- From the reviews the owner sent (not one of the 200): "Check before you send" is live, said yes to on 30 December. 151 tools. Proposed next, not yet agreed: application helper, fill my details once, my papers, Ctrl+K with recent tools and a privacy label.
- Asked for by the owner: "Papers for an application" (application-papers, apply.js, rules in apply-rules.js). Six Indian lists read from official documents on 30 December 2026: passport, PAN, JEE Main 2027, NEET UG 2026, IBPS PO 2026, UPSC. Each needs a new look when a new bulletin comes out. Left out because no official size was found: voter ID, driving licence, National Scholarship Portal.
- 30 Dec 2026, privacy fix: Clean PDF kept removed attachments and hidden comments inside the file; Redact PDF wrote words that cannot be seen, and typed passwords, into the new file as text. Also Repair PDF (fonts kept) and Timed practice (answer keys). Still open: Timed practice does not report ready for offline use, older than this fix.
- Big check of all tools, first part live (30 Dec): GST split and rounding, sideways phone photos, bookmarks and form boxes kept when joining, card numbers found next to dates, Arabic word order, PowerPoint subtitles, Excel formulas without results, Compare notes, plainer words, licence texts, Hindi words. Still open: see the next part.
- 30 Dec, fix: number-cover finds typed ID numbers again (it had stopped after a change in redact.js); Clean PDF takes the place out of photos that are packed twice, and says when it breaks a signature.
- "My details" is live (30 Dec): type name, address and more once in my-details, then one tap in Fill PDF form, Edit PDF, resume, cover letter, office letters, biodata, emergency card, front page. Rules: details.js, details-match.js (test-details.mjs), boxes of other people stay empty, ID and bank numbers always ask.
- "PDF to audio" removed on 30 December, the owner said yes: its voice held eSpeak NG (GPL-3.0). speech.js was put together again without it, only for Audio to text. Old links go to Read aloud. The PDFBachat sitemap is in the root robots.txt.
- 30 Dec, phone layout check of all 152 tools: 20 fixes (long file names wrap, main button at the foot in Crop, Bookmarks and Thumbmark, signature box buttons always seen, chosen options not cut).
- 30 Dec, keyboard and screen reader check: 12 fixes (result and errors are said and get the focus, fields no longer hidden under the yellow bar, Delete keeps its place in page lists). Open: focus after Compare and Translate, tabs of the signature window with arrow keys.
- Offline use, 6 fixes: an outdated engine file is replaced, a full storage no longer stops pages from opening, Timed practice can be made ready, clear messages for no room, a busy server and a page that is not saved.
- Bills and invoices, 14 fixes: discount near .50, next bill starts empty, credit note without pay code, double press, year in the number, place of supply follows the own state, export is outside India, reverse charge states the amount without GST, and more.
- Speed, 23 edits: page scripts named in the head, the style file fetched once, offline storing waits for the page, photos in Merge and pages in the reader let go of memory, long jobs pause so that Stop works, no jump when a tool appears.
- Six faults from use: long WebP pictures were cut off, filled form boxes were lost in Flip, Pages per sheet, Booklet, Poster and Dark pages, tables of different months were joined, Thumbmark maker messages, file size in Check before you send.
- Code reading, 6 faults: page numbers on PDFs with an odd crop box, receipt date after midnight, corrected text in Words from a picture, camera left on, reader memory, moving GIF says so.
- Other countries, 11 faults: decimal comma in invoices, orders, billing, price list, labels and sums; Arabic and Hebrew punctuation in saved PDFs; Letter paper where it is usual; month names on the claim sheet; rupee tools say so.
- Last design round, 9 fixes: Edit PDF says whose details are placed and what is already filled, ID numbers start hidden, messages in Merge stand above the button, clearer words for reverse charge, spacing. All check rounds are finished.
- From the fourth review (30 Dec): the "Next" line follows the tool that was used and now also stands under pictures; Workflow has four more recipes, Copy, "You get", and keeps what was made before a step that fails; a PDF on the desk shows three tools; "Apply for something" is a task; "This site" stands first in the menu. Counting what visitors do was left out: the site says it does not track.
- My papers (30 Dec): papers a person uses often, kept in this browser, with a password if they like (AES-GCM, names hidden too). Reads the kind and the end date, searches the text, puts papers on the desk, saves and restores a ZIP copy, end dates to the calendar. It has its own row in Clear this browser and in Move to another device. Reviewed by the designer. Workflow recipes can be saved as a file and opened again.
- Safety check (30 Dec): Upload pack opens a made file as the type that was proved, spreadsheet files guard against formulas after a space or tab. A content policy for every page is ready on branch rv14 (906686c42) and waits for a look at Safari and Firefox.
- Ten small file faults fixed (30 Dec): files of the same name in PDF to Markdown, fingerprints and ZIP; moving pictures are named as such; PDF to TIFF no longer freezes; unreadable TIFF pages and empty files are named; dpi mark in saved pictures; web pages made only by scripts; page numbers and watermarks land right on pages that leave their drawing state open.
- Safari and Firefox (30 Dec), by reading the code, with features switched off, and in WebKitGTK: a very large picture on an iPhone (up to iOS 17) no longer comes out black or white; private windows are told what cannot be kept; My papers locks after a phone slept; browsers that are too old are told so; no WebP writing in Safari; an iPad that calls itself a Mac. Not run in Safari or Firefox themselves. The content policy still waits for a try in Firefox (proposal in the notes of that round: worker-src added, base-uri left out).
- Phone experience (30 Dec): Add text works with the phone on its side, the main button of Scan to PDF and Read aloud stays in reach, messages never cover the main button, lower bars when the screen is short, one row of buttons in the PDF reader, larger touch areas, one tap opens the search. While typing in Edit PDF the frame stays around the text.
- Slow, broken and interrupted use (30 Dec): a page whose parts are late or missing says so and offers Try again, long jobs go on in a tab behind another one, leaving a job that ran over ten seconds asks first, stalled downloads are named, clear pages without JavaScript.
- Guided journeys (30 Dec), in Papers for an application: job, college, passport, bank, visa and papers for printing, for any country, clearly named as general lists. Files are put on each paper, then numbered steps open the right tool with the files in it and lead back. A bar keeps the next step in reach. Reviewed by the designer. Not yet: taking files straight from My papers.
- Quick search, names, next steps, Letter paper (30 Dec): Ctrl+K, Cmd+K or "/" finds a tool on every page (quick.js), focus stays after a job; the result band names the file and remade files count on (-signed-2); the Next line follows what is in the file (pictures without words, size, saved limits); US Letter beside A4 in certificates, price list, medicine chart, emergency card, letters, claim, dues book and receipts.
- Other currencies (30 Dec): receipt book, dues book and expense claim in 68 currencies (currency.js), the usual one of the region first, one currency for a book, nothing is ever converted. GST and UPI tools stay in rupees.
- Search wording (30 Dec): headings and descriptions for search engines live in _src/words.mjs, menus keep the short names from tools.mjs (data-n on the h1 holds the short name for scripts). Start page heading "Free PDF tools. No upload.", group "Straight to one job", lang=en, clear-browser and move-device out of the search engines, remove-password points to unlock-pdf.
- Pages for exact jobs (30 Dec): compress image to 20, 50, 100 and 200 KB, signature to 20 KB, WebP to JPG, PNG to JPG, JPG to PNG, compress PDF to 5 MB. The page sets the size or format (preset), last choices are neither read nor kept there. Facts in the answers were measured with our own tools. No more sizes: that would be doorway pages.
- Pages that jumped while loading (30 Dec): the tool box keeps one screen of height until the tool is up (site.css, tool.js), and tools that start with their button bar get the short heading from the start (list in build.mjs). Still over 0.1: a tool opened with a file from another tool.
- Workflow, from the sixth review (30 Dec): try the steps on one file or a sample page, a list with the state of each file, Pause, Stop and Try again for failed ones only, pinned recipes, recipe files are shown step by step before use, new step that names a file by its date or first line (pile.js). Ready recipes can be pinned only once saved.
- My papers, from the sixth review (30 Dec): a copy locked with a password (.mypapers, mine-copy.js) beside the plain ZIP, every file checked when it is put back, when the last copy was saved, space used, search in every page with page links, words of scans read on request, order and filters, three earlier versions of a paper.
- My papers in other tools (30 Dec): mine-pick.js, a window From My papers in Papers for an application, Upload pack and Workflow, and Keep in My papers under results. Several applications side by side with name and last date, files measured, one ZIP with a first page that lists the papers.
- Next step (30 Dec): the table is lib/next.js, checked by _src/test-next.mjs. 116 tools have a line, 37 have none for a written reason. A result can be downloaded again from the next tool and after Back.
- Ground (30 Dec): sw.js asks the site for the newest page (an old start page could stand beside new tools for ten minutes or on slow internet), a yellow line tells when a page is older than the site, date and number of the version at the foot (kept in sw.js), check-site.mjs stops the build when a count or link differs, check-safe.mjs and engines.json before each release. Hole closed: saved delivery challans and purchase orders could carry marks that ran as code. About says what does not work well, and has Copy what happened. Open: photos cut in half are not named.
- Designer on this round (30 Dec): Workflow and My papers with applications reviewed and fixed. Left as ideas: one line for several end date questions, Try again could open the step whose choice was wrong, Add in an application could offer My papers first, Upload pack's tall bar.
- Compare PDFs (30 Dec): changes in groups that can be switched off, amounts, dates and not first, tables by row and column, pictures, stamps, signatures and pen marks (differs.js), writing style, facts about the files. Scans are laid over each other. Weak: a pale highlight on a scan, small findings between two prints of the same web page.
- Answers on thin pages (30 Dec): 191 questions on 70 pages, each fact read in the code or measured. Sharing picture assets/share.png, 1200 by 630, no tool count in it. If a tool changes, its answers have to be read again.
- The designer's leftovers (30 Dec): end dates checked one by one, an application offers a matching paper from My papers first, lower bar in Upload pack on phones, Workflow leads to the step whose choice was wrong, badly read letters stay out of Check these first in Compare, a JPG or PNG that is cut off is named (cutOff in core.js) and can still be used.
- Redact, privacy scanner and check before sending share private.js: phone numbers of all countries, ID and tax numbers of 12 countries, doubtful ones offered apart (test-private.mjs). PNG goes into a PDF at its own size (png-pdf.js), chapter headings stay in Markdown and EPUB, {date} has the month in letters.
- PAUSED by the owner on 30 December: start no new ideas until they say so. Still open: 163, 197, 52, 169, 186 and the later rounds.
- 29 Dec 2026: the owner wants a new name (Foldzi, Papoodle, Fixapage, Foldadoc, Docmuffin were offered, .com free that day) and an international market. No choice yet. New designs must work in every country.
- Rounds 7 to 12: designer notes in notes/.

Designer ideas outside the 200, waiting for the owner: read my form's rules, what changed on my form, signature size check, two-person check, paper to calendar, call-out mode, hand-over slip, explain this file name, mixed photo sheet, words to message, saved searches, matches as a table, leaving reminder, doubtful numbers first, one total across several statements, one saved list of people, roll-call sheet, printed collection round.
Small designer extras not done yet: Repair starts by itself when opened from a fix button, study sheet colour buttons in one scrolling row on phones, month and year side by side in repeat invoice.
Home page: the groups by job are live since round 16. A new tool goes into one group's list in tools.mjs.

## Open a ZIP (the owner's own idea, before round 10)
Live. Left for later: 12 tools in "All tools" have no drawing; two names that differ only in capitals are renamed without telling; "Keep them" system files are not counted on the "Zipped up" card; an added picture could start smaller and in an empty place. Not tested on a real phone or in Safari.

## More languages for reading scans (needed for an international site, not one of the 200)
Built: 24 languages, lists in lib/langs.js (own names, the last used and the browser's first). A file loads only when it is chosen. Limits: no traditional Chinese, no writing from top to bottom, Korean mixed with English is the weakest, Arabic tested in one font. Handwriting output keeps to the languages its pens have. Not tested on real papers, only on scans we made.
