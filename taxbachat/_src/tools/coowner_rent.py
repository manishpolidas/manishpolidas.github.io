"""Co-owned rental splitter (round 77, English only): one let-out property, a sheet per owner. The rental income tax
calculator (tools/rental.py) works out one owner's share; this page lays out every owner at once with their own loan
interest, and compares the money each one holds with their share. Script: static/t/coowner-rent.js (it calls the rental
calculator for the annual value). Tests: tests/coowner_rent.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 24(1) (page 48): "For property co-owned with definite and ascertainable share, the co-owners shall not be
    assessed as an association of persons and their income computed separately under this Part as per their respective
    share shall be included in their total income."
  - Section 21(3) (page 47): the annual value "shall be reduced by the taxes ... levied by a local authority in respect of
    such property, actually paid during the tax year by the owner".
  - Section 22(1)(a), (b) (page 47): "30% of the annual value as determined under section 21"; "the amount of any interest
    payable on such capital".
  - Sections 109(1)(b) (page 148) and 202(2)(b), (3) (pages 227-228): the loss limit and the new-regime bar, as read for
    tools/loss_plan.py.
Finance Act, 2026: amends sections 21(5) and 22(2) only (see tools/rent_arrears.py).
Hedged on the page: property tax paid unequally; interest repaid by one borrower for another; no stated shares."""
from taxjs import F, rupees
from tools.rent_arrears import RATES

SLUG = "let-out-coowner-rent-splitter"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): house property income and co-owners "
       "(Gazette pages 47 to 48); loss limits (pages 148, 227 to 228) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fs, fld, seg = ui.fs, ui.fld, ui.seg
    cap = rupees(F.L["hpLoss"])
    owner = (
        fld("rsh_{i}", "Share in the property, %", "As in the deed. Leave every share blank for equal shares", "50", dec=True)
        + fld("rint_{i}", "Interest on a loan of their own", "For this property, for the year. Blank if none")
        + fld("rmt_{i}", "Property tax they paid this year", "Municipal tax paid from their money")
        + fld("rgot_{i}", "Rent that reached them", "Optional, before TDS. Shows who owes whom")
        + seg("rreg_{i}", "Tax regime", [("new", "New"), ("old", "Old")], "Only decides what a loss can do"))
    form = (
        fs("The property",
           fld("rent", "Rent a month, whole property", "Before any TDS", "40,000")
           + fld("months", "Months it was let", "Blank means all 12", "12", dec=True)
           + fld("jint", "Interest on a joint loan", "For the year, if you repay it in your ownership shares", "1,50,000")
           + seg("deed", "Are the shares stated?", [("yes", "Yes"), ("no", "No or not sure")], "In the deed, will or settlement")
           + ui.opt("Rent below the market, or unpaid",
                    fld("exp", "Rent it could fetch a month", "Only if more than the rent you get")
                    + fld("unreal", "Rent lost for good this year", "Only if it meets every condition for unpaid rent")))
        + ui.rep("ro", "The owners", owner, label="Owner", add="Add an owner", least=2, most=8,
                 note="One row for each co-owner."))
    tool = ui.tool
    return [dict(
        slug=SLUG, group="money", also=["family"], order=33,
        who=["landlord", "home"],
        name="Co-owned rental splitter",
        blurb="Own a rented flat jointly? Each owner’s share of the rent, property tax, 30% deduction and interest, and what each one reports.",
        keywords=["joint owner rent", "co-owner rent", "jointly owned flat rent", "split rent husband wife", "rent share in itr",
                  "two owners rental income", "who reports rent", "inherited flat rent siblings", "section 24", "co-owner house property"],
        h1="Co-owned rental splitter",
        desc=f"Co-owned rental splitter, FY {ui.TAX_YEAR}: each owner’s share of rent, property tax, the 30% deduction and loan "
             "interest, and the income each one reports.",
        lede="You own a rented property with your spouse, parents or siblings. Who reports what? Enter the rent once and a row for each owner "
             "to get a sheet for each return, and see who holds more of the rent than their share. Nothing leaves your browser.",
        form=form, script="t/coowner-rent.js", scripts=["t/rent-let.js"], data=dict(r=RATES), layout="stack",
        example={"rent": "40000", "months": "12", "jint": "0", "deed": "yes",
                 "rsh_1": "60", "rint_1": "240000", "rmt_1": "20000", "rgot_1": "480000", "rreg_1": "old",
                 "rsh_2": "40", "rreg_2": "new"},
        empty="Enter the rent and each owner’s share to see what each one reports.",
        out_title="What each owner reports",
        related=["co-own-a-rental", "30-percent-deduction-on-rent", "municipal-taxes-on-a-rented-home", "interest-on-a-let-out-home"],
        next=[("vacancy-and-unpaid-rent-checker", "Empty months or unpaid rent? Check the annual value", "en"),
              ("rental-income-tax-calculator", "Tax on one owner’s share"),
              ("co-owned-property-sale-splitter", "Selling it? Split the gain and the TDS", "en"),
              ("whose-income-is-it-clubbing-checker", "One owner paid for the other’s share? Check clubbing", "en"),
              ("tds-credit-in-other-name-helper", "TDS on the whole rent in one name? Move the credit", "en"),
              ("tenant-reported-rent-check", "Rent in the AIS does not match what you got?", "en")],  # round-101
        assume=f"Tax year {ui.TAX_YEAR}, one let-out property, owners who are taxed on house property income. "
               "The shares are taken as fixed for the whole year. A part that an owner lives in, interest paid before the home was finished "
               "and losses of earlier years are left out.",
        sections=[
            ("How the split works", ui.steps([
                ("One annual value", "The rent and the property tax are worked out once for the whole property."),
                ("Split by ownership", "Each owner takes their share of it. Section 24(1) of the Income-tax Act, 2025 (old section 26) taxes co-owners with "
                 "definite shares separately, not as a group."),
                ("Each owner’s 30%", "Every owner takes 30% off their own part, with no bills."),
                ("Each owner’s interest", "An owner takes off interest on their own borrowing for the property. One with no loan has none."),
            ])),
            ("Who reports it", ui.table(["What happened", "Who reports it"], [
                ["All the rent goes to one owner’s bank account", "Every owner, on their own share"],
                ["One owner paid all the property tax", "It comes off the whole value, so each owner gets a share of it here"],
                ["Only one owner has the loan", "Only that owner takes off the interest"],
                ["The tenant cut TDS in one owner’s name", "Every owner still reports their share; the credit may need to be moved"],
                ["The shares are not stated anywhere", "Not settled: get the shares written down and take advice"],
            ])),
            ("Before you rely on it", ui.bullets([
                "The shares come from the deed, will or settlement. You cannot pick a split each year to suit your tax slabs.",
                "If you gave your spouse the money for their share, their part of the rent may be added to your income.",
                f"In the old regime each owner has their own limit of {cap} a year for setting a house loss against other income. In the new regime a house loss "
                "cannot reduce other kinds of income.",
                "For a home you live in with a co-owner, the rules differ: see the " + tool("home-loan-tax-calculator", "home loan tax calculator") + ".",
            ])),
            ("Questions", ui.faq([
                ("Can one owner report all the rent to keep it simple?", "The section taxes each co-owner on their own share, so the simple way is not what it says. "
                 "It also puts all the income in one person’s slab."),
                ("My brother keeps all the rent. Do I still pay tax?", "On your share, yes, if you own a definite share. What he owes you is between the two of you; the page shows the amount."),
                ("Is anything I type sent anywhere?", "No. It stays in this browser; Start again clears it."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT], verified=VERIFIED,
    )]
