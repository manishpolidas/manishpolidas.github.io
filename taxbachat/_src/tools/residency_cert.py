"""Preparing to ask for an Indian tax residency certificate (round 78, English only): the tax years a foreign payer's period covers,
what is missing, and the visitor's own notes to copy from. It never produces a form or a certificate.
Script: static/t/residency-cert.js. Tests: tests/residency_cert.json. CSS prefix: rq-.

Read on 27 December 2026:
  - Income-tax Rules, 2026, as first notified, rule 75(3): "An assessee, being a resident in India, for obtaining a certificate of residence for the
    purposes of an agreement referred to in section 159(1) and (2) shall make an application in Form No. 42 to the Assessing
    Officer." Rule 75(4): "on receipt of the application and on being satisfied in this behalf, shall issue a certificate of
    residence in Form No. 43."
  - Rule 75 was replaced on 4 December 2026 (Notification No. 161/2026, Eleventh Amendment). The portal confirms the number and date; the
    official PDF could not be opened. As reproduced by a tax publisher, the same two provisions are now rule 75(7) and (8), Forms 42 and 43.
  - Income-tax Act, 2025 (egazette 265620): section 159(8) (page 188), the mirror rule for non-residents, who need a certificate from
    their own country; section 160(1) (page 189), credit where there is no agreement.
Not settled or not found, hedged on the page: (a) the fields and attachments of Form 42 (the local copy of the Rules has no form
images); (b) whether it is filed online or on paper; (c) how long it takes; (d) the form for a tax year before 2026-27; (e) the old
numbers, Forms 10FA and 10FB, are from general knowledge."""

SLUG = "resident-tax-residency-certificate-prep"
VERIFIED = "2026-12-27"

RULES = ("Income-tax Rules, 2026 as first notified: rule 75(3) and (4), the application in Form 42 and the certificate in Form 43",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
ACT = ("Income-tax Act, 2025: section 159, tax agreements with other countries (Gazette page 188); section 160, countries with no "
       "agreement (page 189)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

CSS = (".rq-l{margin:6px 0 0;padding-inline-start:20px}.rq-l li{margin:4px 0}"
       ".rq-m{width:100%;font:inherit;min-height:18em}.rq-k{margin:6px 0 12px}")


def tools(ui):
    fs, seg, fld, sel, date = ui.fs, ui.seg, ui.fld, ui.sel, ui.date
    y0 = int(ui.TAX_YEAR[:4])
    have = [("yes", "Have it"), ("no", "Not yet")]
    form = (fs("You",
               sel("rq_typ", "Who needs the certificate", [("ind", "Me, an individual"), ("huf", "A Hindu undivided family"),
                                                           ("co", "A company"), ("firm", "A firm or LLP"), ("oth", "Someone else")], pick="ind")
               + seg("rq_pan", "PAN", [("ok", "Working"), ("inop", "Inoperative"), ("no", "No PAN")],
                     "Inoperative usually means it is not linked to Aadhaar. Don’t type the number here")
               + seg("rq_res", "Resident in India for the period?", [("yes", "Yes"), ("ns", "Not sure"), ("no", "No")],
                     "Under Indian tax law, going by days in India"))
            + fs("What the foreign payer needs",
                 fld("ctry_rq", "Country that is asking", "", "Germany", kind="text")
                 + seg("rq_dta", "Does India have a tax treaty with it?", [("yes", "Yes"), ("ns", "Not sure"), ("no", "No")])
                 + sel("rq_inc", "Income you get from there", [
                     ("int", "Interest"), ("div", "Dividends"), ("fee", "Fees or freelance work"), ("roy", "Royalty"), ("sal", "Salary"),
                     ("pen", "Pension"), ("cg", "Gain on selling an asset"), ("biz", "Business profit"), ("oth", "Something else")], pick="int")
                 + date("rq_from", "Period starts", "As the bank or payer asked. Often a calendar year")
                 + date("rq_to", "Period ends"))
            + fs("Papers to hand",
                 seg("rq_ask", "The payer’s request, or its own form", have, pick=1)
                 + seg("rq_days", "Your days in India, with passport pages", have, "For an individual", pick=1)
                 + seg("rq_itr", "Your latest tax return receipt", have, pick=1)
                 + seg("rq_adr", "Proof of your address in India", have, pick=1)))
    return [dict(
        slug=SLUG, group="nri", also=["filing"], order=42, who=["nri", "inv"],
        name="Indian tax residency certificate prep",
        title=f"Indian tax residency certificate: Form 42 prep, FY {ui.TAX_YEAR}",
        blurb="A foreign bank or client wants proof you are tax resident in India? See which tax years to ask for, what is missing and the steps.",
        keywords=["tax residency certificate", "trc india", "form 42", "form 43", "form 10fa", "form 10fb", "certificate of residence",
                  "foreign bank asks tax residency", "rule 75", "dtaa resident"],
        h1="Get ready to ask for an Indian tax residency certificate",
        desc="Foreign bank or client asking for an Indian tax residency certificate? See which tax years to ask for, what is missing, and "
             "the Form 42 and Form 43 steps.",
        lede="A foreign bank, broker or client may ask for proof that you are tax resident in India before it applies a lower treaty rate. "
             "Enter the period it wants to see which Indian tax years to ask for, what you still need, and notes to copy from. "
             "Nothing leaves your browser.",
        form=form, script="t/residency-cert.js", css=CSS, layout="stack",
        example={"ctry_rq": "Germany", "rq_inc": "div", "rq_from": f"{y0}-01-01", "rq_to": f"{y0}-12-31", "rq_ask": "yes", "rq_itr": "yes"},
        empty="Enter the period the foreign payer asked for.",
        out_title="What to ask for",
        next=[("residential-status-calculator", "Check that you are resident, year by year"),
              ("foreign-tax-credit-calculator", "Tax already taken abroad? Work out the credit"),
              ("foreign-income-rupee-converter", "Convert the foreign income to rupees")],
        assume="The page works out tax years and a list of things to gather. It does not decide whether you are resident, and it does not "
               "fill in or file any form.",
        sections=[
            ("How the certificate works", ui.steps([
                ("Check you were resident", "The rule is for a person resident in India. Check each tax year, because it can change."),
                ("Apply in Form 42", "The application goes to your Assessing Officer, the tax officer who handles your PAN. It was long known as Form 10FA."),
                ("The officer decides", "Once satisfied, the officer issues the certificate in Form 43, long known as Form 10FB."),
                ("Send it to the payer", "Along with any form of its own. The payer or its tax office decides whether to use the treaty rate."),
            ]) + "<p>This is rule 75 of the Income-tax Rules, 2026. The rule was rewritten on 4 December 2026. As republished, it keeps Forms 42 and 43, but we could not open the official copy, so check the form on the portal.</p>"),
            ("Good to know", ui.bullets([
                "<b>Years do not match.</b> A calendar year abroad touches two Indian tax years, so you may need both.",
                "<b>A year still running.</b> Residence depends on your days across the whole tax year. The officer may want to wait or ask for more.",
                "<b>No time limit.</b> The rule does not say how soon the certificate must come. Apply well before the payer’s deadline.",
                "<b>Form 41 is a different form.</b> It is for non-residents claiming treaty relief in India.",
            ])),
            ("What we could not confirm", ui.bullets([
                "The exact boxes and attachments in Form 42. The papers listed here are common sense, not the official list.",
                "Whether you file it online or at the office. Look for Form 42 after logging in to the e-filing portal, or ask your Assessing Officer.",
                f"Which form applies for a tax year before {ui.TAX_YEAR}, when the earlier Act and rules were in force.",
            ])),
            ("Questions", ui.faq([
                ("Can this page give me the certificate?", "No. Only the Assessing Officer can. The notes here are for you, so don’t send them to a "
                 "bank as proof."),
                ("Both countries say I am resident. What now?", "The treaty usually has a tie-breaker. Take advice before you apply, as the "
                 "answer affects tax in both places."),
                ("I live abroad. Do I need this one?", "Probably not. A non-resident claiming treaty relief in India needs a certificate from "
                 "the country they live in."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your answers; Start again clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department. This page does not issue forms or certificates.",
        sources=[RULES, ACT], verified=VERIFIED,
    )]
