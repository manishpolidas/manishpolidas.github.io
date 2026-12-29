# Round 23 design notes

Opened before writing this, on the version of round 20: Search many PDFs with three files, Watermark, Remove blank pages, OCR PDF, Medical file. Read in the code: `find.js`, `letters.js`, `ops-pages.js`, `recipient.js`, `transcribe.js`, `visits.js`, and the sizes of what the site loads. The notes of rounds 21 and 22 are counted in, their builds are not seen.

- **197 is half there.** Audio to text names the size of its models in the choice. Reading scans does not say a word: the reader has 3.7 MB and English 2.8 MB, so about 6.5 MB the first time. "Ready without internet" of round 19 counts the same numbers. **Take them from there. No second list.**
- **124 is Search many PDFs with one more button.** It finds the pages already, in Hindi too, and says which files it could not read. No new tool. A short name leads there.
- **129 is Form letters for a file that exists.** The table, the names and the many files are there. New: the words go on a PDF, not into a letter.
- **137 is new.** Medical file and Join bank statements look for gaps in dates. Nothing reads the printed numbers of pages.
- **138 has a small beginning.** Medical file finds a paper that is there twice, if the file or all its words are the same. Two scans of one page are not the same in any bit. That is the real work.

137 and 138 are sisters: both look through a stack and say what is wrong with it. **One look, two pages:** a strip of small pages with marks, a sentence above, and one button. The builder of 137 makes the strip, 138 uses it.

## Shared rules

Rules 1 to 23 of rounds 16 to 22 stay. New:

24. **A page is only taken out by the person.** A tool that finds pages to drop shows each beside the one that stays, and has nothing ticked that it is not sure of. What was taken out is listed in the result.
25. **"Found none" always says where it looked.** "No page is missing between 1 and 84. 3 pages have no number that could be read."

**Who touches what.** No two builders share a file.

| Idea | Home | May touch | Must not touch |
|---|---|---|---|
| 197 Data use first | Everywhere something large is loaded | new `lib/weight.js` + css, `transcribe.js` | `core.js` and `sw.js` part of `build.mjs` (the joiner puts one line in each) |
| 124 Collect pages by word | Search many PDFs. Short name `collect-pages` | `find.js`, new `lib/gather.js` + css | `study.js`, `indic.js` (round 22), `core.js` |
| 129 One copy per name | New page `copy-per-name`, drawer Many files and office work | new `lib/names.js` + css | `letters.js`, `ops-pages.js`, `purpose.js` (imports only) |
| 137 Missing pages | New page `missing-pages`, drawer Arrange pages | new `lib/gaps.js`, new `lib/strip.js` + css | `organizer.js`, `months.js` |
| 138 Pages there twice | New page `repeated-pages`, drawer Arrange pages | new `lib/twins.js` + css | `strip.js` (imports only), `visits.js`, `ops-pages.js` |

First names in the styles: `wgt-` (197), `gth-` (124), `cpn-` (129), `gap-` (137, search first, it is a common word: else `mpg-`), `stp-` (the strip), `twn-` (138). Search all css files.

Three things need an order:
- **`strip.js` first,** in the first days: pages in, small pictures with a number, a mark and a word below, a tap opens the page large. 138 starts with the comparing and takes the strip later.
- **`find.js`:** 101 of round 22 changes it. 124 starts when that is joined.
- **`peek.js`** of round 22 (a paper large over the page) is what the strip should open. If it is joined, use it.

For the joiner alone: lines in `tools.mjs`, short names, and links: Extract pages to 124; Watermark and Form letters to 129; Organise pages, Scan to PDF and Remove blank pages to 137 and 138; Merge to 138.

Order, if hands are short: 138, 129, 137, 124, 197.

## 197. Data use shown first

**Where.** At the button that starts it, on all pages that load something large: reading scans (OCR PDF, Scan to PDF, Picture to words, and each place with "Read them with OCR"), Audio to text. No page. The question "How much data does this site use?" in "How it works".

**What exists.** See above. The site itself is small: opening a PDF loads about 2 MB the first time.

**The rule.** Say it **from 3 MB on**, only if it is not there yet, and only before it is loaded. Below that, silence. If everything had a number, nobody would read any.

**How it looks.** One line in the place of the button's hint, not a window: "**First time: about 6.5 MB.** After that it is on this device." At 30 MB or more the button itself has the number: "Get the speech reader, 45 MB".

**When a question is right.** Two cases: more than 30 MB, or the browser says that the person saves data. Then a card before it starts: "This needs 45 MB once. On mobile data that can cost money." with "Get it now", "Later, on Wi-Fi", and, if there is one, the smaller way: "Smaller: 45 instead of 80 MB". "Later" keeps the file on the desk and the choice.

**Languages.** The number follows the ticks: English and Tamil: "About 8 MB". One that is there already is not counted. The number is right to the nearest half MB.

**While it loads.** "4.2 of 6.5 MB" beside the bar, and "Stop". Stopped or broken off: what is there stays, if the browser can do that, and the next try goes on. Else say "It starts again from the beginning."

**Afterwards.** Nothing. No message of thanks, no total. "What this site has stored" (150) shows it.

**Phone.** This is made for it. The line may take two lines at Very large, the button stays the same height. **Computer.** The same line. No difference is guessed from the size of the screen.

**Odd cases.** The size is not known because the server does not tell: "About", from the list made at the building of the site. The model for speech comes from another place, and this has to be said as it is now. Private window: "It has to be loaded again next time." The browser threw it away: the line comes back by itself, since the page looks what is there. No network: "This needs 6.5 MB, and there is no connection." before the person waits for it.

**Honest.** We do not know if somebody is on mobile data in most browsers. So never "You are on mobile data". The number is the data that goes through the line, packed, not the room on the device. Say one of them only.

**Must be there:** the line for scans and speech, only when needed, the number follows the languages, the way in without network. **Can wait:** going on after a break, the question for people who save data.

**Test.** Empty browser: compare the number with what the network shows, for English, English and Tamil, and speech. They may differ by one tenth at most. Second visit: no line. After "Clear this browser": the line again. A test in the build: if a file grows, the number grows too.

**Every country.** "MB" everywhere, a point or comma by the browser. Wi-Fi is called by that name, "home network" is not better.

## 124. Collect pages by word

**Where.** Search many PDFs. After a search with matches. Short name "Collect pages by word" for the search of the site and the menu. Search words: pages with a name, extract pages containing, all pages about one person, find and extract, collect pages keyword.

**What exists.** The search over many files, words in another order or spelling, the list by file with the pages, "Show 9 more", and "1 of 3 files was not fully searched". Extract pages needs the numbers by hand.

**How it works.** Search as today. Then a bar below: "**17 pages in 2 files**" and the button "**Collect these pages**". Each match in the list gets a tick, ticked at first, since the person asked for them. A page with three matches counts once.

**More than one word.** The lawyer has a person with a name in two spellings, and a file number. "+ Another word": words are joined by "any of these". A page is collected once, and the bar says "12 by “Lindqvist”, 5 by “4417”". "All of these on one page" is the second choice. Not more than that, no signs to learn.

**What comes out.** One PDF. Before each file's pages one line on a front page: "From contract-2024.pdf: pages 3, 7, 12". **Where a page came from is half of its worth.** So also at the foot of each page, if ticked: "contract-2024.pdf, page 7". Bookmarks by file. The words are marked in yellow only if ticked, and that is said on the front page: "The marks were added."

Also: "One PDF for each file" and "With the page before and after", since a sentence goes on.

**Phone.** The list as now, one bar at the bottom. A tap on a match opens the page with the word. **Computer.** List left, page right.

**Odd cases.** **Pages that could not be searched are the danger here.** "3 pages are pictures and were not searched. “Every page” is not certain." With "Read them first". This stands at the button, on the front page of the PDF and in the result. Matches in notes and form boxes. Locked files. The same page in two files: both are taken, and 138 is linked. 2,000 pages found: "Is the word too short?" A page of A3 between A4: stays. Signed files: the signature does not come along. Links to pages that are not there go away.

**Honest.** "All pages where the word was found", never "all pages about". It finds words, not people: "he" is not found.

**Must be there:** ticks, one PDF, front page with the places, the word on pictures. **Can wait:** several words, note at the foot, marks, page before and after.

**Test.** Five files, 200 pages, known pages with a name in three spellings. Count. One scan among them: is it said in all three places? Compare the pages with the old ones: the same. A search from before gives the same list as before.

**Every country.** The words of the person, nothing else.

## 129. One stamped copy per name

**Where.** New page, "One copy for each name", drawer Many files and office work. Search words: watermark names, personal copies, stamp name on each copy, numbered copies, exam paper copies, board papers, mail merge PDF, confidential copy. Links from Watermark and Form letters.

**What exists.** Watermark puts one text on many files. Its "Who the copy is for" makes a line with one name. Form letters reads a table and makes a letter for each row. Certificates do it for their own designs. None takes **my PDF and thirty names**.

**First screen.** Two things: "**The PDF**" and "**The names**, one on each line". Paste or type, or choose a sheet. As soon as both are there, the first page shows with the first name on it, and "1 of 30" with arrows. The yellow button: "**Make 30 copies**".

**What is stamped.** "Copy for Marta Lindqvist". The words before it can be changed or left out. If the table has more columns, they can go in: "Copy 7 of 30, Marta Lindqvist, Room 12". Columns by a tap, as in Form letters, with the same signs.

**Where.** Three places by small pictures: "Top right, small", "Across the page, light", "At the foot of each page". Or "Put it on a line": one tap on the page, for a name on a form or a pass. At that place the letters are black and full, not light. Size and colour behind "More".

**What comes out.** ZIP with 30 files, each named "plan, Marta Lindqvist.pdf". Or "One PDF for printing", in the order of the list. With "Each copy begins on a new sheet" for printing on both sides, asked, as in Question paper.

**The size.** A PDF of 20 MB for 30 names is 600 MB. Say it before: "30 copies, about 610 MB." Offer "Make the file smaller first". In the one PDF for printing the pages are kept once and only the names are added, so it stays small. Say that one too: "About 21 MB".

**Phone.** The names from the clipboard, the page below. Arrows to look through. **Computer.** Names left, page right. A tap on a name shows its copy.

**Odd cases.** The same name twice: "Marta Lindqvist stands twice. Make 2 copies?" Empty lines are left out and counted. Names with "Last, First" from a sheet: as they are, nothing turned round. A very long name: smaller, then two lines, never cut. Arabic, Hindi, Chinese names: the letters of `cert.js`, which has them. Pages with different sizes or turned ones: the stamp is upright for the eye. A dark page: the light text is not seen, the preview shows it. A signed PDF: "The signature ends when a name is added." 1,000 names: in parts of 100, with stop.

**Honest.** People use this so that a leaked copy shows whose it was. **Say what it does not do:** "Somebody who wants to can take the name off again. It helps people to be careful. It does not protect the file." No hidden marks in this round, and if we ever have them, they are told to the reader. The names are not kept.

**Must be there:** paste names, three places, a tap on the page, ZIP and one PDF, size before. **Can wait:** more columns, a sheet file, passwords for each name.

**Test.** 30 names, a PDF of 5 pages in A4 and Letter mixed. Each file has its name on each page and no other: compare by script. Names of 60 letters, Arabic, Hindi. The one PDF: size, order, both sides. The old pages look the same below the stamp.

**Every country.** No title such as Mr or Mrs is added. "Copy for" can be changed into every language.

## 137. Missing page finder

**Where.** New page, "Is a page missing?", drawer Arrange pages. Search words: missing pages, check page order, page numbers out of order, scan skipped page, pages in wrong order, incomplete scan. Links from Scan to PDF, Organise pages, Rotate.

**What exists.** Nothing that reads printed numbers. The reading of scans can. Join bank statements has the right manner: "seems to be missing", and the gap shown as an empty box in a broken frame.

**First screen.** The file, nothing else. Then one large sentence:

- "**Page 14 seems to be missing.** Between the 13th and 14th page of the file."
- "**Pages 22 and 23 have changed places.**"
- "**Numbers 1 to 84, no gap found.** 3 pages have no number that could be read."

Below it the strip: small pages in the order of the file, each with the number that was read. Where one is missing, an empty box in a broken frame with "14?". Where one is there twice, both have "twice". A tap opens the page large with the number framed. **Only the interesting places at first,** with one page before and after, "Show all 84" below. On a phone nobody wants to scroll through 84 pages to find one hole.

**How it finds the numbers.** Not each number on a page, but the one that stands **in the same place and goes up by one**. Look at the top and foot of all pages, take the place where most pages fit. "12", "12 / 84", "Page 12", "- 12 -", "xii", "A-12". If "of 84" is printed, the end is known: "It ends with 80 of 84. The last 4 seem to be missing." That is the most useful find and the easiest.

**Two pages on one sheet, left and right numbers changing sides, numbers beginning at 1 in each chapter, a front page without a number:** all are normal and must not be called a fault. A new beginning: "The numbers begin again at the 31st page. Is it a new part?"

**Scans.** Only the strips at the top and foot are read, not the whole page. That is many times faster. "Reading the page numbers, 20 of 84". The person can tap a wrong one and type what stands there, and the sentence is made again.

**What one can do then.** "Put these in order" for changed places, with undo. "Add the missing page": a file or a photo, it goes to its place. "Leave one out" for a page that is there twice. "Save the file" only if something was changed. **If nothing was changed, there is nothing to save, and the button is not there.** Many come only for the answer. "Print this list" for the one who has to go back to the scanner: "Missing: 14, 37. Twice: 22."

**Phone.** Sentence, then the interesting places, one under the other. **Computer.** The strip as a wide band, pages as large as there is room.

**Odd cases.** No numbers at all: "These pages have no numbers. This page can not tell if one is missing." With the link to Page numbers. Numbers of paragraphs, dates and years at the foot: the rule with going up sorts them out. Every second page has one: it says so and counts in twos. A stack scanned from the back: "The order is turned round. Turn it?" with one tap. Only the odd ones, then the even ones (a scanner for one side): "First 1, 3, 5, then 6, 4, 2. Put them together?" **This one is worth much, offices do it every day.** Handwritten numbers: not promised.

**Honest.** "Seems", since a number can be read wrong or a page be left out by its author. Never "complete".

**Must be there:** the finding for text and scans, the sentence, the interesting places, typing one's own number, changed order put right. **Can wait:** adding a page, odd and even, print list, Roman numbers.

**Test.** Twelve files: all right; one hole; two holes; the end missing; one twice; two changed; turned round; new beginning in the middle; front pages in Roman numbers; no numbers; a scan with a tilt; a report with many years and tables at the foot. **How many false alarms? None is allowed on the first one.** 300 pages of scan on a phone: time.

**Every country.** Digits of other scripts. In Arabic and Hebrew the order of pages is the same, but the strip runs from the right.

## 138. Duplicate page remover

**Where.** New page, "Pages that are there twice", drawer Arrange pages. Search words: remove duplicate pages, repeated pages, same page twice, double pages, merged twice, delete copies. Links from Merge ("Was something added twice?"), Remove blank pages, 137.

**What exists.** Remove blank pages takes its pages out and shows a list afterwards. **Do not copy that way here.** An empty page is worth nothing. A page that looks like another one may be the second month of the same form.

**First screen.** The file or several. Then: "**6 pages are there twice.** Pages 13 to 18 are the same as 1 to 6." **Rows of pages are said as a row,** since that is what happened: somebody joined the same file twice.

Below: pairs. Left the one that stays, right the one that can go, both large enough to see a difference, with one tick between: "Leave the right one out". For a row one tick for all six, that can be opened.

**Three kinds, kept apart:**

1. **Exactly the same.** Same content in the file, or the same picture to the dot. Ticked at first.
2. **Look the same.** Two scans of one page, or one saved again. **Not ticked.** "These look the same. Have a look."
3. **Nearly the same.** The same form with other numbers, two statements, two versions. **Not offered as twice at all,** only behind "Show 4 that are nearly the same", and there the place that differs is framed: "Different here: 1,240.50 and 1,310.00".

**The most dangerous mistake:** two monthly statements with one different number are called the same. So for pages with text the words decide, not the look: one other digit, and it is kind 3. For scans: compare large and piece by piece, not only as a small picture. When in doubt it is kind 3.

**What comes out.** "**Save without 6 pages**". In the result: "Left out: 13 to 18. 12 pages stay." With "Save the 6 pages that were left out" as a second file. This costs nothing and helps sleep.

**Phone.** One pair at a time, both pages beside each other at half width are too small to compare. So: one page, and a button "Change to the other" that puts the second on the same place. **A difference jumps out when the picture changes on the spot.** That is better than two side by side, also on a computer. Below it "Leave it out", "Keep both", next. **Computer.** Side by side and the button.

**Odd cases.** Empty pages: all look the same. Leave them out of this and link to Remove blank pages. The same page three times: "3 times. Keep the first." A page twice on purpose (terms on the back of each invoice): "Page 2 comes 14 times, always after another page. Is it the back?" Not ticked. One page turned: found as the same, the upright one stays. Different sizes or one in grey: kind 2. Notes or a signature on one of them: **the one with more on it stays,** and that is said: "The second one is signed." Page numbers added later make two pages differ: kind 3 with the place framed. Several files: pages from other files too, with the name of the file. 500 pages: each page gets a short sign first and only those that match are compared closely.

**Bookmarks and links** to a page that goes: they go to its twin.

**Honest.** "No page is there twice. Compared: 84 pages. 3 look nearly the same." Nothing is taken out without the button.

**Must be there:** three kinds, rows, change on the spot, ticks by rule 24, the list in the result. **Can wait:** several files, notes that decide, saving what was left out, turned pages.

**Test.** One file joined twice; two scans of one stack; twelve statements of one bank with the same layout, **none may be called the same;** a form filled in by two people; terms on every second page; a signed and an unsigned copy; 500 pages. Both numbers in the report: found of those there, and wrongly called the same. **The second has to be 0.**

**Every country.** Nothing to do with a language, only the sentences.
