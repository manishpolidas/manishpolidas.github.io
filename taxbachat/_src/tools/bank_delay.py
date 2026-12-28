"""Two RBI delay clocks (round 89): loan papers not returned (30 days, ₹5,000 a day) and a credit report error not fixed
(30 days, ₹100 a day). Script for both: static/t/bank-delay.js, after static/t/eq-common.js (TB.eq dates).
Names typed are not saved, linked or shared. No account number is asked for.

Read at www.rbi.org.in on 27 December 2026.
PAPERS: Commercial Banks – Responsible Business Conduct Directions, 2025 (id 13140, updated to 1 October 2026):
  354 "release all the original movable / immovable property documents and remove charges registered with any registry within a
  period of 30 days after full repayment / settlement of the loan account"; 358 "where the delay is attributable to the bank, it
  shall compensate the borrower at the rate of ₹5,000 for each day of delay"; 359 lost or damaged: "after a total period of 60 days";
  360 "falls due on or after December 1, 2023". Same rule read in the Directions for small finance banks (13108), local area
  banks (13063), RRBs (13039), urban (13013) and rural (12987) co-operative banks, and NBFCs including HFCs (12942, paras 35-41).
  Before 28 November 2025: circular of 13 September 2023 (Id 12535), same figures. It also covered asset reconstruction
  companies; the rule was not found in their current Directions (12930). "Personal loans": annex to the circular of
  4 January 2018 (Id 11199), loans to individuals, business loans left out.
CREDIT: Credit Information Companies Directions, 2025 (12926), para 41, and Commercial Banks – Credit Information Reporting
  Directions, 2025 (13154), para 35, both updated to 1 July 2026; the same clause in the ones for other lenders. "₹100 per calendar
  day in case their complaint is not resolved within a period of thirty calendar days from the date of the initial filing". RBI's own
  illustration: filed 1 January, last day 31 January, so day 1 is the day after filing. Before 28 November 2025: circular of
  26 October 2023 (Id 12554), in effect six months from its date.
Ombudsman times and who is covered: RBI's FAQ on the 2026 Scheme, questions 13, 16 and 17."""

import re

VERIFIED = "2026-12-27"
PAPERS = "loan-closure-document-delay"
CREDIT = "credit-report-error-compensation"
MD = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id="
NT = "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id="
OMB = ("RBI: questions on the Integrated Ombudsman Scheme, 2026 (PDF), questions 13, 16 and 17",
       "https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/RBIOS01072026.pdf")
WAIT, WINDOW = 30, 90   # RBI Ombudsman: days for the lender to reply, then days to go to the Ombudsman
NEWLAW = "2025-11-28"   # the consolidated Directions replaced the circulars

# perDay, days to return the papers, days when they are lost, first due date the rule covers
P = dict(page=PAPERS, perDay=5000, days=30, lost=60, start="2023-12-01", now=NEWLAW, wait=WAIT, window=WINDOW)
# perDay, days to settle the complaint, the lender's part of them, first complaint date we work out
R = dict(page=CREDIT, perDay=100, days=30, lender=21, start="2024-04-26", now=NEWLAW, wait=WAIT, window=WINDOW)

# id, the choice in the form, the sentence in the letter
ERRORS = [
    ("notmine", "A loan or card that is not mine", "The report shows a loan or card that I never took."),
    ("open", "A loan I closed still shows as open", "The report shows a loan as open, but I have repaid and closed it."),
    ("late", "A late payment that did not happen", "The report shows a late or missed payment, but I paid on time."),
    ("amount", "The amount owed is wrong", "The report shows a wrong amount owed."),
    ("twice", "The same loan is shown twice", "The report shows the same loan twice."),
    ("person", "Wrong name, PAN, address or date of birth", "The report has wrong personal details."),
    ("score", "Only my score looks too low", ""),
]
R["errors"] = {e[0]: e[2] for e in ERRORS}
CSS = ".bd-m{width:100%;font:inherit;min-height:15em}"


def _priv(h):
    return re.sub(r"<input\b", "<input data-nosave data-noshare", h)


def _names(ui, who):
    return ui.opt("Names for your letter", _priv(ui.fld("bank", who, "", "", kind="text") + ui.fld("me", "Your name", "", "", kind="text"))
                  + '<p class="small">These stay on this page only. They are not saved. Write the loan number in yourself, after you copy the letter.</p>')


def _papers(ui):
    sel, datef, fs, opt, t = ui.sel, ui.date, ui.fs, ui.opt, ui.tool
    form = (
        fs("Your loan",
           datef("paid", "Date the loan was fully paid", "The day the last rupee was paid, or the settlement was completed")
           + datef("back", "Date you got the papers back", "Blank: not yet")
           + sel("len", "Who gave the loan?", [("bank", "Bank"), ("coop", "Co-operative bank"), ("nbfc", "Finance company (NBFC)"),
                                               ("hfc", "Housing finance company"), ("other", "Someone else")], pick="bank")
           + sel("use", "What was it for?", [("own", "Home, vehicle, education, gold or other personal use"), ("biz", "Business")], pick="own"))
        + opt("Lost papers, a charge not removed, or a complaint made",
              sel("lost", "Has the lender lost or damaged the papers?", [("no", "No"), ("yes", "Yes, all or some")], pick="no")
              + sel("ch", "Has the lender’s charge been removed?", [("na", "Not sure, or there was none"), ("no", "Not yet"), ("yes", "Yes")],
                    "The charge is the entry in a public register that shows the lender’s claim on your property", pick="na")
              + datef("chd", "Date the charge was removed", "Only if you chose Yes")
              + sel("why", "Whose delay was it?", [("them", "The lender’s, or no reason given"), ("me", "Mine: I was called and did not go")], pick="them")
              + datef("cd", "Date you complained to the lender", "To see when you can go to the RBI Ombudsman")
              + datef("rp", "Date of the lender’s last reply", "Blank: no reply")
              + ui.fld("got", "Compensation already paid to you", "", "0"))
        + _names(ui, "Lender’s name")
    )
    return dict(
        slug=PAPERS, group="money", order=51,
        name="Loan closed but property papers not returned: compensation calculator",
        blurb="Loan paid off and the papers still not back? See the last day, the ₹5,000 a day due after it, and a letter to send.",
        desc="Loan paid but the bank has not returned your property papers? See the 30-day last date, the ₹5,000 a day that may be due after it, "
             "and a letter you can copy.",
        keywords=["loan closed property papers not returned", "original documents after home loan closure", "5000 per day compensation bank", "title deed not returned",
                  "bank lost property papers", "loan khatam kagaz nahi mile", "noc after loan closure", "charge removal cersai", "sale deed bank delay"],
        h1="Loan paid, but the papers have not come back?",
        lede="RBI gives a lender 30 days to return your original papers after a personal loan is fully paid. If the delay is the lender’s, it owes you "
             "₹5,000 for each day after that. Enter your dates to see the amount and a letter you can copy.",
        form=form, script="t/bank-delay.js", scripts=("t/eq-common.js",), data=P, layout="stack", css=CSS,
        example={"paid": "2026-10-01", "back": "2026-11-10", "len": "bank", "use": "own"},
        empty="Enter the date the loan was fully paid.",
        out_title="What is due to you",
        small="Information, not advice. Not connected with the RBI or any lender. The lender may say the delay was not its fault, so treat the amount as a claim, not a promise.",
        next=[("bank-complaint-escalation", "The bank will not fix it? Your next step", "en"),
              ("gold-loan-release-checker", "Gold not returned after a gold loan? What is due", "en"),  # round-95
              (CREDIT, "Closed loan still showing in your credit report? Get it fixed", "en"),
              ("failed-transaction-compensation-calculator", "A payment failed but money was cut? What is due", "en")],
        assume="The day after full payment is day 1, and every calendar day counts. If a charge is still not removed, the count goes on until it is. "
               "RBI’s rule does not spell out either point.",
        sections=[
            ("A worked example", "<p>Meena pays off her home loan on 1 October. The bank gives back her sale deed on 10 November.</p>"
             + ui.table(["Step", "Result"], [["Last day: 1 October + 30 days", "31 October"], ["Papers came back", "10 November"],
                                             ["Days late", "10"], ["Compensation: 10 × ₹5,000", "<b>₹50,000</b>"]])),
            ("What the lender must do", ui.bullets([
                "<b>Return every original paper</b> within 30 days after the loan is fully paid or settled.",
                "<b>Remove its charge</b> from any register in the same 30 days.",
                "<b>Let you choose where to collect.</b> The branch that ran your loan, or another office where the papers are kept.",
                "<b>Tell you the reason</b> if it is late.",
                "<b>If papers are lost or damaged,</b> help you get duplicate or certified copies and pay the cost. It gets 30 more days for this, so the ₹5,000 a day starts after 60 days.",
            ])),
            ("What to do", ui.steps([
                ("Get proof that the loan is closed", "Ask for a closure letter or a statement that shows nothing is due, with the date."),
                ("Ask in writing", "Send the letter from this page. Keep a copy and the complaint number."),
                ("Check each paper before you sign", "Compare the papers with the list you were given when the loan began. Write down anything missing."),
                ("Go to the RBI Ombudsman if that fails", "It is free. You can go if there is no reply in 30 days, or if the reply does not satisfy you. "
                 "Do it within 90 days after that. The portal is cms.rbi.org.in."),
            ])),
            ("When this may not apply", ui.bullets([
                "<b>Business loans.</b> The rule is for loans to individuals. RBI’s meaning of a personal loan leaves out business loans.",
                "<b>The delay was yours.</b> The ₹5,000 is only for a delay caused by the lender.",
                "<b>Old cases.</b> It covers papers that were due back on or after 1 December 2023.",
                "<b>Loans sold to an asset reconstruction company.</b> RBI’s 2023 circular covered these companies. We did not find the same rule in their present Directions, so ask the company.",
                "<b>Loans from an employer, a relative or a moneylender.</b>",
            ])),
            ("Questions", ui.faq([
                ("The borrower has died. Who gets the papers?", "The legal heirs. Each lender must have a procedure for this and show it on its website. Ask the branch for it."),
                ("Is a housing finance company covered?", "Yes, by the 30 days and the ₹5,000. But RBI’s Ombudsman scheme leaves out housing finance companies. Complain to the company "
                 "first, then ask RBI which office takes the complaint. We have not confirmed that route."),
                ("Does ₹5,000 a day depend on the size of the loan?", "No. The rule gives one rate for every loan and mentions no upper limit."),
                ("Can I also claim my other losses?", "RBI says this money does not take away your right to other compensation under any law. For a large loss, such as a sale that fell through, see a lawyer."),
                ("Has the rule changed?", f"RBI moved it from a circular of 13 September 2023 into new Directions on 28 November 2025. The 30 days and the ₹5,000 stayed the same. For what early payment saves, see the {t('home-loan-prepayment-calculator', 'home loan prepayment calculator')}."),
            ])),
        ],
        sources=[("RBI: Commercial Banks – Responsible Business Conduct Directions, 2025, paragraphs 354 to 360", MD + "13140"),
                 ("RBI: the same rule for finance and housing finance companies, paragraphs 35 to 41", MD + "12942"),
                 ("RBI: the same rule for urban co-operative banks", MD + "13013"),
                 ("RBI: circular of 13 September 2023, for earlier cases", NT + "12535"),
                 ("RBI: what a personal loan means (circular of 4 January 2018)", NT + "11199"), OMB],
        verified=VERIFIED, who=["salaried", "biz", "senior"],
    )


def _credit(ui):
    sel, datef, fs, opt = ui.sel, ui.date, ui.fs, ui.opt
    form = (
        fs("Your complaint",
           sel("kind", "What is wrong in the report?", [e[:2] for e in ERRORS], pick="notmine")
           + datef("cd", "Date you first complained", "Not yet? Enter today’s date to get the complaint text")
           + sel("to", "Who did you complain to?", [("lender", "The lender"), ("bureau", "The credit report company"), ("both", "Both")], pick="bureau")
           + sel("out", "What happened?", [("wait", "Still waiting"), ("fixed", "It was corrected"), ("no", "It was rejected")], pick="wait")
           + datef("fix", "Date of the corrected report or the rejection", "The day it was sent to you. Blank: still waiting"))
        + opt("If some money was already paid", ui.fld("got", "Compensation already paid to you", "", "0"))
        + _names(ui, "Who the letter is to")
    )
    return dict(
        slug=CREDIT, group="money", order=52,
        name="Credit report error: correction date and compensation calculator",
        blurb="A wrong loan or late payment in your credit report? See when it must be fixed, the ₹100 a day after that, and a complaint to send.",
        desc="Wrong loan or late payment in your credit report? See the 30-day date to fix it, the ₹100 a day due to you after that, and a "
             "complaint you can copy.",
        keywords=["cibil", "wrong loan in credit report", "credit report correction", "credit score error", "closed loan showing open", "100 rupees per day credit report",
                  "loan i did not take", "cibil galat loan", "credit report dispute", "wrong late payment"],
        h1="Something wrong in your credit report?",
        lede="After you complain, the lender and the credit report company together get 30 days to settle it. After that RBI says you are due ₹100 a day. "
             "Enter your dates to see the last day, the amount and a complaint you can copy.",
        form=form, script="t/bank-delay.js", scripts=("t/eq-common.js",), data=R, layout="stack", css=CSS,
        example={"kind": "open", "cd": "2026-10-01", "to": "bureau", "out": "fixed", "fix": "2026-11-20"},
        empty="Enter the date you first complained.",
        out_title="Your dates and what is due",
        small="Information, not advice. Not connected with the RBI, any lender or any credit report company. Their records decide the dates.",
        next=[("bank-complaint-escalation", "The bank will not fix it? Your next step", "en"),
              (PAPERS, "Loan closed but papers not returned? What is due", "en"),
              ("online-fraud-money-back-checker", "Money taken by fraud too? What the bank may return", "en"),
              ("strange-entry-on-my-pan", "Someone used your PAN? What to do", "en")],
        assume="The day after your complaint is day 1, as in RBI’s own examples, and every calendar day counts. No court or consumer forum has the same complaint.",
        sections=[
            ("A worked example", "<p>Arjun repaid a loan, but his report still shows it as open. He complains on 1 October. The corrected report is sent to him on 20 November.</p>"
             + ui.table(["Step", "Result"], [["Last day: 1 October + 30 days", "31 October"], ["Corrected report sent", "20 November"],
                                             ["Days late", "20"], ["Compensation: 20 × ₹100", "<b>₹2,000</b>"]])),
            ("Who has to do what", ui.table(["Step", "Time"], [
                ["The lender sends the correction to the credit report company", "21 days from when it is told"],
                ["The whole complaint is settled", "30 days from when you first complained"],
                ["Compensation reaches your bank account", "5 working days after it is settled"]])
             + "<p>If both were late, they share the ₹100 a day between them. You do not get ₹100 from each.</p>"),
            ("What to do", ui.steps([
                ("Get your report", "Each credit report company must give you one full report free in each calendar year, January to December, if it has a score for you."),
                ("Mark the wrong entry", "Note the lender’s name and what is wrong. Keep proof, such as a closure letter or a statement."),
                ("Complain in writing", "Go to the lender or the credit report company. If more than one lender got it wrong, RBI says to complain to the credit report company. Give your email and where to pay the compensation, on their own form only."),
                ("Check the corrected report", "See that the entry has changed. If your complaint is rejected, they must tell you why."),
                ("Go to the RBI Ombudsman if that fails", "It is free. You can go after 30 days with no reply, or if the reply does not satisfy you. Do it within 90 days after that. The portal is cms.rbi.org.in."),
            ])),
            ("What this does not cover", ui.bullets([
                "<b>How a score is worked out.</b> If the entries are right and only the score looks low, there is no ₹100 a day.",
                "<b>A true entry.</b> A late payment that did happen can stay in the report.",
                "<b>A complaint already with a court or consumer forum,</b> or decided by one.",
                "<b>A lender’s own decision</b> to refuse you a new loan.",
            ])),
            ("Questions", ui.faq([
                ("There is a loan I never took. What else should I do?", "It may be fraud. Tell the lender at once that the loan is not yours, and report it at cybercrime.gov.in or on 1930."),
                ("My complaint was rejected. Is money due?", "RBI’s rule counts up to the day a corrected report is sent. It does not say clearly what happens when a complaint is rejected. Ask for the reason in writing. If it is wrong, go to the Ombudsman."),
                ("Do I have to pay someone to fix my report?", "No. You can complain yourself, with the text from this page. Be careful with anyone who promises to remove an entry that is true."),
                ("Can I go to the Ombudsman about any lender?", "Most banks, many finance companies and the credit report companies are covered. Housing finance companies and some small lenders are not. For a lender outside the scheme, RBI names its Consumer Education and Protection Cell."),
                ("Has the rule changed?", "RBI moved it from a circular of 26 October 2023 into new Directions on 28 November 2025. The 30 days and the ₹100 stayed the same."),
            ])),
        ],
        sources=[("RBI: Credit Information Companies Directions, 2025, paragraph 41", MD + "12926"),
                 ("RBI: Commercial Banks – Credit Information Reporting Directions, 2025, paragraph 35", MD + "13154"),
                 ("RBI: circular of 26 October 2023, for earlier complaints", NT + "12554"), OMB],
        verified=VERIFIED, who=["salaried", "biz", "senior"],
    )


def tools(ui):
    return [_papers(ui), _credit(ui)]
