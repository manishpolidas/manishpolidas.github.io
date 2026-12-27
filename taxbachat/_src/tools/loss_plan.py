"""This year's loss set-off planner (round 76, English only): the tax that losses of the current year save, in both
regimes, the cheapest order of set-off, and what carries forward. The loss carry-forward register (tools/loss_cf.py)
keeps losses of several years; it shows amounts, not tax. Script: static/t/loss-plan.js. Tests: tests/loss_plan.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 108(1) (page 147): a loss from one source is set off "against his income from any other source under the same
    head"; 108(2) (page 147): a short-term capital loss "against the income, computed in respect of any other capital
    asset", a long-term one only against "any other long-term capital asset".
  - Section 109(1) (page 148): loss under a head "shall be set off against income of the assessee under any other head,
    including 'Capital gains'"; "(a) loss under the head 'Profits and gains of business or profession' shall not be set
    off against income assessable under the head 'Salaries'"; "(b) loss under the head 'Income from house property' shall
    be set off to the extent of" the limit in TB.tax.L.hpLoss; 109(2): a capital loss not against any other head.
  - Sections 110(2), 111(2), 112(2) (pages 148-149): "more than eight tax years immediately succeeding"; 113(1), (3)
    (page 149): speculation loss "only against profits and gains of another speculation business", "four tax years".
  - Section 121 (page 158): no carry forward of a loss not determined on a return under section 263(1), "under section
    111(1) or 112(1) or 113(2) or 114(2) or 115(2)". Section 110 (house property) is not named.
  - Section 202(2)(b)(ii), (3) (pages 227-228): new regime, "without set off of ... any loss under the head 'Income from
    house property' with any other head of income"; deemed given full effect, no deduction in a later year.
  - Section 194(1), Table Sl. No. 4 (page 218): no set off against or of a loss on virtual digital assets.
Finance Act, 2026: no change to carry-forward wording found by a text search.
Hedged on the page: the order between heads (the Act gives none; the return form may apply its own); house property loss
in a late return. Left out: winnings, depreciation carried forward, specified business, race horses."""
from taxjs import F, rupees

SLUG = "current-year-loss-setoff-planner"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): Chapter VII, set off and carry "
       "forward of losses (Gazette pages 147 to 158); the new regime (pages 226 to 228) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fs, fld, seg = ui.fs, ui.fld, ui.seg
    cap, home = rupees(F.L["hpLoss"]), rupees(F.L["home24b"])
    form = (
        fs("Income and losses this year",
           fld("sal", "Salary", "Before the standard deduction; 0 if none", "15,00,000", p="salary")
           + fld("hp", "Let-out house property", "Net result after the 30% deduction and loan interest", "-1,00,000", neg=True)
           + fld("hps", "Loan interest on a home you live in", f"Old regime only, counted up to {home}", "2,00,000", p="home")
           + fld("biz", "Business or profession, with F&O", "Profit, or a loss", "-3,00,000", neg=True)
           + fld("spec", "Intraday share trading (speculation)", "Profit, or a loss", "-40,000", neg=True)
           + fld("oth", "Other sources", "Interest, dividends and the like", "80,000"),
           "Type a loss with a minus sign. Leave a line blank if it does not apply.")
        + fs("Capital gains and losses this year",
             fld("st", "Short-term, listed shares and equity funds", "", "-50,000", neg=True)
             + fld("lt", "Long-term, listed shares and equity funds", "Before the yearly free limit", "2,50,000", neg=True)
             + fld("sto", "Short-term, other assets", "Taxed at slab rates", "0", neg=True)
             + fld("lto", "Long-term, other assets", "Property, gold, unlisted shares", "0", neg=True),
             "Enter the net figure for each kind.")
        + fs("About you",
             seg("view", "Regime to show", [("best", "The cheaper"), ("new", "New"), ("old", "Old")])
             + fld("ded", "Old-regime deductions", "80C (now section 123), 80D (now section 126) and similar, in total", "1,50,000")
             + fld("age", "Your age on 31 March", "Over 60 or 80 changes the old regime only.", "40", p="age")
             + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res")
             + seg("ontime", "Will you file by the due date?", [("yes", "Yes"), ("no", "No")]))
    )
    return [dict(
        slug=SLUG, group="invest", also=["filing", "business"], order=39,
        who=["inv", "trader", "biz", "landlord"],
        name="This year’s loss set-off planner",
        blurb="Made a loss on a house, business, F&O or shares this year? See what it can reduce, the tax it saves in "
              "each regime and what carries forward.",
        keywords=["loss set off", "set off loss this year", "intra head set off", "inter head set off", "business loss against capital gains",
                  "f&o loss against interest", "house property loss 2 lakh", "short term loss against long term gain", "section 109"],
        h1="This year’s loss set-off planner",
        desc=f"This year’s loss set-off planner, FY {ui.TAX_YEAR}: what a house, business, F&O or share loss can reduce, "
             "the tax saved in each regime and what carries on.",
        lede="Gains and losses in the same year? Not every loss can reduce every income. Enter this year’s income and losses to see where each loss can go, "
             "how much tax it saves in the new and old regimes, and what is left for later years. Nothing leaves your browser.",
        form=form, script="t/loss-plan.js", scripts=["t/eq-common.js"], layout="stack",
        example={"sal": "1500000", "hp": "-100000", "biz": "-300000", "spec": "-40000", "oth": "80000", "st": "-50000",
                 "lt": "400000", "view": "best", "ded": "150000", "age": "40", "res": "res", "ontime": "yes"},
        empty="Enter this year’s income and at least one loss to see the tax it saves.",
        out_title="What your losses save",
        related=["carry-forward-losses", "house-property-loss-against-salary", "tax-loss-harvesting", "set-off-fo-losses"],
        next=[("loss-carry-forward-register", "Losses from earlier years too? Keep a register", "en"),
              ("tax-loss-harvesting-calculator", "Which share losses to book before 31 March"),
              ("fo-tax-calculator", "F&O profit or loss: turnover and audit test"),
              ("crypto-gift-and-swap-checker", "Swapped a coin at a loss? How crypto is taxed", "en")],  # round-77 crypto-gift-and-swap-checker
        assume=f"Information, not advice. Tax year {ui.TAX_YEAR}, an individual, losses of this year only. Losses are "
               "taken in the order that gives the least tax. Losses from earlier years, unabsorbed depreciation, "
               "specified businesses, race horses, crypto and winnings are not covered.",
        sections=[
            ("Where each loss can go", ui.table(["Loss", "This year", "Later years"], [
                ["House property", f"Other house income first. Then up to {cap} of any other income, in the old regime only",
                 "House property income, for 8 years. In the new regime the leftover is lost"],
                ["Business, profession, F&O", "Other business income, then any income except salary", "Business income, for 8 years"],
                ["Intraday (speculation)", "Speculation profit only", "Speculation profit, for 4 years"],
                ["Short-term capital", "Any capital gain", "Any capital gain, for 8 years"],
                ["Long-term capital", "Long-term gains only", "Long-term gains, for 8 years"],
            ]) + "<p>These are sections 108 to 113 of the Income-tax Act, 2025. The new-regime bar on house property loss is "
                 "in section 202(2)(b) and (3).</p>"),
            ("How the page works it out", ui.steps([
                ("Same head first", "A loss from one house meets income from another; capital losses meet capital gains."),
                ("Then other heads", "What is left of a house or business loss meets the other income it is allowed to."),
                ("Cheapest order", "The Act says a loss is set off against other heads but not which one first. The page "
                 "tries the possible orders, keeps the one with the least tax, and tells you if another order costs more."),
                ("The balance", "What no income can absorb carries forward, or is lost."),
            ])),
            ("Before you rely on it", ui.bullets([
                "You cannot hold back a loss to save it for a better year: if there is income it can meet this year, it is set off.",
                "A long-term loss is set off even against share gains that the yearly free limit would have covered.",
                "Business, speculation and capital losses carry forward only from a return filed on time (section 121). "
                "That section does not name house property loss, so check with an adviser if you file late.",
                "The e-filing return has its own set-off schedule. Compare it with this page before you submit.",
            ])),
            ("Questions", ui.faq([
                ("Can an F&O loss reduce my salary?", "No. It can reduce interest, rent, capital gains and other business income, but not salary."),
                ("Can a share loss reduce my interest income?", "No. A capital loss reduces capital gains only."),
                ("Can I set off a crypto loss?", "No. It cannot reduce any income, and it does not carry forward."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT], verified=VERIFIED,
    )]
