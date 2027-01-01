# Round 15 design notes

Pages nearest to the five ideas were opened with real files before writing this: Privacy scanner, Bates numbering, Letterhead and overlay and Resize pages at 360 and 1280 px; GST filing prep, Pages per sheet, Booklet, Front page and a 300 page PDF to JPG run at 360 px.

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

| Idea | Home | Mostly touches |
|---|---|---|
| 126 Time left on long jobs | The progress line of every tool. No new page | `ui.js` (`meter` only), new `lib/time-left.js` |
| 158 Link list before clicking | New page. One link from the Privacy scanner | new `lib/link-list.js` + css, `privacy.js` (one row), `tools.mjs` line |
| 164 Exhibit cover sheets | New page. Linked from Bates numbering and GST filing prep | new `lib/cover-sheets.js` + css, `tools.mjs` line |
| 167 Letterhead kept ready | Inside Letterhead and overlay. No new page | `ops-pages.js` (overlay), new `lib/letterhead.js` + css |
| 174 Print shop ready copy | New page. Uses the work of Resize pages | new `lib/print-shop.js` + css, `ops-pages.js` (export only), `tools.mjs` line |

## 126. Time left on long jobs

**Where.** In the dark bar at the bottom, in the progress line that all tools share. One change in `meter`, no change in the tools.

**What exists.** The line says "Drawing page 76", then the yellow bar, then "Stop". In a 300 page run the bar moved from 12 to 55 percent in about four seconds, and nothing said how long was left. OCR already sends its share done and "Reading page 3 of 100", so the numbers needed are there.

**First screen.** One more line under the step: "About 2 minutes left". The step stays where it is. The place for this line is kept from the moment the job counts as long, so Stop never jumps under a thumb.

**When it shows.**
- Nothing for the first 5 seconds. Then only after three steps are done and 10 seconds or more are left. A short job looks exactly as today.
- Work it out from the last part of the job, not from its start. Getting the reader ready is not part of the speed.
- Words, not a clock: "About 20 seconds left", "Less than a minute left", "About 2 minutes left", "About 15 minutes left", "More than an hour left". Seconds in tens, minutes in whole numbers, from 10 minutes on in fives.
- Change the words at most every 5 seconds. Going down is free. Going up only when the new number is a third higher and stays so for 10 seconds, then: "Slower than expected, about 6 minutes left".
- When it reaches the end but is not done: "Nearly done". Never "0 seconds".

**When not to show.** The share done goes back or jumps by more than a quarter (Compress to a size tries again and again); a download, which says "Getting the reader ready" as today; a step that cannot say its share. No number is better than a wrong one.

**Phone.** Under 400 px the line stands alone, 14 px or more. On Very large it wraps and does not push Stop off the bar. **Computer.** The same line, at the end of the row, in digits of equal width.

**Phone put away.** A phone may pause a page when the screen is off. If two steps are more than 30 seconds apart and the page was hidden, throw the old speed away and say nothing until three new steps. After one minute of work on a phone, once: "Keep this page open. It may pause when the screen is off."

**Odd cases.** Several files: time for all of them, with "File 2 of 5" in the step as today. One heavy page between light ones: use the middle value of the last steps, not the average. Stop pressed: the time goes away at once. Device clock changed: use `performance.now()`.

**Screen reader.** The whole line is spoken at each change today. The time stands in its own part with `aria-live="off"`, and is spoken once when it first appears and then at half way. Not at each step.

**Honest.** Always "About". In the questions of the OCR page: "It is worked out from the pages already done. Pages with more text take longer."

**Test.** Read a 30 page scan and write down each line with the real time left: after a quarter of the job it should be within a third. A 2 page file shows nothing. 300 pages to JPG shows nothing or one line. Compress to a size never shows a number that jumps. Hide the page for a minute. Stop and start again: the old speed is gone. Speed of the job is the same as before.

## 158. Link list before clicking

**Where.** New page, "Where do the links lead?" In Security. Search words: links, suspicious PDF, strange email, phishing, web address, QR. It has to be its own page: a worried person looks for this question, not for a score.

**What exists.** The Privacy scanner lists only the names of the sites ("Links to websites"), without the page, the words on the link or the full address, and calls it a small matter for privacy. Keep that row and add one link to it: "See every link and where it leads". The page viewer opens links; this page never does.

**First screen.** Choose the PDF, it runs by itself. Under the title: "Nothing is opened. The file stays on this device."

**Answer.** Heading "7 links to 3 sites", then one card for each site, most worth a look first:
- The site large and in full: "**example.com**". That is the part that counts. If the address is long, everything before it stands small and grey: "login.bank.account.**example.com**".
- "Page 2. The words on the page: Pay your bill" and a cut-out of the page with the link marked.
- "Full address" opens the rest, broken over lines, never cut with dots, and "Copy the address". Text only, not a link that can be tapped.

**What to point out.** Sign, word and reason. Only these, each with its proof:
- "The words say one site, the link goes to another", with both below each other.
- "Letters from another alphabet that look alike": show the letters and the plain form (xn--).
- "Goes to a number, not a name", "Short link, the real place is not shown", "Not secured (http)", "A name before the @ hides the site".
- "Opens a program or a file", "Sends the form to …", "Runs a script": in their own group, on top, "Not a normal link".
- Email and telephone links: own group, with the number or address in full.

No red page and no score. Most files have none of these, then: "Nothing unusual was seen in these addresses. That does not mean that the sites can be trusted."

**Also look for.** Web addresses that stand as plain text, because many readers turn them into links: "Written on page 3, not a link". A link that covers a full page or is not visible: "Covers the whole page". No reader for QR codes was found on the site, so say "Codes in pictures are not read".

**Advice, one line.** "Not sure? Do not use the link. Type the address of the site yourself, or ring the number you already have." No country, bank or help line is named.

**Next step.** "Save a copy without links" opens Remove hidden data, which has a choice for links already, with only that choice ticked. "Save this list" as text with the addresses made harmless ("example[.]com"), so the list cannot be tapped either.

**Phone.** The cards stand one below the other. The large site name breaks at dots. Buttons 44 px. The cut-out is at most 120 px high. **Computer.** List on the left, page on the right; the chosen link gets a thick line on the page.

**Odd cases.** No links: "No links in this file. 2 addresses are written as text." Scan: "The pages are pictures. Links are looked for, words are not." Locked: normal question for the password. 500 links: group by site, "and 60 more pages". Links inside the file ("Go to page 4"): only a count. Address with no meaning or cut off: show it as it is. The site name in Arabic or Hindi letters is normal, not a warning: only mixed alphabets inside one name are.

**Honest.** Never "safe", "dangerous" or "virus". It tells where a link leads, not what is there. A site can send people on to another one: say it in the questions.

**Test.** Watch the network: nothing goes out, also no small site pictures. A file with a link whose words say another site, xn--, an IP address, user@host, mailto, tel, a script, a form, a link in rotated and cropped pages. Real addresses with two-part endings (.co.uk, .com.au): the large part must be right, so ship a short list of such endings and show the whole host when unsure. Tap everywhere on the card: nothing opens.

## 164. Exhibit cover sheets

**Where.** New page, "Cover sheets for exhibits". In Edit and sign, beside Bates numbering. Search words: exhibit, annex, annexure, appendix, schedule, title sheet, divider, legal bundle. One link from Bates numbering and one from GST filing prep.

**What exists.** GST filing prep puts "Annexure A" in the corner of pages, makes an index and joins, but it is written for one tax in one country and makes no sheet of its own. Front page makes one page for homework. Do not add this to either. Take from the filing tool how it counts A to Z, AA and how it makes the index; put the counting in the new file and leave the old one alone.

**First screen.**
1. "Your files", in order, with the arrows as today.
2. "The word": Exhibit, Annex, Appendix, Schedule, or an own word. "The count": A, B, C or 1, 2, 3 or I, II, III. "Start at".
3. A picture of the first cover sheet, right under this. It changes while typing.

It works with nothing filled in: word, letter and the title from the file name, cleaned ("rent_contract-final.pdf" becomes "rent contract final").

**The list is the tool.** Each file is a row: the label large ("Exhibit C"), the title that can be changed right there, "4 pages". Move a row and the labels follow at once. Tick "Keep this label" when a paper has been named in a letter already: then only the others count on. The same label twice: "Exhibit C is used twice", at both rows.

**The sheet.** White, much room. Label large in the middle, title below, then a thin line and, if filled in, the case or matter name and "Put in by". Page count "4 pages follow", off at first. One look only, with "Large" or "Plain" letters. No scales, columns or seals. In the size of the first page of that file, or all A4 or Letter; chosen by "Size of the sheets": "Like each file" at first.

**Also.** "Add a list of exhibits in front" (label, title, page). "Add the label to the corner of each page", off at first. The rest under "More ways to adjust".

**What you get.** "One PDF" with a bookmark for each exhibit, or "One PDF for each exhibit" as ZIP, or "Only the cover sheets", for people who print and put them between paper. That third choice is the smart one: no files are needed for it, only a list of titles, one on each line.

**Phone.** A row is two lines: label and title, then the arrows and the x, 44 px. Titles open the keyboard with "next" going to the next title. The button says "Make 30 cover sheets". **Computer.** List on the left, sheet on the right, it follows the row in use. Rows can also be dragged; the arrows stay.

**Odd cases.** 30 files on a phone: read them one by one, do not hold all in memory. Pictures: put on a page as the filing tool does. Locked or broken file: name it, go on with the others only after a yes. Signed file: "Putting a sheet in front ends the digital signature in Exhibit B", with "Keep that one apart". Long titles: up to four lines, then smaller letters. More than 26: AA, AB. Forms: keep them, or say that they become fixed text.

**Honest.** "Courts and offices have own rules for exhibits. Check yours." Never "accepted" or "court ready".

**Kept.** Word, count and size only, in `pb-covers`. Titles, case and names are not kept.

**Test.** 30 files, label on sheet, bookmark and list all agree. Page numbers in the list are the real ones. Move, keep a label, then remove one. Titles in Arabic and Hindi on paper. A file of A4 and Letter pages. Only sheets from a pasted list. Text in the original files can still be copied.

## 167. Letterhead kept ready

**Where.** Inside Letterhead and overlay, on top of its options. No new page. Add the search words "kept letterhead", "headed paper".

**What exists.** The letterhead has to be chosen each time, with the grey file button of the browser, which looks foreign beside the rest. It takes only PDF. First and following pages can already differ (page 1 and the last page of the letterhead). The page never says so.

**First time.** The plain button turns into "Choose your letterhead", PDF or picture. After it is on: a small picture of it, with one tick under it: "Keep it in this browser for next time". Off at first, because a clinic may use a shared computer. Ticking says: "Kept here only. Anyone who uses this browser can use it."

**From then on.** The page opens with the small picture and the name chosen: "Clinic letterhead". Add a file, the preview is there, tap "Add the letterhead". Three taps with choosing the file. Beside it "Use another one" and "Forget it".

**From other places.** Where a letter is made (Write a PDF, Letters), the result gets "Add my letterhead" in the row "Next:", only when one is kept. On the desk it is in "Papers can go to" as the tool, nothing new there. Ask the owners of those pages for this line; it is not needed for the first version.

**Look and place.** What was chosen last is kept with it: under or over, pages, strength, scale. Make one choice clear in words: "First page only" or "First page, then a plain one" or "All pages". If the letterhead has two pages, take the second choice by itself and say: "Page 2 of your letterhead goes on the other pages."

**The smart detail.** Look at the free room. If text of the letter runs through the head or foot of the letterhead, say it before saving: "The text on page 1 runs into the letterhead", with "Move the text down" (scale the page to the free room) and "Leave it". This is what goes wrong each time, and today it is only seen on paper.

**Picture as letterhead.** A wide one goes on top over the full width, at the edge; a full page one fills the page. Say when it is weak in print: "This picture is small. It may look soft on paper."

**Phone.** The small picture is 72 px wide, the name and the two buttons beside it, below it at Very large. The bar stays as it is. **Computer.** Picture on the left of the row, page preview as today.

**How many.** One, as the idea says. The form in storage is a list, so a second one can come later. A second one today takes the place of the first: "Take the place of Clinic letterhead?" with Undo.

**Odd cases.** Scanned letter: under the page it cannot be seen. Notice this and choose "Over the pages" with white made clear, or say so. Letter on Letter paper and letterhead on A4: scale to fit as today, with a line. Letterhead with a password: keep it only opened, and say so. Bigger than 5 MB: keep it, and tell the size. No room or a private window: "This browser would not keep it. It works for this time." Batch: one letterhead on all files, one file name each. Signed file: say that the signature ends.

**Kept.** The file is too large for the small storage: own database `pdfbachat-letterhead`, choices in `pb-letterhead`. Both for `clean.js`: "your letterhead", with its picture there if easy. It has a name, address and maybe a signature. If a signature is seen as a picture near the foot, no guess; one line in the questions: "Do not keep a letterhead that has your signature on it."

**Test.** Keep, close the browser, open, add one file: right result in three taps. Forget: both are gone, also in another tab. Compare the saved page with the preview. Two page letterhead on a 5 page letter. Text can still be copied. With nothing kept, the tool gives the same files as before. The kept file does not go into a workflow recipe by itself.

## 174. Print shop ready copy

**Where.** New page, "Ready for the print shop". In Organise, beside Resize pages. Search words: photocopy, copy shop, xerox, print, sheets, how many papers. Links to Pages per sheet and Booklet; those are choices of their own and stay there.

**What exists.** Resize pages puts all on one size, but does not say which pages were another size, nor how many sheets are needed. It starts with "A4" and seven choices. This page asks one thing and answers three.

**First screen.** Choose files. It looks by itself and says, before anything is made:
- "24 pages. 3 are not A4", with "Pages 5, 9 and 10" and small pictures of them.
- "**12 sheets**, printed on both sides", large, with a drawing of a small stack. Beside it "One side" and "Both sides"; the number changes at once. This is the hero.
- "4 pages have colour: 2, 7, 8, 24", as shops ask more money for them. No price: that differs in each place.

Then one button: "Make the print copy".

**Choices.** "Paper": A4 or Letter (rule 3). "Sides". "Copies", 1 at first; the sheets count with it. More ways to adjust: "Pages on a sheet" 1, 2 or 4; "Turn wide pages" (on); "White edge" (5 mm, as many printers cannot print to the edge); "All in black and white"; "Each file starts on a new sheet" (on).

**The answer.** The PDF, the counted sheets, and a note for the shop that can be copied or shown on the screen, large: "24 pages, A4, both sides, 12 sheets, 1 copy, black and white. Print at 100 percent." The numbers must be those of the saved file. With "Add this note as a first page", off at first, and then it counts: "13 sheets with the note".

**What it does to a page.** Scale to fit, never cut, never stretched. Smaller pages: "Keep the size" or "Make larger"; larger is chosen first, except for cards and receipts under half a page, which keep their size. Say which: "Page 9 was made larger, 141 percent". Notes and filled forms become fixed, so they print; say it. Fonts stay inside, text stays text.

**Look out for.** Only what can be measured: "Page 3 has a picture that may print soft" under 150 dots an inch; "Page 6 is empty" with "Leave it out" (Undo); "Page 12 has text closer than 5 mm to the edge" and that is solved by the white edge. If all is fine: "All pages are A4 already. Your file can go as it is", and Download stays with the note only. No new copy for nothing.

**Phone.** The large number first, the pictures of odd pages in one row that wraps, not sideways. The two buttons for sides are 44 px or more. A student stands at the counter: "Show the note" fills the screen with dark letters on white. "Share" uses the share button of the phone. **Computer.** Found things on the left, stack and note on the right.

**Odd cases.** Odd number of pages: "The last side is empty". Several files: a table with sheets for each, and one sum. Mixed upright and wide: turned for the paper, still upright on screen for reading is not promised; say "Wide pages are turned for printing". Page of poster size: "Page 2 is 84 by 119 cm. It gets very small on A4", with "Leave it out" or "Keep it in". Word or picture files: take them if the page for Word can be used, else say "Save it as PDF first". Protected against printing: say it and ask for the password, do not go round it. 300 pages: sizes first, colour later, with a line that it is still counting.

**Honest.** "Ask the shop whether it needs anything else." Never "ready for any printer". Colour is what is seen on the screen, a machine may count another way; put it in the questions.

**Test.** Files with A5, A3, Letter and turned pages: each page of the saved file measures 210 by 297 mm, or 8.5 by 11 inches. Sheets for 1, 2, 3 and 24 pages, one side, both sides, 2 on a sheet, 3 copies: a copy always starts on a new sheet, so 3 pages on both sides in 3 copies is 6 sheets, not 5. Page with rotation and crop. Filled form prints filled. Black and white has no colour left. The note agrees with the file.

## Building at the same time

- **167 and 174 both open `ops-pages.js`.** 167 changes `overlay`, 174 only exports the function that lays one page on another size (from `resize`). They can run together if 174 adds the word `export` and at most moves lines inside `resize`. Join 174 first.
- **126 alone has `ui.js` and `stop.js`.** The others use `meter`, the runner and the result card as they are. 167 needs a nicer file button: build it in `lib/letterhead.js`, not in `fields` of `ui.js`.
- 126 is felt in all tools. Join it last and run the full tests after it, because a fault there is a fault everywhere.
- 158 alone has `privacy.js`, one row. The other reading of links goes in its own file.
- 164 adds one link to the pages of Bates numbering and GST filing prep. If those links are in `ops-pages.js` or `filing.js`, give the line to the lead.
- `tools.mjs` (158, 164, 174 new lines; 167 search words; links between tools) and `clean.js` (`pb-letterhead`, `pdfbachat-letterhead`, `pb-covers`) are joined by the lead, from the reports. Names of databases follow the form used today, so a change of the site's name does not lose what people kept.
- Smallest first if time is short: 126, 167, 174, 158, 164. In 174 the soft picture check can wait, the sheets cannot. In 158 the plain text addresses can wait, "words say one site, link goes to another" cannot.

## New ideas

- **Paper at the counter.** A page that shows one file and its note large on a phone, with nothing else of yours in sight. For the shop, the office or the school desk.
- **Same head on all pages of a day.** With a kept letterhead: drop ten letters on the desk, get ten finished ones, each with its own name and the date.
- **Tell me when it is done.** For jobs over two minutes: a sound or a notice when it ends, asked for only then and only on that job. Grows out of 126.
