"""Taxable PF interest, year by year (round 74, English only): the taxable contribution account of rule 277 from
2021-22, its interest each year and the tax. epf-calculator projects forward from today with an assumed pay rise and no
opening taxable balance; this one takes what was actually paid in each year, each year's rate, an opening taxable
balance and a withdrawal. Script: static/t/pf-taxable-interest.js. Tests: tests/pf_taxable_interest.json.

Read on 27 December 2026:
  - Income-tax Act, 2025 (egazette 265620), Schedule II Table Sl. Nos. 3 and 4 (page 500), column C: "The income by way
    of interest accrued during the tax year shall not be eligible for exclusion from total income where,–– (i) it is
    attributable to contribution (including aggregate thereof) made by that person on or after the 1st April, 2021; and
    (ii) such contribution exceeds–– (A) ₹ 5,00,000 in a financial year in such fund where no contribution is made by
    the employer of such person; or (B) ₹ 2,50,000 in other cases". The limits are schemes_retire.EPF thr2 and thr.
  - Income-tax Rules, 2026, rule 277 (old rule 9D): (1) "Taxable interest ... shall be computed as the interest accrued
    in the taxable contribution account during the tax year"; (3)(b) that account is contributions "in excess of the
    threshold limit" and "interest accrued on sub-clause (i), as reduced by the withdrawal, if any, from such account".
Finance Act, 2026: no change to these entries found.
Our readings, hedged on the page: (a) equal monthly contributions, each earning from the next month, the excess counted
once the running total passes the limit; (b) a withdrawal taken off at the year end; (c) the interest is income from
other sources at slab rates; (d) the user types each year's rate (the site holds only the latest declared one)."""
import config as C
from tools.schemes_retire import EPF

SLUG = "pf-taxable-interest-calculator"
VERIFIED = "2026-12-27"
FIRST = 2021  # rule 277(2): separate accounts from tax year 2021-2022
YEARS = [f"{y}-{(y + 1) % 100:02d}" for y in range(FIRST, int(C.TAX_YEAR[:4]) + 1)]

ACT = ("Income-tax Act, 2025: Schedule II Table Sl. Nos. 3 and 4, provident fund interest that is not exempt (Gazette page 500)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026, rule 277: taxable and non-taxable contribution accounts (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")


def tools(ui):
    fs, fld, seg, sel = ui.fs, ui.fld, ui.seg, ui.sel
    rate, rfor = EPF["rate"], EPF["rate_for"]
    yrs = "".join(fld("c" + y[2:4], f"You put in, {y}", "Your own PF and VPF" if i == 0 else "", "3,60,000")
                  + fld("r" + y[2:4], f"Interest rate, {y}, %", "Blank: the one rate above" if i == 0 else "", str(rate), dec=True)
                  for i, y in enumerate(YEARS))
    form = (
        fs("Your fund",
           seg("noer", "Does your employer put money in too?", [("no", "Yes"), ("yes", "No")],
               "With no employer money, as in GPF, your limit is higher")
           + fld("rt", "One interest rate for every year, %", f"EPFO declared {rate}% for {rfor}; type a year's own rate below if it "
                 "differed", str(rate), dec=True))
        + fs("Your own contributions each year", yrs)
        + ui.opt("Already have a taxable balance, or took money out?",
                 fld("op", "Opening taxable balance", "The taxable account in your PF statement; earlier years are then left out", "1,11,031")
                 + sel("oy", "On 1 April of", [(y, y[:4]) for y in YEARS[1:]], pick=YEARS[-1])
                 + fld("wd", "Taken out of the taxable account", "Only the part your fund took from it", "0")
                 + sel("wy", "In tax year", [(y, y) for y in YEARS], pick=YEARS[-1]))
        + ui.opt("The tax on it",
                 fld("ti", "Your taxable income without this interest", "For the tax year picked at the top of the site", "20,00,000")
                 + seg("rg", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("age", "Your age", "", "35", p="age")))
    return [dict(
        slug=SLUG,
        group="schemes", also=["salary"], order=13, who=["salaried", "govt", "highearner"],
        name="Taxable PF interest calculator",
        title=f"Taxable PF interest above ₹2.5 lakh: calculator, FY {C.TAX_YEAR}",
        blurb="VPF or PF of your own above ₹2.5 lakh a year (₹5 lakh with no employer share): the taxable interest, year by year.",
        keywords=["vpf taxable interest", "pf interest above 2.5 lakh", "taxable contribution account", "rule 9d", "rule 277",
                  "gpf interest above 5 lakh", "epf taxable interest calculator", "vpf tax"],
        h1="Taxable PF and VPF interest, year by year",
        desc=f"Taxable PF interest calculator, FY {C.TAX_YEAR}: interest on your own PF and VPF above ₹2.5 lakh a year (₹5 lakh "
             "with no employer share), year by year.",
        lede="When your own PF and VPF go above ₹2.5 lakh in a year (₹5 lakh if your employer puts nothing in), the interest "
             "on the extra is taxed every year after that too. Enter what you put in each year to see it build up. "
             "Nothing leaves your browser.",
        form=form, script="t/pf-taxable-interest.js", layout="stack",
        data=dict(years=YEARS, thr=EPF["thr"], thr2=EPF["thr2"]),
        example={"noer": "no", "rt": str(rate), "c24": "300000", "c25": "360000", "c26": "360000",
                 "ti": "2000000", "rg": "new", "age": "35"},
        empty="Enter your own PF and VPF contributions for at least one year.",
        out_title="Your taxable PF interest",
        related=["epf-and-vpf", "general-provident-fund-gpf"],
        next=[("recognised-pf-excess-salary-checker", "Employer PF above 12%, or PF trust interest above the notified rate", "en"),
              ("epf-passbook-reconciler", "Is your PF reaching the passbook? Reconcile it", "en"),
              ("epf-calculator", "Project your EPF to retirement"),
              ("eps-pension-calculator", "Your monthly PF pension", "en")],  # round-85 eps-pension-calculator
        assume="Information, not advice. Contributions are taken as equal monthly amounts, each earning from the next month; "
               "your fund uses the actual months, so its figure can differ a little. A withdrawal is taken off at the year "
               "end. The extra tax is at your slab, with surcharge and cess.",
        sections=[
            ("How it works", ui.steps([
                ("Two accounts", "From 2021-22 your PF is split in two. Everything up to 31 March 2021, and each year's "
                 "contributions within the limit, sit in the non-taxable account."),
                ("The taxable account", "Your contributions above the limit go here, and so does the interest on them. Its "
                 "interest is taxed each year (rule 277, old rule 9D)."),
                ("It keeps going", "Dropping back under the limit stops new money going in, but the balance already there "
                 "keeps earning taxable interest until it is withdrawn."),
                ("The limit", "₹2.5 lakh of your own money a year, or ₹5 lakh in a fund your employer puts nothing into, "
                 "such as GPF."),
            ])),
            ("Check your figures", ui.bullets([
                "Count only your own share: the compulsory PF and any VPF. Leave out the employer's.",
                "Your PF statement should show the taxable and non-taxable parts separately. Go by it if it differs.",
                "A year's EPF rate is declared after the year ends, so the current year is an estimate.",
                "Tax may already have been deducted on this interest. Check your Annual Information Statement.",
            ])),
            ("Questions", ui.faq([
                ("Is only the interest taxed, or the extra contribution too?", "Only the interest. The contribution came out "
                 "of your salary, which was already taxed."),
                ("Does the regime matter?", "The limit is the same in both. Your slab, and so the tax, can differ."),
                ("Is it still worth putting in VPF?", "That depends on your slab: the interest on the extra earns the same "
                 "rate, less tax. Compare that with your other choices."),
                ("Is anything I type sent anywhere?", "No. The working runs in your browser; Start again clears it."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
