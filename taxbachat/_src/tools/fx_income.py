"""Round 64: foreign income in rupees (group "nri"), English only.

Which day's SBI telegraphic transfer (TT) buying rate converts a foreign salary, dividend, interest, sale or other
income into rupees, the rupees at the rate the user types (the page never fetches or states a rate), the foreign tax
on it converted for credit, and the Form 44 deadline. Logic: static/t/fx-income.js (TB.fxi.compute, pure).

Read in the Income-tax Rules, 2026 (notified 20 March 2026, the R26 PDF on incometax.gov.in; local text copy):
  Rule 206(1): "The rate of exchange for the calculation of the value in rupees of any income ... in foreign currency
      ... shall be the telegraphic transfer buying rate of such currency as on the specified date."
  Rule 206(2)(b)(i), Table: 1. Salaries: "Last day of the month, immediately preceding the month in which salary is
      due, or is paid in advance, or arrears." 2. Interest on securities: "Last day of the month, immediately
      preceding the month in which the income is due." 3. House property, business or profession (not item 4) and
      other sources "(excluding dividends and interest on securities)": "Last day of the tax year of the assessee."
      5. Dividends: "Last day of the month, immediately preceding the month in which dividend is declared,
      distributed, or paid by the company." 6. Capital gains: "Last day of the month, immediately preceding the month
      of in which the capital asset ... is transferred".
  Rule 206(3): sub-rule (1) does not apply to item 3 income "received in, or brought into India ... before the
      specified date" under the Foreign Exchange Regulation Act, 1973.
  Rule 207(3)(b): the TT buying rate is SBI's rate "for buying such currency ... where such currency is made available
      to that bank through a telegraphic transfer"; Rule 207(1) (TDS only) allows "the last such published rate"
      where none is published that day. Rule 206 has no such line: the page says so.
  Rule 76(7)(b): foreign tax converted at the TT buying rate "on the last day of the month immediately preceding the
      month in which such tax has been paid or deducted".
  Rule 76(10)(a): the statement "in Form No. 44"; 76(12): Form 44 and the proof "shall be furnished within twelve
      months from the end of the relevant tax year ... and the return for such tax year has been furnished within the
      time specified under section 263(1) or (4)"; 76(13): with an updated return (section 263(6)(a)), "on or before
      the date on which such return is furnished"; 76(14): again when foreign tax credited is refunded; 76(16)(b):
      verified by an accountant where the foreign tax "equals or exceeds" ₹1,00,000.
Income-tax Act, 2025 (Gazette, 21 August 2025): section 263(1) return by the due date (page 290); 263(4) belated
return "within nine months from the end of the relevant tax year" and 263(6)(a) updated return (page 292). The
Finance Act, 2026 (egazette 2026/271439; the clause after its amendment of section 262) substitutes 263(1)(c) (due
dates) and 263(5) (revised return, twelve months) and amends 263(6)(b), (c) and (e); it leaves 263(1)'s "on or before
the due date", 263(4) and 263(6)(a) as quoted here.
Not checked: later amendments to Rules 76 and 206 after March 2026 (the page says to check the form on the portal)."""
import config as C

VERIFIED = "2026-12-26"
SLUG = "foreign-income-rupee-converter"
R26 = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"
ACT = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"

KINDS = [("sal", "Salary for work abroad"), ("div", "Dividends"), ("int", "Bank interest or other interest"),
         ("ios", "Interest on bonds or debentures (securities)"), ("cg", "A sale: shares, property or other assets"),
         ("biz", "Business or freelance income, or sales of your business"), ("rent", "Rent from property abroad"),
         ("oth", "Other income")]


def tools(ui):
    fld, sel, seg, datef, chk = ui.fld, ui.sel, ui.seg, ui.date, ui.chk
    y0 = int(C.TAX_YEAR[:4])
    f44 = f"31 March {y0 + 2}"          # twelve months from the end of the tax year (Rule 76(12))
    ty_end = f"31 March {y0 + 1}"
    form = (
        ui.fs("The income",
              sel("kind", "What it is", KINDS, pick="div")
              + datef("dt", "Date", "Salary: the month it was due or paid. Dividend: declared, distributed or paid. "
                                    "Sale: the day you sold. Anything else: any day it was earned")
              + fld("amt", "Amount, in the foreign currency", "Before any tax withheld abroad", "1,000", dec=True)
              + fld("fx", "₹ for one unit of the currency",
                    "SBI’s TT buying figure for the date this page gives you. Leave blank to see the date first",
                    "85.00", dec=True))
        + ui.fs("Tax withheld abroad",
                fld("ftax", "Foreign tax on it, in the foreign currency", "Optional. Withheld or paid there", dec=True)
                + datef("tdt", "Date the tax was paid or withheld", "Blank: the same date as the income")
                + fld("tfx", "₹ for one unit on the tax’s date",
                      "Only if the page gives the tax a different date from the income", dec=True))
        + ui.fs("Your return for that tax year",
                seg("ret", "How you file it", [("ontime", "By the due date or as a belated return"),
                                               ("upd", "As an updated return")])
                + chk("in", "The money came into India before the date this page gives",
                      "Only for interest, rent, business or other income, where the date is the end of the tax year"))
    )
    table = ui.table(
        ["Income", "Rate date (Rule 206 Table)"],
        [["Salary", "Last day of the month before the month the salary is due, or paid in advance or as arrears (item 1)"],
         ["Interest on securities (bonds, debentures)", "Last day of the month before the month the interest is due (item 2)"],
         ["Dividends", "Last day of the month before the month the dividend is declared, distributed or paid (item 5)"],
         ["Capital gains on a sale", "Last day of the month before the month of the sale (item 6)"],
         ["Bank interest, rent, business or freelance income, other income",
          f"Last day of the tax year: {ty_end} for {C.TAX_YEAR} (item 3)"],
         ["Foreign tax withheld or paid, for credit", "Last day of the month before the month it was paid or withheld "
          "(Rule 76(7)(b))"]])
    page = dict(
        slug=SLUG,
        group="nri", also=["filing", "invest"], order=31, who=["nri", "esop", "inv", "salaried"],
        name="Foreign income in rupees: exchange rate date and Form 44",
        desc="Foreign salary, dividend, interest or sale? Find which day's SBI TT buying rate the Rules use, the "
             "amount in rupees and when Form 44 is due.",
        blurb="Which day’s SBI TT buying rate converts foreign salary, dividends, interest or a sale into rupees "
              "(Rule 206), the rupees and foreign tax at the rate you type, and the Form 44 deadline.",
        keywords=["tt buying rate", "sbi tt rate", "rule 206", "rule 115", "exchange rate foreign income",
                  "convert foreign income to rupees", "foreign dividend rupees", "rsu dividend conversion",
                  "foreign salary rupees", "form 44", "form 44 due date", "rule 76", "form 67", "schedule fsi",
                  "foreign tax credit exchange rate"],
        h1="Foreign income in rupees: which exchange rate, and when Form 44 is due",
        lede="Earned a salary, dividends, interest or a gain abroad? Pick the kind of income and its date. The page "
             "tells you which day’s SBI telegraphic transfer (TT) buying rate the Income-tax Rules, 2026 use for it. "
             "Type that rate to get the rupees for your return, the foreign tax in rupees for credit, and the last "
             "day for Form 44.",
        form=form,
        script="t/fx-income.js",
        layout="stack",
        example={"kind": "div", "dt": f"{y0}-06-15", "amt": "1000", "fx": "85", "ftax": "250"},
        empty="Pick the kind of income and enter its date to see which day’s rate to use.",
        out_title="Your rate date and rupees",
        assume="This page does not know SBI’s rates: you type the figure, and it multiplies. The example’s ₹85 for a "
               "dollar is only an illustration, not SBI’s rate for any day. It gives the rate date under Rule 206 of "
               "the Income-tax Rules, 2026, for a resident individual. Information, not advice.",
        related=["dtaa-relief-and-foreign-tax-credit", "foreign-tax-credit-on-rsus", "rnor-status-on-return"],
        next=[("foreign-tax-credit-calculator", "Work out the foreign tax credit"),
              ("schedule-fa-helper", "Report the asset in Schedule FA"),
              ("nri-share-gain-currency-calculator", "A non-resident’s gain on Indian shares (Rule 52 rates)")],  # round-64 nri-share-gain-currency-calculator
        sections=[
            ("Which day’s rate", "<p>Rule 206 of the Income-tax Rules, 2026 says foreign income is converted at "
             "“the telegraphic transfer buying rate of such currency as on the specified date”, and its Table gives "
             "the date for each kind of income. The TT buying rate is the State Bank of India’s rate for buying the "
             "currency when it comes in by telegraphic transfer (Rule 207(3)(b)).</p>" + table
             + "<p>So a dividend paid on 15 June uses the rate for 31 May, while interest on a bank deposit abroad "
             f"uses the rate for the last day of the tax year, whenever in the year it was credited.</p>"),
            ("Form 44: the foreign tax credit form", ui.bullets([
                f"From tax year {C.TAX_YEAR}, the statement of foreign income and foreign tax is Form 44 (Rule 76(10)(a) "
                "of the Income-tax Rules, 2026). Form 67 was the form for 2025-26 and earlier. Check the form on the "
                "e-filing portal when you file, in case the rules have been amended since.",
                f"<b>Deadline:</b> within twelve months from the end of the tax year (Rule 76(12)), so by {f44} for "
                f"{C.TAX_YEAR}, provided your return was filed by its due date (section 263(1)) or as a belated "
                "return (section 263(4)).",
                "With an updated return (section 263(6)(a)), file Form 44 on or before the day you file that return, "
                "for the income in it (Rule 76(13)).",
                "A chartered accountant must verify it if the foreign tax for the year is ₹1 lakh or more "
                "(Rule 76(16)).",
                "If the other country later refunds tax you took credit for, file Form 44 again (Rule 76(14)).",
            ])),
            ("Things the rule does not settle", ui.bullets([
                "<b>No rate published that day.</b> The rate date can be a Sunday or a bank holiday. Rule 207, which "
                "covers tax deducted in India, allows the last rate published before it; Rule 206 doesn’t say. Ask "
                "a chartered accountant which rate to use.",
                "<b>Dividends.</b> The rule names the month the dividend is “declared, distributed, or paid”. Where "
                "those fall in different months, it doesn’t say which one wins.",
                "<b>Sales.</b> Item 6 gives the date for the capital gain. How the cost of foreign shares is "
                "converted is not in this table; ask a chartered accountant.",
                "<b>Money brought into India early.</b> For bank interest, rent, business and other income, the "
                "end-of-year date doesn’t apply where the money came into India before that date (Rule 206(3)).",
                "<b>Income before 1 April 2026</b> fell under the Income-tax Rules, 1962 (Rule 115). This page uses "
                "the 2026 Rules; check Rule 115 for earlier years.",
            ])),
            ("Questions", ui.faq([
                ("Can I use the rate my bank or broker gave me?", "Not for your return. The rules use SBI’s TT buying "
                 "rate on the date in the table, not the rate at which your money was actually converted."),
                ("Why does the page not show SBI’s rate?", "It doesn’t fetch anything from other sites. Look up SBI’s "
                 "TT buying rate for the date the page gives and type it in."),
                ("Do RSU dividends follow the dividend date?", "Yes. Dividends on shares of a foreign employer are "
                 "dividends: the last day of the month before the month they’re declared, distributed or paid."),
                ("Is Form 44 needed if no tax was withheld abroad?", "Form 44 is how you claim credit for foreign tax. "
                 "If no foreign tax was paid there is no credit to claim, but the income still goes in your return."),
            ])),
        ],
        sources=[
            ("Income-tax Rules, 2026: Rule 206 (rate of exchange and its Table of specified dates), Rule 207(3)(b) "
             "(telegraphic transfer buying rate) and Rule 76(7)(b), (10), (12) to (16) (foreign tax credit, Form 44)",
             R26),
            ("Income-tax Act, 2025: section 263(1) (return by the due date), Gazette page 290; section 263(4) and "
             "(6)(a) (belated and updated returns), page 292", ACT),
        ],
        verified=VERIFIED,
    )
    return [page]
