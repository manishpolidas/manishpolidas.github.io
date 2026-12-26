"""Company loss and shareholding checker: will a closely held company's old losses survive a change in its shareholding
(section 119(3) and (4) of the Income-tax Act, 2025, the old section 79), and how much of a firm's loss is lost when a
partner retires or dies (section 119(1), the old 78(1))? Also the rule that a successor can't use a predecessor's losses
(section 119(2), the old 78(2)). English only (owner, 26 Dec 2026). Script: static/t/company-loss.js.
Tests: tests/company_loss_shareholding.json. The startup case only asks whether the company is an eligible start-up and
links to the startup tax holiday planner (tools/startup_holiday.py) for the eligibility itself.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 119(1) (Gazette page 156): "In case of change in constitution of a firm during a tax year, nothing in this
    Chapter shall entitle the firm to have carried forward and set off so much of the loss proportionate to the share of
    a retired or deceased partner as exceeds his share of profits, if any, in the firm in respect of the tax year."
  - section 119(2) (page 156): a business "succeeded in such capacity by another person, otherwise than by inheritance":
    only "the person incurring the loss" may carry it forward and set it off.
  - section 119(3) (page 157): "in case of a change in shareholding during the tax year of a company (not being a company
    in which the public are substantially interested),— (a) no loss incurred in any year prior to the tax year shall be
    carried forward and set off against the income of the tax year unless on the last day of the tax year, the shares of
    the company carrying not less than 51% of the voting power were beneficially held by the person who beneficially
    held shares of the company carrying not less than 51% of the voting power on the last day of the year or years in
    which the loss was incurred; and (b) regardless of the change in percentage of shareholding, where the company is an
    eligible start up referred to in section 140, the loss ... shall be allowed to be carried forward and set off ...,
    if— (i) all the shareholders of such company who held shares carrying voting power on the last day of the year or
    years in which the loss was incurred, continue to hold those shares on the last day of such tax year; and (ii) such
    loss has been incurred during the period of ten years beginning from the year in which such company is incorporated."
  - section 119(4) (page 157): (3) does not apply (a) to a change "due to death of shareholder or transfer of shares by
    way of gift to any relative of the shareholder"; (b) foreign parent amalgamation or demerger; (c) a resolution plan
    under the Insolvency and Bankruptcy Code, 2016 with a hearing to the Principal Commissioner or Commissioner; (d) a
    board suspended and a plan approved by the Tribunal under sections 241 and 242 of the Companies Act, 2013; (e) a
    relocation under section 70(2) (Table: Sl. No. 5.C); (f) an erstwhile public sector company after strategic
    disinvestment, while the holding company keeps 51%; 119(5) (page 158) brings (3) back if (4)(f) later fails.
  - section 2(29) (pages 7 to 8): "company in which the public are substantially interested"; 2(45) (page 13): "firm"
    "shall include a 'limited liability partnership'"; 2(94) (page 19): "relative" of an individual.
  - section 140(16)(b) (pages 174 to 175): "eligible start-up"; Finance Act, 2026, section 46 changes its turnover limit
    from "one hundred" to "three hundred" crore rupees.
  - section 327(2) (page 355): change in the constitution of a firm (partners leave or join while one continues, or
    shares change).
  - Finance Act, 2026 (egazette 271439): Part amending the Income-tax Act, 2025 checked; no section amends section 119,
    2(29), 2(45), 2(94) or 327 (section 2 amendments touch only clauses (32) and (40)).
Not confirmed, hedged on the page: (a) the 51% test is read as: the people who were shareholders on the last day of the
loss year, together, still hold at least 51% of the votes on the last day of this tax year (the user enters that
figure); (b) clause (b) for startups is read as an alternative to the 51% test (the Act joins (a) and (b) with "and";
the old section 79 had it as a proviso); (c) unabsorbed depreciation is outside the word "loss" (court rulings under the
old section 79); (d) a year with no change in shareholding: (3) is written for a change "during the tax year"; whether
a loss lost in an earlier year of change comes back is not settled here; (e) a firm's share of profits "in respect of
the tax year" for a partner who left mid-year; (f) mixed changes where only part is by death or gift.
"""

VERIFIED = "2026-12-26"
SLUG = "company-loss-shareholding-checker"

# The Act's thresholds (section 119(3)(a) and (b)(ii)); not Budget figures.
CONT_MIN = 51
SU_YEARS = 10

ACT = ("Income-tax Act, 2025: section 119(1) and (2), Gazette page 156; 119(3) and (4), page 157; 119(5) and (6), "
       "page 158; 2(29), pages 7 to 8; 2(45), page 13; 2(94), page 19; 140(16)(b), pages 174 to 175; 327(2), page 355",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: no change to section 119; section 46 raises the turnover limit of an eligible start-up in "
      "section 140(16)(b)(ii) to three hundred crore rupees",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
FAQ_ITD = ("Set-off and carry forward of losses: FAQ (e-filing portal)",
           "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/set-offcarry-forward-losses")


def _fy(y):
    return f"{y}-{(y + 1) % 100:02d}"


CUR_YEARS = [(str(y), _fy(y)) for y in range(2026, 2031)]
LOSS_YEARS = [(str(y), _fy(y)) for y in range(2029, 2011, -1)]
INC_YEARS = [("", "Not a start-up, or not sure")] + [(str(y), _fy(y)) for y in range(2029, 2015, -1)]

CSS = ".clsh .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"


def tools(ui):
    fs, seg, fld, sel, rep = ui.fs, ui.seg, ui.fld, ui.sel, ui.rep
    row = (sel("yr_{i}", "Tax year of the loss", LOSS_YEARS, "Business, capital or other loss still carried forward",
               pick="2024")
           + fld("amt_{i}", "Loss still carried forward", "₹, not yet set off", "30,00,000")
           + fld("keep_{i}", "Voting power now held by that year’s shareholders, %",
                 "On the last day of the current tax year: the votes held by the people who were shareholders on the "
                 "last day of the loss year, added together", "45", dec=True)
           + sel("all_{i}", "Start-ups only: does every one of that year’s voting shareholders still hold the same shares?",
                 [("yes", "Yes, nobody sold or transferred any"), ("no", "No, someone sold or transferred some")],
                 "On the last day of the current tax year. New shares issued to others don’t matter here",
                 pick="yes"))
    form = ('<div class="clsh">'
            + fs("Whose loss",
                 seg("ent", "The business",
                     [("pvt", "A private or other closely held company"),
                      ("pub", "A listed or other widely held company"),
                      ("firm", "A firm or LLP: a partner retired or died"),
                      ("succ", "A business taken over from someone else")],
                     "Closely held: not a company in which the public are substantially interested (section 2(29))")
                 + sel("cy", "Current tax year", CUR_YEARS, "The year in which you want to set off the old losses",
                       pick="2026"))
            + fs("Company: the change in shares",
                 seg("chg", "Did any shares change hands, or new shares get issued, this tax year?",
                     [("yes", "Yes"), ("no", "No")])
                 + sel("why", "Why the shareholding changed",
                       [("sale", "A sale, a funding round, a buy-back or anything else"),
                        ("death", "Only the death of a shareholder"),
                        ("gift", "Only a gift of shares to a relative of the shareholder"),
                        ("ibc", "A resolution plan under the Insolvency and Bankruptcy Code"),
                        ("other4", "Another listed case: foreign parent merger, NCLT-appointed board, IFSC relocation, "
                                   "strategic disinvestment")],
                       "Section 119(4) lists the cases the shareholding test does not apply to", pick="sale")
                 + sel("inc", "If an eligible start-up under section 140: tax year it was incorporated", INC_YEARS,
                       "Leave as not a start-up unless it meets section 140(16)(b): use the startup tax holiday planner "
                       "to check", pick=""))
            + rep("lc", "Company: losses carried forward", row, label="Loss year", add="Add a loss year", least=1,
                  most=12, note="One row for each tax year in which the company made a loss that is still carried "
                                "forward. Your list stays in this browser.")
            + fs("Firm or LLP: a partner left",
                 fld("fbf", "Firm’s loss carried forward from earlier years", "₹, not yet set off", "10,00,000")
                 + fld("psh", "The retired or deceased partner’s share of that loss, %",
                       "His loss-sharing ratio in the year the loss arose", "25", dec=True)
                 + fld("pprof", "His share of the firm’s profit for the current tax year",
                       "₹. Blank or 0 if the firm made no profit or he got no share", "1,00,000"))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="business", order=51, layout="stack",
        who=["biz", "startup"],
        name="Company loss and shareholding checker",
        blurb="Selling shares in your company or a partner leaving your firm? See whether the old losses survive, "
              "and how much is lost.",
        keywords=["section 79", "section 119", "change in shareholding loss", "51% voting power", "carry forward loss "
                  "company", "loss lapse share sale", "startup loss carry forward", "partner retirement loss", "section 78",
                  "change in constitution of firm", "private company losses funding round", "loss after acquisition"],
        h1="Will the company’s old losses survive a share sale?",
        title="Company losses after a share sale or partner exit: section 119 checker",
        desc="Shares sold or a funding round in your private company, or a partner left your firm? Check section 119: "
             "which old losses survive and how much is lost.",
        lede="A closely held company can set off its old losses only if the people who held at least 51% of the votes "
             "when each loss was made still hold 51% at the end of the year. An eligible start-up has its own test, and a "
             "firm loses a retired or deceased partner’s share of its loss. Enter the losses to see which are kept.",
        form=form,
        script="t/company-loss.js",
        data=dict(contMin=CONT_MIN, suYears=SU_YEARS),
        css=CSS,
        example={"ent": "pvt", "cy": "2026", "chg": "yes", "why": "sale", "inc": "2022",
                 "yr_1": "2023", "amt_1": "3000000", "keep_1": "45", "all_1": "yes",
                 "yr_2": "2025", "amt_2": "2000000", "keep_2": "45", "all_2": "no"},
        empty="Add the company’s losses, or pick a firm and enter its loss.",
        out_title="Old losses after the change",
        related=["carry-forward-losses"],
        next=[("loss-carry-forward-register", "Track each loss and when it expires"),
              ("startup-tax-holiday-planner", "Is the company an eligible start-up? Check section 140"),
              ("partner-remuneration-calculator", "Partner salary and interest a firm can deduct"),
              ("business-structure-tax-comparison", "Firm, LLP or company: which costs less tax?")],
        assume="Information, not advice. For tax year 2026-27 onward. The voting power held by each loss year’s "
               "shareholders, the start-up status and the partner’s shares come from your answers. Only losses are "
               "tested here; the time limit for each loss (eight tax years for most) is on the loss register.",
        sections=[
            ("The rule", ui.bullets([
                "<b>Closely held company, section 119(3)(a)</b> (the old section 79): where its shareholding changes "
                "during the tax year, a loss of an earlier year can be set off only if, on the last day of the tax year, "
                "shares carrying “not less than 51% of the voting power” are beneficially held by the people who held "
                "shares carrying at least 51% on the last day of the year the loss was made. The test is made for each "
                "loss year.",
                "<b>Eligible start-up, section 119(3)(b)</b>: whatever the change in percentage, a loss is kept if "
                "every shareholder who held voting shares on the last day of the loss year still holds those shares on "
                "the last day of the tax year, and the loss was made within ten years beginning with the year of "
                "incorporation. A funding round by a fresh issue of shares passes; a founder selling shares does not. "
                "Whether the company is an eligible start-up (section 140(16)(b)) is checked on the "
                + ui.tool("startup-tax-holiday-planner", "startup tax holiday planner") + ".",
                "<b>Not covered by the test, section 119(4)</b>: a change due to a shareholder’s death or a gift of "
                "shares to a relative (section 2(94)); a resolution plan under the Insolvency and Bankruptcy Code with "
                "a hearing to the Principal Commissioner or Commissioner; and a few listed cases (a foreign parent’s "
                "amalgamation or demerger, a board replaced by the Tribunal, an IFSC relocation, strategic "
                "disinvestment).",
                "<b>Widely held companies</b>: a company in which the public are substantially interested (section "
                "2(29)), such as a listed company, is outside section 119(3).",
                "<b>Firm or LLP, section 119(1)</b> (the old 78(1)): when its constitution changes, the firm can’t "
                "carry forward and set off the part of the loss in proportion to a retired or deceased partner’s share, "
                "to the extent it is more than his share of the firm’s profits for the tax year. An LLP is a firm "
                "(section 2(45)).",
                "<b>Succession, section 119(2)</b>: if someone else takes over the business, other than by inheritance, "
                "only the person who made the loss can use it.",
                "The Finance Act, 2026 did not change section 119.",
            ])),
            ("Grey areas", ui.bullets([
                "<b>Same people, which shares.</b> This page adds up the votes now held by everyone who was a "
                "shareholder at the end of the loss year. Shares they bought after that year are counted in that "
                "figure; courts under the old section 79 have read the test strictly, so check if that is your case.",
                "<b>Start-up and the 51% test.</b> The Act joins clauses (a) and (b) with “and”; the old section 79 had "
                "the start-up rule as a proviso. This page treats a start-up as keeping a loss if it passes either test.",
                "<b>Unabsorbed depreciation.</b> Courts under the old section 79 held that it is not a “loss” for this "
                "test. The 2025 Act does not say; this page tests only the losses you enter.",
                "<b>A year with no change.</b> Section 119(3) bites in a year in which the shareholding changes. "
                "Whether a loss refused in an earlier year of change can be used in a later year with no change is not "
                "settled here; this page shows the losses as not tested.",
                "<b>Mixed changes.</b> If some shares passed on death or by gift and others were sold in the same year, "
                "section 119(4)(a) does not say how to split them: pick a sale and ask a chartered accountant.",
                "<b>A partner who left mid-year.</b> His “share of profits ... in respect of the tax year” is taken as "
                "you enter it.",
            ])),
            ("A worked example", "<p>A start-up company incorporated in 2022-23 made losses of ₹30 lakh in 2023-24 and "
             "₹20 lakh in 2025-26. In 2026-27 it issues new shares to an investor, and the earlier shareholders’ votes "
             "fall to 45%: the 51% test fails for both years. All of the 2023-24 shareholders still hold their shares, "
             "so that loss is kept under the start-up rule. An angel who held shares at the end of 2025-26 sold them "
             "this year, so the 2025-26 loss is lost.</p>"),
            ("Questions", ui.faq([
                ("We are a listed company. Does this apply?", "No. Section 119(3) applies only to a company in which the "
                 "public are not substantially interested."),
                ("Does a funding round wipe out our losses?", "It can, if the earlier shareholders end the year with "
                 "less than 51% of the votes. An eligible start-up keeps losses of its first ten years if none of the "
                 "earlier shareholders sold any of their shares."),
                ("A shareholder died and the shares went to his children.", "A change due to the death of a shareholder "
                 "is outside the test (section 119(4)(a)): the losses are not lost because of it."),
                ("A new partner joined our firm.", "Section 119(1) takes away only a retired or deceased partner’s "
                 "share of the loss. A partner joining does not cost the firm any loss."),
                ("I bought a running business from its owner.", "You can’t use the seller’s old losses: only the person "
                 "who made the loss can (section 119(2)), unless you inherited the business. Amalgamations and "
                 "demergers of companies have their own rules (sections 116 onward), not covered here."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department. The shareholding figures are your own: check the "
              "register of members for each loss year with a chartered accountant before relying on the answer.",
        sources=[ACT, FA, FAQ_ITD],
        verified=VERIFIED,
    )]
