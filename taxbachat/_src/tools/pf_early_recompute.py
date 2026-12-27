"""Early PF withdrawal, year-wise recomputation (round 74, English only): PF taken out before five years of service, and
the tax of each year worked out again as if the fund had never been recognised. Script:
static/t/pf-early-recompute.js. Tests: tests/pf_early_recompute.json. The TDS and a rough one-year estimate stay on
epf-withdrawal-tax-calculator.

Read on 2026-12-27 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 2(91) (page 19): "recognised provident fund" "includes a provident fund established under a scheme framed
    under the Employees' Provident Funds and Miscellaneous Provisions Act, 1952".
  - section 191 (page 214): where the accumulated balance "is included in his total income, owing to the provisions of
    paragraph 8 of Part A of Schedule XI not being applicable, the Assessing Officer shall calculate the total of the
    various sums of tax as per the provisions of paragraph 9 thereof".
  - Schedule XI Part A paragraph 8(1) (page 550): the balance is excluded "(a) if the employee has rendered continuous
    service with his employer for five years or more; or (b) even if, the employee has not served continuously, the
    service was terminated due to–– (i) the employee's ill-health; or (ii) by the contraction or closure of the
    employer's business; or (iii) other cause beyond the control of the employee; (c) if, on the cessation of his
    employment, the employee obtains employment with any other employer, to the extent the accumulated balance due and
    becoming payable to him is transferred to his individual account in any recognised provident fund maintained by such
    other employer; or (d) the entire balance standing to the employee's credit is transferred to his account under a
    pension scheme referred to in section 124 and notified by the Central Government."
  - paragraph 8(2) (page 550): service with earlier employers counts where their fund's balance was transferred in.
  - paragraph 9 (pages 550 to 551): "(a) ... the total of the various sums of tax which would have been payable by the
    employee in respect of his total income for each of the years concerned if the fund had not been a recognised
    provident fund; and (b) the amount by which such total exceeds the total of all sums paid by or on behalf of such
    employee by way of tax for such years shall be payable by the employee in addition to any other tax".
  - section 18(1)(c)(ii) (page 40): profits in lieu of salary include a payment "from a provident or other fund, to the
    extent to which it does not consist of contributions by the assessee or interest on such contributions".
  - section 392(6)(a) and (7) (pages 397 to 398): TDS on the payout.
  Finance Act, 2026 (egazette 271439, fa26/fact.html): no amendment of Schedule XI Part A or section 191 found.
Not settled by the text, hedged on the page: paragraph 9 does not say how each year's income is rebuilt. Reading 1 (the
headline) adds back the deduction claimed on own contributions, and adds the employer's contributions and all interest,
in the year each was credited. Reading 2 keeps the employer's share and its interest for the year of payment (section
18(1)(c)(ii)). Both are shown. New-regime slabs before 2023-24 are not in static/tax.js, so such a year is left out and
the page says so."""

import config as C

SLUG = "pf-early-withdrawal-recompute"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: Schedule XI Part A paragraphs 8 and 9 (Gazette pages 550 to 551); section 191 (page 214); "
       "section 2(91), recognised provident fund (page 19); section 18(1)(c)(ii), payment from a provident fund "
       "(page 40); section 392(6) and (7), TDS (pages 397 to 398)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: no amendment of Schedule XI Part A or section 191 found",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".pfr .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"

# Newest first; the script reads the same list. Under five years of service can touch six tax years.
YEARS = ["2026-27", "2025-26", "2024-25", "2023-24", "2022-23", "2021-22"]


def tools(ui):
    fs, seg, fld, opt = ui.fs, ui.seg, ui.fld, ui.opt

    def year(k):
        now = k == 0
        inner = (fld(f"inc{k}", "Total income" + (" without the PF money" if now else " in that year’s return"),
                     "After the standard deduction and deductions", "0")
                 + seg(f"rg{k}", "Tax regime", [("new", "New"), ("old", "Old")], p="regime" if now else None)
                 + fld(f"ded{k}", "Your PF contributions you claimed as a deduction",
                       "Section 123 (old 80C), old regime only. 0 in the new regime", "0")
                 + fld(f"er{k}", "Employer’s PF contributions", "Not the pension part. Leave out anything already taxed as salary", "0")
                 + fld(f"ie{k}", "Interest on your own contributions", "From the passbook. Leave out interest already taxed", "0")
                 + fld(f"ir{k}", "Interest on the employer’s contributions", "From the passbook", "0"))
        if not now:
            inner += fld(f"tax{k}", "Tax paid for that year", "TDS, advance and self-assessment tax, less any refund. "
                         "Blank: the page works it out from the income above", "")
        return inner

    form = ('<div class="pfr">'
            + fs("Your service and the withdrawal",
                 fld("yrs", "Years of continuous service", "Count earlier jobs whose PF was moved into this account", "3", dec=True)
                 + seg("why", "Why did the job end?", [("job", "Resignation, job change or other"),
                                                      ("health", "My ill-health"),
                                                      ("close", "The employer’s business shrank or closed"),
                                                      ("other", "Another cause beyond my control")])
                 + seg("move", "What happened to the PF balance?", [("out", "I took it out"),
                                                                  ("pf", "All moved to a new employer’s recognised PF"),
                                                                  ("nps", "All moved to a notified pension scheme (section 124)")],
                       "Moved only part to a new employer’s PF? Pick “I took it out” and type only the part you took out")
                 + fld("age", "Your age on 31 March 2027", "Matters only for old-regime years", "30", p="age"))
            + fs(f"{YEARS[0]}, the year of the withdrawal", year(0))
            + fs(YEARS[1], year(1))
            + "".join(opt(YEARS[k], year(k), "If you had PF that year") for k in range(2, len(YEARS)))
            + "</div>")
    ex = {"yrs": "3", "why": "job", "move": "out", "age": "30",
          "inc0": "1400000", "rg0": "new", "er0": "60000", "ie0": "5000", "ir0": "5000",
          "inc1": "1300000", "rg1": "new", "er1": "60000", "ie1": "4000", "ir1": "4000",
          "inc2": "900000", "rg2": "old", "ded2": "60000", "er2": "60000", "ie2": "2000", "ir2": "2000"}
    return [dict(
        slug=SLUG,
        group="salary", also=["schemes"], order=73, who=["salaried"],
        name="Early PF withdrawal: year-wise tax",
        blurb="Took out your PF before five years? Work out each year’s tax again as if the fund had never been "
              "recognised, or see which exception keeps it tax-free.",
        keywords=["pf withdrawal before 5 years", "early pf withdrawal tax", "epf unrecognised fund", "80c reversal pf",
                  "schedule xi paragraph 9", "section 191", "pf withdrawal recompute tax", "epf premature withdrawal"],
        h1="PF taken out before five years: the tax, year by year",
        title=f"PF withdrawal before 5 years: year-wise tax, FY {C.TAX_YEAR}",
        desc=f"PF withdrawn before five years in FY {C.TAX_YEAR}? Recompute each year’s tax as if the fund were "
             "unrecognised, and check the exceptions.",
        lede="When PF is taken out before five years of service and no exception applies, the Act has each past year’s tax "
             "worked out again as if the fund had never been recognised. Enter each year from your returns and PF passbook "
             "to see the extra tax.",
        form=form,
        script="t/pf-early-recompute.js",
        data={"years": YEARS},
        css=CSS,
        layout="stack",
        example=ex,
        empty="Enter your years of service and each year’s income and PF figures to see the extra tax.",
        out_title="Extra tax on the withdrawal",
        next=[("epf-withdrawal-tax-calculator", "TDS on the withdrawal, and how to avoid it"),
              ("epf-passbook-reconciler", "Check the contributions and interest in your passbook", "en"),
              ("pf-withdrawal-eligibility-checker", "How much PF you can take out now", "en"),  # round-85
              ("tax-by-year-comparison", "The same income under each year’s rates"),
              ("tax-by-year-comparison", "The same income under each year’s rates"),
              ("eps-pension-calculator", "The pension part of your PF: monthly or lump sum", "en")],  # round-85 eps-pension-calculator
        related=["epf-withdrawal-after-five-years", "epf-and-vpf"],
        assume=f"Information, not advice. A resident who took the PF out in {C.TAX_YEAR}, with income taxed at slab rates "
               "only. Tax includes surcharge and cess, from this site’s rates for each year. The Act does not spell out how "
               "each year’s income is rebuilt, so the page shows two readings; the assessing officer’s figure can differ.",
        sections=[
            ("When the withdrawal stays tax-free", ui.table(["Exception", "What it needs", "Schedule XI Part A"], [
                ["Five years", "Five years or more of continuous service. Service with earlier employers counts if their PF "
                 "was moved into this account", "Paragraph 8(1)(a) and 8(2)"],
                ["Forced exit", "The job ended because of your ill-health, the contraction or closure of the employer’s "
                 "business, or another cause beyond your control", "Paragraph 8(1)(b)"],
                ["Moved to a new job", "The balance goes to your account in the new employer’s recognised PF. Only the part "
                 "moved is covered", "Paragraph 8(1)(c)"],
                ["Moved to a pension scheme", "The entire balance goes to your account in a notified scheme under section 124",
                 "Paragraph 8(1)(d)"],
            ])),
            ("How the page works it out", ui.steps([
                ("Each year as filed", "Tax on the income in that year’s return, or the tax paid if you type it."),
                ("Each year again", "The deduction claimed on your own contributions is taken back, and the employer’s "
                 "contributions and the year’s interest are added."),
                ("The extra", "Paragraph 9(b) compares the two totals over all the years, not year by year. The excess is "
                 "payable for the year the balance became payable."),
                ("The other reading", "A payment from a provident fund, other than your own contributions and their "
                 "interest, is salary when it is due or received (section 18(1)(c)(ii)). So the employer’s share may "
                 "belong wholly to the year of withdrawal. The page shows that total too."),
            ])),
            ("Questions", ui.faq([
                ("Are my own contributions taxed again?", "Only what you claimed as a deduction. In a new-regime year you "
                 "claimed none, so there is nothing to take back."),
                ("Does TDS settle it?", "No. TDS on the payout is a credit against your tax. See the "
                 + ui.tool("epf-withdrawal-tax-calculator", "EPF withdrawal tax calculator") + " for the TDS."),
                ("What about years before 2023-24?", "This site has old-regime rates for them, but not the new-regime slabs "
                 "of 2021-22 and 2022-23. A new-regime year from then is left out, and the result says so."),
                ("Is my data sent anywhere?", "No. The working runs in your browser; Start again clears what you typed."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department, the EPFO or any official body. Check the figure with a "
              "chartered accountant before you file.",
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
