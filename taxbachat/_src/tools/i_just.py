"""I just…: what to do about tax after a life event, at i-just/.

A plain page of situations (first job, job change, a sale, a move abroad and the rest), each with two to four short
steps, and each step linking the calculator, tax break, guide or Ask answer that already covers it. It adds no rule and
no figure of its own: rules and amounts stay on the linked pages (which read Budget figures from static/tax.js), so
nothing here goes stale on a Budget change. It is a way in, not a planner: the life events planner
(pro-life-events-plan) does the sums, what-changed-for-me and which-regime-quiz work on your numbers, and the Ask answer
"life-events" is the short version; all are linked from the top of the page.

Links: "b:slug" (a break in data/*.py), "t:slug" (a calculator), "p:rel/|label" (another page), "a:id" (a curated Ask
answer in tools/assistant.py, opened as ask/?q=<its question>), with an optional label after "|". Every link is checked
here at build time and again on the built page by tests/i_just.py. Works without JavaScript: plain anchors (#first-job)."""
from urllib.parse import quote

from tools import assistant as _ask

VERIFIED = "2026-12-22"
REL = "i-just/"

CSS = (".ij-jump{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:6px 16px;list-style:none;"
       "padding:0;margin:14px 0 8px}.ij-jump a{display:inline-block;min-height:40px;line-height:40px}"
       ".ij-s{margin-top:28px;scroll-margin-top:70px;border-top:2px solid var(--ink);padding-top:6px}"
       ".ij-s h2{margin:6px 0 8px}.ij-s h2 a.ij-perm{margin-left:8px;color:var(--muted);text-decoration:none;font-weight:400}"
       ".ij-steps{margin:0;padding-left:1.4em}.ij-steps li{margin:0 0 12px}.ij-steps p{margin:0}"
       ".ij-go{font-size:.94em;margin-top:4px!important}.ij-go a{display:inline-block;margin-right:14px;min-height:32px;line-height:32px}"
       ".ij-top{font-size:.92em;margin-top:6px}")


def situations():
    """(anchor, heading, [(step text, [links])]). Two to four steps each; every step has at least one link."""
    return [
        ("first-job", "I just started my first job", [
            ("Your employer will ask which regime to use for TDS. Work out which suits you; as a salaried person you "
             "can still choose the other one in your return, if you file it on time.",
             ["t:which-regime-quiz", "t:first-job-tax-calculator"]),
            ("Read your payslip and see what you take home after tax and PF.",
             ["t:salary-slip-decoder", "t:in-hand-salary-calculator"]),
            ("If you pay rent and get HRA, it can lower your tax in the old regime. Keep rent receipts.",
             ["b:hra-exemption", "t:hra-calculator", "t:rent-receipt-generator"]),
            ("Check whether you have to file a return, and keep your Form 16 (now Form 130) for it.",
             ["t:must-i-file-itr-checker", "a:form-16", "p:guides/first-job/|Guide: your first job"]),
        ]),
        ("changed-jobs", "I just changed jobs", [
            ("Give your new employer the salary and TDS from the old one. If you don’t, each deducts tax as if it were "
             "your only job, and you may owe tax when you file.",
             ["t:two-employers-tax-calculator", "a:two-employers"]),
            ("Move your PF to the new employer instead of withdrawing it: a withdrawal before five years of service "
             "can be taxed.",
             ["b:transfer-epf-when-changing-jobs", "t:epf-withdrawal-tax-calculator"]),
            ("Check your final settlement from the old employer: leave encashment, gratuity and notice pay.",
             ["t:full-and-final-settlement-calculator", "t:leave-encashment-calculator", "t:gratuity-calculator"]),
            ("When you file, add up both Form 16s and match them against your AIS.",
             ["b:check-ais-and-form-26as", "p:guides/changing-jobs/|Guide: changing jobs"]),
        ]),
        ("bonus-or-hike", "I just got a bonus or a pay rise", [
            ("See how much of the bonus you keep after tax.",
             ["t:bonus-tax-calculator", "a:bonus-tax"]),
            ("Expect more TDS from your pay for the rest of the year; check what your employer will deduct till March.",
             ["t:tds-rest-of-year-calculator", "a:tds-rest"]),
            ("Check the regime again at the new pay. If your income is a little above the limit where the new "
             "regime’s rebate stops, marginal relief may apply.",
             ["t:salary-hike-calculator", "t:old-vs-new|Old vs new regime calculator", "t:marginal-relief-calculator"]),
            ("Arrears for earlier years can push you into a higher slab; relief is available for that.",
             ["b:relief-for-salary-arrears", "t:salary-arrears-relief-calculator"]),
        ]),
        ("sold-shares", "I just sold shares or mutual funds", [
            ("Find out whether the gain is short-term or long-term: it depends on how long you held it.",
             ["b:long-term-holding-periods", "t:capital-gain-type-finder"]),
            ("Work out the tax on the gain, or on a whole year of trades from your broker’s file.",
             ["t:share-capital-gains-calculator", "t:mutual-fund-tax-calculator", "t:capital-gains-statement-analyser"]),
            ("If TDS doesn’t cover the tax, advance tax may be due in the instalment after the sale.",
             ["b:advance-tax", "t:advance-tax-calculator"]),
            ("Use the yearly exemption on long-term gains, set losses off, and carry unused losses forward by filing "
             "on time.",
             ["b:ltcg-exemption-on-shares", "b:tax-loss-harvesting", "b:carry-forward-losses", "a:shares-tax"]),
        ]),
        ("sold-property", "I just sold a house or a plot", [
            ("Work out the gain. If you are a resident and bought before 23 July 2024, you can choose the lower of the "
             "two ways of taxing it.",
             ["t:property-capital-gains-calculator", "b:indexation-choice-on-property", "a:property-gains"]),
            ("You can save the tax on a long-term gain by buying another home or putting the gain in specified bonds, "
             "within the time limits.",
             ["b:section-54-new-house", "b:section-54f-house-from-any-asset", "b:section-54ec-bonds",
              "t:capital-gains-exemption-calculator"]),
            ("Not reinvested by the time your return is due? Deposit the amount in the capital gains account scheme to "
             "keep the exemption.",
             ["b:capital-gains-account-scheme", "a:save-property-gains"]),
            ("Pay advance tax on the gain and check that the buyer’s TDS shows in your AIS. If you are an NRI, the "
             "buyer deducts more, and you can ask for a lower rate.",
             ["b:advance-tax", "b:check-ais-and-form-26as", "b:lower-tds-when-an-nri-sells-property"]),
        ]),
        ("bought-house", "I just bought a house", [
            ("Above a certain price, you as the buyer must deduct TDS from what you pay the seller and deposit it.",
             ["t:property-purchase-tds-calculator"]),
            ("Home-loan interest and principal come off your income, mostly in the old regime.",
             ["b:home-loan-interest-24b", "b:home-loan-principal-and-stamp-duty", "t:home-loan-tax-calculator",
              "a:home-loan-interest"]),
            ("Still being built? Interest before possession is claimed later, in five parts. Bought jointly? Each "
             "co-owner can claim.",
             ["b:pre-construction-interest", "b:joint-home-loan"]),
            ("If you still pay rent elsewhere, or let the new home out, see how HRA and rent fit with the loan.",
             ["b:hra-and-home-loan-together", "t:rental-income-tax-calculator"]),
        ]),
        ("bought-car", "I just bought a car", [
            ("A loan for a car you use yourself gives no deduction. If you use the car for your business or profession, "
             "the business share of the interest and depreciation is an expense.",
             ["a:car-loan", "t:car-loan-tax-calculator"]),
            ("The seller may collect TCS on an expensive car. It counts as tax you have paid: claim it in your return.",
             ["t:tcs-calculator"]),
            ("Through your employer instead? A company car or lease is taxed as a perk, which can cost less in tax than "
             "buying it yourself.",
             ["b:car-from-your-employer", "t:company-car-perquisite-calculator", "t:car-buy-lease-or-cash-calculator"]),
        ]),
        ("tax-notice", "I just got a tax notice", [
            ("Find out what kind of notice it is, what it asks and by when. Check it is genuine on the e-filing "
             "portal before you reply.",
             ["t:notice-explainer", "a:notice"]),
            ("An intimation after your return is processed is the most common one: check its sums against your return.",
             ["t:intimation-143-1-checker"]),
            ("If it is about income in your AIS that is missing from your return, compare the two.",
             ["b:reply-to-a-mismatch-notice", "t:ais-matcher"]),
            ("Fix a mistake on your side with a rectification, a revised return or an updated return.",
             ["b:rectification-request", "t:revised-return-checker", "t:updated-return-calculator"]),
        ]),
        ("retired", "I just retired", [
            ("Check how your gratuity, leave encashment and commuted pension are taxed.",
             ["t:gratuity-calculator", "t:leave-encashment-calculator", "b:commuted-pension"]),
            ("Your PF and NPS at exit: PF after five years of service is tax-free, and part of an NPS lump sum is.",
             ["b:epf-withdrawal-after-five-years", "b:nps-lump-sum-at-60", "a:nps-withdraw"]),
            ("At 60 and over, more breaks apply, and with no business income you may not need to pay advance tax.",
             ["t:senior-citizen-tax-calculator", "b:no-advance-tax-for-seniors", "a:senior-benefits"]),
            ("If your total tax is nil, stop TDS on your deposit interest with a declaration to the bank.",
             ["b:form-15g-15h", "t:form-15g-15h-checker", "p:guides/parents-retirement/|Guide: parents and retirement"]),
        ]),
        ("moved-abroad", "I just became an NRI or moved abroad", [
            ("Your residential status depends on the days you spend in India, counted each tax year.",
             ["t:residential-status-calculator", "t:india-days-tracker", "a:nri-status"]),
            ("Tell your bank: savings accounts become NRO accounts. While you are an NRI, NRE and FCNR interest is "
             "tax-free in India; NRO interest is not.",
             ["t:nre-nro-calculator", "b:nre-and-fcnr-interest", "a:nre-nro"]),
            ("Income taxed in both countries? A tax treaty can give relief or a credit.",
             ["b:dtaa-relief-and-foreign-tax-credit", "t:dtaa-benefit-checker"]),
            ("Moving money out of India has its own limits and paperwork.",
             ["t:repatriation-calculator", "p:guides/working-abroad/|Guide: working abroad"]),
        ]),
        ("returned-to-india", "I just came back to India", [
            ("You may be RNOR (resident but not ordinarily resident) for a while, when most income you earn abroad "
             "stays out of Indian tax.",
             ["b:rnor-status-on-return", "t:rnor-calculator", "a:returning-nri"]),
            ("Plan what to do with NRE deposits, foreign accounts and shares as your status changes.",
             ["t:returning-nri-planner", "p:guides/nris-coming-home/|Guide: NRIs coming home"]),
            ("Once you are ordinarily resident, report foreign assets in your return.",
             ["t:schedule-fa-helper", "a:foreign-shares"]),
            ("A foreign retirement account, such as a 401(k), has its own rule for when it is taxed.",
             ["b:foreign-retirement-accounts-89a", "t:foreign-tax-credit-calculator"]),
        ]),
        ("got-married", "I just got married", [
            ("Gifts you receive on your marriage are tax-free, from anyone. Keep a list of large ones.",
             ["b:gifts-from-relatives", "a:gifts", "t:marriage-expense-planner"]),
            ("Plan your tax as a couple. Income from money you give your spouse to invest is added to yours.",
             ["t:couple-tax-planner", "b:avoid-clubbing-with-your-spouse", "a:clubbing"]),
            ("Add your spouse to your health cover, and buy a home jointly if both of you can claim the loan.",
             ["b:health-insurance-80d", "b:joint-home-loan"]),
        ]),
        ("had-a-child", "I just had a child", [
            ("Add your child to your health insurance; the premium counts towards your 80D (now section 126) claim.",
             ["b:health-insurance-80d", "t:health-insurance-80d-calculator"]),
            ("Savings in your child’s name: Sukanya Samriddhi for a daughter, NPS Vatsalya for any child.",
             ["b:sukanya-samriddhi", "t:sukanya-samriddhi-calculator", "b:nps-vatsalya", "t:nps-vatsalya-calculator"]),
            ("Income from money invested in a minor child’s name is added to a parent’s income.",
             ["t:child-income-clubbing-calculator", "b:minor-child-income-1500|A small exemption per child"]),
            ("Later on, school tuition fees and the children’s education allowance count in the old regime.",
             ["b:childrens-tuition-fees", "b:childrens-education-allowance", "a:tuition"]),
        ]),
        ("gift-or-inheritance", "I just received a gift or an inheritance", [
            ("Check whether the gift is taxable: from a relative it is not; from others above a limit, it is.",
             ["b:gifts-from-relatives", "t:gift-tax-calculator", "a:gifts"]),
            ("Inheriting is not taxed. When you sell, the previous owner’s cost and holding period count.",
             ["b:inherited-property", "a:inherit", "t:property-capital-gains-calculator"]),
            ("Rent or interest the money earns from now on is your income, taxed in your hands.",
             ["t:rental-income-tax-calculator", "t:deposit-interest-tax-calculator"]),
        ]),
        ("started-freelancing", "I just started freelancing", [
            ("You can pay tax on a set share of your receipts instead of keeping full accounts.",
             ["b:presumptive-tax-for-professionals", "t:presumptive-tax-calculator", "t:freelancer-tax-calculator",
              "a:presumptive-pro"]),
            ("No employer deducts tax for you, so advance tax may be due. On presumptive income, once, by 15 March.",
             ["b:one-advance-tax-payment-for-presumptive-tax", "t:advance-tax-calculator"]),
            ("Clients may deduct TDS from your fees. Check it in your AIS; if it is more than your tax, a lower-TDS "
             "certificate helps.",
             ["t:tds-reconciliation", "b:lower-tds-certificate", "a:freelancer-tds"]),
            ("Check whether you need GST registration, and which return form to file.",
             ["t:gst-registration-checker", "t:which-itr-form", "p:guides/freelancers/|Guide: freelancers"]),
        ]),
    ]


def _link(ui, spec):
    """(href, label) for "b:slug", "t:slug", "p:rel/|label" or "a:id", checked against what the build knows."""
    spec, _, label = spec.partition("|")
    kind, key = spec.split(":", 1)
    if kind == "b":
        b = ui.BYSLUG.get(key)
        assert b, f"i-just: no break {key}"
        return b["url"], label or b["name"]
    if kind == "t":
        names = {t["slug"]: t["name"] for t in ui.TOOLS}
        assert key in names or (key in ui.HUB_SLUGS and label), f"i-just: no calculator {key}"
        return f"{ui.BASE}{key}/", label or names[key]
    if kind == "a":
        q = next((x["q"] for x in _ask._QA if x["id"] == key), None)
        assert q, f"i-just: no Ask answer {key}"
        return f"{ui.BASE}ask/?q={quote(q)}", label or f"Ask: {q}"
    assert kind == "p" and label, f"i-just: bad link {spec}"
    return f"{ui.BASE}{key}", label


def pages(ui):
    E = ui.E
    S = situations()
    ids = [s[0] for s in S]
    assert len(ids) == len(set(ids)), "i-just: two situations share an anchor"
    jump = "".join(f'<li><a href="#{a}">{E(h)}</a></li>' for a, h, _ in S)
    secs = []
    for a, h, steps in S:
        assert 2 <= len(steps) <= 4, f"i-just: {a} has {len(steps)} steps"
        lis = []
        for text, links in steps:
            assert links, f"i-just: a step in {a} has no link"
            go = "".join(f'<a href="{E(u)}">{E(lbl)}</a>' for u, lbl in (_link(ui, s) for s in links))
            lis.append(f'<li><p>{E(text)}</p><p class="ij-go">{go}</p></li>')
        secs.append(f'<section class="ij-s" id="{a}" aria-labelledby="ij-h-{a}"><h2 id="ij-h-{a}">{E(h)}'
                    f'<a class="ij-perm" href="#{a}" aria-label="Link to: {E(h)}">#</a></h2>'
                    f'<ol class="ij-steps">{"".join(lis)}</ol>'
                    f'<p class="ij-top"><a href="#ij-list">Back to the list</a></p></section>')
    more = "".join(f'<li><a href="{E(u)}">{E(lbl)}</a>{E(why)}</li>' for (u, lbl), why in (
        (_link(ui, "t:pro-life-events-plan"), ": puts a rupee figure on a job switch, a bonus, a move, a home, "
                                              "a marriage or a baby, from your own pay."),
        (_link(ui, "t:what-changed-for-me"), ": what the new Act changed for you this tax year."),
        (_link(ui, "t:which-regime-quiz"), ": eight questions, then old or new."),
        (_link(ui, "a:life-events|Ask: how do marriage, a baby, a new home or a job change affect my tax?"),
         ", the short answer."),
        (_link(ui, "p:guides/|Guides for your situation"), ": longer guides for first jobs, NRIs, freelancers and more."),
    ))
    body = f"""<article class="bp">{ui.crumb((None, "I just…"))}
<h1>I just…: what to do about tax after a life event</h1>
<p class="lede">Something changed: a new job, a sale, a move, a marriage, a notice. Pick what happened for the few things to do about tax, each with the calculator or page that covers it. Tax year {E(ui.TAX_YEAR)}.</p>
<nav aria-labelledby="ij-list"><h2 id="ij-list">What happened?</h2><ul class="ij-jump">{jump}</ul></nav>
{"".join(secs)}
<section class="ij-s" id="more" aria-labelledby="ij-h-more"><h2 id="ij-h-more">Want the sums, or something else?</h2>
<p>This page only points the way. To work out what a change costs or saves on your own numbers:</p>
<ul class="bullets">{more}</ul></section>
<p class="hint">Checked {E(VERIFIED)}. Rules and amounts are on the linked pages, with their official sources. Information, not advice: for a large sale, a move abroad or a notice, check with a chartered accountant before you act.</p>
</article>"""
    return [dict(rel=REL, title="I just…: what to do about tax after a life event | TaxBachat",
                 desc="First job, new job, bonus, a sale of shares or a house, a move abroad, marriage, a baby or a "
                      "tax notice: what to do about tax, step by step.",
                 body=body, css=CSS, modified=VERIFIED)]


def tools(ui):
    return []  # no calculator: a page of links (pages() above)
