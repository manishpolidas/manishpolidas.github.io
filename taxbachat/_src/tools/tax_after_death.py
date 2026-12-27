"""Tax after a death: which return each amount goes in (the person's final return, filed by the legal heir, or the
estate or heirs afterwards), the tax on the final return, and a checklist for the legal heir. Script:
static/t/heir-tax.js. See _src/TOOLS.md.

Read on 2026-12-25:
  - Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620):
      section 302, legal representatives, Gazette pages 339 to 340. (1) "Where a person dies, his legal representative
        shall be liable to pay any sum which the deceased would have been liable to pay if he had not died, in the like
        manner and to the same extent as the deceased." (2) proceedings against the deceased continue against the legal
        representative. (3) "The legal representative of the deceased shall be deemed to be an assessee". (4) "Subject
        to the provisions of sub-sections (5), (6) and (7), the liability of a legal representative referred to in
        sub-section (1) shall be limited to the extent to which the estate of the deceased is capable of meeting the
        liability." (5) personally liable if, while the tax is unpaid, he "creates a charge on or disposes of or parts
        with any assets of the estate"; (6) that liability is "limited to the value of the asset so charged, disposed
        of or parted with". (7) sections 304(2), 304(5) and 305 apply.
      section 2(65), "legal representative" has the meaning in section 2(11) of the Code of Civil Procedure, 1908
        (Gazette page 16).
      section 312, executors (Gazette page 345). (1) "The income of the estate of a deceased person shall be chargeable
        to tax in the hands of the executor as an individual, if there is only one executor, or as an association of
        persons, if the executors are more than one." (3) executor includes an administrator. (5) separate assessments
        for "the period from the date of the death to the date of complete distribution to the beneficiaries".
        (6) income distributed to a specific legatee in the year is taxed in the legatee's hands instead.
      section 15(1)(a), "any salary due from an employer to an assessee in the tax year, whether paid or not"
        (Gazette page 37).
      section 22(1)(a), 30% of the annual value off rent (Gazette page 47).
      section 93(1)(d), family pension "a regular monthly amount payable by the employer to a family member of an
        employee upon the death of such employee" (Gazette page 141).
    Finance Act 2026 does not amend sections 302 or 312 (searched fa26/fact.html).
  - Income-tax Rules, 2026, rule 203(2): TDS credit goes to another person when the deductee declares the income is
    assessable in that person's hands.
  - e-filing portal, "Register as Legal heir of Deceased" user manual and "Register as Legal Heir" FAQs: the steps
    (Authorised Partners > Register as representative assessee > Deceased (legal heir)), the documents, OTP to the heir,
    "processed by Income Tax Department within 7 days", and the separate "Estate of Deceased" category for an executor.
    The manual still cites section 159 of the 1961 Act, which is section 302 of the 2025 Act.
Not found in the Act or on the portal, so hedged on the page: how income after the death is taxed when there is no
executor (the heirs, each on their share, is the usual reading), and which ITR form an estate files.
"""
import tools.tax_calendar as cal

VERIFIED = "2026-12-25"
SLUG = "tax-after-a-death"

_MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November",
        "December"]
_have = {x["id"]: x for x in cal.items()}
_DUE, _LATE = _have["itr12-ty2627"], _have["belated-ty2627"]
assert _DUE["status"] == "set" and _LATE["status"] == "set", "tax_calendar status changed: check tools/tax_after_death.py"


def _words(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {_MON[int(m) - 1]} {y}"


DUE, LATE = _words(_DUE["iso"]), _words(_LATE["iso"])

ACT = ("Income-tax Act, 2025: section 302, legal representatives (Gazette page 339); section 312, executors (Gazette "
       "page 345); section 15, salaries (Gazette page 37); section 22 (Gazette page 47); section 93(1)(d), family "
       "pension (Gazette page 141)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
MANUAL = ("e-filing portal: Register as Legal heir of Deceased, user manual (cites section 159 of the 1961 Act, now "
          "section 302)", "https://www.incometax.gov.in/iec/foportal/help/RegisterasLegalHeirUserManual")
HEIRFAQ = ("e-filing portal: Register as Legal Heir FAQs (documents for a legal heir and for the estate's executor)",
           "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/Managing-your-Account/Register-as-Legal-Heir")
RULES = ("Income-tax Rules, 2026, rule 203: credit for tax deducted at source (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = (".hd-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"
       ".hd-ck{margin:6px 0 0;padding-inline-start:22px}.hd-ck li{margin:6px 0}")


def tools(ui):
    fld, fs, seg, date, opt = ui.fld, ui.fs, ui.seg, ui.date, ui.opt
    form = ('<div class="hd-w">'
            + fs("The person who died",
                 date("dod", "Date of death", "Between 1 April 2026 and 31 March 2027 (tax year 2026-27)")
                 + fld("age", "Their age on that date", "Used only for the old regime’s higher basic exemption at 60 and 80", "60")
                 + seg("exe", "Is there an executor?", [("ns", "Not sure"), ("yes", "Yes: a will names one, or a court appointed one"),
                                                        ("no", "No will, or no executor")],
                       small="An executor or administrator is the person who manages the estate until it is shared out."))
            + fs("Income up to the date of death",
                 fld("sb", "Salary", "Include salary for those days that the employer paid after the death")
                 + fld("pb", "Their own pension", "A pension from their own former employer")
                 + fld("ib", "Interest", "Savings, deposits and bonds, for the days up to the death")
                 + fld("rb", "Rent received", "After municipal tax paid on the property")
                 + fld("tb", "TDS on this income", "Tax deducted at source, as shown in Form 26AS or the AIS")
                 + fld("db", "Deductions, old regime only", "Such as 80C or 80D (now sections 123 and 126). Leave blank if none"),
                 note="These go in the person’s final return.")
            + fs("Income after the date of death",
                 fld("ia", "Interest", "On their deposits and bonds, for the days after the death")
                 + fld("ra", "Rent received", "On property they owned, after municipal tax")
                 + fld("pa", "Family pension", "Paid by the employer to a family member after the death")
                 + fld("ta", "TDS on this income"),
                 note="These do not go in the final return.")
            + "</div>")
    return [dict(
        slug=SLUG,
        group="family", also=["filing"], order=72, rbar=True,
        name="Tax after a death: the final return",
        blurb="For a family filing for someone who died in 2026-27: which return each amount goes in, the tax on the final return, and the steps.",
        keywords=["legal heir itr", "deceased itr filing", "return of deceased person", "income tax after death", "legal heir registration",
                  "section 159", "section 302", "estate income tax", "executor tax", "final return deceased", "representative assessee"],
        h1="Tax after a death: the final return",
        title="Income tax after a death: the final return by the legal heir",
        desc="Tax after a death: the final return, for families filing for someone who died in 2026-27: which return "
             "each amount goes in, the tax and the legal-heir steps.",
        lede="When someone in the family dies during the year, a return may still be needed for them. "
             "Enter what they earned before and after the date of death. You see which return each amount belongs to, "
             "the tax on their final return, and the steps for the legal heir, one at a time.",
        form=form,
        script="t/heir-tax.js",
        data={"due": _DUE["iso"], "dueText": DUE, "late": _LATE["iso"], "lateText": LATE},
        example={"dod": "2026-09-15", "age": "58", "exe": "no", "sb": "600000", "ib": "50000", "rb": "120000", "tb": "20000",
                 "ia": "40000", "ra": "120000", "pa": "180000", "ta": "4000"},
        empty="Enter the date of death and the income up to that date.",
        out_title="The final return, tax year 2026-27",
        related=["gratuity", "family-pension-deduction", "inherited-property", "nps-paid-to-nominee-on-death"],
        next=[("death-in-family-path", "The whole list: what to do after a death, in order", "en"),  # round-90
              ("family-pension-tax-calculator", "Tax on a family pension"), ("which-itr-form", "Which ITR form?"),
              ("family-return-tracker", "Track each family member’s return"),
              ("inherited-gifted-asset-cost-finder", "Inherited a house, gold or shares? Its cost and holding date", "en"),  # round-65 inherited-gifted-asset-cost-finder
              ("family-emergency-tax-file", "A where-everything-is file for the rest of the family", "en"),  # round-66 family-emergency-tax-file
              ("unclaimed-money-checklist", "Old deposits, PF, shares or insurance nobody claimed? Unclaimed money checklist", "en"),  # round-69 unclaimed-money-checklist
              ("tds-credit-in-other-name-helper", "TDS on the heir’s PAN for interest up to the death? Move the credit", "en"),  # round-71 tds-credit-in-other-name-helper
              ("closed-business-receipts-tax-calculator", "Fees or dues of their business paid after the death? Is it taxed", "en"),  # round-71 closed-business-receipts-tax-calculator
              ("family-business-after-a-death", "Did they run a business? What to file, and the limit on what you pay", "en")],  # round-82 family-business-after-a-death
        assume="Assumes the person was resident in India, had no business income and no capital gains, and that the rent is "
               "for a let-out property with no home-loan interest. The full-year slabs, rebate and standard deduction are "
               "applied: the Act gives no rule for cutting them down for a part year. Nothing here is linked to the income tax portal.",
        css=CSS,
        sections=[
            ("Which return each amount goes in", ui.table(["Income", "Where it goes", "Why"], [
                ["Salary, pension, interest and rent up to the date of death", "The person’s final return, filed by the legal heir",
                 "Section 302(1): the legal heir pays what the person would have paid “if he had not died”, and is treated as the taxpayer for this (section 302(3))."],
                ["Salary for days worked before the death, paid after it", "The final return",
                 "Salary is taxed when it is due, whether paid or not (section 15(1)(a))."],
                ["Interest and rent after the death, with an executor", "The estate’s own return, filed by the executor",
                 "Section 312: the estate’s income from the date of death until it is shared out is taxed in the executor’s hands, separately from their own income."],
                ["Interest and rent after the death, no executor", "Usually each heir’s own return, on their share",
                 "The Act has no section that says this in so many words. It is the usual reading: ask a chartered accountant if the shares are not settled."],
                ["Family pension", "The return of the family member who gets it",
                 "It is their own income under section 93(1)(d), with its own deduction. See the " + ui.tool("family-pension-tax-calculator", "family pension calculator") + "."],
            ])),
            ("What the legal heir owes, and what they do not", ui.bullets([
                "The legal heir pays the tax from the estate, the money and property the person left. Section 302(4) limits it "
                "“to the extent to which the estate of the deceased is capable of meeting the liability”. The heir does not pay "
                "it from their own money.",
                "There is one exception. If the heir sells, gives away or pledges the estate’s assets while the tax is still unpaid, "
                "they become personally liable, up to the value of those assets (section 302(5) and (6)). So it helps to settle "
                "the tax before the property is shared out.",
                "Any notice or case that was open against the person carries on against the legal heir from where it stood "
                "(section 302(2)). See the " + ui.tool("notice-explainer", "notice explainer") + " if one arrives.",
            ])),
            ("Register as the legal heir on the e-filing portal", ui.steps([
                ("Log in with your own account", "The heir logs in to the e-filing portal with their own user ID and password. Register first if you have no account."),
                ("Open the request", "Go to Authorised Partners, then Register as representative assessee, then Let’s Get Started and Create New Request."),
                ("Choose the category", "Pick Deceased (legal heir), enter the person’s PAN and date of birth, and upload the documents below."),
                ("Verify with OTP", "An OTP goes to the heir’s mobile number and email address registered on the portal."),
                ("Wait for approval", "The portal’s user manual says the request is processed within 7 days. You get an email and SMS when it is approved or rejected."),
                ("File for them", "After approval, log in with your own account and switch to the person in your profile, as representative assessee, to file the return."),
            ]) + "<p>These steps are from the portal’s user manual, read on 25 December 2026. The portal’s screens change from time to time, so "
                 "follow what it shows if the names differ.</p>"),
            ("Documents to keep ready", ui.bullets([
                "A copy of the person’s PAN card.",
                "A copy of the death certificate.",
                "Proof that you are the legal heir, “as per the norms” in the portal’s words. The portal does not list which papers count, "
                "so check with the portal’s helpdesk: a legal heir certificate, a succession certificate or a probate of a will are the usual ones.",
                "A letter of indemnity, which the portal marks optional.",
                "For an executor registering the estate: their own PAN, the person’s PAN, and the will or court order naming them. "
                "This is a separate category on the portal, Estate of Deceased.",
            ])),
            ("Due date", "<p>The final return has the same due date as the person would have had. For salary, pension, interest "
             f"and rent, with no business, that is {DUE} for tax year 2026-27. A late return can be filed up to {LATE}, "
             "with a fee. Pay any tax due from the estate before filing. See the " + ui.tool("calendar", "tax calendar") + " for the source.</p>"),
            ("Questions", ui.faq([
                ("Do I have to file a return for someone who died?",
                 "If their income up to the date of death needs a return, yes: the legal heir files it as their representative "
                 "(section 302). A return is also the way to claim a refund of TDS deducted before the death. See the " +
                 ui.tool("must-i-file-itr-checker", "must-I-file checker") + "."),
                ("Is the basic exemption cut down because they lived only part of the year?",
                 "No such rule is in the Act, so this page applies the full slabs, rebate and standard deduction. Income up to the date of death is taxed as a normal year."),
                ("What about TDS deducted after the death?",
                 "It often still shows against the person’s PAN. Rule 203(2) of the Income-tax Rules, 2026 lets the credit go to the person whose income it is, "
                 "if the bank or tenant is told so in a declaration. Ask the bank how it handles this after a death."),
                ("Are gratuity, insurance and NPS paid to the family taxed?",
                 "Gratuity paid to the family after an employee’s death is tax-free in full. A life insurance death payout and NPS paid to a nominee are "
                 "not taxed either. See the related guides below."),
                ("When should we see a chartered accountant?",
                 "When there is a business, capital gains, property being sold, a will in dispute, a notice, or income that went on for years after the death. "
                 "This page covers the common case only."),
            ])),
        ],
        sources=[ACT, MANUAL, HEIRFAQ, RULES, cal.FAQ],
        verified=VERIFIED,
    )]
