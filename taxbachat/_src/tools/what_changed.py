"""What changed for me in 2026-27: a personal summary of the new-Act changes, built from what the person enters or has saved."""
import config as C
from tools import _next_year as NY
from tools import tax_calendar as _cal

SLUGS = [
    "standard-deduction", "hra-exemption", "section-80c", "health-insurance-80d", "employer-nps-contribution",
    "nps-extra-50000", "home-loan-interest-24b", "donations-80g", "education-loan-interest-80e", "savings-interest-80tta",
    "deposit-interest-for-seniors-80ttb", "presumptive-tax-for-small-business", "presumptive-tax-for-professionals",
    "ltcg-exemption-on-shares", "long-term-holding-periods", "30-percent-deduction-on-rent", "meal-vouchers",
    "childrens-education-allowance", "rebate-87a-new-regime", "choose-the-cheaper-regime", "form-15g-15h",
    "advance-tax", "check-ais-and-form-26as", "relief-for-salary-arrears",
]


def _data(ui):
    sec = {}
    for s in SLUGS:
        b = ui.BYSLUG.get(s)
        if b:
            sec[s] = [b["name"], b["old"], b["new"], b["regime"]]
    dl = []
    for x in _cal.items():
        if x["iso"] >= "2026-06-01" and x["kind"] != "gst":
            lk = x["link"]
            dl.append([x["iso"], x["id"], x["title"], x["who"], x["status"], bool(x["approx"]),
                       lk[1] if lk else "", lk[2] if lk else ""])
    return dict(sec=sec, dl=dl)


def tools(ui):
    fld, seg, chk, fs, opt = ui.fld, ui.seg, ui.chk, ui.fs, ui.opt
    form = (
        fs("About you",
           fld("salary", "Salary", "Gross, a year", "15,00,000", p="salary")
           + fld("age", "Your age on 31 March", "", "30", p="age")
           + seg("regime", "Regime you use now", [("new", "New"), ("old", "Old")], p="regime"),
           "Fill what you have. Anything saved in My TaxBachat is already here.")
        + opt("Other income",
              fld("other", "Interest, rent after the 30% cut, other income", "A year, taxed at slab rates", "0")
              + fld("ltcg", "Long-term gains on listed shares and equity funds", "A year", "0")
              + fld("stcg", "Short-term gains on listed shares and equity funds", "A year", "0")
              + fld("biz", "Business or professional receipts", "Gross, under the presumptive scheme", "0")
              + seg("bt", "Kind of work", [("prof", "Profession (50%)"), ("d", "Business, mostly digital (6%)"), ("c", "Business, mostly cash (8%)")]),
              "Leave blank what you do not have.")
        + opt("Home, rent and savings",
              fld("rent", "Rent you pay", "A year", "0", p="rent")
              + fld("hra", "HRA exemption", "A year, if you claim it", "0", p="hra")
              + fld("home", "Home-loan interest", "A year", "0", p="home")
              + fld("d80c", "80C (now 123): PPF, ELSS, life insurance, EPF", "", "0")
              + fld("d80d", "80D (now 126): health insurance", "", "0")
              + fld("nps1b", "NPS you pay yourself (80CCD(1B), now 124)", "", "0")
              + fld("nps2", "NPS your employer pays", "", "0")
              + fld("d80g", "Donations (80G, now 133)", "", "0")
              + fld("d80e", "Education-loan interest (80E, now 129)", "", "0")
              + chk("kids", "I get a children’s education allowance")
              + chk("perq", "My employer gives meal coupons, gifts, a car or a loan"),
              "Only the old regime allows most of these.")
        + fs("The card", chk("showfig", "Show my tax figure on the share card", "Off: the card shows no personal number"))
    )
    srcs = [
        ("Income Tax Department: press release, Income-tax Act, 2025 comes into force from 1 April 2026", 
         "https://www.incometaxindia.gov.in/documents/d/guest/press-release-income-tax-act-2025-comes-into-force-from-01-april-2026-pdf"),
        ("Income Tax Department: Form 121 FAQs", "https://www.incometaxindia.gov.in/documents/d/guest/form-121-faqs"),
        ("Form 130, the TDS certificate for salary (PDF)", "https://www.incometaxindia.gov.in/documents/d/guest/form-no-130-1"),
        ("Income-tax Rules, 2026 (Notification 20 March 2026)", "https://www.incometaxindia.gov.in/en/income-tax-rule-2026"),
    ]
    return [dict(
        slug="what-changed-for-me",
        group="tax",
        order=15,
        name="What changed for me in 2026-27",
        blurb="Your tax in 2025-26 and 2026-27 side by side, the new section numbers for what you claim, the forms you will see and your deadlines.",
        desc="What changed for me in 2026-27: tax in 2025-26 and 2026-27 side by side, new section numbers for what "
             "you claim, the forms you will see and your deadlines.",
        keywords=["what changed", "2026-27", "income-tax act 2025", "new section numbers", "form 130", "my tax", "new act"],
        h1="What changed for me in 2026-27",
        lede="The Income-tax Act, 2025 applies from tax year 2026-27. Enter a few facts, or use what My TaxBachat has saved, "
             "and see only the changes that touch you.",
        form=form,
        script="t/wc-me.js",
        scripts=("t/dg-lib.js",),
        data=_data(ui),
        example={"salary": "1800000", "age": "35", "regime": "old", "rent": "300000", "hra": "120000", "home": "200000",
                 "d80c": "150000", "d80d": "25000", "nps1b": "50000", "kids": True},
        layout="stack",
        out_title="Your 2026-27",
        empty="Enter your salary or other income to see what changed for you.",
        related=["choose-the-cheaper-regime", "standard-deduction"], also=["filing"],
        sections=NY.section(ui) + [
            ("How to read it", "<p>Slabs, the standard deduction and the rebate are the same in 2025-26 and 2026-27, so the tax on the same income "
             "is usually the same. What changed is the law itself: section numbers, form names and some tax-free limits. "
             f"The full list is on the {ui.tool('changes', 'changes page')}.</p>"),
            ("Questions", ui.faq([
                ("Is my tax higher in 2026-27?", "Not because of the slabs: they are unchanged. A figure can differ only if your own income or claims differ."),
                ("Which forms are renamed?", "Form 16 is Form 130, Form 12BB is Form 124, Forms 15G and 15H are Form 121 and Form 13 is Form 128, per this site’s changes page. "
                 "Check the name on the e-filing portal before you rely on any other form number."),
                ("Is my data sent anywhere?", "No. The sums run in your browser and nothing is uploaded."),
            ])),
        ],
        sources=srcs + [C.NPS_80CCE],
        verified="2026-12-11",
        assume="Information, not advice. A resident taxed on the income you enter; employer NPS is taken as within its limit and home-loan interest "
               "as a self-occupied home. Presumptive profit uses the usual 50%, 6% and 8% rates. Not an official source: check the e-filing portal.",
        css=".wc-s{border-left:4px solid var(--rule);padding:.4rem .8rem;margin:.5rem 0;background:var(--face)}.wc-s p{margin:.2rem 0}"
            ".wc-d li{margin:.3rem 0}.wc-no{color:var(--muted)}",
    )]
