"""Salary not paid on time (round 105 H12, English only): the last day each month's pay was due, days late, what is owed, a letter in the
visitor's own words and where a claim goes. Script: static/t/salary-unpaid.js with t/eq-common.js (dates). Tests: tests/salary_unpaid.json.

Read on India Code, Code on Wages, 2019 as on 21 November 2025 (the copy tools/overtime_pay.py cites; PDF pages), read 28 December 2026:
  footnote, page 5: sections 1 to 41 and 43 to 66 in force from "21st day of November, 2025", S.O. 5322(E).
  17(1), page 12: "(i) daily basis, at the end of the shift; (ii) weekly basis, on the last working day of the week ... (iii) fortnightly
    basis, before the end of the second day after the end of the fortnight; (iv) monthly basis, before the expiry of the seventh day of the
    succeeding month". 17(2): removed, dismissed, retrenched, resigned or closure: "within two working days". 17(3): the government "may,
    provide any other time limit".
  2(k), page 6: "employee", "skilled, semi-skilled or unskilled, manual, operational, supervisory, managerial, administrative, technical or
    clerical work"; not an apprentice, nor "any member of the Armed Forces of the Union". 2(d), page 5: appropriate Government. 2(m).
  43, page 21: the proprietor company or firm "shall be responsible for such payment". 45(1), page 21: authorities to hear claims;
  45(2), page 22: compensation "may extend to ten times of the claim determined", "endeavour ... within a period of three months";
  45(4) who may apply; 45(6) "within a period of three years from the date on which claims ... arises". 54(1)(a), page 25: fine up to fifty
  thousand rupees. 59, page 27: burden "shall be on the employer". 60: contracting out "null and void".
NOT read: the Code on Wages (Central) Rules, 2026 and every state's rules (www.labour.gov.in and the e-Gazette not reachable), so no claim
form, fee or portal is named, and a state's own time limit under 17(3) is only warned about.
Income-tax Act, 2025, section 15(1)(a): "any salary due from an employer to an assessee in the tax year, whether paid or not"."""
from tools.overtime_pay import SRC_WAGES

SLUG = "salary-not-paid-on-time"
VERIFIED = "2026-12-28"
# Section 17, 45(6) and the commencement date, in one place for the page and the script.
RULE = {"start": "2025-11-21", "month": 7, "fort": 2, "left": 2, "claimMonths": 36}
S_IT = ("Income-tax Act, 2025 (Gazette): section 15(1)(a), salary is taxed when due", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

CSS = ("#trows dd{white-space:normal}.su-k[hidden]{display:none!important}.su-m{width:100%;font:inherit;min-height:17em}.su-l{margin:6px 0 0;padding-inline-start:20px}.su-l li{margin:4px 0}")


def tools(ui):
    fs, fld, sel, seg, date, t = ui.fs, ui.fld, ui.sel, ui.seg, ui.date, ui.tool
    form = (
        fs("Your job",
           sel("cyc", "How are you paid?", [("month", "Every month"), ("fort", "Every two weeks"), ("week", "Every week"), ("day", "Every day")])
           + seg("left", "Have you left this job?", [("no", "No"), ("yes", "Yes")])
           + '<div class="su-k" id="su-left">' + date("ld", "Your last working day", "The Code counts from the day you resign or are removed; most employers count from the last day") + "</div>")
        + ui.rep("pays", "Pay that is late", date("m_{i}", "Last day of the month or period you worked", "For October’s salary, enter 31 October")
                 + fld("a_{i}", "Amount still not paid, ₹", "Take-home pay. Part paid? Enter only what is left", "30,000"),
                 label="Pay", add="Add another month", least=1, most=12)
        + ui.opt("Who you work for",
                 sel("who", "What are you?", [("emp", "Employee, at any level"), ("app", "Apprentice"), ("free", "Freelancer or consultant"), ("army", "Member of the armed forces")])
                 + sel("sec", "Where do you work?", [("st", "A private firm, shop, school or other"), ("ce", "Bank, insurance, telecom, railway, airline, port, mine, oil field or central government company"), ("dk", "Not sure")],
                       "Decides which government’s labour office you go to"))
    )
    return [dict(
        slug=SLUG, group="salary", also=["money"], order=19, who=["salaried"],
        name="Salary not paid on time",
        blurb="Company not paying your salary? See the last day it was due, how late it is, what you are owed, a letter to send and where to go next.",
        keywords=["salary not paid", "company not paying salary", "salary delay", "late salary", "unpaid wages", "salary due date", "salary by 7th", "full and final not paid", "labour court salary", "labour complaint",
                  "salary nahi mili", "salary pending letter"],
        h1="Salary not paid on time: what the law says and what to do",
        title="Company not paying salary: due date and letter",
        desc="Company not paying your salary? See the last date the law allows, days late, the total owed, a letter to copy, and how to go to the labour authority.",
        lede="Monthly pay must reach you by the 7th of the next month. Enter what is unpaid to see how late it is, and get a letter you can send today.",
        form=form, script="t/salary-unpaid.js", scripts=["t/eq-common.js"], css=CSS, data=RULE,
        example={"cyc": "month", "left": "no", "m_1": "2026-10-31", "a_1": "30000", "m_2": "2026-11-30", "a_2": "30000", "who": "emp", "sec": "st"},
        empty="Enter the last day of the month you worked.",
        out_title="How late your pay is",
        next=[("full-and-final-settlement-calculator", "Left the job? Work out your full final settlement"),
              ("overtime-and-per-day-salary-calculator", "Pay cut for leave, or part of a month? Check the sum", "en"),
              ("leave-carry-forward-checker", "Unused leave? See what carries forward", "en"),  # round-114
              ("epf-passbook-reconciler", "Is your PF being paid in? Check month by month", "en"),
              ("missing-tds-chaser", "Tax cut from pay but not in Form 26AS?", "en"),
              ("job-loss-path", "How long will your savings last?", "en")],
        assume="Dates follow section 17 of the Code on Wages. For someone who has left, two working days are counted from the last working day: Saturdays and Sundays are skipped, other holidays are not. Your state may have set another time limit.",
        small="Information, not legal advice. TaxBachat is not a labour office and cannot say how a claim will end.",
        sections=[
            ("A worked example", "<p>Imran earns ₹30,000 a month. On 28 December 2026 his October and November pay have not come.</p>"
             + ui.table(["Pay for", "Last day to pay", "Days late"], [["October 2026", "7 November 2026", "51"], ["November 2026", "7 December 2026", "21"]])
             + "<p>He is owed ₹30,000 × 2 = <b>₹60,000</b>. He sends the letter by email and keeps a copy.</p>"),
            ("When pay is due", ui.table(["How you are paid", "Last moment to pay"], [
                ["Every month", "The 7th day of the next month"],
                ["Every two weeks", "The 2nd day after the two weeks end"],
                ["Every week", "The last working day of the week"],
                ["Every day", "The end of the shift"],
                ["You resigned, were removed, or the place closed", "Within 2 working days"]])
             + "<p>This is section 17 of the Code on Wages, 2019 (page 12). It has been in force since 21 November 2025. A government can set a different time limit, so check with your state’s labour office.</p>"),
            ("Who is covered", ui.bullets([
                "<b>Employees at every level.</b> The Code names manual, technical, clerical, supervisory, administrative and managerial work. We saw no salary limit in this rule.",
                "<b>Contract workers too.</b> If the contractor does not pay, section 43 makes the company or firm that owns the workplace responsible.",
                "<b>Not covered:</b> apprentices under the Apprentices Act and members of the armed forces. A freelancer who sends invoices is usually not an employee either.",
            ])),
            ("What to do, in order", ui.steps([
                ("Collect proof", "Offer letter, payslips, attendance, bank statement and any message about the delay. Do this before you lose your work login."),
                ("Write to the employer", "Use the letter in your result. Email is fine. A clear date and amount work better than an angry message."),
                ("Go to the labour office", "A Code authority hears wage claims. You, your registered trade union or a labour inspector (called an Inspector-cum-Facilitator) can apply. Ask the office for its form."),
                ("Do not wait too long", "The claim should be made within three years of the day it arose. A late claim needs a good reason."),
            ])),
            ("What the authority can do", ui.bullets([
                "It can order the unpaid wages. It <b>may</b> add compensation of up to ten times the claim. This is the most the law allows, not what people usually get.",
                "It should try to decide within three months. That is an aim, not a promise.",
                "If the employer still does not pay, the money can be recovered the way land tax arrears are.",
                "Once you claim non-payment, the employer has to prove it paid you (section 59).",
                "The employer can be fined up to ₹50,000. The fine does not go to you.",
            ])),
            ("Questions", ui.faq([
                ("The company says it has no money. Can it pay later?", "Section 17 makes no exception for a lack of money. You can agree to a payment date in writing, but a deal that gives up wages due under the Code has no effect (section 60)."),
                ("Do I get interest for the delay?", "We found no fixed daily interest in these sections. Compensation is for the authority to decide."),
                ("Can I stop going to work?", "That can be used against you, and may cost you pay for those days. Talk to the labour office or a lawyer first."),
                ("Is unpaid salary taxed?", "Salary is taxed in the year it falls due, even if it is not paid (section 15 of the Income-tax Act, 2025). If the company may never pay, ask a tax professional before you file."),
                ("The pay was due before 21 November 2025.", "An older law applied then. This page does not count those months; the labour office can."),
                ("What did you not check?", "We could not open the central rules of 2026 or any state’s rules under the Code. So we name no claim form, fee or website."),
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device; Start again clears it."),
            ])),
        ],
        sources=[SRC_WAGES, S_IT], verified=VERIFIED,
    )]
