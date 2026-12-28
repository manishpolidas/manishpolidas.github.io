"""Property buyer tax checklist: the tax steps when you buy a house, flat or plot. The TDS to deduct and the dates to
deposit it and give the seller the certificate, the stamp duty value gap, the cash limit, and the branch for a
non-resident seller, with a calendar file. Script: static/t/property-buyer.js. Translated in every language:
tools/i18n/<code>/calc/property_buyer_checklist.py.

No sums of its own. The script loads the scripts of four other pages and calls their calculators through TB.calc
(each registers there and wires a form only on its own page):
  property-purchase-tds-calculator   tdsp-prop.js: 1% of the higher of the price and the stamp duty value (20% with no PAN)
  nri-property-tds-calculator        nrt-tds.js: the capital gains rate with surcharge and cess, and the buyer's dates
  property-deal-value-gap-checker    property-gap.js: the buyer's gap test, section 92(2)(m)(ii)(B), and its extra tax
  cash-rules-checker                 cash-rules.js: section 185 on a "specified sum" taken in cash
The tolerances and limits come from those pages' own Python (GAP_RULES, LAW), passed in this page's data.

Read in the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025; page numbers the Gazette's):
  - section 393(1), Table, serial number 3(i) (page 399): "Any consideration for transfer of any immovable property
    (other than agricultural land)", rate "1% of— (a) consideration for transfer of the immovable property; or (b) stamp
    duty value of such property, whichever is higher", "Threshold limit: Fifty lakh rupees and as per Note 3"; Note 1
    (page 399): the threshold is tested on "the aggregate of the amounts paid or payable by all the transferees to the
    transferor or all the transferors"; Note 3 (page 400): "the income-tax shall be deducted where consideration for
    transfer of any immovable property or the stamp duty value of such property, is equal to or greater than fifty lakh
    rupees" - the Gazette text says "serial number 3(iii)"; the Finance Act, 2026, section 84(a), substitutes "serial
    number 3(i)" (read in the Act as enacted, egazette 271439).
  - section 393(2) (page 404): tax deducted on a sum paid to a non-resident at the rate in the Table's column E.
  - section 397(2)(b)(i)(C) (page 420): with no PAN, "20% in any other case" if higher.
  - section 92(2)(m)(ii)(B) (page 139): "for a consideration, the stamp duty value of such property that exceeds such
    consideration, if this excess amount is more than the higher of the following amounts:— (I) ₹ 50000; or (II) 10% of
    the consideration"; 92(3) relatives, 92(4)(a) the agreement-date value (page 140). Not amended by the Finance Act, 2026.
  - section 185(1) (page 212): "No person shall take or accept from another person any loan or deposit or specified sum,
    except through— (a) an account payee cheque; or (b) account payee bank draft; or (c) electronic clearing system
    through a bank account; or (d) any other prescribed electronic mode, if,–– (i) the amount or the aggregate amount of
    such loan, deposit, or specified sum ... is ₹ 20000 or more"; section 189(c) (page 213): "“specified sum” means any
    sum of money receivable, whether as advance or otherwise, in relation to transfer of an immovable property, whether
    or not the transfer takes place"; section 186(2)(b) (page 213): section 186 does not apply to "transactions of the
    nature referred to in section 185"; section 450 (page 458): a penalty on the person who takes or accepts, "equal to
    the amount of the loan or deposit or specified sum so taken or accepted".
  - Income-tax Rules, 2026: rule 218(3): TDS under section 393(1) Table serial number 3(i) is paid "within a period of
    thirty days from the end of the month in which the deduction is made and shall be accompanied by a challan-cum-
    statement in Form No. 141"; the certificate table under rule 215: serial number 3(i), Form No. 132, "Within fifteen
    days from the due date for furnishing challan cum statement in Form No. 141".
Not confirmed, so hedged on the page: the buyer's extra tax on the gap is an estimate at slab rates; whether a seller's
cash of under ₹20,000 in several parts is one aggregate (the page adds every cash part together, as 185(1)(i) reads)."""
import config as C
from tools.property_gap import GAP_RULES
from tools.cash_rules import LAW, PARTIES

VERIFIED = "2026-12-25"
SLUG = "property-buyer-checklist"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 92(2)(m) on page 139, sections 185, 186 and 189 "
       "on pages 212 to 213, section 393(1) Table serial number 3(i) and its Notes on pages 399 to 400, section 393(2) on "
       "page 404, section 397(2) on page 420, section 450 on page 458", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 84(a): Note 3 to section 393(1) Table serial number 3 now reads “serial number 3(i)”",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, rule 218(3) (Form No. 141 within thirty days from the end of the month) and rule 215 "
         "(Form No. 132) (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
PORTAL = ("Income-tax e-filing portal", "https://www.incometax.gov.in/iec/foportal/")

CSS = (".pbc-h{margin:16px 0 4px}.pbc-ck{margin:6px 0 0;padding-inline-start:22px}.pbc-ck li{margin:6px 0}"
       ".pbc-ics{margin:12px 0 0}")


def _data():
    d = dict(GAP_RULES)
    d.update(law=LAW, ex=[v for v, _, e in PARTIES if e], itr=C.DEADLINES["itr"]["iso"], year=C.TAX_YEAR,
             start=f"{int(C.TAX_YEAR[:4])}-04-01")
    return d


def tools(ui):
    fld, fs, seg, chk, date, opt = ui.fld, ui.fs, ui.seg, ui.chk, ui.date, ui.opt
    lim, fl = ui.inr(LAW["take"]), ui.inr(GAP_RULES["floor"])
    form = (
        fs("The deal",
           seg("sres", "The seller is", [("res", "Resident in India"), ("nri", "Non-resident (NRI)")],
               "For tax, not citizenship. A non-resident seller means a different TDS")
           + fld("price", "Price you pay", "All of it: the token, the advances and the rest", "80,00,000")
           + fld("sdv", "Stamp duty value", "The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price", "92,00,000")
           + date("pd", "Date you pay", "The registration date, or the day you pay most of the price")
           + chk("nopan", "The seller has not given me a PAN")
           + fld("cash", "Paid in cash", "Any part of the price, the token or an advance, in cash", "0"))
        + opt("Agreement signed before registration",
              chk("early", "The agreement fixing the price was signed on an earlier date than the registration")
              + chk("bank", "Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer")
              + fld("sdvagr", "Stamp duty value on the agreement date", "Used instead of the value above when both boxes are ticked"),
              "Optional")
        + opt("You and the seller",
              chk("rel", "I am buying from a relative")
              + fld("inc", "Your other taxable income this year", "After deductions. Only to estimate the tax on a stamp duty value gap", "12,00,000")
              + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
              + seg("term", "A non-resident seller has owned it", [("lt", "More than 24 months"), ("st", "24 months or less")]),
              "Optional"))
    return [dict(
        slug=SLUG,
        group="invest", also=["money", "nri"], order=30, rbar=True, who=["home", "inv", "nri"],
        name="Property buyer tax checklist",
        blurb="Buying a home or plot: the TDS to deduct and when to deposit it, the stamp duty value gap, the cash limit and the NRI seller rule.",
        keywords=["buying a house", "buy flat", "property purchase", "buyer checklist", "tds on property", "194ia", "form 141",
                  "form 26qb", "form 132", "16b", "stamp duty value", "circle rate", "56(2)(x)", "cash for property",
                  "269ss", "nri seller", "section 393", "section 185"],
        h1="Property buyer tax checklist",
        title="Buying a home: tax checklist for the buyer (TDS, stamp duty value, cash)",
        desc="Buying a house, flat or plot? The TDS to deduct and its deposit date, the stamp duty value gap, the cash limit "
             "and the rule for an NRI seller.",
        lede="Buying a house, flat or plot? Enter the price, the stamp duty value and the date you pay. You see the TDS to "
             "deduct and the dates to deposit it, whether the stamp duty value gap is your income, whether cash is allowed, "
             "and what changes when the seller is a non-resident.",
        form=form,
        script="t/property-buyer.js",
        scripts=["t/tdsp-common.js", "t/tdsp-prop.js", "t/nrt-core.js", "t/nrt-tds.js", "t/property-gap.js", "t/cash-rules.js"],
        css=CSS,
        data=_data(),
        example={"sres": "res", "price": "8000000", "sdv": "9200000", "pd": "2026-08-20", "inc": "1200000", "regime": "new"},
        empty="Enter the price you pay to see your checklist.",
        out_title="Your purchase",
        assume="For an individual buying land or a building (not agricultural land) from another individual, from 1 April "
               "2026. TDS, the gap and the cash rule are worked out by the property purchase TDS calculator, the TDS on "
               "property bought from an NRI, the property deal value gap checker and the cash rules checker.",
        related=["sell-within-10-percent-of-circle-rate", "lower-tds-when-an-nri-sells-property"],
        # Only translated pages here: an English-only page's label would stay English on the 22 language versions
        # (the gap, NRI TDS and cash rules pages are linked from the English sections instead).
        next=[("property-purchase-tds-calculator", "TDS on each payment, with joint buyers or sellers"),
              ("flat-gst-checker", "Is the builder charging the right GST?", "en")],  # round-95 flat-gst-checker
        sections=[
            ("How the checklist is worked out", ui.steps([
                ("The seller’s PAN", "Get it before the first payment. With no PAN, TDS is at least 20% (section 397(2), "
                 "Gazette page 420)."),
                ("TDS for a resident seller", "1% of the price or the stamp duty value, whichever is higher, when either is "
                 "₹50 lakh or more (section 393(1), Table serial number 3(i), old 194-IA; Note 3 as amended by the Finance "
                 "Act, 2026). Every buyer deducts if the whole price crosses the line, even if each share does not. Pay it "
                 "with Form 141 on the e-filing portal within thirty days from the end of the month you deduct (rule "
                 "218(3)), and give the seller Form 132 within fifteen days after that. No TAN is needed."),
                ("TDS for a non-resident seller", "The capital gains rate with surcharge and cess on the whole price, with "
                 "no ₹50 lakh threshold (section 393(2), old 195), worked out by the "
                 + ui.tool("nri-property-tds-calculator", "TDS on property bought from an NRI") + " calculator."),
                ("The stamp duty value gap", "If the stamp duty value is more than the price by more than the higher of "
                 + fl + " and 10% of the price, the whole gap is your income from other sources (section 92(2)(m), old "
                 "56(2)(x)), as the " + ui.tool("property-deal-value-gap-checker", "property deal value gap checker")
                 + " works it out. Not for a purchase from a relative."),
                ("Cash", "The seller may not take " + lim + " or more in cash for a property, the advance included "
                 "(section 185; “specified sum”, section 189(c)), or face a penalty equal to the cash (section 450). Pay "
                 "by account payee cheque or draft, or by bank transfer. The "
                 + ui.tool("cash-rules-checker", "cash rules checker") + " covers loans and other receipts."),
            ])),
            ("A worked example", "<p>Asha buys a flat from a resident for ₹80,00,000 and registers it on 20 August 2026. The "
             "stamp duty value is ₹92,00,000. Her other income is ₹12,00,000, in the new regime.</p>"
             + ui.table(["Step", "Amount"], [
                 ["TDS: 1% of the higher figure, the stamp duty value of 92,00,000", "₹92,000"],
                 ["She pays the seller 80,00,000 − 92,000", "₹79,08,000"],
                 ["Deposit with Form 141: 30 days from 31 August 2026", "30 September 2026"],
                 ["Form 132 to the seller: 15 days later", "15 October 2026"],
                 ["Gap: 92,00,000 − 80,00,000, more than the higher of " + fl + " and 8,00,000", "₹12,00,000 income"],
             ]) + "<p>The gap is added to her income for tax year 2026-27, and the stamp duty value becomes her cost when she "
             "sells. The calculator estimates the extra tax from the income you enter.</p>"),
            ("Things to know", ui.bullets([
                "<b>Each payment.</b> TDS is deducted when you pay or credit, so a token or an instalment has its own "
                "deposit date: the " + ui.tool("property-purchase-tds-calculator", "property purchase TDS calculator")
                + " lists them, with joint buyers and sellers.",
                "<b>Agricultural land</b>, as the Act defines it, is outside the 1% TDS (Table serial number 3(i) says “other than agricultural land”).",
                "<b>Not advice.</b> For joint ownership, a builder’s instalments, or a seller abroad, ask a chartered "
                "accountant.",
            ])),
            ("Questions", ui.faq([
                ("Is the 1% TDS my tax?", "No. It is the seller’s tax, which you deduct from the price and pay in their "
                 "name. The seller claims it in their return."),
                ("What if I miss the deposit date?", "Interest and a late fee can apply. Deposit as soon as you can; the "
                 + ui.tool("property-purchase-tds-calculator", "property purchase TDS calculator") + " shows the dates."),
                ("Can I pay part of the price in cash?", "Only under " + lim + " in all, the token included. The penalty "
                 "falls on the seller who takes it (section 450)."),
                ("Does the gap rule apply to a new flat from a builder?", "Yes, if the flat’s stamp duty value is more "
                 "than the price by more than the limit. The agreement-date value can apply if part was paid by bank "
                 "on or before the agreement (section 92(4)(a))."),
            ])),
        ],
        sources=[ACT, FA, RULES, PORTAL],
        verified=VERIFIED,
    )]
