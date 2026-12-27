"""Who can attend a tax hearing for you (round 81, English only). Which people may appear as an authorised representative, who is barred and for
how long, and a plain draft authorisation in the user's own name. Script: static/t/tax-representative.js. Tests: tests/tax_representative.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 515(1) (page 482): "An assessee, entitled or required to attend before any income-tax authority or the Appellate Tribunal for any
    proceeding under this Act, may attend through an authorised representative."
  - section 515(2) (page 482): not "where an assessee is required to attend personally for examination on oath or affirmation under section 246."
  - section 515(3)(a) (page 482): "a person authorised by the assessee, in writing, to appear on his behalf, being" (i) related to or regularly
    employed by the assessee in any manner, (ii) scheduled bank officer, (iii) legal practitioner, (iv) accountant, (v) recognised accountancy
    examination, (vi) prescribed qualification, (vii) old territories, (viii) section 288(2)(vii) of the 1961 Act, (ix) prescribed.
  - section 515(3)(b) (page 483): accountant = chartered accountant with a valid certificate of practice; the independence bars do not apply
    "for representing the assessee under sub-section (1)".
  - section 515(4) to (7) (pages 483 to 484): dismissed from Government service, all times; tax offence or penalty, such time as the
    Commissioner orders (three small penalties excepted); insolvent, while it continues; fraud, "ten years from the date of conviction";
    disciplinary orders; one month to appeal; bars under the 1922 and 1961 Acts carry over.
  - sections 302(3) (page 339) and 303(4) (page 340): legal representative and representative assessee are deemed to be an assessee.
  - Income-tax Rules, 2026 as first notified: rule 251 (examinations), 252 (degrees), 254 (insolvency professional), 255 to 257 (register).
  - e-Filing portal manual, respond to e-Proceedings, part 3.6: add or withdraw an authorised representative.
No amendment of section 515 found in the Finance Act, 2026 (fact.html searched).
Not read, hedged on the page: the Appellate Tribunal's own rules on the form of authority, stamp duty, court rules."""

SLUG = "authorised-representative-chooser"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 515 (Gazette pages 482 to 484), section 302(3) (page 339), section 303(4) (page 340)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rules 251 to 257, representatives and practitioners",
         "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")
PORTAL = ("e-Filing portal: respond to e-Proceedings, user manual (add or withdraw a representative)",
          "https://www.incometax.gov.in/iec/foportal/help/respond-to-e-proceedings")

CSS = (".ar-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;"
       "overflow-wrap:anywhere}"
       "@media screen{:root[data-skin=editorial] .out .ar-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".ar-l{margin:6px 0 0;padding-inline-start:20px}.ar-l li{margin:4px 0}")


def tools(ui):
    fs, fld, sel, date, chk = ui.fs, ui.fld, ui.sel, ui.date, ui.chk
    y0 = int(ui.TAX_YEAR[:4])

    def private(fid, label, ph):
        return fld(fid, label, "Not saved, not put in links", ph, kind="text").replace(f'id="{fid}"', f'id="{fid}" data-nosave', 1)

    form = (fs("The hearing",
               sel("cap", "Whose tax case is it?", [("self", "Mine"), ("for", "Someone I answer for: a person who died, a minor"), ("huf", "My Hindu undivided family"),
                                                    ("firm", "A partnership firm"), ("llp", "A limited liability partnership"), ("co", "A company"),
                                                    ("oth", "A trust, society or other body")])
               + sel("forum", "Who is it before?", [("ao", "A tax officer"), ("cita", "Commissioner or Joint Commissioner (Appeals)"),
                                                    ("itat", "The Appellate Tribunal"), ("court", "The High Court or Supreme Court")])
               + sel("oath", "Were you called to be examined on oath?", [("no", "No"), ("yes", "Yes, a summons to attend personally"), ("ns", "Not sure")])
               + date("hd", "Date of the hearing", "Optional. Blank uses today"))
            + fs("The person you want to send",
                 sel("kind", "Who are they?", [("", "Choose one"), ("rel", "A relative"), ("emp", "A regular employee of the taxpayer"),
                                               ("bank", "An officer of a scheduled bank the taxpayer deals with"),
                                               ("law", "A lawyer who can practise in a civil court in India"),
                                               ("ca", "A chartered accountant in practice"), ("canp", "A chartered accountant not in practice"),
                                               ("exam", "Passed the final cost accountant or company secretary exam"),
                                               ("deg", "Has a commerce or law degree from India"), ("fdeg", "Has a commerce or law degree from abroad"),
                                               ("ip", "An insolvency professional or liquidator in charge"),
                                               ("prev", "Acted as a representative under the 1961 Act"), ("none", "A friend, or none of these")],
                     "Pick the strongest one that fits"))
            + fs("Anything against them?", chk("b_gov", "Dismissed or removed from Government service") + chk("b_tax", "Convicted of a tax offence, or penalised under the tax law")
                 + chk("b_ins", "Insolvent now") + chk("b_fraud", "Convicted of fraud by a court") + date("fd", "Date of the fraud conviction", "Only if you ticked fraud")
                 + chk("b_disc", "Barred by their professional body or a tax authority"), "Ask them. Tick only what applies.")
            + ui.opt("For your draft authorisation", private("nm", "Name of the taxpayer", "Name") + private("rn", "Name of the person you send", "Name")
                     + private("ref", "Notice or appeal number", "As printed")))
    return [dict(
        slug=SLUG, group="filing", order=45, who=["salaried", "biz", "inv", "senior"],
        name="Who can attend a tax hearing for you",
        title="Who can attend a tax hearing for you?",
        blurb="Cannot attend a tax hearing yourself? See who may appear for you, who is barred, and get a draft authorisation.",
        keywords=["authorised representative income tax", "who can represent me", "section 515", "section 288", "authorisation letter for income tax hearing",
                  "power of attorney tax hearing", "can a relative attend tax hearing", "income tax practitioner", "CA authorisation letter", "vakalatnama income tax"],
        h1="Who can attend a tax hearing for you?",
        desc="Cannot attend a tax hearing yourself? See who may appear for you under the 2025 Act, who is barred and for how long, with a draft authorisation.",
        lede="You can usually send someone to a tax hearing in your place, but not just anyone. Pick the person to see if the law allows "
             "them, and get a plain draft authorisation in your own name. Nothing leaves your browser.",
        form=form, script="t/tax-representative.js", scripts=["t/eq-common.js"], css=CSS, layout="stack",
        example={"cap": "self", "forum": "ao", "oath": "no", "hd": f"{y0 + 2}-06-25", "kind": "rel"},
        empty="Choose the person you want to send.",
        out_title="Can they appear for you?",
        next=[("who-signs-the-return", "Who can sign the return itself?", "en"),
              ("scrutiny-notice-first-response", "Draft your first reply to the notice", "en"),
              ("notice-served-date-and-reply-clock", "Work out the reply date", "en"),
              ("ca-handoff-pack", "Pack your papers for a chartered accountant")],
        assume="Uses your answers about the person. It does not check any register, certificate or court record.",
        small="Information, not advice. The draft is your own letter to edit, not an official form. Not the Income Tax Department.",
        sections=[
            ("Who may appear for you", ui.table(["Person", "What the law asks"], [
                ["Relative or employee", "Related to you, or regularly employed by you, in any manner"],
                ["Bank officer", "From a scheduled bank where you have a current account or other regular dealings"],
                ["Lawyer", "Entitled to practise in any civil court in India"],
                ["Chartered accountant", "Holds a valid certificate of practice"],
                ["Accountancy exam", "Passed one on the list in rule 251, such as the final exam of the cost accountants’ or company secretaries’ institute"],
                ["Commerce or law degree", "From an Indian university, or a foreign one recognised as equal by the Association of Indian Universities"],
                ["Insolvency professional", "For a company or limited liability partnership, when appointed by the Adjudicating Authority"],
                ["Earlier representatives", "Some people who already acted under the 1961 Act or in a few former territories"],
            ]) + "<p>Every one of them needs your authority in writing. This is section 515 (old 288).</p>"),
            ("Who is barred, and for how long", ui.table(["Reason", "How long"], [
                ["Dismissed or removed from Government service", "Always"],
                ["Convicted in a tax case, or penalised under the tax law", "As long as the Commissioner’s order says. A few small penalties do not count"],
                ["Insolvent", "While the insolvency lasts"],
                ["Convicted of fraud by a court", "Ten years from the date of conviction"],
                ["Found guilty of misconduct", "A lawyer or accountant: as their professional body orders. Others: as the tax authority directs"],
            ])),
            ("When you must go yourself", "<p>If you are called to be examined on oath under section 246 (old 131), no one can stand in for you. "
             "Read the notice for the words “personally” and “oath”. If the date does not suit you, write early and ask for another.</p>"),
            ("How to give the authority", ui.steps([
                ("Write and sign it", "Name the person, the notice and what they may do. Keep a signed copy."),
                ("Add them on the portal", "The e-filing manual says: open the notice under e-Proceedings, choose Add / View Authorized Representative and confirm with an OTP."),
                ("Hand over the papers", "Give them the notice, your return and proof for each point asked."),
                ("End it when done", "You can withdraw a representative on the same portal page."),
            ])),
            ("Questions", ui.faq([
                ("Can a friend go for me?", "Not merely as a friend. They can if they fit another line, such as a commerce or law degree."),
                ("Can my auditor represent me?", "Yes. The limits that stop some accountants from giving audit reports do not apply to appearing for you."),
                ("Must a tax practitioner be registered?", "The rules keep a register of tax practitioners. The Act lists the exam or degree itself and does not mention the register there. "
                 "Ask to see the certificate if they say they have one."),
                ("Do I need stamp paper or a notary?", "The Act asks only for authority in writing. A lawyer may use their own form, and the Tribunal may want a set format. "
                 "Ask them about stamp duty, which varies by state."),
                ("Can they also sign my return?", "Not with this letter. Signing a return follows a different rule."),
                ("Is anything I type saved?", "Your choices and dates stay in this browser, and Start again clears them. Names and the notice number are not saved."),
            ])),
        ],
        sources=[ACT, RULES, PORTAL], verified=VERIFIED,
    )]
