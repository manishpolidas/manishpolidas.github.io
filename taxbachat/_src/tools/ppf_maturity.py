"""PPF at 15 years: take it out, leave it, or go on depositing, and by when (round 104 H13, English only).
Script: static/t/ppf-maturity.js, after static/t/eq-common.js. Tests: tests/ppf_maturity.json. CSS prefix: pm-.
Near it: ppf-calculator (what it grows to), lock-in-tracker (maturity dates of many savings), ppf-ssy-keep-alive-checker (the yearly minimum).

Read on 28 December 2026 in the Public Provident Fund Scheme, 2019 (G.S.R. 915(E), 12 December 2019), the India Post copy of the Gazette:
  2(1)(f) "year" means the financial year.
  11(1) "Any time after the expiry of fifteen years from the end of the year in which the account was opened, the account holder may apply in Form-3 ... for the closure";
        interest "up to the last day of the month preceding the month in which the account is closed".
  11(2) kept "without making any further deposits for any period"; "one withdrawal, in each year, of any amount within the balance".
  11(3) "Once the account is continued without deposits for more than a year, the account holder shall not have the option again to continue the account with deposits."
  12(1), (2) extension "for a further block period of five years by applying ... in Form-4", "before expiry of one year from the maturity of the account".
  12(3) no option in time: "No deposits can be made"; any deposit "shall be treated as irregular and refunded by the accounts office immediately without any interest".
  12(4) in a block: withdrawals "shall not exceed sixty per cent. of the balance at credit at the commencement of the block period"; paragraph 10: once a year.
  12(5) the same on expiry of each block. 12(6) may then be left without deposits. 12(7) no "option to withdraw his request at a later stage".
  6(2), 6(3) a discontinued account: revived "during its maturity period"; no new account until it is closed. 14(1) after death the heir cannot continue it.
Hedged on the page: no later amendment was looked for beyond the India Post copy; what a non-resident may do; whether a discontinued, unrevived account can be extended;
how the last day of the one-year window is counted. No interest rate is stated."""

from tools.keep_alive import PPF_PDF
from tools.schemes_retire import PPF

SLUG = "ppf-maturity-choices"
VERIFIED = "2026-12-28"
RULE = dict(years=15, block=5, cap=60, min=PPF["min"], max=PPF["max"])   # paragraphs 11(1), 12(1), 12(4) and 4(1)
SRC = [("Public Provident Fund Scheme, 2019 (G.S.R. 915(E), 12 December 2019): paragraphs 4, 6, 10, 11, 12 and 14 (India Post, PDF)", PPF_PDF)]
CSS = ".pm-l{margin:6px 0 0;padding-inline-start:20px}.pm-l li{margin:4px 0}.tt.pm-t th,.tt.pm-t td{text-align:start;white-space:normal}"


def tools(ui):
    fs, fld, sel, chk, date, tool, inr = ui.fs, ui.fld, ui.sel, ui.chk, ui.date, ui.tool, ui.inr
    form = (
        fs("Your PPF account",
           date("od", "Date you opened it", "It is on the first page of the passbook")
           + sel("ext", "What have you done since it completed 15 years?", [
               ("no", "Nothing, or it has not completed 15 years"), ("dep", "Gave the form to go on depositing"), ("nod", "Decided to leave it without deposits")], pick="no")
           + '<div id="pm-blk" hidden>' + sel("blk", "How many times have you given that form?", [(str(i), f"{i} time" + ("s" if i > 1 else "") + f", {i * 5} more years") for i in range(1, 7)], pick="1")
           + fld("bal", "Balance when the latest 5 years began", "To see how much you can take out. Optional", "20,00,000") + "</div>")
        + ui.opt("Any missed year?", chk("miss", f"In some year I put in less than {inr(RULE['min'])}, and never set it right")))
    return [dict(
        slug=SLUG, group="schemes", order=13, who=["salaried", "senior"],
        name="PPF completed 15 years: your choices",
        title="PPF matured: what to do, and by when",
        blurb="PPF completing 15 years? See the date, your three choices, and the last day to say you want to go on depositing.",
        desc="PPF completing 15 years? Enter the opening date to see when it matures, your three choices, and the last day to ask to go on depositing.",
        keywords=["ppf matured what to do", "ppf maturity date", "ppf after 15 years", "ppf extension", "ppf form 4", "extend ppf with contribution", "ppf extension without deposit",
                  "ppf extension last date", "ppf 15 saal baad", "ppf closure form 3"],
        h1="My PPF has completed 15 years. What now?",
        lede="You can take the money out, leave it to earn interest, or go on depositing for 5 more years. The last one needs a form within one year. Enter the opening date to see your dates.",
        form=form, script="t/ppf-maturity.js", scripts=("t/eq-common.js",), css=CSS, data=RULE, layout="stack",
        example={"od": "2011-07-10", "ext": "no"},
        empty="Enter the date you opened the PPF account.",
        out_title="Your PPF dates and choices",
        next=[("ppf-calculator", "What the PPF grows to if you go on"),
              ("ppf-ssy-keep-alive-checker", "Missed a year? What it takes to revive it"),
              ("lock-in-tracker", "Track the dates of all your savings"),
              ("retiree-monthly-income-planner", "Need a monthly income from this money?", "en")],
        assume="Counts 15 full years, April to March, after the year you opened the account. The form’s last day is taken as 31 March one year later. Hand it in well before.",
        small="Information, not advice. Not connected with any bank or the post office.",
        sections=[
            ("A worked example", "<p>Sunita opened her PPF on 10 July 2011. That year ended on 31 March 2012. Fifteen years after that is <b>31 March 2027</b>.</p>" + ui.bullets([
                "From 1 April 2027 she can close it and take everything.",
                "If she wants to go on depositing, she gives the form by 31 March 2028. Her account then runs for 5 more years, to 31 March 2032.",
                "If she does nothing, the money stays and earns interest. After 31 March 2028 she can no longer choose to deposit."])),
            ("Your three choices", ui.table(["", "Close it", "Leave it, no deposits", "Go on depositing"], [
                ["Form", "Form 3", "The scheme names none. Ask your branch", "Form 4, within one year"],
                ["New deposits", "None", "None", f"{inr(RULE['min'])} to {inr(RULE['max'])} a year"],
                ["Taking money out", "All of it", "Once a year, any amount", f"Once a year. In 5 years, not more than {RULE['cap']}% of the balance the block began with"],
                ["Interest", "Up to the end of the month before you close it", "Goes on", "Goes on"],
                ["Can you change your mind?", "No", "Only within the first year", "Not until the 5 years end"],
            ], "pm-t")),
            ("What you lose if you wait", ui.bullets([
                "After one year without the form, you can never go back to depositing in this account.",
                "Money you put in without the form is sent back <b>without interest</b>.",
                "You do not lose the balance. It goes on earning the PPF rate.",
            ])),
            ("Questions", ui.faq([
                ("Can I extend it more than once?", "Yes. When each 5 years end, you get the same three choices again, and one year to give the form."),
                ("Does the choice stop when I give the form?", "Yes. The scheme says you cannot take the request back later."),
                ("Which month is best for closing?", "Interest is paid up to the end of the month before the one you close in. So closing early in a month loses the least."),
                ("The account is my child’s.", "The guardian can ask for the extension while the child is a minor. After 18, see the " + tool("child-turns-18-checklist", "turning 18 checklist") + "."),
                ("The holder has died. Can the family keep it going?", "No. The scheme says it must be closed. Interest runs to the end of the month before the money is paid."),
                ("I live abroad now.", "The part of the scheme we read does not settle what a non-resident can do after 15 years. Ask your bank or post office in writing."),
                ("Is the money taxed?", "See " + ui.brk("ppf", "how PPF is taxed") + "."),
            ])),
            ("What we read", "<p>The scheme’s text of December 2019, in India Post’s copy. We did not find a later change to these rules, but we could not check every order. The branch’s form will show the current rule. "
             "Accounts extended before that date followed the older scheme.</p>"),
        ],
        sources=SRC, verified=VERIFIED,
    )]
