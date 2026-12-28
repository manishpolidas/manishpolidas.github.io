"""Budget news: is it law yet, and does it touch this year's return? (round 99 G33, English only). Script: static/t/budget-law.js.
Tests: tests/budget_law.json. CSS prefix: bl-.

The page lists no 2027 proposal and gives no rate, so it is right before and after a Budget. Only section "Rates for the next year" changes, by itself,
with the BUDGET block of static/tax.js (MAINTAINING.md, "Budget day").

Read on 28 December 2026:
A. Finance Act, 2026 (No. 4 of 2026), local copy of the enacted text (a reprint; the Gazette PDF, egazette 2026/271439, could not be opened):
  "The following Act of Parliament received the assent of the President on the 30th March, 2026"; "BE it enacted by Parliament";
  1(2) "Save as otherwise provided in this Act,- (a) sections 2 to 129, clause (b) of section 152 and section 156 shall come into force on the 1st day of
  April, 2026; (b) sections 153 to 155 shall come into force on such date as the Central Government may, by notification in the Official Gazette, appoint."
  84(c), section 393(6) of the 2025 Act: "with effect from the 1st April, 2027", a no-TDS declaration may be given to a depository;
  87, section 397(1)(c): "with effect from the 1st October, 2026", no TAN for a resident individual or HUF buying property from a non-resident;
  153 to 155 amend sections 15, 34 and 54 of the CGST Act, 2017. Whether they have been notified was not checked; the page says so.
B. Finance Bill, 2026 (indiabudget.gov.in/doc/Finance_Bill.pdf), Bill No. 3 of 2026, "AS INTRODUCED IN LOK SABHA"; "Budget on the 1st February, 2026"; its clause
  72 (section 393) and 75 (section 397) became sections 84 and 87 of the Act. Declaration: "provisions of sub-clause (a) of clause 136 of this Bill shall
  have immediate effect under the Provisional Collection of Taxes Act, 2023" (customs tariff). Memorandum (doc/memo.pdf): "it is proposed to", "[Clause 72]".
C. Provisional Collection of Taxes Act, 2023 (50 of 2023), India Code: 3 only a Bill for "the imposition or increase of a duty of customs or excise";
  4(1) "shall have the force of law immediately on the expiry of the day on which the Bill containing it is introduced"; 4(2) ends when it comes into operation
  as an enactment, when the Government so directs after a motion passed by Parliament, or "on the expiry of the seventy-fifth day after the day on which
  the Bill containing it was introduced"; 5 refunds."""

import taxjs

SLUG = "budget-proposal-or-law"
VERIFIED = "2026-12-28"
PC = dict(days=75)                                   # Provisional Collection of Taxes Act, 2023, section 4(2)(c)

ACT = ("Finance Act, 2026 (No. 4 of 2026), Gazette of India, 30 March 2026: sections 1(2), 84, 87 and 153 to 155", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
BILL = ("Finance Bill, 2026, as introduced in Lok Sabha: clauses 72, 75 and 136 and the declaration", "https://www.indiabudget.gov.in/doc/Finance_Bill.pdf")
MEMO = ("Memorandum explaining the Finance Bill, 2026", "https://www.indiabudget.gov.in/doc/memo.pdf")
PCT = ("Provisional Collection of Taxes Act, 2023, sections 3 to 5 (India Code)", "https://indiacode.gov.in/handle/123456789/496460")

CSS = (".tt.bl-t th,.tt.bl-t td{text-align:start;white-space:normal}.bl-l{margin:6px 0 0;padding-inline-start:20px}.bl-l li{margin:4px 0}")


def _next(ui):
    """What this site shows for the next tax year: nothing yet, or the document it was read from. Follows the BUDGET block."""
    pages = (f"{ui.tool('income-tax-calculator', 'income tax calculator')}, {ui.tool('income-tax-slab-calculator', 'slab calculator')} and "
             f"{ui.tool('what-changed-for-me', 'What changed for me')}")
    n = taxjs.next_year()
    if not n:
        return ("<p>This page lists no change from the next Budget, and this site shows no rates for the next tax year yet. After the Budget, three pages can show them: the "
                f"{pages}. They will be marked “(proposed)” until the law is passed.</p>")
    raw, yr = n["raw"], n["next"]["year"]
    d = raw["date"]
    day = f"{int(d[8:])} {'January February March April May June July August September October November December'.split()[int(d[5:7]) - 1]} {d[:4]}"
    if n["next"]["status"] == "proposed":
        return f"<p>The {pages} can show {yr} rates. They are <b>proposed, not law</b>. We read them in: {ui.E(raw['source'])}, {day}.</p>"
    return f"<p>The {pages} can show {yr} rates. They are law. We read them in: {ui.E(raw['source'])}, {day}.</p>"


def tools(ui):
    form = (ui.fs("The news you saw",
                  ui.sel("doc", "Where does it come from?", [("", "Choose one"), ("news", "News, a video or a message"), ("sp", "The Budget speech or highlights"),
                                                            ("bill", "A Finance Bill, or another Bill"), ("act", "A Finance Act, with an Act number and a date"),
                                                            ("rule", "Rules or a notification in the Gazette")])
                  + ui.sel("tax", "What is it about?", [("inc", "Income tax, TDS or tax returns"), ("cus", "Customs or excise duty"), ("oth", "GST or something else")]))
            + ui.fs("What the document says",
                    ui.sel("st", "When does the change start?", [("no", "It does not say, or I can’t find it"), ("date", "On a date"), ("ntf", "On a date the Government will notify")])
                    + ui.date("sd", "The start date", "Only if it gives one")
                    + ui.sel("yr", "Which year is it for?", [("ns", "It does not say, or I am not sure"), ("y25", "2025-26 (assessment year 2026-27)"), ("y26", "Tax year 2026-27"),
                                                            ("y27", "Tax year 2027-28 or later")], "For income tax. Leave it if you do not know")
                    + ui.date("bd", "Date the Bill was brought in", "Only for customs or excise duty in a Bill")))
    P = PC["days"]
    return [dict(
        slug=SLUG, group="tax", order=16, who=["salaried", "biz", "senior"],
        name="Budget news: is it law yet?",
        title="Is a Budget change law yet? Check it",
        blurb="Heard about a Budget tax change? Answer a few easy questions to see if it is only proposed or already law, when it starts, and if it touches your return.",
        desc="Is a Budget change applicable now? Answer a few easy questions to see if it is only proposed or already law, when it starts, and if it touches your return.",
        keywords=["is budget change applicable now", "budget 2027 applicable from", "finance bill or finance act", "budget proposal or law", "budget new slab from when", "finance bill passed or not",
                  "budget kab se lagu hoga", "president assent finance bill", "is new tax slab applicable this year", "budget changes july return"],
        h1="Is this Budget change law yet?",
        lede="A Budget only proposes. A change becomes law when Parliament passes it and the President signs it. Even then it may start later. "
             "Answer a few questions about what you heard.",
        form=form, script="t/budget-law.js", scripts=("t/eq-common.js",), css=CSS, data=PC, layout="stack",
        example={"doc": "act", "tax": "inc", "st": "date", "sd": "2027-04-01", "yr": "ns"},
        empty="Choose where the news comes from.",
        out_title="Is it law?",
        next=[("april-new-tax-year-checklist", "What to do when the new tax year starts", "en"),
              ("tax-message-scam-checker", "A message about new tax rules? Check if it is a scam", "en"),
              ("tax-by-year-comparison", "Compare your tax across years", "en")],
        assume="Goes only by what you pick. It cannot see or check the document. Read the start date in the Act itself, or ask a tax adviser.",
        small="Information, not advice. Not connected with the Government or the Income Tax Department.",
        sections=[
            ("Four steps from news to law", ui.steps([
                ("Budget day: a proposal", "The Finance Bill is brought into Parliament. Its numbered parts are called clauses. Nothing in your income tax changes because of the Bill alone."),
                ("Parliament passes it", "Things can be added, dropped or changed on the way. The numbers can change too."),
                ("The President signs it", "This is called assent. Now it is the Finance Act, with an Act number and a date. Its numbered parts are called sections."),
                ("Each change starts on its own date", "Some start on 1 April. Some start later. Some wait for a notice from the Government."),
            ])),
            ("A worked example: the Finance Act, 2026", "<p>The Bill came on 1 February 2026. The President signed it on 30 March 2026, as Act No. 4 of 2026. Most of its income-tax changes started on "
             "1 April 2026. But not all:</p>" + ui.table(["Change in the same Act", "Starts"], [
                 ["Most sections (2 to 129)", "1 April 2026, unless the section itself says another date"],
                 ["Buying a home from a seller who lives abroad: no TAN needed if you are a resident person or HUF (section 87)", "<b>1 October 2026</b>"],
                 ["One no-TDS form given to the depository for listed shares and bonds (section 84)", "<b>1 April 2027</b>"],
                 ["Three GST changes (sections 153 to 155)", "<b>A date the Government will notify.</b> We did not check if it has"]], "bl-t")
             + "<p>So a change can be law and still not apply today. See too how the numbers moved: clause 72 of the Bill became section 84 of the Act.</p>"),
            ("How to tell from the words", ui.table(["If you read", "It means"], [
                ["“It is proposed to…”, “clause 72”, “Bill”", "Proposed. Not law"],
                ["“Act No. 4 of 2026”, “received the assent of the President”", "Law. Now find the start date"],
                ["“shall come into force on…”, “with effect from…”", "This is the start date"],
                ["“such date as the Central Government may, by notification… appoint”", "Law, but waiting for a notice"]], "bl-t")),
            ("The one exception: customs and excise duty", f"<p>A Bill can carry a declaration that a new or higher customs or excise duty applies at once. It then has the force of law from the day after "
             f"the Bill is brought in. It ends when the Act takes over, when it is withdrawn, or after {P} days. This special law covers customs and excise duty. It does not cover income tax.</p>"),
            ("Rates for the next year", _next(ui)),
            ("Questions", ui.faq([
                ("Does a new Budget change the return I file in July?", "Usually not. A return filed in July is for the year that ended on 31 March. A Budget mostly sets rules for the next year. But an Act can also change "
                 "earlier years, so check the year named in the section."),
                ("What should I use until the Bill is passed?", "The law as it is today. You can plan for the change, but do not file, pay or skip a payment because of a proposal."),
                ("Where do I read the real thing?", 'The Bill and its Memorandum are on <a href="https://www.indiabudget.gov.in/" rel="noopener">indiabudget.gov.in</a>. The Memorandum is easier to read. '
                 "The Act is printed in the Gazette of India."),
                ("My employer already changed my TDS.", f"Ask which rule it used, and for which year. See {ui.tool('changes', 'what has changed in the law so far')}."),
                ("Is anything I pick sent or saved?", "Nothing is sent. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[ACT, BILL, MEMO, PCT], verified=VERIFIED,
    )]
