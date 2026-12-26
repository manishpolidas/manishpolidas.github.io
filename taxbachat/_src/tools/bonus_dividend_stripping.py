"""Bonus and dividend stripping checker: shares or units bought just before a record date and sold at a loss soon
after it. Is the loss ignored (section 175(8) and (9) of the Income-tax Act, 2025), how much, and for a bonus, the
cost the ignored loss gives the bonus shares or units (section 175(10)). Script: static/t/bonus-strip.js.
See _src/TOOLS.md.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), section 175
("Avoidance of tax by certain transactions in securities", from Gazette page 203):
- section 175(8), Gazette page 204: "If— (a) any person buys or acquires any securities or unit within three months
  before the record date; (b) such person sells or transfers— (i) such securities within three months after such
  date; or (ii) such unit within nine months after such date; (c) the dividend or income on such securities or unit
  received or receivable by such person is exempt, then, the loss, if any, arising to him on account of such purchase
  and sale of securities or unit, to the extent such loss does not exceed the dividend or income received or
  receivable on such securities or unit, shall be ignored for the purposes of computing his income chargeable to tax";
- section 175(9), Gazette page 205: "(a) any person buys or acquires any securities or unit within three months before
  the record date; (b) such person is allotted additional securities or unit without any payment on the basis of
  holding of such securities or unit on such date; (c) such person sells or transfers all or any of the securities or
  unit referred to in clause (a) within nine months after such date, while continuing to hold all or any of the
  additional securities or unit referred to in clause (b), then, the loss, if any, ... shall be ignored";
- section 175(10), Gazette page 205: "loss ignored as per sub-section (9) shall be deemed to be the cost of purchase or
  acquisition of such additional securities or unit referred to in sub-section (9)(b) as are held by him on the date
  of such sale or transfer";
- section 175(11), Gazette page 205: "record date" is the date fixed by a company, a Mutual Fund (or the UTI
  Administrator or specified company), a business trust or an Alternative Investment Fund "for the purposes of
  entitlement of the holder ... to receive dividend, income, or additional securities or units without any
  consideration"; "securities" includes stocks and shares; "unit" means a unit of a business trust (section 2(21)), a
  unit defined in section 208(3)(c), or an investor's beneficial interest in an Alternative Investment Fund.
The Finance Act, 2026 (Gazette of India, 30 March 2026, local copy) was searched for amendments: it does not amend
section 175.
The periods (three months before; three months after for securities, nine for units; nine for a bonus) are rules of
the Act, not Budget figures; they reach the script as page data (RULES).
Not settled here, and hedged on the page: how the days are counted at the edges (a purchase or sale on the record
date or on the last day of a window is counted as inside); how the cost is split over the bonus shares or units (the
page spreads it evenly); which dividends or incomes are exempt (the user says).
"""

from tools.rental import SETOFF

VERIFIED = "2026-12-26"

# Months. pre: bought within this many months before the record date; sec, unit: sold within this many months after
# it (section 175(8)(b)); bonus: sold within this many months after it (section 175(9)(c)).
RULES = dict(pre=3, sec=3, unit=9, bonus=9)

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 175(8) to (11), a loss on shares or units bought "
       "just before a record date and sold soon after (Gazette pages 204 to 205)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026 (Gazette of India, 30 March 2026), read for amendments to the Income-tax Act, 2025: it does not "
        "amend section 175", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fld, seg, fs, datef = ui.fld, ui.seg, ui.fs, ui.date
    form = (
        fs("What you bought and sold",
           seg("case", "What came on the record date?", [("div", "A dividend or income"), ("bonus", "Bonus shares or units")])
           + seg("kind", "What did you buy?", [("sec", "Shares or other securities"), ("unit", "Units")],
                 "Units: of a mutual fund, a REIT or InvIT, or an AIF")
           + datef("buy", "Date you bought")
           + datef("rec", "Record date", "The date the company or fund fixed for the dividend, income or bonus")
           + datef("sale", "Date you sold", "Leave it blank to see what happens if you sell today."))
        + fs("The amounts",
             fld("loss", "Loss on the sale", "What you paid for the shares or units you sold, minus what you got for them", "40,000")
             + fld("inc", "Dividend or income received on them", "Dividend: what was paid on the shares or units you sold", "0")
             + seg("exempt", "Was that dividend or income exempt from tax for you?", [("no", "No, it is taxed"), ("yes", "Yes, it is exempt")],
                   "Dividends and mutual fund income are usually added to your income and taxed")
             + fld("bq", "Bonus shares or units you still hold on the sale day", "Bonus: how many of the free ones you kept",
                   "100", dec=True))
    )
    return [dict(
        slug="bonus-dividend-stripping-checker",
        group="invest", also=["tax"], order=16,
        name="Bonus and dividend stripping checker",
        title="Bonus and dividend stripping checker: is your loss ignored? (section 175)",
        desc="Bought just before a record date and sold at a loss? See if section 175 ignores the loss, how much, and the "
             "cost moved to your bonus units.",
        blurb="Bought before a record date, sold at a loss soon after? See if the loss is ignored and the cost moved to your bonus units.",
        keywords=["bonus stripping", "dividend stripping", "section 175", "94(7)", "94(8)", "record date loss",
                  "bonus shares loss set off", "bonus units loss ignored", "loss harvesting march", "mutual fund bonus units",
                  "buy before record date sell after"],
        h1="Bonus and dividend stripping checker",
        lede="Booking losses before 31 March? A loss on shares or units bought just before a record date and sold soon after "
             "it can be ignored. Enter the dates and the amounts and see whether section 175 applies, how much of the loss "
             "is ignored, what still counts, and the cost the bonus shares or units take over.",
        form=form,
        script="t/bonus-strip.js", data=dict(r=RULES),
        example={"case": "bonus", "kind": "unit", "buy": "2027-01-10", "rec": "2027-02-01", "sale": "2027-03-20",
                 "loss": "40000", "bq": "100"},
        empty="Enter the date you bought, the record date and the date you sold.",
        out_title="Is the loss ignored?",
        related=["tax-loss-harvesting", "carry-forward-losses", "harvest-long-term-gains", "expenses-against-interest-and-dividend-income"],
        next=[("tax-loss-harvesting-calculator", "Plan your tax-loss harvesting"),
              ("dividend-tax-calculator", "Tax on your dividends")],
        assume="Follows section 175(8) to (10) of the Income-tax Act, 2025 for a sale in tax year 2026-27 or later. Whether "
               "the dividend or income is exempt for you is your answer; this page does not check it.",
        sections=[
            ("The rules", ui.table(["Case", "Bought", "Sold", "What happens"], [
                ["Dividend or income, shares or other securities", "Within three months before the record date",
                 "Within three months after it", "The loss is ignored up to the dividend or income, if that was exempt"],
                ["Dividend or income, units", "Within three months before the record date",
                 "Within nine months after it", "The loss is ignored up to the dividend or income, if that was exempt"],
                ["Bonus shares or units", "Within three months before the record date",
                 "Within nine months after it, while you still hold some bonus ones",
                 "The whole loss is ignored and becomes the cost of the bonus ones you hold"],
            ])),
            ("How it is worked out", ui.steps([
                ("The windows", "The buying window runs from three months before the record date to the record date. The "
                 "selling window runs from the record date to three or nine months after it. Outside either window, the rule "
                 "does not apply and your loss counts."),
                ("Dividend or income", "Section 175(8) of the Income-tax Act, 2025 ignores the loss only up to the dividend or "
                 "income you got on what you sold, and only if that was exempt. The rest of the loss counts."),
                ("Bonus", "Section 175(9) ignores the whole loss if you still hold some bonus shares or units on the sale day. "
                 "Section 175(10) makes the ignored loss the cost of those bonus ones, so it comes back when you sell them."),
            ])),
            ("What to check", ui.bullets([
                "The record date is the one the company or fund announced. Your broker’s contract note shows the trade dates.",
                "A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here. "
                "The Act does not say how the days are counted, so a day’s margin removes the doubt.",
                "The Act does not say how the cost is split over the bonus shares or units; this page spreads it evenly.",
                "Dividends and mutual fund income are usually taxed in your hands. Then section 175(8) does not apply, "
                "though a bonus can still bring in section 175(9).",
                "For a sale before 1 April 2026, section 94(7) and (8) of the Income-tax Act, 1961 had similar rules; check "
                "them for that year.",
                f"To plan which losses to book, see the {ui.tool('tax-loss-harvesting-calculator', 'tax-loss harvesting calculator')}.",
            ])),
            ("Questions", ui.faq([
                ("I sold the original units and kept the bonus units. Is the loss lost?", "Not for good. It is ignored now and "
                 "becomes the cost of the bonus units you still hold, so your gain is lower (or your loss bigger) when you sell them."),
                ("I sold the bonus units too, on the same day. Does the rule apply?", "Section 175(9) needs you to still hold some "
                 "of the bonus ones when you sell the originals. If you hold none, it does not apply."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA26, SETOFF],
        verified=VERIFIED,
    )]
