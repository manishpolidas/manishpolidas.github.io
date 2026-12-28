"""Life certificate for pensioners: is it due, how to give it, what to do if the pension stopped (round 111 I40, English only).
Script: static/t/life-cert.js, after eq-common.js (dates). Tests: tests/life_cert.json. CSS prefix: lc-.
senior-doorstep-banking covers bank visits at home and the bank's duty; this page is about the certificate and its date.

Read on www.pib.gov.in on 28 December 2026:
  2330828 (PIB Ranchi, 31 October 2026): "pensioners are required to submit their Life Certificates every year in November. Pensioners aged 80 years and above
    have the special facility of submitting their Life Certificates in October itself"; face authentication on "any Android smartphone".
  2247920 (1 April 2026): "Pensioners above 80 years can submit their DLCs in the month of October also"; banks must see that certificates "are obtained for
    continuity of pension"; "provision is made for doorstep service to aged/sick/ incapacitated/ Divyang pensioners also".
  2330361 (30 October 2026): campaign 1 to 30 November 2026; "Android as well as iOS".
  1673168 (EPFO, 16 November 2020): "EPS pensioners can now submit DLC at any time during the year"; "valid for one year from date of submission of DLC";
    regional and district offices, bank, post office, CSC, UMANG app. Nothing newer found that changes it; 2023558 (8 June 2024): "every year for
    continuation of the pension"; the two apps, "Aadhaar Face RD" and "Jeevan Pramaan"; the phone is checked through the Aadhaar-linked mobile number.
  2329626 (Goa, 28 October 2026): doorstep by postman "₹70, inclusive of GST, per successfully generated certificate. No additional doorstep delivery charge";
    Post Info app; SMS confirmation. 2334451 (9 November 2026): ₹70; "generally required ... every year in November or December at the treasury, bank or
    concerned department"; the certificate can be downloaded the following day.
  2039667 (July 2024 campaign): a family pension "stopped due to non-submission of DLC" was resumed "with payment of arrears amounting to Rs. 4.16 lakh after 8 months".
Read on www.rbi.org.in: Master Circular, Disbursement of Government Pension by Agency Banks, 1 April 2025 (Id=12811, the newest in RBI's list), para 13:
  "mandatorily issue duly signed acknowledgements"; "may provide digital acknowledgments"; para 18: 8 per cent a year for the bank's delay in crediting pension or
  arrears; paras 16, 17: nodal officers and a pension phone line. Scam advice: RBI press release of 2 February 2024 (prid=57244).
NOT found: the day a pension stops, a rule that arrears are always paid, dates for state, defence (SPARSH) or other pensions, any official note on fake
life-certificate calls. The page says so."""

SLUG = "life-certificate-due-checker"
VERIFIED = "2026-12-28"

# start/start80/end: months for central pensioners. valid: months an EPS certificate lasts. fee: the postman's charge, with GST. early: days before the window in which we say "ask".
RULE = dict(start=11, start80=10, end=11, valid=12, soon=30, early=61, fee=70)

P = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
SRC = [("Press Information Bureau: life certificates every November, from October at 80, 31 October 2026", P + "2330828"),
       ("Press Information Bureau: reply in Parliament on digital life certificates, 1 April 2026", P + "2247920"),
       ("Press Information Bureau: EPS pensioners can submit at any time, valid for one year, 16 November 2020", P + "1673168"),
       ("Press Information Bureau: face authentication for EPS pensioners, 8 June 2024", P + "2023558"),
       ("Press Information Bureau, Goa: post office and doorstep service for ₹70, 28 October 2026", P + "2329626"),
       ("Press Information Bureau: family pension restarted with arrears, special campaign 2024", P + "2039667"),
       ("Reserve Bank of India: Master Circular on Disbursement of Government Pension by Agency Banks, 1 April 2025, paragraphs 13 and 16 to 18",
        "https://www.rbi.org.in/Scripts/BS_ViewMasterCirculars.aspx?Id=12811&Mode=0"),
       ("Reserve Bank of India: caution against frauds in the name of KYC updation, 2 February 2024", "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=57244")]

CSS = (".lc-w{border:2px solid var(--red);padding:12px 14px;margin:0 0 16px;color:var(--ink)}.lc-w p{margin:0}.lc-w p+p{margin-top:8px}"
       ".lc-m{width:100%;font:inherit;min-height:16em}.lc-l{margin:6px 0 0;padding-inline-start:20px}.lc-l li{margin:4px 0}"
       ".tt.lc-t th,.tt.lc-t td{text-align:start;white-space:normal}")

WARN = ('<div class="lc-w"><p><b>Got a call saying “update your life certificate or your pension will stop”? Hang up.</b></p>'
        "<p>Do not tap a link, install an app or read out an OTP. Call your bank or pension office on a number you already have.</p>"
        '<p>Already shared something? Call your bank and <a href="tel:1930">1930</a> now.</p>'
        "<p>This page never asks for a pension, Aadhaar, phone or account number.</p></div>")

MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def tools(ui):
    fs, sel, seg, t, R = ui.fs, ui.sel, ui.seg, ui.tool, RULE
    form = (WARN + fs("The pension",
            sel("kind", "Who pays the pension?", [("cen", "Central government (civil or railway)"), ("eps", "EPFO (EPS, private job pension)"), ("state", "State government"),
                                                  ("def", "Defence"), ("oth", "Another office, or not sure")], "Family pension too")
            + seg("a80", "Is the pensioner 80 or older?", [("no", "No"), ("yes", "Yes")])
            + ui.date("last", "Date of the last life certificate", "On the receipt or SMS. A close guess is fine")
            + sel("om", "Month your office asks for it", [("0", "Not told, or central or EPFO pension")] + [(str(i + 1), m) for i, m in enumerate(MON)], "For state, defence and other pensions")
            + sel("how", "What is easiest for them?", [("ph", "At home, with a smartphone"), ("out", "Going to a bank or post office"), ("bed", "Someone must come home")])
            + seg("stop", "Has the pension stopped?", [("no", "No"), ("yes", "Yes")])))
    return [dict(
        slug=SLUG, group="money", also=["family"], order=54, who=["senior"],
        name="Life certificate: when is it due?",
        title="Life certificate for pensioners: when is it due?",
        blurb="See when a pensioner’s life certificate is due, the easiest way to give it, and what to do if the pension has stopped.",
        desc="Is a pensioner’s life certificate due? See the dates by pension type and age, how to give it from home, and what to do if the pension stopped.",
        keywords=["life certificate for pensioners online", "jeevan pramaan", "digital life certificate", "life certificate last date", "life certificate due date", "jeevan praman patra",
                  "eps pension life certificate", "pension stopped life certificate", "life certificate above 80", "life certificate at home", "jeevit praman patra", "life certificate scam"],
        h1="When is the life certificate due?",
        lede="A life certificate tells the pension office that the pensioner is alive. It must be given again every year. Enter the type of pension and the date of the last one. "
             "You see when the next is due, the easiest way, and a note for the family.",
        form=form, script="t/life-cert.js", scripts=("t/eq-common.js",), css=CSS, data=R, layout="stack",
        example={"kind": "cen", "a80": "no", "last": "2025-11-12", "om": "0", "how": "bed", "stop": "no"},
        empty="Enter the date of the last life certificate.", out_title="The next life certificate",
        next=[("senior-doorstep-banking", "Can’t go to the bank? Ask for services at home", "en"),
              ("tax-message-scam-checker", "Got a suspicious call or message? Check it", "en"),
              ("bank-complaint-escalation", "Bank not restarting the pension? Your next step", "en"),
              ("parents-tax-concierge", "Handle a parent’s taxes", "en"),
              ("family-emergency-tax-file", "Keep the family’s papers in one file", "en")],
        assume="Central government and EPFO dates are from official notes read on 28 December 2026. For other pensions this page uses the month you pick. Your pension office has the last word.",
        small="Information, not advice. Not connected with any pension office, EPFO, bank or Jeevan Pramaan. This page cannot see or send a life certificate.",
        sections=[
            ("When it is due", ui.table(["Pension", "When to give it"], [
                ["Central government, under 80", "1 to 30 November each year"],
                ["Central government, 80 or older", "1 October to 30 November each year"],
                ["EPFO (EPS)", "Any day of the year. It is good for one year from the day you give it"],
                ["State, defence and others", "Ask the pension office. Many ask in November or December, but we could not confirm each one"]], "lc-t")),
            ("A worked example", "<p>Gopal is 74 and gets a central government pension. He last gave his certificate on 12 November 2025.</p>" + ui.bullets([
                "His next one was due from 1 to 30 November 2026.",
                "On 28 December 2026 it is late. He should give it now, not wait for next November.",
                f"He can’t walk far, so a postman comes home. The charge is ₹{R['fee']}.",
                "He keeps the SMS. The next one is due in November 2027."])
             + "<p>His sister Leela gets an EPS pension. She gave hers on 5 March 2026. It is good up to 4 March 2027, so November does not matter to her.</p>"),
            ("Ways to give it", ui.table(["Way", "What happens"], [
                ["On a smartphone at home", "Install “Jeevan Pramaan” and “Aadhaar Face RD” from the phone’s own app store. The phone’s camera checks the face. An OTP may come to the phone: type it yourself, never read it to a caller"],
                ["Postman at home", f"Ask the post office, or use its Post Info app. ₹{R['fee']} with GST for each certificate that goes through. Nothing extra for coming home"],
                ["Post office", "Done with a fingerprint or face check"],
                ["Bank branch", "Sign the form there, or do the digital one. The bank must give a signed receipt"],
                ["Common Service Centre", "Listed by EPFO for its pensioners. Ask the charge first"]], "lc-t")
             + "<p>Keep these ready: the Aadhaar card, the phone linked to it, the pension order number and the bank passbook. Show them only to the person doing the certificate.</p>"),
            ("Pension stopped? Restart it", ui.steps([
                ("Give the certificate today", "Any way in the table above. Do not wait for November."),
                ("Keep the proof", "The SMS, or the bank’s signed receipt. RBI tells banks to give one."),
                ("Tell the bank or pension office in writing", "Ask it to restart the pension and pay the months held back. Use the letter this page makes."),
                ("Follow up", "RBI asks each bank to keep an officer and a phone line for pension complaints. For EPS, ask the EPFO office.")])
             + "<p>In one case the government reported in 2024, a family pension stopped for want of a certificate. It restarted after 8 months, with ₹4.16 lakh of arrears. "
             "We found no rule that promises this every time.</p>"),
            ("Fake calls about life certificates", ui.bullets([
                "The caller says the pension will stop today. That is meant to scare you.",
                "Never share an OTP, PIN or password. Never let a caller see your phone’s screen.",
                "Do not tap a link or install a file sent on WhatsApp or SMS.",
                "Nobody needs a “fee” sent by UPI to keep a pension going. The postman’s charge is paid when he comes.",
                f"Not sure? {t('tax-message-scam-checker', 'Check the message here')}."])),
            ("Questions", ui.faq([
                ("What stops if I miss it?", "The pension can stop until the certificate comes in. We found no official note that gives the exact day it stops."),
                ("Does it have to be digital?", "No official note we read says a central government pensioner must use the digital way. For EPS, a 2017 note allowed paper only for a genuine reason. Ask your bank."),
                ("I turn 80 this year. Can I use October?", "The October start is for people who are 80 or older. If you turn 80 in October or November, ask the bank, or wait for November."),
                ("I gave mine in September. Does it count for November?", "For a central government pension, ask the bank. The rule names November, or October from age 80. For EPS it counts for one year."),
                ("I started my EPS pension this year. Do I need one?", "In 2020 EPFO said new pensioners need not give one in their first year. Ask EPFO if that still holds."),
                ("Will I get interest if the pension comes late?", "RBI tells banks to pay 8% a year when the bank itself is late in crediting a government pension or arrears. That is about the bank’s delay, not months missed because no certificate was given."),
                ("Can my son do it for me?", "He can help with the phone, but the check is of your own face, eyes or fingerprint."),
                ("Is anything I type sent?", "No. The dates and the notes are made in your browser."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
