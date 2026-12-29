# Round 19 design notes

Opened before writing this, at 360 px: Merge, Compress and Make searchable with the internet switched off, Shop billing, PDF reader, Statement search and total. Read in the code: `sw.js` and the part of `build.mjs` that makes it, `business.js`, `shopreport.js`, `lines.js`, `bubble.js`, `questions.js` in round 17, `cert.js`, `labels.js`, `addresses.js`, `poster.js`, `upicard.js`.

None of the five is there already. Three are smaller than they sound, one is larger:

- **152 has a base that is not enough.** The site keeps its own copy for use without internet, but only of what was used once. I opened Merge, switched the internet off and chose two files. It said "That did not work on this file. (Failed to fetch dynamically imported module …)", twice. The same in Compress and Make searchable. The file was fine. So the promise "files stay here, you can switch off the internet" fails today, and the page blames the file. The real job is to get the tool ready; the sign is the small part.
- **183 is small.** Sheets, cut lines, letters for all scripts and the code to scan are all in the site. New are the card itself and the form.
- **39 is small if it stays small.** One number at each item that goes down with each bill. No stock system.
- **50 is medium.** The reading of dates is there. The careful part is what the page says when it is not sure.
- **25 is the largest.** Build it in two steps, so that the first is useful alone.

## Shared rules

Rules 1 to 15 of rounds 16 to 18 stay. New, 16 to 18:

16. **The page never blames the file for something that is not the file.** If a part of the site could not be loaded: "A part of this tool could not be loaded. Your file is fine. Connect to the internet and try again." With "Try again". The builder of 152 does this once for all tools.
17. **"Complete", "correct" and "ready" are promises.** Say them only for what was checked, and say what was checked.

18. **Each tool has its own first name in the styles.** All styles end up in one file. In round 18 two tools took `.bd-` and broke each other. Fixed for this round: `off-` (152), `vc-` (183), `tp-` (25), `sk-` (39), `jm-` (50). Search all css files before you start; if the name is taken, choose another and say so.

**Who touches what.** No two builders share a file.

| Idea | Home | May touch | Must not touch |
|---|---|---|---|
| 152 Offline ready check | Every tool page. No new page | `_src/build.mjs` (the part that makes `sw.js`), `tool.js`, `app.js`, the error text in `ui.js`, new `lib/offline.js` + css | `core.js`, `clean.js`, any tool |
| 183 Visiting card sheet | New page `visiting-cards`, drawer Print | new `lib/visiting.js` + css | `cert.js`, `labels.js`, `addresses.js`, `emergency.js` (imports only) |
| 25 Timed paper practice | New page `timed-practice`, drawer Study and teach | new `lib/timed.js` + css | `study.js`, `bubble.js`, `questions.js`, `practice.js` (that is squared paper, another thing) |
| 39 Stock count | Shop billing. No new page | `business.js` (only the function `pos`), new `lib/stock.js` + css | `shopreport.js`, `labels.js`, `menu.js`, the invoice in `business.js` |
| 50 Statement months joined | New page `join-statements`, drawer Shop and money | new `lib/months.js` + css | `lines.js` (imports only), `organizer.js` |

Rounds 17 and 18: 146 (`unsaved.js`, with its line in `ui.js`) is joined, so 152 may change the error text in `ui.js`. 150 and 21 (round 18) own `clean.js`; 181 owns `organizer.js`; 16 owns `questions.js`. None of round 19 needs these.

For the joiner alone: lines in `tools.mjs`, new keys in `clean.js` (25: `pb-timed`, 183: `pb-visiting`; 39 stays inside `pb-pos`), the links.

Order, if hands are short: 152, 183, 39, 50, 25.

## 152. Offline ready check

**Where.** On every tool page, in the line under "Choose a file", which says "Files stay on this device." today. No page of its own. Search words: offline, without internet, airplane mode, no connection, proof, private, train.

**What exists.** `sw.js` saves the general parts at the first visit, and engines and pages when they are used. Two gaps:
1. The parts of a tool are saved only when they are used, often only after a file is chosen. The tool can not know them by itself; the list must come from the build.
2. **After each update of the site the saved pages and scripts are deleted** (`activate`), and only the general ones come back. A tool that was ready yesterday is not ready today, and nobody says so.

**First screen.** After "Files stay on this device." a small text button: "**Use it without internet**". One tap: "Getting ready, 2.1 of 5.8 MB", then a tick and "**Ready. You can switch off the internet now.**" If everything is there already, it stands at once, without a tap. Nothing large is fetched unasked: people pay for data in many countries. The size stands on the button when it is over 1 MB: "Use it without internet (5.8 MB)".

**When the internet is off,** the same place says one of three things:
- "No internet. This tool is ready."
- "No internet, and this tool is not ready. Connect once and tap here." The place for the file is grey, *before* anybody chooses one.
- For the tools that need it by nature (answers from a service, sending from device to device): "This tool needs the internet." and what goes out.

**For the lawyer.** One link, "How can I check this myself?", opens three lines in place: "1. Wait for Ready. 2. Switch off the internet, or use airplane mode. 3. Choose your file and save the result. Then close the page before you connect again." This is a better proof than any seal. Do not write "proof" or "guaranteed". Ready means: all parts of the tool are here. It does not say anything about other programs on the device.

**What a tool needs.** At build time follow the imports of each tool, and add the engines by hand in one list next to it (PDF engine and its worker, words in pictures with its languages, speech). A tool with choices is ready for the choices as they stand: "Ready for English. Hindi needs 3 MB more." A new choice changes the line.

**After an update.** Remember which tools were made ready. When a new version comes, fetch their parts again before the old ones go. If that fails, keep the old copy whole. Never mix old and new parts.

**Phone.** One line, the button 44 px high, no window. **Computer.** The same.

**Odd cases.** No room: "There is no room for it on this device. 5.8 MB are needed." Private window: works until it is closed, say so if it is known. A browser without this ability: the line does not show. Half loaded and cut off: goes on where it stopped. Two tabs. The browser says "connected" though nothing gets through, as in trains and hotels: believe only a real answer, not the sign of the browser. "Offline copy" in Clear this browser removes it: then the line goes back to "Use it without internet".

**Must be there:** the error text of rule 16, the list from the build, the button with its size, "Ready" tested against what is really stored, the three offline lines, surviving an update. **Can wait:** "Make my favourites ready", a sign at the tools on the home page.

**Test.** By script, for **every** tool: fresh browser, tap, wait for Ready, cut the internet, do the main job with a sample, save. Count the failed requests: none. The same after a new version. Then the same without the tap, to see the grey place and the right words. This test finds every forgotten engine, so keep it for later rounds.

**Every country.** Sizes in MB. No word on laws or rules for lawyers.

## 183. Visiting card sheet

**Where.** New page, "Visiting cards", in the drawer Print. Search words: business card, name card, calling card, visiting card, contact card, 10 per page, print at home. Links from Address labels and Letterhead and overlay.

**What exists.** `cert.js` draws letters of every script and makes the PDF; `labels.js` has the sheets and the lines to cut (`sheetOf`, `spot`, `cuts`) and the papers people have saved; Address labels has plain paper and "In the print window choose 100%, not Fit"; `core.js` has the maker of square codes. Nothing fills one card and repeats it.

**First screen.** One card, large, at the top. Under it four boxes: "Name", "What you do", "Phone", and "One more line". The card fills as one types. An empty box prints nothing and leaves no gap. Behind "More lines": company, second phone, email, web page, address, a picture or logo, a line at the foot. **No example in the boxes, only grey hints.** The electrician is done after three boxes and one tap.

**Looks.** Four, chosen by small pictures of *his own* card:
- "Plain": name large, all from the start side.
- "Line": a thin line of colour between name and details.
- "Block": a coloured field on the side with the name in it.
- "Middle": everything in the middle, for shops and artists.

Six colours and black. No clip art of tools or houses. White letters on a colour only where they can be read.

**The sheet.** A4: 85 by 55 mm, two across and five down. Letter: 3.5 by 2 in, two across and five down. "Size of the card" has these two and 91 by 55 mm, which is usual in Japan, and "My own". Ten on every sheet, "How many sheets?" 1 to 50, "That makes 30 cards."

**Cutting.** Cards that touch need one cut, not two. So thin marks stand at the edges of the paper only, outside the cards, and nothing is printed on the cards themselves. Coloured designs go 1 mm over the edge at the outer sides and touch inside, so that no white line stays. For bought card paper with ready cards: "Paper with cards ready to break out" opens the same sizes and test sheet as in Address labels.

**The code to scan.** A tick, off at first: "A code that puts you in the phone book". It is made here, needs no internet and no service, and holds only what stands on the card. Not smaller than 20 mm. If there is too much in it for that size, leave the address out and say so.

**Both sides.** Can wait, see below. For now, print twice.

**Phone.** Card on top, it stays while typing, not higher than a third of the screen. Sheet behind "See the sheet". **Computer.** Left the boxes, right the card and under it the sheet.

**Odd cases.** A very long name: two lines, then smaller, never cut off; below 7 pt "Your name is long. Leave out a line, or choose Plain." Eleven lines on a card: "This is a lot for one card. 7 lines read well." Arabic, Hebrew, Urdu: from the right, the coloured block changes sides, phone numbers keep their order. Two languages on one card work through the free lines. A phone number without country code: one quiet hint, "If people call from other countries, add + and the code." Never add it. A logo with few dots: say how it will look at that size. White logo on white.

**Honest.** "Print one sheet on plain paper first. Then use the thick paper." and "Look in the printer manual how thick the paper may be." No promise that it looks as from a print shop. For those who want one: link to "Ready for the print shop".

**Private.** At "Address": "Many people will have this card. Is it your home?" once, as a hint. Kept in this browser only with a tick.

**Must be there:** three boxes and a sheet, four looks, A4 and Letter, marks outside the cards, all scripts, the code, logo. **Can wait:** a back side (then the sheet has to be mirrored for turning over the long or short edge), ten different names from a list, a picture of the card for messengers.

**Test.** Measure the cards in the PDF: 85 by 55 and 88.9 by 50.8 mm. Ten equal cards. Read the code with a reader from a picture of the page at print size. Names of 40 letters, Arabic, Hindi, Japanese. Only a name: still a good card. Letters stay letters. Print in black.

**Every country.** The size follows the paper, both can be changed. No fields for tax numbers. "Visiting cards" is the title, "business cards" stands in the first sentence, since half of the world says that.

## 25. Timed paper practice

**Where.** New page, "Practise a paper with a clock", drawer Study and teach. Search words: mock test, timed test, past paper, old paper, exam practice, stopwatch, answer key, negative marking. Links from PDF reader, Bubble answer sheets, Flashcards and, later, Question paper.

**What exists.** `readKey` in `bubble.js` reads "1b 2c 3a" and lists, and says what it does not understand. `core.js` draws pages, `awake.js` keeps the screen on. Question paper (round 17) knows its questions and right answers. "Practice paper" is squared paper, so do not call this one "practice paper".

**Two steps.**
**Step one, useful alone:** paper, clock, grid, answers, checking. **Step two:** time for each question, jumping to a question, a paper straight from Question paper.

**First screen.** "Choose the paper". Then one short card: "How many questions?" (a guess from the numbers in the text, always to be changed: "Found 90. Is that right?"), "How long?" with 30, 60, 90, 180 minutes and own, "Choices" A to D. One yellow button: "**Start the clock**". Marks and key are asked **afterwards**, since nobody wants to see the key before.

**While it runs.** The paper fills the screen. One bar below: the time left, "12 of 90 answered", and the answer to the question he is at: "14: A B C D", with arrows. After a tap it goes to 15 by itself. A second tap on the same letter takes it away. "Come back later" puts a small flag on the number. "All questions" opens the grid: numbers with four states, each with a sign and not only a colour: empty, answered (the letter), flag, flag with answer.

Other answers: "A number" and "I write on paper and check it myself". The third shows only "Done", and asks right or wrong at the end. So the page works for every subject.

**The clock** counts to an end time, not by ticking, so it stays right when the phone sleeps. No red blinking. Two quiet words: "10 minutes left", "1 minute left"; sound only by choice. It may be hidden, some people get nervous. "Pause" is there and is counted: "Paused twice, 14 minutes." At the end: "**Time is up.** Go on without the clock, or check now." Nothing is taken away.

**Checking.** "Paste the key", or tap it in, or "I check it myself". "Read 90 answers. 14 and 60 are not clear." Points for right, wrong and empty can be typed, such as 4, -1, 0; at first 1, 0, 0. Then: "**62 of 90 right**, 18 wrong, 10 empty. 230 of 360 points." Under it the wrong ones, each with a tap to its place in the paper. "Practise the wrong ones again" without a clock. "Save as PDF".

**Phone.** Answer bar in the reach of the thumb, 48 px letters, paper above can be made larger with two fingers. **Computer.** Paper left, grid right, always there. Keys A to D, arrows, F for the flag.

**Kept.** Answers and end time in this browser as they are given, since a call must not cost an hour. The file itself is not kept: "Choose the same paper again to go on." It is recognised by its size and content, not by its name.

**Odd cases.** A key in the last pages of the file: "The last pages may be the key. Hide them?" A paper in two languages, with each question twice: the number of questions is typed. Sections that begin at 1 again: "Parts" with own numbers, as in Bubble answer sheets. More than one right answer: "b,d" in the key. A question that was withdrawn: "Everybody gets it" for that number. A scan: all works, only the guess of the number does not. Closing the page while the clock runs: the browser asks.

**Honest.** "Checked against the key you gave. If the key is wrong, this is wrong too." No rank, no forecast, no comparison with others, no name of an exam. "This is practice. It does not stop anybody from looking things up."

**Must be there:** step one, kept answers, points for wrong ones, own checking. **Can wait:** step two, several tries in a list, a curve over weeks.

**Test.** 90 questions on a phone at 360 px with one thumb. Phone asleep for five minutes: the time is right. Reload in the middle. Key with a mistake in it. Points with a minus, sum by hand. Change the clock of the device while it runs: use the counter of the browser as well, and say if they do not agree. Very large: the paper keeps more than half of the screen.

**Every country.** Letters, numbers or own choices, as in the bubble sheets. "Points" or "marks". From the right for Arabic and Urdu papers, with the numbers right.

## 39. Stock count in billing

**Where.** In Shop billing. No new page. Search words for it: stock, inventory, running low, reorder, how many left, count.

**What exists.** Items with name, price, tax rate, code; bills keep their items with quantities; "See a month"; back up and restore. The month report says rightly "Stock, costs and profit are not in this report". One flaw to mend here: the small "×" at an item removes it **at once, without a question and without a way back**, right beside the button that bills it. With a count at the item this gets worse.

**First screen.** As today. A shop that does not want this sees one line only, in the catalogue: "How many do you have? Leave empty if you do not count this." **Only items with a number are counted.** Count ten items and forget the other two hundred: that is how a small shop will really do it.

**What changes, and nothing more:**
1. *At the item:* under the price "**12 left**". At or under the limit: "**2 left, low**", in words and with a sign. At nought: "None left". The button still works.
2. *When a bill is made,* and only then, the number goes down. Not when tapped into the bill.
3. *Above "Today":* "3 items are running low", opens the list: name, left, "Sold in the last 30 days", "Add". The last number comes from the bills that are there. From it: "lasts about 6 days", only when it was sold on five days or more, else nothing.
4. *"Goods came in":* choose or scan, type how many, "Add 24". The number is added, not replaced. "Count again" replaces it, with today's date.
5. *"To buy":* the low items as a page to print or share. The person types how many. The page does not guess.

**Low** is 5 at first for each item and can be changed. Items by weight work with decimals: "3.5 kg left".

**When the number is wrong.** It will be; that is normal in a shop. Never stop a sale: "The count says none left. Billed anyway." Then show "Count again" and not "-2 left": "Sold 2 more than counted."

**Bills with a mistake.** Today a bill can not be taken back. With stock this is needed: at the last bills "Take this bill back". It stays in the list, crossed out, out of the sums, its number is not used again, and the goods come back to the count. If this is too much for this round, then "Goods came in" with "Returned by a customer", and say so in the report.

**Phone.** The number is part of the item button, not another row. Low list as a card above the sales. **Computer.** The same, with the list at the side.

**Odd cases.** An old backup without numbers, a new backup in an old page: nothing gets lost. The same item twice with two prices: two counts. A changed name keeps its count (go by the id, not by the name). Bills from before the start do not count. **Two tabs open:** each writes over the other today; read again before each change, or the count is wrong by noon. Two phones: "The count is only on this device." More than 60 items: the page shows sixty, so low ones must be found in the list and not only at the buttons.

**Honest.** "The count is only as good as what is typed in. Goods that were lost, broken or not billed are not in it." Not a stock register for the tax office.

**Must be there:** 1 to 4, undo for "×", never stop a sale, two tabs, backup. **Can wait:** 5, taking a bill back if the other way is there, cost price and profit, dates when goods expire, suppliers.

**Test.** 3 items counted, 1 not. Bill 2, 0.5 and 1: the numbers. Tap into the bill and clear it: no change. Sell more than there is. Restore a backup from before. Two tabs, one bill in each. A thousand bills: the list opens without a wait. The month report shows the same as before, to the last digit.

**Every country.** This page is for India, with rupees and its taxes, and stays so. Keep the count free of both in `stock.js`, so that a till for other countries can take it later. Do not open that here.

## 50. Statement months joined

**Where.** New page, "Join bank statements", drawer Shop and money, beside Statement search and total. Search words: twelve months, loan, visa, rent, mortgage, bank statement, six months, merge statements, passbook. Links from Merge, when three files or more look like statements by name, and from Statement search and total.

**What exists.** `lines.js` reads dates (`dateOf`) and the lines and balances of a statement (`statement`), for one file and with English names of months. Joining and passwords are in `core.js`. Merge joins in the order the person gives.

**First screen.** "Choose all statements at once." Then a **row of months**, this is the whole page: twelve boxes from Jan 2026 to Dec 2026, filled where a statement covers them, empty where not. Above it one sentence:
- "**January to December 2026. 12 statements, no gap found.**"
- "**March 2026 seems to be missing.** Add it, or join without it."

Below the files in order of date, each with what was read: "1 Mar to 31 Mar 2026, account ending 4417, 3 pages", and "Change" for the dates.

**How it reads the dates.** First the period that is printed ("from … to …", "period"), else the first and the last date of the lines. Say which: "Dates from the first and last line." Two numbers such as 03/04/26 are not clear: look for a day over 12 in any of the files; if there is none, ask once for all: "Is 03/04/26 the 3 April or the 4 March?" Never guess in silence.

**Better than months: the balance.** If the balance at the end of one file is the balance at the start of the next, nothing is missing between them. Say it as a second line, only when both were read: "The balances fit from file to file." If not: "February ends with 1,240.50, March begins with 1,310.00. Something may be missing between them." This finds what the dates do not show.

**Other things it says, each once.** The same file twice: "Leave one out?" Overlap of days: said, nothing cut. Another account number: "**Two accounts: ending 4417 and 9902.** Join them apart?" That gives two files. The name at the top differs: say nothing, names are read badly.

**What comes out.** One PDF, oldest first, "Newest first" by choice. The pages stay exactly as they are. One bookmark for each month. A first page with a list only if it is ticked. Name: "statements-2026-01-to-2026-12.pdf". No account number in the name.

**Say this before joining, not after:** "**Joining takes away the bank's digital signature, if there is one.** Some offices want the original files. Keep them, and ask." If signatures are in the files, say it with the number: "9 of 12 have one." For those people: "Save as a ZIP, in order", with the originals untouched and only named "2026-01 …". This is often the better answer.

**Phone.** The months as four rows of three, 44 px, a tap goes to that file. **Computer.** One row of twelve, the files below. More than a year: one row for each year.

**Odd cases.** Password: the same one is tried for all files, asked once. Statements for three months at a time, or from the 15th to the 14th: the boxes are filled in part, with the days in words. A month without any movement and without a file: "March 2026 seems to be missing. If nothing happened in that month, the bank may not have made one." Scans: no dates read, "Type the month", or "Read it with OCR first". Names of months in other languages, other calendars, Arabic digits: a list of month names for some languages now, else typed by hand. Files that are not statements: "No dates found. Put it at the end, or leave it out." One file with all twelve months: the row works too, and nothing has to be joined.

**Honest.** "Seems to be missing" and "no gap found", never "complete". "This page looks at dates and balances. It does not check if a statement is real." Files are read here and not kept, nothing is written into the browser, not even the last digits.

**Must be there:** order, row of months, missing and doubled, two accounts, dates by hand, the word on signatures, ZIP of the originals. **Can wait:** the balance check for layouts that `lines.js` does not read, the first page with a list, "Which months does the office want?" with a check against it.

**Test.** Twelve made-up statements in three layouts, handed over in wrong order; without March; with March twice; one of another account; one from the 15th to the 14th; dates as 03/04/26 only; year at the turn from December to January; 29 February. Pages before and after compared: the same. A signed file: the warning comes. 360 px at Very large: twelve months can be read.

**Every country.** No bank is named, no layout of one bank is the rule. Money is only compared, with point or comma, and shown without a sign for the currency if none was read. Do not use `inr` from `lines.js`. Day or month first is asked, not taken from the language of the browser.
