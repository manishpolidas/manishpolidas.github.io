"""Bank services at home for an older or unwell person: who can ask, for what, and a letter (round 98 G40, English only).
Script: static/t/senior-doorstep.js. Tests: tests/senior_doorstep.json. CSS prefix: sd-.

Read on www.rbi.org.in on 28 December 2026 (BS_ViewMasDirections.aspx?id=...), all in force that day:
A. Responsible Business Conduct Directions, 2025, "Doorstep banking services for senior citizens and differently abled persons":
  Commercial banks (13140, updated 1 October 2026) 119: "A bank shall make concerted efforts to offer certain basic banking services, such as pick up of cash and
    instruments against receipt, delivery of cash against withdrawal from account, delivery of demand drafts, submission of Know Your Customer (KYC) documents and
    Life certificate at the premises / residence of such customers, to senior citizens of more than 70 years of age and differently abled persons or infirm persons
    (having medically certified chronic illness or disability) including those who are visually impaired."
    120(1): "shall offer doorstep banking services on pan India basis ... a framework ... for determining the nature of branches / centres where these services will be
    provided mandatorily and those where it shall be provided on a best effort basis and make the policy public. The list of branches ... shall be displayed / updated
    on the bank's website regularly." 120(2): "The charges, in this regard, shall also be prominently indicated in brochures and published on its website."
  Same words: small finance 13108 (119, 120), payments 13089 (75, 76), regional rural 13039 (165, 166; updated 1 July 2026).
  Local area 13063, para 26: the duty in 120(1) and (2) only; no age and no list of services.
  Urban co-operative 13013 and rural co-operative 12987 (updated 1 July 2026): no such part.
  81(2) (13108: 81, 13089: 38, 13039: 132, 13013: 44, 12987: 75; none in 13063): "For basic services rendered to special category of individuals (such as ...
    pensioners and senior citizens), a bank shall levy charges on more liberal terms". It does not say doorstep visits are a "basic service".
  100 to 103 (and the like part in 13108, 13089, 13039, 13013, 12987; not found in 13063): a person too ill to sign or come can use a thumb impression or mark before two independent witnesses,
    one a bank official, and name who will draw the money.
B. Branch Authorisation Directions, 2025, "Doorstep Banking", for every customer: commercial 13164 (88 to 101), small finance 13132 (77 to 90), payments 13102 (55 to 70),
  local area 13084 (55 to 74), for a "scheduled" bank: "permitted to offer"; "acknowledged by issuing a receipt"; "credited to the customer's account on the same day or
  next working day, depending on the time of collection"; "Cash delivery services cannot be provided against telephonic request"; a draft "not against cash or
  instruments collected at the doorstep"; "The agreement shall not provide any right to the customer to claim the services at his doorstep"; only customers whose KYC
  has been followed; "not restricted to any particular client / customer or class of customers"; "responsible for the acts of omission and commission of its 'agent'";
  no "reply within 30 days": the RBI Ombudsman. Urban co-operative 13204 (72 to 74) and rural co-operative 13205 (37 to 39): "on a voluntary basis".
  Regional rural 13060: no such chapter. Amended on 15 December 2026 from 1 April 2027 (notifications 13787 to 13793): business correspondents; doorstep part unchanged.
NOT found in any of these: a time limit for a visit, or a charge. The page says so and makes both a question for the bank. Not read: any bank's own policy."""

SLUG = "senior-doorstep-banking"
VERIFIED = "2026-12-28"
DIR = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id="

# RBI's age: "more than 70 years"; days before the Ombudsman. b: per kind of bank, duty (1 RBI asks it to; 2 asks, but gives no age or services; 0 its choice),
# gen (the all-customer rules on receipts, credit and KYC were read for it), soft (the easier-charges line), sign (the thumb impression part).
RULE = dict(age=70, reply=30, b=dict(
    com=dict(duty=1, gen=1, soft=1, sign=1), sfb=dict(duty=1, gen=1, soft=1, sign=1), pay=dict(duty=1, gen=1, soft=1, sign=1), rrb=dict(duty=1, gen=0, soft=1, sign=1),
    lab=dict(duty=2, gen=1, soft=0, sign=0), ucb=dict(duty=0, gen=0, soft=1, sign=1), rcb=dict(duty=0, gen=0, soft=1, sign=1)))

SRC = [("Reserve Bank of India: " + n, DIR + i) for n, i in [
    ("Commercial Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, paragraphs 81, 100 to 103, 119 and 120", "13140"),
    ("Small Finance Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, paragraphs 119 and 120", "13108"),
    ("Payments Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, paragraphs 75 and 76", "13089"),
    ("Regional Rural Banks – Responsible Business Conduct Directions, 2025, updated on 1 July 2026, paragraphs 165 and 166", "13039"),
    ("Local Area Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, paragraph 26", "13063"),
    ("Commercial Banks – Branch Authorisation Directions, 2025, updated on 1 October 2026, paragraphs 88 to 101", "13164"),
    ("Small Finance Banks – Branch Authorisation Directions, 2025, updated on 1 October 2026, paragraphs 77 to 90", "13132"),
    ("Payments Banks – Branch Authorisation Directions, 2025, updated on 1 October 2026, paragraphs 55 to 70", "13102"),
    ("Local Area Banks – Branch Authorisation Directions, 2025, updated on 1 October 2026, paragraphs 55 to 74", "13084"),
    ("Urban Co-operative Banks – Branch Authorisation Directions, 2025, paragraphs 72 to 74", "13204"),
    ("Rural Co-operative Banks – Branch Authorisation Directions, 2025, paragraphs 37 to 39", "13205"),
]]

CSS = (".sd-l{margin:6px 0 0;padding-inline-start:20px}.sd-l li{margin:4px 0}.sd-m{width:100%;font:inherit;min-height:18em}"
       ".tt.sd-t th,.tt.sd-t td{text-align:start;white-space:normal}")


def tools(ui):
    fs, sel, chk, t = ui.fs, ui.sel, ui.chk, ui.tool
    A, W = RULE["age"], RULE["reply"]
    form = (
        fs("Who needs the visit",
           sel("age", "Their age", [("pick", "Choose"), ("over", f"{A + 1} or older"), ("at", f"{A}"), ("under", f"Under {A}")])
           + sel("ill", "Illness or disability", [("none", "None"), ("cert", "Yes, with a doctor’s certificate"), ("nocert", "Yes, but no certificate yet"), ("eye", "Cannot see, or sees very little")])
           + sel("bank", "Kind of bank", [("com", "Government, private or foreign bank"), ("sfb", "Small finance bank"), ("pay", "Payments bank"), ("rrb", "Regional rural bank (gramin bank)"),
                                          ("ucb", "Urban co-operative bank"), ("rcb", "State or district co-operative bank"), ("lab", "Local area bank"), ("ns", "Not sure")])
           + sel("st", "Where are you now?", [("new", "I want to ask for it"), ("none", "I asked, but got no clear answer"), ("no", "The bank said no"), ("chg", "The charge is not what I was told")]))
        + fs("What they need at home",
             chk("cout", "Cash brought home") + chk("cin", "Cash picked up, to put in the account") + chk("chq", "Cheques picked up") + chk("dd", "A demand draft brought home")
             + chk("kyc", "KYC papers picked up") + chk("life", "Life certificate for the pension"), note="Tick what you need. It goes in your letter."))
    return [dict(
        slug=SLUG, group="money", order=53, who=["senior", "disability"],
        name="Bank services at home for seniors",
        title="Bank services at home for seniors: how to ask",
        blurb="Parent can’t go to the bank? See if RBI’s rule on home visits covers them, what to ask the bank, and a letter to copy.",
        desc=f"Is your parent over {A}, or too unwell to go to the bank? See which services RBI asks banks to give at home, what to ask about charges, and a letter to copy.",
        keywords=["doorstep banking", "bank services at home for senior citizen", "doorstep banking for senior citizens", "bank home visit for old people", "life certificate at home",
                  "cash delivery at home bank", "bank refused doorstep banking", "doorstep banking charges", "bedridden bank account", "ghar par bank seva"],
        h1="Can the bank come home for a senior or unwell person?",
        lede=f"Often, yes. RBI asks most banks to serve people over {A}, and people with a certified illness or disability, at home. Answer four questions. You see what the rule says, what to ask, "
             "and a letter you can copy.",
        form=form, script="t/senior-doorstep.js", css=CSS, data=RULE, layout="stack",
        example={"age": "over", "ill": "none", "bank": "com", "st": "new", "cout": "true", "life": "true"},
        empty="Choose the person’s age.",
        out_title="Your answer",
        next=[("life-certificate-due-checker", "When is the life certificate due?", "en"),  # round-111
              ("bank-complaint-escalation", "Bank not replying? When to go to the RBI Ombudsman", "en"),
              ("kyc-update-due-checker", "When is KYC due?", "en"),
              ("nomination-planner", "Check the nominees while you are at it", "en"),
              ("parents-tax-concierge", "Handle a parent’s taxes", "en"),
              ("ayushman-70-checker", "Ayushman hospital card at 70: who gets it", "en")],  # round-109
        assume="Based on RBI’s rules in force on 28 December 2026. Each bank has its own policy, list of branches and charges, which we have not read.",
        small="Information, not advice. Not connected with RBI or any bank.",
        sections=[
            ("A worked example", f"<p>Kamala is 76. She finds it hard to walk. She needs cash each month, and her life certificate is due.</p>" + ui.bullets([
                f"She is over {A}, so she is in the group RBI names. She needs no doctor’s certificate.",
                "Cash brought home and a life certificate are both on RBI’s list.",
                "Her son finds the bank’s list of branches on its website, and asks what each visit costs.",
                "He gives the branch the letter from this page and gets a stamped copy.",
                f"If there is no reply in {W} days, she can go to the RBI Ombudsman, free."])),
            ("Who can ask", ui.table(["Person", "Named in RBI’s rule?"], [
                [f"More than {A} years old", "Yes. No certificate is mentioned"],
                ["Any age, with a long illness or a disability", "Yes, if it is medically certified"],
                ["Cannot see, or sees very little", "Yes"],
                [f"Under {A} and well", "No. The bank may still offer it for a charge"]], "sd-t")),
            ("What the rule asks of each kind of bank", ui.table(["Bank", "Home visits"], [
                ["Commercial, small finance, payments and regional rural banks", "Must make “concerted efforts”. The bank decides at which branches the service is a must, and where it only tries its best. It must publish this"],
                ["Local area banks", "Must offer it and publish the list, but the rule gives no age and no list of services"],
                ["Urban and rural co-operative banks", "The bank’s choice"]], "sd-t")
             + "<p>So this is a strong reason to ask, but not a promise that someone will come on the day you want.</p>"),
            ("Ask about the charge first", "<p>RBI’s rule sets no amount. The bank must print its charges in its brochure and on its website. Ask:</p>" + ui.bullets([
                "What is the charge for one visit, and is GST extra?",
                "Is it for each visit, or for each service?",
                f"Is it lower or free for people over {A}, or for a disability?",
                "What is the least and the most cash for one visit?",
                "How many days after I ask will someone come?"])),
            ("Stay safe", ui.bullets([
                "Book only through the branch, or the number on the bank’s own website or passbook. Never through a link in a message.",
                "Ask for the visitor’s ID, and ring the branch to check before you open the door.",
                "Get a receipt before you hand over cash or a cheque.",
                "Never tell anyone a PIN, password or OTP that you did not ask for yourself.",
                "Have a family member or neighbour with you."])),
            ("If nobody can come", "<p>RBI has another rule for someone too old or ill to sign or go to the bank. They can put a thumb impression on a cheque or withdrawal form. If even that is not possible, a mark will do. "
             "Two independent witnesses must confirm it, one of them a bank official. The person can also say who will collect the money. Ask the branch how it does this.</p>"),
            ("Questions", ui.faq([
                ("Can the bank refuse?", "It can say that your branch is not one where the service is a must. Ask for that in writing, and for the nearest branch on its list."),
                (f"My father is exactly {A}. Does he count?", f"RBI says “more than {A} years of age” and does not explain it. Ask the bank. With a certified illness or disability, age does not matter."),
                ("Can I ask for cash by phone?", "Not by a phone call alone. For the banks whose rules we read on this, cash is brought against a cheque or a request made in a secure way, such as net banking."),
                ("When does cash picked up at home reach the account?", "The same day or the next working day, depending on when it was collected. The bank must give a receipt. We read this for commercial, small finance, payments and local area banks."),
                ("Who is responsible if the bank’s agent makes a mistake?", "For those same banks, the agreement with you must say that the bank is responsible for its agent."),
                ("How soon must they come?", "We found no time limit in RBI’s rules, so ask the bank for its own."),
                ("Can a family member make the request?", "The letter can be signed by the account holder and carried by you. For anything more, ask the bank what authority it needs."),
                ("How do I complain?", f"To the bank first, in writing. If it says no, or {W} days pass with no reply, " + t("bank-complaint-escalation", "see how to go to the RBI Ombudsman") + "."),
                ("Is anything I type sent?", "No. The answer and the letter are made in your browser. Do not put an account number in the letter until you hand it to the bank."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
