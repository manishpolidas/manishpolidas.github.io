"""TCS ledger for sellers (round 81, English only): the TCS on each sale, the buyer declarations that make it nil, and the deposit, statement and
certificate dates. tcs-calculator is for the buyer, one payment at a time; tds-deductor-ledger is for payers. Script: static/t/tcs-ledger.js.
Rates: TB.TCS in static/t/tds-tcs.js. Dates: TB.ledger in static/t/tds-ledger.js. Tests: tests/tcs_ledger.json. CSS prefix: none.

Read on 27 December 2026:
  - Income-tax Act, 2025 (egazette 265620), section 394, pages 417 to 419: (1)(c) collect "at the time of debiting of the amount payable by the
    buyer ... or at the time of receipt ... whichever is earlier"; Table Sl. No. 6 "Sale consideration exceeding ten lakh rupees"; (2) no
    collection from a resident buyer who gives a declaration that goods in Sl. Nos. 1 to 5 are "for the purposes of manufacturing, processing or
    producing articles or things or for generating power; and not for trading purposes"; (3) one copy to the Commissioner by the seventh of the
    next month. Section 397(2)(b)(ii) and (d), pages 420 to 421: no PAN. Section 402(6) Table Sl. Nos. 2, 3 and 5, pages 425 to 426: buyers left
    out. Section 402(33), page 430: who is a seller (individual or HUF: over one crore, or fifty lakh for a profession, in the year before).
  - Finance Act, 2026 (egazette 271439), section 85: Sl. Nos. 1, 2, 4 and 5 now 2%, tour packages 2%.
  - Income-tax Rules, 2026 as first notified: rule 212 (Form 127, in duplicate), rule 215 (Form 133 within 15 days of the statement's due
    date), rule 218(2) (7th of the next month; 30 April for March), rule 219 (Form 143, quarterly).
The TCS calculator taxes luxury goods from exactly ₹10 lakh (VERIFY row 40, open). The Act's words are "exceeding", so this page uses the vehicle
rule (same rate, above ₹10 lakh) for them.
Not settled or not sourced, hedged on the page: (a) GST in the amount; (b) a declaration given after the sale; (c) vehicles sold to dealers; (d) the
notified luxury list; (e) a trust or association as seller; (f) a government buyer of a tour; (g) surcharge and cess for a non-resident buyer; (h)
rule 212 leaves out power generation, which section 394(2) names."""
VERIFIED = "2026-12-27"
SLUG = "tcs-seller-ledger"
ACT = ("Income-tax Act, 2025: section 394, tax collected at source (Gazette pages 417 to 419); section 397(2), no PAN (pages 420 to 421); section "
       "402(6) and (33), buyers and sellers (pages 425 to 430)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 85, the new rates", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rule 212, Form 127; rules 215, 218 and 219, certificate, deposit and statement",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

# id: name, the kind in TB.TCS, group (g goods with a declaration, v vehicle or luxury, t tour, p parking, toll or mine)
KINDS = {
    "scrap": ("Scrap", "min", "g"), "liq": ("Alcoholic liquor", "min", "g"), "tim": ("Timber or other forest produce", "min", "g"),
    "tendu": ("Tendu leaves", "min", "g"), "coal": ("Coal, lignite or iron ore", "min", "g"),
    "car": ("Motor vehicle", "car", "v"), "lux": ("Notified luxury goods", "car", "v"),
    "tour": ("Overseas tour package", "tour", "t"), "park": ("Parking lot, toll plaza, mine or quarry", "min", "p"),
}


def tools(ui):
    fld, sel, y = ui.fld, ui.sel, ui.TAX_YEAR
    data = dict(kinds={k: dict(name=a, eng=b, grp=c) for k, (a, b, c) in KINDS.items()})
    row = (ui.date("dt_{i}", "Date", "You bill the buyer or get paid, whichever is first")
           + fld("nm_{i}", "Buyer", "A name or initials. No PAN or Aadhaar number", "", kind="text")
           + sel("kind_{i}", "What you sold", [(k, x[0]) for k, x in KINDS.items()], pick="scrap")
           + fld("amt_{i}", "Sale amount", "In rupees, before TCS", "5,00,000")
           + sel("use_{i}", "What the buyer will do, or who it is", [
               ("make", "Use it to make goods or power"), ("trade", "Resell it"), ("own", "Personal use, bought at retail"),
               ("gov", "Government, embassy or consulate"), ("psu", "Public sector company"), ("club", "Club"),
               ("bus", "Public sector company that carries passengers"), ("loc", "Local authority"), ("oth", "Something else, or not sure")], pick="trade")
           + ui.date("decl_{i}", "Form 127 received on", "Only if the buyer will make goods or power. Blank if not received")
           + sel("pan_{i}", "Buyer’s PAN", [("y", "Valid PAN given"), ("n", "None, or inoperative")], pick="y")
           + sel("res_{i}", "Buyer lives or is based", [("in", "In India (resident)"), ("pe", "Abroad, with a business base in India"),
                                                      ("nope", "Abroad, with no business base in India")], pick="in"))
    form = (ui.fs("You, the seller",
                  sel("styp", "Who is selling", [
                      ("yes", "Company, firm, co-operative, government body"),
                      ("yes2", "Individual or HUF, sales last year above ₹1 crore (profession: ₹50 lakh)"),
                      ("small", "Individual or HUF, sales last year within that limit"), ("other", "Trust, association or other")], pick="yes"))
            + ui.rep("sl", "Your sales", row, label="Sale", add="Add a sale", least=1, most=200,
                     note="Saved only in this browser as you type.")
            + '<p><button type="button" class="lnk" id="tcs-clear">Clear my ledger</button></p>')
    return [dict(
        slug=SLUG, group="business", also=["filing"], order=45, who=["biz"],
        name="TCS ledger for sellers",
        title=f"TCS ledger for sellers: rate, Form 127 and dates, FY {y}",
        desc=f"Sell scrap, liquor, timber, minerals, cars or tours? List your sales for FY {y} to see the TCS on each, who can give Form 127, and "
             "your deposit and filing dates.",
        blurb="List your sales of scrap, liquor, timber, minerals, vehicles or tours: the TCS on each, buyer declarations, and the dates.",
        keywords=["tcs seller", "tcs on scrap", "tcs ledger", "tcs register", "form 127", "form 27c", "form 143", "form 27eq", "206c", "section 394",
                  "tcs on car sale", "tcs deposit due date", "tcs return due date"],
        h1="TCS ledger for sellers",
        lede="Some sellers must collect tax from the buyer on top of the price. List your sales to see the TCS on each, which buyers can declare it "
             "away, and when to deposit and file.",
        form=form, script="t/tcs-ledger.js", scripts=("t/tds-tcs.js", "t/tds-ledger.js"), data=data,
        example={"styp": "yes", "dt_1": "2026-11-10", "nm_1": "R. Traders", "kind_1": "scrap", "amt_1": "500000", "use_1": "trade",
                 "dt_2": "2026-12-05", "nm_2": "S. Steel", "kind_2": "scrap", "amt_2": "800000", "use_2": "make", "decl_2": "2026-12-01",
                 "dt_3": "2026-12-20", "nm_3": "K. Rao", "kind_3": "car", "amt_3": "1500000", "use_3": "oth"},
        empty="Add a sale, with its date and amount.",
        out_title="What to collect, deposit and file",
        next=[("tds-late-interest-fee-calculator", "Deposited or filed late? Interest and fee"),
              ("tds-certificate-issue-planner", "Give buyers their Form 133 on time", "en"),
              ("lower-or-nil-tds-on-business-receipts", "Buyer has too much tax collected? The certificate route", "en"),
              ("tds-deductor-ledger", "TDS on the payments you make")],
        assume=f"Rates are those of the TCS calculator for tax year {y}. The whole sale is taken on the date you enter, even if it is paid in parts. "
               "Government offices have their own deposit dates. This page is not linked to the tax portal.",
        sections=[
            ("What is covered", ui.table(["What you sell", "TCS", "Can Form 127 make it nil?"], [
                ["Scrap, liquor, tendu leaves, coal, lignite, iron ore", "2%", "Yes"],
                ["Timber, and other produce from a forest lease", "2%", "Yes"],
                ["A motor vehicle, or notified luxury goods, above ₹10 lakh", "1% of the whole price", "No"],
                ["Overseas tour package", "2%", "No"],
                ["Use of a parking lot, toll plaza, mine or quarry for business", "2%", "No"],
            ]) + "<p>This is section 394 of the 2025 Act (old section 206C), with the rates changed by the Finance Act, 2026. With no valid PAN the rate "
             "is higher.</p>"),
            ("A worked example", "<p>A workshop sells scrap to two buyers.</p>" + ui.table(["Sale", "TCS"], [
                 ["₹5,00,000 of scrap to a trader on 10 November", "₹10,000"],
                 ["₹8,00,000 of scrap to a steel maker on 5 December, with Form 127 received on 1 December", "Nil"]])
             + "<p>The ₹10,000 is paid to the government by 7 December. The steel maker’s declaration goes to the tax office by 7 January.</p>"),
            ("Form 127, the buyer’s declaration", ui.bullets([
                "Only a buyer resident in India can give it, for goods it will use to make, process or produce something, or to generate power. "
                "The rule on the form leaves out power, so a power producer should check the form’s wording.",
                "It is not for goods that will be resold.",
                "Take two copies. Send one to the Commissioner by the 7th of the month after you receive it.",
                "Form 127 replaces the old Form 27C.",
            ])),
            ("Dates", ui.table(["What", "By"], [
                ["Deposit the TCS", "7th of the next month. For March, 30 April"],
                ["Form 143, the quarterly statement (old Form 27EQ)", "31 July, 31 October, 31 January, 31 May"],
                ["Form 133, the certificate to the buyer", "15 days after the statement’s due date"],
            ])),
            ("Buyers with no TCS", ui.bullets([
                "<b>Goods such as scrap or timber:</b> governments, embassies, public sector companies, clubs, and retail buyers for personal use.",
                "<b>Vehicles and luxury goods:</b> governments, embassies, local authorities, and public sector companies that carry passengers.",
                "<b>Tour packages:</b> local authorities and public sector companies.",
            ])),
            ("Questions", ui.faq([
                ("Do I add GST before working out TCS?", "We could not confirm this under the 2025 Act. Ask your accountant which amount to use, "
                 "then enter that one for every sale."),
                ("A car is paid for in parts. What do I enter?", "Enter the full price once, on the first date you bill or are paid. The ₹10 lakh test is on the sale price. "
                 "Your accountant may collect the TCS with each part instead."),
                ("Is my ledger sent anywhere?", "No. It stays in this browser. Use the clear button under the sales to delete it."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department.",
        sources=[ACT, FA, RULES], verified=VERIFIED,
    )]
