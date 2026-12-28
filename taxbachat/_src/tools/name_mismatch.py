"""Name mismatch checker: type your name, date of birth and father's name as printed on PAN, Aadhaar, the bank record,
EPF (UAN) and Form 16. The page compares them letter by letter, marks each difference, says what kind it is (spacing,
order, initials, spelling), which document to correct first and prints a note. Nothing is saved.
Script: static/t/name-mismatch.js. Tests: tests/name_mismatch.json. CSS prefix: nm-. English only (round 68).

What is read, and where:
  - e-filing portal, Link Aadhaar help (read 27 December 2026), FAQ 5: for "a mismatch in my name/phone number/date
    of birth in Aadhaar and PAN", "Correct your details in either PAN or Aadhaar database such that both have matching
    details", names in PAN through Protean or UTIITSL and in Aadhaar through UIDAI; if linking still fails, biometric
    authentication at a PAN service provider's centre.
  Not confirmed (hedged on the page as this page's suggestion): which of PAN or Aadhaar to correct when they differ
  (the portal says either); how banks, EPFO and employers correct their records (their own processes, not read); that
  a father's name is matched in any check. No section of the Act is cited.
"""
import re

VERIFIED = "2026-12-27"
SRC = [("e-filing portal: Link Aadhaar help, FAQ on a name or date of birth mismatch between PAN and Aadhaar, read 27 "
        "December 2026", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/link-aadhaar")]

DOCS = [("pan", "PAN"), ("aad", "Aadhaar"), ("bank", "Bank record"), ("epf", "EPF (UAN)"), ("f16", "Form 16 / Form No. 130")]

CSS = (".nm-t{width:100%;border-collapse:collapse;margin:8px 0}.nm-t th,.nm-t td{text-align:start;padding:4px 6px;"
       "border-block-end:1px solid var(--line);vertical-align:top}.nm-t mark{background:var(--mark);color:inherit;"
       "border-radius:2px}.nm-t .nm-x{font-family:monospace;white-space:pre-wrap}.nm-l{margin:8px 0 0;"
       "padding-inline-start:20px}.nm-l li{margin:4px 0}")


def tools(ui):
    fs, fld, tool = ui.fs, ui.fld, ui.tool
    form = "".join(
        fs(lab,
           fld(f"{k}_n", "Name as printed", "Exactly as it is, initials and spaces too", "e.g. RAJESH K SHARMA", kind="text")
           + fld(f"{k}_d", "Date of birth", "Any format: 05/08/1990, 1990-08-05", "dd/mm/yyyy", kind="text")
           + fld(f"{k}_f", "Father’s name (optional)", "If it is printed", "", kind="text"))
        for k, lab in DOCS)
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave", form)

    t = dict(
        slug="name-mismatch-checker", group="money", also=["filing"], order=44,
        name="Name mismatch checker",
        blurb="Compare your name, date of birth and father’s name on PAN, Aadhaar, bank, EPF and Form 16 letter by "
              "letter, and see which to correct first.",
        keywords=["name mismatch pan aadhaar", "pan aadhaar name different", "dob mismatch", "name mismatch epf",
                  "name mismatch bank pan", "form 16 name wrong", "spelling mistake pan", "initials in pan",
                  "pan aadhaar link failed name", "father name mismatch"],
        h1="Name mismatch checker: PAN, Aadhaar, bank, EPF and Form 16",
        lede="A name spelt one way on PAN and another on Aadhaar can stop the PAN-Aadhaar link, an EPF withdrawal or a "
             "refund to your bank. Type each document’s details exactly as printed. The page marks every letter that "
             "differs, says what kind of difference it is and which record to fix first, and gives a note to print. "
             "Nothing is saved or sent.",
        desc="Compare your name, date of birth and father's name on PAN, Aadhaar, bank, EPF and Form 16 letter by "
             "letter, and see which record to fix first.",
        form=form, script="t/name-mismatch.js", css=CSS, layout="stack",
        data=dict(docs=[[k, lab] for k, lab in DOCS]),
        example={"pan_n": "RAJESH K SHARMA", "pan_d": "05/08/1990", "pan_f": "SURESH SHARMA",
                 "aad_n": "Rajesh Kumar Sharma", "aad_d": "05-08-1990", "bank_n": "RAJESH KUMAR SHARMA",
                 "bank_d": "05/08/1990", "epf_n": "RAJESH KUMAR SHARMA", "epf_d": "08/05/1990",
                 "f16_n": "Rajesh Kumar Sarma"},
        empty="Fill the name or date of birth from at least two documents.",
        out_title="Where your records differ",
        assume="The page compares what you type; it does not check any record. Initials and order may be accepted by "
               "some offices and not others. The order of fixes is this page’s suggestion, not a rule.",
        small="Information, not advice. Each office (PAN service providers, UIDAI, your bank, EPFO, your employer) "
              "decides what proof it needs to change its record.",
        sections=[
            ("What the e-filing portal says", "<p>If PAN and Aadhaar cannot be linked because the name, phone number or "
             "date of birth differs, the e-filing portal’s Link Aadhaar help says: “Correct your details in either PAN "
             "or Aadhaar database such that both have matching details.” Names in PAN are corrected through Protean or "
             "UTIITSL, and in Aadhaar through UIDAI. If linking still fails, the portal points to biometric "
             "authentication at a PAN service provider’s centre. See the "
             f"{tool('pan-aadhaar-link-guide', 'PAN-Aadhaar link guide')} for the rest of the linking steps.</p>"),
            ("Which to fix first: our suggestion", ui.bullets([
                "PAN and Aadhaar first, because they must match for the link. The portal says either may be "
                "corrected; we suggest correcting the one that differs from most of your other records.",
                "Then the bank: a refund goes to a bank account validated on the portal, so a mismatch can hold it up.",
                "Then EPF: ask your employer to correct it in the EPFO records; EPFO sets its own process.",
                "Form 16 last: it follows your employer’s payroll record; ask payroll to correct it there.",
            ]) + "<p>This order is ours, not a rule from the Income Tax Department, the bank or EPFO.</p>"),
            ("Questions", ui.faq([
                ("Is “R K Sharma” the same as “Rajesh Kumar Sharma”?", "The page marks it as initials, not a spelling "
                 "error. Whether an office accepts it is its own decision; full names matching everywhere avoid "
                 "the question."),
                ("Does the father’s name have to match?", "The portal’s FAQ speaks of name, phone number and date of "
                 "birth. The page shows the father’s name only so you can spot a typo; we have not seen it used in a match."),
                ("Is anything I type saved?", "No. The fields are not saved or put in a share link. Use Print to keep a "
                 "copy on paper."),
            ])),
        ],
        next=[("pan-aadhaar-link-guide", "PAN-Aadhaar link guide: check the link and the fee"),
              ("pan-correction-guide", "PAN is the wrong one? How to correct it", "en"),  # round-113
              ("pf-claim-rejected", "PF claim rejected? What to fix first", "en"),  # round-104
              ("marriage-path", "Getting married? The money steps, in order", "en"),  # round-91
              ("strange-entry-on-my-pan", "A strange entry on your PAN in the AIS? Sort it", "en")],
        sources=SRC, verified=VERIFIED,
    )
    return [t]
