"""Claiming a bank account or locker after a death: route, papers, bank's due date, payment for delay (round 89 E1, English only).
Script: static/t/bank-claim-death.js. Tests: tests/bank_claim_after_death.json.

Read on www.rbi.org.in on 27 December 2026.
  First issued as the Settlement of Claims in respect of Deceased Customers of Banks Directions, 2025 (RBI/2025-26/82, 26 September 2025,
  NotificationUser.aspx?Id=12901), for "all commercial banks and co-operative banks", to be in place "not later than March 31, 2026".
  In force today inside the Responsible Business Conduct Directions, 2025, "applicable from April 1, 2026". Paragraph numbers below are those of
  the commercial banks' version (BS_ViewMasDirections.aspx?id=13140, updated on 1 October 2026). The same section was read and compared word for word
  for small finance (13108), payments (13089), local area (13063) and regional rural banks (13039); for urban (13013) and rural (12987)
  co-operative banks the limit, days, payment, bond and trustee lines were read. Only the limit differs.
    282 not for "Government savings schemes administered by banks such as Senior Citizen Savings Scheme (SCSS), Public Provident Fund (PPF)";
    283(3) "Threshold limit means Rs 15 lakh or such higher limit as may be fixed by the bank" (co-operative banks: 5 lakh);
    284(3) nominees and survivors are paid "as a trustee of the legal heirs"; 285 joint account: "the nominee's right arises only after the death of all the
    depositors"; 286 no succession certificate, letter of administration, probate, indemnity or surety, "irrespective of the amount";
    287 to 289 simplified procedure: "less than the threshold limit" (the heading says "up to"), no will, no contesting claim, no court order;
    290 above the limit; 291, 292 will; 293 dispute or court order; 297 and before, fixed deposit closed early "without any penal charge";
    298 missing person; 299 to 314 lockers; 317 any branch, acknowledgment and list of missing papers; 319, 320 "15 calendar days from the date of
    receipt of all the required documents"; 321 "not less than the prevailing Bank Rate + 4 per cent per annum", only for "delay attributable to the bank",
    amount and Bank Rate as on the day all papers were received; 322 lockers "Rs 5,000 for each day of delay".
  Bank Rate: NotificationUser.aspx?Id=13777, revised "from 5.75 per cent to 6.25 per cent with immediate effect", 4 December 2026.
  Ombudsman: FAQDisplay.aspx?Id=153 (as read for tools/fraud_refund.py).
Not in the rule: how to count the days of interest (this page uses actual days over 365)."""

SLUG = "bank-claim-after-death"
VERIFIED = "2026-12-27"

# ---- RBI figures; paragraph numbers in the docstring, quotes in VERIFY.md.
RBI = dict(lim=1500000, limCoop=500000, days=15, over=4, locker=5000, start="2026-04-01", rate=6.25, rateFrom="2026-12-04")

NOW = ("Reserve Bank of India: Commercial Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, paragraphs 282 to 325",
       "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13140")
FIRST = ("Reserve Bank of India: Settlement of Claims in respect of Deceased Customers of Banks, 26 September 2025",
         "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12901&Mode=0")
COOP = ("Reserve Bank of India: the same rules for urban co-operative banks", "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13013")
RATE = ("Reserve Bank of India: change in Bank Rate, December 2026", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13777&Mode=0")
OMB = ("Reserve Bank of India: questions on the Integrated Ombudsman Scheme, 2026", "https://www.rbi.org.in/Scripts/FAQDisplay.aspx?Id=153")

CSS = (".bc-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;overflow-wrap:anywhere;text-align:start}"
       "@media screen{:root[data-skin=editorial] .out .bc-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".bc-l{margin:6px 0 0;padding-inline-start:20px}.bc-l li{margin:4px 0}.tt.bc-t th,.tt.bc-t td{text-align:start;white-space:normal}")


def tools(ui):
    fs, fld, sel, seg, date = ui.fs, ui.fld, ui.sel, ui.seg, ui.date
    R = RBI
    big, small = f"₹{R['lim'] // 100000} lakh", f"₹{R['limCoop'] // 100000} lakh"
    form = (fs("The account",
               sel("bc_kind", "What did they have?", [("dep", "Savings, current or fixed deposit"), ("lock", "Bank locker or items in safe custody"),
                                                      ("gov", "PPF, senior citizen or other government scheme")])
               + sel("bc_how", "Who is named on it?", [("", "Choose"), ("nom", "A nominee"), ("sur", "A joint holder, with a survivor clause"),
                                                       ("jnt", "A joint holder, with no survivor clause"), ("none", "Nobody")],
                     "A survivor clause reads like “either or survivor”")
               + seg("bc_bank", "Kind of bank", [("com", "Any other bank"), ("coop", "Co-operative")])
               + fld("bc_bal", "Total in the accounts", "With interest. Leave blank for a locker", "8,00,000"))
            + fs("The family",
                 seg("bc_will", "Is there a will?", [("no", "No"), ("yes", "Yes")])
                 + seg("bc_disp", "Does anyone dispute the claim?", [("no", "No"), ("yes", "Yes")])
                 + seg("bc_ord", "Has a court told the bank not to pay?", [("no", "No"), ("yes", "Yes")]))
            + fs("Dates, if you have started",
                 date("bc_gd", "Date the bank had every paper", "Leave blank if not yet")
                 + date("bc_sd", "Date the bank paid", "For a locker, the date it wrote to fix a visit. Blank if not yet"))
            + ui.opt("More details",
                     fld("bc_lim", "Your bank’s own limit, if higher", f"The rule’s limit is {big}, or {small} for a co-operative bank")
                     + fld("bc_br", "RBI Bank Rate that day (%)", "Only for papers given before 4 December 2026, or if it has changed since", "6.25", dec=True)))
    return [dict(
        slug=SLUG, group="family", order=72, who=["salaried", "biz", "senior"],
        name="Claim a bank account after a death",
        title="Bank account after a death: how to claim",
        blurb="Someone has died and left money in a bank. See which papers the bank can ask for, when it must pay, and a letter to give it.",
        keywords=["father died bank account", "bank claim after death", "deceased account claim", "nominee claim bank", "death claim bank documents", "no nominee bank account",
                  "succession certificate bank", "locker after death", "legal heir bank money", "papa ke bank account se paise", "15 days bank death claim"],
        h1="Claiming a bank account after a death",
        desc="Claim a bank account after a death: the papers the bank can ask for with or without a nominee, its 15-day limit, pay for delay, and a letter.",
        lede="We are sorry for your loss. There is no need to do this today. When you are ready, answer a few questions to see which papers the bank can ask for, "
             "how soon it must act, and a short letter to take with you.",
        form=form, script="t/bank-claim-death.js", scripts=["t/eq-common.js"], css=CSS, data=R,
        example={"bc_kind": "dep", "bc_how": "none", "bc_bank": "com", "bc_bal": "800000", "bc_gd": "2026-12-07", "bc_sd": "2027-01-01"},
        empty="Choose who is named on the account.",
        out_title="What the bank needs",
        next=[("bank-complaint-escalation", "The bank will not fix it? Your next step", "en"),
              ("tax-after-a-death", "Their last tax return, step by step", "en"),
              ("legal-heir-share-calculator", "No will? Who gets how much", "en"),
              ("death-benefits-to-family-tax-sorter", "Gratuity, PF and insurance paid to the family", "en"),
              ("unclaimed-money-checklist", "Find old deposits, PF and shares they left", "en"),
              ("nomination-planner", "Check the nominees on your own accounts", "en"),
              ("bank-locker-loss-compensation", "Things missing from the bank locker? What the bank pays", "en"),  # round-91
              ("share-transmission-after-death", "Shares or funds too? Move them to the family", "en"),  # round-93
              ("pmjjby-pmsby-cover-checker", "₹436 or ₹20 in the passbook? They may have had life cover", "en"),  # round-110
              ("death-in-family-path", "The whole list: what to do after a death, in order", "en")],  # round-90
        assume="Uses the Reserve Bank’s rules for banks, in force from 1 April 2026. The bank decides if your papers are in order. Interest is counted on actual days over 365, "
               "which the rule does not spell out.",
        small="Information, not advice. Not the Reserve Bank or a bank. If the family disagrees or a large sum is involved, see a lawyer.",
        sections=[
            ("A worked example", f"<p>Meena’s father left ₹8,00,000 in a savings account, with no nominee and no will. Nobody disputes it. As this is below {big}, she needs no court paper. "
             "The bank had every paper on 7 December 2026, so it should pay by 22 December. It paid on 1 January 2027, 10 days late. If the delay was the bank’s, it owes at least "
             f"{R['rate'] + R['over']:g}% a year on ₹8,00,000 for 10 days: about <b>₹2,247</b>.</p>"),
            ("Which papers, in short", ui.table(["Your case", "Papers"], [
                ["A nominee or survivor is named", "Claim form, death certificate, your ID and address proof. Whatever the amount"],
                [f"Nobody named, up to {big} ({small} in a co-operative bank)", "Those three, a bond of indemnity (a promise to repay if someone else has a better claim), a no-objection letter from heirs "
                 "who are not claiming, and a legal heir certificate or a declaration by someone who knows the family"],
                ["Nobody named, above that", "A succession certificate from a court with the first three. Or the longer list with a legal heir certificate or a sworn affidavit; the bank may also ask for a guarantor"],
                ["There is a will", "Probate or letter of administration. The bank may choose to accept an undisputed will without it"],
                ["The family disagrees", "A court paper that settles who is entitled"],
            ], "bc-t")),
            ("Good to know", ui.bullets([
                "You can hand in the claim at any branch of the bank. Ask for a written acknowledgment, and for a list of anything missing.",
                "The bank must keep the forms at its branches and on its website.",
                "A fixed deposit can be closed early after a death without a penalty. In a joint deposit, the living holders and the heirs may both need to agree.",
                "Do not use the person’s card, PIN or net banking to take money out after the death. Claim it instead.",
                "If they died abroad, the bank must accept a death certificate that is certified there, for example by the Indian embassy or by apostille.",
            ])),
            ("Questions", ui.faq([
                ("I am the nominee. Is the money mine?", "Not by that alone. The Reserve Bank’s rules say the bank pays a nominee or survivor as a trustee for the legal heirs. Others with a right to the money can still "
                 "claim it from you. " + ui.tool("legal-heir-share-calculator", "See who the heirs may be when there is no will") + ", and ask a lawyer if you are unsure."),
                ("One of two nominees has also died. What now?", "If each was given a share, that person’s share is treated as having no nominee. Check that part here as “Nobody”."),
                ("The person is missing, not known to have died.", "The bank will usually need a court order. For less than ₹1 lakh, it must accept the police FIR and the police report that the person could not be traced."),
                ("Is there tax on this money?", "Interest up to the date of death goes in their last return. " + ui.tool("tax-after-a-death", "See the last return, step by step") + "."),
                ("Is anything I type sent or saved?", "Nothing is sent. This page asks for no names or account numbers. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[NOW, FIRST, COOP, RATE, OMB], verified=VERIFIED,
    )]
