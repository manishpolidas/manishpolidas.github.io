"""Tax year of this money (round 98 G29, English only): salary, bonus, arrears, rent, interest, dividend or a sale, and which tax year it
belongs to when the due day and the payment fall in different years. Script: static/t/money-year.js. Tests: tests/money_year.json.
tax-year-converter turns one date into a year; it does not say WHICH date counts. This page does only that.

Read on 28 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620); page numbers are the Gazette's:
  s 3(1) p 24     "tax year" is the financial year from 1 April.
  s 15(1) p 37    (a) "any salary due from an employer to an assessee in the tax year, whether paid or not"; (b) salary "paid or allowed to him
                  in the tax year ... though not due or before it became due"; (c) "any arrears of salary paid or allowed to him in the tax
                  year ... if not charged to income-tax for any earlier tax year". 15(3): advance salary once included "shall not be included
                  again ... when the salary becomes due". 16(b): salary includes pension.
  s 7(2) p 27     (a) a dividend is income "of the tax year in which it is so declared, distributed or paid, as the case may be"; (b) an interim
                  dividend, the year it "is unconditionally made available". Finance Act, 2026, s 36 changed only the cross-reference in (a).
  s 21(1)(b) p 47 annual value of a let house: "the actual rent received or receivable by the owner"; 21(4) unrealised rent left out.
  s 23(1) p 48    arrears of rent, or unrealised rent realised later: "the tax year in which such rent is received or realised".
  s 67(1) p 104   gains are income "of the tax year in which the transfer took place"; 67(2) insurance, (5) ULIP: on receipt; (6)
                  stock-in-trade: when sold; (12) compulsory acquisition: on receipt; (14) joint development: completion certificate.
  s 2(109) p 22-23 "transfer" includes sale, and giving possession of immovable property in part performance.
  s 92(2)(h) p 138 an advance for a sale is income only if forfeited and the sale falls through.
  s 276(1) p 314  business and other sources: "either cash or mercantile system of accounting regularly employed by the assessee".
  s 278(1) p 315  interest on compensation: "the tax year in which it is received".
  s 536(2) p 491  the 1961 Act goes on for proceedings about years beginning before 1 April 2026.
No amendment of sections 15, 23, 67, 276 or 278 of the 2025 Act found in the Finance Act, 2026.
Not found: any line on rent received in advance (said on the page as the usual reading, not as the Act's words). Not read: the 1961 Act's text."""
from tools.year_labels import SRC_SCOPE

SLUG = "tax-year-of-this-money"
VERIFIED = "2026-12-28"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): sections 3, 7(2), 15, 21, 23, 67, 92, 276, 278 and 536",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
CSS = ".my-l{margin:6px 0 0;padding-inline-start:20px}.my-l li{margin:4px 0}.tt.my-t th,.tt.my-t td{text-align:start;white-space:normal}"

KINDS = [("sal", "Salary or pension"), ("bonus", "Bonus or incentive from my job"), ("arr", "Salary arrears for an older period"), ("rent", "Rent for a month"),
         ("oldrent", "Old unpaid or increased rent, received now"), ("int", "Interest on a deposit or loan I gave"), ("fee", "Freelance or business fee"),
         ("div", "Final dividend on shares"), ("intdiv", "Interim dividend on shares"), ("sale", "Sale of a house, land, shares or gold"),
         ("cmp", "Interest on compensation for land or an accident")]


def tools(ui):
    fs, fld, sel, seg, date, tool = ui.fs, ui.fld, ui.sel, ui.seg, ui.date, ui.tool
    form = (fs("The money", sel("kind", "What is it?", KINDS)
               + '<div id="my-basis">' + seg("basis", "When do you count this income?", [("cash", "When I am paid"), ("acc", "As it is earned")],
                                              "Use the same way every year") + "</div>"
               + '<div id="my-done">' + seg("done", "Was it taxed in an earlier year?", [("no", "No"), ("yes", "Yes")]) + "</div>")
            + fs("The dates",
                 '<div id="my-from">' + date("from", "First day the interest is for", "Optional. Needed only if it crosses 31 March") + "</div>"
                 + '<div id="my-due">' + date("due", "Date it was due", "") + "</div>"
                 + '<div id="my-paid">' + date("paid", "Date the money came", "Leave blank if it has not come yet") + "</div>")
            + ui.opt("Amount", fld("amt", "Amount", "Before any tax was cut", "")))
    return [dict(
        slug=SLUG, group="filing", also=["money"], order=9, who=["salaried", "landlord", "inv", "senior", "biz"],
        name="Which tax year does this money belong to?",
        title="March salary paid in April: which tax year?",
        blurb="Money due in March but paid in April? Pick what it is and the dates. See which tax year it goes in, and where in your return.",
        keywords=["march salary paid in april which year", "salary due or paid basis", "bonus paid next year tax year", "arrears which financial year", "rent received in april for march",
                  "fd interest which year", "dividend which year taxable", "property sale date tax year", "income of last year received this year", "march ki salary april mein"],
        h1="Which tax year does this money belong to?",
        desc="Salary for March paid in April, late rent, a bonus, FD interest or a sale: pick the money and dates to see its tax year, the Act and the place in your return.",
        lede="A tax year ends on 31 March. Money can be due on one side of that day and paid on the other. Pick what it is and give the dates. You see the year it counts in.",
        form=form, script="t/money-year.js", scripts=["t/eq-common.js"], css=CSS,
        example={"kind": "sal", "due": "2026-03-31", "paid": "2026-04-05", "amt": "50000"},
        empty="Choose what the money is and enter its dates.",
        out_title="The tax year",
        assume="You are an individual, and the dates are the real ones. For salary, the due date is the one in your job terms.",
        small="Information, not advice. For a large sum near 31 March, ask a chartered accountant.",
        next=[("tds-credit-year-mismatch-helper", "TDS shows in a different year? Where to claim it", "en"),
              ("salary-arrears-relief-calculator", "Arrears pushed your tax up? Relief on them"),
              ("tax-year-converter", "Turn any date into its tax year"),
              ("paid-by-31-march-checker", "Paying, not receiving? Does it count by 31 March?", "en")],
        sections=[
            ("Which date counts", ui.table(["Money", "The date that decides the year"], [
                ["Salary, pension, bonus", "The day it was due or the day it was paid, whichever came first"],
                ["Salary arrears", "The day they were paid, if not taxed in an earlier year"],
                ["Rent for a month", "The month the rent is for, even if the tenant pays late"],
                ["Old rent you never counted", "The day you got it"],
                ["Interest, freelance fees", "The day you were paid, or as it was earned. It depends on how you keep accounts"],
                ["Final dividend", "The day the company declared it"],
                ["Interim dividend", "The day the company made it available to you"],
                ["Sale of an asset", "The day of the sale or handover, not the day the money came"],
                ["Interest on compensation", "The day you got it"],
            ], "my-t")),
            ("A worked example", "<p>Ravi’s salary for March 2026 is ₹50,000. It was due on 31 March 2026. It reached his bank on 5 April 2026. Due came first, so all ₹50,000 belongs to "
             "<b>2025-26</b>. It goes in the return for 2025-26, not with his 2026-27 pay. If his job terms say pay is due on the 1st of the next month, the same salary belongs to <b>2026-27</b>.</p>"),
            ("Around 1 April 2026: two Acts", "<p>Money that belongs to a year up to 2025-26 stays under the Income-tax Act, 1961. That is so even if it reaches you, or you report it, after 1 April 2026. "
             "Money that belongs to 2026-27 or later is under the Income-tax Act, 2025.</p><p>We read the timing rules in the 2025 Act. We could not open the text of the 1961 Act for this page. So for a "
             "date before 1 April 2026 the page uses the same rules. Check it before you rely on it for a large sum.</p>"),
            ("Sales with their own rule", "<p>A few sales do not follow the sale date (section 67):</p>" + ui.bullets([
                "Land taken by the government, or insurance money for a damaged asset: the year you get the money.",
                "Land given to a builder for a share of the flats, under a registered agreement: usually the year of the completion certificate.",
                "An asset you turned into business stock: the year you sell the stock.",
                "Token money kept after a sale fell through is income too, but not a capital gain (section 92).",
            ])),
            ("Questions", ui.faq([
                ("My employer never paid my March salary. Is it still taxed?", "By the words of the law, yes: salary due is taxed “whether paid or not” (section 15). Keep your letters to the employer and ask an adviser if the money may never come."),
                ("My tenant paid April’s rent in March.", "The Act has no separate line on rent paid in advance. The usual reading is that house rent is counted for the year it is for. So April’s rent goes in the new year. "
                 "TDS may show in the old one."),
                ("Can I pick the way I count interest?", "You may count it when paid or as it is earned, but you must do it the same way regularly (section 276). Changing each year to cut tax is not allowed."),
                ("My bank shows the FD interest in another year.", "Banks may report interest as it builds up. If you count it when paid, the two will not match. Keep a note of why, and claim the "
                 + tool("tds-credit-year-mismatch-helper", "TDS in the year of the income") + "."),
                ("Is the assessment year the same thing?", "No. Income of 2025-26 has assessment year 2026-27. From tax year 2026-27 there is no assessment year."),
            ])),
        ],
        sources=[ACT, SRC_SCOPE], verified=VERIFIED,
    )]
