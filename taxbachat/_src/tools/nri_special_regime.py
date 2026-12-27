"""Round 64 (English only): NRI special regime vs the normal rules, for income from assets bought with foreign
exchange. Script: static/t/nri-special-regime.js (on top of static/t/eq-common.js for dates). See _src/TOOLS.md.

The law, as read on 26 December 2026 in the local Gazette text of the Income-tax Act, 2025 (egazette 2025/265620.pdf):
- Section 212 (Gazette pages 248-249), "In sections 213 to 218": (a) "foreign exchange asset" means any specified
  asset "acquired or purchased with, or subscribed to in, convertible foreign exchange"; (b) "investment income"
  means "any income derived from a foreign exchange asset"; (c) "long-term capital gains" on such an asset "which is
  not a short-term capital asset"; (d) "non-resident Indian" means "an individual, who is not a resident and is (i) a
  citizen of India; or (ii) a person of Indian origin"; (e) specified assets: (i) shares in an Indian company,
  (ii) debentures, and (iii) deposits, of an Indian company "which is not a private company", (iv) central government
  securities, (v) other notified assets.
- Section 213 (page 249): no expense against investment income; if gross total income is only investment income and
  such gains, no Chapter VIII deduction; otherwise Chapter VIII only against the rest.
- Section 214 (page 249), Table: "Income from investment" 20%; "Income from long-term capital gains on specified
  asset" 12.5%; the rest at "Rates in force". No yearly exemption is named.
- Section 215 (pages 249-250): reinvest the net consideration in a specified asset "within six months after the date
  of such transfer": all the gain spared if the new asset costs at least the net consideration, otherwise
  gain x cost / net consideration; 215(3) the spared gain is taxed if the new asset is transferred or converted into
  money "within three years from date of its acquisition".
- Section 216 (page 250): no return under section 263(1) if total income is only investment income or such gains
  "and the tax deductible at source under the provisions of Chapter XIX-B has been deducted from such income".
- Sections 217 and 218 were replaced by the Finance Act, 2026 (No. 4 of 2026, egazette 2026/271439.pdf), section 60,
  in force from 1 April 2026 (its section 1(2)(a)): new 217(1) the declaration on becoming resident (sections 212 to
  216 continue for investment income from assets "other than shares in an Indian company"); new 217(2) "A
  non-resident Indian may choose not to be governed by the provisions of sections 212 to 216 for any tax year by
  declaring it in his return of income under section 263". Sections 212 to 216 are not amended.
- The normal route: section 207(1) (page 242), Table Sl. No. 1, dividends of a non-resident at 20%; interest on a
  rupee deposit or debenture is not in that table (Sl. No. 3 is interest on foreign-currency borrowing), so it goes
  at slab rates; long-term gains under section 198 (listed shares, over the yearly exemption) or 197, at 12.5%.
- Finance Act, 2026, First Schedule, Part II, item 1(b)(i): TDS for a non-resident Indian, "(A) on any investment
  income 20%; (B) on income by way of long-term capital gains referred to in section 214 or 197(4) of the said Act
  12.5%". Its surcharge paragraph caps the surcharge at 15% only on "dividend income or capital gains under the
  provisions of sections 196, 197 and 198".
Not settled in the text (hedged on the page): whether section 198's yearly exemption can also apply to a gain taxed
under section 214, and the surcharge on interest under the special route above ₹2 crore."""
import json
import shutil
import subprocess
from pathlib import Path

import config as C

VERIFIED = "2026-12-26"
SLUG = "nri-special-regime-compare"

ACT = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA26 = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"

# The worked example: an NRI in the new regime with rent from India, interest on public-company debentures and
# dividends on shares, both bought with foreign exchange, and a long-term gain on listed shares.
EX = dict(oth=2500000, intr=600000, div=100000, ltl=300000)

_NODE = r"""
const fs = require("fs"), vm = require("vm");
const ctx = { window: { TB: {} } }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(process.env.TAX_JS, "utf8"), ctx);
const T = ctx.window.TB.tax, e = JSON.parse(process.env.EX);
const base = { regime: "new", age: 0, resident: false, year: process.env.YEAR, std: 0 };
const sp = T.compute(Object.assign({}, base, { other: e.oth, stcg111a: e.intr + e.div, ltcg112: e.ltl }));
const nm = T.compute(Object.assign({}, base, { other: e.oth + e.intr, stcg111a: e.div, ltcg112a: e.ltl }));
process.stdout.write(JSON.stringify({ sp: sp.total, nm: nm.total, spSpec: sp.specialTax, nmSpec: nm.specialTax,
  spSlab: sp.slabTax, nmSlab: nm.slabTax }));
"""


def _example():
    node = shutil.which("node")
    if not node:
        raise RuntimeError("nri_special_regime: node is required at build time (the example comes from static/tax.js)")
    env = {"TAX_JS": str(Path(__file__).resolve().parent.parent / "static" / "tax.js"), "EX": json.dumps(EX),
           "YEAR": C.TAX_YEAR, "PATH": "/usr/bin:/bin:/usr/local/bin"}
    r = subprocess.run([node, "-e", _NODE], env=env, capture_output=True, text=True, timeout=60)
    if r.returncode:
        raise RuntimeError("nri_special_regime: node failed running static/tax.js:\n" + r.stderr)
    return json.loads(r.stdout)


def tools(ui):
    fld, seg, fs, opt, tool, brk, inr = ui.fld, ui.seg, ui.fs, ui.opt, ui.tool, ui.brk, ui.inr
    ex = _example()

    form = (
        fs("You", seg("regime", "Your regime for the slab-rate part of your income", [("new", "New"), ("old", "Old")],
                      "Non-residents can choose either. The new regime is the default", p="regime"))
        + fs("Income from assets bought with foreign exchange",
             fld("intr", "Interest", "On debentures of or deposits with an Indian company that is not private, and on "
                 "central government securities, paid for from abroad or from an NRE or FCNR account", "6,00,000")
             + fld("div", "Dividends", "On shares in an Indian company bought the same way")
             + fld("ltl", "Long-term gains on listed shares", "Held more than 12 months, STT paid, after costs")
             + fld("lto", "Other long-term gains on these assets", "Unlisted shares, debentures, government "
                   "securities, held long enough to be long-term"),
             note="Only assets bought with, or subscribed to in, convertible foreign exchange (section 212). Shares "
                  "bought from NRO money do not count.")
        + opt("Reinvested within six months? (section 215)",
              fld("net", "Net sale price of the asset sold", "The sale price less the costs of selling")
              + fld("rein", "Amount put into new specified assets", "Shares in an Indian company, public-company "
                    "debentures or deposits, or central government securities")
              + ui.date("sold", "Date of the sale", "To show the last day to reinvest"))
        + fs("Your other Indian income",
             fld("oth", "Other Indian income", "Rent after its 30% deduction, NRO bank interest, salary for work in "
                 "India and the rest")
             + fld("ded", "Deductions", "Section 123 (old 80C) and the rest, mostly old regime. They come off the "
                   "other income only under the special rules")
             + seg("tds", "Was TDS deducted on all the foreign-exchange-asset income?", [("yes", "Yes"), ("no", "No or not sure")],
                   "Check Form 168 (old Form 26AS) or your AIS"))
    )

    win = "special NRI rules" if ex["sp"] < ex["nm"] else "normal rules"
    diff = abs(ex["sp"] - ex["nm"])
    example = (
        f"<p>Meera lives in Dubai and is non-resident for {C.TAX_YEAR}. In the new regime she has {inr(EX['oth'])} "
        f"of rent from India after the 30% deduction. With money sent from abroad she bought debentures of a listed "
        f"company, which paid {inr(EX['intr'])} of interest, and shares, which paid {inr(EX['div'])} of dividends; she "
        f"sold some of the shares for a long-term gain of {inr(EX['ltl'])}.</p>"
        + ui.table(["", "Special NRI rules", "Normal rules"],
                   [["Interest", "20%", "Slab rates, on top of the rent"],
                    ["Dividends", "20%", "20% (section 207)"],
                    ["Long-term gain", "12.5% on all of it", "12.5% on the part over the yearly exemption"],
                    ["Tax with cess", inr(ex["sp"]), inr(ex["nm"])]], cls="nsr-txt")
        + f"<p>The {win} cost {inr(diff)} less. The rent already fills the lower slabs, so her interest would be "
          "taxed at the top slab rate under the normal rules; the flat 20% wins on it, even after the special route "
          "loses the yearly exemption on the gain. Change a number in the calculator, which opens with her "
          "figures, to see where the answer turns.</p>")

    sections = [
        ("Who this is for", "<p>A <b>non-resident Indian</b>: an individual who is not resident in India for the "
         "year and is a citizen of India or a person of Indian origin (section 212(d)). The income must come from "
         "a <b>foreign exchange asset</b>: shares in an Indian company, debentures of or deposits with an Indian "
         "company that is not a private company, or central government securities, “acquired or purchased with, or "
         "subscribed to in, convertible foreign exchange” (section 212(a) and (e)). Not sure you are non-resident? "
         f"Use the {tool('residential-status-calculator', 'residential status calculator')}.</p>"),
        ("The two routes", ui.table(
            ["", "Special NRI rules (sections 212 to 216)", "Normal rules (opt out, section 217(2))"],
            [["Interest on these assets", "20% from the first rupee (section 214)", "Slab rates, with the nil slab"],
             ["Dividends on these shares", "20% (section 214)", "20% (section 207(1))"],
             ["Long-term gains on these assets", "12.5% (section 214)",
              "12.5%; on listed shares only the part over the yearly exemption (section 198)"],
             ["Reinvest the sale price within six months", "Gain spared in proportion (section 215)",
              "Not available"],
             ["Expenses and deductions", "No expense against this income; Chapter VIII deductions only against "
              "other income (section 213)", "Chapter VIII deductions against slab income"],
             ["Return", "Not needed if this was your only income and TDS was deducted on it (section 216)",
              "Needed: you opt out in the return"]], cls="nsr-txt")),
        ("How the calculator works", ui.steps([
            ("Works out the special route", "Interest and dividends at 20%, long-term gains at 12.5% after any "
             "reinvested share, and the rest of your Indian income at slab rates, through the same tax engine as the "
             "rest of this site, with no rebate for a non-resident."),
            ("Works out the normal route", "Interest joins your other income at slab rates, dividends stay at 20%, "
             "and long-term gains on listed shares get the yearly exemption."),
            ("Compares them", "The cheaper route is marked. The special route applies unless you opt out."),
            ("Says whether you need a return", "Under section 216 you may not need one; to opt out you always do."),
            ("Gives the date to reinvest by", "Six months after the sale, if you enter the date."),
        ])),
        ("The rules, from the Act", ui.bullets([
            "<b>Rates.</b> Section 214 (Gazette page 249): “Income from investment” 20%; “Income from long-term "
            "capital gains on specified asset” 12.5%; the rest at the rates in force.",
            "<b>No expenses, deductions only against the rest.</b> Section 213 (page 249): no expense or allowance "
            "against investment income; if your income is only this, no Chapter VIII deduction at all.",
            "<b>Reinvesting.</b> Section 215 (pages 249-250): put the net sale price into a specified asset “within "
            "six months after the date of such transfer” and the gain is not taxed; put in part and that share of "
            "it is spared (gain × cost of the new asset ÷ net sale price). Sell or cash in the new asset “within three "
            "years from date of its acquisition” and the spared gain is taxed in that year.",
            "<b>No return.</b> Section 216 (page 250): none needed if your total income is only investment income or "
            "such long-term gains and TDS under Chapter XIX-B was deducted from it.",
            "<b>Opting out.</b> Section 217(2), put in by section 60 of the Finance Act, 2026 from 1 April 2026: an "
            "NRI “may choose not to be governed by the provisions of sections 212 to 216 for any tax year by "
            "declaring it in his return of income”. It is a choice for one year at a time.",
            "<b>After you come back.</b> Section 217(1): in the first year you are assessed as a resident, a "
            "declaration with your return keeps these rules for investment income from these assets, other than "
            "shares, until you sell them or they are turned into money.",
            "<b>TDS.</b> The Finance Act, 2026, First Schedule, Part II, has TDS for a non-resident Indian at 20% on "
            "investment income and 12.5% on long-term gains under section 214, plus surcharge and cess.",
        ])),
        ("A worked example", example),
        ("What this page leaves out", ui.bullets([
            "Short-term gains: they are taxed the same way under both routes. See the "
            f"{tool('nri-share-fund-tax-calculator', 'NRI tax on shares and mutual funds')} calculator.",
            "The yearly exemption under the special route. Section 214 names none, so this page taxes the whole "
            "long-term gain at 12.5% there. Whether section 198’s exemption can also apply is not spelt out; a "
            "chartered accountant can advise if it decides the answer.",
            "Surcharge above ₹2 crore on interest under the special route: the 15% cap in the Finance Act, 2026 is "
            "written for dividends and gains under sections 196 to 198, so the special route’s figure may be low.",
            "Working out a gain in foreign currency (section 72(6)) and treaty relief: enter the gain in rupees, "
            f"and see {brk('dtaa-relief-and-foreign-tax-credit')} for a treaty.",
        ])),
        ("Questions", ui.faq([
            ("Do I have to do anything to use the special rules?", "No. Sections 212 to 216 apply to a non-resident "
             "Indian’s income from these assets as written. To leave them for a year, you declare it in that year’s "
             "return (section 217(2))."),
            ("Does NRO bank interest count?", "This page treats it as other income. Section 212(e) lists deposits "
             "with an Indian company that is not private, and NRO money is not foreign exchange in any case. "
             "Interest on NRE accounts and FCNR deposits is tax-free while you are non-resident."),
            ("Can I switch every year?", "Yes. The opt-out in section 217(2) is “for any tax year”, made in that "
             "year’s return, so you can compare each year."),
            ("I reinvested only part of the sale price. What is spared?", "The gain times the amount reinvested, "
             "divided by the net sale price (section 215(1)(ii)). Reinvest it all and the whole gain is spared."),
            ("Do I need to file a return?", "Under the special rules, not if all your Indian income was this kind "
             "and TDS was deducted on it (section 216). To claim a refund of extra TDS, carry a loss forward or opt "
             f"out, you file. See {brk('nri-no-return-if-only-investment-income')}."),
        ])),
    ]

    return [dict(
        slug=SLUG, rbar=True,
        group="nri", also=["invest"], order=36, who=["nri", "inv"],
        name="NRI special regime vs normal rules",
        blurb="For NRIs with Indian shares, debentures or deposits bought in foreign currency: the 20% route against "
              "the normal rules, the six-month reinvestment and whether to file.",
        keywords=["nri 20 percent", "foreign exchange asset", "section 212", "section 214", "section 215",
                  "section 216", "section 217", "115e", "115f", "115g", "115i", "nri investment income",
                  "opt out nri", "nri reinvest six months", "nri no return"],
        h1="NRI special regime vs normal rules: income from foreign-exchange assets",
        lede="If you are a non-resident Indian with interest, dividends or long-term gains from Indian shares, "
             "debentures, deposits or government securities bought with foreign exchange, compare the special 20% "
             "route of sections 212 to 216 with the normal rules, see what reinvesting within six months spares, and "
             "whether you need to file a return.",
        title=f"NRI special regime (sections 212-216) vs normal rules, {C.TAX_YEAR} | TaxBachat",
        desc="NRI with Indian investments bought in foreign currency? Compare the 20% special regime with the normal "
             "rules, the six-month reinvestment and the return.",
        form=form,
        script="t/nri-special-regime.js", scripts=("t/eq-common.js",),
        example={"regime": "new", "intr": str(EX["intr"]), "div": str(EX["div"]), "ltl": str(EX["ltl"]),
                 "oth": str(EX["oth"]), "tds": "yes"},
        empty="Enter your income from foreign-exchange assets to compare the two routes.",
        out_title="Special rules vs normal rules",
        related=["nri-special-20-percent-regime", "nri-no-return-if-only-investment-income",
                 "ltcg-exemption-on-shares", "dtaa-relief-and-foreign-tax-credit"],
        next=[("returning-nri-continue-concession", "Moving back? See if the NRI rate can continue", "en"),  # round-78 returning-nri-continue-concession
              ("nri-reinvest-within-six-months", "Reinvested the sale price? Each investment’s dates and lock", "en"),  # round-77 nri-reinvest-within-six-months
              ("nri-share-fund-tax-calculator", "NRI tax on shares and mutual funds"),
              ("residential-status-calculator", "Check your residential status"),
              ("nre-nro-calculator", "NRE or NRO account"),
              ("nri-need-i-file-on-investments", "Only investment income? See if you must file", "en"),  # round-77 nri-need-i-file-on-investments
              ("nri-income-tax-calculator", "All your Indian income: NRI tax for the year", "en")],  # round-72 nri-income-tax-calculator
        assume=f"Tax year {C.TAX_YEAR}, an individual who is a non-resident Indian for the year, gains already in "
               "rupees, and no treaty relief. Cess included; no rebate for a non-resident. Information, not advice.",
        small="Information, not advice. Sections 212 to 216 and 217(2) of the Income-tax Act, 2025, as the Finance "
              "Act, 2026 changed section 217. A chartered accountant can check a large or unusual case.",
        sections=sections,
        sources=[
            ("Income-tax Act, 2025 (Gazette): sections 212 to 216 (old 115C to 115H), Gazette pages 248 to 250; "
             "section 207(1), dividends of a non-resident, page 242", ACT),
            ("Finance Act, 2026 (No. 4 of 2026): section 60, new section 217 (old 115H and 115I), the opt-out and "
             "the declaration on becoming resident; First Schedule, Part II, TDS for a non-resident Indian", FA26),
            ("e-Filing portal: Non-Resident Individual for AY 2026-27",
             "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-0"),
        ],
        css=".nsr-txt th,.nsr-txt td{text-align:start;white-space:normal;padding-inline-end:12px}",
        verified=VERIFIED,
    )]
