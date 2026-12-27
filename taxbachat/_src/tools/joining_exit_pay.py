"""Joining and exit payment head checker: is a joining bonus, a non-compete payment, compensation on the job ending or
another payment from an employer before joining or after leaving "profits in lieu of salary" under section 18(1) of
the Income-tax Act, 2025 (taxed under "Salaries"), and which payments section 18(2) leaves out. Gives a rough tax
estimate and points to the relief pages. English only (owner, 26 Dec 2026). Script: static/t/joining-exit-pay.js.
Tests: tests/joining_exit_pay.json.

Read on 2026-12-27 in the Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620):
  section 16(f) (page 37): "salary" includes "profits in lieu of, or in addition to, any salary or wages".
  section 18(1) (pages 40 and 41): ""profits in lieu of salary" includes,— (a) the amount of any compensation due to,
    or received by, an assessee from his employer or former employer at or in connection with the— (i) termination of
    his employment; or (ii) modification of the terms and conditions relating thereto; (b) any amount due to, or
    received, whether in lump sum or otherwise, by any assessee from any person— (i) before his joining any employment
    with that person; or (ii) after cessation of his employment with that person; (c) any payment due to or received by
    an assessee— (i) from an employer or a former employer; or (ii) from a provident or other fund, to the extent to
    which it does not consist of contributions by the assessee or interest on such contributions; or (iii) any sum
    received under a Keyman insurance policy ..."
  section 18(2) (page 41): "The payment referred in sub-section (1)(c) shall not include any payment referred to in––
    (a) Schedule II (Table: Sl. No. 3); (b) Schedule II (Table: Sl. No. 4); (c) Schedule II (Table: Sl. No. 8); and
    (d) Schedule III (Table: Sl. No. 11)."
  Schedule II Sl. No. 3 (page 500): "Any payment from a provident fund to which the Provident Funds Act, 1925 ...
    applies, or from any other provident fund set up by the Central Government"; Sl. No. 4 (page 500): "The
    accumulated balance due and becoming payable to an employee participating in a recognised provident fund";
    Sl. No. 8 (page 501): "Any payment from an approved superannuation fund" (conditions (a) to (e)).
  Schedule III Sl. No. 11 (page 506): "Any special allowance from employer" granted to meet rent for residential
    accommodation (house rent allowance), within prescribed limits.
  section 19(1) Table Sl. No. 10 (page 43): compensation received by a workman at the time of his retrenchment, up to
    a limit; Sl. No. 12 (page 43): amount received on voluntary retirement or termination under a scheme.
  section 26(2)(h)(i) (pages 49 and 50): business income includes any sum received "under an agreement for not
    carrying out any activity in relation to any business or profession", not being (A) a sum for transfer of the
    right to carry on any business or profession which is chargeable under the head "Capital gains".
  section 157(1)(c) (page 186): relief where the higher rate is due to "a payment in the nature of "profits in lieu of
    salary" under section 18(1)".
  Finance Act, 2026 (egazette 271439): no amendment of sections 16, 18, 26 or 157 found in the enacted text.
  Income-tax Rules, 2026, rule 73(1) Table Sl. No. 4 (compensation on termination after 3 years' service with 3 years
    of the term unexpired) and rule 73(2) ("In case of any other receipts, the Board may ... allow such relief as it
    deems fit").
Our readings, hedged on the page: (a) a non-compete sum from someone you never worked for (a buyer of your business or
shares) is read under section 26(2)(h)(i) or capital gains, not section 18; (b) a joining bonus you must pay back if
you leave early is not dealt with here; (c) the tax estimate is the plain slab tax on the payment at the margin, with
cess, and ignores the section 19 limits; (d) payment from a fund made of your own contributions and interest is not
"profits in lieu" by section 18(1)(c)(ii), but how that part is taxed is not worked out here.
"""

VERIFIED = "2026-12-27"
SLUG = "joining-and-exit-payment-head-checker"

ACT = ("Income-tax Act, 2025: sections 16(f) (page 37), 18 (pages 40 and 41), 19(1) Table Sl. No. 10 and 12 (page 43), "
       "26(2)(h) (pages 49 and 50), 157 (page 186); Schedule II Sl. No. 3, 4 and 8 (pages 500 and 501); Schedule III Sl. No. 11 (page 506)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: no amendment of sections 18 or 157 found",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, rule 73: relief under section 157(1) (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = (".jxp .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"
       ".jxp-r{margin:6px 0;padding-inline-start:22px}.jxp-r li{margin:6px 0}")


def tools(ui):
    fs, seg, fld, sel = ui.fs, ui.seg, ui.fld, ui.sel
    Y = ui.TAX_YEAR
    form = ('<div class="jxp">'
            + fs("The payment",
                 sel("kind", "What is it?", [("", "Choose the payment"),
                                             ("join", "Joining or sign-on bonus"),
                                             ("noncomp", "Non-compete payment (not to work for a rival)"),
                                             ("term", "Compensation because the job ended"),
                                             ("modif", "Compensation for a change in the terms of the job"),
                                             ("exit", "Other payment after leaving (ex gratia, settlement)"),
                                             ("fund", "Payment from a provident or superannuation fund")])
                 + seg("payer", "Who pays it?", [("emp", "Someone I work, worked or will work for"),
                                                 ("other", "Someone I never worked for")])
                 + seg("when", "When is it paid?", [("before", "Before I join"), ("during", "While I work there"),
                                                    ("after", "After I left")])
                 + sel("fund", "Which fund? (fund payments only)", [("", "Not a fund payment"),
                                                                     ("spf", "Statutory or Central Government provident fund"),
                                                                     ("rpf", "Recognised provident fund, accumulated balance"),
                                                                     ("saf", "Approved superannuation fund"),
                                                                     ("own", "Only my own contributions and their interest"),
                                                                     ("oth", "Another fund, employer's part")])
                 + fld("amt", "Amount", "What you receive in " + Y, "5,00,000"))
            + fs("For the tax estimate",
                 fld("inc", "Your other total income this year", "After the standard deduction and deductions", "15,00,000")
                 + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("age", f"Your age on 31 March {int(Y[:4]) + 1}", "", "35", p="age"))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="salary", order=46, who=["salaried", "govt"],
        name="Joining and exit payment head checker",
        blurb="Joining bonus, non-compete or payment on leaving: is it \"profits in lieu of salary\" under section 18, "
              "what is left out, a tax estimate and the relief page.",
        keywords=["joining bonus tax", "sign on bonus tax", "non compete payment tax", "profits in lieu of salary",
                  "section 18", "termination compensation tax", "ex gratia after resignation", "severance pay tax",
                  "notice pay received", "golden handshake tax"],
        h1="Joining bonus, non-compete and exit payments: salary or not?",
        title=f"Joining bonus, non-compete or exit payment: salary or not? FY {Y} checker",
        desc=f"Is a joining bonus, non-compete or exit payment taxed as salary in FY {Y}? Check section 18, the "
             "exclusions and a tax estimate.",
        lede="Money paid by an employer before you join, when the job ends or after you leave is often taxed as "
             "salary even though it is not pay for work. Section 18 calls it \"profits in lieu of salary\". Pick the "
             "payment, who pays it and when, to see how it is treated and roughly what it costs in tax.",
        form=form,
        script="t/joining-exit-pay.js",
        layout="stack",
        example={"kind": "join", "payer": "emp", "when": "before", "amt": "500000", "inc": "1500000", "regime": "new", "age": "35"},
        empty="Choose the payment, who pays it and when to see how it is taxed.",
        out_title="How it is taxed",
        next=[("first-job-path", "Your first job? What to do, month by month", "en"),  # round-90
              ("advance-salary-relief-calculator", "Salary paid in advance: relief calculator", "en"),
              ("retirement-lumpsum-relief-calculator", "Relief on compensation, gratuity or commuted pension", "en"),
              ("income-heads-finder", "Which head is each of your incomes under?")],
        related=["relief-for-salary-arrears"],
        assume="Information, not advice. Reads section 18 of the Income-tax Act, 2025 as enacted (no change by the Finance "
               "Act, 2026 found). The tax estimate is the extra slab tax with 4% cess when the payment is added to your "
               "other income; it ignores the section 19 limits for retrenchment and voluntary retirement, surcharge "
               "relief details and any relief under section 157.",
        css=CSS,
        sections=[
            ("What section 18 counts as profits in lieu of salary", ui.table(["Payment", "Where in section 18(1)", "Head"], [
                ["Compensation from the employer or former employer when the job ends, or when its terms change", "(a)", "Salaries"],
                ["Any amount from a person before you join that person's employment (joining or sign-on bonus)", "(b)(i)", "Salaries"],
                ["Any amount from a person after your employment with that person ends (non-compete, ex gratia, settlement)", "(b)(ii)", "Salaries"],
                ["Any other payment from an employer or former employer", "(c)(i)", "Salaries"],
                ["Payment from a provident or other fund, except your own contributions and their interest", "(c)(ii)", "Salaries"],
                ["A sum under a Keyman insurance policy", "(c)(iii)", "Salaries"],
            ])),
            ("What is left out", ui.bullets([
                "Section 18(2): payments in Schedule II Sl. No. 3 (statutory or Central Government provident fund), Sl. No. 4 "
                "(accumulated balance of a recognised provident fund) and Sl. No. 8 (approved superannuation fund, on the "
                "conditions there), and Schedule III Sl. No. 11 (house rent allowance) are not counted under section 18(1)(c).",
                "From a fund, the part that is your own contributions and the interest on them is outside section 18(1)(c)(ii).",
                "A non-compete sum from someone you never worked for is not under section 18. For a business or profession it is "
                "business income under section 26(2)(h)(i), unless it is for transferring the right to carry on the business, "
                "which is capital gains.",
                "Retrenchment compensation and voluntary retirement payments stay salary, but section 19(1) Table Sl. No. 10 and "
                "12 (old 10(10B) and 10(10C)) take part of them off, up to the limits there.",
            ])),
            ("Relief when it bunches into one year", "<p>Section 157(1)(c) (old section 89) allows relief where a payment of "
             "profits in lieu of salary under section 18(1) pushes the year into a higher rate. Rule 73 gives a formula only for "
             "compensation on termination after at least three years of service with three years of the term left: see the "
             + ui.tool("retirement-lumpsum-relief-calculator", "retirement lump sum relief calculator") + ". For other "
             "receipts, rule 73(2) says the Board may allow such relief as it deems fit. Salary paid early has its own page: "
             "the " + ui.tool("advance-salary-relief-calculator", "advance salary relief calculator") + ".</p>"),
            ("Questions", ui.faq([
                ("Is a joining bonus salary?", "Yes, if paid by the person whose job you are joining: section 18(1)(b)(i) "
                 "counts any amount received from a person before joining employment with that person."),
                ("What if I have to pay the joining bonus back?", "Section 18 does not deal with a refund. This page does not "
                 "work it out; ask your employer how it shows in Form 16 and check with a chartered accountant."),
                ("Is a non-compete fee from my former employer salary?", "Yes: an amount received after your employment with "
                 "that person ends is under section 18(1)(b)(ii)."),
                ("Does the employer deduct tax?", "Payments taxed under Salaries are usually part of the employer's tax "
                 "deduction on salary; a payment after you have left may be shown separately. Check your Form 16 and Annual "
                 "Information Statement."),
                ("Is my data sent anywhere?", "No. The check runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA, RULES],
        verified=VERIFIED,
    )]
