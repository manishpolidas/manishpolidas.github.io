"""Why is my tax different? Two sets of figures (A and B) under this tax year's rules, and a waterfall of how much of
the gap each input explains. English only (round 67). Script: static/t/tax-diff.js. Tests: tests/tax_diff.json.
CSS prefix: td-.

No figure or rate is typed here or in the script: every tax comes from TB.tax.compute (static/tax.js), the same engine
as the income tax calculator, for TB.tax.YEAR. The method: change one input at a time from A's value to B's and record
how the tax moves; this is done in the order listed and in the reverse order, and the two are averaged, so the steps
always add up to the whole gap and the order matters less. Interactions (a deduction that only counts in the old
regime, a rebate or surcharge line crossed) are shared between the inputs involved; the page says so.

The "load from a link" box reads the query string of a shared income tax calculator link (the field names of
tools/income_tax.py) in the browser; nothing is fetched. What it cannot carry over (rent from a let-out home, HRA caps,
family pension relief) is named on the page.
"""
import config as C
from tools import income_tax as IT

VERIFIED = "2026-12-26"
SLUG = "why-is-my-tax-different"

# key, label, help. The same fields exist for A (_a) and B (_b); order is the waterfall order.
FIELDS = [
    ("sal", "Gross salary", "For the year, before the standard deduction"),
    ("oth", "Other income at slab rates", "Interest, net rent, business profit and the like"),
    ("hl", "Home-loan interest on your own home", "Counts in the old regime only"),
    ("ded", "Old-regime deductions and exemptions", "80C (now section 123), 80D (now section 126), HRA exemption and the rest, already within their limits"),
    ("enps", "Deductions both regimes allow", "Employer NPS (80CCD(2), now section 124) and the like"),
    ("st", "Short-term gains on listed shares and equity funds", ""),
    ("lt", "Long-term gains on listed shares and equity funds", ""),
    ("lto", "Other long-term gains", "Property, gold, unlisted shares"),
]

CSS = (".td-two{display:grid;gap:12px}@media (min-width:760px){.td-two{grid-template-columns:1fr 1fr}}"
       ".td-load{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:6px 0 0}.td-msg{font-size:14px;margin:6px 0 0}"
       ".td-t th,.td-t td{white-space:normal;text-align:start}")


def _side(ui, s, title, note):
    fld, seg = ui.fld, ui.seg
    inner = (seg(f"rg_{s}", "Tax regime", [("new", "New regime"), ("old", "Old regime")])
             + fld(f"age_{s}", "Age on 31 March", "60 and 80 change the old regime", "35")
             + "".join(fld(f"{k}_{s}", lab, sm) for k, lab, sm in FIELDS)
             + f'<p class="td-load"><button type="button" class="lnk" id="td-cp-{s}">'
             + ("Copy B into A" if s == "a" else "Copy A into B") + "</button></p>")
    return ui.fs(title, inner, note)


def tools(ui):
    fld, opt, tool = ui.fld, ui.opt, ui.tool
    loader = opt("Fill A or B from a shared income tax calculator link",
                 fld("lnk", "Paste the link", "A link someone shared from the income tax calculator. It is read here, "
                     "in your browser; nothing is opened or sent", "https://…/income-tax-calculator/?salary=…", kind="text")
                 + '<p class="td-load"><button type="button" class="btn ghost" id="td-la">Load into A</button>'
                 '<button type="button" class="btn ghost" id="td-lb">Load into B</button></p>'
                 '<p id="td-msg" class="td-msg" role="status" aria-live="polite"></p>', "Optional")
    form = ('<div class="td-two">'
            + _side(ui, "a", "A: your figures", "Your own year, or last year’s figures")
            + _side(ui, "b", "B: the figures to compare", "A colleague, a friend, a new offer, or the same income "
                    "under the other regime")
            + "</div>" + loader)
    return [dict(
        slug=SLUG, group="salary", also=["invest"], order=52, who=["salaried", "inv"],
        name="Why is my tax different?",
        blurb="Same salary, different tax? Enter two sets of figures and see which input explains how much of the gap, "
              "as a waterfall.",
        keywords=["why is my tax different", "why my tax is higher", "colleague pays less tax", "same salary different tax",
                  "tax difference", "compare tax", "tax waterfall", "old vs new difference", "why tax increased",
                  "tax comparison two people", "explain tax difference"],
        h1="Why is my tax different? See what explains the gap",
        title="Why is my tax different from a colleague's? Gap explained",
        desc="Same salary but different tax? Compare two sets of figures and see how much of the gap each input "
             "explains: regime, age, deductions, gains.",
        lede="A colleague on the same salary pays less, or this year’s tax jumped. Enter the two sets of figures, A "
             "and B, and see the tax on each under this year’s rules and a waterfall of how much of the gap each input "
             "explains. Nothing you type leaves this browser.",
        form=form, script="t/tax-diff.js", css=CSS, layout="stack",
        data=dict(fields=[dict(k=k, label=lab) for k, lab, _ in FIELDS], year=C.TAX_YEAR),
        example={"rg_a": "new", "age_a": "35", "sal_a": "1800000", "rg_b": "old", "age_b": "35", "sal_b": "1800000",
                 "hl_b": "200000", "ded_b": "350000"},
        empty="Enter at least a salary or income for A and B.",
        out_title="Why the tax differs, tax year " + C.TAX_YEAR,
        related=["standard-deduction", "section-80c", "home-loan-interest-24b"],
        next=[("income-tax-calculator", "Income tax calculator"),
              ("old-vs-new", "Old regime or new? Compare both"),
              ("payslip-xray", "Check your payslip TDS for the year", "en")],
        assume="Information, not advice. Tax for tax year " + C.TAX_YEAR + " from the site’s tax engine (the income tax "
               "calculator’s), with cess, rebate, surcharge and marginal relief. Deductions are taken as typed: enter "
               "them within their limits. Each step is the average of changing the inputs in the listed order and in "
               "reverse, so the steps add up to the gap; where inputs work together, the effect is shared between them.",
        small="Information, not advice. Two people’s tax also differs for reasons this page does not take: rent from a "
              "let-out home, HRA rules, business presumptive income, losses brought forward.",
        sections=[
            ("How it works", ui.steps([
                ("Enter A and B", "Type both sets, or paste a shared income tax calculator link into each."),
                ("Tax on each", "Both are worked out with this year’s slabs, rebate, surcharge and cess."),
                ("One change at a time", "Each input is switched from A to B in turn; the change in tax is its share."),
                ("Read the waterfall", "The biggest bar is the main reason. Change it on A to see what you could do."),
            ])),
            ("Common reasons two people on the same salary pay different tax", ui.bullets([
                "One is in the old regime with large deductions, the other in the new regime.",
                "Employer NPS (now section 124) comes off in both regimes; one employer offers it and the other does not.",
                "Interest, rent or gains push one person over a rebate or surcharge line.",
                "Age: 60 and 80 raise the exemption in the old regime only.",
                f"Different TDS is not always different tax: see the {tool('payslip-xray', 'payslip X-ray')}.",
            ])),
            ("Questions", ui.faq([
                ("Why does the order of the inputs matter?", "Some inputs work only together: a deduction counts only in "
                 "the old regime, and a rebate falls away once income crosses a line. The page averages the two orders "
                 "so neither input gets all of that effect."),
                ("Can I compare two years?", "This page uses this tax year’s rules for both A and B, so it shows how "
                 "the figures differ, not how the rules changed. The income tax calculator has a year picker."),
                ("Is my link sent anywhere?", "No. The link is read as text in your browser to pick up the figures."),
            ])),
        ],
        sources=[IT.MEMO, IT.NEW_ACT], verified=VERIFIED,
    )]
