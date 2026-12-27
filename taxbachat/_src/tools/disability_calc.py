"""Disability and serious illness deduction calculator: your own disability (80U, now section 154), a dependant's
disability (80DD, now 127) and treatment of listed serious diseases (80DDB, now 128). Script: static/t/disab-calc.js.
Every rule here is taken from the site's own entries in data/health_family.py (checked 2026-12-08)."""

VERIFIED = "2026-12-08"

ACT = ("Income-tax Act, 2025, sections 127, 128 and 154 (Income Tax Department, PDF)",
       "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf")
EFILE = ("Deductions for salaried individuals (e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")

RELS = [("spouse", "Spouse"), ("child", "Child"), ("parent", "Parent"), ("sibling", "Brother or sister")]


def tools(ui):
    return [_calc(ui)]


def _person(ui, i):
    fld, chk, sel = ui.fld, ui.chk, ui.sel
    if i == 0:
        head = ""
        body = ""
        legend = "You"
    else:
        legend = f"Dependant {i} (optional)"
        head = chk(f"inc{i}", "Include this person", "A spouse, child, parent, brother or sister who depends on you")
        body = sel(f"rel{i}", "Relationship to you", RELS, pick="parent")
    body += (chk(f"dis{i}", "Has a disability certified at 40% or more" if i else "You have a disability certified at 40% or more")
             + fld(f"pct{i}", "Disability percentage", "As written on the certificate", "45" if i == 0 else "80")
             + (chk(f"u{i}", "This person claims 80U for their own disability", "You cannot claim 80DD for them if they do") if i else "")
             + chk(f"ill{i}", "Treated for a listed serious disease", "Cancer, chronic kidney failure, AIDS, certain neurological diseases, haemophilia, thalassaemia")
             + fld(f"age{i}", "Patient's age on 31 March 2027", "60 or older raises the limit", "45")
             + fld(f"sp{i}", "Spent on the treatment this year", "Bills you keep", "2,00,000")
             + fld(f"re{i}", "Reimbursed by an insurer or employer", "Taken off what you can claim", "0"))
    return ui.fs(legend, head + body)


def _calc(ui):
    fld, sel = ui.fld, ui.sel
    form = (
        ui.fs("You and your tax",
              sel("res", "Are you resident in India?", [("1", "Yes, resident"), ("0", "No, non-resident")], "All three deductions are for residents", pick="1")
              + sel("reg", "Regime you file under", [("old", "Old regime"), ("new", "New regime")], "The new regime gives none of these", pick="old")
              + fld("inc", "Your income taxed at slab rates, old regime", "After the standard deduction and other deductions, before these three", "10,00,000")
              + fld("age", "Your age on 31 March 2027", "", "40", p="age"))
        + "".join(_person(ui, i) for i in range(4))
    )
    return dict(
        slug="disability-deduction-calculator",
        group="family",
        also=["tax"],
        order=34,
        name="Disability and serious illness deduction calculator",
        title="Disability and serious illness deduction calculator",
        desc="Disability and serious illness deduction calculator: your or a dependant’s disability, listed diseases, "
             "per person, and old-regime tax saved.",
        blurb="The deduction for your disability, a dependant's disability and serious disease treatment, per person, and the tax it saves.",
        keywords=["80u", "80dd", "80ddb", "disability deduction", "serious illness", "section 154", "section 127", "section 128", "dependant disability"],
        h1="Disability and serious illness deduction calculator",
        lede="Add yourself and up to three dependants. See what each person's disability or serious disease treatment "
             "is worth as a deduction, the total, and how much tax it saves in the old regime.",
        form=form, script="t/disab-calc.js", scripts=["t/care-common.js"],
        example={"res": "1", "reg": "old", "inc": "1500000", "age": "40", "dis0": True, "pct0": "45",
                 "inc1": True, "rel1": "parent", "ill1": True, "age1": "68", "sp1": "150000", "re1": "50000"},
        assume="Assumes the rules as the site's guides state them: old regime only, and you are resident in India. It does not "
               "decide whether a disease is on the list or a certificate is valid; that rests on the papers you hold.",
        related=["own-disability-80u", "disabled-dependant-80dd", "specified-diseases-80ddb"],
        # ---- BEGIN round-74 disability-certificate-tracker, disabled-dependant-policy-checker
        next=[("disability-certificate-tracker", "How long your disability certificate lasts", "en"),
              ("disabled-dependant-policy-checker", "A maintenance policy for a disabled dependant", "en")],
        # ---- END round-74 disability-certificate-tracker, disabled-dependant-policy-checker
        sections=[
            ("How this is worked out", ui.steps([
                ("Your own disability (80U, section 154)", "Resident, with a disability certified at 40% or more: a flat ₹75,000, "
                 "or ₹1.25 lakh at 80% or more. No bills are needed."),
                ("A dependant's disability (80DD, section 127)", "For a spouse, child, parent, brother or sister with a disability "
                 "certified at 40% or more, when you spend on their care: up to ₹75,000, or ₹1.25 lakh at 80% or more. We count the full "
                 "amount, as under the old 80DD; see Things to check. It is not allowed "
                 "if the dependant claims 80U (now section 154) for their own disability."),
                ("Serious disease treatment (80DDB, section 128)", "What you spend, up to ₹40,000, or ₹1 lakh for a patient 60 or "
                 "older. Anything an insurer or employer reimbursed then comes off that amount. Only the listed diseases count."),
                ("Add them up and test the tax", "The calculator adds the amounts and works out your tax in the old regime with and "
                 "without them. The new regime gives none of them."),
            ])),
            ("Papers to keep", ui.bullets([
                "The disability certificate from a medical authority, showing the percentage and how long it is valid (yours, or the dependant's).",
                "A specialist's prescription naming the disease (a neurologist, oncologist, nephrologist, haematologist or similar; a government hospital doctor's prescription also works).",
                "The treatment bills, and any insurance claim settlement letter.",
            ])),
            ("Things to check", ui.bullets([
                "Old regime only. Compare it with the new one in the " + ui.tool("old-vs-new", "old vs new regime calculator") + ".",
                "You cannot claim 80DD for a dependant who claims 80U for their own disability.",
                "Renew a certificate when it expires to go on claiming.",
                "80DD: section 127(1) of the 2025 Act says a deduction “up to ₹75,000” (₹1.25 lakh for severe disability), "
                "where the old 80DD gave a flat sum. It doesn't say the deduction is limited to what you spent, as section "
                "128 does for 80DDB, and we haven't found official guidance: until it is confirmed, keep the bills and the "
                "insurer's receipts.",
                "Not stated in the guides, so check before relying on it: whether one person can bring both 80DD and 80DDB, whether a "
                "HUF can claim, and the exact test for who counts as dependent. This calculator allows both for one person and leaves HUFs out.",
                "Medical cover is a separate matter: see the " + ui.tool("health-insurance-80d-calculator", "health insurance 80D calculator")
                + ", the " + ui.tool("senior-citizen-tax-calculator", "senior citizen tax calculator") + " and the "
                + ui.tool("deduction-checker", "deduction checker") + ".",
            ])),
            ("Questions", ui.faq([
                ("Do I need bills for a disability deduction?", "Not for 80U, a flat amount. 80DD is for what you spend on a dependant's care, and the 2025 Act now says “up to ₹75,000”: keep the bills. The serious disease deduction works from bills."),
                ("What about the new regime?", "It gives none of these three deductions. If you have a disability, you still get a larger tax-free transport allowance in both regimes."),
            ])),
        ],
        sources=[ACT, EFILE], verified=VERIFIED,
    )
