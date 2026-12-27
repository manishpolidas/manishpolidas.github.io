"""Advance ruling eligibility checker (round 82, English only). Can the reader ask the Board for Advance Rulings, what would stop it, the
fee, the dates and what to prepare. Script: static/t/advance-ruling.js. Tests: tests/advance_ruling.json.

Read on 27 December 2026:
  - Income-tax Act, 2025 (egazette 265620), pages 393 to 395: section 380(a)(i) to (v), the five kinds of ruling; 380(b), who is an
    applicant ("(iii) ... falling within any such class or category of persons as the Central Government may, by notification, specify");
    383(1) to (3), form, fee and withdrawal "within thirty days from the date of the application"; 384(3), rejection where the question "(a)
    is already pending before any income-tax authority or Appellate Tribunal except in the case of a resident applicant falling under section
    380(b)(iii) or any court; (b) involves determination of fair market value of any property; (c) relates to a transaction or issue which is
    designed prima facie for the avoidance of income-tax except in the case of a resident applicant falling in section 380(b)(iii) or in the
    case of an applicant falling under section 380(b)(iv)"; 384(4) hearing; 384(6) ruling "within six months of the receipt of application";
    385; 386 fraud; 389 appeal to the High Court in sixty days, plus thirty. Section 536(2)(c) (page 491), older years.
    Finance Act, 2026 (egazette 271439) does not amend sections 380 to 389.
  - Income-tax Rules, 2026 as first notified, rule 200: Form No. 120 and the fee table. Its row for a resident's own tax starts at one
    hundred crore rupees; "Any other applicant ... In all cases ... 10000".
Not found, hedged on the page: the notifications naming the classes in 380(b)(iii) and (iv); the text of Form No. 120. The exceptions in
384(3) do not mention 380(b)(iv) for pending questions, though 380(a)(iv) is about pending issues, nor 380(b)(v) for avoidance, though
380(a)(v) asks just that: shown as "ask first", not as a bar."""

SLUG = "advance-ruling-eligibility-checker"
VERIFIED = "2026-12-27"
CR = 10 ** 7
LAKH = 10 ** 5
DATA = {"lo": 100 * CR, "hi": 300 * CR, "fee": [2 * LAKH, 5 * LAKH, 10 * LAKH], "rest": 10000}
ACT = ("Income-tax Act, 2025: sections 380 to 389, advance rulings (Gazette pages 393 to 395); section 536(2)(c), older years (page 491)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rule 200, application and fee for an advance ruling (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
CSS = ".tt.ar-t th,.tt.ar-t td{text-align:start;white-space:normal}"


def tools(ui):
    fs, seg, sel = ui.fs, ui.seg, ui.sel
    form = (fs("You and your question",
               sel("ar", "Are you resident in India for tax?", [("", "Choose one"), ("nr", "Non-resident"), ("re", "Resident"), ("ns", "Not sure")],
                   "This includes companies and firms")
               + sel("aq", "What do you want to know?", [
                   ("", "Choose one"), ("own", "Tax on my own transaction"), ("oth", "Tax of the non-resident I am dealing with"),
                   ("iss", "A point about my income already before the tax department or Tribunal"),
                   ("gar", "Whether a planned arrangement would be treated as tax avoidance (GAAR)")])
               + seg("ag", "Where is the transaction?", [("pl", "Planned"), ("dn", "Already done")])
               + ui.fld("av", "Value of the transaction", "In rupees, all linked transactions together", "1500000000")
               + sel("ay", "Tax year it falls in", [("new", "2026-27 or later"), ("old", "2025-26 or earlier")]))
            + fs("What could stop it",
                 sel("ap", "Is the same question pending anywhere?", [("no", "No"), ("tax", "Yes, with a tax officer, tax appeal or the Tribunal"),
                                                                     ("ct", "Yes, in a court")], "A return under scrutiny can count")
                 + seg("af", "Must it fix a property’s market value?", [("no", "No"), ("yes", "Yes")])
                 + seg("ad", "Could it look designed to avoid tax?", [("no", "No"), ("yes", "Yes or not sure")]))
            + ui.opt("Work out the dates", ui.date("aa", "Date of your application") + ui.date("au", "Date the ruling reached you")))
    return [dict(
        slug=SLUG, group="business", also=["nri", "filing"], order=46, who=["biz", "nri"],
        name="Advance ruling eligibility checker",
        title="Advance ruling on income tax: can you apply, and the fee",
        blurb="Unsure how a large or cross-border deal will be taxed? See if you can ask the Board for Advance Rulings, and what to prepare.",
        desc="Unsure how a large or cross-border deal will be taxed? Check if you can ask the Board for Advance Rulings, the fee, the dates and what "
             "to prepare.",
        keywords=["advance ruling", "board for advance rulings", "bar income tax", "authority for advance rulings", "245n", "245q", "form 120",
                  "form 34c", "certainty on tax", "cross border transaction tax ruling", "gaar ruling"],
        h1="Can you ask for an advance ruling?",
        lede="An advance ruling is a written answer from the Board for Advance Rulings on how a transaction is taxed. Only some people and some "
             "questions qualify. Answer a few questions to see where you stand.",
        form=form, script="t/advance-ruling.js", scripts=["t/eq-common.js"], css=CSS, layout="stack", data=DATA,
        example={"ar": "nr", "aq": "own", "ag": "pl", "av": "1500000000", "ay": "new", "ap": "no", "af": "no", "ad": "no", "aa": "2027-01-15"},
        empty="Choose whether you are resident, and what you want to know.",
        out_title="Your advance ruling check",
        assume="Compares your answers with sections 380 to 384 of the 2025 Act and the fee table as first notified. The Board decides after hearing you.",
        small="Information, not advice. Not the Income Tax Department or the Board for Advance Rulings.",
        sections=[
            ("Who can ask, and about what", ui.table(["You are", "Your question", "Can you apply?"], [
                ["Non-resident", "Your own transaction, done or planned", "Yes"],
                ["Resident", "The tax of a non-resident you deal with", "Yes"],
                ["Resident", "Your own tax on a transaction", "Only in a class the government has notified"],
                ["Resident", "An issue already before a tax authority or the Tribunal", "Only in a class the government has notified"],
                ["Anyone", "Whether a planned arrangement is an impermissible avoidance arrangement", "Yes, before you carry it out"],
            ]) + "<p>We have not seen the notifications that name these classes under the 2025 Act. The fee table for a resident’s own tax starts at "
                 "₹100 crore, which suggests that only large transactions qualify. In the past, the class for pending issues was public sector companies, as we understand it.</p>"),
            ("The fee", ui.table(["Application", "Transaction value", "Fee"], [
                ["Non-resident, or resident asking about a non-resident", "Less than ₹100 crore", "₹2 lakh"],
                ["Any of these, or a resident’s own tax", "₹100 crore to ₹300 crore", "₹5 lakh"],
                ["Any of these, or a resident’s own tax", "More than ₹300 crore", "₹10 lakh"],
                ["Any other applicant", "Any", "₹10,000"],
            ]) + "<p>Rule 200 sets these fees. Pay first: proof of payment goes with the application.</p>"),
            ("How it runs", ui.steps([
                ("Apply online", "Use Form 120, signed by the person who can sign your return. Someone who files no return can use an authorised person with a power of attorney."),
                ("Change your mind", "You can withdraw within 30 days of the application date. The rules we read do not say the fee comes back."),
                ("The Board looks at it", "It gets the records from the Commissioner, then accepts or rejects. It can’t reject without hearing you and giving reasons."),
                ("You get the ruling", "The Act says within six months of receiving the application. Real cases can take longer."),
                ("Either side can appeal", "You or the Assessing Officer can go to the High Court within 60 days. The court can allow 30 more for good reason."),
            ])),
            ("Before you apply", ui.bullets([
                "State every fact. A ruling got by fraud or misrepresentation can be cancelled from the start.",
                "Ask an exact question about real facts, not a general one.",
                "When a resident applies, tax authorities and the Tribunal can’t decide that issue while the application is with the Board.",
                "Compare the cost and wait with an opinion from a chartered accountant, or a certificate for lower TDS.",
            ])),
            ("Questions", ui.faq([
                ("Is this the same as a GST advance ruling?", "No. GST has its own authority, form and fee. This page is about income tax only."),
                ("Which year’s residence counts?", "The advance ruling sections do not say. Ask before you apply if your status changes around the date of the transaction."),
                ("What about a deal in 2025-26 or earlier?", "Proceedings about those years follow the 1961 Act (its sections 245N to 245W, now sections 380 to 389), with that Act’s forms and fee. Confirm the form before you file."),
            ])),
        ],
        next=[("residential-status-calculator", "Check whether you are resident"),
              ("dtaa-benefit-checker", "Does a tax treaty lower the tax?"),
              ("lower-or-nil-tds-on-business-receipts", "Only need lower TDS? Ask for a certificate", "en"),
              ("foreign-remittance-paperwork-checker", "Paying someone abroad? The bank’s forms", "en")],
        sources=[ACT, RULES], verified=VERIFIED,
    )]
