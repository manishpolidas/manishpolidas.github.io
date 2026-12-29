# Round 14 design notes

Pages nearest to the five ideas were opened with real files at 360 and 1280 px before writing this.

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
| 119 Favourite steps on the desk | Home page, on the paper. Runs on the Workflow page | `home.js`, `workflow.js`, new `lib/steps.js` + css |
| 139 Wrong recipient check | New page. Uses the search of Search many PDFs | new `lib/recipient.js` + css, `tools.mjs` line |
| 147 Why it is still big | Inside Compress PDF, in the result. No new page | `ops-optimise.js` (compress, analyse), result card in `ui.js`, new `lib/still-big.js` + css |
| 156 Strong password you can say | Inside Protect PDF. No new page | `ops-optimise.js` (protect), new `lib/say-pass.js` + css |
| 162 Court paper layout | Inside Write a PDF, step 3. No new page | `create.js`, `html2pdf.js`, new `lib/paper-rules.js` + css |

## 119. Favourite steps on the desk

**Where.** On the white paper of the home page, right under the list of papers and above "These may help". Not in "Your tools": on a phone that row starts about 600 px below the first screen. No new page.

**What exists.** Workflow builder keeps recipes under `pb-recipes`. Today the person must open that page, pick the recipe, add the files again and press Run. This idea takes that to two taps: drop, tap.

**Flow.**
1. Papers are on the desk. The paper shows "Your steps" and one button for each saved recipe: the name large, below it the steps in words: "Page numbers, Watermark, Compress PDF".
2. Tap one. The ticked papers go to the Workflow page with that recipe, and it starts by itself. The step list there is folded to one line, with "Change the steps".
3. The normal result, with "Put on the desk".

If a step needs something that is never kept (a password, a chosen file), it does not start. It opens that one field, focused: "Type a password for Protect PDF". The button on the desk says so before: "Asks for a password".

**How many.** Three on a phone, five on a computer, last used first. The rest behind "All my steps" (opens Workflow). The order may only change when the page is opened, never under a finger.

**No papers yet.** No buttons that do nothing. One line under "Open": "Your steps are ready. Add papers first." Only when a recipe is saved. With no saved recipe, show nothing on an empty desk. With two or more papers and no recipe, one quiet link after the tips: "Do several steps at once".

**Saving.** On the Workflow page, after "Save this recipe": toast "Saved. It is on your desk now." with "Do not show it there". Each saved recipe there gets "Show on the desk", on at first.

**Phone.** Full-width buttons, one below the other, at least 56 px, not a row that scrolls to the side (the tips row under it already does, and its second tip is cut off). Long names take two lines, then stop; the full name is in the label for screen readers. **Computer.** The same list on the paper. Papers can also be dropped straight on one of these buttons: it gets a thick line and "Drop to run".

**Odd cases.**
- A paper these steps cannot take (sound, ZIP): the button stays, with "Leaves out 1 recording". If none fits, it is off, with the reason in words.
- Locked PDF: the normal question for the password, once.
- A tool in the recipe is gone: "One step is not here any more", and it opens for changing instead of running.
- 20 or more papers, or Read text in a scan is one of the steps: "This can take some minutes" on the button. Stop works as today.
- Two browser tabs: read the list again when the page is shown.
- Old saved recipes must work with no change. Keep the form of `pb-recipes`. Hidden ones and last use go in a new key, `pb-steps`.

**Honest.** "Your papers stay as they are. You get new copies." If a step made nothing better (Compress), its own note is shown as today. Never "Done" before the last step ran.

**Country.** The ready recipe "KYC copy" is only known in some countries. Rename to "Marked and locked copy". Ready names are not saved anywhere, so this breaks nothing.

**Keyboard.** The buttons stand in the normal order after the papers. After the run, focus goes to the result.

**Test.** Save a recipe of three steps, drop two files, tap, then check the saved files: numbers on the page, mark on the page, size. A recipe with a password: it is not in storage. One of two papers ticked: only that one is used. A recipe saved before this round. Arabic and very long names. Clear this browser removes both keys. Desk with no recipe looks exactly as today.

## 139. Wrong recipient check

**Where.** New page, "Is this file for this person?" In Security. Search words: wrong person, wrong customer, check before sending, name in PDF, account number. It needs its own page: the question comes from another place than "what does this file give away". The Privacy scanner links to it, and it links back. Reuse `pattern`, `searchable` and the page reading of `find.js`; export what is needed and leave that tool as it is.

**First screen.** Two fields on one screen, the file first:
1. "The file you want to send", "Choose PDFs".
2. "Who is it for?" with one field, "Name or number", hint "Such as a full name, a customer number or an email address". "Add another" gives up to four. Small line: "It is used here only and is not kept."

It looks while typing stops, from 2 signs on. No button needed on a computer; the bar at the bottom holds "Check this file" for phone and keyboard.

**Answer.** Sign, word and place, large:
- "Found on page 1" and below it a cut-out of the page with the words marked. This is the proof, so it is always shown.
- "Not found in this file". Below: "Look again before you send it."
- "Not found, but this is close": "You typed Maria Souza. Page 1 says Maria Sousa." Both one below the other, the different letter underlined and bold.
- Several fields: one row each. The top line follows the worst row: "1 of 2 found".

**Pages (the real danger: a page of someone else inside).** Under the answer, small pages in a row, each with a word: "Found", "Not here", "Cannot read". Text: "The name is on pages 1, 2 and 4. It is not on page 3." Tap a page to see it large. No alarm: many letters name a person once, so for a file with one hit write only "On page 1 of 3. The other pages do not name anyone we looked for."

**Many files.** One list, the files without a hit first: "2 of 12 files do not mention it". Good for a pile that should all be for one customer.

**What counts as the same.** Large and small letters, accents typed as plain letters (say it: "Written José in the file"), order of the names ("Souza, Maria"), a name broken over two lines, spaces, hyphens and dots inside a number (12-345-678). A number must be the whole number: 12345 inside 9912345 is "close", never "found". A phone number with and without the country's code: "The last 9 digits are the same", as close. Digits of other scripts (٣, ३) equal 3.

**What is only close.** One letter different in a word of 5 or more letters, two letters swapped, one digit different in a number of 6 or more. At most three close ones, the nearest first.

**Phone.** Choose, field, answer in one column. With the keyboard open, the answer line stays seen above the bar. **Computer.** Left the fields and the list, right the cut-out and the pages.

**Odd cases.**
- Scan: "These pages are pictures. Read them first." Button "Read 3 pages". Never "Not found" for a page that was not read. After it: "Read from a picture. Look at the cut-out yourself."
- The text in the file is broken (the test of round 13): "The letters of this file cannot be read well" and the same button.
- Name only in the file name or in hidden details: a row of its own, "Only in the file name".
- Very common word, over 50 hits: "Found 214 times. Type the full name or a number for a better check."
- Locked file: ask for the password. Text under a black box: not counted as found; link to the Redaction checker.

**Honest.** Always seen, under the answer: "This looks for the words you typed. It cannot know who should get the file. Check the address you send it to." Never green with "OK" or "safe".

**Smart detail.** After a hit, "Send this file" opens the share window of the device where there is one, with exactly the file that was checked. That removes the last chance to pick the wrong one.

**Test.** Files with the name on one page, on all but one, only in a form field, only in a scan, broken over a line. Names in Arabic, Hindi, Chinese, Greek; accents both ways. 12345 in 9912345. Names not used while building. Change the file: the old answer is gone at once. Nothing typed is found in storage or in the address of the page.

## 147. Why it is still big

**Where.** In the result of Compress PDF and its pages for a fixed size. No new page. PDF space report stays as the long report; both must use one counting function, so take the counting part out of `analyse` and call it from both.

**When.** By itself if the wanted size was not reached, or if less than 10 percent was gained. Otherwise as a link, "What takes the space?".

**First, a fault to put right.** Today a missed limit shows a green "Done", and "1 KB could not be reached" in small text below. A person who only sees green sends the file and gets it back. In that case the head must be the warning colour, with a sign and "Still too big", then "2.5 KB. You asked for 1 KB." The download stays, now second and called "Save it anyway". Also, the smallest try made pictures that can hardly be read. Below 72 dpi say "Small letters may not be readable", and show the cut-out described below.

**The answer.** One sentence, the largest cause only:
- "Pictures take 91% of this file."
- "Fonts take 48%. This page cannot make them smaller."
- "Two pages hold most of it: page 4 and page 9."
- "Something is attached inside: plan.xlsx, 3.1 MB."
- "There is little left to take out. It is already small for 60 pages."

Under it up to four bars with a word and a size. "The full report" goes to PDF space report with the file.

**What you can do.** At most four rows, ordered by the smallest loss first. Each has what to do, what size it gives and what it costs, and one button:

| Row | Cost, in these words | Button |
|---|---|---|
| Take out the attached file | "The attached file is gone from the copy. The pages stay the same." | "Take it out" |
| Cut it in 3 files | "Nothing is lost. You send 3 files." | "Split it" |
| Leave out the heavy pages | "Pages 4 and 9 are not in the copy." | "Choose pages" |
| Make it black and white | "Colours are gone." | "Try it" |
| Turn pages into pictures | "Text can no longer be copied, searched or read out." | "Try it" |

Show only what can help this file. A row that alone reaches the wanted size gets the words "Gets under 200 KB".

**Sizes must be measured.** Known from this run: write it plainly. Not known: write "about" only after trying it on up to three pages, spread over the file, with the pages named in "How we know". Not tried: no number, but "Try it to see the size". A guess dressed as a fact is worse than none.

**See the loss.** After "Try it": two cut-outs of the same small text, "Before" and "After", at the size they have on paper. Pick the smallest text on the page. Then "Use this one" or "Go back". The better result is not thrown away: both stay until one is chosen.

**Phone.** Head, sentence, bars, rows as cards, each button at full width. The cut-outs one below the other. **Computer.** Left the sentence and the bars, right the rows; cut-outs side by side.

**Odd cases.** Many files: one closed line per file that missed, not all open. File with a digital signature: warn before anything, "Making it smaller breaks the signature in this file". Locked file: sizes are those after opening. Archive kind of PDF: say that the mark goes away. The limit is so low that nothing helps: "60 pages do not fit into 50 KB. That is less than 1 KB for a page." Work must have Stop, and must not start by itself on files above 50 MB: "Look for the reason".

**Honest.** 1 KB is counted as 1,000 bytes, as today. The percent is of the file as it is now, not of the original; say "of the new file". Never call something "no loss" when it is only hard to see.

**Test.** Scan of 1 page at 1 KB, text only of 60 pages, one with a large font, one with an attachment, one with two heavy pages, one that reaches the limit (no panel). Check each number shown against the saved file. A bigger file after a try must never be offered as smaller. The normal path and the pages for 50 KB to 2 MB look as before when the limit is reached. A screen reader hears "Still too big", not "Done".

## 156. Strong password you can say

**Where.** In Protect PDF, right under "Password to open": a button "Suggest one". No new page. Own file, so Open a ZIP can use it later. Password on a separate card (155) is another round: do not build it here.

**Flow.**
1. Tap "Suggest one". A panel opens with a password already in it: `river-candle-seven-goat-window`.
2. "Another one" makes a new one. A choice, "Words" or "Numbers". Numbers gives `4821 0937 5516 2740`: people who share no language can read digits to each other. Remember this choice, never the password.
3. "Use this". Both fields are filled and shown as text, focus goes to "Protect PDF". Toast: "Both fields are filled."
4. In the result: "Show the password" and "Copy". It stays only until this page is closed.

If something was typed already, ask nothing, but give "Undo".

**Say it on the phone.** In the panel "Read it out" opens a large view: one word in each row, numbered, 28 px or more. Under it: "All small letters. A hyphen between the words." For numbers: "16 digits, no spaces" (the file is locked without spaces, and the view says so). The page does not speak it: voices in some browsers send the text away.

**The words.** Our own list, written by us, 2,048 words, only a to z:
- 3 to 7 letters, known to someone who learned English for a few years.
- No two that sound the same (sea and see), none spelled in two ways (colour and color), no two that differ in one letter.
- Nothing rude, sad, religious, political, no brands, names or countries. Check against rude words of large languages.
- Five words, chosen by `crypto.getRandomValues` without favouring some (throw away numbers over the limit). The same word never twice.

If the list ends up shorter than 2,048, use six words. Say in the interface: "Words are in English." Later lists in other languages: only with letters every keyboard has.

**How strong.** The meter must know a suggested password and judge it by how it was made, not by its letters. Today a password of digits only is always called weak. Text for both: "Strong. Chosen by chance, not by a person." If the person changes it by hand, use the normal meter again. No numbers of years: nobody can promise them.

**Phone.** The panel is part of the page, not a window over it, with buttons at full width in the order "Use this", "Another one", "Read it out". The password may break only at a hyphen. **Computer.** The panel under the field, buttons in one row.

**Honest.** Under the panel: "Write it down now. Nobody can open the file without it, and this site does not keep it." and "Do not send it in the same message as the file." After Copy: "Copied. Other apps on this device may see what is copied."

**Odd cases.** Right-to-left page: the password itself stays left to right. Many files: one password for all, and say it: "The same password for 6 files". The second password, for limits: the same button, and never the same one as the first. Browser with no safe random numbers: hide the button, do not fall back to a weak way. Copy not allowed: select the text. The workflow: no button there for now.

**Test.** Open the saved file with the suggested password in a second program, words and numbers. Make 100,000 in a test: every word turns up, none far too often. After a reload, nothing of it is in storage, history or the last settings. Typed passwords work as before. Keyboard only. Read it out at Very large on 360 px: longest word fits.

## 162. Court paper layout

**Where.** In Write a PDF, step 3, "Page": a closed part, "Follow the rules of a court or an office". No new page: people need the editor, the letters and their draft beside it. "Write a PDF" gets the search words: court, petition, pleading, line numbers, double spacing, margins, filing. It can be opened directly at `#rules`.

**First words in it.** "Type what the rules say. We do not know the rules of your court." Then the fields. Nothing is filled in with a country's rules, and none is offered by name.

**Fields.** In the order rules mostly come in:
1. "Paper": A4, Letter, Legal. This is the same field as above, not a second one.
2. "Margins": top, bottom, left, right, and "cm" or "inches" once for all. "All the same" as a tick. Start cm or inches from the paper.
3. "Text size", 8 to 20 points, and "Letters": Serif, Sans, Fixed width.
4. "Space between lines": "Single", "One and a half", "Double", "Exact" in points.
5. "Line numbers": "None", "Every line of text", "Fixed numbers down the page". For the second: "Show every 1, 5 or 10", "Start again on each page" on at first. For the third: "How many on a page", empty until typed, and "Line beside the text": none, single, double.
6. "Page numbers": none, or where (top or bottom; start, middle, end) and form ("3", "Page 3", "3 of 12").
7. "Limits", closed: "Most pages", "Most words". Only shows "14 of 25 pages", "2 pages too many". It cuts nothing.

"Fixed numbers" sets the space between lines by itself, from the height and the count. Field 4 then turns into text: "Set by the 28 numbers on the page".

**See it.** A small drawing of a page beside the fields, with the four margins and their numbers in it, lines of grey text and the line numbers. It changes at once, and is drawn right to left if the document is. It shows measures, not the real text: call it "Sketch". The real page is in the result.

**Keep it.** "Save these rules", name such as "City court, civil". Then chips on top of this part: tap one, all is set. "Manage" to rename or delete. Key `pb-rules`, only in this browser. Each shows "Saved 29 Dec 2026", since rules change.

**Main action.** "Make PDF", as today. The result says what was done: "Letter, margins 1 in, double space, 28 lines on a page, 6 pages."

**Phone.** Fields one below the other, the four margins two by two, the sketch above them, 120 px high and not stuck to the screen. The numbers need `inputmode="decimal"` and take comma and dot. **Computer.** Fields left, sketch right.

**How it must be built.** In `html2pdf.js` line numbers are a new option that is off, so that all other tools give the same pages as before. Numbers are real text in the margin, on the same base line as the text, right-aligned to the text edge, and stand on the right for a right-to-left document. A page break falls on a full line. With fixed numbers each line stands on its number, and headings keep the text size and are only bold. Quotes and lists follow the same space; a table or a picture takes full lines. The heading line, page numbers and line numbers never meet.

**Text brought in.** Pasted or Word text has its own sizes. Ask once: "Some text has other sizes." "Make it all 12 points", "Leave it". Undo works. The saved draft is not changed in silence.

**Odd cases.** Margins leave no room: "The text is only 3 cm wide", at the field, and the button stays off below 3 cm. Too many numbers for the text size: "60 numbers do not fit with 12 point text. The most is 54." Numbers wider than the left margin (under 1.5 cm): say so. Landscape: allowed. Blank page: the numbers still go down the page. Old drafts open with this part off and look the same.

**Honest.** Under the button when it is in use: "Look at the rules and at the finished page before you hand it in." Never "ready to file" or "accepted". The editor on screen does not show the line numbers; say "Numbers are added in the PDF".

**Test.** Measure the saved PDF, not the screen: margins within half a millimetre, space between base lines, 28 numbers beside 28 lines on each page, the last line of a page not cut. A4 and Letter, cm and inches, 2,5 and 2.5. Ten pages with headings, a list, a table and a picture. Arabic and Hindi text. Copying the text: line numbers may come along, so say it in the questions. All other tools that make PDFs give the same file as before.

## Building at the same time

- **147 and 156 both change `ops-optimise.js`.** 147 in compress and analyse, 156 in protect. Best one after the other. If at once: all new code in the own files, only a few lines in the shared one, and `strength` is changed by 156 alone.
- 147 is the only one that may change the result card in `ui.js`. Others use it as it is.
- 119 alone has `home.js` and `workflow.js`. 162 alone has `create.js` and `html2pdf.js`. 139 only adds exports to `find.js`.
- `tools.mjs` (139 a new line, 162 and 119 search words) and `clean.js` (`pb-steps`, `pb-rules`) are joined by the lead, from the reports.
- Smallest first if time is short: 156, 119, 139, 147, 162. The last is the largest by far; line numbers "Every line" can wait, "Fixed numbers" and exact margins cannot.

## New ideas

- **Papers to people.** A list of names and a pile of files: which file belongs to whom, and which has nobody. Grows out of 139.
- **A limit that stays.** The size a form allows, typed once, offered by Compress, Upload pack and the desk together.
- **Steps from what I just did.** After three tools in a row on one paper: "Do the same next time?" Saves them as steps, with no builder at all.
