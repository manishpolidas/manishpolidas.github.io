"""Demat FIFO lot picker (round 77, English only): which purchase lots a sale of shares uses up, first in first out, the long-term and
short-term split, the tax, and when the next lots turn long-term. The share capital gains calculator starts from lots already
matched; this page does the matching for one company's shares. Script: static/t/demat-lots.js. Tests: tests/demat_lots.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - 67(7)(c) (page 105): for securities held with a depository "the cost of acquisition and the period of holding of any securities shall
    be determined on the basis of the first-in-first-out method" (old 45(2A)).
  - 2(101) (page 20): twelve months for a listed security, twenty-four months otherwise; 90(7): the 31 January 2018 value.
  Rates, the exemption and set-off come from static/t/eq-common.js.
Not confirmed, hedged on the page: that the order is kept separately for each demat account (the Act's words do not say; it is the usual
broker practice and is said to come from an old CBDT circular that was not read); and that shares moved between accounts keep their buying date in the order."""
import config as C
from tools.equity import losses, person

SLUG = "demat-fifo-lot-picker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 67(7), first-in-first-out for shares held in demat (Gazette page 105); section 2(101), holding period "
       "(page 20); section 90(7), the 31 January 2018 value (page 135); sections 196 to 198, rates",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

ACC = [("A", "Demat A"), ("B", "Demat B"), ("C", "Demat C")]


def tools(ui):
    fs, sel, fld = ui.fs, ui.sel, ui.fld
    lot = (ui.date("bd_{i}", "Bought on", "Allotment date for bonus, rights or IPO shares")
           + fld("qt_{i}", "Shares bought", "Leave out any you have already sold", "30", dec=True)
           + fld("bp_{i}", "Cost a share", "₹, with brokerage but without STT. 0 for bonus shares", "900", dec=True)
           + sel("ac_{i}", "Demat account", ACC, pick="A")
           + ui.opt("Bought before February 2018?", fld("fm_{i}", "Highest price on 31 January 2018", "₹ a share. Listed shares only", dec=True)))
    form = (ui.rep("lot", "The lots you still hold", lot, label="Lot", add="Add another lot", most=30,
                   note="One company’s shares. Any order: the page sorts them by date.")
            + fs("The sale",
                 fld("sq", "Shares to sell", "", "50", dec=True) + fld("sp", "Sale price a share", "₹", "1,500", dec=True)
                 + ui.date("sd", "Sale date", "Leave blank for today")
                 + sel("sa", "Sell from", ACC, pick="A")
                 + sel("ty", "Kind of share", [("listed", "Listed, bought and sold on an exchange"), ("unlisted", "Unlisted")], pick="listed")
                 + fld("sc", "Charges on the sale", "Brokerage and GST. Leave out STT", dec=True))
            + person(ui) + losses(ui))
    return [dict(
        slug=SLUG, group="invest", order=11, who=["inv"],
        name="Demat FIFO lot picker",
        title=f"Demat FIFO calculator: which share lots go first, FY {C.TAX_YEAR}",
        blurb="Selling some of your shares? See which lots go first in, first out, what is long-term and short-term, the tax, and when the next lot turns long-term.",
        keywords=["fifo shares", "first in first out demat", "which shares are sold first", "fifo capital gains", "section 45(2A)", "partial sale of shares tax",
                  "share lots", "bonus shares fifo", "multiple demat accounts tax", "when do my shares become long term"],
        h1="Demat FIFO lot picker",
        desc=f"Selling part of a shareholding in FY {C.TAX_YEAR}? See which demat lots go first, the long-term and short-term gain, the tax, and when "
             "the next lot turns long-term.",
        lede="Sell 50 of your 100 shares and you do not get to choose which 50. For shares in demat, the oldest go first. Enter your lots and "
             "the sale to see which ones go, the gain on each, and what waiting would change. Nothing leaves your browser.",
        form=form, scripts=["t/eq-common.js"], script="t/demat-lots.js", layout="stack",
        example={"bd_1": "2025-01-10", "qt_1": "30", "bp_1": "900", "bd_2": "2026-03-05", "qt_2": "40", "bp_2": "1100",
                 "bd_3": "2026-09-01", "qt_3": "30", "bp_3": "1000", "sq": "50", "sp": "1500", "sd": "2026-12-28", "inc": "2000000", "regime": "new"},
        empty="Enter your lots, how many shares you want to sell and the price.",
        out_title="Which lots go",
        next=[("share-capital-gains-calculator", "Sold several companies’ shares? Add up the year"),
              ("capital-gain-advance-tax-catchup", "The advance tax to pay on the gain", "en"),
              ("tax-free-gain-room", "How much more gain fits tax-free this year", "en"),
              ("is-this-transfer-taxable", "Gifting shares or swapping them in a merger? Is it taxed?", "en"),
              ("convertible-to-shares-cost-calculator", "Shares that came from debentures? Find their cost and date", "en"),  # round-78 convertible-to-shares-cost-calculator
              ("business-trust-unit-cost-tracker", "REIT or InvIT units? Take repayments off the cost first", "en")],  # round-78 business-trust-unit-cost-tracker
        related=["long-term-holding-periods", "tax-loss-harvesting"],
        assume="One company’s shares, held as an investment in your own name, with STT paid on listed shares. "
               "Set-off and rates are the share capital gains calculator’s.",
        sections=[
            ("How the lots are picked", ui.steps([
                ("Sort by date", "All lots in the demat account you sell from, oldest first."),
                ("Take shares from the top", "The first lot is used up before the second is touched. A lot can be split."),
                ("Test each lot on its own", "Listed shares are long-term after more than 12 months, unlisted after more than 24. One sale can be part long-term and part short-term."),
            ])),
            ("What the Act says", "<p>For securities held with a depository, section 67(7) (old 45(2A)) says the cost and the holding period “shall be determined on "
             "the basis of the first-in-first-out method”. You cannot tell your broker to sell the newest lot for tax.</p>"
             "<p>The Act does not say whether the order runs across all your demat accounts. Brokers usually keep it separately for each account, "
             "and so does this page. We could not check an official text for that.</p>"),
            ("A worked example", "<p>Asha holds 30 shares bought in January 2025 at ₹900, 40 bought in March 2026 at ₹1,100 and 30 bought in September 2026 at ₹1,000. "
             "She sells 50 at ₹1,500 on 28 December 2026. All 30 of the first lot go, a long-term gain of ₹18,000 that fits inside the yearly tax-free amount. "
             "The rest come from the second lot, a short-term gain of ₹8,000 with ₹1,664 of tax. From 6 March 2027 the second lot is long-term too, and the same sale "
             "would cost no tax.</p>"),
            ("Common mistakes", ui.bullets([
                "Using your average price. Many apps show it, but tax is worked out lot by lot.",
                "Giving bonus shares the date of the original shares. They count from their own allotment date, at no cost.",
                "Entering shares you already sold. Take earlier sales off the oldest lots first.",
                "Selling on the anniversary day. Shares must be held for more than 12 months, so the next day is the first long-term one.",
            ])),
            ("Questions", ui.faq([
                ("Can I choose to sell my newer shares?", "Not from the same demat account. If the newer shares sit in another account, a sale from there is usually matched to "
                 "that account’s lots. Pick the account for each lot to compare."),
                ("I moved shares between my demat accounts. Which date do I use?", "Your cost and original buying date stay yours. Where the lot sits in the new account’s order is not "
                 "spelt out in the Act, so check your broker’s statement."),
                ("Does this work for mutual funds?", "Funds held in demat follow the same section. For a SIP, the SIP capital gains calculator is quicker."),
                ("Is anything I type sent anywhere?", "No. The working runs in your browser. Start again clears what you typed."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT], verified=VERIFIED,
    )]
