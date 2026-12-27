"""Family money talk sheet: a one-question-per-screen interview, in large text, to go through with a parent, a spouse or
yourself. Each question is answered Yes, No or Not sure for one or two people. Out: a to-find and to-do list for each
person and the site's tools to use next, printable. English only (round 67).
Script: static/t/family-talk.js. Tests: tests/family_talk.json. CSS prefix: ft-.

No law is applied here: the page only sends each answer to the tool that covers it (parents' tax concierge, family
emergency tax file and others), where the rules and their sources are. No names are typed; the answers are kept only in
this browser by the calculator framework (tools.js), with its visible Clear button.
"""

VERIFIED = "2026-12-26"
SLUG = "family-money-talk-sheet"

# (key, question, kind, item, tool). kind "good": Yes is fine, No gives the item as a to-do. kind "has": Yes gives the
# item as a to-do, No needs nothing. Not sure always goes on the to-find list.
QS = [
    ("pan", "Do they have a PAN card, and do you know where it is kept?", "good",
     "Find the PAN card and write down where it is kept (the place, not the number).", "family-emergency-tax-file"),
    ("link", "Is their PAN linked to their Aadhaar?", "good",
     "Check the PAN–Aadhaar link on the e-filing portal, and link it if it is not.", "pan-aadhaar-link-guide"),
    ("login", "Can they, or someone they trust, log in to the income tax e-filing portal?", "good",
     "Set up or recover the e-filing login together. Write down who keeps it, never the password.", "family-emergency-tax-file"),
    ("itr", "Did they file an income tax return for each of the last two years?", "good",
     "Find out whether a return is needed this year, and which form.", "which-itr-form"),
    ("fd", "Do they have fixed deposits or savings interest from a bank or post office?", "has",
     "List each deposit and collect the interest certificates.", "deposit-interest-tax-calculator"),
    ("tds", "Is tax being cut (TDS) from their interest or pension?", "has",
     "Check whether a no-deduction form (Form 121, the old 15H) can stop it, and whether a refund is due.", "form-15g-15h-checker"),
    ("pension", "Do they get a pension?", "has",
     "Note who pays the pension and keep its yearly statement. At 75 or older, check whether a return is needed.",
     "senior-75-no-return-check"),
    ("rent", "Do they get rent from a house, shop or land?", "has",
     "Note each property let out, the rent and who pays it.", "rental-income-tax-calculator"),
    ("health", "Do they have health insurance?", "good",
     "Without a policy, keep medical bills: they may count instead. Look at a policy for them.", "parents-tax-concierge"),
    ("nominee", "Do their bank accounts, deposits and investments each have a nominee?", "good",
     "Check and add the nominee on each account and investment.", "family-emergency-tax-file"),
    ("will", "Have they made a will, and do you know where it is kept?", "good",
     "Talk about a will, and write down where the papers are kept.", "family-emergency-tax-file"),
    ("notice", "Have they had a tax notice or message they did not understand?", "has",
     "Find the notice or message and check it is genuine before doing anything.", "notice-explainer"),
    ("money", "Have they given or received a large sum in the family (a gift or a loan) in the last year?", "has",
     "Write down each large gift or loan: who, how much, when and how it was paid.", "money-arrived-note"),
    ("filer", "Does someone (a CA or a family member) file their return for them?", "has",
     "Write down who files their return and how to reach them.", "family-return-tracker"),
]
NAMES = {
    "family-emergency-tax-file": "Family emergency tax file", "pan-aadhaar-link-guide": "PAN–Aadhaar link guide",
    "which-itr-form": "Which ITR form?", "deposit-interest-tax-calculator": "Deposit interest tax calculator",
    "form-15g-15h-checker": "Form 121 (old 15H) checker", "senior-75-no-return-check": "75 or older: the no-return check",
    "rental-income-tax-calculator": "Rental income tax calculator", "parents-tax-concierge": "Parents’ tax concierge",
    "notice-explainer": "Notice explainer", "money-arrived-note": "Money arrived note",
    "family-return-tracker": "Family return tracker", "tax-message-scam-checker": "Tax message scam checker",
}
WHO = [("parent", "Your parent"), ("spouse", "Your spouse"), ("you", "You"), ("other", "Another family member")]

CSS = (".ft-q{padding:8px 0}.ft-q[hidden],.ft-p2[hidden]{display:none!important}"
       ".ft-qt{font-size:1.45rem;line-height:1.35;margin:4px 0 12px;font-weight:600}"
       ".ft-n{color:var(--muted);font-size:1rem}"
       ".ft-q .seg button{font-size:1.15rem;min-height:48px;min-width:4.5em}"
       ".ft-nav{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin:12px 0}.ft-nav .btn{font-size:1.1rem;min-height:48px}"
       ".ft-l{margin:6px 0 0;padding-inline-start:20px}.ft-l li{margin:6px 0}"
       ".ft-sheet h3{margin:16px 0 4px}"
       "@media print{body.ft-pg header,body.ft-pg .crumb,body.ft-pg .lede,body.ft-pg .tfav,body.ft-pg #tf,"
       "body.ft-pg #trows,body.ft-pg #tnotes,body.ft-pg .tprose,body.ft-pg .trel,body.ft-pg .tnear,body.ft-pg .tsrc,"
       "body.ft-pg .tb-priv,body.ft-pg .bar,body.ft-pg .band{display:none!important}body.ft-pg .calc{display:block}}")


def tools(ui):
    seg, sel, fs = ui.seg, ui.sel, ui.fs
    ans = [("", "Skip"), ("y", "Yes"), ("n", "No"), ("ns", "Not sure")]
    qs = ""
    for i, (k, q, *_rest) in enumerate(QS, 1):
        qs += (f'<div class="ft-q" data-i="{i}"><p class="ft-n">Question {i} of {len(QS)}</p><p class="ft-qt">{q}</p>'
               + seg(f"{k}_1", "Person 1", ans) + '<div class="ft-p2">' + seg(f"{k}_2", "Person 2", ans) + "</div></div>")
    nav = ('<div class="ft-nav"><button type="button" class="btn" id="ft_back">Back</button>'
           '<button type="button" class="btn" id="ft_next">Next question</button>'
           '<button type="button" class="btn" id="ft_all">Show all questions</button>'
           '<span id="ft_at" class="ft-n" aria-live="polite"></span></div>')
    form = (fs("Who you are talking with",
               seg("ppl", "How many people", [("1", "One person"), ("2", "Two people")])
               + sel("w1", "Person 1 is", WHO, pick="parent")
               + '<div class="ft-p2">' + sel("w2", "Person 2 is", WHO, pick="parent") + "</div>")
            + fs("The questions", qs + nav, "Ask one question at a time. Skip any that do not fit."))
    tools_ = sorted({q[4] for q in QS} | {"tax-message-scam-checker"})
    t = dict(
        slug=SLUG, group="family", also=["filing"], order=74,
        name="Family money talk sheet",
        blurb="Sit with a parent or spouse and go through 14 simple yes/no questions, one per screen, in large text. "
              "Get a to-find list for each person.",
        keywords=["talk to parents about money", "parents finances checklist", "family money conversation", "elderly parents tax",
                  "questions to ask parents", "spouse finances checklist", "what to find out", "family paperwork list"],
        h1="Family money talk sheet: the questions to ask, one at a time",
        lede="Talking about money with a parent or spouse is easier with a list. Go through these questions together, one "
             "per screen in large text, and answer Yes, No or Not sure for one or two people. You get, for each person, "
             "what to find, what to do, and which page on this site helps.",
        desc="Ask a parent or spouse 14 yes/no questions about PAN, returns, deposits, pension, nominees and notices, one "
             "at a time. Get a to-find list.",
        form=form, script="t/family-talk.js", css=CSS,
        data=dict(qs=[dict(k=k, q=q, kind=kd, item=it, tool=tl) for k, q, kd, it, tl in QS],
                  links={s: ui.tool(s, NAMES[s]) for s in tools_}, who=dict(WHO)),
        example={"pan_1": "y", "link_1": "ns", "fd_1": "y", "will_1": "n"},
        empty="Choose an answer to at least one question.",
        out_title="What to find and do",
        layout="stack",
        assume="A conversation guide, not a tax calculation: no rule is applied here. Each answer points to the page that "
               "covers it, where the rules are worked out.",
        small="Information, not advice. No names or numbers are asked for. Answers stay in this browser; press Clear to "
              "remove them.",
        sections=[
            ("How to use it", ui.steps([
                ("Pick a calm time", "Sit together with the phone or laptop between you. The text is large on purpose."),
                ("One question at a time", "Read it out, answer Yes, No or Not sure, then press Next question. Skip any "
                 "that do not fit. Show all questions puts them on one screen."),
                ("Print the sheet", "Print it, or save it as PDF, and tick items off over the next few weeks."),
            ])),
            ("What not to write down", "<p>Nothing on this page asks for a PAN, an account number or a password, and you "
             "should not write them on the printed sheet. Note where things are kept instead, on the "
             + ui.tool("family-emergency-tax-file", "family emergency tax file") + ".</p>"),
            ("Questions", ui.faq([
                ("Is anything sent anywhere?", "No. The answers are kept in this browser only, so you can continue later. "
                 "Press Clear to remove them."),
                ("Why Not sure?", "Not knowing is the most useful answer: it becomes an item on the to-find list."),
            ])),
        ],
        next=[("parents-tax-concierge", "Parents’ tax concierge: their tax and forms"),
              ("family-emergency-tax-file", "Family emergency tax file"),
              ("nomination-planner", "Which accounts have no nominee?", "en"),  # round-89 nomination-planner
              ("money-arrived-note", "Large sum received? Is it taxed")],
        sources=[("Income Tax Department e-filing portal (PAN–Aadhaar link, returns, notices)",
                  "https://www.incometax.gov.in/iec/foportal/")],
        verified=VERIFIED,
    )
    return [t]
