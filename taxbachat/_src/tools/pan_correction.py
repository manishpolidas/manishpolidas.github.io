"""PAN correction guide: which detail is wrong, the proof that fits, the form, and what to update afterwards (round 113 I22, English only).
Script: static/t/pan-correction.js. Tests: tests/pan_correction.json. CSS prefix: pc-.

Read on 28 December 2026:
  Income-tax Rules, 2026 as first notified (20 March 2026), rule 158: (1) Forms 93 to 96 are for "allotment"; (12) the Director General (Systems) "shall specify the forms and formats along
    with procedure in relation to furnishing correction application under section 262(4)"; (8)(a) Table: papers for a NEW PAN of an Indian citizen, by identity / address / date of birth (PROOF
    below copies its Yes and No marks; Aadhaar is "No" for date of birth).
  Act, section 262(4): "shall intimate the Assessing Officer of any change in his address or in the name and nature of his business"; 262(8): a person who has a PAN "cannot apply, obtain or
    possess another" (Gazette pp. 289-290).
  e-filing portal, Link Aadhaar FAQ: name in PAN is updated through Protean or UTIITSL; "Correct your details in either PAN or Aadhaar database such that both have matching details".
  e-filing portal, contact us: Tax Information Network (NSDL), "Queries related to PAN & TAN application for Issuance / Update": +91-20-27218080, 07:00 to 23:00, all days.
NOT read (not reachable): the Director General's order naming the correction forms (search listings and news name CR-01 for individuals, CR-02 for others), the proofs it asks for, any fee. The
page says so and gives no fee."""
SLUG = "pan-correction-guide"
VERIFIED = "2026-12-28"
# rule 158(8)(a) Table: (key, paper, identity, address, date of birth)
PROOF = [("pass", "Indian passport", 1, 1, 1), ("dl", "Driving licence", 1, 1, 1), ("voter", "Voter ID card", 1, 1, 1), ("aadh", "Aadhaar card", 1, 1, 0),
         ("gov", "Government photo ID card", 1, 0, 1), ("birth", "Birth certificate", 0, 0, 1), ("matric", "Class 10 certificate or mark sheet", 0, 0, 1),
         ("ppo", "Pension payment order", 0, 0, 1), ("marr", "Marriage certificate from the Registrar", 0, 0, 1), ("dom", "Domicile certificate from the government", 0, 1, 1),
         ("affd", "Affidavit of birth date before a Magistrate", 0, 0, 1), ("ration", "Ration card with photo", 1, 0, 0), ("util", "Bank statement or electricity bill, up to 3 months old", 0, 1, 0)]
SRC = [
    ("Income-tax Rules, 2026 (as first notified, 20 March 2026), rule 158: PAN forms, papers and corrections", "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"),
    ("Income-tax Act, 2025, section 262: change of details and one PAN per person", "https://egazette.gov.in/WriteReadData/2025/265620.pdf"),
    ("e-filing portal: Link Aadhaar help, on correcting PAN or Aadhaar", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/link-aadhaar"),
    ("e-filing portal: contact numbers, PAN applications and updates", "https://www.incometax.gov.in/iec/foportal/contact-us"),
]
CSS = ".pc-l{margin:6px 0 0;padding-inline-start:20px}.pc-l li{margin:4px 0}"


def tools(ui):
    fs, sel, seg, t = ui.fs, ui.sel, ui.seg, ui.tool
    form = (fs("What is wrong on your PAN?",
               sel("what", "Pick one", [("pick", "Choose"), ("name", "My name is spelt wrong"), ("newname", "My name has changed, such as after marriage"), ("dob", "Date of birth"), ("father", "Father’s or mother’s name"),
                                        ("addr", "Address"), ("photo", "Photo or signature"), ("lost", "Nothing wrong: the card is lost or damaged"), ("two", "I have two PANs")])
               + sel("aad", "Is this detail right on your Aadhaar?", [("yes", "Yes"), ("no", "No, or it is different"), ("ns", "Not sure")])
               + sel("doc", "Best paper you have with the right detail", [("pick", "Choose")] + [(p[0], p[1]) for p in PROOF] + [("none", "None of these")]))
            + ui.opt("Not for an individual?", sel("who", "Whose PAN is it?", [("me", "Mine, or a family member’s"), ("org", "A firm, company, trust or HUF")])))
    table = ui.table(["Paper", "Identity", "Address", "Date of birth"], [[p[1]] + ["Yes" if x else "No" for x in p[2:]] for p in PROOF])
    return [dict(
        slug=SLUG, group="filing", also=["money"], order=48, who=["salaried", "biz", "senior", "student"],
        name="PAN correction guide",
        title="PAN correction: name, date of birth or address",
        blurb="Wrong name, date of birth or address on your PAN? See if your paper fits, how to apply, and what else to update after.",
        desc="PAN correction for a wrong name, date of birth or address: see if your paper fits, how to apply for the change, and what else to update afterwards.",
        keywords=["pan correction", "pan card name change", "pan card date of birth correction", "pan name change after marriage", "pan address change", "pan card correction documents", "pan card correction form", "pan correction fee",
                  "lost pan card", "duplicate pan card", "two pan cards surrender", "pan card me naam kaise badle"],
        h1="PAN correction: name, date of birth or address",
        lede="Pick what is wrong and the best paper you have. You see if that paper fits, what to do first, and where else to update it. Your PAN number stays the same.",
        form=form, script="t/pan-correction.js", css=CSS, data=dict(proof=[list(p) for p in PROOF], tin="020-27218080"), layout="stack",
        example={"what": "dob", "aad": "yes", "doc": "aadh", "who": "me"},
        empty="Choose what is wrong on your PAN.", out_title="How to fix it",
        next=[("name-mismatch-checker", "Compare your name on PAN, Aadhaar and bank papers", "en"),
              ("pan-aadhaar-link-guide", "Then check your PAN is linked to Aadhaar"),
              ("pf-claim-rejected", "PF claim stopped by a name mismatch? Fix it", "en"),
              ("kyc-update-due-checker", "Update your bank KYC too", "en"),
              ("tax-message-scam-checker", "Got a message about your PAN? Check it first", "en")],
        assume="Papers are matched to the official list for a new PAN. The list for a correction is set by a separate order that we could not open, so the form may ask for something else.",
        small="Information, not advice. A private site: you can’t apply here, and it never asks for your PAN number.",
        sections=[
            ("A worked example", "<p>Sunita’s PAN has the wrong birth year. Her Aadhaar is right, so she plans to send that. But on the official list, Aadhaar is <b>not</b> proof of date of birth.</p>"
             "<p>She uses her Class 10 certificate instead. When the PAN is fixed, it matches her Aadhaar, and she can link the two.</p>"),
            ("How to apply", ui.steps([
                ("1. Go to an official PAN service", "The income tax portal names two: Protean and UTIITSL. Start from their link on the portal, not from an advert."),
                ("2. Choose a change or correction", "Not a new PAN. You are not allowed to hold two."),
                ("3. Change only what is wrong", "Type every other detail as it should stand. Attach the paper that shows the right one."),
                ("4. Keep the receipt number", "Use it to follow the request. Don’t pay anyone who promises to speed it up."),
            ])),
            ("Which form?", "<p>Forms 93 to 96 in the Income-tax Rules, 2026 are for a <b>new</b> PAN. The rules leave the correction form to a separate order. News reports call it CR-01 for a person and CR-02 for others. "
             "We could not open that order, so go by the form the PAN service shows you.</p>"),
            ("What does it cost?", "<p>We could not confirm the fee from an official page, so we give no figure. The PAN service shows it before you pay. Websites quote different amounts: don’t rely on them.</p>"),
            ("Which paper proves what", "<p>This is the main part of the official list for a new PAN of an Indian citizen. Use it as a guide.</p>" + table),
            ("What else to update", ui.bullets(["Aadhaar, if it is the one that is wrong. Do this first.", "Your bank, or a tax refund may get stuck.", "Your employer and EPF.", "Demat, mutual funds and insurance.",
                                                "Your profile on the income tax portal."])),
            ("Questions", ui.faq([
                ("Will my PAN number change?", "A correction changes the details, not the number."),
                ("Must I change my name after marriage?", "We found no rule in section 262 that makes you. If you do change it, use one name on your PAN, Aadhaar and bank."),
                ("My address changed. Must I tell anyone?", "Yes. The law says you must tell your Assessing Officer when the address you got your PAN with changes. A business must also report a change in its name or type of work."),
                ("Which should I fix, PAN or Aadhaar?", f"The one that is wrong. If you are not sure, the {t('name-mismatch-checker', 'name mismatch checker')} compares them for you."),
                ("Can I file my return while I wait?", "Usually yes. Type your name and birth date as they stand in the PAN records today."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
