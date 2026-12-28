"""Basic demat account (BSDA): should the yearly charge be nil or low? (round 101 G39, English only). Script: static/t/basic-demat.js. Tests: tests/basic_demat.json. CSS prefix: bd-. No broker is named.

Read on www.sebi.gov.in on 28 December 2026 (PDF text):
  A. Circular SEBI/HO/MIRSD/MIRSD-PoD1/P/CIR/2024/91, 28 June 2024, in force 1 September 2024. 2.1 "(a) The individual has or proposes to have only one demat account where he/she is the sole or first holder. (b) The
     individual shall have only one BSDA in his/her name across all depositories. (c) Value of securities held in the demat account shall not exceed Rs 10 Lakhs for debt and other than debt securities combined at any point
     of time." 2.3(a) table, "Maximum Annual Maintenance Charges": "Up to 4 lakhs NIL"; "More than 4 lakhs but up to 10 lakhs 100"; "More than 10 lakhs Not a BSDA. Regular AMC may be levied." 2.3(b) other services "at par
     with non-BSDA ... shall not levy higher charges to BSDA". 2.3(d) over the limit "at any date, the DPs may levy charges as applicable to regular accounts (non-BSDA) from that date onwards." 2.4 electronic statements
     free; physical "not exceeding 25/- per statement".
  B. Circular HO/38/11/11(3)2025-MIRSD-POD/I/1101/2025, 24 December 2025, in force 31 March 2026, replaces 2.2(a), 2.2(b) and 2.3(c). DPs "shall open only BSDA" for eligible accounts, and "reassess the eligibility of all the
     existing BOs ... at the end of every quarter and shall convert all such eligible demat accounts into BSDA unless such BOs specifically provide their consent through authenticated and verifiable channel". Value: daily
     closing price or NAV; last traded price; face value for unlisted; last closing price for illiquid; "suspended securities, delisted securities and Zero Coupon Zero Principal bonds may not be considered".
SEBI's circular search for "BSDA" on 28 December 2026 lists nothing later than B.
NOT in A or B, so hedged: tax on the charge; how the charge is worked out when the value crosses 4 lakh in the year; a refund of past charges; how to take back a consent to a regular account; when an account that went over
10 lakh becomes basic again (B has a check every quarter)."""

SLUG = "basic-demat-charge-checker"
VERIFIED = "2026-12-28"

# rupees: no charge up to `nil`; at most `fee` a year up to `cap`; above `cap` it is not a basic account. `paper`: most for one paper statement.
BSDA = dict(nil=400000, cap=1000000, fee=100, paper=25)

C24 = ("SEBI: Facility for Basic Services Demat Account, circular of 28 June 2024", "https://www.sebi.gov.in/legal/circulars/jun-2024/facility-for-basic-services-demat-account-bsda-for-financial-inclusion-and-ease-of-investing_84470.html")
C25 = ("SEBI: enhancing the Facility for Basic Services Demat Account, circular of 24 December 2025, in force from 31 March 2026",
       "https://www.sebi.gov.in/legal/circulars/dec-2025/ease-of-investments-and-ease-of-doing-business-measures-enhancing-the-facility-for-basic-services-demat-account-bsda-_98667.html")

CSS = (".bd-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;overflow-wrap:anywhere;text-align:start}"
       "@media screen{:root[data-skin=editorial] .out .bd-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".tt.bd-t th,.tt.bd-t td{text-align:start;white-space:normal}.bd-l{margin:6px 0 0;padding-inline-start:20px}.bd-l li{margin:4px 0}")


def tools(ui):
    fs, fld, sel = ui.fs, ui.fld, ui.sel
    fee, paper = BSDA["fee"], BSDA["paper"]
    form = (fs("Your demat accounts",
               sel("bdw", "How is this account held?", [("me", "Only by me"), ("first", "Jointly, and my name is first"), ("second", "Jointly, and another name is first"), ("org", "By a company, firm, HUF or trust")])
               + fld("bdn", "Demat accounts where you are the only or first holder", "Count every broker and bank, even empty ones", "1")
               + fld("bdv", "Value of everything in this account today", "Shares, funds, bonds and gold together", "2,60,000"))
            + fs("The charge",
                 fld("bdc", "Yearly maintenance charge", "For one full year, before tax. Often called AMC. Type 0 if none", "300")
                 + sel("bdk", "What does your provider call it?", [("ns", "Not sure"), ("reg", "Regular account"), ("bsda", "Basic account (BSDA)")])
                 + sel("bdr", "Did you agree to keep a regular account?", [("no", "No"), ("yes", "Yes"), ("ns", "Not sure")]))
            + ui.opt("Did the value go up and down, or are some shares stuck?",
                     fld("bdh", "Highest value in the last year", "Fill this if it ever went over ₹10 lakh", "3,00,000")
                     + fld("bdx", "Part of today’s value that is suspended or delisted", "These are left out. So are zero coupon zero principal bonds", "0")))
    return [dict(
        slug=SLUG, group="invest", also=["money"], order=43, who=["inv", "salaried", "senior"],
        name="Basic demat charge checker",
        title="Demat annual charge: should yours be zero? (BSDA)",
        blurb="Small demat account? See if SEBI’s basic account rule makes the yearly charge zero or ₹100, with a letter to ask for it.",
        desc="Paying a yearly charge on a small demat account? Check SEBI’s basic account (BSDA) rule: zero or ₹100 a year, who qualifies, and a request letter.",
        keywords=["demat annual charge zero", "bsda", "basic services demat account", "demat amc charges", "bsda eligibility", "bsda limit", "convert demat to bsda", "demat account maintenance charge refund",
                  "demat account ka charge", "free demat account amc"],
        h1="Should my demat account charge be zero?",
        lede="SEBI has a basic demat account for small investors. The yearly charge is zero, or at most ₹100. Tell us how many accounts you have and what is in this one.",
        form=form, script="t/basic-demat.js", css=CSS, data=BSDA, layout="stack",
        example={"bdw": "me", "bdn": "1", "bdv": "260000", "bdc": "300", "bdk": "reg", "bdr": "no"},
        empty="Enter how many demat accounts you have, and the value in this one.",
        out_title="Your yearly demat charge",
        next=[("investment-complaint-route", "No reply from them? Go to SEBI", "en"),
              ("investor-kyc-on-hold", "KYC on hold? What to fix", "en"),
              ("nomination-planner", "Is there a nominee on this account?", "en"),
              ("demat-fifo-lot-picker", "Selling? Which shares go first")],
        assume="Your answers are taken as true. The value is today’s; your provider uses its own daily figures. The page covers only the yearly maintenance charge.",
        small="Information, not advice. Not connected with SEBI, a depository or any broker. Do not buy or sell anything just to fit a limit.",
        sections=[
            ("A worked example", "<p>Ravi has one demat account, in his own name. It holds shares worth ₹2,60,000. He pays ₹300 a year. He never agreed to a regular account.</p>"
             + ui.table(["Check", "Ravi"], [["Only one account as sole or first holder?", "Yes"], ["Value", "₹2,60,000, under ₹4 lakh"], ["Most he should pay in a year", "<b>₹0</b>"], ["He pays now", "₹300"]], "bd-t")
             + "<p>He sends the letter and asks for a basic account.</p>"),
            ("The charge by value", ui.table(["Value in the account", "Most they can charge a year"], [
                ["Up to ₹4 lakh", "Nothing"], ["Over ₹4 lakh, up to ₹10 lakh", f"₹{fee}"], ["Over ₹10 lakh", "Not a basic account. The normal charge can apply"]], "bd-t")
             + "<p>Shares, funds and bonds are added together. The circular does not mention tax on the charge, so tax may come on top.</p>"),
            ("Who can have one", ui.bullets([
                "<b>A person</b>, not a company or a firm.",
                "<b>One account only.</b> You must have just one demat account, anywhere, where you are the only or first holder. An account where your name is second does not count against you.",
                "<b>₹10 lakh or less</b>, at all times. If it goes over, the normal charge can start from that day."])),
            ("Does it happen by itself?", "<p>It should. From 31 March 2026, providers must check every account at the end of each quarter and change the ones that qualify to basic, unless you clearly agreed to keep a regular one. "
             "New accounts that qualify must be opened as basic too. In practice, check your bill.</p>"),
            ("Questions", ui.faq([
                ("Is a basic account worse for buying and selling?", "The circular says other charges must not be higher than on a regular account. Your provider may offer different extras, so ask."),
                ("Are statements free?", f"By email, yes. A paper statement can cost up to ₹{paper}."),
                ("I have two demat accounts. What now?", "Neither fits the rule while you are the only or first holder of both. If you do not need one, you can move the shares and close it. Ask about the cost first."),
                ("Will they return what I already paid?", "The circulars do not say. You can ask, and the letter does."),
                ("Is anything I type sent?", "No. It stays in this browser. Start again clears it.")])),
        ],
        sources=[C25, C24], verified=VERIFIED,
    )]
