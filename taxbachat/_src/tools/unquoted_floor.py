"""Private company shares sold below value: the seller's floor price (section 79 of the 2025 Act, old 50CA) and the buyer's
income on the gap (section 92(2)(m)(iii), old 56(2)(x)), both taxes side by side. English only. unlisted-share-fmv-calculator
works out the value a share and the buyer's side alone; this page starts from that value. Script: static/t/unquoted-floor.js.

Read in the Gazette text of the Income-tax Act, 2025 (21 August 2025): section 79, page 126; 92(2)(m)(iii), page 139; 92(3) and
(5), pages 139 to 141; 73(1) Table item 17, page 121; 99(1), page 143; 2(101), page 20; 197, page 221. Income-tax Rules, 2026 as
first notified (20 March 2026): rules 56, 57 and 58. The Finance Act, 2026 has no amendment of sections 79 or 92.
Not confirmed, hedged on the page: a firm or company buyer's tax; a non-resident seller (TDS, currency, treaty)."""
from tools.property import S_FA, _person

VERIFIED = "2026-12-27"
SLUG = "unquoted-share-sale-value-floor"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 79, shares other than quoted shares sold below value (old "
       "50CA, Gazette page 126); section 92(2)(m) and (3), the buyer’s income and the exceptions (old 56(2)(x), Gazette page 139); "
       "section 73(1) Table item 17, the buyer’s cost (Gazette page 121)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rule 56, valuation date; rule 57, fair market value; rule 58, who is left out",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")


def tools(ui):
    fld, sel, seg, date = ui.fld, ui.sel, ui.seg, ui.date
    tool, faq, bullets, steps, table = ui.tool, ui.faq, ui.bullets, ui.steps, ui.table

    form = (
        ui.fs("The sale",
              fld("shares", "Number of shares sold", "Of one private or unlisted company", "10,000")
              + fld("fvps", "Fair market value of one share", "By the Rules’ formula, on the date of the sale", "250", dec=True)
              + fld("price", "Price for all the shares", "What the buyer pays you in total", "10,00,000")
              + date("sdate", "Date of the sale", "When the shares are transferred"))
        + ui.fs("Your cost",
                date("bdate", "Date you got the shares", "Gifted or inherited: when the previous owner got them")
                + fld("cost", "What they cost, in total", "Gifted or inherited: the previous owner’s cost. 0 for bonus shares", "5,00,000")
                + fld("tcost", "Costs of selling", "Fees paid only for this sale"))
        + ui.fs("The buyer",
                sel("buyer", "Who is buying", [
                    ("oth", "A business partner, friend or other person"),
                    ("rel", "A relative, such as a brother, sister, parent or grown-up child"),
                    ("sp", "Husband, wife, minor child or son’s wife"),
                    ("ent", "A firm, LLP or company")], pick="oth")
                + fld("og", "Buyer’s other such gaps this year", "Shares, jewellery or art got free or below value from people who are not relatives", "0")
                + fld("bsal", "Buyer’s salary a year", "Gross. Blank if none", "15,00,000")
                + fld("binc", "Buyer’s other income", "Taxed at slab rates", "0")
                + seg("breg", "Buyer’s regime", [("new", "New"), ("old", "Old")])
                + fld("bded", "Buyer’s deductions, old regime only", "Ignored in the new regime", "0"))
        + _person(ui, note="These are the seller’s own figures."))

    t = dict(
        slug=SLUG,
        group="invest", also=["family"], order=43,
        who=["inv", "biz"],
        name="Private shares sold below value",
        title=f"Private company shares sold below value: tax, FY {ui.TAX_YEAR}",
        desc=f"Selling private company shares cheaply to family or a partner in FY {ui.TAX_YEAR}? See the price you are taxed on, "
             "the buyer’s income and both taxes.",
        blurb="Selling private company shares cheaply to family or a partner? See the price you are taxed on and the buyer’s tax.",
        keywords=["section 50CA", "section 79", "unlisted shares sold below fair value", "private company share transfer to family",
                  "56(2)(x) buyer", "deemed consideration shares", "unquoted shares sale price", "share transfer between partners"],
        h1="Selling private company shares below their value",
        lede="Sell unlisted shares for less than their fair market value and you can be taxed as if you got the full value. The buyer "
             "can be taxed on the same gap. Enter the price, the value and who is buying to see both taxes. Nothing leaves your browser.",
        form=form, script="t/unquoted-floor.js", scripts=["t/cii.js", "t/prop-lib.js"], layout="stack",
        example={"shares": "10000", "fvps": "250", "price": "1000000", "sdate": "2026-08-01", "bdate": "2021-06-10",
                 "cost": "500000", "buyer": "oth", "bsal": "1500000", "breg": "new", "salary": "1500000", "res": "res", "regime": "new"},
        empty="Enter the number of shares, their value, the price and your cost.",
        out_title="Tax on the seller and the buyer",
        assume="For an individual or HUF selling shares held as an investment, that are not regularly traded on a stock exchange. The "
               "buyer is taken as a resident under 60. Tax is the extra tax each person pays on top of their other income, with cess. "
               "The fair market value is the one you enter; this page does not check it. Information, not advice.",
        related=["gifts-from-relatives"],
        next=[("unlisted-share-fmv-calculator", "Work out the fair market value of one share", "en"),
              ("securities-capital-to-firm-or-llp", "Putting the shares into a firm instead?", "en"),
              ("whose-income-is-it-clubbing-checker", "Sold to your spouse? Whose income it earns"),
              ("advance-tax-calculator", "Plan the advance tax")],
        sections=[
            ("The two rules", steps([
                ("The seller’s floor", "If the price of a share that is not a quoted share is less than its fair market value, that value "
                 "“shall be deemed to be the full value of consideration” (section 79, old section 50CA). It has no margin and no "
                 "exception for relatives."),
                ("The buyer’s income", "If the buyer’s gaps for the year come to more than ₹50,000, the whole gap is income from other "
                 "sources (section 92(2)(m), old section 56(2)(x)). A buyer who is a relative is left out."),
                ("The buyer’s later cost", "A buyer taxed on the gap uses the full fair market value as the cost when selling later, so "
                 "the same amount is not taxed in the buyer’s hands again."),
            ])),
            ("A worked example", "<p>Ten thousand shares cost ₹5,00,000 in June 2021. Each is now worth ₹250, so ₹25,00,000 in all. They are "
             "sold to a business partner on 1 August 2026 for ₹10,00,000. Both people earn a salary of ₹15 lakh and use the new regime.</p>"
             + table(["", "On the price", "By the rules"], [
                 ["Seller’s gain", "₹5,00,000", "₹20,00,000"],
                 ["Seller’s tax at 12.5% with cess", "₹65,000", "₹2,60,000"],
                 ["Buyer’s income", "Nil", "₹15,00,000"],
                 ["Buyer’s tax at slab rates with cess", "Nil", "₹3,78,300"]])
             + "<p>If the buyer were the seller’s brother, the seller’s tax would be the same and the buyer’s would be nil.</p>"),
            ("Who is a relative", bullets([
                "Husband or wife, brothers and sisters, and those of the husband or wife.",
                "Brothers and sisters of either parent.",
                "Parents, grandparents, children and grandchildren, and those of the husband or wife.",
                "The husband or wife of most of these people.",
                "A business partner, a friend or a cousin is not on the list. A firm or company is not a relative of anyone.",
            ])),
            ("Finding the value", bullets([
                "Equity shares are valued by a formula on the company’s balance sheet. Our "
                + tool("unlisted-share-fmv-calculator", "unlisted share value calculator") + " works it out.",
                "For this sale the valuation date is the date the shares are transferred (rule 56).",
                "Other unlisted shares, such as preference shares, are valued at what they would fetch in the open market. Ask a merchant "
                "banker or chartered accountant.",
                "A few cases are left out by the Rules (rule 58), such as some shares moved under a plan approved by the Tribunal. This page does not test them.",
            ])),
            ("Questions", faq([
                ("Can I give the shares instead of selling them?", "A gift by a person or HUF is generally not a transfer for capital gains, so the "
                 "seller’s rule does not come in. The person who gets the gift is taxed unless they are a relative or another exception applies. "
                 "See " + tool("is-this-transfer-taxable", "is this transfer taxable") + "."),
                ("Is a small discount safe?", "Not for the seller. Any price below the value brings the rule in. For the buyer, gaps of up to "
                 "₹50,000 in the year are not taxed."),
                ("Does it cover listed shares?", "No, if they are quoted regularly on a recognised stock exchange. The buyer’s rule can still "
                 "apply if they are sold privately below market price."),
            ])),
        ],
        sources=[ACT, RULES, S_FA], verified=VERIFIED,
    )
    return [t]
