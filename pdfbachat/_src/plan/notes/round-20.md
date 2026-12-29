# Round 20 design notes

Opened before writing this, at 360 px: Scan to PDF with a photo of an open book, Rotate PDF with a page that leans by 2.4 degrees, Split in half, Household papers, Statement search and total, PDF to Excel. Read in the code: the desk (`home.js`), `manifest.webmanifest`, `sw.js`, the patch of 188 that is held, `lines.js`, `numcheck.js`, `scan.js`, `straight.js`, `upright.js`, `papers.js`, `ops-pages.js`.

- **189 is small, and it does not have the problem of 188.** 188 is held, because a shared file could reach the web host when the worker is gone. Here the browser hands the file to the page itself. Nothing is sent, with or without a worker. It works only in some browsers on computers, and only when the site is installed.
- **51 is mostly there, but hidden.** Statement search checks each amount against the balance, and shows that only as a reason at a single line. What is new: saying it for the whole file, and taking a sheet from Excel. **Make it smaller:** a part of Statement search, no new tool.
- **64 is new.** It is near "Join bank statements" of round 19. Do not build the row of months again.
- **75 is half there.** "Split in half" cuts a PDF page in the middle, not at the fold, and only hides the other half. Scan to PDF takes an open book as one wide page.
- **80 is new for PDFs.** "Crop and straighten" has a level for pictures, by hand. "Find sideways pages" said to my leaning page "All pages look the right way up", which is true for quarter turns and does not help.

75 and 80 meet: a book page is nearly always a little askew. **One part finds the lean, and both use it.** The builder of 80 makes it, see the table.

## Shared rules

Rules 1 to 18 of rounds 16 to 19 stay. New:

19. **A tool that changes a picture or a page by its own measure shows before and after, and says for each page what it did.** "Page 7: turned by 1.8 degrees". When it is not sure it does nothing, and says that too.

**Who touches what.** No two builders share a file.

| Idea | Home | May touch | Must not touch |
|---|---|---|---|
| 189 Open PDFs from the computer | The desk and the installed site. No page | `build.mjs` (only the manifest), `home.js`, new `lib/opened.js` + css | `sw.js` part of `build.mjs`, `ui.js`, the patch of 188 |
| 51 Running balance check | Statement search and total. No new page | `lines.js`, new `lib/balance.js` + css | `numcheck.js`, `months.js` (round 19), `office-in.js` (imports only) |
| 64 Medical file by date | New page `medical-file`, drawer Home and family | new `lib/visits.js` + css | `medicine.js`, `papers.js`, `months.js`, `lines.js` (imports only) |
| 75 Split an open book photo | Scan to PDF. No new page | `scan.js`, new `lib/fold.js` + css | `ops-pages.js`, `straight.js`, `lean.js` (imports only) |
| 80 Straighten tilted scans | New page `straighten-pdf`, drawer Smaller and easier to read | new `lib/lean.js` (only the measuring), new `lib/level.js` + css | `scan.js`, `upright.js`, `organizer.js`, `straight.js` |

First names in the styles: `op-` (189), `bal-` (51), `mf-` (64), `fo-` (75), `lv-` (80). Search all css files first.

Two things need an order:
- **`lean.js` comes first.** One function, on the first day: a picture in, an angle and how sure it is out. 75 starts with finding the fold and takes it later.
- **`home.js` and `build.mjs`:** 152 of round 19 changes `build.mjs` too. 189 starts when it is joined.

For the joiner alone: lines in `tools.mjs`, the key `pb-visits` in `clean.js`, and links: Rotate PDF and Make searchable to 80; Split in half to 75; Household papers and Medicine chart to 64; PDF to Excel to 51.

Order, if hands are short: 80, 75, 64, 51, 189.

## 189. Open PDFs from the computer

**Where.** Home, on the desk. No page and no tool. An entry in the questions of "How it works" for those who look: "Can I open PDFs with a double click?"

**What exists.** The desk takes files that are dropped and keeps papers for an hour. The manifest makes the site installable. Nothing on the site says that it can be installed.

**What the person does.** Installs once. Then: right click on a PDF, "Open with", our name. Whether it becomes the usual program is a choice in the system, and **we never ask for it and never explain it as the better choice**. A PDF that does not open any more where it always did is a bad surprise for a clerk.

**First screen after a double click.** The desk, with the paper on it, already picked up, and one line: "**invoice.pdf is open here.** What do you want to do?" with three large buttons, the ones used last on PDFs, at first "Read", "Sign", "Make smaller", and then the desk as always. Not the reader by itself: somebody who wants to read has a program for that. After the third time with the same button: "Always start with Sign?" as a small line, once.

**Several files at once:** all on the desk, all ticked, "3 papers are open here", the first button is "Join them".

**If the site is open already,** the file goes to that window, not to a new one. **If something unfinished stands there** (a form half filled), nothing is thrown away: the file lands on the desk in a new window. This is the point to test most.

**Telling people.** One line on the desk, only in a browser that can do it, only on a computer, only after the third visit with a PDF: "Install this site to open PDFs with a double click. How?" With "No, thanks", and then never again. No banner, no window.

**The saved copy.** Our tools give a new file and do not write into the old one. Say it at the first save after such an opening: "This is a new file. invoice.pdf was not changed." People expect a program to save into the file. Do not try to do it in this round.

**Phone.** Nothing. Phones do not have this. The line does not show there.

**Odd cases.** A file with a password: as everywhere. A file that is gone when the page starts: "The file could not be opened. Was it moved?" A file of 300 MB: on the desk with the known word that it is not kept. Other kinds: only PDF in this round; ZIP and pictures later. The person takes the site away again: the system forgets it, nothing for us to do. Without internet: works, if the site is ready (152).

**Honest.** "It works in some browsers on computers." Name no browser. "Opening a file here does not send it anywhere."

**Must be there:** the file on the desk, one window, nothing unfinished lost, the line for those who can use it. **Can wait:** "Always start with", other kinds of files, saving into the same file.

**Test.** This can not be tried in full by script: the part of the system has to be done by hand on a real computer. **Say plainly in the report what was and was not tried.** By script: hand files to the page the way the browser does, one, three, none, locked, twice in a row, while a form is half filled. Look at the network: no request with the file.

**Every country.** The words of the systems differ. Say "Open with", and no more steps than that.

## 51. Running balance check

**Where.** In Statement search and total, as a first line above the words to search, and as a way in from PDF to Excel. Search words: check statement, sums do not agree, balance does not match, misread number, bank reconciliation, passbook.

**What exists.** `lines.js` reads the lines, finds the way of the balance (oldest or newest first, money owed or owned) and marks lines that do not fit. `numcheck.js` looks for odd numbers inside PDF to Excel. Neither says: "I checked all, and here are the two places."

**First screen.** After the file is read, before anything else: a bar that says it in one sentence:
- "**212 lines checked. All sums agree.**"
- "**212 lines checked. 2 places do not agree.**" with "Show the first".
- "**The balance could not be checked.** This statement does not print one after each line." No false comfort.

**A place.** Not a red cell, but the sum in words, as one would do it with a pencil:

> 1,240.50 before
> minus 300.00
> should be **940.50**
> the page says **940.80**, 0.30 more

Beside it the piece of the page, with a frame round the numbers. Then what it may be, only if it fits exactly: "If the amount was 299.70, it agrees." "If 8 was read for 5, it agrees." "It agrees again with the next line, so one number here is misread." or "All lines after this one are off by 0.30. A line may be missing between them." The last sentence is the most useful one, and the check can really tell the two apart: one wrong number heals after one or two lines, a missing line does not.

**What one can do.** "The page says something else": type the number as it is on the page, and the check runs anew. "It is so on the page": the place is marked "Looked at", with the person's word. Never mend by itself. At the end: "2 places looked at", and in the saved Excel these are yellow, with the reason beside them.

**The sheet from Excel.** The shop owner in the idea has typed or copied it. "Open a sheet" takes Excel and CSV through `office-in.js`. Three columns have to be known: money in and out (one or two columns) and balance. Guess, show them on the first five lines, "Is this right?", three choices to change. The pictures of the page are missing then: show row numbers instead, "Row 48".

**Phone.** One place at a time, large, "Next place" at the bottom. No table. **Computer.** Places left, page right.

**Odd cases.** Newest first. Overdrawn: 200 Dr, -200, (200). Balance only once a day: check the sum of the day, "Checked by day". Several statements in one file: start anew where a line "opening balance" stands. Lines that go over two pages, "carried forward". Two accounts mixed. Rounding of one cent in converted money: say it, and not as an error. More than 20 places: "This was probably read badly. A sharper scan helps more than going through 60 places."

**Honest.** "All sums agree" means: the numbers fit together. "It does not mean that every payment is right, or that the statement is real." It stands under the green line, not in the questions.

**Must be there:** the sentence for the whole file, the sum in words, misread or missing, the sheet from Excel. **Can wait:** "if 8 was read for 5", days, saving the marks in Excel for scans.

**Test.** Statements made by script, 200 lines: right; one number changed; one line removed; one doubled; newest first; overdrawn; a scan of the same. The place named must be the right one each time. No false alarm in ten right ones. Old functions of the page as before.

**Every country.** 1,234.50 and 1.234,50 and 1 234,50, and lakhs. The way the numbers are written is found from the whole file, not from one number. No sign for money if none was read. Today `lines.js` speaks of paise and puts ₹ before every sum: in this part show numbers as they stand on the page. Making the whole page free of the ₹ is worth a word in the report, but not this round.

## 64. Medical file by date

**Where.** New page, "Medical file", in the drawer Home and family, beside Medicine chart. Search words: doctor, reports, prescriptions, hospital, test results, blood test, second opinion, mother, patient file, insurance claim. Links from Medicine chart, Emergency card, Household papers, Merge.

**What exists.** Joining, pictures to pages, `dateOf` in `lines.js`, OCR. `medicine.js` has the right manner, written on top of its file: *nothing is suggested, completed or corrected here.* The same holds on this page.

**First screen.** "Add the papers. PDFs and photos, all at once." Then they stand as small papers **in the order of their dates**, newest first, each with three boxes: "Date", "What is it?" (prescription, report, picture, bill, letter, other, or own words) and "Doctor or place". Only the date matters; the others may stay empty.

**Dates.** The page looks for dates in the text and **offers** them: "Found 12 Mar 2026 and 3 Apr 1951. Which is the date of the paper?" A paper of a doctor has a date of birth, the date of the next visit and the date of printing on it, and the wrong one spoils the order. So a found date is grey until it is tapped. A photo gets no date from the camera by itself, but it is offered: "The photo was taken on 14 Mar." No date: at the end, under "Without a date".

**The first page.** What a new doctor reads in one minute:
- on top: name, and if wanted date of birth; "Papers from 3 Jan 2024 to 12 Mar 2026";
- the list: date, what, where, page number, tap to go there;
- "**What I want to ask**": an empty box with five lines, printed with lines if left empty. This is the smallest and best thing on the page. People forget their questions at the door.
- if typed by the person: allergies and medicines taken now, with "written by the family, not by a doctor".

**No summary, no sorting by illness, no numbers taken out of reports, no curve.** One misread value here can do harm. The page puts papers in order. That is all, and it says so.

**What comes out.** One PDF, a bookmark for each paper, page numbers of the whole file at the foot. "Medical file, Asha, 29 Dec 2026.pdf"; the name only if it is ticked: "Leave the name out of the file name". And "Only the last 12 months", since a new doctor does not read forty papers.

**Phone.** One paper at a time, large, with date and kind under it, "Next". Pictures straight from the camera, corrected as in Scan to PDF. **Computer.** The row of papers left, the chosen one large right.

**Kept.** The names, dates and kinds in this browser only with a tick, the papers themselves never. "This may be a shared computer. These papers say a lot about a person." Next time: "Open your medical file and add to it": the page reads its own PDF again, with the list, and new papers go to their place. So the file on the device is the store, not the browser. This makes it useful for years.

**Odd cases.** One PDF with ten reports in it: "Cut it here" between two pages. The same report twice: offered to leave out. Both sides of a prescription as two photos: "Belongs to the one before". Large pictures from a hospital disc: not read, say so. Very large files: how large it gets, "Smaller for email" at the end with the warning that fine letters may suffer. Two people in one pile: "Whose is it?" is not asked, but the first page has only one name.

**Honest.** "This page puts papers in order. It does not read what is in them, and it does not replace the doctor's own file." No "complete".

**Must be there:** order by date, dates offered and not taken, the first page with list and questions, bookmarks, opening its own file again. **Can wait:** last 12 months, allergies and medicines, cutting one PDF.

**Test.** Fifteen papers in wrong order, five of them photos, three with two dates, one without, one upside down. The list leads to the right pages. Open the file again, add one in the middle: page numbers and list right. The name in Arabic and in Hindi. A paper from the right to the left. Letter and A4 in one file. 360 px at Very large. Look for the name inside the file when it was left out of the file name: it is on the first page, and the page says so.

**Every country.** No forms of one health system, no insurance number asked. Day and month: rule from 50, ask when it is not clear. Calendars other than ours: typed by hand.

## 75. Split an open book photo

**Where.** In Scan to PDF, no new page. Search words: book, two pages, chapter, library, spread, copy a book, open book. "Split in half" gets a link: "Photos of a book? Scan to PDF cuts at the fold."

**What exists.** The page finds the edges of the book and makes it straight as one wide page. My test photo came out well, with the dark fold in the middle. Then nothing: one page with two on it, too small to read when printed.

**First screen.** When the found page is wider than high, and a dark or bent line runs down near the middle, the small paper shows a dashed line there and says: "**This looks like an open book. Two pages?**" with "Yes, cut at the fold" and "No, one page". After the first yes the others follow by themselves: "12 photos cut into 24 pages. 1 is not clear, look at it." **One answer for all, not twelve.**

**The fold** is seldom in the middle and seldom straight up. The line has two handles, on top and at the bottom. They can be dragged, and moved by small steps with the keys. Left and right of it each side gets its own four corners, so each page is straightened **by itself**: the left page of a book leans the other way than the right one. That is the difference to cutting a picture in two.

**The shadow at the fold.** Each page ends 2 mm before it. "Keep more of the inner edge" if letters stand close. The shadow cleaning that is there does the rest. **Bent lines stay bent** (that is idea 76), and the page says so when it is strong: "The lines are bent near the fold. Press the book flat, or take each page by itself."

**Order.** Left page first; "Right page first" for Arabic, Hebrew, Urdu and for Japanese in columns, chosen once. Photos of a book in the order they were taken.

**With the camera.** A choice "Book" beside "Page": the guide has a line in the middle, "Put the fold on the line", and "Take by itself" works as before, now with two pages for each picture. "Page 13 and 14". This is the fastest way through a chapter, and more worth than any handle.

**Phone.** The line is held at a grip outside the text, 44 px, so that the thumb does not cover it. A magnifier above while dragging. "Page, page": the two results stand beside each other under the photo. **Computer.** Photo left, two pages right.

**Odd cases.** A cover or a last page: only one side is a page, "Leave out the left one". A picture across both pages: "No, one page" for this one. A thumb on the edge: idea 77, not here. Photo taken from the side, so that the book stands upright in it: the fold runs across; turn first, then look. A newspaper with columns: a white gap is not a fold, look for the shadow and the bend, and if in doubt ask. A PDF that has such photos already: "Open a PDF" is not here; say where: Split in half.

**Honest.** A line in the questions, not on the way: "Copying a whole book may not be allowed where you live. A few pages for your own study often are. Ask your library." No more than that.

**Must be there:** finding the fold, two handles, each side straight by itself, one answer for all, page order. **Can wait:** "Book" in the camera (but first after it), leaving out one side for all.

**Test.** Ten photos made by script with a known fold: in the middle, off by 10 percent, leaning, with shadow and without, dark table and light table. How far off is the line, in mm. Ten single pages, five of them wide tables: the question must not come. OCR after the cut: the words of the left page do not run into the right one. Memory with 40 photos on a phone.

## 80. Straighten tilted scans

**Where.** New page, "Straighten scans". Not in Rotate PDF: that is about quarter turns and keeps the page as it is, this one lays the page anew. Search words: skew, deskew, crooked, tilted, slanted, askew, level, scanner. Rotate says after "All pages look the right way up": "Do they lean a little? Straighten them", but only if one really leans by more than half a degree.

**What exists.** `readers` and `spin` in `upright.js` look at the lines of a scan. `straight.js` turns pictures by hand. No measure for PDFs.

**First screen.** "Choose a PDF". It looks at all pages by itself, "Page 12 of 80", and then: "**31 of 80 pages lean. 47 are straight and stay as they are. 2 are not sure.**" Below, the pages that lean, each with a thin level line over it and the word "1.8 degrees to the right". One yellow button: "Straighten 31 pages". The person does not have to understand anything. No slider before the first result.

**One page.** A tap opens it: before and after, one over the other, changed by a tap and hold, with a fine grid. The number can be changed in steps of 0.1, or "Leave this page". Keys: arrows.

**How it turns.** The content of the page is turned around the middle, nothing is made into a new picture: a scan with words behind it keeps them, and the words turn with it. White corners come up; the colour of the paper at the edge fills them, since pure white on a grey scan looks like a tear. The size of the page stays. What would be cut off at the corners: with less than 5 degrees this is a strip at the edge, nearly always empty. If there is something: "Something stands close to the edge of page 7. Made 2% smaller, so that nothing is cut off."

**When it is not sure.** Pages with a drawing, a photo, few words, handwriting, a table with leaning lines: "Not sure, left as they are: pages 3, 14." With "Look at them". Above 15 degrees it does nothing and points to Rotate. Below 0.3 degrees it says nothing: "straight".

**Pages with real letters** (not scans) are not touched, even if a stamp or a watermark leans. "Page 5 has real text and is straight."

**Phone.** Sentence, button, below it the pages in two columns. **Computer.** Pages in rows, the chosen one large at the side.

**Odd cases.** Page turned by 90 and leaning: first the quarter turn, then the lean, and it says so. Two pages on one scan that lean differently: an average helps nobody, "This page has two parts that lean differently. Is it an open book?" with the link to 75. Notes and links in the PDF turn with the page; if one can not: say it. A signature by certificate: ends, warn as elsewhere. 300 pages: goes on, with time left, and can be stopped with what is done. Black scanner edge: does not count as a line.

**Result.** "31 pages straightened, 2 not sure, 47 were straight. The words behind the scan were turned too." Name "contract, straight.pdf". Next: "Make searchable", since OCR reads straight lines better. "Compress" is not needed, the file is not larger; say its size.

**Honest.** "It turns the page. It does not make bent lines straight and does not sharpen."

**Must be there:** measuring by itself, only the leaning pages, not sure means not touched, no loss in the scan, words turned with it, before and after. **Can wait:** cutting the black edge, the same angle for a whole batch, several files.

**Test.** Pages made by script with 0, 0.2, 0.5, 1, 2.4, 5, 12 and -3 degrees, with text, table, letterhead, photo, handwriting, Arabic, Hindi (its upper line helps), Chinese in columns. Measure again after it: under 0.2 degrees left. The picture inside the PDF is byte for byte the same. Mark a word in the result: the mark lies on the word. No page with real text changed. Turn by 90 in the file. A page with a stamp at 20 degrees.

**Every country.** The measure looks at lines of letters of any script, and at columns for writing from top to bottom.
