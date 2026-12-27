"""Family loan note: a plain, printable acknowledgement of a loan between family members or friends, with its repayment
schedule and the tax pointers the site already states (cash rules of sections 185 and 188, interest as the lender's
income, gifts, the home-loan-from-family break, clubbing for a spouse). Not a legal document.
Script: static/t/family-loan.js. Tests: tests/family_loan.json. CSS prefix: fl-. See _src/TOOLS.md.

Names and the free-text note never go into a share link (data-noshare) and are not saved in the browser (data-nosave):
they stay in the form on this device."""

from tools.cash_rules import ACT, LAW

VERIFIED = "2026-12-22"

ACT25 = ("Income-tax Act, 2025: section 22 (interest on a loan for a home), sections 92 and 99 (gifts, clubbing) "
         "(Income Tax Department, PDF)",
         "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf")
STAMP = ("Indian Stamp Act, 1899 on India Code (stamp duty on agreements; each state sets its own rates)",
         "https://www.indiacode.nic.in/")

# (value, label in the form, word used in the note, counts as a relative for the gift rule)
RELS = [
    ("parent", "Parent", "parent", True),
    ("child", "Son or daughter", "son or daughter", True),
    ("sibling", "Brother or sister", "brother or sister", True),
    ("spouse", "Husband or wife", "spouse", True),
    ("grand", "Grandparent or grandchild", "grandparent or grandchild", True),
    ("inlaw", "Spouse’s parent, brother or sister", "relative by marriage", True),
    ("cousin", "Cousin, nephew or niece", "cousin, nephew or niece", False),
    ("friend", "Friend", "friend", False),
    ("other", "Someone else", "", False),
]
PURPOSES = [
    ("home", "Buying or building a home"),
    ("repair", "Repairing or renovating a home"),
    ("education", "Education"),
    ("medical", "Medical costs"),
    ("wedding", "A wedding"),
    ("business", "A business"),
    ("other", "Something else"),
]
BIG = 500000   # from this amount the page shows the stamp-paper and lawyer note as a hint (a rule of thumb, not law)

# Only the note and its schedule print: everything else on the page is hidden (the page gets body.fl-pg).
# The note is a sheet of paper inside the result panel. The editorial look paints that panel in its accent and points
# --ink, --muted and the rest at the text colour on the accent, so on screen the note takes the look's own colours back.
CSS = (".fl-note{border:1px solid var(--rule);padding:16px;margin:12px 0;background:var(--paper);color:var(--ink)}"
       "@media screen{:root[data-skin=editorial] .out .fl-note{--ink:var(--e-ink);--muted:var(--e-muted);--rule:var(--e-ink);"
       "--hair:var(--e-muted);--accText:var(--e-acct);--green:var(--e-green);--red:var(--e-red);background:var(--e-face);color:var(--e-ink)}"
       # the schedule's focus ring: the look's ring for the accent panel (--onAcc) would vanish on the note's paper
       ":root[data-skin=editorial] .out .fl-note .tscroll:focus-visible{outline-color:var(--accText)}}"
       ".fl-note h3{margin:0 0 8px}.fl-note p{margin:8px 0}.fl-legal{font-size:.9em;color:var(--muted);border-top:1px solid var(--hair);padding-top:8px}"
       ".fl-sig{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;margin-top:24px}"
       ".fl-sig div{border-top:1px solid var(--ink);padding-top:4px;min-height:48px;font-size:.9em}"
       ".fl-ptr{margin:8px 0 0;padding-left:20px}.fl-ptr li{margin:6px 0}"
       ".fl-copy{margin:8px 0 0}"
       "@media print{@page{size:A4;margin:14mm}"
       "body.fl-pg header,body.fl-pg .crumb,body.fl-pg h1,body.fl-pg .lede,body.fl-pg .tfav,body.fl-pg #tf,"
       "body.fl-pg .out>h2,body.fl-pg #tv,body.fl-pg #tsub,body.fl-pg #trows,body.fl-pg #tcmp,"
       "body.fl-pg #thint,body.fl-pg #tworkw,body.fl-pg #tnotes,body.fl-pg .out>.small,body.fl-pg .tprose,"
       "body.fl-pg .trel,body.fl-pg .tnear,body.fl-pg .tsrc,body.fl-pg .tb-priv,body.fl-pg .bar,body.fl-pg .band,"
       "body.fl-pg .fl-ptrs,body.fl-pg .fl-copy{display:none!important}"
       "body.fl-pg .calc{display:block}body.fl-pg .out,body.fl-pg .plate{border:0;padding:0;background:none;box-shadow:none}"
       "body.fl-pg .fl-note{border:1px solid #000;background:none}}")


def _quiet(html, *ids):
    """Names and notes: never saved in this browser (ui.fld already keeps text fields out of share links)."""
    for i in ids:
        html = html.replace(f'id="{i}"', f'id="{i}" data-nosave', 1)
    return html


def tools(ui):
    fld, seg, sel, fs, tool, brk = ui.fld, ui.seg, ui.sel, ui.fs, ui.tool, ui.brk
    form = (
        fs("Who",
           fld("lender", "Lender’s name", "Stays on this device: not saved, not put in links", "Name of the person lending", kind="text")
           + fld("borrower", "Borrower’s name", "Stays on this device: not saved, not put in links", "Name of the person borrowing", kind="text")
           + sel("rel", "The lender is the borrower’s", [(v, t) for v, t, _, _ in RELS], pick="parent"))
        + fs("The loan",
             fld("amt", "Amount lent", "All of it, even if it is paid in parts", "5,00,000")
             + ui.date("on", "Date the money is lent")
             + seg("mode", "How it is paid", [("bank", "Bank transfer"), ("cheque", "Cheque"), ("cash", "Cash")],
                   "Bank transfer includes NEFT, RTGS, IMPS and UPI")
             + fld("rate", "Interest, % a year", "0 for an interest-free loan. Simple interest on a lump sum; reducing "
                   "balance on instalments", "0", dec=True)
             + sel("purpose", "What the money is for", PURPOSES, pick="home"))
        + fs("Repayment",
             seg("plan", "Repaid as", [("lump", "One payment on a date"), ("emi", "Monthly instalments")])
             + ui.date("due", "Repayment date", "For one payment")
             + fld("months", "Number of monthly instalments", "For instalments; the first falls one month after the loan "
                   "date unless you pick a date below", "24")
             + ui.date("first", "First instalment date", "Optional"))
        + ui.opt("Anything else to write in the note",
                 fld("extra", "A line of your own", "For example the flat being bought. Not saved, not put in links",
                     "Optional", kind="text"))
    )
    form = _quiet(form, "lender", "borrower", "extra")
    relative = [v for v, _, _, r in RELS if r]
    t = dict(
        slug="family-loan-note-generator", group="family", also=["money"], order=45,
        name="Family loan note",
        blurb="A plain, printable note of a loan between family or friends, with its repayment schedule and the cash, "
              "interest and gift rules that touch it.",
        keywords=["family loan", "loan agreement", "loan from parents", "loan to relative", "friendly loan",
                  "promissory note", "loan acknowledgement", "interest free loan", "269ss", "269t", "repayment schedule"],
        h1="Family loan note",
        lede="Lending to or borrowing from family? Write down who lent what, when, how and how it will be repaid, and "
             "print it for both of you to sign. You also see the repayment schedule and the tax rules that touch a "
             "family loan. It is a plain record, not a legal document.",
        form=form, script="t/family-loan.js", css=CSS, layout="stack",
        data=dict(cash=LAW["take"], repay=LAW["repay"], big=BIG, relative=relative,
                  rels={v: w for v, _, w, _ in RELS}, purposes=dict(PURPOSES),
                  links=dict(cash=ui.BASE + "cash-rules-checker/",
                             gifts=ui.BASE + "gifts-from-relatives/",
                             gifttool=ui.BASE + "gift-tax-calculator/",
                             home=ui.BASE + "loan-from-family-for-a-home/",
                             spouse=ui.BASE + "avoid-clubbing-with-your-spouse/")),
        example={"amt": "500000", "on": "2026-06-01", "mode": "bank", "rate": "6", "purpose": "home", "plan": "emi",
                 "months": "24"},
        empty="Enter the amount lent to see the note.",
        out_title="Your loan note",
        assume="Interest on a lump sum is simple interest for the exact days; instalments are equal monthly payments on "
               "the reducing balance, rounded to the rupee, with the last one adjusted. It does not check earlier loans "
               "between the same two people.",
        small="Information, not advice. The note is a record the two of you make; it is not a legal document and is "
              "not on stamp paper. Names stay in this form on this device: they are not saved and not put in links.",
        sections=[
            ("What the note is, and is not", ui.bullets([
                "<b>A record, not a contract drafted by a lawyer.</b> It writes down what you both agree: the amount, "
                "the date, how it was paid, the interest and how it will be repaid. Both of you sign it, ideally with "
                "two witnesses, and each keeps a copy.",
                "<b>Large sums.</b> Stamp duty on a loan agreement and whether it needs stamp paper or notarising are "
                "set by each state. For a large amount, or if the money is tied to a property, ask a lawyer to draw up "
                "the agreement. This page shows that reminder from ₹5 lakh; that figure is a rule of thumb, not law.",
                "<b>Bank records count most.</b> A transfer from the lender’s account to the borrower’s, and repayments "
                "the other way, show what happened better than any note.",
            ])),
            ("The tax rules that touch a family loan", ui.bullets([
                f"<b>Cash.</b> Taking a loan of ₹20,000 or more in cash is not allowed (section 185, old 269SS), and "
                f"neither is repaying one when the loan with its interest is ₹20,000 or more (section 188, old 269T). "
                f"There is no exception for relatives; the penalty can equal the amount. See the "
                f"{tool('cash-rules-checker', 'cash rules checker')}.",
                f"<b>Interest is the lender’s income.</b> Interest the lender receives is taxed as their income, at their "
                f"slab rate, as income from other sources.",
                f"<b>Buying or building a home.</b> Interest the borrower pays on a family loan for a home can come off "
                f"their income like bank-loan interest, up to ₹2 lakh a year for a home they live in, in the old regime, "
                f"with the lender’s certificate of interest each year. Principal gets no 80C (now section 123) deduction. See "
                f"{brk('loan-from-family-for-a-home')}.",
                f"<b>Gift or loan.</b> A gift from a relative is not taxed; from others, money gifts over ₹50,000 in a "
                f"year are taxed in full. If the lender later lets the borrower off the loan, the amount let off may be "
                f"treated as a gift: check with a chartered accountant before forgiving a large loan. See "
                f"{brk('gifts-from-relatives')} and the {tool('gift-tax-calculator', 'gift tax calculator')}.",
                f"<b>Between husband and wife.</b> Income from money you gift your spouse is taxed as yours; a genuine "
                f"loan at interest is not. See {brk('avoid-clubbing-with-your-spouse')}.",
            ])),
            ("Questions", ui.faq([
                ("Can my parents lend me money without interest?", "Yes. A loan can be interest-free; the note says so. "
                 "There is then no interest for the lender to pay tax on, and none for you to claim on a home."),
                ("Can I take ₹20,000 from my brother in cash?", "No. A loan of ₹20,000 or more must come through a bank: "
                 "an account payee cheque, NEFT, RTGS, IMPS, UPI or another bank mode. ₹19,999 in cash is under the "
                 "limit, but earlier unpaid loans from the same person are added."),
                ("Is this note enough for a court?", "It is a written record, which helps, but it is not drafted by a "
                 "lawyer or on stamp paper. For a large sum, ask a lawyer."),
                ("Do my names go anywhere?", "No. The names and your own line stay in the form on this device. They "
                 "are not saved in the browser, not put in “Copy link” and not sent anywhere."),
            ])),
        ],
        related=["loan-from-family-for-a-home", "gifts-from-relatives", "avoid-clubbing-with-your-spouse", "gifts-to-adult-children"],
        next=[("cash-rules-checker", "Check the cash rules"), ("gift-tax-calculator", "Is a gift taxable?"),
              ("company-loan-to-shareholder-checker", "Borrowing from your own company instead?", "en"),  # round-65 company-loan-to-shareholder-checker
              ("money-arrived-note", "A gift, not a loan? Is it taxed, and a gift note", "en"),  # round-67 money-arrived-note
              ("monthly-interest-rate-converter", "“2 rupees a month”: what is that a year?", "en"),  # round-84 monthly-interest-rate-converter
              ("cheque-bounce-timeline", "Repaid by a cheque that bounced? The dates to keep", "en")],  # round-85 cheque-bounce-timeline
        sources=[ACT, ACT25, STAMP], verified=VERIFIED,
        who=["salaried", "parent", "home"],
    )
    return [t]
