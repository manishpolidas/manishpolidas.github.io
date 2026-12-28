"""Mutual fund or broker KYC on hold: what is blocked, and what to fix (round 95 F39, English only.)
Script: static/t/invest-kyc.js. Tests: tests/invest_kyc.json.

Read on www.sebi.gov.in on 27 December 2026 (PDF text):
 A. KYC Master Circular SEBI/HO/MIRSD/SECFATF/P/CIR/2023/169 of 12 October 2023. Para 96 KRAs check PAN, name and address "within 2 days of receipt
    of KYC records"; 97 "the client's mobile number and email id"; 99 "Clients in whose case, attributes ... cannot be verified, shall not be allowed
    to transact further in securities market until the attributes are verified"; 101 validated records are portable.
 B. Circular of 14 May 2024 (2024/41): PAN-Aadhaar linking is dropped from para 96, and is needed only for a "Validated" record (para 100).
 C. SEBI's KYC questions of May 2024. Q12 PAN-Aadhaar link not verified: "allowed to transact with the existing intermediary subject to valid PAN,
    however the client's KYC shall not be allowed portability"; Q13 tell the intermediary, or update on the KRA portal; Q43 status on the KRA website;
    Q45 "The existing clients, as on March 31, 2024, in whose respect KYC attributes cannot be verified by the KRAs shall be allowed to exit
    (sale / redemption, etc.) ... subject to adequate due diligence by intermediaries. The client's email shall be considered as an optional
    attribute."; Q48 complaints about KYC on SCORES "Within 21 days".
 D. SEBI's email to the mutual fund industry of 26 April 2024 (in its list of policy letters as on 20 March 2026, item 145): 145.3 "Rejected" or
    "On hold": "all transactions of the investor are on hold"; 145.4 a specific email to each investor; 145.5 helpline numbers.
 E. Circular HO/38/14/(25)2026-MIRSD-POD3 of 25 November 2026, in force 24 December 2026. 3.1.2 upload "within three working days"; 3.6 name change:
    PAN and Aadhaar with the new name are enough; 3.7 one verified address, current or permanent, is enough; 100A each detail is tagged validated
    or not; 101A a record that is not validated: a new intermediary "shall seek additional information". Everything else in A is unchanged.
 F. Circular HO/38/30/12(3)2026-MIRSD-POD2/I/25175/2026 of 4 November 2026: separate KYC steps for people living outside India, records portable even
    if not every detail is validated.
Not found in a SEBI circular: that a PAN made inoperative for not linking puts KYC on hold by itself. The page says it may.
D is older than Q45 and an email, so for "On hold" the page gives both and tells the visitor to ask the fund in writing."""

SLUG = "investor-kyc-on-hold"
VERIFIED = "2026-12-27"

SEBI = dict(up=3, check=2, scores=21, old="31 March 2024", now="24 December 2026")   # quoted in the docstring; VERIFY.md has the row

MC = ("SEBI: Master Circular on KYC norms, 12 October 2023", "https://www.sebi.gov.in/legal/master-circulars/oct-2023/master-circular-on-know-your-client-kyc-norms-for-the-securities-market_77945.html")
MAY = ("SEBI: circular of 14 May 2024 on checking KYC records (PDF)", "https://www.sebi.gov.in/sebi_data/attachdocs/may-2024/1715693926598.pdf")
FAQ = ("SEBI: questions on KYC, May 2024 (PDF)", "https://www.sebi.gov.in/sebi_data/faqfiles/may-2024/1715694256793.pdf")
NOV = ("SEBI: circular of 25 November 2026 on simpler KYC, in force from 24 December 2026 (PDF)", "https://www.sebi.gov.in/sebi_data/attachdocs/nov-2026/1795605346389.pdf")
LET = ("SEBI: policy letters and emails as on 20 March 2026, item 145 (PDF)", "https://www.sebi.gov.in/sebi_data/commondocs/mar-2026/Policy%20related%20Letters%20and%20Emails%20issued%20by%20SEBI%20as%20on%20March%2020%202026_p.pdf")

CSS = (".ik-m{width:100%;font:inherit;min-height:15em}.ik-l{margin:6px 0 0;padding-inline-start:20px}.ik-l li{margin:4px 0}"
       ".tt.ik-t th,.tt.ik-t td{text-align:start;white-space:normal}")


def tools(ui):
    fs, sel, t, S = ui.fs, ui.sel, ui.tool, SEBI
    yn = [("yes", "Yes"), ("no", "No"), ("un", "Not sure")]
    form = (
        fs("What it shows",
           sel("ks", "Your KYC status", [
               ("pick", "Choose one"), ("hold", "On hold"), ("rej", "Rejected"), ("reg", "Registered, but not validated"), ("val", "Validated"),
               ("none", "No record found"), ("un", "I have not checked")], "As shown by your fund, broker or a KYC agency", pick="pick")
           + sel("old", f"Were you investing on or before {S['old']}?", yn, "In any mutual fund or shares"))
        + fs("Your details",
             sel("lnk", "Is your PAN linked to Aadhaar?", yn + [("ex", "I do not have to link it")])
             + sel("nam", "Same name on PAN and Aadhaar?", yn, "Also the same as your KYC form")
             + sel("adr", "Is your address proof up to date?", yn)
             + sel("mob", "Mobile number checked by OTP?", yn, "In your KYC record")
             + sel("em", "Email checked too?", yn))
        + ui.opt("Do you live outside India?", sel("nri", "Where you live", [("in", "In India"), ("out", "Outside India")])))
    return [dict(
        slug=SLUG, group="invest", also=["money"], order=42, who=["inv", "salaried", "senior"],
        name="Mutual fund KYC on hold: what to fix",
        title="Mutual fund KYC on hold? What to fix",
        blurb="Fund or broker says your KYC is on hold? See what is blocked, whether you can still sell, what to fix first, and a message to copy.",
        desc="Mutual fund KYC on hold, rejected or not validated? See what is blocked, whether you can still take money out, what to fix, and a message to copy.",
        keywords=["mutual fund kyc on hold", "kyc on hold", "kyc registered not validated", "kyc rejected mutual fund", "kra validation", "sip stopped kyc",
                  "cannot redeem mutual fund kyc", "kyc validated meaning", "demat kyc pending", "mutual fund kyc kaise theek kare"],
        h1="Mutual fund KYC on hold?",
        lede="KYC is the check of who you are. For mutual funds and shares it is kept by a KYC registration agency, or KRA. Choose the status you see. "
             "You get what is blocked, what to fix, and a message you can copy.",
        form=form, script="t/invest-kyc.js", css=CSS, data=S, layout="stack",
        example={"ks": "hold", "old": "yes", "lnk": "no", "nam": "yes", "adr": "yes", "mob": "yes", "em": "no"},
        empty="Choose the KYC status you see.",
        out_title="What it means for you",
        next=[("pan-aadhaar-link-guide", "PAN not linked to Aadhaar? How to link it"),
              ("name-mismatch-checker", "Name differs on PAN and Aadhaar? What to correct", "en"),
              ("investment-complaint-route", "Fund or broker not replying? Go to SEBI", "en"),
              ("kyc-update-due-checker", "Bank asking for KYC? That is a different one", "en"),
              ("tax-message-scam-checker", "Got a KYC message with a link? Check it first", "en"),
              ("basic-demat-charge-checker", "Small demat account? The yearly charge may be zero", "en")],  # round-101
        assume="Uses your answers as true, and SEBI’s rules for people. Only your fund, broker or the KRA can tell you which detail failed.",
        small="Information, not advice. Not connected with SEBI, any KRA, fund or broker. Nothing here says whether to buy, keep or sell anything.",
        sections=[
            ("A worked example", f"<p>Sunita has held a mutual fund since 2019. Her KYC now shows “On hold”. Her PAN is not linked to Aadhaar.</p>"
             + ui.table(["What she wants", "Can she?"], [
                 ["Take money out", "She should be able to, after the fund’s checks, as she was investing before " + S["old"]],
                 ["Put more money in", "Not until it is fixed"], ["Start with a new fund house", "Not until it is fixed"]], "ik-t")
             + "<p>She links her PAN, tells the fund, and asks in writing which detail had failed.</p>"),
            ("What each status means", ui.table(["Status", "In plain words"], [
                ["Validated", "Every detail was checked. You can use the same KYC with any fund or broker"],
                ["Registered", "You have a record, but something is not checked, often the PAN and Aadhaar link. You can usually go on with your present fund. A new one will ask for papers"],
                ["On hold", "A detail could not be checked, or a paper is missing. Transactions are stopped"],
                ["Rejected", "The papers were not accepted. Give them again"],
            ], "ik-t") + "<p>KRAs may use slightly different words. Their own websites explain them.</p>"),
            ("Need the money soon?", ui.bullets([
                "<b>Fix KYC before you need it.</b> A blocked sale can’t be hurried on the day.",
                f"<b>Investing on or before {S['old']}?</b> SEBI says you must be allowed to sell or redeem, after the company’s own checks. Quote this if you are refused.",
                "<b>Do not sell only because a message frightens you.</b> KYC on hold does not take your units away. Selling can also mean tax: see the " + t("mutual-fund-tax-calculator", "mutual fund tax calculator") + ".",
                "<b>Check your monthly SIP.</b> Ask the fund if instalments are being taken or missed.",
            ])),
            ("What got easier", f"<p>These SEBI changes apply from {S['now']}. Your fund or broker may need a little time to follow them.</p>" + ui.bullets([
                "<b>One address is enough.</b> Either your current or your permanent address must be checked, not both.",
                "<b>Changed your name?</b> If PAN and Aadhaar both show the new name, copies of them are enough.",
                "<b>You can ask which detail failed.</b> The KRA must now tell the fund or broker, detail by detail, what is checked and what is not.",
            ]) + f"<p>After you finish KYC, the fund or broker must send it to the KRA within {S['up']} working days. The KRA should check PAN, name and address within {S['check']} days of getting it.</p>"),
            ("Beware of fake KYC links", ui.bullets([
                "<b>Never start from a link</b> in an SMS, WhatsApp message, email or advert. Type the fund’s or broker’s address yourself, or use the app you already have.",
                "<b>Never share an OTP, a PIN or your screen,</b> and never install an app a caller sends.",
                "<b>KYC does not need a payment</b> to “unlock” your money.",
                "<b>This page never asks for your PAN, Aadhaar or client number.</b>",
                "<b>Already clicked and lost money?</b> Call 1930 or report it at cybercrime.gov.in at once.",
            ])),
            ("Questions", ui.faq([
                ("Where do I see my status?", "On the website of your KRA. Your fund’s website should also have a link to it. SEBI has asked funds to show a helpline number for KYC problems too."),
                ("One KRA shows nothing. Is that a problem?", "Not always. There is more than one KRA, and your record may be with another. Ask your fund or broker which one."),
                ("My PAN is not linked to Aadhaar. Is everything blocked?", "Not by that alone. SEBI says you can go on with your present fund or broker if your PAN is valid. But a PAN that has stopped working "
                 "may be treated as not valid. Linking it is the sure fix."),
                ("I have no email. Is that a problem?", f"For people investing on or before {S['old']}, SEBI treats the email as optional."),
                ("I live outside India.", "SEBI made separate KYC steps for you on 4 November 2026, and some of it can now be done online from abroad. Ask your fund or broker what it needs."),
                ("Nobody is fixing it. What next?", f"Complain in writing, then use SEBI’s SCORES site. The company has {S['scores']} days to answer there. See the " + t("investment-complaint-route", "complaint page") + "."),
                ("Is anything I type sent?", "No. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[MC, MAY, FAQ, NOV, LET], verified=VERIFIED,
    )]
