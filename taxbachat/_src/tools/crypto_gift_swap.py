"""Crypto gift and swap checker (round 77, English only): keeps the gift income of the receiver (slab rates, other sources)
apart from the flat-rate gain on a swap or sale, and gives the cost of each coin now held. crypto-tax-calculator totals
trades and takes one gifts figure. Script: static/t/crypto-gift-swap.js. Tests: tests/crypto_gift_swap.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 92(2)(m)(iii) (page 139), 92(3) (pages 139 to 140), 92(5)(f)(x) "virtual digital asset" (page 141).
  - section 194(1) Table Sl. No. 4 (page 218): 30%, "No deduction in respect of any expenditure (other than cost of acquisition,
    if any)", "no set off of loss from transfer of the virtual digital asset", no carry forward; 194(2)(n) (page 220): "transfer"
    applies "whether capital asset or not"; 2(109): transfer "includes" exchange; 2(111) (pages 23 to 24).
  - section 73(1) Table Sl. No. 1 (page 119), gift or will: previous owner's cost; Sl. No. 17 (page 121): value taken into
    account under 92(2)(m).
  - section 393(1) Table Sl. No. 8(vi) (page 403): 1%; Note 6 (page 404); 393(4) Table Sl. No. 12 (page 414): Rs 50,000 / 10,000.
Finance Act, 2026: no amendment of these found by text search.
Not settled, hedged on the page: Note 6(a)(i) ties the coin-for-coin case to serial 8(iv), not 8(vi); rule 57 gives no method
for valuing crypto under section 92; section 73 speaks of a "capital asset"."""

VERIFIED = "2026-12-27"
SLUG = "crypto-gift-and-swap-checker"
ACT = ("Income-tax Act, 2025: section 92(2)(m), (3) and (5)(f), gifts (Gazette pages 139 to 141); section 194(1), Sl. No. 4, crypto "
       "at a flat rate (page 218); section 73(1), Sl. Nos. 1 and 17, cost of a gift (pages 119 to 121); section 393(1), Sl. No. 8(vi) and Note 6, "
       "and 393(4), Sl. No. 12, tax at source (pages 403 to 414)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fs, fld, seg, sel = ui.fs, ui.fld, ui.seg, ui.sel
    row = (sel("et_{i}", "What happened", [("gift", "I was given crypto"), ("swap", "I swapped one coin for another"), ("sell", "I sold crypto for money")])
           + fld("ev_{i}", "Value of what you got", "In rupees, on that day: the coin given to you, the coin you got in the swap, or the sale price", "80,000")
           + sel("ew_{i}", "Gift: who gave it", [("fr", "Friend, cousin or other non-relative"), ("rel", "Relative"), ("wed", "Anyone, on my own wedding"),
                                               ("will", "Will or inheritance")], "Ignored for a swap or sale")
           + fld("ec_{i}", "Swap or sale: cost of the coin you gave up", "What you paid. If it was a gift: the value already taxed, or the giver’s cost if it was not taxed", "50,000"))
    form = (ui.rep("ev", "What happened this year", row, label="Event", add="Add an event", least=1, most=40,
                   note="One entry for each gift, swap or sale. A gifted coin that you later swapped is two entries.")
            + fs("About you",
                 fld("inc", "Other taxable income this year", "After the standard deduction and other deductions", "15,00,000")
                 + seg("reg", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("oth", "Other free gifts from non-relatives", "Shares, gold, jewellery or art this year. Not money, which has its own limit", "0"))
            + ui.opt("Tax already cut (TDS)",
                     fld("tds", "TDS on your swaps and sales", "From Form 26AS or your AIS. Blank: a rough 1%", "")
                     + seg("thr", "Who paid you?", [("ind", "A person with no large business"), ("biz", "An exchange, company or larger business")],
                           "The yearly limit before TDS starts is ₹50,000 for the first, ₹10,000 for the second", pick=1)))
    return [dict(
        slug=SLUG, group="invest", also=["family"], order=71, who=["inv"],
        name="Crypto gift and swap checker",
        blurb="Received crypto as a gift, or swapped one coin for another? See which part is gift income, which is a crypto gain, and the tax on each.",
        keywords=["crypto gift tax", "gift of bitcoin", "crypto to crypto swap tax", "swap usdt", "coin swap tax india", "vda gift", "nft gift",
                  "115bbh", "194s swap", "crypto from relative", "cost of gifted crypto"],
        h1="Crypto received as a gift, or swapped: what is taxed?",
        title=f"Crypto gift and coin swap tax checker, FY {ui.TAX_YEAR}",
        desc=f"Given crypto, or swapped one coin for another in FY {ui.TAX_YEAR}? See the gift income, the gain taxed at the flat rate, "
             "the TDS and the cost of the coin you now hold.",
        lede="A gift of crypto and a swap are taxed in two different ways. A gift can be income of the person who gets it, at slab rates. A swap is a sale of the coin "
             "you give up, with the gain taxed at a flat 30%. Enter what happened to see each part.",
        form=form, script="t/crypto-gift-swap.js", layout="stack",
        example={"et_1": "gift", "ev_1": "80000", "ew_1": "fr", "et_2": "swap", "ev_2": "110000", "ec_2": "80000", "et_3": "swap", "ev_3": "40000", "ec_3": "60000",
                 "inc": "1500000", "reg": "new"},
        empty="Enter a gift, swap or sale and its value in rupees to see the tax.",
        out_title="Tax on your crypto gifts and swaps",
        next=[("gift-year-meter", "Other gifts this year? Keep a running total", "en"),
              ("crypto-tax-calculator", "Many trades, staking or mining? Crypto tax calculator"),
              ("crypto-platform-reporting-preview", "What a crypto platform reports about you", "en"),  # round-82 crypto-platform-reporting-preview
              ("which-itr-form", "Which return form to file")],
        related=["gifts-from-relatives", "carry-forward-losses"],
        assume=f"Tax year {ui.TAX_YEAR}, a resident under 60 who holds crypto as an investment. Tax includes surcharge and cess. "
               "All events fall in the same tax year.",
        sections=[
            ("Two charges, kept apart", ui.table(["", "Gift you receive", "Swap or sale"], [
                ["Who is taxed", "The receiver, if the giver is not a relative", "The person who gives up the coin"],
                ["Head", "Income from other sources", "Crypto income at a flat rate"],
                ["On what", "Whole market value, once the year’s gifts of such property pass ₹50,000", "Value got, less cost. No other expense"],
                ["Rate", "Your slab rates", "A flat 30%, before cess"],
                ["Loss", "None arises", "Lost: no set-off and no carry forward"],
                ["TDS", "None on a true gift", "1% above a yearly limit"],
            ])),
            ("The cost of the coin you hold", ui.steps([
                ("A gift that was taxed", "The value taxed becomes your cost, so the same amount is not taxed twice."),
                ("A gift that was not taxed", "Your cost is what the giver paid. Ask for their purchase record."),
                ("A coin got in a swap", "Its value on the day of the swap, which is what you were taxed on for the coin you gave up."),
            ])),
            ("A worked example", "<p>Asha’s friend sends her a coin worth ₹80,000. That is over ₹50,000, so ₹80,000 is added to her income at slab rates. Later she swaps it "
             "for another coin worth ₹1,10,000. Her cost is ₹80,000, so ₹30,000 is taxed at 30%. The new coin’s cost is ₹1,10,000. A second swap at a "
             "₹20,000 loss changes nothing.</p>"),
            ("Where the reading is not settled", ui.bullets([
                "<b>Value of a gifted coin.</b> The Rules set out how to value jewellery, art and shares for the gift rule, but not crypto. This page takes the market "
                "price in rupees when you got it. Save a screenshot of the rate.",
                "<b>TDS in a swap.</b> The Act’s note on coin-for-coin deals names a different row of the TDS table from the crypto row. It is read here as meant for crypto, "
                "so tax is paid before the coins move.",
                "<b>Cost of a gifted coin.</b> The cost rules speak of a “capital asset”. For a trader in crypto the answer can differ; ask a chartered accountant.",
                "<b>Clubbing.</b> A coin given to your spouse or minor child can leave the later gain taxed as yours. This page does not work that out.",
            ])),
            ("Questions", ui.faq([
                ("I swapped but never took out rupees. Is it taxed?", "Yes. “Transfer” includes an exchange, so the swap is taxed though no money reached your bank."),
                ("Does the person who gives crypto pay tax?", "Generally not on a true gift, as nothing is received for it. A gift made in return for something is a sale."),
                ("Can my swap loss reduce the gift income?", "No. A crypto loss cannot reduce any income."),
                ("Is anything I type sent anywhere?", "No. It stays in this browser, and Start again clears it."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT], verified=VERIFIED,
    )]
