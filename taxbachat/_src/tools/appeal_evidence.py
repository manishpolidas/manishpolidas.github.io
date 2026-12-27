"""New evidence in a first appeal (round 81, English only). Which of the four permitted circumstances the reader's facts fit, and an outline
of the request in the reader's own words. Script: static/t/appeal-evidence.js. Tests: tests/appeal_evidence.json.

Read on 27 December 2026:
  - Income-tax Rules, 2026 as first notified on 20 March 2026, rule 192: (1) no evidence "other than the evidence produced by him during the
    course of proceedings before the Assessing Officer, except" "(a) where the Assessing Officer has refused to admit evidence, which ought to
    have been admitted"; "(b) ... prevented by sufficient cause from producing the evidence, which he was called upon to produce"; "(c) ...
    prevented by sufficient cause from producing ... any evidence, which is relevant to any ground of appeal"; "(d) ... without giving
    sufficient opportunity to the appellant to adduce evidence relevant to any ground of appeal"; (2) reasons for admission in writing;
    (3) the Assessing Officer gets a reasonable opportunity to examine or rebut; (4) the appeal officer's own power to call for a document.
  - Income-tax Act, 2025 (egazette 265620): section 533(2)(x) (power for the rule); section 359(3)(c) (page 381), a ground left out of the
    appeal can be allowed if the omission was not wilful or unreasonable; section 536(2)(c) (page 491), appeals for tax years beginning before
    1 April 2026 follow the procedure of the repealed Act.
Not read, hedged on the page: rule 46A of the 1962 Rules (general knowledge: the same four circumstances). Which reasons count as sufficient
cause is not defined in the rule: the page's split into stronger and weaker reasons is its own cautious reading."""

SLUG = "appeal-additional-evidence-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 359(3), procedure in appeal (Gazette page 381); section 533(2)(x), rules on new evidence; section "
       "536(2)(c), older years (Gazette page 491)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rule 192, additional evidence before the Commissioner (Appeals) (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = (".ap-m{width:100%;min-height:24em;font:inherit;font-size:.92em;padding:8px;box-sizing:border-box}"
       ".tt.ap-t th,.tt.ap-t td{text-align:start;white-space:normal}")


def private(ui, fid, label, small, ph):
    return ui.fld(fid, label, (small + ". " if small else "") + "Not saved, not put in links", ph, kind="text").replace(
        f'id="{fid}"', f'id="{fid}" data-nosave', 1)


def tools(ui):
    fs, seg, sel, date, chk = ui.fs, ui.seg, ui.sel, ui.date, ui.chk
    form = (fs("The paper",
               sel("ty", "Tax year of the order", [("", "Choose the year"), ("old", "2025-26 or earlier"), ("new", "2026-27 or later")],
                   "Assessment year 2025-26 means 2024-25")
               + seg("gv", "Did you give it to the Assessing Officer?", [("no", "No"), ("ref", "Offered, but refused"), ("rec", "Yes, it was taken")])
               + seg("ask", "Did the officer ask for it?", [("yes", "Yes"), ("no", "No")])
               + seg("rel", "Does it support a ground in your appeal?", [("yes", "Yes"), ("no", "No or not sure")]))
            + fs("Why it was not given",
                 sel("cz", "What stopped you?", [("", "Choose the main reason"), ("ill", "Illness, accident or a death in the family"),
                                                 ("third", "A bank, employer or other person gave it late"), ("late", "The paper did not exist yet"),
                                                 ("notice", "The notice never reached me"), ("adv", "My adviser did not send it"),
                                                 ("knew", "I did not know it mattered"), ("other", "Another reason"),
                                                 ("none", "I forgot, or chose not to give it")])
                 + seg("ch", "Did you get a fair chance to give papers?", [("yes", "Yes"), ("no", "No, too little time or no hearing")])
                 + chk("pf", "I have proof of this", "Such as a hospital record, a bank’s letter or the refusal on the portal"))
            + ui.opt("For your outline", private(ui, "pap", "The paper", "", "Loan confirmation from my father")
                     + private(ui, "shows", "What it proves", "", "The deposit was a family loan")
                     + date("nd", "Date the officer’s notice reached you") + date("rd", "Reply date in that notice")
                     + date("od", "Date of the order")))
    return [dict(
        slug=SLUG, group="filing", order=59, who=["salaried", "biz", "inv", "senior"],
        name="New evidence in an appeal: checker",
        title="New evidence in an income tax appeal: will it be taken?",
        blurb="Have a paper the Assessing Officer never saw? See which ground for new evidence your facts fit, and outline your request.",
        keywords=["additional evidence", "rule 46a", "rule 192", "new evidence appeal", "cit appeals additional evidence", "fresh evidence",
                  "document not given to assessing officer", "sufficient cause"],
        h1="Can you give new evidence in your appeal?",
        desc="Have a paper the Assessing Officer never saw? Check your facts against the four permitted grounds and outline your request in your own words.",
        lede="A first appeal is normally decided on the papers the Assessing Officer had. A new paper is taken only in four situations. "
             "Answer a few questions to see which one your facts fit, and get an outline to finish. Nothing leaves your browser.",
        form=form, script="t/appeal-evidence.js", scripts=["t/eq-common.js"], css=CSS, layout="stack",
        example={"ty": "old", "gv": "no", "ask": "yes", "rel": "yes", "cz": "third", "ch": "yes", "pf": True,
                 "nd": "2026-09-10", "rd": "2026-09-20", "od": "2026-11-05"},
        empty="Choose the tax year of the order.",
        out_title="Your new evidence",
        next=[("appeal-grounds-organiser", "Set out your grounds, facts and papers"),
              ("appeal-deadline-and-fee-calculator", "Last date and fee to appeal"),
              ("ca-handoff-pack", "Pack your papers for a chartered accountant")],
        assume="Compares your answers with the words of the rule. The officer hearing the appeal decides what is a good enough reason.",
        small="Information, not advice. The outline is your own notes to edit, not an official form. Not the Income Tax Department.",
        sections=[
            ("The four grounds", ui.table(["Ground", "When it fits", "Helpful proof"], [
                ["(a) Refused", "You offered the paper and the officer wrongly refused it", "Portal receipt, or the refusal in the order"],
                ["(b) Asked for, could not give", "The officer asked for it and a good reason stopped you", "Proof of the reason, with dates"],
                ["(c) Not asked for, could not give", "It matters to a ground of appeal and a good reason stopped you", "Proof of the reason, and the ground it supports"],
                ["(d) No fair chance", "The order was made without enough opportunity to give it", "Notices, reply dates and requests for more time"],
            ]) + "<p>These are in rule 192(1) of the Income-tax Rules, 2026, as first notified. The rule does not define a good reason, "
                 "which it calls “sufficient cause”.</p>"),
            ("What happens to your request", ui.steps([
                ("You explain", "Say what the paper is, why it was not given earlier and which ground it supports."),
                ("The appeal officer decides", "If the paper is taken, the reasons must be recorded in writing."),
                ("The Assessing Officer answers", "They must get a fair chance to examine the paper, question a witness or give evidence against it."),
                ("The appeal is decided", "Only then can the new paper count."),
            ])),
            ("If no ground fits", "<p>The appeal officer can also call for a document on their own, to decide the appeal. You can point out that a "
             "paper exists, but you can’t insist on it. Papers already on the assessment record are not new evidence: just refer to them.</p>"),
            ("Orders for 2025-26 and earlier", "<p>Appeals for these years follow the 1961 Act’s procedure, under section 536(2)(c) of the 2025 Act. "
             "The matching rule is the old rule 46A. We understand it has the same four grounds, but we have not re-read its text. Check it with a "
             "chartered accountant before you quote a rule number.</p>"),
            ("Questions", ui.faq([
                ("Is my adviser’s mistake a good reason?", "It may be, but it is less certain. Show what you gave your adviser and when. The result marks this as “may fit”."),
                ("Can I simply attach the paper to the appeal?", "Attach it, but say plainly that it is new and why. An unexplained new paper can be left out."),
                ("Can I add a new ground too?", "The appeal officer may allow a ground you left out, if leaving it out was not wilful or unreasonable."),
                ("Is anything I type saved?", "Your choices and dates stay in this browser, and Start again clears them. The text about your paper is not saved."),
            ])),
        ],
        sources=[RULES, ACT], verified=VERIFIED,
    )]
