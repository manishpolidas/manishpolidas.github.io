"""Verification status: what on this site is still being checked, in plain language. See _src/TOOLS.md.
The same list, with file and line references, is in _src/VERIFY.md. Keep the two in step: ITEMS is the source for the page."""
import config as C  # noqa: E402

CHECKED_WORDS = "27 December 2026"

# Each item: id, topic, plain (what we show visitors, one or two sentences), links (slugs of pages it affects), status.
# Only items with status "open" go on the page. Resolved items are kept here so the counts match VERIFY.md (NPS #15 is resolved: Schedule III item 6 gives the 60%; tax on the rest is our reading, stated on the page).
ITEMS = [
    # ---- open: tax figures that affect many people
    dict(id="agri-integration-order", topic="Income tax", status="open",  # VERIFY.md #45
         plain="With farm income above ₹5,000, the Act and the Finance Act, 2026 settle the rebate, surcharge and cess that follow partial integration. Not spelt out: whether the farm income is counted again when marginal relief is worked out just above a surcharge limit (other income above ₹50 lakh).",
         links=["agricultural-income-tax-calculator"]),
    # ---- BEGIN round-62 insurance-crosscheck (VERIFY.md #57)
    dict(id="bills-under-60", topic="Income tax", status="open",  # VERIFY.md #57
         plain="Medical bills under section 126 (old 80D): read word for word, the Act counts medical bills for anyone in your family, inside the "
               "₹50,000 limit, and makes the no-insurance condition apply only to a senior citizen. Our pages follow the old 80D and count bills only "
               "for someone 60 or older with no health insurance. We keep that reading until the CBDT or the e-filing utility says otherwise.",
         links=["health-insurance-80d-calculator", "deduction-checker", "parents-tax-planner", "medical-bills-of-an-uninsured-senior"]),
    # ---- END round-62 insurance-crosscheck
    dict(id="nps-above-60", topic="Retirement savings", status="resolved",
         plain="Tax on NPS cash above 60% of the corpus. The Income-tax Act, 2025 exempts a lump sum only up to 60%, and the pension regulator now lets "
               "private-sector savers take up to 80% as cash. We show the extra 20 points as taxed at your slab rate, which is our reading of the law, not a published ruling.",
         links=["nps-calculator", "retirement-corpus-calculator"]),
    dict(id="eps-pension", topic="Retirement savings", status="open",
         plain="The EPS pension estimate (pensionable salary times years of service, divided by 70) and the ₹1,000 minimum pension are still being checked against EPFO. The ₹25,000 wage ceiling from 17 September 2026 is confirmed by the Ministry of Labour.",
         links=["epf-calculator"]),
    dict(id="ups-lump-sums", topic="Retirement savings", status="resolved",
         plain="The UPS lump sum (a tenth of basic pay and DA for each six months of service) and the 60% withdrawal are stated in PIB releases of 30 May and 16 September 2025, after the final rules.",
         links=["unified-pension-scheme-lump-sums"]),
    dict(id="nps-nominee-regime", topic="Retirement savings", status="open",  # VERIFY.md #46
         plain="NPS money paid to a nominee when the subscriber dies is not the nominee's income under section 124(7) of the Act. We show this for both regimes, "
               "because the law says the amount is not income at all rather than giving a deduction; that reading is still being confirmed.",
         links=["nps-paid-to-nominee-on-death"]),
    dict(id="pf-interest-threshold", topic="Retirement savings", status="open",  # VERIFY.md #47
         plain="Interest on your own provident fund or GPF contributions above ₹5 lakh a year (no employer contribution) or ₹2.5 lakh (with one) is taxed, as the Act says. "
               "The Income-tax Rules, 2026 print ₹25 lakh and ₹22.5 lakh in the matching rule (277(3)(d)), which looks like a misprint; we use the Act's figures until this is settled.",
         links=["general-provident-fund-gpf", "epf-calculator"]),
    dict(id="small-savings", topic="Retirement savings", status="resolved",
         plain="Small-savings rates (PPF 7.1%, Sukanya 8.2%, SCSS 8.2% and the rest) are for " + C.RATE_QTR["label"] + ", unchanged from the quarter before, as the finance ministry’s memorandum of 31 December 2026 says. "
               "The April to June 2027 rates are due by 31 March 2027.",
         links=["ppf-calculator", "sukanya-samriddhi-calculator", "scss-calculator", "nsc-calculator", "kvp-calculator"]),
    dict(id="rfrb", topic="Retirement savings", status="resolved",
         plain="The 8.05% coupon on the RBI Floating Rate Savings Bonds for 1 January to 30 June 2027. It is worked out from RBI’s rule (the NSC rate plus 0.35%, reset each 1 January and 1 July); we have not read RBI’s own notice for this half-year.",
         links=["rbi-floating-rate-bonds-calculator"]),
    dict(id="professional-tax", topic="State taxes", status="open",
         plain="State professional tax: the top-band amounts for Karnataka, Gujarat, Telangana and Andhra Pradesh match the state Acts on India Code (read 27 December 2026). Maharashtra’s come from published guides, and whether Goa charges it at all is unclear. Claim only what your payslips show.",
         links=["payslip-checker"]),
    dict(id="relocation", topic="Salary", status="resolved",
         plain="How a lump-sum relocation or settling-in allowance, and a move for a new job rather than a transfer, are taxed. The page tells you to confirm these with a chartered accountant.",
         links=["relocation-allowance-calculator"]),
    # ---- open: GST
    dict(id="gst-late-fee", topic="GST", status="resolved",
         plain="GST late fees (₹50 a day, ₹20 a day for nil returns, and the caps by turnover) are still being checked against the current CBIC notifications.",
         links=["gst-due-dates"]),
    dict(id="gst-state-threshold", topic="GST", status="resolved",
         plain="The lower GST registration limits in some states (₹10 lakh in several north-eastern and hill states) are listed as a guide. Check your own state’s limit.",
         links=["gst-registration-checker"]),
    dict(id="chit-gst", topic="Chit funds", status="resolved",
         plain="GST on a chit-fund foreman’s commission is 18% from 18 July 2022: 47th GST Council (PIB, 29 June 2022) and Notification 03/2022-Central Tax (Rate).",
         links=["chit-fund-tax-guide", "chit-fund-return-calculator"]),
    dict(id="chit-act", topic="Chit funds", status="resolved",
         plain="The Chit Funds (Amendment) Act, 2019 has been in force from 1 January 2020 (India Code notes to sections 13 and 21): commission up to 7%, limits ₹3 lakh and ₹18 lakh.",
         links=["chit-fund-tax-guide", "chit-fund-safety-checklist"]),
    dict(id="chit-case", topic="Chit funds", status="open",
         plain="The year of one tribunal decision quoted in the chit-fund tax guide is not confirmed.",
         links=["chit-fund-tax-guide"]),
    # ---- open: NRIs and treaties
    dict(id="dtaa-rates", topic="NRIs and treaties", status="open",
         plain="Treaty (DTAA) rates for dividends, interest, royalties and fees come from a published table, not from each treaty’s text. Where a rate was unclear the tool says “check the treaty”.",
         links=["dtaa-benefit-checker"]),
    dict(id="treaty-interest", topic="NRIs and treaties", status="open",
         plain="The treaty ceilings on bank interest used in the NRE and NRO comparison (15% for the US, UK, Singapore, Canada and Australia; 12.5% for the UAE) come from secondary sources.",
         links=["nre-nro-calculator"]),
    dict(id="form-67", topic="NRIs and treaties", status="open",
         plain="The last date for Form 67 (foreign tax credit). The e-filing portal says file it by the return due date, and the site now says to file it with your return. An amended rule is reported to allow a later date, up to the end of the assessment year; that is not confirmed.",
         links=["foreign-tax-credit-calculator"]),
    dict(id="form-121-depository", topic="TDS and TCS", status="resolved",
         plain="From 1 April 2027 Form 121 can also be given to a depository, for listed units and securities held with it: section 393(6)(b), added by section 84 of the Finance Act, 2026. The procedure is to be prescribed.",
         links=["form-15g-15h"]),
    # ---- open: filing and tax authorities' practice
    dict(id="rent-tds-no-pan-cap", topic="TDS and TCS", status="resolved",
         plain="Rent TDS when the landlord has no PAN: the 20% deduction cannot be more than the last month’s rent. The old law (194-IB) had this limit, and section 397(2)(e) of the Income-tax Act, 2025 keeps it. The calculators now show the limited figure.",
         links=["rent-tds-calculator"]),
    dict(id="rent-tds-month", topic="TDS and TCS", status="resolved",
         plain="Rent TDS threshold: the limit is ₹50,000 for a month or part of a month (section 393(1) of the Income-tax Act, 2025, Table item 2). For rent paid by a business, the TDS rate finder now tests the months you enter and the TDS ledger tests each month.",
         links=["tds-rate-finder"]),
    # ---- BEGIN round-60 tds-late (VERIFY.md #48 and #49)
    dict(id="tds-late-months", topic="TDS and TCS", status="open",
         plain="Interest on late TDS is charged for every month or part of a month, but the Act does not say whether that is a calendar month or a month "
               "counted from the date. The TDS late interest calculator uses calendar months and shows the other figure beside it. Where TDS was never "
               "deducted, it counts the 1% to the date the tax is deposited; that is our reading.",
         links=["tds-late-interest-fee-calculator"]),
    # ---- END round-60 tds-late
    # ---- BEGIN round-60 filing-crosscheck (VERIFY.md #50, #51 and #52)
    dict(id="months-from-start-date", topic="Filing", status="open",  # VERIFY.md #50
         plain="Interest of 1% a month (late return, advance tax) and 0.5% a month (refunds) is charged for every month or part of a month. Our calculators "
               "count those months from the start date, so a period from 31 August to 30 September is one month. The Act does not say how to count a month "
               "that starts on the 29th, 30th or 31st; that is our reading.",
         links=["late-filing-fee-calculator", "interest-234-calculator", "refund-estimator", "updated-return-calculator"]),
    dict(id="itr-u-after-revised", topic="Filing", status="open",  # VERIFY.md #51
         plain="From 2025-26 a revised return can be filed until 31 March, three months after the belated return window closes. The updated return's 25% "
               "band starts after the time for a belated or revised return has expired, so for a return that was filed the updated return may open only "
               "after 31 March. The pages say so; the portal had not settled it when we checked.",
         links=["updated-return-calculator", "revised-return-checker", "return-routes-2025-26"]),
    dict(id="audit-extension-interest", topic="Filing", status="open",  # VERIFY.md #52
         plain="CBDT Circular 07/2026 moved the 2025-26 return date for audit cases from 31 October to 21 November 2026 and makes no exception for interest "
               "on unpaid tax. We read that as interest also counting from 21 November; the return utility's own figure is the one to pay.",
         links=["late-filing-fee-calculator", "interest-234-calculator", "calendar"]),
    # ---- END round-60 filing-crosscheck
    dict(id="lux-tcs-boundary", topic="TDS and TCS", status="resolved",  # settled-tds, VERIFY.md
         plain="TCS on luxury goods: section 394(1) of the Income-tax Act, 2025 (Table Sl. 6) says “exceeding ten lakh rupees”, so a price of exactly ₹10 lakh has no TCS. The TCS calculator now follows this.",
         links=["tcs-calculator"]),
    dict(id="dividend-tds-limit", topic="TDS and TCS", status="resolved",  # settled-tds, VERIFY.md
         plain="The ₹10,000 dividend TDS limit is in section 393(4) of the Income-tax Act, 2025 (Table Sl. 10(f)): for an individual shareholder, paid other than in cash, up to ₹10,000 in the year from that company. It does not cover cash payment or other shareholders.",
         links=["tds-rate-finder", "dividend-tax-calculator"]),
    dict(id="savings-interest-tds", topic="TDS and TCS", status="resolved",  # settled-tds, VERIFY.md
         plain="No TDS is cut on savings account interest at a banking company (section 393(4) of the Income-tax Act, 2025, Table Sl. 7(c)(iii)). A co-operative bank deducts on it only if its turnover last year was above ₹50 crore and the limit is passed. For post office savings accounts the Act is not clear, and the pages say so.",
         links=["deposit-interest-tax-calculator", "tds-rate-finder"]),
    dict(id="tds-sections", topic="TDS and TCS", status="resolved",  # settled-tds, VERIFY.md
         plain="Section and item numbers, rates and limits on the TDS rate finder were read in the tables of sections 393 and 394 of the Income-tax Act, 2025 (Gazette), with the Finance Act, 2026 changes.",
         links=["tds-rate-finder", "tcs-calculator"]),
    dict(id="calendar-dates", topic="Dates", status="open",
         plain="Income-tax and TDS dates for 2026-27 on the calendar are now read from the Act, the Finance Act, 2026 and the Rules. GST dates (CMP-08, GSTR-9) are still marked “usual”: we read them in a 2021 copy of the GST rules, and the government sometimes extends them.",
         links=["calendar"]),
    dict(id="risk-rules", topic="Notice risk", status="open",
         plain="The cut-offs in the notice-risk checker (a gap with your AIS above ₹1,000 and 1%, a TDS claim above Form 26AS, a refund above ₹50,000) are this site’s own rules of thumb, not tax-department rules.",
         links=["tax-notice-risk-checker"]),
    dict(id="languages", topic="Languages", status="open",
         plain="The guides in Hindi, Tamil, Telugu, Bengali, Marathi, Gujarati, Kannada and Malayalam have not yet been read by native speakers. Where wording differs, the English page is the reference.",
         links=["languages"]),
    # ---- resolved (shown in VERIFY.md only)
    dict(id="r-slabs", status="resolved"), dict(id="r-hp-loss", status="resolved"), dict(id="r-cash", status="resolved"),
    dict(id="r-optout", status="resolved"), dict(id="r-car", status="resolved"), dict(id="r-hotel", status="resolved"),
    dict(id="r-landlord", status="resolved"), dict(id="r-80g", status="resolved"), dict(id="r-esop", status="resolved"),
    dict(id="r-54b", status="resolved"), dict(id="r-115bbh", status="resolved"), dict(id="r-vda-tds", status="resolved"),
    dict(id="r-nps60", status="resolved"), dict(id="r-sft", status="resolved"), dict(id="r-rule280", status="resolved"),
    dict(id="r-form31", status="resolved"),  # VERIFY.md #43: Form No. 31 for 80GG (rule 65)
]


def _open():
    return [x for x in ITEMS if x["status"] == "open"]


def pages(ui):
    E = ui.E
    items = _open()
    lis = ""
    for x in items:
        links = ", ".join(ui.tool(s, s.replace("-", " ").capitalize()) for s in x["links"])
        lis += (f'<li class="vs-i" id="{x["id"]}"><b class="vs-t">{E(x["topic"])}</b>'
                f'<p>{E(x["plain"])}</p><p class="vs-l small">Affects: {links}</p></li>')
    body = (
        f'<article class="bp vs">{ui.crumb((None, "Verification status"))}'
        f'<h1>These figures are still being checked</h1>'
        f'<p class="lede">Every rate, limit and date on this site is checked against the Income-tax Act, 2025, the Rules, a notification or another official source before it goes in. '
        f'The {len(items)} points below are the ones we have not yet been able to settle. Last updated {CHECKED_WORDS}.</p>'
        f'<p class="small">Where a page leans on one of them, it says so. Until they are checked, treat these as a guide and confirm with the official source or a chartered accountant. '
        f'Information, not advice.</p>'
        f'<p class="vs-cnt" id="vs-count" role="status"><b>{len(items)}</b> open points</p>'
        f'<ol class="vs-ol">{lis}</ol>'
        f'<section class="sp"><h2>How we check</h2>'
        f'{ui.bullets(["We read the Act, the Rules or the notification itself, not a summary of it.", "When we cannot find an official text, we say so on the page and leave the figure for you to confirm.", "When we settle a point, it comes off this list and the page is corrected if the figure was wrong."])}'
        f'<p>Found something wrong? Tell us which page and which figure. See also {ui.tool("changes", "what changed in the law")}.</p></section>'
        f'<p class="small"><button type="button" class="btn ghost" onclick="window.print()">Print this list</button></p></article>')
    css = (".vs-ol{padding-left:20px}.vs-i{margin:0 0 16px;break-inside:avoid}.vs-t{font-size:13px;color:var(--accText);text-transform:uppercase;letter-spacing:.04em}"
           ".vs-i p{margin:4px 0}.vs-cnt{margin:16px 0}@media print{.vs .btn{display:none}}")
    return [dict(rel="verification-status/", title="Verification status: figures still being checked | TaxBachat",
                 desc=f"The points on TaxBachat that are still being checked against official sources: {len(items)} open, with the pages they affect.",
                 body=body, css=css)]


def tools(ui):
    return []
