"""Tax on money whose source can't be shown (unexplained credits, investments, assets and spending, sections 102 to 106 of
the Income-tax Act, 2025): the special rate under section 195, the 25% surcharge, cess, and the penalty that may follow.
Script: static/t/unexplained-cash-tax.js. See _src/TOOLS.md.

Rates (RULE, read by the script through TB.T.data(); cess comes from TB.tax.L.cess):
  rate 30%   section 195(1)(i) as amended by section 55 of the Finance Act, 2026: "for the figures and symbol “60%”,
             the figures and symbol “30%” shall be substituted" (Finance Bill, 2026, clause 46: from 1 April 2026,
             tax year 2026-27 onwards).
  sur 25%    Finance Act, 2026, section 3(4)(b), Table Sl. No. 8: "195(1)(i). Any assessee. 25%." (p. 18).
  pen 200%   section 439(10) of the 2025 Act (p. 455): "the penalty referred to in sub-section (1) shall be 200% of the
             tax payable on under-reported income"; section 98 of the Finance Act, 2026 adds to the misreporting cases
             in section 439(11): "(g) income referred to in section 195(1)(b)." (Finance Bill clause 84).
  imm 120%   section 440(1)(c) as substituted by section 99 of the Finance Act, 2026: "additional income-tax amounting to
             120% of the amount of tax payable on under-reported income ... in lieu of such penalty" (clause 85).
Section 443 (the 10% penalty on this income) is omitted by section 100 of the Finance Act, 2026 (clause 86)."""

VERIFIED = "2026-12-25"

RULE = dict(rate=0.30, sur=0.25, pen=2.0, imm=1.2)

ACT_URL = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA_URL = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"
BILL_URL = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Finance_Bill.pdf"
SOURCES = [
    ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): sections 102 and 103, unexplained credits and investments "
     "(p. 146); sections 104 to 107, unexplained assets and spending, and their charge under section 195 (p. 147); "
     "section 195, tax on this income (p. 220); section 156(3), the new-regime rebate is limited to tax at slab rates "
     "(p. 186); section 439(10) and (11), the 200% penalty for misreporting (p. 455)", ACT_URL),
    ("Finance Act, 2026 (Gazette of India, 30 March 2026): section 55, the section 195 rate cut from 60% to 30%; "
     "section 3(4)(b), Table Sl. No. 8, the 25% surcharge on tax under section 195(1)(i) (p. 18); section 98, "
     "section 195(1)(b) income added to the misreporting cases in section 439(11); section 99, the 120% route in "
     "section 440; section 100, section 443 omitted", FA_URL),
    ("Finance Bill, 2026, Memorandum: clauses 46, 84, 85 and 86 (in force from 1 April 2026, tax year 2026-27)", BILL_URL),
]

KINDS = [
    ("dep", "Cash or a deposit in my account"),
    ("inv", "An investment (shares, property, a deposit)"),
    ("asset", "Jewellery, gold, cash in hand or another valuable"),
    ("spend", "Money I spent"),
    ("credit", "An entry in my business books"),
]


def tools(ui):
    fld, seg, sel, fs = ui.fld, ui.seg, ui.sel, ui.fs
    form = (
        fs("The amount",
           fld("amt", "Amount you can’t show a source for", "₹ the department is asking about, or the part of it you can’t explain", "5,00,000")
           + sel("kind", "What it is", KINDS, small="Only changes which section is named; the tax is the same.", pick="dep"))
        + fs("Your return",
             seg("rep", "Did you show it as income in your return?",
                 [("no", "No, it was added by the officer"), ("yes", "Yes, I reported it")],
                 small="Reported in your own return is section 195(1)(a). Added in an assessment is section 195(1)(b), and a penalty can follow.",
                 pick=0))
    )
    how = ui.steps([
        ("When the law treats money as unexplained",
         "If you can’t explain the nature and source of a credit, an investment, an asset (money, bullion, jewellery, a virtual "
         "digital asset or another valuable) or spending, or the Assessing Officer is not satisfied with the explanation, the "
         "amount is treated as your income for that year (sections 102 to 105 of the Income-tax Act, 2025; the old 68 to 69C)."),
        ("The special rate", "Section 107 sends this income to section 195 (the old 115BBE). It is taxed at a flat 30% from tax "
         "year 2026-27: the Finance Act, 2026 cut the rate from 60%. No deduction, allowance or set-off of a loss is allowed "
         "against it (section 195(2)), and the basic exemption limit does not apply to it."),
        ("Surcharge and cess", "A 25% surcharge is added to that tax whatever your income (Finance Act, 2026, section 3(4)(b), "
         "Table Sl. No. 8), then 4% health and education cess on tax and surcharge. Together that is 39% of the amount."),
        ("Penalty if it was not reported", "If the income was not in your return and is added in an assessment (section 195(1)(b)), "
         "it is now a case of misreporting under section 439(11)(g), and the penalty is 200% of the tax on it (section 439(10)). "
         "Section 440, as amended, lets you ask for that penalty to be waived if you pay the tax and interest in time, pay additional "
         "income-tax of 120% of that tax instead, and file no appeal."),
    ])
    return [dict(
        slug="unexplained-cash-tax-calculator",
        group="filing", also=["money"], order=46,
        name="Tax on unexplained cash, deposits and assets",
        blurb="Money you can’t show a source for: the 30% tax, the 25% surcharge and cess, the penalty that can follow, and why the source matters.",
        desc="Tax on unexplained cash, deposits and assets with no source you can show: 30% tax, 25% surcharge and "
             "cess, the penalty that can follow, why the source matters.",
        keywords=["unexplained cash", "unexplained money", "cash deposit notice", "unexplained investment", "unexplained jewellery",
                  "115bbe", "section 68", "69a", "195", "section 102", "cash deposit demonetisation", "source of funds",
                  "misreporting penalty", "200% penalty", "black money"],
        h1="Tax on unexplained cash, deposits and assets",
        lede="If the department asks about a cash deposit, an investment, jewellery or other money and the source can’t be shown, the amount "
             "is taxed at a special rate. Enter the amount to see the tax, the surcharge and cess, and the penalty that may apply.",
        form=form,
        script="t/unexplained-cash-tax.js",
        data=dict(rule=RULE),
        example={"amt": "500000", "rep": "no"},
        empty="Enter the amount to see the tax.",
        next=[("penalty-and-waiver-calculator", "The penalty and the waiver route"),
              ("gold-at-home-checker", "How much gold can I keep at home? Papers to keep", "en"),  # round-91
              ("appeal-deadline-and-fee-calculator", "Last date and fee to appeal")],
        out_title="Tax on this amount, tax year 2026-27",
        assume="The whole amount is treated as unexplained income of tax year 2026-27 or later. Tax at 30% with a 25% surcharge and 4% cess. "
               "The penalty is worked out on that tax, surcharge and cess included; the order decides the real base. Interest is not worked out.",
        sections=[
            ("How this is worked out", how),
            ("Why showing the source matters", ui.bullets([
                "These sections apply only when the source is not explained, or the explanation is not accepted. If you can show where the "
                "money came from (salary, savings from earlier years, a loan, a sale, a gift from a relative), it is taxed, if at all, under "
                "the normal rules instead.",
                "Useful records: bank statements, the return and AIS of the year the money was earned, sale deeds, loan papers, gift letters, "
                "jewellery bills or a family settlement. For a loan or credit, the lender may also have to explain their source (section 102(2)).",
                f"A gift from a relative is not taxed; from others it is above a limit: see the {ui.tool('gift-tax-calculator', 'gift tax calculator')}. "
                f"Cash limits are in the {ui.tool('cash-rules-checker', 'cash rules checker')}.",
                "If you left income out of a return, the law lets you file an updated return within time limits and pay extra tax: see the "
                f"{ui.tool('updated-return-calculator', 'updated return calculator')}. Income on which that extra tax is paid after a notice under "
                "section 280 is not the basis of a penalty (section 439(13A), added by the Finance Act, 2026).",
                f"Answer every notice by its due date. The {ui.tool('notice-explainer', 'notice explainer')} says what each notice means.",
                "This is sensitive and depends on the facts. A chartered accountant or tax lawyer can look at your records and the notice before you reply.",
            ])),
            ("Questions", ui.faq([
                ("What is the rate on unexplained money now?", "30% under section 195 of the Income-tax Act, 2025, plus a 25% surcharge and "
                 "4% cess: about 39% of the amount. The Finance Act, 2026 cut the rate from 60% from tax year 2026-27."),
                ("The notice is about 2025-26 or an earlier year. Do these figures apply?", "No. Those years stay under the 1961 Act, even if the "
                 "notice comes now (section 536(2)). Its section 115BBE (now 195) taxed this income at 60% before surcharge and cess, so the "
                 "tax is much higher than shown here. Get advice before you reply."),
                ("Is the penalty different if I reported it myself?", "Yes. Income you reported in your return falls under section 195(1)(a): "
                 "the tax still applies, but the misreporting penalty is for income the officer adds (section 195(1)(b)). Section 443, "
                 "which had a 10% penalty on this income, was removed by the Finance Act, 2026."),
                ("Does the basic exemption or the rebate help?", "No. No deduction or set-off is allowed against it (section 195(2)). The "
                 "new-regime rebate is limited to tax at the slab rates (section 156(3)), so this page does not reduce the tax for it."),
                ("Can the penalty be avoided?", "Section 440 lets you ask for the penalty to be waived and for immunity from prosecution if you "
                 "pay the tax and interest by the demand date, pay additional income-tax of 120% of the tax on the income instead of the "
                 "penalty, and do not appeal. Whether that is better than an appeal depends on your facts: ask a tax professional."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=SOURCES,
        verified=VERIFIED,
    )]
