"""Trust registration deadline checker: for a charitable or religious trust, society or section 8 company, the window
to apply for registration under section 332 of the Income-tax Act, 2025 (the old section 12AB), the form and the
authority, the time the Commissioner has to pass the order, how long registration lasts, and what follows a late
application. English only (round 72). Script: static/t/trust-registration.js. Tests: tests/trust_registration.json.

Read on 2026-12-27 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 332(3) Table (pages 357 to 359), columns B (case), C (time limit for application), D (time limit for the
    order), E (validity): Sl. 1 activities not commenced, never registered: "At any time during the tax year beginning
    from which registration is sought", "One month from the end of the month in which application is made", "Three
    tax years commencing from the tax year in which such application is made". Sl. 2 activities commenced, never
    registered: same window, "Six months from the end of the quarter in which application is made", five tax years
    commencing. Sl. 3 provisional registration and activities commenced: "Within six months of the commencement of
    activities", five years commencing. Sl. 4 provisional registration due to expire, activities not commenced, and
    Sl. 5 registration due to expire: "At least six months prior to the expiry", "Five tax years following the tax
    year in which such application is made". Sl. 6 inoperative on switching regime under section 333: any time during
    the tax year from which it is to be made operative, five years commencing. Sl. 7 objects adopted or modified so
    they do not conform to the conditions of registration: "Within thirty days of the date of such adoption or
    modification", five years "commencing from commencement of the tax year in which such application is made".
  - 332(4) (page 359): delay may be condoned for "reasonable cause". 332(5): for Sl. 3 to 7, "five years" reads "ten
    years" where total income "does not exceed five crore rupees during each of the two tax years, preceding the tax
    year in which such application is made". 332(6): an application not made in time under Sl. 3.C, 4.C, 5.C or 7.C
    and not condoned makes the person "liable to pay tax on accreted income under section 352". 332(7)(b): rejection
    (Sl. 2 or 6), or rejection and cancellation (Sl. 3, 4, 5 or 7). 332(8) (page 360): provisional registration for
    Sl. 1. Section 352(1) (page 369): additional income-tax on accreted income at the maximum marginal rate.
  - Finance Act, 2026 (egazette 271439): section 77 amends only 332(1)(f); section 80 substitutes Sl. No. 8 of the
    352(4) Table. 332(3) to (8) and 352(1) are not amended.
  - Income-tax Rules, 2026, rule 181: Form No. 104 to the Commissioner of Income Tax (CPC) for Sl. 1 (order in Form No.
    106); Form No. 105 to the Principal Commissioner or Commissioner for Sl. 2 to 7 (order in Form No. 107); 181(11)
    withdrawal within seven days; 181(12) and (13): one re-application within one month from the end of the month of a
    rejection order, on the grounds listed there.
Not confirmed, hedged on the page: (a) "expiry" in Sl. 4 and 5 is taken as the end (31 March) of the last tax year of
validity, so "at least six months prior" is taken as on or before 30 September; (b) "within six months of the
commencement" is counted to the same date six months later; (c) what registration from a later year means for income
of earlier years is not worked out; (d) the accreted-income computation is not done.
"""

VERIFIED = "2026-12-27"
SLUG = "trust-registration-deadline-checker"
ACT = ("Income-tax Act, 2025: section 332(3) Table, Gazette pages 357 to 359; 332(4) to (7), page 359; 332(8), page 360; "
       "section 352(1), page 369",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026: rule 181 (Form No. 104 and 105, orders in Form No. 106 and 107, re-application)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
FA = ("Finance Act, 2026, sections 77 and 80: amend section 332(1)(f) and the section 352(4) Table; 332(3) to (8) not "
      "changed",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CASES = [("1", "New, not active yet, never registered"),
         ("2", "Activities started, never registered"),
         ("3", "Provisionally registered, now active"),
         ("4", "Provisional registration ending, not active"),
         ("5", "Regular registration ending (renewal)"),
         ("6", "Inoperative after a switch (section 333)"),
         ("7", "Objects changed, no longer fit the registration")]
YEARS = ["2026-27", "2027-28", "2028-29", "2029-30", "2030-31", "2031-32"]

CSS = ".trg-l{margin:8px 0 0;padding-inline-start:20px}.trg-l li{margin:4px 0}"


def tools(ui):
    fs, sel, chk, tool = ui.fs, ui.sel, ui.chk, ui.tool
    form = (
        fs("Your case",
           sel("cs", "Which fits", CASES, "The seven cases of section 332(3)", pick="5")
           + sel("ty", "Tax year registration is sought from", [(y, "Tax year " + y) for y in YEARS],
                 "For a new or inoperative registration (cases 1, 2 and 6)", pick="2026-27")
           + sel("ly", "Last tax year of the current registration", [(y, "Tax year " + y) for y in YEARS],
                 "On the registration order (cases 4 and 5)", pick="2027-28")
           + ui.date("ev", "Date activities started, or objects were changed", "Cases 3 and 7"))
        + fs("Your application",
             ui.date("ad", "Date you applied or plan to apply", "Blank: the last date on time (or today)")
             + chk("small", "Total income (before the non-profit rules) was not more than five crore rupees in each of "
                   "the two tax years before the year you apply", "Cases 3 to 7: registration then lasts ten years "
                   "(section 332(5))"))
    )
    t = dict(
        slug=SLUG, group="business", also=["filing"], order=49, who=["give"],
        name="Trust registration deadline checker",
        blurb="For a trust, society or NGO: when to apply for registration or renewal, the form, how long it lasts, and "
              "what a late application costs.",
        keywords=["trust registration", "12ab renewal", "12a registration", "provisional registration", "form 104",
                  "form 105", "ngo registration renewal", "section 332", "registration expiry", "accreted income",
                  "charitable trust renewal", "form 10ab"],
        h1="Trust and NGO registration: when to apply, and what if you are late",
        lede="A charitable or religious trust, society or section 8 company needs registration under section 332 of the "
             "Income-tax Act, 2025 for its income to be exempt, and it must apply again when the registration ends, "
             "activities start or its objects change. Pick your case to see the window, the form, when the order is "
             "due, how long registration lasts and what follows a late application.",
        desc="Trust registration deadline checker for a trust, society or NGO: when to apply or renew under section 332, "
             "the form, validity and the cost of being late.",
        form=form, script="t/trust-registration.js", css=CSS, layout="stack",
        data=dict(cases=dict(CASES)),
        example={"cs": "5", "ly": "2027-28", "ad": "2027-07-10"},
        empty="Choose your case and the year or date it needs.",
        out_title="Your application window",
        assume="Information, not advice. Reads the section 332(3) Table as enacted; the Finance Act, 2026 did not change "
               "it. “Expiry” is taken as 31 March of the last tax year of the registration, so “at least six months "
               "prior” is taken as on or before 30 September; six months from a date is counted to the same date six "
               "months on. The page does not work out tax on accreted income.",
        sections=[
            ("The seven cases", ui.bullets([
                "Case 1, new and not yet active: apply in Form No. 104 to the Commissioner of Income Tax (CPC) any "
                "time in the tax year from which you want registration. Provisional registration follows within a "
                "month of the end of the month you apply, for three tax years (section 332(3), Table: Sl. No. 1, and "
                "332(8); rule 181).",
                "Cases 2 to 7 apply in Form No. 105 to the Principal Commissioner or Commissioner, who has six months "
                "from the end of the quarter you apply in to pass an order. Registration lasts five tax years.",
                "Case 3: within six months of starting activities. Cases 4 and 5: at least six months before the "
                "registration expires. Case 6: any time in the tax year from which it should operate again. Case 7: "
                "within thirty days of changing the objects.",
                "Ten years instead of five for cases 3 to 7 if total income was not more than five crore rupees in each "
                "of the two tax years before the year you apply (section 332(5)).",
            ])),
            ("If you are late", "<p>The Principal Commissioner or Commissioner may condone the delay if there was a "
             "reasonable cause (section 332(4)). If an application in case 3, 4, 5 or 7 is late and the delay is not "
             "condoned, the organisation “shall be liable to pay tax on accreted income under section 352” (section "
             "332(6)). Section 352(1) charges that tax “at the maximum marginal rate”, in addition to the normal tax. "
             "The page does not work out the accreted income: it depends on the assets and liabilities on the date "
             "set by section 352.</p><p>A rejected application in cases 3, 4, 5 or 7 also cancels the registration "
             "(section 332(7)(b)(ii)). If it was rejected for missing documents, not being heard, or a clause in the "
             "trust deed since fixed, you may re-apply once within one month from the end of the month of the order "
             "(rule 181(12) and (13)).</p>"),
            ("Questions", ui.faq([
                ("We registered before April 2021 under the 1961 Act. Does that matter?", "Section 332(9) lets a "
                 "registration granted before 1 April 2021 that has expired be granted again if the delay had a "
                 "reasonable cause. For a 1961 Act registration still in force, this page assumes case 5 applies when "
                 "it ends; the transition rules are not worked out here, so check your order."),
                ("Can we withdraw an application?", "Yes, within seven days of filing it (rule 181(11))."),
                ("Does registration also give donors a deduction?", "That is a separate approval under section 354, "
                 "on the same forms; see the donation deduction calculator."),
                ("Is anything sent anywhere?", "No. The dates are worked out in your browser and not saved."),
            ])),
        ],
        next=[("trust-income-application-calculator", "Has the trust applied 85% of its income?", "en"),
              ("donation-deduction-calculator", "Tax relief for your donors"),
              ("tax-time-limits-checker", "Time limits for assessment and notices"),
              ("donation-statement-and-certificate-desk", "Donor statement and certificates", "en"),  # round-82
              ("accumulate-unspent-ngo-income", "Could not spend 85%? Your options", "en")],  # round-82
        sources=[ACT, RULES, FA], verified=VERIFIED,
    )
    return [t]
