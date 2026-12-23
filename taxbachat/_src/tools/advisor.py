"""The recommendation engine: three calculators that share one engine, static/t/adv-core.js.

missing-tax-benefits   Am I missing any tax benefits? A short questionnaire; the breaks that fit, what each is worth.
deduction-checker      Each deduction you plan to claim, checked against its limit, its shared cap and its regime.
tax-saving-plan        Pick breaks and amounts: tax saved, a monthly amount until 31 March, deadlines, a calendar file.

Names, one-line summaries, deadlines and papers come from the break data (data/*.py) through each page's `data`,
so they stay in step with the break pages. Limits live in adv-core.js and TB.tax.L.
"""
import re
from pathlib import Path

import config as C

CORE = Path(__file__).resolve().parent.parent / "static" / "t" / "adv-core.js"

SOURCES = [
    ("Income Tax Department: Income-tax Act, 2025 and Rules", "https://www.incometaxindia.gov.in/"),
    ("Income-tax e-filing portal: deductions and the regime choice", "https://www.incometax.gov.in/iec/foportal/"),
    ("Income Tax Department: section 134 of the Income-tax Act, 2025 (rent paid with no HRA, was 80GG)",
     "https://www.incometaxindia.gov.in/w/section-134-94"),
    ("TaxGuru: Chapter VI-A deductions reorganised as Chapter VIII of the Income-tax Act, 2025",
     "https://taxguru.in/income-tax/chapter-vi-a-deductions-reorganised-chapter-viii-income-tax-act-2025.html"),
    ("PFRDA: NPS, NPS Vatsalya and the 80CCD deductions", "https://www.pfrda.org.in/"),
    C.NPS_80CCE,
    ("National Savings Institute: PPF, NSC, SCSS and Sukanya Samriddhi", "https://www.nsiindia.gov.in/"),
]
VERIFIED = "2026-12-09"

CSS = """
.adv-cols{columns:2;column-gap:36px}
.adv-cols>.fs,.adv-cols>.opt2{min-width:0;break-inside:avoid;display:block}
.adv-cols>.opt2{margin-top:14px}
.adv-sec{margin-top:22px}
.adv-sec h3{font-size:16.5px;font-weight:700;margin:0;padding-bottom:6px;border-bottom:2px solid var(--ink)}
.adv-in{font-size:14px;color:var(--muted);margin:8px 0 0;line-height:1.45}
.adv-it{padding:12px 0;border-bottom:1px solid var(--hair)}
.tt td:first-child,.tt th:first-child{min-width:150px}
.adv-sm{display:block;font-size:12.5px;font-weight:400;color:var(--muted);margin-top:2px}
.adv-it p{margin:4px 0 0;font-size:14.5px;line-height:1.45}
.adv-it .adv-h{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:4px 14px;margin:0;font-size:15.5px}
.adv-h a,.adv-h span{font-weight:600}
.adv-h b{font-weight:600;color:var(--green);white-space:nowrap}
.adv-it .adv-m{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;font-size:13px;color:var(--muted);margin-top:8px}
.adv-ul{margin-top:8px}
.adv-ul li{font-size:14.5px;line-height:1.45;max-width:86ch}
.adv-go{margin:22px 0 0}
.adv-go .btn{width:100%}
.adv-acts{margin:16px 0 0}
.adv-acts .btn{width:100%}
.adv-find{padding:10px 0 4px}
.adv-q{display:block}
.adv-q span{display:block;font-size:15px;margin-bottom:6px}
.adv-q input{width:100%;height:44px;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper);padding:0 14px;font-size:16px}
.adv-q input:focus{outline:0;border-color:var(--ink);box-shadow:0 0 0 1px var(--ink)}
.adv-res{margin-top:6px;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper)}
.adv-res .small{margin:0;padding:12px 14px}
.adv-add{display:block;width:100%;text-align:left;background:none;border:0;border-bottom:1px solid var(--hair);padding:10px 14px;min-height:44px;cursor:pointer;color:var(--ink);font-size:15px}
.adv-add:last-child{border-bottom:0}
.adv-add:hover,.adv-add:focus{background:var(--face)}
.adv-add b{font-weight:600;display:block}
.adv-add small{display:block;font-size:12.5px;color:var(--muted)}
.adv-chips{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0 4px;font-size:13.5px;color:var(--muted)}
.adv-chip{min-height:40px;padding:0 12px;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper);color:var(--ink);font-size:14px;cursor:pointer}
.adv-chip:hover{border-color:var(--ink)}
.fld.adv-pick{grid-template-columns:minmax(0,1fr)}
.fld.adv-pick select{text-overflow:ellipsis}
@media(max-width:960px){.adv-cols{columns:1}}
"""
PRINT_PLAN = "@media print{#tf,.tprose,.tsrc,.adv-acts{display:none!important}}"


def _slugs(ui):
    """Every open break the engine names, so its name, line, deadline and papers ride along in the page."""
    words = set(re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", CORE.read_text(encoding="utf-8")))
    return [b["slug"] for b in ui.BR if b["slug"] in words and not b["ended"]]


def _data(ui, slugs, need=True):
    b = {}
    for s in slugs:
        x = ui.BYSLUG[s]
        b[s] = [x["name"], x["line"], x["regime"], x["upto"], x["dl"]] + ([x["need"]] if need else [])
    dl = {k: [d["label"], d["long"], d["iso"], d["rail"]] for k, d in ui.DEADLINES.items()}
    return {"b": b, "dl": dl}


def _open(ui):
    """Open breaks in the order of the site's topics, best first within each."""
    out = []
    for tk in ui.C.TOPICS:
        out += [b for b in ui.BR if b["topic"] == tk and not b["ended"]]
    return out


def _picker(ui):
    """The break picker in each plan row: every open break, grouped by topic."""
    E, groups = ui.E, []
    for tk, (tl, _) in ui.C.TOPICS.items():
        items = [b for b in ui.BR if b["topic"] == tk and not b["ended"]]
        if items:
            opts = "".join(f'<option value="{b["slug"]}">{E(b["name"])}{" (old regime)" if b["regime"] == "old" else ""}</option>'
                           for b in items)
            groups.append(f'<optgroup label="{E(tl)}">{opts}</optgroup>')
    return ('<div class="fld adv-pick"><label for="b_{i}">Tax break</label><select id="b_{i}">'
            '<option value="">Pick a tax break</option>' + "".join(groups) + "</select></div>")


def _search_list(ui):
    out = []
    for b in _open(ui):
        tl = ui.C.TOPICS[b["topic"]][0]
        where = {"old": "old regime only", "new": "new regime", "both": "both regimes"}.get(b["regime"], "")
        words = " ".join([b["name"], b["slug"].replace("-", " "), b["old"], b["new"], tl, b.get("short", "") or ""]).lower()
        out.append([b["slug"], b["name"], f"{tl} · {where}", words])
    return out


def tools(ui):
    E, fld, seg, sel, chk, fs, opt = ui.E, ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt
    adv = _slugs(ui)
    base_data = _data(ui, adv)

    # ---------------------------------------------------------------------------------------------- missing
    you = fs("You",
             fld("salary", "Salary for the year", "Gross pay before tax, with any employer NPS. 0 if you have none",
                 "18,00,000", p="salary")
             + seg("regime", "Regime you’re in", [("new", "New"), ("old", "Old")], "The new regime is the default",
                   p="regime")
             + fld("age", "Your age on 31 March 2027", "", "30", p="age")
             + seg("emp", "Your employer", [("pvt", "Private"), ("govt", "Government")])
             + seg("live", "Where you live", [("res", "India"), ("nr", "Abroad"), ("back", "Back lately")],
                   "Back lately: you moved back to India in the last three years")
             + seg("filed", "Filed your 2025-26 return?", [("yes", "Yes"), ("no", "Not yet")]))
    pay = opt("Your pay",
              fld("basic", "Basic pay and DA for the year", "From your payslip. We take half your salary if blank",
                  "half your salary", p="basic")
              + fld("hra", "HRA in your pay for the year", "", "0", p="hra")
              + fld("epf", "Your EPF and VPF for the year", "Your own share. We take 12% of basic if blank",
                    "12% of basic", p="epf")
              + fld("enps", "Employer NPS for the year", "What your employer pays into NPS for you", "0")
              + fld("mealv", "Meal cards for the year", "", "0")
              + fld("phonev", "Phone and internet bills paid back, a year", "", "0")
              + chk("lta", "Your pay includes LTA", "Leave travel allowance"), "Sharper figures")
    home = opt("Rent or a home loan",
               fld("rent", "Rent you pay a year", "", "0", p="rent")
               + seg("city", "City", [("metro", "Metro"), ("other", "Other")],
                     "Metro: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune or Ahmedabad", p="city")
               + chk("parhome", "You live in a home your parents own")
               + fld("home", "Home-loan interest a year", "On a home you live in", "0", p="home")
               + fld("prin", "Home-loan principal a year", "", "0", p="prin")
               + chk("eea", "First home, loan sanctioned April 2019 to March 2022, stamp value up to ₹45 lakh",
                     "For 80EEA (now section 131)"))
    kids = opt("Children",
               seg("kids", "Children", [("0", "None"), ("1", "One"), ("2", "Two"), ("3", "Three+")])
               + fld("fees", "Tuition fees a year", "School, college or university in India; not transport or "
                     "development fees", "0")
               + chk("girl", "A daughter under 10", "For Sukanya Samriddhi")
               + chk("hostel", "A child lives in a hostel"))
    parents = opt("Your parents",
                  seg("par", "Parents you look after", [("none", "No"), ("u60", "Under 60"), ("60", "60 or older")],
                      "60 or older: either parent")
                  + fld("parprem", "Their health insurance you pay, a year", "", "0")
                  + fld("parmed", "Their medical bills you pay, a year", "Counts only if they are 60 or older and "
                        "have no health insurance", "0"))
    ins = opt("Insurance",
              fld("prem", "Health insurance for you, spouse and children, a year", "What you pay yourself, not your "
                  "employer’s group cover", "0")
              + fld("life", "Life insurance premiums a year", "Term, endowment or ULIP", "0"))
    savings = opt("Savings and NPS",
                  fld("c80", "Other 80C savings this year", "PPF, ELSS, tax-saver FD, NSC, Sukanya Samriddhi. 80C is now section 123", "0")
                  + fld("nps", "Your own NPS this year", "Into your Tier I account", "0")
                  + fld("sav", "Savings-account interest a year", "", "0")
                  + fld("fd", "FD and RD interest a year", "", "0"))
    loans = opt("Other loans",
                fld("edu", "Education-loan interest a year", "", "0")
                + fld("ev", "Electric vehicle loan interest a year", "", "0")
                + chk("evok", "EV loan sanctioned between April 2019 and March 2023"))
    gifts = opt("Donations",
                fld("don", "To charities with 80G, a year", "Half counts, within 10% of your income. 80G is now section 133", "0")
                # don100 kept its name when parties got their own field (round 61): a value saved or shared before
                # then, relief funds and parties together, now reads as relief funds.
                + fld("don100", "To PM CARES and other relief funds, a year", "80G at 100%: counts in full; never in "
                      "cash over ₹2,000", "0")
                + fld("ggc", "To political parties or electoral trusts, a year", "80GGC (now section 137): counts in full; nothing in "
                      "cash. It comes off your income before the charities’ 10% limit", "0"))
    health = opt("Disability or serious illness",
                 sel("dis", "A certified disability", [("none", "None"), ("self", "You"), ("dep", "A dependant"),
                                                       ("both", "You and a dependant")])
                 + seg("sev", "Degree", [("40", "40% or more"), ("80", "80% or more")])
                 + fld("ill", "Treatment of a specified disease, a year", "Cancer, kidney failure and others listed "
                       "under 80DDB (now section 128)", "0")
                 + chk("illsr", "The patient is 60 or older"))
    work = opt("Freelance or business",
               fld("biz", "Receipts or turnover a year", "", "0")
               + seg("bizkind", "Kind of work", [("prof", "Profession"), ("trade", "Business")],
                     "Profession: doctor, lawyer, engineer, architect, consultant and the like")
               + fld("bizexp", "Its expenses a year", "Leave blank if you don’t keep track", ""))
    gains = opt("Shares and property",
                fld("ltcg", "Long-term gains on shares and equity funds", "Booked this year", "0")
                + fld("stcg", "Short-term gains on them", "Booked this year", "0")
                + fld("unreal", "Long-term gains not yet booked", "On shares or equity funds held over a year", "0")
                + chk("loss", "Some of your holdings are at a loss")
                + chk("prop", "You sold, or will sell, property or land"))
    missing_form = f'<div class="adv-cols">{you}{pay}{home}{kids}{parents}{ins}{savings}{loans}{gifts}{health}{work}{gains}</div>'

    missing = dict(
        slug="missing-tax-benefits",
        next=[("tax-gap-score", "Your tax gap score out of 100"), ("tax-health-card", "Make a tax health card to share")],
        group="tax",
        also=["filing"],
        order=3,
        name="Am I missing any tax benefits?",
        blurb="Answer a few questions to see the tax breaks that fit you, what each is worth, what to do and by when.",
        keywords=["missed", "missing", "deductions", "checklist", "save tax", "tax saving ideas", "80c", "80d", "hra",
                  "nps", "regime", "recommend"],
        who=["salaried", "tenant", "parents", "home", "senior", "biz"],
        h1="Am I missing any tax benefits?",
        lede="Answer a few questions about your pay, home, family and savings. You’ll see the breaks that fit you, what "
             "each is worth in your regime, what to do and by when, and whether the other regime costs less.",
        form=missing_form,
        layout="stack",
        script="t/adv-missing.js",
        scripts=("t/adv-core.js",),
        data=base_data,
        css=CSS,
        empty="Start with your salary. The more you fill in, the more breaks we can check.",
        assume="Tax year 2026-27, at the rules in force on the date checked. Steps through your employer are assumed to "
               "start next month. Rental income, crypto, foreign income and some perks are left out.",
        example={"salary": "1800000", "basic": "720000", "hra": "360000", "epf": "86400", "rent": "300000",
                 "prem": "15000"},
        related=["section-80c", "nps-extra-50000", "employer-nps-contribution", "health-insurance-80d",
                 "parents-health-insurance-80d", "hra-exemption", "meal-vouchers", "choose-the-cheaper-regime"],
        sections=[
            ("How it works", ui.steps([
                ("Your tax now", "We work out your tax for 2026-27 in the regime you’re in, counting every break "
                 "that what you already pay earns: HRA on your rent, 80C (section 123) for EPF and premiums, 80D (section 126) for health "
                 "insurance and the rest. Income tax itself comes from the same engine as the site’s other "
                 "calculators."),
                ("Each break inside its limit", "Breaks that share a limit count once. EPF, PPF, ELSS, life cover, "
                 "tuition fees and home-loan principal all share 80C’s ₹1.5 lakh, so we add them up to ₹1.5 lakh and "
                 "no further, and say how much is left. Your own NPS gets ₹50,000 more under 80CCD(1B) (section 124)."),
                ("Steps, one after another", "Then we try the steps that could cut your tax: employer NPS, meal "
                 "cards, bill payments, filling what’s left of 80C and ₹50,000 of NPS. Each is worth the tax it "
                 "takes off after the ones before it, so the figures add up and never count a limit twice."),
                ("Both regimes", "We do this in the new and the old regime and show you the cheaper one. Pay changes "
                 "start next month, so this year gets only part of a step’s yearly worth; we show both."),
            ])),
            ("An example", "<p>Priya is 32, works in Bengaluru and is in the new regime. Her salary is ₹18 lakh, with "
             "basic pay of ₹7.2 lakh and HRA of ₹3.6 lakh; she pays ₹3 lakh a year in rent, ₹86,400 into EPF and "
             "₹15,000 for health insurance. She checks on 8 December 2026.</p>" + ui.bullets([
                 "<b>Now:</b> ₹17,25,000 is taxed after the ₹75,000 standard deduction: ₹1,45,000 of tax plus "
                 "₹5,800 cess, <b>₹1,50,800</b>. In the old regime, even with HRA (₹2,28,000), 80C and 80D, she "
                 "would pay ₹2,48,227.",
                 "<b>Employer NPS:</b> 14% of basic is ₹1,00,800 a year. From January that is ₹25,200 this year, "
                 "taxed at 20%: about ₹5,242 less tax.",
                 "<b>Meal cards and bill payments:</b> ₹13,200 and ₹6,000 for January to March: about ₹2,745 and "
                 "₹1,248.",
                 "<b>In all:</b> about <b>₹9,235 less</b> this year, and about ₹34,206 in a full year, with no money "
                 "locked up except the NPS. Filling 80C or buying more cover would save her nothing: those count "
                 "only in the old regime, which still costs more."])),
            ("Common mistakes", ui.bullets([
                "<b>Adding up breaks that share a limit.</b> PPF, ELSS, EPF, life cover, tuition fees and home-loan "
                "principal together count up to ₹1.5 lakh. The extra ₹50,000 for your own NPS is shared with NPS "
                "Vatsalya for a child.",
                "<b>Buying for the tax break in the new regime.</b> 80C, 80D, HRA and interest on a home you live in "
                "count only in the old regime. In the new one, employer NPS, meal cards and bill payments still work.",
                "<b>Leaving it to March.</b> Pay changes start from the month after you ask, so each month you wait "
                "loses a month of their worth. Investments for 80C and NPS can wait until 31 March, but not later.",
                "<b>Not telling your employer.</b> Declare rent, investments and premiums to payroll so less tax is "
                "cut each month. Anything missed can still go in your return.",
                "<b>Claiming without papers.</b> Keep receipts, certificates and Form 114 (once Form 10BE) for donations: claims are "
                "matched against your employer’s records and the AIS."])),
            ("Questions", ui.faq([
                ("Does this send my answers anywhere?", "No. The sums run in your browser and your answers stay "
                 "there. Copy link puts your figures in the link, so share it only with people you trust."),
                ("Why are steps through my employer worth less this year?", "A change to your pay starts next month. "
                 "In December only January, February and March are left in tax year 2026-27, so this year gets a "
                 "quarter of the step’s yearly worth. The full-year figure is what it saves from April."),
                ("Should I change regime?", "If you have no business income you can choose the old or the new "
                 f"regime each year in a return filed on time. With business income you can leave the new regime and "
                 f"come back to it only once. See {ui.brk('choose-the-cheaper-regime')} and "
                 f"{ui.brk('file-on-time-to-keep-old-regime')}."),
                ("What does it leave out?", "Rent you earn, crypto, foreign income and tax paid abroad, agricultural "
                 "income, arrears, LTA and most perks such as a company car. The list under Also check points to the "
                 "pages for those that may apply to you."),
                ("When should I see a chartered accountant?", "If you have business income, sold property or land, "
                 "have income or assets abroad, or your figures differ from your Form 130 (formerly Form 16) or AIS."),
            ])),
        ],
        sources=SOURCES,
        verified=VERIFIED,
    )

    # ---------------------------------------------------------------------------------------------- checker
    c_you = fs("You",
               fld("salary", "Salary for the year", "Gross, before tax", "15,00,000", p="salary")
               + fld("other", "Other income at slab rates", "Freelance profit, rent after its 30% deduction. Add "
                     "interest below", "0")
               + fld("age", "Your age on 31 March 2027", "", "30", p="age")
               + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res")
               + seg("emp", "Your employer", [("pvt", "Private"), ("govt", "Government")]))
    c_rent = fs("Pay and rent",
                fld("basic", "Basic pay and DA for the year", "We take half your salary if blank", "half your salary",
                    p="basic")
                + fld("hra", "HRA in your pay for the year", "0 if your pay has none", "0", p="hra")
                + fld("rent", "Rent you pay a year", "", "0", p="rent")
                + seg("city", "City", [("metro", "Metro"), ("other", "Other")],
                      "Metro: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune or Ahmedabad", p="city")
                + chk("ownhome", "You own a home in the city where you live"))
    c_80c = fs("80C: one ₹1.5 lakh limit",
               fld("epf", "Your EPF and VPF", "", "0", p="epf")
               + fld("ppf", "PPF", "", "0")
               + fld("elss", "ELSS funds", "", "0")
               + fld("life", "Life insurance premiums", "", "0")
               + fld("sa", "Sum assured on those policies", "Only life-insurance and ULIP premiums up to 10% of it count", "0")
               + fld("fees", "Children’s tuition fees", "", "0")
               + seg("kids", "Children the fees are for", [("2", "One or two"), ("3", "Three or more")])
               + fld("prin", "Home-loan principal", "", "0", p="prin"))
    c_more = opt("More 80C",
                 fld("nsc", "NSC", "", "0") + fld("tsfd", "Tax-saver FD", "", "0")
                 + fld("ssy", "Sukanya Samriddhi", "", "0") + fld("scss", "SCSS", "", "0")
                 + fld("stamp", "Stamp duty and registration on a new home", "", "0")
                 + fld("ulip", "ULIP premiums", "", "0") + fld("c80ccc", "Pension plans (80CCC)", "", "0")
                 + fld("nps1", "Your NPS under 80CCD(1)", "Counts inside 80C", "0"))
    c_nps = fs("NPS",
               fld("nps1b", "Your own NPS, the extra ₹50,000", "80CCD(1B)", "0")
               + fld("vats", "NPS Vatsalya for a child", "Shares the same ₹50,000", "0")
               + fld("enps", "Employer NPS", "80CCD(2), the one deduction that works in both regimes", "0"))
    c_80d = fs("Health, 80D",
               fld("d80s", "Health insurance for you, spouse and children", "", "0")
               + chk("spsen", "Spouse 60 or older", "Raises this limit to ₹50,000, as your own age 60 does")
               + fld("d80sc", "Check-ups for you and your family", "", "0")
               + fld("smed", "Medical bills for you or your spouse", "Only for someone 60 or older with no health insurance", "0")
               + fld("d80p", "Your parents’ health insurance", "Not parents-in-law", "0")
               + fld("d80pc", "Your parents’ check-ups", "", "0")
               + fld("pmed", "Your parents’ medical bills", "Only for a parent 60 or older with no health insurance", "0")
               + seg("page", "Your parents’ age", [("u60", "Under 60"), ("60", "Either is 60+")])
               + chk("cash80d", "Some premium was paid in cash"))
    c_loans = opt("Loans",
                  fld("home", "Home-loan interest", "On a home you live in", "0", p="home")
                  + chk("eeaok", "First home, loan sanctioned April 2019 to March 2022, stamp value up to ₹45 lakh",
                        "80EEA")
                  + fld("edu", "Education-loan interest", "", "0")
                  + fld("ev", "Electric vehicle loan interest", "", "0")
                  + chk("evok", "EV loan sanctioned between April 2019 and March 2023"))
    c_don = opt("Donations",
                fld("g50", "To charities with 80G", "Half counts, within 10% of income", "0")
                + fld("g100", "To PM CARES and other relief funds", "Counts in full", "0")
                + fld("ggc", "To political parties", "80GGC (now section 137): counts in full, never in cash", "0")
                + chk("gcash", "Over ₹2,000 of it was given in cash"))
    c_int = opt("Interest",
                fld("sav", "Savings-account interest", "", "0")
                + fld("fd", "FD and RD interest", "", "0"))
    c_dis = opt("Disability and illness",
                seg("u80", "Your own disability", [("none", "None"), ("40", "40%+"), ("80", "80%+")])
                + seg("dd80", "A dependant’s disability", [("none", "None"), ("40", "40%+"), ("80", "80%+")])
                + fld("ddb", "Treatment of a specified disease", "80DDB: cancer, kidney failure and others", "0")
                + fld("ddbins", "Insurance paid for that treatment", "", "0")
                + chk("ddbsr", "The patient is 60 or older"))
    check_form = f'<div class="adv-cols">{c_you}{c_rent}{c_80c}{c_more}{c_nps}{c_80d}{c_loans}{c_don}{c_int}{c_dis}</div>'

    checker = dict(
        slug="deduction-checker",
        next=[("missing-tax-benefits", "Am I missing any tax benefits?"), ("tax-gap-score", "Your tax gap score out of 100")],
        group="tax",
        also=["filing"],
        order=31,
        name="Deduction checker",
        blurb="Check each deduction you plan to claim against its limit and regime, with overlaps flagged and the tax "
              "each regime saves.",
        keywords=["deductions", "80c limit", "80d limit", "80ccd", "80g", "80tta", "80ttb", "80gg", "overlap", "proof",
                  "investment declaration", "form 12bb"],
        who=["salaried", "parents", "give", "senior"],
        h1="Deduction checker",
        lede="Enter what you plan to claim this year. Each item is checked against its limit, the limit it shares and "
             "the regime it works in. You’ll see what counts and why, the papers to keep, and the tax saved in each "
             "regime.",
        form=check_form,
        layout="stack",
        script="t/adv-check.js",
        scripts=("t/adv-core.js",),
        data=base_data,
        css=CSS,
        empty="Enter your salary and what you plan to claim.",
        assume="Tax year 2026-27. Each item counts once, inside its own limit and any it shares; what is over a limit "
               "is shown but not counted.",
        example={"salary": "1500000", "epf": "72000", "ppf": "100000", "life": "20000", "d80s": "30000"},
        related=["section-80c", "nps-extra-50000", "health-insurance-80d", "parents-health-insurance-80d",
                 "donations-80g", "savings-interest-80tta", "home-loan-interest-24b", "hra-exemption"],
        sections=[
            ("How it works", ui.steps([
                ("Enter what you plan to claim", "Amounts for the whole of tax year 2026-27, including what payroll "
                 "has already counted."),
                ("Each item against its own limit", "Life cover counts up to 10% of the sum assured, 80D up to "
                 "₹25,000 (₹50,000 at 60), employer NPS up to 14% of basic pay in the new regime and 10% in the old, "
                 "and so on."),
                ("Shared limits counted once", "All the 80C items share ₹1.5 lakh; your NPS and NPS Vatsalya share "
                 "₹50,000; check-ups share ₹5,000 inside 80D. Where your own NPS can go under two sections, we put "
                 "it where it gives you most."),
                ("Tax in both regimes", "We work out your tax with and without the deductions in each regime, so you "
                 "see what they are worth and which regime is cheaper with them."),
            ])),
            ("An example", "<p>Ravi is 40 and earns ₹15 lakh. He plans EPF of ₹72,000, PPF of ₹1,00,000, life cover "
             "of ₹20,000 and health insurance of ₹30,000.</p>" + ui.bullets([
                 "<b>80C:</b> his items add up to ₹1,92,000, but only <b>₹1,50,000</b> counts.",
                 "<b>80D:</b> under 60 his limit is ₹25,000, so ₹5,000 of the ₹30,000 doesn’t count.",
                 "<b>Old regime:</b> ₹1,75,000 counts and takes his tax from ₹2,57,400 to <b>₹2,02,800</b>, "
                 "a saving of ₹54,600.",
                 "<b>New regime:</b> none of it counts, and his tax is <b>₹97,500</b>: still ₹1,05,300 less than "
                 "the old regime with every deduction. The checker shows that before he locks money away for a "
                 "deduction he won’t use."])),
            ("Common mistakes", ui.bullets([
                "<b>More than ₹1.5 lakh under 80C.</b> EPF often uses most of it already.",
                "<b>Parents-in-law under 80D.</b> Only your own parents count; your spouse can claim for theirs.",
                "<b>FD interest under 80TTA.</b> Only savings-account interest counts, up to ₹10,000. Residents of 60 "
                "or more use 80TTB instead, which covers deposits too.",
                "<b>HRA and 80GG together.</b> 80GG is only for people with no HRA in their pay.",
                "<b>Cash.</b> Health insurance paid in cash gets nothing (check-ups can be in cash), a cash donation "
                "over ₹2,000 gets nothing, and a political donation in cash gets nothing at all.",
                "<b>80EEA for a new home loan.</b> Only loans sanctioned between April 2019 and March 2022 qualify."])),
            ("Questions", ui.faq([
                ("Which deductions work in the new regime?", "Employer NPS under 80CCD(2), up to 14% of basic pay, "
                 "and the ₹75,000 standard deduction, plus a few for special cases such as the Agniveer Corpus Fund. "
                 "80C, 80D, HRA, interest on a home you live in and the rest are old regime only."),
                ("My employer has counted some of these already. What do I enter?", "The full year’s amounts. Your "
                 "Form 130 (formerly Form 16) shows what payroll counted; what it missed you can still claim in your "
                 "return."),
                ("Do I need to send the papers with my return?", "No, but keep them for at least six years: the tax "
                 "department can ask for them, and your employer may ask for them before it counts a deduction."),
                ("Why do the sections have two numbers?", "The Income-tax Act, 2025 replaced the 1961 Act from 1 April 2026 and "
                 "renumbered the sections. 80C is now section 123, 80CCD is 124, 80D is 126, 80DD is 127, 80DDB is 128, "
                 "80E is 129, 80EEA is 131, 80G is 133, 80GG is 134, 80GGC is 137, 80TTA and 80TTB are 153 and 80U is 154. "
                 "Your employer’s forms and most advisers still use the old numbers."),
                ("Why is my interest added to my income?", "Interest is taxable income. 80TTA and 80TTB take part of it "
                 "off again, so we add it in both regimes to keep the comparison fair."),
            ])),
        ],
        sources=SOURCES,
        verified=VERIFIED,
    )

    # ---------------------------------------------------------------------------------------------- plan
    chips = [("ppf", "PPF"), ("elss", "ELSS"), ("nps-extra-50000", "NPS ₹50,000"), ("health-insurance-80d",
             "Health insurance"), ("parents-health-insurance-80d", "Parents’ insurance"),
             ("employer-nps-contribution", "Employer NPS"), ("tax-saver-fd", "Tax-saver FD"),
             ("donations-80g", "Donations")]
    find = ('<div class="adv-find"><label class="adv-q"><span>Find a tax break</span><input type="search" '
            'data-kind="text" placeholder="PPF, rent, NPS, 80D…" autocomplete="off" enterkeyhint="search"></label>'
            '<div class="adv-res" hidden></div><p class="adv-chips"><span>Popular:</span>'
            + "".join(f'<button type="button" class="adv-chip" data-add="{s}">{E(t)}</button>' for s, t in chips)
            + "</p></div>")
    p_you = fs("You",
               fld("salary", "Salary for the year", "Gross, before tax", "15,00,000", p="salary")
               + fld("other", "Other income at slab rates", "Freelance profit, rent after its 30% deduction", "0")
               + seg("regime", "Regime you’ll use", [("new", "New"), ("old", "Old")], p="regime")
               + fld("age", "Your age on 31 March 2027", "", "30", p="age")
               + seg("par", "Parents’ health insurance", [("none", "None"), ("u60", "Under 60"), ("60", "60 or older")],
                     "The limit is ₹50,000 if either parent is 60 or older"))
    p_more = opt("More about you",
                 fld("basic", "Basic pay and DA for the year", "For the employer NPS limit; we take half your salary "
                     "if blank", "half your salary", p="basic")
                 + seg("emp", "Your employer", [("pvt", "Private"), ("govt", "Government")])
                 + seg("res", "Where you live for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res")
                 + seg("ddbpt", "80DDB (now section 128) treatment is for", [("self", "You"), ("u60", "Someone under 60"),
                                                          ("60", "Someone 60 or older")],
                       "The ₹1 lakh limit goes by the patient’s age, not yours"))
    rows = ui.rep("p", "Your plan", _picker(ui)
                  + fld("amt_{i}", "Amount for the year", "What you’ll put in, pay or claim", "0")
                  + fld("paid_{i}", "Paid so far", "Since 1 April 2026", "0"),
                  label="Break", add="Add another break", least=1, most=30,
                  note="Rows fill their limits in this order. Your plan is saved in this browser.")
    plan_form = (f'<div class="adv-cols">{p_you}{p_more}</div>' + fs("Add tax breaks", find) + rows)
    plan_data = _data(ui, [b["slug"] for b in _open(ui)], need=False)
    plan_data["list"] = _search_list(ui)

    plan = dict(
        slug="tax-saving-plan", rbar=True,
        group="tax",
        also=["invest"],
        order=32,
        name="Tax-saving plan",
        blurb="Pick the breaks you’ll use and how much: see the tax saved, what to put in each month until 31 March, "
              "and every deadline.",
        keywords=["plan", "investment plan", "monthly", "sip", "deadline", "31 march", "calendar", "80c", "nps",
                  "printable"],
        who=["salaried", "inv"],
        h1="Tax-saving plan",
        lede="Search the tax breaks, add the ones you’ll use and set an amount for each. You’ll see what counts, the "
             "tax it saves, how much to put in each month until 31 March and every deadline. Print it, download it or "
             "add the dates to your calendar.",
        form=plan_form,
        layout="stack",
        script="t/adv-plan.js",
        scripts=("t/adv-core.js",),
        data=plan_data,
        css=CSS + PRINT_PLAN,
        empty="Enter your salary, then add the tax breaks you plan to use.",
        out_title="Your plan for tax year 2026-27",
        assume="Rows fill their limits in the order listed, and a shared limit counts once. Monthly amounts spread "
               "what is still to pay over the months left until 31 March 2027.",
        example={"salary": "1500000", "regime": "old", "b_1": "ppf", "amt_1": "100000", "b_2": "nps-extra-50000",
                 "amt_2": "50000"},
        related=["section-80c", "ppf", "elss", "tax-saver-fd", "nps-extra-50000", "health-insurance-80d"],
        sections=[
            ("How it works", ui.steps([
                ("Pick your breaks", "Search by name or section (80C, 80D, NPS; now sections 123, 126 and 124) or tap a popular one. Each goes in "
                 "as a row of your plan."),
                ("Set amounts", "For each, what you’ll put in, pay or claim for the year, and what you have paid "
                 "since April. A newly picked break starts with what is left of its limit."),
                ("Limits filled once, in order", "Rows that share a limit fill it in the order you list them, so "
                 "PPF and ELSS together never count past 80C’s ₹1.5 lakh. Each row shows what counts and the tax it "
                 "saves after the rows above it."),
                ("A month at a time", "What is still to pay is spread over the months left until 31 March, with a "
                 "calendar file for each month and each deadline."),
            ])),
            ("An example", "<p>Anita is in the old regime and earns ₹15 lakh. On 8 December she plans ₹1,00,000 in "
             "PPF and ₹50,000 in NPS, and has paid nothing yet.</p>" + ui.bullets([
                 "<b>What counts:</b> ₹1,00,000 under 80C (section 123) and ₹50,000 under 80CCD(1B) (section 124), ₹1,50,000 in all.",
                 "<b>Tax:</b> from ₹2,57,400 to ₹2,10,600, <b>₹46,800 less</b>: 30% plus 4% cess on ₹1.5 lakh.",
                 "<b>A month:</b> four months are left, December to March, so <b>₹37,500 a month</b>.",
                 "<b>In the new regime</b> the same plan saves nothing, and her tax would be ₹97,500. Worth knowing "
                 "before she locks the money away."])),
            ("Common mistakes", ui.bullets([
                "<b>Planning for the wrong regime.</b> Most of these count only in the old regime: the plan shows "
                "both, so check which is cheaper with your plan.",
                "<b>Overfilling a shared limit.</b> PPF, ELSS, life cover and EPF share ₹1.5 lakh; EPF may fill much "
                "of it already, so add it as a row first.",
                "<b>Waiting for March.</b> Your employer will ask for proofs, often in January or February. Miss "
                "that and more tax is cut from your pay, though you can still claim in your return.",
                "<b>Paying premiums or donations in cash.</b> Cash premiums don’t count for 80D and cash donations "
                "over ₹2,000 get nothing."])),
            ("Questions", ui.faq([
                ("Where is my plan kept?", "In this browser, on this device. Come back any time and it will be "
                 "here. Copy link puts your plan in a link you can open elsewhere; Start again clears it."),
                ("Can I print it?", "Yes: Print or save as PDF gives a clean page with the plan, and Download CSV "
                 "opens in Excel. Add the dates to your calendar for a reminder before each one."),
                ("Does the order of rows matter?", "Only when rows share a limit: the first rows fill it first. "
                 "The total saved doesn’t change; what each row is credited with does."),
                ("What about breaks marked Not counted?", "Those are things to do or check, like advance tax or a "
                 "belated return. Their effect on tax isn’t worked out here; open each one’s page."),
            ])),
        ],
        sources=SOURCES,
        verified=VERIFIED,
    )
    return [missing, checker, plan]
