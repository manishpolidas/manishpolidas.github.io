"""New employee deduction calculator: the extra 30% deduction for additional employee cost (section 146 of the
Income-tax Act, 2025; old 80JJAA). Which new hires of tax year 2026-27 qualify, the deduction for each of the three
years, and the tax it saves. Script: static/t/new-employee.js. English only (round 65).

Rules (local copy of the Act as published in the Gazette; read 2026-12-26):
- 146(1), Gazette page 178: "if the gross total income of an assessee, to whom section 63 applies, includes any
  profits and gains derived from business, a deduction of an amount equal to 30% of additional employee cost incurred
  in the course of such business in the tax year shall be allowed".
- 146(2): "for three consecutive tax years, beginning from the tax year in which the employment is provided".
- 146(3): not allowed for (a) a business formed by splitting up or reconstruction, (b) a business acquired by transfer
  or business reorganisation, (c) no accountant's report "before the specified date as referred to in section 63".
  Rule 68 of the Income-tax Rules, 2026: the report is Form No. 34, "along with the return of income".
- 146(5)(a), pages 178 to 179: additional employee cost is (i) total emoluments paid or payable to additional employees
  employed during the year, or (ii) emoluments to employees employed in the first year of a new business; nil for an
  existing business if (A) "there is no increase in the number of employees" over the last day of the preceding tax
  year, or (B) emoluments are paid otherwise than by account payee cheque or draft, ECS or a prescribed electronic
  mode (rule 48 of the Rules, 2026).
- 146(5)(b), page 179: an additional employee is not one (i) whose total emoluments exceed "₹ 25000 per month";
  (ii) for whom the Government pays the entire contribution under the Employees' Pension Scheme; (iii) employed for
  less than one hundred and fifty days (apparel, footwear or leather products) or (iv) "less than two hundred and forty
  days" (any other assessee), with such a hire deemed an additional employee of the next year if employed for that
  many days in it; (v) who does not participate in a recognised provident fund.
- 146(5)(c): emoluments leave out employer contributions to pension or provident funds required by law, and lump sums
  on leaving (gratuity, severance, leave encashment, retrenchment, commuted pension).
- 122(2), page 158: Chapter VIII deductions together never exceed gross total income.
- 202(2)(a)(xii), page 227: the new regime keeps section 146. Sections 199, 200, 201 (pages 224 to 226), 203 and 204
  (pages 228 and 230) keep it too. The Finance Act, 2026 only adds "or 150" to 203 and 204 (its sections 57 and 58)
  and does not amend section 146.
- 206(2)(c) and (d), pages 240 to 241: alternate minimum tax applies to a person who claims a Chapter VIII-C deduction
  (section 146 is in Part C), but not in the new regime, and not to an individual or HUF whose adjusted total income is
  up to the limit (TB.tax.AMT.freeUpto).
"""


SLUG = "new-employee-deduction-calculator"
VERIFIED = "2026-12-26"
ACT_URL = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
RULES_SRC = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 48, other electronic modes of payment; rule 68, "
             "report under section 146 in Form No. 34 (Income Tax Department)",
             "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

# Every figure of section 146 the script uses. The script reads them from here.
RULE = dict(
    pct=30,             # 146(1): "30% of additional employee cost"
    years=3,            # 146(2): "three consecutive tax years"
    payCap=25000,       # 146(5)(b)(i): "total emoluments exceed ₹ 25000 per month"
    days=240,           # 146(5)(b)(iv): "less than two hundred and forty days"
    daysApparel=150,    # 146(5)(b)(iii): apparel, footwear or leather products
    yFrom="2026-04-01", yTo="2027-03-31",
    yrs=["2026-27", "2027-28", "2028-29", "2029-30"],
)

CSS = ".ne-k[hidden]{display:none!important}"


def tools(ui):
    fld, chk, fs, seg, sel, opt, date = ui.fld, ui.chk, ui.fs, ui.seg, ui.sel, ui.opt, ui.date
    tool, brk = ui.tool, ui.brk
    R = RULE
    cap = ui.inr(R["payCap"])

    def k(kinds, inner):
        return f'<div class="ne-k" data-k="{kinds}">{inner}</div>'

    row = (
        fld("n_{i}", "Number of employees in this group", "People who joined on the same day at the same pay", "1",
            dec=True)
        + fld("pay_{i}", "Monthly pay of each", "Emoluments: salary, wages and allowances, without your own PF "
              "contribution", "20,000")
        + date("join_{i}", "Date they joined", "Between 1 April 2026 and 31 March 2027")
        + fld("yr_{i}", "Total paid to the group in 2026-27, if you know it", "Blank: monthly pay for the days "
              "worked up to 31 March 2027")
        + chk("pf_{i}", "They are members of a recognised provident fund (EPF)", on=True)
        + chk("eps_{i}", "The Government pays their whole pension (EPS) contribution",
              "Under a government scheme; such employees don’t count (section 146(5)(b)(ii))")
    )
    form = (
        fs("Your business",
           sel("aud", "Does section 63 (tax audit) apply to your business for 2026-27?",
               [("yes", "Yes, a tax audit applies"), ("no", "No")],
               "The deduction is only for a business that section 63 applies to. Not sure? Use the tax audit checker.")
           + sel("ind", "What the business does",
                 [("oth", "Any other business"),
                  ("app", "Makes apparel, footwear or leather products")],
                 "Sets the days a new hire must work in the year (section 146(5)(b)(iii) and (iv))")
           + chk("newbiz", "2026-27 is the first year of a new business")
           + chk("split", "The business was formed by splitting up or reconstructing an existing business, or bought "
                 "from someone else", "Then no deduction (section 146(3)(a) and (b))")
           + chk("bank", "All pay goes by account payee cheque or draft, bank transfer or another electronic mode",
                 "UPI, NEFT, RTGS, IMPS, net banking, cards and the others in rule 48. Pay in cash makes the cost nil "
                 "(section 146(5)(a)(B))", on=True)
           + chk("rep", "A chartered accountant’s report in Form No. 34 will be filed in time",
                 "Section 146(3)(c) and rule 68", on=True))
        + fs("Headcount",
             k("old", fld("open", "Number of employees on 31 March 2026", "Everyone on the payroll, not only those "
                         "who qualify", "10", dec=True)
                 + fld("close", "Number of employees on 31 March 2027", "Expected, if the year isn’t over", "15",
                       dec=True)))
        + ui.rep("hires", "New hires in 2026-27", row, label="Group", add="Add another group", least=1, most=20,
                 note="One row for each group of new employees with the same pay and joining date.")
        + fs("For the tax saved",
             sel("ent", "Who runs the business", [
                 ("ind", "You, as an individual or HUF"),
                 ("firm", "A firm or LLP"),
                 ("co", "A company at the lower normal rate"),
                 ("cobig", "A company with turnover above the limit for the lower rate"),
                 ("co200", "A company that opted for section 200")])
             + fld("profit", "Business profit for 2026-27", "Before this deduction, after the new hires’ pay")
             + k("ind", seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime",
                            small="Section 146 is allowed in both")
                 + opt("Your other income",
                       fld("oth", "Other income taxed at slab rates", "Salary after its standard deduction, interest, "
                           "rent after 30%, less your other deductions")
                       + fld("age", "Your age on 31 March 2027", "Over 60 or 80 changes the old regime only", "30",
                             p="age"))))
    )
    return [dict(
        slug=SLUG,
        group="business", order=47, rbar=True, who=["biz", "startup"],
        name="New employee deduction calculator (section 146, old 80JJAA)",
        blurb="Which new hires earn the extra 30% deduction, the deduction for each of the three years, and the tax it "
              "saves.",
        keywords=["80jjaa", "section 146", "new employees", "additional employee cost", "new hires", "30% deduction",
                  "employment generation", "form 34", "form 10da", "240 days", "150 days", "25000 per month", "epf",
                  "headcount", "hiring"],
        h1="New employee deduction calculator",
        title="New employee deduction (section 146, old 80JJAA) calculator 2026-27",
        desc="Work out the extra 30% deduction for new employees under section 146 (old 80JJAA): who qualifies, the "
             "deduction for three years and the tax saved.",
        lede="A business that needs a tax audit can deduct an extra 30% of what it pays new employees, for three years. "
             "Enter your headcount and new hires: see who qualifies, the deduction each year and the tax it saves.",
        form=form,
        script="t/new-employee.js",
        css=CSS,
        layout="stack",
        data=dict(rule=R),
        example={"aud": "yes", "open": "10", "close": "15",
                 "n_1": "4", "pay_1": "20000", "join_1": "2026-05-01",
                 "n_2": "1", "pay_2": "30000", "join_2": "2026-06-01",
                 "ent": "firm", "profit": "4000000"},
        empty="Enter your headcount and at least one group of new hires.",
        out_title="New employee deduction, tax year 2026-27",
        related=["new-employee-deduction"],
        next=[("tax-audit-checker", "Do you need a tax audit?"),
              ("business-capex-tax-calculator", "Tax saved on new machinery"),
              ("business-structure-tax-comparison", "Proprietor, firm or company: which pays less tax?"),
              ("amt-calculator", "Alternate minimum tax on the deduction")],
        assume="Assumes every hire is still employed on 31 March 2027, the profit and rates of 2026-27 hold for all "
               "years, and the deduction is the same 30% of the first year’s cost in each of the three years. Days "
               "are counted from the joining day to 31 March 2027, both days included.",
        sections=[
            ("How it works", ui.steps([
                ("Who can claim", "A business that section 63 applies to (it needs a tax audit) and whose gross total "
                 f"income includes business profit (section 146(1) of the Income-tax Act, 2025; old 80JJAA). See the "
                 f"{tool('tax-audit-checker', 'tax audit checker')}. A business formed by splitting up or "
                 "reconstructing one that already existed, or bought from someone else, can’t claim (section 146(3))."),
                ("Who is an additional employee", f"Someone employed in the year who adds to the headcount on the last "
                 f"day of the year before, and who earns {cap} a month or less, works at least {R['days']} days in the "
                 f"year ({R['daysApparel']} in apparel, footwear or leather), is in a recognised provident fund, and "
                 "isn’t someone whose whole pension contribution the Government pays (section 146(5)(b))."),
                ("The cost", "Their emoluments for the year: pay and allowances, without your own PF and pension "
                 "contributions and without gratuity, severance or leave encashment on leaving (section 146(5)(c)). It "
                 "is nil if the total headcount didn’t go up, or if pay isn’t by account payee cheque or draft or an "
                 "electronic mode (section 146(5)(a))."),
                ("The deduction", f"{R['pct']}% of that cost, for three tax years starting with the year the "
                 "employment is provided (section 146(1) and (2)), on top of the pay itself, which is already a "
                 "business expense."),
                ("Short of the days", f"A hire who works fewer than {R['days']} days ({R['daysApparel']}) in 2026-27 "
                 "but that many in 2027-28 counts as an additional employee of 2027-28 instead. The table shows an "
                 "estimate for them from 2027-28, at a full year’s pay."),
            ])),
            ("Both regimes, and minimum tax", "<p>Section 146 is one of the few deductions the new regime keeps "
             "(section 202(2)(a)(xii)); the company and co-operative options in sections 199, 200, 201, 203 and 204 "
             "keep it too. It is a Chapter VIII-C deduction, so alternate minimum tax under section 206(2) can apply "
             "to a firm, or to an individual in the old regime, who claims it: check with the "
             f"{tool('amt-calculator', 'alternate minimum tax calculator')}. A company’s minimum alternate tax is "
             "worked out on book profit, which this deduction does not reduce. The deduction can’t take total "
             "deductions past your gross total income (section 122(2)).</p>"),
            ("A worked example", f"<p>A firm whose accounts are audited starts the year with 10 employees and ends it "
             f"with 15. Its business profit is ₹40,00,000.</p>" + ui.bullets([
                 "Four join on 1 May 2026 at ₹20,000 a month: 335 days, so they qualify. Their pay for the year is "
                 "11 months × ₹20,000 = ₹2,20,000 each, ₹8,80,000 in all.",
                 f"One joins on 1 June 2026 at ₹30,000 a month: above {cap}, so not counted.",
                 "Headcount went up by 5, more than the 4 who qualify, so all 4 count.",
                 f"Deduction: {R['pct']}% of ₹8,80,000 = ₹2,64,000, in 2026-27, 2027-28 and 2028-29.",
             ]) + "<p>The calculator shows the exact figures and the tax this saves at the firm’s rate.</p>"),
            ("What we can’t confirm", "<p>Section 146(1) says 30% of the additional employee cost “incurred ... in "
             "the tax year”, and section 146(2) allows the deduction for three years. This page takes the deduction "
             "in the second and third years as 30% of the first year’s cost, the way it is widely read for the old "
             "section 80JJAA; another reading uses the pay to the same employees in each of those years. Where more "
             "people qualify than the headcount went up by, the Act doesn’t say which count: this page counts the "
             "lowest-paid first, which gives the smaller figure. Check both with the chartered accountant who signs "
             "Form No. 34.</p>"),
            ("Questions", ui.faq([
                ("Do I need a tax audit to claim it?", "Yes. Section 146(1) is for an assessee “to whom section 63 "
                 "applies”, the tax audit section. On presumptive tax without an audit, there is no deduction."),
                ("Does a new business get it?", "Yes. In its first year, the cost is the emoluments to employees "
                 "employed during the year (section 146(5)(a)(ii)), and there is no earlier headcount to beat. This "
                 "page still applies the pay, days and provident fund tests to them; section 146(5)(a)(ii) says "
                 "“employees”, so ask your accountant whether a wider reading applies to you."),
                ("When is the report due?", "Section 146(3)(c) asks for an accountant’s report before the specified "
                 "date in section 63 (the tax audit report’s date); rule 68 of the Income-tax Rules, 2026 names it "
                 "Form No. 34 (the old Form 10DA) and says it goes with the return. File it with the tax audit report "
                 "to be safe."),
                ("What about someone hired in 2025-26 who completed the days only this year?", "Under the old "
                 "section 80JJAA such a person counted in the next year. How that carries into the 2025 Act is not "
                 "worked out here; ask your accountant."),
                ("Where is the break explained?", f"{brk('new-employee-deduction')}."),
                ("Is my information sent anywhere?", "No. It is worked out in this browser."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. A business with "
              "employees leaving during the year, part-time or contract staff, several units, or losses should check "
              "the claim with a chartered accountant. Tax rates for firms and companies are the Finance Act, 2026 "
              "rates in this site’s tax engine.",
        sources=[("Income-tax Act, 2025 (e-Gazette): section 146 (old 80JJAA), deduction for additional employee "
                  "cost, Gazette pages 178 to 179; section 122(2), page 158; section 202(2)(a)(xii), page 227; "
                  "sections 203 and 204, pages 228 and 230; section 206(2), pages 240 to 241", ACT_URL),
                 RULES_SRC],
        verified=VERIFIED,
    )]
