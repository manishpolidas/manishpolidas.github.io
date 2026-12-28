"""Pension scheme exit tax checker (round 73, English only): NPS closure at retirement, early exit, a nominee's or a
parent's claim on death, a Unified Pension Scheme exit and a partial withdrawal: which part is exempt, which part is
taxed, and the annuity the money buys.
Script: static/t/nps-exit.js. Tests: tests/nps_exit.json. CSS prefix: ne-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 124(6) (page 160): the amount in the account "in respect of which a deduction has been allowed together
    with the amount accrued thereon, received by the assessee or his nominee ... (a) on account of closure or his
    opting out of the pension scheme ... or (b) as pension received from the annuity plan purchased or taken on
    such closure or opting out" is "deemed to be the income of the individual or his nominee".
  - Section 124(7): "The amount received by the nominee, on the death of the assessee ... shall not be deemed to be
    the income of the nominee"; 124(8): a parent, guardian or nominee of a minor on closure "due to the death of
    the minor"; 124(9): not deemed received "if such amount is used for purchasing an annuity plan in the same tax
    year"; 124(11), (12) (pages 160 to 161): Unified Pension Scheme, amounts moved "to pool corpus from individual
    corpus" are not deemed received.
  - Schedule II, Table Sl. No. 6 (page 500): a payment from the National Pension System Trust "on closure of account
    of the assessee or on his opting out" that "does not exceed 60% of the total amount payable at the time of such
    closure or his opting out"; Sl. No. 15 (page 502): a Unified Pension Scheme payment at superannuation or
    voluntary retirement that "does not exceed 60% of the Individual corpus"; Sl. No. 16 (page 502): the "lump sum
    amount" of a Unified Pension Scheme subscriber, nil.
  - Schedule III, Table Sl. No. 4 (page 504): a partial withdrawal; "exclusion shall not exceed 25% of the amount of
    contributions made by him".
Finance Act, 2026 does not amend section 124 or Schedule II; its Schedule III amendment (new Sl. No. 38A) is not
about NPS.
Not in the Act, so hedged on the page: how much PFRDA lets you take in cash at each exit (this page takes what you
enter); the head of income for the taxed part; whether part of the corpus came from contributions for which no
deduction was allowed (section 124(6) speaks of those that were; this page taxes the whole taxable part); the tax
worked out at your own slab with the site's tax engine."""

SLUG = "pension-scheme-exit-tax-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 124(6) to (12), NPS and "
       "Unified Pension Scheme payouts (Gazette pages 160 to 161); Schedule II, Table Sl. Nos. 6, 15 and 16 (pages 500 "
       "to 502); Schedule III, Table Sl. No. 4, partial withdrawal (page 504) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

CSS = ".ne-l{margin:6px 0 0;padding-inline-start:20px}.ne-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, sel, chk = ui.fs, ui.fld, ui.seg, ui.sel, ui.chk
    form = (
        fs("The exit",
           sel("ev", "What is happening", [
               ("exit", "Closing NPS at retirement (60 or superannuation)"),
               ("early", "Leaving NPS early, before 60 (or before 15 years, outside government)"),
               ("nominee", "A nominee or heir claiming on the subscriber's death"),
               ("minor", "Parent or guardian: a minor's account closed on the child's death"),
               ("ups", "Unified Pension Scheme: retirement or voluntary retirement"),
               ("partial", "A partial withdrawal while still in NPS")], pick="exit")
           + fld("corp", "Total amount payable on closure", "The whole corpus at exit; for the Unified Pension "
                 "Scheme, the individual corpus", "50,00,000")
           + fld("lump", "Taken in cash", "The lump sum, or the partial withdrawal", "30,00,000")
           + fld("ann", "Used to buy an annuity", "Blank: the rest of the corpus")
           + chk("later", "The annuity is bought in a later tax year", "If bought in the same tax year, that money is not "
                 "counted as received (section 124(9))"))
        + ui.opt("Unified Pension Scheme or partial withdrawal",
                 fld("upsl", "Unified Pension Scheme lump sum amount", "The separate lump sum under the scheme's "
                     "notification, para 2(vi)")
                 + fld("own", "Your own contributions so far", "For a partial withdrawal: not your employer's"))
        + ui.opt("The tax on it",
                 fld("pen", "Pension from the annuity, a year", "Taxed as income each year", "2,40,000")
                 + fld("ti", "Your other taxable income this year", "To work out the extra tax", "6,00,000")
                 + seg("rg", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                 + sel("age", "Your age", [("30", "Under 60"), ("60", "60 to 79"), ("80", "80 or over")], pick="60")))
    return [dict(
        slug=SLUG,
        group="schemes", order=58,
        name="Pension scheme exit tax checker",
        title=f"NPS exit tax checker: lump sum, early exit, nominee, FY {ui.TAX_YEAR}",
        blurb="NPS at retirement, an early exit, a nominee's claim or a Unified Pension Scheme exit: what is tax-free, "
              "what is taxed and the annuity.",
        keywords=["nps exit tax", "nps withdrawal tax", "nps early exit", "nps nominee tax", "nps closure",
                  "unified pension scheme tax", "ups lump sum", "nps partial withdrawal", "annuity purchase nps",
                  "section 124", "80ccd(5)", "10(12a)", "10(12b)"],
        h1="Pension scheme exit tax checker",
        desc=f"Pension scheme exit tax checker, FY {ui.TAX_YEAR}: NPS tax-free and taxed parts on closure, early "
             "exit, a nominee's claim or a UPS exit.",
        lede="Leaving NPS at retirement, leaving early, claiming a family member's account or retiring under the "
             "Unified Pension Scheme: enter what is paid out and how much buys an annuity to see the tax-free part, "
             "the taxed part and the tax. Nothing leaves your browser.",
        form=form, script="t/nps-exit.js", css=CSS, layout="stack",
        example={"ev": "exit", "corp": "5000000", "lump": "3000000", "pen": "240000",
                 "ti": "600000", "rg": "new", "age": "60"},
        empty="Choose what is happening and enter the amount payable on closure to see what is taxed.",
        out_title="Tax-free and taxed parts",
        related=["nps-lump-sum-at-60", "nps-paid-to-nominee-on-death", "nps-partial-withdrawal"],
        next=[("nps-calculator", "Still saving? NPS deduction and your pot"),
              ("employer-pf-nps-excess-calculator", "Employer PF and NPS above the yearly limit: the taxed excess", "en"),
              ("senior-citizen-tax-calculator", "Retired? Tax on your pension and interest"),
              # ---- BEGIN round-75 ups-retirement-payout-checker, nps-partial-withdrawal-tax-checker
              ("ups-retirement-payout-checker", "Retiring under the Unified Pension Scheme? The full working", "en"),
              ("nps-partial-withdrawal-tax-checker", "More than one partial withdrawal? Track the 25% limit", "en")],
              # ---- END round-75 ups-retirement-payout-checker, nps-partial-withdrawal-tax-checker
        assume=f"Tax year {ui.TAX_YEAR}, a resident individual. The cash and annuity split is what you enter; PFRDA's "
               "rules decide what you may take. The tax is at your own slab with surcharge and cess, worked out with "
               "the site's tax engine.",
        sections=[
            ("How it works", ui.steps([
                ("What is counted as income", "What you receive from NPS when you close the account or opt out, and "
                 "the pension from the annuity it buys, is your income (section 124(6)). Money used to buy the "
                 "annuity in the same tax year is not counted as received (section 124(9))."),
                ("The tax-free part at exit", "Cash up to 60% of the total amount payable at closure or opting out is "
                 "exempt, at retirement or before it (Schedule II, Sl. No. 6). Cash above that is taxed."),
                ("On a death", "What a nominee receives on the subscriber's death is not the nominee's income "
                 "(section 124(7)); so is what a parent, guardian or nominee receives when a minor's account is "
                 "closed on the child's death (section 124(8))."),
                ("Unified Pension Scheme", "At superannuation or voluntary retirement, cash up to 60% of the "
                 "individual corpus is exempt (Schedule II, Sl. No. 15) and the scheme's lump sum amount is exempt in "
                 "full (Sl. No. 16). Money moved to the pool corpus is not counted as received (section 124(12))."),
                ("A partial withdrawal", "Exempt up to 25% of your own contributions (Schedule III, Sl. No. 4)."),
            ])),
            ("Check before you exit", ui.bullets([
                "How much PFRDA lets you take in cash, and how much must buy an annuity: the rules changed recently "
                "and differ for early exits and small corpuses. This page takes the split you enter.",
                "Whether every contribution got a deduction: section 124(6) taxes amounts for which a deduction was "
                "allowed; this page taxes the whole taxable part. Ask your adviser if part never got a deduction.",
                "The annuity pension is taxed each year at your slab; the insurer may deduct TDS.",
            ])),
            ("Questions", ui.faq([
                ("Is an early exit taxed more?", "The tax rule is the same: cash up to 60% of the total is exempt. "
                 "What changes is how much PFRDA lets you take in cash."),
                ("Does the nominee pay tax on the annuity pension?", "Yes. The lump sum on death is not their income, "
                 "but a pension from an annuity is taxed as the income of whoever receives it."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department, PFRDA or any official body.",
        sources=[ACT], verified=VERIFIED,
    )]
