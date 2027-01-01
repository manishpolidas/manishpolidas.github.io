# Round 13 design notes

## Shared rules

1. Works in every country. No country, bank, exam or money sign is taken for granted. If it matters, the person picks it, and the page remembers it.
2. Dates on screen are written with the month in letters, "29 Dec 2026", so nobody mixes day and month. In file names they are "2026-12-29".
3. Paper is A4 or Letter. Start with Letter where the browser says United States or Canada, else A4. Always changeable.
4. Numbers: the page says how it reads "1.234,50" and "1,234.50". It never changes one into the other in silence.
5. The site's name never stands in a drawing, a sample, a file name or on paper. Say "this page" or "this site".
6. A check says what it found and where. It never says "all correct", only "Nothing found".
7. Words in short, plain English that translate well. No idioms. Leave room for words that are one third longer, and let the layout turn round for right-to-left languages.

**Where each one lives**

| Idea | Home |
|---|---|
| 89 Photo date and place remover | New page. The privacy scanner for PDFs links to it, and it links back |
| 108 Stronger colours | Every page, in the same "Aa" menu as Larger text (102) |
| 121 Rename files by pattern | New page. Also in Open a ZIP, when several files are picked |
| 142 Number check after reading | Inside PDF to Excel, after reading. Also after Read words in a scan, if there is a table |
| 145 Broken letters check | New page. The same test runs by itself where people copy or change text |

## 89. Photo date and place remover

**Where.** New page, "What does this photo tell?" Search words: location, GPS, metadata, EXIF, hidden data.

**First screen.** "Choose photos". Then the photo, and below it what is hidden in it, the most private first.

**The list.** Large rows: "Place", "Date and time", "Phone or camera", "Name", "Small old picture inside". Each with the value in words: "Taken on 12 Dec 2026, 6:40 pm". Empty ones stand in one line at the end: "Not found: name".

**Place.** Show the numbers and say "The exact place, to a few metres". Do not load a map: that would send the place to someone else. Offer "Copy the numbers".

**Main action.** "Save a clean copy". After it: "Place, date and phone model are removed. The picture looks the same." Then "Share".

**Keep something.** A line "Keep the date" with a tick, off at first. Photo sellers and family albums want it.

**Phone.** Photo a third of the screen, rows below, one button. **Desktop.** Photo left, rows right.

**Several photos.** "12 photos. 9 have a place." One button cleans all. Result is a ZIP, or one by one.

**Problems.** Nothing found: "Nothing hidden was found in this photo." Kind we cannot read: say which, and offer to save it as JPG, which leaves the hidden data behind.

**Honest note.** "What can be seen in the picture stays: faces, street signs, number plates." Link to Hide parts of a photo.

**Technical wish.** Do not press the picture again when it is not needed. Turned photos must stay the right way up after the turn mark is gone. Keep the colour profile.

**Smart detail.** After saving, the page reads the new file again and shows the same rows, now empty. That is the proof.

## 108. Stronger colours option

**Where.** In the "Aa" menu: "Normal colours", "Stronger colours". One menu for size and colours. Also in the footer.

**What it does.** One tap, no dialog, the whole site at once.

**Look.** Same desk, fewer shades. Light: black text on white, dark blue buttons. Dark: white on black, yellow buttons. Lines 2 px, not grey. The grid of the mat goes away. Shadows become a solid line. Grey help text becomes full black or white.

**Focus.** A 4 px ring with a second ring around it in the other tone, so it shows on every background.

**Numbers.** Text at least 7 to 1. Lines of fields, ticks and icons at least 4.5 to 1.

**Not by colour alone.** What is chosen gets a tick and a thick line. Errors get a sign and words. Stickers in Open a ZIP keep their words.

**What stays.** The paper and the result: "Your PDF stays the same."

**By itself.** If the device asks for more contrast, start with Stronger. If Windows has its own contrast colours, use those and do not fight them.

**Phone.** In sunlight the menu must be found: "Aa" keeps a full white edge in normal colours too.

**Remembered.** On this device, set before the page is drawn. Works with light, dark and all three sizes. Check the widest case: Very large, Stronger, 360 px.

**Smart detail.** The menu shows two small samples side by side, each with the word "Read". People choose with their eyes.

## 121. Rename files by pattern

**Where.** New page. In Open a ZIP: pick files, then "Rename 12".

**First screen.** "Choose files". Then two columns: old name, new name. The new names are there at once with a good first guess.

**Pattern.** Not a code language. Blocks in a row: "Words", "Number", "Date", "Old name". Tap to add, drag or use arrows to move, x to take out. Between blocks one choice: space, "-", "_".
- Words: a text field.
- Number: starts at 1, as "1", "01" or "001". The page picks enough digits for the count.
- Date: "Today", "Date of the file", "Choose". Written 2026-12-29, because names then sort in the right order in every country. Other forms below it.
- Old name: whole, or "Without" some words, such as "scan".

**Start quickly.** Three ready ones: "Invoice 01, 02, 03", "2026-12-29 Invoice", "Change some words". The last is find and replace.

**Order.** The number follows the order in the list. "Sort by": name, date, as chosen. Drag a row to move it. "scan2" comes before "scan10".

**Main action.** "Save 50 files as a ZIP". On a computer that allows it, also "Save into a folder". Say plainly: "Your old files stay as they are. These are copies."

**Phone.** Blocks on top, below them cards: new name large, old name small above it. **Desktop.** Table with the blocks fixed on top.

**Problems.** Two get the same name: both rows are marked, "2 files would have the same name", with "Add a number". Signs that Windows does not allow are replaced by "-", and the row says so. The ending (.pdf) cannot be changed here. Too long: marked.

**One by one.** Tap a new name to type it by hand. A small mark shows it, and the pattern leaves it alone.

**Smart detail.** "Use the first line of each PDF" as a block. Shown for checking, with "No text found" for scans. Later: take names from a pasted list, one per line.

## 142. Number check after reading

**Where.** PDF to Excel, between reading and saving. No new page. A line on top: "Look at 6 numbers".

**First screen.** The table, with doubtful cells marked by a yellow corner and a "?". Under the table, one at a time: the small cut-out of the page, large, with what we read beside it in a field.

**How.** "Right" keeps it. Or type, then Enter. It moves to the next one. "Look at 6 numbers" counts down to "Every marked number was looked at".

**What is marked.** Letters among digits (O, l, I, S, B). Two dots. A different number of decimals from the rest of the column. A sum that does not fit its column. A date that does not exist. A reading the computer was unsure about. A plain reason in each case: "There is a letter O in it."

**Sums.** If a column has a total: "These add up to 4,520.00. The page says 4,250.00." We do not say which is wrong.

**Which way are numbers written.** Ask once when both are possible: "Is 1.234 one thousand, or one and a bit?" Two buttons: "1.234,50" and "1,234.50". Guess from the page, never from the person's country.

**Main action.** "Save Excel". It works before all are looked at, but asks: "3 marked numbers were not looked at." "Look now", "Save with yellow cells". The yellow cells then show them in the file too.

**Phone.** One number at a time fills the screen: cut-out on top, field, "Right" and "Next". No table to scroll. **Desktop.** Table left, page right, the place marked on both. Enter for right, Tab for next.

**Problems.** More than 50: "The scan is hard to read. A new scan in better light may save time." A letter mark in a code such as "INV0O12" is normal: skip columns that are mostly letters.

**Honest note.** "This finds numbers that look odd. A wrong number that looks normal is not found." Always there, not hidden in help.

**Rule.** Never corrected without a tap. "Change O to 0 in all 5" is one button, shown with the five.

**Smart detail.** The file gets a second sheet, "Checked numbers": page, cell, read as, changed to. An accountant can show it later. A switch, on at first.

## 145. Broken letters check

**Where.** New page, "Can the text be copied?" Also by itself when a PDF is opened for PDF to Word, PDF to text or Edit, as one line, only if something is wrong.

**First screen.** Choose a PDF. One large answer: "The text can be copied", "Some of it comes out wrong" or "These pages are pictures".

**Show it.** Two boxes for one line of the page: "What you see" (a cut-out of the page) and "What you get when you copy" (the real text, with its boxes and odd signs). This says more than any word.

**Pages.** Small pages in a row with a mark and a word: "Good", "Wrong", "Picture". Tap one for its own two boxes.

**Main action.** "Read the wrong pages again". Only those are read from the picture, the good ones stay as they are. Say how long roughly, once two pages are done.

**After it.** The same two boxes, now with the new text, before saving. Then "Save the PDF". The page looks the same, only the text behind it is new.

**Language.** Ask which language is on the page, first guess from the file. The list has names in their own letters: "Español", "العربية", "हिन्दी". Several can be chosen.

**Phone.** Answer, boxes one below the other, one button. **Desktop.** Pages left, boxes right.

**Problems.** Password: ask for it. Copying not allowed by the maker: say so, that is not a fault of the letters. Handwriting: "This cannot be read well."

**Honest note.** "We compare the text with the picture of the page. A few wrong letters can stay unseen." After reading again: "Check names and numbers."

**Do not mark as wrong.** Joined letters, right-to-left text, formulas, bullets and small pictures used as letters. Test with Arabic, Hindi, Thai, Greek and Chinese files.

**Smart detail.** Copied text already broken? A field "Paste the odd text here". If it is a known mix-up, such as "Ã©" for "é", show it repaired at once, without a file.

## New ideas

- **My country once.** One small sheet: paper size, date form, number form, money sign. Guessed, shown, changeable. All tools ask it, nobody asks again.
- **Clean before sending.** One button for a mixed pile of photos and PDFs: hidden data out, names tidy, one ZIP.
- **Ready names from the paper.** Rename by what is written inside: invoice number, date, sender. Each one shown for a yes.
