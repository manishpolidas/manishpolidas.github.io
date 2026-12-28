"""Education loan: what is owed when EMIs start, the EMI, and what paying the interest during the course saves (round 92 E28, English only).
Script: static/t/edu-loan-emi.js (loan-lib.js for the EMI). Tests: tests/education_loan_emi.json. Field prefix: el (no underscore in row fields).

Arithmetic on the visitor's own loan terms; no rate, limit or length of wait is filled in as a rule. Read on 27 December 2026:
  PIB, Ministry of Finance, 1 July 2019 (PRID=1576502): "Simple interest for loan is calculated from the date of disbursement of loan upto the end of
    moratorium period i.e. course period plus one year ... At the start of repayment period, the interest accrued is clubbed with principal & EMI is
    calculated accordingly. The servicing of interest during study period and the moratorium period till repayment commences is optional for students."
    and "1% interest concession if interest is serviced during the study period and subsequent moratorium period" in the banks' association model scheme.
  RBI, 28 April 2001 (NotificationUser.aspx?Id=369), the model scheme: interest "to be debited quarterly/ half yearly on simple basis during the Repayment
    holiday/ Moratorium period"; "The accrued interest during the repayment holiday period to be added to the principal".
  RBI RTI log (FS_RTI_Diclosure_Logs.aspx?fn=2754): the scheme "has since been modified by IBA from time to time"; "implementing bank will have the
    discretion to make changes"; the latest is the Model Education Loan Scheme, 2022.
Not read: the 2022 scheme (iba.org.in), any lender's terms, and what finance companies do. So how interest is counted is a choice on the page."""

SLUG = "education-loan-emi-calculator"
VERIFIED = "2026-12-27"

PIB = ("Press Information Bureau, Ministry of Finance: interest on education loans, 1 July 2019", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1576502")
RBI01 = ("Reserve Bank of India: Educational Loan Scheme, 28 April 2001 (the first model scheme)", "https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=369")
RTI = ("Reserve Bank of India: answers under the Right to Information Act on education loans", "https://www.rbi.org.in/scripts/FS_RTI_Diclosure_Logs.aspx?fn=2754")


def tools(ui):
    fs, fld, sel, date = ui.fs, ui.fld, ui.sel, ui.date
    form = (ui.rep("el_pays", "Money the lender paid out",
                   fld("elA_{i}", "Amount paid", "To the college or to you", "2,00,000") + date("elD_{i}", "Date paid"),
                   label="Payment", add="Add another payment", least=2, most=16,
                   note="One row for each time the lender paid. Leave a row blank if you do not need it.")
            + fs("The loan",
                 fld("el_rate", "Interest rate a year, %", "On your sanction letter", "10", dec=True)
                 + date("el_end", "Date the course ends")
                 + fld("el_wait", "Months to wait after the course", "Before EMIs begin. Enter 0 for none", "12")
                 + fld("el_yrs", "Years to repay", "Counted after the wait", "7", dec=True)
                 + sel("el_mode", "How is interest counted before EMIs begin?", [
                     ("ns", "I am not sure"), ("simple", "Simple: only on the money borrowed"),
                     ("month", "Added to the loan every month"), ("quarter", "Added to the loan every 3 months")],
                     "Ask the lender. They do not all do the same"))
            + ui.opt("Paying a little during the course",
                     fld("el_pay", "What you could pay each month", "Leave blank to see the effect of paying all the interest", "2,000")))
    return [dict(
        slug=SLUG, group="money", also=["family"], order=33,
        name="Education loan EMI after the course",
        title="Education loan EMI after the course: calculator",
        blurb="See what you will owe when your course ends and EMIs begin, the EMI, and what you save by paying the interest while you study.",
        keywords=["education loan emi", "student loan emi", "education loan emi after course", "moratorium interest", "study loan interest", "education loan calculator",
                  "simple interest education loan", "pay interest during course", "padhai ka loan emi", "repayment holiday"],
        h1="Education loan: your EMI after the course",
        desc="Education loan EMI after your course: what you will owe when EMIs begin, simple or added interest, the EMI, and the saving from paying interest early.",
        lede="An education loan grows while you study, even if nobody asks you to pay. Enter what the lender has paid out and your loan terms. You see what you will owe when "
             "EMIs begin, the EMI, and what you save by paying the interest early. Nothing leaves your browser.",
        form=form, script="t/edu-loan-emi.js", scripts=["t/eq-common.js", "t/loan-lib.js"], layout="stack",
        example={"elA_1": "200000", "elD_1": "2025-07-01", "elA_2": "200000", "elD_2": "2026-07-01", "el_rate": "10", "el_end": "2027-07-01", "el_wait": "12", "el_yrs": "7",
                 "el_mode": "simple"},
        empty="Enter each amount the lender paid out, with its date.",
        out_title="Your loan when EMIs begin",
        next=[("education-loan-80e-calculator", "Tax saved on the interest you pay"),
              ("pm-vidyalaxmi-checker", "Can the government pay part of the interest?", "en"),  # round-109
              ("personal-loan-true-cost-calculator", "Fees and insurance too? See the true cost of the loan"),
              ("loan-prepayment-charge-checker", "Paying the loan off early? Check the charge", "en"),
              ("debt-payoff-planner", "Several loans? See which to clear first", "en")],
        assume="The rate stays the same. Interest runs by the day, over a 365-day year, from each date the lender paid. The first EMI is due a month after the wait ends and is rounded "
               "up to the next rupee. Fees, insurance and any interest subsidy are left out.",
        small="Information, not advice. Not linked to any lender. Your lender’s own statement decides what you owe.",
        sections=[
            ("Simple, or added to the loan?", "<p><b>Simple</b> means interest is charged only on the money you borrowed. The unpaid interest waits on the side and joins the loan once, when EMIs begin.</p>"
             "<p><b>Added to the loan</b> means the unpaid interest joins the loan every month or every 3 months. From then on you pay interest on that interest too. So you owe more.</p>"
             "<p>In 2019 the government said banks count simple interest until the end of the wait. The model plan it describes comes from the banks’ association. The Reserve Bank says each bank can "
             "change it, and we have not checked any lender’s terms or the plan’s 2022 version. Your loan agreement is what counts, so ask your lender: “Is unpaid interest added to my loan before EMIs begin? How often?”</p>"),
            ("A worked example", "<p>Asha’s bank paid her college ₹2,00,000 on 1 July 2025 and ₹2,00,000 on 1 July 2026, at 10% simple interest. Her course ends on 1 July 2027 and EMIs begin after "
             "12 more months.</p>" + ui.bullets([
                 "By 1 July 2028 the first payment has earned the bank ₹60,055 of interest and the second ₹40,055.",
                 "So she borrowed ₹4,00,000 but owes <b>₹5,00,110</b>.",
                 "Over 7 years her EMI is <b>₹8,303</b>.",
                 "If she had paid the interest as it came, she would owe only ₹4,00,000 and her EMI would be ₹6,641.",
             ])),
            ("Before you decide", ui.bullets([
                "Ask if paying the interest while you study gets you a lower rate. The model plan offered 1% off for this. Your lender may not.",
                "Ask if you qualify for an interest subsidy. If the government pays your interest during the course, this page shows too much.",
                "Can’t pay all the interest? Part of it helps too. Enter what you can spare.",
                "Keep some savings for emergencies before you pay early.",
            ])),
            ("Questions", ui.faq([
                ("Must I pay anything during the course?", "Often not, but it depends on your agreement. The government’s 2019 note says paying the interest in this time is the student’s choice."),
                ("When do EMIs begin?", "Your sanction letter says. Some loans begin sooner if you get a job. If yours does, enter a shorter wait."),
                ("Why is the last payment smaller?", "The EMI is rounded up to a full rupee. So the last payment only clears what is left."),
                ("Is anything I type sent anywhere?", "No. The sums run in your browser."),
            ])),
        ],
        sources=[PIB, RBI01, RTI], verified=VERIFIED,
    )]
