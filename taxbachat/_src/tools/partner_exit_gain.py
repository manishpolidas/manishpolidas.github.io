"""Partner exit capital gain calculator: the firm's capital gain when a partner (or member) gets money or a capital
asset from the firm on its reconstitution, section 67(10) of the Income-tax Act, 2025 (the old 45(4) read with
9B, Finance Act, 2021). English only (owner, 26 Dec 2026). Script: static/t/partner-exit.js. Tests:
tests/partner_exit_gain.json.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 67(10) (Gazette page 106): "if a specified person receives during the tax year, any money or capital asset,
    or both, from a specified entity in connection with the reconstitution of such specified entity, then,–– (a) any
    profits or gains arising from such receipt shall be deemed as income of the specified entity of the tax year of such
    receipt by the specified person and chargeable to income-tax under the head 'Capital gains'"; (b) "A = B + C – D",
    B "value of any money received", C "amount of fair market value of the capital asset received", D "amount of
    balance in the capital account (represented in any manner) of the specified person in the books of account of the
    specified entity at the time of its reconstitution"; (c)(i) "if the value of 'A' as computed is negative, such
    value shall be deemed to be zero"; (c)(ii) the capital balance is "calculated without considering any increase in
    the capital account of the specified person due to revaluation of any asset or due to self-generated goodwill or
    any other self-generated asset".
  - section 67(10)(d) (Gazette page 107): "the provisions of this sub-section shall operate in addition to the
    provisions of section 8 and the taxation under the said section shall be worked out independently".
  - section 67(11) (page 107): the meanings are those of section 8; "'self-generated goodwill' and 'self-generated
    asset' mean goodwill or asset ... acquired without incurring any cost for purchase or ... generated during the
    course of the business or profession".
  - section 8(1)-(3) (page 27): on receipt of a capital asset or stock-in-trade "in connection with the dissolution or
    reconstitution", the specified entity "shall be deemed to have transferred" it; the gain is its income under
    "Profits and gains of business or profession" or "Capital gains"; fair market value on the date of receipt is the
    full value of the consideration.
  - section 8(6) (page 28): "specified entity" means "a firm or other association of persons or body of individuals
    (not being a company or a co-operative society)"; "reconstitution" means a partner or member ceases to be one, a
    new one is admitted while one or more continue, or all continue "with a change in their respective share".
  - section 72(5) (page 117): the entity gets a deduction, "calculated in such manner, as may be prescribed", for the
    part of the 67(10) amount "attributable to the transfer of such capital asset".
  - section 2(45) (page 13): "firm" ... "shall include a 'limited liability partnership'".
  - section 197(1)(b) (page 221): long-term capital gains taxed "at the rate of 12.5%" (TB.tax.SPECIAL ltcg112).
Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026, local copy):
  - rule 6(3): the 67(10) amount is from a short-term capital asset if it is attributed to a short-term capital asset,
    an asset in a block, or self-generated goodwill or asset; long-term if attributed to a long-term capital asset.
  - rule 50(2): the amount attributable to an asset remaining with the entity "A= B*(C/D)", B the amount charged under
    67(10), C the increase in (or recognition of) the value of that asset on revaluation or valuation, D the total of
    such increases for all assets; 50(3)-(4): no attribution if the excess is not from revaluation, or relates only to
    the asset received; 50(5)-(7): Form No. 27 by the due date in section 263(1)(c); 50(8)(a): only a revaluation
    "based on a valuation report obtained from a registered valuer"; 50(8)(b): no depreciation on the revalued part.
Finance Act, 2026 (egazette 271439; local text of the Act and the Bill searched for sections 8, 67 and 72 and
"reconstitution"): no change found. Firm rate and surcharge: TB.tax.ENTITY.firm (First Schedule, Part I-B, Paragraph C;
Paragraph F), cess TB.tax.L.cess.
Not confirmed, hedged on the page: (a) how marginal relief is worked when the firm's income mixes 30% and 12.5% income
(the page cuts the normal income first); (b) the split between long-term and short-term is the user's own (rule 6(3)
and rule 50 attribution), not worked out; (c) the section 8 gain on an asset handed over is shown only as fair value less
cost, not taxed here (its head, indexation and block rules vary); (d) the partner's own tax on what they receive is not
worked out; (e) an AOP or BOI: the gain is shown, the tax is not (its rate depends on its members).
"""

VERIFIED = "2026-12-26"
SLUG = "partner-exit-capital-gain-calculator"

ACT = ("Income-tax Act, 2025: section 67(10) and (11), Gazette pages 106 to 107; section 8, pages 27 to 28; section "
       "72(5), page 117; section 2(45), page 13; section 197(1), page 221",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (Notification No. 22/2026, G.S.R. 198(E)): rule 6(3), long-term or short-term; rule 50, amount "
         "attributed to assets remaining with the firm and Form No. 27 (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
FA = ("Finance Act, 2026: First Schedule, Part I-B, Paragraph C, firm's rate, and Paragraph F, surcharge; sections 8, 67 "
      "and 72 of the 2025 Act not amended", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".pxg .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"


def tools(ui):
    from taxjs import F
    lt = f"{F.special['ltcg112'] * 100:g}%"
    fs, seg, fld, chk, opt = ui.fs, ui.seg, ui.fld, ui.chk, ui.opt
    form = ('<div class="pxg">'
            + fs("The firm and the change",
                 seg("ent", "The firm", [("firm", "A firm or LLP"), ("aop", "An AOP or BOI (not a company or co-operative)")],
                     "Section 67(10) applies to a firm, an LLP, or another association of persons or body of individuals")
                 + seg("ev", "What happened",
                       [("retire", "A partner retired or left"),
                        ("admit", "A new partner joined, old ones stay"),
                        ("share", "All stay, shares changed"),
                        ("dissolve", "The firm was dissolved")],
                       "A reconstitution is any of the first three (section 8(6)(c))"))
            + fs("What the partner got",
                 fld("money", "Money paid to the partner", "Cash, bank transfer, or a balance paid out on settling the account",
                     "40,00,000")
                 + fld("fmv", "Fair market value of any asset handed over", "Land, a building, a car, shares: its value on "
                       "the day the partner gets it")
                 + fld("acost", "That asset’s cost or book value to the firm", "Optional: shows the separate section 8 gain "
                       "on the asset"))
            + fs("The partner’s capital account",
                 fld("cap", "Balance in the capital account at the reconstitution",
                     "All of it, current account too if it is the partner’s capital, as in the books on that day. A debit "
                     "balance is a minus", "25,00,000", neg=True)
                 + fld("reval", "Part of it from revaluing the firm’s assets",
                       "The partner’s share of any increase credited on revaluing land, buildings or other assets",
                       "5,00,000")
                 + fld("sg", "Part of it from self-generated goodwill or assets",
                       "Goodwill or other assets the firm built itself, never bought, that were credited to partners"))
            + opt("Long-term part and the firm’s other income",
                  fld("ltpct", "Share of the gain from long-term capital assets, %",
                      "Rule 6(3): the part linked to long-term assets is long-term; the part linked to short-term assets, "
                      "depreciable blocks or self-generated goodwill is short-term. Leave 0 if unsure", "0", dec=True)
                  + fld("oth", "The firm’s other taxable income this year", "Only to place the gain on the surcharge line"))
            + opt("Attribution to assets the firm keeps (rule 50)",
                  chk("valuer", "The revaluation is backed by a registered valuer’s report", "Rule 50(8)(a)")
                  + fld("cinc", "Increase in value of assets staying with the firm",
                        "From the revaluation or valuation of goodwill and other assets, for the whole firm")
                  + fld("dinc", "Increase in value of all assets revalued or valued",
                        "Including the asset handed over, if it was revalued"))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="business", order=46,
        who=["biz"],
        name="Partner exit: the firm’s capital gain",
        blurb="A partner retires or the firm is reconstituted and pays out money or an asset? Work out the firm’s gain "
              "under section 67(10) and its tax.",
        keywords=["45(4)", "9B", "67(10)", "partner retirement", "retiring partner", "reconstitution of firm",
                  "partner exit", "capital account", "revaluation", "goodwill", "llp partner exit", "firm capital gain",
                  "form 27"],
        h1="Partner exit: the firm’s capital gain",
        title="Partner exit or firm reconstitution: firm’s capital gain, section 67(10)",
        desc="Partner exit: the firm’s capital gain when a partner leaves or the firm reconstitutes and pays out cash "
             "or an asset (section 67(10)), with tax.",
        lede="When a firm or LLP pays a partner more than the real balance in their capital account, because they are "
             "leaving or the shares change, the firm is taxed on the excess as a capital gain. Enter what the partner "
             "got and their capital balance to see the firm’s gain, its tax for tax year 2026-27, and the separate "
             "charge if an asset was handed over.",
        form=form,
        script="t/partner-exit.js",
        layout="stack",
        css=CSS,
        example={"ent": "firm", "ev": "retire", "money": "4000000", "cap": "2500000", "reval": "500000"},
        empty="Enter what the partner got and their capital balance.",
        out_title="The firm’s gain on the reconstitution, tax year 2026-27",
        next=[("partner-remuneration-calculator", "Partner salary and interest a firm can deduct"),
              ("business-asset-sale-calculator", "Selling a business asset: depreciation and gain"),
              ("capital-gain-type-finder", "Is a gain short-term or long-term?"),
              ("business-structure-tax-comparison", "Firm, LLP or company: which costs less tax?"),
              ("securities-capital-to-firm-or-llp", "Putting property or shares into a firm as capital", "en"),  # round-79 securities-capital-to-firm-or-llp
              ("slump-sale-calculator", "Selling the whole business as a slump sale", "en")],  # round-70 slump-sale-calculator
        assume="Information, not advice. For a firm or LLP taxed as a firm, for money or an asset received in tax year "
               "2026-27 (1 April 2026 to 31 March 2027). The capital balance, the revaluation and goodwill credits, "
               "and the long-term share come from your answers. Tax is the extra tax the gain adds to the firm’s other "
               f"income, at the firm’s rate (or {lt} on the long-term part), with surcharge and cess from this site’s "
               "tax tables.",
        sections=[
            ("The rule", ui.bullets([
                "Section 67(10) of the Income-tax Act, 2025 (the old 45(4)): if a partner or member gets money or a "
                "capital asset, or both, from a firm, LLP, AOP or BOI “in connection with the reconstitution” of it, "
                "the gain is the firm’s income under “Capital gains”, in the tax year the partner receives it.",
                "The gain: A = B + C – D. B is the money, C the fair market value of the asset on the day it is "
                "received, D the balance in the partner’s capital account at the reconstitution. If A is negative, it "
                "is taken as zero.",
                "D leaves out any increase in the capital account from revaluing an asset or from self-generated "
                "goodwill or another self-generated asset (section 67(10)(c)(ii)). Crediting goodwill to a leaving "
                "partner does not shrink the gain.",
                "If an asset is handed over, section 8 also treats the firm as having sold it at its fair market "
                "value. That charge is worked out separately and adds to this one (section 67(10)(d)).",
                "Reconstitution means a partner leaves, a new partner joins while others stay, or all stay with "
                "changed shares (section 8(6)(c)). On dissolution, section 8 applies but section 67(10) does not.",
                "The Finance Act, 2026 did not change sections 8, 67 or 72 as far as the site could find.",
            ])),
            ("Short-term or long-term, and the later deduction", ui.bullets([
                "Rule 6(3) of the Income-tax Rules, 2026: the part of the gain attributed to a long-term capital asset "
                f"is long-term ({lt}, section 197); the part attributed to a short-term asset, a depreciable block or "
                "self-generated goodwill is short-term, taxed at the firm’s rate. Enter the long-term share yourself.",
                "Rule 50: where the excess comes from revaluing assets (backed by a registered valuer’s report), the "
                "gain is spread over the assets the firm keeps in proportion to their increase. That part is deducted "
                "when the firm later sells them (section 72(5)). The firm reports it in Form No. 27 by the due date of "
                "its return (section 263(1)(c)).",
                "No depreciation is allowed on the revalued part of an asset or on self-generated goodwill recognised "
                "this way (rule 50(8)(b)).",
            ])),
            ("Not worked out here", ui.bullets([
                "<b>Marginal relief.</b> When the gain takes the firm over the surcharge line, this page cuts the "
                "normal income first in working the relief. Check the figure if the firm is near the line.",
                "<b>The asset handed over.</b> The page shows fair value less the cost you enter as a rough section 8 "
                "gain; it does not tax it, since the head, the holding period and the block rules depend on the asset.",
                "<b>The partner.</b> How the leaving partner is taxed on what they get is not worked out here.",
                "<b>An AOP or BOI.</b> The gain is shown; its tax depends on its members, so it is not worked out.",
            ])),
            ("A worked example", "<p>Asha retires from a firm. Her capital account shows ₹25 lakh, of which ₹5 lakh is "
             "her share of a revaluation of the firm’s land. The firm pays her ₹40 lakh. D is ₹25 lakh less ₹5 lakh, "
             "₹20 lakh; A is ₹40 lakh less ₹20 lakh, ₹20 lakh. The firm is taxed on ₹20 lakh as a capital gain in tax "
             "year 2026-27. Enter her figures to see the tax.</p>"),
            ("Questions", ui.faq([
                ("Does this apply to an LLP?", "Yes. In the Act a “firm” includes a limited liability partnership "
                 "(section 2(45)), and section 8 covers a firm."),
                ("The partner got less than their capital. Is there a loss?", "No. If A is negative, it is taken as "
                 "zero (section 67(10)(c)(i)): there is no gain, and no loss either."),
                ("We paid out in instalments over two years.", "The section taxes what the partner receives “during the "
                 "tax year”. How instalments are split across years is not spelt out in the Act; ask a chartered "
                 "accountant."),
                ("A new partner joined and nobody was paid. Is there a gain?", "Only money or an asset received counts. "
                 "With nothing paid out, B and C are zero and A is zero."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. A firm with several partners "
              "leaving, assets in more than one block or a disputed valuation should see a chartered accountant.",
        sources=[ACT, RULES, FA],
        verified=VERIFIED,
    )]
