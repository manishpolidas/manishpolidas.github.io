"""Company loan to shareholder checker: is a loan or advance from your private company, or a payment it makes for you,
taxed as a dividend in your hands (deemed dividend, section 2(40)(e) of the Income-tax Act, 2025, the old 2(22)(e))?
English only (owner, 26 Dec 2026). Script: static/t/company-loan.js (tax through TB.prop.extra, static/t/prop-lib.js).
Tests: tests/company_loan_shareholder.json.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 2(40)(e) (Gazette page 11): "dividend" includes "any payment by a company, not being a company in which the
    public are substantially interested, of any sum (whether as representing a part of the assets of the company or
    otherwise),–– (i) as an advance or loan to a shareholder, being a person who is the beneficial owner of shares (not
    being shares entitled to a fixed rate of dividend, with or without a right to participate in profits) holding not less
    than 10% of the voting power; or (ii) as an advance or loan to any concern in which such shareholder is a member or a
    partner and in which he has a substantial interest (herein referred to as the said concern); or (iii) made on behalf,
    or for the individual benefit, of any such shareholder, to the extent to which the company in either case possesses
    accumulated profits".
  - "but does not include—" (page 11): "(ii) any advance or loan made to a shareholder or the said concern by a company in
    the ordinary course of its business, where the lending of money is a substantial part of the business of the
    company"; "(iii) any dividend paid by a company which is set off by the company against the whole or any part of any
    sum previously paid by it and treated as a dividend within the meaning of sub-clause (e), to the extent to which it is
    so set off".
  - Explanation (page 12): "(A) 'accumulated profits' for the purposes of–– (I) sub-clauses (a), (b), (d) and (e), shall
    include all profits of the company up to the date of distribution or payment"; "(C) 'concern' means a Hindu
    undivided family or a firm or an association of persons or a body of individuals or a company"; "(D) a person shall
    be deemed to have a substantial interest in a concern, other than a company, if he is, at any time during the tax
    year, beneficially entitled to not less than 20% of the income of such concern".
  - section 2(79) (page 18): "person who has a substantial interest in the company" ... "carrying not less than 20% of the
    voting power" (used here for a concern that is a company).
  - section 2(29) (pages 7 to 8): "company in which the public are substantially interested" (Government companies,
    section 8 companies, listed non-private companies and the others listed there).
  - section 7(2)(a) (page 27): a dividend "within the meaning of section 2(40)(a) to (f)" is income of the tax year in
    which it is "declared, distributed or paid"; Finance Act, 2026, section 36 changes "(f)" to "(e)".
  - section 92(2)(a) (page 138): "any dividend" is chargeable under "Income from other sources"; section 93(2)(b)
    (page 142): for dividend income the only deduction is interest, up to 20% of it.
  - section 393(1) Table Sl. No. 7 (page 402): TDS on "Any dividend ... declared" by a domestic company.
  - Finance Act, 2026 (egazette 271439), section 35(b): in clause (40) sub-clause (f) (buy-back) is omitted and exclusion
    (v) (loans between group entities through an IFSC Finance Company or Finance Unit) is substituted; sub-clause (e) and
    exclusions (ii) and (iii) are not changed.
Not confirmed, hedged on the page: (a) whose hands a loan to a concern is taxed in (Act text is silent; the page shows it
as the shareholder's income, the view of court rulings under the old 2(22)(e)); (b) trade advances and business
dealings being outside "advance or loan" (court rulings, not the Act's words); (c) accumulated profits reduced by
earlier deemed dividends (court rulings); (d) whether section 393(1) Table Sl. No. 7 TDS applies to a deemed dividend
(its words are "declared"); (e) the voting-power test read at the date of the loan; (f) non-residents: a special
dividend rate or a tax treaty may apply instead of slab rates.
"""

VERIFIED = "2026-12-26"
SLUG = "company-loan-to-shareholder-checker"

# The Act's thresholds (section 2(40)(e)(i), Explanation (D) and section 2(79)); not Budget figures.
VOTE_MIN = 10
SUB_INT = 20

ACT = ("Income-tax Act, 2025: section 2(40)(e) and exclusions (ii) and (iii), Gazette page 11; Explanation (A), (C), (D), "
       "page 12; 2(29), pages 7 to 8; 2(79), page 18; 7(2)(a), page 27; 92(2)(a), page 138; 93(2), page 142; 393(1) "
       "Table Sl. No. 7, page 402",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 35(b): clause (40) of section 2, sub-clause (f) omitted and exclusion (v) substituted; "
      "sub-clause (e) not changed. Section 36: section 7(2)(a) now reads 2(40)(a) to (e)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".cls .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"


def tools(ui):
    from tools.property import _person
    fs, seg, fld, chk = ui.fs, ui.seg, ui.fld, ui.chk
    form = ('<div class="cls">'
            + fs("The company",
                 seg("co", "What kind of company lent the money",
                     [("pvt", "A private company or another closely held company"),
                      ("pub", "A listed company, a Government company or a section 8 company")],
                     "Closely held: not a company in which the public are substantially interested (section 2(29))")
                 + chk("lend", "Lending money is a big part of its business, and this was an ordinary loan of that business",
                       "Like an NBFC lending to customers on the same terms")
                 + fld("acc", "Its accumulated profits up to the date of the loan",
                       "Reserves and retained profits, plus this year’s profit up to that date. Ask the company’s accountant",
                       "20,00,000"))
            + fs("You and the payment",
                 seg("own", "Your shares", [("ben", "I own them"), ("nom", "Held in my name for someone else")],
                     "Count equity shares only: preference shares with a fixed dividend don’t count")
                 + fld("vote", "Your voting power in the company, %", "Your share of the votes, from your equity shares",
                       "25", dec=True)
                 + seg("rec", "Who got the money",
                       [("me", "Me, as a loan or advance"),
                        ("concern", "A firm, HUF, company or other concern I am in"),
                        ("behalf", "Someone else, paid on my behalf or for my benefit")],
                       "For my benefit: the company paid my bills, my credit card or my loan EMI, say")
                 + seg("ctype", "The concern that got the loan", [("co", "A company"), ("oth", "A firm, HUF, AOP or BOI")],
                       "Only if a concern you are in got the money")
                 + fld("cint", "Your share in that concern, %", "A company: your voting power in it. A firm, HUF, AOP or "
                       "BOI: your share of its income", "50", dec=True)
                 + fld("amt", "Amount lent or paid this year", "Tax year 2026-27 (1 April 2026 to 31 March 2027)",
                       "10,00,000"))
            + _person(ui, note="To work out the tax if the payment is a dividend: it is added to your income at slab rates.")
            + "</div>")
    return [dict(
        slug=SLUG,
        group="business", also=["invest"], order=47,
        who=["biz", "inv"],
        name="Is a loan from my company a deemed dividend?",
        blurb="Took a loan from your private company, or did it pay your bills? See if it is taxed as a dividend, how much, "
              "and the tax.",
        keywords=["deemed dividend", "2(22)(e)", "2(40)(e)", "loan from company to director", "loan to shareholder tax",
                  "company loan to director tax", "private company loan shareholder", "advance to shareholder",
                  "accumulated profits", "substantial interest", "10% voting power", "loan to sister concern",
                  "company paid my expenses"],
        h1="Is a loan from my company a deemed dividend?",
        title="Loan from your private company: deemed dividend checker, section 2(40)(e)",
        desc="Borrowed from your private company or had it pay your bills? See if section 2(40)(e) treats it as a "
             "dividend, up to its profits, and the tax at your slab.",
        lede="A private company can’t hand its profits to its owners as a loan to avoid dividend tax. If you hold at least "
             "10% of the votes, a loan or advance to you, to a firm or company you have a big stake in, or a payment made "
             "for your benefit, is treated as a dividend up to the company’s accumulated profits. Answer the questions to "
             "see whether it is, how much, and the extra tax.",
        form=form,
        script="t/company-loan.js",
        scripts=["t/cii.js", "t/prop-lib.js"],
        layout="stack",
        data=dict(voteMin=VOTE_MIN, subInt=SUB_INT),
        css=CSS,
        example={"co": "pvt", "acc": "2000000", "own": "ben", "vote": "25", "rec": "me", "amt": "1000000",
                 "salary": "1800000", "res": "res", "regime": "new"},
        empty="Answer the questions about the company and the loan.",
        out_title="Deemed dividend or not, tax year 2026-27",
        next=[("dividend-tax-calculator", "Tax on dividends you are paid"),
              ("business-structure-tax-comparison", "Firm, LLP or company: which costs less tax?"),
              ("family-loan-note-generator", "Lending within the family? Write a loan note"),
              ("advance-tax-calculator", "Advance tax on the extra income"),
              ("company-liquidation-shareholder-calculator", "Company wound up? Dividend and capital gain", "en")],  # round-65 company-liquidation-shareholder-calculator
        assume="Information, not advice. For an individual shareholder, for a loan or payment made in tax year 2026-27 "
               "(1 April 2026 to 31 March 2027). The voting power, the accumulated profits and the kind of company come "
               "from your answers. Tax is the extra tax the dividend adds to your other income at slab rates, with cess, "
               "from this site’s tax tables.",
        sections=[
            ("The rule", ui.bullets([
                "Section 2(40)(e) of the Income-tax Act, 2025 (the old 2(22)(e)) treats as a dividend any payment by a "
                "company in which the public are not substantially interested: (i) an advance or loan to a shareholder "
                "who beneficially owns shares (not fixed-dividend shares) carrying at least 10% of the voting power; "
                "(ii) an advance or loan to a concern in which that shareholder is a member or partner and has a "
                "substantial interest; (iii) a payment made on behalf of, or for the individual benefit of, that "
                "shareholder.",
                "It is a dividend only “to the extent to which the company ... possesses accumulated profits”, which "
                "include all its profits up to the date of the payment (Explanation (A)).",
                "A concern is an HUF, firm, AOP, BOI or company. You have a substantial interest in a firm, HUF, AOP or "
                "BOI if you are entitled to at least 20% of its income at any time in the year (Explanation (D)); in a "
                "company, if you hold at least 20% of its voting power (section 2(79)).",
                "Not a dividend: a loan made in the ordinary course of business by a company whose business is largely "
                "lending money (exclusion (ii)).",
                "The dividend is income of the tax year in which the money is paid (section 7(2)(a)), taxed under "
                "income from other sources (section 92(2)(a)) at your slab rates.",
                "The Finance Act, 2026 (section 35) omitted sub-clause (f) (buy-backs) and replaced exclusion (v) (loans "
                "between group entities through an IFSC finance company); sub-clause (e) is unchanged.",
            ])),
            ("Grey areas", ui.bullets([
                "<b>A loan to your firm or company.</b> The Act does not say in whose hands it is taxed. Court rulings "
                "under the old 2(22)(e) taxed the shareholder, not the concern; this page shows it as your income.",
                "<b>Trade advances.</b> Court rulings under the old Act held that money paid in the course of real "
                "business dealings, such as an advance for goods or a security deposit, is not a “loan or advance”. "
                "The Act’s words don’t say so; keep the papers that show the deal.",
                "<b>Earlier deemed dividends.</b> Courts have held that profits already counted for an earlier loan are "
                "not counted again. This page uses the profits you enter: take out any already used.",
                "<b>TDS.</b> Dividend TDS (section 393(1), Table: Sl. No. 7) is written for a dividend “declared”. "
                "Whether the company must deduct it on a loan treated as a dividend is not confirmed here.",
                "<b>Repaying the loan.</b> The Act’s words have no exception for a loan repaid later or one that carries "
                "interest. A later real dividend set off against the loan is not taxed again to that extent "
                "(exclusion (iii)).",
            ])),
            ("A worked example", "<p>Ravi owns 25% of the votes in his private company, which has ₹20 lakh of "
             "accumulated profits. It lends him ₹10 lakh in July 2026. He holds at least 10%, so the whole ₹10 lakh is "
             "a dividend in tax year 2026-27, added to his ₹18 lakh salary in the new regime. Enter his figures to see "
             "the tax.</p>"),
            ("Questions", ui.faq([
                ("I hold 8% of the shares. Am I caught?", "Not under sub-clause (e)(i): it needs at least 10% of the voting "
                 "power. Shares held by your relatives are not added to yours on the Act’s words."),
                ("The company has a loss. Is the loan still a dividend?", "Only up to its accumulated profits. If it has "
                 "none up to the date of the loan, nothing is a dividend."),
                ("I am a director but own no shares.", "A loan to a director who is not a shareholder is not caught by "
                 "section 2(40)(e). Other rules, such as the Companies Act limits on loans to directors, may apply."),
                ("Is a loan from a listed company caught?", "No. Section 2(40)(e) applies only to a company in which the "
                 "public are not substantially interested."),
                ("How is the dividend taxed?", "At your slab rates, as income from other sources. Use the "
                 + ui.tool("dividend-tax-calculator", "dividend tax calculator") + " for your other dividends."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
