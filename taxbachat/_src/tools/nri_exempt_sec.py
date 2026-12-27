"""Non-resident selling a bond, GDR, derivative or government security offshore or on an IFSC exchange (round 78, English only):
is the sale outside capital gains tax, and under which clause; and the rupee-appreciation rule when a rupee bond is redeemed.
Script: static/t/nri-exempt-sec.js. Tests: tests/nri_exempt_sec.json. CSS prefix: xs-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 70(1) (page 111): section 67 shall not apply to a transfer
      (p) of "bonds or Global Depository Receipts as referred to in section 209(1), made outside India by a non-resident to
          another non-resident";
      (q) "made outside India, of a capital asset, being rupee denominated bond of an Indian company issued outside India, by a
          non-resident to another non-resident";
      (r) "made by a non-resident on a recognised stock exchange located in any International Financial Services Centre, where the
          consideration for such transaction is paid or payable in foreign currency", the asset being (i) a 209(1) bond or GDR,
          (ii) a rupee denominated bond of an Indian company, (iii) a derivative, (iv) "such other securities as may be notified";
      (s) of "a Government security carrying a periodic payment of interest, made outside India through an intermediary dealing in
          settlement of securities, by a non-resident to another non-resident".
  - Section 72(7) (page 118): non-resident, "any gains arising on account of appreciation of rupee against a foreign currency at the
    time of redemption of rupee denominated bond of an Indian company held by the assessee, shall be ignored for computing the full
    value of consideration".
  - Section 76(2)(b) (page 123): gain on an unlisted bond or debenture is short-term. Section 209(1) (page 245): the bonds and GDRs.
  Finance Act 2026 (egazette 271439), section 43: changes only section 70(1)(x) (Sovereign Gold Bonds).
Not settled or not found, hedged on the page: (a) the securities notified under 70(1)(r)(iv); (b) section 72(7) gives no formula: the
currency gain shown is cost x (1 - rate at redemption / rate at purchase); (c) losses on these sales; (d) treaty relief."""

SLUG = "nri-exempt-securities-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 70(1), clauses (p) to (s), sales that are not taxed (Gazette page 111); section 72(7), rupee "
       "bonds at redemption (page 118); section 76, unlisted bonds (page 123); section 209, foreign-currency bonds and depository "
       "receipts (pages 245 to 246)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026: section 43, the only change it makes to section 70 (Sovereign Gold Bonds)",
        "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".xs-l{margin:6px 0 0;padding-inline-start:20px}.xs-l li{margin:4px 0}"


def tools(ui):
    fs, seg, fld, sel = ui.fs, ui.seg, ui.fld, ui.sel
    yn = [("yes", "Yes"), ("no", "No"), ("ns", "Not sure")]
    form = (fs("You and the security",
               seg("xs_who", "Were you a non-resident in India for the year of the sale?", [("yes", "Yes"), ("no", "No")],
                   "Status under Indian tax law, not your citizenship")
               + sel("xs_what", "What you sold", [
                   ("", "Choose one"),
                   ("fcb", "Foreign-currency bond of an Indian or public sector company"),
                   ("gdr", "Global Depository Receipt"),
                   ("rbo", "Rupee bond of an Indian company, issued abroad"),
                   ("rbi", "Rupee bond of an Indian company, issued in India"),
                   ("gs", "Government security that pays regular interest"),
                   ("der", "Derivative (a future or option)"),
                   ("oth", "Another security: shares, fund units...")],
                   "A rupee bond issued abroad is often called a masala bond", pick=""))
            + fs("How it ended",
                 sel("xs_how", "Where it was sold", [
                     ("", "Choose one"),
                     ("ifsc", "On a stock exchange in an IFSC, such as GIFT City"),
                     ("out", "Outside India"),
                     ("ind", "In India, not on an IFSC exchange"),
                     ("red", "Not sold: the issuer redeemed it")], pick="")
                 + seg("xs_cur", "Was the price paid in foreign currency?", yn, "Matters for a sale on an IFSC exchange")
                 + seg("xs_buy", "Was the buyer a non-resident too?", yn, "Matters for a sale outside India")
                 + seg("xs_via", "Did it go through a securities settlement intermediary?", yn,
                       "Matters for a government security sold outside India"))
            + ui.opt("For the amounts",
                     fld("xs_cost", "What you paid, in rupees", "With the costs of buying", "1,00,00,000")
                     + fld("xs_got", "What you got, in rupees", "After the costs of selling. Leave out interest", "1,02,00,000")
                     + fld("xs_r1", "Rupees per unit of your currency when you bought", "Only for a rupee bond that was redeemed", "90", dec=True)
                     + fld("xs_r2", "Rupees per unit when it was redeemed", "A lower figure means the rupee rose", "85", dec=True)))
    return [dict(
        slug=SLUG, group="nri", also=["invest"], order=43, who=["nri", "inv"],
        name="NRI exempt securities checker",
        title=f"NRI: is an IFSC or offshore bond sale taxable? FY {ui.TAX_YEAR}",
        blurb="Non-resident who sold a bond, depository receipt or derivative abroad or in GIFT City? See if the sale is exempt, and the clause.",
        keywords=["ifsc capital gains exemption", "gift city nri tax", "masala bond tax", "rupee denominated bond", "section 47(viiab)",
                  "gdr sale non-resident", "offshore bond sale", "section 70", "rupee appreciation", "fccb"],
        h1="Is your IFSC or offshore bond sale taxable in India?",
        desc=f"Non-resident selling bonds, GDRs or derivatives abroad or on a GIFT City exchange? Check if the gain is exempt in FY {ui.TAX_YEAR} "
             "and under which clause.",
        lede="Some sales between non-residents, and some on an IFSC exchange such as those in GIFT City, are left out of Indian "
             "capital gains tax. Choose what you sold and where to see if yours is one of them. Nothing leaves your browser.",
        form=form, script="t/nri-exempt-sec.js", css=CSS, layout="stack",
        example={"xs_who": "yes", "xs_what": "rbo", "xs_how": "red", "xs_cost": "10000000", "xs_got": "10200000", "xs_r1": "90", "xs_r2": "85"},
        empty="Choose what you sold and where it was sold.",
        out_title="Is the sale exempt?",
        next=[("nri-share-gain-currency-calculator", "Not exempt? Work out the gain in foreign currency", "en"),
              ("nri-income-tax-calculator", "All your Indian income: NRI tax for the year", "en"),
              ("bond-debenture-tax-calculator", "How a resident is taxed on a bond sale")],
        assume="You held the security as an investment, not as stock in a business. The page covers the gain on the sale only, not "
               "the interest, and does not look at tax treaties or at tax abroad.",
        sections=[
            ("The four exempt sales", ui.bullets([
                "<b>Foreign-currency bonds and depository receipts, clause (p).</b> Sold outside India by one non-resident to another. "
                "They must be the kind section 209(1) covers: bought in foreign currency and issued under a notified scheme, or sold "
                "by the government in a public sector company.",
                "<b>Rupee bonds issued abroad, clause (q).</b> An Indian company’s bond, sold outside India by one non-resident to another.",
                "<b>Sales on an IFSC exchange, clause (r).</b> The same bonds and receipts, any rupee bond of an Indian company, "
                "derivatives, and other securities the government notifies. The price must be paid in foreign currency.",
                "<b>Government securities, clause (s).</b> Paying regular interest, sold outside India between non-residents through a "
                "settlement intermediary.",
            ]) + "<p>All four are in section 70(1) of the 2025 Act (old section 47).</p>"),
            ("When a rupee bond is redeemed", "<p>Redemption is not a sale to another non-resident, so those clauses do not help. "
             "A separate rule does: if the rupee rose against your currency, that currency gain is ignored. A premium over what you "
             "paid, in rupees, still counts. The rule does not cover a bond you sell before it is redeemed.</p>"),
            ("Easy to get wrong", ui.bullets([
                "Treating an IFSC as outside India. A sale there has its own clause and its own currency test.",
                "Selling to a resident. An offshore sale is exempt only if the buyer is also a non-resident.",
                "Assuming shares or fund units sold on an IFSC exchange are exempt. They must be on the government’s notified "
                "list, which this page has not checked.",
                "Forgetting the interest. It has its own rules, even when the sale is exempt.",
            ])),
            ("Questions", ui.faq([
                ("Can I use a loss on an exempt sale?", "Probably not. These sales are outside capital gains altogether, so a loss is likely to be "
                 "left out as well. Ask a chartered accountant before you claim one."),
                ("My sale is not on the list. Is it taxed?", "Not always. It depends on whether the gain arises in India and on any tax treaty with "
                 "the country you live in."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your answers; Start again clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department, an exchange or a regulator.",
        sources=[ACT, FA26], verified=VERIFIED,
    )]
