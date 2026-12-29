# Round 25 design notes

Opened before writing this, on port 8203 at 360 wide, 29 December 2026: Write a PDF with Hindi, Tamil and Arabic, Watermark with Hindi, Compare PDFs with two drafts of a lease, Bookmarks editor with 12 handouts, PDF to Excel, Rename files, Fill PDF form and Bills to expense claim with two invoices. Read in the code: `core.js`, `html2pdf.js`, `scan.js`, `dues.js`, `compare.js`, `ops-pages.js`, `spot.js`, `claim.js`, `cover-sheets.js`. My test files are in /tmp/claude-0/s/941905390207/scratchpad/r25/t/.

- **99 is half there, in three different ways.** Write a PDF hides the right word behind each picture, but as a note that only some readers follow. One reader gave me the full Hindi sentence, another gave "x x x x x". Watermark gives nothing at all. A third way, already used by Scan to PDF, is the right one.
- **169 has its finder.** "Make from headings" found all 12 handouts. A list page with links is drawn by Cover sheets for exhibits. What is missing is a page for any PDF.
- **170 has the changes, not the document.** Compare PDFs found all 5 changes, and "“not” removed" on the dog sentence is excellent. The report lists words without their sentence: "Old: not".
- **186 is new.** Fill PDF form sends a plain page to Edit PDF, and that prints the form as well.
- **52 has its eyes.** `spot.js` reads words with their places and dates of many languages. Expense claim finds totals, but it took 12/03/2026 as 12 March without asking.

## Shared rules

Rules 1 to 28 of the earlier rounds stay. New:

29. **A number or date that can be read in two ways is asked, never chosen.** 12/03/2026 is 12 March or 3 December. 1.234 is one thousand or one and a bit. Ask once for the whole pile when one answer fits all.
30. **What a tool writes, a tool can find again.** Words we put on a page can be searched and copied, in every script.
31. **Where paper meets paper, there is a trial on plain paper first.**

**Who touches what.** No two builders share a file.

| Idea | Home | May touch | Must not touch |
|---|---|---|---|
| 99 Text people can select | No page. Everywhere words are drawn | `core.js` (drawLine, textPic), `html2pdf.js`, `dues.js`, `receipt.js`, `forms.js`, new `lib/unseen.js` | `scan.js`, `ops-optimise.js`, `ops-pages.js`, `cert.js`, `biodata-paper.js` |
| 169 Contents page | New page `contents-page`, drawer Arrange pages | new `lib/contents.js` + css | `ops-pages.js`, `cover-sheets.js` (imports only) |
| 170 Redline | Inside Compare PDFs. Short name `redline` | `compare.js`, `compare.css`, new `lib/redline.js` + css | `html2pdf.js`, `office-out.js` (imports only) |
| 186 Print on ready forms | New page `print-on-form`, drawer Print | new `lib/onto-form.js` + css | `editor.js`, `scan.js`, `addresses.js`, `forms.js` |
| 52 Invoice details | New page `invoice-details`, drawer Shop and money | new `lib/bill-read.js` + css | `spot.js`, `claim.js`, `office-out.js` (imports only) |

First names in the styles: `toc-` (169), `rdl-` (170), `pmf-` (186), `bdr-` (52). All free today.

For the joiner alone: lines in `tools.mjs`, short names, links. Bookmarks editor and Merge PDF to 169. Fill PDF form and Edit PDF to 186. PDF to Excel, Expense claim and Rename files to 52.

Order, if hands are short: 99, 170, 52, 169, 186. 99 is joined first: the others draw with it and get the gain for nothing.

## 99. Text people can select

**Where.** No screen of its own. Every PDF this site writes with letters the built-in fonts lack: Hindi, Tamil, Bengali, Arabic, Greek, Polish ł, ₹ and so on.

**What exists, and what I measured:**

| Tool | What a reader gets today |
|---|---|
| Write a PDF, and all that use `html2pdf.js` | Right words in readers that follow the note (ActualText). In others one "x" for each word |
| Dues book, Receipt book (read in the code) | the same note, the same "x" |
| Watermark, and all that use `drawLine` | **nothing.** The words are only a picture |
| Scan to PDF, Certificates in part, Biodata | an unseen font whose codes are the letters themselves. Works everywhere it was tried |

**What to do.** One way for all: the unseen font (`ghostFont` in `scan.js`), moved to use through `unseen.js`. The picture stays as it is, the same words lie unseen over it, as wide as the picture, on the same line and turned with it. The "x" goes. The note may stay beside it only if no reader then gives the word twice. If in doubt, take it out.

**A trap.** Several builders wrote this font again. Do not write a fourth one. Import it, and say in the report which copies could go later.

**Words on the screen.** Almost none. Under the result of Write a PDF, only when such letters were used: "Words in every script can be searched and copied." Nothing in tools where people do not expect to search.

**When it goes wrong.** If the unseen words cannot be written, the page is saved as today, and the line above is left out. Never stop a save for this.

**Watch out for:**
- **Arabic and Hebrew.** One reader gave me "مرحبا بالعالم" with the letters turned round. Decide the order by trying at least three readers, not by the rule book.
- **Spaces.** One space between words, none inside a word, one line for a line.
- **Redact and Hide.** Unseen words under a black box must go with it. Test Redact PDF and the Redaction checker with such a file. **This one is a must.**
- **A letter this device does not have.** The hidden word is still the right one.
- **Size.** The font is a few KB, once for each file and not for each word.

**Out of scope.** PDFs made elsewhere. OCR does that. Real embedded fonts for these scripts.

**My checks.**
1. Hindi, Tamil, Bengali, Arabic, Hebrew, Greek and ₹ from Write a PDF: the words come back equal in three readers of different make, one being the reader of this site. No "x".
2. The same with Watermark, Page headers, Edit PDF and Receipt book.
3. Marking the text in the browser's own reader covers the words, not half of them.
4. Redact one Hindi word, then search for it: not found.
5. A turned page and a slanted watermark.
6. Pictures of a page before and after are equal, dot by dot. The file grows by less than 10 KB.

## 169. Contents page for any PDF

**Where.** New page, "Contents page for a PDF". Lead: "A page at the front that says what is where. Tap a line to go there." Search words: table of contents, toc, index page, list of chapters, handouts, clickable contents.

**First screen.** One question, no settings: the file. After opening, the list is there already, taken in this order: bookmarks, else headings, else the first line of each page. It says where from: "**12 lines, from the headings.**" Two links beside it when both exist: "Use the bookmarks instead".

If several PDFs are dropped, they are joined and each file is a line: "12 files, one line for each". That is the trainer of this idea.

**The list.** Each row: a tick, the words (tap to change), the page number. Below it "Add a line" and "Untick the smaller headings". A row is 48 px high or more. Reordering is not needed, the pages decide.

**The page.** Beside the list on a computer, under it on a phone, a true picture of the contents page. It changes while you type. Heading field: "Contents", with the word of 12 languages as a choice list ("Inhalt", "Sommaire", "Índice", "विषय सूची", "المحتويات").

**More ways to adjust** (folded): dots between words and number, small lines set in, letter size, paper: "Like the file", A4, Letter.

**The one hard question: which number is printed?** The new page moves all others by one.
- The file has printed page numbers: use those and leave them alone. "Numbers as printed on the pages."
- It has none: count with the contents page, so the number is the place in the file. Offer once: "The pages have no numbers. Print them at the foot too?" Yes by default.
- Never let the list say 5 when the reader finds the text on 6.

**Button.** "Add the contents page". With more: "Add 2 contents pages". Result: "Done. 12 lines, each one leads to its page." "The bookmarks are kept." If there were none: "Bookmarks were added too." File: "handouts with contents.pdf".

**When it goes wrong.**
- No headings: "No headings were found. The first line of each page stands here instead. Change what does not fit."
- A scan without text: "These pages are pictures, so there is nothing to read yet. Type the lines, or read the text first." with a link to OCR.
- Digital signature: "This file has a digital signature. It ends when a page is added." Go on or go back.
- A page is there already that looks like contents: "Page 2 looks like a contents page. Links only, without a new page?" This is a pleasant find, do it if time allows.
- More than 300 lines: "312 lines make 8 pages. Untick the smaller headings?"

**Right to left.** With Arabic or Hebrew lines the number stands left, the words right, the dots between.

**Out of scope.** Finding a heading by meaning. An index of words from A to Z. Changing the layout of the other pages.

**My checks.**
1. 12 handouts as one file and as 12 files: 12 lines, each link lands on its page and near the heading.
2. The number in the list is the number a reader sees on the page.
3. A heading of 120 letters wraps and does not run into its number. 60 lines go over two pages.
4. Letter in, Letter out. A turned first page.
5. Old links and bookmarks still lead to the right pages after the new page went in.
6. At 360: from the file to the saved PDF in two taps.

## 170. Two versions redline

**Where.** Inside Compare PDFs. A short name "Redline of two versions" opens it with the redline chosen. Search words: redline, track changes, legal comparison, marked up copy, old and new contract, what changed.

**What exists.** The compare is good and stays as it is. At 360 the two pages side by side are about 150 px wide and cannot be read. **On a phone the redline is the better first view.** The list below cuts each change out of its sentence.

**The screen.** A third view, first in the row: "**One text**", "Side by side", "Picture overlay". One text is the whole document as running text in reading size: removed words red and struck out, added words green and underlined. Never colour alone. The sentence around them is there:

> 2. The tenant may ~~not~~ keep a dog.

"Previous change", "Next change" and "Change 2 of 5" stay at the lower edge on the phone. A tap on a change opens a small strip: "Page 1 in the old file, page 1 in the new one. Show it there". Long parts without a change are folded: "14 paragraphs without a change". A tap opens them. The saved file is never folded.

**Buttons.** "Save the redline" is now the main one, "Save report" beside it. Choice with it: PDF or Word. In the Word file the marks are plain formatting. "Real tracked changes, to accept or refuse in Word" can wait, but is the best next step.

**The saved document.** On top, small: "Changes from **lease draft 1** to **lease draft 2**. Removed words are struck out, added words are underlined. 5 changes." Choice "Leave this note out". A thin line in the margin beside each line with a change, so that a quick look down the page finds them, also on a black and white print. Page breaks of the new file as a small grey "page 3". Paper as the new file.

**Moved text.** A paragraph of 12 words or more that is gone here and stands there unchanged: "Moved, from page 2", in blue with a dotted line. If this is not ready, say so: "Text that moved shows as removed and added."

**Honest.** Above the button: "**This is a reading copy, not the contract.** Layout, pictures and tables are not carried over. Changes in pictures and in signatures are not seen." Tables: rows as lines with a gap between the cells.

**When it goes wrong.**
- The two are very different: "Less than a third of the words are the same. Are these two versions of one paper?" and both names.
- Old and new were mixed up: "Swap old and new" stands beside the names here too, not only in step 1. "Draft 1", "v1", a date in the name or in the file help to guess, and the guess is said.
- One is a scan: "The new file was read from a picture. A misread letter can look like a change." These changes get "Look here" when only one or two letters differ.
- No changes: "The words are the same in both." No empty redline to save.

**Right to left and others.** The text goes from the right where the language does. Chinese and Japanese have no spaces: compare letter by letter there, not line by line.

**Out of scope.** More than two versions, comments, accept and refuse on this page.

**My checks.**
1. My v1 and v2: five changes, each in its sentence, "not" seen at first glance at 360.
2. Take out all struck words from the saved file: it is the new text, word for word. Take out all underlined words: the old one. **By script, with ten pairs.**
3. Printed grey, removed and added can still be told apart.
4. 40 pages with 3 changes: the first is reached in one tap.
5. Hindi, Arabic and Chinese pairs. A scan against its text file.
6. The old views and the report work as before.

## 186. Print on ready forms

**Where.** New page, "Print on a ready form". Lead: "The form is on paper already. This prints only your words, in the right places." Search words: pre-printed form, bank slip, cheque, delivery note, custom stationery, print on letterhead, fill paper form with printer, dot matrix.

**First screen.** "Photo or scan of the empty form". Buttons "Take a photo" and "Choose a file". Below: "Lay it flat, all four corners in the picture." If a form is kept from last time, it is first: "Bank slip, last used 3 December".

**Step 2, the paper.** The corners are found and shown on the photo, each can be moved (44 px handle, a magnified spot, arrow keys). Then "**How large is the real paper?**" A4, A5, Letter, Legal, or two fields with mm or inches. No guess is taken in silence: a slip and an A4 page can have the same shape. Everything after this is in real millimetres.

**Step 3, the words.** The straightened form fills the width. Tap a blank, type, done. The field sits **on** the printed line it is near, and says so by a short snap. A list under the form has the same fields in the same order: "1. Name", "2. Date", with one text box each. On a phone people fill the list, not the picture. Each field: letter size, left, middle, right, "One letter in each box" with the width of the boxes, move with four arrow buttons (0.5 mm a press). The photo can be larger, two fingers or "Larger".

**Step 4, the trial. This is the feature.**
1. "**Print a trial on plain paper.**" It has the words and a small cross in two corners.
2. "Hold it with the form against a window. Do the words sit right?"
3. "**Yes, print on the form**" or "They are off". Then two questions in pictures: "How far to the right or left?" "How far up or down?" in mm, with arrows on a small sheet. This is kept for this printer: "Printer correction: 2 mm down. Change".

Next to it, always: "In the print window choose 100% or actual size, not Fit." and "Print one page first, before the good forms go in."

**Which way does the paper go in?** A slip smaller than A4 is the common case. Choice with small pictures: "at the left edge", "in the middle", "at the right edge", and "long side first". The PDF is then a page that the printer takes, with the words at the right place.

**What is saved.** Only words on a white page. The photo is never in the file, and the page says so: "The photo is only for placing the words. It is not printed." "Keep this form for next time" keeps the places, the size and the photo in this browser. **What was typed is not kept.** The joiner adds the key to Clear this browser.

**Many at once.** "Fill it from a list" with one page for each row: can wait.

**When it goes wrong.**
- No corners found: "Put the four points on the corners of the form."
- A blurred or slanted photo: "The words may be off by some millimetres. A flat scan is better."
- Words too long: "This is 8 mm longer than the blank." with "Make it smaller". Nothing is cut in silence.
- A letter this device does not have: the sentence other tools use.
- Words within 5 mm of the edge: "Many printers cannot print there."

**Honest.** "Some offices take only handwriting or their own form. Ask before you use the last one." No promise that a cheque or slip is accepted.

**Computer.** Form left, list right, both in view. Tab goes from field to field.

**Out of scope.** Carbon paper settings, printer drivers, reading what the blanks are called.

**My checks.**
1. A drawn form with crosses at known places, photographed at a slant by script: the words land within 1 mm in the PDF.
2. The saved PDF has no picture of the form in it.
3. A correction of 2 mm down and 3 mm right moves the words by that, on the next form too.
4. A5 and a slip of 210 x 99 mm, in all feeding ways. Letter in inches.
5. The whole way at 360 with one thumb, and once by keys alone.
6. Hindi and Arabic words. Arabic starts at the right end of its blank.

## 52. Invoice details reader

**Where.** New page, "Invoice details into one sheet". Lead: "Number, date, tax number and total of many bills. You check what is not sure." Search words: invoice to excel, extract invoice data, supplier bills, VAT number, GSTIN, tax invoice, purchase register, bill entry.

**First screen.** One box: "Add your bills", PDFs, photos or a ZIP. Reading starts at once, with "Reading 12 of 40" and Stop. What was read is there already while the rest runs.

**The result is a list of what to check, not a table of everything.** One sentence on top:

> **40 bills read. 31 have all details. 9 need a look.**

Yellow button in the bar: "**Check 9 bills**". Beside it, always free: "Save the sheet". It is never locked, but then the sheet itself marks the cells.

**Checking.** One bill at a time. The bill on top (phone) or left (computer), and in it a frame round the words a value came from. Below, the fields: **Supplier, Invoice number, Date, Tax number, Before tax, Tax, Total, Currency.** The unsure one is open and has the reason under it in words:

- "Two totals were found: 74.97 and 63.00." as two buttons.
- "Is 12/03/2026 the 12th of March or the 3rd of December?" with **"The same for all bills of this supplier"**.
- "No tax number was found." with "There is none" and "Type it".
- "Before tax and tax do not add up to the total. 0.10 is missing."
- "The same number and total as bill 7. Is it there twice?" with "Leave this one out".

A tap on any word of the bill puts it into the open field. That is quicker than typing. "Right, next" is the large button. At the end: "All 40 bills checked by you."

**Three marks, in words and shape:** "sure", "look here", "not found". Never a percentage. "Sure" needs a reason: a label stands beside it ("Invoice no", "Rechnungsnummer", "Facture n°", "बिल संख्या", "رقم الفاتورة") and it is the only one, or the sum fits.

**Tax numbers of every country.** One column "Tax number" and one "Kind", with what the bill calls it: GSTIN, VAT, ABN, EIN, TRN, NIF, UTR. Where a number has a check digit that is certain, use it only to doubt: "One letter or digit may be misread." Bills carry two: the seller's and the buyer's. **The one that is the same on most bills is yours.** Say so once: "24ABCDE1234F1Z5 is on 38 of 40 bills. Is it your own number?" Then it is left out. This one question makes most of the difference.

**Money.** 1,234.50 and 1.234,50 and 1 234,50 and 1,23,456.78. Currencies are never added together: "Total: 31,200.00 EUR and 9,440.00 INR". A symbol such as $ is not a country: write "$" and ask only if a letter code is wanted.

**The sheet.** Excel first, CSV as the second. One row for each bill, true dates and true numbers, no thousands signs. The last column "To check" with the reason in words, the unsure cells yellow **and** with a "?" in that column. The file name of each bill in the row. A second sheet "Lines not read" for bills that failed. CSV: tax numbers and invoice numbers stay text, 00087 keeps its zeros, and a value that begins with = or + must not run as a formula.

**More columns:** "Add a column" takes a tap on a word of one bill and finds it in the others. `spot.js` does this for Rename files already. Use it.

**When it goes wrong.**
- A photo: read by OCR, all its values begin as "look here".
- Several invoices in one PDF: "This file has 3 invoice numbers. Is each one a bill of its own?" with the page splits.
- A bill over 4 pages: the total is on the last one. Read all.
- Locked: password asked once, tried on all.
- Not a bill: "No total was found. It may not be a bill." It stays in the list with empty fields.
- A credit note: the total is below zero, "Kind of paper: credit note".

**Kept?** The list stays in this browser until the page is closed. Supplier data is not kept for later. "Nothing is kept here after you close the page."

**Honest.** Under the button: "Values are read from the page and can be wrong. Compare the totals before you book or pay." No word about filing or tax being right.

**Out of scope.** The lines of the bill (PDF to Excel does tables), booking, any upload to a tax office, checking a tax number online.

**My checks.**
1. 40 bills from 10 suppliers in 6 countries: **no wrong value marked "sure".** This number must be 0. How many need a look comes second.
2. i1 and i2 of mine: EUR and Rs, 12/03/2026 is asked, both numbers right.
3. Checking 9 bills at 360 needs one tap for each where the choice is offered.
4. The Excel file: dates are dates, sums work, 00087 is 00087, the unsure cells are marked.
5. The buyer's own number does not land in the supplier column.
6. One Arabic and one Hindi bill, and one photo.
