"""Tax survey at a shop or office (round 81, C18, English only): what the Act lets officers do by place, timing and action, the duties of the
person there, and a record sheet to print. Script: static/t/survey-guide.js. Tests: tests/survey_guide.json. CSS prefix: sv-.
The page states what the Act says, asks people to cooperate and to call a professional, and says nothing on withholding records.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620); Finance Act, 2026 has no amendment of section 253:
  - 253(1), page 283: "may enter any place at which a business or profession, or activity for charitable purpose is carried on"; may require
    "technical and other assistance (including access code)", "facility to check or verify the asset, stock", and information.
  - 253(2), page 283: any other place where the person carrying on the business "states that any of his books of account or other documents or
    any part of his cash or stock ... are or is kept".
  - 253(3), page 283: business place "only during the hours at which such place is open"; "any other place, only after sunrise and before sunset".
  - 253(4) and (6), pages 283 to 284: TDS/TCS check, "after sunrise and before sunset"; only the actions in (5)(a) and (5)(b).
  - 253(5), page 284: marks and copies; statement on oath; impound "after recording reasons", "up to fifteen days (exclusive of holidays)", longer
    "with the prior approval of the approving authority"; inventory. 253(7): "shall, on no account, remove ... any asset or stock."
  - 253(8), page 284: function, ceremony or event: information and statements, after the event. 253(9): on refusal, "all the powers under
    section 246(1)" (page 275). 253(10): prior approval of the Principal Director General, Director General, Principal Chief Commissioner or
    Chief Commissioner. 253(11)(A)(b), page 285: an Inspector counts only for "(1)(i), (5)(a) and (8)".
  - 254, page 285: collecting information; open hours; no removal of books, documents, cash or stock; Inspector authorised by the Assessing Officer.
  - 263(6)(d)(ii), page 293: no updated return after a survey "other than sub-section (4)", for that tax year and any earlier one.
  - 465(1)(a), (b), page 462: penalty for refusing to answer when legally bound, or to sign a statement. 524(1), page 486: presumptions.
Not in these sections, hedged on the page: a right to have an adviser present, to see the approval or to get copies; when a visit must end; what
evidence value a survey statement has. The record sheet is practical help, not from the Act."""

SLUG = "survey-at-business-premises-guide"
VERIFIED = "2026-12-27"
ACT = ("Income-tax Act, 2025: section 253, powers of survey (Gazette pages 283 to 285); section 254, collecting information (page 285); section "
       "263(6)(d) (page 293); section 465(1) (page 462); section 524 (page 486)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
CSS = (".sv-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;"
       "overflow-wrap:anywhere}"
       "@media screen{:root[data-skin=editorial] .out .sv-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".sv-l{margin:6px 0 0;padding-inline-start:20px}.sv-l li{margin:4px 0}")


def tools(ui):
    fs, fld, sel, date, chk = ui.fs, ui.fld, ui.sel, ui.date, ui.chk

    def private(fid, label, small, ph):
        return fld(fid, label, small, ph, kind="text").replace(f'id="{fid}"', f'id="{fid}" data-nosave', 1)

    form = (fs("The visit",
               sel("why", "What do the officers say it is?", [("gen", "A survey, or they have not said"), ("tds", "A check of TDS or TCS"), ("info", "Collecting information only"),
                                                             ("event", "Questions about spending on a wedding or event"), ("srch", "A search, with a warrant")])
               + sel("pl", "Where are they?", [("biz", "Shop, office, factory or charity"), ("kept", "Another place where I said business records, cash or stock are kept"),
                                               ("oth", "Another place, such as home, and I have not said that")])
               + sel("wh", "When did they come in?", [("", "Choose one"), ("od", "Open for business, in daylight"), ("on", "Open for business, but dark outside"),
                                                      ("cd", "Closed for business, in daylight"), ("cn", "Closed for business, and dark outside")],
                     "Daylight means after sunrise and before sunset")
               + sel("off", "Who is there?", [("off", "An officer, or not sure"), ("insp", "Only an Inspector")]))
            + fs("What they asked for", chk("a_look", "Look at books, documents or computers") + chk("a_code", "A password or access code") + chk("a_copy", "Mark records or take copies")
                 + chk("a_keep", "Keep books or a computer") + chk("a_stk", "Check cash or stock and list it") + chk("a_take", "Take away cash or stock")
                 + chk("a_ask", "Answers to questions") + chk("a_oath", "A statement on oath"), "Leave blank to see them all.")
            + ui.opt("For your record sheet", date("dt", "Date of the visit") + private("ti", "Time they came in", "Not saved, not put in links", "11:20 am")
                     + private("ad", "Place", "Not saved, not put in links", "Shop or office address") + private("on", "Officers’ names and posts", "Not saved, not put in links", "As on their identity cards")))
    return [dict(
        slug=SLUG, group="business", also=["filing"], order=49, who=["biz"],
        name="Tax survey at your shop or office",
        title="Income tax survey at a shop or office: the rules",
        desc="Tax officers at your shop or office? See what the 2025 Act lets them do by place and time, your duties, and a record sheet to print.",
        blurb="Tax officers at your shop or office? What the Act lets them do by place and time, your duties, and a record sheet to print.",
        keywords=["income tax survey", "survey 133a", "section 253 survey", "tax officers at shop", "income tax raid at shop", "survey rights and duties", "can officer take stock in survey",
                  "impound books survey", "tds survey", "statement on oath survey", "survey timing"],
        h1="Tax officers at your shop or office: what the Act says",
        lede="A survey is a visit to check records at a place of business. Pick the place, the time and what was asked to see what the Act allows. "
             "Cooperate, stay calm and call your chartered accountant or lawyer.",
        form=form, script="t/survey-guide.js", scripts=["t/eq-common.js"], css=CSS, layout="stack",
        example={"why": "gen", "pl": "biz", "wh": "od", "off": "off", "a_look": True, "a_keep": True, "a_take": True, "a_oath": True, "dt": "2026-12-14", "ti": "11:20 am"},
        empty="Choose when the officers came in.",
        out_title="What the Act says",
        next=[("tax-message-scam-checker", "Not sure they are genuine? Signs of a tax scam", "en"),
              ("books-of-account-checker", "Which books you must keep", "en"),
              ("scrutiny-notice-first-response", "Got a notice afterwards? Your first reply", "en"),
              ("ca-handoff-pack", "Pack your papers for a chartered accountant")],
        assume="Covers sections 253 and 254 of the 2025 Act only. It does not cover searches, GST or police visits. It cannot tell whether a visit is lawful.",
        small="Information, not advice. This is a general guide to the Act, not legal advice on your visit. Not the Income Tax Department.",
        sections=[
            ("When officers may come in", ui.table(["Kind of visit", "Where", "When"], [
                ["Survey (section 253, old 133A)", "A place of business, profession or charity", "During the hours it is open"],
                ["Survey", "Another place where the owner says the records, cash or stock are kept", "After sunrise and before sunset"],
                ["TDS or TCS check", "A business place, or an authorised place where records are kept", "After sunrise and before sunset"],
                ["Collecting information (section 254, old 133B)", "A place of business or profession", "During the hours it is open"],
            ])),
            ("Your duties", ui.bullets([
                "Give the help the Act asks for, such as opening the records and giving access codes.",
                "Answer truthfully. Refusing to answer when the law requires it, or to sign a statement you made, can bring a penalty.",
                "Keep all records as they are. If you refuse or avoid a request the Act allows, the officers can use court-like powers to enforce it.",
            ])),
            ("What protects you", ui.bullets([
                "A survey needs prior approval from a very senior officer. The section does not say you must be given a copy, but you can politely ask about it.",
                "Cash and stock can’t be taken away in a survey.",
                "Books or computers can be kept only after reasons are recorded, and for more than 15 days (leaving out holidays) only with approval.",
                "A TDS or TCS check is narrower: marks, copies and statements only.",
            ])),
            ("After the visit", "<p>Give your record sheet to your professional the same day. Records found in a survey may be presumed to be yours and to be true, so explain "
             "any mistake early, with proof. After a survey, other than a TDS or TCS check, you can’t file an updated return for that tax year or any earlier one. A notice may follow.</p>"),
            ("Questions", ui.faq([
                ("Can my chartered accountant be there?", "The survey section does not mention an adviser, either way. Call at once and politely ask the officers if your adviser can join. Keep cooperating while you wait."),
                ("Is a survey the same as a raid?", "No. People often say raid for a search, which is under section 247 (old 132). A search has wider powers, including seizure."),
                ("Should I sign the statement?", "Read it in full first. If something is wrong or unclear, ask for it to be corrected or explained. Refusing to sign your own statement can bring a penalty."),
                ("What if the time or place looks wrong?", "Do not block anyone. Say so politely, write it down and tell your professional, who can raise it in the right way."),
                ("Is anything I type saved?", "Your choices and the date stay in this browser, and Start again clears them. The time, place and names are not saved."),
            ])),
        ],
        sources=[ACT], verified=VERIFIED,
    )]
