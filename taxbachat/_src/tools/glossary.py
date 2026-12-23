"""Tax glossary: the words people meet on this site and in their returns, A to Z, at glossary/.

Each term is 1 to 3 sentences that restate what the linked page already says, or quote the Income-tax Act, 2025
(Gazette copy, egazette.gov.in, 21 August 2025), with the section. Every term links to the page that explains it.
Budget figures (standard deduction, rebate, slabs, capital-gains rates, cess) are read from static/tax.js through
taxjs.py, so a Budget change follows by itself. Section numbers of a break are read from its `old` and `new` fields in
data/*.py. tests/glossary.py checks the built page: links resolve, anchors are unique, every term has a link."""
import re

from taxjs import F, cii, rupees

VERIFIED = "2026-12-22"
REL = "glossary/"
GAZETTE = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
SRC_GAZETTE = ("Income-tax Act, 2025 (No. 30 of 2025), Gazette of India, 21 August 2025", GAZETTE)
SRC_FAQ = ("Income Tax Department: Objective and scope of the new Act, FAQs",
           "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/objective-and-scope-new-act-faq")
SRC_AIS = ("Income Tax Department: e-filing portal, AIS and Form 26AS",
           "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns")


def _pct(r):
    return f"{r * 100:g}%"


def _slab_words():
    """New-regime slabs as words, from static/tax.js: "nil up to ₹4 lakh, then 5% more for each ₹4 lakh, up to 30%
    above ₹24 lakh". Falls back to a plain list if the steps are ever uneven."""
    s = F.slabs
    steps = {(b - a) for a, b, _ in s[1:-1]}
    rates = [r for _, _, r in s]
    even = len(steps) == 1 and all(abs(rates[i + 1] - rates[i] - rates[1]) < 1e-9 for i in range(1, len(rates) - 1))
    if s[0][2] == 0 and even:
        return (f"nil up to {rupees(s[0][1])}, then {_pct(rates[1])} more for each {rupees(steps.pop())}, "
                f"up to {_pct(rates[-1])} above {rupees(s[-1][0])}")
    return ", ".join(f"{_pct(r)} {('from ' + rupees(a)) if a else 'up to ' + rupees(b)}" for a, b, r in s)


def terms():
    """(term, anchor, other names, definition HTML, links, law). A link is "b:slug" (a break), "t:slug" (a calculator),
    or "p:rel/" (another page), with an optional label after "|". Law is ("brk", slug) for a break's section numbers,
    ("act", section, quote) for a quote from the 2025 Act, ("sec", text) for a section the linked page cites, or None."""
    L, sp = F.L, F.special
    cess = _pct(L["cess"])
    ltcg, stcg = _pct(sp["ltcg112a"]), _pct(sp["stcg111a"])
    cii_first, cii_last = cii()[0], cii()[-1]
    return [
        ("Advance tax", "advance-tax", ["advance tax instalments", "234B", "234C"],
         "Income tax paid during the year, in instalments, instead of all at the end. If you will owe ₹10,000 or more "
         "for the year after TDS, pay 15% by 15 June, 45% by 15 September, 75% by 15 December and all of it by "
         "15 March; with presumptive income, all of it by 15 March. Paying late or short costs interest of 1% a month.",
         ["b:advance-tax", "t:advance-tax-calculator"],
         ("act", "2(4)", "“advance tax” means the advance tax payable as per Chapter XIX-C")),
        ("AIS (Annual Information Statement)", "ais", ["annual information statement", "AIS"],
         "The statement on the e-filing portal that lists the salary, interest, dividends, share sales and TDS the "
         "department knows about. Check it before you file; if an entry is wrong or counted twice, give feedback in "
         "AIS so the source can correct it.",
         ["b:check-ais-and-form-26as", "t:ais-matcher"], None),
        ("Assessment year (AY)", "assessment-year", ["AY", "assessment year", "AY vs FY"],
         "Under the 1961 Act, the year after the financial year in which income was earned, the year it was taxed in: "
         "income of 2025-26 has assessment year 2026-27. The Income-tax Act, 2025 drops the term, so from tax year "
         "2026-27 there is no assessment year. Older years keep their AY label, including when you file or fix "
         "their returns now.",
         ["t:tax-year-converter", "t:return-routes-2025-26|Your 2025-26 return options"], None),
        ("Belated return", "belated-return", ["late return", "263(4) (old 139(4))", "late filing fee", "428 (old 234F)"],
         "A return filed after the due date, in the window the law allows for late returns, with a late fee "
         "(₹1,000 if income is up to ₹5 lakh, ₹5,000 above that; none if you weren’t required to file) and interest on any tax unpaid. File late and you "
         "lose some choices, such as the old regime if you have no business income, and carrying forward most losses.",
         ["b:belated-return-2025-26", "t:late-filing-fee-calculator", "b:file-on-time-to-keep-old-regime"], None),
        ("Long-term capital gain (LTCG)", "ltcg", ["LTCG", "long term capital gain", "long-term capital asset", "198 (old 112A)"],
         "A gain on selling an asset held longer than its holding period: more than 12 months for listed shares and "
         "equity funds, more than 24 months for land, buildings, physical gold and unlisted shares. Long-term gains "
         f"are taxed at {ltcg}, and on listed shares and equity funds the first {rupees(L['ltcgExempt'])} of them in "
         "a year is tax-free.",
         ["b:long-term-holding-periods", "t:capital-gain-type-finder", "t:share-capital-gains-calculator"],
         ("act", "2(68)", "“long-term capital gain” means capital gains arising from the transfer of a long-term "
                          "capital asset")),
        ("Carry forward of losses", "carry-forward", ["carry forward", "carried forward loss", "loss carry forward"],
         "A loss you can’t set off this year is carried to later years and set off against the same kind of income: "
         "house-property loss against house-property income, a capital loss against capital gains. It can be carried "
         "for up to eight tax years, but only if you report it in a return filed on time.",
         ["b:carry-forward-losses", "t:loss-carry-forward-register"],
         ("act", "110(2)", "No loss shall be carried forward under this section for more than eight tax years "
                           "immediately succeeding the tax year for which the loss was first computed")),
        ("Cess", "cess", ["health and education cess", "4% cess"],
         f"Health and education cess: {cess} added to the tax and surcharge. It is worked out after the rebate, so "
         "if the rebate clears your tax there is no cess either.",
         ["t:income-tax-slab-calculator", "t:income-tax-calculator"], None),
        ("Clubbing of income", "clubbing", ["clubbing", "section 64", "minor child income"],
         "Adding someone else’s income to yours so it is taxed as yours: for example, income from money you gift your "
         "spouse, or most income of a minor child. A genuine loan at interest, or your spouse’s own savings, is not "
         "clubbed.",
         ["b:avoid-clubbing-with-your-spouse", "t:child-income-clubbing-calculator"],
         ("brk", "avoid-clubbing-with-your-spouse")),
        ("Cost Inflation Index (CII)", "cost-inflation-index", ["CII", "cost inflation index", "indexed cost"],
         f"The index the CBDT notifies each July for indexation: {cii_first[1]} for {cii_first[0]}, {cii_last[1]} "
         f"for {cii_last[0]}. Your cost is multiplied by the index for the year of sale and divided by the index for "
         "the year you bought.",
         ["t:property-capital-gains-calculator", "t:inflation-calculator"], None),
        ("Deduction", "deduction", ["deductions", "chapter VI-A", "80C", "80D"],
         "An amount taken off your income before tax is worked out, such as section 80C (now 123) for investments "
         "or 80D (now 126) for health insurance. Most are in the old regime only; the new regime keeps a few, such as "
         "the standard deduction and your employer’s NPS contribution.",
         ["t:deduction-checker", "p:sections/|Old to new section finder"], None),
        ("E-verification", "e-verification", ["e-verify", "verify return", "ITR-V"],
         "Confirming the return you filed, with an Aadhaar OTP, net banking or another way the portal offers. Do it "
         "within 30 days of filing, or the return is treated as not filed.",
         ["t:itr-filing-guide", "b:belated-return-2025-26"], None),
        ("Exempt income", "exempt-income", ["exemption", "tax-free income", "exempt"],
         "Income that the Act leaves out of total income, so no tax is due on it, such as the exempt part of HRA, "
         "or gratuity within its limit. An exemption is different from a deduction, which is taken off income that "
         "is counted.",
         ["t:income-heads-finder", "b:hra-exemption", "b:gratuity"], None),
        ("Financial year (FY)", "financial-year", ["FY", "financial year", "previous year"],
         "The year from 1 April to 31 March. Under the 1961 Act the year in which income was earned was the "
         "“previous year”; under the 2025 Act it is the tax year.",
         ["t:tax-year-converter"], None),
        ("Form 16 (now Form 130)", "form-130", ["Form 16", "Form 130", "salary TDS certificate"],
         "The certificate your employer gives you of the salary paid and the tax deducted from it. For 2025-26 it is "
         "Form 16; from tax year 2026-27 it is called Form 130.",
         ["t:form-16-reader", "b:standard-deduction"], None),
        ("Form 26AS (Form 168)", "form-26as", ["26AS", "Form 168", "annual tax statement", "tax credit statement"],
         "Your annual tax statement: the TDS and TCS deposited against your PAN, and taxes you paid. Claim the TDS "
         "that appears there. From tax year 2026-27 it is Form 168; some portal pages still say Form 26AS.",
         ["b:check-ais-and-form-26as", "t:tds-reconciliation"], None),
        ("Form 121 (old Form 15G and 15H)", "form-121", ["15G", "15H", "Form 15G", "Form 15H", "Form 121"],
         "The declaration that stops TDS on your interest, dividends and similar income when your tax for the year "
         "will be nil. Since April 2026 it is Form 121, which replaced Forms 15G and 15H.",
         ["b:form-15g-15h", "t:form-15g-15h-checker"], ("brk", "form-15g-15h")),
        ("Gross total income", "gross-total-income", ["GTI", "gross total income"],
         "Your income from all five heads added up, after losses are set off, before the deductions. Your total "
         "deductions can’t be more than it.",
         ["t:income-heads-finder", "t:income-tax-calculator"],
         ("act", "122(10)", "the expression “gross total income” means the total income computed as per the "
                            "provisions of this Act, before making deduction under this Chapter")),
        ("Heads of income", "heads-of-income", ["five heads", "income heads", "income from other sources"],
         "Income tax sorts every rupee you earn into one of five heads, works each out on its own, then adds them up.",
         ["t:income-heads-finder"],
         ("act", "13", "(a) Salaries; (b) Income from house property; (c) Profits and gains of business or "
                       "profession; (d) Capital gains; and (e) Income from other sources")),
        ("HUF (Hindu undivided family)", "huf", ["HUF", "hindu undivided family"],
         "A Hindu undivided family is a taxpayer of its own: it files its own return with its own slabs and, in the "
         "old regime, its own 80C and 80D (now sections 123 and 126), so income from family property or gifts to the HUF is taxed apart from yours.",
         ["b:huf-as-a-separate-taxpayer", "t:huf-tax-calculator"],
         ("act", "2(77)", "“person” includes— (a) an individual; (b) a Hindu undivided family; …")),
        ("Indexation", "indexation", ["indexation benefit", "indexed cost of acquisition", "with indexation"],
         "Raising what you paid for an asset by the Cost Inflation Index, so only the gain above inflation is taxed. "
         f"Since 23 July 2024 most long-term gains are taxed at {ltcg} without it; a resident selling land or a "
         f"building bought before that date pays the lower of {ltcg} without indexation and "
         f"{_pct(sp['ltcg112idx'])} with it.",
         ["b:indexation-choice-on-property", "t:property-capital-gains-calculator"],
         ("brk", "indexation-choice-on-property")),
        ("Intimation under 143(1)", "intimation-143-1", ["270(1) (old 143(1))", "intimation", "processing of return"],
         "The message the department sends once it has processed your return, comparing your figures with its own. "
         "It shows a refund, a demand or no change; any difference has a reason and a fix.",
         ["t:intimation-143-1-checker", "t:notice-explainer"], None),
        ("Interest under 234A, 234B and 234C", "interest-234", ["234A", "234B", "234C", "interest on tax"],
         "Three kinds of interest, each 1% a month: on tax unpaid after the return’s due date, on the shortfall from "
         "1 April if you paid less than 90% of your tax as advance tax, and for advance tax instalments you missed.",
         ["t:interest-234-calculator", "b:pay-self-assessment-tax-before-filing"],
         ("sec", "sections 423, 424 and 425 of the Income-tax Act, 2025 (234A, 234B and 234C of the 1961 Act)")),
        ("ITR form", "itr-form", ["ITR-1", "ITR-2", "ITR-3", "ITR-4", "Sahaj", "Sugam", "which ITR"],
         "The return form you file: ITR-1, 2, 3 or 4 for most individuals, depending on where you live for tax and "
         "what income you had.",
         ["t:which-itr-form", "t:itr-filing-guide"], None),
        ("Marginal relief", "marginal-relief", ["marginal relief 87A", "surcharge relief"],
         f"In the new regime, if your taxable income is just over {rupees(F.rebate_upto)}, your tax can’t be more than "
         f"the amount by which you cross {rupees(F.rebate_upto)}. Surcharge has the same kind of relief, so crossing "
         "a surcharge line never costs more than the extra income.",
         ["b:marginal-relief-12-lakh", "t:marginal-relief-calculator"], ("brk", "marginal-relief-12-lakh")),
        ("New regime", "new-regime", ["new tax regime", "115BAC", "default regime"],
         f"The default way to work out tax, with lower slabs and few deductions: {_slab_words()}, the same for every "
         f"age. It keeps the {rupees(L['stdNew'])} standard deduction on salary and a rebate so residents pay nothing "
         f"up to {rupees(F.rebate_upto)} of taxable income.",
         ["b:choose-the-cheaper-regime", "p:old-vs-new/|Old vs new regime calculator"],
         ("brk", "choose-the-cheaper-regime")),
        ("Non-resident (NRI)", "non-resident", ["NRI", "non resident", "non-resident Indian"],
         "A person who is not resident in India for the tax year. India taxes a non-resident only on income received "
         "in India, or that accrues or arises in India.",
         ["t:residential-status-calculator", "t:nre-nro-calculator"],
         ("act", "2(72)", "“non-resident” means a person who is not a “resident”")),
        ("Old regime", "old-regime", ["old tax regime", "opt out of new regime"],
         "The older slabs, with the deductions and exemptions such as 80C, 80D, HRA and home-loan interest, and a "
         f"{rupees(L['stdOld'])} standard deduction on salary. If you have no business income you can pick it each "
         "year, but only in a return filed by the due date.",
         ["b:file-on-time-to-keep-old-regime", "p:old-vs-new/|Old vs new regime calculator"],
         ("brk", "file-on-time-to-keep-old-regime")),
        ("PAN (Permanent Account Number)", "pan", ["PAN", "permanent account number", "inoperative PAN"],
         "The number the department identifies you by, quoted on your return and to anyone who deducts tax from you. "
         "With no PAN, or an inoperative one not linked to Aadhaar, TDS is often deducted at a higher rate.",
         ["t:pan-aadhaar-link-guide", "t:tds-rate-finder"],
         ("sec", "section 262 (Permanent Account Number) and section 397 (higher rate without one) of the "
                 "Income-tax Act, 2025")),
        ("Perquisite (perk)", "perquisite", ["perk", "perks", "perquisites", "17(2)"],
         "A benefit your employer gives you in kind rather than in cash, such as a car, a home or a loan at low "
         "interest. Its value is worked out under the Rules and taxed as salary.",
         ["t:employer-perks-tax-checker", "t:company-car-perquisite-calculator"], None),
        ("Presumptive taxation", "presumptive-taxation", ["44AD", "44ADA", "44AE", "presumptive income"],
         "A small business or professional can declare profit as a set share of turnover or receipts, under 44AD, "
         "44ADA or 44AE (now section 58), instead of working it out from full accounts. All of the year’s advance "
         "tax is then due in one go by 15 March.",
         ["t:presumptive-tax-calculator", "t:freelancer-tax-calculator"],
         ("sec", "section 58 of the Income-tax Act, 2025 (44AD, 44ADA and 44AE of the 1961 Act)")),
        ("Rebate (87A, now section 156)", "rebate", ["87A", "rebate 87A", "section 156", "tax-free up to 12 lakh"],
         f"A cut in the tax itself for resident individuals. In the new regime it covers up to {rupees(F.rebate_max)}, "
         f"so taxable income up to {rupees(F.rebate_upto)} pays nothing; in the old regime it is up to "
         f"{rupees(F.old_rebate)} for income up to {rupees(L['rebateOld'])}. It doesn’t cover tax on capital gains "
         "at special rates.",
         ["b:rebate-87a-new-regime", "b:rebate-87a-old-regime"], ("brk", "rebate-87a-new-regime")),
        ("Resident", "resident", ["resident individual", "182 days", "residential status"],
         "For an individual, someone in India for 182 days or more in the tax year, or 60 days or more in it and 365 "
         "days or more in the four years before; some citizens and visitors have longer periods. Your residential "
         "status decides which income India taxes.",
         ["t:residential-status-calculator", "t:india-days-tracker"],
         ("act", "6(2)(a)", "is in India for a total period of one hundred and eighty-two days or more in that tax "
                            "year")),
        ("Resident but not ordinarily resident (RNOR)", "rnor", ["RNOR", "not ordinarily resident", "NOR"],
         "A resident who has mostly lived abroad in recent years. For usually two, sometimes three, years after "
         "moving back, income earned abroad, such as foreign interest, rent or gains, stays out of Indian tax.",
         ["b:rnor-status-on-return", "t:rnor-calculator"], ("brk", "rnor-status-on-return")),
        ("Revised return", "revised-return", ["revise ITR", "139(5)", "correct a return"],
         "A return filed again to correct a mistake or a missed claim in one you already filed. It replaces the "
         "original, and must be e-verified within 30 days like any return.",
         ["b:revised-return-2025-26", "t:revised-return-checker"], None),
        ("Self-assessment tax", "self-assessment-tax", ["self assessment tax", "140A", "challan 280"],
         "The balance of tax you pay yourself before filing, after TDS, TCS and advance tax, with any interest. Pay "
         "it through e-Pay Tax and enter the challan in your return.",
         ["b:pay-self-assessment-tax-before-filing", "t:interest-234-calculator"],
         ("brk", "pay-self-assessment-tax-before-filing")),
        ("Senior citizen", "senior-citizen", ["senior", "super senior citizen", "80 years"],
         "For tax, a resident aged 60 or more at any time in the tax year. In the old regime seniors have a higher "
         "tax-free limit, higher at 80 again; the new regime’s slabs are the same for every age.",
         ["b:higher-basic-exemption-for-seniors", "t:senior-citizen-tax-calculator"],
         ("act", "2(100)", "“senior citizen” means an individual resident in India who is of the age of sixty years "
                           "or more at any time during the relevant tax year")),
        ("Set-off of losses", "set-off", ["set off", "set-off", "loss set off", "inter-head"],
         "Using a loss to reduce other income of the same year. A business loss can’t be set off against salary, a "
         f"house-property loss only up to {rupees(L['hpLoss'])} against other heads (and only in the old regime), and a capital "
         "loss only against capital gains, a long-term loss only against long-term gains.",
         ["b:house-property-loss-against-salary", "b:carry-forward-losses"],
         ("act", "109(2)", "the loss under the head “Capital gains” shall not be set off against income under any "
                           "other head")),
        ("Short-term capital gain (STCG)", "stcg", ["STCG", "short term capital gain", "196 (old 111A)"],
         "A gain on an asset sold within its holding period. On listed shares and equity funds held 12 months or "
         f"less it is taxed at {stcg}; on most other assets it is added to your income and taxed at your slab rate.",
         ["b:long-term-holding-periods", "t:capital-gain-type-finder"],
         ("act", "2(101)(a)", "“short-term capital asset” means a capital asset held by an assessee for not more "
                              "than twenty-four months immediately preceding the date of its transfer")),
        ("Standard deduction", "standard-deduction", ["standard deduction", "16(ia)"],
         f"A flat amount off salary or pension: {rupees(L['stdNew'])} in the new regime and {rupees(L['stdOld'])} "
         "in the old, with no bills or proof. Your employer takes it off before working out TDS.",
         ["b:standard-deduction", "t:in-hand-salary-calculator"], ("brk", "standard-deduction")),
        ("Surcharge", "surcharge", ["surcharge rates", "high income surcharge"],
         "Extra tax for high incomes: 10% of the tax above ₹50 lakh of income, 15% above ₹1 crore and 25% above "
         "₹2 crore (37% above ₹5 crore in the old regime), with marginal relief at each line.",
         ["t:income-tax-slab-calculator", "t:income-tax-calculator"], None),
        ("TAN (tax deduction and collection account number)", "tan", ["TAN", "tax deduction account number"],
         "The number a business or person who deducts or collects tax must have, and quote on challans, TDS "
         "statements and certificates.",
         ["t:tds-deductor-ledger", "t:tds-rate-finder"],
         ("act", "397(1)(a)", "Every person deducting or collecting tax shall apply for allotment of a tax deduction "
                              "and collection account number")),
        ("Tax year", "tax-year", ["tax year 2026-27", "previous year", "PY"],
         "The financial year in which you earn the income, 1 April to 31 March. From 1 April 2026 the Income-tax Act, "
         "2025 uses only this, in place of the previous year and the assessment year.",
         ["t:tax-year-converter"],
         ("act", "3(1)", "“tax year” means the twelve months period of the financial year commencing on the 1st April")),
        ("TCS (tax collected at source)", "tcs", ["TCS", "tax collected at source", "TCS on LRS"],
         "Tax added to what you pay when you send money abroad, buy an overseas tour or buy a costly car. It isn’t "
         "extra tax: it is set against your tax for the year, or refunded.",
         ["t:tcs-calculator", "b:tcs-on-foreign-remittances"], ("brk", "tcs-on-foreign-remittances")),
        ("TDS (tax deducted at source)", "tds", ["TDS", "tax deducted at source", "Form 16A", "192", "194"],
         "Tax the payer deducts from a payment to you, such as salary, interest or rent, and deposits against your "
         "PAN. It counts towards your tax for the year: claim it in your return, and get back what was deducted "
         "beyond what you owe.",
         ["t:tds-rate-finder", "b:claim-a-tds-refund"],
         ("sec", "sections 392 (salary) and 393 (other payments) of the Income-tax Act, 2025")),
        ("TIS (Taxpayer Information Summary)", "tis", ["TIS", "taxpayer information summary"],
         "The summary that comes with your AIS, totalling its entries by category, such as salary, interest and "
         "dividends.",
         ["b:check-ais-and-form-26as"], None),
        ("Total income (taxable income)", "total-income", ["taxable income", "net taxable income"],
         "Gross total income minus your deductions: the figure your slab rates, the rebate and the surcharge lines "
         "apply to.",
         ["t:income-tax-calculator", "t:income-tax-slab-calculator"],
         ("act", "2(108)", "“total income” means the total amount of income referred to in section 5, computed in "
                           "the manner as laid down in this Act")),
        ("Updated return (ITR-U)", "updated-return", ["ITR-U", "updated return", "139(8A)"],
         "A return to declare income you left out of an earlier one, up to four years after the end of the old "
         "assessment year, paying 25% to 70% extra on the tax and interest. From 2026-27 it can also cut a loss you "
         "claimed.",
         ["b:updated-return", "t:updated-return-calculator"], ("brk", "updated-return")),
    ]


CSS = (".gl-az{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0 20px;padding:0;list-style:none}"
       ".gl-az a,.gl-az span{display:inline-flex;align-items:center;justify-content:center;min-width:40px;min-height:40px;"
       "border:1px solid var(--rule);font-weight:700;text-decoration:none;color:var(--ink)}"
       ".gl-az span{color:var(--muted);border-color:var(--hair)}"
       ".gl-sec{margin-top:24px}.gl-sec h2{border-bottom:2px solid var(--ink);padding-bottom:4px}"
       ".gl-l{margin:0}.gl-t{padding:14px 0;border-bottom:1px solid var(--hair);scroll-margin-top:70px}"
       ".gl-t dt{font-weight:700;font-size:1.1em}.gl-t dt a.gl-perm{margin-left:8px;color:var(--muted);text-decoration:none;font-weight:400}"
       ".gl-t dd{margin:6px 0 0}.gl-aka{color:var(--muted);font-size:.9em}"
       ".gl-law,.gl-go{font-size:.92em;margin-top:6px}.gl-go a{margin-right:12px}")


def _link(ui, spec):
    """(href, label) for "b:slug", "t:slug" or "p:rel/", checked against what the build knows."""
    spec, _, label = spec.partition("|")
    kind, key = spec.split(":", 1)
    if kind == "b":
        b = ui.BYSLUG.get(key)
        assert b, f"glossary: no break {key}"
        return b["url"], label or b["name"]
    if kind == "t":
        names = {t["slug"]: t["name"] for t in ui.TOOLS}
        assert key in names or (key in ui.HUB_SLUGS and label), f"glossary: no calculator {key}"
        return f"{ui.BASE}{key}/", label or names[key]
    assert kind == "p" and label, f"glossary: bad link {spec}"
    return f"{ui.BASE}{key}", label


def _law(ui, law):
    E = ui.E
    if not law:
        return ""
    if law[0] == "brk":
        b = ui.BYSLUG[law[1]]
        if b["new"]:
            txt = f"Section {E(b['new'])} of the Income-tax Act, 2025 ({E(b['old'])} in the 1961 Act)."
        else:
            txt = f"Section {E(b['old'])} of the 1961 Act; the 2025 number is on the linked page."
        return f'<p class="gl-law"><b>Law.</b> {txt}</p>'
    if law[0] == "sec":
        return f'<p class="gl-law"><b>Law.</b> {E(law[1][0].upper() + law[1][1:])}.</p>'
    return (f'<p class="gl-law"><b>The Act, section {E(law[1])}:</b> <q>{E(law[2])}</q> '
            f'(<a href="{GAZETTE}" rel="noopener">Income-tax Act, 2025</a>)</p>')


def _plain(html_text):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html_text)).strip()


def _curly(s):
    return re.sub(r"(?<=\w)'|'(?=\w)", "’", s)


def pages(ui):
    E = ui.E
    url = f"{ui.SITE}/{REL}"
    T = sorted(terms(), key=lambda t: t[0].lower())
    ids = [t[1] for t in T]
    assert len(ids) == len(set(ids)), "glossary: two terms share an anchor"
    by_letter = {}
    for t in T:
        by_letter.setdefault(t[0][0].upper(), []).append(t)
    az = "".join((f'<li><a href="#letter-{c.lower()}" aria-label="Terms starting with {c}">{c}</a></li>' if c in by_letter
                  else f'<li><span aria-hidden="true">{c}</span></li>') for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    secs, defined = [], []
    for c, group in by_letter.items():
        items = []
        for term, aid, aka, text, links, law in group:
            assert links, f"glossary: {term} has no link"
            go = " ".join(f'<a class="lnk" href="{E(h)}">{E(lbl)}</a>' for h, lbl in (_link(ui, s) for s in links))
            akas = f'<p class="gl-aka">Also: {E(", ".join(aka))}</p>' if aka else ""
            items.append(f'<div class="gl-t" id="{aid}"><dt>{E(term)}<a class="gl-perm" href="#{aid}" '
                         f'aria-label="Link to {E(term)}">#</a></dt><dd><p>{text}</p>{_law(ui, law)}{akas}'
                         f'<p class="gl-go"><b>Read:</b> {go}</p></dd></div>')
            defined.append({"@type": "DefinedTerm", "@id": f"{url}#{aid}", "name": term, "url": f"{url}#{aid}",
                            "description": _curly(_plain(text)), "alternateName": aka,
                            "inDefinedTermSet": f"{url}#terms"})
        secs.append(f'<section class="gl-sec" id="letter-{c.lower()}" aria-labelledby="gl-h-{c.lower()}">'
                    f'<h2 id="gl-h-{c.lower()}">{c}</h2><dl class="gl-l">{"".join(items)}</dl></section>')
    srcs = "".join(f'<li><a href="{E(u)}" rel="noopener">{E(n)}</a></li>' for n, u in (SRC_GAZETTE, SRC_FAQ, SRC_AIS))
    body = f"""<article class="bp">{ui.crumb((None, "Tax glossary"))}
<h1>Tax glossary: income-tax words in plain language</h1>
<p class="lede">{len(T)} words you meet on this site, on the e-filing portal and in your return, each in a sentence or three, with the page that explains it. Where the Income-tax Act, 2025 defines a word, its definition is quoted with the section. Figures are for tax year {E(ui.TAX_YEAR)}.</p>
<nav aria-label="Glossary A to Z"><ul class="gl-az">{az}</ul></nav>
{"".join(secs)}
<h2 id="gl-sources">Sources</h2>
<p>Definitions restate the linked pages, which list their own official sources, or quote the Act. Old section numbers are given where people still search for them; the <a href="{ui.BASE}sections/">section finder</a> has the rest.</p>
<ul class="bullets">{srcs}</ul>
<p class="hint">Checked {E(VERIFIED)}. Information, not advice: check with a chartered accountant before you act.</p>
</article>"""
    ld = {"@type": "DefinedTermSet", "@id": f"{url}#terms", "name": "TaxBachat tax glossary", "url": url,
          "inLanguage": "en-IN", "hasDefinedTerm": defined}
    return [dict(rel=REL, title="Income tax glossary: AY, TDS, 26AS, ITR-U and more | TaxBachat",
                 desc=f"{len(T)} Indian income-tax terms in plain language: tax year and assessment year, old and new "
                      "regime, rebate, TDS, Form 26AS, ITR-U and more, each linked.",
                 body=body, css=CSS, ld=ld, modified=VERIFIED)]



def tools(ui):
    return []  # no calculator: the glossary is a page (pages() above)
