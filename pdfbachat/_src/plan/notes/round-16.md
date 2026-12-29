# Round 16 design notes

Opened before writing this, at 360 and 1280 px: Resume builder, Highlight and annotate, Sign PDF, Grayscale PDF, Split PDF with its result, and the home page with its drawers. "Ready for the print shop" (174) was read in the code of its builder, since it was not on the test site yet.

Two of the five get smaller than the list says:

- **175 as a page of its own is not a good idea.** "Ready for the print shop" already counts sheets, sides, copies and colour pages. A second page would count the same things and could give another number. It becomes one part of that page, "What will it cost?".
- **128 exists in part.** "Rename files by pattern" can already save into a folder without writing over anything. That code is made common and used by the result of every tool.

## Shared rules

1. Works in every country. No country, bank, exam, court or money sign is taken for granted. If it matters, the person picks it, and the page remembers it.
2. Dates on screen are written with the month in letters, "29 Dec 2026". In file names they are "2026-12-29".
3. Paper is A4 or Letter. Start with Letter where the browser says United States or Canada and the clock of the device agrees (`paperHere` in `office-letters.js` does this), else A4. Always changeable.
4. Numbers: the page says how it reads "1.234,50" and "1,234.50". It never changes one into the other in silence. New code writes numbers in the browser's own form, not a fixed one: `toLocaleString()` without "en-IN".
5. The site's name never stands in a drawing, a sample, a file name or on paper. Say "this page" or "this site".
6. A check says what it found and where. It never says "all correct" or "safe to send", only what was found and what was not.
7. Words in short, plain English that translate well. No idioms. Leave room for words that are one third longer, and let the layout turn round for right-to-left languages: use `margin-inline`, `inset-inline`, `text-align: start`. Names, file names and passwords stand in `dir="auto"`.
8. **Large text and Stronger colours, for all five.** Test the widest case: Very large, Stronger, 360 px, light and dark. Then rows stack: label on top, value below, button last at full width. Nothing scrolls sideways. A state always has a sign and a word, never only a colour. In Stronger colours what is chosen gets a tick and a thick line. Text at least 14 px in Normal.
9. What was typed is never sent, and not kept unless the notes say so. A new thing that is kept gets a key for `clean.js` (line in the report, do not edit the file).

**Where each one lives**

| Idea | Home | Touches | Must not touch |
|---|---|---|---|
| 128 Save straight to a folder | Result of every tool with more than one file. No new page | `ui.js` (the row of buttons in `results`), `rename.js` (its own copy of the code goes), new `lib/to-folder.js` + css | `core.js` |
| 172 Signature place markers | Inside Highlight and annotate and Sign PDF. No new page | `editor.js`, new `lib/sign-flags.js` + css | `ui.js`, `forms.js` |
| 175 Printing cost guess | Inside Ready for the print shop. No new page | `print-shop.js`, new `lib/print-cost.js` + css | `colour-pages.js` (only imports it) |
| 176 Colour pages split out | New page | new `lib/colour-split.js` + css, new `lib/colour-pages.js`, `tools.mjs` line | `print-shop.js`, `ops-optimise.js` |
| 9 Several resumes | Inside Resume builder. No new page | `resume.js`, `advert.js` (exports only), new `lib/resumes.js` + css | `cover-letter.js` |

No two builders share a file. The regrouping of the home page, at the end, belongs to the joiner alone and comes last.

## 128. Save straight to a folder

**Where.** In the result, beside "Download all (ZIP)", when there are two files or more. Not for one file: there the browser's own download is just as short.

**What exists.** The result has "Download all (ZIP)", and "Download" for each file. `rename.js` has "Save into a folder": it asks for a folder, looks for names that are there already, offers a new folder in that case, can be stopped and says how many were saved. Take this out into `lib/to-folder.js` and let both use it. Rename must work as before.

**First screen.** One more button in the row: "Save to a folder". The computer asks for the folder. Then the line below says "40 files saved in “March bills”." The button turns into "Saved in “March bills”".

**The second time.** The button says "Save to “March bills”", with a small "Another folder" beside it. One tap. The browser may ask for leave once more on each visit; that is its own window, so do not explain it before, only if the answer is no: "The browser did not allow it. Save a ZIP, or choose the folder again."

**Phone.** Not shown on touch screens. Phones that can share have "Share" already. Nothing in grey, no word about it. **Computer.** Only where the browser can do it. In others the row looks as today. The questions of the page may say "Some browsers on a computer can save into a folder", without naming one.

**Odd cases.**
- Same name in the folder: never write over. Ask once, for all: "Put them in a new folder inside it", with the name "Split bill 2026-12-29", or "Cancel".
- Folder gone, disk full, stick pulled out: say how many are saved and which one failed, and keep the ZIP button.
- Two results one after the other: each may use the same folder.
- Open a ZIP and Workflow show results in their own way: leave them for later, unless they use the same `results`.
- System folders are refused by the browser: "Choose a folder of your own, such as one in Documents."

**Honest.** "Files are written on this computer. Nothing is sent." The number is counted after writing, not before. The remembered folder is a pointer, not a copy of files.

**Kept.** The pointer to one folder, in a small database of its own, `pdfbachat-folder`. For `clean.js`: "the folder you save to".

**Must be there:** the button, no writing over, stop, true count, Rename unchanged. **Can wait:** remembering the folder over visits, one folder for each tool, a ZIP opened into a folder.

**Test.** 40 parts of a split file; the same again into the same folder; stop in the middle; a name with letters of other scripts; a folder that was renamed in between; Tab and Enter only.

## 172. Signature place markers

**Where.** In the editor: a new mark "Sign here" in Highlight and annotate, first row, and in the row "More" of Edit PDF. The other half is in Sign PDF. No new page. Search words: sign here, signature flag, sticky, where to sign, tabs, initial here.

**What exists.** "Stamp" has eight fixed words and a free one. A stamp with "SIGN HERE" is possible today, but it becomes part of the page, so it is still there after signing. That is the fault to solve. Notes are already saved as real comments; the marks go the same way.

**The idea.** A mark that points, and goes away when the job is done.

**First screen, the office.** Choose "Sign here", tap the page. A small flag with an arrow stands beside that place. It says one of: "Sign here", "Initials here", "Date here", or own words. Below the page: "3 marks on 2 pages", with a list to jump from one to the next. "Save PDF" as today.

**First screen, the customer.** Open the file in Sign PDF. On top: "3 places to sign", "Go to the first". Each tap on "Next place" brings the next mark to the middle, and the right tool is chosen: signature, initials or date. A mark with something on it gets a tick. On saving: "The marks are taken out of the signed copy", with a tick that can be removed. This is what makes it better than a stamp.

**Look.** Yellow with dark letters and an arrow, about 32 by 9 mm. The arrow points at the line, the flag lies beside it and never over the place to sign. It stays inside the page; near the edge it changes sides. Black and white print: dark outline, so that it can be seen. Direction: for a right-to-left word the flag stands on the other side.

**Phone.** The tools row already scrolls to the side. "Sign here" goes in third place in Highlight and annotate, so that it is seen. Dragging needs 44 px, larger than the flag looks. **Computer.** As today, with the list of marks at the side of the page if there is room.

**Odd cases.**
- The customer prints it and signs by hand: the marks print. Good, that is their use.
- Another program is used to sign: the marks stay as comments and can be deleted there. Say so in the questions.
- The file has real signature boxes: count them as places too, but do not put a flag on them by itself.
- The file is already signed with a certificate: marks change the file and end that signature. Warn before saving.
- Pages turned or cut: the flag stands upright for the reader.
- Other tools (Flatten, To pictures) make the marks part of the page. Flatten says how many: "3 sign marks become part of the page."

**Honest.** "The marks show where to sign. They do not check who signs." Words in English unless changed; the own words are kept as last used, not sent.

**Must be there:** three kinds and own words, saved as removable marks, found and taken out by Sign PDF, "Next place". **Can wait:** a colour for each person, the list at the side, finding lines like "Signature: ____" by itself.

**Test.** Marks on 3 pages, one of them turned; sign all; look in the saved file that no mark is left and nothing else is gone, such as comments of others. Leave one unsigned: "1 place has no signature yet", with "Save anyway". Open it in a second program. Very large on 360 px.

## 175. Printing cost guess

**Where.** In "Ready for the print shop", under the number of sheets: a closed line, "What will it cost?". Search words of that page get: printing cost, price of copies, how much to print. Grayscale PDF gets one link to it.

**What exists.** That page knows pages, sides, copies, sheets, colour pages and empty pages. Only the rates are missing. All counting stays there, so there is one number and not two.

**First screen.** Open the line: two fields, "Black page" and "Colour page", with the hint "The price of one printed side, in your money". As soon as both are typed: "**About 23.40**", and below it how it comes: a short table with one row for each kind, such as "200 black sides, 0.05 each, 10.00" and "20 colour sides, 0.67 each, 13.40", so that it can be checked at the counter. No money sign and no example price: these differ in each place, and a made-up number looks like a promise.

**The useful part.** Under the sum, only if true, at most two lines, each with a button that sets it above:
- "All black and white: 12.40 less."
- "Two pages on a side: about half, letters get smaller."

**More.** "Other costs", such as binding, one field, counted once for each copy. "The shop counts sheets, not sides": a tick, because many shops do.

**Phone.** Two fields in one row, one below the other at Very large. `inputmode="decimal"`, comma and dot both work. The sum stands above the keyboard. **Computer.** In the right column under the stack.

**Odd cases.** Still counting colours: "At least 12.00, still looking at page 80 of 300". Only the black rate typed and the file has colour pages: "34 colour pages are not in this sum." A rate of 0 is allowed. Free pages at a library are not guessed. Pages with nearly no colour: see 176; shops may count them as colour, so say the number: "6 of them have very little colour. The shop may count them either way."

**Honest.** Always "about". "The shop's own count is the one that matters." Rounded to the smallest coin the person typed, no more digits than in the rates.

**Kept.** The rates, in `pb-rates`, since the same shop is used again. For `clean.js`: "printing prices you typed".

**Must be there:** two rates, the table, sides or sheets, the line about black and white. **Can wait:** other costs, "Two pages on a side", comparing two shops.

**Test.** 3 pages, both sides, 3 copies, counted by sides (9) and by sheets (6). 0,10 and 0.10. The sum changes at once with copies, sides and paper. Compare each number with the note for the shop on the same page.

## 176. Colour pages split out

**Where.** New page, "Split colour and black pages", in the group Print. Search words: colour pages, black and white pages, separate, cheaper copies, office printer. Links from Split PDF, Grayscale PDF and Ready for the print shop.

**What exists.** Split PDF cuts by pages, size, bookmarks, blank pages or a word, not by colour. `colourful` in `ops-optimise.js` says whether a page has colour, but three small dots are enough for a yes. For a scan on yellowish paper that means every page. That is good for making a file grey, and wrong here. So write a new measure in `lib/colour-pages.js` and leave the old one alone.

**First screen.** Choose a PDF. It looks by itself. Then two stacks with large numbers: "**34 colour**" and "**266 black**". Below them the pages, small, each with a word: "Colour", "Little colour", "Black". Tap a page to put it in the other stack. Then "Make two files".

**What counts.** A page is "Little colour" when only a small part has it, such as a blue link or a stamp. Ask once for all of them: "6 pages have very little colour. Print them black?" "Yes", "No, keep the colour". Yellowish or bluish paper of a scan is not colour: measure against the colour of the paper on that page. If a file is a scan, say "Scans can be judged wrongly. Look at the pages."

**The trap: both sides.** On both sides, two pages share a sheet. If page 5 goes to the colour file and page 6 to the black one, nothing fits together afterwards. So ask "How is it printed?" with "One side" and "Both sides". With both sides whole sheets move: "Page 6 goes with page 5, on the back." Empty backs are put in where needed, so that each file prints right. This must be there from the first day.

**The slip.** One page, A4 or Letter, made to be used with paper in the hand: "Start with the black stack. 1. Take 4 sheets of black, pages 1 to 8. 2. Take 1 sheet of colour, pages 9 and 10. 3. ..." with a box to tick at each line. On top the name of the file, number of sheets in both stacks, date "29 Dec 2026". It is its own file, so that it is not printed in colour by mistake.

**What you get.** Three files: "bill-colour.pdf", "bill-black.pdf", "bill-put-together.pdf". The black file is not made grey unless "Print them black" was said for some pages; those pages are made grey in it.

**Phone.** The two numbers side by side, pages in rows of three that wrap. Tapping changes the word and the sign, not only the frame. **Computer.** Left the stacks and the question, right the pages.

**Odd cases.** No colour: "No colour was found. The file can be printed as it is", no files made. All colour: the same. 300 pages: count goes up while it looks, with Stop. More than 40 lines on the slip: two columns, then a second page. Colour changes at every page: "The stacks change 120 times. Putting them together by hand takes long", before making. Page sizes mixed: keep them, each file as it is. Several PDFs: one after the other, not one slip for all. Forms and notes: keep what prints.

**Honest.** "This looks at the colours on the page. The machine at the office may count another way."

**Must be there:** both sides, the slip, tapping a page over, "Little colour", paper of scans. **Can wait:** small page numbers on pages that have none, several files at once.

**Test.** Pages: all black, a blue link, a red stamp, a photo, grey photo, yellowish scan, black text made of colour inks. One side and both sides with 5 and 6 pages. Put the files together again by the slip and compare with the first file: same pages, same order. Prints of 1 page.

## 9. Several resumes

**Where.** In Resume builder, above "1. Template": "Your resumes". The cover letter view gets one line, "Uses: Sales", put above it by `resume.js`, which holds both views.

**What exists.** One draft, kept under `pb-cv`. The cover letter, the advert check and "Clear this browser" read that same key. A new visitor gets a made-up person, and this example is saved as the draft as soon as the page opens. "Empty the form" and "Load the example" write over the only draft.

**First screen.** With one resume nothing is added but a line: "My resume" with "Make a copy for another job". That tap asks for a name, hint "Such as Sales or Office", and opens the copy. From then on small papers in a row: name, and "Changed 29 Dec 2026". The open one has a thick line, a tick and the word "Open". "New one" stands at the end.

**Each one.** "Rename", "Copy", "Delete", behind one button "More" on the open paper. Delete asks nothing but gives "Undo".

**The useful part.** In "Compare with a job advert", with two resumes or more: "Sales mentions 9 of 14 words. Office mentions 5 of 14." and "Open Sales". This answers the question the person has: which one do I send? The advert code can already count for one; let it count for each.

**A rule that saves face.** The name of the version is only for the person. It is never in the PDF, its title or its file name, or the employer reads "Backup, if nothing better". Say it at the field: "Only you see this name." If two are saved with the same file name, that is the browser's matter.

**Phone.** The papers stand in a row that wraps, two in a row, 56 px high or more. At Very large one below the other. More than four: a list with "Show all 7". **Computer.** One row above the form. The preview says which one it shows.

**Odd cases.**
- The old draft becomes the first resume, "My resume". The made-up example never counts as one and is not saved until something is typed.
- The key `pb-cv` stays the open resume in its old form, so that the cover letter and the advert go on working. The others go in `pb-cvs`. Changing over writes the open one back first.
- Two tabs: the newer change is not lost in silence. When a tab comes back and the stored one is newer: "This resume was changed in another tab", "Show that one".
- No room in storage: "This browser could not keep the copy", and the copy is not shown as kept.
- "Empty the form" empties only the open one, and says its name.
- The phone number changes: "Name and contact are also in 2 other resumes. Change them there too?" One tap, with Undo.
- The page is always A4 today, also in the LaTeX file. Take `paperHere` and let it be changed; since this round opens the file, do it now.

**Honest.** "Kept in this browser only. Save the PDF, or it is gone when the browser is cleared." The count of words is a count, not a chance of getting the job.

**Must be there:** copy, name, change, delete with Undo, old draft safe, version name never in the file, A4 and Letter. **Can wait:** the advert compared with all, changing the contact in all, two previews beside each other on a computer, saving all to a file and opening it again.

**Test.** A draft from before this round opens unchanged. Copy, change both, reload, change over ten times quickly while typing: nothing mixed. Letter view uses the open one. Look into the PDF for the version name: not there. Clear this browser counts them: "3 resumes". Arabic name and very long version name at 360 px.

## Shared rules for the joiner

- **Order.** 176 first, because it brings `lib/colour-pages.js`. Then 175, which uses its count in `print-shop.js`. Then 172 and 9, in any order. 128 last of the five, because the result of every tool goes through `ui.js`; run all tests after it.
- **One count of colour.** After 176 is in, `print-shop.js` takes "Colour", "Little colour" and "Black" from `colour-pages.js`. Grayscale and "Why it is still big" keep `colourful`. The two print pages must give the same number for the same file: test it.
- If 174 is not joined yet, 175 waits. It is never built as a page of its own instead.
- `tools.mjs`: one new line (176), search words (172, 175, 9), links. `clean.js`: `pdfbachat-folder`, `pb-rates`, `pb-cvs`; the wording for resumes counts them. Builders report these, the joiner writes them.
- Names of keys and databases stay in the form used today, also when the site gets another name, or people lose what they kept. No name of the site in new words, file names or on the slip. The ZIP of results is still called after the site in `ui.js`: take the name of the first file instead, "bill-parts.zip".
- Smallest first if time is short: 175, 128, 9, 172, 176. Not to be left out: both sides in 176, and taking the marks away in 172. Without these two the features do harm.

## Home page: drawers by job

**Why.** There are 127 tools at the start of this round, about 131 after it. Seen today on a phone: nine drawers, the largest opens to about 2,000 px, five to six screens. "Optimise" holds passport photos beside PDF repair. "Business" holds a medicine chart, an emergency card and a resume. "Share and draw" has two tools. People look for a job, not for a kind of program.

**The groups.** Twelve, each tool in one of them only, so that the numbers are right and nothing is found twice. Tools with * come from rounds 15 and 16.

| Group | Address | Line below | Tools | Which |
|---|---|---|---|---|
| **Arrange pages** | `pages` | Merge, split, turn, number | 15 | Merge PDF, Split PDF, Split in half, Organise pages, Extract pages, Delete pages, Rotate PDF, Crop PDF, Remove blank pages, Mix PDFs, Reverse pages, Flip PDF, Page numbers, Header and footer, Bookmarks editor |
| **Fill in, sign and mark** | `write` | Text, forms, signature | 10 | Edit PDF, Fill PDF form, Sign PDF, Highlight and annotate, Write a PDF, Create PDF form, Watermark PDF, Add a QR code, Edit metadata, Flatten PDF |
| **Smaller and easier to read** | `smaller` | Compress, read scans, repair | 9 | Compress PDF, PDF space report, OCR PDF, Can the text be copied?, Repair PDF, Dark mode PDF, PDF reader, Read aloud, Translate PDF |
| **Turn into PDF** | `to-pdf` | Word, Excel, photos | 12 | Images to PDF, Scan to PDF, Both sides on one page, Word to PDF, Excel to PDF, PowerPoint to PDF, HTML to PDF, Markdown to PDF, Text to PDF, CSV to PDF, EPUB to PDF, Handwriting to PDF |
| **Turn PDF into** | `from-pdf` | Word, Excel, pictures | 16 | PDF to Word, PDF to Excel, PDF to PowerPoint, PDF to JPG, PDF to PNG, PDF to WebP, PDF to TIFF, PDF to long image, Extract images, PDF to text, PDF to HTML, PDF to Markdown, PDF to CSV, PDF to JSON, PDF to EPUB, PDF to audio |
| **Photos and signatures** | `photos` | Size, crop, words, arrows | 8 | Photo and signature fitter, Compress images, Convert images, Crop and straighten a picture, Words from a picture, Arrows and labels on pictures, Signature cleaner for forms, Thumbmark maker |
| **Keep it private** | `private` | Lock, hide, check | 13 | Protect PDF, Unlock PDF, Redact PDF, Redaction checker, Hide parts of a photo, Aadhaar number cover, What does this photo tell?, Privacy scanner, Clean hidden data, Is this file for this person?, Where do the links lead?, File fingerprint, Clear this browser |
| **Print** | `print` | Less paper, less ink | 6 | Ready for the print shop*, Split colour and black pages*, Pages per sheet, Booklet, Resize pages, Grayscale PDF |
| **Many files and office work** | `office` | Search, rename, ZIP, letters | 14 | Workflow builder, Search many PDFs, Quick facts on many files, Rename files by pattern, Open a ZIP, Files to ZIP, Upload pack, Compare PDFs, Form letters for many people, Letterhead and overlay, Bates numbering, Cover sheets for exhibits*, Audio to text, Whiteboard |
| **Shop and money** | `shop` | Bills, prices, receipts | 10 | GST invoice, Receipt book, Shop billing, Customer dues book, Price list and menu maker, Shelf price labels, UPI counter card, Bills to expense claim, Statement search and total, GST filing prep |
| **Study and teach** | `study` | Notes, summaries, worksheets | 12 | Summarise PDF, Chat with PDF, Flashcards from PDF, Highlights to study sheet, Notes beside the slides, Assignment front page, Graph and practice paper, Bubble answer sheets, Certificates for a class, Word count, Text to handwriting, PDF to handwriting |
| **Home and family** | `family` | Health, papers, jobs | 6 | Household papers index, Medicine chart, Emergency card, Resume builder, Passport photo print sheet, Send files directly |

**Order.** As above: the most used jobs first. On a computer that is four rows of three with no gap.

**Names to look at.** "Aadhaar number cover", "GST invoice", "GST filing prep" and "UPI counter card" are for one country. They stay, in their groups, but at the end of the list and with the country in the line below: "For India". The quick link "GST invoice" under the tools changes to "Resume builder". The hint in the search field has one Hindi word; use "Try merge, 200 KB, Word" for all, search still knows the Hindi words.

**Home and family** starts with six. Coming ideas for the home go there, so it grows. Its line says "Health, papers, jobs", in the colour not used by its neighbours.

**On a phone.**
- One column of drawers, 64 px each, with sign, name and one line. Twelve are about 850 px. The search field stays above them, and the lower menu still leads to it.
- One open at a time, as today. It opens in place, and its head moves to the top of the screen, so that the list starts where the eyes are.
- In a drawer the tools become rows, not cards: sign, name, one short line, 56 px. The largest, 16 tools, is then about 900 px instead of 2,000. The head stays at the top while its list is on the screen, with the arrow to close it.
- The first three rows are the most used ones in that group, fixed by us, not changing by themselves.
- At Very large the line below the name goes away before the name is cut.

**On a computer.** Three columns of drawers. An open one takes the full width below its row, with cards in three columns as now. The others stay where they are.

**What must go on working.**
- Old addresses such as `#organise`, `#edit`, `#optimise`, `#security`, `#business`, `#share`, `#ai` open the group that now holds most of their tools: Arrange pages, Fill in sign and mark, Smaller and easier to read, Keep it private, Shop and money, Many files and office work, Study and teach. `#to-pdf` and `#from-pdf` stay.
- The way back on top of each tool page and "More in ..." come from the same groups. "More in ..." shows six neighbours: look that they fit, mainly in "Many files and office work".
- Addresses of tools do not change. Favourites and last used tools keep their ids.
- The picker in Open a ZIP has its own groups. Leave it for now.
- "Clear this browser" stands also at the foot of each page, so its place in "Keep it private" is enough.

**What it touches.** `tools.mjs` (`cats` and the group of each tool), `build.mjs`, `home.js`, `site.css`. The joiner does it alone, after the five are in, as one change with its own test: every tool is in exactly one group, every number is right, every old address opens a drawer, keyboard from the search field through the drawers, 360 px at Very large, right-to-left.

**Can wait.** Small headings inside the drawer "Turn PDF into" (documents, pictures, data), and a line "See also" from one group to the next.
