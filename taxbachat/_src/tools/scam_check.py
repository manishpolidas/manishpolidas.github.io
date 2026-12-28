"""Tax message scam checker: paste an SMS, email or WhatsApp message that claims to be about income tax, and the page
looks for the signs of a scam, offline, in the browser. Nothing is sent anywhere and the message is not saved.
Script: static/t/scam-check.js. Tests: tests/scam_check.json. CSS prefix: sc-. English only (round 66).

What is read, and where:
  - The official hosts below are the sites of the Income Tax Department's e-filing portal (incometax.gov.in and
    eportal.incometax.gov.in, both opened on 26 December 2026), its information site (incometaxindia.gov.in), TRACES
    (tdscpc.gov.in), the PAN and TIN services run by Protean (formerly NSDL e-Gov) and UTIITSL, and the GST portal
    (gst.gov.in). They are the ones we know of, not a complete list.
  - The e-filing portal's home page has the service "Authenticate notice/order issued by ITD" (AUTH below; checked on
    26 December 2026). The steps the department itself gives for phishing were not found on incometax.gov.in when this
    page was written, so the page says so and links the portal.
  - The national cyber crime reporting portal (cybercrime.gov.in) and helpline 1930 are those published by the
    Ministry of Home Affairs; the site could not be opened from here, so the page says they were not re-checked.
  - The signs are common scam patterns, not law: this page never says a message is genuine.
"""
import re

VERIFIED = "2026-12-26"
PORTAL = "https://www.incometax.gov.in/iec/foportal/"
AUTH = "https://eportal.incometax.gov.in/iec/foservices/#/pre-login/authenticate-notice-issued-by-itd"
SRC = [("Income Tax Department e-filing portal: home page, and the service Authenticate notice/order issued by ITD",
        PORTAL)]

# Official sites we know of: (host, what it is). A link counts as official when its host is one of these or ends with
# "." and one of these. Not a complete list.
OFFICIAL = [
    ("incometax.gov.in", "Income Tax Department e-filing portal"),
    ("incometaxindia.gov.in", "Income Tax Department information site"),
    ("tdscpc.gov.in", "TRACES, the TDS and TCS reconciliation site"),
    ("protean-tinpan.com", "Protean (formerly NSDL e-Gov): PAN and TAN services"),
    ("proteantech.in", "Protean (formerly NSDL e-Gov)"),
    ("tin-nsdl.com", "Protean’s older TIN-NSDL address"),
    ("utiitsl.com", "UTIITSL: PAN services"),
    ("gst.gov.in", "GST portal"),
]

# The signs. Each: key, weight, what it means for the reader. The patterns are in the script (SIGNS there).
SIGNS = [
    ("apk", 4, "It asks you to install an app or open an .apk file. The department does not send apps by message."),
    ("otp", 4, "It asks for an OTP, PIN, CVV or password. No genuine notice needs them."),
    ("upi", 4, "It asks you to approve a UPI request, scan a QR code or enter your UPI PIN to receive money. You never "
               "enter a PIN to receive a refund."),
    ("remote", 4, "It asks you to install a screen-sharing app (AnyDesk, TeamViewer and the like)."),
    ("paypriv", 4, "It asks you to pay into a personal account, wallet, gift card or crypto. Tax is paid only through "
                   "e-Pay Tax on the e-filing portal or your bank’s tax payment service."),
    ("fakehost", 4, "A link looks like a tax site but is not one of the official sites."),
    ("trick", 4, "A link hides its real address (an @ in it, an IP address, or an encoded xn-- name)."),
    ("short", 3, "A link uses a link shortener, so you cannot see where it goes."),
    ("bank", 3, "It asks you to update or confirm bank, card or account details through a link or a reply."),
    ("otherlink", 2, "It has a link to a site that is not one of the official sites."),
    ("refund", 2, "It says a refund is approved or waiting and you must click or verify to get it. Refunds go to the "
                  "bank account you pre-validated on the portal; there is nothing to click."),
    ("urgent", 2, "It threatens arrest, a frozen account or a fine within hours, or says to act now."),
    ("ids", 2, "It asks you to send your PAN, Aadhaar or date of birth by reply."),
    ("mobile", 2, "It comes from an ordinary mobile number."),
    ("freemail", 3, "It comes from a free email address (Gmail, Yahoo, Outlook and the like)."),
    ("dear", 1, "It starts with a general greeting such as “Dear customer” instead of your name."),
]

CSS = (".sc-l{margin:8px 0 0;padding-inline-start:20px}.sc-l li{margin:4px 0}"
       ".sc-h{font-family:monospace;overflow-wrap:anywhere}")


def tools(ui):
    fs, sel, tool = ui.fs, ui.sel, ui.tool
    form = (
        fs("The message",
           ui.area("msg", "Paste the message", "Text only. It stays in this browser tab: it is not sent anywhere and not "
                   "saved", "Dear taxpayer, your refund of Rs 15,490 is approved. Verify your account at ...", rows=7)
           + sel("chan", "How did it come?", [("sms", "SMS"), ("email", "Email"), ("wa", "WhatsApp or another chat app"),
                                             ("call", "A phone call (type what they said)")], pick="sms")
           + ui.fld("from", "Who sent it?", "The sender’s number, ID or email address, if you have it", "e.g. +91 98…",
                    kind="text"))
    )
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave", form)
    hosts = ui.table(["Site", "What it is"], [[f'<span class="sc-h">{h}</span>', w] for h, w in OFFICIAL])

    t = dict(
        slug="tax-message-scam-checker", group="filing", also=["money"], order=46,
        name="Tax message scam checker",
        blurb="Paste a “tax refund” or “notice” SMS, email or WhatsApp message to look for the signs of a scam. "
              "Checked in your browser; nothing is sent.",
        keywords=["scam", "fraud", "phishing", "fake sms", "fake email", "refund sms", "income tax refund message",
                  "fake notice", "is this message real", "apk", "otp", "upi fraud", "cyber crime", "1930"],
        h1="Tax message scam checker: is this SMS or email a scam?",
        lede="Got a message saying your income tax refund is approved, your PAN will be blocked, or you must pay today? "
             "Paste it here. The page looks for the signs of a scam: links that are not official sites, requests for OTPs "
             "or bank details, apps to install and threats. It all happens in your browser, offline.",
        desc="Paste a tax refund or notice SMS, email or WhatsApp message and see the scam signs in it: links, OTP, "
             "apps, threats.",
        form=form, script="t/scam-check.js", css=CSS,
        data=dict(official=[h for h, _ in OFFICIAL], signs=[dict(k=k, w=w, say=s) for k, w, s in SIGNS], auth=AUTH,
                  portal=PORTAL),
        example={"msg": "Dear customer, your income tax refund of Rs 15490 has been approved. Update your bank account "
                        "within 24 hours at http://incometax-refund.in/verify or it will be cancelled.",
                 "chan": "sms", "from": "+91 9876543210"},
        empty="Enter or paste the message to check it.",
        out_title="What the message shows",
        assume="Looks for common scam patterns in the words and links you paste. It cannot see where a link really goes, "
               "who really sent the message, or a scam written in a new way, and it does not read Hindi or other "
               "languages well. The list of official sites is the ones we know of, not a complete list.",
        small="Information, not advice. No check of the words can prove a message is genuine: when in doubt, ignore the "
              "link and log in to the e-filing portal yourself by typing its address.",
        sections=[
            ("When in doubt, log in yourself", "<p>Do not tap the link. Type <b>incometax.gov.in</b> into your browser, "
             "log in, and look under Pending Actions and e-Proceedings: a genuine notice, demand or refund issue shows "
             f'there. To check a notice you were sent, use <a href="{AUTH}" rel="noopener">Authenticate notice/order '
             "issued by ITD</a> on the portal with its Document Identification Number (DIN). A notice the portal does "
             "not find is not genuine.</p>"),
            ("What the department does not ask for by message", ui.bullets([
                "Your OTP, PIN, password, CVV or full card number.",
                "Your bank account details through a link or a reply. Refunds go to a bank account you pre-validate on "
                "the e-filing portal yourself.",
                "Payment into a personal bank account, a UPI ID, a wallet, gift cards or crypto. Tax is paid through "
                "e-Pay Tax on the portal (or your bank’s own tax payment service), to a challan you create.",
                "Installing an app or an .apk file, or a screen-sharing app.",
                "Action within hours under threat of arrest. A genuine notice gives a date and shows on the portal.",
            ]) + "<p>These are common patterns of scams, not a list published by the department; the department’s own "
                 "advice is on the e-filing portal.</p>"),
            ("Official sites we know of", hosts + "<p>A link counts as official on this page when its address ends with "
             "one of these (for example eportal.incometax.gov.in). Look at the part just before the first single "
             "slash: <span class=\"sc-h\">incometax.gov.in.refund-check.com</span> is a site called refund-check.com, "
             "not the department’s. Scammers can also fake the sender name of an SMS or email, so an official-looking "
             "sender is not proof.</p>"),
            ("If you clicked, paid or shared something", ui.bullets([
                "Money left your account or a UPI request was approved: call your bank at once (the number on your card "
                "or the bank’s own app) and ask it to block the transaction.",
                "Report it on the national cyber crime reporting portal, "
                '<a href="https://cybercrime.gov.in/" rel="noopener">cybercrime.gov.in</a>, or call the cyber crime '
                "helpline 1930 (as published by the Ministry of Home Affairs; not re-checked here).",
                "You typed your e-filing password into a fake site: log in to the real portal yourself and change it, "
                "and check your registered email and mobile number.",
                "You installed an app from the message: uninstall it, and ask your bank whether to block your cards.",
                f'Tell the department: the <a href="{PORTAL}" rel="noopener">e-filing portal</a> has its contact and '
                "grievance options. We could not find a phishing reporting address on incometax.gov.in to give here.",
            ])),
            ("Questions", ui.faq([
                ("Does a link to incometax.gov.in mean the message is genuine?", "No. Scam messages sometimes include a "
                 "real link next to a fake one, or use a real link to look trustworthy. Log in yourself rather than "
                 "follow any link."),
                ("I got a refund message. How do I know if a refund is really due?", "Log in to the e-filing portal and "
                 "check the status of your return. A refund is paid to your pre-validated bank account without your "
                 f"doing anything else. See the {tool('refund-estimator', 'refund estimator')} for what to expect."),
                ("Is anything I paste here saved or sent?", "No. The page checks the text in your browser and does not "
                 "save it or send it anywhere; closing the tab clears it."),
            ])),
        ],
        next=[("notice-explainer", "Got a real notice? What it means"),
              ("efiling-login-recovery", "Locked out of the tax portal? Ways back in", "en"),  # round-113
              ("failed-transaction-compensation-calculator", "A payment failed but money was cut? When it must come back", "en"),  # round-85 failed-transaction-compensation-calculator
              ("notice-served-date-and-reply-clock", "A real notice? When it counts as served, and the reply date", "en"),  # round-80 notice-served-date-and-reply-clock
              ("online-fraud-money-back-checker", "Money already taken? What the bank may return", "en"),  # round-85 online-fraud-money-back-checker
              ("refund-not-received", "Waiting for a real refund? See if it is late", "en"),  # round-110
              ("tax-notice-risk-checker", "How likely is a tax notice?"),
              ("pan-aadhaar-link-guide", "Is your PAN linked to Aadhaar?")],
        sources=SRC, verified=VERIFIED,
    )
    return [t]
