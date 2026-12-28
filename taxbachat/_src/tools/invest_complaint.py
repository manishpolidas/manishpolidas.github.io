"""Broker or mutual fund not replying: SCORES or ODR, and by when? (round 95 F21, English only.)
Script: static/t/invest-complaint.js, after static/t/eq-common.js (TB.eq dates). Tests: tests/invest_complaint.json.

Read on www.sebi.gov.in on 27 December 2026 (PDF text):
 A. Circular SEBI/HO/OIAE/IGRD/CIR/P/2023/156 of 20 September 2023; its work flow is in force from 1 April 2024 (circular of 1 December 2023).
    Annexure I 1.2 "shall resolve the complaint within 21 calendar days of receipt of such Complaint"; 2.1 "may request for a review ... within 15
    calendar days from the date of the ATR"; 2.2 no ATR in 21 days: the Designated Body takes it up; 2.3 "within 10 calendar days of the review
    sought"; 3.1 second review "within 15 calendar days from the date of the submission of the ATR by the Designated Body"; 3.2 SEBI may take it up.
    Annexure II 1 the entity first; 3 "within a period of one year from the date of occurrence of the cause of action"; 4 SEBI "may reject" a later
    one; 5 what SCORES does not take; 6 SEBI does the first review where there is no Designated Body; 10 ODR "at any point of time", and a
    complaint still pending on SCORES is then "treated as disposed". Schedule II: the Designated Bodies.
 B. SCORES questions, October 2024. Q6: cause on 31.01.2024, lodge "on or before 30.01.2025" (so one year less a day). Q7 details SCORES asks for.
    Q37 helpline 1800 266 7575 or 1800 22 7575.
 C. Master Circular for Online Dispute Resolution, updated 28 December 2023. Para 11, 12 when; 13 not while a court or SCORES has it; 14 the law of
    limitation; 16c review by the exchange or depository "within 21 calendar days"; 18 conciliation 21 days, up to 10 more by consent; 22 award
    in 30 days; 28 "no fees for registration", conciliation fees never to be passed to the investor, arbitration fees by the person who starts it;
    Schedule A who is covered (no KYC registration agency in it).
    A consultation paper of 23 July 2026 proposes changes. No final circular was found in SEBI's list on 27 December 2026.
 D. Investor charters ("not later than 21 days of the receipt of the grievance"): stock brokers (Master Circular, 17 June 2025), registrars,
    investment advisers and research analysts (Master Circulars, 6 February 2026). The mutual fund charter (Master Circular, 20 March 2026,
    Format 9D) gives a time only for complaints that come through SCORES, 21 calendar days."""

SLUG = "investment-complaint-route"
VERIFIED = "2026-12-27"

# ---- SEBI day counts, each with its paragraph in the docstring. VERIFY.md has the row.
SEBI = dict(
    reply=21, review=15, body=10, months=12, first=21,   # SCORES; `first` is the charters' own time for a direct complaint
    pre=21, con=21, conMore=10, award=30, odrFrom="2023-07-31",
    # kind: [words for the letter, who does the first SCORES review, charter gives 21 days, ODR lists it]
    kinds={
        "brk": ["stock broker", "the stock exchange", 1, 1],
        "mf": ["mutual fund", "the mutual fund industry association (AMFI)", 0, 1],
        "dp": ["demat account provider (depository participant)", "the depository", 0, 1],
        "rta": ["registrar (RTA)", "the stock exchange", 1, 1],
        "co": ["listed company", "the stock exchange", 0, 1],
        "ia": ["investment adviser", "the advisers’ supervisory body", 1, 1],
        "ra": ["research analyst", "the analysts’ supervisory body", 1, 1],
        "pm": ["portfolio manager", "the portfolio managers’ association (APMI)", 0, 1],
        "kra": ["KYC registration agency", "SEBI", 0, 0],
    },
)

SCORES = ("SEBI: circular of 20 September 2023 on SCORES and online dispute resolution (PDF)", "https://www.sebi.gov.in/sebi_data/attachdocs/sep-2023/1695456916964.pdf")
FAQ = ("SEBI: questions on SCORES, October 2024 (PDF)", "https://www.sebi.gov.in/sebi_data/faqfiles/oct-2024/1730356475310.pdf")
ODR = ("SEBI: Master Circular for Online Dispute Resolution, updated 28 December 2023 (PDF)", "https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1703763993735.pdf")
BRK = ("SEBI: Master Circular for Stock Brokers, with the investor charter", "https://www.sebi.gov.in/legal/master-circulars/jun-2025/master-circular-for-stock-brokers_94623.html")
MF = ("SEBI: Master Circular for Mutual Funds, 20 March 2026, with the investor charter", "https://www.sebi.gov.in/legal/master-circulars/mar-2026/master-circular-for-mutual-funds_100491.html")

CSS = (".ic-m{width:100%;font:inherit;min-height:17em}.ic-l{margin:6px 0 0;padding-inline-start:20px}.ic-l li{margin:4px 0}"
       ".tt.ic-t th,.tt.ic-t td{text-align:start;white-space:normal}")


def tools(ui):
    fs, sel, date, t, S = ui.fs, ui.sel, ui.date, ui.tool, SEBI
    form = (
        fs("Your complaint so far",
           sel("co", "Who is it against?", [
               ("brk", "Stock broker"), ("mf", "Mutual fund"), ("dp", "Demat account provider"), ("co", "Company listed on an exchange"),
               ("rta", "Registrar (RTA)"), ("ia", "Investment adviser"), ("ra", "Research analyst"), ("pm", "Portfolio manager"),
               ("kra", "KYC registration agency (KRA)"), ("un", "Someone not registered with SEBI, or I can’t tell"),
               ("bank", "Bank, wallet or loan company"), ("ins", "Insurance or pension (NPS)")])
           + sel("st", "Where are you now?", [
               ("not", "I have not complained in writing yet"), ("none", "I complained to them. No reply"), ("rep", "They replied, but it does not solve it"),
               ("sc", "I filed on SCORES. No answer yet"), ("atr", "SCORES: the company answered, I am not happy"),
               ("rev", "SCORES: I asked for the first review"), ("atr2", "SCORES: first review answered, I am not happy"),
               ("done", "SCORES: SEBI has closed it")], "SCORES is SEBI’s complaint website", pick="none")
           + date("wd", "Date the problem happened", "To check SEBI’s one-year limit")
           + '<div id="ic-c">' + date("cd", "Date you sent it", "To the company, or on SCORES: the step you chose above") + "</div>"
           + '<div id="ic-r">' + date("rd", "Date of the answer", "The latest one you got") + "</div>")
        + ui.opt("Is there a court case?",
                 sel("bar", "Is any of this true?", [
                     ("no", "None of these"), ("court", "A court or tribunal has this same matter"), ("odr", "It is already in online dispute resolution"),
                     ("ins", "The company is in insolvency or being wound up")])))
    return [dict(
        slug=SLUG, group="invest", also=["money"], order=41, who=["inv", "salaried", "senior"],
        name="Broker or mutual fund complaint: what next?",
        title="Broker or mutual fund not replying? What next",
        blurb="Broker, mutual fund or demat company ignoring you? See your next step with SEBI, the dates that matter, and a complaint you can copy.",
        desc="Broker or mutual fund not replying? See whether to use SEBI’s SCORES site or online dispute resolution, your dates, and a complaint to copy.",
        keywords=["broker not replying", "mutual fund complaint", "sebi complaint", "scores complaint", "smart odr", "complaint against broker", "demat complaint",
                  "sebi scores time limit", "broker ki shikayat", "mutual fund not giving money", "scores review 15 days"],
        h1="Broker or mutual fund not replying?",
        lede="SEBI, the market regulator, has a free complaint website called SCORES. Tell us who it is against and where you have reached. You see the next step, "
             "the last date for it, and a complaint you can copy.",
        form=form, script="t/invest-complaint.js", scripts=("t/eq-common.js",), css=CSS, data=S, layout="stack",
        example={"co": "brk", "st": "none", "wd": "2026-10-20", "cd": "2026-11-10"},
        empty="Enter the date you sent your complaint.",
        out_title="Your next step",
        next=[("investor-kyc-on-hold", "Blocked because KYC is on hold? What to fix", "en"),
              ("bank-complaint-escalation", "Complaint against a bank? The RBI Ombudsman", "en"),
              ("share-transmission-after-death", "Shares of someone who has died? The papers", "en"),
              ("tax-message-scam-checker", "Got a message offering to recover your money? Check it", "en"),
              ("basic-demat-charge-checker", "Small demat account? The yearly charge may be zero", "en")],  # round-101
        assume="Counts leave out the first day and include every day after it, holidays too. SEBI’s circular does not say how a day is counted, so do not wait for the last one.",
        small="Information, not advice. Not connected with SEBI, an exchange or any company. Nothing here says whether to buy, keep or sell anything.",
        sections=[
            ("A worked example", "<p>Meena’s broker takes a wrong charge on 20 October 2026. She writes to the broker on 10 November and gets no reply.</p>"
             + ui.table(["Step", "Date"], [
                 [f"The broker’s {S['first']} days end", "1 December 2026"],
                 ["Last day to file on SCORES: one year, less a day", "<b>19 October 2027</b>"],
                 [f"If she files on 28 December: broker must answer in {S['reply']} days, by", "18 January 2027"],
                 [f"If that answer comes on 18 January and is no good: ask for a review in {S['review']} days, by", "<b>2 February 2027</b>"]], "ic-t")),
            ("The steps, in order", ui.steps([
                ("Write to the company", "Use the complaint email or form on its own website. Keep the date, the complaint number and a copy."),
                ("File on SCORES", f'Free, at <a href="https://scores.sebi.gov.in" rel="noopener">scores.sebi.gov.in</a>. The company must answer in {S["reply"]} days.'),
                ("Ask for the first review", f"Not happy? Ask within {S['review']} days of the answer. An exchange or industry body looks at it and should reply in {S['body']} days. "
                 f"If the company never answers in its {S['reply']} days, this step starts without you asking."),
                ("Ask SEBI for the second review", f"You again have {S['review']} days from the first reviewer’s answer."),
                ("Online dispute resolution (ODR)", "For a money dispute that is still open. You can come here earlier too, but then your SCORES complaint is closed."),
            ])),
            ("SCORES or ODR?", ui.table(["", "SCORES", "ODR"], [
                ["What it does", "Makes the company answer you", "A neutral person tries to settle it. If that fails, an arbitrator can decide"],
                ["Good for", "No reply, delay, missing papers or payments", "A dispute over money or facts"],
                ["Cost", "Free", "Free to register, and the company pays for conciliation. Arbitration has a fee, which grows with your claim"],
                ["Time", "One year from the problem", "The legal time limit for your claim. A lawyer can tell you"],
                ["Website", "scores.sebi.gov.in", "smartodr.in"]], "ic-t")
             + f"<p>In ODR, the exchange or depository first tries to settle it in {S['pre']} days. Then a conciliator has {S['con']} days, or up to {S['conMore']} more if both agree. "
               f"An arbitrator should decide {S['award']} days after being appointed. Bigger claims can take longer.</p>"
               "<p>SEBI’s mutual fund circular of March 2026 prints the ODR address as smartodr.sebi.gov.in. We could not open either site, so use the link on your broker’s or fund’s own website.</p>"),
            ("Stay safe", ui.bullets([
                "<b>This page never asks for your PAN, Aadhaar or client number.</b> SCORES itself asks for your PAN when you register. Give it only there.",
                "<b>Type the address yourself.</b> Do not use a link from a message, a search advert or a caller.",
                "<b>No one needs a fee, an OTP or your screen</b> to “recover” your money. SCORES is free.",
                "<b>Lost money to a fraud?</b> Call 1930 or report it at cybercrime.gov.in at once.",
            ])),
            ("Questions", ui.faq([
                ("How long must I wait before SCORES?", f"SEBI’s circular sets no waiting time. It says you must go to the company first, and that it said no, did not reply, or did not solve it. SEBI’s charters give brokers, "
                 f"registrars, advisers and research analysts up to {S['first']} days, so that is a fair time to allow."),
                ("What if the year is over?", "SEBI may turn the complaint away. ODR has a different limit, set by law, so it may still be open."),
                ("What does SCORES not take?", "Matters before a court or already in ODR, companies not listed on an exchange, companies in insolvency, and anything for another regulator, such as banks and insurance."),
                ("Is anyone at SEBI there to help?", "Yes. SEBI’s questions page lists two free numbers: 1800 266 7575 and 1800 22 7575."),
                ("Are these rules about to change?", "Perhaps. On 23 July 2026 SEBI asked for views on changing ODR, including moving unsolved SCORES complaints to it faster. We found no final rule on 27 December 2026."),
                ("Is anything I type sent?", "No. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[SCORES, FAQ, ODR, BRK, MF], verified=VERIFIED,
    )]
