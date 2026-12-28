"""Family emergency tax file: a guided form, one block per family member, for where the PAN card is, who holds the
e-filing login, which banks, demat accounts, insurers, PF and NPS accounts exist (names only), the nominees, pending
returns and the CA's contact. Prints as a "where everything is" document with the legal-heir steps from
tax-after-a-death. Script: static/t/fam-file.js. See _src/TOOLS.md.

Privacy: every field is data-nosave (the framework never stores it) and text is data-noshare (never in a link).
The page keeps a copy only if the visitor ticks "Keep in this browser" (localStorage key tb-fef), with a Clear button.

Read on 2026-12-26:
  - Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620), section 302(1), local text line 18421:
    "302. (1) Where a person dies, his legal representative shall be liable to pay ..." (Gazette page 339, as cited
    and quoted in tools/tax_after_death.py). Finance Act 2026 does not amend it (tools/tax_after_death.py).
  - The legal-heir registration steps and documents are the ones tools/tax_after_death.py took from the e-filing
    portal's user manual and FAQs (read 2026-12-25); this page only points to them.
No figures. Nothing here is a legal requirement: the list of what to record is a practical checklist, said so on the page.
"""
import tools.tax_after_death as tad

VERIFIED = "2026-12-26"
SLUG = "family-emergency-tax-file"
N = 3   # family members on the form

FIELDS = [   # (suffix, label, hint, placeholder, textarea?)
    ("pan", "Where the PAN card is kept", "The place, not the number", "Blue folder, top shelf of the bedroom cupboard", False),
    ("login", "Who can log in to their e-filing account", "A name only. Never write the password here", "Ravi (son) knows where the login is kept", False),
    ("bank", "Bank accounts", "Bank and branch names. At most the last 4 digits", "SBI, MG Road branch (ends 4321)\nHDFC savings", True),
    ("demat", "Demat, broker and mutual fund accounts", "Names only", "Zerodha demat\nMutual funds through CAMS", True),
    ("ins", "Insurance policies", "Insurer and type of policy", "LIC term policy\nStar Health family floater", True),
    ("pf", "PF, PPF and NPS", "Where the papers are, and who the employer was", "EPF with last employer, ABC Ltd\nNPS through the bank", True),
    ("nom", "Nominees", "Who is named on which account or policy", "Wife on the bank accounts and LIC\nSon on the demat", True),
    ("pend", "Returns, refunds or notices still open", "Tax years not filed, refunds awaited, any notice", "Return for 2025-26 filed, refund pending", True),
    ("ca", "Chartered accountant or tax helper", "Name and phone number", "Mehta and Co, 98xxxxxx10", False),
]

CSS = (".fe-w .fld.ar textarea{min-height:3.2em}.fe-warn{border:2px solid var(--warn);border-radius:var(--r);padding:10px 12px;margin:0 0 12px}"
       ".fe-warn strong{display:block;margin-block-end:4px}.fe-btns{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0 0}"
       ".fe-doc h3{margin:18px 0 6px}.fe-doc table{width:100%;border-collapse:collapse}"
       ".fe-doc th,.fe-doc td{text-align:start;vertical-align:top;padding:6px 8px;border-block-end:1px solid var(--hair)}"
       ".fe-doc td{white-space:pre-line}.fe-doc ol{padding-inline-start:22px}"
       "@media print{.fe-doc h3{break-after:avoid}.fe-doc table{break-inside:auto}.fe-doc tr{break-inside:avoid}}")

WARN = ('<div class="fe-warn" role="note"><strong>Before you type: keep this private.</strong>'
        "Write where things are and whose name is on them, not the secrets themselves. Never enter passwords, PINs, OTPs, "
        "full account numbers, full PAN or Aadhaar numbers. Nothing you type leaves this browser and nothing is saved unless "
        "you tick Keep in this browser below. On a shared or office computer, leave it unticked and press Clear when you finish. "
        "The printout is as sensitive as the papers it points to: keep it with them.</div>")


def tools(ui):
    fld, fs, area, chk, opt = ui.fld, ui.fs, ui.area, ui.chk, ui.opt

    def member(i):
        inner = fld(f"m{i}_name", "Name and relation", "", "Asha (me)" if i == 1 else "Name (relation)", kind="text")
        for suf, lab, small, ph, ta in FIELDS:
            fid = f"m{i}_{suf}"
            inner += area(fid, lab, small, ph, 2) if ta else fld(fid, lab, small, ph, kind="text")
        return inner

    blocks = fs("Family member 1", member(1))
    for i in range(2, N + 1):
        blocks += opt(f"Family member {i}", member(i))
    house = fs("For the whole family",
               fld("h_will", "Where the will and property papers are", "", "Bank locker, SBI MG Road; key in the study drawer", kind="text")
               + fld("h_who", "Who to call first", "A family member or friend who knows this file exists", "Ravi, 98xxxxxx21", kind="text")
               + chk("fe_keep", "Keep in this browser", "Off unless you tick it. Saved only on this device, until you press Clear"))
    form = ('<div class="fe-w">' + WARN + blocks + house
            + '<div class="fe-btns"><button type="button" class="btn" id="fe_clear">Clear everything on this page</button></div></div>')
    # Never saved or shared by the calculator framework: the script keeps its own copy only when Keep is ticked.
    form = form.replace("<input ", "<input data-nosave ").replace("<textarea ", "<textarea data-nosave ")
    labels = {s: lab for s, lab, *_ in FIELDS}
    return [dict(
        slug=SLUG,
        group="family", also=["filing"], order=73,
        name="Family emergency tax file",
        blurb="Where each family member’s PAN, e-filing login, accounts, nominees and CA are, printed as one page your family can use.",
        keywords=["where everything is", "family emergency file", "in case of death documents", "nominee list", "legal heir checklist",
                  "estate planning checklist", "family financial records", "what to do if spouse dies tax"],
        h1="Family emergency tax file",
        title="Family emergency tax file: where everything is, printed",
        desc="List where each family member’s PAN, e-filing login, bank, demat, insurance, PF and nominees are, and print it. "
             "Names only, kept in your browser.",
        lede="If someone in the family dies or falls ill, the others need to know where the papers are and who to call. "
             "Write it down here for each person, names and places only, and print one page to keep with your important papers.",
        form=form,
        script="t/fam-file.js",
        data={"n": N, "labels": labels},
        example={"m1_name": "Asha (me)", "m1_pan": "Blue folder, bedroom cupboard", "m1_login": "Ravi (son) knows where it is kept",
                 "m1_bank": "SBI, MG Road branch (ends 4321)", "m1_nom": "Ravi on the bank account", "m1_ca": "Mehta and Co"},
        empty="Enter at least the first family member’s name.",
        out_title="Where everything is",
        layout="stack",
        next=[("tax-after-a-death", "Tax after a death: the final return"),
              ("family-return-tracker", "Track each family member’s return"),
              ("who-signs-the-return", "Who can sign a return for someone who is ill or abroad", "en"),  # round-81 who-signs-the-return
              ("ca-handoff-pack", "CA hand-off pack"),
              ("family-money-talk-sheet", "The questions to ask your family, one at a time", "en"),  # round-67 family-money-talk-sheet
              ("document-redactor", "Black out a document photo before you share it", "en"),  # round-67 document-redactor
              ("edli-death-insurance-calculator", "The free life insurance in a PF account", "en"),  # round-85 edli-death-insurance-calculator
              ("unclaimed-money-checklist", "A parent’s old deposits, PF, shares or insurance? Unclaimed money checklist", "en"),  # round-69 unclaimed-money-checklist
              ("nomination-planner", "Which accounts have no nominee?", "en")],  # round-89 nomination-planner
        assume="A practical checklist, not a legal requirement: the Act does not say what a family must record. Nothing here "
               "is sent anywhere or linked to the income tax portal.",
        small="Information, not advice. The legal-heir steps follow the e-filing portal’s user manual as read for the tax-after-a-death page.",
        css=CSS,
        sections=[
            ("Why keep this file", "<p>When a person dies, their legal heir has to deal with what they owed in tax: the Act "
             "says the legal representative “shall be liable to pay any sum which the deceased would have been liable to pay” "
             "(section 302(1) of the Income-tax Act, 2025). That means filing their last return, claiming refunds, answering "
             "notices and closing accounts. Most of the delay is in finding the papers and logins. This page is a list of "
             "where they are, made while everyone can still answer.</p>"),
            ("What to write, and what never to write", ui.table(["Write this", "Never this"], [
                ["Where the PAN card is kept", "The PAN number itself"],
                ["Who knows where the e-filing login is kept", "The password, PIN or OTP"],
                ["Bank name and branch, last 4 digits at most", "The full account number, card number or CVV"],
                ["Insurer and type of policy, the nominee", "Policy passwords or app logins"],
            ]) + "<p>The page warns you if something you typed looks like a password, a PAN or a long number.</p>"),
            ("What happens to what you type", ui.bullets([
                "It stays in this browser. Nothing is uploaded and nothing goes into the page address or a share link.",
                "It is not saved unless you tick Keep in this browser. Then it is kept on this device only, until you press Clear.",
                "Print it or save it as PDF from the result. Keep the printout with your important papers, not in an email.",
            ])),
            ("After a death: the tax steps", ui.steps([
                ("Find the papers", "Use this file to collect the PAN card, death certificate, bank and investment statements."),
                ("Register as legal heir", "On the e-filing portal, from your own account: Authorised Partners, then Register as "
                 "representative assessee. Full steps on " + ui.tool("tax-after-a-death", "tax after a death") + "."),
                ("File the final return", "Income up to the date of death goes in their final return, filed by the legal heir."),
                ("Claim what is due", "Tell each bank, insurer, PF and NPS office, with the nominee’s papers."),
            ])),
            ("Questions", ui.faq([
                ("Is it safe to type this here?", "Nothing leaves your browser. Still, write only names and places, never passwords "
                 "or full numbers, and press Clear on a shared computer."),
                ("Does my family need to register anywhere now?", "No. The legal-heir registration on the e-filing portal is done "
                 "only after a death. See " + ui.tool("tax-after-a-death", "tax after a death") + "."),
            ])),
        ],
        sources=[tad.ACT, tad.MANUAL, tad.HEIRFAQ],
        verified=VERIFIED,
    )]
