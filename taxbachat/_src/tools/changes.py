"""What changed in the law, newest first, with a status for each, and an Atom feed. See _src/TOOLS.md.
Every item has a date, a source and a status: force (in force), later (enacted, starts later), proposed (not yet law)."""
import datetime as _dt

CHECKED = "2026-12-09"
CHECKED_WORDS = "9 December 2026"

STATUS = {"force": "In force", "later": "Enacted, starts later", "proposed": "Proposed, not yet law"}
TOPICS = {"law": "The new Act and rules", "rates": "Rates and slabs", "filing": "Returns and filing",
          "salary": "Salary and forms", "tds": "TDS and TCS", "invest": "Investing", "gst": "GST", "nri": "NRIs and foreign assets"}

S_BS26 = ("Union Budget 2026-27 speech", "https://www.indiabudget.gov.in/doc/budget_speech.pdf")
S_TR26 = ("Union Budget 2026-27: tax reforms, list and gist", "https://www.indiabudget.gov.in/doc/taxreform.pdf")
S_FAQ26 = ("Income Tax Department: FAQs on Budget 2026", "https://incometaxindia.gov.in/Documents/Budget2026/FAQs-Budget-2026.pdf")
S_FAQ = ("Income-tax e-filing portal: return filing FAQs (Income-tax Act, 2025)",
         "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20income%20tax%20returns-faq")
S_ACT = ("Income Tax Department: press release, Income-tax Act, 2025 comes into force from 1 April 2026",
         "https://www.incometaxindia.gov.in/documents/d/guest/press-release-income-tax-act-2025-comes-into-force-from-01-april-2026-pdf")
S_RULES = ("Income Tax Department: Income-tax Rules, 2026", "https://www.incometaxindia.gov.in/en/income-tax-rule-2026")
S_BS25 = ("Union Budget 2025-26 speech", "https://www.indiabudget.gov.in/doc/bspeech/bs2025_26.pdf")
S_FA25 = ("Income Tax Department: key highlights of the Finance Act, 2025",
          "https://www.incometaxindia.gov.in/documents/20117/14614782/%E2%80%8BKey-Highlights-of-Finance-Act-2025.pdf/139e2679-ed0a-9470-7277-23d5d6244b9f")
S_GST = ("PIB: recommendations of the 56th GST Council meeting", "https://pib.gov.in/PressReleasePage.aspx?PRID=2163555")
S_CIRC7 = ("CBDT Circular 07/2026", "https://www.incometaxindia.gov.in/documents/d/guest/circular-7-2026-pdf")
S_FAST = ("Income Tax Department: FAST-DS FAQs", "https://www.incometaxindia.gov.in/documents/81799/15520974/FAST-DS-FAQs.pdf")
S_F121 = ("Income Tax Department: Form 121 FAQs", "https://www.incometaxindia.gov.in/documents/d/guest/form-121-faqs")
S_R15 = ("Income-tax Rules, 2026: rule 15, perquisites", "https://wm.incometaxindia.gov.in/w/rule-15-23")
S_R280 = ("Income-tax Rules, 2026: rule 280, allowances", "https://www.incometaxindia.gov.in/w/rule-280-1")
S_R279 = ("Income-tax Rules, 2026: rule 279, HRA", "https://wm.incometaxindia.gov.in/web/guest/w/rule-279-1")
S_F128 = ("Income Tax Department: Form 128 FAQs", "https://www.incometaxindia.gov.in/documents/d/guest/form-128-faqs")
S_SGB = ("Finance Act, 2026, section 43: the new section 70(1)(x), Sovereign Gold Bonds held from issue to maturity (Gazette of India, 30 March 2026)", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def _c(date, id, title, what, who, status, topics, src, breaks=(), tools=()):
    return dict(date=date, id=id, title=title, what=what, who=who, status=status, topics=list(topics), src=src,
                breaks=list(breaks), tools=list(tools))


def changes():
    L = [
        _c("2026-09-28", "circular-07-2026", "Return date for audit cases moved to 21 November 2026",
           "CBDT Circular 07/2026 moved the date for the 2025-26 return of people who need a tax audit from 31 October to 21 November 2026, "
           "and the date for the audit report from 30 September to 21 October. The circular makes no exception for interest on tax paid late (section 234A, now 423), so as we read it that interest also counts from the new date.",
           "Businesses and professionals whose accounts need an audit", "force", ["filing"], S_CIRC7, [], ["calendar"]),
        _c("2026-08-16", "fast-ds-2026", "FAST-DS 2026: one-time window to disclose foreign assets",
           "A scheme in the Finance Act, 2026 for small taxpayers who did not report foreign income or assets. The rules were notified on 14 August 2026 "
           "(Notification 114/2026) for a window from 16 August to 31 December 2026. Read the FAQs for who can use it and what it costs before you apply.",
           "Residents, returning NRIs and people with shares or accounts abroad that were never reported", "force", ["nri", "filing"], S_FAST,
           ["foreign-tax-credit-on-rsus"], ["schedule-fa-helper", "calendar"]),
        _c("2026-04-01", "ty-2026-27-first-return", "Returns for tax year 2026-27 are the first under the new Act",
           "Income earned from 1 April 2026 is filed in 2027 under the Income-tax Act, 2025: a late return is allowed for nine months after the tax year and a revised return for twelve. "
           "The return for 2025-26 is still under the 1961 Act, with late filing until 31 December 2026 and revision until 31 March 2027.",
           "Everyone who files a return", "later", ["law", "filing"], S_FAQ, ["belated-return-2025-26", "revised-return-2025-26", "updated-return"],
           ["calendar", "which-itr-form"]),
        _c("2026-04-01", "hra-50-percent-cities", "HRA: eight cities get the 50% limit",
           "The Income-tax Rules, 2026 give Bengaluru, Hyderabad, Pune and Ahmedabad the 50% of basic salary limit for HRA, up from 40%, alongside Delhi, Mumbai, Kolkata and Chennai.",
           "Salaried people who pay rent in these cities and use the old regime", "force", ["salary"], S_R279, ["hra-exemption"], ["hra-calculator"]),
        _c("2026-04-01", "perquisite-limits-2026", "Higher limits for meals, gifts, loans, allowances and a company car",
           "The Income-tax Rules, 2026 raised tax-free limits: ₹200 a meal (from ₹50), gifts and vouchers under ₹15,000 a year (from ₹5,000), "
           "an interest-free loan up to ₹2 lakh (from ₹20,000), children’s education allowance ₹3,000 a month a child (from ₹100), hostel allowance ₹9,000 (from ₹300), "
           "and new values for a car and driver from your employer.",
           "Salaried people", "force", ["salary"], S_R15,
           ["meal-vouchers", "gifts-from-your-employer", "interest-free-loans-from-your-employer", "childrens-education-allowance",
            "hostel-allowance", "transport-allowance-for-employees-with-a-disability", "car-from-your-employer"],
           ["salary-structure-optimiser"]),
        _c("2026-04-01", "new-forms-2026", "Form 16 is now Form 130; Forms 15G and 15H are now Form 121",
           "The new rules renamed and merged forms. Form 130 replaces Form 16, Form 124 replaces Form 12BB (your declaration to your employer), "
           "Form 121 replaces Forms 15G and 15H, and Form 128 replaces Form 13 for a lower or nil TDS certificate. "
           "From 1 April 2027 one Form 121 given to your depository can cover interest and dividends on listed securities in demat; until then give it to each payer.",
           "Salaried people, seniors, savers and freelancers", "force", ["salary", "tds"], S_F121,
           ["form-15g-15h", "lower-tds-certificate", "check-ais-and-form-26as"], ["form-15g-15h-checker", "form-16-reader"]),
        _c("2026-04-01", "stt-futures-options", "Securities transaction tax is higher on futures and options",
           "Budget 2026 raised STT on futures from 0.02% to 0.05% and on options (premium and exercise) to 0.15%, from 0.10% and 0.125%.",
           "Traders in futures and options", "force", ["invest"], S_BS26, [], ["fo-tax-calculator"]),
        _c("2026-04-01", "buyback-2026", "Share buybacks are taxed as capital gains",
           "Money you receive when a company buys back your shares is a capital gain for you from 1 April 2026, not a dividend taxed in full at your slab rate.",
           "Shareholders who tender shares in a buyback", "force", ["invest"], S_TR26, ["buyback-taxed-as-capital-gains"], ["share-capital-gains-calculator"]),
        _c("2026-04-01", "sgb-2026", "Sovereign Gold Bond gains are tax-free only for original buyers who hold to maturity",
           "The capital gains exemption on redemption at maturity now applies only if you subscribed to the bond at original issue and held it until maturity. "
           "Bonds bought on the exchange and early redemptions are taxed.",
           "Sovereign Gold Bond holders", "force", ["invest"], S_SGB, ["sovereign-gold-bonds-at-maturity"], ["gold-tax-calculator"]),
        _c("2026-04-01", "tcs-cuts-2026", "TCS cut on foreign education, medical and tour spending",
           "Tax collected at source on money sent abroad for education or medical treatment above ₹10 lakh falls from 5% to 2%. "
           "Overseas tour packages are a flat 2% (from 5% up to ₹10 lakh and 20% above). Other remittances above ₹10 lakh stay at 20%. "
           "TCS on liquor, scrap and minerals goes up from 1% to 2%.",
           "Families paying for study or treatment abroad, and travellers", "force", ["tds"], S_FAQ26, ["tcs-on-foreign-remittances"], ["tcs-calculator"]),
        _c("2026-04-01", "mact-interest", "Interest on motor accident compensation is tax-free",
           "Interest awarded by a Motor Accident Claims Tribunal to an individual is exempt from tax, with no TDS.",
           "People who receive accident compensation", "force", ["tds"], S_TR26, ["mact-interest"]),
        _c("2026-03-30", "finance-act-2026-lower-tds", "Easier lower or nil TDS certificates",
           "The Finance Act, 2026 added an online route for small taxpayers to get a lower or nil deduction certificate without applying to the assessing officer. "
           "The form is Form 128 (the old Form 13).",
           "Freelancers and professionals whose tax is below the TDS withheld", "force", ["tds"], S_F128, ["lower-tds-certificate"]),
        _c("2026-03-30", "revised-fee-2027", "A fee for revised returns filed after 31 December",
           "Revising a 2025-26 return after 31 December 2026 costs ₹1,000 if your total income is up to ₹5 lakh and ₹5,000 otherwise (new section 234-I). "
           "Under the Income-tax Act, 2025 the same applies to a revision after nine months from the end of the tax year.",
           "Anyone who needs to correct a return late in the window", "later", ["filing"], S_FAQ, ["revised-return-2025-26"], ["revised-return-checker", "calendar"]),
        _c("2026-03-30", "revised-12-months", "Revised returns allowed for 12 months, not 9",
           "The Finance Act, 2026 stretched the revised return window: for 2025-26 until 31 March 2027, up from 31 December 2026, and for later years 12 months from the end of the tax year.",
           "Anyone who made a mistake in a filed return", "force", ["filing"], S_FAQ, ["revised-return-2025-26"], ["revised-return-checker", "calendar"]),
        _c("2026-03-30", "itr-31-august", "31 August for non-audit business and professional returns",
           "The Finance Act, 2026 made 31 August the return date for people with business or professional income who need no audit, and for partners in such firms. "
           "ITR-1 and ITR-2 filers keep 31 July, audit cases 31 October and transfer pricing cases 30 November.",
           "Freelancers, traders and small businesses", "force", ["filing"], S_TR26, ["presumptive-tax-for-small-business"], ["which-itr-form", "calendar"]),
        _c("2026-03-30", "finance-act-2026", "The Finance Act, 2026 becomes law",
           "The Finance Act, 2026 received the President’s assent on 30 March 2026, after the Budget of 1 February 2026. "
           "Individual slab rates, the standard deduction and the ₹12 lakh rebate did not change for 2026-27. The items below are the changes that touch individuals and small businesses.",
           "Everyone", "force", ["rates", "law"], S_BS26, ["rebate-87a-new-regime", "standard-deduction"], ["tax-by-year-comparison", "income-tax-slab-calculator"]),
        _c("2026-03-20", "rules-2026", "Income-tax Rules, 2026 notified",
           "CBDT notified the Income-tax Rules, 2026 on 20 March 2026 (G.S.R. 198(E)), in force from 1 April 2026. They replace the 1962 Rules with far fewer rules and forms.",
           "Everyone who files a return or deducts tax", "force", ["law"], S_RULES, [], ["sections"]),
        _c("2026-04-01", "income-tax-act-2025", "The Income-tax Act, 2025 replaces the 1961 Act",
           "From 1 April 2026 the Income-tax Act, 2025 is the law for income of tax year 2026-27 onwards. It speaks of one “tax year” in place of the previous year and assessment year, "
           "and renumbers almost every section: 80C is now 123, 80D is 126 and 87A is 156. Tax rates did not change. Returns for 2025-26 and earlier are still under the 1961 Act.",
           "Everyone", "force", ["law"], S_ACT, ["section-80c", "health-insurance-80d", "rebate-87a-new-regime"], ["sections"]),
        _c("2025-09-22", "gst-2025", "GST rates cut to two main rates: 5% and 18%",
           "From 22 September 2025, after the 56th GST Council meeting of 3 September, GST has two main rates, 5% and 18%, with 40% for tobacco, aerated drinks, luxury cars and similar goods. "
           "Premiums on individual life and health insurance are exempt, and many daily items fell to 5% or nil.",
           "Consumers and GST-registered businesses", "force", ["gst"], S_GST, [], ["gst-calculator", "gst-due-dates"]),
        _c("2025-04-01", "fa-2025-tds", "Higher TDS thresholds: rent, interest and more",
           "From 1 April 2025 the Finance Act, 2025 raised TDS limits: interest to ₹1 lakh for seniors (from ₹50,000), rent to ₹6 lakh a year (from ₹2.4 lakh), "
           "and other limits for dividends, professional fees and commission, so fewer small payments have tax cut.",
           "Seniors with deposits, landlords, tenants and small earners", "force", ["tds"], S_FA25,
           ["tds-on-interest-for-seniors-above-1-lakh"], ["tds-rate-finder"]),
        _c("2025-04-01", "fa-2025-lrs", "TCS limit on foreign remittances raised to ₹10 lakh",
           "From 1 April 2025 TCS applies to remittances under the Liberalised Remittance Scheme above ₹10 lakh a year, up from ₹7 lakh, "
           "and not at all on education paid from a loan from a notified financial institution.",
           "People sending money abroad", "force", ["tds"], S_BS25, ["tcs-on-foreign-remittances"], ["tcs-calculator"]),
        _c("2025-04-01", "fa-2025-updated-return", "Updated returns allowed for 48 months",
           "The window to file an updated return (ITR-U) became 48 months from the end of the assessment year, with extra tax that rises the later you file.",
           "People who missed income or a claim in an earlier return", "force", ["filing"], S_FAQ, ["updated-return"], ["updated-return-calculator"]),
        _c("2025-02-01", "fa-2025-slabs", "New regime: ₹12 lakh income is tax-free, with new slabs",
           "Budget 2025 (Finance Act, 2025) changed the new regime from 2025-26: nil tax to ₹4 lakh, then 5%, 10%, 15%, 20%, 25% in steps of ₹4 lakh and 30% above ₹24 lakh. "
           "The rebate rose to ₹60,000, so taxable income up to ₹12 lakh pays nothing, with marginal relief just above. The standard deduction stayed ₹75,000. The old regime did not change.",
           "Everyone in the new regime", "force", ["rates"], S_BS25, ["rebate-87a-new-regime", "marginal-relief-12-lakh", "choose-the-cheaper-regime"],
           ["tax-by-year-comparison", "old-vs-new"]),
    ]
    L.sort(key=lambda x: x["date"], reverse=True)
    return L


def _breaks(ui, x):
    out = []
    for s in x["breaks"]:
        if s not in ui.BYSLUG:
            raise AssertionError(f"changes: unknown break {s}")
        out.append(f'<a href="{ui.BYSLUG[s]["url"]}">{ui.E(ui.BYSLUG[s]["name"])}</a>')
    return out


def feed(ui):
    from xml.sax.saxutils import escape as X
    its = changes()
    top = max(x["date"] for x in its)
    upd = f"{max(top, CHECKED)}T00:00:00+05:30"
    base = f"{ui.SITE}/changes/"
    out = ['<?xml version="1.0" encoding="utf-8"?>', '<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="en-IN">',
           "<title>TaxBachat: what changed in Indian income tax and GST</title>",
           "<subtitle>Changes to the law that affect individuals and small businesses, with their status. Information, not advice.</subtitle>",
           f'<link rel="self" type="application/atom+xml" href="{base}feed.xml"/>', f'<link rel="alternate" type="text/html" href="{base}"/>',
           f"<id>{base}</id>", f"<updated>{upd}</updated>", "<author><name>TaxBachat</name></author>"]
    for x in its:
        eid = f"{base}#{x['id']}"
        text = f"{STATUS[x['status']]}. {x['what']} Affects: {x['who']}."
        out += ["<entry>", f"<title>{X(x['title'])}</title>", f'<link rel="alternate" type="text/html" href="{X(eid)}"/>',
                f'<link rel="related" type="text/html" href="{X(x["src"][1])}" title="{X(x["src"][0])}"/>',
                f"<id>{X(eid)}</id>", f"<updated>{x['date']}T00:00:00+05:30</updated>", f"<published>{x['date']}T00:00:00+05:30</published>",
                f'<category term="{X(x["status"])}" label="{X(STATUS[x["status"]])}"/>']
        out += [f'<category term="{t}" label="{X(TOPICS[t])}"/>' for t in x["topics"]]
        out += [f'<summary type="text">{X(text)}</summary>', "</entry>"]
    out.append("</feed>")
    return "\n".join(out) + "\n"


def files(ui):
    return [("changes/feed.xml", feed(ui))]


CSS = """
.chg-bar{margin:14px 0 4px}.chg-bar h2{font-size:15px;margin:10px 0 6px;color:var(--muted);font-weight:600}
.chg-chips{display:flex;flex-wrap:wrap;gap:8px}
.chg-chip{min-height:40px;padding:0 14px;border:1px solid var(--rule);border-radius:var(--r);background:var(--face);color:var(--ink);font:500 15px var(--f);cursor:pointer}
.chg-chip[aria-pressed=true]{background:var(--ink);color:var(--onInk);border-color:var(--ink)}
.chg-cnt{color:var(--muted);font-size:14.5px;margin:12px 0}
.chg-l{list-style:none;margin:0;padding:0}
.chg-i{padding:18px 0;border-bottom:1px solid var(--hair)}
.chg-i h3{font-size:18px;margin:6px 0;line-height:1.3}.chg-i p{margin:0 0 8px;font-size:15.5px}
.chg-top{display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;font-size:14px;color:var(--muted)}
.chg-st{display:inline-block;padding:1px 9px;border-radius:var(--r);border:1px solid var(--rule);font-weight:600;font-size:13px;color:var(--ink)}
.chg-st.chg-force{border-color:var(--green);color:var(--green)}.chg-st.chg-later{border-color:var(--accText);color:var(--accText)}.chg-st.chg-proposed{border-style:dashed}
.chg-who{font-size:14.5px;color:var(--muted)}
.chg-aff{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:14.5px;margin-top:6px}
.chg-feed{display:inline-block;margin:6px 0}
"""


def pages(ui):
    E = ui.E
    its = changes()
    st_chips = '<button type="button" class="chg-chip" data-st="all" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" class="chg-chip" data-st="{k}" aria-pressed="false">{E(v)}</button>' for k, v in STATUS.items())
    tp_chips = '<button type="button" class="chg-chip" data-tp="all" aria-pressed="true">All topics</button>' + "".join(
        f'<button type="button" class="chg-chip" data-tp="{k}" aria-pressed="false">{E(v)}</button>' for k, v in TOPICS.items())
    lis = ""
    for x in its:
        d = _dt.date.fromisoformat(x["date"])
        aff = _breaks(ui, x) + [f'<a href="{ui.BASE}{s}/">{E(s.replace("-", " ").capitalize())}</a>' for s in x["tools"]]
        aff_html = f'<div class="chg-aff"><span>Affects:</span>{"".join(aff)}</div>' if aff else ""
        lis += (f'<li class="chg-i" id="{x["id"]}" data-st="{x["status"]}" data-tp="{" ".join(x["topics"])}">'
                f'<div class="chg-top"><span class="chg-st chg-{x["status"]}">{E(STATUS[x["status"]])}</span>'
                f'<time datetime="{x["date"]}">{d.day} {d.strftime("%B %Y")}</time>'
                f'<span>{E(" · ".join(TOPICS[t] for t in x["topics"]))}</span></div>'
                f'<h3>{E(x["title"])}</h3><p>{E(x["what"])}</p>'
                f'<p class="chg-who"><b>Who it affects:</b> {E(x["who"])}</p>'
                f'<div class="chg-aff"><a href="{E(x["src"][1])}" rel="noopener">Source: {E(x["src"][0])}</a></div>{aff_html}</li>')
    faq = ui.faq([
        ("Is the Income-tax Act, 2025 already in force?", "Yes, from 1 April 2026. It applies to income of tax year 2026-27 onwards. "
         "Returns for 2025-26 and earlier years, which you file or revise in 2026 and 2027, are still under the Income-tax Act, 1961."),
        ("What does each label mean?", "In force: the law applies now. Enacted, starts later: Parliament has passed it but it applies from a later date. "
         "Proposed, not yet law: announced in a Budget speech or a Bill but not passed. No proposals are listed now, because the next Budget has not been presented. "
         f"Heard about one? {ui.tool('budget-proposal-or-law', 'See if it is law yet')}."),
        ("Where are the old section numbers?", f"Each break page gives both. See also the {ui.tool('sections', 'section number finder')}."),
    ])
    body = (
        f'<article class="bp">{ui.crumb((None, "What changed"))}<h1>What changed in the law</h1>'
        f'<p class="lede">The new Income-tax Act, the Finance Acts of 2025 and 2026, new forms and rules, CBDT notices and the GST rate cut: '
        f'each with its date, who it affects, whether it is in force, and where to read it. Last checked {CHECKED_WORDS}.</p>'
        f'<p>See only what touches you: {ui.tool("what-changed-for-me", "What changed for me in 2026-27")}. New calculators and pages on this site are on {ui.tool("whats-new", "What’s new on TaxBachat")}.</p>'
        f'<p><a class="btn ghost chg-feed" href="{ui.BASE}changes/feed.xml" type="application/atom+xml">Follow in a feed reader (Atom feed)</a></p>'
        f'<div class="chg-bar"><h2>Status</h2><div class="chg-chips" role="group" aria-label="Filter by status">{st_chips}</div>'
        f'<h2>Topic</h2><div class="chg-chips" role="group" aria-label="Filter by topic">{tp_chips}</div></div>'
        f'<p class="chg-cnt" id="chg-count" role="status">{len(its)} changes</p>'
        f'<ol class="chg-l" id="chg-list">{lis}</ol>'
        f'<section class="sp"><h2>Questions</h2>{faq}</section>'
        f'<p class="small">Every item links to the official page it comes from. We list only what we could confirm; if you cannot find a change here, '
        f'it may not be checked yet. Dates of deadlines are in the {ui.tool("calendar", "tax calendar")}. Information, not advice.</p></article>')
    return [dict(rel="changes/", title="What changed in income tax and GST: Income-tax Act 2025, Finance Act 2026 | TaxBachat",
                 desc="The Income-tax Act, 2025 and Rules, 2026, the Finance Acts of 2025 and 2026, new forms, CBDT notices and the 2025 GST rate cut, "
                      "with dates and sources.",
                 body=body, scripts=("t/chg-page.js",), css=CSS)]


def tools(ui):
    return []
