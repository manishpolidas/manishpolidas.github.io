"""Missing TDS chaser: tax was cut from a payment to you (salary, interest, fees, rent, a property sale) but does not
show in Form 26AS or the AIS. You say who deducted it, how much, for which quarter and what proof you hold; the page
gives the likely cause, three polite letters that step up, the evidence to keep and calendar reminders to follow up.
Script: static/t/missing-tds.js. Tests: tests/missing_tds.json. CSS prefix: mt-. English only (round 67).

What is read, and where (Gazette text of the Income-tax Act, 2025; Income-tax Rules, 2026):
  - Section 390(5), page 396: TDS "paid to the Central Government shall be treated as payment of tax on behalf of the
    person (a) from whose income such tax has been deducted". The Finance Act, 2026 text read does not change it.
  - Section 401, page 424, "Bar against direct demand on assessee": "the assessee shall not be called upon to pay the
    tax himself to the extent to which tax has been deducted from that income."
  - Rule 203(1) and (8): credit is given "on the basis of information relating to deduction ... furnished by the
    deductor" and the claim in the return, subject to verification.
  - Rule 215 Table: certificates in Form No. 130 (salary, section 392), Form No. 131 (other TDS), Form No. 132 (TDS
    paid with a challan-cum-statement in Form No. 141, rule 218(5)); rule 215(3): a duplicate on request.
  How the department applies section 401 when a deductor kept the money is not set out in the text read: the page
  says so and does not promise credit. The follow-up gaps (15 and 30 days) are this page's suggestion, not law.
"""
import re

import config as C

VERIFIED = "2026-12-26"
ACT = ("Income-tax Act, 2025 as published in the Gazette of India (Extraordinary, Part II, Section 1): sections 390(5) "
       "and 401 (e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rules 203, 215 and 218(5) (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

WHO = [("emp", "My employer (salary)"), ("bank", "A bank or post office (interest)"),
       ("client", "A client or company paying my fees"), ("tenant", "My tenant (rent)"),
       ("buyer", "The buyer of my property"), ("other", "Someone else")]
CERT = dict(emp="Form No. 130 (old Form 16)", bank="Form No. 131 (old Form 16A)", client="Form No. 131 (old Form 16A)",
            tenant="Form No. 132 if they paid it with a challan-cum-statement in Form No. 141, otherwise Form No. 131",
            buyer="Form No. 132 if they paid it with a challan-cum-statement in Form No. 141, otherwise Form No. 131",
            other="the TDS certificate (Form No. 131, or 130 for salary)")
# round-83: TDS of 2025-26 and earlier stays with the 1961 Act's certificates (section 536(2)(c))
_16A = "the TDS certificate (Form 16A, or the one that goes with their challan-cum-statement)"
CERT_OLD = dict(emp="Form 16", bank="Form 16A", client="Form 16A", tenant=_16A, buyer=_16A,
                other="the TDS certificate (Form 16A, or 16 for salary)")
EVID = [("e_cert", "TDS certificate from them"), ("e_slip", "Payslip, interest statement or invoice showing the TDS"),
        ("e_bank", "Bank statement showing the net amount received"), ("e_deal", "Contract, rent or sale agreement"),
        ("e_mail", "An email or letter from them about the TDS")]

# round-96: the first question, and where each answer other than "not there" goes (static/t/missing-tds.js HELP)
SYM = [("", "Choose what you see"), ("miss", "Not there, or less than they cut"), ("year", "There, but in a different year"),
       ("name", "On my PAN, but someone else’s income"), ("alien", "An entry I don’t recognise"),
       ("many", "Several don’t match, or I’m not sure")]

CSS = (".mt-s .fld{display:block}.mt-s label{display:block;margin-bottom:8px}.mt-s select{width:100%}"
       ".mt-l{margin:8px 0 0;padding-inline-start:20px}.mt-l li{margin:4px 0}.mt-m{width:100%;font:inherit;min-height:13em}"
       ".mt-k{margin:6px 0 12px}")


def tools(ui):
    fs, sel, fld, chk, tool = ui.fs, ui.sel, ui.fld, ui.chk, ui.tool
    # Round 96 F6: what you see comes first; the chaser's own boxes (#mt-q) open for "not there", or when a link fills them.
    form = (
        fs("What is wrong", '<div class="mt-s">' + sel("sym", "What do you see in Form 26AS or the AIS?", SYM, pick="") + "</div>")
        + '<div id="mt-q" hidden>'
        + fs("The missing TDS",
             fld("amt", "TDS they cut")
             + fld("shown", "TDS from them in Form 26AS or AIS", "0 if it is not there at all")
             + sel("who", "They are", WHO, pick="client")
             + sel("yr", "Tax year", [("2026-27", "2026-27"), ("2025-26", "2025-26")], pick="2026-27")
             + sel("q", "Quarter it was cut in", [("q1", "April to June"), ("q2", "July to September"),
                                                   ("q3", "October to December"), ("q4", "January to March")], pick="q2")
             + sel("age", "How long since the quarter ended?", [("lt2", "Under two months"), ("gt2", "Two months or more")],
                   pick="gt2")
             + sel("pan", "Did they have your correct PAN?", [("yes", "Yes"), ("no", "No, or they had a wrong one"),
                                                             ("ns", "Not sure")], pick="yes"))
        + ui.opt("Names for the letters",
                 fld("dname", "Their name (optional)", "Goes into the letters only. Not saved or shared", "e.g. ABC Pvt Ltd",
                     kind="text")
                 + fld("tan", "Their TAN, if you know it (optional)", "On a TDS certificate or invoice", "e.g. MUMA12345B",
                       kind="text")
                 + fld("you", "Your name for the letters (optional)", "", "e.g. Priya Sharma", kind="text"))
        + ui.opt("Proof you hold, and the date of letter 1", "".join(chk(k, lab) for k, lab in EVID)
                 + ui.date("start", "Letter 1 sent on", "Blank is today; reminders are 15 and 30 days later"))
        + "</div>"
    )
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave", form)

    t = dict(
        slug="missing-tds-chaser", group="filing", order=48,
        name="Missing TDS chaser",
        blurb="TDS cut from your pay, rent, fees or sale price but not in Form 26AS? See the likely cause and get polite "
              "letters that step up, an evidence list and reminders.",
        keywords=["tds not in 26as", "tds missing", "tds not reflecting", "tds not deposited", "employer deducted tds not "
                  "deposited", "tds mismatch", "form 16 not matching 26as", "tds credit", "letter to deductor",
                  "tds not showing in ais", "section 401", "tenant tds", "buyer tds"],
        h1="Missing TDS chaser: tax cut but not in Form 26AS",
        lede="Your employer, bank, client, tenant or buyer cut tax from what they paid you, but it is not in your Form "
             "26AS or AIS. Say what you see. If the TDS is missing, you get the likely cause, three polite letters, the "
             "proof to keep and reminders. If it is something else, you get the right page. Nothing leaves your browser.",
        desc="TDS cut but missing from Form 26AS or AIS? See the likely cause, get polite letters that step up, an "
             "evidence list and follow-up reminders.",
        form=form, script="t/missing-tds.js", css=CSS, layout="stack",
        data=dict(who=dict(WHO), cert=CERT, certOld=CERT_OLD, evid=[[k, lab] for k, lab in EVID],
                  due=[C.TAX_YEAR, C.DEADLINES["itr"]["iso"], C.DEADLINES["itr"]["long"], C.DEADLINES["itrbiz"]["long"]]),
        example={"sym": "miss", "who": "client", "dname": "ABC Pvt Ltd", "amt": 18000, "shown": 0, "q": "q2", "yr": "2026-27",
                 "pan": "yes", "age": "gt2", "e_slip": "1", "e_bank": "1"},
        empty="Choose what you see in Form 26AS or the AIS.",
        out_title="Why it may be missing, and what to send",
        assume="The causes are the usual ones, not a finding about your deductor. The 15 and 30 day gaps between letters "
               "are a suggestion, not a rule. The page does not see your Form 26AS, TRACES or the deductor’s records.",
        small="Information, not advice. Whether you get credit for TDS that was cut but never paid to the government "
              "depends on the department’s processing and your proof; see “What the law says” below.",
        sections=[
            ("What the law says", "<p>TDS that is paid to the government counts as tax paid on behalf of the person "
             "whose income it was cut from (section 390(5) of the Income-tax Act, 2025: tax “paid to the Central "
             "Government shall be treated as payment of tax on behalf of the person … from whose income such tax has "
             "been deducted”). And section 401 says that where tax is deductible, “the assessee shall not be called "
             "upon to pay the tax himself to the extent to which tax has been deducted from that income.”</p>"
             "<p>But credit in your return is given on the basis of what the deductor reports (rule 203(1) and (8) of "
             "the Income-tax Rules, 2026). So the fastest fix is nearly always the deductor filing or correcting its "
             "TDS statement. If it cut the tax and never paid it, section 401 is your argument against being asked to "
             "pay that tax again; how the department applies it in your case (for example after you show proof) is "
             "not set out in the text we read, so keep every proof and raise it through the portal’s grievance "
             "option or with your Assessing Officer.</p>"),
            ("The certificate to ask for", ui.bullets([
                "Salary: Form No. 130 (it replaces Form 16).",
                "Interest, fees, commission and most other TDS: Form No. 131 (it replaces Form 16A).",
                "TDS paid through a challan-cum-statement in Form No. 141 (some payments by individuals, such as some "
                "property purchases and rent): Form No. 132.",
                "TDS cut in 2025-26 or earlier: Form 16 for salary and Form 16A for most other TDS, the 1961 Act’s certificates.",
                "Lost it? The deductor may issue a duplicate on request (rule 215(3)).",
            ]) + "<p>Form numbers from rule 215 of the Income-tax Rules, 2026. Which payments use Form No. 141 is in "
                 "rule 218(5); we have not mapped each one here.</p>"),
            ("Where to check", "<p>Log in to the e-filing portal (type incometax.gov.in) and open Form 26AS and the "
             "AIS. The AIS also lets you give feedback on an entry. Check again after the deductor says it has filed or "
             f"corrected its statement. See {tool('tds-reconciliation', 'TDS reconciliation')} and the "
             f"{tool('ais-matcher', 'AIS matcher')} to match the rest of your TDS.</p>"),
            ("Questions", ui.faq([
                ("Should I claim the TDS in my return even though it is not in Form 26AS?", "You can claim it with "
                 "your proof, but processing usually allows only what Form 26AS shows, so expect a smaller refund or a "
                 "demand until the deductor fixes it. Then you can ask for rectification."),
                ("The deductor has closed down or will not reply. What now?", "Keep the proof that tax was cut and "
                 "raise a grievance on the e-filing portal, quoting section 401. Whether credit follows is for the "
                 "department; this page cannot promise it."),
                ("Is anything I type here saved?", "No. The fields are not saved or put in a share link. The calendar "
                 "file is made in your browser."),
            ])),
        ],
        next=[("tds-reconciliation", "Match all your TDS with Form 26AS"),
              ("itr-without-form-130", "No salary certificate at all? File without it", "en"),  # round-103 itr-without-form-130
              ("salary-certificate-correction", "Salary certificate wrong too? What to ask your employer", "en"),  # round-102 salary-certificate-correction
              ("ais-matcher", "Match the AIS with what you will declare"),
              ("tds-credit-year-mismatch-helper", "TDS shows in a different year? Which return takes it", "en"),  # round-80 tds-credit-year-mismatch-helper
              ("crypto-tds-credit-reconciler", "Crypto sales? Match the 1% TDS on them", "en"),  # round-77 crypto-tds-credit-reconciler
              ("after-filing-second-look", "Return filed by someone else? Give it a second look", "en"),
              ("strange-entry-on-my-pan", "An AIS entry on your PAN that isn’t yours? Sort it", "en"),  # round-68 strange-entry-on-my-pan
              ("wrong-tax-payment-fixer", "Tax paid under the wrong year, head or PAN? Wrong tax payment fixer", "en"),  # round-69 wrong-tax-payment-fixer
              ("tds-credit-in-other-name-helper", "TDS on your PAN but the income is someone else’s? Move the credit", "en"),  # round-71 tds-credit-in-other-name-helper
              ("tds-certificate-tracker", "Which TDS certificates are due or late?", "en")],  # round-72 tds-certificate-tracker
        sources=[ACT, RULES], verified=VERIFIED,
    )
    return [t]
