"""Death benefits to family sorter and defence gallantry and operational pension checker (round 75, English only).
Scripts: static/t/death-benefits.js, static/t/defence-pension.js. Tests: tests/death_benefits.json, tests/defence_pension.json.
CSS prefix: fdu-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Schedule III Sl. No. 38 (page 513): "Any gratuity computed as per the provisions of section 19(1)(Table: Sl. No. 3.C) to
    (Table: Sl. No. 6.C)." | "Any widow, children or dependants on death of an employee." | "Nil."
  - section 19(1) Table Sl. Nos. 3 to 6 (pages 41 to 42), 13 and 14 (pages 43 to 44; leave salary "at the time of his
    retirement"); section 19(2)(g) (page 46), whose gratuity counts for Sl. No. 3.
  - section 93(1)(d) (page 141): "family pension (a regular monthly amount payable by the employer to a family member of an
    employee upon the death of such employee)", a third or a fixed cap by regime (FP_CAP below), whichever is less; section 93(1)(h) (page 142):
    "for income in the nature of gratuity as referred in section 19(2)(g), received on the death of the employee, the
    entire amount".
  - Schedule II Sl. No. 8 (page 501): approved superannuation fund, "(a) on the death of a beneficiary", "(c) by way of refund
    of contributions on the death of a beneficiary".
  - section 15(1)(a) (page 37), section 302 (page 339): salary due before death, the legal representative.
  - Schedule III Sl. Nos. 14 to 16 (page 507) and Note 2 (page 513), "family" for Sl. No. 15.
  - section 202(2) (page 227): the new regime leaves out only Schedule III Sl. Nos. 5 to 8, 11 to 13 and 17.
  - section 536(2)(j) (page 492): circulars and notifications under the 1961 Act continue if not inconsistent.
  Finance Act, 2026 (egazette 271439), section 123: adds Schedule III Sl. No. 38A, disability pension, and Note 12: it applies
  from a date to be notified; "pending such notification, the entire disability pension, that is, disability element and
  service element of a disabled officer of the Indian armed forces shall be exempt from income-tax".
  Income-tax Rules, 2026: rule 281(1), circumstances (a) to (i); rule 281(2), the certificate.
Our readings, hedged on the pages: gratuity above the limit, or paid to someone Sl. No. 38 does not name, is taxed as the
receiver's other income; leave pay to the family is left unsettled (old Board circulars not sourced); a husband is covered by
Sl. No. 38 only as a dependant and by Sl. No. 16 only as a nominated heir; which other gallantry awards are notified; 38A for
paramilitary personnel before the date is notified."""

import config as C

VERIFIED = "2026-12-27"
DEATH = "death-benefits-to-family-tax-sorter"
DEFENCE = "defence-gallantry-and-operational-pension-checker"

# Section 93(1)(d): the most that comes off a family pension, by regime (or a third, if less).
FP_CAP = {"new": 25000, "old": 15000}

GAZ = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"
RULES = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"
CSS = (".fdu-l{margin:6px 0 0;padding-inline-start:20px}.fdu-l li{margin:4px 0}"
       ".tscroll td,.tscroll th{white-space:normal;text-align:start}.tscroll td{min-width:7.5em;vertical-align:top}")

# Rule 281(1)(a) to (i), in short.
CIRC = [
    ("a", "Violence, kidnapping or attack by terrorists or anti-social elements"),
    ("b", "Action against extremists or anti-social elements"),
    ("c", "Enemy action in international war"),
    ("d", "Deployment with a peacekeeping mission abroad"),
    ("e", "Border skirmish"),
    ("f", "Laying or clearing mines, including mine sweeping"),
    ("g", "Mine explosion while laying, lifting or crossing a minefield near a border or the line of control"),
    ("h", "Helping the civil power in a natural calamity or rescue"),
    ("i", "Helping the civil power quell agitation, riots or revolts"),
]


def tools(ui):
    fs, fld, sel, seg, chk = ui.fs, ui.fld, ui.sel, ui.seg, ui.chk
    regime = lambda: seg("rg", "Your tax regime", [("new", "New"), ("old", "Old")], p="regime")
    small = "Information, not advice. Not the Income Tax Department or any official body."

    death_form = (
        fs("Who",
           sel("who", "Who receives the money?", [
               ("wid", "The widow"), ("ch", "A child"), ("dep", "Another relative who depended on the employee"),
               ("hdep", "The husband, who depended on her"), ("hus", "The husband, who did not depend on her"),
               ("oth", "Someone else, such as a nominee who did not depend")], pick="wid")
           + sel("emp", "Who was the employer?", [
               ("govt", "Central or State Government"), ("def", "Defence services"), ("loc", "Local authority"),
               ("pvt", "Private company, PSU or any other")], pick="pvt")
           + regime())
        + fs("Gratuity",
             fld("grat", "Gratuity received", "", "18,00,000")
             + sel("cov", "Was it paid under the Payment of Gratuity Act?", [("1", "Yes"), ("0", "No")],
                   "Private and other employers only", pick="1")
             + fld("pay", "Last monthly basic pay and DA", "If not under that Act, the average of the last 10 months", "60,000")
             + fld("yrs", "Years of service", "Decimals allowed, such as 21.7", "20", dec=True))
        + fs("Other amounts, this tax year",
             fld("sup", "From the superannuation fund", "", "5,00,000")
             + sel("appr", "Is that fund approved for tax?", [("1", "Yes"), ("0", "No or not sure")], "Ask the trustees", pick="1")
             + fld("pen", "Family pension", "Total for the year", "3,00,000")
             + chk("duty", "The family pension is tax-free", "After a gallantry award or a death on operational duty")
             + fld("leave", "Leave pay", "Cash for unused leave", "2,00,000")
             + fld("sal", "Unpaid salary up to the date of death", "Include bonus already due", "50,000")
             + fld("misc", "Anything else", "PF, insurance, ex gratia or relief", "0")))

    defence_form = (
        fs("The pension",
           sel("side", "Whose pension is it?", [("fam", "Family pension, after the member died"), ("own", "My own pension")], pick="fam")
           + sel("svc", "Where did the member serve?", [
               ("mil", "Army, Navy or Air Force"), ("para", "Paramilitary forces of the Union"),
               ("gov", "Other Central or State Government service"), ("no", "None of these")], pick="mil")
           + sel("award", "Gallantry award", [
               ("none", "None"), ("pvc", "Param Vir Chakra"), ("mvc", "Maha Vir Chakra"), ("vc", "Vir Chakra"),
               ("oth", "Another gallantry award")], pick="none")
           + fld("pen", "Pension for the year", "Before any TDS", "4,80,000"))
        + fs("For a family pension",
             sel("rel", "You are the member's", [
                 ("wid", "Widow"), ("hus", "Husband"), ("ch", "Child"),
                 ("dep", "Parent, brother or sister, wholly or mainly dependent"), ("oth", "Other relative or heir")], pick="wid")
             + chk("nom", "You are the nominated heir")
             + sel("how", "How did the member die?", [("", "Choose if on duty")] + CIRC + [("x", "None of these, such as illness or after retirement")], pick="")
             + sel("cert", "Do you hold the certificate of death on operational duty?", [("1", "Yes"), ("0", "Not yet")],
                   "From the head of department or service headquarters", pick="0"))
        + fs("For your own pension",
             sel("left", "How did you leave service?", [("ret", "Retired, on superannuation or otherwise"),
                                                        ("inv", "Invalided out for a disability caused or made worse by service")], pick="ret"))
        + fs("For the tax if it is not exempt",
             fld("inc", "Your other income, after deductions", "", "6,00,000")
             + regime()
             + fld("age", "Your age on 31 March 2027", "", "45", p="age")))

    circ = "".join(f"<li>{t}.</li>" for _, t in CIRC)
    return [dict(
        slug=DEATH, group="family", also=["salary"], order=37,
        name="Death benefits to family: tax sorter",
        title=f"Tax on death benefits paid to family, FY {C.TAX_YEAR}",
        blurb="An employee died and the family is being paid. See which of gratuity, superannuation, pension and leave pay is "
              "tax-free, taxed or needs checking, and whose return it goes in.",
        keywords=["death gratuity tax", "gratuity received by widow", "employee death benefits", "family pension", "leave encashment on death",
                  "death in service tax", "superannuation on death", "schedule iii 38", "nominee gratuity taxable"],
        h1="Death benefits to family: what is taxed?",
        desc=f"Death benefits to family tax sorter, FY {C.TAX_YEAR}: which gratuity, superannuation, pension and leave pay is tax-free, "
             "and whose return it goes in.",
        lede="When an employee dies, the employer and the funds pay the family several amounts, and each has its own tax rule. Enter "
             "what was paid to see which part is tax-free, which is taxed, and whose return it goes in. Nothing leaves your browser.",
        form=death_form, script="t/death-benefits.js", scripts=["t/leave-lib.js"], css=CSS, layout="stack",
        data=dict(cap=FP_CAP),
        example={"who": "wid", "emp": "pvt", "rg": "new", "grat": "1800000", "cov": "1", "pay": "60000", "yrs": "20", "sup": "500000",
                 "appr": "1", "pen": "300000", "leave": "200000", "sal": "50000", "misc": "0"},
        empty="Enter at least one amount the family received.",
        out_title="The family's money, sorted",
        next=[("tax-after-a-death", "The person's final return, step by step"),
              (DEFENCE, "Defence family pension: is it exempt?", "en"),
              ("family-pension-tax-calculator", "The tax on a family pension"),
              ("superannuation-payout-checker", "More on superannuation fund payouts", "en"),
              ("edli-death-insurance-calculator", "PF member died? The insurance the family can claim", "en"),  # round-85 edli-death-insurance-calculator
              ("legal-heir-share-calculator", "No will? Who gets how much", "en")],  # round-86 legal-heir-share-calculator
        related=["family-pension-deduction", "gratuity", "superannuation-fund-payouts"],
        assume=f"Tax year {C.TAX_YEAR}, one receiver, and no tax-free gratuity used earlier in the employee's career. It sorts the amounts; "
               "it does not work out the total tax.",
        sections=[
            ("How each amount is treated", ui.table(["Amount", "Tax for the family", "Whose return"], [
                ["Gratuity to the widow, children or dependants", "Tax-free up to the gratuity limits (Schedule III, Sl. No. 38)", "Receiver's, as exempt income"],
                ["Approved superannuation fund", "Tax-free on the member's death (Schedule II, Sl. No. 8)", "Receiver's, as exempt income"],
                ["Family pension", "Taxed as other income, after a third or a fixed amount comes off (section 93(1)(d))", "Receiver's"],
                ["Unpaid salary up to the death", "Taxed as the employee's salary (section 15)", "The final return, filed by the legal heir (section 302)"],
                ["Leave pay", "Not clear in the Act: check first", "Depends on the answer"],
            ])),
            ("How much gratuity is tax-free", ui.bullets([
                "Government and local authority employees, and the defence services: all of it.",
                "Paid under the Payment of Gratuity Act: up to 15 days' pay for each year of service, counting 26 days to a month. A part year over six months counts as a year.",
                "Any other employer: the least of the gratuity, half a month's average pay for each completed year, and the notified limit.",
                "The notified limit is ₹20 lakh over a career. Tax-free gratuity from an earlier job uses part of it.",
            ])),
            ("Questions", ui.faq([
                ("Why is leave pay not sorted?", "The Act frees leave pay an employee receives at retirement (section 19(1), Table Sl. Nos. 13 and 14). It does not "
                 "mention leave pay given to the family after a death. Older Board circulars may help, but we could not confirm one. "
                 "Ask the employer how it treated the payment and check with a tax adviser."),
                ("My husband's employer gave us ex gratia money. Is it taxed?", "This page does not settle that. It depends on who paid and why. Keep the "
                 "employer's letter and ask a tax adviser."),
                ("The widower is not named in the gratuity rule. Why?", "The entry says \"widow, children or dependants\". A husband who depended on "
                 "the employee fits as a dependant. For one who did not, the Act is silent, so check before leaving it out of the return."),
                ("Is anything I type sent or saved?", "Nothing is sent. Your browser remembers the answers; Start again clears them."),
            ])),
        ],
        small=small,
        sources=[
            ("Income-tax Act, 2025: Schedule III Sl. No. 38, gratuity on death (Gazette page 513); Schedule II Sl. No. 8, superannuation (page 501); "
             "section 19, gratuity and leave salary (pages 41 to 46); section 93(1)(d) and (h), family pension and death gratuity "
             "(pages 141 to 142); section 15 (page 37); section 302 (page 339)", GAZ),
        ],
        verified=VERIFIED,
    ), dict(
        slug=DEFENCE, group="family", also=["salary"], order=38,
        name="Defence gallantry and operational pension checker",
        title=f"Gallantry and defence family pension tax, FY {C.TAX_YEAR}",
        blurb="A gallantry award, a death on operational duty or a service disability can make a pension fully tax-free. Check yours "
              "and get the list of proof to keep.",
        keywords=["gallantry award pension tax", "10(18)", "10(19)", "war widow pension tax", "param vir chakra", "vir chakra pension",
                  "operational duty family pension", "rule 281", "disability pension", "liberalised family pension tax", "veer nari"],
        h1="Defence gallantry and operational pension checker",
        desc=f"Defence gallantry and operational pension checker, FY {C.TAX_YEAR}: is a veteran's or war widow's pension tax-free, and "
             "what proof to keep?",
        lede="Pensions linked to a gallantry award, a death on operational duty or a disability from service can be fully tax-free, in both "
             "regimes. Answer a few questions to see whether yours is, and which papers prove it. Nothing leaves your browser.",
        form=defence_form, script="t/defence-pension.js", css=CSS, layout="stack",
        data=dict(cap=FP_CAP, circ=dict(CIRC)),
        example={"side": "fam", "svc": "mil", "award": "none", "pen": "480000", "rel": "wid", "how": "e", "cert": "1", "left": "ret",
                 "inc": "1000000", "rg": "new", "age": "45"},
        empty="Enter the pension for the year.",
        out_title="Is the pension tax-free?",
        next=[(DEATH, "Gratuity, leave pay and other death benefits, sorted", "en"),
              ("family-pension-tax-calculator", "The tax on an ordinary family pension"),
              ("tax-after-a-death", "The member's final return"),
              ("which-itr-form", "Which ITR form?")],
        related=["gallantry-and-disability-pensions", "family-pension-for-armed-forces-killed-on-duty", "family-pension-deduction"],
        assume=f"Tax year {C.TAX_YEAR}. If you were invalided out, all of the pension is taken as disability pension (service and disability "
               "elements). The tax shown is what the pension adds if it is not exempt.",
        sections=[
            ("The four tax-free pensions", ui.table(["Pension", "Who", "Schedule III of the 2025 Act"], [
                ["Own pension after a gallantry award", "Central or State Government service, with the Param Vir, Maha Vir or Vir Chakra, or another notified award", "Sl. No. 14, old 10(18)"],
                ["Family pension of an awardee", "Spouse and children; parents, brothers and sisters who depended on the awardee", "Sl. No. 15, old 10(18)"],
                ["Family pension after a death on operational duty", "Widow, children or nominated heirs of a member of the armed or paramilitary forces", "Sl. No. 16, old 10(19)"],
                ["Disability pension", "Members invalided out for a disability caused or made worse by service", "Sl. No. 38A, new from the Finance Act, 2026"],
            ])),
            ("What counts as operational duty", "<p>Rule 281(1) lists the circumstances:</p><ul class=\"fdu-l\">" + circ + "</ul><p>The head of the "
             "department where the member last served, or the service headquarters, must certify it (rule 281(2)).</p>"),
            ("Questions", ui.faq([
                ("Which other gallantry awards count?", "The Act names three and lets the Central Government notify others. Notifications under the "
                 "1961 Act carry on where they fit the new Act (section 536(2)(j)). We could not open the list, so ask your record office for the notification that "
                 "covers your award."),
                ("My husband died of an illness after retiring. Is my pension tax-free?", "Not under the operational duty rule. If he held a "
                 "gallantry award, your family pension is still tax-free. Otherwise it is other income, after a deduction."),
                ("The bank deducted TDS on an exempt pension. What now?", "Give the pension office the proof, and claim the TDS back in your return."),
                ("Is anything I type sent or saved?", "Nothing is sent. Your browser remembers the answers; Start again clears them."),
            ])),
        ],
        small=small,
        sources=[
            ("Income-tax Act, 2025: Schedule III Sl. Nos. 14 to 16 (Gazette page 507) and Note 2, family (page 513); section 93(1)(d), family "
             "pension (page 141); section 202(2), the new regime (page 227); section 536(2)(j) (page 492)", GAZ),
            ("Finance Act, 2026: section 123, disability pension (Schedule III Sl. No. 38A and Note 12)", FA),
            ("Income-tax Rules, 2026: rule 281, death in operational duties and the certificate (PDF, e-filing portal)", RULES),
        ],
        verified=VERIFIED,
    )]
