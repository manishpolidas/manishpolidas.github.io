"""NRI: papers for a lower treaty rate (round 78, English only). A checklist of the residence certificate, the online form and the other
details, and a plain summary sheet for the payer. The rates are in dtaa-benefit-checker, which lists the papers in three lines but does not
check them. Script: static/t/nri-treaty-pack.js. Tests: tests/nri_treaty_pack.json. CSS prefix: tp-.

Read on 27 December 2026:
  - Income-tax Act, 2025 (egazette 265620), section 159(8) (page 188): relief "only when (a) a certificate of his being a resident in any
    country or specified territory, is obtained by him from the Government of that country"; "(b) he provides such other documents and
    information, as may be prescribed".
  - Income-tax Rules, 2026 as first notified: rule 75(1), Form No. 41; rule 75(2), keep the documents; rule 217, what a payee with no PAN
    gives (name, e-mail, contact number, address, certificate, tax identification number).
  - e-Filing portal, Form 41 User Manual: online only; needs the foreign tax number and a copy of the certificate; "Non-Residents not
    holding PAN" use a separate login; parts: the applicant, residential information, declaration and verification.
Read as reproduced by a tax publisher, not from the official PDF (it could not be opened; the portal confirms number and date): Notification No. 161/2026 of 4 December 2026 (Income-tax (Eleventh Amendment)
Rules, 2026) replaced rule 75. 75(2) and (3): Form 41A for gains on investments made before 1 April 2017, after which the officer accepts
treaty residence for that year; 75(4) and (5): Form 41 for later investments and other income; 75(6): further examination needs recorded
reasons and senior approval. Extra papers for gains on later investments: summaries only. Nothing found on a Form 41 filed before that date. Also hedged: what the certificate must show, and the
no-permanent-establishment letter (payers' practice, not in the text read)."""

from tools.biz_dtaa import COUNTRIES

SLUG = "nri-treaty-paper-pack"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 159(8), when a non-resident can claim treaty relief (Gazette page 188)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rule 75, Form 41; rule 217, details from a payee with no PAN",
         "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")
PORTAL = ("e-Filing portal: Form 41 User Manual, read 27 December 2026",
          "https://www.incometax.gov.in/iec/foportal/newformpage/forms/form41-UM")

CSS = (".tp-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;"
       "overflow-wrap:anywhere}"
       "@media screen{:root[data-skin=editorial] .out .tp-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".tp-l{margin:6px 0 0;padding-inline-start:20px}.tp-l li{margin:4px 0}")


def tools(ui):
    fs, seg, fld, sel, date, chk = ui.fs, ui.seg, ui.fld, ui.sel, ui.date, ui.chk
    y0 = int(ui.TAX_YEAR[:4])

    def private(fid, label, small, ph):
        return fld(fid, label, small, ph, kind="text").replace(f'id="{fid}"', f'id="{fid}" data-nosave', 1)

    form = (fs("The payment",
               seg("nr", "Are you non-resident in India for the year?", [("yes", "Yes"), ("no", "No")])
               + sel("ctry", "Country you are tax resident in", [("", "Choose a country")] + [(k, c["name"]) for k, c in COUNTRIES.items()]
                     + [("ZZ", "Another country")])
               + sel("typ", "What you are paid", [("int", "Interest"), ("div", "Dividends"), ("roy", "Royalty"), ("fts", "Fees for technical services"),
                                                  ("old", "Gain on an investment made before April 2017"), ("new", "Gain on a later investment"),
                                                  ("oth", "Something else")], pick="int")
               + date("pd", "Date of the payment", "The date it is due or expected"))
            + fs("Your tax residence certificate",
                 seg("trc", "Do you have it?", [("no", "Not yet"), ("yes", "Yes")], "From the tax office of the country you live in")
                 + seg("by", "Who issued it", [("gov", "Government or tax office"), ("prv", "Someone else")], "A bank, employer or accountant is someone else")
                 + date("cf", "Covers from") + date("ct", "Covers to"))
            + fs("What the certificate shows", chk("s_nm", "Your name, as on your PAN or account") + chk("s_st", "Your status, such as individual or company")
                 + chk("s_tn", "Your tax number in that country") + chk("s_ad", "Your address in that country") + chk("s_pr", "The period it covers"),
                 "Tick what you can read on it.")
            + fs("The rest",
                 seg("f41", "The online form for treaty relief", [("no", "Not filed"), ("yes", "Filed")], "Form 41, or Form 41A for a gain on an older investment")
                 + date("fd", "Date you filed it")
                 + seg("pan", "Do you have a PAN?", [("yes", "Yes"), ("no", "No")])
                 + seg("pe", "A fixed place of business in India?", [("no", "No"), ("yes", "Yes"), ("ns", "Not sure")], "An office, branch or workshop, for example"))
            + ui.opt("For your summary sheet",
                     private("nm", "Your name", "Not saved, not put in links", "Name")
                     + private("tin", "Tax number abroad", "Not saved, not put in links", "Number")
                     + private("adr", "Address abroad", "Not saved, not put in links", "Address")
                     + private("con", "E-mail and phone", "Not saved, not put in links", "E-mail, phone")
                     + private("pyr", "Who is paying you", "Not saved, not put in links", "Bank or company")))
    return [dict(
        slug=SLUG, group="nri", also=["invest"], order=36, who=["nri", "inv"],
        name="NRI treaty papers checklist",
        title="NRI treaty papers: TRC and Form 41 checklist",
        blurb="The payer wants papers before it cuts less TDS? Check your residence certificate and form, see what is missing, and make a summary.",
        keywords=["trc", "tax residency certificate", "form 41", "form 41a", "form 10f", "dtaa documents", "treaty rate papers", "rule 75",
                  "no pe declaration", "nri lower tds documents"],
        h1="NRI: the papers for a lower treaty rate",
        desc="The payer wants treaty papers before it deducts less TDS? Check your tax residence certificate, its dates and Form 41, and list what is still missing.",
        lede="A bank or company in India usually asks for proof before it deducts tax at a lower treaty rate. Answer a few questions to "
             "see what is ready and what is missing, and get a plain summary to send with your papers. Nothing leaves your browser.",
        form=form, script="t/nri-treaty-pack.js", scripts=["t/eq-common.js"], css=CSS, layout="stack",
        data=dict(countries={**{k: c["name"] for k, c in COUNTRIES.items()}, "ZZ": "Another country"}),
        example={"nr": "yes", "ctry": "SG", "typ": "int", "pd": f"{y0 + 1}-01-15", "trc": "yes", "by": "gov", "cf": f"{y0}-01-01", "ct": f"{y0}-12-31",
                 "s_nm": True, "s_ad": True, "s_pr": True, "f41": "no", "pan": "yes", "pe": "no"},
        empty="Choose the country you are tax resident in.",
        out_title="Your treaty papers",
        next=[("dtaa-benefit-checker", "What the treaty rate is, and what it saves"),
              ("nri-need-i-file-on-investments", "Too much TDS cut? See if you must file", "en"),
              ("nri-sportsperson-entertainer-tax", "Foreign artist or athlete paid in India? The tax", "en"),  # round-79 nri-sportsperson-entertainer-tax
              ("foreign-remittance-paperwork-checker", "Are you the payer? The forms your bank wants", "en"),  # round-80 foreign-remittance-paperwork-checker
              ("advance-ruling-eligibility-checker", "Large deal, unclear tax? Ask for an advance ruling", "en"),  # round-82 advance-ruling-eligibility-checker
              ("nre-nro-calculator", "TDS on NRE and NRO interest")],
        related=["dtaa-relief-and-foreign-tax-credit"],
        assume="Checks papers only. It does not decide whether the treaty applies to you or what the rate is.",
        sections=[
            ("What the law asks for", ui.steps([
                ("A residence certificate", "From the government of the country you live in. Without it, no treaty relief (section 159(8) of the 2025 Act, old 90(4))."),
                ("The online form", "Form 41, which replaced Form 10F, filed on the e-filing portal. It asks for your tax number abroad and a copy of the certificate."),
                ("Papers behind it", "Keep whatever supports the details you gave. The tax office can ask for them."),
            ])),
            ("Changed on 4 December 2026", "<p>Notification No. 161/2026 replaced rule 75 from that date. As republished by a tax publisher, the new rule uses Form 41A "
             "for gains on investments made before 1 April 2017, and Form 41 for gains on later investments and for other income such as "
             "interest and dividends. Published summaries add that gains on later investments need more papers. We could not open the "
             "official copy, so check the portal for the form it offers you, "
             "and ask the payer if a form filed earlier is still accepted.</p>"),
            ("What the payer may add", ui.bullets([
                "A letter that you have no fixed place of business in India (a “no PE” letter). This is common practice; the payer often has its own wording.",
                "A statement that the income is really yours, and not held for someone else.",
                "A fresh certificate for each year.",
            ])),
            ("No PAN?", "<p>Tax can be deducted at a higher rate from someone with no PAN. Rule 217 lifts that for interest, dividends, royalty, "
             "technical fees and the sale of a capital asset if you give the payer your name, e-mail, phone number, address abroad, "
             "residence certificate and tax number abroad. The portal has a separate login for filing the form without a PAN.</p>"),
            ("Questions", ui.faq([
                ("My certificate runs January to December. Is that a problem?", "India’s tax year is April to March, so one certificate may not cover all of it. For a payment "
                 "after its last day, expect to be asked for the next one."),
                ("What if the papers are late?", "The payer may deduct at India’s own rate. You can claim the treaty rate in your return and ask for the extra back."),
                ("Can I send the summary in place of Form 41?", "No. It is a cover note in your own words. The form is filed online."),
                ("Is anything I type saved?", "Your choices and dates stay in this browser, and Start again clears them. Your name, numbers, address and the payer’s name are not saved."),
            ])),
        ],
        small="Information, not advice. The summary is your own note, not an official form. Not the Income Tax Department.",
        sources=[ACT, RULES, PORTAL], verified=VERIFIED,
    )]
