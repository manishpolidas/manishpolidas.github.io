"""Capital gain advance tax catch-up (round 76, English only): several gains during the year, on top of regular income and
the advance tax already paid: what to pay by each date left, and the interest already fixed. The advance tax calculator's
late-gain panel takes one gain on its own; this page takes them together with everything else. Script:
static/t/cg-catchup.js. Tests: tests/cg_catchup.json. CSS prefix: cc-. Dates and interest: TB.itax (t/itax-lib.js).

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 403(3), 404 (page 432); 406(2) (page 433): a person "may increase or reduce the amount of advance tax ... in the
    remaining instalment or instalments"; 408 (page 434): the dates, and tax paid by 31 March counts as advance tax.
  - Section 425(4) (page 448): no interest where the shortfall is from "(i) capital gains" or "(iv) dividend income" (not section 2(40)(e): 425(6)) and the assessee "has paid in
    full, the tax payable on the said income had such income been part of total income, in any of the remaining instalments
    of advance tax, if any, or by the 31st day of March of the tax year".
  Finance Act 2026, sections 94 and 95 change only the tax-credit clause of sections 424 and 425.
Not settled by the text, so both figures are shown: a gain made before a missed date whose tax is paid later but by
31 March. By date it counts at the missed date; by the words of 425(4)(b) it does not."""
import config as C

SLUG = "capital-gain-advance-tax-catchup"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: sections 403, 404, 406 and 408, advance tax (Gazette pages 432 to 434); section 424, interest on "
       "low advance tax (pages 445 to 446); section 425, interest on late instalments and the relief for capital gains "
       "(pages 447 to 448)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, sections 94 and 95: change only the tax-credit clause of sections 424 and 425",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".cc-l{margin:6px 0 0;padding-inline-start:20px}.cc-l li{margin:4px 0}"

KINDS = [("est", "Shares or equity funds, short-term"), ("elt", "Shares or equity funds, long-term"),
         ("lt", "Other long-term gain (property, gold)"), ("st", "Other short-term gain, at slab rates"),
         ("div", "Dividend")]


def tools(ui):
    fs, seg, fld, sel = ui.fs, ui.seg, ui.fld, ui.sel
    row = (sel("gk_{i}", "What came in", KINDS, pick="est")
           + ui.date("gd_{i}", "Date of sale or dividend", "A planned one works too")
           + fld("ga_{i}", "Gain or dividend", "A gain is after costs and any losses set off", "2,00,000"))
    form = (ui.rep("gain", "Your gains and dividends this year", row, label="Item", add="Add another", most=20, least=1)
            + fs("The rest of your income",
                 fld("sal", "Salary or pension", "Before the standard deduction", "0")
                 + fld("oth", "Interest, rent, business profit and other income", "Everything else taxed at slab rates", "20,00,000")
                 + fld("ded", "Deductions you can claim", "Mostly old regime", "0")
                 + fld("tds", "TDS and TCS for the whole year", "On all income, the sales included", "1,00,000")
                 + seg("reg", "Tax regime", [("new", "New"), ("old", "Old")], p="regime"))
            + fs("Advance tax you have already paid",
                 fld("p1", "By 15 June 2026", "", "0") + fld("p2", "16 June to 15 September 2026", "", "0")
                 + fld("p3", "16 September to 15 December 2026", "", "0")
                 + fld("p4", "16 December 2026 to 15 March 2027", "", "0") + fld("p5", "16 to 31 March 2027", "", "0"))
            + fs("About you",
                 fld("age", "Age on 31 March 2027", "", "40", p="age")
                 + seg("res", "Residence for tax", [("res", "Resident"), ("nr", "Non-resident")])
                 + sel("biz", "Business or professional income?",
                       [("no", "No"), ("yes", "Yes"), ("pre", "Yes, on presumptive tax (section 58, old 44AD or 44ADA)")], pick="no")
                 + ui.date("asof", "Work it out as on", "Leave blank for today")))
    return [dict(
        slug=SLUG,
        group="tax", also=["invest"], order=14, who=["inv", "home"],
        name="Capital gain advance tax catch-up",
        title=f"Capital gain advance tax catch-up: what to pay now, FY {C.TAX_YEAR}",
        blurb="Sold shares or a flat, or got a dividend, after an advance tax date? See the extra tax, the date to pay it by and any interest already fixed.",
        keywords=["advance tax on capital gains", "capital gain after september", "missed advance tax capital gain", "234c capital gains",
                  "section 425(4)", "advance tax on property sale", "advance tax on shares sold", "31 march advance tax", "ltcg advance tax", "advance tax on dividend"],
        h1="Capital gain advance tax catch-up",
        desc=f"Sold shares, funds, gold or property during FY {C.TAX_YEAR}? See the extra advance tax on your gains, when to pay it "
             "and the interest already fixed.",
        lede="Nobody can pay advance tax in June on a sale made in November. Enter each gain or dividend with its date, your other income and "
             "what you have paid, and see what to pay by each date left. Nothing leaves your browser.",
        form=form, scripts=["t/itax-lib.js"], script="t/cg-catchup.js", css=CSS, layout="stack",
        example={"gk_1": "elt", "gd_1": "2026-11-10", "ga_1": "625000", "gk_2": "est", "gd_2": "2027-01-20", "ga_2": "100000",
                 "oth": "2000000", "tds": "108000", "p1": "15000", "p2": "30000", "age": "40", "asof": "2026-12-27"},
        empty="Enter each gain or dividend with its date, and your other income for the year.",
        out_title="Your catch-up payment",
        next=[("advance-tax-calculator", "Advance tax by date, on regular income"),
              ("interest-234-calculator", "The interest in detail, once every payment is known"),
              ("capital-gain-type-finder", "Is my gain short-term or long-term?"),
              ("advance-tax-payment-log", "Log each payment against the dates", "en")],
        related=["advance-tax", "advance-tax-by-15-march", "no-advance-tax-for-seniors"],
        assume=f"Information, not advice. Tax year {C.TAX_YEAR}, an individual. Sales are taxed at the rates for gains from "
               "23 July 2024. Crypto, lottery winnings and property gains taxed with indexation are left out.",
        sections=[
            ("How the catch-up works", ui.steps([
                ("Regular income keeps its dates", "Tax on salary, interest, rent or business profit is due 15% by 15 June, 45% by "
                 "15 September, 75% by 15 December and all of it by 15 March."),
                ("A gain joins from its sale date", "The whole tax on a gain goes into the next instalment. This page adds it there."),
                ("31 March is the last day", "After the March instalment, or if you missed a date, tax on a gain paid in full by "
                 "31 March still meets the rule."),
            ])),
            ("What the Act says", "<p>Section 425(4) (old 234C) charges no interest on a shortfall that comes from capital gains if you have "
             "“paid in full, the tax payable on the said income” in “any of the remaining instalments of advance tax, if any, or by "
             "the 31st day of March of the tax year”.</p><p>Dividends get the same relief. It covers only the gain or dividend. A shortfall on your regular income still "
             "costs interest, and later payments do not undo it.</p>"),
            ("A worked example", "<p>Ravi’s regular income leaves ₹1,00,000 of tax after TDS. He paid ₹45,000 by September and "
             "missed December. In November he made a long-term gain on shares that adds ₹65,000, and in January he plans a "
             "short-term one that adds ₹20,800. He should pay ₹1,40,800 by 15 March 2027. The missed December date costs about "
             "₹2,361 in interest if the November gain counts there, or ₹900 if it does not.</p>"),
            ("Common mistakes", ui.bullets([
                "Paying only 75% of the tax on a gain in December. The relief asks for the full tax on it.",
                "Waiting for the return. After 31 March the relief is gone, and interest for low advance tax can start (section 424, old 234B).",
                "Leaving out TDS. Tax the buyer or fund deducted on the sale lowers what you pay.",
                "Counting a gain you plan to reinvest as tax-free before you have checked the conditions.",
            ])),
            ("Questions", ui.faq([
                ("Why are there two interest figures?", "If you sold before a date you missed, the Act’s words can be read two ways. By date, "
                 "the gain counts at the missed instalment. By the words of section 425(4), full payment by 31 March is enough. The page "
                 "shows the higher figure first."),
                ("I made a loss later in the year. What then?", "Enter gains after setting off losses that the rules allow. If a loss comes "
                 "later, lower the gain and work it out again: section 406(2) lets you reduce the instalments left."),
                ("I am over 60. Do I need this?", "A resident aged 60 or more with no business income pays no advance tax, even on capital "
                 "gains. The page tells you if that applies."),
                ("Is anything I type sent anywhere?", "No. The working runs in your browser. Start again clears what you typed."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, FA], verified=VERIFIED,
    )]
