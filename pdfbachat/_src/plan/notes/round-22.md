# Round 22 design notes

Opened before writing this, on the version of round 19: the desk with papers, PDF reader and Search many PDFs with made-up Hindi files, Easy reading view, Sign PDF at 360 px, Rename files by pattern. Read in the code: `home.js`, `study.js`, `find.js`, `ease.js`, `editor.js`, `rename.js`. The notes of rounds 20 and 21 are counted in, their builds are not seen.

- **194 is small,** but the tap it wants is taken: today a tap on the small picture of a paper takes its tick away.
- **101 is half built, in another tool.** Search many PDFs found "12" where the page has "१२", and "हिंदी" where it has "हिन्दी" beside it. The PDF reader said "No match" for 12 in the same file. Give the reader what the other has, then add the part that nobody has.
- **114 is nearly there, and nobody will find it.** Easy reading view has "Print it like this", which makes a new PDF with large text on A4 or Letter. It stands at the end of a panel of settings. **Make it a short way in, not a second machine.**
- **115 is half there for keyboards, and not at all for fingers.** The arrow keys move a thing by 1 point, with Shift by 10. A person with shaky hands on a phone has no arrow keys.
- **122 is close to a block that exists.** Rename has "First line of each PDF". New is: the words at a place that the person shows.

## Shared rules

Rules 1 to 21 of rounds 16 to 21 stay. New:

22. **Whatever can be dragged has buttons that do the same, seen as soon as it is picked up.** 48 px, with a word or a clear sign, and the step can be chosen. Not hidden under "More". Holding a button is never needed: each tap is one step.
23. **Where several files are treated by one rule, every result is shown before anything is saved, and the doubtful ones come first.**

**Who touches what.** No two builders share a file.

| Idea | Home | May touch | Must not touch |
|---|---|---|---|
| 194 Peek inside | The desk. No page | `home.js`, new `lib/peek.js` + css | `ui.js`, `stack.js` (round 21) |
| 101 Hindi search | PDF reader, Search many PDFs | `study.js` (only the search), `find.js`, new `lib/indic.js` | `core.js`, `lines.js`, `reflow.js` |
| 114 Large print copy | New page `large-print`, drawer Smaller and easier to read | new `lib/large.js` + css, `ease.js` only to export its maker of the PDF | `study.js`, `reflow.js`, `html2pdf.js` |
| 115 Without dragging | Sign, Edit, Fill in and all that use the editor | `editor.js`, `editor.css`, new `lib/steps-by.js` | `signature.js`, `sign-flags.js`, `card.js`, `arrows.js` |
| 122 Names from content | Rename files by pattern. No new page, a short name for search | `rename.js`, new `lib/spot.js` + css | `core.js`, `find.js`, Split PDF |

First names in the styles: `pk-` is used in four files, so **194 takes `pki-`**. `lgp-` (114), `ndg-` (115), `spt-` (122). 101 needs none. Search all css files first.

Two things need an order:
- **`home.js`:** 192 of round 21 changes the same rows. 194 starts when it is joined.
- **101 and 114** both read the text of a page. Neither changes `core.js`. If one of them needs that, it goes through the joiner.

For the joiner alone: lines in `tools.mjs` (the short name "Name files by content" with `of: "rename-files"`), and links: Easy reading and PDF reader to 114; Split PDF to 122.

Order, if hands are short: 115, 114, 122, 101, 194.

## 194. Peek inside from the desk

**Where.** On the paper on the desk, at each row and at a single paper. No tool, no search words.

**What exists.** A small picture of the first page, about 40 px wide, the name, the size. Two scans named "scan0012" and "scan0013" look the same. The whole row is the label of the tick: a tap on the picture took the tick away in my try.

**How it works.** The picture becomes a button of its own, with a small sign for "larger" in its corner. The tick keeps its box and the name. A tap opens the paper large, over the desk: the first page in the full width, the name above, "Page 1 of 12", and the next pages by scrolling down.

Below, always in reach: "**Use this paper**" (ticks it, and says "Used" if it is already), "Remove", "Close". Only these three. It is a look, not a second reader. A small link "Open in the PDF reader" for more.

**From one paper to the next.** Arrows at the sides with the name of the neighbour: this is how two scans are told apart. **The place is kept:** if one looks at page 3 of the first, the next opens at page 3 too. Side by side on wide screens can wait.

**Phone.** Full screen. Two fingers make it larger. Swiping to the side changes the paper only when the page is not enlarged, and the arrows do the same. The back button of the phone closes it and does not leave the site.

**Computer.** A window over the desk, not wider than the page needs. Escape closes it, arrows left and right change the paper, space scrolls. The focus goes back to the picture it came from.

**Odd cases.** A locked PDF: the picture shows a lock, a tap asks for the password once, "used here only". Word, Excel, ZIP: no pages. Show the name, the kind, the size, the date, and for a ZIP the list of names. Say "This kind can not be shown here. Tools can still use it." 800 pages: only draw what is near. A broken file: "This file could not be opened. It may be damaged." with a link to Repair PDF. A photo: turned the way it was taken. Dark: the page stays white.

**Motion.** The picture grows out of its row in a fifth of a second, so one knows which paper it is. Without motion for those who ask for that.

**Honest.** Nothing to say. It does not change the paper.

**Must be there:** own button, pages by scrolling, next paper, use, remove, back button. **Can wait:** same page kept, side by side, list in a ZIP.

**Test.** Two scans that look alike: how many taps until one knows? A tap on the name still ticks. Screen reader: "Look at scan0012, page 1 of 3". 40 papers with 100 pages: memory after closing. A file of 100 MB.

**Every country.** Right to left: the arrows change sides.

## 101. Hindi search inside PDFs

**Where.** PDF reader and Search many PDFs. Search words: Hindi search, find Hindi word, can not find word in PDF, Devanagari. The question in the reader: "Why is a word not found that I can see?"

**What exists.** `searchable` in `find.js` brings text into one form before comparing: digits, signs in one order, a space before a vowel sign taken out. The reader compares the letters as they are. So the same word is found in one tool and not in the other. Tried in the reader with clean Hindi: विकास, शर्मा, किरण, न्यायालय are found. "12" for "१२": no. In a file in which I had put the letters out of order on purpose, nothing was found by the reader.

**Three steps, each useful by itself:**

1. **The reader uses `searchable`.** Half a day, and it helps with every language (long numbers, hyphens at line ends).
2. **One word, several spellings.** हिन्दी and हिंदी, ज़िला and जिला, चाँद and चांद count as the same. The dot under a letter is often left out. Found, but the exact ones first: "3 times, and 2 written a little differently." Never in silence, a lawyer wants to know.
3. **Letters in the wrong order or form.** Two kinds that must be kept apart:
   - The vowel sign ि stands before its letter in the file, as it is drawn, or a half र comes at the wrong place. `indic.js` puts these in order for comparing.
   - **Old fonts** (Kruti Dev and others): the file says "fodkl" and the page shows विकास. The words are Latin letters with another picture. The name of the font tells it. Then translate by a table for that font. Only one table in this round, the most used one, as far as the licence of such a table allows. Else see below.

**When it can not be done.** If the page has Hindi letters for the eye and rubbish in the file, say what helps: "**The words in this file are stored in a way that can not be searched.** Read the pages from their picture?" and use the reading that the reader has for scans, with Hindi chosen. This is the honest way for all fonts without a table. The page must notice it by itself: many words, hardly one that looks like a word of any language, or signs from the private area.

**What the person sees.** The search box as it is. The mark on the page goes over the whole syllable, never through the middle of one. So 2 letters in the search may mark 1 larger piece, that is right.

**Typing.** Many people type "Vikas" and mean विकास. **Not in this round,** it finds too much that is wrong. But if a search in Latin letters finds nothing in a Hindi file, say: "This file is in Hindi. Try the word in Hindi letters."

**Phone.** The keyboard covers the lower half. The match goes into the upper third. **Computer.** No change.

**Odd cases.** Marathi and Nepali use the same letters with small differences. The signs for joining and not joining (invisible) are ignored. Words cut at the end of a line without a hyphen. Bengali, Tamil and the others have vowels before the letter as well: write the ordering so that these can be added, and test only what is promised.

**Honest.** "No match" is a strong sentence for a lawyer. If a part of the pages could not be read well: "No match in the pages that can be read. Pages 3 to 7 can not be searched."

**Must be there:** step 1 and 2, the vowel sign in step 3, the sentence when it can not be done with the way out. **Can wait:** a table for an old font, other Indian languages.

**Test.** Files from at least five makers: a word processor on two systems, a web page printed to PDF, a court order from an old font, a scan with text behind. **Ask for real files, the made-up ones all come from the same writer.** Ten words each, with the number of finds counted by eye. English search gives the same as before, in the same time, with 500 pages.

**Every country.** The order of signs is a matter of the script, not of India. Arabic without its vowel marks and with other forms of alef is the same kind of problem. Leave a place for it.

## 114. Large print copy

**Where.** New page, "Large print copy", drawer Smaller and easier to read. Search words: large print, big text, bigger letters, print larger, for grandparents, low vision, can not read small print. Links from Easy reading, PDF reader, Print.

**What exists.** Easy reading view with "Print it like this". It reads the page again as text, sets it in the chosen size and makes a PDF. Its panel has spacing, colours and more. The daughter who wants to print a letter for her father does not look for "calm setting".

**First screen.** One place for the file. Then **one question: "How large?"** shown in the true size, with the first words of the letter itself:

- "Large", 16 pt
- "Very large", 20 pt, chosen at first
- "Huge", 26 pt

And at once: "**Your 2 pages become 5.**" That number is the price, and it is seen before printing. Paper A4 or Letter, as the browser suggests. One button: "Make the large copy".

**True size on a screen** is not certain. So under the samples: "Hold a sheet of paper beside it, or print this one page to try" with a sheet that has all three sizes. For somebody who asks his father on the phone this is worth more than any preview.

**How it is set.** Plain clear letters, lines far apart, left side straight, no word cut, about 45 letters in a line, page numbers large: "Page 2 of 5". Black on white, for paper. Headings stay headings. Bold stays bold.

**Tables are the hard part,** and policy letters and bills are full of them. In Easy reading my statement came as small pictures of tables, with the rest of the columns as one long string of dates. So:
- Two columns (word and value): set as pairs, each value under its word. This is what most letters have.
- Three to five columns that fit: set again as a table in the large size.
- Everything else: the piece of the page as a picture, enlarged to the full width, on a page laid on its side if that helps. If its letters are then still under 14 pt: "The table on page 2 is still small." Do not hide it.

**Nothing may get lost.** A letter about money with a missing line is dangerous. Count the words and numbers of the old and the new file. If a number is missing: "These numbers are not in the copy: 4,500. See page 2." At the end of the copy one line in the large size: "**This is a copy in large letters. The original counts.**" With the name of the file and today's date with the month in letters.

**The other way.** "Only make the page larger": each page cut into two or four parts on one sheet each, nothing set again, with a strip that repeats. For forms, maps and drawings, and for all that reads badly. If the page finds few words or a form with boxes, it offers this first. The poster tool has the cutting.

**Phone.** The three samples under each other, full width. Preview of the first page below. **Computer.** The old page left, the new one right, scrolling together.

**Odd cases.** A scan: "This is a picture. Read the words first?" with the languages, then a warning that mistakes can be in it, with the old page beside it. Forms to fill in: the lines go, so offer the enlarged page. Foot notes: after the paragraph, not at the end. Headers that repeat on each page: once. Two columns: one after the other. Hindi, Arabic: larger lines, right to left. Signatures and stamps: as pictures at their place. 60 pages become 200: ask "Which pages?" first.

**Honest.** "The words are the same. The look is not." Not a legal copy. No promise for any illness of the eyes.

**Must be there:** three sizes in true words, number of pages, tables by the rules, numbers counted, last line. **Can wait:** cutting pages, the sheet to try, side by side.

**Test.** Ten real kinds of letters: insurance, bank, tax, hospital, power bill, court, school, contract in two columns, one scan, one form. Compare all numbers of old and new by script. Print one page and measure the letters with a ruler. **Give one print to a person over seventy and ask what is due and when.**

**Every country.** A4 and Letter. Letters of Chinese and Japanese need less size, those of Urdu more.

## 115. Hold and drag alternatives

**Where.** Everywhere the editor is used: Sign, Edit, Fill in, Highlight, Watermark by hand. No page and no search words, but a question in Sign: "I can not hold and drag well. What can I do?"

**What exists.** A thing is placed by a tap, moved and resized by dragging, with small handles. Keys move it by 1 or 10 points. After a tick is placed, the bar has colour and size and nothing to move it. Rule 22 is written for this one.

**First.** As soon as something is picked up, a row stands above the low bar, where the thumb is:

**Left, Up, Down, Right, Smaller, Larger, Done.** Seven buttons of 48 px need 336 px, and at 360 px there is just room. At Very large: two rows.

One tap, one step. The step is 2 mm at first. A small button "Step: 2 mm" changes to 0.5, 2 and 10 mm. **No holding.** Who wants to go far does something else, see below.

**Go there.** The best way to move far without dragging: "**Tap where it should go**". A button "Move to", then one tap on the page, and the thing stands there, its left foot at the tap. A wrong tap is put right by another, or by "Undo". Each tap within 10 mm of a line or a box in the form snaps to it, and says so: "On the line".

**Also in the row, behind "More":** "To the middle", "Level" (straightens it), "Same place on all pages", "Exact size" with numbers in mm.

**Shaky hands at the first tap.** A drag of less than 8 px is a tap. A second tap on the same place within half a second is ignored, not a second signature. A tap beside a small thing picks up the nearest one within 24 px. These are in the editor for everybody, without a setting.

**Dragging stays as it is.** People know it. But a slip has to be seen: after a drag say "Moved. Undo" for a few seconds. No other change of dragging in this round.

**The low bar.** On a phone the editor, the row and the yellow button share the lower part. While a thing is picked up, the row takes the place of the page buttons ("1 / 1", zoom), not a place above them. "Done" brings them back.

**Computer.** The same row beside the thing in the bar of settings. Keys as today. Say once: "The arrow keys move it, with Shift further."

**Screen reader and voice control.** Every button has a word: "Move left", "Larger". After each step, quietly: "80 mm from the left, 212 mm from the top". Voice users say what stands on the button, so the seen word and the read word are the same.

**Motion.** Each step is seen: the thing moves, and thin lines to the edges of the page show for a second.

**Odd cases.** At the edge: the button goes grey, with "At the edge" for the reader. Larger until it hits the page. Text: "Larger" changes the size of the letters, not the box. A line or an arrow: move whole, and its two ends one by one with "Next end". Several things picked: the row moves all. A turned page: "Up" is up for the eye. Undo: steps in the same direction within two seconds are one undo.

**Honest.** Nothing here is called "for disabled people". It is for anybody on a bus.

**Must be there:** the row, the step, Move to, taps that shake, undo in groups, words for readers. **Can wait:** snapping, exact size, ends of lines, other places of the site with their own handles (corners in Scan, cover in Redact). List those in the report, so that a later round takes them.

**Test.** Sign a form at 360 px with taps only, and never drag: from opening to saving. Again with keys only. Again with a mouse whose pointer jumps by up to 12 px at each click (a script can do that), twenty times: how often does the signature end on the line? Right to left page. Very large.

**Every country.** Millimetres, or inches where the paper is Letter: 1/16, 1/8 and 1/2 inch.

## 122. Name files by their content

**Where.** Rename files by pattern, as a new block "Words from the page", and a short name "Name files by content" that opens the page with this block. Search words: rename by invoice number, name PDF from text, rename scans by content, extract number to file name. Link from Split PDF: after cutting a pile of invoices this is the next step.

**What exists.** Rename has blocks (Words, Number, Date, Old name, First line of each PDF), a list of all new names, and saves copies as a ZIP. The block "First line" shows how one reads all files. **Do not build a new page beside it.**

**How it works.** Tap "+ Words from the page". The first page of the first file opens large. "**Tap the words that should be the name.**" Each group of words can be tapped, the larger piece lights up under the finger. A tap on "INV-2026-0418": below it "Take: INV-2026-0418" and the choice how to find it in the others:

- "**After the word "Invoice no."**", chosen when such a word stands to the left or above. This is much safer than a place, because invoices of different length move it.
- "**At this place on the page**", for forms that are always the same.

Then the list at once, for all files: new name, and beside it a small cut of the page with the words that were read. **The person checks with the eyes, not by opening 40 files.** The doubtful ones first (rule 23): "3 of 40 to check": nothing found, found twice, looks different from the others (the others have 13 signs, this one 4).

**Putting one right.** Tap the cut: this one page opens, tap the words there, only for this file. Or type.

**Two pieces.** The block can be used twice: number and name of the customer. Dates get their own form: "18 April 2026" becomes "2026-04-18", and if the order of day and month is not clear, it is asked once for all.

**Names that work everywhere.** `/ \ : * ? " < > |` become "-", which rename.js does for the old names, see how. Two files with the same number: " (2)" and it is said, since a double invoice is news for an accountant: "2 files have the number 0418."

**Phone.** The page in full width, tap, then a card from below with the piece and the two ways. The list has the cut above the name. **Computer.** Page left, list right. Arrow keys go through the list, the page follows.

**Odd cases.** Scans: "12 of 40 are pictures. Read them first?" with the language. Letters misread (O and 0): the cut beside it is there for that. Different suppliers: "After the word" finds some, not all: "Show another example" on one of those that failed, up to five patterns, each tried in turn. The number is on page 2: "Page" can be chosen. Words upside down on turned pages. Text in one piece for the whole line: cut at gaps and at the word before it. Locked files: named last, with the password asked once. 500 files: read one after another, with stop, the list fills as it goes.

**Private.** File names are seen by many (mail, printers, shared folders). If the piece looks like a number of an account or a person: "This number will be in the file name. Everybody who sees the file sees it." Once, not as a stop.

**Honest.** "Check the names before you save. Reading can go wrong." Copies are saved, the old files stay, as today.

**Must be there:** tap on the words, two ways to find it in the others, the cut beside each name, doubtful first, doubles. **Can wait:** several patterns, scans, page 2, the hint on private numbers.

**Test.** 40 invoices from four made-up suppliers with different places. How many are right without help, how many wrong ones are among those *not* marked for checking? **The second number has to be 0 with the test files, and both stand in the report.** Two with the same number. One without. Right to left. A name of 200 letters.

**Every country.** The word before the number is taken from the page itself, so no list of "Invoice no." in all languages is needed.
