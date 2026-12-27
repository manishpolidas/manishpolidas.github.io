"""Unused Capital Gains Account money (round 76, English only): the tax on a deposit not spent in time, the tax year it
falls in, and the date up to which spending still counts. reinvestment-deadline-tracker (tools/reinvest_deadline.py)
gives a one-line estimate from the deposit alone; this page also counts money spent outside the account, the ten crore
limits and farmland. Script: static/t/cgas-unused.js. Tests: tests/cgas_unused.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 82(4) (page 127): "the unutilised amount shall be charged to tax under section 67 as the income of the tax
    year in which the period of three years from the date of the transfer of the original asset expires"; 82(3): spent
    and deposited money together are "deemed to be the cost of the new asset"; 82(7), (8): ten crore rupees.
  - Section 83(4) (page 128): farmland, "the tax year in which two years from the date of the transfer ... expires".
  - Section 86(4) (pages 130 to 131): "X-Y", X the gains not charged, Y the gains that would not have been charged on
    "the amount actually utilised"; 86(8), (9): ten crore rupees.
  - Section 536(2)(h) (page 492), as substituted by the Finance Act, 2026, section 122: a sum that would have been
    income of a later tax year under the 1961 Act is "deemed to be the income of such subsequent tax year", "under the
    same head of income".
Finance Act, 2026: no amendment of sections 82, 83 or 86 found.
Hedged on the page: a deposit larger than the gain (82(4)); the charge taken as a long-term gain at 12.5%, which the
sections do not say in words; a sale on 1 April; bank forms under the deposit scheme (the scheme was not read);
compulsory acquisition (section 89) not worked out."""

SLUG = "cgas-unused-balance-tax"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): sections 82, 83 and 86, deposits left "
       "unused (Gazette pages 126 to 131); section 536(2)(h), relief given under the 1961 Act (page 492) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 122: section 536(2)(h) of the 2025 Act substituted (e-Gazette)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fs, fld, seg, sel, datef = ui.fs, ui.fld, ui.seg, ui.sel, ui.date
    form = (
        fs("The sale",
           sel("kind", "What you sold", [
               ("house", "A house, to get another house"), ("other", "Shares, land, gold or other long-term asset, to get a house"),
               ("farm", "Farmland, to get more farmland")], pick="house")
           + datef("sdate", "Date of the sale", "The three years run from here")
           + fld("gain", "Long-term gain on the sale", "", "40,00,000")
           + fld("nsp", "Net sale price", "After selling costs. Not needed for a house or farmland", "90,00,000"))
        + fs("The money",
             fld("spent", "Spent on the new property outside the account", "Usually before you filed the return", "10,00,000")
             + fld("dep", "Put in the Capital Gains Account", "By your return's due date, without interest", "30,00,000")
             + fld("used", "Used from the account so far", "On the new property, within the time allowed", "18,00,000"))
        + ui.opt("The tax on it",
                 fld("ti", "Other taxable income that year", "After deductions, without this gain", "10,00,000")
                 + seg("rg", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("age", "Your age", "Matters only in the old regime", "45", p="age")
                 + seg("res", "Resident in India?", [("res", "Yes"), ("nri", "No")],
                       "Only a resident can use the basic exemption against the gain")))
    return [dict(
        slug=SLUG,
        group="invest", also=["money"], order=34, who=["home", "landlord", "inv", "farmer"],
        name="Capital Gains Account unused balance tax",
        title=f"Unused Capital Gains Account money: the tax, FY {ui.TAX_YEAR}",
        blurb="Money left in a Capital Gains Account? See how much is taxed, in which tax year, and until when you can "
              "still spend it.",
        keywords=["cgas unused amount", "capital gains account scheme unutilised", "cgas withdrawal tax", "cgas after 3 years",
                  "54 unutilised deposit", "54f unutilised deposit", "close capital gains account", "capital gains account tax",
                  "82", "86"],
        h1="Tax on unused Capital Gains Account money",
        desc=f"Capital Gains Account money not spent on a new house? See the amount taxed, the tax year it falls in and "
             f"the extra tax, at FY {ui.TAX_YEAR} rates.",
        lede="Money put in a Capital Gains Account keeps a gain out of tax only if you spend it on the new property in "
             "time. Enter the sale, the deposit and what you have used to see what is taxed and when. Nothing leaves "
             "your browser.",
        form=form, script="t/cgas-unused.js", layout="stack",
        example={"kind": "house", "sdate": "2024-06-10", "gain": "4000000", "spent": "1000000", "dep": "3000000",
                 "used": "1800000", "ti": "1000000", "rg": "new", "res": "res"},
        empty="Enter the sale date, the gain and the deposit to see the tax on what is left.",
        out_title="Tax on the unused balance",
        related=["capital-gains-account-scheme", "section-54-new-house", "section-54f-house-from-any-asset",
                 "section-54b-agricultural-land"],
        next=[("reinvestment-clawback-checker", "Selling the new house or bonds early? What comes back", "en"),
              ("capital-gains-exemption-calculator", "Plan how much of a gain to reinvest"),
              ("reinvestment-deadline-tracker", "All the last dates, with a calendar file")],
        assume=f"Information, not advice. For an individual or HUF whose deposit was made in time. The unused part is taken "
               f"as a long-term gain at 12.5%, because the first gain was one. Tax is the extra tax it adds to your other "
               f"income, with surcharge and cess, at {ui.TAX_YEAR} rates. Compulsory acquisition, where time can run from the day "
               "you are paid (section 89), is not worked out.",
        sections=[
            ("What is taxed, and when", ui.table(["You sold", "Taxed if unused", "Tax year", "Section"], [
                ["A house", "The unused gain", "When three years from the sale end", "82(4), old 54"],
                ["Another long-term asset", "The share of the gain the unused money stood for", "When three years from the sale end", "86(4), old 54F"],
                ["Farmland", "The unused gain", "When two years from the sale end", "83(4), old 54B"],
            ])),
            ("How to use the time left", ui.bullets([
                "To buy a house you have two years from the sale; to build one, three. The tax waits for the third year either way.",
                "Money left after two years can still go into building, but not into buying.",
                "The charge does not wait for you to withdraw the money. It falls in the tax year the period ends.",
                "Ask your bank early how to withdraw or close the account. It may need forms and your tax officer's approval; "
                "we have not checked the scheme's own rules.",
            ])),
            ("Questions", ui.faq([
                ("Is the whole unused deposit taxed?", "For a house sold, yes, up to the gain it kept out of tax. For other "
                 "assets only a share is: the unused money divided by the net sale price, times the gain."),
                ("Can I pay the tax early and take the money out?", "The Act fixes the tax year in which the period ends. "
                 "Whether a bank will close the account sooner depends on the deposit scheme."),
                ("I sold before April 2026. Does this still apply?", "Yes. The 1961 Act had the same rule, and the 2025 Act "
                 "carries the charge over to the later tax year."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, FA], verified=VERIFIED,
    )]
