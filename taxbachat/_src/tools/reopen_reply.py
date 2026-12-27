"""Reply to a show-cause notice before a year is reopened (round 81, English only): checks the notice against section 281 and the time
limits, lists points to raise and drafts a plain letter in the user's own name. Script: static/t/reopen-reply.js. Tests:
tests/reopen_reply.json. The time limits come from the tax time limits checker (tax-time-limits.js), not from a second copy.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 280(1) (page 315): notice with "a copy of the order passed under section 281(3)"; 280(4) (page 315): only if "there is information
    with the Assessing Officer which suggests that the income chargeable to tax has escaped assessment"; 280(6) (page 316): what counts.
  - section 281(1) and (2) (page 316): "a notice to show cause as to why notice under section 280 should not be issued", "accompanied by the
    information"; "the assessee may furnish his reply within such period, as specified therein" (no minimum number of days is given).
  - section 281(3) (page 316): order "with the prior approval of the specified authority determining whether or not it is a fit case"; 281(4):
    not needed for section 260 scheme information, Approving Panel directions, or a finding or direction in an order.
  - section 282(2) and (3) (page 317): four years, or six years where the escaped income "as per the information with the Assessing Officer,
    amounts to or is likely to amount to fifty lakh rupees or more"; not within one year. Section 284 (page 317): specified authority.
  - section 285(2) (page 317): proceedings dropped where the amount assessed was not lower than rightly due and the order was not challenged.
  - section 286(1) Table Sl. No. 4 (page 318): one year from the end of the financial year in which the section 280 notice was served.
  - section 263(6)(c)(ix) (page 293): no updated return once 36 months have passed from the end of the year after the tax year and a section 281
    notice has been issued, unless the 281(3) order finds the case not fit.
  - section 523 (page 486): objections on service must be raised before the assessment is completed.
  - section 536(2)(c) (page 491): tax years beginning before 1 April 2026 stay with the 1961 Act.
Finance Act, 2026: section 71 inserts 279(3) (the Assessing Officer for sections 280 and 281 is one "other than the National Faceless
Assessment Centre or any assessment unit"); section 9 inserts the same rule as 147A of the 1961 Act; section 72 substitutes 280(1)(c) (at least
thirty days); section 73 substitutes 283. Sections 281, 282, 284 and 285 are not amended.
e-Filing portal, Reassessment Proceedings FAQs (read 27 December 2026): questions 1, 2, 4, 5, 6, 8 and 10.
Not read, hedged on the page: sections 148A and 149 of the 1961 Act (no time limit is worked out for years up to 2025-26); what follows from a
defect, which officers and courts decide. "Short" (under seven days) is this page's own prompt to ask for more time, not a limit in the Act."""

from tools.tax_time_limits import BIG

SLUG = "reopening-show-cause-reply"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 263(6) (Gazette page 293), sections 279 to 286 (pages 315 to 318), section 523 (page 486), section 536(2) "
       "(page 491)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: sections 9 and 71 to 73, reassessment notices", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
FAQ = ("e-Filing portal: Reassessment Proceedings FAQs",
       "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/reassessment-proceedings")

CSS = (".rs-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;"
       "overflow-wrap:anywhere}"
       "@media screen{:root[data-skin=editorial] .out .rs-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".rs-l{margin:6px 0 0;padding-inline-start:20px}.rs-l li{margin:4px 0}")


def tools(ui):
    fs, fld, sel, seg, date, chk = ui.fs, ui.fld, ui.sel, ui.seg, ui.date, ui.chk
    y0 = int(ui.TAX_YEAR[:4])
    years = [(str(y), f"{y}-{str(y + 1)[2:]}") for y in range(2026, max(2030, y0 + 1) + 1)]
    form = (fs("The notice",
               sel("ty", "Tax year in the notice", [("", "Choose the year")] + years + [("old", "2025-26 or earlier")], "Assessment year 2026-27 means 2025-26")
               + date("nd", "Date on the notice")
               + date("sv", "Date it reached you", "Portal or e-mail: usually the day it was sent")
               + date("rb", "Reply date in the notice", "Blank if it gives none")
               + sel("who", "Who issued it?", [("ns", "Not sure"), ("ao", "A named Assessing Officer"), ("nfac", "The National Faceless Assessment Centre or an assessment unit")])
               + seg("info", "Is the information attached?", [("yes", "Yes"), ("part", "Only in part"), ("no", "No")], "The facts the officer relies on, not just a figure")
               + sel("basis", "Where did the information come from?", [
                   ("ns", "The notice does not say"), ("rms", "The Board’s risk checks, such as AIS data"), ("audit", "An audit objection"),
                   ("treaty", "Another country"), ("survey", "A survey"), ("scheme", "Faceless collection of information (section 260)"),
                   ("order", "An order of a court, Tribunal or other authority"), ("other", "Something else")]))
            + fs("The amount",
                 fld("ei", "Income said to have escaped tax", "As the notice puts it. Blank if it gives no figure")
                 + fld("ex", "How much of it you can explain", "With papers to prove it"))
            + fs("Your explanation", chk("a_ret", "It is already in my return") + chk("a_not", "It is not mine, or is counted twice")
                 + chk("a_ex", "It is not income", "A loan, an exempt receipt or a transfer between my own accounts")
                 + chk("a_cost", "Only the profit is income, not the full amount") + chk("a_miss", "Some of it was left out of my return"),
                 "Tick only what is true. Each one adds a part to the draft."))
    return [dict(
        slug=SLUG, group="filing", order=46, who=["salaried", "biz", "inv", "senior"],
        name="Reopening show-cause: check and reply",
        title="Reopening show-cause notice: check and reply",
        blurb="Got a show-cause before a past year is reopened? Check the notice and its time limit, and build a draft reply.",
        keywords=["show cause notice before reassessment", "148a reply", "148a(1) notice reply", "section 281 notice", "reply to 148a notice", "reopening of assessment",
                  "income escaped assessment", "reassessment notice reply format", "section 148a time limit", "50 lakh escaped income"],
        h1="Show-cause before reopening a year: check it and reply",
        desc="Got a show-cause before a past tax year is reopened? Check the notice and its time limit under section 281, see points to raise and draft your reply.",
        lede="This notice comes before a year is reopened, so your reply can stop it here. Enter what the notice says to check its time limit, "
             "see the points worth raising and get a plain draft to finish in your own words. Nothing leaves your browser.",
        form=form, script="t/reopen-reply.js", scripts=["t/eq-common.js", "t/tax-time-limits.js"], css=CSS, layout="stack", data={"big": BIG},
        example={"ty": str(y0), "nd": f"{y0 + 3}-06-10", "sv": f"{y0 + 3}-06-10", "rb": f"{y0 + 3}-06-25", "who": "ao", "info": "part", "basis": "rms",
                 "ei": "1800000", "ex": "1500000", "a_ret": True, "a_cost": True},
        empty="Choose the tax year in the notice.",
        out_title="Your notice, checked",
        next=[("notice-served-date-and-reply-clock", "Not sure when it was served? Work out the dates", "en"),
              ("ca-handoff-pack", "Pack your papers for a chartered accountant"),
              ("tax-time-limits-checker", "Time limits for other notices"),
              ("scrutiny-notice-first-response", "Scrutiny or inquiry notice instead?", "en")],
        assume="Works out time limits for tax year 2026-27 onward only. It reads what you enter, not the notice itself.",
        small="Information, not advice. The draft is your own letter to edit, not an official form. Not the Income Tax Department.",
        sections=[
            ("What happens, step by step", ui.steps([
                ("Show-cause notice", "The officer sends you the information and asks why the year should not be reopened (section 281, old 148A)."),
                ("Your reply", "You answer by the date in the notice. The 2025 Act names no minimum number of days, so ask early if you need more."),
                ("An order", "The officer weighs your reply and decides whether the case is fit to reopen. A Joint or Additional Commissioner, or a Joint or Additional Director, must approve it first."),
                ("Reopening, or not", "If it goes ahead, a notice under section 280 (old 148) comes with a copy of that order. You get at least thirty days to file a return for the year."),
                ("The new assessment", "It is due within one year from the end of the financial year in which the section 280 notice was served. Some periods are left out of that count."),
            ])),
            ("Time limits for the show-cause", ui.table(["Escaped income", "Last date", "For tax year 2026-27"], [
                ["Below ₹50 lakh", "Four years from the end of the tax year", "31 March 2031"],
                ["₹50 lakh or more, going by the officer’s information", "Six years from the end of the tax year", "31 March 2033"],
                ["Any amount", "Not within one year from the end of the tax year", "Not before 1 April 2028"],
            ]) + "<p>These are in section 282. A case that follows an order of a court, Tribunal or other authority can come later (section 283).</p>"),
            ("When no show-cause is needed", "<p>The officer can skip this step where the information came through the faceless collection scheme, from the "
             "Approving Panel on tax avoidance, or from a finding or direction in an order. A senior officer’s approval is still needed before the reopening notice.</p>"),
            ("Notices for 2025-26 and earlier", "<p>These stay under the Income-tax Act, 1961, even when they are sent now. The portal’s FAQ says so for every year up to assessment "
             "year 2026-27. The steps are much the same, but the time limits differ, and this page does not work them out.</p>"),
            ("Questions", ui.faq([
                ("Will a mistake in the notice end the case?", "Not by itself. The officer may correct it, and courts decide what each mistake means. Raise it early, and answer on the facts too."),
                ("What is the strongest reply?", "Papers that match the figure. Show where the amount is in your return, or why it is not your income."),
                ("I did leave some income out. What now?", "See a chartered accountant before you reply. An updated return may still be open, but not in every case, and it costs extra tax."),
                ("Can I ask for the case to be dropped later?", "Yes, in one situation: you were already assessed on at least the right amount, even counting this income, and you did not challenge that order (section 285(2))."),
                ("Is anything I type saved?", "Your choices stay in this browser, and Start again clears them. The draft has blanks for your name and PAN, so they are never typed here."),
            ])),
        ],
        sources=[ACT, FA, FAQ], verified=VERIFIED,
    )]
