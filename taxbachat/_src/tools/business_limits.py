"""Business limits meter: how much room this year's receipts leave before the limits of the presumptive scheme
(section 58), the tax audit (section 63), books of account (section 62) and GST registration (CGST Act section 22).
Script: static/t/biz-limits.js, which calls the shared rules: t/audit-rule.js (TB.auditRule), t/books-rule.js
(TB.booksRule, with tools/books_account.py LIMITS) and t/gstb-lib.js (TB.gstb.regLimit, with tools/gst_basics.py
GROUPS). See _src/TOOLS.md.

Read for this page (2026-12-25), from the local Gazette text of the Income-tax Act, 2025:
  - section 58(2), Table Sl. No. 1 and 3, Gazette page 89 to 90: "does not exceed two crore rupees; or ... three crore
    rupees, where the amount or aggregate of amounts received, in cash, does not exceed 5%"; for a "Specified profession
    as referred to in section 62(4)", "fifty lakh rupees; or ... seventy-five lakh rupees"; 58(3), (7), (8), (9) on
    page 90 to 91. The Finance Act, 2026 (section 40) omits only 58(11)(a)(i), which doesn't touch these limits.
  - section 62(1), (2) and (4), Gazette page 96 to 97: books "in any one of the three years immediately preceding the
    tax year", ₹2,50,000 and twenty-five lakh rupees for an individual or HUF (62(2)(d)), and 62(2)(c).
  - section 63(1) Table and (2), (5)(b), Gazette page 97: "exceed or exceeds one crore rupees", "ten crore rupees"
    when cash receipts and cash payments are each 5% or less, "gross receipts in profession exceed fifty lakh rupees".
The GST limits are those of the GST registration checker (tools/gst_basics.py), with its sources.
"""
from tools.books_account import LIMITS as BOOKS
from tools.gst_basics import GROUPS, S_22, S_GUIDE, S_10

VERIFIED = "2026-12-25"

S_ACT = ("Income-tax Act, 2025: section 58(2), (3), (7) to (9), presumptive scheme (Gazette pages 88 to 91); section "
         "62, books of account (pages 96 to 97); section 63, tax audit (page 97)",
         "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
S_FA = ("Finance Act, 2026, section 40: amendment of section 58 (omits section 58(11)(a)(i) only)",
        "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fld, sel, chk, fs, opt = ui.fld, ui.sel, ui.chk, ui.fs, ui.opt

    def k(kinds, inner):
        """Shown only for some kinds of work (biz-common.js TB.biz.show hides the rest)."""
        return f'<div class="biz-k" data-k="{kinds}">{inner}</div>'

    states = [("", "Pick your state")] + sorted(ui.C.STATES.items(), key=lambda x: x[1])
    kinds = [("goods", "A business selling goods"), ("svc", "A business selling services"),
             ("mixed", "A business selling goods and services"),
             ("spec", "A profession on the section 62(4) list"), ("prof", "Another profession or freelancing")]
    form = (
        fs("Your business",
           sel("kind", "Your work", kinds, "The section 62(4) list: legal, medical, engineering, architecture, "
               "accountancy, technical consultancy, interior decoration, information technology, company secretary")
           + sel("state", "Your state or union territory", states, "For the GST limit, which is lower in some states",
                 p="state"))
        + fs("Receipts for 2026-27",
             fld("sofar", "Receipts so far", "Sales or fees since 1 April 2026", "40,00,000")
             + fld("rest", "Expected for the rest of the year", "Up to 31 March 2027", "30,00,000")
             + fld("cashp", "Share received in cash (%)", "Cash, and cheques or drafts that are not account payee",
                   "10", dec=True)
             + k("goods svc mixed", chk("cpay", "More than 5% of my payments are in cash",
                                         "Then the audit limit is ₹1 crore, not ₹10 crore")))
        + opt("Profit and other income",
              fld("profit", "Profit you will declare for the year", "Blank: the presumptive profit (6% or 8%, or 50%)",
                  "")
              + fld("oth", "Other income", "Salary after the standard deduction, interest, rent and the rest")
              + k("goods svc mixed", chk("used", "I used the presumptive scheme in any of the last five years",
                                          "Declaring less now brings books and an audit (section 58(7) and (8))")))
    )
    css = (".biz-k[hidden]{display:none!important}"
           ".blm{display:grid;gap:12px;margin:12px 0}"
           ".blm-t{display:flex;justify-content:space-between;gap:8px}"
           ".blm-r small{display:block;margin-block-start:4px}"
           ".blm-2 i{background:var(--red,#b3261e)}.blm-1 i{background:var(--amber,#b26a00)}.blm-0 i{background:var(--green)}"
           ".blm-txt th,.blm-txt td{text-align:start;white-space:normal;padding-inline-end:12px}")

    meter = dict(
        slug="business-limits-meter",
        group="business",
        also=["filing"],
        order=32,
        name="Business limits meter",
        blurb="Which limits has your business crossed this year? Room left before the presumptive scheme, tax audit, "
              "books of account and GST registration limits.",
        keywords=["business limits", "turnover limit", "tax audit limit", "44ab", "44ad limit", "presumptive limit",
                  "books of account limit", "gst registration limit", "section 58", "section 62", "section 63"],
        who=["biz", "trader"],
        h1="Business limits meter",
        lede="Enter your receipts so far this year and what you expect for the rest. See how much room is left before "
             "the presumptive scheme, tax audit, books of account and GST registration limits, and which you have "
             "already crossed.",
        title="Business limits meter 2026-27: audit, books, GST, presumptive | TaxBachat",
        desc="Which limits has your business crossed in 2026-27? Room left before the presumptive scheme, tax audit, "
             "books of account and GST registration limits.",
        form=form,
        script="t/biz-limits.js",
        scripts=("t/biz-common.js", "t/audit-rule.js", "t/books-rule.js", "t/gstb-lib.js"),
        css=css,
        data={"books": {"lim": BOOKS["lim"], "small": BOOKS["small"]}, "groups": GROUPS},
        example={"kind": "goods", "state": "MH", "sofar": "6500000", "rest": "4500000", "cashp": "10"},
        related=["presumptive-tax-for-small-business", "when-you-need-books-of-account",
                 "tax-audit-limit-with-digital-payments", "gst-registration-threshold"],
        next=[("tax-audit-checker", "Do you need a tax audit?", "en"),
              ("books-of-account-checker", "Do you need books of account?", "en"),
              ("gst-registration-checker", "Do you need GST registration?", "en"),
              ("presumptive-tax-calculator", "Presumptive tax"),
              ("freelancer-tax-set-aside", "Freelancer? Tax set-aside ledger with limit warnings", "en")],  # round-66 freelancer-tax-set-aside
        assume="Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and "
               "the basic exemption is the new regime’s.",
        sections=[
            ("The limits", ui.table(
                ["Limit", "Business", "Profession", "Section"],
                [["Presumptive scheme", "Turnover up to ₹2 crore, or ₹3 crore when cash is 5% or less of receipts",
                  "Receipts up to ₹50 lakh, or ₹75 lakh with cash at 5% or less, for a profession on the section 62(4) "
                  "list", "58(2)"],
                 ["Tax audit", "Turnover over ₹1 crore, or ₹10 crore when cash receipts and cash payments are each 5% "
                  "or less; none while you declare the presumptive profit within the scheme’s limit",
                  "Gross receipts over ₹50 lakh", "63(1), (2)"],
                 ["Books of account", "Income over ₹2,50,000 or turnover over ₹25 lakh in any of the three years "
                  "before, for an individual or HUF", "The same, or always for a profession on the section 62(4) list",
                  "62(1), (2)"],
                 ["GST registration", "Turnover over ₹40 lakh for goods, ₹20 lakh for services; lower in some states",
                  "₹20 lakh, lower in some states", "CGST Act 22"]], cls="blm-txt")),
            ("How the meter works", ui.bullets([
                "Your figure for the year is what you have received so far plus what you expect up to 31 March 2027. "
                "Each limit is compared with it; room left is the gap.",
                "A business on the presumptive scheme needs no audit above ₹1 crore while it declares at least 6% or "
                "8% and stays within the scheme’s limit (section 63(2)).",
                "Declaring less than the presumptive profit, with income above the basic exemption, brings books and "
                "an audit this year (sections 58(3) and 62(2)(c)).",
                "The books limits look back: crossing one this year brings books for the next three years.",
                "GST turnover counts all supplies under your PAN, exempt ones and exports included; register within "
                "30 days of crossing the limit.",
            ])),
            ("Questions", ui.faq([
                ("Does crossing ₹1 crore always mean an audit?", "No. If you are on the presumptive scheme and "
                 "declare at least 6% or 8% of turnover, section 63(2) excuses the audit up to the scheme’s ₹2 crore "
                 "or ₹3 crore limit."),
                ("Are the GST and income tax turnovers the same?", "Close, but not quite: GST counts exempt supplies "
                 "and exports, and leaves out the GST itself. Use the figure your accountant uses for each."),
                ("What if my receipts are uneven?", "Enter what you really expect for the rest of the year. The meter "
                 "says which limits you have already crossed and which you are expected to cross."),
            ])),
        ],
        sources=[S_ACT, S_FA, S_22, S_10, S_GUIDE],
        verified=VERIFIED,
    )
    return [meter]
