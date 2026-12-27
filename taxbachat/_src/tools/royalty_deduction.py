"""Royalty deduction calculator (round 70, English only): a resident author's royalty on a book (section 151; old
80QQB) or a resident patentee's royalty on a patent (section 152; old 80RRB) of the Income-tax Act, 2025. You give
the royalty from India and from abroad, what of the foreign part was brought in, expenses, and for a book that is not
sold outright the value of copies sold; the page works out the part that counts, the deduction (the lower of that
income and the cap), the tax it saves in the old regime and the tax in the new regime, where it is not allowed.
Script: static/t/royalty-ded.js. Tests: tests/royalty_deduction.json. CSS prefix: rd-.

Read on 27 December 2026 in the Gazette text of the Act (egazette 265620):
  - section 151 (pages 182 to 183): (1) "an individual, being an author resident in India ... lump sum consideration
    for the assignment or grant of any of his interests in the copyright of any book being a work of literary,
    artistic or scientific nature, or of royalty or copyright fees"; (2) "equal to the whole of such income ... or an
    amount of ₹ 300000, whichever is less"; (3) not a lump sum in lieu of all rights: income "before allowing
    expenses ... in excess of 15% of the value of such books sold during the tax year shall be ignored"; (4) foreign
    income counts as "brought into India ... in convertible foreign exchange within six months from the end of the
    tax year"; (5) and (6) certificates; (7) no second deduction; (8)(b) "books" exclude "brochures, commentaries,
    diaries, guides, journals, magazines, newspapers, pamphlets, text-books for schools, tracts".
  - section 152 (pages 183 to 185): (1) resident individual, patentee, royalty on a patent "registered on or after the
    1st April, 2003 under the Patents Act, 1970"; (2) "whole of such income ... or ₹ 300000, whichever is less"; (3)
    compulsory licence: not above the royalty on the Controller's terms; (4) the six-month rule; (8)(d) "patentee"
    means "the true and first inventor recorded as the patentee ... including joint patentees".
  - section 202(2)(a)(xii) (page 227): the new regime is computed without any deduction under "Chapter VIII other than
    the provisions of sections 124(1) and 124(2), or 125(2) or 146"; sections 151 and 152 are in Chapter VIII. Finance Act 2026 omits section 202(2)(a)(iii) only; it does not amend sections 151, 152 or 202(2)(a)(xii)
    (searched fa26/fact.html).
  - Income-tax Rules, 2026: rule 70 (Form No. 36, verified by the payer, for section 151(5)), rule 71 (Form No. 37
    from the Controller of Patents, for section 152(5)), rule 72 (Form No. 38 from the Reserve Bank of India or
    another authorised authority, for sections 151(6) and 152(6)).
Not in the Act, so hedged on the page: how expenses are split when part of the royalty is ignored (the page spreads
them in proportion); the tax saved is at slab rates on the other income typed, with no surcharge detail beyond
TB.tax.total; whether a given book or patent qualifies is the reader's own check."""

SLUG = "royalty-deduction-calculator"
VERIFIED = "2026-12-27"

# The figures of the law the script uses. Section 151(2) and 152(2): "₹ 300000, whichever is less"; 151(3): 15% of
# the value of books sold; 151(4) and 152(4): six months after the year.
RULE = dict(cap=300000, bookPct=15, fxMonths=6)

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 151, royalty of authors "
       "(Gazette pages 182 to 183); section 152, royalty on patents (pages 183 to 185); section 202(2)(a)(xii), no "
       "Chapter VIII deduction in the new regime (page 227) (e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rules 70, 71 and 72, Forms No. 36, 37 and 38 "
         "(Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = ".rd-l{margin:6px 0 0;padding-inline-start:20px}.rd-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, chk = ui.fs, ui.fld, ui.seg, ui.chk
    R = RULE
    form = (
        fs("You and the royalty",
           seg("kind", "Royalty on", [("book", "A book I wrote"), ("patent", "A patent I invented")])
           + seg("res", "Your residence for the year", [("res", "Resident in India"), ("nr", "Non-resident")])
           + seg("age", "Your age", [("0", "Under 60"), ("60", "60 to 79"), ("80", "80 or more")], "On 31 March 2027"))
        + fs("Royalty for the year",
             fld("rin", "Royalty or lump sum from India", "Gross, before TDS, for the year")
             + fld("rfx", "Royalty earned abroad", "In rupees, gross")
             + fld("fxin", "Of that, brought into India in foreign exchange",
                   f"Within {R['fxMonths']} months after 31 March 2027, unless more time is allowed")
             + fld("exp", "Expenses against this royalty", "Typing, travel, agent’s fee and the like"))
        + fs("For a book",
             seg("lump", "How you are paid", [("roy", "Royalty on copies sold, or part of the rights"),
                                               ("all", "A lump sum for all my rights in the book")])
             + fld("sales", "Value of copies sold in the year", "From the publisher’s royalty statement; needed for "
                   "royalty on copies sold")
             + chk("excl", "It is a school text-book, guide, journal, magazine, diary or commentary",
                   "These are not “books” for this deduction"))
        + fs("For a patent",
             chk("p03", "The patent was registered on or after 1 April 2003 under the Patents Act, 1970", on=True)
             + chk("inv", "I am recorded as the true and first inventor (joint inventors count)", on=True)
             + chk("comp", "A compulsory licence was granted on the patent")
             + fld("ctrl", "Royalty on the Controller’s licence terms", "Only with a compulsory licence"))
        + fs("Your other income",
             fld("oth", "Other taxable income", "Salary, interest and the rest, after other deductions")))
    return [dict(
        slug=SLUG,
        group="business", also=["filing"], order=48, who=["biz"],
        name="Royalty deduction calculator",
        title=f"Royalty deduction calculator for authors and patent holders, FY {ui.TAX_YEAR}",
        blurb="For authors and inventors: how much book or patent royalty you can deduct, up to ₹3 lakh, and the tax "
              "it saves in the old regime.",
        keywords=["royalty deduction", "author royalty tax", "book royalty deduction", "patent royalty deduction",
                  "80qqb", "80rrb", "section 151", "section 152", "form 36", "form 37", "form 38",
                  "royalty from abroad", "writer tax india", "inventor tax india"],
        h1="Royalty deduction calculator: book and patent royalty",
        desc=f"Royalty deduction calculator for FY {ui.TAX_YEAR}: book royalty (section 151, old 80QQB) or patent "
             "royalty (152, old 80RRB) you can deduct, and the tax saved.",
        lede="For a resident author or inventor. Enter the royalty from India and abroad, what you brought in and your "
             "expenses. See the part that counts, the deduction, the tax it saves in the old regime, and the "
             "certificate to get. Nothing leaves your browser.",
        form=form, script="t/royalty-ded.js", css=CSS, layout="stack",
        data=dict(rule=R),
        example={"kind": "book", "res": "res", "rin": "400000", "rfx": "100000", "fxin": "100000", "exp": "50000",
                 "lump": "roy", "sales": "3000000", "oth": "900000"},
        empty="Enter the royalty you received for the year.",
        out_title="Your royalty deduction",
        related=["royalty-for-authors", "patent-royalty", "patent-royalty-taxed-at-10-percent"],
        next=[("creator-tax-kit", "Creator tax kit: the rest of your writing or channel income", "en"),
              ("foreign-tax-credit-calculator", "Tax paid abroad on the royalty? Foreign tax credit"),
              ("income-tax-slab-calculator", "Old or new regime for the whole year")],
        assume=f"Tax year {ui.TAX_YEAR}, a resident individual, the royalty taxed at slab rates with your other "
               "income. Expenses are spread over the royalty in proportion to the part that counts. The tax is at "
               "slab rates with cess, from the site’s tax engine; capital gains and other special-rate income are "
               "left out.",
        sections=[
            ("How it works", ui.steps([
                ("Who can claim", "A resident individual: an author of a literary, artistic or scientific book "
                 "(section 151; old 80QQB), or the true and first inventor recorded as patentee of a patent "
                 "registered on or after 1 April 2003 (section 152; old 80RRB). Joint authors and joint inventors "
                 "count."),
                ("The part that counts", f"Royalty earned abroad counts only as far as it is brought into India in "
                 f"foreign exchange within {R['fxMonths']} months after the year. For a book not sold outright, "
                 f"royalty above {R['bookPct']}% of the value of copies sold in the year is ignored. Under a "
                 "compulsory licence, patent royalty counts only up to the Controller’s terms."),
                ("The deduction", "The lower of that income and ₹3 lakh, each year. The same income can’t be "
                 "deducted again under another section."),
                ("Only in the old regime", "The new regime allows no Chapter VIII deduction except a few named ones, "
                 "and these two are not among them (section 202(2)(a)(xii))."),
            ])),
            ("The certificate", ui.bullets([
                "Book: Form No. 36, verified by the publisher or whoever paid you (rule 70).",
                "Patent: Form No. 37 from the Controller of Patents (rule 71).",
                "Royalty from abroad: Form No. 38 from the Reserve Bank of India or another authorised authority "
                "(rule 72).",
                "Keep each with your return papers; check the e-filing portal for how it is filed.",
            ])),
            ("Questions", ui.faq([
                ("Does an ebook or an audiobook count?", "The Act speaks of a book of literary, artistic or "
                 "scientific nature, without naming the format. Check with your tax adviser before you rely on it."),
                ("I pay tax in the new regime. Is there anything here for me?", "Not this deduction. Compare the two "
                 "regimes on the whole year: the result shows both. With business or professional income, switching "
                 "regimes has its own limits (section 202(4))."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
