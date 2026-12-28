"""Lock-in break tax checker: a house sold, a policy stopped, a deposit broken or a plan surrendered too early, and
what comes back: the deduction (or capital-gains exemption) added back, the extra tax in each regime, and the date it
would have been safe from. Script: static/t/lock-in-break.js. See _src/TOOLS.md.

Read on 2026-12-25 in the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025):
- section 123, Gazette page 159: the deduction for "the aggregate of the sums enumerated in Schedule XV", "subject to
  the conditions specified in that Schedule";
- Schedule XV, paragraph 4, Gazette page 565: the deductions in column B "shall not be allowable in the tax year in
  which the conditions specified in column C ... are fulfilled, and the aggregate amount of the deductions allowed thus
  far in the preceding tax year or tax years shall be deemed to be the income of the assessee and liable to tax in such
  tax year". Its Table:
    Sl. 1, life insurance premium: the contract is ended or lapses "(a) in case of any single premium policy, within two
      years after the date of commencement of insurance; or (b) in any other case, before premiums have been paid for
      two years";
    Sl. 2, the Unit-Linked Insurance Plan, 1971 (UTI) and the unit-linked insurance plan of LIC Mutual Fund: ended
      "before contributions in respect of such participation have been paid for five years";
    Sl. 3, payments for buying or building a house (paragraph 1(r)): the assessee "(a) transfers the house property
      before the expiry of five years from the end of the tax year in which possession of such property is obtained by
      him; or (b) receives back, whether by way of refund or otherwise, any sum specified in that clause";
    Sl. 4, equity shares or debentures of an eligible issue: sold "within a period of three years from the date of their
      acquisition", the date being the day the name is entered in the register of members or debenture-holders;
- Schedule XV, paragraph 5, Gazette pages 566 to 567: where the deduction was allowed,
    Sl. 1, Senior Citizen Savings Scheme and five year Post Office Time Deposit: an amount "withdrawn by the assessee,
      before the expiry of the period of five years from the date of its deposit" is income of the year of withdrawal,
      not including interest already included in total income of earlier years, nor an amount received by the nominee
      or legal heir on death (other than interest not taxed before);
    Sl. 2, an annuity plan of LIC or another insurer for pension (paragraph 1(x), old 80CCC): "An amount equal to the
      whole of the amount" received on surrender (in whole or in part) or as pension is income of that year;
- section 82(1)(i) and (ii), Gazette pages 126 to 127: for the new house bought with the exemption, "for computing
  capital gains arising from the transfer of the new asset within three years of its purchase or construction, the
  cost shall be" nil, or "reduced by the amount of the capital gains";
- section 86(7), Gazette page 131: "If the new asset is transferred within three years from the date of purchase or
  its construction, the capital gains not charged ... shall be charged as long-term capital gains of the tax year in
  which such new asset is transferred";
- section 2(101)(a), Gazette page twenty: a short-term capital asset is one "held by an assessee for not more than
  twenty-four months immediately preceding the date of its transfer" (land and buildings);
- section 202(2)(a)(xii), Gazette page 227: the new regime allows no deduction under Chapter VIII (section 123
  included), so these deductions were claimed only in old-regime years.
The Finance Act, 2026 (Gazette of India, 30 March 2026) was read for amendments: it amends section 2 (clauses (32) and
(40), its section 35) and section 202(2)(a)(iii), not Schedule XV, section 82, section 86, section 123 or section
2(101).
The periods (2, 3 and 5 years, 24 months) are rules of the Act, not Budget figures; they reach the script as page data
(RULES). The 12.5% long-term rate comes from static/tax.js (TB.tax.SPECIAL, ltcg112).
"""

from tools.rental import EFILE

VERIFIED = "2026-12-25"

# Years (or, for the paid-premium rules, years of premiums) before which leaving brings the tax back. Schedule XV,
# paragraphs 4 and 5; sections 82 and 86 for the new house; section 2(101)(a) for the 24 months.
RULES = dict(house=5, life1=2, life=2, ulip=5, shares=3, scss=5, potd=5, cg82=3, cg86=3, short=24)

ITEMS = [("house", "House bought with a home loan (principal or stamp duty claimed)"),
         ("life", "Life insurance policy, regular premiums"),
         ("life1", "Life insurance policy, single premium"),
         ("ulip", "ULIP of UTI (1971 plan) or LIC Mutual Fund"),
         ("shares", "Shares or debentures of an approved eligible issue"),
         ("scss", "Senior Citizens’ Savings Scheme deposit"),
         ("potd", "Five-year post office time deposit"),
         ("annuity", "Pension plan of LIC or another insurer (old 80CCC)"),
         ("cg82", "New house bought to save tax on a house sale (section 82)"),
         ("cg86", "New house bought to save tax on another sale (section 86)")]

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 123 (Gazette page 159), Schedule XV, paragraphs "
       "4 and 5, deductions taken back and receipts taxed (pages 565 to 567), section 82 (pages 126 to 127), section 86(7) "
       "(page 131), section 2(101) (page 20) and section 202(2), the new regime (page 227)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026 (Gazette of India, 30 March 2026), read for amendments to the Income-tax Act, 2025: it does not "
        "amend Schedule XV or sections 82, 86 and 123", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fld, seg, sel, fs, datef = ui.fld, ui.seg, ui.sel, ui.fs, ui.date
    form = (
        fs("What you sold, stopped or withdrew",
           sel("item", "What was it?", ITEMS, pick="house")
           + datef("start", "Start date", "House: the day you got possession. Policy, plan or deposit: the day it started. "
                   "Shares: the day your name was entered in the register. New house: the day you bought or finished building it.")
           + datef("end", "Date you sold, stopped or withdrew", "Leave it blank to see what happens if you do it today.")
           + fld("paid", "Years of premiums paid", "Life policy with regular premiums, or ULIP: how many years of premiums you have paid", "1"))
        + fs("The money",
             fld("claimed", "Deduction or exemption you claimed on it",
                 "House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. "
                 "New house: the capital gain you did not pay tax on.", "1,50,000")
             + fld("got", "Amount you received or withdrew", "Deposit or pension plan: what you got, interest included", "0")
             + fld("intx", "Interest already taxed in earlier years", "Deposit: interest you showed in earlier returns", "0")
             + seg("took", "Did you claim the deduction on what you put in?", [("yes", "Yes"), ("no", "No")],
                   "Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)"))
        + fs("Your other income that year",
             fld("salary", "Gross salary for the year", "", "12,00,000", p="salary")
             + fld("other", "Other income taxed at slab rates", "Interest, rent after its 30% deduction, business profit", "0")
             + fld("oded", "Deductions in the old regime", "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime", "0")
             + fld("age", "Your age on 31 March", "60 and 80 change the old regime", "40", p="age"))
    )
    return [dict(
        slug="lock-in-break-tax-checker",
        group="schemes", also=["money", "invest"], order=61,
        name="Lock-in break tax checker",
        title="Sold or surrendered early? Lock-in break tax checker (Schedule XV)",
        desc="Sold a house within 5 years, stopped a policy, broke an SCSS or post office deposit? See the deduction added "
             "back, the extra tax and the safe date.",
        blurb="Sold a house, stopped a policy or broke a deposit too early? See what is taxed back, the extra tax and the safe date.",
        keywords=["lock in break tax", "80c reversal", "sold house within 5 years 80c", "surrender policy within 2 years tax",
                  "scss premature withdrawal tax", "post office 5 year deposit early withdrawal tax", "ulip surrender 80c",
                  "80ccc pension plan surrender tax", "section 54 new house sold within 3 years", "54f new house sold",
                  "schedule xv", "deduction added back"],
        h1="Sold or surrendered early? What gets taxed back",
        lede="Some old-regime tax savers come with strings: sell the house, stop the policy or break the deposit too soon, and "
             "the deduction you took comes back as income. Pick what you did, enter the dates and the amounts, and see what "
             "is added back, the extra tax in each regime and the date it would have been safe from.",
        form=form,
        script="t/lock-in-break.js", data=dict(r=RULES),
        example={"item": "house", "start": "2023-06-15", "end": "2026-10-01", "claimed": "300000", "salary": "1500000"},
        empty="Pick what you sold, stopped or withdrew, and enter its start date.",
        out_title="What is taxed back",
        related=["home-loan-principal-and-stamp-duty", "life-insurance-premium", "senior-citizens-savings-scheme",
                 "pension-plans-from-insurers", "section-54-new-house", "section-54f-house-from-any-asset", "section-80c"],
        next=[("lock-in-tracker", "When each tax saver unlocks"), ("home-loan-tax-calculator", "Home loan tax benefit"),
              ("scss-maturity-choices", "SCSS maturing? Your choices and dates", "en"),  # round-108
              ("scss-calculator", "SCSS interest and tax")],
        assume="The deduction or exemption comes back as income of the tax year in which you sold, stopped or withdrew "
               "(Schedule XV, paragraphs 4 and 5; sections 82 and 86). The extra tax is your tax for that year with and "
               "without it, rebate, surcharge and cess included.",
        sections=[
            ("The rules, item by item", ui.table(["What", "Taken back if", "What comes back"], [
                ["House (principal, stamp duty)", "Sold before five years from the end of the tax year you got possession",
                 "Every deduction claimed on it so far"],
                ["Life insurance policy", "Single premium: stopped within two years of the start. Others: stopped before "
                 "premiums for two years are paid", "Every deduction claimed on it so far"],
                ["ULIP of UTI or LIC Mutual Fund", "Stopped before contributions for five years are paid",
                 "Every deduction claimed on it so far"],
                ["Shares or debentures of an approved eligible issue", "Sold within three years of the day you got them",
                 "Every deduction claimed on them so far"],
                ["SCSS, five-year post office deposit", "Money withdrawn before five years from the deposit",
                 "The amount withdrawn, less interest already taxed"],
                ["Pension plan of LIC or another insurer", "Any surrender, and every pension paid",
                 "The whole amount received"],
                ["New house under section 82 or 86", "Sold within three years of buying or building it",
                 "The capital gain you did not pay tax on"],
            ])),
            ("How it is worked out", ui.steps([
                ("The year", "What comes back is income of the tax year you sold, stopped or withdrew, not of the years you "
                 "claimed the deduction (Schedule XV, paragraph 4, of the Income-tax Act, 2025)."),
                ("The safe date", "For a house, five full tax years after the year of possession, so from 1 April. For the "
                 "others, the same day two, three or five years after the start. A policy or ULIP with regular premiums is "
                 "safe once premiums for two (or five) years are paid."),
                ("The extra tax", "Your tax for the year is worked out with and without the amount, in each regime. A gain on "
                 "a new house held over 24 months is long-term, taxed at the long-term rate; held 24 months or less, it is "
                 "taxed at slab rates."),
            ])),
            ("What to check", ui.bullets([
                "These deductions are allowed only in the old regime (section 202(2) of the Income-tax Act, 2025). If you "
                "never claimed one, nothing comes back.",
                "The Act makes the amount income of the year you broke the lock-in. It does not say the new regime leaves it "
                "out, so both regimes are shown; this point is not settled on this site.",
                "A ULIP from an insurance company is a life insurance policy in Schedule XV, so the two-year rule is the one "
                "its text points to. The five-year rule names only the UTI and LIC Mutual Fund plans. Check with your insurer "
                "or a tax professional.",
                "Home-loan interest (section 22) is not taken back by a sale; only the section 123 (old 80C) part is.",
                "For a tax year before 2026-27, the same rules were in the Income-tax Act, 1961 (sections 80C, 80CCC, 54 and 54F).",
                f"See all your lock-in dates in the {ui.tool('lock-in-tracker', 'lock-in tracker')}.",
            ])),
            ("Questions", ui.faq([
                ("I sold the flat on the safe date itself. Is it safe?", "This page counts that day as safe. The Act says "
                 "“before the expiry”, and how the last day is counted can be argued, so a day later removes the doubt."),
                ("My SCSS matured after five years. Is anything taxed back?", "No. Only a withdrawal before five years from "
                 "the deposit is taxed this way. The interest is taxed each year as usual."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA26, EFILE],
        verified=VERIFIED,
    )]
