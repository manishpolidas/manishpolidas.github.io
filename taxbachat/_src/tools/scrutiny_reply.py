"""Scrutiny or inquiry notice: first response (round 80, English only). What the notice can ask, whether it came in time, a numbered list of
papers and a plain draft reply in the user's own name. Script: static/t/scrutiny-reply.js. Tests: tests/scrutiny_reply.json.
tax-time-limits-checker has the limits for every kind of notice; this page repeats only the scrutiny one, for the reply.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 268(1) (page 301): a notice to someone who made a return, or whose time to file has expired, "(a) where such person has not made
    a return within the time allowed under section 263(1) or before the end of the financial year succeeding the relevant tax year, to
    furnish a return"; "(b) to produce ... such accounts or documents"; "(c) to furnish in writing and verified ... information ...
    (including a statement of all assets and liabilities ...)". It sets no last date for the notice itself.
  - section 268(2) (page 301): Joint Commissioner's approval before asking for assets and liabilities "not included in the accounts"; no
    "accounts relating to a period more than three years prior to the relevant tax year".
  - section 270(8) and (9) (page 305): attend, or produce "any evidence on which the assessee may rely in support of the return"; "No notice
    under sub-section (8) shall be served on the assessee after the expiry of three months from the end of the financial year in which the
    return is furnished."
  - section 271(1) and (2) (pages 306 to 307): best judgment assessment for not complying, after a notice to show cause.
  - section 286(1) Table Sl. No. 1 (page 317): assessment order within one year from the "End of the financial year succeeding the relevant
    tax year"; 286(3) excludes some periods. Finance Act, 2026 section 74 replaces 286(2) only (transfer pricing: twelve months more).
  - section 465(1)(d) (page 462): penalty for not complying with a notice under 268(1) or 270(8).
  - section 523 (page 486): objection to a late notice must be raised before the assessment is completed.
  - Income-tax Rules, 2026 as first notified, rule 176(2)(c), (e), (3)(d), (f), (g), (h): faceless replies through the registered account,
    more time on application, no personal appearance, video hearing on request where a change is proposed.
Not read, hedged on the page: the 1961 Act (sections 142(1), 143(2)) for years up to 2025-26; the same three months are used for returns
filed from 1 April 2021, as notice-explainer does. The papers for each topic are a practical list, not in the Act."""

SLUG = "scrutiny-notice-first-response"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 268 (Gazette page 301), section 270(8) and (9) (page 305), section 271 (pages 306 to 307), section 286(1) "
       "(page 317), section 465(1) (page 462), section 523 (page 486)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rule 176, faceless assessment",
         "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")
PORTAL = ("e-Filing portal: respond to e-Proceedings, user manual", "https://www.incometax.gov.in/iec/foportal/help/respond-to-e-proceedings")

CSS = (".sr-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;"
       "overflow-wrap:anywhere}"
       "@media screen{:root[data-skin=editorial] .out .sr-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".sr-l{margin:6px 0 0;padding-inline-start:20px}.sr-l li{margin:4px 0}")


def tools(ui):
    fs, fld, sel, date, chk = ui.fs, ui.fld, ui.sel, ui.date, ui.chk
    y0 = int(ui.TAX_YEAR[:4])
    years = [(str(y), f"{y}-{str(y + 1)[2:]}") for y in range(2026, max(2030, y0 + 1) + 1)]

    def private(fid, label, ph):
        return fld(fid, label, "Not saved, not put in links", ph, kind="text").replace(f'id="{fid}"', f'id="{fid}" data-nosave', 1)

    form = (fs("The notice",
               sel("kind", "What does it ask?", [("scr", "Scrutiny: prove what is in my return"), ("doc", "Inquiry: send accounts or documents"),
                                                 ("info", "Inquiry: answer questions in writing"), ("ret", "Inquiry: file a return")],
                   "Scrutiny is section 270(8), old 143(2). Inquiry is 268(1), old 142(1)")
               + sel("ty", "Tax year in the notice", [("", "Choose the year")] + years + [("old", "2025-26 or earlier")], "Assessment year 2026-27 means 2025-26")
               + date("fd", "Date you filed the return", "Blank if you have not filed")
               + date("sv", "Date the notice was served on you", "Portal or e-mail: usually the day it was sent")
               + date("rb", "Reply date in the notice"))
            + fs("What it asks about", chk("q_sal", "Salary") + chk("q_hp", "House property or rent") + chk("q_cg", "Sale of shares, funds or property")
                 + chk("q_biz", "Business or profession") + chk("q_int", "Interest, dividends or other income") + chk("q_ded", "Deductions and exemptions")
                 + chk("q_cash", "Cash deposits or large credits") + chk("q_loan", "Loans or gifts received") + chk("q_for", "Foreign income or assets"),
                 "Tick only what the notice names.")
            + ui.opt("For your draft reply", private("nm", "Your name", "Name") + private("ref", "Notice number", "As printed on the notice")))
    return [dict(
        slug=SLUG, group="filing", order=45, who=["salaried", "biz", "inv", "senior"],
        name="Scrutiny notice: first response",
        title="Scrutiny notice reply: papers and draft",
        blurb="Got a scrutiny or inquiry notice? See what it can ask, whether it came in time, the papers to gather and a draft reply.",
        keywords=["scrutiny notice reply", "143(2) reply", "142(1) reply", "section 270(8)", "section 268(1)", "scrutiny documents list",
                  "faceless assessment reply", "scrutiny notice time limit", "reply to income tax notice format", "inquiry notice"],
        h1="Scrutiny or inquiry notice: your first response",
        desc="Got a scrutiny or inquiry notice? See what it can ask, whether it came in time under the 2025 Act, the papers to gather and a draft reply to edit.",
        lede="Do not panic, and do not ignore it. Pick the notice and what it asks about to see its limits, a numbered list of papers, and "
             "a plain draft reply to finish in your own words. Nothing leaves your browser.",
        form=form, script="t/scrutiny-reply.js", scripts=["t/eq-common.js"], css=CSS, layout="stack",
        example={"kind": "scr", "ty": str(y0), "fd": f"{y0 + 1}-07-20", "sv": f"{y0 + 2}-06-10", "rb": f"{y0 + 2}-06-25", "q_cg": True, "q_ded": True},
        empty="Choose the tax year in the notice.",
        out_title="Your first response",
        next=[("notice-served-date-and-reply-clock", "Not sure when it was served? Work out the dates", "en"),
              ("reopening-show-cause-reply", "Show-cause before reopening? Check it and draft a reply", "en"),  # round-81 reopening-show-cause-reply
              ("authorised-representative-chooser", "Cannot attend? Who may go for you, with a draft authorisation", "en"),  # round-81 authorised-representative-chooser
              ("ca-handoff-pack", "Pack your papers for a chartered accountant"),
              ("compliance-penalty-finder", "The penalty for not replying"),
              ("tax-time-limits-checker", "Time limits for other notices"),
              ("appeal-additional-evidence-checker", "Order already made? Giving a paper you missed")],  # round-81
        assume="Checks the time limit of a scrutiny notice only. The list of papers is practical help, not a list from the Act.",
        small="Information, not advice. The draft is your own letter to edit, not an official form. Not the Income Tax Department.",
        sections=[
            ("What each notice can ask", ui.table(["Notice", "What it can ask", "Limits"], [
                ["Scrutiny, section 270(8) (old 143(2))", "Attend, or give evidence that supports your return",
                 "Must be served within three months from the end of the financial year in which you filed"],
                ["Inquiry, section 268(1) (old 142(1))", "File a missing return, produce accounts or documents, or give written information",
                 "No accounts from more than three years before the tax year. Assets and liabilities outside your accounts need a senior officer’s approval first"],
            ])),
            ("How a faceless case runs", ui.steps([
                ("You reply online", "Through your registered account on the portal. Rule 176 says no visit is needed."),
                ("More questions may come", "Each has its own date. You can apply for more time before it ends."),
                ("A proposed change comes first", "If the officer plans to raise your income, you get a notice to show cause. You can ask for a video hearing then."),
                ("The order", "For a tax year under the 2025 Act, it is due within one year from the end of the financial year after the tax year. Some periods are left out of that count."),
            ])),
            ("If you do not reply", "<p>The officer can decide your income on the best of their judgment (section 271, old 144) and charge a penalty for each "
             "failure (section 465, old 272A). Even a short reply that asks for more time is better than none.</p>"),
            ("If the notice looks late", "<p>Say so in your first reply, and answer the questions too. If you take part without objecting before the assessment "
             "is finished, the notice is treated as served in time (section 523, old 292BB). Ask a chartered accountant before you rest your case on this point.</p>"),
            ("Questions", ui.faq([
                ("Can I send the draft as it is?", "No. Fill every blank, delete what does not apply and check each fact against your papers. A wrong statement can lead to a penalty."),
                ("Should I send everything I have?", "Answer what is asked, with the paper that proves it. Unasked papers can raise new questions."),
                ("Do I need a chartered accountant?", "For a scrutiny notice, it is wise. It matters most for business income, property sales, cash or foreign assets."),
                ("Is anything I type saved?", "Your choices and dates stay in this browser, and Start again clears them. Your name and the notice number are not saved."),
            ])),
        ],
        sources=[ACT, RULES, PORTAL], verified=VERIFIED,
    )]
