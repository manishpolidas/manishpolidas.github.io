"""Unlisted share fair value calculator (round 71, English only): unquoted equity shares received as a gift or bought
below their fair market value. Enter the company's balance sheet lines and the paid-up capital; see the fair market
value a share by the formula of rule 57 (Table item 4), the gap over what you paid, whether it is taxed as income
from other sources under section 92(2)(m), the extra tax, and your cost for a later sale. Script:
static/t/unlisted-fmv.js (TB.calc[SLUG]; tax through static/t/prop-lib.js). Tests: tests/unlisted_share_fmv.json.

Read on 2026-12-27 from the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), local copy:
  - section 92(2)(m)(iii), page 139 (old 56(2)(x)): "any property, other than immovable property,— (A) without
    consideration, the aggregate fair market value of which exceeds ₹ 50000, the whole of the aggregate fair market
    value of such property; (B) for a consideration which is less than the aggregate fair market value of the property
    by an amount exceeding ₹ 50000, the aggregate fair market value of such property as exceeds such consideration."
  - section 92(3), pages 139 to 140: not applied to property received "(a) from any relative; or (b) on the occasion of
    marriage of the individual; or (c) under a will or by way of inheritance", and other cases.
  - section 92(5)(c) and (f), page 140: "fair market value" of property other than immovable property "means the value
    determined by such method as may be prescribed"; "property" includes "(ii) shares and securities".
  - section 73(1), Table item 17, page 121 (old 49(4)): cost of property taxed under 92(2)(m) is "The value taken into
    account under section 92(2)(m)".
Income-tax Rules, 2026 (local copy): rule 56(i) Table item 1, valuation date for section 92 is the "Date on which
property ... is received"; rule 56(a): the balance sheet "as drawn up on the valuation date which has been audited";
rule 57 Table item 4, sections 26(2)(j), 72 and 92, unquoted equity shares: "(A + B + C + D – L) × (PV)/(PE)", with A
the book value of assets other than jewellery, artistic work, shares, securities and immovable property, less
income-tax paid (net of refund claimed) and deferred expenditure that is not an asset; B jewellery and art at a
registered valuer's price; C shares and securities by the rule; D stamp duty value of immovable property; L book
liabilities leaving out paid-up equity capital, undeclared dividends set apart, reserves and surplus (even if
negative), excess tax provision, provisions for unascertained liabilities and contingent liabilities; PV the paid-up
value of the shares; PE the paid-up equity capital. Rule 58: classes of persons left out.
Not changed by the Finance Act, 2026 (no amendment of sections 73 or 92 found in its text).
Not sourced, so hedged on the page: which balance sheet to use when none is drawn up on the date of receipt; the
values of B, C and D (entered by the user); the exceptions of rule 58 and section 92(3)(g) are not tested."""
import config as C

VERIFIED = "2026-12-27"
SLUG = "unlisted-share-fmv-calculator"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 92(2)(m) and (3), property received below "
       "its fair market value (Gazette pages 139 to 140); section 73(1) Table item 17, its cost (page 121)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income Tax Department: Income-tax Rules, 2026 (rule 56, valuation date and balance sheet; rule 57 Table "
         "item 4, unquoted equity shares)", "https://www.incometaxindia.gov.in/en/income-tax-rule-2026")


def tools(ui):
    from tools.property import _person
    fld, seg, date = ui.fld, ui.seg, ui.date
    form = (
        ui.fs("The shares you received",
              date("rdate", "Date you received them", "The valuation date. Decides the tax year")
              + fld("shares", "Number of shares", "", "20,000")
              + fld("pvps", "Paid-up value a share", "Usually the face value, ₹10 or ₹1, if fully paid", "10", dec=True)
              + fld("price", "What you paid for them, in all", "Blank or 0 for a gift", "4,00,000")
              + seg("src", "Who gave or sold them", [("other", "Anyone else"), ("rel", "A relative, at marriage, by will")],
                    "Relatives, gifts on your marriage, and a will or inheritance are not taxed under this rule")
              + fld("og", "Other gaps this tax year", "Other shares, jewellery or art you got this year below value: their value less what you paid"))
        + ui.fs("The company’s assets, from the audited balance sheet",
                fld("ta", "Total assets in the balance sheet", "Book value", "5,00,00,000")
                + fld("ipbv", "Book value of land and buildings", "", "1,00,00,000")
                + fld("shbv", "Book value of shares and securities it holds", "", "20,00,000")
                + fld("jwbv", "Book value of jewellery and art", "")
                + fld("itp", "Income-tax paid, less refund claimed", "Advance tax and TDS shown as an asset, net", "5,00,000")
                + fld("dexp", "Deferred expenditure and other non-assets", "Shown as assets but worth nothing, such as preliminary expenses", "2,00,000"))
        + ui.fs("Values that replace the book values",
                fld("sdv", "Stamp duty value of its land and buildings", "D in the formula", "2,50,00,000")
                + fld("shfmv", "Fair market value of its shares and securities", "C: listed at the exchange price, unlisted by this rule", "30,00,000")
                + fld("jw", "Valuer’s price of its jewellery and art", "B: from a registered valuer"))
        + ui.fs("The company’s liabilities and capital",
                fld("tl", "Total of the liabilities side", "Blank: the same as total assets, as the balance sheet balances")
                + fld("puec", "Paid-up equity share capital", "PE in the formula. Preference capital stays a liability", "1,00,00,000")
                + fld("rsv", "Reserves and surplus", "Minus if the profit and loss balance is a loss", "2,50,00,000", neg=True)
                + fld("lx", "Other amounts left out", "Dividends set apart but not declared, excess tax provision, provisions for liabilities not yet ascertained"))
        + _person(ui, note="For the extra tax in the tax year you received the shares (2025-26 or 2026-27). The gap "
                           "is added to your income at slab rates.")
    )
    t = dict(
        slug=SLUG, group="invest", also=["family"], order=42,
        name="Unlisted share fair value calculator",
        title="Unlisted shares received below value: fair market value and tax",
        blurb="Got unlisted shares as a gift or below their value? Work out the fair market value a share from the "
              "balance sheet, the gap and the tax.",
        keywords=["fair market value of unlisted shares", "unquoted equity shares valuation", "rule 11UA", "rule 57",
                  "56(2)(x)", "section 92(2)(m)", "shares received below fair value", "book value per share", "gift of shares"],
        h1="Unlisted share fair value calculator",
        lede="If you get unlisted shares free or for less than their value from someone who is not a relative, the "
             "gap can be taxed as your income. Enter the company’s balance sheet lines and the paid-up capital. See "
             "the fair market value a share by the Rules’ formula, the gap, the tax and your cost for a later sale.",
        desc=f"FY {C.TAX_YEAR}: unlisted shares received as a gift or cheap? Work out the fair market value a share "
             "from the balance sheet, the taxable gap and the tax.",
        form=form, script="t/unlisted-fmv.js", scripts=["t/cii.js", "t/prop-lib.js"],
        who=["inv", "biz"],
        example={"rdate": "2026-08-01", "shares": "20000", "pvps": "10", "price": "400000", "src": "other",
                 "ta": "50000000", "ipbv": "10000000", "shbv": "2000000", "itp": "500000", "dexp": "200000",
                 "sdv": "25000000", "shfmv": "3000000", "puec": "10000000", "rsv": "25000000",
                 "salary": "1500000", "other": "0", "res": "res", "regime": "new"},
        empty="Enter the shares, the paid-up values and the balance sheet totals to see the fair market value.",
        out_title="Fair market value of your shares",
        assume="Unquoted equity shares of a company, received by an individual or HUF from someone other than a "
               "relative, for nothing or for less than their value. The value uses the formula of rule 57 of the "
               "Income-tax Rules, 2026 on the figures you enter; the stamp duty value, the valuer’s price and the "
               "value of shares the company holds are yours to find. The ₹50,000 test is on the total for the year of "
               "all property other than land and buildings got below value. Tax is the extra tax at slab rates for "
               "2025-26 or 2026-27.",
        small="Information, not advice. For a large holding, a company with many properties or investments, or a "
              "value the department may question, talk to a chartered accountant.",
        sections=[
            ("The rule", ui.bullets([
                "Shares received free, or for less than their fair market value, from someone who is not a relative are "
                "income from other sources if the gap for the year is more than ₹50,000, and then the whole gap is "
                "taxed (section 92(2)(m) of the Income-tax Act, 2025, the old 56(2)(x)).",
                "For unquoted equity shares the fair market value is (A + B + C + D − L) × PV ÷ PE (rule 57 of the "
                "Income-tax Rules, 2026, the old rule 11UA): the company’s book assets, with jewellery and art, shares "
                "and securities, and land and buildings at their own values, less its outside liabilities, shared out "
                "by paid-up value.",
                "The valuation date is the day you receive the shares, and the Rules ask for the audited balance sheet "
                "drawn up on that date (rule 56).",
                "Money or property from a relative, on your marriage, or under a will or inheritance is not taxed this "
                "way (section 92(3)). Shares an employer gives you are salary, not this.",
                "When you later sell, your cost is the value that was taxed (section 73(1), Table item 17, the old 49(4)).",
            ])),
            ("A worked example", "<p>A company’s audited balance sheet totals ₹5 crore. Leaving out its land (book ₹1 "
             "crore) and its investments (book ₹20 lakh), and ₹5 lakh of tax paid and ₹2 lakh of preliminary expenses, "
             "A is ₹3.73 crore. Its land has a stamp duty value of ₹2.5 crore and its investments are worth ₹30 lakh. "
             "Its paid-up equity is ₹1 crore and reserves ₹2.5 crore, so L is ₹1.5 crore. The net is ₹5.03 crore, "
             "or ₹50.30 for each ₹10 share. 20,000 shares bought for ₹4 lakh are worth ₹10.06 lakh: the gap of "
             "₹6.06 lakh is taxed as income from other sources.</p>"),
            ("Questions", ui.faq([
                ("What if the balance sheet is not drawn up on the day I got the shares?",
                 "The Rules ask for one drawn up and audited on the valuation date. In practice people often use the "
                 "latest audited balance sheet before it, but that is not what the rule says; a chartered accountant "
                 "or merchant banker can advise for your case."),
                ("Can I use a valuer’s discounted cash flow value instead?",
                 "Not for unquoted equity shares under this rule as printed in the Rules, 2026: it gives one formula. "
                 "Other kinds of unlisted securities are valued at what they would fetch in the open market."),
                ("Is my data sent anywhere?", "No. What you type stays in your browser; nothing is uploaded."),
            ])),
        ],
        next=[("unquoted-share-sale-value-floor", "Selling them below this value? The seller’s and buyer’s tax", "en"),  # round-79 unquoted-share-sale-value-floor
              ("gift-tax-calculator", "Other gifts: money, jewellery, property"),
              ("share-capital-gains-calculator", "Tax when you later sell shares"),
              ("income-heads-finder", "Which head of income is it?")],
        sources=[ACT, RULES], verified=VERIFIED,
    )
    return [t]
