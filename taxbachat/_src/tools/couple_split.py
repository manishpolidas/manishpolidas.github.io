"""Couple tax split optimiser: two incomes, each in their own regime, and four things a couple shares (a joint home loan,
rent paid to parents, the family health premium, 80C investments still to make). It tries every split in steps of 10%
and keeps the one with the lowest household tax, after moving clubbed income to the giver, and warns where ownership
and payment must match. English only (owner, 26 Dec 2026). Script: static/t/couple-split.js.
Tests: tests/couple_split.json. The older couple-tax-planner moves whole items between spouses; this page splits them.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 22(1)(b) and (2) (pages 47-48): interest on borrowed capital; for a self-occupied home (section 21(6)) not
    more than ₹200000 (TB.tax.L.home24b).
  - section 24(1) and (2) (page 48): co-owners with "definite and ascertainable share" are assessed separately "as per
    their respective share", and the self-occupied relief applies "as if each co-owner is individually entitled".
  - section 99(1)(a)(ii) (page 143): an individual's income includes income arising to the spouse "from assets
    transferred directly or indirectly to him or her by such individual otherwise than for adequate consideration".
  - section 123 (page 159): deduction up to the limit (TB.tax.L.c80) of sums in Schedule XV.
  - section 126(2)(a), (4), (8)(a), (9) (pages 161-162): health insurance of the assessee or his family (spouse and
    dependant children), a higher limit for a senior citizen (TB.tax.L.d80, d80Senior); not in cash.
  - Income-tax Rules, 2026, rule 279(1) (Schedule III Table Sl. No. 11, HRA): least of the allowance, rent less
    one-tenth of salary, and 50% (Mumbai, Kolkata, Hyderabad, Pune, Bengaluru, Delhi, Chennai, Ahmedabad) or 40% of
    salary; rule 205(2) Table Sl. No. 1: the landlord's name, address and PAN "where the aggregate rent paid during the
    tax year exceeds ₹ 100000 and relationship with the landlord, if any".
  - Finance Act, 2026 (egazette 271439): section 38 amends section 22(2) only to refer to sub-section (1)(b) and (c);
    section 45 amends section 99 only in sub-section (2); sections 24, 123 and 126 are not amended.
Not confirmed, hedged on the page: that a co-owner's claim follows the lower of the share owned and the share paid (the
Act says "respective share"; payment is a common reading, not text this page read); whether HRA and self-occupied
interest can be claimed together (no text read; the page warns); the contents of Schedule XV (taken as the usual 80C
items, principal on a home loan included).
"""

VERIFIED = "2026-12-26"
SLUG = "couple-tax-split-optimiser"

ACT = ("Income-tax Act, 2025: sections 22(1)(b) and (2), 24, 99(1)(a)(ii), 123 and 126, Gazette pages 47-48, 143, 159 "
       "and 161-162", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 38 amends section 22(2) only to add clause (1)(c); sections 24, 123 and 126 are not "
      "amended", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
EFILE = ("e-Filing portal: deductions for salaried individuals",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")

CSS = (".cps .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}")


def _spouse(ui, k, who, sal, basic):
    fld, seg = ui.fld, ui.seg
    return ui.fs(who,
                 fld(k + "_sal", "Salary a year", "Gross, before the standard deduction", sal)
                 + fld(k + "_basic", "Basic pay with DA a year", "For the HRA exemption", basic)
                 + fld(k + "_hra", "HRA received a year", "")
                 + fld(k + "_oth", "Other income a year", "Interest, dividends, rent after 30%")
                 + fld(k + "_club", "Of that, income from money the other spouse gave", "Taxed in the giver’s hands "
                       "(section 99)")
                 + fld(k + "_c80", "80C already fixed", "EPF from salary, tuition fees, policies you keep paying")
                 + fld(k + "_age", "Age on 31 March 2027", "For the old regime’s limits at 60 and 80")
                 + seg(k + "_reg", "Regime", [("auto", "Either, the cheaper"), ("new", "New"), ("old", "Old")]))


def tools(ui):
    fs, fld, seg, chk = ui.fs, ui.fld, ui.seg, ui.chk
    form = ('<div class="cps">'
            + _spouse(ui, "a", "First spouse", "25,00,000", "10,00,000")
            + _spouse(ui, "b", "Second spouse", "9,00,000", "4,50,000")
            + fs("Joint home loan (a home you live in)",
                 fld("hl_int", "Interest a year", "From the lender’s certificate")
                 + fld("hl_prin", "Principal repaid a year", "Counts under 80C")
                 + fld("hl_own", "First spouse’s share of the home on the deed, %", "Blank means 50%", "50", dec=True)
                 + fld("hl_pay", "First spouse’s share of the EMIs actually paid, %", "Blank means the same as the deed",
                       "50", dec=True)
                 + chk("hl_flex", "The ownership split can still be chosen", "A new home or loan. For an existing one the "
                       "deed and the loan fix it"))
            + fs("Rent paid to parents",
                 fld("rent", "Rent a year", "To a parent who owns the home you live in")
                 + fld("rent_a", "First spouse pays now, %", "Blank means all of it", "100", dec=True)
                 + seg("city", "Where you live", [("metro", "Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, "
                                                  "Ahmedabad"), ("other", "Elsewhere")]))
            + fs("Family health premium and investments",
                 fld("hp", "Health premium for self, spouse and children a year", "Not your parents’ policy")
                 + chk("hp_sr", "Someone insured on it is 60 or older", "Raises the limit")
                 + fld("hp_a", "First spouse pays now, %", "Blank means all of it", "100", dec=True)
                 + fld("inv", "80C investments still to make this year", "PPF, ELSS, tax-saver deposit, in either name")
                 + fld("inv_a", "First spouse invests now, %", "Blank means all of it", "100", dec=True))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="family", order=11,
        who=["salaried", "home"],
        name="Couple tax split optimiser",
        blurb="Two incomes: the split of a joint home loan, rent to parents, the health premium and investments that cuts the "
              "household’s tax.",
        keywords=["couple tax split", "husband wife tax saving", "joint home loan split", "joint home loan tax benefit",
                  "home loan co-owner share", "spouse 80c", "rent to parents hra couple", "clubbing spouse",
                  "household tax", "who should claim home loan", "dual income tax planning"],
        h1="Couple tax split optimiser",
        title="Couple tax split optimiser: home loan, rent, premium and 80C",
        desc="Tries every split of a joint home loan, rent to parents, health premium and 80C to cut a couple’s tax.",
        lede="Enter both incomes and the costs you share. The optimiser tries every split, in steps of 10%, of a joint home "
             "loan, rent paid to parents, the family health premium and the 80C investments you still have to make, puts "
             "each of you in your regime, and shows the split with the lowest household tax and what must be true on paper "
             "for it to hold.",
        form=form,
        script="t/couple-split.js",
        css=CSS,
        example={"a_sal": "3000000", "a_basic": "1500000", "a_hra": "750000", "b_sal": "3000000", "b_basic": "1500000",
                 "rent": "900000", "rent_a": "0", "city": "metro", "hp": "25000", "hp_a": "0", "inv": "150000", "inv_a": "0"},
        empty="Enter both spouses’ incomes.",
        out_title="Your household’s best split",
        related=["joint-home-loan", "home-loan-interest-24b", "section-80c", "health-insurance-80d",
                 "pay-rent-to-your-parents", "hra-exemption", "avoid-clubbing-with-your-spouse"],
        next=[("whose-income-is-it-clubbing-checker", "Whose income is it? The clubbing checker", "en"),
              ("couple-tax-planner", "Couple tax planner: move whole items"),
              ("rent-to-parents-calculator", "Rent to parents: HRA and their tax"),
              ("home-loan-tax-calculator", "Home loan tax benefit"),
              ("divorce-separation-asset-income-checker", "Separated or divorced: whose income?", "en"),  # round-74 divorce-separation-asset-income-checker
              ("spouse-salary-from-family-business-checker", "Business pays your spouse? Whose income is that salary", "en"),  # round-74 spouse-salary-from-family-business-checker
              ("school-fees-80c-checker", "School fees: which parent should claim which child", "en")],  # round-75 school-fees-80c-checker
        assume="Information, not advice. Both spouses are taken as residents. The home is one you live in, bought with a "
               "loan you are both on. Splits are tried in steps of 10%. Tax comes from this site’s tax tables for tax "
               "year 2026-27, with only the items on this page; each of you is put in the regime you chose, or the cheaper "
               "one.",
        sections=[
            ("How the optimiser works", ui.steps([
                ("Clubbing first", "Income from money one spouse gave the other (not a loan at a fair rate) is taxed in "
                 "the giver’s hands under section 99(1)(a)(ii) of the Income-tax Act, 2025, so it is moved there before "
                 "anything else."),
                ("Every split", "For each shared item it tries the first spouse taking 0%, 10%, and so on up to 100%, and "
                 "the second the rest: 14,641 combinations when all four are in play."),
                ("Each spouse’s tax", "New regime with no deductions; old regime with the HRA exemption on the rent they "
                 "pay, their share of the interest (up to the limit for a home you live in) and principal, 80C and the "
                 "health premium. Each is put in the regime chosen, or the cheaper one."),
                ("The lowest total", "The split with the lowest household tax is shown, and on a tie the one nearest to "
                 "what you do now."),
            ])),
            ("What must be true on paper", ui.bullets([
                "<b>Home loan.</b> Co-owners with definite shares are taxed on their own share (section 24). Each claims "
                "interest, up to the limit each, and principal in that share, and should pay that share of the EMIs from "
                "their own account. A split on paper that differs from who pays is the usual reason a claim is questioned.",
                "<b>Rent to parents.</b> The spouse who claims HRA pays the rent from their own account to a parent who "
                "owns the home; the parent shows it as income. Rule 205 asks for the landlord’s PAN and relationship once "
                "the year’s rent passes its limit.",
                "<b>Health premium.</b> The payer claims it, for self, spouse and children, not in cash.",
                "<b>Investments.</b> The 80C deduction goes to the one who pays. If one spouse gives the other money to "
                "invest, the income from it is taxed as the giver’s.",
            ])),
            ("A worked example", "<p>Both spouses earn ₹30 lakh with ₹15 lakh basic pay. Only the first gets HRA, "
             "₹7.5 lakh. The second pays the ₹9 lakh rent to a parent, the ₹25,000 family premium and ₹1.5 lakh into tax-saving investments. "
             "Both are in the new regime: ₹4,75,800 each, ₹9,51,600 together. If the first spouse pays all three instead, "
             "the old regime gives them an HRA exemption of ₹7.5 lakh (the least of the HRA, ₹9 lakh less ₹1.5 lakh, and "
             "half of the basic pay), ₹1.5 lakh under 80C and ₹25,000 for the premium: taxable income ₹20,25,000 and tax "
             "₹4,36,800. The household saves ₹39,000, if the first spouse pays from their own account.</p>"),
            ("Questions", ui.faq([
                ("Can we each claim the full interest limit?", "Yes, each co-owner who is on the loan claims their share "
                 "of the interest up to the limit for a home you live in, in the old regime."),
                ("Can one of us be in the old regime and the other in the new?", "Yes. Each chooses for themselves."),
                ("Does the optimiser change our deed?", "No. It shows what each split would cost. Ownership on an existing "
                 "deed is fixed; leave the box unticked and it keeps your shares."),
                ("Where do I check one gift or investment?", "In the " + ui.tool("whose-income-is-it-clubbing-checker",
                                                                                 "clubbing checker") + "."),
            ])),
        ],
        sources=[ACT, FA, EFILE],
        verified=VERIFIED,
    )]
