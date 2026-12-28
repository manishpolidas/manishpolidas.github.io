"""TDS and TCS tools: TDS rate finder, TCS calculator, Form 121 (old 15G/15H) checker, PAN-Aadhaar link guide.
Scripts: static/t/tds-*.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-09"

SEC397 = ("Income-tax Act, 2025: section 397 (higher rate when no PAN), FAQs from the Income Tax Department",
          "https://www.incometaxindia.gov.in/documents/d/guest/faqs-on-higher-rate-of-tds-under-section-397")
SRC_TDS = [
    ("Income-tax Act, 2025: section 393 (TDS on payments other than salary), on the Income Tax Department site",
     "https://www.incometaxindia.gov.in/w/section-393-6"),
    # settled-tds (27 Dec 2026): every row of _rows() read against these tables, as amended by sections 84 and 85 of the Finance Act, 2026
    ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 393 Tables (Gazette pages 398 to 415), rates, limits and no-deduction cases",
     "https://egazette.gov.in/WriteReadData/2025/265620.pdf"),
    SEC397,
    ("Income Tax Department: TDS rate charts", "https://www.incometaxindia.gov.in/w/tds-rates-1"),
]
SRC_TCS = [
    ("Income-tax Act, 2025: section 394 (tax collected at source), on the Income Tax Department site",
     "https://www.incometaxindia.gov.in/w/section-394-6"),
    ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 394(1) Table (Gazette pages 417 to 418)",
     "https://egazette.gov.in/WriteReadData/2025/265620.pdf"),
    ("Finance Act, 2026, section 85: new rates in the section 394(1) Table (Gazette)",
     "https://egazette.gov.in/WriteReadData/2026/271439.pdf"),
    ("Income Tax Department: Form 124, the statement of claims given to an employer (replaces Form 12BB)",
     "https://www.incometaxindia.gov.in/documents/d/guest/fn-124"),
    ("e-Filing portal: Link Aadhaar FAQ (₹1,000 fee, exemptions, inoperative PAN, mismatch and biometric route)",
     "https://www.incometax.gov.in/iec/foportal/help/e-filing-link-aadhaar-faq"),
    ("e-Filing portal: ITNS 280N challan FAQ (Fee for delay in linking PAN with Aadhaar (500))",
     "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/create-challan-through-pan-login-itns280n-faq"),
    SEC397,
]
SRC_121 = [
    ("e-filing portal: Income Tax Forms FAQs 11 to 14 (Form 121 replaces 15G and 15H; eligibility unchanged under section 393(6))",
     "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms"),
    ("Income Tax Department: Rule 211 of the Income-tax Rules, 2026 (Form 121)", "https://www.incometaxindia.gov.in/w/rule-211-1"),
    ("Income Tax Department: Form 121 FAQs", "https://www.incometaxindia.gov.in/documents/d/guest/form-121-faqs"),
    ("Income Tax Department: Form 121", "https://incometaxindia.gov.in/documents/d/guest/fn-121"),
    ("TaxGuru: Form 121 replaces 15G and 15H, FAQs and guidance note",
     "https://taxguru.in/income-tax/income-tax-form-121-replaces-15g-15h-faqs-guidance-note.html"),
]
SRC_PAN = [
    ("e-Filing portal: Link Aadhaar (who must link, exemptions, fee, consequences)",
     "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/link-aadhaar"),
    ("e-Filing portal home page (Link Aadhaar quick link)", "https://www.incometax.gov.in/iec/foportal/"),
    SEC397,
]

_N = None


def _rows():
    """mode: all = whole payment once the threshold is crossed; excess = only above it; single = per payment;
    cont = contractors (one payment over 30,000 or 1 lakh in the year); none = from the first rupee."""
    S, SAL, I = "S", "SAL", "I"
    r = []

    def a(i, name, kw, n25, old, rate, thr, mode, rt, tt, cat=S, note="", np=_N):
        r.append(dict(id=i, name=name, kw=kw, n25=n25, old=old, rate=rate, thr=thr, mode=mode, rt=rt, tt=tt, cat=cat,
                      note=note, np=np))
    a("salary", "Salary", "salary pay employer form 16 130", "392(1)", "192", _N, 0, "none", "Slab rates",
      "Tax on your estimated income for the year, after your declared deductions", SAL,
      "Your employer works out your tax for the year and spreads it over the months. Tell them your regime and your claims (Form 124) early in the year.")
    a("epf", "EPF withdrawal before five years of service", "epf pf provident fund premature withdrawal", "392(7)", "192A", 0.10,
      50000, "all", "10%", "Withdrawal of ₹50,000 or more", S,
      "Not cut if you transfer the account, or if service ends through ill health or the employer’s closure. Form 121 stops it if your tax is nil and, if you are under 60, this and your other payments that Form 121 covers are together within your basic exemption limit. "
      "TDS applies when the payment is ₹50,000 or more (section 392(7)), so at exactly ₹50,000 too.", 0.20)
    a("int-bank-senior", "Interest from a bank or post office, senior citizen (60 or over)", "fd interest bank deposit senior 194a post office",
      "393(1) item 5(ii)", "194A", 0.10, 100000, "all", "10%", "Interest above ₹1 lakh a year from each bank", S,
      "The limit is per bank (all its branches together), not across your banks. Fixed and recurring deposit interest counts. Savings account interest at a banking company does not: no TDS is cut on it (section 393(4), Table Sl. 7(c)(iii)). "
      "A co-operative bank cuts TDS on savings interest only if its turnover last year was above ₹50 crore and your interest there is above the limit. "
      "The Act does not settle post office savings accounts by name, so ask the post office.", 0.20)
    a("int-bank", "Interest from a bank, co-operative bank or post office, under 60", "fd interest bank deposit rd 194a post office savings",
      "393(1) item 5(ii)", "194A", 0.10, 50000, "all", "10%", "Interest above ₹50,000 a year from each bank", S,
      "Fixed and recurring deposit interest counts. Savings account interest at a banking company does not: no TDS is cut on it (section 393(4), Table Sl. 7(c)(iii)). "
      "A co-operative bank cuts TDS on savings interest only if its turnover last year was above ₹50 crore and your interest there is above the limit. "
      "The Act does not settle post office savings accounts by name, so ask the post office. Use Form 121 if your tax for the year is nil.", 0.20)
    a("int-other", "Interest from a company, firm or an individual (not a bank)", "interest company deposit nbfc 194a loan",
      "393(1) item 5(iii)", "194A", 0.10, 10000, "all", "10%", "Interest above ₹10,000 a year", S,
      "An individual or HUF deducts only if their business turnover last year was above ₹1 crore, or professional receipts above ₹50 lakh.", 0.20)
    a("int-sec", "Interest on securities (listed debentures, bonds)", "debenture bond securities 193 interest", "393(1) item 5(i)",
      "193", 0.10, 10000, "all", "10%", "Interest above ₹10,000 a year", S, "", 0.20)
    a("dividend", "Dividend from a company", "dividend 194 company shares", "393(1) item 7", "194", 0.10, 10000, "all", "10%",
      "Dividend above ₹10,000 in the year from one company, for an individual paid other than in cash. Otherwise from the first rupee", S,
      "Mutual fund income is in its own row. Dividends are taxed in your return whether or not TDS is cut. "
      "The ₹10,000 limit is only for an individual shareholder paid by a mode other than cash (section 393(4), Table Sl. 10(f)). "
      "An HUF, a firm or a company, or anyone paid in cash, has TDS from the first rupee.", 0.20)
    a("mf", "Income from mutual fund units", "mutual fund units 194k dividend", "393(1) item 4(i)", "194K", 0.10, 10000, "all", "10%",
      "Income above ₹10,000 a year", S, "Capital gains on a resident’s redemption are not covered.", 0.20)
    # settled-tds: the limit is monthly (393(1) Table Sl. 2(ii), page 399). thr stays the 12-month figure; the scripts scale it to the months.
    RENT_TT = "Rent above ₹50,000 for a month or part of a month, even if the year is below ₹6 lakh. Check each month’s rent"
    a("rent-bld", "Rent of land, building or furniture paid by a business or professional", "rent office shop landlord 194i",
      "393(1) item 2(ii)", "194I(b)", 0.10, 600000, "all", "10%", RENT_TT, S,
      "Applies to the whole of the rent for a month above the limit. Paid by a company, a firm, or a person subject to audit.", 0.20)
    a("rent-mach", "Rent of plant, machinery or equipment", "rent machinery equipment 194i", "393(1) item 2(ii)", "194I(a)", 0.02, 600000,
      "all", "2%", RENT_TT, S, "", 0.20)
    a("rent-ind", "Rent paid by an individual or HUF who isn’t under audit (house rent)", "rent house tenant landlord 194ib flat",
      "393(1) item 2(i)", "194IB", 0.02, 600000, "all", "2%",
      "Rent above ₹50,000 for a month or part of a month. This tool spreads the year’s rent over the months you enter. "
      "Check each month’s rent if it changed in the year.", I,
      "A tenant deducts once, in the last month of the tenancy or in March, on the whole year’s rent: enter the year’s rent. No TAN needed.", 0.20)
    a("prof", "Professional fees (doctor, lawyer, CA, consultant, freelancer)", "professional fees consultant freelancer 194j doctor lawyer royalty",
      "393(1) item 6(iii)", "194J(b)", 0.10, 50000, "all", "10%", "Fees above ₹50,000 a year from one client", S,
      "A freelancer with a nil-tax year can apply for a lower deduction certificate. Director’s fee: see the next row. "
      "Royalty is also 10% above ₹50,000, except royalty for selling, distributing or showing films, which is 2%.", 0.20)
    a("dir", "Director’s fee (not salary)", "director fee sitting fee board 194j", "393(1) item 6(iii)", "194J(b)", 0.10, 0, "all", "10%",
      "No threshold: from the first rupee", S, "Check with your company or a professional whether a payment is a fee or salary.", 0.20)
    a("tech", "Technical services, call-centre work and film royalty", "technical fees film royalty call centre 194j", "393(1) item 6(iii)",
      "194J(a)", 0.02, 50000, "all", "2%", "Payment above ₹50,000 a year", S,
      "The 2% rate covers royalty only for the sale, distribution or exhibition of films. Any other royalty is 10%: use the professional fees row.", 0.20)
    a("contr-i", "Contractors: payee is an individual or HUF", "contractor works contract labour 194c", "393(1) item 6(i)", "194C", 0.01,
      100000, "cont", "1%", "A single payment above ₹30,000, or ₹1 lakh in the year", S,
      "Includes advertising, catering, transport and manpower supply by contract.", 0.20)
    a("contr-o", "Contractors: payee is a company, firm or anyone else", "contractor works contract company 194c", "393(1) item 6(i)",
      "194C", 0.02, 100000, "cont", "2%", "A single payment above ₹30,000, or ₹1 lakh in the year", S, "", 0.20)
    a("194m", "Contract, commission or professional fees paid by an individual or HUF not under audit", "individual pays contractor commission 194m",
      "393(1) item 6(ii)", "194M", 0.02, 5000000, "all", "2%", "Total above ₹50 lakh a year to one person", I, "", 0.20)
    a("comm", "Commission or brokerage", "commission brokerage agent 194h", "393(1) item 1(ii)", "194H", 0.02, 20000, "all", "2%",
      "Commission above ₹20,000 a year", S, "", 0.20)
    a("ins-comm", "Insurance commission (agent)", "insurance agent commission 194d", "393(1) item 1(i)", "194D", 0.02, 20000, "all",
      "2% (individual agent)", "Commission above ₹20,000 a year", S, "Paid to a company the rate is 10%.", 0.20)
    a("lottery-comm", "Commission on lottery tickets", "lottery ticket commission 194g", "393(3) item 4", "194G", 0.02, 20000,
      "all", "2%", "Above ₹20,000 a year", S, "", 0.20)
    a("property", "Buying a house or land from a resident (not farmland)", "property purchase flat plot buyer 194ia sale deed",
      "393(1) item 3(i)", "194IA", 0.01, 5000000, "all", "1%", "Price or stamp duty value of ₹50 lakh or more", I,
      "1% of the price or the stamp duty value, whichever is higher (Note 3 to item 3), on the whole amount, not just the part above ₹50 lakh. "
      "Enter the higher of the two. Buying from a non-resident is different: see the NRI property TDS calculator.", 0.20)
    a("jda", "Payment under a joint development agreement (landowner)", "joint development agreement builder 194ic", "393(1) item 3(ii)",
      "194IC", 0.10, 0, "none", "10%", "No limit", S, "", 0.20)
    a("acq", "Compensation for compulsory acquisition of land", "compensation acquisition land 194la", "393(1) item 3(iii)", "194LA", 0.10,
      500000, "all", "10%", "Compensation above ₹5 lakh", S, "Farmland, rural or urban, is not covered.", 0.20)
    a("lic", "Life insurance payout that isn’t exempt", "life insurance maturity 194da ulip", "393(1) item 8(i)", "194DA", 0.02,
      100000, "all", "2% of the taxable part", "Payout above ₹1 lakh a year", S,
      "TDS is on the income part: the payout minus the premiums paid. Enter that part. The ₹1 lakh limit is tested on the whole payout, so a payout above it "
      "has 2% TDS on its income part even when that part is smaller.", 0.20)
    a("lottery", "Lottery, crossword puzzle or card game winnings", "lottery winnings prize crossword 194b", "393(3) item 1", "194B", 0.30,
      10000, "single", "30%", "A single winning above ₹10,000", S, "", _N)
    a("online-game", "Online game winnings", "online gaming winnings fantasy rummy 194ba", "393(3) item 2", "194BA", 0.30, 0, "none",
      "30% of net winnings", "No limit", S, "Deducted on the net amount you win, at withdrawal or at the end of the year.", _N)
    a("horse", "Horse race winnings", "horse race winnings 194bb", "393(3) item 3", "194BB", 0.30, 10000, "single", "30%",
      "A single winning above ₹10,000", S, "", _N)
    a("ecom", "E-commerce: the operator pays a seller", "e-commerce amazon flipkart seller 194o", "393(1) item 8(v)", "194O", 0.001, 500000,
      "all", "0.1%", "Individual or HUF sellers: nil up to ₹5 lakh a year, if they have given PAN or Aadhaar", S,
      "Deducted on the gross sales, including GST.", 0.05)
    a("goods", "A buyer paying a seller for goods", "purchase of goods buyer 194q turnover 10 crore", "393(1) item 8(ii)", "194Q", 0.001,
      5000000, "excess", "0.1%", "Only on the amount above ₹50 lakh a year", S, "For buyers whose own turnover passed ₹10 crore last year.", 0.05)
    a("crypto", "Crypto and other virtual digital assets", "crypto bitcoin vda 194s transfer", "393(1) item 8(vi)", "194S", 0.01, 10000,
      "all", "1%", "Above ₹10,000 a year (₹50,000 for certain individuals and HUFs)", S, "TDS doesn’t replace the 30% tax on the gain.", 0.20)
    a("benefit", "Business benefits and perquisites (gifts, free goods) given to a person", "benefit perquisite gift influencer 194r",
      "393(1) item 8(iv)", "194R", 0.10, 20000, "all", "10%", "Value above ₹20,000 a year", S, "", 0.20)
    a("partner", "Partnership firm paying a partner (salary, interest, bonus, commission)", "partner remuneration firm 194t",
      "393(3) item 7", "194T", 0.10, 20000, "all", "10%", "Above ₹20,000 a year", S, "", 0.20)
    a("cash", "Cash withdrawal from a bank (above the limit)", "cash withdrawal 194n bank", "393(3) item 5", "194N", 0.02, 10000000,
      "excess", "2% on the amount above ₹1 crore", "Above ₹1 crore a year (₹3 crore for co-operative societies)", S,
      "The table in the 2025 Act gives one rate, 2%. It does not repeat the 1961 Act’s lower limit and higher rate for people who had not filed returns.", _N)
    a("nr", "Payment to a non-resident (fees, royalty, interest, other income)", "non resident nri payment 195 remit foreign",
      "393(2) item 17", "195", _N, 0, "none", "The rate in the Act or the tax treaty", "No limit", "NR",
      "Interest on an NRO account is 30% plus surcharge and cess. Treaty rates are lower. A lower deduction certificate (Form 128) can cut it.")
    return r


CATS = dict(
    S=dict(dep="By the 7th of the next month (30 April for March).",
           ret="Quarterly statement in Form 140, by 31 July, 31 October, 31 January and 31 May.",
           cert="Form 131 (old Form 16A), within 15 days of the statement’s due date."),
    SAL=dict(dep="By the 7th of the next month (30 April for March).",
             ret="Quarterly salary statement in Form 138.",
             cert="Form 130 (old Form 16) after the year ends."),
    I=dict(dep="Within 30 days from the end of the month of deduction, through a challan-cum-statement on the e-filing portal (Form 141). No TAN is needed.",
           ret="No quarterly statement: the Form 141 challan-cum-statement is the report.",
           cert="The payee can download the TDS certificate from the TRACES portal (Form 141 FAQ 22)."),
    NR=dict(dep="By the 7th of the next month (30 April for March).",
            ret="Quarterly statement in Form 144 (old Form 27Q).",
            cert="Form 131 (old Form 16A) within 15 days of the statement’s due date."),
)


def tools(ui):
    fld, seg, sel, chk, fs = ui.fld, ui.seg, ui.sel, ui.chk, ui.fs
    rows = _rows()
    data = dict(rows=rows, cats=CATS)
    css = (".fld select{max-width:100%;min-width:0}.tds-yes{color:var(--green)}.tds-no{color:var(--red)}")

    # ------------------------------------------------------------------ TDS rate finder
    opts = [("", "Choose a payment")] + [(x["id"], x["name"]) for x in rows]
    finder = dict(
        slug="tds-rate-finder",
        group="money", also=["filing"], order=40,
        name="TDS rate finder",
        blurb="Pick a payment (salary, interest, rent, fees, property, winnings) to see the 2026-27 TDS rate, limit, section and deadlines.",
        keywords=["tds", "194", "393", "tax deducted at source", "tds rate", "194j", "194c", "194i", "194a", "no pan", "threshold"],
        h1="TDS rate finder, tax year 2026-27",
        lede="Search or choose a payment to see how much tax is deducted, above what amount, the section in the Income-tax Act, 2025 "
             "and the 1961 section you know, the higher rate when there is no PAN, and what the payer files and gives you.",
        form=(fs("The payment",
                 fld("q", "Search", "Try rent, interest, freelancer, property, crypto, 194J", "interest", kind="text")
                 + sel("pay", "Payment", opts, "Choose one to see its rate and work out the TDS"))
              + fs("Work out the TDS (optional)",
                   fld("amt", "This payment", "What is being paid or credited now", "50,000")
                   + fld("prior", "Already paid to this person this year", "Earlier payments of the same kind in tax year 2026-27", "0")
                   + fld("pbase", "TDS already deducted on", "Of the earlier payments, the amount TDS was cut from. Blank: worked out for you", "")
                   + fld("months", "Months of rent (rent only)", "Months the rent above covers in the tax year; blank is 12", "12", dec=True)
                   + seg("pan", "Has the person given a valid PAN?", [("y", "Yes"), ("n", "No or inoperative")]))),
        script="t/tds-rates.js", scripts=("t/tdsp-common.js",), data=data,
        example={"pay": "prof", "amt": "300000"},
        empty="Search above or choose a payment.",
        out_title="TDS, tax year 2026-27",
        related=["tds-on-interest-for-seniors-above-1-lakh", "form-15g-15h", "lower-tds-certificate", "claim-a-tds-refund",
                 "check-ais-and-form-26as", "tcs-on-foreign-remittances"],
        css=css,
        sections=[
            ("How TDS works", ui.bullets([
                "TDS is tax the payer deducts and deposits for you. It is an advance against your own tax, not an extra tax: it shows in Form 26AS "
                "and your AIS, and you claim it in your return. If your tax is lower, you get the difference back.",
                "The Income-tax Act, 2025 replaced the 1961 Act from 1 April 2026. Salary TDS is in section 392. TDS on everything else is gathered into "
                "tables in section 393: table 1 for payments to residents, table 2 for non-residents, and table 3 for a few special items such as winnings. "
                "TCS (tax collected at source) is in section 394.",
                "A threshold is a yearly limit per payer and per payee. Below it, no TDS. Above it, TDS is usually on the whole payment, not just the excess. "
                "The exceptions (goods bought above ₹50 lakh, cash withdrawals) tax only the excess.",
                "<b>No PAN, higher rate.</b> If the person paid doesn’t give a valid PAN, or the PAN is inoperative because it isn’t linked to Aadhaar, "
                "the payer must deduct at the highest of the normal rate, the rate in force and 20% (section 397(2), old 206AA). For e-commerce sales "
                "and goods bought the higher rate is 5%.",
            ])),
            ("A worked example", "<p>A freelance designer bills a client ₹3,00,000 in the year. Professional fees above ₹50,000 attract 10% TDS, so "
             "the client deducts ₹30,000 and pays ₹2,70,000. If the designer’s PAN is missing, the client deducts 20%, ₹60,000. If the designer’s "
             "tax for the year is nil, a lower deduction certificate stops it.</p>"),
            ("Common mistakes", ui.bullets([
                "Thinking TDS is only for the rich. A bank deducts on ₹60,000 of fixed deposit interest if you are under 60.",
                "Counting savings account interest towards a bank’s limit. A banking company cuts no TDS on it, though it is still taxable.",
                "Forgetting that the limit is per bank, not across your banks.",
                "Not checking Form 26AS: if the payer deducted but didn’t deposit or report, you won’t get credit. Ask them to correct their statement.",
                "Giving a PAN that isn’t linked to Aadhaar: see the " + ui.tool("pan-aadhaar-link-guide", "PAN-Aadhaar link guide") + ".",
                "Taking out your PF before five years of service? See the " + ui.tool("epf-withdrawal-tax-calculator", "EPF withdrawal tax calculator") + ".",
            ])),
            ("Questions", ui.faq([
                ("Is the section number I used to know still valid?", "Not in law: from 1 April 2026 the Income-tax Act, 2025 applies, so TDS on a payment "
                 "to a resident is in section 393(1), under an item number. Old numbers such as 194J are still how people talk. Returns and certificates now use "
                 "new form numbers: Form 140 for the quarterly statement, Form 131 for the certificate, Form 130 for salary."),
                ("How do I stop TDS I know will be refunded?", "On interest, give the bank Form 121 (old 15G and 15H): see the "
                 + ui.tool("form-15g-15h-checker", "Form 121 checker") + ". If a business pays you rent and your tax for the year is nil, Form 121 works there too. On fees, or if you will owe some tax, apply for a lower deduction certificate (Form 128)."),
                ("I pay high rent or I am buying a flat. Do I deduct TDS myself?", "Yes, even as an individual: on rent above ₹50,000 a month "
                 "and on property of ₹50 lakh or more bought from a resident. Work out the amount and due dates with the "
                 + ui.tool("rent-tds-calculator", "rent TDS calculator") + " or the "
                 + ui.tool("property-purchase-tds-calculator", "property purchase TDS calculator") + "."),
                ("Where do I see my TDS?", "In Form 26AS and the AIS on the e-filing portal, and in the certificate the payer gives you."),
            ])),
            ("What this page leaves out", "<p>Surcharge and cess on payments to non-residents, special rules for a few sectors, and lower deduction "
             "certificates. Section and item numbers, rates and limits were read in the tables of section 393 in the Gazette text of the Act, with the Finance Act, 2026 changes. "
             "The deposit and certificate rules for individuals buying property or paying rent are described in general terms. "
             "Ask a chartered accountant about anything unusual.</p>"),
        ],
        next=[("tds-late-interest-fee-calculator", "Interest and fee if TDS is deducted, deposited or reported late"), ("tds-deductor-ledger", "Keep a TDS ledger for the year"),
              ("lower-tds-certificate-calculator", "Is a lower TDS certificate worth it?", "en"),  # round-65 lower-tds-certificate-calculator
              ("rent-to-nri-landlord-tds-calculator", "Paying rent to an NRI landlord?", "en"),  # round-71 rent-to-nri-landlord-tds-calculator
              ("ecommerce-seller-tds-reconciler", "Marketplace seller? Check the 0.1% TDS", "en")],  # round-71 ecommerce-seller-tds-reconciler
        assume="Rates and limits for tax year 2026-27 (1 April 2026 to 31 March 2027), for payments to residents unless stated. Earlier payments are assumed to have been under the limit.",
        sources=SRC_TDS, verified="2026-12-27",
    )

    # ------------------------------------------------------------------ TCS
    kinds = [("edu", "Money sent abroad for education or medical treatment (your own funds)"),
             ("loan", "Money sent abroad for education, funded by a loan from a bank or financial institution"),
             ("tour", "Overseas tour package bought in India"),
             ("oth", "Money sent abroad for other purposes (investment, gifts, travel, family support)"),
             ("car", "Motor vehicle bought for more than ₹10 lakh"),
             ("lux", "Luxury goods (watch, art, yacht and similar) bought for more than ₹10 lakh"),
             ("min", "Liquor, scrap, timber, tendu leaves, minerals bought for trade; parking, toll, mining contracts")]
    tcs = dict(
        slug="tcs-calculator",
        group="money", also=["filing"], order=41,
        name="TCS calculator",
        blurb="TCS on money sent abroad under LRS, overseas tours and big purchases, and how to get it back.",
        keywords=["tcs", "lrs", "liberalised remittance", "foreign remittance", "overseas tour", "education abroad", "394", "206c", "car tcs"],
        h1="TCS calculator: money sent abroad and big purchases",
        lede="Tax collected at source (TCS) is added to what you pay when you send money abroad, buy an overseas tour or buy a costly car. "
             "See how much it is for tax year 2026-27 and how you get it back.",
        form=(fs("The payment",
                 sel("kind", "What is it for?", kinds, pick="edu")
                 + fld("amt", "Amount", "What you are paying now, in rupees", "15,00,000")
                 + fld("prior", "Sent earlier this year under LRS", "Education, medical and other purposes before this payment, not tour packages or loan-funded education", "0")
                 + seg("pan", "Valid PAN given and linked to Aadhaar?", [("y", "Yes"), ("n", "No or inoperative")]))
              + fs("Getting it back (optional)",
                   fld("tax", "Your total income tax for the year", "After rebate, before TCS and TDS. Leave blank if unsure", "0")
                   + seg("sal", "How do you get paid?", [("s", "Salary"), ("o", "Business, fees or other")]))),
        script="t/tds-tcs.js",
        example={"kind": "edu", "amt": "2500000"},
        empty="Choose a payment and enter the amount.",
        out_title="TCS, tax year 2026-27",
        related=["tcs-on-foreign-remittances", "check-ais-and-form-26as", "claim-a-tds-refund"],
        next=[("lrs-tcs-tracker", "Track several remittances across banks", "en")],  # round-68 lrs-tcs-tracker
        css=css,
        sections=[
            ("The rates for tax year 2026-27", ui.table(
                ["Payment", "TCS", "Limit"],
                [["Education abroad, loan from a specified financial institution", "Nil", "No limit"],
                 ["Education or medical treatment, own money", "2%", "On the amount above ₹10 lakh in the year"],
                 ["Other LRS purposes", "20%", "On the amount above ₹10 lakh in the year"],
                 ["Overseas tour package", "2%", "No limit: from the first rupee"],
                 ["Motor vehicle", "1%", "On vehicles over ₹10 lakh"],
                 ["Notified luxury goods", "1%", "On goods over ₹10 lakh; exactly ₹10 lakh has none"],
                 ["Liquor, scrap, timber, tendu leaves, minerals, parking, toll", "2%", "No limit"]])
             + "<p>The Finance Act, 2026 cut education and medical remittances from 5% to 2% and made overseas tour packages a flat 2%, "
               "with no ₹10 lakh limit. TCS is in section 394 of the Income-tax Act, 2025 (old section 206C). With no valid PAN, the rate is the higher of twice the "
               "rate and 5%, capped at 20%.</p>"),
            ("How you get it back", ui.steps([
                ("Check it is recorded", "The bank or tour operator reports TCS against your PAN. Look for it in Form 26AS and your AIS a few weeks later."),
                ("Salaried: tell your employer", "Ask payroll whether they can count the TCS against your salary TDS for the rest of the year. Your employer takes your claims in "
                 "Form 124 (old Form 12BB): check with them that TCS is accepted, and give them the bank’s certificate. This stops you paying twice during the year."),
                ("Everyone: claim in your return", "Report the TCS in the return’s TCS schedule. It is set against the tax you owe, and any excess comes back as a refund."),
                ("If your tax is lower", "The refund arrives after the return is processed, usually a few weeks if you file early and e-verify."),
            ])),
            ("A worked example", "<p>Meera sends ₹25 lakh to a university abroad from her own savings. She has sent nothing else this year. The first ₹10 lakh has no TCS. "
             "On the remaining ₹15 lakh, 2% is ₹30,000. Her tax for the year is ₹1,20,000, so the ₹30,000 reduces what she pays. Had she sent it for an "
             "investment instead, TCS would be 20% of ₹15 lakh: ₹3,00,000.</p>"),
            ("Common mistakes", ui.bullets([
                "Forgetting that the ₹10 lakh limit covers all LRS payments in the year together, not each purpose.",
                "Not keeping the loan sanction letter: nil TCS on education needs a loan from a specified financial institution.",
                "Not claiming it: TCS is not lost, but only a return gets it back as a refund.",
            ])),
            ("Questions", ui.faq([
                ("Is TCS an extra tax?", "No. It is an advance against your income tax, like TDS. You claim it in your return."),
                ("Does the ₹10 lakh limit reset every year?", "Yes, each financial year (1 April to 31 March)."),
                ("What about the luxury goods list?", "The Act covers a “sale consideration exceeding ten lakh rupees” for goods the government notifies (section 394(1), Table Sl. 6). So a price of "
                 "exactly ₹10 lakh has no TCS, and a price above it has 1% on the whole price. Check the current notified list before relying on this page."),
            ])),
            ("What this page leaves out", "<p>The exact list of notified luxury goods, "
             "and TCS on the sale of other items. The ₹10 lakh limit is taken as one limit across education, medical and other LRS purposes. "
             "See a chartered accountant for large amounts.</p>"),
        ],
        assume="TCS is taken on the amount above ₹10 lakh of LRS remittances in the financial year, added up for the person. Rates for tax year 2026-27.",
        sources=SRC_TCS, verified="2026-12-27",
    )

    # ------------------------------------------------------------------ Form 121
    payers = [("bank", "Interest from a bank or post office"), ("epf", "EPF withdrawal"), ("oint", "Interest from a company or other"),
              ("div", "Dividend or mutual fund income"), ("rent", "Rent paid by a business"), ("ins", "Insurance commission or maturity"),
              ("other", "Something else")]
    # round-94 F15: age, income and each payer first; the rest is folded. The old one-payer boxes (kind, pamt) stay for
    # saved figures and old links: tds-15g.js shows #f121old only when they hold an amount and no payer is listed.
    f121_payers = [("bank", "Bank interest"), ("oint", "Other interest, such as a company’s"), ("epf", "EPF withdrawal"),
                   ("div", "Dividend or mutual fund income"), ("rent", "Rent paid by a business"), ("ins", "Insurance commission"),
                   ("life", "Life insurance payout that is taxable")]
    f121_row = (fld("nm_{i}", "Name of the bank or payer", "Any name you will know it by", "Bank A", kind="text")
                + fld("am_{i}", "Expected this year", "For a bank, add up all its branches. Leave out savings account interest", "60,000")
                + sel("ty_{i}", "What it pays you", f121_payers, "Bank interest covers post office deposits too", pick="bank"))
    f121 = dict(
        slug="form-15g-15h-checker",
        group="money", also=["filing"], order=42,
        name="Form 15G / 15H (Form 121) checker",
        blurb="Can you give Form 15G or 15H, now Form 121, so your bank doesn’t cut TDS on interest?",
        keywords=["15g", "15h", "form 121", "nil tds", "no tds", "bank interest", "declaration", "393(6)", "senior citizen"],
        h1="Can you give Form 15G or 15H (now Form 121)?",
        lede="Forms 15G and 15H are now one form, Form 121. See whether you can give it, and which banks to give it to.",
        form=(fs("You",
                 sel("age", "Your age on 31 March 2027", [("u60", "Under 60 (old Form 15G)"), ("s60", "60 to 79 (old Form 15H)"), ("s80", "80 or over (old Form 15H)")], pick="u60")
                 + fld("inc", "Estimated total taxable income", "Interest included, after the standard deduction and any others, before tax", "4,00,000"))
              + ui.rep("b", "Who pays you", f121_row, label="Payer", add="Add another bank or payer", most=20,
                       note="Under 60, the total here must also stay within your basic exemption limit.")
              + ui.opt("Old regime, HUF or non-resident",
                   seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
                   + seg("who", "You are", [("ind", "An individual"), ("huf", "An HUF"), ("oth", "A company, firm or other")])
                   + seg("res", "Where do you live for tax?", [("res", "Resident"), ("nr", "Non-resident")])
                   + fld("cg", "Of which taxed at special rates", "Long-term capital gains on shares and similar. Leave 0 if none", "0"))
              + '<div id="f121old" hidden>' + fs("Your earlier entry: one payer",
                   sel("kind", "Payment", payers, pick="bank")
                   + fld("pamt", "Expected in the year from this one payer", "Interest or payment from this bank or payer", "60,000"),
                   "This older entry covers one payer only. Under 60, or for an HUF, all your payers together must stay within your basic "
                   "exemption limit, so list every payer above instead.") + "</div>"),
        script="t/tds-15g.js", rbar=True,
        example={"age": "u60", "inc": "400000", "nm_1": "Bank A", "am_1": "60000", "ty_1": "bank", "nm_2": "Bank B", "am_2": "30000", "ty_2": "bank"},
        empty="Enter your estimated income for the year.",
        out_title="Form 121, tax year 2026-27",
        related=["form-15g-15h", "tds-on-interest-for-seniors-above-1-lakh", "deposit-interest-for-seniors-80ttb", "savings-interest-80tta"],
        css=css,
        sections=[
            ("What the form does", ui.bullets([
                "Form 121 is a declaration to the payer, made under section 393(6) of the Income-tax Act, 2025 (Rule 211 of the Income-tax Rules, 2026). It replaces "
                "Form 15G, for people under 60, and Form 15H, for people 60 or over (old section 197A, Rule 29C).",
                "You tell the payer that your tax on your total income for the year will be nil, so no TDS should be cut. You must still file a return if your income is "
                "above the exemption limit, and report the income.",
                "It is made for each tax year and given separately to each bank or payer, with your PAN. The payer gives it a unique number and reports it in their quarterly statement.",
                "It also stops TDS on an early EPF withdrawal when your tax is nil: see the " + ui.tool("epf-withdrawal-tax-calculator", "EPF withdrawal tax calculator") + ".",
            ])),
            ("Who can give it", ui.bullets([
                "Residents only: individuals (any age) and HUFs. Companies, firms and non-residents can’t.",
                "Your estimated tax for the whole year, on all your income, must be nil, after the rebate. In the new regime that means taxable income up to ₹12 lakh "
                "for a resident, if none of it is taxed at special rates.",
                "Under 60, or an HUF of any age, there is a second test. The Note to section 393(6) shuts out anyone whose payments of these kinds add up to more than "
                "“the maximum amount not chargeable to tax”, the basic exemption limit. All your banks and payers count together. A resident individual of 60 or over is free of this test.",
                "An HUF can’t give it for company dividends: the Table in section 393(6) allows that only for a resident individual.",
                "It covers interest, EPF withdrawals, dividends, rent, insurance commission and a few more. Salary isn’t covered: for that you give your employer Form 124.",
            ])),
            ("A worked example", "<p>Mrs Rao, 66, has a pension of ₹4,50,000 and ₹1,40,000 of FD interest at one bank. Her taxable income is "
             "₹4,50,000 − ₹75,000 standard deduction + ₹1,40,000 = ₹5,15,000. In the new regime the rebate makes her tax nil, so she can give Form 121. "
             "Without it the bank cuts 10% on interest above ₹1 lakh. If her income were ₹13 lakh, she could not.</p>"),
            ("Common mistakes", ui.bullets([
                "Giving it when your tax is not nil. A false declaration can attract penalty and prosecution under the Act.",
                "Giving it to one bank and forgetting another: each payer needs its own.",
                "Forgetting to renew it every year.",
                "Not reporting the interest in your return: no TDS doesn’t mean no tax.",
            ])),
            ("Questions", ui.faq([
                ("Is it Form 15G or 15H now?", "From 1 April 2026 the form is Form 121, one form for everyone. For tax year 2025-26 and earlier, the old forms apply."),
                ("What if my income turns out higher?", "The declaration was your estimate. If your income ends up over the limit, pay the tax in your return, and pay interest if "
                 "advance tax was short."),
                ("Does the ₹12 lakh rebate count?", "The test is that your tax is nil. The rebate makes tax nil up to ₹12 lakh of taxable income in the new regime, for income at slab rates."),
            ])),
            ("What this page leaves out", "<p>The Act and rule 211 were read, but not the printed Form 121 itself or the penalty section for a false declaration; "
             "read the form before you sign it. Special cases, such as the income of a minor or clubbed income, need a chartered accountant.</p>"),
        ],
        assume="Estimated total income and tax for tax year 2026-27. You are responsible for your declaration.",
        sources=SRC_121, verified=VERIFIED,
    )

    # ------------------------------------------------------------------ PAN-Aadhaar
    pan = dict(
        slug="pan-aadhaar-link-guide",
        group="money", also=["filing"], order=43,
        name="PAN-Aadhaar link guide",
        blurb="Do you have to link PAN and Aadhaar, how to check, the late fee, and what an inoperative PAN costs you.",
        keywords=["pan aadhaar", "link", "inoperative pan", "pan inactive", "link status", "1000 fee", "139aa", "reactivate pan"],
        h1="PAN-Aadhaar link guide",
        lede="Answer a few questions to see whether you must link, what it costs if you are late, and the steps. This page never asks for your PAN or Aadhaar number.",
        form=(fs("Your situation",
                 sel("sit", "Which fits you?", [("norm", "Resident Indian citizen, under 80"), ("area", "Live in Assam, Jammu and Kashmir or Meghalaya"),
                                                 ("nr", "Non-resident for tax"), ("o80", "Aged 80 or over in the year"), ("noc", "Not an Indian citizen")], pick="norm")
                 + seg("src", "How did you get your PAN?", [("n", "Normal application"), ("enr", "With an Aadhaar enrolment ID")])
                 + seg("st", "Is your PAN linked?", [("u", "Not sure"), ("y", "Yes, linked"), ("n", "No"), ("i", "It shows inoperative")])
                 + seg("tds", "Do you earn interest, fees or rent, or have a refund due?", [("y", "Yes"), ("n", "No")]))),
        script="t/tds-pan.js",
        example={"sit": "norm", "st": "n"},
        empty="Pick an answer to each question above.",
        out_title="Your PAN-Aadhaar steps",
        related=["claim-a-tds-refund", "check-ais-and-form-26as"],
        next=[("pan-quoting-checker", "Which transactions need your PAN, or Form 97 without one", "en")],  # round-65 pan-quoting-checker
        css=css,
        sections=[
            ("Who must link", ui.bullets([
                "Everyone who held a PAN on 1 July 2017 and is eligible for an Aadhaar number.",
                "Exempt: people living in Assam, Jammu and Kashmir or Meghalaya, non-residents, anyone 80 or older in the year, and people who aren’t Indian citizens. They can link voluntarily.",
                "A PAN allotted using an Aadhaar enrolment ID had to be linked by 31 December 2025 and became inoperative from 1 January 2026 if not.",
            ])),
            ("Check your status", ui.steps([
                ("Open the e-filing portal", "Go to the e-filing portal, www.incometax.gov.in, and use the Link Aadhaar quick link on the home page. You need no login."),
                ("Enter your details there", "Enter your PAN and Aadhaar on the portal only. Never share them on a website, a call or a message that asks for them."),
                ("Read the message", "It tells you whether they are linked, or that your PAN is inoperative."),
            ])),
            ("What an inoperative PAN costs", ui.bullets([
                "TDS and TCS at higher rates: at least 20% on most TDS, and the higher of twice the rate and 5% for TCS (section 397(2), old 206AA and 206CC).",
                "Refunds are held back, and no interest is paid on them for the period the PAN is inoperative.",
                "Trouble with a bank, mutual fund or demat account, which ask for a working PAN.",
            ])),
            ("A worked example", "<p>Anil’s PAN was inoperative. His bank deducted 20% instead of 10% on ₹80,000 of interest, ₹16,000 instead of ₹8,000. After he paid the ₹1,000 fee and linked, "
             "his PAN worked again, and he claimed the extra ₹8,000 in his return, less the ₹1,000 fee.</p>"),
            ("Common mistakes", ui.bullets([
                "Paying the fee but not submitting the link request afterwards.",
                "A name or date of birth mismatch between PAN and Aadhaar: correct one of them first.",
                "Thinking reactivation is instant: check the portal for when your PAN shows as operative.",
            ])),
            ("Questions", ui.faq([
                ("What is the late fee?", "₹1,000, paid on the portal before the link request. The portal says the same fee applies to make an inoperative PAN work again."),
                ("How long to reactivate?", "The e-filing portal’s FAQ gives no fixed time. Check the portal for when your PAN shows as operative."),
                ("What if my details don’t match?", "Correct PAN details with Protean or UTIITSL, or Aadhaar details with UIDAI, so both match. If linking still fails, use biometric authentication at a Protean or UTIITSL centre: take your PAN, Aadhaar and the ₹1,000 fee challan copy, and pay the centre’s charge."),
                ("Can I still file a return?", "An inoperative PAN can block returns and refunds; link first."),
            ])),
            ("What this page leaves out", "<p>Exemptions can change by notification. The e-filing portal gives no reactivation time; check the portal. "
             "The statutory section for the late fee wasn’t confirmed.</p>"),
        ],
        assume="Rules on the e-filing portal for tax year 2026-27. This page never asks for your PAN or Aadhaar.",
        sources=SRC_PAN, verified=VERIFIED,
    )
    return [finder, tcs, f121, pan]
