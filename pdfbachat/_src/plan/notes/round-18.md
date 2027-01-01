# Round 18 design notes

Opened before writing this, at 360 px: Clear this browser (empty and with a draft), Flashcards from PDF with seven cards and its quiz, Resize pages, Ready for the print shop, Pages per sheet, Merge. Read in the code: `clean.js`, the cards in `ai.js`, `organizer.js`, `print-shop.js`, `ops-pages.js`, and the question paper maker (`questions.js`) in the folder of its builder, since it is not joined yet.

Four of the five are smaller than the list says, because much is there:

- **150 is there in all but two points.** "Clear this browser" lists everything by kind, counts it, removes it by tick, warns about bills and tells other tabs. Missing: the size of each kind, and a look into it before removing. And people do not find it by the question they have.
- **181 is there in one place.** "Ready for the print shop" has "Each file starts on a new sheet", on at first. Merge does not have it. Merge gets it; nothing new is made.
- **16 is mostly in the question paper maker of round 17.** Its builder already has Sets A to D, mixing of questions and choices, "All of the above" last, a key for each set and bubble sheets with the keys. What is left are three things around it, see below. If time is short, this is the one to leave.
- **21 changes the quiz that is there.** Today it asks missed cards again after three others and forgets everything when the page closes. The cards themselves are not kept either. Keeping them is the real work.
- **180 is new**, and small.

## Shared rules

Rules 1 to 14 of rounds 16 and 17 stay. The ones that matter most here: A4 or Letter by `paperHere`, both changeable; "In the print window choose 100%, not Fit."; both sides are asked and never guessed; the result says what it is and when it is older than the last change; what is kept is said at the place where it is kept.

15. **Binding side goes with the reading direction.** Left for most, right for Arabic, Hebrew, Urdu, Persian and for Japanese in columns. Booklet has the words already: "Opens from", "Left, like English and Hindi", "Right, like Urdu and Arabic". Use the same ones everywhere.

**Who touches what.** No two builders share a file.

| Idea | Home | May touch | Must not touch |
|---|---|---|---|
| 150 What this site has stored | Clear this browser. No new page | `clean.js`, `clean.css` | everything else. Links from other pages are for the joiner |
| 180 Margin for binding | New page `binding-margin`, drawer Print | new `lib/binding.js` + css | `ops-pages.js` (imports only), `print-shop.js`, `poster.js` |
| 181 Parts on front sides | Merge PDF. No new page | `organizer.js`, its css | `print-shop.js` (has it), `ops-pages.js` |
| 16 Test versions, what is left | Question paper. No new page | `questions.js`, `questions-paper.js`, new `lib/seats.js` + css | `bubble.js`, `create.js` |
| 21 Spaced revision | Flashcards from PDF. No new page | `ai.js` (only the function that shows the cards), new `lib/revise.js` + css | `study.js`, `clean.js` |

For the joiner alone: lines in `tools.mjs`, the new key of 21 in `clean.js` (after 150 is in), the links.

Order, if hands are short: 181, 180, 21, 150, 16. The first two are a day together.

## 150. What this site has stored

**Where.** In "Clear this browser". Not a second page: two pages that count the same things will one day say different numbers. Search words to add: what is stored, saved data, how much space, storage, privacy, cookies, my data, family laptop.

**What exists.** The list with ticks, names in words ("Resume", "2 recent tools"), warnings at bills and drafts, "There is no undo", "Remove 2 things", and an honest word about what is still here afterwards. Sizes stand only at files. Keep all of it.

**First screen.** The title of the part stays "What this site kept here", and one line comes first: "**5 kinds of things, 12.4 MB.** Only in this browser. Nobody else can see it from another device." If nothing is kept: "This site has kept nothing here.", as today.

Each row then: tick, name, what it is, **size**, and at the end "Look". "Look" opens the row in place:
- each thing for itself, with its own "Remove": "Resume “Office”, changed 29 Dec 2026", "“letter.pdf”, 1.2 MB, put here 12 minutes ago";
- which tool uses it, as a link: "Used by Resume builder. Open it";
- how long it stays: "Until you remove it", "Up to an hour", "Until this tab is closed".

Secrets are not shown in the row: a key for a service is "ends in 4f2a", a signature is a small grey place with "Show". Somebody may be looking over the shoulder; that is the person this idea is for.

**Two jobs, one page.** People come to clean a shared computer, or to look. The page keeps the ticks and the large button for the first. For the second nobody has to press anything: "Look" is enough, and "Remove" in a row takes only that thing, with "Undo" for as long as the page is open. The large button keeps "There is no undo".

**Size.** Counted, not guessed: for text the length of name and value, for files their bytes. Under 1 KB: "under 1 KB". The browser's own number for the whole site is larger and says nothing here, since other sites may share this address. Do not show it.

**Phone.** The size stands under the name, "Look" as a row of its own below, 44 px. One row open at a time. **Computer.** Size in a column, digits of equal width, so that the large ones are seen.

**Odd cases.** A part that the browser does not open: "Could not be read", with its tick, as today. A thing that is just being used in another tab: "Open in another tab" in place of "Remove". Private window: "This is a private window. All of it goes when you close it", only if the browser really tells. More than 20 things of a kind: the first ten, then "Show all 34". Something kept by an older version, which no tool knows any more: "Left over from an older version", ticked.

**Honest.** "This is what this site kept. Files in Downloads and the history of the browser are not in this list." Stands there in the questions already; bring it up under the list.

**A guard for later.** A test in the code of this page: every key that the site writes (`pb-…`, `pdfbachat…`) must have a name in the list. The test fails if a new tool forgets it. This is worth more than the sizes.

**Must be there:** sizes, "Look" with the single things, removing one, the sum, the guard. **Can wait:** saving all of it to one file and putting it back on another device; sorting by size.

**Test.** Fill all kinds, compare the sum with the bytes in the browser. Remove one resume of three: the other two are whole, and the one that was open is handled as `resumes.js` does it. A second tab open. Very large at 360 px with a file name of 80 letters. Screen reader: "Look, Resume, 3 KB".

## 180. Margin for binding

**Where.** New page, "Margin for binding", in the drawer Print. Search words: spiral, comb, wire, ring binder, punch holes, gutter, thesis, project, hole punch, stapled, inner margin, bound edge. Links from Resize pages, Booklet, Ready for the print shop, Page numbers.

**What exists.** Resize pages has "Extra margin", the same on all sides. Nothing moves left and right in turn. `put` and `onPage` in `ops-pages.js` move a page without turning it into a picture, and `marginsOf` finds where the print begins.

**First screen.** Choose a PDF. At once two pages beside each other as an open book, with the holes or the coil drawn in the middle, and the print at its true distance from it. Three questions:
1. "How is it bound?" "Spiral or comb", "Ring binder", "Staples at the edge", "Glued or sewn". Each only sets the number below: 12, 15, 10 and 15 mm. Say so: "These are usual. Ask the shop."
2. "Printed on": "One side", "Both sides". Not chosen at first when the file has two pages or more, and asked before going on, as in the colour split. This is where it goes wrong most.
3. "Bound at": "Left", "Right", "Top". Left and right with the words of Booklet about languages.

And the number: "Space at the bound edge: 12 mm".

**What it does.** First it looks how much white there is: "The print stands 25 mm from the left edge. With 12 mm for the coil, 13 mm stay white. **Nothing needs to move.**" That is a good answer and saves a person from making a worse file. If it is needed: moving first, and only if the print would leave the page on the other side, made smaller: "Moved 10 mm away from the coil", "Pages 14 and 30 are made 4% smaller, they were too wide". All pages of a file get the same size if more than a few need it, so that the letters do not jump.

Both sides: odd pages move to the right, even ones to the left (the other way round for binding at the right). Page 1 is a front side. If the document has a cover that is printed apart: "First page is the cover, leave it as it is", under "More ways to adjust".

**Phone.** The open book on top, full width, arrows to the next two pages, the three questions as buttons that wrap. **Computer.** Questions left, the book right and large.

**Odd cases.**
- Wide pages in between: bound at the left like the others, that is at their top when the book is turned. Turn the picture of the page to show it. If "Top": the other way.
- A coloured ground or a picture up to the edge: moving leaves a white strip. "Page 1 has colour up to the edge. A white strip will show at the coil." with "Leave page 1 as it is".
- Scans with a dark rim: `marginsOf` finds no white. "This looks like a scan. The space was measured from the edge of the page."
- Mixed sizes: each page for itself, with one line about it.
- Page numbers and forms go along. A signed file: moving ends the signature; warn as elsewhere.
- One page only: no left and right in turn; "Both sides" is not asked.

**Honest.** "The shop's machine decides how much is punched." And at the button: "In the print window choose 100%, not Fit."

**Result.** Name "thesis, for binding.pdf". The line says what happened: "80 pages, both sides, bound at the left. Moved 10 mm in turn. Nothing was cut off."

**Must be there:** the look at the white that is there, one and both sides, left, right and top, moving before making smaller, the open book. **Can wait:** marks for the holes, a wider space in the middle of thick books, several files.

**Test.** Text page, wide page, page turned by 90, scan, full colour. Odd and even measured in the PDF: distance from the bound edge the same on both. Text can be copied, links still in their place. Bound at the right: mirrored. A4 and Letter in one file.

## 181. Start parts on front sides

**Where.** In Merge PDF, under the pages, when there are two files or more: one tick, "Each file starts on a front side", with the line "For printing on both sides. Adds an empty page where one is needed." Search words for Merge: chapters, both sides, front side, right-hand page, duplex.

**What exists.** "Ready for the print shop" has "Each file starts on a new sheet". It stays; use its idea, not its file. In Merge one can put in an empty page by hand ("Blank" under "More"), with its own look on the desk. The automatic ones look the same but carry the word "Empty side".

**How it works.** The tick is off at first: most people send the file, and then empty pages are in the way. When it is on, the empty pages lie on the desk between the files at once, seen and counted: "2 empty pages added. 14 pages, 7 sheets." They follow when files are moved, pages removed or added. They are not picked up by "Pick all", do not count in "Remove blank", and go away with the tick. If somebody takes one away by hand, it stays away and the tick changes to "Partly", with "Add them again".

**What is a part.** Each file, as long as its pages lie together. When pages of two files are mixed by hand, nobody can say where a part starts: "Pages of these files are mixed. An empty page is added only where a whole file starts." Pictures: each picture is a file; when there are only pictures the tick is not shown.

**One step further, and cheap:** the same tick for one file with bookmarks: "Each chapter starts on a front side", taken from the bookmarks of the first level. A trainer often has the chapters in one file already. Show it only if bookmarks are there.

**The empty page** has the size and the direction of the page before it. Really empty: no words such as "left empty on purpose" at first. Under "More": "Print a small line on empty pages", with words that can be changed; some offices want this.

**Phone.** The tick stands above the yellow button, not hidden in "More". The desk scrolls to the first empty page once, so that it is seen what happened. **Computer.** The same place.

**Odd cases.** Page numbers that are printed in the file do not change; say it once: "Printed page numbers stay as they are." Bookmarks point to the right pages afterwards. Last file with an odd number of pages: no empty page at the end. A file that is one page long: gets its empty back. Order changed after the tick. Undo goes back over the tick too.

**Honest.** "For both sides. If you print on one side, leave it off."

**Must be there:** the tick, empty pages seen on the desk, correct after each move, bookmarks right. **Can wait:** chapters by bookmark, the small line, "4 pages for a booklet".

**Test.** Files with 3, 4, 1 and 2 pages: starts at 1, 5, 9, 11. Move, remove a page, take the tick off: as before it. Pages with other sizes. Output compared with the same made by hand. The way back from "Earlier versions".

## 16. Test versions: what is left

**What the question paper maker has already** (seen in its code, before joining): "Sets": Set A and B, up to D. "Mix the questions within a section", "Mix the choices", "All of the above" last, texts to read stay with their questions, warnings for "the answer above", a key for each set in one file for the teacher, "Mix again", and bubble sheets with set codes and keys. That is the whole idea as it stands in the list. **Do not build a second tool.** Add "shuffled versions, different papers, anti copying, multiple choice sets" to its search words.

**What is missing, in this order:**

**1. A test that already exists.** The teacher with forty pupils has the test as a PDF or in Word. Today it has to be copied by hand. In the question paper: "Open a test you have", for PDF, Word and text. It reads the text, puts it into the box, and says what it understood: "Read 30 questions, 28 with choices. **Look at 7 and 19:** the choices are not clear." These two are marked in the text and as cards. Pictures in the test are not lost in silence: "The file has 3 pictures. Put them in again at questions 4, 11 and 12." A key at the end of the file ("1. b 2. c ...") is offered: "Found a list of 30 answers. Use it as the key?" Scans: "This is a scan. Read it with OCR first", with the link. Reuse the text reading of the other tools; no new reader.

**2. Good mixing, and shown.** Today it is mixed by chance. Two sets can then have the same answer at the same number quite often, and that is what the neighbour sees. Mix so that for neighbouring sets as few as possible are the same, and show the count: "Set A and Set B: the same letter at 6 of 30 numbers." By chance alone it would be about 7 or 8 with four choices. The right answers are spread evenly over the letters. "Mix again" counts anew. And the same paper makes the same sets again next week, or the printed keys are worth nothing: keep the number that starts the mixing with the paper, and print a short code at the foot of each set and of its key, "A 4F2". If code and key are not the same, they do not belong together. (The first part is in the code already: `start` and "Mix again". Check that it holds after a reload.)

**3. Who gets which.** "How do they sit?": rows and places in a row. A small plan: A B A B, next row C D C D, so that nobody has the same set beside, in front or behind. With two sets a chess board. Then "Print for this room": the papers come out in the order of handing out, row by row, so that the teacher gives them out without looking. For forty pupils this saves the sorting. In `lib/seats.js`. No names of pupils are asked for.

**On the paper.** The set is said openly, "Set B", in the corner, and in the name of the file. A hidden mark would be a trap for pupils who hand in the wrong key.

**Key for marking.** One page for the teacher with all sets beside each other: number, A, B, C, D. For each set also "Question 1 here is question 14 in Set A", so that one can see later which question was hard for all. Small and on the second page.

**Phone.** The plan of the room as a grid that fits the width, up to 8 places in a row, then smaller letters without words. **Computer.** Beside the paper.

**International.** Letters of the choices and of the sets can be others (1 2 3, а б в, ا ب ج); the word "Set" can be changed ("Version", "Form", "Group"). Right-to-left: the plan is seen from the front of the room; say it: "Seen from the teacher's desk".

**Must be there:** 1 and 2. **Can wait:** 3, the list for looking up questions.

**Test.** Six real tests from Word and PDF with other ways of writing choices: a), (A), A., 1), two in a line. Four sets of 30: count the same answers beside each other by script, and that each key fits its set by solving it. Reload and make again: the same bytes in questions and key. A room with 5 rows of 8: no neighbours with the same set.

## 21. Spaced revision for flashcards

**Where.** In Flashcards from PDF. A third button beside "Flip through" and "Quiz": "**Learn for a date**". And on top of the page, before "Your file", when there are cards to learn: "**Biology: 14 cards today**", "Start". Search words: spaced repetition, revision, learn, exam, daily cards, remember, vocabulary.

**What exists.** Cards made on this device or with a service, to be changed by hand, "Quiz" with "I knew it" and "Not yet" (a missed card comes back after three others), and a file for another card program and CSV. The cards are not kept: close the page and they are gone. So first:

**Keep the cards.** "Keep these cards in this browser" with a name, the name of the file at first. Not by itself: said, with one tap. "Learn for a date" does it too and says so. Several sets, as in the resume builder: small papers in a row, open, rename, delete with a line to bring it back.

**First screen of learning.** The person says one thing: "**When is the exam?**", a date, or "No date". Then it says what comes: "60 cards, 21 days. About 12 cards a day, 4 minutes." If it can not be done: "60 new cards in 2 days is a lot. Start with the 30 you missed in the quiz?" Never a warning that shames.

**A card.** Question, "Show answer", then three buttons in place of two, with the time below each: "**Again**, in a few minutes", "**Good**, in 3 days", "**Easy**, in 8 days". People see what their tap does, and need no words about the method. Keys 1, 2, 3 and the space bar.

**The rule, simple and written down.** Boxes, not a secret formula: 1, 3, 7, 16, 35 days. Again: back to the start and once more today. Good: one step on. Easy: two steps on. With a date: no card is set later than two days before it, the steps get shorter in proportion, and in the last two days every card comes once, the hard ones first. The sentence for the questions: "Cards you know come later, cards you miss come sooner. This is a known way to learn; it does not promise a mark."

**The end of a day.** "Done for today. 14 cards, 11 known. Tomorrow 9." and a small row of the next seven days with numbers. No flames, no chains of days, no "you lost your streak". After a week away: "31 cards are waiting. Do 15 today?", and the rest is spread by itself.

**Reminding.** The page can not ring by itself when it is closed. Do not pretend. Offer the calendar file that other tools here make: "Put 20 minutes a day into your calendar". Reuse `calendar.js` (imports only).

**Back to the source.** "Show page" is there while the file is open. For kept cards: the number of the page and the name of the file stay, "Page 12 in biology.pdf". The file itself is not kept; say so.

**Phone.** The card fills the space, the three buttons stand at the bottom in reach of the thumb, 56 px, the time under the word. A swipe may do the same but is never needed. At Very large the buttons stand one below the other, "Again" on top. **Computer.** Keys, card in the middle, not wider than 640 px.

**Languages.** Cards in any script, `dir="auto"` on each side for itself: a word list often has two languages. Long answers scroll inside the card. "Ask the other way round", answer first, for words: a tick for the set.

**Odd cases.**
- The day changes while learning: what was started is finished as today. A day begins at 4 in the morning, since many learn late.
- The clock of the device is set back: no card gets a time below zero; it is simply due.
- Travelling to another time zone: days are counted by the local calendar, not by 24 hours.
- A card changed by hand keeps its place; if the answer was changed: "Start this card anew?"
- Two tabs: the later answer counts, no card gets lost. Look at how `resumes.js` does it.
- No room in the browser: say it before learning, not after.
- The exam is over: "The exam was yesterday. Keep the cards without a date, or delete them?"

**Kept.** Cards, boxes and dates in the browser, key `pb-revise` or a small database if sets get large. "Only in this browser. Clearing it deletes them." With "Save to a file" and "Open a saved set", so that the work of three weeks can go to another device. For `clean.js`: "card sets you are learning", not ticked by itself, like bills, since weeks of work are in it.

**Honest.** The number of days is a plan. "Cards made by the page can be wrong. Mend them when you see it", with "Change this card" right at the card, not at the bottom of the page.

**Must be there:** keeping sets, date, three buttons with their times, today's cards on top, saving to a file, changing a card while learning. **Can wait:** calendar, the other way round, the row of the next days.

**Test.** By script with a clock that can be moved: 60 cards, 21 days, one who knows 80 percent: no day above twice the average, each card seen at least three times, all once in the last two days. A week away. Clock back. Reload in the middle of a card. Old quiz works as before. 360 px at Very large with an answer of 400 letters in Arabic.
