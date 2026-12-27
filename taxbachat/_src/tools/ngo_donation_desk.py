"""Donation statement and certificate desk (round 82, English only): an NGO approved under section 354 (old 80G) checks its donor list, sees the
due date of the statement (Form 113) and the donor certificates (Form 114), and the late fee. donation-deduction-calculator is for the donor.
Script: static/t/ngo-donation-desk.js (CSV reading: TB.cgi in static/t/cgi-core.js). Tests: tests/ngo_donation_desk.json. CSS prefix: ndd-.

PRIVACY: the list holds other people's names, PAN and Aadhaar numbers. Every field is data-nosave data-noshare: nothing is written to
localStorage or put in a link. The copied text and the downloaded problem list hold row numbers only.

Read on 27 December 2026:
  - Income-tax Act, 2025 (egazette 265620), section 354(1), page 374: (e) the statement, (f) "a correction statement for rectification of any
    mistake or to add, delete or update the information", (g) "furnishes a certificate to the donor specifying the amount of donation".
  - section 429, page 449: "a sum of ₹200 for every day during which the failure continues", which shall "(a) not exceed the amount in respect
    of which the failure referred to therein has occurred; (b) be paid before delivering ... the statement or before furnishing the certificate".
  - section 464, page 461: penalty "not ... less than ₹10000 but which may extend up to ₹100000".
  - section 133(4) to (6), page 169: donation "as a sum of money"; "over ₹ 2000 ... only if the payment is made by a mode other than cash"; the
    donor's claim is allowed "only on the basis of the information relating to such donation furnished by such institution or fund".
  - section 355(a), page 376: anonymous donation, no record of the giver's name and address; section 337 Table Sl. No. 1, page 361.
  - Income-tax Rules, 2026 as first notified, rule 190: Form No. 113 for each financial year; (3) add up "all the donations of the same nature
    paid by that person", joint donors in proportion or "equally"; (4) electronically; (6) and (8) both "on or before the 31st May".
  - Finance Act, 2026 (egazette 271439): searched; sections 133, 354, 429 and 464 are not amended.
Not confirmed, hedged on the page: (a) the columns of Form 113 and the ID types it takes (the form was not in the text read); (b) whether the fee
runs once or separately for the statement and the certificates, or for each certificate (both readings shown); (c) how the days are counted (from
the day after the due date to the filing day); (d) a fee on a correction statement; (e) for 2025-26, Forms 10BD and 10BE and section 234G are general
knowledge; (f) 31 May 2026 was a Sunday: whether the next working day was in time."""
import re

VERIFIED = "2026-12-27"
SLUG = "donation-statement-and-certificate-desk"
ACT = ("Income-tax Act, 2025: section 354(1), the statement and certificate (Gazette page 374); section 429, the late fee (page 449); section 464, "
       "the penalty (page 461); section 133(4) to (6), the donor’s deduction (page 169)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rule 190, Form 113 and Form 114",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

# The Act's own figures (sections 429(1), 464 and 133(5)); not Budget figures.
FEE_DAY, PEN_MIN, PEN_MAX, CASH_MAX = 200, 10000, 100000, 2000
CSS = ".ndd-w .small{margin:6px 0}"
SAMPLE = "\n".join([
    "Name,ID type,ID number,Address,Date,Amount,Mode,Nature",
    "Sample Donor One,PAN,ABCPD1234F,12 Lake Road Pune,10/06/2026,25000,Bank,Other",
    "Sample Donor One,PAN,ABCPD1234F,12 Lake Road Pune,12/12/2026,15000,UPI,Other",
    "Sample Donor Two,PAN,ABCD1234F,4 Hill Street Nashik,02/08/2026,50000,Cheque,Corpus",
    "Sample Donor Three,PAN,AAAPS5678K,,15/09/2026,5000,Cash,Other",
    "Sample Donor Four,,,9 Park Lane Thane,05/04/2027,10000,Bank,Other",
])


def tools(ui):
    form = (
        ui.fs("Your donor list",
              '<p class="small"><b>Donor details stay on this page.</b> Your browser reads the list here. It is not uploaded, saved or put in a link, '
              "and it is gone when you close or reload the page.</p>"
              '<p><label class="btn">Choose a CSV file<input type="file" class="ndd-in" accept=".csv,.txt,text/csv,text/plain" '
              'aria-label="Choose your donor list CSV" hidden></label> '
              '<button type="button" class="btn ghost small ndd-clear">Clear the list</button></p>'
              '<p class="small ndd-st" role="status" aria-live="polite"></p>'
              + ui.area("csv", "Or paste the list", "One donation on each line, with column names on top: name, ID type, ID number, address, "
                        "date, amount, mode, nature", "Name,ID type,ID number,Address,Date,Amount,Mode,Nature", rows=6)
              + ui.fld("tot", "Total donations, if you have no list", "Used only to cap the fee when no list is given", "5,00,000"))
        + ui.fs("Year and dates",
                ui.sel("fy", "Year the donations came in", [("2026-27", "2026-27"), ("2025-26", "2025-26")],
                       "1 April to 31 March", pick="2026-27")
                + ui.date("sd", "Statement filed on", "Or the day you plan to. Blank counts as today")
                + ui.date("cd", "Certificates given on", "The last one, or the day you plan to. Blank counts as today")))
    form = re.sub(r"<(input|select|textarea)\b", r'<\1 data-nosave data-noshare autocomplete="off"', form).replace("data-noshare spellcheck", "spellcheck")
    return [dict(
        slug=SLUG, group="business", also=["filing"], order=50, who=["give"],
        name="Donation statement and certificate desk",
        title="Form 113 and 114 for NGOs: donor list check and late fee",
        desc="Donation statement and certificate desk for NGOs with 80G approval: check your donor list, see Form 113 and 114 due dates, and the late fee.",
        blurb="For an NGO that gives tax receipts: find mistakes in your donor list, see the two due dates, and the late fee.",
        keywords=["form 113", "form 114", "form 10bd", "form 10be", "80g certificate", "donation statement", "donor list", "ngo donation return", "234g",
                  "section 354", "section 429", "donation certificate"],
        h1="Donation statement and certificate desk",
        lede="An NGO whose donors claim a tax deduction must report the donations to the tax office and give each donor a certificate. Check your donor "
             "list for mistakes before you file, and see what being late costs.",
        form='<div class="ndd-w">' + form + "</div>", script="t/ngo-donation-desk.js", scripts=("t/cgi-core.js",), css=CSS, layout="stack",
        data=dict(fee=FEE_DAY, pmin=PEN_MIN, pmax=PEN_MAX, cash=CASH_MAX),
        example={"csv": SAMPLE, "fy": "2026-27", "sd": "2027-06-10", "cd": "2027-06-10"},
        empty="Add your donor list, or type your total donations.",
        out_title="Your list and dates",
        next=[("accumulate-unspent-ngo-income", "Could not spend 85% this year? Your two options", "en"),
              ("trust-income-application-calculator", "The 85% spending test", "en"),
              ("trust-registration-deadline-checker", "When to renew your registration", "en"),
              ("donation-deduction-calculator", "Donations deduction: what the donor saves")],
        assume="For a charity approved under section 354 of the 2025 Act (old section 80G). The checks find blanks, wrong patterns and repeats. They "
               "cannot tell whether a PAN or Aadhaar number belongs to the donor.",
        sections=[
            ("What you must do", ui.table(["What", "Form", "By"], [
                ["Report the year’s donations to the tax office", "Form 113, filed online (old Form 10BD)", "31 May after the year ends"],
                ["Give each donor a certificate of the amount", "Form 114 (old Form 10BE)", "31 May after the year ends"],
            ]) + "<p>For donations received up to 31 March 2026, the old Act and its forms apply. We have not checked the old rules again for this page.</p>"),
            ("Why the donor cares", "<p>A donor’s deduction is allowed only on the basis of what you report. If a donation is missing or the ID is wrong, "
             "the donor can lose the claim.</p>"),
            ("A worked example", "<p>A trust received ₹5,00,000 in 2026-27. It files the statement and gives the certificates on 10 June 2027, which is "
             "10 days late. At ₹200 a day, the fee is ₹2,000. If the fee is charged separately for the statement and the certificates, it is ₹4,000.</p>"),
            ("How to prepare the list", ui.bullets([
                "Put one donation on each line. The total for each donor is worked out for you.",
                "Add up a donor’s gifts of the same nature. Report corpus gifts apart from others.",
                "Joint donors: split the gift in the share they tell you, or equally if they do not. Use one line for each person.",
                "In a spreadsheet, format the ID column as text, so a 12-digit number is not shortened.",
                "Check the form on the e-Filing portal for the exact columns and the ID types it takes. We could not read the form itself.",
            ])),
            ("Questions", ui.faq([
                ("What if I find a mistake after filing?", "You can file a correction statement to add, delete or change details (section 354(1)(f)). "
                 "Give the donor a corrected certificate too. The Act does not say clearly if a late fee applies to a donor you add later."),
                ("Do cash gifts go in the statement?", "The rule covers all donations you receive. But a donor gets no deduction for a cash gift over "
                 "₹2,000, or for a gift of goods."),
                ("Can there be a penalty as well as the fee?", "Yes. The officer may impose ₹10,000 to ₹1,00,000 for not filing the statement or not "
                 "giving a certificate (section 464)."),
                ("Where does my donor list go?", "Nowhere. It stays in this page until you clear it, reload or close the tab. If you share your screen or print, "
                 "remember that donor names show."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
