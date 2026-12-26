"""Tax on lottery, game show, horse race and online game winnings: flat 30% plus cess, TDS per win, balance to pay.
Script: static/t/winnings-tax.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-15"

S393A = ("Income-tax Act, 2025, section 393 (TDS on payments other than salary), on the Income Tax Department site",
         "https://www.incometaxindia.gov.in/w/section-393-6")

TYPES = [("lot", "Lottery"), ("show", "Game show, quiz or card game"), ("horse", "Horse race"), ("online", "Online game")]


def tools(ui):
    fld, seg, fs, chk = ui.fld, ui.seg, ui.fs, ui.chk
    row = fld("am_{i}", "Amount won", "₹ for this single win, before any TDS", "5,00,000")
    form = (
        fs("What you won",
           seg("ty", "Kind of winning", TYPES, small="Pick one. For an online game, fill the online boxes below instead of the list of wins.", pick=0),
           "")
        + ui.rep("w", "Your wins (lottery, game show, quiz, card game or horse race)", row, label="Win", add="Add another win", most=10,
                 note="One row for each separate win. TDS is checked win by win, not on the total.")
        + fs("Online game only",
             fld("dep", "Total deposits in the year", "₹ put into the game account", "1,00,000")
             + fld("wd", "Total withdrawals in the year", "₹ taken out of the game account", "1,50,000")
             + fld("op", "Balance at the start of the year", "₹ in the game account on 1 April. 0 if none.", "0")
             + fld("cl", "Balance at the end of the year", "₹ left in the game account on 31 March. 0 if none.", "0"),
             "Net winnings = withdrawals + closing balance - deposits - opening balance, and not below 0. The exact formula is in the rules: check it.")
        + fs("TDS and prizes",
             fld("tds", "TDS already deducted", "₹ shown in your Form 26AS or AIS, or on the giver's certificate. 0 if none.", "0")
             + chk("kind", "Part of the prize was in kind (a car, a trip, goods)", "The giver has to collect the TDS before handing it over"))
    )
    return [dict(
        slug="winnings-tax-calculator",
        group="invest", also=["filing"], order=60,
        name="Tax on lottery, game show and race winnings",
        blurb="Winnings from a lottery, game show, horse race or online game: the flat 30% tax plus cess, the TDS you should have seen, and what is left to pay.",
        desc="Tax on lottery, game show and race winnings, or an online game: the flat 30% tax plus cess, the TDS you "
             "should have seen, and what is left to pay.",
        keywords=["lottery tax", "winnings tax", "game show", "kbc", "horse race", "online game", "rummy", "fantasy", "194b", "194ba", "194bb",
                  "30% tax", "prize money", "393"],
        h1="Tax on lottery, game show and race winnings",
        lede="Enter what you won. You see the tax at a flat 30% plus 4% cess, the TDS that should have been cut from each win, and whether you "
             "owe more or the TDS covers it.",
        form=form,
        script="t/winnings-tax.js",
        example={"ty": "lot", "am_1": "500000", "tds": "150000"},
        empty="Add what you won to see the tax.",
        out_title="Tax on your winnings",
        related=["government-awards-and-rewards"],
        assume="Winnings taxed at a flat 30% plus 4% cess, with no deduction and no set-off of losses. Surcharge is not worked out. "
               "TDS is estimated at 30% for a single win above ₹10,000. Your own return and the payer's certificate decide the real figures.",
        sections=[
            ("How this is worked out", ui.steps([
                ("Add up the winnings", "Lottery, game show, quiz, card game and horse race wins are listed one by one. For an online game the net winnings "
                 "are worked out from your account: withdrawals plus closing balance, less deposits and opening balance, and not below zero."),
                ("Apply the flat rate", "Winnings are taxed at 30%, plus 4% health and education cess. The basic exemption limit, deductions and the "
                 "rebate (section 156 of the 2025 Act) do not reduce it, and losses cannot be set off against it. Surcharge may apply on very large wins; "
                 "this page does not work it out."),
                ("Estimate the TDS", "TDS of 30% is expected on a single win above ₹10,000 (lottery, game show, card game, horse race). Online games have "
                 "no limit: TDS is on the net winnings, at withdrawal or at the end of the year."),
                ("Compare with the TDS already cut", "If TDS is less than the tax, the rest is due, and advance tax may apply. If it is more, the difference can be claimed back in your return."),
            ])),
            ("What to check", ui.bullets([
                "Report the winnings in your return even when TDS was cut. They show in your AIS: match them with the "
                f"{ui.tool('ais-matcher', 'AIS matcher')}.",
                f"A balance may be due as advance tax: see the {ui.tool('advance-tax-calculator', 'advance tax calculator')}.",
                "A prize in kind (a car, a trip) is valued at its worth; the giver has to collect the TDS before handing it over.",
                "Most real-money online games are no longer allowed in India under the Promotion and Regulation of Online Gaming Act, 2025. "
                "The online option is for winnings already received or from allowed platforms: check the current rules.",
                f"Other rates: {ui.tool('tds-rate-finder', 'TDS rate finder')} and {ui.tool('crypto-tax-calculator', 'crypto tax calculator')}.",
            ])),
            ("Questions", ui.faq([
                ("Does the basic exemption limit help?", "No. Winnings are taxed at a flat 30% from the first rupee, and the rebate does not reduce it."),
                ("Can I set off my losses?", "No. Losses on other bets or games cannot be set off against winnings."),
                ("Is there TDS on a win of ₹10,000 or less?", "Not on a single win of ₹10,000 or less for a lottery, game show, card game or horse race. "
                 "The win is still taxable and must be in your return."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[S393A],
        verified=VERIFIED,
        css=".wn-t td:nth-child(n+2){text-align:right}",
    )]
