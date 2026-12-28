"""Family tax planning, part one: couple tax planner, minor child's income, gift tax, HUF.

Law checked on 2026-12-09 against the Income-tax Act, 2025 as published in the Gazette (21 August 2025):
section 92(2)(m), (3) and (5)(g) (gifts), section 99 (clubbing), section 123 (80C), section 126 (80D), section 156
(rebate, residents who are individuals), section 202 (new regime, open to a Hindu undivided family) and Schedule III
item 17 (the Rs 1,500 for a minor child). Scripts: static/t/fam-*.js."""

VERIFIED = "2026-12-09"

ACT = ("Income-tax Act, 2025, Gazette of India, 21 August 2025 (copy of the gazette)",
       "https://taxguru.in/wp-content/uploads/2025/08/Income-Tax-Act-2025.pdf")
ACT_EG = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
R279 = ("Income-tax Rules, 2026, rule 279: HRA limits", "https://www.incometaxindia.gov.in/w/rule-279-1")
EFILE = ("e-Filing portal: which return form applies, HUF included",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-2")

CSS = (".fam-w .fld.sg{grid-template-columns:minmax(0,1fr)}"
       ".fam-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"
       ".fam-two{display:block}")


def _w(inner):
    return '<div class="fam-w">' + inner + "</div>"


def tools(ui):
    return [_couple(ui), _child(ui), _gift(ui), _huf(ui)]


# ------------------------------------------------------------------------------------------------ couple
def _couple(ui):
    fld, seg, chk = ui.fld, ui.seg, ui.chk

    def person(k, who, prof):
        pf = (lambda key: key) if prof else (lambda key: None)
        return (
            ui.fs(who + ": income",
                  fld(k + "_sal", "Salary a year", "Gross, before the standard deduction", "15,00,000", p=pf("salary"))
                  + fld(k + "_oth", "Other income a year", "Interest, rent after the 30% deduction and similar, taxed at slab rates", "0")
                  + fld(k + "_gift", "Of that, income from money your partner gave you", "It is taxed in your partner’s hands, so it is moved there", "0"))
            + ui.opt(who + ": HRA, 80C and health insurance",
                     fld(k + "_basic", "Basic pay (with DA) a year", "For the HRA exemption", "0", p=pf("basic"))
                     + fld(k + "_hra", "HRA you receive a year", "", "0", p=pf("hra"))
                     + fld(k + "_c80f", "80C you can’t move", "EPF from salary, children’s tuition, a policy you keep paying: counts first", "0")
                     + fld(k + "_c80i", "80C you invest and could move", "ELSS, PPF, tax-saver FD, NSC bought this year, in whose name you like", "0")
                     + fld(k + "_dself", "Health premium for self, spouse and children", "Paid by this person, a year", "0")
                     + fld(k + "_dpar", "Health premium for their own parents", "Paid by this person, a year; parents-in-law don’t count", "0")
                     + chk(k + "_psr", "Their parents are 60 or older", "Raises the parents’ limit from ₹25,000 to ₹50,000"),
                     "Old regime only"))

    form = (
        '<div class="fam-two">' + person("a", "You", True) + person("b", "Your partner", False) + "</div>"
        + _w(ui.fs("Rent and a joint home loan",
                   fld("rent", "Rent paid by the household a year", "One home; the payer claims HRA", "0", p="rent")
                   + seg("rentby", "Who pays it now", [("a", "You"), ("b", "Your partner")])
                   + seg("city", "Where you rent", [("metro", "8 big cities"), ("other", "Elsewhere")],
                         "Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad: 50% of basic; elsewhere 40%", p="city")
                   + fld("hl_int", "Home loan interest a year", "Home you live in; each co-owner can claim ₹2 lakh", "0", p="home")
                   + fld("hl_prin", "Home loan principal repaid a year", "Counts under 80C", "0", p="prin")
                   + fld("hl_sa", "Your share of the loan and the home, %", "Blank means 50%", "50", dec=True)
                   + chk("hl_flex", "The split can still change", "Tick for a new loan or home; for an existing one the deed and loan fix it")))
    )
    ex = {"a_sal": "3000000", "a_basic": "1500000", "a_hra": "750000", "a_c80f": "150000", "b_sal": "3000000",
          "b_dself": "25000", "rent": "900000", "rentby": "a", "city": "metro"}
    return dict(
        slug="couple-tax-planner",
        group="family",
        order=10,
        name="Couple tax planner",
        blurb="Two incomes, each in their own regime: who should claim 80C, health insurance, HRA and the home loan to pay least together.",
        keywords=["couple", "husband wife", "spouse", "joint home loan", "clubbing", "80c", "80d", "hra", "household tax"],
        h1="Couple tax planner",
        lede="Enter both incomes and what you each claim now. The planner tries moving 80C investments, the family health premium, "
             "the rent and the home-loan split between you, picks the cheaper regime for each of you, and shows the household’s tax before and after.",
        form=form, script="t/fam-couple.js", example=ex, css=CSS,
        next=[("couple-tax-split-optimiser", "Split the home loan, rent and premium by percentage: couple tax split optimiser", "en")],  # round-66 couple-tax-split-optimiser
        who=["salaried", "parent"],
        related=["joint-home-loan", "section-80c", "health-insurance-80d", "parents-health-insurance-80d", "hra-exemption",
                 "avoid-clubbing-with-your-spouse", "home-loan-interest-24b"],
        empty="Enter both of your incomes to see the household’s tax.",
        assume="It assumes both of you are residents under 60, that the home you live in is self-occupied, and that money moved between you is paid from the claimant’s own account.",
        sections=[
            ("How the planner works", ui.steps([
                ("It taxes each of you twice", "In the new regime with no deductions, and in the old regime with the deductions you claim. Each of you is on whichever costs less: the choice is personal, so one can be in each."),
                ("It tries the moves", "Who invests under 80C, who pays the family health premium, how the home loan is shared and who pays the rent. It keeps a move only if the household’s tax falls."),
                ("It shows before and after", "With the tax each of you pays in each regime, so you can see where the old regime is worth it at all.")])),
            ("What each of you can claim", ui.bullets([
                "<b>80C (now section 123).</b> Up to ₹1.5 lakh each. The person who pays claims it, including for PPF or ELSS in a spouse’s or child’s name, but income from money you gift your spouse is taxed as yours. "
                "Home-loan principal and EPF use the same ₹1.5 lakh.",
                "<b>80D (now section 126).</b> Up to ₹25,000 each for self, spouse and children, and another ₹25,000 for your own parents (₹50,000 if they are 60 or older). "
                "You can pay for your spouse and children, but each of you claims only for your own parents.",
                "<b>Home loan.</b> A co-owner who is also a borrower claims their share of interest up to ₹2 lakh a year and of principal within 80C. Self-occupied interest is allowed only in the old regime.",
                "<b>HRA.</b> The person who pays the rent claims it from their own HRA: the least of the HRA, rent less 10% of basic, and 50% of basic in the eight big cities (40% elsewhere). Old regime only.",
                "<b>Gifts between you.</b> Income from money one gives the other is added to the giver’s income (section 99). A loan at a fair interest rate, or the lower earner’s own savings, avoids it."])),
            ("A worked example", "<p>You earn ₹30 lakh with ₹7.5 lakh HRA on ₹15 lakh basic and pay ₹9 lakh rent; your partner also earns ₹30 lakh with no HRA. "
                                 "In the new regime you each pay ₹4,75,800. If you pay the rent and claim ₹1.5 lakh under 80C, the old regime brings your own tax to ₹4,44,600, "
                                 "while your partner stays in the new regime: the household saves ₹31,200. If your partner paid the rent, there would be no HRA to claim.</p>"),
            ("Common mistakes", ui.bullets([
                "Giving your spouse money to invest and counting the income as theirs: it is taxed as yours.",
                "Claiming HRA for rent paid to your spouse for a home you share: usually disallowed. Pay a parent who owns the home instead (see "
                + ui.brk("pay-rent-to-your-parents") + ").",
                "Splitting loan interest by whim: each co-owner claims their share by ownership and by what they actually pay.",
                "Putting more than ₹1.5 lakh under 80C for one person: the extra earns nothing.",
                "Staying in the old regime out of habit. At most incomes the new regime wins unless HRA and the home loan are large."])),
            ("Questions", ui.faq([
                ("Can one of us be in the old regime and the other in the new?", "Yes. Each taxpayer chooses for themselves. The planner picks the cheaper one for each of you."),
                ("Can I claim my spouse’s parents’ health insurance?", "No. Under 80D you claim for yourself, your spouse, your children and your own parents. Your partner claims for theirs."),
                ("Does the tool decide what I should do?", "No. It shows the effect of the moves on your numbers. Check the rules with a chartered accountant before you restructure investments or ownership."),
                ("Where do I see the new regime’s tax in detail?", "In the “How we worked it out” list below the result, for each of you." + " See also the " + ui.tool("old-vs-new", "old vs new regime calculator") + "."),
            ])),
        ],
        sources=[ACT, ACT_EG, R279, ("e-Filing portal: deductions for salaried individuals", "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")],
        verified=VERIFIED,
    )


# ------------------------------------------------------------------------------------------------ child
def _child(ui):
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    # round-96 F29: three quick questions first. "holder" starts blank, and blank leaves every older link and saved visit as
    # it was. The boxes for the tax sum are under one closed line, which tools.js opens when a link or saved visit fills one.
    form = _w(
        '<div class="fc-q">' + ui.fs("Whose income is it?",
              sel("holder", "Whose name is the money or property in?", [
                  ("", "Choose"), ("child", "My child, under 18"), ("spouse", "My wife or husband"),
                  ("adult", "My son or daughter, 18 or older"), ("sonwife", "My son’s wife"),
                  ("other", "My parent, brother, sister or someone else"), ("huf", "Our Hindu undivided family (HUF)")], pick="")
              + sel("giver", "Who gave it?", [
                  ("me", "I did, as a gift"), ("sp", "My wife or husband did, as a gift"),
                  ("rel", "A grandparent, relative or friend did"), ("own", "No one: it is their own money")], pick="me")
              + sel("kind", "What does it earn?", [
                  ("int", "Interest, dividends or profit on a sale"), ("rent", "Rent"),
                  ("work", "Pay, fees or a prize they earned"), ("ppf", "PPF or Sukanya interest")], pick="int")) + "</div>"
        + '<div id="fc-more">' + ui.opt("Child under 18: work out the extra tax", ui.fs("The parents",
              fld("p1inc", "Parent 1: income taxed at slab rates", "Taxable income before the child’s income is added", "12,00,000")
              + seg("p1reg", "Parent 1’s regime", [("new", "New"), ("old", "Old")], p="regime")
              + fld("p2inc", "Parent 2: income taxed at slab rates", "Blank if there is one parent", "6,00,000")
              + seg("p2reg", "Parent 2’s regime", [("new", "New"), ("old", "Old")])
              + sel("whose", "Whose return takes it", [("auto", "The parent with the higher income"), ("p1", "Parent 1, who maintains the child"),
                                                         ("p2", "Parent 2, who maintains the child")],
                    "Choose a parent only if the marriage has ended. Married but living apart: keep the higher income", pick="auto"))
        + ui.fs("The child’s income this year",
                fld("kids", "Children with such income", "The exemption is per child", "1", val="1")
                + fld("c_int", "Interest", "Bank, post office and company deposits in the child’s name", "0")
                + fld("c_div", "Dividends", "", "0")
                + fld("c_stcg", "Short-term gains on shares and equity funds", "", "0")
                + fld("c_ltcg", "Long-term gains on shares and equity funds", "Before the ₹1.25 lakh exemption", "0")
                + fld("c_work", "Income from the child’s own work, skill or talent", "Acting, sport, a prize, a job: never clubbed", "0")
                + fld("c_exempt", "PPF and Sukanya interest", "Shown only: tax-free whoever holds it", "0"))
        + ui.fs("Special cases",
                chk("disab", "The child has a disability under section 154 (old 80U)", "None of the child’s income is clubbed")
                + chk("adult", "The child is 18 or older all year", "Their income is theirs and goes in their own return")), "Both parents’ income, and what the child’s money earned") + "</div>")
    return dict(
        slug="child-income-clubbing-calculator",
        group="family",
        order=20,
        name="Child income clubbing calculator",
        blurb="Whose return a minor child’s interest and gains go in, the ₹1,500 per child, and the extra tax it costs.",
        keywords=["minor child", "clubbing", "64(1A)", "section 99", "child interest", "1500", "fd in child name"],
        h1="Child income clubbing calculator",
        lede="Money in your child’s or wife’s name can still be taxed as yours. Say whose name it is in, who gave it and what it earns, "
             "and see who pays the tax. For a child under 18 you can also work out how much.",
        form=form, script="t/fam-child.js",
        css=CSS + ".fc-q .fld{grid-template-columns:minmax(0,1fr)}",
        example={"p1inc": "1200000", "p1reg": "old", "p2inc": "600000", "p2reg": "old", "kids": "1", "c_int": "30000", "c_stcg": "10000", "c_exempt": "50000"},
        # ---- BEGIN round-96 F29
        next=[("whose-income-is-it-clubbing-checker", "Gave it to your wife, husband, son’s wife or HUF? Work out the tax"),
              ("minor-disabled-or-talent-income-checker", "Child who earns, has a disability or owns a house", "en"),
              ("daughter-in-law-and-reinvested-gift-checker", "Gift put into a business", "en"),
              ("spouse-salary-from-family-business-checker", "Your business pays your spouse", "en"),
              ("gift-tax-calculator", "Is the gift itself taxed?")],
        # ---- END round-96 F29
        who=["parent"],
        related=["minor-child-income-1500", "gifts-to-adult-children", "sukanya-samriddhi", "ppf", "own-disability-80u", "avoid-clubbing-with-your-spouse"],
        empty="Choose whose name the money is in to see who pays the tax.",
        assume="It assumes the parents are married and living together unless you pick a parent, that the child is a resident, and that the income is spread evenly across the children.",
        sections=[
            ("How it works", ui.steps([
                ("Find the child’s clubbed income", "Interest, dividends and gains on investments in a minor’s name. Income from the child’s own work or skill, and everything if the child has a disability, is left out."),
                ("Take off ₹1,500 for each child", "Old regime only. It is Schedule III item 17 of the Income-tax Act, 2025 (old section 10(32)), and the new regime does not allow it."),
                ("Add the rest to one parent", "If the parents are married and together, the one whose own income is higher. If not, the parent who maintains the child. Once chosen, the same parent is used in later years unless the Assessing Officer agrees to change."),
                ("Tax it at that parent’s rates", "Interest and dividends at slab rates; gains on shares at their special rates. The extra tax is the parent’s tax with it less without.")])),
            ("Who pays, in short", ui.table(["In whose name", "Who pays tax on what it earns"], [
                ["Child under 18", "The parent with the higher income, whoever gave the money"],
                ["Wife or husband, by gift from you", "You"],
                ["Son’s wife, by gift from you", "You"],
                ["Your HUF, by gift from you", "You"],
                ["Child of 18 or older, parent, brother, sister", "They do"],
                ["Anyone’s own pay, or their own savings if 18 or older", "They do"],
            ]) + "<p>Example: you put ₹1,00,000 in a fixed deposit in your wife’s name and it earns ₹7,000. You add the ₹7,000 to your own income. The "
                 "₹1,00,000 itself is not taxed.</p>"),
            ("Rules to know", ui.bullets([
                "<b>The law:</b> section 99(1)(c) of the Income-tax Act, 2025 (old section 64(1A)). “Minor” means under 18.",
                "<b>Exempt anyway:</b> interest on PPF and Sukanya Samriddhi is tax-free, so it is not clubbed in any amount.",
                "<b>At 18</b> the income is the child’s own. With little other income, a young adult usually pays no tax: ₹4 lakh is untaxed, and slab income up to ₹12 lakh is rebated in the new regime.",
                "<b>Gifts</b> to a minor child are also clubbed with the giver: the income they earn is taxed as the parent’s. It is clubbed whoever gave the money."])),
            ("A worked example", "<p>One parent earns ₹10 lakh and the other ₹6 lakh, both in the old regime. A child’s fixed deposit earns ₹10,000 of interest. "
                                 "The higher earner’s return takes it. ₹1,500 is exempt, leaving ₹8,500 taxed at 30%: ₹2,550 plus 4% cess is ₹2,652 of tax. "
                                 "In the new regime there is no ₹1,500, so the whole ₹10,000 is added.</p>"),
            ("Common mistakes", ui.bullets([
                "Filing the child’s income in the child’s own return while a minor. It belongs in the parent’s.",
                "Putting it in the lower earner’s return. The law picks the higher earner.",
                "Forgetting that a child’s earnings from modelling, acting or a prize are the child’s own.",
                "Counting PPF or Sukanya interest as taxable. It is exempt."])),
            ("Questions", ui.faq([
                ("Is a child’s savings account interest clubbed too?", "Yes. All of the child’s interest is clubbed, and in the old regime ₹1,500 per child is exempt. The ₹10,000 savings-interest deduction (80TTA) is for your own accounts, not a child’s."),
                ("What if the child is 18 in the middle of the year?", "Income earned while the child is under 18 is clubbed; after the 18th birthday it is the child’s own. This tool treats the whole year one way or the other, so split the year yourself for a child who turns 18 during it."),
                ("Can the child file a return?", "A minor can file, but the clubbed income is shown in the parent’s return. The child’s own-skill income goes in the child’s return."),
            ])),
        ],
        sources=[ACT, ACT_EG, EFILE],
        verified=VERIFIED,
    )


# ------------------------------------------------------------------------------------------------ gift
def _gift(ui):
    fld, seg, chk = ui.fld, ui.seg, ui.chk
    form = _w(
        ui.fs("You",
              fld("inc", "Your income taxed at slab rates", "Taxable income, without these gifts", "10,00,000")
              + seg("regime", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
              + chk("nr", "You are a non-resident", "Different rules apply to where the gift is received"))
        + ui.fs("Gifts of money",
                fld("m_rel", "From relatives, at your marriage, by will or as inheritance", "Exempt, whatever the amount", "0")
                + fld("m_oth", "From anyone else, in the year", "Friends, cousins, anyone not a relative: all gifts added up", "0"))
        + ui.fs("Gifts of land or a house, free of cost",
                fld("i_rel", "From relatives, at marriage, by will or inheritance", "Stamp duty value: exempt", "0")
                + fld("i_oth", "From anyone else", "Stamp duty value of the property", "0"))
        + ui.fs("A house or land bought for less than its stamp duty value",
                fld("i_cons", "What you paid", "", "0") + fld("i_sdv", "Stamp duty value", "On the date of the agreement", "0")
                + chk("i_brel", "The seller is a relative", "Then it is exempt"))
        + ui.fs("Shares, jewellery, art, gold and other property",
                fld("o_rel", "Received free from relatives, at marriage, by will or inheritance", "Market value: exempt", "0")
                + fld("o_oth", "Received free from anyone else", "Market value, added up", "0")
                + fld("o_cons", "Bought for", "Below market value", "0")
                + fld("o_fmv", "Market value of what you bought", "", "0")
                + chk("o_brel", "The seller is a relative", "Then it is exempt"))
        + ui.opt("Gifts you give: spouse, daughter-in-law",
                 fld("g_sp", "Money you give your spouse", "", "0") + fld("g_sprate", "What it earns a year, %", "Interest or returns", "7", dec=True)
                 + fld("g_dil", "Money you give your son’s wife", "", "0") + fld("g_dilrate", "What it earns a year, %", "", "7", dec=True),
                 "Clubbed with your income"))
    return dict(
        slug="gift-tax-calculator",
        group="family",
        order=30,
        name="Gift tax calculator",
        blurb="Is a gift of money, property or shares taxable? From relatives it isn’t; from others, money and other property each have their own ₹50,000 limit.",
        keywords=["gift", "gift tax", "inheritance", "relatives", "56(2)(x)", "stamp duty value", "gift deed", "will", "clubbing"],
        h1="Gift tax calculator",
        lede="India has no gift tax on the giver. The person who receives a gift is taxed on it only if it comes from someone who isn’t a relative and passes ₹50,000. "
             "Enter what you received to see what is taxable and the tax on it.",
        form=form, script="t/fam-gift.js", css=CSS,
        example={"inc": "1500000", "regime": "new", "m_rel": "500000", "m_oth": "60000", "i_cons": "5000000", "i_sdv": "5600000", "g_sp": "1000000", "g_sprate": "7"},
        who=["salaried", "parent", "nri"],
        related=["gifts-from-relatives", "gifts-to-adult-children", "avoid-clubbing-with-your-spouse", "invest-in-your-parents-names"],
        next=[("unlisted-share-fmv-calculator", "Got unlisted shares free or cheap? Their fair market value", "en"),  # round-71 unlisted-share-fmv-calculator
              ("gift-year-meter", "Several gifts through the year? Keep a running total", "en"),  # round-77 gift-year-meter
              ("crypto-gift-and-swap-checker", "Was the gift crypto? Tax now and on a later swap", "en")],  # round-77 crypto-gift-and-swap-checker
        empty="Enter a gift you received to see what is taxable.",
        assume="It treats each kind of gift as one lot and each house or plot as one property, and taxes the gift as income from other sources at slab rates.",
        sections=[
            ("Who pays, and when", ui.steps([
                ("Relatives, marriage, will, inheritance: exempt", "Money or property from a relative, on the occasion of your marriage, under a will or by inheritance, or in contemplation of the giver’s death, is not taxed, whatever the amount."),
                ("Everyone else: the ₹50,000 line", "Money from non-relatives is taxable if the total in the year is more than ₹50,000, and then all of it, not just the excess. Property is judged the same way, per kind."),
                ("Bought for less than its value", "A house or land bought for less than its stamp duty value is taxed on the difference if it is more than the higher of ₹50,000 and 10% of the price. Other property bought for less than its market value is taxed if the difference is more than ₹50,000."),
                ("Taxed as your income", "The taxable amount is added to your other income and taxed at your slab rates, so the rebate can cover it if the total stays within ₹12 lakh (new regime, residents).")])),
            ("Who counts as a relative", ui.bullets([
                "Your spouse; your brothers and sisters; your spouse’s brothers and sisters; the brothers and sisters of either of your parents.",
                "Your parents, grandparents and further up, and your children, grandchildren and further down, on either side; the same for your spouse’s.",
                "The spouse of any of the people named after your own spouse.",
                "Cousins, nephews, nieces and friends are not relatives for this rule. For a Hindu undivided family, any member is a relative.",
                "Section 92(5)(g) of the Income-tax Act, 2025 lists them (old section 56(2)(x))."])),
            ("Inheritance and sale", ui.bullets([
                "India has no inheritance tax or estate duty. What you inherit is not taxed when you receive it.",
                "When you sell what you inherited or were gifted, capital gains tax applies. For a tax-free gift or an inheritance, the cost is what the previous owner paid, and the time they held it counts toward long term. If the gift was taxed when you got it, your cost is the value that was taxed (section 73). There is no indexation, with one exception: a resident who sells land or a building acquired before 23 July 2024 pays the lower of 12.5% without it and 20% with it (section 197(3)).",
                "What the property earns after you receive it, such as rent or interest, is taxed as your income. Check the rules for your case with a chartered accountant."])),
            ("Clubbing on gifts you give", ui.bullets([
                "Income from money you give your spouse is taxed as yours (section 99(1)(a)(ii)); so is income on a gift to your son’s wife (99(1)(b)). Gifts to a minor child are clubbed under 99(1)(c).",
                "A gift to an adult child, a parent or a brother or sister is not clubbed: the income is theirs.",
                "Income earned on that income, on its own, is taxed in the receiver’s hands."])),
            ("Non-residents", ui.bullets([
                "A non-resident is taxed in India on income received in India or arising in India (section 5(2)).",
                "A gift from a relative is exempt for anyone. A taxable gift from a non-relative is added to a non-resident’s income if it is received in India, relates to property in India, or is paid by a person resident in India, even when it reaches you abroad (section 9(8)). A tax treaty may change this. If you’re unsure where it falls, ask a chartered accountant. A non-resident gets no rebate."])),
            ("Common mistakes", ui.bullets([
                "Thinking only the amount above ₹50,000 is taxed. Once the total passes ₹50,000, all of it is.",
                "Taking a gift in cash of ₹2 lakh or more. It can draw a penalty even when exempt.",
                "Treating a cousin as a relative. They are not.",
                "Gifting your spouse money and showing the interest as theirs.",
                "No gift deed or bank record. Keep both for large gifts."])),
            ("Questions", ui.faq([
                ("Do I pay tax on a gift from my parents?", "No. Parents are relatives, and the exemption has no limit."),
                ("Are wedding gifts taxed?", "Gifts received on the occasion of your marriage are exempt, from anyone. Gifts on a birthday or anniversary from non-relatives are not: money gifts count towards their ₹50,000 limit, and other gifts such as jewellery or shares are tested against ₹50,000 on their own."),
                ("Does the giver pay anything?", "Not under the Income-tax Act: there is no gift tax. Stamp duty may apply when a property is gifted, as state law decides."),
            ])),
        ],
        sources=[ACT, ACT_EG, ("e-Filing portal: income from other sources", "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")],
        verified=VERIFIED,
    )


# ------------------------------------------------------------------------------------------------ HUF
def _huf(ui):
    fld, seg, chk = ui.fld, ui.seg, ui.chk
    form = _w(
        ui.fs("The HUF’s income",
              fld("rent", "Rent from HUF property a year", "Gross rent of a let-out house", "0")
              + fld("munic", "Municipal taxes paid", "", "0")
              + fld("hli", "Interest on a loan for that house", "", "0")
              + fld("oth", "Interest and other income", "Slab-rate income of the HUF", "0")
              + fld("div", "Dividends", "", "0")
              + seg("src", "Where did the property or money come from?",
                    [("own", "Ancestral, inherited, or the HUF’s own earnings"), ("member", "A member put in their own property or money")]))
        + ui.fs("What the HUF claims in the old regime",
                fld("c80", "80C investments paid from HUF funds", "Life insurance on a member, ELSS, tax-saver FD", "0")
                + fld("d80", "Health insurance premium", "For a member", "0")
                + chk("sr", "A covered member is 60 or older", "Raises the 80D limit from ₹25,000 to ₹50,000"))
        + ui.fs("Compared with the karta’s own return",
                fld("k_inc", "Karta’s income taxed at slab rates", "Taxable income, without the HUF’s", "24,00,000")
                + seg("k_reg", "Karta’s regime", [("new", "New"), ("old", "Old")], p="regime")))
    return dict(
        slug="huf-tax-calculator",
        group="family",
        order=40,
        name="HUF tax calculator",
        blurb="A Hindu Undivided Family pays tax as a person of its own: its tax in each regime, and how much it saves against the karta’s rate.",
        keywords=["huf", "hindu undivided family", "karta", "huf pan", "huf tax", "ancestral property", "partition"],
        h1="HUF tax calculator",
        lede="A Hindu Undivided Family files its own return and has its own ₹4 lakh untaxed slab in the new regime or ₹2.5 lakh in the old. "
             "Enter the HUF’s income to see its tax in both regimes and how much less that is than adding it to the karta’s income.",
        form=form, script="t/fam-huf.js", css=CSS,
        example={"rent": "600000", "oth": "100000", "c80": "150000", "d80": "25000", "k_inc": "2400000", "k_reg": "new"},
        who=["highearner", "inv", "parent"],
        next=[("gift-tax-calculator", "Tax on gifts to the HUF"), ("income-tax-calculator", "Your own income tax"), ("which-itr-form", "Which ITR form?"),
              ("huf-partition-checker", "Splitting the HUF: is the partition recognised?", "en")],  # round-65 huf-partition-checker
        related=["huf-as-a-separate-taxpayer", "avoid-clubbing-with-your-spouse", "gifts-from-relatives", "section-80c", "health-insurance-80d",
                 "money-from-your-huf"],
        empty="Enter the HUF’s income to see its tax.",
        assume="It treats the HUF as a resident with no capital gains or business income, and the karta as a resident under 60. An HUF gets no rebate under section 156 and no standard deduction.",
        sections=[
            ("How an HUF is taxed", ui.steps([
                ("It is a taxpayer of its own", "The Income-tax Act, 2025 treats an HUF as a person. It has its own PAN, its own return (ITR-2 if it has no business income; ITR-3 if it has, or ITR-4 for presumptive business income; the forms are on the e-filing portal) and its own slabs."),
                ("Two regimes", "The new regime is the default (section 202) and an HUF may opt out. The new regime has no deductions; the old has 80C and 80D, with a ₹2.5 lakh basic exemption, and no age-based higher exemption."),
                ("No rebate", "The rebate that makes tax nil up to ₹12 lakh (section 156) is for resident individuals only. An HUF pays tax above its basic exemption."),
                ("Compared with the karta", "Income that would otherwise sit in the karta’s return is taxed at the karta’s top rate. The HUF’s exemption and lower slabs make the difference.")])),
            ("Setting up and running an HUF", ui.bullets([
                "An HUF is a family under Hindu law (Hindu, Jain, Sikh and Buddhist families; daughters are equal coparceners). It arises from the family, not from registration.",
                "Write an HUF deed naming the karta (head) and members, as a record. Get a PAN in the HUF’s name and open a bank account in its name, operated by the karta.",
                "Give it income of its own: ancestral property, inherited assets, gifts from relatives, and what its own investments earn.",
                "File its return every year and keep its accounts apart from the karta’s own. Check the details of your family’s case with a chartered accountant."])),
            ("The traps", ui.bullets([
                "<b>Putting your own property into the HUF.</b> Income from it is still taxed as yours (section 99(3)), whether you throw it into the common stock, impress it with the family’s character or transfer it without adequate consideration. The tool shows no saving in that case.",
                "<b>Your salary</b> and your own business income can’t be routed through the HUF.",
                "<b>Partition.</b> On a partition, what a member’s spouse receives from property you converted is clubbed back with you. Total partition ends the HUF.",
                "<b>Gifts to an HUF.</b> A gift from a member is exempt, but see the clubbing rule above. A gift from a non-member who is not a relative is taxable above ₹50,000."])),
            ("A worked example", "<p>An HUF earns ₹5 lakh of interest. In the new regime its tax is ₹5,000 on the slice between ₹4 lakh and ₹5 lakh, plus cess: ₹5,200. "
                                 "In the karta’s hands, with ₹24 lakh already taxed, the same ₹5 lakh would cost ₹1,56,000, so the HUF saves ₹1,50,800.</p>"),
            ("Questions", ui.faq([
                ("Can an HUF claim 80C?", "Yes, in the old regime: up to ₹1.5 lakh. PPF cannot be opened in an HUF’s name."),
                ("Is the HUF’s health insurance limit the same?", "Under section 126(5), up to ₹25,000 for insurance on any member, or ₹50,000 if a covered member is a senior citizen."),
                ("Who pays the tax?", "The HUF, from its own account. It has its own PAN, its own advance tax dates and its own refunds."),
            ])),
        ],
        sources=[ACT, ACT_EG, EFILE],
        verified=VERIFIED,
    )
