"""Relief for a foreign retirement account (round 72, English only). For a returning NRI with a 401(k), IRA or pension
account abroad: whether section 158 can apply, what the account's yearly growth costs in Indian tax without it, the
year the income is taxed with it, and the Form 40 option.
Script: static/t/foreign-retirement.js (TB.calc["foreign-retirement-account-relief"]). Tests:
tests/foreign_retirement.json. CSS prefix: fr-. Tax on the growth from TB.tax.compute (the extra tax when it is added to
other income at slab rates).

Read on 2026-12-27 from the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), local copy:
  - section 158(1), Gazette page 187 (old 89A): "The income accrued to a specified person in a specified account shall
    be taxed in such manner and in such tax year, as may be prescribed." 158(2)(a) "notified country" means "a country
    as may be notified by the Central Government"; (b) "specified account" means an account "maintained in a notified
    country by the specified person for his retirement benefits, the income from which is taxed by that notified
    country at the time of withdrawal or redemption and, not on accrual basis"; (c) "specified person" means "a person
    resident in India having opened a specified account in a notified country while being non-resident in India and
    resident in that country".
Income-tax Rules, 2026 (rules2026.txt), rule 74 (old 21AAA): (1) the income "shall, at his option, be included in his
total income of the tax year in which income from the said account or accounts is taxed upon withdrawal or redemption";
(2)(b)(i) income not taxable while "non-resident, or not ordinarily resident as referred to in section 6(13)" is left
out; (2) foreign tax on it "shall be ignored" for the credit under rule 76; (3) the option covers "all the specified
accounts" and is made "in Form No. 40, which shall be furnished on or before the due date specified under section
263(1)(c)"; (4) on becoming non-resident again the option is "deemed to have never been exercised" and the income since
is taxable in the tax year before; (5) once made it applies to later years and "cannot be subsequently withdrawn".
Not sourced: the list of notified countries is not in the Act or Rules text. The site's break on section 158 and the
foreign tax credit page name the US, the UK and Canada; the page hedges this and asks the reader to check."""
import config as C
from tools.nri_tax import R26

VERIFIED = "2026-12-27"
SLUG = "foreign-retirement-account-relief"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 158, relief for a retirement benefit account "
       "maintained in a notified country (Gazette page 187)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026: rule 74 (option in Form 40), rule 76 (foreign tax credit)", R26)

CSS = ".fr-n{margin:6px 0 0;padding-inline-start:20px}"


def tools(ui):
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    form = (
        ui.fs("The account",
              sel("ctry", "Country where the account is", [("us", "United States (401(k), IRA)"), ("uk", "United Kingdom (pension)"),
                                                         ("ca", "Canada (RRSP and the like)"), ("other", "Another country")])
              + chk("opened", "I opened it while I was non-resident in India and resident in that country", on=True)
              + chk("wtax", "That country taxes it when I withdraw, not as it grows", on=True)
              + fld("acc", "Growth in the account this tax year", "Interest, dividends and gains inside it, in rupees", "3,00,000"))
        + ui.fs("You in India",
                seg("st", "Your status this tax year", [("ror", "Resident (ordinarily)"), ("rnor", "Resident but not ordinarily resident"),
                                                       ("nr", "Non-resident")])
                + seg("reg", "Tax regime", [("new", "New (the default)"), ("old", "Old")])
                + fld("oinc", "Your other income in India this year", "Salary after the standard deduction, interest, rent", "20,00,000"))
    )
    t = dict(
        slug=SLUG, group="nri", order=10, who=["nri"],
        name="Foreign retirement account relief",
        title=f"Foreign retirement account relief (section 158, old 89A), FY {C.TAX_YEAR}",
        blurb="Back in India with a 401(k), IRA or pension abroad? See the Indian tax on its yearly growth and whether "
              "you can defer it to the year you withdraw.",
        desc=f"Foreign retirement account relief for FY {C.TAX_YEAR}: Indian tax on a 401(k), IRA or pension after you "
             "return, section 158 (old 89A) and the Form 40 option.",
        keywords=["401k india tax", "ira india tax", "89a", "section 158", "form 10-ee", "form 40", "foreign pension india",
                  "returning nri 401k", "rrsp india tax", "uk pension india"],
        h1="Foreign retirement account relief",
        lede="Once you are an ordinary resident, India can tax the growth in your 401(k), IRA or pension account every "
             "year, while the other country taxes it only when you withdraw. Enter the account and your income to see "
             "what that costs and whether section 158 lets you wait.",
        form=form, script="t/foreign-retirement.js", css=CSS, layout="stack",
        example={"ctry": "us", "acc": "300000", "st": "ror", "oinc": "2000000"},
        empty="Enter the growth in the account this year to see the tax.",
        out_title="Your retirement account",
        assume=f"Tax year {C.TAX_YEAR}. The growth is the account's income for the year in rupees. No tax treaty is "
               "applied; the extra tax is worked out at your slab rates on top of your other income.",
        small="Information, not advice. The option can't be undone: check with a chartered accountant before you file Form 40.",
        sections=[
            ("Who can use it", ui.steps([
                ("A notified country", "Section 158 of the Income-tax Act, 2025 (old 89A) covers only accounts in countries "
                 "the Central Government notifies. The notification is not in the Act or the Rules; this site's notes "
                 "name the US, the UK and Canada. Check the current list before you rely on it."),
                ("Opened while you lived there", "You opened the account while non-resident in India and resident in that "
                 "country, it is for your retirement, and that country taxes it on withdrawal."),
                ("Now resident in India", "While you are non-resident or RNOR, India doesn't tax the foreign growth anyway; "
                 "the option matters from your first year as an ordinary resident."),
            ])),
            ("How the option works", ui.bullets([
                "File Form 40 by the due date of your return (section 263(1)(c)) for the first year you choose it "
                "(rule 74 of the Income-tax Rules, 2026).",
                "It covers all your accounts of this kind, applies to every later year and can't be withdrawn.",
                "The growth is then taxed in India in the tax year you withdraw and the other country taxes it, so the "
                "foreign tax credit can line up.",
                "If you become non-resident again, the option counts as never made: the growth since is taxed in the "
                "tax year before you leave.",
            ])),
        ],
        related=["foreign-retirement-accounts-89a", "rnor-status-on-return", "dtaa-relief-and-foreign-tax-credit"],
        next=[("returning-nri-planner", "Plan your first three years back"),
              ("rnor-calculator", "How long will you be RNOR?"),
              ("foreign-tax-credit-calculator", "Foreign tax credit when you withdraw"),
              ("resident-tax-residency-certificate-prep", "Payer abroad wants proof you are tax resident here?", "en")], # round-78 resident-tax-residency-certificate-prep
        sources=[ACT, RULES], verified=VERIFIED,
    )
    return [t]
