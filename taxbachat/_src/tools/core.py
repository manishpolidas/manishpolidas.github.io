"""The reference calculator: copy this file's shape when you add one. See _src/TOOLS.md."""
from tools import _next_year as NY  # Budget day: next year's option and table; nothing until the block is filled


def _slab_table(ui):
    """This year's new-regime slabs beside the old regime's (under 60), band by band, from static/tax.js
    (taxjs.years()), so the table moves with a Budget (tests/page_figures.py checks it)."""
    import config as C
    import taxjs
    from taxjs import rupees
    d = taxjs.years()
    new, old = d["years"][C.TAX_YEAR]["slabs"], d["old"]["0"]
    edges = sorted({s[1] for s in new + old if s[1]})

    def rate(slabs, x):
        return next(r for lo, hi, r in slabs if x >= lo and (hi is None or x < hi))

    rows, lo = [], 0
    for hi in edges + [None]:
        span = f"Up to {rupees(hi)}" if lo == 0 else (f"Above {rupees(lo)}" if hi is None else f"{rupees(lo)} to {rupees(hi)}")
        rows.append([span, f"{rate(new, lo) * 100:g}%", f"{rate(old, lo) * 100:g}%"])
        lo = hi
    return ui.table(["Income", "New regime", "Old regime, under 60"], rows)


def tools(ui):
    E, fld, seg, sel = ui.E, ui.fld, ui.seg, ui.sel
    years = [("2026-27", "2026-27"), ("2025-26", "2025-26"), ("2024-25", "2024-25"), ("2023-24", "2023-24")]
    form = NY.with_year(
        ui.fs("Your income",
              fld("inc", "Income taxed at slab rates", "Your total income after the standard deduction and any "
                  "deductions, without capital gains", "12,00,000")
              + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
              + fld("age", "Your age on 31 March", "Over 60 or 80 changes the old regime only", "30", p="age")
              + sel("year", "Tax year", years, pick="2026-27")
              + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res"))
    )
    slabs_now = _slab_table(ui)
    return [dict(
        slug="income-tax-slab-calculator",
        group="tax",
        order=20,
        name="Income tax slab calculator",
        blurb="Your tax slab by slab, with the rebate, surcharge and cess, in either regime and for the last four years.",
        keywords=["slab", "rates", "87a", "rebate", "surcharge", "cess", "marginal", "2025-26", "2024-25"],
        title="Income tax slabs: your tax slab by slab",
        h1="Income tax slab calculator",
        lede="Type your taxable income to see what each slab charges, what the rebate takes off and what you pay in all. "
             "Change the year to see how the slabs have moved since 2023-24.",
        form=form,
        script="t/slab.js",
        example={"inc": "1800000", "regime": "new"},
        related=["choose-the-cheaper-regime", "rebate-87a-new-regime", "marginal-relief-12-lakh",
                 "higher-basic-exemption-for-seniors"],
        sections=NY.section(ui) + [
            ("The slabs for the current tax year, 2026-27", f"<p>The new regime is the default. Its slabs are the same for every age; "
             f"the old regime lets people over 60 earn ₹3 lakh, and over 80 ₹5 lakh, before tax starts.</p>{slabs_now}"),
            ("What else changes your tax", ui.bullets([
                "<b>Rebate.</b> In the new regime, residents with taxable income up to ₹12 lakh pay nothing: the "
                "rebate covers up to ₹60,000. Just above ₹12 lakh, marginal relief caps the tax at the income over "
                "₹12 lakh. In the old regime the rebate is up to ₹12,500 for income up to ₹5 lakh.",
                "<b>Surcharge.</b> 10% of the tax above ₹50 lakh of income, 15% above ₹1 crore and 25% above ₹2 crore "
                "(37% above ₹5 crore in the old regime), with relief so crossing a line never costs more than the "
                "extra income.",
                "<b>Cess.</b> 4% of the tax and surcharge, for health and education.",
                "<b>Capital gains</b> on shares, funds and property, crypto and lottery winnings have their own rates. "
                f"Use the {ui.tool('old-vs-new', 'old vs new regime calculator')} for a fuller picture."])),
            ("Questions", ui.faq([
                ("Is income up to ₹12 lakh tax-free?", "In the new regime, for a resident, yes: taxable income up to "
                 "₹12 lakh has no tax after the rebate. For a salaried person that is ₹12.75 lakh of salary, after the "
                 "₹75,000 standard deduction. The rebate doesn’t cover tax on capital gains at special rates."),
                ("Why does my tax jump just after ₹12 lakh?", "It doesn’t jump: marginal relief means the tax on "
                 "₹12,10,000 can’t be more than ₹10,000, the income above ₹12 lakh. Relief fades out at about "
                 "₹12.7 lakh of taxable income."),
                ("Do non-residents get the rebate?", "No. The rebate and the higher old-regime exemptions for people "
                 "over 60 and 80 are for residents only."),
            ])),
        ],
        sources=[("Income Tax Department: tax rates for individuals", "https://incometaxindia.gov.in/"),
                 ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/")],
        verified="2026-12-08",
    )]
