"""Pieces of the English-side regexes in a language's P table, shared by every language (the English the calculators
write is the same whatever language a page is in; only the templates differ).

Regexes use only syntax shared by Python and JavaScript: static/i18n.js runs the same table in the browser. A captured
piece is translated again by the engine (W first, then the whole table), so a captured month or "new" comes out in the
page's language."""

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]
A = r"(−?₹[\d,.]+)"                                       # an amount: ₹1,50,000, −₹2,500, ₹1.5
D = r"(\d{1,2} (?:" + "|".join(MONTHS) + r") \d{4})"      # a date: 31 July 2027
MON = "(?:" + "|".join(MONTHS) + ")"                      # a month name, not captured
RATE = r"([\d.]+%)"                                       # 12.5%
N_MONTHS = r"(\d+ months?)"                               # tds-rest-of-year-calculator
SPAN = r"(" + MON + r" to March|March)"                   # tds-rest-of-year-calculator: "October to March"
LNK = r"(<a [^>]+>)"                                      # an opening link tag, kept as it is
U = r"(\d+ (?:years?|months?|days?))"                     # gratuity, PPF: a length of time
EM, EM2 = r"(<em>|)", r"(</em>|)"                         # the verdict keeps its <em>; the copied text (tags stripped) has none
RS = r"(₹[\d.]+ (?:lakh|crore))"                          # ₹1.5 lakh
Q = r"(\d[\d,.]*)"                                        # a quantity
SM = "(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
MISS = "(?:the purchase date|the sale date|the quantity|the buy price|the sell price)"
SUB = (r"(?:That is |Losses cancel|The gains are long-term|Your other income is low|Your long-term gains on listed"
       r"|A loss of ₹|This sale falls after)")
LBL = "(long-term, 12.5% over ₹1.25 lakh|short-term, 20%|long-term, 12.5%|short-term, slab rate)"
