"""After-filing second look: for a return filed by an agent, tax preparer or friend. You type what the filed return shows
(from the acknowledgement, the return copy or the portal's view of it) and what is true for you; the page flags
deductions claimed that you did not pay, a refund account or contact details that are not yours, income left out, and a
refund bigger than the tax paid. Out: red flags, the fix (links to the revised return checker and the return-routes
pages) and a message to the filer. No figures of the law are used. Script: static/t/after-filing.js.
Tests: tests/after_filing.json. CSS prefix: af-. English only (round 67).

What is read, and where: the e-filing portal home page (incometax.gov.in, opened 26 December 2026) for the services
named (log in, e-Verify return, view filed returns, My Profile). The routes to fix a return (revised, updated) and their
dates are on the pages linked, which carry their own sources; this page repeats no date or fee.
"""
import re

VERIFIED = "2026-12-26"
PORTAL = "https://www.incometax.gov.in/iec/foportal/"
SRC = [("Income Tax Department e-filing portal: home page (log in, e-Verify return, filed returns, profile)", PORTAL)]

# Deductions people most often find claimed without being paid. (id, label, help). Plain names only, no section numbers;
# this page applies no limit to them.
DED = [
    ("d_inv", "Investments: life insurance, PPF, ELSS, tuition fees, home loan principal",
     "What the return claims, and what you really paid in the year"),
    ("d_med", "Health insurance premium and check-ups", ""),
    ("d_hra", "House rent allowance (HRA) exempt", "Claimed as exempt in the return, and rent you really paid"),
    ("d_hl", "Interest on a home loan", ""),
    ("d_don", "Donations", ""),
    ("d_edu", "Interest on an education loan", ""),
    ("d_nps", "Your own extra NPS contribution", ""),
    ("d_oth", "Any other deduction or exemption", "e.g. disability, savings interest, political party donations"),
]
# Incomes: (id, label)
INC = [
    ("i_sal", "Salary or pension"),
    ("i_int", "Interest from savings, FDs or RDs"),
    ("i_div", "Dividends"),
    ("i_cg", "Shares, mutual funds, property or crypto sold"),
    ("i_rent", "Rent received"),
    ("i_biz", "Freelance, business or professional fees"),
    ("i_for", "Foreign income, or shares or accounts abroad"),
]
INC_OPTS = [("none", "I did not have this"), ("shown", "I had it, and the return shows it"),
            ("missing", "I had it, but the return leaves it out"), ("extra", "The return shows it, but I did not have it"),
            ("ns", "Not sure")]
WHOSE = [("mine", "Mine"), ("filer", "The filer’s or someone else’s"), ("ns", "Not sure / can’t see it")]

CSS = (".af-l{margin:8px 0 0;padding-inline-start:20px}.af-l li{margin:4px 0}.af-r{color:var(--bad,#b3261e)}"
       ".af-a{color:var(--warn,#8a5300)}.af-m{width:100%;font:inherit;min-height:12em}")


def tools(ui):
    fs, sel, fld, tool = ui.fs, ui.sel, ui.fld, ui.tool
    ded = "".join(fld(i + "_c", f"{lab}: in the return", sm) + fld(i + "_p", "What you actually paid or are owed", "")
                  for i, lab, sm in DED)
    inc = "".join(sel(i, lab, INC_OPTS, pick="none") for i, lab in INC)
    form = (
        fs("The return",
           ui.seg("regime", "Regime the return uses", [("new", "New regime"), ("old", "Old regime"), ("ns", "Not sure")])
           + fld("filer", "Who filed it? (optional)", "A name for the message, e.g. Ramesh ji. Not saved or shared",
                 "e.g. Ramesh ji", kind="text"),
           "Open the return your filer submitted: the acknowledgement or return copy they gave you, or log in to the "
           "e-filing portal yourself and open the filed return. Type what it shows.")
        + fs("Deductions claimed", ded, "Leave a line blank if it is blank in the return and you paid nothing.")
        + fs("Refund and taxes",
             fld("refund", "Refund the return claims", "0 if none")
             + fld("paid", "Tax already paid: TDS, TCS, advance and self-assessment tax",
                   "From Form 26AS or the AIS, or the return’s tax paid schedule")
             + fld("acc_ret", "Refund bank account in the return: last 4 digits", "", "e.g. 4321", kind="text")
             + fld("acc_mine", "Your own account: last 4 digits", "", "e.g. 4321", kind="text"))
        + fs("Contact details in the return",
             sel("mob", "Mobile number", WHOSE, pick="mine") + sel("mail", "Email address", WHOSE, pick="mine")
             + sel("ver", "Is the return e-verified?", [("yes", "Yes"), ("no", "No"), ("ns", "Not sure")], pick="yes"))
        + fs("Income you had", inc)
    )
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave", form)

    t = dict(
        slug="after-filing-second-look", group="filing", order=47,
        name="After-filing second look",
        blurb="Someone filed your return for you? Check it: deductions you never paid, a refund account or phone that "
              "isn’t yours, income left out. Get the fix and a message to the filer.",
        keywords=["filed by agent", "ca filed my return", "check filed return", "fake deduction", "bogus refund",
                  "wrong bank account itr", "refund to someone else", "income left out", "revised return",
                  "tax preparer", "itr agent", "second look", "return copy check"],
        h1="After-filing second look: check the return someone filed for you",
        lede="An agent, a preparer or a friend filed your return. Before you forget about it, open what was filed and "
             "type what it shows. The page flags the things that cause trouble later: deductions you never paid, a "
             "refund going to an account that isn’t yours, a phone or email that isn’t yours, income left out and a "
             "refund bigger than the tax you paid. Everything stays in your browser.",
        desc="Check a return an agent filed for you: fake deductions, a refund account or phone not yours, income left "
             "out. Get the fix and a note to send.",
        form=form, script="t/after-filing.js", css=CSS, layout="stack",
        data=dict(ded=[[i, lab.split(" (old")[0]] for i, lab, _ in DED], inc=[[i, lab] for i, lab in INC]),
        example={"regime": "old", "filer": "Ramesh ji", "d_inv_c": 140000, "d_inv_p": 40000, "d_med_c": 24000,
                 "d_hra_c": 120000, "d_hra_p": 0, "refund": 38000, "paid": 52000, "acc_ret": "7781", "acc_mine": "4321",
                 "mob": "filer", "i_int": "missing", "i_sal": "shown"},
        empty="Enter what the filed return shows.",
        out_title="What to look at",
        assume="Compares only what you type. It does not read your return, apply any limit to a deduction or work out "
               "tax. A deduction can be right even if you paid it in another way (an employer paying a premium, for "
               "example), so a flag is a question to ask, not proof of a mistake.",
        small="Information, not advice. A false claim in a return is yours to answer for even if someone else filed it; "
              "fix it through the routes below, before a notice does.",
        sections=[
            ("Why look again", "<p>The return is filed under your PAN and verified by you. If an agent claimed "
             "deductions you never paid to make the refund bigger, the notice, the tax and any penalty come to you, "
             "not the agent. A refund paid into the agent’s account, or a mobile number and email that are not yours, "
             "also mean every message from the department goes to someone else.</p>"),
            ("How to see what was filed", ui.bullets([
                "Log in to the e-filing portal yourself (type incometax.gov.in), then open the filed return and "
                "download the form or the acknowledgement.",
                "If you never had your own login, create it with your PAN; ask the filer for nothing more than the "
                "return copy.",
                "Look in My Profile for the bank accounts and the contact details on your account.",
            ]) + "<p>The menu names are as the portal showed them when this page was written; they may move.</p>"),
            ("How to fix what you find", "<p>Most mistakes are fixed by a revised return while the year is open, and "
             f"income left out by an updated return later. See the {tool('revised-return-checker', 'revised return checker')} "
             f"for which route fits, and the dates and fees in {tool('return-routes-2026-27', 'return routes for 2026-27')} "
             f"and {tool('return-routes-2025-26', 'return routes for 2025-26')}. A revised return replaces the old one, "
             "so it must contain everything, not only the fix.</p>"),
            ("Questions", ui.faq([
                ("The agent says everyone claims these deductions. Is that fine?", "No. A deduction needs the payment "
                 "and the proof. If the department asks and you cannot show the payment, it is added back with tax and "
                 "interest, and a penalty may follow."),
                ("The refund went to an account I don’t know. What now?", "Pre-validate your own account in My Profile "
                 "on the portal, remove any account that is not yours, change your password and report it to the "
                 "department through the portal’s grievance option. If money was taken, report it to the police or "
                 "cyber crime portal too."),
                ("Is anything I type here saved?", "No. The fields are not saved or put in a share link; closing the "
                 "tab clears them."),
            ])),
        ],
        next=[("revised-return-checker", "Fix it: revised, updated or rectification?"),
              ("itr-e-verification-checker", "Not verified the return yet? See the last day", "en"),  # round-104
              ("missing-tds-chaser", "TDS cut but not in Form 26AS? Chase it", "en"),
              ("tax-message-scam-checker", "Got a message about your refund? Check it for scams", "en")],
        sources=SRC, verified=VERIFIED,
    )
    return [t]
