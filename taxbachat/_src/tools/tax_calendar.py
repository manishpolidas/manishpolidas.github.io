"""Tax calendar for tax year 2026-27 and the 2027 filing season, its .ics file, and the tax-by-year comparison.
See _src/TOOLS.md. The dates are data below: each has a source and a status ("set" or "usual")."""
import datetime as _dt

CHECKED = "2026-12-10"
CHECKED_WORDS = "10 December 2026"

# ---- sources: (name, url) ----
FAQ = ("Income-tax e-filing portal: return filing FAQs (Income-tax Act, 2025)",
       "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20income%20tax%20returns-faq")
RET = ("Income-tax e-filing portal: income tax returns", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns")
ADV = ("Income Tax Department: section 408, advance tax instalments", "https://www.incometaxindia.gov.in/w/section-408-6")
TRANS = ("Income Tax Department: FAQs on interplay and transition (Act, 1961 and Act, 2025)",
         "https://www.incometaxindia.gov.in/documents/81799/11848482/FAQs-on-Interplay-and-Transition.pdf")
TDSFAQ = ("Income Tax Department: FAQs on tax deducted at source", "https://www.incometaxindia.gov.in/documents/d/guest/faqs-on-tax-deducted-source")
F130 = ("Income Tax Department: Form 130, the TDS certificate for salary", "https://www.incometaxindia.gov.in/documents/d/guest/form-no-130-1")
TDSR = ("Income-tax Rules, 2026: rules 215 (certificates), 218 (deposit) and 219 (quarterly statements)",
        "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")
FA66 = ("Finance Act, 2026, section 66: the due dates in section 263(1)(c)", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
FA26 = ("Finance Act, 2026: the due dates in section 139(1) of the 1961 Act", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
GSTR4 = ("PIB, 2024: GSTR-4 due date moved from 30 April to 30 June, from 2024-25", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2087659")
F121 = ("Income Tax Department: Form 121 FAQs", "https://www.incometaxindia.gov.in/documents/d/guest/form-121-faqs")
F124 = ("Income Tax Department: Form 124 FAQs", "https://www.incometaxindia.gov.in/documents/d/guest/form-124-faqs")
F128 = ("Income Tax Department: Form 128 FAQs", "https://www.incometaxindia.gov.in/documents/d/guest/form-128-faqs")
FASTDS = ("Income Tax Department: FAST-DS FAQs", "https://www.incometaxindia.gov.in/documents/81799/15520974/FAST-DS-FAQs.pdf")
CIRC7 = ("CBDT Circular 07/2026 (audit cases, tax year 2025-26 returns), on the e-filing portal", "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-09/Circular-7-2026.pdf")
CIRCEXT = ("CBDT: extension of the return due date for AY 2026-27", "https://www.incometaxindia.gov.in/documents/d/guest/cbdt-extends-due-date-for-furnishing-return-of-income-for-ay-2026-27-pdf")
GST3B = ("GST portal: GSTR-3B FAQs", "https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm")
QRMP = ("GST portal: advisory on the quarterly return with monthly payment scheme", "https://tutorial.gst.gov.in/offlineutilities/returns/QRMP_Advisory.pdf")
GSTHOME = ("GST portal", "https://www.gst.gov.in/")
ACT = ("Income-tax Act, 2025 on India Code", "https://www.indiacode.nic.in/")
FORMSFAQ = ("Income-tax e-filing portal: Income Tax Forms FAQs (tax audit, FAQs 28 to 30)", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms")
ITR1 = ("Income-tax e-filing portal: ITR-1 (Sahaj) FAQs", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ITR1-FAQ")

WHO = [("all", "Everyone"), ("sal", "Salaried"), ("inv", "Investor"), ("biz", "Business or freelancer"),
       ("gst", "GST-registered"), ("nri", "NRI"), ("senior", "Senior citizen")]
ADVWHO = ["inv", "biz", "nri", "sal"]

STATUS = {"set": "Set by law or notice", "usual": "Usual date: confirm", "yours": "Set by your employer or bank"}


def _i(iso, id, title, what, who, src, link=None, status="set", approx=False, kind="tax"):
    return dict(iso=iso, id=id, title=title, what=what, who=who, src=src, link=link, status=status,
                approx=approx, kind=kind)


def items():
    """Every dated item, sorted. link is ("break"|"tool"|"page", slug, text)."""
    L = [
        _i("2026-06-15", "adv1-2026", "First advance tax instalment, 15%",
           "Pay 15% of your tax for 2026-27 if it will be ₹10,000 or more after TDS. Salaried people with only a salary and no other income usually owe nothing here.",
           ADVWHO, ADV, ("break", "advance-tax", "How advance tax works"), "set", kind="advance"),
        _i("2026-06-15", "f130-2026", "Employers issue Form 16 for 2025-26",
           "Your employer gives you Form 16 for 2025-26 by mid-June (the certificate is called Form 130 from tax year 2026-27). Check it against your Form 26AS and AIS before you file.",
           ["sal", "senior"], F130, ("break", "check-ais-and-form-26as", "Check your AIS and Form 26AS"), "usual", kind="form"),
        _i("2026-07-31", "tdsq1-2026", "Quarterly TDS return for April to June",
           "Employers and anyone who deducted TDS file the return for the quarter by this date.",
           ["biz"], TDSR, None, "set", kind="tds"),
        _i("2026-07-31", "itr12-ay2627", "Return for 2025-26 (ITR-1 and ITR-2) was due",
           "The date for most salaried people and investors for income earned in 2025-26. If you missed it, you can file late up to 31 December 2026.",
           ["sal", "inv", "senior", "nri"], FAQ, ("break", "belated-return-2025-26", "File a late return"), "set", kind="return"),
        _i("2026-08-31", "itr34-ay2627", "Return for 2025-26 (non-audit business or profession) was due",
           "The Finance Act, 2026 made 31 August the date for ITR-3 and ITR-4 filers who need no audit, and for partners in such firms.",
           ["biz"], FA26, ("break", "belated-return-2025-26", "File a late return"), "set", kind="return"),
        _i("2026-09-15", "adv2-2026", "Second advance tax instalment, 45% in all",
           "Your payments for 2026-27 should add up to 45% of your tax by now.", ADVWHO, ADV,
           ("break", "advance-tax", "How advance tax works"), "set", kind="advance"),
        _i("2026-10-31", "tdsq2-2026", "Quarterly TDS return for July to September",
           "Due for employers and others who deducted TDS.", ["biz"], TDSR, None, "set", kind="tds"),
        _i("2026-11-21", "itr-audit-ay2627", "Return for 2025-26 for audit cases (extended)",
           "CBDT moved the date from 31 October to 21 November 2026 for people who need a tax audit, and the audit report date from 30 September to 21 October. The circular makes no exception for interest on tax paid late (section 234A, now 423), so as we read it that interest also counts from the new date.",
           ["biz"], CIRC7, None, "set", kind="return"),
        _i("2026-12-15", "adv3-2026", "Third advance tax instalment, 75% in all",
           "Your payments for 2026-27 should add up to 75% of your tax by 15 December. A shortfall costs interest, 1% a month. Pay on the e-filing portal or at your bank.",
           ADVWHO, ADV, ("tool", "advance-tax-calculator", "Advance tax calculator"), "set", kind="advance"),
        _i("2026-12-31", "belated-ay2627", "Last day for a late return for 2025-26",
           "If you have not filed the return for income earned in 2025-26, this is the last day. The fee is ₹1,000 if your income is up to ₹5 lakh and ₹5,000 otherwise (none if you were not required to file), plus interest on any tax due, and most losses cannot be carried forward.",
           ["all"], FAQ, ("break", "belated-return-2025-26", "File a late return"), "set", kind="return"),
        _i("2026-12-31", "fastds-2026", "Last day to declare foreign assets under FAST-DS 2026",
           "A one-time window for small taxpayers who did not report foreign income or assets. It opened on 16 August 2026 and closes today. Read the FAQs for who can use it and what it costs before you decide.",
           ["sal", "inv", "nri"], FASTDS, ("page", "changes", "What changed in 2026"), "set", kind="return"),
        _i("2026-12-31", "gstr9-2025-26", "Annual GST return (GSTR-9) for 2025-26",
           "Registered businesses above the small-taxpayer limit file the annual return and reconciliation. The date is sometimes extended: check the GST portal.",
           ["gst"], GSTHOME, ("tool", "gst-due-dates", "All GST due dates"), "usual", kind="gst"),
        _i("2027-01-15", "proofs-2027", "Employer asks for investment proofs (usually January to February)",
           "Employers collect rent receipts, 80C, 80D (now sections 123 and 126) and home-loan proofs before the last salary run of the year. The date is your employer’s. Hand them in so TDS in the last months is not too high. Proofs matter only if you chose the old regime.",
           ["sal", "senior"], F124, ("break", "section-80c", "Section 80C (now 123)"), "yours", approx=True, kind="form"),
        _i("2027-01-18", "cmp08-q3", "Composition scheme payment statement (CMP-08), October to December",
           "Taxpayers in the composition scheme pay and file CMP-08 for the quarter.",
           ["gst"], GSTHOME, ("break", "gst-composition-scheme", "GST composition scheme"), "usual", kind="gst"),
        _i("2027-01-31", "tdsq3-2027", "Quarterly TDS return for October to December",
           "Due for employers and others who deducted TDS.", ["biz"], TDSR, None, "set", kind="tds"),
        _i("2027-03-15", "adv4-2027", "Last advance tax instalment, 100%",
           "Pay what is left of your 2026-27 tax. If you use the presumptive scheme for a small business or profession, you pay all of it once, by this date.",
           ADVWHO, ADV, ("break", "advance-tax-by-15-march", "Advance tax by 15 March"), "set", kind="advance"),
        _i("2027-03-31", "mar31-80c", "Last day to invest for 80C, 80D, NPS and the other deductions",
           "The tax year ends today. Money must reach the investment or insurer by this date to count for 2026-27: PPF, ELSS, tax-saver FD, life insurance, health insurance, NPS (extra ₹50,000). Deductions work only in the old regime.",
           ["sal", "inv", "senior", "biz"], ACT, ("break", "section-80c", "Section 80C (now 123)"), "set", kind="invest"),
        _i("2027-03-31", "mar31-harvest", "Last day to book gains and losses before the year ends",
           "Selling listed shares or equity funds before today uses this year’s ₹1.25 lakh exemption on long-term gains and sets off losses.",
           ["inv"], ACT, ("break", "harvest-long-term-gains", "Harvest long-term gains"), "set", kind="invest"),
        _i("2027-03-31", "revised-ay2627", "Last day to correct your 2025-26 return (revised return)",
           "You can revise a return for 2025-26 until 31 March 2027, up from 31 December. For a revision after 31 December 2026 there is a fee: ₹1,000 if your income is up to ₹5 lakh, ₹5,000 otherwise.",
           ["all"], FAQ, ("break", "revised-return-2025-26", "Revise your 2025-26 return"), "set", kind="return"),
        _i("2027-03-31", "mar31-msme", "Pay small suppliers within 45 days, counted to today",
           "Pay registered micro and small suppliers within the agreed time, at most 45 days. Late, the cost is allowed only in the year you actually pay.",
           ["biz"], ACT, ("break", "pay-msme-suppliers-within-45-days", "Pay MSME suppliers within 45 days"), "set", kind="tax"),
        _i("2027-04-01", "apr1-forms", "New tax year 2027-28: refresh your Form 121 and tell HR your regime",
           "Banks and companies need a new Form 121 (the old 15G and 15H) each year if your tax will be nil. Tell your employer your regime and rent in Form 124 at the start of the year.",
           ["sal", "senior", "inv"], F121, ("break", "form-15g-15h", "Stop TDS with Form 121"), "yours", kind="form"),
        _i("2027-04-30", "tds-march-2027", "TDS for March: deposit by 30 April",
           "TDS deducted in March is deposited by 30 April, not the 7th. TDS and TCS for other months are due on the 7th of the next month.",
           ["biz"], TDSR, None, "set", kind="tds"),
        _i("2027-06-30", "gstr4-2027", "Composition scheme annual return (GSTR-4)",
           "Taxpayers in the composition scheme file the annual return for 2026-27. The date moved from 30 April to 30 June from the 2024-25 return on.", ["gst"], GSTR4,
           ("break", "gst-composition-scheme", "GST composition scheme"), "usual", kind="gst"),
        _i("2027-05-31", "tdsq4-2027", "Quarterly TDS return for January to March",
           "Due for employers and others who deducted TDS.", ["biz"], TDSR, None, "set", kind="tds"),
        _i("2027-06-15", "f130-2027", "Employers issue Form 130 for 2026-27",
           "Your employer gives you Form 130 for tax year 2026-27 by 15 June.", ["sal", "senior"], TDSR,
           ("break", "check-ais-and-form-26as", "Check your AIS and Form 26AS"), "set", kind="form"),
        _i("2027-06-15", "adv1-2027", "First advance tax instalment for 2027-28, 15%",
           "The new tax year’s first instalment.", ADVWHO, ADV, ("break", "advance-tax", "How advance tax works"), "set", kind="advance"),
        _i("2027-07-31", "itr12-ty2627", "File your return for tax year 2026-27 (salary, investments, no business)",
           "The first returns under the Income-tax Act, 2025. The portal says the return “is not due until July 2027”; the date for ITR-1 and ITR-2 filers stays 31 July. Pay any tax due before you file, and check your AIS first.",
           ["sal", "inv", "senior", "nri"], FAQ, ("tool", "pre-filing-checklist", "Pre-filing checklist"), "set", kind="return"),
        _i("2027-07-31", "forms-before-itr", "Foreign tax credit form and arrears relief form: file before your return",
           "If you claim credit for tax paid abroad (Form 67; Form 44 replaces it from tax year 2026-27, rule 76) or relief for salary arrears (Form 39 from tax year 2026-27, Form 10E for 2025-26 and earlier), file the form on the e-filing portal before you submit your return. Check the foreign tax credit form number on the portal when you file.",
           ["sal", "inv", "nri"], RET, ("break", "relief-for-salary-arrears", "Relief for salary arrears"), "usual", kind="form"),
        _i("2027-07-31", "tdsq1-2027", "Quarterly TDS return for April to June",
           "Due for employers and others who deducted TDS.", ["biz"], TDSR, None, "set", kind="tds"),
        _i("2027-08-31", "itr34-ty2627", "File your return for 2026-27 (business or profession, no audit)",
           "Due for ITR-3 and ITR-4 filers who need no audit, and for partners in such firms. The Finance Act, 2026 made 31 August the permanent date for these filers.",
           ["biz"], FA66, ("break", "presumptive-tax-for-small-business", "Presumptive tax for small business"), "set", kind="return"),
        _i("2027-09-15", "adv2-2027", "Second advance tax instalment for 2027-28, 45% in all",
           "Tax year 2027-28.", ADVWHO, ADV, ("break", "advance-tax", "How advance tax works"), "set", kind="advance"),
        _i("2027-09-30", "audit-report-2027", "Tax audit report due",
           "If your business needs a tax audit, the auditor’s report is due one month before the return date: 30 September 2027 if the return is due on 31 October. "
           "Form 26 replaces Forms 3CA/3CB/3CD for tax year 2026-27 (audit report due 30 September 2027); for 2025-26 (AY 2026-27) the old forms applied, due 30 September 2026.",
           ["biz"], FORMSFAQ, ("tool", "tax-audit-checker", "Tax audit checker"), "set", kind="return"),
        _i("2027-10-31", "itr-audit-ty2627", "File your return for 2026-27 (audit cases)",
           "Due for people whose accounts need a tax audit.", ["biz"], FA66, ("tool", "tax-audit-checker", "Tax audit checker"), "set", kind="return"),
        _i("2027-10-31", "tdsq2-2027", "Quarterly TDS return for July to September",
           "Due for employers and others who deducted TDS.", ["biz"], TDSR, None, "set", kind="tds"),
        _i("2027-11-30", "itr-tp-ty2627", "File your return for 2026-27 (transfer pricing cases)",
           "Due for people with international or specified domestic transactions that need a transfer pricing report.", ["biz", "nri"], FA66, None, "set", kind="return"),
        _i("2027-12-15", "adv3-2027", "Third advance tax instalment for 2027-28, 75% in all",
           "Tax year 2027-28.", ADVWHO, ADV, ("break", "advance-tax", "How advance tax works"), "set", kind="advance"),
        _i("2027-12-31", "belated-ty2627", "Last day for a late return for 2026-27",
           "A late return under the new Act is allowed within nine months of the end of the tax year. The fee is ₹1,000 if income is up to ₹5 lakh and ₹5,000 otherwise, and none if you were not required to file.",
           ["all"], FAQ, ("tool", "late-filing-fee-calculator", "Late filing fee calculator"), "set", kind="return"),
        _i("2027-12-31", "gstr9-2026-27", "Annual GST return (GSTR-9) for 2026-27",
           "Registered businesses above the small-taxpayer limit file the annual return. The date is sometimes extended.", ["gst"], GSTHOME,
           ("tool", "gst-due-dates", "All GST due dates"), "usual", kind="gst"),
        _i("2028-03-31", "revised-ty2627", "Last day to correct your 2026-27 return (revised return)",
           "Under the Income-tax Act, 2025 you have 12 months from the end of the tax year to revise. A revision after nine months (31 December 2027) carries a fee.",
           ["all"], FAQ, ("tool", "revised-return-checker", "Revised return checker"), "set", kind="return"),
    ]
    L.sort(key=lambda x: (x["iso"], x["id"]))
    return L


def monthly_events():
    """Explicit monthly dates, one event each, from December 2026 to December 2027, for the .ics file."""
    out = []
    months = [(2026, 12)] + [(2027, m) for m in range(1, 13)]
    for (y, m) in months:
        pm = _dt.date(y - 1, 12, 1).strftime("%B") if m == 1 else _dt.date(y, m - 1, 1).strftime("%B")
        if m != 4:
            out.append(dict(iso=f"{y}-{m:02d}-07", id=f"tds-{y}-{m:02d}", title=f"Deposit TDS and TCS for {pm}",
                            what=f"TDS and TCS collected in {pm} are deposited by the 7th. If you pay no one who needs TDS, ignore this."))
        else:
            out.append(dict(iso=f"{y}-04-07", id=f"tcs-{y}-04", title="Deposit TCS for March",
                            what="TCS collected in March is deposited by 7 April. TDS for March is due on 30 April."))
        out.append(dict(iso=f"{y}-{m:02d}-11", id=f"gstr1-{y}-{m:02d}", title=f"GSTR-1 for {pm} (monthly filers)",
                        what=f"Outward supplies for {pm}, for GST-registered businesses that file monthly. Quarterly filers (QRMP) have their own dates."))
        out.append(dict(iso=f"{y}-{m:02d}-20", id=f"gstr3b-{y}-{m:02d}", title=f"GSTR-3B for {pm} (monthly filers)",
                        what=f"Summary return and tax payment for {pm}, for monthly filers."))
    return out


TODAY = "2026-12-09"


def ics_events():
    ev = [dict(iso=x["iso"], id=x["id"], title=x["title"], what=x["what"]) for x in items() if not x["approx"]]
    ev += monthly_events()
    ev = [e for e in ev if e["iso"] >= TODAY]
    ev.sort(key=lambda e: (e["iso"], e["id"]))
    return ev


def _esc(s):
    return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def _fold(line):
    """RFC 5545: lines longer than 75 octets are folded with CRLF and a space."""
    b = line.encode("utf-8")
    if len(b) <= 75:
        return line
    parts, cur = [], b""
    for ch in line:
        c = ch.encode("utf-8")
        limit = 75 if not parts else 74
        if len(cur) + len(c) > limit:
            parts.append(cur)
            cur = b""
        cur += c
    parts.append(cur)
    return "\r\n ".join(p.decode("utf-8") for p in parts)


def build_ics(ui):
    url = f"{ui.SITE}/calendar/"
    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//TaxBachat//Tax calendar 2026-27//EN", "CALSCALE:GREGORIAN",
         "METHOD:PUBLISH", "X-WR-CALNAME:TaxBachat tax calendar 2026-27", "X-WR-TIMEZONE:Asia/Kolkata"]
    for e in ics_events():
        d = e["iso"].replace("-", "")
        nxt = (_dt.date.fromisoformat(e["iso"]) + _dt.timedelta(days=1)).strftime("%Y%m%d")
        L += ["BEGIN:VEVENT", f"UID:{e['id']}-{d}@taxbachat", "DTSTAMP:20261209T000000Z",
              f"DTSTART;VALUE=DATE:{d}", f"DTEND;VALUE=DATE:{nxt}",
              "SUMMARY:" + _esc("TaxBachat: " + e["title"]),
              "DESCRIPTION:" + _esc(e["what"] + " Details: " + url),
              "URL:" + url, "TRANSP:TRANSPARENT",
              "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + _esc(e["title"] + " is due in a week"), "TRIGGER:-P7D", "END:VALARM",
              "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + _esc(e["title"] + " is due tomorrow"), "TRIGGER:-P1D", "END:VALARM",
              "END:VEVENT"]
    L.append("END:VCALENDAR")
    return "\r\n".join(_fold(x) for x in L) + "\r\n"


def files(ui):
    return [("calendar/taxbachat-2026-27.ics", build_ics(ui))]


CSS = """
.cal-next{margin:18px 0;padding:16px 18px}.cal-next .cal-nd{font:600 15px var(--f);color:var(--accText);margin:0 0 4px}
.cal-next h2{margin:0 0 6px;font-size:22px}.cal-next p{margin:4px 0}
.cal-next .cal-then{font-size:14.5px;color:var(--muted)}
.cal-bar{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 6px}
.cal-chip{min-height:40px;padding:0 14px;border:1px solid var(--rule);border-radius:var(--r);background:var(--face);color:var(--ink);font:500 15px var(--f);cursor:pointer}
.cal-chip[aria-pressed=true]{background:var(--ink);color:var(--onInk);border-color:var(--ink)}
.cal-opts{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;margin:10px 0}
.cal-opts label{display:flex;gap:8px;align-items:center;min-height:40px}
.cal-m{margin:26px 0 0}.cal-m h2{font-size:19px;margin:0 0 6px;padding-bottom:6px;border-bottom:2px solid var(--ink)}
.cal-l{list-style:none;margin:0;padding:0}
.cal-i{display:grid;grid-template-columns:62px minmax(0,1fr);gap:4px 14px;padding:14px 0;border-bottom:1px solid var(--hair)}
.cal-i.cal-past{opacity:.62}
.cal-dt{text-align:center;font-family:var(--c);line-height:1.1}
.cal-dt b{display:block;font-size:26px;font-weight:700}.cal-dt i{font-style:normal;font-size:13px;color:var(--muted);text-transform:uppercase}
.cal-i h3{font-size:16.5px;margin:0 0 4px;line-height:1.3}.cal-i p{margin:0 0 6px;font-size:15px}
.cal-meta{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;font-size:13.5px;color:var(--muted)}
.cal-meta a{color:var(--ink)}
.cal-tag{display:inline-block;padding:1px 8px;border:1px solid var(--rule);border-radius:var(--r);font-size:12.5px}
.cal-tag.cal-usual{border-style:dashed}
.cal-add{min-height:40px;padding:0 12px;border:1px solid var(--rule);border-radius:var(--r);background:transparent;color:var(--ink);font:500 14px var(--f);cursor:pointer}
.cal-cnt{color:var(--muted);font-size:14.5px}
.cal-rec{margin-top:30px}
@media (max-width:480px){.cal-i{grid-template-columns:50px minmax(0,1fr);gap:4px 10px}.cal-dt b{font-size:22px}}
"""


def _link(ui, link):
    if not link:
        return ""
    kind, slug, text = link
    if kind == "break":
        if slug not in ui.BYSLUG:
            raise AssertionError(f"calendar: unknown break {slug}")
        return f'<a href="{ui.BYSLUG[slug]["url"]}">{ui.E(text)}</a>'
    return f'<a href="{ui.BASE}{slug}/">{ui.E(text)}</a>'


def pages(ui):
    E = ui.E
    its = items()
    mon, mo_html = None, []
    cur = []
    for x in its:
        d = _dt.date.fromisoformat(x["iso"])
        label = d.strftime("%B %Y")
        if label != mon:
            if cur:
                mo_html.append((mon, cur))
            mon, cur = label, []
        cur.append(x)
    mo_html.append((mon, cur))
    body_list = ""
    for label, group in mo_html:
        lis = ""
        for x in group:
            d = _dt.date.fromisoformat(x["iso"])
            dayname = d.strftime("%a")
            when = f"Around {d.strftime('%B %Y')}" if x["approx"] else d.strftime("%A, ") + f"{d.day} " + d.strftime("%B %Y")
            tags = " ".join(sorted(set(x["who"])))
            add = "" if x["approx"] else f'<button type="button" class="cal-add" data-cal-add="{x["id"]}">Add to my calendar</button>'
            lis += (f'<li class="cal-i" id="{x["id"]}" data-iso="{x["iso"]}" data-who="{tags}" data-approx="{1 if x["approx"] else 0}">'
                    f'<div class="cal-dt" aria-hidden="true"><b>{"~" if x["approx"] else ""}{d.day}</b><i>{d.strftime("%b")}</i></div>'
                    f'<div><h3>{E(x["title"])}</h3><p><span class="cal-when">{E(when)}.</span> {E(x["what"])}</p>'
                    f'<div class="cal-meta"><span class="cal-tag cal-{x["status"]}">{E(STATUS[x["status"]])}</span>'
                    f'<a href="{E(x["src"][1])}" rel="noopener">Source: {E(x["src"][0])}</a>'
                    f'{_link(ui, x["link"])}{add}</div></div></li>')
        body_list += f'<section class="cal-m" data-month><h2>{E(label)}</h2><ol class="cal-l">{lis}</ol></section>'
    chips = "".join(f'<button type="button" class="cal-chip" data-who="{k}" aria-pressed="{"true" if k == "all" else "false"}">{E(t)}</button>' for k, t in WHO)
    recur = ui.table(
        ["When", "What", "Who"],
        [["7th of every month", "Deposit TDS and TCS for the month before (TDS for March: 30 April; TCS for March: 7 April)", "Anyone who deducts TDS or collects TCS"],
         ["11th of every month", "GSTR-1 for the month before, for monthly filers", "GST-registered"],
         ["13th after each quarter", "GSTR-1 for the quarter, for quarterly filers (QRMP); the optional invoice furnishing facility for months one and two", "GST-registered, QRMP"],
         ["20th of every month", "GSTR-3B for the month before and the tax payment, for monthly filers", "GST-registered"],
         ["22nd or 24th after each quarter", "GSTR-3B for the quarter, for quarterly filers: 22nd or 24th depending on your state", "GST-registered, QRMP"],
         ["25th of every month", "Monthly tax payment (PMT-06) for QRMP filers in months one and two", "GST-registered, QRMP"],
         ["18th after each quarter", "CMP-08, the composition scheme payment statement", "Composition scheme"],
         ["Within 30 days after the month", "TDS on buying property from a resident, and on rent of ₹50,000 a month or more paid by an individual not under audit, is deposited within 30 days of the end of the month", "Buyers and tenants"]])
    status_note = ui.bullets([
        f"<b>{E(STATUS['set'])}.</b> The date is in the Act, the Rules or a notice from the CBDT or the GST Council, and we read it.",
        f"<b>{E(STATUS['usual'])}.</b> A date that has stayed the same for years or that only secondary sources reported so far, or one that governments often extend. "
        "The portal publishes the date for tax year 2026-27 returns later: check it before you rely on it.",
        f"<b>{E(STATUS['yours'])}.</b> Your employer or bank picks the date, so ask them.",
        "When a date falls on a Sunday or a holiday, income tax deposits can go in on the next working day, but TDS deposit dates are fixed, so pay a day early.",
    ])
    faq = ui.faq([
        ("Which date is mine if I am salaried with no other income?",
         "Mostly 15 June (Form 130 from your employer), your employer’s proof deadline in January or February, 31 March if you save tax in the old regime, "
         + ui.until("2027-07-31", "and 31 July 2027 to file your return.",
                    "and 31 July to file your return (for 2026-27 that date, 31 July 2027, has passed: a late return can "
                    "still be filed by 31 December 2027, with a fee).")
         + " Advance tax applies to you only if you have other income and owe ₹10,000 or more after TDS."),
        ("Why are two years’ returns on this page?",
         "The return for income earned in 2025-26 is filed under the Income-tax Act, 1961 and is due in 2026 (late until 31 December 2026, revised until 31 March 2027). "
         "The return for 2026-27 is the first under the Income-tax Act, 2025 and is filed in 2027."),
        ("Do these dates change?",
         "Sometimes. The CBDT extended the date for audit cases in September 2026. We check each date against its source and show the day we last did: "
         f"{CHECKED_WORDS}. If a date moves, the calendar file on this page is rebuilt with the site."),
        ("How do I get dates into my phone?",
         "Use the button on a single date to download it, or “Add the shown dates to my calendar” to download what the filter shows. "
         "The full file has every future date with reminders a week and a day before. Open it with Apple Calendar, Google Calendar or Outlook."),
    ])
    body = (
        f'<article class="bp">{ui.crumb((None, "Tax calendar"))}'
        f'<h1>Tax calendar 2026-27</h1>'
        f'<p class="lede">Every tax deadline for the tax year 2026-27 and the 2027 filing season: advance tax, TDS, returns, '
        f'Form 130, 31 March and the main GST dates. Pick who you are and see only your dates. Last checked {CHECKED_WORDS}.</p>'
        f'<div class="plate cal-next" id="cal-next" aria-live="polite"><p class="cal-nd">Next up</p><h2 id="cal-next-t">Loading your next date</h2>'
        f'<p id="cal-next-w"></p><p class="cal-then" id="cal-next-then"></p></div>'
        f'<div class="cal-bar" role="group" aria-label="Show dates for">{chips}</div>'
        f'<div class="cal-opts"><label><input type="checkbox" id="cal-past"> Show dates that have passed</label>'
        f'<span class="cal-cnt" id="cal-count" role="status"></span></div>'
        f'<div class="acts2"><button type="button" class="btn" id="cal-all">Add the shown dates to my calendar</button>'
        f'<a class="btn ghost" href="{ui.BASE}calendar/taxbachat-2026-27.ics" download>Download every date (.ics)</a></div>'
        f'<p class="small">The calendar file works in Apple Calendar, Google Calendar and Outlook, with reminders a week and a day ahead. '
        f'Nothing is sent anywhere: the file is made in your browser or downloaded as it is.</p>'
        f'{body_list}'
        f'<section class="sp cal-rec"><h2>Every month and every quarter</h2>'
        f'<p>These repeat, so they are not listed above. The calendar file has them for the next twelve months. '
        f'The full GST list is in the {ui.tool("gst-due-dates", "GST due dates tool")}.</p>{recur}</section>'
        f'<section class="sp"><h2>What the labels mean</h2>{status_note}</section>'
        f'<section class="sp"><h2>Questions</h2>{faq}</section>'
        f'<p class="small">See also {ui.tool("changes", "what changed in the law")} and the {ui.tool("late-filing-fee-calculator", "late filing fee calculator")}. '
        f'Information, not advice: confirm any date on the e-filing portal or with a chartered accountant.</p>'
        f'</article>'
    )
    data = dict(today=TODAY, items=[dict(id=x["id"], iso=x["iso"], title=x["title"], what=x["what"], who=x["who"],
                                          src=x["src"][1], approx=x["approx"], status=x["status"]) for x in its],
                site=ui.SITE, checked=CHECKED)
    return [dict(rel="calendar/", title="Tax calendar 2026-27: every income tax and GST deadline | TaxBachat",
                 desc="Advance tax, TDS, ITR, Form 130, 31 March and GST dates for 2026-27 and the 2027 filing season, "
                      "by who you are, with a countdown.",
                 body=body, scripts=("t/cal-page.js",), css=CSS, data=data)]


# ---------------------------------------------------------------- tax by year
def _year_table(ui):
    """The year-by-year table and the old-regime line, from static/tax.js (taxjs.years(), TB.tax.L), so a Budget that
    adds a year or moves a slab changes the page with it (tests/page_figures.py checks the result)."""
    import taxjs
    from taxjs import F, rupees
    d = taxjs.years()
    ys = sorted(d["years"])[-4:]

    def band(slabs):
        out = []
        for lo, hi, r in slabs:
            pct = f"{r * 100:g}%"
            if hi is None:
                out.append(f"{pct} above")
            elif r == 0 and lo == 0:
                out.append(f"Nil to {rupees(hi)}")
            else:
                out.append(f"{pct} to {rupees(hi)}")
        return "; ".join(out)

    rows, prev = [], None
    for i, y in enumerate(ys):
        Y = d["years"][y]
        sl = f"Same as {prev}" if prev and d["years"][prev]["slabs"] == Y["slabs"] else band(Y["slabs"])
        rb = f"{rupees(Y['rebate']['upto'])}{' taxable income' if i == 0 else ''}, rebate up to {rupees(Y['rebate']['max'])}"
        rows.append([y, sl, rupees(Y["std"]), rb])
        prev = y
    table = ui.table(["Tax year", "New regime slabs", "Standard deduction", "Rebate (nil tax up to)"], rows)
    o, L = d["old"], F.L
    old = (f"<p>The old regime has not changed in these years: {rupees(L['stdOld'])} standard deduction, "
           f"{rupees(o['0'][0][1])} basic exemption ({rupees(o['60'][0][1])} from 60, {rupees(o['80'][0][1])} from 80) and a rebate of "
           f"up to {rupees(L['rebateOldMax'])} up to {rupees(L['rebateOld'])}.</p>")
    return table, old


def tools(ui):
    fld, seg = ui.fld, ui.seg
    form = (ui.fs("Your income",
                  fld("salary", "Salary for the year", "Gross, before the standard deduction", "15,00,000", p="salary")
                  + fld("other", "Other income", "Interest, rent after the 30% cut, business profit: taxed at slab rates", "0")
                  + fld("ded", "Deductions in the old regime", "80C, 80D, home-loan interest and the rest (now sections 22 and 123 to 154), added up. They do not count in the new regime.", "0")
                  + fld("age", "Your age on 31 March", "Over 60 or 80 changes the old regime only", "30", p="age")))
    slabs, old_line = _year_table(ui)
    return [dict(
        slug="tax-by-year-comparison", group="tax", order=70,
        name="Tax by year comparison",
        blurb="The same salary taxed in 2023-24, 2024-25, 2025-26 and 2026-27, in both regimes, and why it changed.",
        keywords=["compare years", "budget", "new regime", "standard deduction", "rebate", "how much saved", "2023-24", "2024-25"],
        h1="Tax by year: the same income, four tax years",
        lede="Enter your income once to see the tax on it in each of the last four tax years, in the new and the old regime, "
             "and what each Budget changed for you.",
        form=form, script="t/tyc.js", css=".tyc-why{margin:10px 0 0;padding-left:18px}.tyc-why li{margin:6px 0}",
        layout="stack",
        example={"salary": "1500000", "age": "30"},
        next=[("budget-proposal-or-law", "Heard about new rates in a Budget? See if they are law yet", "en")],  # round-99
        related=["rebate-87a-new-regime", "standard-deduction", "choose-the-cheaper-regime", "marginal-relief-12-lakh"],
        sections=[
            ("What changed each year, in the new regime", slabs + old_line),
            ("How this works", ui.bullets([
                "It uses the same tax engine as the other calculators, with each year’s slabs, standard deduction and rebate.",
                "Surcharge and the 4% cess are included; marginal relief near the rebate limit is included.",
                "The tax year 2026-27 uses the Income-tax Act, 2025. The slabs are the same as for 2025-26.",
            ])),
            ("Questions", ui.faq([
                ("Did the 2026 Budget change the slabs?", "No. The Finance Act, 2026 left the rates for individuals as they were in 2025-26. "
                 "What changed in 2026-27 is the law itself (the Income-tax Act, 2025) and several limits for allowances and perquisites."),
                ("Why is my tax the same in the old regime every year?", "The old regime’s slabs, standard deduction and rebate have not changed in these four years, so only your own deductions move the tax."),
            ])),
        ],
        sources=[("Income-tax e-filing portal: return filing FAQs", FAQ[1]),
                 ("Union Budget 2025-26 speech (new slabs and the ₹12 lakh rebate)", "https://www.indiabudget.gov.in/doc/bspeech/bs2025_26.pdf"),
                 ("Union Budget 2026-27 speech", "https://www.indiabudget.gov.in/doc/budget_speech.pdf")],
        verified=CHECKED,
        assume="It assumes a resident taxed only on the income you enter, with no capital gains, and the standard deduction on the salary. "
               "Employer NPS and other deductions allowed in the new regime are left out.",
    )]
