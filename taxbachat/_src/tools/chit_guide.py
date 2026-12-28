"""Chit fund pages: how a chit is taxed for an individual, and a safety checklist. See _src/TOOLS.md."""

VERIFIED = "2026-12-10"
CHIT_CALC = "chit-fund-return-calculator"
CHIT_BID = "chit-bid-decision"

SRC_AMEND = ("Chit Funds (Amendment) Act, 2019 (Act 41 of 2019, assent 5 December 2019), text on TaxGuru",
             "https://taxguru.in/finance/chit-funds-amendment-act-2019.html")
SRC_ACT = ("Chit Funds Act, 1982 on India Code", "https://www.indiacode.nic.in/")
SRC_GST = ("CBIC: Notification 11/2017-Central Tax (Rate), entry 15 under heading 9971 (foreman of a chit fund)",
           "https://cbic-gst.gov.in/hindi/pdf/central-tax-rate/Notification11-CGST.pdf")
SRC_GST22 = ("CBIC: Notification 03/2022-Central Tax (Rate), 13 July 2022", "https://cbic-gst.gov.in/pdf/central-tax-rate/03_2022-ctr-eng.pdf")
SRC_GST47 = ("PIB, 29 June 2022: 47th GST Council meeting, foreman of a chit fund from 12% to 18% from 18 July 2022", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1838020")
SRC_S21 = ("Chit Funds Act, 1982, section 21 on India Code: commission up to seven per cent, from 1 January 2020", "https://indiacode.gov.in/handle/123456789/526348")
SRC_S13 = ("Chit Funds Act, 1982, section 13 on India Code: limits of ₹3 lakh and ₹18 lakh", "https://indiacode.gov.in/handle/123456789/526340")
SRC_SAHIB = ("CIT v. Sahib Chits (Delhi) (P.) Ltd., Delhi High Court, summary on TaxGuru",
             "https://taxguru.in/income-tax/amount-disbursed-by-chit-fund-company-to-its-members-from-their-contribution-cannot-be-treated-as-interest.html")
SRC_SIVANI = ("Sri Sivani Educational Society v. ITO, ITAT Visakhapatnam, order on TaxGuru",
              "https://taxguru.in/wp-content/uploads/2018/04/Sri-Sivani-Educational-Society-Vs.-ITO-ITAT-Visakhapatnam.pdf")
SRC_PRS = ("PRS India: Chit Funds (Amendment) Bill, 2019", "https://prsindia.org/billtrack/chit-funds-amendment-bill-2019")
SRC_EGAZ = ("e-Gazette of India (Acts and notifications)", "https://egazette.gov.in/")

CSS = """
.cg-ex{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:14px 0}
.cg-ex>div{background:var(--face);border:1px solid var(--rule);border-radius:var(--r);padding:12px 14px}
.cg-ex b{display:block;font-size:22px;letter-spacing:-.01em}
.cg-try{background:var(--face);border:1px solid var(--rule);border-radius:var(--r);padding:16px;margin:14px 0}
.cg-try .fld{margin-bottom:12px}
.cg-out{margin-top:10px;font-size:16.5px}
.cg-out em{font-style:normal;font-weight:700}
.cg-case{margin:10px 0;padding:10px 14px;border-left:3px solid var(--acc)}
.cg-case b{display:block}
.cg-list{list-style:none;padding:0;margin:12px 0}
.cg-list li{margin:0}
.cg-list label{display:flex;gap:12px;align-items:flex-start;min-height:44px;padding:10px 12px;border:1px solid var(--rule);border-radius:var(--r);margin-bottom:8px;background:var(--face);cursor:pointer}
.cg-list input{width:22px;height:22px;flex:none;margin-top:2px}
.cg-list label span small{display:block;color:var(--muted);margin-top:2px}
.cg-score{position:sticky;top:8px;z-index:2;background:var(--bg);border:2px solid var(--ink);border-radius:var(--r);padding:12px 16px;margin:16px 0}
.cg-score b{font-size:26px}
.cg-score.cg-bad{border-color:var(--red)}
.cg-score.cg-good{border-color:var(--green)}
.cg-flag label{border-color:var(--red)}
.guide-toc{display:flex;flex-wrap:wrap;gap:6px 14px;margin:18px 0 8px}
.guide-toc a{min-height:32px;display:inline-flex;align-items:center}
.cg-links{display:flex;gap:10px;flex-wrap:wrap;margin:12px 0}
"""


def _src_list(ui, srcs):
    return "<ul>" + "".join(f'<li><a href="{ui.E(u)}" rel="noopener">{ui.E(n)}</a></li>' for n, u in srcs) + "</ul>"


def _calc_links(ui):
    return (f'<p class="cg-links">{ui.tool(CHIT_CALC, "Chit fund return calculator")} · '
            f'{ui.tool(CHIT_BID, "Chit bid decision")}</p>')


def _example(ui):
    # Last taker in a 20-member, 20-month chit of 1,00,000; auction discount 20,000 a month, commission 5%.
    pot, n, disc, comm = 100000, 20, 20000, 5000
    div = (disc - comm) // n
    gain = (n - 1) * div
    paid = (n - 1) * (pot // n - div) + pot // n
    inr = ui.inr
    tax30 = round(gain * 0.30 * 1.04)
    tax10 = round(gain * 0.10 * 1.04)
    return f"""
<p>A chit of {inr(pot)} with {n} members runs {n} months. Each instalment is {inr(pot // n)}. Every month the members bid, and the lowest taker accepts a discount. Say each
month’s discount is {inr(disc)}. The foreman keeps a 5% commission ({inr(comm)}), and the other {inr(disc - comm)} is shared as dividend: {inr(div)} for each of the {n} members.</p>
<p>You stay a waiting subscriber until the last month, when you take the full {inr(pot)}.</p>
<div class="cg-ex">
<div>Paid in total<b>{inr(paid)}</b>19 months at {inr(pot // n - div)} after dividend, plus {inr(pot // n)} in month 20</div>
<div>Received<b>{inr(pot)}</b>the prize in month 20</div>
<div>Your gain<b>{inr(gain)}</b>19 dividends of {inr(div)}</div>
</div>
<p>On the cautious approach this {inr(gain)} is reported as income from other sources. In the new regime at the 30% slab (income above ₹24 lakh) the tax is
{inr(gain)} × 30% = {inr(round(gain * 0.3))}, plus 4% cess {inr(round(gain * 0.3 * 0.04))}: <b>{inr(tax30)}</b>. At the 10% slab it is
{inr(round(gain * 0.1))} plus cess {inr(round(gain * 0.1 * 0.04))}: {inr(tax10)}. If your total income stays within the ₹12 lakh the rebate covers, it adds no tax.</p>
<p>An early taker in the same chit who takes the pot in month 1 at the {inr(disc)} discount receives {inr(pot - disc)}. If they then pay all {n} instalments in full, they have paid {inr(pot)} and
received {inr(pot - disc)}, a cost of {inr(disc)} for getting the money early. For an individual this is not a tax loss to deduct (see the section on the early taker’s discount).
Your own agreement may share dividends with prized subscribers too, which changes the figures.</p>"""


def _try(ui):
    fld = ui.fld
    return f"""<div class="cg-try" id="cg-try">
{fld("cg-pot", "Chit value", "The amount the winner is paid before discount", "1,00,000", val="1,00,000")}
{fld("cg-n", "Members and months", "One instalment a month, one member wins each month", "20", val="20")}
{fld("cg-disc", "Average monthly discount", "What the winner gives up each month", "20,000", val="20,000")}
{fld("cg-comm", "Foreman’s commission, per cent", "The legal cap is 7% of the chit value (section 21(1)(b))", "5", dec=True, val="5")}
{fld("cg-inc", "Your other taxable income a year", "Slab income, new regime, tax year 2026-27", "15,00,000", val="15,00,000")}
<div class="cg-out" id="cg-out" aria-live="polite">Enter the chit to see the last taker’s gain and the tax on it.</div></div>"""


def tax_page(ui):
    E = ui.E
    sections = [
        ("short", "The short version", ui.bullets([
            "A chit has two money flows for you: the <b>dividend</b> (your share of the auction discount) and the <b>prize</b> you take once. What you finally get minus what you paid is your gain or cost.",
            "The law is <b>not settled</b> on whether a subscriber’s dividend is taxable. The careful approach is to report the net gain as income from other sources and keep records.",
            "A discount you give up to take the money early is, for a person who is not in business, a <b>cost of early access</b>, not a deduction.",
            "GST falls on the foreman’s commission, not on your instalments or the prize.",
            "Insist on bank payments. Cash of ₹2 lakh or more in a day invites a penalty equal to the amount.",
        ])),
        ("how", "How the money moves", ui.bullets([
            "<b>Instalment.</b> You pay the same fixed amount every month for the whole term.",
            "<b>Auction and discount.</b> Each month the members bid. The one who takes the pot gives up part of it (the discount) in exchange for getting it early.",
            "<b>Dividend.</b> The discount, after the foreman’s commission, is shared among the members. Whether prized subscribers share it too depends on your agreement.",
            "<b>Prize.</b> You receive the chit value less your discount in the month you win.",
        ])),
        ("law", "Is the dividend taxable? The mutuality argument", f"""
<p>The principle of mutuality says you cannot make a profit from yourself. If a group contributes to a common pool and the surplus comes back only to them, many courts have held it is not income. A chit member may argue that
the dividend is only a refund of their own money.</p>
<p>The other view is that a subscriber who gets back more than they paid has a gain, and that it falls under income from other sources (section 56 of the 1961 Act; find its place in the 2025 Act
with the {ui.tool("sections", "section finder")}). That view is stronger when a foreman runs the chit for commission, as a business, because the group is then not only the contributors.</p>
<p>What we could verify from public sources:</p>
<div class="cg-case"><b>CIT v. Bilahari Investments (P) Ltd, Supreme Court, 27 February 2008, [2008] 299 ITR 1</b>
Reported as the Supreme Court’s main ruling on a subscriber’s chit income. Summaries say the dividend was conceded as taxable before the Court, so the point was not decided, and the Court dealt only with the discount, in a business context. We read this from secondary summaries, not the judgment itself.</div>
<div class="cg-case"><b>CIT v. Sahib Chits (Delhi) (P.) Ltd., Delhi High Court</b> (date not seen)
Held that dividend or discount paid to chit members out of their own contributions is not interest, and that no tax was to be deducted at source under section 194A (now section 393). It does not decide whether the dividend is taxable in a subscriber’s hands. <a href="{E(SRC_SAHIB[1])}" rel="noopener">Summary on TaxGuru</a>.</div>
<div class="cg-case"><b>Sri Sivani Educational Society v. ITO, ITAT Visakhapatnam</b> (year not confirmed)
Treated a trust’s chit contributions as governed by mutuality and so not an investment under the trust provisions. It is about contributions, not the taxability of an individual’s dividend. <a href="{E(SRC_SIVANI[1])}" rel="noopener">Order on TaxGuru</a>.</div>
<p><b>We found no decision we could verify that settles, for an individual subscriber, that the dividend is tax-free on mutuality or that it is taxable.</b> Tribunals have taken both views, and several have declined to apply mutuality to commercial chit businesses. Treat anything that says “always tax-free” or “always taxable” as an overstatement.</p>"""),
        ("careful", "The cautious approach", ui.bullets([
            "Add up everything you paid in the chit and everything you received (prize plus dividends). Report any net gain as <b>income from other sources</b>, in the year the chit closes, or earlier if your records show you were paid more than you had put in.",
            "Keep the agreement, the passbook or statement, the receipts and the auction minutes for as long as a notice can reach you.",
            "If you choose not to report it, you are relying on the mutuality argument, which is untested for a plain subscriber. Ask a chartered accountant, especially for large chits.",
            "A net loss is not a loss you can set off against salary.",
        ])),
        ("discount", "The early taker’s discount", """
<p>If you take the pot early and give up a discount, it is the price of getting the money before the other members. For a person who is not in business we found no basis to deduct it from other income. In the Bilahari case the Court dealt with the discount of an assessee who ran a chit business, which is a different context.
If you run a business and the chit is part of it, the discount may be an allowed business cost; ask a chartered accountant.</p>"""),
        ("gst", "GST on the foreman’s commission", f"""
<p>Services of a foreman of a chit fund in relation to a chit are listed under heading 9971 in <a href="{E(SRC_GST[1])}" rel="noopener">Notification 11/2017-Central Tax (Rate), entry 15</a>. GST is on the foreman’s commission or fee, not on your instalments or the prize.
As notified in 2017, the rate was 12% (6% central plus 6% state or UT). From 18 July 2022 the rate is <b>18%</b>: the GST Council’s 47th meeting moved “Services supplied by foreman to chit fund” from 12% to 18% (<a href="{E(SRC_GST47[1])}" rel="noopener">PIB, 29 June 2022</a>), and <a href="{E(SRC_GST22[1])}" rel="noopener">Notification 03/2022-Central Tax (Rate)</a> removed the lower-rate entry from that day. The Council’s list of service rate changes of September 2025 does not mention chit funds. (Read 27 December 2026.)</p>
<p>As an individual you pay the GST only as part of what the foreman charges. You file nothing for it.</p>"""),
        ("cash", "Cash limits and your AIS", """
<ul>
<li><b>₹2 lakh cash rule.</b> Section 269ST of the 1961 Act bars receiving ₹2 lakh or more in cash from one person in one day, and the penalty is equal to the amount received. The 2025 Act’s section 186 says the same. A foreman paying you the prize, or a large instalment paid in cash, can bring this in. Use a bank transfer or cheque.</li>
<li><b>AIS.</b> We found no chit-specific item in the Annual Information Statement. Bank transfers and some cash deposits can show there. Do not assume a chit is invisible: check your AIS on the <a href="https://www.incometax.gov.in/" rel="noopener">e-filing portal</a>.</li>
<li><b>TDS.</b> The Delhi High Court in Sahib Chits held the dividend is not interest for section 194A, so no tax is normally deducted from it.</li>
</ul>"""),
        ("try", "Try your own chit", _try(ui) + "<p>This works the last taker of a chit with the same discount each month. It uses the tax engine on this site for tax year 2026-27 in the new regime. It is an illustration, not a view on whether the gain is taxable.</p>"),
        ("example", "Worked example", _example(ui)),
        ("next", "Calculators and the safety checklist", _calc_links(ui) +
         f'<p>The short version is on the tax break page: {ui.brk("chit-fund-gain-reporting")}.</p>'
         f'<p>Before you join, run the {ui.tool("chit-fund-safety-checklist", "chit fund safety checklist")}. '
         f'Comparing a chit with other savings? See the {ui.tool("fd-vs-debt-fund-calculator", "FD vs debt fund calculator")}.</p>'),
        ("faq", "Questions", ui.faq([
            ("Is the chit dividend tax-free?", "Not safely. Some tribunals have accepted mutuality, others have not, and we found no decision that settles it for an individual subscriber."),
            ("Do I report the prize money?", "The prize is not income by itself: you paid in to get it. The gain over what you paid is what the cautious approach reports."),
            ("Does the foreman deduct TDS?", "Not normally; the Delhi High Court held dividends are not interest."),
            ("Is a chit a safe investment?", "It is a savings and credit arrangement, not an investment with a return. See the checklist for how to check the foreman."),
        ])),
        ("sources", "Sources", _src_list(ui, [SRC_ACT, SRC_S21, SRC_GST, SRC_GST22, SRC_GST47, SRC_SAHIB, SRC_SIVANI]) +
         "<p>Checked on 10 December 2026. Court summaries come from TaxGuru and law-site snippets, not the judgments themselves. Information, not advice.</p>"),
    ]
    toc = "".join(f'<a href="#{i}">{h}</a>' for i, h, _ in sections)
    secs = "".join(f'<section id="{i}"><h2>{h}</h2>{b}</section>' for i, h, b in sections)
    body = (f'<article class="bp guide">{ui.crumb((None, "Chit fund tax guide"))}<h1>{ui.nw("How chit fund money is taxed, 2026-27")}</h1>'
            f'<p class="lede">The dividend, the prize and the discount for an individual, what the courts have said, GST on the foreman’s commission and cash limits. The law is not settled; this is the cautious approach.</p>'
            f'<nav class="guide-toc" aria-label="On this page">{toc}</nav>{secs}</article>')
    return dict(rel="chit-fund-tax-guide/", title=f"Chit fund tax guide, tax year 2026-27 | {ui.C.SITE_NAME}",
                desc="How chit fund dividends and prize money are taxed for an individual in 2026-27, the mutuality argument, discount, GST on commission and cash limits.",
                body=body, scripts=("tax.js", "t/chitg-tax.js"), css=CSS)


CHECKS = [
    ("reg", "The chit is registered with the state Registrar of Chits", "Ask for the registration number and look it up with the state’s Registrar of Chits (in the state government’s registration or co-operation department). Do not take the foreman’s word for it."),
    ("regno", "The registration number is on the chit agreement", "The agreement should carry the foreman’s and the chit’s registration details, the chit value, term and instalment."),
    ("comm", "The foreman’s commission is within the legal cap", "The Chit Funds (Amendment) Act, 2019 raised the cap from 5% to 7% of the chit value (section 21(1)(b)) from 1 January 2020. Anything above it is a warning."),
    ("limit", "The chit value is within the legal limits", "The 2019 Act raised the section 13 limits: ₹1 lakh to ₹3 lakh for one person, and ₹6 lakh to ₹18 lakh for a firm with four or more partners. Which limit applies to your foreman depends on the Act and your state’s rules. Ask the Registrar."),
    ("sec", "The foreman has lodged the security required", "Ask the Registrar whether the foreman’s security or deposit has been furnished for this chit."),
    ("min", "Auction minutes are written, signed and shared", "Each auction is minuted. Since the 2019 Act, a subscriber may attend by recorded video call, and the foreman must get the minutes signed within two days."),
    ("rec", "You get a receipt for every instalment, in your name", "Prefer bank transfers to a chit account. Keep every receipt and the passbook."),
    ("name", "The business uses “chit”, “chit fund”, “kuri” or similar in its name", "The 2019 Act (new section 11) requires a chit business to use such a word in its name."),
]
FLAGS = [
    ("fixed", "You are promised a fixed or guaranteed return", "A chit does not pay a fixed return. This is how deposit schemes are sold."),
    ("dep", "It is called a “chit” but works like a deposit", "Money collected for returns, with no auction and no prize, may be an unregulated deposit scheme under the Banning of Unregulated Deposit Schemes Act, 2019."),
    ("noreg", "There is no registration number, or the foreman will not show one", "Do not pay."),
    ("push", "You are pushed to bring in new members to get paid", "Prize chits and money circulation schemes, where earnings depend on recruiting, are banned under the Prize Chits and Money Circulation Schemes (Banning) Act, 1978."),
    ("cash", "Only cash is accepted, with no receipt", "No trail means no proof if the foreman disappears."),
]


def check_page(ui):
    E = ui.E
    rows = "".join(
        f'<li><label><input type="checkbox" data-k="{k}" data-t="ok"><span><b>{E(t)}</b><small>{E(h)}</small></span></label></li>' for k, t, h in CHECKS)
    flags = "".join(
        f'<li class="cg-flag"><label><input type="checkbox" data-k="{k}" data-t="flag"><span><b>{E(t)}</b><small>{E(h)}</small></span></label></li>' for k, t, h in FLAGS)
    complain = ui.bullets([
        "<b>The state Registrar of Chits.</b> The Chit Funds Act, 1982 is administered by each state government. Ask your state’s registration or co-operation department for the Registrar’s office.",
        "<b>The police economic offences wing (EOW)</b> or the local police, with the agreement and receipts, if you have been cheated.",
        "<b>The competent authority under the Banning of Unregulated Deposit Schemes Act, 2019</b>, appointed by your state government, if the scheme is really a deposit scheme.",
        "<b>The police</b> for a prize chit or money circulation scheme, which is banned under the 1978 Act.",
    ])
    law = ui.bullets([
        "The Chit Funds (Amendment) Act, 2019 (Act 41 of 2019, assent 5 December 2019) raised the foreman’s commission cap from five to seven per cent (section 21(1)(b)) and the section 13 limits to ₹3 lakh and ₹18 lakh. India Code marks these changes as in force from 1 January 2020 (one footnote to section 13 prints 1 October 2020 for the ₹3 lakh figure).",
        "The Banning of Unregulated Deposit Schemes Act, 2019 and the Prize Chits and Money Circulation Schemes (Banning) Act, 1978 are on India Code.",
    ])
    body = f"""<article class="bp guide">{ui.crumb((None, "Chit fund safety checklist"))}
<h1>{ui.nw("Chit fund safety checklist")}</h1>
<p class="lede">Tick what you have checked. Your ticks stay in this browser. The score shows how many safeguards are in place and whether a red flag means you should stop.</p>
<div class="cg-score" id="cg-score" role="status" aria-live="polite"><b id="cg-n">0 of {len(CHECKS)}</b> <span id="cg-msg">safeguards checked.</span></div>
<h2>Safeguards to check</h2><ul class="cg-list">{rows}</ul>
<h2>Red flags: tick any that apply</h2><ul class="cg-list">{flags}</ul>
<p><button type="button" class="btn ghost" id="cg-reset">Clear all ticks</button></p>
<h2>Where to complain</h2>
{complain}
<p>We have not listed state Registrar websites because we could not confirm each address. Search for your state’s department of registration or co-operation on its official .gov.in site.</p>
<h2>What the law says</h2>
{law}
{_calc_links(ui)}
<p>Tax on chit gains is in the {ui.tool("chit-fund-tax-guide", "chit fund tax guide")}.</p>
<h2>Sources</h2>{_src_list(ui, [SRC_S21, SRC_S13, SRC_AMEND, SRC_PRS, SRC_ACT, SRC_EGAZ])}
<p>Checked on 10 December 2026. Information, not advice.</p></article>"""
    return dict(rel="chit-fund-safety-checklist/", title=f"Chit fund safety checklist | {ui.C.SITE_NAME}",
                desc="Check a chit fund before you join: registration, commission cap, chit value limits, security, minutes, receipts and red flags. Where to complain.",
                body=body, scripts=("t/chitg-check.js",), css=CSS)


def tools(ui):
    return []


def pages(ui):
    return [tax_page(ui), check_page(ui)]
