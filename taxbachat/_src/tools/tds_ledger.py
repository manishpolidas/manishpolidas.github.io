"""TDS ledger for payers: list what you paid, see the TDS to deduct on each payment, the deposit date for each month and the
quarterly return dates, kept in this browser. The rows (rate, limit, sections) are the ones the TDS rate finder uses
(tools/tds_tcs.py); the dates are the ones in its timing text and tools/tax_calendar.py. Script: static/t/tds-ledger.js.
See _src/TOOLS.md."""
import tools.tds_tcs as tds

VERIFIED = "2026-12-15"

# Rows the ledger leaves out. Salary and non-resident rows have their own rules; the "I" rows (house rent by an individual,
# buying property, 194M) are deposited by challan-cum-statement, not by the 7th and a quarterly return, and have their own
# calculators; 194N is deducted by the bank itself; 194O has a nil limit only when the seller has given a PAN, which the
# ledger's single PAN box cannot carry through a year of payments.
LEFT_OUT = {"cash": "cash withdrawals (194N), which the bank itself deducts", "ecom": "e-commerce sales (194O), whose limit depends on the seller's PAN or Aadhaar"}


def ledger_rows():
    out = []
    for x in tds._rows():
        if x["cat"] != "S" or x["id"] in LEFT_OUT:
            continue
        out.append(dict(id=x["id"], name=x["name"], n25=x["n25"], old=x["old"], rate=x["rate"], thr=x["thr"], mode=x["mode"],
                        rt=x["rt"], tt=x["tt"], note=x["note"], np=x["np"]))
    return out


def tools(ui):
    fld, sel, datef, fs = ui.fld, ui.sel, ui.date, ui.fs
    rows = ledger_rows()
    data = dict(rows=rows)
    opts = [(x["id"], x["name"] + " (" + x["old"] + ")") for x in rows]
    row = (datef("dt_{i}", "Date", "The date you pay or credit it, whichever is first")
           + fld("nm_{i}", "Paid to", "A name or initials. No PAN or Aadhaar number", "", kind="text")
           + sel("nat_{i}", "What for", opts, pick="prof")
           + fld("amt_{i}", "Amount", "₹ paid or credited, before TDS", "50,000")
           + sel("pan_{i}", "PAN given?", [("y", "Yes, valid PAN"), ("n", "No, or inoperative")], pick="y")
           # round-88: rent rows only (the css below hides these two for every other kind of payment)
           + fld("mon_{i}", "Months of rent this payment covers", "Whole months. Blank: one month", "1")
           + datef("rfrom_{i}", "First month it covers", "Any date in that month. Blank: the month of the payment"))
    keep = ('<p class="lk-keep"><button type="button" class="lnk" id="tl-exp">Download my ledger (JSON)</button> '
            '<label class="lnk lk-imp">Load a ledger <input type="file" id="tl-file" accept=".json,application/json" hidden></label></p>'
            '<p id="tl-msg" class="lk-msg" role="status" aria-live="polite"></p>')
    form = (ui.rep("tl", "Payments you made", row, label="Payment", add="Add a payment", least=1, most=200,
                   note="The same person and the same kind of payment add up through the tax year. Your ledger stays in this browser. "
                        "It is saved here as you type and goes nowhere else.")
            + fs("Keep or move your ledger", keep))
    return [dict(
        slug="tds-deductor-ledger",
        group="business", also=["filing"], order=45,
        name="TDS ledger for payers",
        blurb="List the payments you make and see the TDS to deduct on each, the deposit date for each month and the quarterly return dates.",
        keywords=["tds ledger", "tds deductor", "tds register", "tds payer", "tds deposit due date", "tds return due date",
                  "form 140 due date", "194j 194c 194h tds", "tds deduct and deposit", "tds calendar", "tds on commission"],
        h1="TDS ledger for payers, tax year 2026-27",
        lede="Add each payment you make to a contractor, agent, professional or other person, with its date. You see the TDS to deduct on each one "
             "and why, the amount to deposit for each month and when, the dates for the quarterly statement and the certificate, and a calendar file.",
        form=form,
        script="t/tds-ledger.js", data=data,
        example={"dt_1": "2026-06-10", "nm_1": "A. Mehta (CA)", "nat_1": "prof", "amt_1": "30000", "pan_1": "y",
                 "dt_2": "2026-09-12", "nm_2": "A. Mehta (CA)", "nat_2": "prof", "amt_2": "40000", "pan_2": "y",
                 "dt_3": "2026-12-05", "nm_3": "R. Traders", "nat_3": "comm", "amt_3": "25000", "pan_3": "n",
                 "dt_4": "2027-03-12", "nm_4": "S. Rao", "nat_4": "contr-i", "amt_4": "45000", "pan_4": "y"},
        empty="Add a payment, with its date and what it was for, to see the TDS.",
        out_title="What to deduct, deposit and file",
        related=["lower-tds-certificate"],
        next=[("tds-late-interest-fee-calculator", "Interest and fee if TDS or the statement is late"),
              ("first-time-tds-deductor-setup", "First time deducting? TAN or PAN, and the routine", "en"),  # round-80 first-time-tds-deductor-setup
              ("tds-default-relief-payee-filed", "Missed TDS but the payee paid the tax? Check the relief", "en"),  # round-79 tds-default-relief-payee-filed
              ("tds-on-large-payments-by-individuals", "A family paying one contractor or professional a large sum?", "en")],
        assume="Rates, limits and sections are the ones in the TDS rate finder for tax year 2026-27. The limit is counted for each person and each "
               "kind of payment from 1 April; for rent, for each month. The date you enter is taken as the date TDS falls due to be deducted. This page is not linked to TRACES "
               "or the income tax portal, and your ledger is kept only in this browser.",
        sections=[
            ("How each payment is worked out", ui.table(["Limit type", "What the ledger does"], [
                ["One payment", "Each payment is tested alone. TDS only if that payment is above its limit (winnings above ₹10,000, for example)."],
                ["Year's total", "Payments to one person add up through the year. When the total crosses the limit, TDS applies to the whole of it, so the crossing payment carries the TDS on the earlier ones too (the catch-up)."],
                ["Rent for the month", "Rent for property or machinery is tested month by month: TDS on all of a month's rent to one person once it is above ₹50,000. If one payment covers several months, enter how many: it is split equally and each month is tested."],
                ["Only the excess", "TDS only on the part above the limit (goods bought above ₹50 lakh, 194Q)."],
                ["Contractors", "TDS on a payment above ₹30,000, and on all of it once the year's total to that person passes ₹1 lakh. TDS already worked out is not counted twice."],
                ["No limit", "TDS on every payment from the first rupee."],
            ])),
            ("Dates used", ui.table(["What", "Date"], [
                ["Deposit of TDS", "By the 7th of the next month. TDS for March: by 30 April."],
                ["Quarterly statement, Form 140", "31 July (April to June), 31 October (July to September), 31 January (October to December), 31 May (January to March)."],
                ["Certificate to the payee, Form 131", "Within 15 days of the statement's due date: 15 August, 15 November, 15 February and 15 June."],
            ])),
            ("Not in this ledger", ui.bullets([
                "Salary (Form 138 and Form 130) and payments to non-residents: see the non-resident rows in the " + ui.tool("tds-rate-finder", "TDS rate finder") + ".",
                "House rent paid by an individual or HUF not under audit, and buying property: these are deposited by challan-cum-statement, not the 7th. See the "
                + ui.tool("rent-tds-calculator", "rent TDS calculator") + " and the " + ui.tool("property-purchase-tds-calculator", "property purchase TDS calculator") + ".",
                "Cash withdrawals (194N, deducted by the bank) and e-commerce sales (194O, where the limit depends on the seller's PAN or Aadhaar).",
                "Interest or a late fee for a late deposit or a late statement: work them out with the " + ui.tool("tds-late-interest-fee-calculator", "TDS late interest and fee calculator") + ".",
                "If the payee holds a lower deduction certificate or has given a Form 121, the rate or the need to deduct changes. See " + '<a href="/taxbachat/lower-tds-certificate/">the lower TDS certificate page</a>' + ".",
            ])),
            ("Related tools", ui.bullets([
                ui.tool("tds-rate-finder", "TDS rate finder"), ui.tool("rent-tds-calculator", "Rent TDS calculator"),
                ui.tool("property-purchase-tds-calculator", "Property purchase TDS calculator"),
                ui.tool("business-cash-flow-planner", "Business cash flow planner"),
            ])),
            ("Questions", ui.faq([
                ("Is this linked to TRACES or the portal?", "No. It is a worksheet in your browser. You still deposit the TDS and file the statement yourself or through your accountant."),
                ("What if the person gave no PAN?", "The ledger uses the higher rate in the rate finder for that payment, usually 20%. The row's own rate is kept where the Act already sets a higher one."),
                ("Is my ledger sent anywhere?", "No. It stays in this browser. The download is a file on your own device. It holds the names you typed, so keep it private."),
                ("Why is a PAN cleared from the name box?", "So that no PAN or Aadhaar number is saved on this page. Use a name or initials."),
            ])),
        ],
        sources=tds.SRC_TDS, verified=VERIFIED,
        css=".tl-t td:nth-child(3),.tl-t td:nth-child(4){text-align:right}.lk-keep{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center}"
            ".lk-imp{cursor:pointer}.lk-msg{margin:6px 0 0;font-size:14px}.tl-sum li{margin:3px 0}"
            ".reprow:not(:has([id^=nat_] option[value^=rent-]:checked)) .fld:has([id^=mon_],[id^=rfrom_]){display:none}",
    )]
