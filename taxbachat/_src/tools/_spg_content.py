"""Words for the salary pages: three paragraphs and three questions for each salary, written for that salary.
Placeholders in braces are filled from the site's own tax engine by salary_pages.py:
{L} salary, {ti} new-regime taxable income, {slabT} tax at slab rates, {tax} final tax, {tds} per month, {take} take-home per month,
{old0} old regime with no deductions, {old80c} with 80C, {old80dn} with 80C, 80D and NPS, {oldloan} with the home loan too,
{be} old-regime deductions needed to match the new regime, {mr} tax on the next rupees, {raise1} extra tax on a Rs 1 lakh raise,
{nps} tax an employer NPS gift of 14% of basic would save, {p24} the 2024-25 tax on the same pay, {head} room left below
Rs 12.75 lakh, {eff} tax as a share of salary, {sur} surcharge, {cess} cess."""

# The Budget figures these words were written for (salary_pages.written_for(), from static/tax.js). When tax.js
# changes, the build prints a Warning: the figures in braces follow by themselves, but reread each salary's sentences
# (which slab a salary is in, worked sums such as "₹25,000 over the rebate limit"), then set this to the new line.
WRITTEN_FOR = ("2026-27: rebate up to ₹60,000 on taxable income to ₹12 lakh, standard deduction ₹75,000 (old ₹50,000), "
               "80C ₹1.5 lakh, 80D ₹25,000, NPS ₹50,000, home loan ₹2 lakh; new slabs 0% from 0 lakh, 5% from 4 lakh, "
               "10% from 8 lakh, 15% from 12 lakh, 20% from 16 lakh, 25% from 20 lakh, 30% from 24 lakh")

C = {}

C[500000] = dict(
    ps=[
        "A {L} salary is taxed on {ti} once the {std} standard deduction comes off. Only the ₹25,000 above ₹4 lakh "
        "falls in a slab, at 5%, so the tax before rebate is {slabT}. The section 87A rebate (now section 156) removes "
        "all of it. You pay {tax} in the new regime and {old0} in the old.",
        "Nil tax is not the same as no return. Your taxable income is above the ₹4 lakh basic exemption of the new "
        "regime, and the duty to file a return looks at income before the rebate. File even though nothing is due: "
        "it is also how you claim back any TDS your employer or a bank took by mistake.",
        "There is nothing here for deductions to save. The old regime is also nil, because taxable income of ₹4.5 lakh "
        "sits inside its ₹5 lakh rebate limit. Locking up {c80} under 80C for tax would save ₹0; save in EPF or a "
        "PPF only if you want the savings.",
    ],
    faq=[
        ("Do I have to file a return if tax on ₹5 lakh is nil?", "Yes, if your total income is above the basic exemption "
         "(₹4 lakh in the new regime, ₹2.5 lakh in the old). The rebate cancels tax; it does not cancel the duty to file. "
         "At this salary a return also gets back any TDS cut elsewhere, such as on fixed deposit interest."),
        ("Will my employer deduct TDS on ₹5 lakh?", "No tax is due, so no tax should be deducted from salary. If TDS appears on "
         "your payslip, check that the employer has the right regime for you and claim the excess as a refund."),
        ("Which is better at ₹5 lakh, old or new?", "Both are nil, so pick on convenience. The new regime needs no proofs. "
         "The old one only matters if your salary rises past ₹5.5 lakh, where its rebate stops."),
    ])

C[600000] = dict(
    ps=[
        "On a {L} salary your taxable income is {ti}. The slabs charge {slabT} (5% on the ₹1.25 lakh above ₹4 lakh) and the "
        "rebate under section 87A (now 156) takes all of it back, so the new regime costs {tax}. You have ₹6.75 lakh of "
        "room before the first rupee of tax.",
        "The old regime is where ₹6 lakh hurts: after its {stdO} standard deduction your taxable income is ₹5.5 lakh, "
        "which is over the ₹5 lakh limit for the old rebate. There is no marginal relief in the old regime, so you "
        "pay the full {old0}. Only with 80C of {c80} does the old regime come back to {old80c}.",
        "That is why ₹6 lakh earners need not chase investment proofs: the new regime gets you to nil without spending "
        "a rupee. Your take-home is {take} a month once 12% EPF on an assumed 50% basic is taken out, and there is no TDS.",
    ],
    faq=[
        ("Is a ₹6 lakh salary taxable?", "It is taxable income of ₹5.25 lakh in the new regime, but the rebate brings the tax to nil, "
         "so you pay nothing. Salary only turns into tax above {nil}."),
        ("What happens if my employer assumes the old regime?", "TDS would be computed on the old regime and could be about "
         "{old0} a year with no proofs. You get it back as a refund when you file, or tell the employer to use the new regime."),
        ("Can I switch regime when I file the return?", "Yes. A salaried person with no business income can choose the "
         "old or new regime each year in the return, whichever the employer used. At ₹6 lakh the new regime is nil, so it wins."),
    ])

C[700000] = dict(
    ps=[
        "A {L} salary gives taxable income of {ti}. Slab tax is {slabT} and the rebate cancels it, so you owe {tax}. "
        "The old regime, with no deductions, would charge {old0}; it takes {c80} under 80C to bring that down to {old80c}.",
        "Many people still quote ₹7 lakh as the no-tax limit. That was true in tax years 2023-24 and 2024-25, when the "
        "rebate stopped at taxable income of ₹7 lakh. From 2025-26 the limit is {reb} of taxable income, so the "
        "same ₹7 lakh salary that was nil in 2023-24 stays nil now with ₹5.75 lakh to spare.",
        "At this pay the monthly bill is a decision about EPF, not tax. With 12% of an assumed 50% basic going to EPF your "
        "take-home is {take} a month. If an old calculator tells you to invest {c80} to save tax at ₹7 lakh, it "
        "is out of date for 2026-27.",
    ],
    faq=[
        ("Is ₹7 lakh still the income tax limit?", "No. It was the rebate limit until 2024-25. For 2026-27 the rebate covers taxable "
         "income up to {reb} in the new regime, which means salary up to {nil}."),
        ("Do I need to invest in 80C at ₹7 lakh?", "Not for tax. The new regime is already nil, and the old regime with full 80C "
         "is also {old80c}. Invest for your own goals, not to save tax."),
        ("Does ₹7 lakh CTC mean ₹7 lakh gross salary?", "Not always. CTC can include employer EPF, gratuity and insurance. "
         "Tax is on gross salary taxable in your hands, so check the payslip. Either way a CTC of ₹7 lakh is nil tax."),
    ])

C[800000] = dict(
    ps=[
        "A {L} salary leaves {ti} of taxable income. Slab tax is {slabT}, all of it covered by the rebate, so the new "
        "regime costs {tax}. Compare 2024-25: the same pay would have cost {p24}, because the rebate then ended at ₹7 lakh.",
        "The old regime is the expensive choice here. With no deductions it charges {old0}; adding 80C of {c80} gives {old80c} "
        "and 80C, 80D and NPS together {old80dn}. Only with a home loan as well does it reach {oldloan}. Nothing in the old "
        "regime beats a bill of zero.",
        "Your take-home is {take} a month after 12% EPF on an assumed 50% basic. Your room before tax begins is "
        "{head}, so a bonus or increment that keeps the salary under {nil} stays free of tax.",
    ],
    faq=[
        ("How much tax was due on ₹8 lakh before?", "In 2024-25 the same salary cost {p24} in the new regime, since the "
         "rebate stopped at ₹7 lakh of taxable income. The rebate now reaches {reb}."),
        ("Is the old regime ever better at ₹8 lakh?", "No. The old regime cannot go below nil, and the new regime is already "
         "nil. Even a {home} home loan interest claim leaves the old regime at {oldloan} here."),
        ("What if I also earn interest on savings?", "Interest is added to your income and taxed at slab rates. With "
         "taxable income of {ti} you can add about {head} of other income before any tax appears."),
    ])

C[900000] = dict(
    ps=[
        "On a {L} salary the taxable income is {ti}. The slabs give {slabT} of tax, and the rebate cancels it in full, "
        "so the new regime costs {tax}. Under the old regime the figure is {old0} with no deductions.",
        "A ₹9 lakh earner in the old regime cannot match nil: 80C, 80D and NPS together still leave {old80dn}. "
        "HRA for a metro renter helps the old regime, but it would take a very high rent to wipe out the rest, so "
        "the question of which regime wins only opens up above {nil} of salary.",
        "Monthly take-home is {take} after EPF on an assumed 50% basic. The ₹3.75 lakh left below the {nil} line "
        "means a promotion to ₹12 lakh next year changes nothing in the tax column.",
    ],
    faq=[
        ("Why is tax nil on ₹9 lakh when slab tax is {slabT}?", "The rebate under section 87A (now 156) is the lesser of "
         "the tax and {rmax} for taxable income up to {reb}. Here the tax is the smaller figure, so all of it is rebated."),
        ("Do I pay cess on ₹9 lakh?", "Cess is 4% of tax after the rebate. The tax after rebate is nil, so the cess is nil too."),
        ("Does the employer’s EPF count as my salary?", "Employer EPF is not part of the gross salary you are taxed on, up to "
         "limits set for employer contributions. Your own 12% comes out of take-home; this page assumes it."),
    ])

C[1000000] = dict(
    ps=[
        "A {L} salary leaves taxable income of {ti}. The slabs total {slabT}, which the rebate under section 87A "
        "(now 156) removes, so the new regime costs {tax}. This is the figure people usually expect to be heavy, "
        "and in the new regime it is nil.",
        "The old regime is the costly one at ₹10 lakh: {old0} with no deductions, {old80c} with 80C, and {old80dn} "
        "with 80D and NPS as well. Even a {home} home-loan interest claim on top leaves {oldloan}. In 2024-25 the new "
        "regime would also have charged {p24} on this pay.",
        "Your room under the nil-tax line is {head}. A ₹10 lakh job paying ₹2.5 lakh more next year still pays no tax. "
        "Take-home is {take} a month after EPF at 12% of an assumed 50% basic.",
    ],
    faq=[
        ("Is ₹10 lakh salary tax-free?", "In the new regime, for a resident, yes: taxable income is ₹9.25 lakh, "
         "under the {reb} rebate limit. In the old regime you would pay {old0} with no deductions."),
        ("Which regime should a ₹10 lakh earner pick?", "The new regime. It is nil, and no set of old-regime deductions "
         "on this page gets the old regime below {oldloan}."),
        ("Will my take-home change if I move to the new regime?", "Your take-home rises by the TDS you no longer pay, here up to "
         "{old0} a year against the old regime without deductions, but you lose the old tax breaks."),
    ])

C[1100000] = dict(
    ps=[
        "On a {L} salary taxable income is {ti} and slab tax is {slabT}. The rebate removes all of it, so the new "
        "regime costs {tax}. You are {head} below the {nil} salary where tax begins.",
        "That headroom is shared with every other source taxed at slab rates. Fixed deposit interest, rent after the "
        "30% deduction and a side income all add to taxable income, and ₹1.75 lakh of them is the most you can add "
        "before the rebate runs out. Capital gains taxed at special rates do not get the rebate.",
        "The old regime charges {old0} with no deductions and {oldloan} with 80C, 80D, NPS and a {home} home loan. "
        "Take-home is {take} a month after EPF on an assumed 50% basic.",
    ],
    faq=[
        ("Can I earn more than ₹11 lakh and still pay no tax?", "Yes, up to {nil} of salary in the new regime, "
         "because the standard deduction takes {std} off and the rebate covers taxable income up to {reb}."),
        ("Does FD interest push me over the limit?", "It adds to taxable income. With {ti} taxable you can take about {head} "
         "of interest and other slab income before tax appears."),
        ("Do short-term capital gains on shares get the rebate?", "No. The rebate is not available against tax on gains "
         "taxed at special rates such as 20% on short-term equity gains. Salary income can still use it."),
    ])

C[1200000] = dict(
    ps=[
        "A {L} salary is the figure people confuse with the {reb} rebate limit. The limit is on taxable income, and "
        "your taxable income is {ti} after the {std} standard deduction. Slab tax is {slabT}, the rebate cancels it, "
        "and you pay {tax}.",
        "You have {head} of room left, and it runs out quickly. A raise of ₹1 lakh takes you to ₹13 lakh and "
        "{raise1} of tax, because the rebate then fades through marginal relief. Plan raises and bonuses with that "
        "in mind: the first ₹75,000 is free, the next ₹25,000 is not.",
        "The old regime is not close here: {old0} with no deductions, {old80dn} with 80C, 80D and NPS, and {oldloan} "
        "with a home loan as well. Take-home in the new regime is {take} a month after EPF on an assumed 50% basic.",
    ],
    faq=[
        ("Is ₹12 lakh salary tax-free in 2026-27?", "Yes in the new regime for a resident. Taxable income is ₹11.25 lakh after the "
         "{std} standard deduction, under the {reb} rebate limit. Salary up to {nil} is nil."),
        ("Why do people say {reb} has no tax and {nil} too?", "The {reb} limit is taxable income. For a salaried "
         "person the standard deduction makes that {nil} of salary."),
        ("What if my ₹12 lakh includes a ₹1 lakh bonus?", "Tax is on the total. A ₹12 lakh total is nil; a ₹13 lakh total, "
         "if the bonus comes on top, costs {raise1}."),
    ])

C[1275000] = dict(
    ps=[
        "{nil} is the last salary with no tax: {std} standard deduction leaves exactly {reb} of taxable income, "
        "slab tax is {slabT}, and the rebate under section 87A (now 156) takes all of it. You pay {tax}. This is the "
        "number to know in the new regime.",
        "The next rupee is where marginal relief starts. Above {reb} of taxable income, the tax cannot exceed the "
        "income over {reb}. So at ₹12.85 lakh of salary you pay ₹10,000 plus cess of ₹400, and at ₹13 lakh, ₹26,000. "
        "The next ₹10,000 of salary above this one costs about {mr} of itself in tax.",
        "Other income uses the same room. Interest, rent after the 30% deduction or a side business taxed at slab rates "
        "all count against the {reb}, so a {nil} salary with ₹20,000 of interest is no longer nil. The old regime "
        "charges {old0} with no deductions and {oldloan} with a home loan.",
    ],
    faq=[
        ("Why is the limit {nil} and not {reb}?", "The {reb} is taxable income, and a salaried person deducts "
         "₹75,000 standard deduction first: ₹12,75,000 minus ₹75,000 is ₹12,00,000."),
        ("What if I earn ₹12.76 lakh?", "Tax begins but marginal relief caps it at the income over {reb}. On ₹12,76,000 the "
         "taxable income is ₹12,01,000, so the tax is ₹1,000 plus 4% cess."),
        ("Does the limit include my other income?", "Yes, for income at slab rates, such as interest. Gains taxed at special "
         "rates are outside the rebate. Add them up before assuming nil."),
    ])

C[1300000] = dict(
    ps=[
        "A {L} salary is the first page where tax appears. Taxable income is {ti}. Slab tax is {slabT}, but marginal "
        "relief limits the tax to the ₹25,000 above {reb}, and cess adds ₹1,000. You pay {tax} on a salary that is only "
        "₹25,000 over the nil-tax line.",
        "Look at the in-hand figures. A salary of ₹12.75 lakh leaves you ₹12,75,000 before EPF. A salary of ₹13 lakh, "
        "after {tax} of tax, leaves ₹12,74,000. Between the two, the extra ₹25,000 of salary leaves you ₹1,000 worse off than "
        "the lower salary. Marginal relief stops the tax from rising faster than your pay, not from eating the whole raise.",
        "Marginal relief fades out at about {reliefEnd} of salary, past which the ordinary 15% slab applies. The old regime "
        "is far behind: {old0} with no deductions and {oldloan} with all four. It needs ₹6.87 lakh of deductions above the "
        "standard deduction to match, so the new regime wins.",
    ],
    faq=[
        ("Why do I pay {tax} on ₹13 lakh?", "Taxable income is ₹12.25 lakh, ₹25,000 over the rebate limit. Marginal relief "
         "limits tax to that ₹25,000, and 4% cess adds ₹1,000."),
        ("Why is my take-home lower at ₹13 lakh than at {nil}?", "Because the ₹25,000 of extra salary brings ₹26,000 of tax. "
         "Marginal relief caps the tax at the income above {reb}, plus 4% cess on that, so the cess is the ₹1,000 you lose."),
        ("Is my employer’s TDS the same as this?", "Employers estimate the year’s tax and spread it over the months, so monthly TDS "
         "of about {tds} can change if your pay does. Final tax is settled in your return."),
    ])

C[1400000] = dict(
    ps=[
        "A {L} salary has taxable income of {ti}, which is past the end of marginal relief. Slab tax is {slabT}: "
        "no rebate is left, and cess adds to a total of {tax}. Tax is {eff} of your salary.",
        "The next rupee of salary is taxed at about {mr}. That is the 15% slab plus cess. A ₹1 lakh raise adds {raise1}. "
        "Going from ₹13 lakh to ₹14 lakh adds ₹55,900 of tax, because marginal relief ends on the way and the "
        "slab tax takes over.",
        "This is the salary where the old regime comes nearest. It needs {be} of deductions above the standard deduction, "
        "the smallest figure in this series; but 80C, 80D, NPS and a {home} home loan total {dedAll}, so the old "
        "regime still pays {oldloan}, against {tax} for the new.",
    ],
    faq=[
        ("How much tax on ₹14 lakh salary?", "{tax} in the new regime, with 4% cess, or about {tds} a month. The old regime "
         "charges {old0} with no deductions."),
        ("Why is the old-regime breakeven lowest near ₹14 lakh?", "Because the new regime has just started charging tax, while "
         "the old regime is already at 20% to 30%. The gap is smallest here: {be} of deductions closes it."),
        ("Is HRA enough to make the old regime win?", "Not by itself. A metro renter paying a high rent can add "
         "₹3 lakh or more of HRA exemption; with 80C, 80D and NPS ({ded3}) that comes close to the {be} breakeven. "
         "Use the breakeven finder with your own rent."),
    ])

C[1500000] = dict(
    ps=[
        "On a {L} salary, taxable income is {ti}. Slabs charge {slabT}, with no rebate left, and cess brings the "
        "total to {tax}: {eff} of your salary, or about {tds} a month in TDS. This is one of the most searched salaries, "
        "and it is a new-regime story.",
        "To make the old regime cost the same you need {be} of deductions beyond the standard deduction. 80C of {c80}, "
        "80D of {d80} and NPS of {nps1b} give {ded3}; a {home} home loan makes {dedAll}; HRA has to supply "
        "the rest. Without HRA the old regime costs {oldloan} to the new regime’s {tax}.",
        "Every ₹1 lakh you add costs {raise1}, since you are in the 15% slab, and take-home in the new regime is "
        "{take} a month after EPF on an assumed 50% basic. If your employer offers NPS contributions, 14% of basic "
        "(₹7.5 lakh basic assumed here) can come off in the new regime: tax saved, about {nps}.",
    ],
    faq=[
        ("How much tax on ₹15 lakh salary in 2026-27?", "{tax} in the new regime including cess. The old regime costs {old0} "
         "with no deductions and {oldloan} with the full set on this page."),
        ("What is the monthly TDS on ₹15 lakh?", "About {tds} a month in the new regime. Your employer may smooth it out and "
         "adjust in the last months when proofs or bonuses arrive."),
        ("How much deduction does the old regime need at ₹15 lakh?", "{be} above the old-regime standard deduction. "
         "Anything less leaves the new regime cheaper."),
    ])

C[1600000] = dict(
    ps=[
        "On a {L} salary, taxable income is {ti}. Tax is {slabT} at slab rates and {tax} with cess: {eff} of salary, "
        "about {tds} a month. Your income is near the top of the 15% slab, which ends at ₹16 lakh of taxable income "
        "or ₹16.75 lakh of salary.",
        "That edge matters for raises. A ₹1 lakh raise from here costs {raise1}, because part of it crosses into the 20% "
        "slab: ₹75,000 is taxed at 15% and ₹25,000 at 20%, plus cess. The old regime needs {be} of deductions to match "
        "the new, and with a home loan, 80C, 80D and NPS it still pays {oldloan}.",
        "Take-home in the new regime is {take} a month after EPF on an assumed 50% basic. Employers’ NPS at 14% of basic is "
        "allowed in the new regime, and on an assumed ₹8 lakh basic it saves about {nps} of tax.",
    ],
    faq=[
        ("How much tax is on ₹16 lakh salary?", "{tax} in the new regime. The old regime pays {old0} without deductions."),
        ("When does the 20% slab start?", "At ₹16 lakh of taxable income, which is ₹16.75 lakh of salary after the standard "
         "deduction. At ₹16 lakh of salary you are still wholly inside the 15% slab."),
        ("Is it worth switching to the old regime at ₹16 lakh?", "Only with at least {be} of old-regime deductions above the "
         "standard deduction, such as HRA, 80C, 80D, NPS and home-loan interest together."),
    ])

C[1800000] = dict(
    ps=[
        "An {L} salary puts taxable income at {ti}, inside the 20% slab. Slab tax is {slabT}, and with cess you pay "
        "{tax}: {eff} of salary and about {tds} a month. The next rupee costs {mr}.",
        "The old regime has to find {be} of deductions to equal that. The usual set (80C {c80}, 80D {d80}, NPS "
        "{nps1b}, home-loan interest {home}) is {dedAll}. HRA can cover the rest only for someone who pays a high rent in "
        "a big city. Without it, the old regime costs {oldloan} against {tax}.",
        "A ₹18 lakh salary is where employer NPS starts to matter. In the new regime your employer’s contribution of "
        "up to 14% of basic is deductible. On an assumed basic of ₹9 lakh that is ₹1.26 lakh and saves about {nps} of tax, "
        "which the old regime’s extras cannot match without paying for them yourself.",
    ],
    faq=[
        ("How much tax on ₹18 lakh salary?", "{tax} in the new regime, about {tds} a month. The old regime without deductions pays {old0}."),
        ("Does a bonus change this?", "Anything added to your salary is taxed at the next rate, about {mr}. A ₹2 lakh "
         "bonus adds roughly ₹41,600 of tax at that rate, so plan for the net, not the gross."),
        ("What take-home should I expect?", "About {take} a month after tax and 12% EPF on an assumed 50% basic. Professional "
         "tax and employer contributions are not in that figure."),
    ])

C[2000000] = dict(
    ps=[
        "A {L} salary has taxable income of {ti}, which is close to the top of the 20% slab. Slabs charge {slabT}, "
        "and cess takes the total to {tax}: {eff} of salary, about {tds} a month. A ₹1 lakh raise costs {raise1}, "
        "because the last ₹25,000 of it crosses the 25% line, which starts at ₹20.75 lakh of salary.",
        "The old regime would need {be} of deductions to match. ₹20 lakh is where the numbers in the table above are "
        "easy to read: no combination of 80C, 80D, NPS and a {home} home loan gets the old regime below {oldloan}, "
        "while the new costs {tax}.",
        "Take-home is {take} a month in the new regime after 12% EPF on an assumed 50% basic. If your employer funds NPS "
        "at 14% of that ₹10 lakh basic (₹1.4 lakh), the new regime allows the deduction and saves about {nps}.",
    ],
    faq=[
        ("How much tax on ₹20 lakh salary in 2026-27?", "{tax} in the new regime, or {old0} in the old regime without deductions."),
        ("Is ₹20 lakh in the 30% slab?", "No. Your taxable income is {ti}, which is in the 20% slab. The 30% slab starts at "
         "₹24 lakh of taxable income, ₹24.75 lakh of salary."),
        ("Can I reduce tax on ₹20 lakh?", "In the new regime, mainly through employer NPS (up to 14% of basic) and not much else. "
         "In the old regime, through 80C, 80D, NPS, HRA and home-loan interest, which need {be} to break even."),
    ])

C[2200000] = dict(
    ps=[
        "A {L} salary has taxable income of {ti} and lands in the 25% slab, which runs from ₹20 lakh to ₹24 lakh of "
        "taxable income. Slab tax is {slabT} and the total with cess is {tax}: {eff} of salary, about {tds} a month. "
        "The next rupee costs {mr}.",
        "The old regime wins only with {be} of deductions above the standard deduction. The standard set, with a "
        "{home} home loan, is {dedAll}, so on those the old regime pays {oldloan}. HRA adds the rest only for "
        "a large rent.",
        "At this pay, small changes in your pay structure are worth more. A ₹1 lakh raise costs {raise1}. Employer "
        "NPS at 14% of an assumed ₹11 lakh basic would save about {nps} in the new regime. Take-home is {take} a month "
        "after 12% EPF on an assumed 50% basic.",
    ],
    faq=[
        ("How much tax on ₹22 lakh salary?", "{tax} with cess in the new regime, about {tds} a month."),
        ("Is the old regime ever cheaper at ₹22 lakh?", "Yes, if deductions beyond the standard deduction reach {be}. With the "
         "standard set on this page ({dedAll}) it is not."),
        ("When do I reach the 30% slab?", "At ₹24 lakh of taxable income. For a salaried person that is ₹24.75 lakh of salary, "
         "about ₹2.75 lakh above ₹22 lakh."),
    ])

C[2400000] = dict(
    ps=[
        "A {L} salary has taxable income of {ti}, ₹75,000 under the ₹24 lakh line where the 30% slab begins. "
        "Slab tax is {slabT} and the total with cess is {tax}: {eff} of salary and about {tds} a month. "
        "Your next ₹10,000 costs {mr} until you cross that line.",
        "A ₹1 lakh raise here costs {raise1}, since part of it is taxed at 30%. Plan a promotion with that in mind: "
        "the next slab is also the last. From ₹24.75 lakh of salary every extra rupee is taxed at 31.2% with cess "
        "(until surcharge starts at ₹50.75 lakh).",
        "The old regime needs {be} of deductions to match. Without HRA, the usual set is {dedAll} and leaves the old "
        "regime at {oldloan} against {tax}. Employer NPS at 14% of an assumed ₹12 lakh basic saves about {nps} in the new regime.",
    ],
    faq=[
        ("How much tax on ₹24 lakh salary?", "{tax} in the new regime including cess, about {tds} a month. The old regime "
         "pays {old0} with no deductions."),
        ("Am I in the 30% slab at ₹24 lakh?", "Not yet. The slab begins at ₹24 lakh of taxable income, which is ₹24.75 lakh of salary."),
        ("What take-home should I plan for?", "About {take} a month after tax and 12% EPF on an assumed 50% basic."),
    ])

C[2500000] = dict(
    ps=[
        "A {L} salary has taxable income of {ti}, so you have just crossed ₹24 lakh into the 30% slab: only ₹25,000 "
        "of your income is taxed at 30%, but every extra rupee from here is. Slabs total {slabT}, and cess brings tax to "
        "{tax}, which is {eff} of salary or about {tds} a month.",
        "From here on the new regime’s advantage over the old regime with no deductions is a fixed amount: both "
        "now charge 30% on the top slice, and the new regime’s lower slabs below are worth ₹2.5 lakh. The breakeven "
        "stays near ₹8 lakh of deductions ({be} on this page), however much you earn above ₹25 lakh.",
        "So the question at ₹25 lakh is whether you really can claim ₹8 lakh. The standard set is {dedAll}, "
        "leaving the old regime at {oldloan} against {tax}. HRA on a ₹50,000 monthly rent could add a couple of lakh "
        "but not all of it.",
    ],
    faq=[
        ("How much tax on ₹25 lakh salary?", "{tax} in the new regime with cess, about {tds} a month. The old regime without "
         "deductions pays {old0}."),
        ("Why does the breakeven stay near ₹8 lakh above ₹25 lakh?", "Both regimes tax the top slice at 30%, so the gap "
         "between them stops growing. The ₹8 lakh is the size of deductions that closes the fixed gap."),
        ("Is there surcharge at ₹25 lakh?", "No. Surcharge applies only when total income is above ₹50 lakh."),
    ])

C[3000000] = dict(
    ps=[
        "A {L} salary has taxable income of {ti}, and most of your last ₹5 lakh is taxed at 30%. Slab tax is {slabT} "
        "and tax with cess is {tax}: {eff} of salary, about {tds} a month. A ₹1 lakh raise costs {raise1}.",
        "No surcharge applies; it starts above ₹50 lakh of income. The old regime with no deductions pays {old0}, "
        "₹2.5 lakh more than the new regime. The standard set ({dedAll}) leaves the old regime at {oldloan}; "
        "it needs {be} of deductions to break even.",
        "At ₹30 lakh, bonus and stock income matter. Anything added is taxed at {mr}, so a ₹5 lakh bonus costs about "
        "₹1.56 lakh in tax. Take-home is {take} a month after 12% EPF on an assumed 50% basic; employer NPS at 14% of "
        "basic would save about {nps}.",
    ],
    faq=[
        ("How much tax on ₹30 lakh salary?", "{tax} in the new regime, about {tds} a month in TDS."),
        ("How much of a ₹5 lakh bonus do I keep?", "At {mr} on the extra income, about 69 paise of each rupee. "
         "A ₹5 lakh bonus leaves around ₹3.44 lakh."),
        ("Do I need to pay advance tax?", "Not on salary alone, since the employer deducts TDS. Advance tax applies if tax "
         "due after TDS is ₹10,000 or more, for example from rent, interest or capital gains."),
    ])

C[3500000] = dict(
    ps=[
        "A {L} salary has taxable income of {ti}. The slabs charge {slabT} and cess brings it to {tax}: {eff} of salary, "
        "about {tds} a month. Your marginal rate is {mr}, and it stays there until surcharge starts at ₹50.75 lakh of salary.",
        "At this pay the old regime is ₹2.5 lakh costlier with no deductions ({old0}), and with all four deductions "
        "on this page it is still {oldloan}. The new regime stays ahead unless you can claim {be}: that is ₹8 lakh above "
        "the standard deduction.",
        "A raise of ₹1 lakh costs {raise1}. Take-home is {take} a month after 12% EPF on an assumed 50% basic. "
        "If your employer funds NPS at 14% of basic, about ₹2.45 lakh on an assumed ₹17.5 lakh basic, the new regime "
        "allows it and saves about {nps}.",
    ],
    faq=[
        ("How much tax on ₹35 lakh salary?", "{tax} in the new regime including cess, about {tds} a month."),
        ("Is there a surcharge at ₹35 lakh?", "No. Surcharge starts above ₹50 lakh of total income. Until then your "
         "marginal rate is {mr}."),
        ("How are ESOP or RSU gains taxed on top?", "As salary perquisite at your slab rate when they vest or are exercised, "
         "so at {mr} on the extra. Use the ESOP and RSU calculators for the detail."),
    ])

C[4000000] = dict(
    ps=[
        "A {L} salary has taxable income of {ti}. Tax is {slabT} at slab rates and {tax} with cess: {eff} of salary and "
        "about {tds} a month. Your next rupee is taxed at {mr}.",
        "You are ₹10.75 lakh from the first surcharge line, which starts above ₹50 lakh of taxable income, so a "
        "₹40 lakh salary plus a large bonus can cross it. The old regime charges {old0} with no deductions; the new "
        "regime beats it by ₹2.5 lakh before deductions.",
        "To close that gap the old regime needs {be} of deductions. The standard set on this page is {dedAll} and "
        "leaves {oldloan}. Take-home is {take} a month after 12% EPF on an assumed 50% basic.",
    ],
    faq=[
        ("How much tax on ₹40 lakh salary?", "{tax} in the new regime, with cess, about {tds} a month."),
        ("When does surcharge start?", "On total income above ₹50 lakh. For salary that is about ₹50.75 lakh. "
         "At ₹40 lakh you have ₹10.75 lakh of room."),
        ("Is the old regime better with a home loan?", "A {home} interest claim helps, but with 80C, 80D and NPS "
         "the old regime still costs {oldloan} against {tax}."),
    ])

C[5000000] = dict(
    ps=[
        "A {L} salary is just under the surcharge line: taxable income is {ti}, below ₹50 lakh, so there is no "
        "surcharge. Tax is {slabT} at slab rates and {tax} with cess, {eff} of salary and about {tds} a month.",
        "The line is close. Surcharge of 10% begins above ₹50 lakh of total income, so for salary alone it begins "
        "at ₹50.75 lakh. A ₹1 lakh raise costs {raise1}, well above the usual ₹31,200, because for a stretch past the line marginal "
        "relief makes tax plus surcharge rise almost rupee for rupee with income.",
        "The new regime’s edge over the old without deductions is ₹2.5 lakh ({old0} against {tax}). The standard "
        "set gives the old regime {oldloan}. At this level, think about spreading bonuses or stock vesting across years "
        "so as not to cross ₹50 lakh in one year.",
    ],
    faq=[
        ("Do I pay surcharge on ₹50 lakh salary?", "No. Taxable income is {ti}, under ₹50 lakh. Surcharge starts above that."),
        ("How much tax on ₹50 lakh salary?", "{tax} in the new regime, about {tds} a month."),
        ("What happens just above the line?", "Surcharge is 10% of tax, but marginal relief means tax plus surcharge "
         "cannot rise by more than the income above ₹50 lakh."),
    ])

C[7500000] = dict(
    ps=[
        "A {L} salary has taxable income of {ti}, so you pay a surcharge of 10% on the tax: {sur}. Slab tax is {slabT}, "
        "cess is {cess}, and total tax is {tax}, which is {eff} of salary or about {tds} a month.",
        "Surcharge brings your marginal rate to {mr}. A ₹1 lakh raise costs {raise1}. The next line is at ₹1 crore of "
        "taxable income, ₹1.0075 crore of salary, where surcharge goes to 15%. The new regime caps surcharge at 25%, "
        "the old goes to 37% above ₹5 crore.",
        "The old regime with no deductions costs {old0}, over ₹2.7 lakh more than the new regime. Even with the full set "
        "of deductions it costs {oldloan}. Take-home is {take} a month after 12% EPF on an assumed 50% basic.",
    ],
    faq=[
        ("How much tax on ₹75 lakh salary?", "{tax} in the new regime, including ₹1,80,750 surcharge and cess."),
        ("What is the surcharge rate at ₹75 lakh?", "10% of the tax, because income is between ₹50 lakh and ₹1 crore."),
        ("Is the old regime better at ₹75 lakh?", "Only with about ₹8 lakh of deductions above the standard deduction."),
    ])

C[10000000] = dict(
    ps=[
        "A {L} salary has taxable income of {ti}, just under ₹1 crore. Slab tax is {slabT}, surcharge at 10% is {sur}, "
        "cess is {cess} and total tax is {tax}: {eff} of salary, about {tds} a month.",
        "You are ₹75,000 below the 15% surcharge line. At ₹1.0075 crore of salary taxable income passes ₹1 crore and "
        "surcharge rises from 10% to 15%, with marginal relief so tax does not rise by more than the extra income. A "
        "₹1 lakh raise from ₹1 crore costs {raise1}.",
        "The old regime charges {old0} with no deductions and {oldloan} with the standard set, so the new regime saves "
        "over ₹1.2 lakh even then. It takes about ₹8 lakh of deductions ({be}) to break even. Take-home is {take} a month "
        "after 12% EPF on an assumed 50% basic.",
    ],
    faq=[
        ("How much tax on ₹1 crore salary?", "{tax} in the new regime, with surcharge and cess."),
        ("Is the 15% surcharge payable at ₹1 crore salary?", "No. Taxable income is ₹99.25 lakh, under ₹1 crore. "
         "Surcharge is 10%. It becomes 15% above ₹1.0075 crore of salary."),
        ("What is the maximum surcharge in the new regime?", "25%, above ₹2 crore of income. The old regime goes to 37% above ₹5 crore."),
    ])
