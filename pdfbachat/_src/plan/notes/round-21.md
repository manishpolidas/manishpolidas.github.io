# Round 21 design notes

Opened before writing this: the desk with three pictures and two PDFs at 360 and 1280 px, Merge, PDF to long image, Scan to PDF with one picture of six bills, Picture to words with pages in Tamil, Arabic and English while English was selected. The bills and the pages were made by me, not photographed. Read in the code: the papers of the desk (`home.js`), `findSheet` in `scan.js`, `langs.js`, the reading part of `core.js`. Rounds 19 and 20 are not joined here, so what they change is taken from their notes.

- **192 is small.** The desk already keeps papers in a list, and every tool gets them in that order. Only the means to change it is missing.
- **71 is half there.** Merge joins files in any order. New are the days, the plan in front and the way to find a ticket quickly. It is near 64 of round 20 (medical file). Take its parts, do not build them again.
- **82 needs a new finder.** Scan to PDF looks for one sheet. With six bills it said "No clear edges were found, so the whole picture is used".
- **87 is new.** "PDF to long image" only takes PDFs, and puts pages under each other with a gap. It never removes what repeats. Make it a tool of its own.
- **95 mends a wrong piece of advice.** A sharp page in Tamil, read as English, gave "We could not find words here. Try a closer, brighter photo." The photo was fine. The same with Arabic. A person takes the picture again and again. **This is the most useful one of the round.**

## Shared rules

Rules 1 to 19 of rounds 16 to 20 stay. New:

20. **A guess is a question with its picture beside it.** Where the page guesses (a bill, a repeat, a language, a date), it shows the piece it means, does nothing that can not be taken back, and one tap puts it right. It never says "detected".
21. **An order can be changed in two ways, everywhere the same.** Drag by a handle, and two arrow buttons of 44 px. Never by dragging alone. The focus stays on the thing that moved, and its new place is said: "invoice.pdf, 2 of 5".

**Who touches what.** No two builders share a file.

| Idea | Home | May touch | Must not touch |
|---|---|---|---|
| 192 Stack papers | The desk. No page | `home.js`, its css, new `lib/stack.js` if needed | `ui.js`, the store of the desk except for one order list |
| 71 Travel folder | New page `travel-folder`, drawer Home and family | new `lib/travel.js` + css | `visits.js`, `lines.js`, `calendar.js`, Merge (imports only) |
| 82 Many receipts | Scan to PDF. No new page | `scan.js`, new `lib/sheets.js` + css | `fold.js`, `claim.js` |
| 87 Join screenshots | New page `join-screenshots`, drawer Photos and signatures | new `lib/shots.js` + css | `ops-from.js`, `arrows` parts (links only) |
| 95 Language guess | OCR PDF, Scan to PDF, Picture to words | `core.js` (only the reading part), `langs.js`, new `lib/script.js` + css, `words.js` | `scan.js` |

First names in the styles: `ds-` (192), `trp-` (71), `rct-` (82), `sts-` (87), `lgs-` (95). I found none of them in use. Search again, rounds 19 and 20 will be joined by then.

Three things need an order:
- **`home.js`:** 189 of round 20 changes it. 192 starts when that is joined.
- **`scan.js`:** 75 of round 20 changes it. 82 starts when that is joined.
- **`scan.js` and 95:** 95 gives one part that shows itself (`offer(box, page, languages)`). The joiner puts the one line into `scan.js`, after 82.

For the joiner alone: lines in `tools.mjs`, the key `pb-travel` in `clean.js` and in the list of what is stored (150), and links: Images to PDF and PDF to long image to 87; Bills to expense claim to 82; Merge and Medical file to 71.

Order, if hands are short: 95, 87, 192, 82, 71.

## 192. Stack papers on the desk

**Where.** The paper on the desk, from two papers on. Not a tool, so no search words. The question "How many files can I add?" in Merge can say it.

**What exists.** Each row has a tick, a small picture, the name, the size and a cross. On a phone two rows show, then "and 3 more". On a computer the list is about four rows high and scrolls. The ticked ones come first on a phone, but only for the eye: the true order is that of dropping.

**What is wrong today.** Who drops six photos gets the order of the file system. In Merge and Images to PDF they can be put right, but in Watermark or Workflow that is too late, and with two tools one after another it has to be done twice.

**How it works.** One small button in the head of the list: "Put in order". It is not always open, because most people never need it, and the row has no room for two more buttons at 360 px.

After the tap the list becomes a stack for sorting: all papers show, each with its number, a larger picture, a handle on the left and the arrows "Up" and "Down" on the right. Ticks and crosses are away for that time. Above it two quick ways: "By name" and "By time" (the time of the file, with 2 before 10). Below it "Done". Each change counts at once, there is no "Save".

**The stack is seen.** The two sheets behind the paper, now a drawing, take the picture of the second and third paper. It is small, and it shows that the order matters. If that costs more than half a day, leave it out.

**What the order does.** The buttons for tools say it only where it counts: "5 papers in this order: Merge PDF". Every tool gets them in this order, also those with a tick away and back.

**Phone.** Up and down only. Drag by the handle, never by the row: a drag on the row scrolls the page. While dragging near the edge the page scrolls slowly. The low bar must not cover the last row.

**Computer.** The row can be dragged with the mouse by its handle. Dragging tools on to the paper is there already and must not be mistaken for it: a drag that starts at the handle never picks up a tool. Keys: focus on the handle, arrows up and down move the paper.

**Odd cases.** Two tabs: the order is remembered with the papers, the last change wins. New papers go to the end, also after "By name". "Undo" after a cross puts the paper back in its place. Clear and Undo keep the order. Two files with the same name: the numbers tell them apart. Forty papers: "To the top" in the row, or people press Up forty times. An earlier version of a paper stays in its place.

**Honest.** "By time" means the time of the file, and a photo that came by a chat has the time of its arrival. Say below: "By the time saved in the file. It can differ from when the photo was taken."

**Must be there:** the button, arrows, handle, by name, order kept after reload and handed on. **Can wait:** by time, pictures on the sheets behind, "To the top".

**Test.** Six photos and one PDF at 360 px with one thumb, and once with keys only. Then Merge, Images to PDF and Workflow: the same order in the finished file. Reload: the same order. With one tick away. Names 1, 2, 10. A drag with the finger on a row scrolls.

**Every country.** "By name" sorts by the rules of the browser's language. Right to left: the handle goes to the right.

## 71. Travel folder

**Where.** New page, drawer Home and family. Words to search: trip, travel, journey, itinerary, holiday, vacation, pilgrimage, tickets in one PDF, booking, visa papers, boarding pass, hotel voucher.

**What exists.** Merge joins. Medical file (round 20) reads dates and offers them, sorts by date, writes a front page and opens its own file again. **Same bones, same words.** If Medical file is joined, copy its way of going, from adding to the finished file.

**First screen.** No form about the trip. "Add tickets, bookings and ID copies" with the button and the camera. Below it one small picture of a finished day plan. The name of the trip comes later, and can stay empty.

**After adding.** Papers lie in days:

- **Before anything:** "No day yet", at the top, so it is seen.
- **Friday 14 March 2027:** Train to ... 06:40, Hotel ...
- **For the whole trip:** ID copies, insurance.

Each paper is a card: small picture, what it is (Train, Flight, Bus, Hotel, Ticket for a place, ID, Other), day, time, from and to or place, the booking number. A date and a time found in the paper are offered with the piece of the paper beside it: "Is this the day of departure? 14 Mar 2027, 06:40", "Yes" or "Another". **Never taken silently.** A ticket has the day of booking on it as well, and that is the usual mistake. The order of day and month is asked once for the folder, if the papers do not settle it.

**A gap is worth a line.** "No bed for the night of 15 March" and "Two papers for the same time" as quiet notes in the plan on the screen. Not in the PDF, not in red. A night on a train is not a gap, if a paper goes over midnight.

**The finished file.** First the day plan, one line for each paper: time, what, from and to, booking number, "page 7". The line is a link. Then the papers in the order of the journey, each page with a small mark at the edge "Fri 14 Mar, 2 of 3". Bookmarks by day. At the end the papers for the whole trip.

**Codes must stay as they are.** A ticket with a square code is never made smaller, never turned into a picture, never drawn over. The mark at the edge goes where the page is empty. If there is no empty edge, there is no mark.

**ID copies.** They are the risk of this tool: such a file is sent round the family. So: "The folder has 4 ID copies. Whoever gets the file can read them." with two buttons: "Make a second file without them" and "Lock with a password". Not ticked for anybody. Link to "copy with a note across it", if it is wanted.

**Phone.** This is the place where it is used: at a platform, with one hand, maybe without network. So in the plan each line is at least 44 px high when seen at the width of a phone, and the text at least 14 px at that width. Choose "For the phone" (tall narrow page, large) or "For paper" (A4 or Letter). First choice on a phone: For the phone.

**Computer.** Days on the left, the plan as it will print on the right.

**Kept.** The list and the places, not the papers: "The list is kept in this browser. The papers are not." To add a ticket later, open the finished folder again, as in Medical file.

**Odd cases.** Tickets for four people in one PDF: one card, "4 pages", can be cut into four. A flight that lands the next day: "arrives Saturday". Two time zones: write the time as on the ticket, never count the hours between. A locked PDF: ask for the word as everywhere. No date at all: stays in "No day yet", and goes in at the end if left. A changed ticket: "Replace" on the card. A picture of a ticket: as it is, not cleaned, because of the code.

**Honest.** "The plan has what you entered. The tickets count." We do not look up trains, and we do not know of changes. Do not say that a file is enough at a gate, some want paper or their own app. No map, no weather, no request to anybody.

**Must be there:** cards with day and time, offered dates, plan with links, order, second file without ID copies. **Can wait:** gaps, "For the phone" as its own layout, calendar file, opening the folder again.

**Test.** Eight papers: two train tickets with a day of booking, a flight over midnight, a hotel for three nights, four ID pictures, one without a date. Is the day of booking ever taken by itself? Read the codes in the finished PDF with a reader and compare with the first ones. Tap each line of the plan on a phone.

**Every country.** Days and months in letters, in the chosen language. 24 hours or am and pm. Pages in A4 or Letter. No kind of ID by name. Pilgrimage, holiday and work are all "trip".

## 82. Many receipts in one photo

**Where.** Scan to PDF, and through it Bills to expense claim. Words to search: several receipts, many bills one photo, split photo into receipts, separate receipts.

**What exists.** `findSheet` gives one sheet. My picture of six bills, clearly apart on a brown ground, gave one page with everything, and the hint to drag the corners. By hand it can only cut one.

**How it works.** After a photo is added, the page looks for several sheets as well. If it finds two or more: "**6 papers in this photo?**" over the photo, each with an outline and a number, and two buttons: "Yes, 6 pages" and "No, one page". Nothing is cut before the answer. The number is large enough to read at 360 px.

**Putting it right, on the photo.** Tap an outline: "Not a paper" or drag its corners. "Add one" puts a frame in the middle to be dragged. Two bills that touch become one: "Cut in two" with a line to move. After "Yes" each is a page like any other, with its own filter, turning and corners. "Back to the photo" stays until the PDF is made.

**What comes out.** The person of this idea wants pictures, not only a PDF. So besides "Make PDF": "Save as 6 pictures" (ZIP, or into a folder). Names "Receipt 1" to "Receipt 6". And "Make a claim" goes to Bills to expense claim with the six. In the PDF: one bill on each page, or "Several on a page" in their true proportion to each other. First choice: several on a page, because a small bill blown up to A4 wastes six sheets.

**When it is not sure.** Fewer clear than unclear: do not ask, only offer "Several papers in this photo?" as a small line below the picture. A single sheet with boxes or tables on it must never be cut in six. That is the worst mistake here, since most photos have one sheet.

**Sharp enough.** Six bills share the pixels of one photo. Measure the height of the letters: "The writing on 2 and 5 is small. Take these closer, if somebody has to read them." With "Take again" for that one alone, in its place.

**Phone.** With the live camera nothing changes, it still looks for one. A switch "Several papers" in the camera, so that taking by itself does not wait for one large sheet.

**Computer.** Photo on the left with outlines, the pages it gives on the right. A tap on one lights up the other.

**Odd cases.** White bills on a white table: often not found, "Add one" is the way. Overlapping bills: found as one, say nothing false. A long bill with a fold. Bills upside down: each turned by itself, if the text shows it, otherwise as they lie. A bill cut by the edge of the photo: "3 goes over the edge". More than 20: stop at 20 and say so.

**Honest.** "Check that every bill is there." The count in the question is what helps. No word such as "all found".

**Must be there:** the finder, the question, not a paper, add one, pages or pictures. **Can wait:** cut in two, claim, the switch in the camera, the hint about small writing.

**Test.** Real photos, not drawn ones: six bills on wood, on a white table, on a patterned cloth, in low light, with shadows; two that touch; one that lies across; **and twenty photos with a single sheet, a form and a table among them: none may be asked about.** Count the results and write them in the report.

**Every country.** Bills are narrow rolls, small slips or half sheets. No size is assumed.

## 87. Join screenshots into one

**Where.** New page `join-screenshots`, drawer Photos and signatures. Words to search: stitch screenshots, long screenshot, scrolling screenshot, chat to PDF, join chat pictures, combine screenshots, proof of chat.

**What exists.** PDF to long image takes PDFs only. Arrows on pictures can mark and cover. Images to PDF puts each picture on its own page. "Stitch" and "screenshot" lead to PDF to long image today, and that is a dead end.

**First screen.** "Add the screenshots, in any order." A button, paste, drop. As soon as two are there, the joined picture shows. No options before that.

**How it joins.** Order first: by the time in the file, then the number in the name. If a repeat says otherwise, the page turns the order round and says so. Then for each pair: find the strip that stands in both. The bars at the top and foot (clock, name of the chat, writing line) stand still in all pictures and are found that way. They are kept once at the top and once at the foot, or taken away: "Bars at the top and foot: once, none".

**Each joint can be seen.** Beside the long picture a small mark at each joint: a tick "412 px repeated, taken out" or a question mark "No repeat found here. Is a picture missing?" Tap on it: the two pictures at that place, large, with "Up" and "Down" to move the lower one, and "Put them under each other". This is the heart of the tool.

**A missing part is shown in the picture itself.** Where no repeat was found, the finished picture has a thin line with "Next picture" across it. Not to be turned off quietly. A chat as proof with a hidden gap is worse than none, and people will ask us why it does not show. The words can be changed to another language.

**Covering.** Names, numbers and faces of others: "Cover something" on the long picture, full black, not blurred. Use the part that Arrows on pictures has, if it can be called without changing it. Else a link with the picture handed over.

**What comes out.** "One tall picture" (PNG) or "PDF". The PDF is cut into pages, and **never through a line of text**: look for an empty strip near the edge. With page numbers "2 of 5" and the date of today only if chosen. Beside it the size: "1,080 x 14,200, 3.1 MB". Very tall pictures are refused by some browsers and chat programs: from 16,000 px on the page makes several, and says that before: "Too tall for one picture. It becomes 3."

**Phone.** The long picture in the width of the screen, page scrolls. A low bar: "6 pictures, 1 to check" and the yellow button. "1 to check" jumps to it. All work is up and down.

**Computer.** Pictures as a row on the left with handles and arrows (rule 21), the long one in the middle, the joint large on the right.

**Odd cases.** The same picture twice: "The same as 3, left out", with undo. Different widths or one in dark: join, but do not look for a repeat over that place, scale to the smaller width. A moving picture or a half loaded one in the repeat: allow some difference, but not in text lines. New messages came in between two pictures: no repeat, question mark. A chat in which the same line stands many times ("ok", "ok"): the longest repeat wins, and if two are alike, ask. A clock that moves on in the top bar: the bar is still the same bar. Screenshots sideways: "Side by side" is not in this round.

**Honest.** "Only what stands twice was taken out." Do not say proof or evidence. The foot of the page says: "A joined picture can be changed by anybody. Keep the single screenshots as well." This is important to a help desk or a court, and it is true.

**Must be there:** repeat, bars once, joints to check and move, line at a gap, picture and PDF not cut through text. **Can wait:** covering inside the page, date, turning the order by itself.

**Test.** Make a long chat page, take pictures from it with known places, and compare the joined one with the whole: pixel for pixel outside the bars. Six pictures, mixed up. One left out: is the gap shown? A chat of twenty times "ok". A list with a picture. Dark. Right to left chat. Thirty pictures on a weak phone: time and memory.

**Every country.** Works on the picture alone, so any writing goes. The words in the line at a gap follow the page and can be changed.

## 95. Language guess for scans

**Where.** Wherever pages are read: OCR PDF, Scan to PDF with searchable text, Picture to words. Not in the other tools of this round. Words to search: wrong letters after OCR, scan language, detect language of a scan.

**What exists.** 24 languages. The list starts with the language of the browser or the last one used, and that is good. If it is wrong: "We could not find words here. Try a closer, brighter photo." with my Tamil and my Arabic page, both sharp. With OCR PDF I did not try a wrong language.

**Two steps, and the first is worth the most.**

**1. Notice that it does not fit.** Before reading a long document, read one strip of the first page with writing, about four lines. If the reader finds ink in lines but few words, or is unsure of most, the language does not fit. Measure it with pages of all 24 and find the border. This needs no new file.

**2. Ask with the page beside it.** A box, with the strip of the page at the top:

"**This does not look like English.** Which looks like your page?"

Then large buttons, each with a word in its own writing and the name: "தமிழ் Tamil", "हिन्दी Hindi", "العربية Arabic", "Русский Russian". The likely ones first, six at most, then "More". Under them "It is English, read on". One tap, and it reads. **People know the look of their own writing. So a list in the right order is nearly as good as a certain guess, and it is never false.**

**Putting them in order.** `lib/script.js` looks at the shapes in the strip: a line along the top of the words (Hindi, Marathi, Bengali), square blocks of the same width (Chinese, Japanese, Korean), joined writing with dots above and below (Arabic), round letters without a top line (Tamil, Telugu, Kannada, Gujarati), else letters like Latin or Russian. That gives a group, not a language. Then the languages of the browser come first within the group. If one is clearly ahead: "It looks like Tamil. Read it as Tamil?" with the others as smaller buttons.

**Do not fetch languages to try them.** Each is 0.7 to 3 MB. Trying ten would be 20 MB on a phone for a guess. Only the one that was tapped is fetched, and its size is said if it is not there yet: "Tamil, 1.4 MB, once."

**Within one kind of writing.** English, French and Spanish share letters. The strip reads quite well with the wrong one, only accents suffer. After reading: many short words of another language ("und", "der", "que", "los"): "Some of this looks like German. Read again with German?" as a line in the result, never a question before. Hindi and Marathi: do not guess between them, offer both.

**In the result.** The sentence about a closer, brighter photo stays only when there is no ink in lines. Else: "The writing was not read well as English. Choose another language, or try a closer photo." with the buttons. **This sentence alone can go live first.**

**Mixed pages.** Tamil with English numbers and names is normal: English is read as well, as now. A file with one Tamil letter among English pages: after reading, "Pages 4 and 5 do not look like English. Read these two as Tamil?" Only those are read again.

**A writing we can not read.** Greek, Hebrew, Thai, Punjabi, Malayalam and others are not among the 24. In the list under "More": "Mine is not here." Then: "We can not read this writing yet. The scan stays a picture, and nothing is lost." Do not let it read rubbish into the file: wrong words behind a picture are found by nobody and are read aloud to blind people.

**Phone.** The strip in full width, buttons in two columns, 56 px high, the first ones without scrolling. **Computer.** The same box in the place of the options, not a window.

**Remembered.** The choice as now. But a guess that was accepted for one page does not become the start for the next document by itself: only if it was the main language of it.

**Odd cases.** An upside down page is unsure in every language: look at turning first, `core.js` turns sideways pages already. Handwriting: unsure as well. After one other language failed too: "It may be handwriting, or not sharp enough." and no third question. An empty or picture page: take the next page. Large capitals of a heading: take a strip from the text. Stamps over the writing. Without network and the language not on the device: say so, with those that are there.

**Honest.** "It looks like", never "This is". No number in percent.

**Must be there:** the sentence mended, the strip, the question with buttons in own writing, only the chosen one fetched, nothing written if it is unsure. **Can wait:** single pages read again, German in English, order by shape (until then: languages of the browser first, then one of each kind of writing).

**Test.** One sharp page in each of the 24, read with English: how often does it ask? **Twenty English pages, faint, tilted, with tables, with stamps: how often does it ask wrongly?** Both numbers in the report. A wrong question on good English pages is the thing to avoid: under one in twenty. Photos from a phone, not only made pages. Time for the strip on a slow phone, it should be under two seconds after the reader is loaded. Watch the network: one language file, not ten.

**Every country.** Names in their own writing first, as the list has them now. Nobody is asked where they come from. Right to left strips stand on the right.
