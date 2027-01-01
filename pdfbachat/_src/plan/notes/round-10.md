# Round 10 design notes

## Shared rules

1. If two ideas use the same typed list, they are one page with two buttons.
2. Reminders and medicine charts copy what the person typed. We never suggest a date, a dose or a law.
3. Polite by default. Letters about money state facts and leave a way to say "already paid".
4. Say plainly where something does not work, before the person tries it.
5. Phone: one column, one sticky button. Desktop: fields left, paper right and fixed.

**Where each one lives**

| Idea | Home |
|---|---|
| 188 Receive files from phone sharing | Home and the installed app. No page |
| 40 Month report | Inside Shop billing, step 3 Sales |
| 42 Payment reminder letter | Inside GST invoice, and a button in the dues book |
| 63 Renewal dates to calendar | Second button of the household papers page (62) |
| 65 Medicine timetable | New page |

## 188. Receive files from phone sharing

**Where.** The phone's own share list, after the site is on the home screen.

**What happens.** Share a PDF from a chat, choose PDFBachat, and Home opens with the paper on the desk. Top line: "1 paper came from sharing".

**How people find it.** Once, after the third visit with a file, a row on Home: "Get files straight from your chats". Button "Show me how", with two steps. "Not now" ends it.

**Phone.** Papers land with the usual drop. **Desktop.** Do not show this row.

**Honest limit.** Show it only where the browser can do it. On iPhone say in help: "iPhone does not offer this. Save the file, then press Open."

**Problems.** Kind not taken: "This file cannot be used here", with its name. Desk full: ask which to keep.

**Smart detail.** Shared from chat twice for the same tool: put that tool first.

## 40. Month report for the shop

**Where.** `/pos-billing/`, step 3 "Sales": button "See a month". Not a new page.

**First screen.** "December 2026", with arrows to other months, and "Choose dates". Three large lines: "Total ₹84,300", "212 bills", "Best day: Sat 12 Dec".

**Below.** "Best-selling items": name, how many, amount, with a bar for each and "By amount" or "By number". "By day": one bar for each day. "How people paid": Cash, UPI, Card, Credit.

**Main action.** "Save the report" as PDF, "Excel" beside it.

**Phone.** One block under another, bars across the page. **Desktop.** Items left, days and payments right.

**Problems.** No bills: "No bills in this month." Part of a month: "Up to 29 December".

**Honest note.** "Made from bills in this browser only."

**Smart detail.** Compare in words: "₹6,200 more than November up to the same date". Tap a day to see its bills. "0 sold this month" lists items to stop stocking.

## 42. Payment reminder letter

**Where.** `/gst-invoice/`, in the list of saved invoices: "Remind about payment". The dues book gets the same button. For many people at once, link to Form letters.

**First screen.** Pick the customer. Their invoices with ticks: number, date, amount, days since. The person ticks what is unpaid; we do not guess.

**The letter.** Table of ticked invoices, "Total due ₹48,200", how to pay. "How to say it": "First reminder", "Second reminder", "Last reminder". All end with "If you have paid, please tell us the date."

**Main action.** "Make the letter". Beside it: "Copy as a message", short, for chat.

**Phone.** Ticks, then letter. **Desktop.** Ticks left, letter right.

**Problem.** Part paid: a "Received" field on the row; total follows.

**Honest note.** No interest or legal words are added by us.

**Smart detail.** The invoice row remembers "Reminded 12 Dec". Next time opens on "Second reminder" and names the first date.

## 63. Renewal dates to calendar

**Where.** On the household papers page, the second button: "Remind me before they end". Two fields are enough: "Paper" and "Ends on".

**First screen.** Papers with an end date, soonest first. Each row: name, date, "in 41 days". "Remind me": 30 days, 7 days, same day, as buttons that can be ticked together.

**Main action.** "Make a calendar file with 5 dates".

**After.** Say what to do: "Open the file, then press Add in your calendar." Steps for phone and computer.

**In the calendar.** "Car insurance ends on 14 March. Kept in: steel cupboard, blue file." Never any digits of a number, because calendars are shared.

**Phone.** Rows, then button. **Desktop.** List left, month picture right with dates marked.

**Problems.** Date gone: "This ended 12 days ago" with "Put in the new date".

**Smart detail.** After a change: "2 dates changed. Make a new file with only these 2."

## 65. Medicine timetable

**Where.** New page, "Medicine chart".

**First screen.** The chart, one empty row ready. Fields: Medicine, "How much, as written", When (Morning, Noon, Evening, Night), "Before food" or "After food", Until, Note.

**Never.** No suggested medicine names, amounts or times. No "usual dose".

**Main action.** "Print the chart". Large print, black on white, one A4. "Boxes to tick for each day" is a tick, for 7, 15 or 30 days.

**Check step.** Before printing: "Read each line against the prescription." Each row gets "Checked". The button says "Check 3 more lines" until done.

**Phone.** One medicine at a time, with the prescription photo above if added. **Desktop.** Photo left, rows centre, chart right.

**Honest note, also on paper.** "Copied from the prescription by the family. Ask the doctor or pharmacist if unsure."

**Smart detail.** Also in Hindi: "सुबह, दोपहर, शाम, रात" with sun and moon pictures.

## New ideas

- **Chart for the wall and the bag.** The medicine chart also prints as a wallet card with name, medicines and a phone number to call.
- **One backup for all books.** Dues, receipts, papers index and shop bills in one backup file, with one reminder.
- **Shared today.** On Home, papers that came from sharing keep the time they came, so three files called "document.pdf" can be told apart.
