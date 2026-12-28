"""Payroll declaration helper: the investment declaration to your employer at the start of the year, the proofs in January and
February, and the monthly TDS before and after declaring. Script: static/t/pd-declare.js.

Figures come from the site's own tax engine (static/tax.js) and its shared limits. The number of the employer's declaration form
under the Income-tax Rules, 2026 matches the site's other pages (Form 124, earlier Form 12BB; check the
current form your employer uses)"."""

VERIFIED = "2026-12-11"

S392 = ("Income-tax Act, 2025, section 392: tax deducted from salary", "https://www.incometaxindia.gov.in/w/section-392-6")
RULES = ("Income-tax Rules, 2026: Notification No. 22/2026, G.S.R. 198(E), 20 March 2026",
         "https://www.incometaxindia.gov.in/w/notification-no.-22/2026-f.-no.-370142/41/2025-tpl-/-g.s.r.-198-e-")
R279 = ("Rule 279: HRA limits for Schedule III item 11", "https://www.incometaxindia.gov.in/w/rule-279-1")
EFILE = ("e-Filing portal: salaried individuals, deductions and house property loss (80C, 80CCC and 80CCD(1) share one "
         "₹1,50,000 limit; 80CCD(1B) adds up to ₹50,000 for NPS)",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")

CSS = (".pd-chk{list-style:none;padding:0;margin:.4em 0}.pd-chk li{margin:.45em 0}.pd-chk label{display:flex;gap:.55em;align-items:flex-start}"
       ".pd-chk input{margin-top:.3em}.pd-dl{margin:.4em 0;padding-left:1.2em}.pd-dl li{margin:.35em 0}")


# ---- round-90 E3: the reader's own proof worksheet, in the order of rule 205(2)'s table. English on every language version.
CSS += (".pd-ws{border:1px solid var(--rule);padding:12px;margin:14px 0}.pd-ws h3{margin-block-start:0}.pd-ws ol{padding-inline-start:1.3em}.pd-ws ol>li{margin:.8em 0}"
        ".pd-ws dl{margin:.3em 0;display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:3px 10px}.pd-ws dd{margin:0;overflow-wrap:anywhere}"
        "#pd-print{display:none}@media print{body.pd-one>*{display:none!important}body.pd-one>#pd-print{display:block!important}.pd-ws li{break-inside:avoid}}")


def _sheet(ui):
    """Names, addresses and PANs: not saved, not in links, scenarios, copied text or the CSV (static/t/pd-declare.js never
    puts them in its result; render() writes them with textContent)."""
    fld, note = ui.fld, "Copy it from the lender’s certificate"
    h = ('<p class="small">For proof time, January to March. It lists what rule 205 asks for with Form 124, and what you still miss. '
         "Names, addresses and PANs you type stay on this page: they are not saved, sent or put in links.</p>"
         + ui.chk("ws", "Show my proof worksheet")
         + fld("w_ln", "Landlord’s name", "More than one landlord? Print one worksheet for each", "", kind="text")
         + fld("w_la", "Landlord’s address", "", "", kind="text")
         + fld("w_lp", "Landlord’s PAN", "Needed when rent for the year is over ₹1 lakh", "", kind="text")
         + ui.sel("w_lr", "Is the landlord related to you?", [("", "Not chosen yet"), ("Not related", "Not related"), ("Parent", "Parent"),
                                                            ("Husband or wife", "Husband or wife"), ("Another relative", "Another relative")])
         + fld("w_bn", "Home-loan lender’s name", "", "", kind="text")
         + fld("w_ba", "Lender’s address", note, "", kind="text")
         + fld("w_bp", "Lender’s PAN", note, "", kind="text")
         + '<p><button type="button" class="btn ghost" id="pd-go" hidden>Print only the worksheet</button></p>')
    h = h.replace(" data-noshare", "").replace("<input ", "<input data-nosave data-noshare ").replace("<select ", "<select data-nosave data-noshare ")
    return '<div lang="en-IN">' + ui.opt("Proof worksheet for Form 124", h) + "</div>"
# ---- end round-90 E3


def _when(cond, inner):
    return f'<div class="pd-if" data-if="{cond}">{inner}</div>'


def tools(ui):
    fld, seg, chk = ui.fld, ui.seg, ui.chk
    # Round 102 G16: the regime first, then only what that answer needs. _when() blocks show for their answer, or when a box in
    # them holds something (pd-declare.js only()). Labels are the old ones, so the translated page follows the same order.
    # G17: a blank basic pay stays 40% here and half in old-vs-new (changing either would change results); each page says so.
    form = (
        ui.fs("Your pay and regime",
              seg("regime", "Regime you will tell your employer", [("new", "New"), ("old", "Old")], p="regime")
              + _when("new", '<p class="small" lang="en-IN">In the new regime rent, 80C, health insurance and home-loan interest do not count, so you can leave them out. '
                      "Not sure which to pick? " + ui.tool("old-vs-new", "Compare old and new") + ".</p>")
              + _when("old", '<p class="small" lang="en-IN">Open only the parts you will claim.</p>')
              + fld("salary", "Gross salary a year", "Before any deduction", "18,00,000", p="salary")
              + fld("enps", "Employer’s NPS a year", "Paid by your employer through payroll", "0")
              + _when("old|nps", fld("basic", "Basic pay and DA a year", "Blank means 40% of gross salary. Sets the HRA and employer NPS limits", "7,20,000", p="basic")
                      + '<p class="small" lang="en-IN">If you leave basic pay blank, this page takes it as 40% of your salary but our old vs new regime calculator takes it as half, '
                        "so type the figure from your payslip to get matching answers.</p>")
              + _when("old", fld("age", "Your age on 31 March", "", "30", p="age")))
        + _when("old", ui.opt("Rent and HRA",
                fld("hra", "HRA in your salary a year", "", "3,00,000", p="hra")
                + fld("rent", "Rent you will pay in the year", "", "3,60,000", p="rent")
                + seg("city", "City", [("metro", "One of the eight big cities"), ("other", "Elsewhere")], "Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad: 50% of basic; elsewhere 40%", p="city")))
        + _when("old", ui.opt("80C (now section 123): the usual items",
                fld("epf", "Your PF (EPF and VPF) a year", "", "86,400", p="epf")
                + fld("prin", "Home-loan principal you repay in the year", "", "0", p="prin")
                + fld("c80x", "Other 80C: PPF, ELSS, life insurance, tuition fees", "Blank means none", "50,000"), small=""))
        + _when("old", ui.opt("Other deductions",
                fld("nps", "Your own NPS, 80CCD(1B)", "Up to ₹50,000 over and above 80C; more counts under 80CCD(1), within the 80C limit (now sections 124 and 123)", "50,000")
                + fld("d80", "Health insurance for you, spouse, children", "80D", "25,000")
                + chk("sr", "You or your spouse is 60 or older", "Raises the limit")
                + fld("d80p", "Health insurance for your parents", "80D", "0")
                + chk("srp", "A parent is 60 or older", "Raises the limit")
                + fld("home", "Home-loan interest you will pay", "A home you live in; old regime only", "0", p="home")
                + fld("lta", "Leave travel allowance you will claim", "Actual fare for a trip inside India, old regime only", "0")))
        + ui.opt("For the monthly estimate",
                fld("months", "Months of the tax year left", "Blank counts from today’s date in India, this month included", "", dec=True)
                + fld("paid", "TDS deducted from you so far this year", "Blank assumes it was spread evenly at the no-declaration rate", ""))
        + _when("old", _sheet(ui))
    )
    plan = dict(
        slug="payroll-investment-declaration", group="salary", also=["invest"], order=26,
        name="Payroll investment declaration helper",
        blurb="Work out what to declare to your employer, the proofs to keep, and how your monthly TDS changes once you declare.",
        keywords=["investment declaration", "form 12bb", "payroll", "tax proofs", "rent receipts", "landlord pan", "tds estimate", "80c proof",
                  "employer declaration", "january proofs", "hra proof", "lta", "form 124", "proof submission"],
        h1="Payroll investment declaration helper",
        lede="Tell your employer your planned investments early in the year, then send proofs in January and February. Enter your plan to get a declaration sheet, "
             "the proofs usually asked for, and your monthly TDS before and after declaring.",
        form=form, script="t/pd-declare.js", css=CSS, layout="stack",
        next=[("tds-rest-of-year-calculator", "TDS for the rest of the year, from your tax and TDS so far"),
              ("proof-gap-rescue", "Proofs short of what you declared? Proof-gap rescue", "en")],  # round-68 proof-gap-rescue
        example={"salary": "1800000", "basic": "720000", "age": "30", "regime": "old", "hra": "300000", "rent": "360000", "city": "metro",
                 "epf": "86400", "prin": "0", "c80x": "50000", "nps": "50000", "enps": "0", "d80": "25000", "d80p": "0", "home": "0", "lta": "0", "months": "4"},
        related=["section-80c", "health-insurance-80d", "nps-extra-50000", "choose-the-cheaper-regime",
                 "employer-nps-contribution", "home-loan-interest-24b"],
        who=["salaried"],
        out_title="Your declaration sheet",
        empty="Enter your gross salary to see the sheet.",
        assume="Tax year from the year switch, a resident, salary income only. It treats your employer’s NPS as already in payroll, so it is in the TDS “now” too. "
               "TDS “now” is what payroll deducts with no declaration; “after” spreads the tax that is left, after the TDS you have paid so far, over the months left. "
               "Your employer’s own working may differ by rounding or by how it treats a bonus.",
        sections=[
            ("How it works", ui.steps([
                ("Declare early", "At the start of the year you tell payroll your regime and what you plan to invest or pay. Under section 392 of the Act your employer works TDS from this. "
                                  "The form is Form 124 (earlier Form 12BB; your employer may use its own version)."),
                ("Payroll deducts on the plan", "Without a declaration the old regime gets only the standard deduction, so more tax is cut each month."),
                ("Send proofs", "In January and February most employers ask for proofs. Your employer sets the date. Anything unproven is taxed in the last months."),
                ("Fix it in your return", "If you missed a proof or a date, you can still claim what you are due in your income tax return, with the documents.")])),
            ("Rent receipts and landlord PAN", "<p>For HRA, employers usually ask for rent receipts or a rent agreement with bank records. When rent is more than ₹1 lakh a year, "
             "give your landlord’s name, address and PAN. Without the PAN, payroll may refuse the HRA claim. The HRA exemption itself is worked on the HRA calculator.</p>"),
            ("Proofs in January and February", "<p>The Proofs list under your sheet shows, for each item you declared, the extra tax if it is not proven. "
             "Tick each one as its proof is ready; the ticks and the date stay in this browser and Reset clears them. Your employer sets the date and which proofs it accepts. "
             "An estimate, not your payslip.</p><p>Papers to gather: " + ui.tool("documents-checklist", "Documents checklist") + ". Rent receipts: "
             + ui.tool("rent-receipt-generator", "Rent receipt generator") + ". Short of 80C before 31 March: " + ui.tool("march-tax-saver", "March tax saver")
             + ". What you can claim: " + ui.tool("deduction-checker", "Deduction checker") + " and " + ui.tool("tax-saving-plan", "Tax saving plan") + ".</p>"),
            ("Plan the whole year", "<p>For a ranked plan with dates and documents, see " + ui.tool("professional-tax-planning", "Professional tax planning") + ".</p>"),
            ("Common mistakes", ui.bullets([
                "Declaring more than you can pay: unproven items are added back and tax is cut from the last months’ pay.",
                "Declaring old-regime items while choosing the new regime. They do not count in the new regime.",
                "Cash premiums for health insurance: 80D (now section 126) is for other modes of payment, except a small health check-up.",
                "Forgetting items payroll already knows, such as your PF, which usually appears on the payslip."])),
            ("Questions", ui.faq([
                ("Is the declaration binding?", "It is an estimate. If you invest less, the proofs will not match and your employer corrects the tax in the last months. If you invest more, claim it in your return."),
                ("Can I change my regime later?", "Many employers let you change before the proofs date; your employer decides. At filing you can choose again if you have no business income."),
                ("What if I miss the proofs deadline?", "TDS goes up for the rest of the year. You can claim the deductions in your return and get the extra tax back as a refund."),
            ])),
        ],
        sources=[S392, RULES, R279, EFILE],
        verified=VERIFIED,
    )
    return [plan]
