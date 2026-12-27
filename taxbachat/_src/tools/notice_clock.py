"""Notice served date and reply clock (round 80, English only): when does a notice count as served, and by when is the reply due?
Script: static/t/notice-clock.js. Tests: tests/notice_clock.json.

Read on 27 December 2026:
  - Income-tax Act, 2025 (egazette 265620), section 501(1) (page 474): service "may be made by delivering or transmitting a copy thereof, to
    the person therein named— (a) by post or by such courier services as may be approved by the Board; (b) in such manner as provided under
    the Code of Civil Procedure, 1908 ... (c) in the form of any electronic record as provided in Chapter IV of the Information Technology
    Act, 2000; or (d) by any other means of transmission of documents, as may be prescribed". It fixes no day on which service happens.
  - Section 523 (page 486): who "has appeared in any proceeding or co-operated in any inquiry" can't later object that a notice was not
    served, not in time or served improperly, unless the objection was raised "before the completion of such assessment or reassessment".
  - Periods: section 270(2)(b) (page 304) "within thirty days of the issue of such communication"; section 263(7)(a) (page 294) "within
    fifteen days from the date of such intimation or within a further period as may be allowed"; section 411(1)(a) (page 435) "thirty days
    of the service of the notice".
  - Income-tax Rules, 2026 as first notified: rule 232(2) (addresses and e-mail addresses), rule 233 (name and office of the authority,
    designated e-mail address or website), rule 176(3)(b) (faceless cases: registered account, registered e-mail or mobile app) and
    176(3)(e) (time of receipt "as per provisions of section 13 of the Information Technology Act, 2000").
Not read, hedged on the page: section 13 of the Information Technology Act, 2000 (receipt when the record enters the addressee's system);
the General Clauses Act, 1897 (post; leaving out the first day; a last day that is a holiday); service rules under the 1961 Act."""

SLUG = "notice-served-date-and-reply-clock"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 263(7) (Gazette page 294), section 270(2) (page 304), section 411(1) (page 435), section 501 "
       "(page 474), section 523 (page 486)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rule 176(3), delivery in faceless cases; rule 232, addresses; rule 233, genuine notices",
         "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")

CSS = ".nc-l{margin:6px 0 0;padding-inline-start:20px}.nc-l li{margin:4px 0}"


def tools(ui):
    fs, seg, fld, sel, date = ui.fs, ui.seg, ui.fld, ui.sel, ui.date
    y0 = int(ui.TAX_YEAR[:4])
    form = (fs("The notice",
               sel("mode", "How did it come?", [("portal", "On the e-filing portal"), ("email", "By e-mail"), ("app", "On the mobile app"),
                                                ("post", "By post or courier"), ("hand", "Handed to me"), ("fixed", "Fixed to my door or premises")])
               + date("nd", "Date printed on the notice")
               + date("sd", "Date it was sent", "Portal: the date it appeared there. Post: the date of posting")
               + date("rd", "Date you got it or first opened it", "Post: the delivery date")
               + seg("adr", "Did it go to your own address, e-mail or account?", [("yes", "Yes"), ("no", "No, an old or wrong one"), ("ns", "Not sure")]))
            + fs("The time to reply",
                 sel("pk", "What does the notice say?", [("days", "A number of days"), ("months", "A number of months"), ("date", "A fixed date"),
                                                         ("none", "Nothing about time")])
                 + fld("per", "How many days or months", "Skip this for a fixed date")
                 + seg("frm", "Counted from", [("svc", "When it reached you"), ("nd", "Date on the notice")], "Read the exact words of the notice")
                 + date("ld", "The fixed date", "Only if the notice names one")))
    return [dict(
        slug=SLUG, group="filing", order=45, rbar=True, who=["salaried", "biz", "inv", "senior"],
        name="Notice served date and reply date",
        title="When is a tax notice served? Reply date",
        blurb="Got a notice by e-mail, portal or post? See the date it likely counts as served, and the last date to reply.",
        keywords=["notice served date", "is email notice valid", "portal notice not seen", "deemed service", "service of notice", "reply date",
                  "section 501", "section 282", "rule 127", "rule 232", "notice sent to old address", "15 days from receipt", "notice not received"],
        h1="When was the notice served, and when is the reply due?",
        desc="Notice by e-mail, portal or post? See the date it likely counts as served under the 2025 Act, the last date to reply, and add it to your calendar.",
        lede="A tax notice can reach you without paper: on the portal, by e-mail or in the app. Enter the dates to see when it likely "
             "counts as served, the last date to reply and a safer date to aim for. Nothing leaves your browser.",
        form=form, script="t/notice-clock.js", scripts=["t/eq-common.js"], css=CSS,
        example={"mode": "email", "nd": f"{y0 + 1}-08-02", "sd": f"{y0 + 1}-08-03", "rd": f"{y0 + 1}-08-12", "adr": "yes", "pk": "days", "per": "15", "frm": "svc"},
        empty="Enter the date the notice was sent or reached you.",
        out_title="Your reply clock",
        next=[("scrutiny-notice-first-response", "Scrutiny or inquiry notice? Papers and a draft reply", "en"),
              ("reopening-show-cause-reply", "Show-cause before reopening a year? Check it and draft a reply", "en"),  # round-81 reopening-show-cause-reply
              ("authorised-representative-chooser", "Cannot attend? Who may go for you", "en"),  # round-81 authorised-representative-chooser
              ("notice-explainer", "What the notice means"),
              ("tax-message-scam-checker", "Not sure it is genuine? Check the message", "en"),
              ("survey-at-business-premises-guide", "Officers at your shop or office? What the Act says", "en"),  # round-81 survey-at-business-premises-guide
              ("tax-time-limits-checker", "Was the notice itself in time?")],
        assume="Leaves out the first day and counts every day after it, weekends and holidays included.",
        small="Information, not advice. The Act does not name the exact day of service, so treat the result as a working date. Not the Income Tax Department.",
        sections=[
            ("When a notice counts as served", ui.table(["How it came", "Date used here", "Why"], [
                ["Portal, e-mail or app", "The day it was sent or appeared", "Electronic service is allowed (section 501, old 282). Opening it later should not move the date"],
                ["Post or courier", "The day it was delivered", "Keep the envelope and the tracking page"],
                ["Handed over", "The day you got it", "The date you signed for it"],
                ["Fixed to the premises", "The day it was fixed", "A court-style method. Ask a chartered accountant if it was done properly"],
            ]) + "<p>For electronic notices, the rule on faceless cases points to section 13 of the Information Technology Act, 2000. As we "
                 "understand it, a message is received when it enters your account or mailbox. We have not checked the text of that Act.</p>"),
            ("Common reply periods", ui.table(["Notice", "Time", "Counted from"], [
                ["Proposed change to your return (section 270(2), old 143(1)(a))", "30 days", "The day it was issued, not the day you saw it"],
                ["Defective return (section 263(7), old 139(9))", "15 days, or longer if allowed", "The date of the intimation"],
                ["Notice of demand (section 411(1), old 220)", "30 days, or less if the notice says so", "The day it was served"],
                ["Inquiry or scrutiny", "The date in the notice", "No counting needed"],
            ])),
            ("It went to the wrong address", ui.bullets([
                "Rule 232 lists many places the tax office may use: your PAN record, your last return, your portal profile and others. An old e-mail in one of them can still count.",
                "If you have told the tax office in writing to use another postal address, it should use that one.",
                "Say so <b>early and in writing</b>. If you take part and stay silent, the notice is treated as properly served and in time. You must object before the assessment is finished (section 523, old 292BB).",
                "Still reply by the date. An objection does not stop the clock.",
            ])),
            ("Questions", ui.faq([
                ("I never opened the portal. Does the notice still count?", "Most likely yes. In faceless cases, placing it in your registered account is one way to deliver it. Check the portal often after you file."),
                ("The last date is a Sunday. Do I get another day?", "Do not rely on it. The portal works on holidays, so reply before."),
                ("I need more time.", "Ask before the date passes. The portal has an option to seek an adjournment for many notices. Until it is allowed, the old date stands."),
                ("My notice is for 2025-26 or an earlier year.", "It is usually sent under the 1961 Act, which has its own section on service (282). It also allows post and electronic service, but this page has not re-checked its rules."),
            ])),
        ],
        sources=[ACT, RULES], verified=VERIFIED,
    )]
