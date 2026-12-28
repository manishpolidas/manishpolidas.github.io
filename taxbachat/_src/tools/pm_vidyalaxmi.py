"""PM-Vidyalaxmi and CSIS: may the government pay part of an education loan's interest (round 109 H30, English only).
Script: static/t/pm-vidyalaxmi.js. Tests: tests/pm_vidyalaxmi.json. CSS prefix: pvl-. Near it: education-loan-emi-calculator.

Opened on www.pib.gov.in, 28 December 2026:
A. PRID 2290972 (29 July 2026; the same text is the explainer NoteId 159363):
  "students admitted on their own merit to designated QHEIs ... Currently, 1,425 QHEIs ... Management quota, NRI quota, etc. admissions will not get this benefit."
  "Loans up to 7.5 lakhs are provided 75% credit guarantee by Government of India"; "There is no cut-off on highest amount of education loan"; "students from all income categories"
  "interest subvention of 3% on loans up to 10 lakhs is awarded during the moratorium period (course period plus one year) to those meritorious students whose family's
   annual income is less than 8,00,000." Elsewhere on the same page: "up to 8 lakhs". So exactly 8 lakh is "ask".
  "more than 10 lakhs, interest subvention is provided for the disbursed total principal amount of the loan up to 10 lakhs only."
  "Student availing any other Central/State Government Scholarship or any other interest subvention scheme or Fee reimbursement shall not be eligible ... under CSIS or PM-Vidyalaxmi."
  "In a year, a maximum of one lakh students shall be eligible for 3% ... No such limit is for CSIS beneficiaries."
  CSIS: "technical/ professional courses from approved NAAC accredited HEIs/ NBA accredited courses and whose annual family income is up to 4.5 lakhs ... 100% interest
   subvention during moratorium period for education loan up to 10 lakhs."
  "available only once for undergraduate, postgraduate, or integrated courses"; "must not discontinue the course midway"; "From the second year onwards ... satisfactory academic performance"
  "capped at the individual bank's ... (EBLR) + 0.5%"; "repayment period ... up to 15 years"; "Indian campuses of foreign education institutions, foreign campuses of Indian
   education institutions and foreign education institutions are not covered"
B. PRID 2290079 (27 July 2026): portal "operational since 25th February 2025, on which students can apply for the education loan as well as interest subvention"; loans sanctioned to 21 July 2026.
C. PRID 2071131 (6 November 2024, Cabinet): "Preference will be given to students who are from government institutions and have opted for technical/ professional courses"; 2024-25 to 2030-31.
D. PRID 2273676 (16 June 2026): a parliamentary committee suggests changes to the income limit. A suggestion, not a rule.
NOT opened (network): pmvidyalaxmi.co.in and the scheme guidelines. So the page has no list of institutions, no list of papers and no last date, and says so."""

SLUG = "pm-vidyalaxmi-checker"
VERIFIED = "2026-12-28"
RULE = dict(inc=800000, full=450000, cap=1000000, rate=3, guar=750000, gpc=75, slots="one lakh", inst="1,425", over=15)
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
SRC = [
    ("PM Vidyalaxmi Scheme: Promoting Educational Inclusion in India, 29 July 2026 (PIB)", PIB + "2290972"),
    ("PM-Vidyalaxmi Portal for Higher Education Loans, 27 July 2026 (PIB)", PIB + "2290079"),
    ("Cabinet approves PM-Vidyalaxmi scheme, 6 November 2024 (PIB)", PIB + "2071131"),
]
CSS = (".pvl-l{margin:6px 0 0;padding-inline-start:20px}.pvl-l li{margin:4px 0}"
       ".tt.pvl-t th,.tt.pvl-t td{text-align:start;white-space:normal}")


def tools(ui):
    fs, fld, sel, chk, opt, inr, R = ui.fs, ui.fld, ui.sel, ui.chk, ui.opt, ui.inr, RULE
    form = (
        fs("The course and your family",
           sel("inst", "Is the college on the PM-Vidyalaxmi list?", [("pick", "Choose"), ("yes", "Yes"), ("no", "No"), ("ns", "Not sure"), ("abroad", "It is abroad, or a foreign university’s campus")],
               "Ask the college, or look on the scheme portal")
           + sel("seat", "How did you get the seat?", [("merit", "On merit, such as an entrance exam"), ("quota", "Management or NRI quota")])
           + fld("faminc", "Family income a year", "Parents and family together, all sources", "6,00,000"))
        + fs("The loan",
             fld("ploan", "Education loan you need", "Total for the whole course", "8,00,000")
             + sel("yrs", "Length of the course", [(str(i), f"{i} year{'s' if i > 1 else ''}") for i in range(1, 7)], pick="4"))
        + fs("Tick what applies",
             chk("tech", "It is a technical or professional course", "Such as engineering, medicine, nursing, law or management")
             + chk("aid", "I get another government scholarship, fee refund or interest subsidy")
             + chk("used", "I have used this interest help or guarantee before")))
    ex = 800000
    return [dict(
        slug=SLUG, group="money", also=["family"], order=47, who=["parent"],
        name="PM-Vidyalaxmi loan help checker",
        title="PM-Vidyalaxmi: who gets the interest subsidy?",
        blurb="Taking an education loan? See if the government may pay part of the interest, about how much, and what to ask the bank.",
        desc="Taking an education loan for college? Check if PM-Vidyalaxmi or CSIS may pay part of the interest, about how much it is worth, and what to ask the bank.",
        keywords=["pm vidyalaxmi", "pm vidyalaxmi eligibility", "pm vidya lakshmi", "education loan interest subsidy", "csis education loan", "education loan without collateral",
                  "3 percent interest subvention education loan", "education loan subsidy income limit", "government education loan", "padhai loan subsidy"],
        h1="Can the government pay part of my education loan interest?",
        lede=f"Maybe. Under PM-Vidyalaxmi it can pay {R['rate']} points of the interest while you study, if the family earns less than {inr(R['inc'])} a year and the college is on the list. Check your case here.",
        form=form, script="t/pm-vidyalaxmi.js", css=CSS, data=RULE, layout="stack",
        example={"inst": "yes", "seat": "merit", "faminc": "600000", "ploan": str(ex), "yrs": "4"},
        empty="Choose whether the college is on the list, and enter the family income.",
        out_title="What you may get",
        next=[("education-loan-emi-calculator", "What you will owe, and the EMI after the course", "en"),
              ("education-loan-80e-calculator", "Tax saved on the interest you pay"),
              ("education-cost-planner", "Plan the full cost of college")],
        assume=f"The loan is paid out in equal parts at the start of each course year. The help is simple interest at {R['rate']}% on what has been paid out, up to {inr(R['cap'])}, for the course and one more year.",
        small="Information, not advice. TaxBachat is not a government site and is not connected with the scheme or any bank. The bank and the scheme authority decide.",
        sections=[
            ("A worked example", f"<p>Asha’s family earns {inr(600000)} a year. She has a merit seat in a 4-year course at a listed college, and needs {inr(ex)}.</p>" + ui.bullets([
                f"The bank pays {inr(200000)} at the start of each year. So the loan stands at 2, 4, 6 and 8 lakh rupees, and stays at 8 lakh for one more year.",
                f"{R['rate']}% on these comes to 6,000 + 12,000 + 18,000 + 24,000 + 24,000 = <b>{inr(84000)}</b> over 5 years.",
                "She still owes the loan, and the rest of the interest.",
                f"The help is not sure: only {R['slots']} students get it each year."])),
            ("Three kinds of help", ui.table(["Help", "Who may get it", "What it is"], [
                ["Loan with no security and no guarantor", "Merit seat at a listed college, any family income", f"The rate is capped at the bank’s outside-linked rate (EBLR) plus 0.5%. Up to {R['over']} years to repay, after the course and one more year"],
                [f"{R['rate']}% interest help (PM-Vidyalaxmi)", f"The same, and family income below {inr(R['inc'])}", f"On up to {inr(R['cap'])} of the loan, for the course and one more year"],
                ["Full interest help (CSIS)", f"Technical or professional course at an approved, accredited college, and family income up to {inr(R['full'])}", f"All the interest on up to {inr(R['cap'])}, for the same time"],
            ], "pvl-t") + f"<p>The government also gives the <b>bank</b> a {R['gpc']}% guarantee on loans up to {inr(R['guar'])}. That makes the bank more willing to lend. It does not lower what you owe.</p>"),
            ("Which colleges count?", f"<p>{R['inst']} colleges were on the list in July 2026. It is remade from the government’s college rankings (NIRF), so it can change. It has:</p>" + ui.bullets([
                "colleges in the top 100 of a ranking, private ones too",
                "state government colleges in the top 200",
                "all other colleges run by the central government"]) + "<p>We do not keep a copy. Ask the college, or look on the portal, before you pay a fee.</p>"),
            ("When and how to apply", ui.bullets([
                "Apply for the loan on the scheme’s portal as soon as you have the admission letter. Type the address pmvidyalaxmi.co.in yourself.",
                "After the loan is approved and paid out, apply for the interest help on the same portal. It is a separate request.",
                "The help goes into a digital wallet, and from there to your loan account.",
                "We found no last date in the notes we read. Check the portal, and do not wait: places are limited each year."])),
            ("Papers to keep ready", "<p>The notes we read do not list the papers. Banks usually ask for these, so ask yours for its own list:</p>" + ui.bullets([
                "the admission letter, and the exam rank or merit proof",
                "the fee sheet for all years, with hostel and laptop costs",
                "mark sheets",
                "proof of the family’s income. Ask which certificate the portal takes, and who must sign it"])),
            ("Questions", ui.faq([
                ("We earn more than the limit. Is there any use?", f"Yes. The loan without security is open to every income. Only the interest help stops at {inr(R['inc'])}."),
                ("Can the help stop midway?", "Yes. You must stay in the course, and do well enough from the second year on. If you drop out or are sent out, it ends."),
                (f"I need more than {inr(R['cap'])}.", f"You can still ask: the scheme has no upper limit on the loan. The interest help is worked out on {inr(R['cap'])} only."),
                ("Can I get it again for a master’s degree?", "No. The interest help and the guarantee are given once: for a bachelor’s, a master’s or a joined course."),
                ("Will the income limit go up?", "A committee of Parliament suggested changes in June 2026. We found no order that changes it."),
                ("Is anything I type sent anywhere?", "No. It stays in your browser. This page never asks for an ID, phone or account number."),
            ])),
            ("What we read, and what to confirm", "<p>We read the government’s press notes listed below. We could not open the scheme’s portal or its full guidelines. "
             "<b>Confirm the college, the income proof and any last date on the portal or with the bank.</b></p>"),
        ],
        sources=SRC, verified=VERIFIED,
    )]
