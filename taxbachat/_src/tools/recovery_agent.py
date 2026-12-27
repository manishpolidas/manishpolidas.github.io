"""Loan recovery calls and visits: does RBI allow this? (round 93 F4, English only). Script: static/t/recovery-agent.js. Tests: tests/recovery_agent.json.

Read on www.rbi.org.in on 27 December 2026:
  NEW, "These Directions shall come into effect from January 1, 2027". Responsible Business Conduct amendment directions of 6 August 2026, one for
  each kind of lender: commercial 13665, small finance 13666, local area 13667, regional rural 13668, urban co-operative 13669, rural co-operative
  13670, All India Financial Institutions 13671, NBFCs 13672 (RBI/2026-27/230); housing finance companies 13673 (170A applies the NBFC paragraphs).
  Compared line by line: the conduct text is the same in all. NBFC numbering:
    100A "recovery of loan dues by an NBFC from borrowers in default ... wherever explicitly specified ... also ... collection of dues in the normal
      course"; 100F compensation under the lender's policy; 100L agency details "at least one day prior to the first visit"; 100P calls recorded,
      "preserved for a period of six months from the date the call was made"; 100X identity card, authorisation letter, copy of notice;
    100Y(1) "only with the borrower / guarantor"; 100Y(4) "only between 08:00 hours and 19:00 hours ... done only when the borrower / guarantor has
      expressly given a request or authorisation"; 100Y(6) bereavement, medical emergencies, marriage functions; 100Y(9) receipt;
    100Z harsh: abusive language, social media posts, "Excessively calling / messaging ... and / or ... outside the prescribed hours", "threatening and /
      or anonymous calls", intimidating relatives, referees, friends, co-workers, violence, false representations;
    100S, 100T phone lock: only a device that the loan bought, not before 30 days past due, reversed within one hour, 250 rupees an hour for delay;
    100AA grievance officer's name and contact on all recovery messages. Microfinance loans are under the same section (old paragraphs deleted).
  OLD, before 1 January 2027, 2025 directions dated 28 November 2025:
    commercial 445 (id=13140), small finance 445 (13108), local area 236 (13063), regional rural 437 (13039), urban 325 (13013) and rural 378 (12987)
      co-operative, AIFI 32 (12968), NBFC 100 (12942): "intimidation or harassment of any kind ... humiliate publicly or intrude upon the privacy of the
      debtors' family members, referees and friends ... threatening and / or anonymous calls, persistently calling the borrower and / or calling the
      borrower before 8:00 a.m. and after 7:00 p.m. ... false and misleading representations". The bank texts say it does not apply to microfinance.
    Microfinance: commercial 410, NBFC 91 and sisters: "calling the borrower before 9:00 a.m. and after 6:00 p.m."; harassing relatives, friends,
      co-workers; NBFC 95 / commercial 414: agent "shall also carry" notice, letter, identity card.
    Housing finance (id=12939) 170(6): identity made known "at the first instance", privacy, civil manner, "shall contact customers between 8.00 a.m. to
      7.00 p.m.", bereavement and marriage avoided, "shall not approach any other relatives"; 176(2) applies the NBFC microfinance paragraphs.
  112: PIB PRID=2116557 "a single emergency number – 112 to handle all types of emergencies". 14416: PIB PRID=2321522 "national toll-free helpline 14416 ...
  free, confidential and round-the-clock mental health" support.
Not read: rules for asset reconstruction companies, money lenders and chit funds; circulars before 28 November 2025; any lender's own policy; police law."""
from tools.bank_complaint import OMB

SLUG = "loan-recovery-agent-checker"
VERIFIED = "2026-12-27"

# ---- RBI figures, each with its paragraph in the docstring. VERIFY.md has the row.
RULE = dict(newFrom="2027-01-01", textFrom="2025-11-28", keepMonths=6, wait=OMB["wait"],
            lockAfter=30, lockHour=250)

_N = "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id="
_M = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id="
SRC = [
    ("Reserve Bank of India: Non-Banking Financial Companies – Responsible Business Conduct, Third Amendment Directions, 2026 (RBI/2026-27/230, 6 August 2026), paragraphs 100A to 100AB", _N + "13672"),
    ("Reserve Bank of India: the same rule for commercial banks, Fourth Amendment Directions, 2026", _N + "13665"),
    ("Reserve Bank of India: the same rule for housing finance companies, Third Amendment Directions, 2026", _N + "13673"),
    ("Reserve Bank of India: Commercial Banks – Responsible Business Conduct Directions, 2025, paragraphs 410 and 445 (before 2027)", _M + "13140"),
    ("Reserve Bank of India: Non-Banking Financial Companies – Responsible Business Conduct Directions, 2025, paragraphs 91 and 100 (before 2027)", _M + "12942"),
    ("Reserve Bank of India: Housing Finance Companies Directions, 2025, paragraph 170 (before 2027)", _M + "12939"),
    ("Press Information Bureau: 112, the single emergency number", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2116557"),
    ("Press Information Bureau: Tele-MANAS, helpline 14416", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2321522"),
]

CSS = (".ra-now{border:2px solid var(--red);padding:12px 14px;margin:0 0 16px;color:var(--ink)}.ra-now p{margin:0 0 6px}.ra-now p:last-child{margin:0}"
       ".ra-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;"
       "overflow-wrap:anywhere;text-align:start}"
       "@media screen{:root[data-skin=editorial] .out .ra-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".tt.ra-t th,.tt.ra-t td{text-align:start;white-space:normal}"
       ".ra-l{margin:6px 0 0;padding-inline-start:20px}.ra-l li{margin:4px 0}")

NOW = ('<div class="ra-now"><p><b>Has someone threatened or hurt you, or are you afraid right now?</b> Call <b><a href="tel:112">112</a></b> first, the emergency '
       "number. The form can wait.</p>"
       '<p>Is the pressure too much to bear? <a href="tel:14416">14416</a> (Tele-MANAS) is a free and private helpline, open day and night.</p></div>')


def tools(ui):
    fs, sel, seg, chk, date = ui.fs, ui.sel, ui.seg, ui.chk, ui.date
    R = RULE
    form = (NOW
            + fs("The call or visit",
                 date("ed", "What date was it?", "The rule depends on this")
                 + sel("kind", "How did they contact you?", [("call", "Phone call"), ("msg", "Message"), ("visit", "They came in person")])
                 + sel("slot", "What time was it?", [("", "Choose"), ("b8", "Before 8 in the morning"), ("b9", "From 8 to before 9 in the morning"),
                                                    ("day", "9 in the morning to 6 in the evening"), ("a6", "After 6, up to 7 in the evening"), ("a7", "After 7 in the evening")])
                 + seg("ask", "Had you asked for contact at that time?", [("no", "No"), ("yes", "Yes")])
                 + sel("co", "Who gave the loan?", [("bank", "A bank"), ("nbfc", "A finance company (NBFC), or an app that lends for one"),
                                                   ("hfc", "A housing finance company"), ("oth", "Someone else, or not sure")])
                 + sel("own", "Is this loan yours to pay?", [("yes", "Yes, I took it or I am the guarantor"), ("no", "No, or it is already paid")]))
            + fs("What happened? Tick what is true",
                 chk("harm", "They used force, or threatened to hurt someone or damage something")
                 + chk("abuse", "They threatened or insulted me")
                 + chk("shame", "They shamed me in public or online")
                 + chk("rel", "They bothered my family, friends or workplace about it")
                 + chk("many", "They called or messaged again and again")
                 + chk("anon", "They would not say who they were")
                 + chk("lie", "They said something false about the debt or what will happen")
                 + chk("bad", "It was during a death, a medical emergency or a wedding")
                 + chk("noid", "They came without an identity card or letter")
                 + chk("norec", "They took money and gave no receipt"))
            + ui.opt("More details", seg("mic", "Is it a microfinance loan?", [("no", "No"), ("yes", "Yes")],
                                         "A small loan without security to a low-income household. Your papers will say so")))
    return [dict(
        slug=SLUG, group="money", order=62, who=["salaried", "biz", "senior"],
        name="Loan recovery call or visit: is this allowed?",
        title="Recovery agent calling at night? Your rights",
        blurb="Recovery agent calling late, shouting or troubling your family? See what RBI’s rule says about it, and copy a complaint letter.",
        desc="Loan recovery agent calling at night, using threats or troubling your family? See what RBI’s rules allow, before and from 2027, and copy a complaint letter.",
        keywords=["recovery agent calling at night", "loan recovery agent harassment", "recovery agent rules rbi", "recovery agent came home", "loan app harassment",
                  "recovery agent calling family", "recovery call time 8 to 7", "bank recovery agent complaint", "recovery agent ki shikayat", "emi not paid agent threat"],
        h1="Loan recovery agent: is this call or visit allowed?",
        lede="A lender may ask for its money. It may not threaten, shame or ring you at night. Tell us when it was and what happened. You see what the Reserve "
             "Bank’s rule says, and a letter to copy. <b>The loan itself is still owed.</b>",
        form=form, script="t/recovery-agent.js", scripts=("t/eq-common.js",), css=CSS, data=RULE, layout="stack",
        example={"ed": "2027-01-05", "kind": "call", "slot": "a7", "ask": "no", "co": "nbfc", "own": "yes", "abuse": True, "many": True},
        empty="Enter the date, and choose the time or tick what happened.",
        out_title="What the rule says",
        next=[("bank-complaint-escalation", "No answer to your complaint? When to go to the RBI Ombudsman", "en"),
              ("debt-payoff-planner", "Several loans? See which to clear first", "en"),
              ("digital-loan-app-checker", "Loan from an app? Cancel it in the cooling-off time, or check it", "en"),  # round-93
              ("loan-penal-charge-checker", "Penalty on a late EMI? Check it", "en"),
              ("credit-report-error-compensation", "Not your loan, or already paid? Fix the credit report", "en"),
              ("bank-mis-selling-refund", "Insurance forced on you with the loan? Check it", "en"),
              ("household-budget-planner", "See what EMI fits your household budget")],
        assume="Your answers are taken as true. The page has not heard the lender’s side or seen your loan papers. The lender, the RBI Ombudsman or a court decides.",
        small="Information, not advice. Not connected with the Reserve Bank, any lender or the police.",
        sections=[
            ("A worked example", "<p>Suresh missed two EMIs. On 5 January 2027, at 9 at night, an agent of his finance company calls for the fifth time that day and shouts at him.</p>"
             "<p>Three things go against the rule: the hour, the shouting and the repeated calls. He writes to the company’s grievance officer. "
             "He still owes the two EMIs, so in the same letter he asks for time to pay.</p>"),
            ("Which hours are allowed", ui.table(["When it happened", "Kind of loan", "Allowed hours"], [
                ["From 1 January 2027", "All loans", "8 in the morning to 7 in the evening, for calls, messages and visits"],
                ["Before that", "Most loans", "Calls: 8 in the morning to 7 in the evening"],
                ["Before that", "Microfinance loans", "Calls: 9 in the morning to 6 in the evening"],
            ], "ra-t") + "<p>A call at another time is fine if you clearly asked for it. From 2027 you can also ask them to avoid a certain time, and they should normally respect that.</p>"),
            ("What a visit should look like from 2027", ui.bullets([
                "The lender tells you which agency is coming, at least one day before the first visit.",
                "The agent shows an identity card, and carries a letter of authority and a copy of the lender’s notice.",
                "They talk about the loan only with you or your guarantor, and politely.",
                "They give a receipt at once for any money you pay."])),
            ("Before you pay anyone", ui.bullets([
                "Check the agency’s name on the lender’s website, or ring the lender on the number in your loan papers.",
                "Pay into your loan account if you can, not to a person’s own number. Keep the receipt.",
                "If you can’t pay in full, write to the lender and ask what choices you have. Do it early."])),
            ("Questions", ui.faq([
                ("If they broke the rule, do I still have to pay?", "Yes. A bad call does not cancel the loan. Interest and late charges can go on, so deal with the complaint and the dues together. From 2027 each "
                 "lender’s own policy must also cover compensation for loss caused by recovery that broke the rule. Ask for that policy."),
                ("I have missed no EMI. Do these rules help me?", "Partly. The new section is mainly for loans in default. The parts that also speak of “collection”, such as the hours and polite behaviour, cover ordinary dues too."),
                ("Can they take my car or my house?", "They may have that right under your loan agreement or the law, after the steps those set out. This page does not judge that. If you get such a notice, see a lawyer soon."),
                ("Can they lock my phone?", f"From 2027, only if the loan bought that phone and your agreement allows it, and not before the loan is {R['lockAfter']} days overdue. They must unlock it within an hour of getting "
                 f"the dues. If the lender delays that, it owes you ₹{R['lockHour']} an hour."),
                ("Which lenders does this cover?", "We read the 2027 rule for banks of every kind that lend, finance companies and housing finance companies. We did not read the rules for asset reconstruction companies, which buy "
                 "bad loans, or for private money lenders. A few types of finance company are left out."),
                ("Is anything I type sent or saved?", "Nothing is sent. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
