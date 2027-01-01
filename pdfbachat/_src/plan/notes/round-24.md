# Round 24 design notes

Opened before writing this, on the version of round 20: Repair PDF with four broken files, Highlights to study sheet with three marked copies, Highlight and annotate, Bookmarks editor, Medical file, Clear this browser, and Sign PDF, Protect PDF, Edit metadata, Compare PDFs and Privacy scanner with a digitally signed file. Read in the code: `clean.js`, `stored.js`, `ops-optimise.js`, `marks.js`, `visits.js`, `months.js`, `editor.js`, `share.js`. The notes of rounds 21 to 23 are counted in, their builds are not seen.

- **200 has its list already.** Clear this browser knows every kind of thing this site keeps, with name, size and page. It makes backups of shop bills, invoices, dues, prices, medicines and papers, one file for each, and puts them back. Favourites, recipes, drafts, letterhead and signature have no way out. New: one file for all.
- **140 has a real hole to fill, and a wrong sentence to mend.** See below. Four pages lost most of their words and the page said "No serious damage was found."
- **161 is new, but the site knows the signature.** At least seven places warn that a signature ends when the file is changed. None says whose it is. **Protect PDF does not even warn.**
- **163 is new.** Medical file sorts whole papers by one date. It showed the first three dates of my five-page file as choices for the date of the paper. The reading of dates can be used, the page can not.
- **168 is more than half there.** Highlights to study sheet took three copies at once and listed all five marks with page, file and the marked words. What is missing is the name. The code reads it, the page does not show it. **And notes made with our own Highlight and annotate carry no name,** so our own list would say "no name" for our own notes.

## Shared rules

Rules 1 to 25 of rounds 16 to 23 stay. New:

26. **A name found in a file is what the file says, not who it was.** The writer of a comment, the name in a signature, the author in the details: "The file says Anna Berg", never "Signed by Anna Berg" as a fact.
27. **A good result is never better than what was looked at.** "No damage found" only if every page was read to its end. If a page stopped early, it is named.
28. **A list made from files links back.** Each line leads to its page, on the screen and in the saved PDF.

**Who touches what.** No two builders share a file.

| Idea | Home | May touch | Must not touch |
|---|---|---|---|
| 200 Move to another device | New page `move-device`, drawer Keep it private | new `lib/move.js` + css, `clean.js` and `stored.js` only to export what they have | the pages that own the data, `share.js`, `rtc.js`, `ui.js` |
| 140 Words from broken files | Repair PDF. Short name `rescue-words` | `ops-optimise.js` (repair, and one line in protect), new `lib/words-left.js` + css | `broken.js`, `copyable.js`, `core.js` |
| 161 Signature details | New page `signature-details`, drawer Keep it private | new `lib/seal.js` + css | `months.js`, `zip-acts.js`, `signature.js`, `editor.js`, `ops-optimise.js` |
| 163 List of dates | New page `list-of-dates`, drawer Many files and office work | new `lib/date-list.js` + css | `visits.js`, `lines.js`, `ops-pages.js` (imports only) |
| 168 Comments in one list | New page `collect-comments`, drawer Many files and office work | new `lib/comments.js` + css, `editor.js` only for the name in the note window | `marks.js` (imports only), `sign-flags.js` |

First names in the styles: `mov-` (200), `rsw-` (140), `sgv-` (161), `dts-` (163), `cmt-` (168). All five are free today. `sig-` is taken.

Things that need an order:

- **`editor.js`:** 115 of round 22 changes it. 168 makes its list first and puts the name into the note window when 115 is joined.
- **`peek.js`** of round 22 opens a paper large over the page. 163 and 168 use it if it is joined, else their own simple large page.
- **`spot.js`** of round 22 finds dates in a file for its name. If its finding is better than `datesOf`, 163 takes that one. Not a third.

For the joiner alone: lines in `tools.mjs`, short names, and links. Clear this browser, "How it works" and Shop billing to 200. "Can the text be copied?" to 140. Sign PDF, Privacy scanner and each sentence about a digital signature to 161. Bookmarks editor, Medical file and Exhibit covers to 163. Highlight and annotate, Compare PDFs and Highlights to study sheet to 168.

Order, if hands are short: 140, 168, 161, 200, 163. **The wrong sentence in Repair PDF and the missing one in Protect PDF should not wait for this round.** Each is a small change.

## 200. Move settings between devices

**Where.** New page, "Move to another device". Search words: new phone, old phone, move data, transfer settings, export, import, backup of everything, sync, second computer. Links from Clear this browser, from "How it works and privacy", and from each page that has its own backup.

**What exists.** `clean.js` has the kinds with their names, sizes and pages, and `stored.js` the single things in them. The page is a second door to the same list. **Do not write a second list of keys.** A tool built next month is then in both, or in none, and the test finds it.

**First screen.** Two large buttons, one question: "**Is this the old device or the new one?**" "This is the old one: save a file". "This is the new one: open the file". With nothing stored yet, the second one is first and the first says "Nothing is kept here yet."

**The old one.** The list from Clear this browser with ticks, grouped in words a person knows:

- **Your tools:** favourites, recipes, last settings, colours, letter size.
- **Your drafts:** resume, letters, question papers, biodata, invitation texts and so on.
- **Your business:** bills, invoices, dues, prices, letterhead.
- **Private things:** signature, emergency card, medicines, household papers. **These are not ticked.** "Tick these only if you keep the file to yourself."
- **Never in the file:** the key for the AI service. "Type it again on the new device." It opens a paid account, and files get sent around.
- **Too large or of no use there:** speech files, the offline copy, the folder you save to. They are left out with one line: "The new device loads these itself."

Button: "Save one file". Name: "my settings, 29 Dec 2026" with an ending that phones let through. Then the sentence that matters: "**Everything is still here, too.** Open this file on the other device, on this same page."

**A lock.** If something private is ticked, a field opens: "Password for the file". Suggested, can be left out by choice. What is lost with the password is said. Any later opening asks for it before it shows a single name.

**The new one.** Choose the file. **Nothing is written yet.** The same list appears, each with what is in the file and what is here:

- "Favourites: 9 in the file, 2 here. **Add them.**"
- "Shop bills: 412 in the file, none here. **Put them in.**"
- "Resume: one in the file, another one here. **Keep both**" where the tool can hold several. Else a choice, with both dates if there are any: "Keep the one here", "Take the one from the file".

Bills are never mixed on their own: two lists with the same bill numbers make a wrong day total. If both sides have bills, it says so and shows both counts. Button "Put in what is ticked". After it: "Done. 6 things are here now." with **Undo until the page is closed**, and links to the tools that have something new.

**Phone.** The usual case is two phones. The file goes by whatever the person uses. So "Share" beside "Save", where the browser can do that. **Send it straight to the other device** with the connection of Send files directly is tempting, since both are at hand. It can wait: the file must work first, and it is also the backup.

**Computer.** The same in two columns, in the file and here.

**Odd cases.** A file of one of the old single backups: accept it and put it where it belongs. A file from a newer version of the site: take what is known, name the rest. A file from an older one. A broken or half loaded file: refuse all of it, never put in a half. A tool is open in another tab and would write its old state back: Clear this browser knows this case, use its answer. The storage is full: count before writing, and if it fails, put everything back. Private window: "This window forgets everything when it is closed." Another address of the site: **the site will get a new name, and then the browser sees it as a new site.** This page is the way over. It must be live and known before the name changes.

**Honest.** "This is a copy of today. The two devices do not stay the same afterwards." Do not use the word sync.

**Must be there:** one file, the list with ticks, private things apart, the key left out, look before writing, adding for favourites and recipes, undo, and the password if private things can be ticked. If there is no time for the password, leave the private things out of the file. **Can wait:** the direct way, keeping both for every kind, a reminder.

**Test.** Fill every tool that keeps something, by a script. Save, empty the browser, open, compare each key and each record: **equal, down to the byte.** Then the same with other things in the new one. A file cut in the middle. A full storage. A changed file with odd content in the names: it must be shown as text and never run. Shop billing with 1,000 bills.

**Every country.** The number of groups stays small if a person never used the business tools: kinds with nothing in them are not shown.

## 140. Rescue words from broken files

**Where.** In Repair PDF, after the repair or after it failed. Short name "Words from a broken PDF" leads there with the words chosen. Search words: recover text, corrupted thesis, file is damaged, cannot open pdf, lost document.

**What exists.** Repair rebuilds the list of pages, and else makes pictures. I tried four files made from one text of 12 pages with 500 words each:

| File | What the page said | What was true |
|---|---|---|
| the last 40 percent cut off | "12 pages saved. Nothing readable on page 7, 8, 9, 10, 11, 12" | right. Six pages with all their words, six empty |
| a few letters destroyed inside four pages | "12 pages saved with a fresh structure. **No serious damage was found.**" | pages 2, 4, 6 and 8 kept 78, 34, 32 and 32 words of 500 |
| all marks of the pages destroyed, 10 percent cut off | "No page could be found" | **429 of 468 lines could still be read** with a few lines of script |
| 60,000 empty bytes | "is not a PDF, or nothing is left of it" | right |

The second is a fault of today: the drawing of the page begins, so it counts as good. The third is the student of this idea.

**First: the sentence.** Compare the pages. A page whose content stops with an error is damaged, even if something is drawn. "12 pages saved. **4 pages stop early: 2, 4, 6 and 8.** Most of their words are missing." This belongs into every repair, also without the new part.

**First screen after a failed repair.** Not a red line and the end, but: "**No page could be put together. But 429 lines of text are still in the file.**" Below it the first ten lines, as they are. One look and the person knows if it is their thesis. Buttons: "Save the words as a Word file", "as text". **That moment is the whole feature.**

After a repair with damaged pages: "On 4 pages words are missing. Look for more of them?" It then shows the words of these pages that the page itself does not show any more.

**How it finds them.** Every packed piece of the file is unpacked as far as it goes, also if its end or its index is gone. A piece that breaks in the middle gives what came before it, and often there is something after it. From the pieces the text commands are read with the fonts that are left. Three states:

1. **The font is still there or a common one:** real words.
2. **The font lost its list of letters:** numbers without meaning. Try the lists of the other fonts with the same name. If the outcome is not words, do not show it. "A further 40 lines are there, but the letters can not be told apart."
3. **Pictures of scanned pages:** a scan has no words. But the pictures are often whole. "12 pictures of pages were found. Save them as a PDF?" with OCR as the next step. For scans this rescues more than all the rest.

**The order.** Pieces lie in the file mostly in the order of the pages, not always. If the repair knows the page, it is said: "Page 7". Else "Piece 7". Where something is missing there is a line: "**[Something is missing here]**". Never join two halves over a hole without a mark. A sentence in a thesis or a contract that is made of two halves is worse than none.

**Also look here.** Below, folded: the title, the outline and the comments, if they survived. An older state inside the file: many programs add changes at the end and leave the first version in it. "An older version of 9 pages is in the file" is a find. Offer it.

**What to do before all this.** One sentence on top when a file looks cut off: "This file ends in the middle. If it came by mail or from a stick, copy it again first." The size it should have is sometimes written in the file: "It should have 4.2 MB, there are 2.5 MB."

**Phone.** Count, first lines, two buttons. **Computer.** Text on the left as one long sheet with the holes marked, the pages that can be drawn on the right.

**Odd cases.** Locked with a password: with the list for the lock gone nothing can be read. "The file is locked and its lock is damaged. Nothing can be read." Text that is the same in head and foot on every page: keep it, do not tidy up. A Word file with a wrong ending: "This is not a PDF but a Word file. Give it its right name." That is a common case, and a pleasant one. Zeros only, as in my fourth file: today's sentence is good. 300 MB: with progress and Stop, and what was found until then can be saved.

**Honest.** "Words were saved, not the layout. Pictures, tables and formulas are missing. Read it from start to end before you hand it in." Never "recovered" without the number.

**Must be there:** the right sentence for damaged pages, the words from loose pieces, the first ten lines, holes marked, Word and text. **Can wait:** older versions, pictures as PDF (soon after), font lists of others.

**Test.** My four files are in /tmp/claude-0/s/941905390207/scratchpad/r24/t/ (cut, hurt, nopages, zero, and thesis as the whole one). More: the same from Word, from a browser and from a typesetting program, a scan, Hindi, Arabic, a locked one. Cut each at 10, 50 and 90 percent, and destroy 40 bytes at ten places. In the report: words found of the words there were, and **words shown that were never in the file. The second must be 0.**

**Every country.** Text from right to left comes out of loose pieces in the order of drawing. Test Arabic and Hebrew, turn the lines if they are backwards.

## 161. Signature details viewer

**Where.** New page, "Who is named in a digital signature?" Search words: digital signature, certificate, signed pdf, who signed, signature check, e-signature, signature unknown, signature date. Links from every sentence on this site that says a digital signature will end: "See who it names."

**What exists.** The site finds the signature and warns in Sign, Join bank statements, Exhibit covers, Compress, Front page, Letterhead and Medical file. With my signed test file Sign PDF said so, but **only after saving**: "This file carried a certificate signature. It stops being valid once the file is changed." Protect PDF locked the same file and said nothing. Edit metadata, Compare and Privacy scanner did not mention it on opening.

**First screen.** One file, or several. Then no table of technical words but a **card per signature**, like the foot of a letter:

> **The signature names: Maria Sample**
> Example Homes, DE
> 12 March 2026, 14:30, as written by the signing computer
> Reason: "I agree"
>
> **This page can not tell if the signature is genuine.** Anybody can make a certificate with any name in it. For that, open the file in a program that checks certificates, or ask the person.

The last part is as large as the first and in the card, not below in small letters. **No green, no tick, no seal, no ribbon.** A tenant sees a green sign and pays the deposit. The card is grey with a pen.

**What it says, each in one line:**

- **Who issued it.** "The certificate was issued by: X". If issued by itself: "**The name was given by the signer themselves. Nobody else vouched for it.**" That is a fact in the file and the most useful line of the page.
- **When.** Three different times, never mixed: the clock of the signer ("can be set to any time"), a time from a time service ("The file also has a time stamp from X"), and how long the certificate runs. If the signing time is outside: "The certificate had ended on 3 Jan 2026."
- **How much it covers.** "**Something was added to the file after this signature.**" with the number of pages before and after if known. This can be read without judging. With two signatures the first one is always followed by something: then "The second signature was added after it. That is normal."
- **What it is for.** Approval, or the lock of the author with what may still be changed. In plain words.
- **Where it stands.** Page and place with a link, or "It can not be seen on any page."

Folded: serial number, methods, the whole certificate as text, and "Save the certificate" for the person who has to send it to someone.

**No signature found.** The most common case, and an important one: "**There is no digital signature in this file.**" If there is a picture of a name on the last page or a page with a report of a signing service, one may ask: "Is there a signature on the page? Then it is a picture or drawn. It has no details inside." An empty field for a signature: "There is a place for a signature on page 4. Nobody has signed there."

**Phone.** One card after the other. **Computer.** Card left, page with the frame right.

**Odd cases.** Several signatures: in the order of signing, with a small line "1 of 3". Names in other scripts and in old codes. A certificate with only an e-mail or a number instead of a name: show that. Name in the file different from the name in the certificate: **show both,** "The field says A, the certificate says B." The certificate counts. A signature of a company or an office, not a person. Newer or unknown kinds: "There is a signature, but this page can not read it", never "none". Locked file: password first. Files like .p7m or .asice: say what they are, can wait.

**Kept.** Nothing. And saving changes nothing: this page never writes the PDF, since that would end the signature. "Save these details" makes a separate paper with the same warning on it, on top.

**Honest.** Forbidden words on this page: valid, verified, trusted, genuine, safe, except in the sentence that says we can not tell. Do not compute "unchanged since signing" in the first build. It is true in the technical sense, and everybody reads it as valid.

**Must be there:** card, warning, issuer, own certificate, times apart, something added after, none found, unreadable kind. **Can wait:** time service, saving the certificate, own paper, several files.

**Test.** One signed file is in the same test folder (signed.pdf, self made, "Maria Sample"). Make more: two signatures; one with something added after; an ended certificate; a name in Arabic, Chinese and with accents; an empty field; the lock of an author; a picture of a signature only; a broken one. Compare all lines with a second program. Show the page to three people and ask "Is this contract safe to pay on?" **If one says yes, the card is wrong.** Until then this last test is open.

**Every country.** Do not mention a law or say what a signature is worth. That differs from place to place. Dates with the month in letters, time with its offset as in the file: "14:30 (UTC+1)".

## 163. List of dates builder

**Where.** New page, "List of dates". Search words: chronology, timeline, list of events, case dates, dates and events, history of a case, index of dates. Links from Exhibit covers, Bookmarks editor and Medical file.

**What exists.** `datesOf` finds dates with a year, also in Hindi and Arabic digits, and knows when a date can be read in two ways. Medical file has a first page with links to pages. Bookmarks editor can add an outline, that has nothing to do with dates. **The pattern is Medical file, but by the event, not by the paper.** One page can have five events, and one event three pages.

**First screen.** Works without a file: a table with one empty line. **Date | What happened | Page.** Type, Enter, next line. It sorts itself. That is already of use for somebody who only wants the list. Above it: "Add the papers, then the page numbers become links."

**With papers.** They are put on one side, in the order chosen. The best way to make a line is not typing: **tap a date on the page.** All dates on the open page have a thin frame. A tap makes a line with that date, that page and the sentence around it as a suggestion in the field, marked. The person shortens it. So a line takes three seconds, and the page number can not be wrong.

**Do not fill the list with all dates found.** A contract of 40 pages has 90 dates, most of them of no interest. Taking out 70 lines is more work than tapping 20. Offer beside the pages: "18 dates on 12 pages. Next one", to step through them with "Take" and "Skip".

**Dates that are not a day.** Real cases have "March 2024", "about 2019", "summer 2020", "3 to 7 May". The field takes free text. What it can read, it sorts. "March 2024" comes before 1 March, "about" keeps its word. If it can not read it: a line "Where does this belong?" with up and down, and it stays there. Same day twice: in the order typed, with an optional time. **05/06/2024** is asked, as in Medical file: "5 June or 6 May?"

**What comes out.** "Save as one PDF": the table on top, then all papers, each page number a link, each paper with a small way back. Or "Only the list" as PDF, Word or Excel. The page number is the one of the joined file if it is joined. **If not, it is the name of the paper and its own page.** Both side by side is good for lawyers: "Page 23 (Lease, page 4)". If the pages have printed numbers (Bates or an exhibit), these can be used instead: can wait.

**The look.** A paper for an office: black on white, date left and never broken, thin lines, head repeated on each page, "Page 1 of 3". Heading and one line below it to fill in. No colour, no logo of ours.

**Phone.** One line is a card: date, text, page. "Add" at the lower edge. The papers open over it, one taps a date and is back with the new line in view. **Computer.** List left, page right, next to each other. This tool is used at a desk, build it there first.

**Odd cases.** Scans: OCR offered, with a frame that sits on the picture; without it one can tap a place and type the date. Two events of one page. One event with several pages: "4, 9, 12", each a link. A paper is taken out: its lines stay, the page gets "missing", in red with a word. A paper gets put in between: all numbers move along. 200 lines. Dates before 1900 (land, families): allowed when typed, the finder leaves them out today. Not sure who says it: an optional column "Source or side", off at first.

**Kept.** A draft in this browser, since such a list grows over weeks: only lines and names of the papers, not the papers. When coming back: "Add Lease.pdf again so that the links work." It is a private matter: "Keep this list in this browser" is a tick, off, as in Medicine chart. And it goes into the list of Clear this browser and of 200. A question before leaving, from the first build on.

**Honest.** "The dates were taken where you tapped. Compare them with the pages before you hand it in." The page does not say what is important.

**Must be there:** typing, sorting, rough dates, tapping a date in the page, links in the PDF, only the list as Word. **Can wait:** stepping through, Excel, source column, printed numbers, times.

**Test.** case.pdf in the test folder: five pages with five dates in four ways of writing, one of them with two meanings. A file of 60 pages with 90 dates. Dates typed: "March 2024", "about 2019", "3 to 7 May 2024", "unknown". Links in three readers, one of them on a phone. Change the order of the papers after 20 lines: do all links still fit?

**Every country.** Month in letters in the paper, so nobody reads it the wrong way. Other calendars: a date can be typed as text and put in place by hand. From right to left: table and links turned round.

## 168. Comments gathered from reviewers

**Where.** New page, "Comments in one list". Search words: collect comments, merge comments, reviewers, feedback, annotations from several people, summary of comments, review table. Not inside Highlights to study sheet: that is for one's own learning, with ticks and colours. **The reading is the same,** `listed` and `marksOf` in `marks.js`.

**What exists.** I put in three copies with five marks. All five were found, with page, file name and the marked words, and the comment to a highlight as "Note: Where does this number come from?". Two people had marked the same line, it stood there twice, one below the other. The name of the writer was not shown. In our own Highlight and annotate the note window has only a field for the text, and "Highlight" becomes part of the page.

**First screen.** "Add the copies that came back." Then one sentence and the list:

"**11 comments from 4 people. 9 pages have one, 3 places have several.**"

By page, since the manager goes through the report from front to back. Each place is one block: on top the marked words in a quiet grey, below them **everybody who said something about it**, as in a talk:

> **Page 3.** "3.1 layers older sand show this sand maps layers"
> **Anna Berg:** Where does this number come from?
> **Omar Haddad:** Source missing here.

**That is the point of this tool.** Not four lists behind each other, but both voices at one place. Same place means: the marked words overlap, or two notes stand close together on the same page. If not sure, separate.

**Names.** From the file. If it has none, or one like "user" or "admin": the name of the file, with a field: "Who is this? report-third.pdf". Typed once, it counts for all of that file. If two files name the same person: "Two copies say Anna Berg. Is it the same person?" People have a colour **and** their first letters, never only the colour.

**Working through.** Each comment has three states: **Open, Done, Not taken over,** with a short answer if one likes. Filter on top: Open 8, by person, by page. That turns a list into a job that ends. "3 of 11 done." It is stored in the list only, not in the copies.

**What comes out.** "Save as Excel" (page, words, person, comment, state, answer) and "as Word" (table). And the one that no single list can give: "**One PDF with all comments**", each with the name, on the clean original. Can wait, but it is what people hope for from the title. Say in the first build that the copies stay separate.

**Are they the same report?** Compare the pages before joining. Somebody took a page out or worked on an older version: "**report-omar.pdf has 11 pages, the others 12.** Its comments from page 5 on may belong one page later." Suggest it by the words of the page, let the person decide. Without this, comments land in the wrong place and nobody notices.

**Phone.** Reading and ticking works well there, on the way. Blocks, person filter as chips, the page opens large at a tap. **Computer.** List left, page right with the marks of all people on it, arrow keys go to the next one.

**The name in our own editor.** In the note window a second field: "Your name (goes into the file)". Empty at first, stays empty if left out, remembered for this visit only. With it, notes made here come back with a name. The hint below the pages already says honestly what is a real comment and what becomes part of the page. Add a sentence here: "Lines and highlights that were drawn onto the page have no name. 6 of them were found in report-third.pdf." The code can find these.

**Odd cases.** Answers to comments: under the comment, indented. Marks without words: "marked, no comment", folded at the end, since 60 yellow lines hide 11 comments. Strike-outs and insertions as in proofreading: "Take out: ...", "Put in: ...". Comment with a file or sound: named, not opened. Handwriting with a pen on a tablet: shown as a small picture, "drawn by hand". Scans of a printed copy with pencil notes: "No comments inside. They may be written on the paper." With the piece of advice to look through them. Word files with comments: common in offices. "This reads PDF. Save the Word file as PDF with its comments." Can wait as a wish. Locked copy: password. The same copy twice: found by its content, taken once. The text of a comment is shown as text only.

**Kept.** Nothing at first. But the work with states can last days, so the Excel file can be opened again here and the states come back: can wait. Question before leaving, from the first build on.

**Honest.** "The names are the ones in the files. Whoever set up the program may have typed any name." No counting who had the most, no ranking.

**Must be there:** names, places with several voices, marks without words apart, file names as names, states, Excel, Word, different number of pages, the name in our note window. **Can wait:** one PDF with all, order by likeness, opening the list again.

**Test.** report-anna, report-omar and report-third in the test folder: five marks, one place with two people, one copy without a name. Then real copies, marked in at least four programs: a phone, a tablet with a pen, a computer, a browser. Each writes names and places in its own way. A copy with one page less. 300 comments. In the report: found of those there, and wrongly put together at one place. **The second must be 0.**

**Every country.** Names in all scripts, first letters also of names without capitals. Dates of comments with the month in letters. Comments from right to left keep their own direction, also inside a list from left to right.
