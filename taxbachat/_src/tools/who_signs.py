"""Who can sign (verify) an income tax return (round 81, English only). Taxpayer type and situation in, the person who may verify and the papers
to keep out. Script: static/t/who-signs.js. Tests: tests/who_signs.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 265 and its Table (pages 295 to 297): the return under section 263 "shall be verified by" 1 individual: himself; guardian or other
    competent person where mentally incapacitated; "where, for any other reason, it is not possible for the individual to verify the return, by
    any person duly authorised by him through a valid power of attorney". 2 HUF: karta; another adult member where the karta is absent from
    India or mentally incapacitated. 3 company: managing director; else any director or a prescribed person. 4 company not resident: holder of a
    valid power of attorney. 5 winding up or receiver: liquidator. 6 taken over by Government: principal officer. 7 insolvency: the insolvency
    professional. 8 firm: managing partner; else any partner, not a minor. 9 LLP: designated partner; else any partner or a prescribed person.
    10 local authority: principal officer. 11 political party: chief executive officer. 12 other association: any member or the principal
    officer. 13 any other person: himself or a person competent to act.
  - section 322(1) (page 352): "liquidator" covers the receiver of any assets of a company.
  - section 302(3) (page 339), 303(1)(b) and (4) (page 340): legal representative; guardian of a minor.
  - Income-tax Rules, 2026 as first notified: rule 168 (prescribed person: interim resolution professional, resolution professional or
    liquidator), rule 167(3) (appeal verified by the same person), rule 164(12) (company return under digital signature).
No amendment of section 265 found in the Finance Act, 2026 (fact.html searched).
Not confirmed, hedged on the page: attestation and stamping of a power of attorney signed abroad; a karta who cannot sign for another reason;
who signs for a trust; the effect of a wrong signature; section 140 of the 1961 Act for 2025-26 returns (not read)."""

SLUG = "who-signs-the-return"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 265 and its Table (Gazette pages 295 to 297), section 302(3) (page 339), section 303 (page 340), section 322(1) (page 352)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rule 164(12), rule 167(3) and rule 168",
         "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")
PORTAL = ("e-Filing portal: register as legal heir, user manual", "https://www.incometax.gov.in/iec/foportal/help/RegisterasLegalHeirUserManual")

CSS = ".ws-l{margin:6px 0 0;padding-inline-start:20px}.ws-l li{margin:4px 0}"


def tools(ui):
    fs, sel = ui.fs, ui.sel
    form = fs("The return",
              sel("tp", "Whose return is it?", [("", "Choose one"), ("ind", "A person"), ("huf", "A Hindu undivided family"), ("firm", "A partnership firm"),
                                                ("llp", "A limited liability partnership"), ("co", "A company"), ("assoc", "An association, society or club"),
                                                ("trust", "A trust"), ("party", "A political party"), ("local", "A local authority")])
              + sel("st", "What is the situation?", [("ok", "The usual person can sign"), ("abroad", "The person or karta is abroad"),
                                                     ("mind", "Mentally unable to manage their affairs"), ("other", "Cannot sign for another reason"),
                                                     ("vacant", "No managing director or partner in that post"), ("minor", "The person is a minor"),
                                                     ("dead", "The person or karta has died"), ("nr", "The company is not resident in India"),
                                                     ("wind", "Being wound up, or a receiver is appointed"), ("govt", "Management taken over by the Government"),
                                                     ("ibc", "In insolvency under the 2016 Code")],
                    "The usual person: yourself, the karta, managing director or managing partner"))
    return [dict(
        slug=SLUG, group="filing", order=46, who=["salaried", "biz", "senior", "nri"],
        name="Who signs the tax return",
        title="Who can sign an income tax return?",
        blurb="Owner abroad, ill, or a firm or company? See who may sign the tax return, and which papers to keep.",
        keywords=["who can sign income tax return", "who can verify ITR", "section 265", "section 140", "power of attorney for ITR", "karta abroad return",
                  "managing partner cannot sign", "director sign company return", "guardian verify return", "sign return for parent"],
        h1="Who can sign (verify) the tax return?",
        desc="Owner abroad, ill, or a firm or company? See who may sign and verify the income tax return under the 2025 Act, and the authority to keep on file.",
        lede="A tax return counts only when the right person verifies it. Pick whose return it is and what has happened to see who may "
             "sign, who may not, and the papers to keep. Nothing leaves your browser.",
        form=form, script="t/who-signs.js", css=CSS,
        example={"tp": "huf", "st": "abroad"},
        empty="Choose whose return it is.",
        out_title="Who may sign",
        next=[("authorised-representative-chooser", "Who can attend a tax hearing for you?", "en"),
              ("tax-after-a-death", "Filing for someone who has died"),
              ("dead-proprietor-business-tax-duties", "Looking after a family member’s business after a death", "en"),  # round-82 dead-proprietor-business-tax-duties
              ("closing-a-firm-tax-checklist", "Closing a firm or business: the tax checklist", "en"),  # round-82 closing-a-firm-tax-checklist
              ("which-itr-form", "Which return form to use"),
              ("family-return-tracker", "Track each family member’s return")],
        assume="Covers returns for tax year 2026-27 onwards. The papers listed are practical help, not a list from the Act.",
        small="Information, not advice. Not the Income Tax Department.",
        sections=[
            ("The full list", ui.table(["Return of", "Signed by", "If they cannot"], [
                ["A person", "The person", "Guardian or another competent person if mentally unable. For any other reason, someone holding a valid power of attorney"],
                ["Hindu undivided family", "The karta", "Another adult member, if the karta is out of India or mentally unable"],
                ["Firm", "Managing partner", "Any partner who is not a minor"],
                ["Limited liability partnership", "Designated partner", "Any partner, or the insolvency professional or liquidator in charge"],
                ["Company", "Managing director", "Any director, or the insolvency professional or liquidator in charge"],
                ["Company not resident in India", "A person holding its valid power of attorney", "–"],
                ["Local authority", "Principal officer", "–"],
                ["Political party", "Chief executive officer, often called secretary", "–"],
                ["Other association", "Any member, or the principal officer", "–"],
                ["Anyone else", "The person, or someone competent to act for them", "–"],
            ]) + "<p>This is the table in section 265 (old 140).</p>"),
            ("Abroad does not always mean unable", "<p>You can file and e-verify your own return from another country if you can log in and get the code. "
             "A power of attorney is for when it is not possible for you to verify it. Being away is not, by itself, named in the law for a person. It is named for a karta.</p>"),
            ("What to look for in a power of attorney", ui.bullets([
                "It names the person and says they may sign and verify income tax returns.",
                "It covers the tax year you are filing for, and was signed before the return.",
                "If it was signed abroad, it usually needs attestation there and stamping in India. Ask a lawyer: this page has not checked those rules.",
            ])),
            ("Questions", ui.faq([
                ("Can my chartered accountant sign my return?", "Not just because they prepare it. They would need your power of attorney, and only when you cannot verify it yourself."),
                ("Can an accountant employed by the firm sign?", "No. The table names only partners for a firm."),
                ("What if the wrong person signed?", "The return may be questioned or treated as not properly verified. Ask a chartered accountant about filing it again while there is time."),
                ("Who signs an appeal?", "The same person. Rule 167 says the first appeal form is verified by whoever is authorised to verify the return."),
                ("How does a company verify its return?", "Online, under digital signature. Rule 164 gives a company no other way."),
                ("Is this the same for a 2025-26 return?", "That return comes under the 1961 Act, which has a similar table. This page has not re-read it, so confirm first."),
            ])),
        ],
        sources=[ACT, RULES, PORTAL], verified=VERIFIED,
    )]
