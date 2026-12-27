"""Loss carry-forward register: losses by tax year and type, what this year's income can absorb, what carries forward and
when each loss expires. Rules: Income-tax Act, 2025 set-off and carry-forward chapter (sections 108 to 113 and 121 as cited
on the site's other pages), VERIFY.md row 2 for the house property cap and the new regime. Speculation period (4 years) and
the late-return exception for house property loss are shown hedged: not confirmed from an official page when written.
Script: static/t/loss-cf.js. Rows are saved in this browser only by the shared autosave in tools.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-18"

TYPES = [("hp", "House property loss"),
         ("biz", "Business loss (non-speculative, including F&O)"),
         ("spec", "Speculation business loss (intraday shares)"),
         ("stcl", "Short-term capital loss"),
         ("ltcl", "Long-term capital loss")]


def _fy(y):
    return f"{y}-{(y + 1) % 100:02d}"


LOSS_YEARS = [(_fy(y), _fy(y)) for y in range(2030, 2012, -1)]
CUR_YEARS = [("", "The tax year picked at the top of the site")] + [(_fy(y), _fy(y)) for y in range(2024, 2031)]


def tools(ui):
    fld, sel, seg, fs = ui.fld, ui.sel, ui.seg, ui.fs
    row = (sel("yr_{i}", "Tax year of the loss", LOSS_YEARS, "The year the loss arose, like 2021-22", pick="2025-26")
           + sel("typ_{i}", "Type of loss", TYPES, pick="stcl")
           + fld("amt_{i}", "Amount of the loss", "₹, as shown in that year's return", "50,000")
           + sel("ot_{i}", "Return for that year filed on time?", [("yes", "Yes, by the due date"), ("no", "No, filed late")],
                 "For this year's loss: will you file by the due date?", pick="yes"))
    form = (ui.rep("lc", "Your losses", row, label="Loss", add="Add a loss", least=1, most=40,
                   note="Your list stays in this browser. It is saved here as you type and goes nowhere else; the clear button removes it.")
            + fs("This year's income, by head",
                 fld("i_sal", "Salary", "After the standard deduction", "0")
                 + fld("i_hp", "House property income", "A profit only; enter a loss as a row above", "0")
                 + fld("i_biz", "Business or profession (non-speculative)", "Profit, including F&O", "0")
                 + fld("i_spec", "Speculation profit", "Intraday share trading profit", "0")
                 + fld("i_stcg", "Short-term capital gains", "", "0")
                 + fld("i_ltcg", "Long-term capital gains", "Before the ₹1.25 lakh exemption on shares", "0")
                 + fld("i_oth", "Other sources", "Interest, dividends and the like", "0"))
            + fs("The year", seg("regime", "Regime", [("new", "New"), ("old", "Old")], "House property loss against other income needs the old regime", p="regime")
                 + sel("cy", "Current tax year", CUR_YEARS, pick="")))
    srcs = [("Which ITR applies: ITR-3 help, section 24(b) in the new regime (e-filing portal)",
             "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-3"),
            ("Income-tax Act, 2025 as amended (Income Tax Department, PDF)",
             "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"),
            ("Set-off and carry forward of losses: FAQ (e-filing portal)",
             "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/set-offcarry-forward-losses")]
    return [dict(
        slug="loss-carry-forward-register",
        group="invest", also=["filing"], order=38,
        who=["inv", "trader", "biz", "landlord"],
        name="Loss carry-forward register",
        blurb="List losses by tax year and type. See what this year's income can absorb, what carries forward, when each loss expires, and why.",
        keywords=["carry forward loss", "set off loss", "brought forward loss", "capital loss carry forward", "house property loss set off",
                  "speculation loss carry forward", "business loss carry forward", "loss expiry", "8 years loss", "f&o loss carry forward"],
        h1="Loss carry-forward register",
        lede="Add each loss with its tax year and type, then this year's income by head. You see how much of each loss can be set off "
             "this year, what carries forward, the last year each can be used, and losses that are lost because they expired or the "
             "return was late. Oldest losses are used first.",
        form=form,
        script="t/loss-cf.js",
        css=".lc-w li{margin:.3rem 0}",
        example={"yr_1": "2022-23", "typ_1": "stcl", "amt_1": "60000", "ot_1": "yes",
                 "yr_2": "2024-25", "typ_2": "biz", "amt_2": "150000", "ot_2": "yes",
                 "yr_3": "2026-27", "typ_3": "hp", "amt_3": "300000", "ot_3": "yes",
                 "i_sal": "1200000", "i_biz": "40000", "i_ltcg": "90000", "regime": "old", "cy": "2026-27"},
        empty="Add a loss with its tax year and amount to see what can be set off.",
        out_title="Your losses this year",
        related=["carry-forward-losses", "set-off-fo-losses", "house-property-loss-against-salary", "tax-loss-harvesting"],
        next=[("company-loss-shareholding-checker", "A company or firm: do losses survive a share sale or partner exit?", "en"),  # round-65 company-loss-shareholding-checker
              ("closed-business-receipts-tax-calculator", "Business closed but money still comes in? Is it taxed", "en"),  # round-71 closed-business-receipts-tax-calculator
              ("current-year-loss-setoff-planner", "Tax this year’s losses save, in each regime", "en")],  # round-76 current-year-loss-setoff-planner
        assume="This year's own losses are set off first, then brought-forward losses, oldest first. A loss can be used in the 8 tax years after "
               "the year it arose (speculation: 4, shown as unconfirmed). Losses from years before the 2025 Act keep their type and their original "
               "clock under its saving clause, as the e-filing portal's FAQ says. Unabsorbed depreciation and other special cases are not covered. "
               "Your returns and the Act decide the real position.",
        sections=[
            ("What each loss can be set off against", ui.table(["Loss", "This year's loss", "Brought forward", "Years"], [
                ["House property", "House property income, then up to ₹2 lakh against other heads in the old regime only; in the new regime, none against other heads and no carry forward",
                 "House property income only", "8"],
                ["Business (non-speculative)", "Any head except salary", "Business income only", "8"],
                ["Speculation business", "Speculation profit only", "Speculation profit only", "4 (unconfirmed)"],
                ["Short-term capital", "Any capital gain", "Any capital gain", "8"],
                ["Long-term capital", "Long-term capital gain only", "Long-term capital gain only", "8"],
            ])),
            ("Before you rely on it", ui.bullets([
                "A loss is carried forward only if the return for that year was filed by the due date. Under the 1961 Act a house property loss was "
                "the exception; this page treats it the same way and flags it, as the 2025 Act position is not confirmed here.",
                "The speculation period of 4 years matches the 1961 Act and the rest of this site; it is shown as unconfirmed for the 2025 Act.",
                "The new regime: a house property loss cannot be set off against any other head and cannot be carried forward, as the e-filing portal's ITR help says; "
                "interest on a home you live in is not deductible there at all. Whether a loss brought forward from an old-regime year can still be used "
                "is not stated there, so the page flags it.",
                "Capital loss on shares can never reduce salary or other income. See the " + ui.tool("tax-loss-harvesting-calculator", "tax-loss harvesting calculator") + ".",
            ])),
            ("Related calculators", ui.bullets([
                ui.tool("capital-gains-statement-analyser", "Capital gains statement analyser") + ": a broker statement with brought-forward losses.",
                ui.tool("fo-tax-calculator", "F&O tax calculator") + " and " + ui.tool("intraday-tax-calculator", "intraday tax calculator") + ".",
                ui.tool("home-loan-tax-calculator", "Home loan tax calculator") + ": where a house property loss comes from.",
                ui.tool("revised-return-checker", "Revised return checker") + ": if a loss was left out of a return.",
            ])),
            ("Questions", ui.faq([
                ("Can a capital loss reduce my salary?", "No. A capital loss only reduces capital gains, this year or later."),
                ("I filed late. Is my loss gone?", "A loss in a late return cannot be carried forward, except, under the old law, a house property loss. "
                 "It can still be set off in the year it arose."),
                ("Is my data sent anywhere?", "No. The list stays in this browser; nothing is uploaded."),
            ])),
        ],
        sources=srcs,
        verified=VERIFIED,
    )]
