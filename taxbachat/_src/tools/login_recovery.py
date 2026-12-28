"""Locked out of the e-filing portal: which official route back in fits what the visitor still has (round 113 I21, English only).
Script: static/t/login-recovery.js. Tests: tests/login_recovery.json. CSS prefix: er-.
The page has NO text box: only lists and tick boxes, so no password, OTP, PAN or Aadhaar number can be typed. Keep it that way (tests/login_recovery.json checks it).

Read on www.incometax.gov.in on 28 December 2026:
  Reset Your Password manual: reset "with e-Filing OTP / Aadhaar OTP / Bank Account EVC / Demat Account EVC / Digital Signature Certificate (DSC) / Net Banking"; what each needs
    (section 2); "OTP will be valid for 15 minutes only", "3 attempts"; password 8 to 14 characters; "If you have enabled only one e-Filing Vault Higher Security option, only that
    particular option / method for resetting password is displayed."; user ID: PAN, or Aadhaar "only if PAN and Aadhaar are linked"; net banking "enabled using e-Filing Vault".
  Reset Your Password FAQ 6 and 7: only the options chosen are shown; "You can get in touch with the helpdesk (1800 103 0025)".
  Higher Security FAQ 6: with no option chosen, "you can reset the password using the default option using e-Filing OTP".
  Login FAQ: "the account will get locked after entering 5 unsuccessful attempts ... “Unlock your account” functionality or it will automatically get unlocked after 30 minutes";
    "It is not required to have the registered mobile number"; "PAN does not exist, please register this PAN"; a deactivated account: "reaching out to the helpdesk".
  Profile manual: contact details are changed after login, with OTPs; the personalised message "is a useful way to check if the website ... is the genuine e-Filing portal".
  Contact us: 1800 103 0025, 1800 419 0025.
Login manual: a second OTP step at login "will be disabled during the initial period"; whether it is on today is NOT confirmed. NOT found: a written way to change the mobile number while
locked out, or a route for a person who has died."""
SLUG = "efiling-login-recovery"
VERIFIED = "2026-12-28"
RULE = dict(help="1800 103 0025", help2="1800 419 0025", tries=5, unlock=30, otp=15, otpTries=3)
H = "https://www.incometax.gov.in/iec/foportal/help/"
SRC = [
    ("e-filing portal help: Reset Your Password user manual", H + "how-to-reset-e-filing-password"),
    ("e-filing portal help: Reset Your Password questions", H + "how-to-reset-e-filing-password-faq"),
    ("e-filing portal help: Login questions", H + "log-in-e-filing-portal-faq"),
    ("e-filing portal help: Higher Security questions", H + "e-filing-vault-higher-security-faq"),
    ("e-filing portal help: My Profile user manual", H + "how-to-use-my-e-filing-profile"),
    ("e-filing portal: contact numbers", "https://www.incometax.gov.in/iec/foportal/contact-us"),
]
CSS = ".er-l{margin:6px 0 0;padding-inline-start:20px}.er-l li{margin:4px 0}"


def tools(ui):
    fs, sel, chk, R = ui.fs, ui.sel, ui.chk, RULE
    form = (fs("What went wrong?",
               sel("prob", "Pick the closest", [("pick", "Choose"), ("forgot", "I forgot the password"), ("locked", "It says the account is locked"), ("oldnum", "My old mobile or email is on the portal"),
                                                ("nouser", "I don’t know my user ID"), ("notreg", "It says my PAN does not exist"), ("link", "I got a message or link about my login")]))
            + fs("What do you still have?",
                 chk("ef", "The mobile and email saved on the portal", "Both of them")
                 + chk("aad", "The mobile linked to my Aadhaar", "And my PAN is linked to Aadhaar"),
                 "Tick what you can use today. Never type a password or OTP on this page: there is no box for one.")
            + ui.opt("Other ways in",
                     chk("bnk", "A bank account I validated on the portal", "With the mobile and email the bank has")
                     + chk("net", "Net banking, with my PAN linked to the account")
                     + chk("dem", "A demat account I validated on the portal")
                     + chk("dsc", "A digital signature token (DSC)")
                     + sel("hs", "Did you turn on “higher security” for password reset?", [("ns", "Not sure"), ("no", "No"), ("yes", "Yes")], "A setting inside your portal profile")))
    return [dict(
        slug=SLUG, group="filing", order=47, who=["salaried", "biz", "senior"],
        name="Income tax login help",
        title="Forgot income tax portal password? Ways back in",
        blurb="Forgot your income tax portal password, or locked out? Tick what you still have and see the official way back in. Asks for no personal details.",
        desc="Forgot your income tax portal password or locked out? Tick what you still have to see the official way back in, and how to spot a fake login link.",
        keywords=["forgot income tax portal password", "income tax login problem", "efiling password reset", "income tax account locked", "reset password without mobile number", "income tax portal old mobile number",
                  "income tax user id forgot", "pan does not exist efiling", "income tax login otp not received", "fake income tax website", "income tax password bhul gaya"],
        h1="Forgot your income tax portal password? Ways back in",
        lede="Tick what you still have, such as your Aadhaar mobile. You see which official way to try first and the steps. "
             "TaxBachat is not the Income Tax Department. You can’t log in here, and this page never asks for your PAN, Aadhaar number, password or OTP.",
        form=form, script="t/login-recovery.js", css=CSS, data=R, layout="stack",
        example={"prob": "forgot", "ef": False, "aad": True},
        empty="Choose what went wrong.", out_title="Your way back in",
        next=[("tax-message-scam-checker", "Got a tax message? Check if it is a scam", "en"),
              ("pan-aadhaar-link-guide", "Is your PAN linked to Aadhaar?"),
              ("itr-e-verification-checker", "Back in? Check your return is verified", "en"),
              ("pan-correction-guide", "Wrong name or birth date on your PAN? Fix it", "en"),
              ("online-fraud-money-back-checker", "Lost money to a fake site? What the bank may return", "en")],
        assume="Follows the portal’s own help pages. Screens can change, and the portal may show you fewer choices than this list.",
        small="Information, not advice. A private site, not linked to the Income Tax Department.",
        sections=[
            ("A worked example", "<p>Ramesh forgot his password. The portal has a mobile number he gave up long ago. His PAN is linked to Aadhaar and he has the Aadhaar mobile.</p>"
             "<p>The OTP to his old number is no use. So he picks “OTP on mobile number registered with Aadhaar” on the Forgot Password page, sets a new password, then puts his new number in My Profile.</p>"),
            ("Spot a fake login page", ui.bullets([
                "Type the address yourself: <b>www.incometax.gov.in</b>. Don’t use a link in an SMS, email, WhatsApp message or advert.",
                "Read the end of the site name. It must end in <b>incometax.gov.in</b> just before the first single slash. “incometax-gov.example” is fake.",
                "The real portal shows the private message you chose when you registered. Wrong or missing? Stop.",
                "Never tell anyone your OTP or password, even a caller who says they are from the department.",
                "Gave them away already? Reset the password now, then check the mobile, email and bank account in your profile."])),
            ("The password rule", f"<p>8 to 14 characters, with a capital letter, a small letter, a number and a sign such as @ or #. An OTP lasts {R['otp']} minutes and you get {R['otpTries']} tries.</p>"),
            ("Once you are in", ui.bullets([
                "Put your own mobile and email in My Profile, not your tax preparer’s.",
                "Validate a bank account. It gives you one more way back in, and refunds need it.",
                "You can turn on higher security. But then only the ways you chose may work for a reset, so pick ones you will keep."])),
            ("Questions", ui.faq([
                ("What is my user ID?", "For a person, it is the PAN. Your Aadhaar number also works if it is linked to your PAN."),
                ("Do I need my old mobile number to log in?", "The portal’s help says no, if you know the password. The number matters when you forget it. The portal may add an OTP step at login, so update it soon."),
                ("How long does a lock last?", f"After {R['tries']} wrong tries the account locks. It opens by itself after {R['unlock']} minutes, or at once with “Unlock your account”."),
                ("My tax preparer has the login. What can I do?", "The account is yours. Reset the password with your Aadhaar mobile, then change the mobile and email in your profile."),
                ("The person has died. Can I use their login?", "Don’t log in as them. The legal heir registers separately. The helpdesk can tell you the papers needed."),
                ("Is anything I tick sent?", "No. It stays in this browser until you press Start again."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
