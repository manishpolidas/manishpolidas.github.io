# Round 9 design notes

## Shared rules

1. A new page only when a person would look for it by name. Otherwise it is a button inside the tool they already use.
2. We add up, we do not judge. Numbers that were not clear are shown and stay out of the total.
3. A number given once is never given again: receipts and orders keep counting, and a cancelled one stays in the list.
4. No toast over the work. Say it in the place where it happened, with Undo beside it.
5. Phone: one column, one sticky button. Desktop: list or fields left, paper right and fixed.

**Where each one lives**

| Idea | Home |
|---|---|
| 135 Look before you save | Every result. No page |
| 37 Purchase order | Inside GST invoice, document type |
| 38 Receipt book | New page, plus a button in the dues book |
| 54 Sum numbers on a page | Inside the PDF reader, found by search |
| 62 Household papers index | New page, shared with 63 in round 10 |

## 135. Look before you save

**Where.** Every result with a PDF, between "Done" and "Download". It replaces the small "Preview" button.

**What people see.** Three page pictures: "First", "Middle", "Last", each with its page number. One page: one large picture. Tap for full size, with Previous and Next.

**Changed pages.** If the tool changed only some pages, show those first, with "Changed" and the number: "Pages 3, 7 and 9 changed".

**Buttons.** "Download" stays filled. Beside the pictures: "Change something", which goes back to the choices with all kept.

**Phone.** Three pictures in one row, 100 px wide. **Desktop.** Same row, 160 px, left of the buttons.

**Speed.** Buttons work at once; pictures follow.

**Many files.** Show the first file, with a name list to pick another.

**Problem.** Locked result: "Open it with the password to look."

**Smart detail.** For stamps, page numbers and signatures, ring the added part for one second, then fade.

## 37. Purchase order maker

**Where.** `/gst-invoice/`, document type "Purchase order". It shares business details, items and numbering with invoice and challan.

**First screen.** "Order to" (supplier), order number, date, "Needed by". Items: name, quantity, unit, agreed rate. Rate may stay empty.

**Suppliers.** Kept apart from customers. After one order: "Order again from Ravi Traders" fills the last items with empty quantities.

**Main action.** "Make the order". Result has "Share" first, because orders go by message.

**On paper.** "Purchase order" large, "Deliver to", items, total only if every rate is filled, "Please confirm the rates and date".

**Phone.** Item rows with a large quantity field; Next on the keyboard jumps to the next quantity. **Desktop.** Table left, paper right.

**Problems.** "3 items have no rate. The order will say rate to be confirmed."

**Smart detail.** When goods arrive: tick what came, and "Order the rest" makes a new order for the missing ones.

## 38. Payment receipt book

**Where.** New page, "Receipt book". Also in the dues book: after "Paid", a button "Give a receipt".

**First screen.** The receipt itself. Fields: Received from, Amount, For, Paid by (Cash, UPI, Cheque, Bank), Date. The next number is printed in place: "No. 48".

**Main action.** "Make receipt 48". Then "Share", "Print", "Next receipt".

**The words.** Amount in words writes itself under the number, in English or Hindi.

**The list.** Below: number, name, amount, date. Search, month total, "Save the list as Excel". A wrong one is "Cancelled", never removed.

**Phone.** Amount first, large keys. Name offers people already in the book. **Desktop.** Receipt left, list right.

**Print.** One on A5, or two on A4: "Theirs" and "Yours".

**Honest note.** "Kept only in this browser. Back up the book." Same backup as the dues book.

**Smart detail.** Same person, last month's fee: "Asha, ₹1,200 for November? Make it for December".

## 54. Sum numbers on a page

**Where.** `/view-pdf/`, a button in the bar: "Add up numbers". Searching "sum" or "jod" opens the reader with it on.

**How.** "Draw a box round the numbers." Drag, then adjust. Each number inside gets a tick on the page.

**Result.** Card at the bottom: "14 numbers, total 38,450.00". Below: "Smallest", "Largest", "Copy the total", "See the numbers".

**Checking.** Tap a number on the page to leave it out; it goes grey with a line through. If the last number equals the rest: "The last one is the total of the others. It matches." or "It says 38,540. The numbers add up to 38,450."

**Phone.** Page fills the screen, card at the bottom. **Desktop.** Drag, list at right.

**Problems.** Unclear: "2 could not be read", with picture and field. Scan: "Read its words first."

**Smart detail.** Brackets and minus signs count as less, and the card says so.

## 62. Household papers index

**First screen.** A cupboard list, already started with rows to fill: "Aadhaar", "PAN", "Passport", "Car insurance", "House papers".

**One paper.** Name, whose, "Where it is kept", last 4 digits, expiry date. Only the name is needed.

**Digits.** The field takes four only. Longer paste: "Only the last 4 are kept".

**Main action.** "Print the list for the cupboard". One A4, grouped by place or by person, large letters.

**Phone.** Rows by place, tap opens one paper. "Add a paper" sticky. **Desktop.** Table left, printed page right.

**Attention.** Top line: "2 papers end in the next 90 days".

**Honest note.** "Kept only in this browser. This page tells people where your papers are, so keep it inside the cupboard." Backup and restore as in the dues book.

**Smart detail.** "Places" become buttons after first use: "Steel cupboard, blue file". One tap for the next paper.

## New ideas

- **Take one out.** In the papers index, note who borrowed a paper and when, such as "Passport, with travel agent since 3 May".
- **One number keeper.** Invoices, receipts, challans and orders use one shared part for "next number", so none can repeat.
- **Receipt from a statement line.** In statement search, turn a "Money in" line into a receipt.
