"""Do the transfer pricing rules apply to a small firm's dealings with a related party (round 82, English only). Relationship, place, deal and
value in; accountant's report, records, group file, dates and penalties out. Script: static/t/tp-check.js. Tests: tests/tp_check.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 162(1) (pages 190 to 191): the links that make an "associated enterprise": 26% voting power "at any time during the tax year" (a)(ii),
    (iii); loan of 51% of total assets (b); guarantee of 10% of borrowings (c); board (d), (e); know-how (f); 90% of raw materials (g); goods sold
    at influenced prices (h); individual or relative (i); HUF (j); 10% interest in a firm (k). Section 163(1) (page 192): a transaction "between two
    or more associated enterprises, one of which is necessarily a non-resident"; 163(2): deals with an outsider on terms settled with the group.
  - section 164 (page 193, with the end of page 193): specified domestic transactions, only where the total "exceeds a sum of twenty crore rupees".
  - sections 171 and 172 (pages 200 to 201), 173(d) (page 202): records, ten days to produce them and up to thirty more, the accountant's report,
    the specified date "one month before the due date for furnishing the return". Section 36(2) (page 61): excessive payments to related persons.
  - section 442 (page 457): 2% of the value for no records, not reporting, or incorrect information; ₹5,00,000 for the group file. Section 457
    (page 460): 2% for not producing records. Section 470 (page 464): reasonable cause covers both.
  - Income-tax Rules, 2026 as first notified: rule 84(1), (2) (no prescribed records up to one crore rupees of international transactions, which
    names no such line for domestic ones), (3), (6), (8); rule 85 (Form No. 48); rule 123 (Form No. 56).
Finance Act, 2026 (fact.html): section 50 replaces 162(2)(c) and section 51 amends 164(d) (the reference to section 144 is dropped); section 96
  puts the late report under a fee, new 428(d), and section 102 omits the penalty in section 447; the substituted 263(1)(c) Table keeps 30 November
  where section 172 applies. Sections 162(1), 163, 171, 172, 442 and 457 are not amended.
Not confirmed, hedged on the page: whether the portal shows 30 or 31 October for the report; how "one month" is counted for the fee; 1961 Act
section numbers and Form 3CEB (common knowledge, 1961 text not read); later changes to the Rules."""

import datetime as dt

from taxjs import rupees
from tools import tax_calendar as TC
from tools.compliance_penalty import AMT

SLUG = "transfer-pricing-applicability-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: sections 162 to 164 (Gazette pages 190 to 193), 171 to 173 (pages 200 to 202), 442 and 457 (pages 457 and 460), 470 (page 464)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: sections 50 and 51 (sections 162 and 164), section 96 (new section 428, fee for a late report), section 102 (section 447 omitted)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rules 84, 85 and 123 (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

_RET = dt.date.fromisoformat({i["id"]: i["iso"] for i in TC.items()}["itr-tp-ty2627"])
_REP = _RET.replace(month=_RET.month - 1)          # section 173(d): one month before the return date


def _w(d):
    return f"{d.day} {d:%B %Y}"


# Statutory limits (rules 84(2) and 123(1), sections 164 and 442), not Budget figures.
DATA = {"ret": _w(_RET), "rep": _w(_REP), "keep": _w(dt.date(_RET.year + 9, 3, 31)), "recs": 10000000, "dom": 200000000, "grp": 500000000, "grpIp": 100000000,
        "pen": 2, "file": 500000, "fee": AMT["tp"]}

CSS = ".tp-l{margin:6px 0 0;padding-inline-start:20px}.tp-l li{margin:4px 0}"

LINKS = [("", "Choose one"), ("p26", "One holds 26% or more of the votes in the other"), ("s26", "The same owner holds 26% or more in both"),
         ("fam", "Controlled by the same individual, or by relatives"), ("firm", "One holds 10% or more of a firm"),
         ("board", "One appoints a director with executive powers, or over half the board"),
         ("loan", "One lent the other 51% or more of its total assets"), ("guar", "One guarantees 10% or more of the other’s loans"),
         ("know", "The business runs wholly on the other’s know-how or brand"), ("raw", "The other supplies 90% or more of raw materials and sways the price"),
         ("sold", "What one makes is sold to the other, which sways the price"),
         ("deem", "Outside client, but terms settled with a group company"), ("low", "Related, but under all these lines"), ("none", "No link at all")]


def tools(ui):
    fld, fs, sel, opt = ui.fld, ui.fs, ui.sel, ui.opt
    form = (fs("The other business",
               sel("rel", "How are you linked?", LINKS, "Test it at any time in the year. Direct and indirect holdings both count")
               + sel("pl", "Is either of you non-resident in India?", [("", "Choose one"), ("yes", "Yes, one or both"), ("no", "No, both are resident")],
                     "For an outside client, answer for you and the group company"))
            + fs("The year’s dealings",
                 '<div class="tp-i">' + sel("kind", "Main kind of deal", [("svc", "Services, including software"), ("goods", "Goods or equipment"), ("ip", "Royalty, brand or know-how"),
                                                                         ("loan", "Loan or advance"), ("guar2", "Guarantee"), ("cost", "Shared or recharged costs"), ("oth", "Something else")])
                 + '</div><div class="tp-d" hidden>' + sel("dk", "Why might the price matter for tax?", [("", "Choose one"), ("none", "None of these: ordinary dealings"),
                                                                 ("hol", "One of us claims a profit-linked tax holiday"),
                                                                 ("mfg", "One of us pays the special rate for new manufacturers")]) + "</div>"
                 + fld("amt", "Total value of related dealings in the year", "Add what you billed and what you paid, across all related parties. Do not net them off", "40,00,000"))
            + '<div class="tp-i">' + opt("Large group?",
                  sel("grp", "Group’s worldwide revenue", [("", "Not sure"), ("s", "Up to ₹500 crore"), ("b", "Above ₹500 crore")], "From the group’s consolidated accounts")
                  + fld("ip", "Of the value above, royalty, brand and know-how"), small="Optional") + "</div>")
    a = AMT["tp"]
    return [dict(
        slug=SLUG, group="business", order=65, who=["biz", "startup"],
        name="Transfer pricing applicability checker",
        title="Do transfer pricing rules apply to my firm?",
        blurb="Billing a foreign parent or related firm? See if you need the accountant’s report and price records, by when, and the penalties.",
        keywords=["transfer pricing applicability", "associated enterprise", "form 48", "form 3ceb", "section 172", "92e", "international transaction", "arm’s length price",
                  "invoice foreign parent company", "transfer pricing penalty", "specified domestic transaction", "transfer pricing 1 crore limit"],
        h1="Do transfer pricing rules apply to your firm?",
        desc="Billing a foreign parent or related firm? Check if you need the Form 48 accountant’s report and price records, the due dates and the penalties for a miss.",
        lede="If you deal with a related business abroad, tax law wants the price you would charge a stranger, and an accountant’s report to go with it. There is no "
             "minimum for the report. Answer a few questions to see what you need. Nothing leaves your browser.",
        form=form, script="t/tp-check.js", css=CSS, data=DATA,
        example={"rel": "p26", "pl": "yes", "kind": "svc", "amt": "18000000"},
        empty="Choose how you are linked to the other business.",
        out_title="What you need",
        next=[("safe-harbour-it-services-checker", "Software or back-office work for the group? Check the safe harbour", "en"),
              ("foreign-remittance-paperwork-checker", "Paying the group abroad? The bank’s forms", "en"),
              ("compliance-penalty-finder", "Other fees and penalties for missed filings"),
              ("books-of-account-checker", "Do you also need books of account?")],
        assume=f"For tax year {ui.TAX_YEAR}. It shows whether the duties apply. It does not work out the right price or judge yours.",
        small="Information, not advice. Not the Income Tax Department.",
        sections=[
            ("What applies at which size", ui.table(["Dealings in the year", "Accountant’s report", "Full price records"], [
                ["With a related business, one side non-resident, up to ₹1 crore", "Yes", "Not the full set, but you must still be able to show the price is fair"],
                ["The same, above ₹1 crore", "Yes", "Yes"],
                ["Both resident, listed tax-holiday or new-manufacturer dealings, above ₹20 crore", "Yes", "Yes"],
                ["Both resident, anything else", "No", "No"],
            ])),
            ("Fees and penalties", ui.table(["What went wrong", "Cost", "Section"], [
                ["Report late", f"Fee of {rupees(a[0])} up to one month late, {rupees(a[1])} after", "428(d)"],
                ["Records not kept, deal not reported, or wrong information", "Penalty of 2% of the deal’s value", "442(1), old 271AA"],
                ["Records not given when asked", "Penalty of 2% of the deal’s value, for each failure", "457, old 271G"],
                ["Group file (Form 56) not furnished", "Penalty of ₹5,00,000", "442(2)"],
            ]) + "<p>The Finance Act, 2026 replaced the old penalty for a missing report with the fee. A penalty can be dropped if you prove reasonable cause. "
                 "That relief names penalties, not the fee.</p>"),
            ("What makes a price fair", "<p>The law calls it the arm’s length price: what unrelated businesses would agree. You compare your price or margin with similar "
             "outside deals, using one of five named methods or another the Board allows. If the tax office finds your price too low, it can add the difference to your income.</p>"),
            ("Questions", ui.faq([
                ("My sales to the parent are only a few lakh. Do I still need the report?", "Yes, as we read section 172. It covers every person with an international transaction and sets no minimum value. The ₹1 crore line is only for the records."),
                ("Do free services or interest-free loans count?", "They can. Loans, guarantees, shared costs and services are all on the list. List them for your accountant even if no invoice was raised."),
                ("We are two Indian companies with the same owner. Are we covered?", "Usually not, unless one of the listed tax-holiday cases applies and the total is above ₹20 crore. Section 36 can still "
                 "disallow a payment to a related person that is above a fair price."),
                ("Which form was this before?", "For 2025-26 and earlier years it is Form 3CEB under section 92E of the 1961 Act, now section 172. Those years keep the old forms and procedure."),
                ("Can I fix the margin in advance?", "Some services have a safe harbour, a margin the tax office accepts. An advance pricing agreement is the other route, and usually suits larger firms."),
            ])),
        ],
        sources=[ACT, FA, RULES], verified=VERIFIED,
    )]
