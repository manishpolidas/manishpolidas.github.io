"""Tax-saver lock-in and maturity tracker: rows of ELSS, PPF, NSC, tax-saver FD, SCSS, Sukanya Samriddhi and NPS,
each with the date it unlocks, kept in this browser. Rules are the ones the scheme pages state (tools/schemes_more.py,
schemes_save.py, schemes_retire.py). Script: static/t/lockin.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-15"

SCHEMES = [("elss", "ELSS fund (each purchase or SIP instalment)"),
           ("ppf", "PPF (date you opened the account)"),
           ("nsc", "National Savings Certificate"),
           ("fd", "Five-year tax-saver FD"),
           ("scss", "Senior Citizens' Savings Scheme"),
           ("ssy", "Sukanya Samriddhi (date you opened the account)"),
           ("nps", "NPS (enter the date of birth, exit is at 60)")]


def tools(ui):
    fld, sel, datef, fs = ui.fld, ui.sel, ui.date, ui.fs
    row = (sel("sch_{i}", "Scheme", SCHEMES, pick="elss")
           + fld("amt_{i}", "Amount", "Optional. ₹ put in", "50,000")
           + datef("dt_{i}", "Date", "Deposit or purchase date. PPF and Sukanya: the day you opened the account. NPS: your date of birth")
           + fld("lbl_{i}", "Label", "Optional, for example Mum's PPF", "", kind="text"))
    sip = ('<div class="fld"><label for="sipamt">Monthly SIP amount <small>₹ each month</small></label>'
           '<input type="text" id="sipamt" placeholder="5,000" autocomplete="off" inputmode="decimal" data-nosave data-noshare></div>'
           '<div class="fld"><label for="sipdt">First instalment date</label>'
           '<input type="date" id="sipdt" data-nosave data-noshare></div>'
           '<p><button type="button" class="lnk" id="lk-sip">Add 12 monthly ELSS instalments</button></p>')
    keep = ('<p class="lk-keep"><button type="button" class="lnk" id="lk-exp">Download my list (JSON)</button> '
            '<label class="lnk lk-imp">Load a list <input type="file" id="lk-file" accept=".json,application/json" hidden></label></p>'
            '<p id="lk-msg" class="lk-msg" role="status" aria-live="polite"></p>')
    form = (ui.rep("lk", "Your tax-saver investments", row, label="Investment", add="Add an investment", least=1, most=60,
                   note="Your list stays in this browser. It is saved here as you type and goes nowhere else.")
            + fs("Add a monthly ELSS SIP in one click", sip) + fs("Keep or move your list", keep))
    return [dict(
        slug="lock-in-tracker",
        group="schemes", also=["family"], order=60,
        name="Tax-saver lock-in and maturity tracker",
        blurb="List your ELSS, PPF, NSC, tax-saver FD and other lock-ins and see the date each one unlocks, with a calendar file.",
        keywords=["lock in tracker", "elss lock in", "elss sip unlock date", "ppf maturity date", "nsc maturity date",
                  "tax saver fd maturity", "scss maturity", "sukanya maturity", "80c lock in period", "unlock date calendar"],
        h1="Tax-saver lock-in and maturity tracker",
        lede="Add each ELSS purchase, PPF account, NSC, tax-saver FD and other lock-in with its date. You see when each one unlocks, "
             "how many days are left, what unlocks in the next 12 months, and a calendar file with a reminder for each.",
        form=form,
        script="t/lockin.js",
        example={"sch_1": "elss", "amt_1": "50000", "dt_1": "2024-01-15", "lbl_1": "My ELSS",
                 "sch_2": "ppf", "amt_2": "150000", "dt_2": "2015-07-01", "lbl_2": "Mum's PPF",
                 "sch_3": "nsc", "amt_3": "100000", "dt_3": "2022-03-01", "lbl_3": "",
                 "sch_4": "fd", "amt_4": "100000", "dt_4": "2026-04-05", "lbl_4": "Bank FD"},
        empty="Add an investment and its date to see when it unlocks.",
        next=[("lock-in-break-tax-checker", "Tax if you break a lock-in early")],  # round-64 lock-in-break-tax-checker
        out_title="When each one unlocks",
        related=["ppf", "elss", "nsc", "tax-saver-fd", "senior-citizens-savings-scheme", "sukanya-samriddhi", "section-80c"],
        assume="Each unlock date follows the rule the scheme page for it states, counted from the date you enter. "
               "Your certificate, passbook, fund statement or bank confirms the real date. Your list is kept only in this browser.",
        sections=[
            ("How each date is worked out", ui.table(["Scheme", "Rule used here"], [
                ["ELSS", "Three years from the date of each purchase. A SIP instalment has its own date, so each one unlocks separately."],
                ["PPF", "The end of the 15th full tax year after the year you opened the account. Opened in 2018-19: it matures on 31 March 2034."],
                ["NSC", "Five years from the date you buy it."],
                ["Tax-saver FD", "Five years from the date of the deposit."],
                ["SCSS", "Five years from opening. It can then be extended for three years at a time."],
                ["Sukanya Samriddhi", "21 years from the day the account opened."],
                ["NPS", "Normal exit is at 60, so the date shown is your 60th birthday. Rules for what you can take then are on the " + ui.tool("nps-calculator", "NPS calculator") + " page."],
            ])),
            ("Before you rely on it", ui.bullets([
                "Counting years: where the same date does not exist (29 February plus three years), this tracker shows 1 March, the later day. Your fund or bank may count differently.",
                "Leaving early can undo an old-regime deduction you claimed on the money. The rules differ by scheme and year, so check before you exit. See the " + ui.tool("march-tax-saver", "March tax-saver page") + ".",
                "A scheme page for an extension or a part withdrawal (PPF, SCSS, Sukanya Samriddhi) explains more than a single date can.",
                "Your list stays in this browser. Download it to keep a copy or to move it to another browser.",
            ])),
            ("Calculators for each scheme", ui.bullets([
                ui.tool("ppf-calculator", "PPF calculator"), ui.tool("elss-calculator", "ELSS calculator"), ui.tool("nsc-calculator", "NSC calculator"),
                ui.tool("tax-saver-fd-calculator", "Tax-saver FD calculator"), ui.tool("scss-calculator", "SCSS calculator"),
                ui.tool("sukanya-samriddhi-calculator", "Sukanya Samriddhi calculator"), ui.tool("nps-calculator", "NPS calculator"),
                ui.tool("march-tax-saver", "March tax-saver"),
            ])),
            ("Questions", ui.faq([
                ("Does a SIP in ELSS have one lock-in?", "No. Each instalment is locked for three years from its own date, so the last unlocks three years after the last month you invest."),
                ("Is my list sent anywhere?", "No. It is kept in this browser and never leaves it."),
                ("Why is the PPF date a 31 March?", "A PPF account matures at the end of the 15th full tax year after the year it opened, so the date is always a 31 March."),
            ])),
        ],
        sources=[("Income Tax Department: Schedule XV, the list for section 123 (old 80C)", "https://www.incometaxindia.gov.in/w/schedule-xv-2"),
                 ("National Savings Institute: small savings schemes", "https://www.nsiindia.gov.in/InternalPage.aspx?Id_Pk=132")],
        verified=VERIFIED,
        css=".lk-t td:nth-child(2),.lk-t td:nth-child(5){text-align:right}.lk-keep{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center}"
            ".lk-imp{cursor:pointer}.lk-msg{margin:6px 0 0;font-size:14px}.lk-sum li{margin:3px 0}",
    )]
