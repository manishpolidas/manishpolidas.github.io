"""Closing a business or firm: the tax checklist (round 82, English only). Who ran it, what happened and the date in; the notice day, returns, who
stays answerable. Script: static/t/closing-firm.js. Tests: tests/closing_firm.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 320 (pages 351 to 352, old 176): (1) income up to the discontinuance "may, at the discretion of the Assessing Officer, be charged to tax in
    that tax year"; (3) notice "within fifteen days thereof"; (4), (5) later receipts; (6) notice may go to any person who was a partner, or the
    principal officer; (7) return "within such period, not being less than seven days".
  - section 321 (page 352, old 177): association of persons, members jointly and severally liable.
  - section 322 (pages 352 to 353, old 178): liquidator's notice "within thirty days after he has become such liquidator"; officer notifies the amount
    within three months; no parting with assets until then, with the exceptions in (4); personal liability (5), (6); (8) Insolvency Code prevails.
  - section 323 (pages 353 to 354, old 179): directors of a private company.
  - section 325(5) (page 354): revised partnership deed with the return.
  - sections 327 to 331 (pages 355 to 356, old 187, 188, 188A, 189, 167C): change in constitution; succession of firms; partners jointly and severally
    liable; assessment "as if no such dissolution or discontinuance had taken place"; LLP partners. Section 2(45) (firm includes an LLP).
  - section 313 (pages 345 to 346, old 170): predecessor taxed up to the date of succession, successor after; (4) recovery from the successor for the
    year of succession and the year before.
  - section 119(1), (2) (page 156, old 78): losses on a change of partners or of owner.
  - section 263(1)(b) (page 291): companies and firms file regardless of income or loss. 536(2)(c) (page 491): years up to 2025-26.
Rules, 2026 as first notified: searched for "discontinu" and "liquidat"; no form for either notice found.
Dates from tools/tax_calendar.py. Fact.html (Finance Act, 2026) searched: no change to these sections.
Not confirmed, hedged on the page: a penalty for a late closure notice; that handing over needs no closure notice (our reading); how 331 sits with 329
and 330 for an LLP; GST, Registrar, TAN and PAN steps; capital gains on assets given to partners (not worked out)."""
import tools.tax_calendar as cal
from tools.business_after_death import DATES, TDSQ

SLUG = "closing-a-firm-tax-checklist"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 313, succession (Gazette pages 345 to 346); sections 320 to 323, closure, liquidators and directors (pages 351 to 354); "
       "sections 325 to 331, firms and partners (pages 354 to 356); section 119, losses (page 156); section 263(1), returns (pages 290 to 291)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

CSS = ".cf-l{margin:6px 0 0;padding-inline-start:20px}.cf-l li{margin:6px 0}"


def tools(ui):
    fs, sel, date = ui.fs, ui.sel, ui.date
    ny = [("ns", "Not sure"), ("yes", "Yes"), ("no", "No")]
    form = fs("The business",
              sel("ent", "Who ran it?", [("", "Choose one"), ("prop", "One owner"), ("firm", "A partnership firm"), ("llp", "A limited liability partnership"),
                                         ("aop", "An association of persons"), ("co", "A company")])
              + sel("why", "What happened?", [("stop", "The business stopped"), ("diss", "It was dissolved and the business stopped"),
                                              ("wind", "It is being wound up by a liquidator"), ("hand", "Someone else took it over and runs it"),
                                              ("part", "Partners joined or left, and it carries on")])
              + date("cdate", "Date it happened", "The last day of business, or the day it changed hands")
              + date("ldate", "Date the liquidator was appointed", "Only for a company being wound up")
              + sel("aud", "Do the accounts need an audit?", ny)
              + sel("tds", "Did it deduct TDS?", ny, "For example on salaries, rent or contractors")
              + sel("op", "Any tax notice, case or demand open?", ny))
    return [dict(
        slug=SLUG, group="business", order=63, who=["biz"],
        name="Closing a business: tax checklist",
        title="Closing a firm or business: the income tax checklist",
        blurb="Shutting a business, dissolving a firm or handing it over? See the notice day, the returns due and who stays liable for the tax.",
        keywords=["closure of business income tax", "dissolution of firm tax", "section 320", "section 176", "notice of discontinuance", "partner liability after dissolution",
                  "section 189", "winding up liquidator notice", "succession of business", "close partnership firm"],
        h1="Closing a firm or business: tax checklist",
        desc="Shutting a business, dissolving a firm or handing it over? See the 15-day notice, the returns still due and who stays liable for the tax afterwards.",
        lede="Closing a business does not close its tax file. Pick who ran it, what happened and the date. You get the day to tell the Assessing Officer, "
             "the returns still due and who can be asked for unpaid tax. Nothing leaves your browser.",
        form=form, script="t/closing-firm.js", css=CSS, data={"dates": DATES, "tdsq": TDSQ},
        example={"ent": "firm", "why": "diss", "cdate": "2026-11-30", "aud": "no", "tds": "yes", "op": "no"},
        empty="Choose who ran the business and enter the date.",
        out_title="Your closing checklist",
        next=[("closed-business-receipts-tax-calculator", "Money still coming in? See if it is taxed", "en"),
              ("business-asset-sale-calculator", "Selling machinery or other business assets"),
              ("dead-proprietor-business-tax-duties", "The owner has died? The steps for the family", "en"),
              ("who-signs-the-return", "Who signs the last return", "en")],
        assume="Income tax only. Covers the notice, returns and liability, not the tax on assets sold or shared out among partners.",
        small="Information, not advice. Not the Income Tax Department.",
        sections=[
            ("The closure notice", ui.bullets([
                "Anyone who stops a business or profession must tell the Assessing Officer within fifteen days (section 320, old 176).",
                "We found no set form for it in the Income-tax Rules, 2026 as first notified. A dated letter is the usual way. Give the name, PAN, nature of business, last day, and an address for later letters.",
                "Keep proof that it was sent. This page has not confirmed what follows if it is late; send it anyway.",
            ])),
            ("Who stays liable", ui.table(["Business", "Who can be asked for unpaid tax"], [
                ["One owner", "The owner"],
                ["Firm", "Everyone who was a partner when it closed, and the legal heirs of a partner who has died. Each can be asked for the whole amount (section 330, old 189)"],
                ["Limited liability partnership", "The same rule covers it, as the Act counts it as a firm. In liquidation, a partner may avoid tax that cannot be recovered by proving it was not due to their gross neglect or breach of duty (section 331, old 167C)"],
                ["Association of persons", "Everyone who was a member when it closed (section 321, old 177)"],
                ["Private company", "The company. If the tax cannot be recovered, its directors of that year, unless they prove it was not due to their gross neglect or breach of duty (section 323, old 179)"],
                ["Company being wound up", "The liquidator personally, if they skip the notice or part with assets too early (section 322, old 178)"],
            ])),
            ("If someone takes it over", "<p>The old owner is taxed up to the date of the change and the new owner after it (section 313, old 170). If tax for that year or the year before "
             "cannot be recovered from the old owner, the new owner can be asked for it, and may then claim it back. So a buyer should ask for proof that tax is paid. "
             "Past losses stay with the old owner, unless the business was inherited (section 119, old 78).</p>"),
            ("Questions", ui.faq([
                ("Can the officer tax us before the year ends?", "Yes. The officer may tax the income up to the closing date in the same year. A notice can go to any former partner, and may give as little as seven days to file."),
                ("The firm made no money. Is a return still needed?", "Yes. A firm or company files whether it has income or a loss."),
                ("Can a partner agree not to be liable?", "Partners can agree among themselves who bears the tax. That does not stop the department from asking any one of them."),
                ("What if the closure was before 1 April 2026?", "For years up to 2025-26 the 1961 Act and its procedure still apply. The old section numbers are given beside the new ones."),
                ("What about GST, the Registrar, TAN and PAN?", "Each has its own closing steps. This page has not checked them. Ask on the GST and company registry portals, and keep the PAN active until the last return and refund are done."),
            ])),
        ],
        sources=[ACT, cal.FAQ], verified=VERIFIED,
    )]
