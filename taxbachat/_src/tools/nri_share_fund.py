"""Round 64: NRI tax on Indian shares and mutual funds, and the TDS refund or balance (group "nri").

The share and fund calculators have no non-resident option. This one takes the year's gains by type, the other Indian
income and the TDS, and works out the tax for a non-resident individual (TB.tax.compute with resident: false), the
same figures for a resident with the same income, and the refund or balance against the TDS. Logic:
static/t/nri-share-fund.js on top of static/t/eq-common.js (set-off of losses, the special rates and the yearly
exemption from static/tax.js).

Act text read in the Gazette copy of the Income-tax Act, 2025 (21 August 2025, egazette 2025/265620):
  196(1) (page 220): short-term gains on an equity share, a unit of an equity oriented fund or a business trust,
      sale chargeable to securities transaction tax, "at the rate of 20%".
  196(2) (page 221): "In the case of an individual or a Hindu undivided family, being a resident, where the total
      income, as reduced by short-term capital gains ... is below the maximum amount which is not chargeable to
      income-tax", the gains are reduced by the shortfall.
  197(1)(b) (page 221): other long-term gains "at the rate of 12.5%"; 197(2) (page 221) the same shortfall rule,
      again only "In the case of an individual or a Hindu undivided family, being a resident".
  197(4) (page 222): a non-resident's long-term gain on unlisted securities is computed "without giving effect to the
      provisions under section 72(6)".
  198(1)-(2) (page 222): long-term gains on equity shares and equity oriented fund units with STT, "exceeding
      ₹ 1,25,000 at the rate of 12.5%"; 198(3) (pages 222-223) the shortfall rule, "In the case of an individual or a
      Hindu undivided family, being a resident"; 198(7) (page 223) the rebate under section 156 is not allowed on
      the tax on these gains.
  156(1) (page 186): "An assesse, being an individual resident in India" (the ₹12,500 rebate, old regime);
      156(2): "Where the total income of a resident individual assessee ... is chargeable to tax under section
      202(1)" (the new-regime rebate). So a non-resident gets neither.
  72(6) (page 118): for a non-resident, gains on shares in or debentures of an Indian company (other than equity
      shares referred to in section 198) are worked out in the foreign currency first used to buy them. That is the
      subject of a separate calculator (nri-share-gain-currency-calculator, linked under "What next"); this page
      takes the gain in rupees.
None of sections 72(6), 156, 196, 197 or 198 is amended by the Finance Act, 2026 (egazette 2026/271439): the Act only
refers to them in the surcharge paragraphs of its First Schedule.

TDS (Finance Act, 2026, First Schedule, Part II "Rates for deduction of tax at source in certain cases", item 1(b)):
  (i) a non-resident Indian: (C) long-term gains under section 198 "exceeding ₹ 1,25,000" 12.5%; (B) and (D) other
      long-term gains 12.5%; (E) short-term gains under section 196 20%; (O) "on the whole of the other income" 30%.
  Surcharge (the Table under Part II): Sl. No. 1 (not taxed under section 202) and Sl. No. 2 (taxed under section 202,
      the new regime): 10% above ₹50 lakh and 15% above ₹1 crore, "including dividend income or capital gains under
      the provisions of sections 196, 197 and 198"; above ₹2 crore of income other than those gains, 25%, and 37%
      above ₹5 crore under Sl. No. 1 only; never above 15% on those gains. The page's TDS estimate follows this; what
      a broker or fund house actually deducts is in Form 168 (old Form 26AS)."""
import config as C
from taxjs import F, rupees

VERIFIED = "2026-12-26"
SLUG = "nri-share-fund-tax-calculator"

ACT = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA26 = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"


def _pc(r):
    """0.125 -> '12.5%'."""
    return f"{round(r * 100, 2):g}%"


def tools(ui):
    fld, seg = ui.fld, ui.seg
    sp, L = F.special, F.L
    st, lt, lto = _pc(sp["stcg111a"]), _pc(sp["ltcg112a"]), _pc(sp["ltcg112"])
    ex = rupees(L["ltcgExempt"])
    basic = F.slabs[0][1]  # the new regime's nil slab: the most a resident's gains can be cut by under 196(2)-198(3)
    cess = L["cess"]

    # The worked example, worked out here from static/tax.js (rates, exemption, the nil slab, cess) so it follows a
    # Budget. An NRI in the new regime: short-term 2 lakh, long-term 6 lakh, NRO interest 3 lakh.
    e_st, e_lt, e_oth = 200000, 600000, 300000
    e_sp = e_st * sp["stcg111a"] + (e_lt - L["ltcgExempt"]) * sp["ltcg112a"]
    e_nr = round(e_sp * (1 + cess))
    short = max(0, basic - e_oth)
    e_r = round(((e_st - min(short, e_st)) * sp["stcg111a"] + (e_lt - L["ltcgExempt"]) * sp["ltcg112a"]) * (1 + cess))
    e_tds_g = e_nr  # what the broker deducts on the gains: the same rates, no surcharge under ₹50 lakh
    top = F.slabs[-1][2]
    e_tds_i = round(e_oth * top * (1 + cess))  # the bank on NRO interest: "the whole of the other income", 30%
    e_tds = e_tds_g + e_tds_i

    def money(n):
        s = str(int(round(n)))
        if len(s) > 3:
            head, tail = s[:-3], s[-3:]
            parts = []
            while len(head) > 2:
                parts.insert(0, head[-2:])
                head = head[:-2]
            if head:
                parts.insert(0, head)
            s = ",".join(parts) + "," + tail
        return "₹" + s

    form = (
        ui.fs("You", seg("regime", "Your regime for the year", [("new", "New"), ("old", "Old")],
                         "Non-residents can choose either. The new regime is the default", p="regime"))
        + ui.fs("Your gains in the year, after costs",
                fld("st", "Short-term gains: listed shares and equity funds",
                    f"Held 12 months or less, STT paid on the sale. Taxed at {st}", money(e_st)[1:], neg=True)
                + fld("lt", "Long-term gains: listed shares and equity funds",
                      f"Held more than 12 months, STT paid. {lt} on the part over {ex}", money(e_lt)[1:], neg=True)
                + fld("lto", "Other long-term gains",
                      f"Unlisted shares, and funds other than equity funds, held more than 24 months. Taxed at {lt}",
                      neg=True)
                + fld("sts", "Short-term gains taxed at slab rates",
                      "Unlisted shares held 24 months or less, and debt funds bought from 1 April 2023", neg=True),
                note="A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital "
                     "gains statement.")
        + ui.fs("Your other Indian income and TDS",
                fld("oth", "Other Indian income", "NRO interest, rent after the 30% deduction, dividends",
                    money(e_oth)[1:])
                + fld("tds", "TDS deducted in the year", "All of it, from Form 168 (old Form 26AS) or your AIS", money(e_tds)[1:])
                + fld("adv", "Advance or self-assessment tax paid", "Optional"))
        + ui.opt("Losses from earlier years",
                 fld("bf_st", "Short-term loss brought forward")
                 + fld("bf_lt", "Long-term loss brought forward"))
    )

    example = ui.table(
        ["Step", "Sum", "Amount"],
        [["Short-term gains on listed shares", f"{money(e_st)} × {st}", money(e_st * sp["stcg111a"])],
         ["Long-term gains over the free limit", f"({money(e_lt)} − {money(L['ltcgExempt'])}) × {lt}",
          money((e_lt - L["ltcgExempt"]) * sp["ltcg112a"])],
         ["NRO interest at slab rates", f"{money(e_oth)}: inside the {money(basic)} nil slab", "₹0"],
         ["Tax with 4% cess", "No rebate and no adjustment for a non-resident", money(e_nr)],
         ["TDS: broker on the gains, bank on the interest", f"{money(e_tds_g)} + {money(e_oth)} × {_pc(top)} plus cess",
          money(e_tds)],
         ["Refund", f"{money(e_tds)} − {money(e_nr)}", money(e_tds - e_nr)],
         ["A resident would pay", f"The unused {money(short)} of the nil slab comes off the short-term gains",
          money(e_r)]])

    page = dict(
        slug=SLUG,
        group="nri", also=["invest"], order=34, who=["nri", "inv"],
        name="NRI tax on shares and mutual funds",
        desc="NRI selling Indian shares or mutual funds? See the tax as a non-resident, why there is no basic exemption "
             "or rebate, and your TDS refund or balance.",
        blurb="Tax for a non-resident on gains from Indian shares and mutual funds, with no basic exemption against "
              "gains and no rebate, set against the TDS: your refund or what is left to pay.",
        keywords=["nri capital gains", "nri share sale", "nri mutual fund", "nri tds refund", "non-resident",
                  "section 196", "section 197", "section 198", "111a", "112a", "basic exemption", "87a", "pis",
                  "nre", "nro", "form 26as"],
        h1="NRI tax on Indian shares and mutual funds: tax, TDS and refund",
        lede="If you were non-resident for the year and sold Indian shares or mutual fund units, enter your gains by "
             "type, your other Indian income and the TDS. You get the tax as a non-resident, what a resident with the "
             "same income would pay, and whether you have a refund to claim or tax left to pay.",
        form=form,
        script="t/nri-share-fund.js", scripts=("t/eq-common.js",),
        rbar=True,
        example={"regime": "new", "st": "200000", "lt": "600000", "oth": "300000", "tds": str(e_tds)},
        empty="Enter your gains to see the tax and the refund.",
        assume=f"Tax year {C.TAX_YEAR}, an individual who is non-resident for the year, gains already worked out in "
               "rupees, and no tax treaty relief. Surcharge and 4% cess are included. The resident figure is for a "
               "resident under 60. Information, not advice.",
        related=["ltcg-exemption-on-shares", "nri-no-return-if-only-investment-income", "nri-special-20-percent-regime",
                 "dtaa-relief-and-foreign-tax-credit", "carry-forward-losses"],
        next=[("share-capital-gains-calculator", "Work out the gain on each share sale"),
              ("mutual-fund-tax-calculator", "Work out the gain on each fund redemption"),
              ("nri-special-regime-compare", "Bought in foreign currency? Compare the NRI special regime", "en"),
              ("nri-share-gain-currency-calculator", "Work out a gain in foreign currency (section 72(6))", "en")],  # round-64 nri-share-gain-currency-calculator
        sections=[
            ("How the tax works for a non-resident", ui.steps([
                ("The same rates as a resident", f"Short-term gains on listed shares and equity funds: {st} "
                 f"(section 196, old 111A). Long-term: {lt} on the part over {ex} a year (section 198, old 112A). "
                 f"Other long-term gains: {lt} (section 197, old 112). Short-term gains on other assets go with "
                 "your other income at slab rates."),
                ("No basic exemption against the gains", "A resident whose other income is below the basic exemption "
                 "limit has the gap taken off these gains first. Sections 196(2), 197(2) and 198(3) give that only "
                 "to “an individual or a Hindu undivided family, being a resident”. A non-resident pays tax on the "
                 "gains from the first rupee, after the yearly free limit."),
                ("No rebate", "The rebate of section 156 (old 87A) is for “an individual resident in India”. A "
                 "non-resident gets none, in either regime, on any income."),
                ("Surcharge and cess", "Surcharge on bigger incomes, never more than 15% on these gains, then 4% "
                 "health and education cess on the lot."),
                ("Set the TDS against it", "The broker, the fund house and your bank usually deduct tax as they pay you. "
                 "If they deducted more than your tax, the extra comes back only once you file your return. If "
                 "less, pay the rest before you file."),
            ])),
            ("TDS on what a non-resident is paid", ui.table(
                ["Income", "TDS rate (before surcharge and cess)"],
                [["Short-term gains under section 196", st],
                 [f"Long-term gains under section 198, over {ex}", lt],
                 ["Other long-term gains", lt],
                 ["Other income, such as short-term gains at slab rates and NRO interest", _pc(top)]])
             + "<p>These are the rates of the Finance Act, 2026, First Schedule, Part II, for a non-resident "
               "Indian. Surcharge on TDS: 10% where the amount paid is over ₹50 lakh and 15% over ₹1 crore, capped "
               "at 15% on these gains. The payer works it out on each payment, so the total in Form 168 (old Form 26AS) can differ "
               "from your tax for the year.</p>"),
            ("A worked example", f"<p>Anil lives in Dubai and is non-resident for {C.TAX_YEAR}. In the new regime "
             f"he has {money(e_st)} of short-term and {money(e_lt)} of long-term gains on listed shares, and "
             f"{money(e_oth)} of NRO interest. The bank deducted tax on the interest at {_pc(top)} plus cess.</p>"
             + example
             + "<p>The example is filled in on this page: change a number to see what moves.</p>"),
            ("What this page does not do", ui.bullets([
                "It does not work out each gain. Use the share or mutual fund calculators, or your broker’s capital "
                "gains statement, and enter the totals here.",
                "It does not convert gains into foreign currency. For a non-resident, gains on shares in or "
                "debentures of an Indian company, other than listed equity shares under section 198, are worked out "
                "in the foreign currency used to buy them (section 72(6)). The "
                f"{ui.tool('nri-share-gain-currency-calculator', 'NRI share gain in foreign currency calculator')} "
                "works that out.",
                "It does not apply a tax treaty. A treaty with your country of residence can lower the Indian tax "
                "on some gains; you would need a tax residency certificate and Form 41 (old Form 10F). See the "
                f"{ui.brk('dtaa-relief-and-foreign-tax-credit')} guide.",
                "It does not cover the special 20% route for an NRI’s investment income from foreign exchange "
                f"assets: see {ui.brk('nri-special-20-percent-regime')}.",
            ])),
            ("Questions", ui.faq([
                ("My income is below the basic exemption limit. Why do I pay tax on my gains?",
                 "Because the rule that lets the unused basic exemption reduce these gains is written for residents "
                 "only (sections 196(2), 197(2) and 198(3)). Your other income still gets the nil slab; your gains "
                 "do not."),
                ("Do I get the tax-free limit on long-term gains?", f"Yes. The first {ex} a year of long-term gains on "
                 "listed shares and equity funds is not taxed for a non-resident either (section 198(2))."),
                ("How do I get the extra TDS back?", "File your return for the year (ITR-2, or ITR-3 with business "
                 "income) and claim it. The refund is paid once the return is processed."),
                ("Do I have to file a return?", "If tax was deducted on all your income and it was only "
                 f"investment income or long-term gains of the kind section 212 lists, you may not need to: see "
                 f"{ui.brk('nri-no-return-if-only-investment-income')}. To claim a refund or carry a loss forward, "
                 "you must file."),
                ("Was I non-resident?", f"It depends on your days in India, not your passport. Check with the "
                 f"{ui.tool('residential-status-calculator', 'residential status calculator')}."),
            ])),
        ],
        sources=[
            ("Income-tax Act, 2025: section 196 (old 111A), Gazette pages 220-221; section 197 (old 112), pages "
             "221-222; section 198 (old 112A), pages 222-223; section 156 (old 87A), page 186; section 72(6) (old "
             "48, first proviso), page 118", ACT),
            ("Finance Act, 2026: First Schedule, Part II, rates for deduction of tax at source on a non-resident "
             "Indian, and its surcharge table", FA26),
            ("e-Filing portal: Non-Resident Individual for AY 2026-27 (ITR-2 or ITR-3; old-regime slabs the same at "
             "any age; surcharge on gains capped at 15%)",
             "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-0"),
        ],
        verified=VERIFIED, out_title="Your tax and TDS",
    )
    return [page]
