"""AOP / BOI member tax calculator (round 72, English only): a joint venture, group or other association of persons
(AOP) or body of individuals (BOI): the rate the AOP pays (slab rates or the maximum marginal rate), its tax, each
member's share and whether the share is taxed again in the member's hands.
Script: static/t/aop-boi.js. Tests: tests/aop_boi.json. CSS prefix: ab-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 309 (pages 343 to 344): (1) an AOP or BOI here "shall not include a company or a co-operative society or
    a society registered under the Societies Registration Act, 1860"; (2)(a) "any interest, salary, bonus,
    commission or remuneration ... paid to any member ... shall be deducted from the total income of the association
    or body and the balance ascertained and apportioned among the members in the proportions in which they are
    entitled to share"; (2)(b) the payment is "added to the apportioned amount"; (4) "Any interest paid by a member
    on capital borrowed by him for the purposes of investment in the association or body shall ... be deducted from
    his share".
  - Section 310 (page 344): (1) "Income-tax shall not be payable by an assessee ... in respect of his share";
    (2) "Where no income-tax is chargeable on the total income of the association ... the share of a member ...
    shall be chargeable to tax as part of his total income"; (3)(a) taxed "at the maximum marginal rate or any
    higher rate": the share "shall not be included in his total income"; (3)(b) "in any other case, the share ...
    shall form part of his total income".
  - Section 311 (pages 344 to 345): (1) shares "indeterminate or unknown": tax "at the maximum marginal rate";
    (3)(a) shares known and "the total income of any member ... (excluding his share ...) exceeds the maximum amount
    which is not chargeable to tax": the maximum marginal rate; (2) and (3)(b) a member taxed at a higher rate.
  - Section 2(70) (page 17): "maximum marginal rate" is the rate "(including surcharge on income-tax) applicable in
    relation to the highest slab of income for an individual, association of persons or ... body of individuals".
  - Section 190 (page 214): income in the total income on which no tax is payable gets a deduction "at the average
    rate of income-tax".
  - Section 202(1)(c), (d) (pages 226 to 227): the new regime covers an AOP (not a co-operative society) and a BOI.
Finance Act, 2026 (egazette 271439): First Schedule, Part I-B, Paragraph A and Paragraph F, Table 1, Sl. Nos. 1 and 2
(surcharge, an AOP of only companies capped at 15%); section 3(4)(b) Table Sl. Nos. 10 and 11 (new regime, 25% at
most); section 2 Table (basic exemption). Rates and lines: TB.tax.AOP in static/tax.js. It amends none of sections
190, 202(1), 309 to 311 (it omits only 202(2)(a)(iii)).
Not in the Act, so hedged on the page: the maximum marginal rate is taken as the top slab rate with the surcharge for
the AOP's own income level (marginal relief at each line); a share from an AOP taxed at slab rates is added to the
member's income and the section 190 deduction taken at the average rate; a member taxed at a rate above the maximum
marginal rate (section 311(2), (3)(b)) is not worked out; dividend and capital gains surcharge caps are left out."""

SLUG = "aop-boi-member-tax-calculator"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): sections 309 to 311, association "
       "of persons and body of individuals (Gazette pages 343 to 345); section 2(70), maximum marginal rate (page 17); "
       "section 190, average-rate relief (page 214); section 202(1), new tax regime (pages 226 to 227) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026 (Gazette of India, 30 March 2026): First Schedule, Part I-B, Paragraphs A and F (Table 1, "
      "Sl. Nos. 1 and 2); section 3(4)(b), Table Sl. Nos. 10 and 11, surcharge (e-Gazette)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".ab-l{margin:6px 0 0;padding-inline-start:20px}.ab-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, sel, chk = ui.fs, ui.fld, ui.seg, ui.sel, ui.chk
    row = (fld("nm_{i}", "Member", "A name or label, for your table only", "Member A", kind="text")
           + fld("pct_{i}", "Share in the AOP's profit, %", "As the agreement says; leave blank if not fixed", "50", dec=True)
           + fld("pay_{i}", "Interest, salary, bonus or commission the AOP paid this member", "For the tax year")
           + sel("kd_{i}", "The member is", [("new", "An individual or HUF, new regime"),
                                             ("old", "An individual or HUF, old regime, under 60"),
                                             ("old60", "An individual, old regime, 60 to 79"),
                                             ("old80", "An individual, old regime, 80 or over"),
                                             ("ent", "A company, firm or other entity")], pick="new")
           + fld("oth_{i}", "Member's other total income", "Everything else, without the share from this AOP", "3,00,000")
           + fld("bint_{i}", "Interest the member paid on money borrowed to invest in the AOP", "Section 309(4)"))
    form = (
        fs("The AOP or BOI",
           fld("ti", "Total income of the AOP or BOI", "With nothing taken off for what it paid its members", "20,00,000")
           + seg("sh", "Members' shares", [("known", "Fixed and known"), ("unk", "Not fixed or unknown")])
           + seg("rg", "Tax regime of the AOP", [("new", "New regime"), ("old", "Old regime (opted out)")])
           + chk("cos", "Every member is a company", "Surcharge is capped lower for such an AOP"))
        + ui.rep("m", "Members", row, label="Member", add="Add another member", most=12, least=2))
    return [dict(
        slug=SLUG,
        group="business", order=49,
        name="AOP / BOI member tax calculator",
        title=f"AOP and BOI tax calculator: joint venture members' shares, FY {ui.TAX_YEAR}",
        blurb="A joint venture, group or other association of persons: the rate it pays, its tax, each member's share "
              "and whether the share is taxed again.",
        keywords=["aop tax", "association of persons", "body of individuals", "boi", "joint venture tax",
                  "maximum marginal rate", "member share aop", "section 311",
                  "section 310", "section 309", "consortium tax"],
        h1="AOP / BOI member tax calculator",
        desc=f"AOP / BOI member tax calculator for FY {ui.TAX_YEAR}: slab or maximum marginal rate under section 311, the "
             "AOP's tax and whether each share is taxed again.",
        lede="A joint venture, a group of people who invest together or any other association of persons (AOP) or "
             "body of individuals (BOI) pays tax itself. Enter its income and its members to see the rate it pays, "
             "its tax and what each member's share means for their own return. Nothing leaves your browser.",
        form=form, script="t/aop-boi.js", css=CSS, layout="stack",
        example={"ti": "2000000", "sh": "known", "rg": "new",
                 "nm_1": "Member A", "pct_1": "50", "pay_1": "200000", "kd_1": "new", "oth_1": "300000",
                 "nm_2": "Member B", "pct_2": "50", "kd_2": "new", "oth_2": "1000000"},
        empty="Enter the total income of the AOP or BOI to see its tax and each member's share.",
        out_title="The AOP's tax and members' shares",
        related=["partners-share-of-firm-profit", "partner-salary-and-interest-from-a-firm"],
        next=[("co-operative-society-tax-calculator", "A co-operative society instead? Its tax and deductions", "en"),
              ("business-structure-tax-comparison", "Firm, company or sole proprietor: tax compared"),
              ("amt-calculator", "Claiming a profit deduction? Alternate minimum tax")],
        assume=f"Tax year {ui.TAX_YEAR}, a resident AOP or BOI with all its income taxed at normal rates. Tax includes "
               "surcharge, with marginal relief, and cess. A member's extra tax is worked out only for an individual "
               "or HUF, with the site's tax engine.",
        sections=[
            ("How it works", ui.steps([
                ("The rate the AOP pays", "If the members' shares are not fixed or not known, the AOP pays the "
                 "maximum marginal rate on all its income (section 311(1)). If they are fixed, it pays the maximum "
                 "marginal rate when any member's own income, without the share, is above the amount not taxed for "
                 "that member (section 311(3)(a)); otherwise it pays the slab rates, like an individual but without "
                 "the individual's rebate."),
                ("The maximum marginal rate", "The top slab rate with surcharge (section 2(70)). This page takes the "
                 "surcharge for the AOP's own income level, with marginal relief at each line; check this with your "
                 "tax adviser."),
                ("Each member's share", "What the AOP paid its members (interest, salary, bonus, commission) is taken "
                 "off its total income, the balance is split in the agreed shares, and each member's payment is "
                 "added back to their part (section 309(2)). Interest the member paid on money borrowed to invest is "
                 "taken off their share (section 309(4))."),
                ("Taxed again?", "No tax is payable on the share (section 310(1)). If the AOP paid the maximum "
                 "marginal rate, the share stays out of the member's total income. If it paid slab rates, the share "
                 "is counted in the member's total income, which can raise the rate on their other income; section "
                 "190 gives relief at the average rate on the share. If the AOP owes no tax at all, the share is "
                 "taxed as the member's income (section 310(2))."),
            ])),
            ("Check with your adviser", ui.bullets([
                "Whether your arrangement is an AOP at all: a company, a co-operative society or a registered society "
                "is not one here (section 309(1)), and a firm is taxed as a firm.",
                "Whether a member is taxed at a rate above the maximum marginal rate, such as a foreign company: the "
                "AOP then pays that rate on that member's part (section 311(2), (3)(b)); this page does not work it out.",
                "How a loss share is split across the heads of income (section 309(3)).",
                "Dividends and capital gains inside the AOP: their surcharge is capped lower, left out here.",
            ])),
            ("Questions", ui.faq([
                ("Is a joint venture always an AOP?", "Not always. It is one where the parties join in a common "
                 "purpose to earn income together; a contract where each party earns its own income may not be. "
                 "Ask your adviser."),
                ("Can the AOP choose the old regime?", "Yes. The new regime applies unless the AOP opts out "
                 "(section 202). Pick the regime above; the slabs and surcharge differ."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, FA], verified=VERIFIED,
    )]
