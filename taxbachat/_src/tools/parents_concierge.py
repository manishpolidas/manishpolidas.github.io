"""Parents' tax concierge: for an adult child who looks after one or two parents' taxes. Per parent: tax in both regimes,
whether Form 121 (which replaced Form 15H) can be given, the senior deductions that apply, the 75-and-over no-return check,
what the child can claim for them, and a yearly checklist with a calendar file. English only (owner, 26 Dec 2026).
Script: static/t/parents-concierge.js. Tests: tests/parents_concierge.json. Inputs are kept only in this browser
(tools.js saves them under tb-t-<slug>); the page has a visible "Clear" button.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 2(100) (page 20): "senior citizen" means an individual resident in India "of the age of sixty years or more at
    any time during the relevant tax year".
  - section 126(2)(a) to (d), (3), (4), (7), (8)(a) (pages 161-162): health insurance of self/family and of "the parent or
    parents of the assessee"; medical expenditure; (7) medical expenditure on a senior citizen only "if no amount has been
    paid to effect or to keep in force the health insurance of such person"; (8)(a) the higher limit where the insured
    is a senior citizen. Limits read from TB.tax.L (d80, d80Senior).
  - section 153(1)(b), (2)(b) (page 185): a senior citizen's interest "on deposits in any account, including time
    deposits" with a bank, co-operative bank or Post Office, up to TB.tax.L.ttb.
  - section 393(6) and its Table Sl. No. 1 and Note (page 416): no TDS if a resident individual gives a written
    declaration that "the tax on such person's estimated total income of the tax year ... shall be nil"; the Note's
    "maximum amount not chargeable to tax" test does not apply to "an individual being a resident who is of the age of
    sixty years or more". Rule 211(1) of the Income-tax Rules, 2026: the declaration "shall be furnished in Form No. 121".
  - section 402(39) (page 431): "specified senior citizen" (75 or more, pension income and no other income except
    interest from the same specified bank, declaration given); rule 208(1): the declaration is in Form No. 125;
    section 263(8)(b) (page 294): the return section does not apply to a specified senior citizen for the year in which
    the bank deducted tax under section 393(1) [Table: Sl. No. 8(iii)].
  - section 403(3) (page 432): no advance tax for a resident individual aged sixty or more with no business or
    professional income.
  - Finance Act, 2026 (egazette 271439): section 84 amends section 393(6) only by adding clause (b) (declaration to a
    depository) from 1 April 2027; sections 126, 153, 263(8), 402(39) and 403(3) are not amended.
Dates come from tools/tax_calendar.py (CAL below; the build stops if one goes missing). Not confirmed, hedged on the page:
whether medical bills of a parent under 60 count under section 126(2)(d) (the page counts them only for an uninsured senior,
as under the old 80D); which banks are "specified banks" for Form 125.
"""
import html
import json

import tools.tax_calendar as cal

VERIFIED = "2026-12-26"
SLUG = "parents-tax-concierge"

ACT = ("Income-tax Act, 2025: sections 2(100), 126, 153, 263(8)(b), 393(6), 402(39) and 403(3), Gazette pages 20, 161-162, "
       "185, 294, 416, 431 and 432", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 84 adds section 393(6)(b) from 1 April 2027; the sections used here are otherwise not "
      "amended", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
SENIOR = ("e-Filing portal: senior and super senior citizens", "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-2")

# Calendar items the checklist uses: (id, what to do). The date and title come from the tax calendar.
CAL = [("mar31-80c", "Pay this year’s health premiums before the tax year ends"),
       ("apr1-forms", "Give each bank a fresh Form 121 for the new year (only if tax will be nil)"),
       ("f130-2027", "Collect the pension’s Form 130 from the bank or pension office"),
       ("itr12-ty2627", "File the return for 2026-27, if one is needed")]
_have = {x["id"]: x for x in cal.items()}
for _k, _w in CAL:
    assert _k in _have, "tax_calendar lost " + _k + ": update CAL in tools/parents_concierge.py"
EVENTS = [{"id": k, "iso": _have[k]["iso"], "title": _have[k]["title"], "what": w, "usual": _have[k]["status"] != "set"}
          for k, w in CAL]

CSS = (".ptc .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"
       ".ptc-keep{margin-block-start:8px}")


def _parent(ui, k, who, ex_age):
    fld, chk = ui.fld, ui.chk
    return (fld(k + "_nm", "Name or initials", "Mum, Dad or initials. Not a PAN or Aadhaar number", who, kind="text")
            + fld(k + "_age", "Age on 31 March 2027", "", ex_age)
            + fld(k + "_pen", "Pension a year", "From a former employer; taxed as salary")
            + fld(k + "_fd", "Interest on bank, co-operative bank and post office deposits", "Fixed, recurring and savings "
                  "deposits, SCSS included")
            + fld(k + "_oth", "Other income a year", "Rent after the 30% deduction, dividends, annuity and the like")
            + fld(k + "_hi", "Health insurance premium they pay for themselves", "A year")
            + fld(k + "_med", "Medical bills they pay", "Counts only if they are 60 or more and have no health insurance")
            + chk(k + "_same", "Pension and all interest are in the one bank that pays the pension",
                  "For the no-return rule at 75")
            + fld(k + "_chi", "Health premium you pay for this parent", "Paid by you, not by them, not in cash")
            + fld(k + "_cmed", "Medical bills you pay for this parent", "Counts only if the parent is 60 or more with no "
                  "health insurance"))


def tools(ui):
    fs, opt, fld, seg = ui.fs, ui.opt, ui.fld, ui.seg
    keep = ('<p class="small ptc-keep">Saved only in this browser as you type; nothing is sent anywhere. '
            '<button type="button" class="lnk" id="ptc-clear">Clear the saved details</button></p>'
            f'<div id="ptc-cal" hidden data-ev="{html.escape(json.dumps(EVENTS, ensure_ascii=False))}"></div>')
    form = ('<div class="ptc">'
            + fs("First parent", _parent(ui, "p1", "Mum", "72"))
            + opt("Second parent", _parent(ui, "p2", "Dad", "76"), "Optional")
            + opt("You, for what you pay for them",
                  seg("creg", "Your own regime", [("old", "Old"), ("new", "New")], "Your deduction for their health costs "
                      "is an old-regime deduction")
                  + fld("cinc", "Your income taxed at slab rates, after your other deductions", "To show what your claim "
                        "saves you"),
                  "Optional")
            + keep + "</div>")
    return [dict(
        slug=SLUG,
        group="family", order=12,
        who=["senior", "parent"],
        name="Parents’ tax concierge",
        blurb="For a son or daughter handling a parent’s taxes: each parent’s tax, Form 121, senior deductions, the no-return "
              "rule at 75 and a yearly checklist.",
        keywords=["parents tax", "managing parents taxes", "parents income tax", "form 15h parents", "form 121 parents",
                  "senior citizen parents tax", "80d parents", "80ttb", "no return at 75", "form 125",
                  "parents tax checklist", "parents tax reminder", "super senior citizen tax"],
        h1="Parents’ tax concierge",
        title="Parents’ tax concierge: tax, Form 121, 80D and checklist",
        desc="Each parent’s tax, whether Form 121 (old 15H) fits, senior deductions, the no-return rule at 75 and reminders.",
        lede="Looking after your parents’ taxes? Enter what each of them receives and pays. You see each parent’s tax in "
             "both regimes, whether they can give the bank Form 121 (the old 15H), the deductions open to seniors, whether "
             "the no-return rule at 75 fits, what you can claim for them, and a yearly checklist with a calendar file.",
        form=form,
        script="t/parents-concierge.js",
        css=CSS,
        example={"p1_nm": "Mum", "p1_age": "72", "p1_pen": "300000", "p1_fd": "250000", "p1_hi": "30000",
                 "p2_nm": "Dad", "p2_age": "78", "p2_pen": "600000", "p2_fd": "120000", "p2_same": True,
                 "p2_cmed": "40000", "creg": "old", "cinc": "1800000"},
        empty="Enter a parent’s age and income.",
        out_title="Your parents’ taxes",
        related=["higher-basic-exemption-for-seniors", "deposit-interest-for-seniors-80ttb", "form-15g-15h",
                 "parents-health-insurance-80d", "medical-bills-of-an-uninsured-senior",
                 "no-return-at-75-with-pension-and-interest", "no-advance-tax-for-seniors"],
        next=[("april-new-tax-year-checklist", "The new tax year: what to do in April", "en"),  # round-93
              ("senior-doorstep-banking", "Parent can’t go to the bank? Services at home", "en"),  # round-98
              ("senior-75-no-return-check", "75 or older? The no-return check in detail", "en"),
              ("senior-citizen-tax-calculator", "One senior’s tax, with rent and SCSS"),
              ("form-15g-15h-checker", "Form 121 (old 15H) checker"),
              ("family-return-tracker", "Track every family member’s return"),
              ("family-money-talk-sheet", "Talk it through: the family money questions", "en")],  # round-67 family-money-talk-sheet
        assume="Information, not advice. Each parent is taken as resident in India and as having no business income. Age "
               "on 31 March 2027 is used for the year; a person is a senior citizen if 60 or more at any time in the year. "
               "Pension from a former employer is taxed as salary with the standard deduction; a family pension is not "
               "(use the family pension calculator). Tax comes from this site’s tax tables for tax year 2026-27, with "
               "only the deductions on this page. Dates come from this site’s tax calendar; one marked as usual is the date "
               "expected each year.",
        sections=[
            ("What the concierge checks for each parent", ui.steps([
                ("Tax in both regimes", "Pension (less the standard deduction), deposit interest and other income, taxed in "
                 "the new regime and in the old one with the senior limits and the deductions below. The cheaper one is "
                 "shown; each parent chooses their own when filing."),
                ("Form 121 (the old 15H)", "Section 393(6) of the Income-tax Act, 2025 lets a resident give the bank a "
                 "declaration that the tax on their estimated total income for the year will be nil; the bank then does "
                 "not deduct TDS from the interest. Rule 211 of the Income-tax Rules, 2026 makes it Form 121. For a "
                 "parent of 60 or more, the only test is nil tax; under 60, the interest must also be within the income "
                 "that is not taxed at all."),
                ("Senior deductions (old regime)", "Section 153: up to the limit on interest from deposits with a bank, "
                 "co-operative bank or post office. Section 126: health insurance at the higher limit for a senior, or, "
                 "for a senior with no insurance, medical bills within the same limit."),
                ("No return at 75", "A resident of 75 or more with only pension and interest from the same bank that pays "
                 "the pension, who gives that bank Form 125, is a “specified senior citizen” (section 402(39), rule 208). "
                 "If the bank deducts the tax, the return section does not apply for that year (section 263(8)(b))."),
                ("What you can claim", "Health premium you pay for a parent, and medical bills for a parent of 60 or more "
                 "with no insurance, under section 126(2)(b) and (d), in the old regime, within one limit for both parents."),
            ])),
            ("Things to keep straight", ui.bullets([
                "<b>One rupee, one claim.</b> Whoever pays the premium or the bill claims it. If you pay your mother’s "
                "premium, you claim it, not her.",
                "<b>Not in cash.</b> Premiums must be paid other than in cash; only a preventive health check-up may be "
                "paid in cash (section 126(9)).",
                "<b>Form 121 is a declaration.</b> Give it only when the tax for the year will be nil, and a fresh one "
                "each year to each bank.",
                "<b>No advance tax.</b> A resident of 60 or more with no business or professional income pays no advance "
                "tax (section 403(3)). Any tax left is paid as self-assessment tax before filing.",
                "<b>Clubbing.</b> Interest on deposits you make in a parent’s name with your own money may be read as "
                "yours. See the " + ui.tool("whose-income-is-it-clubbing-checker", "clubbing checker") + ".",
            ])),
            ("A worked example", "<p>Mum is 72 with a pension of ₹3 lakh, deposit interest of ₹2.5 lakh and a health "
             "premium of ₹30,000. Dad is 78 with a pension of ₹6 lakh and interest of ₹1.2 lakh, all in the bank that pays "
             "his pension; you pay ₹40,000 of his medical bills because he has no insurance. In the new regime Mum’s "
             "taxable income is ₹4,75,000 and Dad’s ₹6,45,000; the rebate wipes out the tax on both, so each can give "
             "their bank Form 121. Dad, at 78 with only pension and interest from the pension bank, can also give it "
             "Form 125 and need not file. Your ₹40,000 for Dad’s bills is your deduction in the old regime: on ₹18 lakh "
             "of your own income it saves you ₹12,480.</p>"),
            ("Questions", ui.faq([
                ("Is Form 15H still used?", "Form 121 replaced Forms 15G and 15H from tax year 2026-27 (rule 211 of the "
                 "Income-tax Rules, 2026). Some bank screens still say 15H."),
                ("Can both my parents and I claim for the same premium?", "No. The person who pays claims it."),
                ("Can I claim for my parents-in-law?", "No. Section 126(2)(b) and (d) speak of the parent or parents of "
                 "the assessee. Your spouse can claim for their own parents."),
                ("Where is this information kept?", "Only in this browser’s storage, as you type. The “Clear the saved "
                 "details” button and “Start again” remove it."),
                ("Do my parents need to file a return?", "That depends on their income and other tests; see the "
                 + ui.tool("must-i-file-itr-checker", "must I file checker") + ". At 75 the no-return rule above may apply."),
            ])),
        ],
        sources=[ACT, FA, SENIOR],
        verified=VERIFIED,
    )]
