"""Rent agreement draft: a plain, printable draft for a home, with the rent table and the registration rule (round 86 D24, English only).
Script: static/t/rent-agreement.js. Tests: tests/rent_agreement.json. CSS prefix ra-; the printed sheet reuses family_loan.CSS.

Read on India Code (indiacode.gov.in) on 27 December 2026:
  Registration Act, 1908, 17(1)(d): "leases of immovable property from year to year, or for any term exceeding one year, or reserving a yearly rent"
    shall be registered; the proviso lets a state exempt some small leases (terms up to five years and rent up to fifty rupees a year). 18(c): "leases
    of immovable property for any term not exceeding one year" may be registered. 49: an unregistered document that needed registration shall not
    affect the property or "be received as evidence of any transaction affecting such property", with a proviso.
  Transfer of Property Act, 1882, 106: "In the absence of a contract or local law or usage to the contrary", a home lease is month to month,
    ended "by fifteen days' notice", in writing. 107: the same classes of lease "can be made only by a registered instrument".
Not read, so hedged on the page: state amendments, state rent laws, stamp duty rates, deposit limits, whether a renewal clause counts towards the year.

Names, addresses and the visitor's own line are data-nosave and data-noshare. The calculator never reads them: the result holds blanks, and
render() writes the typed words into those blanks with textContent. So links, saved figures, scenarios, copied results and CSV hold none of them."""

from tools.family_loan import CSS as SHEET

SLUG = "rent-agreement-draft-maker"
VERIFIED = "2026-12-27"

LAW = dict(regOver=12, maxMonths=120)   # months: 17(1)(d) "exceeding one year"; an input check, not law
PRIVATE = ("owner", "oaddr", "tenant", "taddr", "prem", "extra")

S17 = ("Registration Act, 1908 (India Code): section 17, documents that must be registered", "https://indiacode.gov.in/handle/123456789/530669")
S18 = ("The same Act: section 18, documents that may be registered", "https://indiacode.gov.in/handle/123456789/530670")
S49 = ("The same Act: section 49, if a document is not registered", "https://indiacode.gov.in/handle/123456789/530701")
T106 = ("Transfer of Property Act, 1882 (India Code): section 106, notice when nothing is agreed", "https://indiacode.gov.in/handle/123456789/535285")
T107 = ("The same Act: section 107, how leases are made", "https://indiacode.gov.in/handle/123456789/535286")

CSS = (SHEET.replace("fl-", "ra-")
       + ".ra-note ol{margin:8px 0;padding-inline-start:22px}.ra-note li{margin:8px 0}.ra-draft{border:1px dashed var(--rule);padding:8px;font-weight:600}"
         ".ra-f{overflow-wrap:anywhere}@media print{body.ra-pg .yrline,body.ra-pg #tlinknote,body.ra-pg #tnext,body.ra-pg #tnx,body.ra-pg #tyl{display:none!important}}")


def tools(ui):
    fs, fld, seg, date = ui.fs, ui.fld, ui.seg, ui.date

    def quiet(html):
        for i in PRIVATE:
            html = html.replace(f'id="{i}"', f'id="{i}" data-nosave', 1)
        return html
    form = quiet(
        fs("The two sides",
           fld("owner", "Owner’s name", "", "", kind="text") + fld("oaddr", "Owner’s address", "", "", kind="text")
           + fld("tenant", "Tenant’s name", "", "", kind="text") + fld("taddr", "Tenant’s present address", "", "", kind="text")
           + fld("prem", "Address of the home being rented", "", "", kind="text"),
           note="These stay on this page: never saved, never in a link. Leave them blank to fill in by hand.")
        + fs("The rent",
             fld("rent", "Rent a month", "", "20,000")
             + fld("dep", "Security deposit", "", "40,000")
             + date("start", "The tenancy starts on")
             + fld("months", "How many months?", "Many people choose 11. See why below", val="11")
             + fld("day", "Rent is due by this day of the month", "1 to 28", val="5"))
        + fs("Rent increase and notice",
             fld("inc", "Increase, %", "0 for none", "0", dec=True)
             + fld("every", "After every how many months?", "", val="12")
             + fld("notice", "Notice to leave, in months", "The same for both sides", val="1")
             + fld("lock", "Months before anyone can leave early", "0 for none", "0"))
        + ui.opt("More terms",
                 seg("maint", "Who pays society maintenance?", [("o", "Owner"), ("t", "Tenant")])
                 + fld("back", "Days to return the deposit", "After the keys are handed back", val="30")
                 + fld("extra", "A line of your own", "Such as pets, parking or painting", "", kind="text")))
    return [dict(
        slug=SLUG, group="money", order=52, who=["tenant", "home"],
        name="Rent agreement draft maker",
        title="Rent agreement format: make a draft",
        blurb="Fill in the rent, deposit, notice and increase to get a plain rent agreement draft to print, with a rent table.",
        desc="Make a plain rent agreement draft for a home: rent, deposit, notice and yearly increase, with a rent table to print. Names stay on "
             "your page. Have a lawyer check it.",
        keywords=["rent agreement", "rent agreement format", "rental agreement", "11 month rent agreement", "house rent agreement", "lease agreement format",
                  "kiraya nama", "rent agreement registration", "rent increase", "security deposit"],
        h1="Rent agreement draft maker",
        lede="Renting a home, or giving one on rent? Fill in what you both agreed and get a plain draft to print and talk over. It is only a draft: "
             "have a lawyer check it before anyone signs.",
        form=form, script="t/rent-agreement.js", scripts=("t/eq-common.js",), data=LAW, css=CSS, layout="stack",
        example={"rent": "20000", "dep": "40000", "start": "2027-04-01", "months": "36", "day": "5", "inc": "5", "every": "12", "notice": "1", "lock": "6"},
        empty="Enter the monthly rent and the start date to see the draft.",
        out_title="Your draft",
        next=[("rent-receipt-generator", "Make rent receipts", "en"),
              ("rent-tds-calculator", "High rent? See if the tenant must cut tax", "en"),
              ("rental-income-tax-calculator", "Owner: the tax on this rent", "en"),
              ("rent-split-and-shared-expense-calculator", "Sharing the flat? Split the rent", "en")],
        assume="A home let for living in, with rent paid every month. Each increase is worked on the rent just before it and rounded to the rupee.",
        small="Information, not advice. A draft to talk over, not a legal document, and not on stamp paper. Names and addresses are never saved or shared.",
        sections=[
            ("Does it have to be registered?", ui.table(["How long", "Central law"], [
                ["One year or less, rent paid monthly", "Section 17 does not make you register it. You may choose to (section 18)"],
                ["More than one year", "Must be registered (section 17 of the Registration Act, 1908)"],
                ["Year to year, or with rent fixed by the year", "Must be registered, whatever the length"],
            ]) + "<p>That is why many agreements run for 11 months. Your state may ask for more than this, even for a short one, so check with the local "
             "registration office. An agreement that had to be registered but was not is mostly no use as proof of the tenancy (section 49).</p>"),
            ("A worked example", "<p>Rent is ₹20,000 a month for 36 months from 1 April 2027, rising 5% after every 12 months.</p>"
             + ui.table(["Months", "Rent a month", "For the year"], [["1 to 12", "₹20,000", "₹2,40,000"], ["13 to 24", "₹21,000", "₹2,52,000"], ["25 to 36", "₹22,050", "₹2,64,600"]])
             + "<p>The total is ₹7,56,600. At 36 months, this agreement must be registered.</p>"),
            ("Before you sign", ui.bullets([
                "<b>Ask about stamp duty.</b> Each state sets its own, and it can depend on the rent, the deposit and the length.",
                "<b>Ask about local rent rules.</b> A state may limit the deposit, the increase or how a tenant can be asked to leave. We have not checked these.",
                "<b>Check who owns the home.</b> See a paper that shows it, such as the property tax bill.",
                "<b>List what is in the home.</b> Write down the fans, lights, keys and meter readings, take photos, and both sign the list.",
                "<b>Pay the deposit through a bank</b> and keep the record.",
            ])),
            ("Questions", ui.faq([
                ("Can I use this draft as it is?", "Treat it as a starting point. Show it to a lawyer, change what does not fit, then ask how to stamp it in your state."),
                ("What if we wrote nothing about notice?", "For a home, section 106 of the Transfer of Property Act, 1882 then treats it as month to month, with 15 days’ written notice. A local law or custom can change that."),
                ("Can we keep renewing 11 months?", "People do. But a promise of renewal written into the agreement could make it count as a longer one. This draft has no automatic renewal. Ask a lawyer if you want one."),
                ("Is a notary stamp the same as registration?", "No. Registration is done at the government’s registration office."),
                ("Do my names go anywhere?", "No. They are only on this page and in what you print or copy with “Copy the draft”. They are not saved, so they go when you close the page."),
            ])),
        ],
        sources=[S17, S18, S49, T106, T107], verified=VERIFIED,
    )]
