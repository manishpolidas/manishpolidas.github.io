"""Money arrived note: a large sum has come in (from a relative, at a wedding, under a will, as a loan, a claim or a sale).
Says whether it is taxed, using the site's existing gift rule (TB.tax.L.giftFree and TB.tax.compute, as on the gift tax
calculator) and cash limits (LAW in tools/cash_rules.py), lists the record to make now, and prints a gift or receipt note
with blank lines for names (no names are typed, so none are stored or shown). English only (round 67).
Script: static/t/money-arrived.js. Tests: tests/money_arrived.json. CSS prefix: ma-.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 92(2)(m) (page 139): where any person receives in a tax year "any sum of money without consideration, the
    total of which exceeds ₹ 50000, the whole of such sum" (the limit is read from TB.tax.L.giftFree).
  - section 92(3) (page 139): (2)(m) does not apply to money received "(a) from any relative; or (b) on the occasion of
    marriage of the individual; or (c) under a will or by way of inheritance; or (d) in contemplation of death".
  - section 92(5)(g) (page 141): "relative" (the list used by the family loan note's RELS).
  - section 186(1) (page 213): "No person shall receive an amount of ₹ 200000 or more–– (a) in aggregate from a person in
    a day; or (b) in respect of a single transaction; or (c) in respect of transactions relating to one event or occasion
    from a person" except by account payee cheque or draft or electronic modes; section 185 for loans (cash_rules.LAW).
  - The Finance Act, 2026 (egazette 271439) was searched for amendments of sections 92 and 186; none was found.
Not worked out here, hedged on the page: claims (insurance, compensation) and sales are sent to the tools that cover them.
"""
from tools.cash_rules import ACT as CASH_ACT, LAW
from tools.family_loan import RELS

VERIFIED = "2026-12-26"
SLUG = "money-arrived-note"
ACT = ("Income-tax Act, 2025: section 92(2)(m), (3) and (5)(g), Gazette pages 139 and 141 (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

KINDS = [
    ("gift", "A gift of money"),
    ("wedding", "A gift at your own wedding"),
    ("will", "Under a will or an inheritance"),
    ("loan", "A loan you will repay"),
    ("claim", "An insurance claim or compensation"),
    ("sale", "Money from something you sold"),
]

# Printing shows only the note: the page gets body.ma-pg (set by the script).
CSS = (".ma-note{border:1px solid var(--rule);padding:16px;margin:12px 0;background:var(--paper);color:var(--ink)}"
       ".ma-note h3{margin:0 0 8px}.ma-note p{margin:8px 0}.ma-l{margin:8px 0 0;padding-inline-start:20px}.ma-l li{margin:4px 0}"
       ".ma-sig{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;margin-top:24px}"
       ".ma-sig div{border-top:1px solid var(--ink);padding-top:4px;min-height:48px;font-size:.9em}"
       ".ma-legal{font-size:.9em;color:var(--muted)}"
       "@media print{@page{size:A4;margin:14mm}"
       "body.ma-pg header,body.ma-pg .crumb,body.ma-pg h1,body.ma-pg .lede,body.ma-pg .tfav,body.ma-pg #tf,"
       "body.ma-pg .out>h2,body.ma-pg #tv,body.ma-pg #tsub,body.ma-pg #trows,body.ma-pg #tcmp,body.ma-pg #thint,"
       "body.ma-pg #tworkw,body.ma-pg #tnotes,body.ma-pg .out>.small,body.ma-pg .tprose,body.ma-pg .trel,"
       "body.ma-pg .tnear,body.ma-pg .tsrc,body.ma-pg .tb-priv,body.ma-pg .bar,body.ma-pg .band,body.ma-pg .ma-scr"
       "{display:none!important}body.ma-pg .calc{display:block}"
       "body.ma-pg .out,body.ma-pg .plate{border:0;padding:0;background:none;box-shadow:none}"
       "body.ma-pg .ma-note{border:1px solid #000;background:none}}")


def tools(ui):
    fld, seg, sel, fs, tool = ui.fld, ui.seg, ui.sel, ui.fs, ui.tool
    form = (
        fs("The money",
           fld("amt", "Amount received from this one person", "All of it, even if it came in parts", "3,00,000")
           + sel("kind", "What it is", KINDS, pick="gift")
           + sel("rel", "The person who gave or lent it is your", [(v, t) for v, t, _, _ in RELS], "For a gift or a loan",
                 pick="parent")
           + seg("mode", "How it came", [("bank", "Through a bank"), ("cash", "Cash")],
                 "Through a bank: account payee cheque or draft, NEFT, RTGS, IMPS, UPI. Cash includes a bearer cheque")
           + ui.date("on", "Date received", "Printed on the note"))
        + ui.opt("For a gift from someone who is not a relative",
                 fld("prior", "Other money gifts from non-relatives this tax year", "Before this one, all givers together", "0")
                 + fld("inc", "Your other income this year", "To work out the extra tax", "8,00,000")
                 + seg("regime", "Tax regime", [("new", "New"), ("old", "Old")]))
    )
    rel_ok = [v for v, _, _, r in RELS if r]
    links = {k: tool(k, n) for k, n in [
        ("gift-tax-calculator", "gift tax calculator"), ("family-loan-note-generator", "family loan note generator"),
        ("cash-rules-checker", "cash rules checker"), ("inherited-gifted-asset-cost-finder", "inherited asset cost finder"),
        ("life-insurance-maturity-tax-calculator", "life insurance maturity tax calculator"),
        ("damaged-property-insurance-gain-calculator", "insurance on damaged property calculator"),
        ("capital-gain-type-finder", "capital gain type finder"), ("personal-asset-sale-checker", "personal asset sale checker"),
        ("whose-income-is-it-clubbing-checker", "clubbing checker")]}
    t = dict(
        slug=SLUG, group="family", also=["money"], order=46,
        name="Money arrived note",
        blurb="A large sum came from family, a wedding, a will, a loan, a claim or a sale? See if it is taxed, what to "
              "record now, and print a note.",
        keywords=["received money from parents", "large gift tax", "gift letter", "money received tax", "wedding gifts tax",
                  "cash gift limit", "inheritance money tax", "loan from relative", "gift deed money", "proof of gift"],
        h1="Money arrived: is it taxed, and what to keep",
        lede="A large sum has landed in your account or your hands: from a parent, at your wedding, under a will, as a "
             "loan, from an insurance claim or a sale. Tell us what it is. The page says whether it is taxed, whether "
             "the way it came breaks a cash rule, what to record today, and prints a short note to sign.",
        desc="Received a large sum from family, a wedding, a will, a loan, a claim or a sale? See if it is taxed, the cash "
             "limits, and print a note.",
        form=form, script="t/money-arrived.js", css=CSS,
        data=dict(relok=rel_ok, rels={v: w for v, _, w, _ in RELS}, kinds=dict(KINDS), law=LAW, links=links),
        example={"amt": 300000, "kind": "gift", "rel": "parent", "mode": "bank"},
        empty="Enter the amount you received.",
        out_title="What this money means for tax",
        assume="Taken as money (not property) received by an individual resident in India. Gifts follow section 92 as on "
               "the gift tax calculator; the cash limits follow sections 185 and 186 as on the cash rules checker. "
               "Claims and sales are not worked out here: the page points to the tools that do.",
        small="Information, not advice. The note is a plain record, not a legal document: for a gift of a house or land "
              "a registered gift deed is needed.",
        sections=[
            ("Which money is not taxed", "<p>Money received free (without anything in return) is taxed as your income "
             "when the total from non-relatives in a tax year is over ₹50,000: then the whole sum is taxed, not just the "
             "excess (section 92(2)(m) of the Income-tax Act, 2025). The rule “shall not apply to any sum of money … "
             "received— (a) from any relative; or (b) on the occasion of marriage of the individual; or (c) under a will "
             "or by way of inheritance” (section 92(3), Gazette page 139). A loan is not received free, so it is not a "
             f"gift, but keep a record. More on the {tool('gift-tax-calculator', 'gift tax calculator')}.</p>"),
            ("Cash: the ₹2 lakh line", "<p>No one may receive ₹2 lakh or more in cash from one person in a day, for one "
             "transaction, or for one event such as a wedding (section 186, Gazette page 213). It applies to gifts from "
             "relatives too, and the penalty falls on the person who receives. A loan of ₹20,000 or more in cash breaks "
             f"section 185. See the {tool('cash-rules-checker', 'cash rules checker')}.</p>"),
            ("Why record it now", ui.bullets([
                "Large credits can be reported to the department by your bank, and you may be asked where the money came "
                "from years later. A note signed now, with the bank statement, answers that.",
                "Money with no explanation can be taxed at a high flat rate: see the "
                + tool("unexplained-cash-tax-calculator", "unexplained money calculator") + ".",
                "If you later sell what you bought with it, or something you inherited, its cost is worked out from these "
                "papers.",
            ])),
            ("Questions", ui.faq([
                ("Are names saved?", "No names are asked for. The note has blank lines to write them by hand after "
                 "printing. The amount and date stay in this browser."),
                ("My parent gave me money at my sibling’s wedding. Is that a wedding gift?", "The marriage exemption is for "
                 "gifts on your own marriage. Money from a parent is exempt anyway, as a parent is a relative."),
                ("Do I show an exempt gift in my return?", "The return has a schedule for exempt income; whether you must "
                 "fill in a gift there depends on the return form. Check the form’s instructions for the year."),
            ])),
        ],
        next=[("gift-tax-calculator", "Several gifts? The gift tax calculator"),
              ("family-loan-note-generator", "A loan? Make the loan note"),
              ("cash-rules-checker", "Check the cash rules"),
              ("exempt-receipt-finder", "A scholarship, award or compensation? Is it exempt"),  # round-72 exempt-receipt-finder
              ("gift-year-meter", "More gifts this year? Track the ₹50,000 line", "en"),  # round-77 gift-year-meter
              ("scholarship-and-stipend-tax-checker", "A stipend or fellowship? Is it taxable", "en")],  # round-86 scholarship-and-stipend-tax-checker
        sources=[(ACT[0] + " Also: " + CASH_ACT[0], ACT[1])], verified=VERIFIED,
    )
    return [t]
