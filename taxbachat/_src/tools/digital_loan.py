"""Loan taken through an app: leaving in the cooling-off period, and warning signs (round 93 F19, English only).
Script: static/t/digital-loan.js (after t/eq-common.js for dates). Tests: tests/digital_loan.json. Names no app or lender and never says one is illegal.

Read on www.rbi.org.in on 27 December 2026. The Digital Lending Directions, 2025 (8 May 2025, Id=12848) are now a chapter of the Credit Facilities
Directions, 2025 (BS_ViewMasDirections.aspx?id=): commercial 13156 (updated as on 1 October 2026), small finance 13124, local area 13078, regional rural
13053, urban co-operative 13028, rural co-operative 13002, AIFI 12981, NBFC 12957 (updated as on 15 July 2026). Same conduct text; paragraph numbers below
are the commercial and NBFC ones (AIFI one higher):
    11(1) "explicit option to exit a digital loan by paying the principal and the proportionate APR without any penalty during an initial 'cooling-off
          period' ... determined by the bank ... not being less than one day"
    11(2) "may retain a reasonable one-time processing fee ... shall be disclosed to the customer upfront in KFS"
    10(1) money "always ... into the bank account of the borrower" except "specific end use, provided the loan is disbursed directly into the bank account of
          the end-beneficiary"; "in no case ... a third-party account, including the accounts of LSP"
    10(2) repayment "directly in the bank's account without any pass-through account / pool account of any third party"; 10(5) cash for overdue loans is allowed
    10(4) fees of the app's company "are not charged to or collected from the borrowers separately"
    13(1) apps must "desist from accessing mobile phone resources like file and media, contact list, call logs, telephony functions"; "one-time access" to
          "camera, microphone, location" for sign-up only, with consent
    8(2) "no automatic increase in credit limit unless an explicit request"; 9(1), 9(3) Key Fact Statement and signed papers by email / SMS
    9(4) the lender's website lists its apps; 12(1), 12(2) a named complaint officer on the app and in the KFS; 12(4) 30 days, then cms.rbi.org.in
    18(5) app list "published on the website of the Reserve Bank in an automated manner and the Reserve Bank shall not verify / validate the data"
    18(6) being on it is not "any form of registration, authorization, or endorsement by the Reserve Bank"
APR: Responsible Business Conduct Directions (13140 para 4(3)): "includes interest rate and all other charges". So an APR share may already hold part of the fee:
  the page says so. KFS fees: 13140 para 348(5), fees not in the KFS need "explicit consent".
RBI's home page has the app list under "DLA's deployed by Regulated Entities". It opens on data.rbi.org.in, which we could NOT open: its layout is not
  described. NBFC list: Scripts/BS_NBFCList.aspx ("List of NBFCs and ARCs registered with the RBI"; also those whose registration is cancelled).
Not found: how to count the days of the cooling-off period or of the "proportionate APR"; this chapter for housing finance companies."""
from tools.bank_complaint import OMB

SLUG = "digital-loan-app-checker"
VERIFIED = "2026-12-27"

# ---- RBI figures, quoted in the docstring. VERIFY.md has the row. year: our own day count, not RBI's.
RULE = dict(minDays=1, wait=OMB["wait"], year=365)

_md = lambda i: f"https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id={i}"
HOME = "https://www.rbi.org.in/"
NBFC = "https://www.rbi.org.in/Scripts/BS_NBFCList.aspx"
SRC = [
    ("RBI: Non-Banking Financial Companies – Credit Facilities Directions, 2025, updated on 15 July 2026, paragraphs 8 to 18 (digital lending)", _md(12957)),
    ("RBI: Commercial Banks – Credit Facilities Directions, 2025, updated on 1 October 2026, paragraphs 8 to 18", _md(13156)),
    ("RBI: Commercial Banks – Responsible Business Conduct Directions, 2025, paragraphs 4 and 348 (yearly cost and Key Facts Statement)", _md(13140)),
    ("RBI: Digital Lending Directions, 2025 (8 May 2025), the first version", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12848"),
    ("RBI: list of registered finance companies", NBFC),
]
CSS = (".dl-m{width:100%;font:inherit;min-height:18em}.dl-l{margin:6px 0 0;padding-inline-start:20px}.dl-l li{margin:4px 0}"
       ".tt.dl-t th,.tt.dl-t td{text-align:start;white-space:normal}")
YND = [("dk", "Not sure"), ("yes", "Yes"), ("no", "No")]


def tools(ui):
    fs, fld, sel, seg, chk, date = ui.fs, ui.fld, ui.sel, ui.seg, ui.chk, ui.date
    W = RULE["wait"]
    form = (
        fs("Your loan",
           fld("amt", "Loan amount", "The full amount in the loan papers, not only what reached you", "20,000")
           + fld("apr", "Yearly cost (APR), %", "In the Key Facts Statement, the short sheet that comes with the loan", "36", dec=True)
           + date("dd", "Day the money came")
           + date("xd", "Day you will pay it back", "Blank means today")
           + fld("cool", "Cooling-off days", "In the Key Facts Statement. Leave blank if you can’t find it", "3"))
        + fs("The processing fee",
             fld("fee", "Processing fee", "With tax. Leave blank if none", "400")
             + seg("cut", "Was it cut before the money reached you?", [("yes", "Yes"), ("no", "No")])
             + seg("fk", "Is the fee in the Key Facts Statement?", YND))
        + fs("Check the app",
             seg("name", "Do the papers name a bank or finance company?", YND, "The lender’s own name, not just the app’s")
             + seg("list", "Is the app on RBI’s list?", [("dk", "Not checked"), ("yes", "Yes"), ("no", "No")], "How to look is explained below")
             + sel("got", "Where did the money go?", [("me", "To my own bank account"), ("shop", "To the shop, school or hospital I was paying"),
                                                     ("oth", "To the app’s or someone else’s account"), ("none", "It has not come yet")])
             + sel("pay", "Who are you told to repay?", [("dk", "Not sure"), ("len", "The lender’s own account"), ("oth", "The app’s or a person’s account or UPI")])
             + chk("ph", "The app asked for my contacts, call list, photos or files")
             + chk("sep", "The app asked me to pay it a separate fee")
             + chk("kfs", "I got no Key Facts Statement")
             + chk("lim", "My loan limit was raised without my asking")
             + chk("off", "I can’t find the name of a complaint officer")))
    return [dict(
        slug=SLUG, group="money", order=55, who=["salaried", "biz"],
        name="Loan app: cancel and check",
        title="Loan app: cancel in the cooling-off period",
        blurb="Took a loan on an app and changed your mind? See what it costs to give it back, and which signs do not fit RBI’s rules.",
        desc="Took a loan on an app and want to cancel? See about what you must pay back in the cooling-off period, check warning signs, and copy a letter to the lender.",
        keywords=["loan app cancel loan", "cooling off period loan", "cancel instant loan", "return loan app money", "loan app real or fake", "loan app rbi list",
                  "digital lending rules", "loan app contacts permission", "loan app complaint", "loan app se loan cancel kaise kare"],
        h1="Loan from an app: cancel it, or check it",
        lede="After you take a loan on an app, there is a short time when you can give it back without a penalty. RBI says it must be at least one day. Fill in the "
             "loan to see about what you would pay, and what looks wrong. <b>Act the same day if you can.</b>",
        form=form, script="t/digital-loan.js", scripts=("t/eq-common.js",), css=CSS, data=RULE, layout="stack",
        example={"amt": "20000", "apr": "36", "dd": "2026-12-26", "xd": "2026-12-28", "cool": "3", "fee": "400", "cut": "yes", "fk": "yes", "name": "yes", "list": "dk", "got": "me", "pay": "len", "ph": True},
        empty="Enter the loan amount, its yearly cost and the day the money came.",
        out_title="Give the loan back?",
        next=[("personal-loan-true-cost-calculator", "Keeping the loan? See its true yearly cost", "en"),
              ("loan-recovery-agent-checker", "Threats or calls to your family? Check the rule", "en"),
              ("loan-prepayment-charge-checker", "Cooling-off over? Check the charge for closing early", "en"),
              ("bank-complaint-escalation", "Lender not solving your complaint? Your next step", "en"),
              ("credit-report-error-compensation", "A loan you never took? Fix your credit report", "en"),
              ("online-fraud-money-back-checker", "Lost money to a fake app? Act fast", "en")],
        assume="The cost for the days is the loan × the APR × days ÷ 365. RBI’s text does not say how to count the days, so the lender’s figure may differ a little.",
        small="Information, not advice. Not connected with the RBI, any app or any lender. A warning sign here is a reason to ask, not proof that a lender did wrong.",
        sections=[
            ("A worked example", "<p>Ravi takes a ₹20,000 loan on an app. The yearly cost is 36%. The lender cuts a ₹400 fee, so ₹19,600 reaches him. Two days later he wants to cancel. His papers give 3 days for this.</p>"
             + ui.table(["What", "Amount"], [["Loan to give back", "₹20,000"], ["Cost for 2 days: ₹20,000 × 36% × 2 ÷ 365", "₹39"], ["He pays the lender", "₹20,039"], ["What it cost him, with the fee", "₹439"]], "dl-t")
             + "<p>He must return the full ₹20,000, not just the ₹19,600 he got.</p>"),
            ("How to check the lender", ui.steps([
                ("Find the lender’s name", "It must be in the Key Facts Statement and the agreement. An app is often only a helper for a bank or finance company."),
                ("Look for the app on RBI’s list", f'Open <a href="{HOME}" rel="noopener">rbi.org.in</a> and find the link “DLA’s deployed by Regulated Entities”. DLA means digital lending app. Search for the app’s name.'),
                ("Look for the finance company", f'RBI also has a <a href="{NBFC}" rel="noopener">list of registered finance companies</a>, and one of those whose registration was cancelled.'),
                ("Check the lender’s own website", "It must list the apps it works with. Type the address yourself. Do not use a link the app sends you."),
            ]) + "<p><b>Know the limits.</b> Lenders fill in the app list themselves, and RBI does not check it. Being on it is not RBI’s approval. Not being on it is a reason to ask the lender, not proof of a wrong.</p>"),
            ("What RBI’s rules say about loan apps", ui.table(["Subject", "The rule"], [
                ["Where the money goes", "To your own bank account, or straight to the shop, school or other place you are paying"],
                ["Where you repay", "To the lender’s own account, not through the app’s account. Cash may be collected on an overdue loan"],
                ["Your phone", "No access to your contacts, call list, photos or files. Camera, microphone and location may be used once, for sign-up, if you agree"],
                ["Fees", "The lender pays the app’s company. The app must not collect its own fee from you"],
                ["Your limit", "No increase unless you ask"],
                ["Papers", "A Key Facts Statement, with the yearly cost, fees and the complaint officer’s name"]], "dl-t")),
            ("Questions", ui.faq([
                ("How long is the cooling-off period?", "Each lender sets it. It must be at least one day. Look in your Key Facts Statement."),
                ("Can the lender keep the processing fee?", "Yes, a reasonable one-time fee, if the Key Facts Statement showed it from the start. RBI’s text gives no upper limit."),
                ("Why might the lender’s figure be lower?", "The yearly cost (APR) counts fees as well as interest. So the cost for the days may already hold a part of the fee. Ask the lender for its working."),
                ("The time is over. Am I stuck?", "No. You can still repay early under the ordinary rules. For many floating-rate loans to people there is no charge. For a fixed rate, the lender’s policy decides."),
                ("Should I just delete the app?", "Not before you save the papers and pay what you owe. Deleting the app does not close the loan. You can take back the app’s permissions in your phone’s settings."),
                ("Which lenders do these rules cover?", "Banks, finance companies and some national bodies that RBI regulates. We did not find this chapter in the directions for housing finance companies. A lender outside RBI’s control may not follow them."),
                ("Is anything I type sent or saved?", "Nothing is sent. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
