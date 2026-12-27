"""Round 64: tax-free gain room, for retirees and low-income family members booking gains before 31 March.

How much of a gain a resident with little other income can book this tax year and pay no tax on it: the ₹1.25 lakh
a year free limit on long-term gains on listed shares and equity funds (section 198(2)(a)), plus the part of the
basic exemption limit their other income leaves unused (sections 196(2), 197(2) and 198(3)), capped where the gains
would take the new-regime rebate away (section 156(2)). English only (owner's decision, 26 December 2026).

Logic: static/t/gain-room.js on top of static/t/eq-common.js, the engine the tax-loss harvesting calculator uses
(Q.net for the set-off of losses, Q.tax for the tax through TB.tax.compute, which uses the unused basic exemption
against special-rate gains, highest rate first, for residents only). The room is the largest gain whose extra tax,
worked out by TB.tax, is nil; the page never works out tax itself.

Act text read in the Gazette copy of the Income-tax Act, 2025 (21 August 2025, egazette 2025/265620):
  196(2) (page 221): "In the case of an individual or a Hindu undivided family, being a resident, where the total
      income, as reduced by short-term capital gains computed under sub-section (1), is below the maximum amount
      which is not chargeable to income-tax, then, (a) such short-term capital gains shall be reduced by the amount by
      which the total income as so reduced falls short of the maximum amount which is not chargeable to income-tax".
  197(2) (page 221): the same words for other long-term gains (12.5%, section 197(1)(b)).
  198(2) (page 222): "(a) income-tax calculated on such long-term capital gains exceeding" the free limit
      (TB.tax.L.ltcgExempt) "at the rate of 12.5%"; 198(1)(b)-(c): equity shares, units of an equity oriented fund or a business trust, STT paid.
  198(3) (pages 222-223): "In the case of an individual or a Hindu undivided family, being a resident, where the total
      income as reduced by long-term capital gains computed under sub-section (1) is below the maximum amount which is
      not chargeable to income-tax, then,— (a) such long-term capital gains shall be reduced by the amount by which the
      total income as so reduced falls short of the maximum amount which is not chargeable to income-tax".
  198(7) (page 223): "the rebate under section 156 shall be allowed from the income-tax on the total income as reduced
      by tax payable on such capital gains".
  156(2)(a) (page 186): the new-regime rebate where "the income does not exceed twelve lakh rupees"; (b) marginal
      relief above it.
None of sections 156, 196, 197 or 198 is amended by the Finance Act, 2026 (egazette 2026/271439): it names them only
in the rate and surcharge paragraphs of its First Schedule.
"""
import config as C
from taxjs import F, rupees
from tools.equity import person

VERIFIED = "2026-12-26"
SLUG = "tax-free-gain-room"

ACT = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA26 = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"

KINDS = [("lt112a", "Listed shares or equity fund, held over 12 months"),
         ("st111a", "Listed shares or equity fund, held 12 months or less"),
         ("lt112", "Other asset held long term: gold or international fund, unlisted shares"),
         ("stSlab", "Taxed at slab rates: debt fund bought from April 2023, other short-term")]


def _money(n):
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


def _pc(r):
    return f"{round(r * 100, 2):g}%"


def tools(ui):
    fld, sel = ui.fld, ui.sel
    L, sp = F.L, F.special
    ex = L["ltcgExempt"]
    exw = rupees(ex)
    lt = _pc(sp["ltcg112a"])
    st = _pc(sp["stcg111a"])
    cess = L["cess"]
    basic = F.slabs[0][1]          # the new regime's nil slab, the basic exemption limit there
    reb = F.rebate_upto            # the new-regime rebate limit on total income
    mar31 = C.DEADLINES["mar31"]["long"]

    # Worked example, from static/tax.js: a retired resident in the new regime with pension and interest of 2.5 lakh
    # after deductions, and an index fund held for years that is up 5 lakh.
    e_inc, e_ug, e_vl = 250000, 500000, 1100000
    e_short = max(0, basic - e_inc)
    e_room = ex + e_short
    e_later = round(e_room * sp["ltcg112a"] * (1 + cess))
    e_frac = round(e_room / e_ug * 100, 2)
    e_un = 1000                    # units she holds
    # The other end: other income near the rebate limit leaves no basic exemption, and the gains count towards it.
    r_inc = reb - 50000
    r_room = min(ex, reb - r_inc)

    row = (
        fld("nm_{i}", "Holding", "Optional: its name", "Index fund", kind="text")
        + sel("kd_{i}", "What it is", KINDS, pick="lt112a")
        + fld("ug_{i}", "Gain on it now", "₹, what you would gain if you sold all of it today", "5,00,000")
        + fld("vl_{i}", "Its value now", "₹. Optional: used for the share to sell and the trading cost", "11,00,000")
        # round 90: units to sell
        + fld("un_{i}", "Units or shares you hold", "Optional: shows how many to sell", "1,000", dec=True)
    )
    form = (
        person(ui)
        + ui.fs("Booked so far this tax year",
                fld("g_lt", "Long-term gains on listed shares and equity funds", "A net loss with a minus", "0", neg=True)
                + fld("g_st", "Short-term gains on listed shares and equity funds", "A net loss with a minus", "0", neg=True)
                + ui.opt("Other gains, and losses from earlier years",
                         fld("g_lto", "Long-term gains on other assets", f"Taxed at {lt}", neg=True)
                         + fld("g_sto", "Short-term gains taxed at slab rates", "Debt funds, unlisted shares held short", neg=True)
                         + fld("bf_lt", "Long-term losses brought forward", "From returns filed on time")
                         + fld("bf_st", "Short-term losses brought forward", "From returns filed on time")),
                "Your broker’s or fund house’s capital gains statement shows these for the year so far.")
        + ui.rep("p", "Holdings with a gain you could sell", row, label="Holding", add="Add another holding", most=20,
                 note="Optional. Without them you see the room; with them, how much of each to sell.")
        + ui.opt("Cost of trading", fld("cp", "Cost of selling and buying back, as a % of the value",
                                       "About 0.25% for shares at a discount broker. Mutual funds cost less.",
                                       "0.25", dec=True, val="0.25"), "0.25% of the value unless you change it")
        # round 90: dates the visitor reads off the exchange, broker or fund house; the page names no trading day itself
        + ui.opt("Check your sale date",
                 ui.date("sdt", "The day you plan to sell")
                 + ui.date("ltd", f"Last trading day on or before {mar31}",
                           "From your stock exchange’s holiday list. We don’t give this date: look it up.")
                 + ui.date("stl", "Settlement date for that sale", "From your broker or fund house"),
                 "Is there still time before the year ends?")
    )

    example = ui.table(
        ["Step", "Sum", "Amount"],
        [["Basic exemption limit, new regime", "The nil slab", _money(basic)],
         ["Less other income", "Pension and interest after deductions", "−" + _money(e_inc)],
         ["Unused basic exemption", "Taken off the gains first (section 198(3))", _money(e_short)],
         ["Free limit on long-term gains", "Section 198(2)(a)", _money(ex)],
         ["Tax-free room", f"{_money(e_short)} + {_money(ex)}", _money(e_room)],
         ["Sell", f"{_money(e_room)} of a {_money(e_ug)} gain", f"about {e_frac:g}% of the holding: {e_un * e_room // e_ug:,} of her {e_un:,} units"],
         ["Saving later", f"{_money(e_room)} × {lt} plus cess, if the gain would have been taxed on a later sale",
          "up to " + _money(e_later)]])

    page = dict(
        slug=SLUG,
        group="invest", also=["tax", "family"], order=15, who=["inv", "senior"],
        name="Tax-free gain room calculator",
        title="Tax-free gain room: book gains tax-free before 31 March",
        desc="Retired or on a low income? See how much gain on shares and funds you can book tax-free this year: the "
             "unused basic exemption plus the ₹1.25 lakh limit.",
        blurb="Retired, or a family member with little income? How much gain on shares and funds you can book "
              "tax-free before 31 March, often more than the yearly free limit.",
        keywords=["tax free gains", "gain harvesting", "ltcg harvesting", "basic exemption", "unused exemption",
                  "retiree", "senior citizen", "housewife", "low income", "1.25 lakh", "112a", "198", "196(2)",
                  "book gains", "march", "rebate", "sell shares before 31 march to save tax", "how many units to sell",
                  "last trading day"],
        h1="Tax-free gain room: how much gain you can book before 31 March",
        lede="If your other income is low, as it often is after retiring or for a family member at home, you can book "
             f"more than {exw} of gains in a year and still pay no tax. Enter your income and what you have booked so "
             "far; you see how much more you can book tax-free, and how much of each holding to sell.",
        form=form,
        script="t/gain-room.js", scripts=("t/eq-common.js",),
        rbar=True,
        example={"inc": str(e_inc), "regime": "new", "age": "67", "res": "res", "nm_1": "Index fund",
                 "kd_1": "lt112a", "ug_1": str(e_ug), "vl_1": str(e_vl), "un_1": str(e_un), "cp": "0.25"},
        empty="Enter your other income to see your tax-free room.",
        assume=f"Tax year {C.TAX_YEAR}. Assumes your other income stays as entered, the holdings are investments and "
               "not stock-in-trade, and gains on listed shares and equity funds had securities transaction tax paid. "
               "Information, not advice.",
        related=["harvest-long-term-gains", "ltcg-exemption-on-shares", "higher-basic-exemption-for-seniors",
                 "tax-loss-harvesting", "rebate-87a-new-regime"],
        next=[("tax-loss-harvesting-calculator", "Have losses too? Book them to cut tax"),
              ("demat-fifo-lot-picker", "Selling part of a holding? See which demat lots go", "en"),  # round-77 demat-fifo-lot-picker
              ("current-year-loss-setoff-planner", "A house, business or F&O loss this year? What it can reduce", "en"),  # round-76 current-year-loss-setoff-planner
              ("senior-citizen-tax-calculator", "Your full tax as a senior citizen")],
        sections=[
            ("Where the room comes from",
             f'<p class="hint" data-from="{C.DEADLINES["mar31"]["iso"][:4]}-04-01" hidden><b>Tax year {C.TAX_YEAR} '
             f'ended on {mar31}. Sales from 1 April count in the next tax year; this page still works out '
             f'{C.TAX_YEAR}.</b></p>'
             + ui.steps([
                 ("The free limit", f"The first {exw} a year of long-term gains on listed shares and equity funds is "
                  f"not taxed; above it the rate is {lt} (section 198, old 112A). It is for everyone, in both regimes."),
                 ("The unused basic exemption", "If your other income is below the basic exemption limit, the gap is "
                  "taken off your capital gains taxed at special rates before any tax is worked out: short-term gains "
                  f"on shares at {st} (section 196(2), old 111A), other long-term gains (section 197(2), old 112) and "
                  "long-term gains on shares (section 198(3)). Only a resident individual or HUF gets this."),
                 ("Added together", f"In the new regime the limit is {_money(basic)}. A retiree with "
                  f"{_money(e_inc)} of pension and interest has {_money(e_short)} unused, so {_money(e_room)} of "
                  "long-term gains on shares and equity funds costs no tax."),
                 ("The rebate can set the limit", f"The new-regime rebate (section 156, old 87A) makes tax nil when "
                  f"total income is up to {rupees(reb)}, but it does not cover tax on these gains, and the gains count "
                  f"in total income. With {_money(r_inc)} of other income, only {_money(r_room)} of gains fit before "
                  f"your total income goes over {rupees(reb)}."),
             ])),
            ("A worked example", f"<p>Kamala is 67, retired and resident, in the new regime. Her pension and interest "
             f"come to {_money(e_inc)} after deductions. An index fund she has held for years is up "
             f"{_money(e_ug)}.</p>" + example
             + "<p>She can sell that part, buy back the next trading day, and her cost for the units goes up. "
               "The example is filled in on this page.</p>"),
            ("Who this helps", ui.bullets([
                "<b>Retired people</b> living on modest pension and interest, with shares or funds bought long ago.",
                "<b>A spouse, parent or grown-up child with little income</b> who holds investments in their own "
                "name. Money you gave them to invest can bring the income back to you under the clubbing rules: "
                f"check with the {ui.tool('whose-income-is-it-clubbing-checker', 'clubbing checker')}.",
                "<b>A year with a gap in income</b>, such as a career break or the first year after retiring.",
                "Not non-residents: the unused basic exemption is for residents only, so they get the "
                f"{exw} limit and nothing more.",
            ])),
            ("Before you sell", ui.bullets([
                "<b>Sell a few trading days before 31 March.</b> Shares settle the next trading day, and a market "
                "holiday can push the sale into the next tax year.",
                "<b>Look up the last trading day.</b> 31 March can itself be a holiday. Your stock exchange’s holiday "
                "list and your broker have the date; type it under “Check your sale date” and the page tells you if "
                "your plan is too late.",
                "<b>Buy back the next trading day, not the same day.</b> A sale and purchase of the same shares on "
                "the same day can be netted as an intraday trade, which is not a capital gain.",
                "<b>Count everything.</b> The free limit is for all long-term gains on listed shares and equity funds "
                "in the year, across every broker and fund house, including SIP units redeemed.",
                "<b>Gains still count as income.</b> They are part of your total income, so they can matter for "
                "things that look at income, such as the rebate limit or a Form 121 (old 15G or 15H) declaration "
                "to your bank.",
                "<b>You may need to file.</b> Booking gains can take your total income over the basic exemption "
                "limit, and then a return is due even if the tax is nil. Long-term gains under the free limit are "
                "also reported in the return.",
                "<b>Buying back is your choice.</b> Indian law has no wash-sale rule, but a sale arranged only for "
                "a tax benefit can be questioned. For large amounts, ask a chartered accountant.",
            ])),
            ("Questions", ui.faq([
                ("Why is my room more than ₹1.25 lakh?".replace("₹1.25 lakh", exw),
                 "Because your other income leaves part of the basic exemption limit unused, and the Act takes that "
                 "part off your gains taxed at special rates (sections 196(2), 197(2) and 198(3))."),
                ("Why is my room less than the free limit?",
                 f"Either you have already booked long-term gains this year, or, in the new regime, your total income "
                 f"would go over {rupees(reb)} and the rebate on the tax on your other income would start to shrink."),
                ("Does the old regime give more room?",
                 "Its basic exemption limit is lower, but higher at 60 and at 80. The calculator works it out for the "
                 "regime you pick: try both."),
                ("I have losses as well. What then?",
                 f"Use the {ui.tool('tax-loss-harvesting-calculator', 'tax-loss harvesting calculator')}: it works "
                 "out which losses to book first. Losses you book are set off against gains and can use up room."),
                ("Can I do this every year?", "Yes. The free limit and the basic exemption are for each tax year and "
                 "do not carry forward, so unused room is lost on 31 March."),
            ])),
        ],
        sources=[
            ("Income-tax Act, 2025: section 196(2) (old 111A), Gazette page 221; section 197(2) (old 112), page "
             "221; section 198(2), (3) and (7) (old 112A), pages 222-223; section 156 (old 87A), page 186", ACT),
            ("Finance Act, 2026: First Schedule (rates for 2026-27; sections 156 and 196 to 198 not amended)", FA26),
            ("e-Filing portal: help on capital gains and Schedule CG",
             "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services"),
        ],
        verified=VERIFIED, out_title="Your tax-free room",
    )
    return [page]
