"""Books of account checker: does section 62 of the Income-tax Act, 2025 (the old 44AA) ask you to keep books, which
ones (rule 46 of the Income-tax Rules, 2026), and for how long. Script: static/t/books-account.js. See _src/TOOLS.md.

Read for this page (2026-12-25), from the local Gazette text of the Act and the notified Rules:
  - section 62(1) and (2), Gazette page 96: specified professions always; anyone else in business or a profession if
    income from it was over ₹1,20,000 or turnover or gross receipts over ₹10 lakh in any of the three years before
    the tax year (likely to, if newly set up), or if they claim less than the presumptive profit of section 58(2);
    62(2)(d) raises the figures to ₹2,50,000 and ₹25 lakh for an individual or HUF. So both figures are right: the
    lower pair is for firms, LLPs, companies and other persons, the higher for individuals and HUFs.
  - section 62(3) and (4), Gazette page 97: the Rules set the books and the period; "specified profession" is legal,
    medical, engineering, architectural, accountancy, technical consultancy, interior decoration, information
    technology or company secretary, and any profession the Board notifies.
  - section 58(10), Gazette page 91: the goods-carriage business (58(2) Sl. No. 2) is outside sections 62 and 63
    and left out of their limits.
  - section 441, Gazette page 456: a ₹25,000 penalty for not keeping, or not retaining, the books.
  - rule 46 (Notification No. 22/2026, G.S.R. 198(E), 20 March 2026; read from a reproduction of the notified text):
    sub-rule (2) lists the professions that keep the books in sub-rule (4) (legal, medical, engineering,
    architectural, accountancy, technical consultancy, interior decoration, authorised representative, film artist;
    not information technology or company secretary), sub-rule (3) excuses them while gross receipts stay within
    ₹1,50,000 in each of the three years, (6) adds Form 25 and a drugs inventory for doctors, (7) the place,
    (8) electronic books in India with a daily backup, (9) seven tax years from the end of the tax year, (10) longer
    while a reopened assessment is pending.
"""

VERIFIED = "2026-12-25"

S_ACT = ("Income-tax Act, 2025 (the old 44AA): section 62, maintenance of books of account (Gazette pages 96 to 97), "
         "section 58(3) and (10) (Gazette pages 90 to 91) and section 441, penalty (Gazette page 456)",
         "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
S_RULES = ("Income-tax Rules, 2026 (the old rule 6F): rule 46, which books, where, and for how long they are kept "
           "(Notification No. 22/2026, G.S.R. 198(E), 20 March 2026)",
           "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")

# Section 62(2)(a) and (d) (income, turnover: individual or HUF, anyone else), rule 46(3) and (9). Read by the page's
# script through TB.booksRule (static/t/books-rule.js), and by the business limits meter (tools/business_limits.py).
LIMITS = {"lim": {"ind": [250000, 2500000], "oth": [120000, 1000000]}, "small": 150000, "keepYears": 7,
          "keepTill": "31 March 2034"}


def tools(ui):
    fld, seg, sel, chk, fs, opt = ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt
    tool, brk = ui.tool, ui.brk

    def k(kinds, inner):
        """Shown only for some kinds of work (biz-common.js TB.biz.show hides the rest)."""
        return f'<div class="biz-k" data-k="{kinds}">{inner}</div>'

    kinds = [("biz", "A business or trade"),
             ("prof", "Other profession or freelancing"),
             ("spec", "Legal, engineering, architecture, accountancy"),
             ("med", "Medical"),
             ("itcs", "IT or company secretary"),
             ("film", "Film artist or authorised rep.")]
    years = "".join(
        fld(f"inc{i}", f"{y}: income from the work", "Profit from the business or profession, after its expenses",
            ph) + fld(f"turn{i}", f"{y}: turnover or gross receipts", "Sales or fees for the year", ph2)
        for i, y, ph, ph2 in ((1, "2025-26", "3,00,000", "18,00,000"), (2, "2024-25", "2,20,000", "15,00,000"),
                              (3, "2023-24", "1,80,000", "12,00,000")))
    form = (
        fs("You and your work",
           seg("who", "You are", [("ind", "An individual or HUF"), ("oth", "A firm, LLP, company or other")],
               "Section 62 sets higher limits for individuals and Hindu undivided families")
           + sel("kind", "Your work", kinds, "Legal and the rest includes technical consultancy and interior decoration (section 62(4)). Other: writing, design, marketing, coaching and the like. An authorised representative appears for others before a tribunal or authority")
           + k("biz spec med itcs", seg("pres", "Presumptive tax this year (section 58, the old 44AD or 44ADA)",
                                   [("no", "Not using it"), ("at", "Declaring at least its profit"),
                                    ("less", "Declaring less")],
                                   "6% or 8% of turnover for a business, 50% of receipts for a listed profession")))
        + fs("The three years before 2026-27", years,
             note="Leave a year blank if you weren’t working then. Leave out a goods-carriage business taxed by "
                  "vehicle (section 58(10)).")
        + opt("Started in 2026-27",
              chk("newb", "The business or profession was set up this year, in 2026-27",
                  "Then the test is what you expect for this year")
              + fld("inc0", "2026-27: expected income from the work", "", "2,00,000")
              + fld("turn0", "2026-27: expected turnover or gross receipts", "", "8,00,000"))
    )
    css = (".biz-k[hidden]{display:none!important}"
           ".bk-txt th,.bk-txt td{text-align:start;white-space:normal;padding-inline-end:12px}")

    rule46 = ui.bullets([
        "A cash book: every cash receipt and payment, written up day by day, with the cash in hand at the end of "
        "each day or of a period of up to a month.",
        "A journal, if you keep accounts on the mercantile (accrual) system.",
        "A ledger.",
        "Copies of the bills or receipts you issue for ₹250 or more.",
        "The original bills and receipts for what you spend, for ₹250 or more.",
        "Vouchers you write and sign for spending under ₹250, where the cash book doesn’t give enough detail.",
        "Doctors also: a daily case register in Form 25, and a list of the drugs, medicines and other consumables "
        "in stock on the first and last day of the tax year (rule 46(6)).",
    ])

    books = dict(
        slug="books-of-account-checker",
        group="business",
        also=["filing"],
        order=31,
        name="Books of account checker",
        blurb="Do you need to keep books of account for 2026-27? Section 62’s limits, which books the Rules list, "
              "and how long to keep them.",
        keywords=["books of account", "44aa", "section 62", "rule 46", "rule 6f", "cash book", "ledger",
                  "how long to keep records", "form 25", "specified profession", "freelancer books"],
        who=["biz", "trader"],
        h1="Do I need to keep books of account?",
        lede="Section 62 of the Income-tax Act, 2025 (the old 44AA) asks some people in business or a profession to "
             "keep books of account. Enter the last three years’ figures to see whether it asks you, which books "
             "the Rules list, and how long to keep them.",
        title="Books of account checker 2026-27: section 62 (old 44AA) | TaxBachat",
        desc="Do you need books of account for 2026-27? Check section 62’s income and turnover limits, the books "
             "rule 46 lists, and how long to keep them.",
        form=form,
        script="t/books-account.js",
        scripts=("t/biz-common.js", "t/books-rule.js"),
        css=css,
        data=LIMITS,
        example={"who": "ind", "kind": "biz", "inc1": "300000", "turn1": "1800000"},
        related=["when-you-need-books-of-account", "presumptive-tax-for-small-business",
                 "presumptive-tax-for-professionals", "tax-audit-limit-with-digital-payments"],
        next=[("tax-audit-checker", "Do you need a tax audit?"), ("presumptive-tax-calculator", "Presumptive tax"),
              ("trust-income-application-calculator", "Charitable trust: the 85% application test", "en"),  # round-65 trust-income-application-calculator
              ("depreciation-block-calculator", "Keep a block-wise depreciation register", "en"),  # round-70 depreciation-block-calculator
              ("survey-at-business-premises-guide", "Tax officers at your shop? What the Act says", "en")],  # round-81 survey-at-business-premises-guide
        assume="Assumes you are resident and the figures are for the business or profession alone, before any "
               "other income.",
        sections=[
            ("Who must keep books (section 62)", ui.table(
                ["You", "Books needed if", "Where"],
                [["Legal, medical, engineering, architecture, accountancy, technical consultancy, interior "
                  "decoration, information technology, company secretary", "Always, whatever you earn", "62(1)(a), 62(4)"],
                 ["An individual or HUF in any other business or profession", "Income from it over ₹2,50,000, or "
                  "turnover or gross receipts over ₹25 lakh, in any one of the three years before this one",
                  "62(2)(a), (d)"],
                 ["A firm, LLP, company or anyone else", "Income over ₹1,20,000, or turnover or gross receipts over "
                  "₹10 lakh, in any one of those years", "62(2)(a)"],
                 ["Anyone who set up this year", "The same figures, as you expect them for this year", "62(2)(b)"],
                 ["Anyone on the presumptive scheme who declares less than its profit", "Whatever the turnover",
                  "62(2)(c), 58(3)"]], cls="bk-txt") +
             "<p>The Gazette text shows ₹1,20,000 and ₹10 lakh in section 62(2)(a) and (b); clause (d) then raises "
             "them to ₹2,50,000 and ₹25 lakh for an individual or a Hindu undivided family. So most freelancers and "
             "small traders use the higher pair.</p>"),
            ("Which books (rule 46)", "<p>For a business, and for information technology or company secretarial "
             "work, the Rules name no books: keep what lets the Assessing Officer work out your income (rule 46(1)). "
             "That usually means a cash book, bank records, a ledger, and your sales and purchase bills.</p>"
             "<p>Legal, medical, engineering, architecture, accountancy, technical consultancy and interior decoration, "
             "and film artists and authorised representatives, keep these once gross receipts pass ₹1,50,000 in any "
             "of the last three years (rule 46(2) to (4)):</p>" + rule46 +
             "<p>The rule joins the items with “or”; the old rule 6F asked for all of them, so keep them all.</p>"),
            ("How long to keep them", ui.bullets([
                "<b>Seven tax years</b> from the end of the tax year (rule 46(9)). For 2026-27, which ends on "
                "31 March 2027, that is until 31 March 2034.",
                "<b>Longer if a case is reopened.</b> If the assessment of a year is reopened (section 279, or "
                "section 147 of the 1961 Act), keep everything you had then until it is finished (rule 46(10)).",
                "<b>Where.</b> At the place you work, or your main place if you have several, unless you keep "
                "separate books for each place (rule 46(7)).",
                "<b>Electronic books</b> must stay reachable in India at all times, with a daily backup on servers in "
                "India (rule 46(8)).",
                "<b>The cost of not keeping them</b>: a penalty of ₹25,000, for not keeping the books or for not "
                "keeping them for the full period (section 441).",
            ])),
            ("On the presumptive scheme", "<p>Declaring at least 6% or 8% of turnover (50% for a listed profession) "
             "under section 58 means your profit is not worked out from books. Section 58(1) sets aside sections 26 "
             "to 54 for that, not section 62, so the Act doesn’t say outright that you need no books; the usual "
             "practice is to keep basic records (bank statements, bills, the cash and stock figures the return "
             "asks for). Declare less than that profit and section 62(2)(c) asks for books whatever your turnover; "
             f"with income above the basic exemption you also need a tax audit (section 58(3)). See the "
             f"{tool('tax-audit-checker', 'tax audit checker')} and the {brk('when-you-need-books-of-account')}.</p>"),
            ("Questions", ui.faq([
                ("I’m a freelance writer earning ₹6 lakh. Do I need books?", "Writing isn’t on the section 62(4) "
                 "list, so the ₹2,50,000 income or ₹25 lakh receipts test applies. If your profit was over "
                 "₹2,50,000 in any of the last three years, yes."),
                ("I’m a software developer. Is that information technology?", "Section 62(4) lists information "
                 "technology without defining it. Many read it to cover software development and IT consulting, so "
                 "keep books; ask a CA if your work is on the edge."),
                ("Are film artists and authorised representatives a “specified profession”?", "Rule 46(2) lists them "
                 "for the books in rule 46(4), but section 62(4) names them only if the Board notifies them. We "
                 "haven’t found such a notification under the 2025 Act, so this page treats them by rule 46 and "
                 "section 62(2)."),
                ("Does the limit look at this year’s income?", "No, at the three years before it, and any one of them "
                 "is enough. Only a business or profession set up this year looks at this year."),
            ])),
        ],
        sources=[S_ACT, S_RULES],
        verified=VERIFIED,
    )
    return [books]
