"""Two disability calculators (round 74, English only): disability-certificate-tracker (which tax years a certificate
covers, when to renew, which form goes with the return, a calendar file) and disabled-dependant-policy-checker (does a
maintenance policy for a disabled dependant meet section 127(2), and what is taxed if the dependant dies first).
Scripts: static/t/disability-cert.js, static/t/dependant-policy.js. Tests: tests/disability_cert.json,
tests/dependant_policy.json. CSS prefixes: dc-, dp-. The per-person deduction for a year stays in
disability-deduction-calculator (tools/disability_calc.py).

Read on 27 December 2026:
  - Income-tax Act, 2025, Gazette text (egazette 265620). Section 127(1) (page 162): "shall be allowed a deduction up
    to ₹ 75000 from his gross total income". Page 163: 127(1)(b), a scheme of "the Life Insurance Corporation or any
    other insurer or the Administrator, or the specified company ... approved by the Board"; 127(2)(a): "payment of an
    annuity or lump sum amount for the benefit of a dependant ... (i) on the death of the individual ... or (ii) on
    attaining the age of sixty years or more by such individual ... and the payment or deposit to such scheme has been
    discontinued"; 127(2)(b): "nominates the dependant ... or any other person or a trust to receive the payments on
    behalf of and for the benefit of such dependant"; 127(3): ₹ 125000 for severe disability; 127(4): "the amount paid
    or deposited under sub-section (1)(b) shall be deemed to be the income of the assessee of the tax year in which it
    is received"; 127(5): (4) "shall not apply to the amount received by the dependant ... before his death ... by
    application of the condition referred to in sub-section (2)(a)(ii)"; 127(7): no deduction "for any tax year
    succeeding the tax year in which the said certificate expires, unless a new certificate is obtained"; 127(8): not a
    dependant who has claimed section 154. 127(9)(b) (pages 163 to 164): who is a dependant.
  - Section 154 (pages 185 to 186): "certified by a medical authority, at any time during the tax year"; 154(2)(b).
  - Section 202(2)(a)(xii) (page 227): the new regime gives no Chapter VIII deduction but 124, 125(2) and 146.
  - Schedule II, Table Sl. No. 2, column C(c)(i) (page 499): "any sum received under section 127(4)" is not exempt.
  - Income-tax Rules, 2026, rule 61(2): Form No. 30 for autism, cerebral palsy or multiple disability, else the form in
    the notifications of 1 June 2001 and 18 February 2002; rule 61(3): a temporary certificate is valid "starting from
    the tax year during which the certificate was issued and ending with the tax year during which the validity of such
    certificate expires". Finance Act 2026 does not amend sections 127 or 154.
Not settled by the text, so hedged on the pages: (a) whether 127(1) is limited to what was spent (as in
tools/disability_calc.py); (b) 127(4) where the payout differs from the premiums, or no deduction was ever claimed;
(c) how a certificate under the 2016 disability law fits rule 61's older forms; (d) 40% for Form No. 30 conditions."""

VERIFIED = "2026-12-27"
TRACK, POLICY = "disability-certificate-tracker", "disabled-dependant-policy-checker"

# Sections 127(1), 127(3) and 154(1); disability percentages from the 1995 Act the sections point to.
RULE = dict(base=75000, severe=125000, minPct=40, sevPct=80)

RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 61, disability certificates and Form No. 30 "
         "(Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")


def _act(what):
    return ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): " + what + " (e-Gazette)",
            "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


SMALL = "Information, not advice. Not the Income Tax Department or any official body. Your entries stay in this browser."


def tools(ui):
    return [_tracker(ui), _policy(ui)]


def _tracker(ui):
    fs, fld, seg, sel, datef = ui.fs, ui.fld, ui.seg, ui.sel, ui.date
    form = (
        fs("Whose certificate",
           seg("who", "The certificate is for", [("self", "Me"), ("dep", "A dependant")])
           + sel("type", "Disability on the certificate",
                 [("ntrust", "Autism, cerebral palsy or multiple disability"), ("other", "Any other disability")],
                 "It decides the form", pick="other")
           + fld("pct", "Disability percentage", "As written on the certificate", "45"))
        + fs("The certificate",
             seg("kind", "What it says", [("temp", "Temporary, or to be reassessed"), ("perm", "Permanent")])
             + datef("issue", "Date it was issued")
             + datef("expiry", "Date it is valid until", "Leave blank if permanent")))
    return dict(
        slug=TRACK, group="family", also=["tax"], order=35,
        name="Disability certificate tracker",
        title=f"Disability certificate tracker: years covered, FY {ui.TAX_YEAR}",
        blurb="Is your disability certificate about to expire? See the last tax year it covers, when to renew it and "
              "which form goes with the return.",
        keywords=["disability certificate expiry", "disability certificate validity", "form 30 disability",
                  "form 10-ia", "80u certificate renewal", "80dd certificate", "temporary disability certificate",
                  "udid renewal tax", "rule 61", "section 154 certificate"],
        h1="Disability certificate tracker",
        desc="Disability certificate tracker: the tax years a temporary certificate covers, the last date to renew, "
             "the form for your return and a calendar reminder.",
        lede="A temporary disability certificate supports the deduction only up to the tax year in which it expires. "
             "Enter its dates to see each year covered, when you need a new one and the form to file.",
        form=form, script="t/disability-cert.js",
        css=".dc-l{margin:6px 0 0;padding-inline-start:20px}.dc-l li{margin:4px 0}.dc-i{display:flex;flex-wrap:wrap;gap:8px}",
        data=dict(rule=RULE),
        example={"who": "self", "type": "other", "pct": "45", "kind": "temp", "issue": "2024-06-10",
                 "expiry": "2027-06-09"},
        empty="Enter the date your certificate was issued and the date it is valid until.",
        out_title="What your certificate covers",
        next=[("disability-deduction-calculator", "The disability deduction and the tax it saves"),
              (POLICY, "A maintenance policy for a disabled dependant", "en")],
        related=["own-disability-80u", "disabled-dependant-80dd"],
        assume="The years follow rule 61(3), from the dates you enter. It doesn't judge whether a certificate is valid: "
               "that rests on the paper and the authority that issued it.",
        sections=[
            ("How the years are counted", ui.steps([
                ("First year", "The tax year (1 April to 31 March) in which the certificate was issued."),
                ("Last year", "The tax year in which it expires. A certificate that runs out in June still covers the "
                 "whole of that tax year."),
                ("After that", "No deduction for a later year unless you get a new certificate and file it with that "
                 "year's return (section 127(7) for a dependant, section 154(2) for yourself)."),
                ("The new certificate", "It counts from the tax year in which it is issued. So to leave no gap, have "
                 "it issued by 31 March of the first year the old one doesn't cover."),
            ])),
            ("Which form", ui.table(["Disability", "Form", "Who signs"], [
                ["Autism, cerebral palsy, multiple disability", "Form No. 30",
                 "A neurologist with an MD in Neurology (a paediatric neurologist for a child), or a Civil Surgeon or "
                 "Chief Medical Officer of a government hospital"],
                ["Any other", "The disability certificate form in the government's 2001 and 2002 notifications",
                 "The medical authority under the disability law"],
            ])),
            ("Before you rely on it", ui.bullets([
                "The deduction is for the old regime and for residents of India only.",
                "Rule 61 still names the forms under the older disability law. If yours was issued under the 2016 law or "
                "as a UDID card, ask a chartered accountant or the portal's help desk what to attach.",
                "For a dependant, you can't claim if they claim the deduction for themselves.",
                "Medical boards can take weeks. Ask for the reassessment well before the date.",
            ])),
            ("Questions", ui.faq([
                ("My certificate expired in the middle of the year. Do I lose the deduction?", "Not for that year. The "
                 "rule treats it as valid up to the tax year in which it expires."),
                ("Does a permanent certificate need renewing?", "The renewal rule is for certificates that say the "
                 "disability must be reassessed. A permanent one has no last year under it."),
                ("Are my dates saved?", "Only in this browser, so the page remembers them; Start again clears them."),
            ])),
        ],
        small=SMALL,
        sources=[_act("section 127, dependant with disability (Gazette pages 162 to 164); section 154, person with "
                      "disability (pages 185 to 186); section 202(2), new regime (page 227)"), RULES],
        verified=VERIFIED,
    )


def _policy(ui):
    fs, fld, seg, sel, chk = ui.fs, ui.fld, ui.seg, ui.sel, ui.chk
    form = (
        fs("Your dependant",
           sel("rel", "Relationship to you", [("child", "Child"), ("spouse", "Spouse"), ("parent", "Parent"),
                                              ("sibling", "Brother or sister"), ("other", "Someone else")], pick="child")
           + chk("dep", "They depend wholly or mainly on you for support", on=True)
           + fld("pct", "Disability percentage", "As written on the certificate", "80")
           + chk("cert", "Their disability certificate covers this tax year", "Check it in the certificate tracker",
                 on=True)
           + chk("own", "They claim the disability deduction for themselves"))
        + fs("The policy",
             sel("appr", "Is it a disability maintenance scheme approved for this deduction?",
                 [("yes", "Yes, the insurer says so in writing"), ("ask", "Not sure"),
                  ("no", "No, an ordinary policy")], "From LIC, another insurer or UTI", pick="yes")
             + sel("trig", "When does it pay for your dependant?",
                   [("death", "When you die"), ("both", "When you die, or from 60 once premiums stop"),
                    ("sixty", "Only from 60, once premiums stop"), ("sixtyon", "Only from 60, with premiums still being paid"),
                    ("date", "On some other date")], pick="death")
             + sel("nom", "Who is the nominee?",
                   [("dep", "Your dependant"), ("for", "A person or trust, for your dependant's benefit"),
                    ("else", "Someone else, for themselves"), ("none", "Nobody yet")], pick="dep")
             + fld("prem", "Premium paid this year", "₹", "60,000")
             + fld("paid", "Total premiums paid so far", "₹, with this year's", "6,00,000")
             + fld("care", "Other spending on their care this year", "Treatment, nursing, training, rehabilitation", "0"))
        + fs("What has happened",
             sel("ev", "Event", [("none", "Nothing yet"), ("first", "My dependant died before me"),
                                 ("me", "The policyholder died"), ("sixty", "I turned 60 and it now pays")], pick="none")
             + fld("recd", "Money that came back to you", "If your dependant died. Blank if not paid yet", "6,00,000")
             + fld("before", "Paid to your dependant before they died", "Payouts after you turned 60", "0"))
        + fs("Your tax",
             seg("regime", "Your regime", [("old", "Old"), ("new", "New")], p="regime")
             + chk("res", "I am resident in India", on=True)
             + fld("inc", "Your income taxed at slab rates", "After the standard deduction and other deductions",
                   "12,00,000")
             + fld("age", "Your age at the end of the tax year", "", "45", p="age")))
    return dict(
        slug=POLICY, group="family", also=["tax"], order=36,
        name="Disabled dependant policy checker",
        title=f"Disabled dependant policy checker, FY {ui.TAX_YEAR}",
        blurb="Buying or holding a maintenance policy for a disabled child or relative? Check the conditions, the "
              "deduction and the tax if they die before you.",
        keywords=["policy for disabled child", "jeevan aadhar tax", "80dd insurance policy", "disabled dependant policy",
                  "section 127 policy", "maintenance policy disabled dependent", "80dd dependant dies first",
                  "special child insurance tax", "80dd lic policy conditions"],
        h1="Disabled dependant policy checker",
        desc="Disabled dependant policy checker: does a maintenance policy for a disabled child meet section 127, the "
             "deduction, and the tax if they die before you.",
        lede="A policy that will support a disabled child or relative after you can earn an old-regime deduction, if it "
             "pays at the right time to the right person. Check yours, and see what is taxed if your dependant dies "
             "first.",
        form=form, script="t/dependant-policy.js", scripts=["t/care-common.js"],
        css=".dp-l{margin:6px 0 0;padding-inline-start:20px}.dp-l li{margin:4px 0}",
        data=dict(rule=RULE),
        example={"rel": "child", "dep": True, "pct": "80", "cert": True, "appr": "yes", "trig": "both", "nom": "for",
                 "prem": "60000", "paid": "600000", "ev": "first", "recd": "600000", "regime": "old", "res": True,
                 "inc": "1200000", "age": "45"},
        empty="Enter the disability percentage and the premium you pay.",
        out_title="Your policy",
        next=[(TRACK, "How long the disability certificate lasts", "en"),
              ("disability-deduction-calculator", "Every disability deduction in the family, added up")],
        related=["disabled-dependant-80dd", "own-disability-80u"],
        assume=f"Tax year {ui.TAX_YEAR}, an individual (a HUF can also claim for a member). The tax is worked out at slab "
               "rates by the site's tax engine, with cess.",
        sections=[
            ("What the policy must do", ui.steps([
                ("Come from the right place", "A scheme of LIC, another insurer or UTI for the maintenance of a dependant "
                 "with a disability, approved by the Board. Ask the insurer to confirm this in writing."),
                ("Pay at the right time", "An annuity or a lump sum for your dependant when you die; or once you are 60 "
                 "or older and have stopped paying into it."),
                ("Name the right person", "Your dependant, or another person or a trust who receives the money for your "
                 "dependant's benefit."),
            ])),
            ("If your dependant dies first", ui.bullets([
                "What you paid in counts as your income in the tax year you get it back (section 127(4)).",
                "The life insurance exemption doesn't cover that money: Schedule II leaves it out.",
                "Payouts your dependant had already received after you turned 60 are not caught by this rule.",
                "The words make no exception for years in which you claimed no deduction, such as years in the new "
                "regime. Ask a chartered accountant if that is your case.",
            ])),
            ("Before you rely on it", ui.bullets([
                "Old regime only, and only for a resident in India.",
                "The Act says a deduction “up to” the limit, where the old 80DD (now section 127) gave a flat sum. "
                "Whether it is capped at what you spent is not confirmed, so this page shows both.",
                "Buy a policy for the support it gives. The deduction is one limit for each dependant, shared with what "
                "you spend on their care.",
            ])),
            ("Questions", ui.faq([
                ("Can my other child be the nominee?", "Yes, if they receive the money for your dependant's benefit. A "
                 "nominee who takes it for themselves doesn't meet the condition."),
                ("Is the payout taxed when the policyholder dies first?", "The rule for a dependant's early death "
                 "doesn't apply. Whether an annuity is the dependant's own income is a separate question: check it."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers it; Start again clears it."),
            ])),
        ],
        small=SMALL,
        sources=[_act("section 127, maintenance of a dependant with disability (Gazette pages 162 to 164); section "
                      "202(2), new regime (page 227); Schedule II, Table Sl. No. 2, life insurance sums (page 499)")],
        verified=VERIFIED,
    )
