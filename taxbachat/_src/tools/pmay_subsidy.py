"""PMAY-U 2.0 Interest Subsidy Scheme: does a home loan fit, and a letter to the lender (round 109 H36, English only).
Script: static/t/pmay-subsidy.js. Tests: tests/pmay_subsidy.json. CSS prefix: pms-. Near it: home-purchase-path.

Opened on www.pib.gov.in, 28 December 2026:
A. PRID 2147921 (24 July 2025, Parliament reply): "under ISS vertical, a maximum release of interest subsidy of 1.80 lakh is provided to eligible beneficiaries having income up to
   9 lakh. Home loan value up to 25 lakh for property value up to 35 lakh with carpet area up to 120 sqm. is eligible for a subsidy at 4.0% on first 8 lakh for a tenure up to 12
   years. The subsidy is released in 5 yearly instalments in loan accounts of beneficiary provided loan is active at the time of release of subsidy and more than 50% principal is
   outstanding. Prospective beneficiaries can apply on unified web portal". Also: the older CLSS ended on 31.03.2021 (MIG) and 31.03.2022 (EWS/LIG).
B. PRID 2225505 (9 February 2026, Parliament reply): the same limits, "having a loan tenure of more than five years"; 312.38 crore released to 70,638 people so far.
C. NoteId 160000 (16 September 2026): "covers loans sanctioned and disbursed on or after 1st September 2024 ... for purchase, repurchase or construction of houses"; PMAY-U 2.0 "is being
   implemented from 2024 to 2029"; the older PMAY-U "extended until 30th September 2026" to finish sanctioned homes. Of PMAY-U: "A beneficiary family ... includes a husband, wife, and
   unmarried sons and/or unmarried daughters", "An adult earning member, regardless of marital status, is considered a separate household", "mandates ownership or co-ownership of houses in the name of women".
D. PRID 2043924 (9 August 2024, Cabinet): "having no pucca house anywhere in the country"; statutory towns and notified planning areas; "in next 5 years"; 5-yearly instalments.
NOT opened (network): pmay-urban.gov.in, pmaymis.gov.in, mohua.gov.in, nhb.org.in. So these are questions for the lender, not rules, on the page: the woman-owner condition for a loan
subsidy, earlier housing help (a 20-year bar appears only in search summaries), the papers, the last date, and how the 1.80 lakh is worked out."""

SLUG = "pmay-interest-subsidy-checker"
VERIFIED = "2026-12-28"
RULE = dict(inc=900000, loan=2500000, price=3500000, sqm=120, first=800000, rate=4, yrs=12, least=5, most=180000, parts=5, start="1 September 2024", ft=10.7639)
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
SRC = [
    ("PMAY-U: The Story of Housing, Inclusion and Empowerment, 16 September 2026 (PIB)", "https://www.pib.gov.in/PressNoteDetails.aspx?NoteId=160000&ModuleId=3&reg=3&lang=1"),
    ("Reply in Parliament on PMAY-U 2.0 and its Interest Subsidy Scheme, 9 February 2026 (PIB)", PIB + "2225505"),
    ("Subsidy to beneficiaries of Pradhan Mantri Awas Yojana, reply in Parliament, 24 July 2025 (PIB)", PIB + "2147921"),
    ("Cabinet approves Pradhan Mantri Awas Yojana-Urban 2.0, 9 August 2024 (PIB)", PIB + "2043924"),
]
CSS = (".pms-l{margin:6px 0 0;padding-inline-start:20px}.pms-l li{margin:4px 0}.pms-m{width:100%;font:inherit;min-height:16em}"
       ".tt.pms-t th,.tt.pms-t td{text-align:start;white-space:normal}")


def tools(ui):
    fs, fld, sel, inr, R = ui.fs, ui.fld, ui.sel, ui.inr, RULE
    ft = int(R["sqm"] * R["ft"])
    form = (
        fs("Your family",
           fld("faminc", "Family income a year", "You, your husband or wife, and children who are not married", "7,00,000")
           + sel("own", "Does anyone in the family own a pucca house?", [("pick", "Choose"), ("no", "No, nowhere in India"), ("yes", "Yes")], "A solid, all-weather house")
           + sel("past", "Government help for a house before?", [("no", "No"), ("yes", "Yes, or not sure")]))
        + fs("The home",
             sel("town", "Is it in a town or city?", [("yes", "Yes"), ("ns", "Not sure"), ("no", "No, in a village")])
             + fld("price", "Value of the home", "The full price", "30,00,000")
             + fld("area", "Carpet area", "The floor space inside the walls", "650", dec=True)
             + sel("unit", "Measured in", [("ft", "Square feet"), ("m", "Square metres")]))
        + fs("The loan",
             fld("loan", "Home loan", "", "20,00,000")
             + fld("ten", "Years to repay", "", "15", dec=True)
             + sel("when", f"Loan approved and paid out on or after {R['start']}?", [("not", "Not taken yet"), ("yes", "Yes"), ("no", "No, before that")])))
    return [dict(
        slug=SLUG, group="money", order=16, who=["home"],
        name="PM Awas home loan subsidy checker",
        title="PM Awas home loan subsidy: do you qualify?",
        blurb="Buying a first home in a town? See if the PM Awas interest subsidy may fit your income, home and loan, and get a letter for the lender.",
        desc=f"Buying a first home? Check your income, home value, carpet area and loan against the PM Awas Urban 2.0 interest subsidy, with a letter to ask your lender.",
        keywords=["pmay interest subsidy", "pm awas yojana home loan subsidy", "pmay urban 2.0 eligibility", "pmay subsidy 1.80 lakh", "home loan subsidy", "pradhan mantri awas yojana income limit",
                  "pmay carpet area limit", "interest subsidy scheme iss", "clss pmay", "ghar loan subsidy"],
        h1="Can I get the PM Awas subsidy on my home loan?",
        lede=f"You may, if it is your family’s first solid house, in a town, and the family earns up to {inr(R['inc'])} a year. The most it pays is {inr(R['most'])}, over {R['parts']} years. Check each limit here.",
        form=form, script="t/pmay-subsidy.js", css=CSS, data=RULE, layout="stack",
        example={"faminc": "700000", "own": "no", "price": "3000000", "area": "650", "unit": "ft", "loan": "2000000", "ten": "15", "when": "not"},
        empty="Enter the family income, the home and the loan.",
        out_title="Does your loan fit?",
        next=[("home-purchase-path", "Buying a home: the cash you need and the steps in order", "en"),
              ("home-loan-eligibility-calculator", "How big a home loan you can get"),
              ("home-loan-tax-calculator", "Tax benefit on the home loan"),
              ("flat-gst-checker", "GST on the flat", "en")],
        assume=f"Limits as in the government’s notes read on 28 December 2026. One square metre is {R['ft']} square feet, so {R['sqm']} square metres is about {ft:,} square feet.",
        small="Information, not advice. TaxBachat is not a government site and is not connected with the scheme or any lender. The lender and the scheme authority decide.",
        sections=[
            ("A worked example", f"<p>Imran and Sana earn {inr(700000)} a year together. They own no house. They want a {inr(3000000)} flat in a town, with 650 square feet inside, and a {inr(2000000)} loan for 15 years.</p>" + ui.bullets([
                f"Income is under {inr(R['inc'])}. The price is under {inr(R['price'])}. The loan is under {inr(R['loan'])}.",
                f"650 square feet is about 60 square metres, under {R['sqm']}.",
                f"So every limit fits. Only the first {inr(R['first'])} of the loan counts for the subsidy.",
                f"They may get up to <b>{inr(R['most'])}</b>, in {R['parts']} yearly parts put into the loan account. If the parts are equal, that is {inr(R['most'] // R['parts'])} a year."])),
            ("The limits", ui.table(["What", "Limit"], [
                ["Family income a year", f"Up to {inr(R['inc'])}"],
                ["Other house", "The family has no pucca house anywhere in India"],
                ["Place", "A town or city, or a notified planning area"],
                ["Value of the home", f"Up to {inr(R['price'])}"],
                ["Carpet area", f"Up to {R['sqm']} square metres (about {ft:,} square feet)"],
                ["Home loan", f"Up to {inr(R['loan'])}, for more than {R['least']} years"],
                ["Loan date", f"Approved and paid out on or after {R['start']}"],
                ["Subsidy", f"{R['rate']}% on the first {inr(R['first'])}, for up to {R['yrs']} years, and never more than {inr(R['most'])} in all"],
            ], "pms-t")),
            ("How the money comes", ui.bullets([
                f"In {R['parts']} yearly parts, into your loan account. You do not get cash.",
                "At each part, the loan must be running and more than half of it must still be unpaid.",
                "So a big early payment can cost you a later part. Ask the lender before you prepay."])),
            ("Is it still open?", "<p>Yes, from what we read. The government said in September 2026 that PM Awas Urban 2.0 runs from 2024 to 2029. We did not find a last date for loans, so ask the lender.</p>"
             "<p>Do not mix it up with two older things. The first interest subsidy (CLSS) ended in March 2021 and March 2022. The first PM Awas Urban scheme had until 30 September 2026 to finish homes already approved.</p>"),
            ("Papers to keep ready", "<p>The notes we read do not list the papers. Ask the lender for its list. These are likely:</p>" + ui.bullets([
                "proof of the whole family’s income",
                "a signed statement that no one in the family owns a pucca house",
                "the sale agreement, with the price and the carpet area",
                "the loan approval letter and the loan account statement"])),
            ("Stay safe", ui.bullets([
                "Apply only through your lender or the scheme’s own portal. Type the address pmay-urban.gov.in yourself.",
                "Pay no one who promises to get the subsidy approved.",
                "Never share an OTP, PIN or password with a caller."])),
            ("Questions", ui.faq([
                ("Must a woman be an owner?", "The government says PM Awas homes must be owned or co-owned by a woman of the family. We could not confirm if this holds for the loan subsidy too. Ask the lender before you register the home."),
                ("Who is the family?", "Husband, wife and children who are not married. The government’s note on the first scheme treats an earning adult child as a separate family. Ask if the lender does the same."),
                ("We had help for a house many years ago.", "Ask first. An earlier housing benefit may rule you out for some years. We could not open the rule to confirm how long."),
                ("The home is just over a limit. Can I still try?", "The published limits do not mention any leeway. Do not let anyone write a lower price or area to fit: a false paper can cost you the subsidy and more."),
                ("Is it for a resale flat, or building my own?", "The note covers buying, buying a resale home, and building."),
                ("What about a village home?", "This scheme is for towns. There is a separate PM Awas scheme for villages. Ask the village council."),
                ("Is anything I type sent anywhere?", "No. The check and the letter are made in your browser. This page never asks for an ID, phone or account number."),
            ])),
            ("What we read, and what to confirm", "<p>We read the government’s press notes and replies in Parliament listed below. We could not open the scheme’s portal or its full guidelines. "
             "<b>Get the lender’s answer in writing before you count on this money.</b></p>"),
        ],
        sources=SRC, verified=VERIFIED,
    )]
