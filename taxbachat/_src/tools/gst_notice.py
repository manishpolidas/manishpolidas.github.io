"""GST notice explainer for a small trader (round 105 H18, English only): what a notice or order means, the last day to act, the reply
form and what to gather. No GSTIN or notice text is asked for. Script: static/t/gst-notice.js with t/eq-common.js. Tests: tests/gst_notice.json.

Read on 28 December 2026 (PDF pages):
ACT: CGST Act, 2017, India Code text "[As on the 1st November, 2026]": 46 "within fifteen days" (51); 61(3) "within a period of thirty days of
  being informed" (62); 62(1), (2) non-filers, valid return "within [sixty days]", then a further sixty on a late fee (62); 73(8) "within
  thirty days of issue of show cause notice, no penalty", (11), (12) up to 2023-24 (67, 68); 74A(5), (8)(ii) "within sixty days of issue of show
  cause notice, and on doing so, no penalty", (11), (12) from 2024-25 (69 to 71); 75(4) hearing, (5) up to three adjournments (71); 78 "three
  months from the date of service of such order" (73); 107(1), (4), (6) appeal (85); 116 who may appear (95); 169(1)(c), (d) service by
  e-mail and on the common portal (122); 29(2) (41); 50 interest.
RULES: CGST Rules, 2017, CBIC copy up to 24 September 2021: 9(2) REG-03 / REG-04 "seven working days" (11); 21A(2A), (3); 22(1) to (4) REG-17
  "within a period of seven working days from the date of the service", REG-18, returns filed instead, REG-19, REG-20 (23, 24); 68 GSTR-3A; 99
  ASMT-10 "not exceeding thirty days from the date of service", ASMT-11, ASMT-12 (123); 100(1) ASMT-13; 108(1) APL-01; 142(1), (1A), (2), (2A),
  (4) DRC-01, 01A, 03, 06; 142(5) DRC-07 (164, 165). Forms part: DRC-01A gives the pay-by and reply-by dates; ASMT-10 its own date.
Changes read: Notification 26/2022-CT (rule 88C, DRC-01B, "within a period of seven days"; 59(6)(d)); 38/2023-CT (88D, DRC-01C, seven days;
  59(6)(e); 21A(2A) thirty days; 23(1) "ninety days"); 12/2024-CT (142(2A), DRC-01A Part C); 20/2024-CT (142 for section 74A).
Maharashtra GST Rules as on 25 February 2025 (India Code, handle 570520), the state copy of these rules: 9(2), 22(1) seven working days; 21A(2A) thirty
  days; 99 the same text: no later change to those counts by then.
NOT read: notifications in 2021-22 between those, 13/2025-CT and later, and 05/2026-CT of 26 October 2026 (its host is not reachable; a
  search summary says it replaces FORM GST DRC-01 from 1 April 2027). The page says forms may have changed and that the notice's date rules."""

SLUG = "gst-notice-explainer"
VERIFIED = "2026-12-28"

S_ACT = ("Central Goods and Services Tax Act, 2017, on India Code, as on 1 November 2026: sections 29, 46, 61, 62, 73, 74A, 75, 78, 107, 116 and 169",
         "https://indiacode.gov.in/items/1f98f6d0-ec9d-42f0-bd50-dc34d25998e1")
S_RULES = ("Central Goods and Services Tax Rules, 2017, CBIC copy up to 24 September 2021: rules 9, 21A, 22, 68, 99, 100, 108 and 142",
           "https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf")
S_88C = ("CBIC, Notification 26/2022-Central Tax: rule 88C and FORM GST DRC-01B", "https://cbic-gst.gov.in/pdf/central-tax/ct26-2022.pdf")
S_88D = ("GST Council, Notification 38/2023-Central Tax: rule 88D and FORM GST DRC-01C; rules 21A and 23",
         "https://www.gstcouncil.gov.in/sites/default/files/2024-05/gst-ct-38-2023.pdf")
S_MH = ("Maharashtra GST Rules as on 25 February 2025 (India Code): the state’s matching rules 9, 21A, 22 and 99", "https://indiacode.gov.in/handle/123456789/570520")
S_142 = ("GST Council, Notification 20/2024-Central Tax: rule 142 for section 74A", "https://www.gstcouncil.gov.in/sites/default/files/2024-10/ct-20-2024.pdf")

# days / wdays / months: the legal window from the day it was served (None: only the notice gives a date). ca 1: get a professional before replying.
# id, form, plain name, meaning, window, reply form, do, gather, if you do nothing, ca, extra
N = [
    dict(id="3a", form="GSTR-3A", name="You have not filed a GST return", days=15, reply="No reply form: file the missing return",
         means="The system shows a return that was due and not filed.",
         do=["File the missing return, even if you had no sales.", "Pay the tax, interest and late fee with it.", "Already filed? Save the filing receipt and check the period in the notice."],
         get=["Sales and purchase bills for that period", "Bank statement", "The filing receipt, if you did file"],
         risk="The officer can work out your tax by estimate and pass an order (section 62). Your registration can be cancelled if you keep missing returns.", ca=0),
    dict(id="10", form="ASMT-10", name="The officer found a mismatch in your return", days=30, upto=1, reply="ASMT-11",
         means="An officer compared your return with other records and found a difference. It is a question, not a demand yet.",
         do=["Compare each figure in the notice with your return and books.", "Agree? Pay the tax and interest, and say so in ASMT-11.", "Do not agree? Explain each difference in ASMT-11, with papers."],
         get=["The return it names (GSTR-1, GSTR-3B)", "Sales and purchase registers", "GSTR-2B for the period", "E-way bills and credit notes, if they explain the gap"],
         risk="The officer can start an audit, an inspection or a tax demand (section 61).", ca=0),
    dict(id="1b", form="DRC-01B", name="Sales in GSTR-1 are more than in GSTR-3B", days=7, reply="Part B of DRC-01B",
         means="You reported more tax on sales in one return than you paid in the other.",
         do=["Find the bills that explain the gap.", "Tax really short? Pay it with interest through DRC-03, then fill Part B.", "Not short? Give the reason in Part B."],
         get=["GSTR-1 and GSTR-3B for the month", "Credit notes and amended bills", "The DRC-03 payment receipt, if you pay"],
         risk="You may be stopped from filing your next GSTR-1. The unpaid amount can be recovered directly (rule 88C).", ca=0),
    dict(id="1c", form="DRC-01C", name="You claimed more credit than GSTR-2B shows", days=7, reply="Part B of DRC-01C",
         means="The input tax credit in your GSTR-3B is more than your suppliers’ bills support.",
         do=["Match your purchase bills with GSTR-2B.", "Claimed too much? Pay it back with interest through DRC-03, then fill Part B.", "Correct claim? Give the reason in Part B."],
         get=["GSTR-2B and GSTR-3B for the month", "Supplier bills and proof you paid them", "Import papers, if any"],
         risk="You may be stopped from filing your next GSTR-1. A tax demand can follow (rule 88D).", ca=0),
    dict(id="1a", form="DRC-01A", name="A tax amount told to you before a formal notice", reply="Part B of DRC-01A",
         means="The officer thinks you owe this tax and gives you a chance to pay or explain first.",
         do=["Check how the officer reached the figure.", "Agree? Pay by the date in it, through DRC-03. A formal notice may then not come.", "Do not agree, or agree in part? Write why in Part B."],
         get=["The working attached to it", "Returns and books for the period", "Any earlier letters on the same point"],
         risk="A formal show-cause notice is the usual next step.", ca=1),
    dict(id="01", form="DRC-01", name="Show-cause notice: a tax demand is proposed", reply="DRC-06", pay=1,
         means="A formal notice asks why you should not pay the tax, interest and penalty it lists. It is not a final order.",
         do=["Read the full notice attached to the summary, not the summary alone.", "Answer every point in DRC-06, with papers.", "Ask for a hearing in the reply. You must get one if you ask in writing."],
         get=["The full notice and its attachments", "Returns, books and bills for the year", "Earlier replies and payment receipts", "Contracts or bank proof for the points raised"],
         risk="The officer can decide without hearing your side, and pass an order for tax, interest and penalty.", ca=1),
    dict(id="17", form="REG-17", name="Your GST registration may be cancelled", wdays=7, reply="REG-18",
         means="The officer asks why your registration should not be cancelled. It may already be suspended.",
         do=["See the reason given.", "Returns not filed? File them all and pay the tax, interest and late fee. The officer should then drop the case.", "Another reason? Answer it in REG-18.", "Suspended? Do not charge GST on bills until it is lifted."],
         get=["Filing receipts for the returns", "Proof of your place of business, such as a rent agreement and electricity bill", "Recent bills that show you are trading"],
         risk="Your registration can be cancelled, even from a past date. You then cannot charge GST or pass on credit.", ca=1),
    dict(id="31", form="REG-31", name="Your registration is suspended for differences in returns", days=30, reply="Reply on the GST portal, as the notice says",
         means="The system found large differences between your returns and your sales or your suppliers’ bills, or bank details were not given.",
         do=["See which difference it lists.", "Correct the return or add the bank details, and explain.", "Do not charge GST on bills until the suspension is lifted."],
         get=["GSTR-1, GSTR-3B and GSTR-2B for the periods", "Bank account proof", "Bills that explain the gap"],
         risk="Your registration can be cancelled.", ca=1),
    dict(id="03", form="REG-03", name="A question on your new GST application", wdays=7, reply="REG-04",
         means="You applied for registration. The officer wants something cleared up or a missing paper.",
         do=["Answer exactly what is asked, in REG-04.", "Attach a clear copy of each paper."],
         get=["PAN and Aadhaar", "Proof of the business address", "Bank proof", "The owner’s consent letter, if the place is rented or shared"],
         risk="The application can be refused. You would then have to apply again.", ca=0),
    dict(id="13", form="ASMT-13", name="Tax estimated because a return was not filed", days=60, reply="No reply form: file the return", more=60,
         means="You did not file a return after a reminder, so the officer worked out the tax by estimate. This is an order.",
         do=["File the correct return and pay what is due. The order is then treated as withdrawn.", "Interest and late fee still stay."],
         get=["Bills and bank statement for the period", "The reminder (GSTR-3A) and this order"],
         risk="The estimated tax becomes final and can be recovered from you.", ca=1),
    dict(id="07", form="DRC-07", name="An order to pay tax, interest or penalty", months=3, reply="Appeal in APL-01, or pay", appeal=1,
         means="The officer has decided and the amount is now due. This is an order, not a question.",
         do=["Agree? Pay it and keep the receipt.", "Do not agree? Appeal. You must first pay what you accept, and 10% of the tax in dispute.", "Show it to a professional this week."],
         get=["The full order, not only the summary", "The notice and your reply", "Proof of anything already paid"],
         risk="Recovery can start: from your bank account, your customers or your goods. The right to appeal is lost.", ca=1),
    dict(id="19", form="REG-19", name="Your registration has been cancelled", days=90, reply="REG-21, to ask for it back",
         means="An order has cancelled your registration.",
         do=["Want it back? File all pending returns and pay what is due first.", "Then apply in REG-21.", "Closing the business? Ask a professional about the final return and tax on stock."],
         get=["The cancellation order", "Pending returns and payment receipts", "Proof that you are still in business"],
         risk="After 90 days you need an officer’s extension, or an appeal.", ca=1),
]

CSS = ("#trows dd{white-space:normal}#trows{grid-template-columns:minmax(0,1fr) minmax(0,1fr)!important}.gn-k[hidden]{display:none!important}.gn-l{margin:6px 0 0;padding-inline-start:20px}.gn-l li{margin:4px 0}.tt.gn-t th,.tt.gn-t td{text-align:start;white-space:normal}")


def _window(x):
    if x.get("wdays"):
        return f"{x['wdays']} working days"
    if x.get("months"):
        return f"{x['months']} months"
    if x.get("days"):
        return f"{'Date in the notice, up to ' if x.get('upto') else ''}{x['days']} days"
    return "The date in the notice"


def tools(ui):
    fs, sel, seg, date, t = ui.fs, ui.sel, ui.seg, ui.date, ui.tool
    form = (
        fs("The notice", sel("n", "Which one did you get?", [("", "Choose one")] + [(x["id"], f"{x['form']}: {x['name']}") for x in N], "The form number is near the top")
           + date("got", "Date you got it", "The day it came by email or showed on the GST portal, whichever is first")
           + date("by", "Last date written in it", "If it gives one"))
        + '<div class="gn-k" id="gn-pay" hidden>' + fs("For a DRC-01",
           seg("fy", "Which year is it about?", [("new", "2024-25 or later"), ("old", "2023-24 or before")])
           + date("iss", "Date the notice was issued", "Printed on it. The time to pay without a penalty runs from here")) + "</div>"
    )
    return [dict(
        slug=SLUG, group="business", also=["filing"], order=58, who=["biz"],
        name="GST notice explainer",
        blurb="Got a GST notice? Pick its form number to see what it means in plain words, the last day to act, the reply form and what to gather.",
        keywords=["gst notice", "drc-01", "drc 01", "drc-01a", "drc-01b", "drc-01c", "asmt-10", "gstr-3a", "reg-17", "reg-19", "drc-07", "gst show cause notice", "gst notice reply", "gst registration cancel notice",
                  "gst notice time limit", "gst ka notice aaya"],
        h1="GST notice received: what it means and what to do",
        title="GST notice received: DRC-01, ASMT-10, REG-17 explained",
        desc="Got a GST notice such as DRC-01, ASMT-10, GSTR-3A or REG-17? See what it means in plain words, the last day to reply, the reply form and what to gather.",
        lede="Pick the form number printed on the notice. You see what it asks, the last day to act, and what to keep ready. Do not type your GSTIN or paste the notice here.",
        form=form, script="t/gst-notice.js", scripts=["t/eq-common.js"], css=CSS,
        data={"n": [{k: v for k, v in x.items()} for x in N], "pay": {"new": 60, "old": 30}, "late": 1},
        example={"n": "10", "got": "2026-12-14", "by": "2027-01-08"},
        empty="Choose the notice you got.",
        out_title="What the notice means",
        next=[("gst-late-fee-interest-calculator", "Work out the late fee and interest", "en"),
              ("gst-itc-calculator", "Check how much credit you can use"),
              ("gst-due-dates", "Every GST due date this year"),
              ("notice-explainer", "Is it an income-tax notice instead?")],
        assume="Days are counted from the day after you got the notice. Working days leave out Sundays only, to stay on the safe side. The page shows the earlier of the legal date and the date you type.",
        small="Information, not advice. TaxBachat is not connected with the GST department. It cannot see your notice, and the date in the notice is the one to follow.",
        sections=[
            ("A worked example", "<p>Farida runs a cloth shop. On 14 December 2026 she gets an ASMT-10: her sales in two returns do not match. It asks for an answer by 8 January 2027. The law allows "
             "up to 30 days, which would be 13 January. <b>She works to 8 January</b>, the earlier date. She finds a credit note she forgot, and explains it in ASMT-11.</p>"),
            ("GST notices at a glance", ui.table(["Form", "What it says", "Time to act", "How to answer"], [[f"<b>{x['form']}</b>", x["name"], _window(x), x["reply"]] for x in N], "gn-t")
             + "<p>If your notice has another form number, this page does not cover it. Show it to a GST professional.</p>"),
            ("Late, or no reply at all", "<p><b>Both have consequences.</b> The officer can decide on the papers already there. That can mean tax by estimate, a penalty, a cancelled registration or money taken from your bank account. "
             "A short reply on time is better than a perfect one too late.</p>" + ui.bullets([
                "Need more time? Ask in writing before the last day. For a show-cause notice, the officer can move the hearing up to three times for a good reason.",
                "Date already gone? Reply now anyway, and call a professional the same day. The officer does not have to accept it.",
             ])),
            ("When to get a professional", ui.bullets([
                "It is a DRC-01, a DRC-07, or anything about cancelling your registration.",
                "It uses words such as fraud, suppression or wilful. The penalty can then be as much as the tax.",
                "The amount would hurt your business, or you do not understand a point.",
                "You are called to appear in person, or officers visit.",
             ]) + "<p>A chartered accountant, cost accountant, company secretary, advocate or GST practitioner can answer for you if you authorise them (section 116).</p>"),
            ("Is it real?", ui.steps([
                ("Do not click the link in the message", "Open the GST portal yourself, by typing its address, and log in."),
                ("Look for the same notice there", "An email or a notice on the portal both count as delivered in law, so check both."),
                ("Never pay to a person", "GST is paid through your own login, not to a UPI number or an account someone sends you."),
            ])),
            ("Paying a DRC-01 to avoid the penalty", "<p>Where there is no claim of fraud, paying the tax and interest soon after the notice ends the case with no penalty. The time is <b>60 days</b> from issue for 2024-25 and later (section 74A), "
             "and <b>30 days</b> for 2023-24 and before (section 73). It does not work for tax you showed in a return, or collected from customers, and then left unpaid for over 30 days. Pay only if you agree.</p>"),
            ("Questions", ui.faq([
                ("Can I reply without a professional?", "Yes, for a missed return or a small mismatch. Keep it short: point, reason, paper."),
                ("Does a notice mean I cheated?", "No. Many are sent by the system when two returns do not match."),
                ("Can I appeal later than three months?", "The appeal officer can allow one more month if you had a good reason. Do not plan on it."),
                ("How sure are these dates?", "The Act was read as it stood on 1 November 2026. For the rules we read the 2021 official copy, four later changes, and Maharashtra’s matching rules of February 2025. We could not read every change since, including one of October 2026. Form names or steps may have moved, so follow the notice."),
                ("Do state GST notices use the same forms?", "Mostly, since the state laws mirror the central one. This page rests on the central law."),
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device; Start again clears it."),
            ])),
        ],
        sources=[S_ACT, S_RULES, S_88C, S_88D, S_142, S_MH], verified=VERIFIED,
    )]
