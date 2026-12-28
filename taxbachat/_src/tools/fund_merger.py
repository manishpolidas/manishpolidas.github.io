"""Mutual fund merger: the cost and buying date each old lot carries into the new units (round 78, English only). The transfer checker says
whether a merger is taxed, for one total cost; this page works lot by lot, turns old units into new ones and shows when each turns long-term.
Script: static/t/fund-merger.js. Tests: tests/fund_merger.json. CSS prefix: mm-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - 70(1)(zj) (page 113, old 47(xviii)): units "in the consolidating scheme of a mutual fund, in consideration of the allotment" of units in the
    consolidated scheme, "subject to the condition that the consolidation is of two or more schemes (i) of an equity-oriented fund; or (ii) of a
    fund other than equity-oriented fund". 70(1)(zk) (page 113, old 47(xix)): plans within a scheme, no such condition.
  - 73(1) Table Sl. No. 8 and 10 (page 120, old 49(2AD), 49(2AF)): the cost of the units in the consolidating scheme or plan.
  - 2(101)(c)(B)(VII) and (IX) (page 21): the time the old units were held is included.
  - 76 (pages 123 to 124, old 50AA): "a unit of a Specified Mutual Fund acquired on or after the 1st April, 2023" is always short-term.
  Finance Act, 2026: sections 73 and 76 not amended; 70 only in 70(1)(x).
Not confirmed, hedged on the page: whether a merged debt fund unit counts as "acquired" on the old date or the merger date for section 76; the
31 January 2018 value for merged units; the cost of units got in a merger that is taxed; the Act names the SEBI Regulations of 1996, and
whether a merger under later SEBI rules is read the same way was not checked."""
import config as C

SLUG = "mutual-fund-merger-cost-calculator"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 70(1)(zj) and (zk), merger of schemes and plans (Gazette page 113); section 73(1) Table Sl. No. 8 and 10, "
       "cost (page 120); section 2(101)(c), holding period (page 21); section 76, debt funds (pages 123 to 124)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

CSS = ".mm-k[hidden]{display:none!important}"
KIND = [("eq", "Equity fund (mostly Indian shares)"), ("debt", "Debt fund (more than 65% in debt)"),
        ("etf", "Gold, silver or international ETF"), ("other", "Other: gold, international or mixed fund")]


def tools(ui):
    fs, seg, sel, fld = ui.fs, ui.seg, ui.sel, ui.fld

    def k(keys, html):
        return f'<div class="mm-k" data-k="{keys}">{html}</div>'

    lot = (ui.date("bd_{i}", "Bought on", "Each SIP instalment is its own lot")
           + fld("un_{i}", "Units", "As they stood before the merger", "500", dec=True)
           + fld("am_{i}", "What you paid for them", "₹, for the whole lot", "20,000", dec=True))
    form = (fs("The merger",
               seg("mt", "What was merged?", [("scheme", "Two schemes"), ("plan", "Two plans of one scheme")])
               + sel("ot", "Kind of fund you held", KIND, pick="eq")
               + k("scheme", sel("nt", "Kind of fund you hold now", KIND, "The fund house’s merger letter says", pick="eq"))
               + ui.date("md", "Date of the merger", "The effective date in the letter"))
            + fs("How old units became new units",
                 seg("how", "What do you know?", [("nav", "Both NAVs"), ("units", "New units I got"), ("ratio", "The ratio")])
                 + k("nav", fld("ov", "NAV of the old scheme on that date", "₹ a unit", "60", dec=True))
                 + k("nav taxed", fld("nn", "NAV of the new scheme on that date", "₹ a unit", "24", dec=True))
                 + k("units", fld("tu", "New units you got, in all", "For all the lots below together", "", dec=True))
                 + k("ratio", fld("rr", "New units for each old unit", "2.5 means 100 old units became 250", "", dec=True)))
            + ui.rep("lot", "Your lots in the old scheme", lot, label="Lot", add="Add another lot", most=60,
                     note="Only units you still held on the merger date.")
            + ui.opt("Thinking of selling?", fld("nv", "NAV when you sell", "₹ a unit of the new scheme", "26", dec=True)
                     + ui.date("sd", "Sale date", "Leave blank for today")))
    return [dict(
        slug=SLUG, group="invest", order=40, who=["inv"],
        name="Mutual fund merger cost calculator",
        title=f"Mutual fund merger: cost and date of new units, FY {C.TAX_YEAR}",
        blurb="Did your fund house merge your scheme or plan? See whether it is taxed, and the cost and buying date each lot carries into the new units.",
        keywords=["mutual fund merger tax", "scheme merger capital gains", "consolidation of schemes", "merged mutual fund cost of acquisition",
                  "holding period after fund merger", "section 47(xviii)", "section 70(1)(zj)", "49(2AD)", "plan merger mutual fund", "swap ratio units", "sip after merger"],
        h1="Mutual fund merger cost calculator",
        desc=f"Was your mutual fund scheme or plan merged in FY {C.TAX_YEAR}? Check if the merger is taxed and get the cost and date of every new lot.",
        lede="When a fund house merges your scheme, you get new units you never asked for. Usually no tax is due that day, and each lot keeps its "
             "old cost and buying date. Enter your lots to get the new list for your records. Nothing leaves your browser.",
        form=form, scripts=["t/eq-common.js"], script="t/fund-merger.js", css=CSS, layout="stack",
        example={"mt": "scheme", "ot": "eq", "nt": "eq", "md": "2026-09-15", "how": "nav", "ov": "60", "nn": "24",
                 "bd_1": "2024-01-10", "un_1": "500", "am_1": "20000", "bd_2": "2026-03-05", "un_2": "200", "am_2": "12000",
                 "nv": "26", "sd": "2026-12-28"},
        empty="Enter the merger date, how units were swapped and at least one lot.",
        out_title="Your new units",
        next=[("mutual-fund-tax-calculator", "Selling the new units? Work out the tax"),
              ("investor-kyc-on-hold", "KYC on hold? What is blocked and what to fix", "en"),  # round-95
              ("investment-complaint-route", "Fund not replying? Your next step with SEBI", "en"),  # round-95
              ("convertible-to-shares-cost-calculator", "Debentures or preference shares turned into shares?", "en"),
              ("is-this-transfer-taxable", "Check another kind of transfer", "en")],
        related=["long-term-holding-periods"],
        assume="For units held as an investment by one person. Dividends reinvested before the merger are lots of their own. The sale preview "
               "shows the gain and its type, not the tax.",
        sections=[
            ("When a merger is not taxed", ui.table(
                ["What was merged", "Taxed on the merger date?", "Your new units"],
                [["Two equity schemes", "No (section 70(1)(zj), old 47(xviii))", "Old cost, old date"],
                 ["Two schemes that are both not equity", "No, by the same rule", "Old cost, old date"],
                 ["Two plans inside one scheme", "No (section 70(1)(zk), old 47(xix))", "Old cost, old date"],
                 ["An equity scheme with one that is not", "Yes: the condition is not met", "A new cost and a new date"]])),
            ("What carries over", "<p>The new units cost what the old ones cost you (section 73(1), Table Sl. No. 8 and 10, old 49(2AD) and 49(2AF)). "
             "The time you held the old units counts too (section 2(101)(c)). Only the number of units changes, so the cost of one unit changes with it.</p>"
             "<p>Which period makes a lot long-term depends on the fund you hold now: 12 months for an equity fund or a listed ETF, 24 months for most others.</p>"),
            ("A worked example", "<p>Ravi held two lots of an equity scheme: 500 units bought in January 2024 for ₹20,000 and 200 bought in March 2026 for ₹12,000. "
             "On 15 September 2026 it merged into another equity scheme. The old NAV was ₹60 and the new one ₹24, so each old unit became 2.5 new ones. "
             "He now has 1,250 units at ₹16 each, held from January 2024, and 500 units at ₹24 each, held from March 2026.</p>"),
            ("Common mistakes", ui.bullets([
                "Using the NAV on the merger date as your cost. It leaves out the gain you had already made, or a loss you could use.",
                "Counting 12 months again from the merger date.",
                "Treating a switch you asked for as a merger. A switch from one scheme or plan to another is a sale and is taxed.",
                "Trusting one average cost. Each lot has its own date and cost, and the oldest units go first when you sell.",
            ])),
            ("Questions", ui.faq([
                ("Do I report the merger in my return?", "There is no gain to report when the merger is not taxed. Keep the fund house’s letter and this list for the year you sell."),
                ("I took the exit option instead. Is that taxed?", "Yes. Selling your units before the merger is an ordinary sale, even if the fund house charged no exit load."),
                ("What about an old debt fund lot?", "Debt fund units acquired from 1 April 2023 are always short-term (section 76, old 50AA). For a lot bought before that and merged after it, "
                 "the Act does not say which date counts, so this page marks it as not settled."),
                ("My statement shows a different cost. Which is right?", "Ask the registrar how it was worked out. It should add up to what you paid for the old units."),
                ("Is anything I type sent anywhere?", "No. The working runs in your browser. Start again clears what you typed."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT], verified=VERIFIED,
    )]
