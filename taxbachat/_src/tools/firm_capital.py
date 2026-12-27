"""Property or shares put into a firm or LLP as capital: the partner's own gain in the year of the transfer, on the value recorded
in the firm's books (section 67(9) of the 2025 Act, old 45(3)). English only. partner-exit-capital-gain-calculator is the other
end (what a partner takes out). Script: static/t/firm-capital.js; land and buildings run through prop-sale.js.

Read in the Gazette text of the Income-tax Act, 2025 (21 August 2025): section 67(9), page 106; 2(101), page 20; 196 and 198 (the
securities transaction tax conditions), pages 220 to 222; 197, page 221. The Finance Act, 2026 has no amendment of these.
Not confirmed, hedged on the page: a recorded value below stamp duty or fair market value (sections 78, 79 and 92(2)(m) are not
applied here); set-off of a loss; the firm's own cost and holding date for a later sale (no rule found in section 73)."""
from tools.property import S_CII, S_FA, _person

VERIFIED = "2026-12-27"
SLUG = "securities-capital-to-firm-or-llp"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 67(9), an asset brought into a firm as capital (old 45(3), "
       "Gazette page 106); section 2(101), how long an asset is held; sections 196 to 198, rates (Gazette pages 220 to 222)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fld, sel, date = ui.fld, ui.sel, ui.date
    tool, faq, bullets, steps, table = ui.tool, ui.faq, ui.bullets, ui.steps, ui.table

    form = (
        ui.fs("What you are putting in",
              sel("kind", "The asset", [
                  ("un", "Unlisted shares"),
                  ("ls", "Listed shares or equity fund units"),
                  ("prop", "Land or a building"),
                  ("oth", "Gold, jewellery or another capital asset")], pick="un")
              + date("pdate", "Date you got it", "Gifted or inherited: when the previous owner got it")
              + fld("pcost", "What it cost you", "With stamp duty and fees. Gifted or inherited: the previous owner’s cost", "8,00,000")
              + ui.opt("Got it before 1 April 2001",
                       fld("fmv01", "Fair market value on 1 April 2001", "It can replace the cost if higher")
                       + fld("stamp01", "Stamp duty value on 1 April 2001", "Land or a building only. The 2001 value can’t be more than this"),
                       "Optional"))
        + ui.fs("Into the firm",
                date("sdate", "Date you put it into the firm", "When it became the firm’s")
                + fld("book", "Value recorded in the firm’s books", "The amount written for this asset, usually credited to your capital account", "30,00,000")
                + fld("mkt", "Market value on that date", "Optional, to compare. For land or a building, the stamp duty value if higher", "40,00,000")
                + fld("tcost", "Costs of the transfer you paid", "Legal fees and the like"))
        + ui.rep("imp", "Improvements, for land or a building only",
                 date("impd_{i}", "Date", "When you paid for it")
                 + fld("impa_{i}", "Amount", "Extra rooms or major structural work, not repairs"),
                 label="Improvement", add="Add an improvement", least=1, most=15)
        + _person(ui))

    t = dict(
        slug=SLUG,
        group="business", also=["invest"], order=47,
        who=["biz", "inv"],
        name="Asset put into a firm as capital",
        title=f"Property or shares as capital in a firm or LLP: tax, FY {ui.TAX_YEAR}",
        desc=f"Bringing property or shares into a firm or LLP as your capital in FY {ui.TAX_YEAR}? See your gain on the value in the firm’s "
             "books and the tax.",
        blurb="Bringing property or shares into a firm or LLP as your capital? See the gain on the value in its books, and your tax.",
        keywords=["section 45(3)", "section 67(9)", "capital contribution to partnership firm", "property introduced in firm",
                  "shares transferred to LLP", "asset as capital in llp", "partner brings land into firm", "capital gains capital contribution"],
        h1="Putting property or shares into a firm as capital",
        lede="When you bring your own property or shares into a firm or LLP as capital, it counts as a transfer. Your gain is worked out on "
             "the value the firm writes in its books, even though you get no money. Enter the cost, the dates and that value to see the "
             "gain and the tax. Nothing leaves your browser.",
        form=form, script="t/firm-capital.js", scripts=["t/cii.js", "t/prop-lib.js", "t/prop-sale.js"], layout="stack",
        example={"kind": "un", "pdate": "2020-05-10", "pcost": "800000", "sdate": "2026-07-15", "book": "3000000", "mkt": "4000000",
                 "salary": "1500000", "res": "res", "regime": "new"},
        empty="Enter the asset’s cost, the dates and the value in the firm’s books.",
        out_title="Your gain and tax",
        assume="For an individual or HUF who is, or becomes, a partner and puts in an asset held as an investment. Not for stock of a "
               "business, an asset on which depreciation was claimed, farm land that is not a capital asset, crypto or debt funds. Tax is "
               "the extra tax on top of your other income, with cess, before any exemption. Information, not advice.",
        next=[("partner-exit-capital-gain-calculator", "Leaving the firm later? The firm’s gain", "en"),
              ("unquoted-share-sale-value-floor", "Selling private shares below value instead?", "en"),
              ("unlisted-share-fmv-calculator", "Work out the value of unlisted shares", "en"),
              ("partner-remuneration-calculator", "Salary and interest the firm can pay you"),
              ("advance-tax-calculator", "Plan the advance tax")],
        sections=[
            ("How it is taxed", steps([
                ("It is a transfer", "Profits from moving a capital asset to a firm in which you are or become a partner, “by way of capital "
                 "contribution or otherwise”, are your income of the year of the transfer (section 67(9), old section 45(3))."),
                ("The books fix the price", "The amount recorded in the firm’s books as the value of the asset is taken as the full price you got."),
                ("Take off your cost", "The rest is your gain. It is long-term after more than 24 months, or more than 12 months for listed shares."),
                ("Pay the tax yourself", "The gain is yours, not the firm’s, and it goes in your own return."),
            ])),
            ("A worked example", "<p>Unlisted shares bought for ₹8,00,000 in May 2020 go into an LLP on 15 July 2026. The LLP records them at "
             "₹30,00,000. The partner earns a salary of ₹15 lakh and uses the new regime.</p>"
             + table(["If the LLP records", "Gain", "Tax at 12.5% with cess"], [
                 ["₹8,00,000, the cost", "Nil", "Nil"],
                 ["₹30,00,000", "₹22,00,000", "₹2,86,000"],
                 ["₹40,00,000, the market value", "₹32,00,000", "₹4,16,000"]])),
            ("The firm’s side, later", bullets([
                "<b>Its cost.</b> The firm normally uses the value in its books as its cost when it sells the asset. We found no separate line "
                "for this in the Act’s cost table, so confirm it with a chartered accountant.",
                "<b>Its holding date.</b> The Act does not add your holding period to the firm’s for this kind of transfer, so its clock normally "
                "starts on the date the asset came in.",
                "<b>A partner leaving.</b> If the firm later pays out money or an asset on a change of partners, a different rule taxes the firm. See the "
                + tool("partner-exit-capital-gain-calculator", "partner exit calculator") + ".",
            ])),
            ("What is not settled", bullets([
                "<b>A value below market.</b> Whether the stamp duty value of land, or the fair market value of unlisted shares, can replace the "
                "firm’s figure has been argued over. This page uses the firm’s figure, as section 67(9) says.",
                "<b>The firm’s income.</b> A firm that gets shares or property for less than their value may be asked about tax on the gap "
                "(section 92(2)(m), old section 56(2)(x)).",
                "<b>Stamp duty.</b> Bringing land into a firm can attract state stamp duty and registration. It is not worked out here.",
            ])),
            ("Questions", faq([
                ("I got no money. Is there still tax?", "Yes, if there is a gain. The value in the books is treated as the price."),
                ("Can the firm record it at my cost?", "Then there is no gain by this rule. But a figure well below market value can be questioned, "
                 "and the firm’s own cost would be low too. Take advice first."),
                ("Does it apply to an LLP?", "This page treats an LLP like a firm, as the Act’s definition of a firm includes one."),
                ("What if I put in cash?", "Cash is not a capital asset, so there is no gain."),
            ])),
        ],
        sources=[ACT, S_FA, S_CII], verified=VERIFIED,
    )
    return [t]
