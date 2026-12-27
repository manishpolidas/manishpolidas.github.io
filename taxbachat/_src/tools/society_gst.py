"""Is the GST on my society maintenance right? (round 94 F9, English only). Script: static/t/society-gst.js. Tests: tests/society_gst.json.

Read on 27 December 2026:
  Circular 109/28/2019-GST, 22 July 2019 (cbic-gst.gov.in/pdf/circular-cgst-109n.pdf). Item 1: exempt "up to an amount of Rs. 7500 per month per member". Item 2: turnover that "does not
    exceed Rs.20 Lakh in a financial year, it shall not be required to take registration and pay GST even if the amount of maintenance charges exceeds Rs. 7500/-". Item 4: the ceiling
    "shall be applied separately for each residential apartment owned by him". Item 5: above the limit "the entire amount is taxable"; Rs. 9000 means "GST @18% ... on the entire amount".
  CBIC table of GST rates on services (last updated 5 August 2025): Heading 9995, nil "up to an amount of [seven thousand five hundred] rupees per month per member";
    "Services of membership organisations" 9 + 9 = 18.
  GST Council press notes: 54th (PIB 2053233), 55th (CBIC PDF, PIB 2086873), 56th (PIB 2163555), 57th (PIB 2320934): no change to this limit or rate in any of them.
  CGST Act as on 1 November 2026 (India Code): 2(6) turnover includes exempt supplies, leaves out GST; 7(1)(aa) a body and its members are two persons; 22(1) limit; 32(1) an
    unregistered person "shall not collect ... any amount by way of tax". The state limits are G.LIM in static/t/gstb-lib.js.
NOT read: any court or tribunal order. News and law-firm notes report orders both on "only the excess" and on whether a society's charges to members can be taxed at all, and that appeals
are open. The page says that this is not settled and that we could not confirm it."""
from tools.gst_basics import GROUPS

SLUG = "society-maintenance-gst-checker"
VERIFIED = "2026-12-27"

# monthly amount per flat up to which there is no GST (rupees), GST rate in percent, rounding allowance in rupees
RULE = dict(flat=7500, rate=18, tol=1)

RATES = ("CBIC: GST rates on services, Heading 9995 (table last updated 5 August 2025)", "https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html")
C109 = ("CBIC: Circular 109/28/2019-GST, 22 July 2019: GST on monthly charges of a residents’ association", "https://cbic-gst.gov.in/pdf/circular-cgst-109n.pdf")
ACT = ("CGST Act, 2017, as on 1 November 2026 (India Code): sections 2, 7, 22 and 32", "https://indiacode.gov.in/items/1f98f6d0-ec9d-42f0-bd50-dc34d25998e1")
_P = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
C54 = ("Press Information Bureau: 54th GST Council, 9 September 2024", _P + "2053233")
C55 = ("CBIC: 55th GST Council, 21 December 2024", "https://cbic-gst.gov.in/pdf/Press-Release%20-55-GST-Council.pdf")
C56 = ("Press Information Bureau: 56th GST Council, 3 September 2025", _P + "2163555")
C57 = ("Press Information Bureau: 57th GST Council, 8 October 2026", _P + "2320934")

CSS = (".sg-m{width:100%;font:inherit;min-height:15em}.sg-l{margin:6px 0 0;padding-inline-start:20px}.sg-l li{margin:4px 0}"
       ".tt.sg-t th,.tt.sg-t td{text-align:start;white-space:normal}")


def tools(ui):
    fld, sel = ui.fld, ui.sel
    count = lambda *x: fld(*x).replace("<input ", "<input data-nowords ", 1)  # a number of flats or months, not rupees
    lim, rate = ui.inr(RULE["flat"]), RULE["rate"]
    states = [("", "Most states")] + sorted(ui.C.STATES.items(), key=lambda x: x[1])
    form = (ui.fs("Your maintenance bill",
                  fld("charge", "Maintenance for one flat, per month", "Before GST. If you pay every 3 months, divide by 3", "9,000", dec=True)
                  + count("flats", "Flats you own in this society", "With the same monthly charge", "1")
                  + fld("gst", "GST on the bill, per month", "For all your flats together. Leave blank if none", "1,620", dec=True))
            + ui.fs("The society",
                    fld("turn", "Society’s total yearly collection", "Everything it earns in a year, without GST. Leave blank if you do not know", "50,00,000")
                    + sel("reg", "Is the society registered for GST?", [("", "Not sure"), ("yes", "Yes, the bill shows a GST number"), ("no", "No")])
                    + sel("who", "Who sends the bill?", [("soc", "The society or residents’ association"), ("firm", "The builder or a maintenance company")]))
            + ui.opt("More details",
                     count("all", "Total flats in the society", "Used to guess the yearly collection if you left it blank", "100")
                     + sel("state", "State", states)
                     + count("months", "Months GST has been charged", "To add up what you may ask back", "1")))
    return [dict(
        slug=SLUG, group="money", order=50, who=["home", "tenant", "senior"],
        name="Society maintenance GST checker",
        title="Society maintenance: is the GST on it right?",
        blurb="Type your monthly maintenance to see if GST is due, how much, and a note to send to the society’s committee.",
        keywords=["society maintenance gst", "gst on maintenance charges", "7500 maintenance gst", "rwa gst", "housing society gst", "apartment association gst",
                  "two flats maintenance gst", "maintenance above 7500", "society gst number"],
        h1="Is the GST on my society maintenance right?",
        desc=f"Society charging GST on maintenance? See if it is due above {lim} a month, the right amount for one or more flats, and a note to send to the committee.",
        lede=f"There is no GST if maintenance is {lim} a month or less for each flat, or if the society is small. Above both limits, the tax department says {rate}% is due on the whole amount.",
        form=form, script="t/society-gst.js", scripts=("t/gstb-lib.js",), css=CSS, data=dict(RULE, groups=GROUPS),
        example={"charge": "9000", "flats": "1", "gst": "1620", "turn": "5000000", "reg": "yes"},
        empty="Enter the monthly maintenance for one flat.",
        out_title="GST on your maintenance",
        next=[("shop-rent-gst-checker", "GST on shop or office rent: who pays", "en"),
              ("gst-calculator", "Add GST to any price, or take it out", "en"),
              ("rental-income-tax-calculator", "Rent out the flat? Tax on the rent", "en")],
        assume="A housing society or residents’ association that is not run for profit, billing its own members. All your flats have the same charge. A difference of up to ₹1 is treated as rounding.",
        small="Information, not advice. Not connected with the GST department or any society.",
        sections=[
            ("A worked example", "<p>Meera pays ₹9,000 a month for one flat. Her society collects ₹50,00,000 a year and is registered for GST.</p>" + ui.bullets([
                f"₹9,000 is more than {lim}, and ₹50,00,000 is more than ₹20,00,000. So GST is due.",
                f"The tax department’s way: {rate}% of the whole ₹9,000 = <b>₹1,620</b>. Her bill is ₹10,620.",
                f"It is not {rate}% of only the extra ₹1,500, which would be ₹270.",
                f"If she owned two flats at {lim} each, she would pay ₹15,000 and no GST. Each flat is checked on its own."])),
            ("When is GST due?", ui.table(["Maintenance per flat, a month", "Society’s yearly turnover", "GST"], [
                [f"{lim} or less", "Any", "None"],
                [f"More than {lim}", "Up to ₹20 lakh", "None"],
                [f"More than {lim}", "More than ₹20 lakh", f"{rate}% on the whole amount"]], "sg-t")
             + "<p>This is the table in the tax department’s circular of July 2019. In Manipur, Mizoram, Nagaland and Tripura the law sets a lower turnover limit of ₹10 lakh for services, so this page uses that there.</p>"),
            ("What is not settled", "<p>Two points have been disputed.</p>" + ui.bullets([
                f"<b>Whole amount or only the extra?</b> The rate list says no GST “up to an amount of” {lim}. Some read that as a tax only on the part above {lim}. The circular says the whole amount is taxed.",
                "<b>Can a society tax its own members at all?</b> The GST Act says a society and its members count as two separate persons, so it can. That rule has been challenged too."])
             + "<p>News and law-firm notes report court and tribunal orders on both points, some against the department, with appeals still open. We could not read those orders on an official site, so we do not "
             "say who won. This page follows the circular. A society with a lot at stake should ask a GST professional in its state.</p>"),
            ("What to ask the committee", ui.steps([
                ("The turnover", "Ask what the society earned last year and this year. Count maintenance, hall hire, tower rent and other income, not GST."),
                ("The GST number", "A society that is not registered cannot add GST to your bill."),
                ("The working", f"Ask for one line per flat: the charge, whether it is above {lim}, and the GST."),
                ("The credit", "A society that charges GST can claim credit for GST it pays on repairs, pumps, generators and similar. Ask if this has brought your charge down.")])),
            ("Questions", ui.faq([
                ("Is the limit per person or per flat?", "Per flat. The circular says it applies separately to each flat you own."),
                ("My maintenance is exactly ₹7,500. Is there GST?", "No. GST starts only when it is more than that."),
                ("Will GST make a small rise costly?", f"Yes, it can. At {lim} there is no GST. At ₹7,600 the GST is ₹1,368, so the bill jumps to ₹8,968 if the society is above the turnover limit."),
                ("The builder still runs the building. Does the limit help me?", f"The {lim} rule is for a society or other body billing its own members, not run for profit. A builder or company is outside it. Ask them for their GST number and the rate."),
                ("I am a tenant and pay the society directly. Is it the same?", "The rule speaks of members, and the circular does not mention tenants. The society usually bills the flat, so ask how your flat is billed."),
                ("Did the 2025 or 2026 GST changes touch this?", "The notes of the GST Council’s 54th, 55th, 56th and 57th meetings do not list any change to the ₹7,500 limit or to this rate. The rate table we read was last updated on 5 August 2025."),
                ("Can the society take back GST it did not charge earlier?", "That depends on its own rules and its GST position. Ask for the period, the working and the committee’s decision in writing."),
                ("Is anything I type sent anywhere?", "No. The check and the note are made in your browser."),
            ])),
        ],
        sources=[C109, RATES, ACT, C54, C55, C56, C57], verified=VERIFIED,
    )]
