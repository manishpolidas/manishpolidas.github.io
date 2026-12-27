"""Returned to India: can the special NRI rate carry on? (round 78, English only). Section 217(1) of the Income-tax Act, 2025
(old 115H): each asset tested, a draft of the declaration, and the 20% rate against the resident's slabs. The plan of the first three
years back (status, accounts, checklist) is returning-nri-planner, which does not cover this. Script: static/t/nri-return-concession.js.
Tests: tests/nri_return_concession.json. CSS prefix: rc-.

Read on 27 December 2026:
  - Income-tax Act, 2025 (egazette 265620), section 212 (pages 248 to 249): foreign exchange asset, investment income, the specified assets;
    section 214 (page 249), Table Sl. No. 1: "Income from investment" 20% (from static/tax.js here).
  - Finance Act, 2026 (egazette 271439), section 60, new section 217(1): "becomes assessable as a resident in India in respect of total
    income in a subsequent year"; "furnishes a declaration in writing to the Assessing Officer along with his return of income under
    section 263 for the tax year for which he is so assessable"; "any foreign exchange asset referred to in section 212(e) other than shares
    in an Indian company"; "for that tax year and every subsequent tax year until the transfer or conversion (otherwise than by transfer)
    of such assets into money". New 217(2), the yearly opt-out, speaks only of "A non-resident Indian".
Not settled by the text, hedged on the page: (a) an asset bought after becoming resident; (b) a deposit renewed on maturity; (c) whether
gains, and not only income from holding, are covered; (d) whether a resident who declared can later give it up; (e) a declaration sent
with a late or revised return; (f) bank deposits as company deposits; (g) a first resident year before the 2025 Act began."""

SLUG = "returning-nri-continue-concession"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 212, the kinds of asset (Gazette pages 248 to 249); section 214, the rate (page 249)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026: section 60, new section 217, the declaration on becoming resident",
        "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = (".rc-d{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;"
       "overflow-wrap:anywhere}"
       "@media screen{:root[data-skin=editorial] .out .rc-d{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".rc-l{margin:6px 0 0;padding-inline-start:20px}.rc-l li{margin:4px 0}")


def tools(ui):
    fs, seg, fld, sel, date = ui.fs, ui.seg, ui.fld, ui.sel, ui.date
    y0 = int(ui.TAX_YEAR[:4])
    years = [(str(y), f"{y}-{str(y + 1)[2:]}") for y in range(y0 + 1, y0 - 4, -1)]
    kinds = [("dep", "Deposit with an Indian company that is not private"), ("deb", "Debentures of an Indian company that is not private"),
             ("gs", "Central government securities"), ("sh", "Shares in an Indian company"),
             ("no", "Anything else (fund units, property, gold...)")]
    row = (sel("ak_{i}", "What it is", kinds, pick="dep")
           + fld("an_{i}", "Name for your draft", "Optional. Not saved, not put in links", "Company and folio", kind="text").replace(
               'id="an_{i}"', 'id="an_{i}" data-nosave', 1)
           + seg("af_{i}", "Bought with convertible foreign currency?", [("yes", "Yes"), ("no", "No")], "Money sent from abroad, for example")
           + seg("aw_{i}", "When you bought it", [("nr", "While non-resident"), ("res", "After becoming resident")])
           + fld("ai_{i}", "Income from it in the year", "Interest or dividend, before TDS. Leave out gains", "3,00,000")
           + date("ax_{i}", "Date sold or cashed", "Blank if you still hold it. A deposit that matures may count as cashed"))
    form = (fs("Your return to India",
               seg("was", "Were you a non-resident Indian before?", [("yes", "Yes"), ("no", "No")],
                   "Not resident in India, and an Indian citizen or a person of Indian origin")
               + sel("yr", "First tax year you are resident again", years, "April to March. Resident here includes not ordinarily resident", pick=str(y0))
               + seg("dec", "The declaration for that year", [("todo", "Not made yet"), ("done", "Sent with my return"), ("miss", "Return filed without it")]))
            + ui.rep("as", "What you hold", row, label="Asset", add="Add another asset", most=15, least=1)
            + ui.opt("For the tax comparison", fld("oth", "Your other income for the year", "Taxed at slab rates, after the standard deduction", "15,00,000")))
    return [dict(
        slug=SLUG, group="nri", also=["invest"], order=9, who=["nri", "inv"],
        name="Returned to India: keep the NRI rate?",
        title="Back in India: can the 20% NRI rate continue?",
        blurb="Became resident again? See which deposits and bonds can keep the special NRI rate, if it saves tax, and a draft declaration.",
        keywords=["section 115h", "section 217", "returning nri 20 percent", "nri became resident", "nri concession continue", "115h declaration",
                  "foreign exchange asset resident", "chapter xii-a after return"],
        h1="Back in India: can the NRI rate continue on your investments?",
        desc="Became resident after years as an NRI? Check which deposits and bonds can keep the 20% rate, if it beats your slab rate, and "
             "draft your declaration.",
        lede="When an NRI becomes resident, the special 20% rate can carry on for income from some assets bought with foreign "
             "currency, but only if you ask in writing with that year’s return. List what you hold to see what qualifies, whether it "
             "saves you tax, and a draft to work from. Nothing leaves your browser.",
        form=form, script="t/nri-return-concession.js", scripts=["t/eq-common.js"], css=CSS, layout="stack",
        example={"was": "yes", "yr": str(y0), "dec": "todo", "ak_1": "dep", "af_1": "yes", "aw_1": "nr", "ai_1": "300000", "oth": "3000000"},
        empty="Enter the year’s income from at least one asset.",
        out_title="What can keep the NRI rate",
        next=[("returning-nri-planner", "Plan your first three years back"),
              ("nri-special-regime-compare", "Still non-resident? Special or normal rules", "en"),
              ("residential-status-calculator", "Check the year you became resident")],
        related=["nri-special-20-percent-regime", "rnor-status-on-return"],
        assume=f"Tax uses {ui.TAX_YEAR} new-regime rates with cess, for someone under 60. Assets marked unclear are left at slab rates.",
        sections=[
            ("What carries on, and what does not", ui.table(["Asset bought with foreign currency", "Can the rate continue?"], [
                ["Deposits with an Indian company that is not private", "Yes, with the declaration"],
                ["Debentures of an Indian company that is not private", "Yes, with the declaration"],
                ["Central government securities", "Yes, with the declaration"],
                ["Shares in an Indian company", "No. The Act leaves them out"],
                ["Fund units, property, gold", "No. They are not in the list, unless the government has notified them"],
            ])),
            ("How to ask for it", ui.steps([
                ("Find the first year you are resident", "It is the first tax year after your years abroad in which you meet the residence test."),
                ("Compare the tax first", "20% applies from the first rupee. If your slab rate is lower, the declaration costs you money."),
                ("Write the declaration", "Say that sections 212 to 216 should continue to apply to the income from these assets, and list them."),
                ("Give it with that year’s return", "It goes to the Assessing Officer along with the return for the first resident year. Keep proof that you sent it."),
            ]) + "<p>This is section 217(1) of the 2025 Act (old section 115H).</p>"),
            ("Think before you sign", ui.bullets([
                "It runs “for that tax year and every subsequent tax year” until the asset is sold or turned into money.",
                "The yearly right to give up the special rules is written for a non-resident Indian. The Act does not say that a resident who has "
                "declared can drop out later.",
                "The special rules allow no expense against this income.",
            ])),
            ("Where the Act leaves a gap", ui.bullets([
                "It does not say what happens to an asset you buy after becoming resident, or a deposit you renew.",
                "It speaks of “investment income”. Whether gains on a later sale are covered too is not spelled out.",
                "It does not say whether a bank’s deposit counts as a deposit with a company.",
                "It does not deal with a declaration sent with a late or revised return.",
            ]) + "<p>Ask a chartered accountant on any of these before you rely on the lower rate.</p>"),
            ("Questions", ui.faq([
                ("Is there an official form for the declaration?", "The section asks for “a declaration in writing” and names no form. Check the e-filing portal when you "
                 "file, in case the return has a place for it."),
                ("What about my NRE and FCNR accounts?", "They follow other rules, about your status and the kind of account. See the moving-back planner."),
                ("Is anything I type saved?", "Amounts and choices stay in this browser, and Start again clears them. The asset names, and the "
                 "draft itself, are not saved."),
            ])),
        ],
        small="Information, not advice. The draft is your own note, not an official form. Not the Income Tax Department.",
        sources=[ACT, FA26], verified=VERIFIED,
    )]
