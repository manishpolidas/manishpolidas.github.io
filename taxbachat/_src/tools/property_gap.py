"""Property deal value gap checker: a land or building deal priced below its stamp duty value (circle rate).
Seller: is the stamp duty value deemed the sale price (old 50C, now 78; old 43CA, now 53 for stock)? Buyer: is the gap
taxed as income from other sources (old 56(2)(x), now 92(2)(m)(ii)(B))? Both with the agreement-date rule.
It does not work out the capital gain: it links property-capital-gains-calculator for that.
Script: static/t/property-gap.js. See _src/TOOLS.md.

Every section number was read in the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025,
CG-DL-E-22082025-265620); page numbers are the Gazette's. The Finance Act, 2026 does not amend sections 53, 78 or 92."""

VERIFIED = "2026-12-22"

S_ACT = ("Income-tax Act, 2025 as amended by the Finance Act, 2026 (Income Tax Department, PDF): sections 53, 66(32), 73, 78 and 92",
         "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf")
S_PORTAL = ("Income Tax Department e-filing portal", "https://www.incometax.gov.in/iec/foportal/")

# The two tolerances, from the Act. Read by the script with TB.T.data(); not typed out in the script.
#   margin_pct: sections 78(1)(b) and 53(2): the stamp duty value is ignored if it "does not exceed 110% of the consideration".
#   floor: section 92(2)(m)(ii)(B)(I): the buyer's gap is taxed only if more than the higher of ₹50000 (this) and
#   pct_buyer: section 92(2)(m)(ii)(B)(II): 10% of the consideration.
GAP_RULES = dict(margin_pct=10, floor=50000, pct_buyer=10)

CSS = ".pg-q{border-left:3px solid var(--rule);margin:8px 0;padding:2px 0 2px 12px;color:var(--muted)}"


def tools(ui):
    fld, seg, chk, fs, opt = ui.fld, ui.seg, ui.chk, ui.fs, ui.opt
    tool, faq, bullets, steps, table, brk = ui.tool, ui.faq, ui.bullets, ui.steps, ui.table, ui.brk

    def q(text, where):
        return f'<blockquote class="pg-q">“{text}”<br><span class="small">{where}</span></blockquote>'

    form = (
        fs("Whose side",
           seg("side", "You are the", [("seller", "Seller"), ("buyer", "Buyer")],
               "The seller may have a bigger sale price for capital gains. The buyer may have income to declare")
           + seg("held", "The seller holds it as", [("cap", "An investment or home"), ("stock", "Stock of a builder or dealer")],
                 "Changes only which section applies to the seller. The margin is the same"))
        + fs("The deal",
             fld("price", "Agreed price", "The consideration in the agreement and the sale deed", "80,00,000")
             + fld("sdvreg", "Stamp duty value on the registration date",
                   "The circle rate or ready reckoner value the registrar adopts for stamp duty", "92,00,000"))
        + opt("Agreement signed before registration",
              chk("early", "The agreement fixing the price was signed on an earlier date than the registration")
              + chk("bank", "Part of the price was paid on or before the agreement date by account-payee cheque, account-payee draft or bank transfer",
                    "Cash does not count")
              + fld("sdvagr", "Stamp duty value on the agreement date", "Used instead of the registration-date value when both boxes above are ticked"),
              "Optional")
        + opt("Buyer: exemptions and your tax",
              chk("rel", "Bought from a relative, or received on marriage, by will or inheritance",
                  "The buyer’s rule does not apply to these (section 92(3))")
              + fld("inc", "Your other taxable income this year", "After deductions. Used only to estimate the buyer’s extra tax", "12,00,000")
              + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime"),
              "Optional"))

    m, fl = GAP_RULES["margin_pct"], ui.inr(GAP_RULES["floor"])
    t = dict(
        slug="property-deal-value-gap-checker",
        group="invest", also=["money", "family"], order=31,
        who=["home", "landlord", "inv"],
        name="Property deal value gap checker",
        blurb="Price below the circle rate? See if the stamp duty value becomes the seller’s sale price, and if the buyer is taxed on the gap.",
        keywords=["circle rate", "stamp duty value", "ready reckoner", "50c", "56(2)(x)", "43ca", "section 78", "92(2)(m)",
                  "below circle rate", "undervalued property", "110%", "agreement date", "guidance value"],
        h1="Property deal value gap checker",
        lede="Buying or selling land or a building for less than its stamp duty value (the circle rate)? Enter the price and "
             "the stamp duty value. You see whether the seller’s sale price is taken as the stamp duty value, and whether the "
             "buyer has income to declare on the gap, with the rule for an agreement signed before registration.",
        form=form,
        script="t/property-gap.js",
        css=CSS,
        data=GAP_RULES,
        example={"side": "seller", "held": "cap", "price": "8000000", "sdvreg": "9200000", "regime": "new"},
        empty="Enter the agreed price and the stamp duty value to see the result.",
        out_title="Your deal",
        assume="For land or a building (or both) transferred in tax year 2026-27 for a price, between two unrelated parties. It "
               "applies the Act’s tests as written; it does not work out the seller’s capital gain or business profit, or "
               "deal with a Valuation Officer’s reference. The buyer’s tax is an estimate at slab rates, with cess, for someone "
               "under 60 with no other special-rate income.",
        related=["sell-within-10-percent-of-circle-rate", "gifts-from-relatives"],
        next=[("property-capital-gains-calculator", "Work out the seller’s capital gain"),
              ("stamp-value-dispute-helper", "Circle rate too high? The seller’s dispute route and tax", "en"),  # round-78 stamp-value-dispute-helper
              ("capital-gains-exemption-calculator", "Save tax on the gain"),
              ("gift-tax-calculator", "Gifts of money or property"),
              ("flat-area-price-comparer", "Choosing a flat? Compare the real prices", "en"),  # round-84 flat-area-price-comparer
              ("stamp-duty-registration-calculator", "Buying? The registry charges and total cash", "en"),  # round-87 stamp-duty-registration-calculator
              ("property-buyer-checklist", "Buying? The buyer’s tax checklist")],  # round-64 property-buyer-checklist
        sections=[
            ("How the check works", steps([
                ("Pick the stamp duty value that applies",
                 "Normally the value on the registration date. If the agreement fixing the price was signed earlier and part of "
                 "the price was paid on or before that date by account-payee cheque, draft or bank transfer, the value on the "
                 "agreement date is used instead."),
                ("Seller: the 110% test",
                 f"If that value is more than 110% of the price (the price plus {m}%), the whole stamp duty value is taken as "
                 "the sale price for capital gains (section 78, the old 50C) or, for a builder’s or dealer’s stock, for "
                 "business profit (section 53, the old 43CA). If not, the agreed price counts."),
                ("Buyer: the gap test",
                 f"The gap is the stamp duty value less the price. If it is more than the higher of {fl} and {m}% of the "
                 "price, the whole gap is the buyer’s income from other sources (section 92(2)(m), the old 56(2)(x)), taxed "
                 "at slab rates. A purchase from a relative is outside this rule."),
                ("Carry it through",
                 "The seller puts the sale price found here into the "
                 + tool("property-capital-gains-calculator", "property capital gains calculator")
                 + ". A buyer taxed on the gap takes the stamp duty value as the property’s cost when it is sold later."),
            ])),
            ("Worked examples", "<p>A flat is sold for ₹80,00,000. The stamp duty value on the registration date is "
             "₹92,00,000.</p>"
             + table(["Step", "Amount"], [
                 ["110% of the price: 80,00,000 × 110%", "₹88,00,000"],
                 ["Stamp duty value 92,00,000 is above 88,00,000: seller’s sale price", "₹92,00,000"],
                 ["Buyer’s gap: 92,00,000 − 80,00,000", "₹12,00,000"],
                 [f"Buyer’s threshold: higher of {fl} and 10% of 80,00,000", "₹8,00,000"],
                 ["Gap is above the threshold: buyer’s income from other sources", "₹12,00,000"]])
             + "<p>If the agreement had been signed six months earlier, with ₹5,00,000 paid by bank transfer that day, and the "
             "stamp duty value then was ₹86,00,000, that value is used: 86,00,000 is within ₹88,00,000, so the seller’s price "
             "of ₹80,00,000 stands, and the buyer’s gap of ₹6,00,000 is below the ₹8,00,000 threshold, so the buyer has "
             "nothing to declare.</p>"),
            ("What the Act says", "<p>Quoted from the Gazette text of the Income-tax Act, 2025 (Gazette of India, "
             "21 August 2025). Page numbers are the Gazette’s.</p>"
             + q("If the consideration received or accruing from the transfer of a capital asset, being land or building or both, "
                 "is less than the stamp duty value, then, for the purposes of section 72, the stamp duty value shall be deemed "
                 "to be the full value of the consideration received or accruing as a result of such transfer",
                 "Section 78(1), page 125")
             + q("if the stamp duty value does not exceed 110% of the consideration received or accruing from such transfer, "
                 "such consideration shall be deemed to be the full value of the consideration for section 72.",
                 "Section 78(1)(b), page 125")
             + q("the stamp duty value on the date of agreement may be taken as the full value of consideration, if–– (i) the "
                 "date of the agreement fixing the consideration and the date of registration for the transfer of the capital "
                 "asset are not the same; and (ii) part or full consideration is received on or before the date of the agreement "
                 "in “specified banking or online mode” as defined in section 66(32);",
                 "Section 78(1)(a), page 125")
             + q("The provisions of sub-section (1) shall not apply if the stamp duty value does not exceed 110% of the "
                 "consideration received or accrued",
                 "Section 53(2), page 86 (land or building that is not a capital asset)")
             + q("any immovable property— … (B) for a consideration, the stamp duty value of such property that exceeds such "
                 "consideration, if this excess amount is more than the higher of the following amounts:— (I) ₹ 50000; or "
                 "(II) 10% of the consideration;",
                 "Section 92(2)(m)(ii), page 139")
             + q("if the date of agreement fixing the amount of consideration for the transfer of immovable property and the "
                 "date of registration are not the same, the stamp duty value on the date of agreement shall apply, provided the "
                 "consideration, in whole or in part, has been paid in specified banking or online mode as defined in section "
                 "66(32) on or before the date of agreement",
                 "Section 92(4)(a), page 140")
             + q("“Specified Banking or Online Mode” shall mean transaction by an account payee cheque or an account payee bank "
                 "draft or use of electronic clearing system through a bank account or through such other electronic mode, as "
                 "may be prescribed;",
                 "Section 66(32), page 103")
             + "<p>The buyer’s later cost is in section 73(1), Table, serial number 17 (page 121): for property taxed under "
             "section 92(2)(m), the cost is “The value taken into account under section 92(2)(m)”. Section 92(3) (page 139 "
             "to 140) lists the receipts the buyer’s rule does not reach, including from a relative and under a will.</p>"),
            ("Things to know", bullets([
                "<b>All or nothing.</b> Past the margin, the whole stamp duty value is the seller’s price and the whole gap is "
                "the buyer’s income, not just the part above the margin.",
                "<b>Both sides can be hit.</b> The seller’s and buyer’s rules are separate, so one deal can raise both.",
                "<b>“May be taken”.</b> For the seller, section 78(1)(a) says the agreement-date value “may be taken”; for the "
                "buyer, section 92(4)(a) says it “shall apply”. This page uses the agreement-date value whenever the conditions "
                "are met. If that value is higher than the registration-date value, whether the seller can keep the lower one "
                "is not settled here: ask a chartered accountant.",
                "<b>A value that is too high.</b> If the stamp duty value is above the market value, the seller (and the "
                "buyer, through section 92(4)(b)) can ask for the value to be referred to a Valuation Officer (section 78(2)). "
                "If the officer’s value is higher, the stamp duty value still applies (section 78(3)).",
                "<b>Gifts.</b> A property received for nothing from a non-relative is taxed on its whole stamp duty value if over "
                + fl + ": see the " + tool("gift-tax-calculator", "gift tax calculator") + ".",
                "<b>The margin itself.</b> " + brk("sell-within-10-percent-of-circle-rate") + " explains the 110% rule for sellers.",
            ])),
            ("Questions", faq([
                ("What is the stamp duty value?", "The value a state authority adopts or assesses (or would assess) for stamp "
                 "duty on the property, often called the circle rate, guidance value or ready reckoner rate (section 2(105)). "
                 "The sub-registrar’s office or the state’s registration website gives it."),
                ("Is the seller taxed on the gap as well?", "Not as a separate income. The seller’s sale price becomes the stamp "
                 "duty value, so the capital gain (or business profit) goes up by the gap."),
                ("The gap is under " + fl + " but more than 10% of the price. Is the buyer taxed?", "No. The gap must be more than "
                 "the higher of the two, so a small deal with a gap under " + fl + " is never taxed under this rule."),
                ("Does cash paid at the agreement count?", "No. Only an account-payee cheque, an account-payee draft or a bank "
                 "transfer (section 66(32)) on or before the agreement date lets you use the agreement-date value."),
                ("Where does the buyer show this income?", "Under income from other sources in the return for the year the "
                 "property is received. Check the AIS on the " + "<a href=\"https://www.incometax.gov.in/iec/foportal/\" rel=\"noopener\">e-filing portal</a>"
                 ": the registrar reports larger property deals to the department."),
                ("When should I see a chartered accountant?", "When the gap is large, when the stamp duty value looks wrong, "
                 "for a sale between relatives or by a company or firm, or when a notice cites section 78 or 92(2)(m)."),
            ])),
        ],
        sources=[S_ACT, S_PORTAL],
        verified=VERIFIED,
    )
    return [t]
