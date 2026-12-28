"""Engagement features: the tax health (share) card, the rent receipt generator and the privacy page.

The share card itself (TB.card) lives in static/site.js, the privacy line in site.js and the footer, and saved scenarios in
static/t/my-core.js and my-page.js. Scripts: static/t/eg-*.js."""

VERIFIED = "2026-12-10"

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]

RULES = ("Income-tax Rules, 2026: Notification No. 22/2026, G.S.R. 198(E), 20 March 2026 (rule 205: Form 124, landlord details)",
         "https://www.incometaxindia.gov.in/w/notification-no.-22/2026-f.-no.-370142/41/2025-tpl-/-g.s.r.-198-e-")
EFILE = ("e-Filing portal: help for salaried individuals (HRA and landlord details)",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")
STAMP = ("Indian Stamp Act, 1899 on India Code (receipts; state rules differ)", "https://www.indiacode.nic.in/")

# Receipts print on their own: everything else on the page is hidden by this print CSS (the page gets body.eg-rent).
RENT_CSS = ("@media print{@page{size:A4;margin:12mm}"
            "body.eg-rent header,body.eg-rent .bar,body.eg-rent .out{break-inside:auto!important}body.eg-rent header,body.eg-rent .crumb,body.eg-rent h1,body.eg-rent .lede,body.eg-rent .tfav,body.eg-rent #tf,"
            "body.eg-rent .out>h2,body.eg-rent #tv,body.eg-rent #tsub,body.eg-rent #trows,body.eg-rent #tcmp,body.eg-rent #ttable,"
            "body.eg-rent #thint,body.eg-rent #tworkw,body.eg-rent #tnotes,body.eg-rent .out>.small,body.eg-rent .tprose,"
            "body.eg-rent .trel,body.eg-rent .tnear,body.eg-rent .tsrc,body.eg-rent .tb-priv{display:none!important}body.eg-rent .bar,body.eg-rent .band{display:none!important}"
            "body.eg-rent .calc{display:block}body.eg-rent .out,body.eg-rent .plate{border:0;padding:0;background:none;box-shadow:none}"
            "body.eg-rent .eg-rc{border:1px solid #000;margin:0 0 8mm}body.eg-rent .eg-warnbar{border-color:#000}}")


def _months(first="2025-04", last="2027-03"):
    out, y, m = [], int(first[:4]), int(first[5:])
    while f"{y}-{m:02d}" <= last:
        out.append((f"{y}-{m:02d}", f"{MONTHS[m - 1]} {y}"))
        m += 1
        if m > 12:
            m, y = 1, y + 1
    return out


def _quiet(html, *ids, save=True):
    """Keep these text fields out of share links (and, with save=True, out of what is saved in this browser)."""
    for i in ids:
        html = html.replace(f'id="{i}"', f'id="{i}" data-noshare' + (" data-nosave" if save else ""), 1)
    return html


def tools(ui):
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    health = dict(
        slug="tax-health-card",
        group="tax",
        order=62,
        name="Tax health card",
        blurb="Pick a few facts and make a picture card to share: what you saved, your regime, the habits you keep.",
        keywords=["share card", "whatsapp", "linkedin", "instagram", "tax saved", "image", "png", "social"],
        h1="Tax health card",
        lede="Make a picture to share with friends or colleagues. You choose what goes on it: a saving, your regime and "
             "a few good habits. Salary is never on the card, and nothing is uploaded.",
        form=ui.fs("What goes on the card",
                   fld("saving", "Tax you saved this year", "For example, what the old vs new regime calculator showed",
                       "42,500")
                   + seg("regime", "Regime you file in", [("", "Not shown"), ("new", "New"), ("old", "Old")])
                   + fld("pct", "Share of the ₹1.5 lakh section 80C (now 123) limit you use", "A percentage from 0 to 100", "60",
                         dec=True)
                   + chk("ontime", "I filed my return on time")
                   + chk("ais", "I checked my AIS and Form 26AS before filing")
                   + chk("d80", "I claim health insurance under 80D (now section 126)")),
        script="t/eg-health.js",
        example={"saving": "42500", "regime": "new", "pct": "60", "ontime": "1", "ais": "1"},
        out_title="Your card",
        empty="Enter a saving, or pick a regime or a habit, to make a card.",
        small="The card is drawn in your browser. Nothing is uploaded.",
        sections=[
            ("How the card is made", ui.bullets([
                "<b>Only what you choose.</b> The card shows the words you see in the preview and the TaxBachat name "
                "and web address. There is no field for salary or income, so none can appear.",
                "<b>Square or wide.</b> Square (1080 × 1080) suits WhatsApp and Instagram; wide (1200 × 630) suits "
                "LinkedIn and X.",
                "<b>Share or save.</b> On a phone, Share opens the share sheet with the picture. On a computer it "
                "downloads a PNG. The buttons under it copy ready-made text for WhatsApp, LinkedIn and X.",
                f"Work out a real saving first with the {ui.tool('old-vs-new', 'old vs new regime calculator')} or the "
                f"{ui.tool('salary-simulator', 'salary tax-saving simulator')}: each has a “Make a share card” button.",
            ])),
            ("Questions", ui.faq([
                ("Is it safe to share?", "The card holds only the figures you picked, such as a saving of ₹42,500. "
                 "Think about whether you want your colleagues to know that. Leave the saving blank to share only habits."),
                ("Why is there no salary?", "A saving is enough to make the point, and a salary is private."),
            ])),
        ],
        sources=[("Income-tax Act, 2025 on India Code (sections named on the card)", "https://www.indiacode.nic.in/")],
        verified=VERIFIED,
        assume="The card says what you type; it does not check your figures.",
    )

    form = (
        ui.fs("The people and the place",
              fld("tenant", "Your name (tenant)", "As on your rent agreement", "Asha Rao", kind="text")
              + fld("landlord", "Landlord’s name", "The person who owns the home", "Ravi Kumar", kind="text")
              + fld("pan", "Landlord’s PAN", "Needed once your rent is over ₹1 lakh a year: your employer asks for it with "
                    "your HRA claim (Form 124, rule 205)", "ABCDE1234F", kind="text")
              + fld("addr", "Property address", "As on the rent agreement", "Flat 4B, Lake View, Powai, Mumbai", kind="text"))
        + ui.fs("The rent",
                fld("rent", "Monthly rent", "What you pay each month", "25,000")
                + sel("from", "First month", _months(), pick="2026-04")
                + sel("to", "Last month", _months(), pick="2027-03", small="Up to 12 months")
                + sel("mode", "How you pay", [("bank", "Bank transfer"), ("upi", "UPI"), ("cheque", "Cheque"), ("cash", "Cash")],
                      pick="bank")
                + seg("style", "One receipt for each", [("month", "Month"), ("quarter", "Quarter (3 months)")])
                + seg("when", "Date on the receipt", [("end", "Last day of the month"), ("start", "First day of the month")]))
    )
    form = _quiet(form, "tenant", "landlord", "addr", save=False)
    form = _quiet(form, "pan")
    rent = dict(
        slug="rent-receipt-generator",
        group="salary",
        order=45,
        name="Rent receipt generator",
        blurb="Print rent receipts for your HRA claim: one a month or a quarter, with a signature line and stamp box.",
        keywords=["rent receipt", "hra", "landlord pan", "revenue stamp", "rent slip", "pdf"],
        h1="Rent receipt generator",
        lede="Fill in who pays whom and how much, and get print-ready receipts for each month or quarter. Print them, "
             "get the landlord to sign each one, and keep them with your rent agreement.",
        form=form,
        script="t/eg-rent.js",
        example={"tenant": "Asha Rao", "landlord": "Ravi Kumar", "pan": "ABCDE1234F", "addr": "Flat 4B, Lake View, Powai, Mumbai",
                 "rent": "25000", "from": "2026-04", "to": "2027-03"},
        out_title="Your receipts",
        empty="Fill in the names, the address and the rent to see your receipts.",
        small="Names, address and PAN are not saved or sent anywhere: they stay in this form. Use only for rent you "
              "actually paid.",
        css=RENT_CSS,
        sections=[
            ("Use these only for rent you actually paid", f"<p><b>The landlord must sign each receipt.</b> A receipt for "
             f"rent you did not pay, or for more than you paid, is a false document, and a false HRA claim can bring tax, "
             f"interest and a penalty. If you pay by bank transfer or UPI, your statement is the stronger proof: keep it "
             f"with the receipts. Use the {ui.tool('hra-calculator', 'HRA calculator')} to see what you may claim.</p>"),
            ("The rules in short", ui.bullets([
                "<b>Landlord’s PAN.</b> If the rent you pay in the year is over ₹1 lakh, you give your employer the "
                "landlord’s name, address and PAN (Form 124, which replaced Form 12BB; rule 205 of the Income-tax Rules, "
                "2026). This page asks for the PAN once the rent for the months you pick passes ₹1 lakh. If the "
                "landlord has no PAN, employers usually ask for a written declaration saying so: ask your payroll team.",
                "<b>HRA is an old-regime claim.</b> The new regime has no HRA exemption, so receipts matter if you "
                "choose the old regime. See the " + ui.tool("old-vs-new", "old vs new regime calculator") + ".",
                "<b>Revenue stamp.</b> A receipt for cash above ₹5,000 commonly needs a ₹1 revenue stamp under the Indian "
                "Stamp Act, 1899. State rules and exemptions differ, and receipts for rent paid by bank transfer, UPI or "
                "cheque are commonly not stamped. This is not confirmed for every state: check yours before relying on it.",
                "<b>Monthly or quarterly.</b> Employers accept either, as long as the receipts cover the rent you paid. "
                "Monthly receipts match monthly payments most closely.",
            ])),
            ("Questions", ui.faq([
                ("Do I need receipts if I pay by bank transfer?", "Many employers ask for them anyway at the end of the "
                 "year. Your bank statement shows the payment; the receipt shows what it was for."),
                ("Can I print on my phone?", "Yes: choose “Print or save as PDF”, then pick “Save as PDF” in the print "
                 "window. Each receipt stays on one A4 page."),
            ])),
        ],
        sources=[RULES, EFILE, STAMP],
        verified=VERIFIED,
        assume="Needs the landlord’s signature on each receipt. Rent for up to 12 months in one set.",
        who=["salaried", "tenant"],
    )
    return [health, rent]


def pages(ui):
    li = ui.bullets
    body = (
        f'<article class="bp prose">{ui.crumb((None, "Privacy"))}<h1>Privacy</h1>'
        '<p class="lede">What TaxBachat does with what you type: nothing leaves your browser, and there is no account.</p>'
        "<section><h2>The short version</h2>" + li([
            "<b>No accounts, no sign-up.</b> There is nothing to log in to.",
            "<b>Calculators run in your browser.</b> The numbers you type are worked out by scripts on the page. They "
            "are not sent to a server, ours or anyone else’s.",
            "<b>No analytics, no advertising, no tracking cookies.</b> The site sets no cookies. It loads no scripts, "
            "fonts, images or frames from other sites: its own scripts, the PDF reader and the Barlow fonts are all "
            "served from the same address.",
        ]) + "</section>"
        "<section><h2>What is kept in your browser</h2><p>Some pages remember your work so it is there next time. "
        "This is stored in your browser’s local storage, on this device only:</p>" + li([
            "your last numbers in each calculator, and your profile (age, city, salary and so on) if you press “Save "
            "to my profile”;",
            "saved scenarios, your favourite calculators, your saved tax breaks and the savings tracker on the "
            f"{ui.tool('my', 'My TaxBachat')} page;",
            "choices such as the dark theme and the tax year;",
            "ticks on checklists and guides.",
        ]) + "<p>Your landlord’s PAN and names on the rent receipt page are not saved at all.</p>"
        "<p>The Ask page keeps the conversation in session storage, which the browser clears when you close the tab.</p>"
        "</section>"
        "<section><h2>How to clear it</h2>" + li([
            f"On the {ui.tool('my', 'My TaxBachat')} page you can delete each saved calculation, scenario, profile and "
            "tracker entry, or download a backup first.",
            "Or clear this site’s data in your browser: in Chrome, Settings, Privacy, Site settings, then delete the data "
            "for this site; in Safari, Settings, Safari, Advanced, Website Data; in Firefox, Settings, Privacy, Manage Data.",
            "Private or incognito windows forget everything when you close them.",
        ]) + "<p>Anyone who can use this device and browser profile can see what is stored. Do not use saved "
        "calculations on a shared computer.</p></section>"
        "<section><h2>Files you pick</h2><p>A PDF or CSV you choose (for example a Form 16, a payslip or a statement) is read "
        "in your browser by a PDF reader that is part of the site. The file is not uploaded. The salary slip decoder can also read "
        "a photo or scanned PDF (OCR), but only if you turn that on: it then loads a text-recognition engine (Tesseract.js) "
        "and its English data from this site's own files, about 7 MB, and reads the picture in your browser. "
        "The picture is not uploaded.</p></section>"
        "<section><h2>What still leaves your device</h2>" + li([
            "<b>Page requests.</b> The site is hosted on GitHub Pages. Like any web host, GitHub sees that a page was "
            "requested, with the address of the device and the browser name, and may keep ordinary server logs. "
            "TaxBachat does not receive or read these logs and does not add anything to them.",
            "<b>Links you press.</b> Buttons such as “Share on WhatsApp”, “Open in Claude”, “Open in ChatGPT” and "
            "“Report a mistake” open another site in a new tab. What you send there is what is in the link: for "
            "example the question, or a link back to the calculator with your numbers in it. That site’s own privacy "
            "rules apply from then on.",
            "<b>Shared links.</b> “Copy link” puts your numbers into the web address so the person you send it to sees "
            "the same result. Text fields such as names and PAN are left out. Anyone who gets the link can read those numbers. "
            "They sit after a # in the address, a part your browser does not send to the web host. Links copied before "
            "29 December 2026 do not have the #, so opening one of those does send its numbers to the host.",
            "<b>The microphone on the Ask page.</b> It is off until you press it. Voice typing is done by your "
            "browser, and some browsers send the audio to their maker’s speech service. That is the browser’s "
            "feature, not TaxBachat’s.",
        ]) + "</section>"
        "<section><h2>Offline copy</h2><p>Your browser can keep a copy of the pages you open and of the scripts and styles they use, "
        f'so they open again without a network (see {ui.tool("offline", "working offline")}). This copy is stored on your device by your '
        "browser, like any cached page. It is never sent anywhere, and it contains pages of this site, not what you typed. "
        "Clear this site’s data in your browser (see above) to remove it.</p></section>"
        "<section><h2>Share cards</h2><p>The picture on the share card is drawn in your browser from the words in the "
        "preview. It is never uploaded; it goes only where you send it. Only a saving and a regime, which you choose, "
        "are put on it. Salary is never on a card.</p></section>"
        "<section><h2>Questions or a mistake</h2><p>This page describes the site as built. If you find something that "
        f'contradicts it, <a href="https://github.com/manishpolidas/manishpolidas.github.io/issues/new" '
        'rel="noopener">tell us on GitHub</a>. Information, not advice. See also <a href="' + ui.BASE + 'about/">how we '
        "check</a>.</p></section></article>"
    )
    return [dict(rel="privacy/", title="Privacy | TaxBachat",
                 desc="No accounts, no analytics, nothing you type leaves your browser. What TaxBachat keeps on your device and how to clear it.",
                 body=body)]
