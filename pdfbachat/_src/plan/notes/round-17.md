# Round 17 design notes

Opened before writing this, at 360 px: Pages per sheet, Booklet, Shelf price labels, Graph and practice paper, Bubble answer sheets, Assignment front page, Form letters, CSV to PDF, Resume builder and Write a PDF. Read in the code: the result of all tools (`results`, `wasSaved`, `lateMark`, `made` in `ui.js`), the earlier versions, and the list readers.

What gets smaller, or turns out another way than the list says:

- **146 can not use words of its own when a tab is closed.** Browsers show their own fixed sentence there, and on phones often nothing at all. So the question at closing is only the last net. The better half is ours: links inside this site, and a new file that would take the place of the old result.
- **12 becomes "Biodata for introductions"**, not a resume with other headings. It must work with any family, faith and country, and with very little told.
- **15 has a neighbour.** The answer sheet for bubbles and its key exist. The question paper hands the key over to it and does not draw bubbles.

## Shared rules

The nine rules of round 16 stay as they are (every country, month in letters, A4 or Letter by `paperHere`, numbers in the browser's own form, no name of this site on paper, honest checks, plain words, large text with Stronger colours, nothing kept without a word). Five more, for things made to be printed:

10. **100 percent.** Everything here that is measured on paper says at the button: "In the print window choose 100%, not Fit." Practice paper has this line. Use the same words.
11. **What you see is what comes out.** The picture on the page and the PDF are drawn from one list of items, as practice paper and the answer sheet do. No second drawing.
12. **Text stays text** in the PDF, so that it can be searched and copied, in all scripts that `drawLine` can draw. If a letter can not be drawn, say which one, before making.
13. **Labels on the paper can be changed**, also into another language. The page itself stays English. Give a small set of ready words only where a native speaker has read them; else an empty box is better than a wrong word.
14. **The result says which one it is.** The last review found two resumes with one file name. File names here carry what tells them apart: "Class 7 maths 2027-01-10.pdf". And results that are made from a form on the page use `lateMark`, so that an old file never looks new. Many pages that make a paper are in the list `OWN`, which turns this off. Do not add new ones there without `box.sig`.

**Where each one lives**

| Idea | Home | Touches | Must not touch |
|---|---|---|---|
| 146 Warning before leaving | Every tool. No new page | `ui.js` (`results`, `wasSaved`, `handTo`), new `lib/unsaved.js` | `editor.js`, `zipdesk.js`, `zip-room.js` |
| 177 Poster | New page, drawer Print | new `lib/poster.js` + css | `ops-pages.js` (imports only) |
| 178 Address labels | New page, drawer Print; second link in Many files and office work | new `lib/addresses.js` + css, exports from `labels.js` | `cert.js`, `letters.js` |
| 12 Biodata | New page, beside Resume builder | new `lib/biodata.js` + css | `resume.js`, `resumes.js` |
| 15 Question paper | New page, drawer Study and teach | new `lib/questions.js` + css | `bubble.js` (hands over by storage or `handTo`), `create.js` |

No two builders share a file. `tools.mjs` lines and new keys for `clean.js` go into the report, for the joiner.

Order, if hands are short: 146, 177, 178, 15, 12.

## 146. Warning before leaving with a result that was not saved

**Where.** Everywhere a result stands. No new page and no setting.

**What exists.** `wasSaved` already notes a download, for each file. Editors and forms with changes ask the browser before closing (`beforeunload` in `editor.js`, `arrows.js`, `hide.js` and others); leave them alone. "Earlier versions" keeps files while the tab is open, but only after a result goes on to another tool. "Next: Compress" and "Put on the desk" take the file along.

**What counts as saved.** Download, Download all, Share that ended without a cancel, "Save to a folder" (128), "Put on the desk", "Next". Opening the preview is not saving. With several files: all, or the ZIP. If some are saved: "3 of 5 files are saved."

**When to ask.**
1. *A link of this site* (menu, home, another tool): our own small window. "The file is not saved yet", the name of the file, then "Download and go", "Go without it", "Stay". "Download and go" is the large one.
2. *A new file or "Start again" while a result stands:* no window. The result goes, and a line stays for as long as the page is open: "The last result was not saved. Bring it back". This is kinder than a question, and it also helps those who tap too fast.
3. *Closing the tab, or reloading:* the browser's own question. We can not choose the words. Do not promise them anywhere.
4. *The back button:* the same as 1 where the page can catch it, else as 3. Never put false steps into the history to hold somebody.

**Once.** Asked once for each result. After "Go without it" or "Stay" it does not ask again for that one.

**When never to ask.** Results that took less than a moment to make and can be made again with the form still kept: ask only at closing, not at links. A result with "Made before your last change". A result that is only words on the page. When a run is still going, the older rule of the page stands.

**First screen.** Nothing new, until it is needed. In the result, after a download, the button says "Downloaded" with a tick for a moment and then "Download again". So the person sees the state before the page has to ask.

**Phone.** The window from below, three buttons one under the other, 48 px, within reach of the thumb. Most phones drop a tab in silence, so number 2 matters most there. **Computer.** Window in the middle, Enter is "Download and go", Escape is "Stay".

**Odd cases.** The browser stops the download: "Go" waits until the file was handed over; if it fails, stay and say so. Two results on one page. A result inside the desk or the open ZIP: these have their own rules, so leave them out. Very large files: "Bring it back" keeps one result only, and lets it go above 200 MB, with "The last result was too large to keep".

**Honest.** "Not saved yet" means: not taken from this page. After a download say "Downloaded", not "safe". The browser does not tell us if the file arrived.

**Must be there:** 1, 2 and 3, once for each result, the "Download again" state, nothing asked after saving. **Can wait:** the back button, results kept over a reload.

**Test.** For merge, split into 5, compress, resume: make and leave by link, close, reload, back. After download: no question anywhere. After Share cancelled: still asks. After one of five saved. "Bring it back" gives the same bytes. Keyboard only, and a screen reader hears the title first. An editor with changes and a result: one question, not two.

## 177. Poster over many sheets

**Where.** New page, "Poster on many sheets", in the drawer Print, beside Pages per sheet. Search words: poster, banner, tile, large print, big, A3 on A4, enlarge, several sheets, wall chart, pattern. Links from Pages per sheet, Resize PDF and Image to PDF.

**What exists.** Pages per sheet does the opposite. "Repeat a single page across the sheet" is not this. `SIZES`, `put` and `carry` in `ops-pages.js` put a page onto another one without turning it into a picture. Use them, so that letters stay sharp at any size.

**First screen.** Choose a PDF or a picture. Then at once a wall: the poster, with the edges of the sheets drawn over it, and the size in large letters: "**2 across, 2 down. 4 sheets.** 40 by 57 cm, 16 by 22 in." Under it one question: "How large?" with "4 sheets", "6 sheets", "9 sheets", "16 sheets" and "My own size". A second row: the paper in the printer.

**My own size.** Width or height, in cm or inches; the other one follows. The page chooses upright or sideways sheets by itself, whichever needs fewer, and says so.

**Overlap and joining.** Each sheet repeats 10 mm of its neighbour. Printers can not print to the edge, so the picture stands inside a margin of 8 mm on every sheet, never less than 5. On the right and lower side: a thin dashed cutting line, with the words "cut here" once. On the neighbour: small corner marks where the edge goes. In a corner, in the part that is glued over or cut away: "Row 1, sheet 2 of 3". Never inside the picture that stays visible.

**The plan.** One more sheet, or at the end of the PDF: a small picture of the wall with the sheets numbered, and three lines: "1. Cut along the dashed lines. 2. Lay the sheets out as shown. 3. Glue from the top left." It may be turned off.

**Fit of the shape.** The page is never stretched. If the shape does not fill the sheets: white is left, or "Fill the sheets, cut the edges" with the lost part shown in the picture. Empty sheets are not printed: "2 of 9 sheets would be empty. They are left out."

**Quality.** For pictures: "This picture has 60 dots per inch at this size. It will look rough from near, fine from across a room." Say it below about 100. For letters and drawings say nothing.

**Phone.** The picture of the wall first, full width, then the sizes as large buttons that wrap. A tap on a sheet shows that sheet as it will print. **Computer.** Left the choices, right the wall; arrows left and right change the number of sheets.

**Odd cases.** A PDF with many pages: "Which page?", one at a time at first. A page of the same size as the paper with 1 sheet: "This fits on one sheet already." More than 50 sheets: ask. Pages turned or cut inside the file. Locked file: as everywhere. Paper A3 or Legal in the printer. Right-to-left: the numbering still begins top left, since it is a picture; the plan shows it.

**Honest.** "The size is right only at 100%." With a line of 5 cm on the plan sheet to measure: "This line is 5 cm long. If not, the printer changed the size." On Letter also 2 in.

**Must be there:** number of sheets and own size, overlap, cutting lines, sheet names, plan with the line to measure, sharp letters. **Can wait:** several pages at once, no overlap for those who tape edge to edge, moving the picture by hand.

**Test.** Put the sheets together again by script at the given overlap and compare with the page made large. A4 and Letter; a very long banner; a page turned by 90; a photo of a phone; text can be marked in the PDF. Print one at 100% if a printer is there, and say so if not.

## 178. Address labels from a list

**Where.** New page, "Address labels", in the drawer Print, with a second link beside Form letters. Search words: address, envelope, mailing, stickers, invitation, wedding cards, post, sheet of labels. Links from Form letters, Shelf price labels and CSV to PDF.

**What exists.** Shelf price labels has the hard part: the person's own label paper with sizes, "start at label number", plain paper with lines to cut, papers kept by name. The papers people saved there must be there here too, and the other way round (`pb-labels`, `papersIn`). `cert.js` reads pasted tables with headings, `office-in.js` opens Excel and CSV. Take these; do not make a third reader.

**First screen.** One large box: "Paste the addresses. Leave an empty line between two." Below: "Or open a list from Excel". Then at once the sheet with real labels, and "**200 addresses, 9 sheets**".

**Reading them.** Two ways, found by itself and always said: "Read as 200 addresses, an empty line between them", or "Read as a table: Name, Street, Town, Postcode, Country". If it is wrong, one tap changes it. An address is printed in the order and with the lines it was given. **No sorting, no putting in commas, no capital letters by itself.** Every country writes addresses another way, and the person knows it better than we do. For a table: each filled column becomes a line, in the order of the table, and columns can be put on one line ("Postcode and Town") by dragging, or by a small arrow.

**One label.** The lines from the start side, in the size that fits, all labels in the same size. If one address is too long, only that one gets smaller, and it is named: "3 addresses are printed smaller". Nothing is cut off, ever. First line bold: choice. "To" and a sender: under "More ways to adjust".

**Paper.** "Plain paper, cut by hand" first, with thin cutting lines, 3 by 8 on A4 and 3 by 10 on Letter. Then the person's papers. Then "My own label paper": how many across and down, size of one, first edge. With a line "Hold a printed test sheet against the label sheet before using the good paper", and a button "Print a test sheet" with only frames.

**Each one so many times.** "Sender's address, a full sheet": one address in the box makes a full sheet by itself: "One address. Fill the sheet with it?"

**Country line.** If the list has a column for the country and the person picks "I post from…", the own country can be left out. Off at first. Do not guess the country from the address.

**Phone.** Box, count, one label large with arrows to look at the next, then the paper. The full sheet behind "See the sheet". A swipe is not needed for anything. **Computer.** List left, sheet right. A click on a label marks its lines in the list, so that a mistake is quickly mended.

**Odd cases.**
- The same address twice: "4 addresses are there twice. Print them once?" Never by itself: families share a house.
- A line with only a name: "2 addresses have one line only: line 14, line 80."
- Arabic, Hebrew, Urdu: from the right, each label for itself. Numbers inside stay in order. Mixed lists are common.
- Postcodes that Excel made shorter: in a table a column of numbers with some one digit short gives "Did the postcodes start with 0? Excel takes it away." Nothing is changed by itself.
- 2000 addresses: count goes up, with Stop.
- Half used sheet: "Start at label 7", from the price labels.

**Private.** This is a list of where people live. It is read on this device, not kept, and gone when the page is closed; say it at the box in one line. "Keep this list in this browser too" with a tick that is off, as in Form letters. The result file is the person's own matter.

**Honest.** "Printed as you wrote them. This page does not check if an address is right."

**Must be there:** both ways of pasting, own papers shared with price labels, nothing cut off, right-to-left, starting place, test sheet, cutting lines. **Can wait:** envelopes, a small picture on each label, sender on the same label.

**Test.** 200 addresses of 12 countries, among them Japan (postcode first), Germany, the United Kingdom, Brazil, India, Egypt in Arabic, the United States. Count the labels, read each back from the PDF and compare line by line with the list. A4 and Letter. An address with 8 lines. A paper saved in Shelf price labels appears here, and price labels works as before.

## 12. Biodata for introductions

**Where.** New page, "Biodata", beside Resume builder. Title on the page: "Biodata for a marriage introduction", with one line below: "A page about a person and the family, to give to another family." Search words: biodata, marriage profile, matrimonial, rishta, shaadi, introduction, family details, CV for marriage, shidduch resume.

**Who, outside one country.** Families in South Asia and their relatives all over the world, Muslim families in many countries who exchange a "marriage CV", Jewish families with an introduction page, families in West Africa and in the Gulf. In some places "biodata" simply means a form with personal details for a job, a school or a competition. So the page starts with "**What is it for?**": "Marriage introduction" and "Personal details for a form or an office". The second one leaves out family and wishes, and has signature and date. The difference is only which boxes are open. One page, two uses.

**What exists.** Resume builder has the fields with rows to add, the preview, and since round 16 several copies. Take the way it looks and works, not the file. `photo.js` cuts and turns a photo. The made-up example must not repeat the fault of the resume: **no example in the boxes, ever**. Grey hints only, and an empty box prints nothing.

**First screen.** Photo place, Name, and a row of parts that can be tapped on: "About", "Education and work", "Family", "Faith and customs", "Wishes", "Contact". The first two are open. Each part has a few usual lines and "Add a line of my own", where also the word on the left is free. **A line that is empty is not printed, and nobody is told that something is missing.** The paper stands beside it and fills up while typing.

**Usual lines, and how they are named.** Date of birth or only age; height in cm or feet and inches, as typed; languages; education; work; where the person lives. Family: parents, brothers and sisters, in free lines. Faith and customs: one free line, with a hint "If you wish, in your own words". **No list to choose caste, community or faith from, and no box for skin colour, weight or income.** Who wants to write such things can add a line of their own. This keeps the page fit for every country, and does not say to people that these things are expected.

**Private details, the main care.** This paper is passed on, photographed and sent to people nobody knows. So:
- **Two versions with one tap: "To pass on" and "Full".** "To pass on" is chosen first. It leaves out the phone number, the exact address, the full date of birth (age stays), names of employers, and the photo if wanted. A list shows what is left out, each with a tick to change it. "Full" is for a family one has spoken to.
- Next to the choices, once: "People may pass this on. Leave out what you would not tell a stranger."
- "For the family of ..." as an optional small line at the foot, so that one knows later where a copy came from.
- Never ask for number papers (passport, national number), and if a line looks like one, say: "This looks like the number of an official document. Leave it out?"
- Birth time and place are used for a horoscope by some families, and also by people who steal names. They stand under "Add a line", with a word on it.
- Not kept, unless "Keep this in this browser" is ticked, and then with the photo. "This may be a shared computer" stands at the tick. In the file: no hidden details of the photo, such as the place where it was taken.
- If it is about another person: "Has the person seen this page?" as a line at the end of step 3, not a question that stops.

**Age.** If the person is younger than 18 by the date of birth: for the marriage use the page does not make the paper. "This page makes introductions for adults only." For the other use nothing changes. The age is written as on the day of making, with the date small at the foot: "Age on 29 Dec 2026".

**Look.** Four plain designs: "Quiet" (one column, much white), "Two columns" with the photo at the side, "Frame" with a thin double line, "Colour band". No gods, crosses, rings or flowers as fixed pictures. "Words or a small picture on top" is empty and takes what the family wants, such as an opening line in their own script. One page is the aim; if it gets longer, say "This is 2 pages. Smaller letters, or keep 2?"

**Languages.** The left-hand words can all be changed, and the whole paper can run from the right. Two languages on one paper, side by side: can wait.

**Phone.** One part open at a time, the paper behind "See the page". Photo from the camera or the pictures. **Computer.** Left the parts, right the paper.

**File name.** "Sana biodata.pdf", and for the full one "Sana biodata, full.pdf", so that the two are not mixed up. The result says "This version has no phone number and no address."

**Honest.** It does not promise anything about a match, nor about privacy after sending: "After you send it, you can not take it back."

**Must be there:** both uses, free lines, "To pass on" and "Full", empty lines not printed, photo, right-to-left, A4 and Letter, no example data. **Can wait:** two languages, several persons kept, a picture for messengers (many send it as a photo: offer "Save as a picture" soon).

**Test.** Only a name and two lines: still a good page. Everything filled: 1 page. Look for the phone number in the bytes of the "To pass on" file: not there, also not in the title or hidden fields. Photo with a place inside: gone in the PDF. Names in Arabic, Hebrew, Bengali, Tamil. Birthday 29 February. Reload without the tick: all empty.

## 15. Question paper maker

**Where.** New page, "Question paper", in the drawer Study and teach, beside Bubble answer sheets. Search words: exam paper, test paper, worksheet, quiz, question bank, marks, sections, tuition, class test. Links from Bubble answer sheets, Assignment front page and Write a PDF.

**What exists.** Write a PDF can write it, but numbers and marks have to be counted by hand. `addup.js` adds up marks on finished papers. Bubble answer sheets has the reader for keys (`readKey`) and takes a number of questions and choices. Nothing makes the paper itself.

**First screen.** One large box, where the paper can simply be typed or pasted, and the finished paper beside it. This is quicker than a form with fifty boxes, and teachers have their questions in some file already. How it reads:
- a new line that begins with a number is a new question;
- lines that begin with a), (a), A. or a dash are its choices;
- a number in brackets at the end of the line, "(5)" or "[5 marks]", is the marks;
- a line that begins with "Section" or "Part", or stands alone in capital letters, is a heading;
- a star before a choice is the right answer. It is never printed on the paper for the pupils.

Above the box, a line that helps: "Type or paste. Questions are numbered for you." and "Show me an example", which opens in a window and does not fill the box. Numbers that were typed are thrown away and counted anew, so that moving a question costs nothing.

**The other view.** "One by one": every question as a card with its text, choices, marks, a picture, and arrows to move. Both views show the same paper; one can go back and forth. On a phone the cards are the start, since typing signs there is hard.

**On top of the paper.** School or class name, subject, class, date, time allowed, "Maximum marks: 50". That number is counted, not typed. If the person wants a certain sum: "You want 50. The questions give 48." Lines for name and number of the pupil. Instructions, free text.

**Marks.** Shown at the end of the line on the outer side. "5 x 2 = 10" for a section where all have the same. "Answer any 4 of 6": then the sum counts four of them; if their marks differ, say "The marks differ, so the sum can not be counted. Type it." A question without marks when others have them: "Questions 4 and 9 have no marks."

**Choices in the paper.** "Or" between two questions counts once. Choices of a question stand in one, two or four columns, whichever fits, always all together on one page. A question never breaks in the middle if it fits on the next page.

**Space to answer.** For each question or for all: none, lines, or an empty box, by number of lines. This makes the same thing into a worksheet.

**Set A and Set B.** The order of the questions within a section is mixed, and of the choices if wanted, with a key for each. "All of the above" and "None of these" stay last. This is the smart part, since it takes an hour by hand.

**What comes out.** "Question paper.pdf", and if right answers are there a second file: "Answers, for the teacher.pdf", with "For the teacher" large on top. Two files, never one, and the names tell them apart. Button "Make bubble sheets for this": hands over number, choices and key.

**Phone.** Cards, one open at a time, "Next question" at the bottom takes over the marks and number of choices from the last one. The sum stands in the dark bar: "12 questions, 48 marks". **Computer.** Text left, paper right; the line of the cursor is marked in the paper.

**International.** Words "marks" or "points", "Section" or "Part", "Time" and "Name" can be changed. Letters for choices: A B C D, 1 2 3 4, or a row of one's own, as in the bubble sheets. No school board, class system or exam is named. Right-to-left papers: numbers on the right, marks on the left, choices from the right. Sums inside such a text stay in their order. A4 or Letter.

**Mathematics.** Powers, roots and fractions: `x^2` and `1/2` are shown well if it can be done simply (powers and low numbers). Else a picture for each question: a photo of a drawing is what teachers do today. Do not promise a formula editor.

**Odd cases.** A year or a price at the end of the line, "in (1947)": numbers above 100 in brackets are not marks, and the line in the paper shows what was taken as marks, so that it is seen. A list from another program with "1)" and "Q1." and tabs. Two hundred questions. A text of its own for several questions: a line that begins with ">" or "Read this" stands above them and stays with the first one. Empty choices. Very long choices.

**Kept.** The paper as a draft in this browser, with a line that says so, and "Clear". It may be the test of next Sunday on a shared computer, so the line says "Pupils who use this browser can see it", with a tick to keep it. The tick is on, because losing an hour of work is worse; and it can be saved as a small file and opened again.

**Honest.** "The marks are added up from what stands behind each question." The key is what the teacher marked, not checked.

**Must be there:** typing and pasting, numbers, sum of marks, sections, choices, "any 4 of 6", separate answers, space to answer, pictures, right-to-left. **Can wait:** Sets A and B if time is short (but before all else after it), handing over to bubble sheets, sums with fractions, saving a bank of questions.

**Test.** Paste a paper from Word with 30 questions in 3 sections: count and sum right. Move a question, remove one: all numbers follow, also in the key. No star and no right answer in the bytes of the paper for the pupils, also not in hidden fields or the title. "Any 4 of 6". A question with a picture at the end of a page. Arabic and Hindi. 360 px at Very large. Print in black: nothing depends on colour.
