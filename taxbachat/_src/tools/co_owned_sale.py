"""Co-owned property sale splitter: one sale of a house, flat or plot owned by two or more people, split owner by owner:
each owner's share of the price and cost, gain, exemption, tax and the buyer's TDS on their share. English only.

No tax or TDS sums of its own. Its script (static/t/co-owned-sale.js) loads the scripts of four other pages and calls
their calculators once per owner, on that owner's share, as the home sale net proceeds calculator does:
  property-capital-gains-calculator   prop-sale.js: gain, 12.5% or 20% with indexation, stamp duty value rule
  capital-gains-exemption-calculator  prop-exempt.js: sections 82, 85 and 86 (old 54, 54EC, 54F) for each owner
  property-purchase-tds-calculator    tdsp-prop.js: the 1% TDS for resident sellers and the ₹50 lakh test
  nri-property-tds-calculator         nrt-tds.js: the TDS on a non-resident owner's share

Read in the local Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), page numbers the
Gazette's; the Finance Act, 2026 (Gazette 30 March 2026) amends none of sections 24, 82 and 85, and amends Note 3 to
section 393(1) Table item 3 (section 84(a): "serial number 3(iii)" becomes "serial number 3(i)"):
- 393(1) Table item 3(i), p.399: "Rate: 1% of— (a) consideration for transfer of the immovable property; or (b) stamp
  duty value of such property, whichever is higher"; Note 1, p.399: the consideration "shall be the aggregate of the
  amounts paid or payable by all the transferees to the transferor or all the transferors for transfer of such
  immovable property for the purposes of the threshold limit"; Note 3 (as amended), p.400: deducted where the
  consideration or the stamp duty value "is equal to or greater than fifty lakh rupees".
- 82(1), p.126: "Where an individual or Hindu undivided family ... has long-term capital gains ... being a residential
  house ... purchased, or has within three years after that date constructed, one residential house in India".
- 85(2), p.129: bonds "shall not exceed fifty lakh rupees" for an assessee.
- 24(1), p.48: "For property co-owned with definite and ascertainable share, the co-owners shall not be assessed as an
  association of persons and their income computed separately ... as per their respective share". That section is in
  the house property Part (rent); the page cites it only for rent and says the gain split by share is its reading.
- Rules, 2026, rule 218(5)(b): the buyer's TDS under 393(1) Table item 3(i) goes with a challan-cum-statement in Form
  No. 141 within thirty days from the end of the month of deduction. Whether one Form 141 is filed per buyer and seller
  pair is not in the rule text: hedged."""
from tools.property import S_FA

VERIFIED = "2026-12-26"
SLUG = "co-owned-property-sale-splitter"

S_GZ = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 24 (co-owners, Gazette page 48), sections 82 "
        "and 85 (old 54 and 54EC, Gazette pages 126 to 129), section 393(1) Table item 3(i) and its Notes 1 and 3 (old "
        "194-IA, Gazette pages 399 to 400)",
        "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
S_RULES = ("Income Tax Department: Income-tax Rules, 2026 (rule 218(5)(b), Form 141)",
           "https://www.incometaxindia.gov.in/en/income-tax-rule-2026")
S_PORTAL = ("Income-tax e-filing portal: income tax returns",
            "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns")

def tools(ui):
    fld, seg, chk, date = ui.fld, ui.seg, ui.chk, ui.date
    faq, bullets, steps, table, tool = ui.faq, ui.bullets, ui.steps, ui.table, ui.tool

    owner = (
        fld("osh_{i}", "Share in the property, %", "As in the deed. Leave every share blank for equal shares", "50", dec=True)
        + seg("ores_{i}", "Where they live for tax", [("res", "Resident"), ("nr", "Non-resident")])
        + seg("oreg_{i}", "Regime", [("new", "New"), ("old", "Old")])
        + fld("osal_{i}", "Salary a year", "Gross, before the standard deduction. Blank if none")
        + fld("ooth_{i}", "Other income at slab rates", "Interest, rent after the 30% deduction, business profit")
        + fld("ohouse_{i}", "Put into a new house in their name", "Including a Capital Gains Account deposit. Bought 1 year before to 2 years after the sale, or built within 3")
        + fld("obonds_{i}", "Section 54EC (now 85) bonds they buy", "Within 6 months of the sale")
        + chk("oown_{i}", "Owns two or more other houses", "Plots only: section 54F (now 86) is then closed to them")
    )

    form = (
        ui.fs("The property",
              seg("asset", "What it is", [("house", "A house or flat"), ("land", "A plot of land")],
                  "A house can use section 54 (now 82); a plot uses 54F (now 86)")
              + date("pdate", "Date it was bought", "Of the registered deed or the allotment")
              + fld("pcost", "What was paid for the whole property", "The price plus stamp duty, registration and brokerage", "45,00,000")
              + ui.opt("Inherited, gifted or bought before 1 April 2001",
                       seg("acq", "How the owners got it", [("buy", "Bought it"), ("inh", "Inherited or gifted")],
                           "Inherited or gifted: put the previous owner’s cost and date above")
                       + date("idate", "Date they received it", "Inherited or gifted only")
                       + seg("ixfrom", "Index the cost from", [("prev", "The year the previous owner bought it"), ("mine", "The year they received it")],
                             "Courts have disagreed. The first gives a bigger cost")
                       + fld("fmv01", "Fair market value on 1 April 2001, whole property", "Bought before 2001: from a registered valuer")
                       + fld("stamp01", "Stamp duty value on 1 April 2001, whole property", "The 2001 value can’t be more than this"),
                       "Optional"))
        + ui.rep("imp", "Improvements to the whole property",
                 date("impd_{i}", "Date", "When it was paid for")
                 + fld("impa_{i}", "Amount", "Extra rooms, a new floor, major structural work. Not repairs or painting"),
                 label="Improvement", add="Add an improvement", least=1, most=15,
                 note="Work that added to the property, with bills. It is split by the same shares.")
        + ui.fs("The sale",
                date("sdate", "Date of the sale", "Of the sale deed")
                + fld("sprice", "Sale price of the whole property", "What the deed says all the buyers pay", "1,20,00,000")
                + fld("stamp", "Stamp duty value", "The circle or ready reckoner value on the sale date. Blank if the same as the price")
                + fld("scost", "Brokerage and other costs of selling", "For the whole property. Split by the same shares"))
        + ui.rep("ow", "The owners selling", owner, label="Owner", add="Add an owner", least=2, most=8,
                 note="One row for each co-owner on the deed. Each one’s gain, exemption and tax is worked out on their own share.")
    )

    example = {"asset": "house", "pdate": "2016-05-12", "pcost": "6000000", "sdate": "2026-09-15", "sprice": "12000000",
               "stamp": "12000000", "scost": "120000",
               "osh_1": "50", "ores_1": "res", "oreg_1": "new", "osal_1": "1800000", "ohouse_1": "2500000",
               "osh_2": "50", "ores_2": "res", "oreg_2": "new", "osal_2": "1400000"}

    t = dict(
        slug=SLUG,
        group="invest", also=["money", "nri", "family"], order=31,
        who=["home", "inv", "nri"],
        name="Co-owned property sale splitter",
        blurb="Selling a jointly owned house or plot: each co-owner’s share of the gain, their own exemption, tax and the buyer’s TDS.",
        keywords=["joint owner", "co-owner", "jointly owned property", "sell joint property", "husband wife property",
                  "joint property sale tax", "share of capital gain", "194ia joint", "tds two sellers", "54 joint owners",
                  "capital gains split", "nri co-owner"],
        h1="Co-owned property sale splitter",
        title="Co-owned property sale: capital gains and TDS for each owner",
        desc="Co-owned property sale splitter for a joint house or plot: each owner’s gain, exemption, tax and the "
             "buyer’s TDS on their share of one sale.",
        lede="Selling a house or plot you own with someone else? Enter the sale once and each owner’s share. You see each "
             "co-owner’s gain, the exemption their own reinvestment gives, their tax, and the TDS the buyer deducts on their share.",
        form=form,
        script="t/co-owned-sale.js",
        scripts=["t/cii.js", "t/prop-lib.js", "t/prop-sale.js", "t/prop-exempt.js", "t/tdsp-common.js", "t/tdsp-prop.js",
                 "t/nrt-core.js", "t/nrt-tds.js"],
        layout="stack",
        example=example,
        rbar=True,
        empty="Enter the purchase, the sale and each owner’s share to see the split.",
        out_title="The sale, owner by owner",
        assume="For individuals who own land or a building together with definite shares, held as an investment or home, "
               "not as stock in a business, and sell it in one deed. Each owner’s figures are their share of the cost, the "
               "price and the costs; each owner’s tax is the extra tax the gain adds to their own other income, with cess. "
               "Exemptions are taken as made on time, in the owner’s own name.",
        related=["section-54-new-house", "section-54ec-bonds", "capital-gains-account-scheme", "indexation-choice-on-property",
                 "section-54f-house-from-any-asset"],
        next=[("home-sale-net-proceeds-calculator", "Cash in hand after the loan and costs"),
              ("property-purchase-tds-calculator", "For the buyer: TDS on each payment, every seller"),
              ("capital-gains-exemption-calculator", "Plan one owner’s house or bonds in detail"),
              ("property-capital-gains-calculator", "Property capital gains, step by step, for one owner"),
              ("nri-property-tds-calculator", "A non-resident co-owner: TDS and a lower certificate"),
              ("joint-development-agreement-calculator", "Land given to a builder for flats: the joint development agreement", "en"),
              ("let-out-coowner-rent-splitter", "Still let out? Split the rent between the owners", "en")],  # round-77 rent pages
               # round-70 joint-development-agreement-calculator
        sections=[
            ("How the sale is split", steps([
                ("Each owner’s share", "The price, the stamp duty value, the cost, the improvements and the selling costs are "
                 "split by each owner’s share in the deed. Leave every share blank and they are taken as equal."),
                ("Each owner’s gain and tax", "Worked out on their share exactly as the "
                 + tool("property-capital-gains-calculator", "property capital gains calculator") + " does, with their own "
                 "residence, regime and other income: a resident who acquired the property before 23 July 2024 pays the lower "
                 "of 12.5% and 20% with indexation (section 112, now 197(3))."),
                ("Each owner’s exemption", "Each co-owner is a separate taxpayer. A new house (section 54, now 82; 54F, now 86 "
                 "for a plot) or 54EC bonds (now 85) cut only the gain of the owner who buys them, up to that owner’s own "
                 "limits, as in the " + tool("capital-gains-exemption-calculator", "capital gains exemption calculator") + "."),
                ("The buyer’s TDS", "For resident owners, 1% of the price or the stamp duty value, whichever is higher, split "
                 "by share. Whether it applies at all is tested on what all the buyers pay all the sellers together, not on "
                 "each share (Note 1 to section 393(1) Table item 3, old 194-IA). A non-resident owner’s share has TDS at the "
                 "capital gains rate with surcharge and cess (section 195, now 393(2)): see the "
                 + tool("nri-property-tds-calculator", "NRI property TDS calculator") + "."),
            ])),
            ("A worked example", "<p>Asha and Ravi bought a flat in equal shares on 12 May 2016 for ₹60,00,000 and sell it on "
             "15 September 2026 for ₹1,20,00,000, paying ₹1,20,000 in brokerage. Both are resident and in the new regime; "
             "Asha earns a salary of ₹18 lakh, Ravi ₹14 lakh. Asha puts ₹25,00,000 into a new flat; Ravi does not reinvest.</p>"
             + table(["", "Asha", "Ravi"], [
                 ["Share of the price", "₹60,00,000", "₹60,00,000"],
                 ["Share of the cost and selling costs", "₹30,60,000", "₹30,60,000"],
                 ["Long-term gain without indexation", "₹29,40,000", "₹29,40,000"],
                 ["Buyer’s TDS, 1% of each share", "₹60,000", "₹60,000"]])
             + "<p>Both bought before 23 July 2024, so each can take 20% with indexation instead of 12.5%: each one’s indexed "
             "gain is ₹15,76,364, and that is the lower tax for both. Asha’s ₹25,00,000 flat covers her whole indexed gain "
             "under section 54 (now 82), so her tax is nil and the TDS on her share comes back as a refund. Ravi pays ₹3,27,884 "
             "with cess, less the TDS already deducted on his share. Had the flat sold for ₹80 lakh, each share would be ₹40 lakh, "
             "under ₹50 lakh on its own, and the buyer would still deduct 1% from each, because the test is on the whole price.</p>"),
            ("Things to know", bullets([
                "<b>Shares come from the deed.</b> The calculator splits by the shares you enter. Where the deed names no "
                "shares, or the money came from one owner, whose gain it is can be argued: see a chartered accountant.",
                "<b>Each owner files their own return.</b> Co-owners with definite shares are not taxed as a group: section 24 "
                "(Gazette page 48) says so for rent from a co-owned house, and this page splits the gain the same way. That "
                "split of the gain is our reading; section 24 itself is about house property income.",
                "<b>Each owner’s own exemption.</b> Section 82 (old 54) gives an individual relief for “one residential "
                "house in India” bought or built in time; each co-owner can claim it for the house they buy. A new house "
                "bought jointly counts, as we read it, to the extent each owner pays for it.",
                "<b>TDS for each seller.</b> The buyer deducts on each seller’s share and pays it with Form 141 (rule 218(5)(b) "
                "of the Income-tax Rules, 2026) within 30 days from the end of the month. Whether the portal wants one Form 141 "
                "for each buyer and seller pair is not in the rule: check on the e-filing portal. Each seller should see "
                "their own share of the TDS in their Form 26AS or AIS.",
            ])),
            ("Questions", faq([
                ("My spouse paid nothing towards the house but is a co-owner. Is the gain split?", "Not always. If one spouse "
                 "paid for the share of the other, the gain on that share can be added to the payer’s income under the "
                 "clubbing rules. The " + tool("whose-income-is-it-clubbing-checker", "clubbing checker") + " explains when."),
                ("Each share is under ₹50 lakh. Does the buyer still deduct TDS?", "Yes, if the whole price or the stamp duty "
                 "value is ₹50 lakh or more. Note 1 to section 393(1) Table item 3 counts what all the buyers pay all the "
                 "sellers together."),
                ("One of us is an NRI. Does that change the TDS for the others?", "The resident owners’ TDS stays at 1% of "
                 "their share. The non-resident owner’s share has TDS at the capital gains rate on their whole share of the "
                 "price, unless they get a lower deduction certificate. How the ₹50 lakh test treats a mixed sale is not "
                 "spelt out: this page tests the whole price."),
                ("Can both of us claim section 54EC bonds?", "Yes, each up to their own limit, as each owner is a separate "
                 "taxpayer. The bonds must be bought in the owner’s own name within six months of the sale."),
                ("When should we see a chartered accountant?", "Shares not in the deed, money that came from one owner, an "
                 "inherited share with an unclear cost, a non-resident owner, or a house bought jointly to claim the exemption."),
            ])),
        ],
        sources=[S_GZ, S_FA, S_RULES, S_PORTAL],
        verified=VERIFIED,
    )
    return [t]
