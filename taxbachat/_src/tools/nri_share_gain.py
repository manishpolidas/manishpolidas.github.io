"""Round 64: a non-resident's gain on Indian shares or debentures bought with foreign currency (group "nri"), English only.

For a non-resident, the gain on shares in or debentures of an Indian company is worked out in the foreign currency used
to buy them, then turned back into rupees (section 72(6)). The page takes the rupee cost, sale price and expenses, the
dates and the SBI rates the user types, and gives the gain in that currency and in rupees, set against the plain rupee
gain. It also says when the rule does not apply (long-term STT-paid listed equity, section 198; long-term unlisted
shares, section 197(4); unlisted debentures and market linked debentures, section 76). Logic:
static/t/nri-share-gain.js (TB.nsg.compute, pure).

Act text read in the Gazette copy of the Income-tax Act, 2025 (21 August 2025, egazette 2025/265620):
  72(6) (page 118): "In the case of an assessee, who is a non-resident, capital gains arising from the transfer of a
      capital asset being shares in, or debentures of, an Indian company (other than equity shares referred to in
      section 198) shall be computed–– (a) by converting the cost of acquisition, expenditure incurred wholly and
      exclusively in connection with such transfer and the full value of the consideration ... into the same foreign
      currency as was initially utilised in the purchase of the shares or debentures; and (b) the capital gains so
      computed in such foreign currency shall be reconverted into Indian currency", and the same "in respect of
      capital gains accruing or arising from every reinvestment thereafter in, and sale of, shares in, or debentures
      of, an Indian company".
  72(8)(d) (page 118): the conversion and reconversion "shall be at such rate of exchange as may be prescribed".
  2(101) (the twentieth Gazette page): short-term capital asset: held "for not more than twenty-four months"; twelve months for a
      "security listed in a recognised stock exchange in India".
  76(1)-(2) (pages 123-124): "Irrespective of anything contained in section 2(101) or section 72", gains on a Market
      Linked Debenture or "an unlisted bond or an unlisted debenture which is transferred or redeemed or matures on or
      after the 23rd July, 2024" are short-term gains, X = A - B - C.
  196(1) (page 220): short-term gains on STT-paid equity shares "at the rate of 20%".
  197(1)(b) (page 221): other long-term gains "at the rate of 12.5%"; 197(4) (page 222): "In the case of an assessee
      being a non-resident (not being a company) or a foreign company, the long term capital gains arising from the
      transfer of a capital asset, being unlisted securities or shares of a company not being a company in which the
      public are substantially interested, shall be computed without giving effect to the provisions under section
      72(6)."
  198(1)-(2) (page 222): long-term gains on equity shares with STT paid "on acquisition and transfer", "exceeding
      [the yearly exemption, TB.tax.L.ltcgExempt] at the rate of 12.5%".
The Finance Act, 2026 (egazette 2026/271439) amends none of sections 2(101), 72, 76, 196, 197 or 198 (it amends
section 2 at clauses (32) and (40) only, and section 70(1)(x)).

Income-tax Rules, 2026 (notified 20 March 2026, the R26 PDF on incometax.gov.in; local text copy), Rule 52(1) Table:
  1. cost of acquisition: "The average of the telegraphic transfer buying rate and telegraphic transfer selling rate
     of the foreign currency initially utilised in the purchase of the said asset, as on the date of its acquisition."
  2. expenditure on the transfer and 3. full value of consideration: the same average "as on the date of transfer".
  4. the gain in foreign currency into rupees: "The telegraphic transfer buying rate of such currency, as on the date
     of transfer of the capital asset."
  Rule 52(2): TT buying rate as in Rule 206; TT selling rate is SBI's rate "for selling such currency where such
  currency is made available by that bank through telegraphic transfer".
Not settled by the text (hedged on the page): whether 72(6) reaches short-term gains on STT-paid listed equity shares
(section 198 covers only long-term gains; the page applies 72(6) and says so); the rate on a day SBI published none;
shares paid for in rupees from an NRO account."""
import config as C
from taxjs import F, rupees

VERIFIED = "2026-12-26"
SLUG = "nri-share-gain-currency-calculator"
ACT = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
R26 = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"

KINDS = [("eq", "Listed equity shares, STT paid on the sale"),
         ("lst", "Listed debentures, or listed shares sold without STT"),
         ("unl", "Unlisted shares, such as shares of a private company"),
         ("deb", "Unlisted debentures or bonds, or market linked debentures")]


def _pc(r):
    return f"{round(r * 100, 2):g}%"


def tools(ui):
    fld, sel, datef = ui.fld, ui.sel, ui.date
    sp = F.special
    st, lt = _pc(sp["stcg111a"]), _pc(sp["ltcg112"])
    ex = rupees(F.L["ltcgExempt"])
    y0 = int(C.TAX_YEAR[:4])

    # The worked example: listed debentures bought with US dollars and held over twelve months. The rates are an
    # illustration only, not SBI's for any day.
    e_cost, e_sale, e_exp = 1000000, 1100000, 5000
    b1, s1, b2, s2 = 83.0, 84.0, 86.0, 87.0
    a1, a2 = (b1 + s1) / 2, (b2 + s2) / 2
    c_fc, v_fc, x_fc = e_cost / a1, e_sale / a2, e_exp / a2
    g_fc = v_fc - x_fc - c_fc
    g_inr = round(g_fc * b2)
    plain = e_sale - e_exp - e_cost

    def money(n):
        return ui.inr(n)

    def fc(x):
        return f"{x:,.2f}"

    form = (
        ui.fs("What you sold",
              sel("kind", "Shares or debentures of an Indian company", KINDS, pick="lst",
                  small="Listed means listed on a recognised stock exchange in India")
              + datef("bdt", "Date you bought them", "The day you acquired them")
              + datef("sdt", "Date you sold them", "The day of the sale or transfer"))
        + ui.fs("In rupees",
                fld("cost", "What you paid for them", "The cost of acquisition, in rupees", "10,00,000")
                + fld("sale", "What you sold them for", "The full sale price, in rupees", "11,00,000")
                + fld("exp", "Costs of selling", "Brokerage and other costs of the sale. Not STT", "0"))
        + ui.fs("SBI telegraphic transfer (TT) rates for the currency you bought them with",
                fld("b1", "TT buying rate on the purchase date", "₹ for one unit of the currency", "83.00", dec=True)
                + fld("s1", "TT selling rate on the purchase date", "₹ for one unit", "84.00", dec=True)
                + fld("b2", "TT buying rate on the sale date", "₹ for one unit", "86.00", dec=True)
                + fld("s2", "TT selling rate on the sale date", "₹ for one unit", "87.00", dec=True),
                note="This page does not know SBI’s rates: look them up and type them in. Rule 52 uses the rates on the "
                     "day you bought and the day you sold, not the month-end dates of Rule 206.")
    )

    table = ui.table(
        ["Step (Rule 52 Table)", "Rate"],
        [["1. Cost of acquisition into the foreign currency", "Average of SBI’s TT buying and TT selling rates on the "
          "day you bought"],
         ["2. Costs of selling into the foreign currency", "Average of the TT buying and selling rates on the day you sold"],
         ["3. Sale price into the foreign currency", "Average of the TT buying and selling rates on the day you sold"],
         ["4. The gain in the foreign currency back into rupees", "SBI’s TT buying rate on the day you sold"]])

    applies = ui.table(
        ["What you sold, and how long you held it", "Worked out in", "Rate"],
        [["Listed equity shares, STT paid when bought and sold, held more than 12 months", "Rupees (section 198)",
          f"{lt} over {ex} a year"],
         ["Listed equity shares, STT paid on the sale, held 12 months or less", "Foreign currency (see below)",
          f"{st} (section 196)"],
         ["Listed debentures, or listed shares without STT, held more than 12 months", "Foreign currency",
          f"{lt} (section 197)"],
         ["Listed debentures, or listed shares without STT, held 12 months or less", "Foreign currency", "Slab rates"],
         ["Unlisted shares, held more than 24 months", "Rupees (section 197(4))", f"{lt} (section 197)"],
         ["Unlisted shares, held 24 months or less", "Foreign currency", "Slab rates"],
         ["Unlisted debentures or bonds, market linked debentures, any period", "Rupees (section 76)",
          "Slab rates: always short-term"]])

    example = ui.table(
        ["Step", "Sum", "Amount"],
        [["Cost in dollars", f"{money(e_cost)} ÷ average of {b1:.2f} and {s1:.2f} ({a1:.2f})", f"US${fc(c_fc)}"],
         ["Sale price in dollars", f"{money(e_sale)} ÷ average of {b2:.2f} and {s2:.2f} ({a2:.2f})", f"US${fc(v_fc)}"],
         ["Costs of selling in dollars", f"{money(e_exp)} ÷ {a2:.2f}", f"US${fc(x_fc)}"],
         ["Gain in dollars", "Sale price − costs of selling − cost", f"US${fc(g_fc)}"],
         ["Gain in rupees", f"US${fc(g_fc)} × TT buying rate {b2:.2f}", money(g_inr)],
         ["The plain rupee gain, for comparison", f"{money(e_sale)} − {money(e_exp)} − {money(e_cost)}", money(plain)]])

    page = dict(
        slug=SLUG,
        group="nri", also=["invest"], order=35, who=["nri", "inv"],
        name="NRI gain on Indian shares in foreign currency",
        desc="NRI who bought Indian shares or debentures with foreign currency? Work out the gain in that currency and "
             "back in rupees, with SBI TT rates (Rule 52).",
        blurb="A non-resident’s gain on Indian shares or debentures bought with foreign currency: worked out in that "
              "currency and turned back into rupees (section 72(6), Rule 52), at the rates you type.",
        keywords=["nri capital gains foreign currency", "section 72(6)", "first proviso section 48", "48 first proviso",
                  "rule 115a", "rule 52", "tt buying rate", "tt selling rate", "sbi tt rate", "nri shares rupee fall",
                  "nri debentures", "unlisted shares nri", "197(4)", "112(1)(c)(iii)", "non-resident"],
        h1="NRI capital gain on Indian shares and debentures, worked out in foreign currency",
        lede="If you are a non-resident and bought shares or debentures of an Indian company with foreign currency, "
             "the Act works out your gain in that currency and then turns it back into rupees. A fall in the rupee "
             "while you held them is then not taxed as a gain. Enter what you paid and got in rupees, the dates and "
             "SBI’s rates for those days, and see the gain both ways.",
        form=form,
        script="t/nri-share-gain.js",
        layout="stack",
        example={"kind": "lst", "bdt": f"{y0 - 2}-06-10", "sdt": f"{y0}-09-15", "cost": str(e_cost),
                 "sale": str(e_sale), "exp": str(e_exp), "b1": str(b1), "s1": str(s1), "b2": str(b2), "s2": str(s2)},
        empty="Enter the dates, what you paid and what you sold them for.",
        out_title="Your gain",
        assume="An individual who is non-resident for the year of the sale, shares or debentures bought with foreign "
               "currency. This page does not know SBI’s rates: you type them. The example’s rates are an illustration "
               "only, not SBI’s for any day. It works out the gain, not the tax on it. Information, not advice.",
        related=["nri-no-return-if-only-investment-income", "dtaa-relief-and-foreign-tax-credit", "carry-forward-losses"],
        next=[("nri-reinvest-within-six-months", "Reinvesting the sale price? The gain that escapes tax", "en"),  # round-77 nri-reinvest-within-six-months
              ("nri-share-fund-tax-calculator", "Work out the tax on your gains and the TDS refund"),
              ("foreign-income-rupee-converter", "Which day’s TT rate for other foreign income"),
              ("nri-exempt-securities-checker", "Sold abroad or in GIFT City? See if it is exempt", "en")], # round-78 nri-exempt-securities-checker
        sections=[
            ("When the gain is worked out in foreign currency", "<p>Section 72(6) of the Income-tax Act, 2025 (old "
             "section 48, first proviso) applies to a non-resident who sells shares in, or debentures of, an Indian "
             "company. The cost, the costs of selling and the sale price are each converted into the foreign "
             "currency first used to buy them; the gain in that currency is then converted back into rupees. Some "
             "sales are left out:</p>" + applies
             + "<p>Short-term gains on STT-paid listed equity shares: section 72(6) leaves out “equity shares "
               "referred to in section 198”, and section 198 is about long-term gains only. Read as written, short-"
               "term sales are inside the rule, and this page works them that way. Ask a chartered accountant if a "
               "lot turns on it.</p>"),
            ("Which rates: Rule 52", "<p>Rule 52 of the Income-tax Rules, 2026 (old Rule 115A) sets the rates. They "
             "are SBI’s telegraphic transfer rates on the day itself, not the month-end dates Rule 206 uses for other "
             f"foreign income (see the {ui.tool('foreign-income-rupee-converter', 'foreign income converter')}).</p>"
             + table),
            ("A worked example", f"<p>Meera lives in Singapore. On 10 June {y0 - 2} she bought listed debentures of "
             f"an Indian company for {money(e_cost)}, paying in US dollars. She sold them on 15 September {y0} for "
             f"{money(e_sale)}, with {money(e_exp)} of costs. She held them more than 12 months, so the gain is "
             "long-term. The rates below are an illustration, not SBI’s rates for those days.</p>" + example
             + f"<p>The rupee fell while she held them, so most of the rupee gain was currency. Her taxable gain is "
               f"{money(g_inr)}, not {money(plain)}. The example is filled in on this page: change a number to see "
               "what moves.</p>"),
            ("Things the rules do not settle", ui.bullets([
                "<b>No rate that day.</b> Rule 52 uses the rate on the day you bought and the day you sold. If SBI "
                "published none (a Sunday or a bank holiday), the rule doesn’t say which day’s to use. Ask a "
                "chartered accountant.",
                "<b>Paid in rupees.</b> The rule is about the foreign currency “initially utilised in the purchase”. If "
                "you paid from an NRO account in rupees, ask a chartered accountant whether it applies.",
                "<b>Reinvestment.</b> Section 72(6) also applies to “every reinvestment thereafter” in shares or "
                "debentures of an Indian company and their sale, so shares bought with the sale money are worked "
                "out the same way, in the first currency.",
                f"<b>Sales before 1 April {y0}</b> fell under the Income-tax Act, 1961 (section 48, first proviso) and "
                "Rule 115A of the 1962 Rules. This page follows the 2025 Act and the 2026 Rules.",
            ])),
            ("Questions", ui.faq([
                ("Why is my gain in rupees smaller than the sale price less the cost?", "Because part of the rupee "
                 "gain is the rupee falling against your currency while you held the shares. Working in the foreign "
                 "currency leaves that part out."),
                ("Can it give a loss when the rupee gain is positive?", "Yes. If the shares rose less than the rupee "
                 "fell, the gain in your currency is a loss, and that loss is what goes in the return."),
                ("What about listed shares I bought on the stock exchange?", "If STT was paid when you bought and "
                 "when you sold, and you held them more than 12 months, section 198 applies and the gain is worked "
                 f"out in rupees, with the first {ex} a year free."),
                ("Where do I put the gain?", "In your return, under capital gains. To work out the tax on it along "
                 "with your other gains and the TDS, use the "
                 f"{ui.tool('nri-share-fund-tax-calculator', 'NRI tax on shares and mutual funds calculator')}."),
            ])),
        ],
        sources=[
            ("Income-tax Act, 2025: section 72(6) and 72(8)(d) (old 48, first proviso), Gazette page 118; section "
             "2(101), page 20; section 76, pages 123-124; section 196, page 220; section 197 (old 112), pages 221-222; "
             "section 198 (old 112A), page 222", ACT),
            ("Income-tax Rules, 2026: Rule 52 (old Rule 115A, rate of exchange for a non-resident’s capital gains on "
             "shares and debentures) and Rule 206 (telegraphic transfer buying rate)", R26),
        ],
        verified=VERIFIED,
    )
    return [page]
