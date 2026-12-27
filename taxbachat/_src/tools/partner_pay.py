"""Partner salary and interest a firm can deduct: section 35(e) of the Income-tax Act, 2025 (old section 40(b)).
Script: static/t/partner-pay.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-22"

ACT = ("Income-tax Act, 2025 as published in the Gazette of India (Extraordinary, Part II, Section 1): section 35(e), "
       "partners’ remuneration and interest, and its explanation of book profit and working partner (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026: First Schedule, Part I-B, Paragraph C, firms taxed at 30%, surcharge 12% above ₹1 crore, "
        "4% cess (e-Gazette)", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

# Every figure of the rule, as section 35(e)(iii) and (iv) state it. The script reads them from here.
RULE = dict(
    slab=600000,     # "on the first ₹600000 of the book profit"
    floor=300000,    # "or in case of a loss, ₹300000"
    pct1=90,         # "or at the rate of 90% of the book profit, whichever is higher"
    pct2=60,         # "on the balance of the book profit, at the rate of 60%"
    intMax=12,       # "exceeding 12% simple interest per annum"
)
# The firm's rate for the tax effect (Finance Act, 2026, First Schedule, Part I-B, Paragraph C, as data/business.py cites).
FIRM = dict(rate=30, sur=12, surFrom=10000000, cess=4)


def tools(ui):
    fld, chk, fs = ui.fld, ui.chk, ui.fs
    tool, brk, inr = ui.tool, ui.brk, ui.inr
    R = RULE
    form = (
        fs("The firm’s profit",
           fld("bp", "Net profit before partners’ pay", "From the profit and loss account: after interest to partners "
               "and every other expense, but before any salary, bonus or commission to partners. A loss is a minus.",
               neg=True))
        + fs("Partners’ pay",
             fld("wpay", "Pay to working partners, all of them", "Salary, bonus, commission or other pay for the year")
             + fld("npay", "Pay to partners who aren’t working partners", "Sleeping partners and others not running "
                   "the business"))
        + fs("Interest on partners’ capital",
             fld("cap", "Partners’ capital, all of them", "The balance the interest is worked on, for the whole year")
             + fld("rate", "Interest rate paid, % a year", "Simple interest", "12", dec=True))
        + fs("The partnership deed",
             chk("deed", "The deed authorises this pay and interest", "The deed in force for the year names the pay "
                 "(or how it is worked out) and the interest rate, and doesn’t date them back before the deed.", on=True))
    )
    t = dict(
        slug="partner-remuneration-calculator",
        group="business",
        order=45,
        name="Partner salary and interest a firm can deduct",
        blurb="How much of working partners’ pay and interest on capital a firm can deduct (old section 40(b)), what is added back, and the tax.",
        keywords=["40(b)", "40b", "35(e)", "partner remuneration", "partner salary", "book profit", "working partner",
                  "interest on capital", "12%", "partnership firm", "llp", "sleeping partner", "partnership deed"],
        who=["biz"],
        h1="Partner salary and interest a firm can deduct",
        lede="A partnership firm deducts the pay of its working partners and interest on partners’ capital only up to "
             "limits in the Income-tax Act. Enter the profit, the pay and the capital to see what is allowed, what is "
             "added back, the firm’s taxable profit and its tax for tax year 2026-27.",
        form=form,
        script="t/partner-pay.js",
        data=dict(rule=RULE, firm=FIRM),
        example={"bp": "1000000", "wpay": "900000", "cap": "2000000", "rate": "12"},
        related=["partner-salary-and-interest-from-a-firm", "business-expenses"],
        next=[("presumptive-tax-calculator", "Presumptive tax calculator"),
              ("tax-audit-checker", "Tax audit checker"),
              ("business-expense-calculator", "What a business can deduct"),
              ("partner-exit-capital-gain-calculator", "Partner leaving? The firm’s capital gain", "en"),  # round-65 partner-exit-capital-gain-calculator
              ("company-loss-shareholding-checker", "A partner leaving: how much of the firm’s loss is lost", "en"),  # round-65 company-loss-shareholding-checker
              ("aop-boi-member-tax-calculator", "A joint venture or group, not a firm? AOP and BOI tax and members' shares", "en"),  # round-72 aop-boi-member-tax-calculator
              ("spouse-salary-from-family-business-checker", "Business pays your spouse? Whose income is that salary", "en"),  # round-74 spouse-salary-from-family-business-checker
              ("daughter-in-law-and-reinvested-gift-checker", "Gift put into a business or firm? The share that is yours", "en")],  # round-75 daughter-in-law-and-reinvested-gift-checker
        assume="Assumes the firm is assessed as a firm, the capital stayed the same all year, every working partner is "
               "an individual, and no other expense of the firm is added back. Treats the tick for the deed as covering "
               "both the pay and the interest.",
        sections=[
            ("How the limit works", ui.steps([
                ("Interest first", f"Interest on any partner’s capital is allowed up to {R['intMax']}% simple a year, "
                 f"and only if the deed authorises it (section 35(e)(iv)). Interest above that is added back."),
                ("Then book profit", "Book profit is the net profit in the profit and loss account, worked out under the "
                 "business rules, with the pay to all partners added back (section 35(e)(v)(A)). Here, that is the net "
                 "profit before partners’ pay plus any interest above the limit."),
                ("The pay limit", f"On the first {inr(R['slab'])} of book profit, or a loss: {inr(R['floor'])} or "
                 f"{R['pct1']}% of the book profit, whichever is higher. On the rest of the book profit: "
                 f"{R['pct2']}% (section 35(e)(iii))."),
                ("Only working partners", "Pay to a partner who isn’t a working partner is never deductible "
                 "(section 35(e)(i)). A working partner is an individual actively running the business (section 35(e)(v)(B))."),
                ("Only what the deed allows", "Pay or interest not authorised by the deed for the period, or for a time "
                 "before the deed, isn’t deductible at all (section 35(e)(ii))."),
            ])),
            ("A worked example", "<p>A firm makes ₹10,00,000 before partners’ pay, pays 12% on ₹20,00,000 of capital "
             "(₹2,40,000, all allowed) and ₹9,00,000 to its working partners.</p>" + ui.bullets([
                 "Book profit is ₹10,00,000.",
                 "Limit: 90% of the first ₹6,00,000 is ₹5,40,000 (more than ₹3,00,000), plus 60% of the other ₹4,00,000, "
                 "₹2,40,000: ₹7,80,000 in all.",
                 "₹7,80,000 of the pay is deducted; ₹1,20,000 is added back. The firm is taxed on ₹2,20,000.",
                 "At 30% plus 4% cess, the firm pays ₹68,640. The extra ₹1,20,000 alone costs ₹37,440.",
             ])),
            ("What partners pay", ui.bullets([
                "Each partner is taxed on the pay and interest the firm could deduct, as business income, at their own "
                "slab rates (section 26(2)(g)).",
                "Only what the firm could deduct is taxed as the partner’s business income (section 26(2)(g): “to the "
                "extent allowed under section 35(e)”).",
                f"A partner’s share of the firm’s profit is tax-free: {brk('partners-share-of-firm-profit')}.",
                f"The break this calculator works out: {brk('partner-salary-and-interest-from-a-firm')}.",
            ])),
            ("Questions", ui.faq([
                ("Does this apply to an LLP?", "The Act’s meaning of partnership includes a limited liability "
                 "partnership (section 2(75)), so an LLP taxed as a firm works to the same limits."),
                ("What if the firm makes a loss?", f"The pay limit is still {inr(R['floor'])}: in a loss, "
                 f"{R['pct1']}% of the book profit is below that, so the higher figure applies."),
                ("Can the firm pay less interest than 12%?", f"Yes. Any rate up to {R['intMax']}% that the deed sets is "
                 "allowed in full."),
                ("Is the pay limit per partner?", "No. It is for the pay to all working partners together. The deed "
                 "decides how it is split."),
                ("What about a firm on presumptive tax?", f"A firm on presumptive tax doesn’t work out its "
                 f"income from its books, so this limit isn’t how its tax is found. See the {tool('presumptive-tax-calculator', 'presumptive tax calculator')}, "
                 "and ask a chartered accountant how partners’ pay is treated there."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. A firm with a complex deed, "
              "partners in a representative capacity or capital that changed during the year should see a chartered accountant.",
        sources=[ACT, FA26],
        verified=VERIFIED,
    )
    return [t]
