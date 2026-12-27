"""Refund of TDS a payer bore from its own pocket when none was due (round 81, C20, English only). Script: static/t/tds-own-pocket.js. Tests:
tests/tds_own_pocket.json. CSS prefix: tp-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620); Finance Act, 2026 has no amendment of section 434:
  - 434(1), page 450: "under an agreement or other arrangement, in writing, the tax deductible on any income, other than interest in section
    393(2) (Table: Sl. No. 17), is to be borne by the person by whom the income is payable"; having paid it, that person "claims that no tax was
    required to be deducted on such income, he may, within thirty days from the date of payment of such tax, file an application before the
    Assessing Officer". 434(3): no rejection without "an opportunity of being heard". 434(5): order "within six months from the end of the month
    in which application under sub-section (1) is received."
  - 357(m), page 379: "an order made under section 434" can be appealed to the Commissioner (Appeals); 358(3)(b), page 380: thirty days from the
    date on which intimation of the order is served; 358(5): late appeal on sufficient cause.
  - 393(2) Table Sl. No. 17, page 407: interest (other than Sl. Nos. 2 to 5) or any other sum to a non-resident. 393(10), page 417: grossing up.
  - Income-tax Rules, 2026 as first notified: rule 230, Form No. 160, by the claimant or an authorised agent, with a copy of the agreement; rule
    219(6), Form No. 139, a deductor's claim for refund of a sum paid under Chapter XIX-B.
Not settled or not read, hedged on the page: (a) whether 434 covers payments to residents ("any income"; the old section 239A was for section 195
payments); (b) the 1961 Act, for tax deposited before 1 April 2026; (c) relief for a late application; (d) interest on this refund (section 437 does
not name it); (e) how the officer treats credit already claimed by the payee."""

SLUG = "wrongly-borne-tds-refund"
VERIFIED = "2026-12-27"
ACT = ("Income-tax Act, 2025: section 434, refund for denying liability to deduct tax (Gazette page 450); section 393(10), tax borne by the payer (page 417); "
       "sections 357(m) and 358(3), appeal (pages 379 to 380)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rule 230, Form No. 160; rule 219(6), Form No. 139",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
CSS = (".tp-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;"
       "overflow-wrap:anywhere}"
       "@media screen{:root[data-skin=editorial] .out .tp-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".tp-l{margin:6px 0 0;padding-inline-start:20px}.tp-l li{margin:4px 0}")


def tools(ui):
    fs, fld, sel, date = ui.fs, ui.fld, ui.sel, ui.date

    def private(fid, label, ph):
        return fld(fid, label, "Not saved, not put in links", ph, kind="text").replace(f'id="{fid}"', f'id="{fid}" data-nosave', 1)

    form = (fs("The payment",
               sel("kind", "What did you pay for?", [("fee", "Fee, royalty or other sum to a non-resident"), ("int", "Interest to a non-resident"), ("res", "A payment to a resident")])
               + sel("bor", "Who bore the tax?", [("me", "I did, on top of what I paid"), ("pay", "The payee, it was cut from their money")])
               + sel("agr", "Does a written agreement say you bear it?", [("yes", "Yes, in writing"), ("no", "No, or only spoken"), ("ns", "Not sure")])
               + sel("due", "Was any tax due to be deducted?", [("none", "No, none at all"), ("part", "Yes, but less than I paid"), ("yes", "Yes, all of it"), ("ns", "Not sure")],
                     "For example, the income is not taxable in India"))
            + fs("The tax", date("pd", "Date you deposited the TDS", "The date on the challan") + fld("amt", "Tax you deposited", "Optional, in rupees", "1,00,000")
                 + date("ad", "Date you applied for the refund", "Blank if you have not applied"))
            + ui.opt("For your claim outline", private("me", "Your name or business", "Name") + private("pn", "Payee and country", "Name, country")))
    return [dict(
        slug=SLUG, group="business", also=["filing", "nri"], order=48, who=["biz"],
        name="Refund of TDS you bore yourself",
        title="TDS paid from your own pocket: claim it back",
        desc="Bore the TDS yourself and later found none was due? Check if you can claim it back under the 2025 Act, the 30-day last date and a claim outline.",
        blurb="Bore the TDS yourself and later found none was due? Check if you can claim it back, the 30-day last date and a claim outline.",
        keywords=["tds borne by payer refund", "section 434 refund", "section 239a", "form 160", "form 29d", "net of tax contract refund", "tds paid by mistake non resident",
                  "refund of tds to deductor", "grossed up tds refund", "deny liability to deduct tax"],
        h1="You paid the TDS yourself, and none was due: the refund",
        lede="Some contracts make the payer bear the tax, so the payee gets the full amount. If no tax was due at all, the payer can ask for it back, but "
             "only within 30 days of depositing it. Check the conditions, the last date and what to write.",
        form=form, script="t/tds-own-pocket.js", scripts=["t/eq-common.js"], css=CSS, layout="stack",
        example={"kind": "fee", "bor": "me", "agr": "yes", "due": "none", "pd": "2026-12-10", "amt": 100000},
        empty="Enter the date you deposited the TDS.",
        out_title="Your refund check",
        next=[("foreign-remittance-paperwork-checker", "Paying someone abroad? The forms your bank wants", "en"),
              ("tds-statement-correction-window", "Mistake in a filed TDS statement? Last date to correct it", "en"),
              ("dtaa-benefit-checker", "Does a tax treaty lower the TDS?"),
              ("appeal-deadline-and-fee-calculator", "Refund refused? Appeal deadline and fee")],
        assume="You say whether tax was due. This page does not decide it. The 30 days leave out the day of deposit. If the last date is a holiday, do not count on extra time.",
        small="Information, not advice. The outline is your own notes, not the official form. Not the Income Tax Department.",
        sections=[
            ("Who can use this refund", ui.bullets([
                "A written agreement or arrangement says the payer bears the tax (section 434, old 239A).",
                "The payer has deposited the tax, and says none had to be deducted on that income.",
                "The payment is not interest to a non-resident of the usual kind.",
                "The payer applies to the Assessing Officer within 30 days from the date the tax was paid.",
            ])),
            ("How the claim runs", ui.steps([
                ("Apply", "Use Form No. 160 (old Form 29D), yourself or through an authorised agent, with a copy of the written agreement."),
                ("The officer may ask questions", "You must get a chance to be heard before a rejection."),
                ("The order", "Due within six months from the end of the month in which the application is received."),
                ("If it is refused", "You can appeal to the Commissioner (Appeals), within 30 days from being served with the order."),
            ])),
            ("If this refund does not fit", ui.table(["What happened", "Where to look"], [
                ["You deposited more than was due", "The deductor’s refund claim in Form No. 139"],
                ["The payee’s money was cut", "The payee claims the credit or refund in their own return"],
                ["Wrong PAN, section or amount in the statement", "A correction statement"],
            ])),
            ("Questions", ui.faq([
                ("Why is the amount I bore more than the plain rate?", "When the payer bears the tax, the income is grossed up: tax is worked out so that the payee still gets the full agreed sum after it."),
                ("Can I apply after 30 days?", "Section 434 gives no extra time. Ask a chartered accountant quickly whether anything else is open to you."),
                ("Will I get interest on the refund?", "The interest section does not name this refund, so do not count on it. Ask your adviser."),
                ("What if the payee already claimed the credit?", "Tell your adviser and be open about it in the claim. The same tax should not be claimed twice."),
                ("Is anything I type saved?", "Your answers and dates stay in this browser, and Start again clears them. The names are not saved."),
            ])),
        ],
        sources=[ACT, RULES], verified=VERIFIED,
    )]
