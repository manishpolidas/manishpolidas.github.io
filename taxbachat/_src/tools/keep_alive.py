"""PPF and Sukanya Samriddhi "keep it alive before 31 March" checker: the yearly minimum, what reviving a lapsed account
costs, and a 31 March reminder. Script: static/t/keep-alive.js. See _src/TOOLS.md.

The minimums and the 15-year deposit period come from the existing scheme dicts (tools/schemes_retire.py PPF,
tools/schemes_save.py DATA["ssy"]). The revival rules were read on 18 December 2026 in the gazette text of each scheme
on India Post's site (sources below):
- PPF Scheme, 2019, para 6(2): "may be revived during its maturity period on payment of a fee of fifty rupees along with
  arrears of minimum deposit of five hundred rupees for each year of default". The arrears are per year; whether the
  ₹50 fee is once or per year is not clear from the wording, so the page hedges it and shows no PPF revival total
  (VERIFY.md row 38).
- Sukanya Samriddhi Account Scheme, 2019, para 4(4): "may be regularised any time till completion of a period of fifteen
  years from the date of opening of account on payment of a penalty of fifty rupees for each year of default along with
  the minimum annual deposit in respect of the defaulted years". Confirmed, so the page shows the figure.
"""
from tools.schemes_retire import PPF
from tools.schemes_save import DATA as SAVE

VERIFIED = "2026-12-18"
SSY = SAVE["ssy"]
PPF_PDF = "https://www.indiapost.gov.in/documents/offerings/schemesandservices/posb/PublicProvidentFundScheme2019English.pdf"
SSY_PDF = "https://www.indiapost.gov.in/documents/offerings/schemesandservices/posb/SukanyaSamriddhiAccountScheme2019English.pdf"

# Read from the two scheme texts above. ppfFeeSure is False: the PPF fee's wording does not say once or per year.
KA = dict(
    ppf=dict(min=PPF["min"], max=PPF["max"], fee=50, feeSure=False, most=15),
    ssy=dict(min=SSY["min"], max=SSY["max"], penalty=50, payYears=SSY["payYears"]),
)


def tools(ui):
    fld, chk, fs = ui.fld, ui.chk, ui.fs
    inr = ui.inr
    p, s = KA["ppf"], KA["ssy"]
    # round-94 F35: two ticks first; keep-alive.js shows #ppfmore and #ssymore once their account is ticked. "Paid so far"
    # is in English on every language version, and blank leaves the result as it was.
    paid = lambda fid, who: ('<div lang="en-IN">' + fld(fid, f"{who}: paid in since 1 April", "Optional. Gives you what is still due") + "</div>")
    form = (
        fs("PPF", chk("ppf", "I have a PPF account") + '<div id="ppfmore" hidden>' + paid("ppf_paid", "PPF")
           + fld("ppf_miss", "PPF: tax years with no deposit", f"Past years (April to March) in which less than {inr(p['min'])} went in. "
                 "0 if none. Don’t count this year", "0", dec=True) + "</div>")
        + fs("Sukanya Samriddhi", chk("ssy", "I have a Sukanya Samriddhi account") + '<div id="ssymore" hidden>' + paid("ssy_paid", "Sukanya")
             + fld("ssy_miss", "Sukanya: tax years with no deposit", f"Past years in which less than {inr(s['min'])} went in. 0 if none", "0", dec=True)
             + fld("ssy_yrs", "Full years since the account was opened", "From the passbook. Needed if you missed a year", "0", dec=True) + "</div>")
    )
    return [dict(
        slug="ppf-ssy-keep-alive-checker",
        group="schemes", also=["family"], order=62,
        name="PPF and Sukanya keep-alive checker",
        blurb="The minimum to put in by 31 March so a PPF or Sukanya Samriddhi account doesn’t lapse, and what reviving a lapsed one costs.",
        keywords=["ppf minimum deposit", "ppf discontinued", "revive ppf account", "ppf penalty", "sukanya minimum deposit",
                  "sukanya default", "ssy penalty", "ssy revive", "inactive ppf", "31 march deposit reminder"],
        h1="Keep your PPF and Sukanya Samriddhi alive before 31 March",
        lede=f"A PPF account needs at least {inr(p['min'])} and a Sukanya Samriddhi account at least {inr(s['min'])} in every tax year, "
             "or it lapses. Tick your accounts to see what is still due and by when.",
        form=form,
        script="t/keep-alive.js", rbar=True,
        data=KA,
        example={"ppf": True, "ppf_miss": "0", "ssy": True, "ssy_miss": "2", "ssy_yrs": "6"},
        empty="Choose PPF or Sukanya Samriddhi to start.",
        out_title="What to pay by 31 March",
        related=["ppf", "sukanya-samriddhi", "section-80c"],
        assume="Counts whole tax years (April to March) with less than the minimum. Figures are the scheme rules as published; "
               "your post office or bank works out the exact sum when you apply.",
        sections=[
            ("The rules this page uses", ui.table(["", "PPF", "Sukanya Samriddhi"], [
                ["Minimum each tax year", inr(p["min"]), inr(s["min"])],
                ["Most in a tax year", inr(p["max"]), inr(s["max"])],
                ["Miss the minimum", "The account is “discontinued”: no loans or part withdrawals until it is revived",
                 "The account is “under default”"],
                ["To put it right", f"Revive it before it matures: {inr(p['min'])} for each year missed, plus a fee of {inr(p['fee'])}",
                 f"Regularise it within {s['payYears']} years of opening: {inr(s['min'])} for each year missed plus a "
                 f"{inr(s['penalty'])} penalty for each year missed"],
                ["Left as it is", "The balance keeps earning interest, but you can’t open another PPF account until it is closed after maturity",
                 f"After {s['payYears']} years it can’t be regularised; the whole balance still earns interest until closure"],
            ])),
            ("Is the PPF fee ₹50 once, or for each year?", ui.bullets([
                "The PPF Scheme, 2019 says a discontinued account “may be revived during its maturity period on payment of a fee of "
                "fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”.",
                f"The {inr(p['min'])} for each year missed is clear. The wording does not say plainly whether the {inr(p['fee'])} fee "
                "is paid once or for each year, so this page shows the missed deposits but no "
                "PPF total: check the fee with your post office or bank.",
                "The Sukanya Samriddhi text is clear: “a penalty of fifty rupees for each year of default”, so its total is shown.",
            ])),
            ("Worked examples", ui.bullets([
                f"Sukanya, two years missed, opened six years ago: 2 × {inr(s['min'])} = {inr(2 * s['min'])} missed deposits, "
                f"2 × {inr(s['penalty'])} = {inr(2 * s['penalty'])} penalty, so {inr(2 * (s['min'] + s['penalty']))} to regularise, "
                f"plus {inr(s['min'])} for this year: {inr(3 * s['min'] + 2 * s['penalty'])} by 31 March.",
                f"PPF, three years missed: 3 × {inr(p['min'])} = {inr(3 * p['min'])} missed deposits, plus the fee, plus "
                f"{inr(p['min'])} for this year.",
            ])),
            ("Work out the rest", ui.bullets([
                ui.tool("ppf-calculator", "PPF calculator") + ": what the account grows to.",
                ui.tool("sukanya-samriddhi-calculator", "Sukanya Samriddhi calculator") + ": what it pays at 21 years.",
                ui.tool("lock-in-tracker", "Lock-in and maturity tracker") + ": the date each account matures.",
            ])),
            ("Questions", ui.faq([
                ("What counts as a missed year?", f"A tax year, April to March, in which less than {inr(p['min'])} went into the PPF, "
                 f"or less than {inr(s['min'])} into the Sukanya account. The year you are in now isn’t missed until 31 March passes."),
                ("Do the arrears count towards the yearly limit?", f"For PPF, yes: the scheme says the year’s deposits include "
                 f"those made for years of default, but not the fee, so the {inr(p['max'])} limit covers both."),
                ("Can a matured PPF account still be revived?", "No. The scheme allows revival only during the maturity period. "
                 "A discontinued account left alone keeps earning interest and is paid out at maturity."),
                ("Where do I pay?", "At the post office or bank that holds the account, with a written request. Ask them to "
                 "confirm the sum before you pay."),
            ])),
        ],
        sources=[("India Post: Public Provident Fund Scheme, 2019 (G.S.R. 915(E), 12 December 2019), paragraphs 4 to 6", PPF_PDF),
                 ("India Post: Sukanya Samriddhi Account Scheme, 2019 (G.S.R. 914(E), 12 December 2019), paragraph 4", SSY_PDF)],
        verified=VERIFIED,
        next=[("ppf-calculator", "PPF calculator"), ("sukanya-samriddhi-calculator", "Sukanya Samriddhi calculator"),
              ("lock-in-tracker", "Track when each account matures")],
        css=".ka-ics{margin:10px 0 0}",
    )]
