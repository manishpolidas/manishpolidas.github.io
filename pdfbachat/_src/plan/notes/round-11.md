# Round 11 design notes

## Shared rules

1. A paper that others will read is checked before it is printed: the pay code is scanned, the card is read, the letter has no empty gaps.
2. We never fill in a fact about a person. Blood group, phone and complaint number are typed or left empty, never guessed.
3. Hiding is for good. The saved picture has no trace of what was under it.
4. The camera takes pictures only while its screen is open, and says so.
5. Phone: one column, one sticky button. Desktop: fields left, paper right and fixed.

**Where each one lives**

| Idea | Home |
|---|---|
| 43 UPI counter card | New page |
| 66 Emergency card | New page |
| 67 Letters to the authorities | Inside Create PDF, with its own search words |
| 79 Automatic camera shot | Inside Scan to PDF, a switch on the camera |
| 85 Blur faces and number plates | New page, "Hide parts of a photo" |

## 43. UPI counter card

**Where.** New page. Also a button in billing and invoice when the UPI ID is saved: "Make a counter card".

**First screen.** The card itself, with an empty grey square where the code will be. Two fields: "UPI ID", "Name on the card". Saved shop details fill both.

**Main action.** "Make the card". Then "Print", "Save as picture", "Share".

**On paper.** Name large on top, code at least 80 mm wide, UPI ID in letters below, one line of your choice: "Pay here" in English, Hindi or Marathi. Black on white only.

**Sizes.** "Whole page", "Half page, stands when folded", "4 small ones".

**Check.** After making: "Scan it once with your phone before you print. The name that opens must be yours." Tick: "I checked it". Print works without the tick.

**Phone.** Card on top, fields below. People cannot scan their own screen, so offer "Share it to another phone".

**Problems.** "A UPI ID looks like name@bank." No payment app logos.

**Smart detail.** "Fixed amount" makes a card for one price, such as parking ₹20.

## 66. Emergency card

**Where.** New page.

**First screen.** The front of the card with fields: Name, Blood group, "Call first" (name, relation, number), "Call next". Everything else is under "More": allergies, medicines, illness, doctor, address, language.

**Blood group.** Large buttons. First one: "I do not know". Then the card has no blood group line. Never a guess.

**Main action.** "Make the card".

**On paper.** 85 x 54 mm, folds once. Outside: "In an emergency, call", with numbers in the largest letters. Inside: health facts. Small cutting lines, fold line, and a printed 5 cm line.

**Copies.** "Print 1, 2 or 4". A second one for the bag, one for home.

**Phone.** Card stays on top, fields below. Number keys for phone fields. **Desktop.** Card at real size, right.

**Problems.** Too much text: "This card is full. Keep the most important words."

**Honest note.** "Anyone who finds this card can read it. Ask your doctor if you are not sure about a word."

**Smart detail.** Date at the bottom: "Written in March 2026". Kept only if you tap "Remember on this device", for a new card later.

## 67. Letters to the authorities

**Where.** Inside Create PDF, a group "Letters to offices". Searching "street light complaint" opens that letter at once.

**First list.** By problem, not by office: "Street light not working", "No water", "Garbage not collected", "Road broken", "Wrong electricity bill", "Bank passbook or statement", "Ask for a certificate", "Something else".

**One letter.** The letter is on the paper, gaps are yellow. Tap a gap, type, Next goes to the next gap. "3 gaps left" above.

**Language.** "English" and "Hindi" at the top. Changing keeps the filled gaps.

**Main action.** "Make the letter". With empty gaps: "2 gaps are empty: ward, date. They will print as lines to write on." Buttons: "Fill them", "Print with lines".

**On paper.** One page. "To", subject, facts, a clear request, name, signature space, enclosures.

**Phone.** One gap at a time above the keyboard. **Desktop.** Gaps left, letter right.

**Honest note.** "A plain letter, not legal advice. Check the name of the office." We state no law and no number of days.

**Smart detail.** Afterwards: "Letter 2, a reminder", with the first date already in it, and an "Office copy" for the stamp.

## 79. Automatic camera shot

**Where.** Scan to PDF, on the camera screen. A switch "Take by itself", remembered.

**First time.** One line over the picture: "Lay the page flat and hold still. It takes the picture by itself."

**What people see.** A yellow line round the found page. When held still, the line fills up around the page in one second, then the picture is taken. A short vibration and a small click. The page number jumps: "Page 7".

**After it.** "Now the next page." Nothing is taken until the page has changed or left the picture. This stops doubles.

**By hand.** The round button always works, also with the switch on.

**Words for trouble.** One at a time: "Move closer", "Too dark. Try near a window", "Hold still", "Page not found. Use a darker table or tap the button."

**Phone.** Last page as a small picture in the corner. Tap to look or take again. **Desktop.** Same with a webcam; hands are free.

**Less motion.** The line changes to "Holding" in words, without filling.

**Fallback.** After 10 seconds with no page found, the button gets a ring.

**Smart detail.** At the end: "24 pages. 2 look unclear: 7 and 15." Tap to take only those again.

## 85. Blur faces and number plates

**Where.** New page, "Hide parts of a photo". Redact PDF links to it, and a photo dropped there comes here.

**First screen.** "Choose photo". Then the photo fills the screen. One line: "Draw over each face or plate."

**How.** One finger draws a box or an oval. It is hidden at once. Drag to move, corner to resize, "Remove" beside it. Pinch to zoom. "3 hidden" at the bottom.

**Ways to hide.** "Solid colour" is first and chosen. "Large blocks" is second. Text under it: "For number plates and papers use solid colour. Blocks can sometimes be guessed." No soft blur.

**Main action.** "Save photo". Then "Share".

**Before saving.** "Look once more", at full size: mirrors, windows, name boards, screens.

**Phone.** A loupe above the finger. **Desktop.** Drag, arrow keys move, Delete removes.

**Honest note.** "We do not find faces for you. You choose each one. The place and time inside the photo file are removed too."

**Several photos.** Next and Previous, with "0 hidden" shown on untouched ones.

**Smart detail.** "Same spots on the next photo" for pictures from one fixed place.

## New ideas

- **Same details once.** Shop name, UPI ID and address are one saved part, used by the counter card, invoice, price list and labels.
- **Office copy.** Any letter can print a second copy with a box "Received, stamp and date".
- **Hide, then share.** In Scan to PDF, a button "Hide a part" on each page opens the same drawing screen, before the PDF is made.
