"""LTA block tracker: how many tax-free leave travel journeys are left in the 2026 to 2029 block, and whether the
journey carried over from 2022 to 2025 is still open. Script: static/t/lta-block.js. See _src/TOOLS.md.

Read on 2026-12-25 in the local texts:
  - Income-tax Rules, 2026, rule 278 ("Conditions for purposes of Schedule III [Table: Sl. No. 8] to the Act"):
    278(2) "The exemption referred to in sub-rule (1) shall be available to an individual in respect of two journeys
    performed in a block of four calendar years commencing from the calendar year 2022."
    278(3) "Where such travel concession or assistance is not availed of by the individual during any such block of
    four calendar years, an amount in respect of the value of the travel concession or assistance, if any, first
    availed of by the individual during first calendar year of the immediately succeeding block of four calendar years
    shall be eligible for exemption."
    278(4): the carried-over journey "shall not be taken into account" for the two journeys of 278(2).
  - Income-tax Act, 2025 (Gazette, 22 August 2025): Schedule III Table Sl. No. 8, "The value of any travel concession or
    assistance" (Gazette page 505); section 202(2)(a)(i), the new regime computes income "without any exemption or
    deduction under" Schedule III (Table: Sl. No. 5 or 6 or 7 or 8 or 11 or 17) (Gazette page 227). The Finance Act,
    2026 (section 56) omits only section 202(2)(a)(iii); sub-clause (i) is unchanged.
Not settled by the text, so hedged on the page: rule 278(3) speaks of the concession "not availed of" in a block; this
page (like salary-allowances-tax-free-calculator) reads it as one journey carried over when fewer than two were exempt
in 2022 to 2025, the reading long applied to the same words in old rule 2B. VERIFY.md has no row: the existing LTA
calculator already uses this reading.
"""
from tools.salary_allowances import LIM as SAL_LIM, RULES_PDF, R278, ACT

VERIFIED = "2026-12-25"

# From the salary allowances page (rule 278(2)): two journeys, blocks of four calendar years from 2022.
LIM = {k: SAL_LIM[k] for k in ("journeys", "blockFrom", "blockLen")}
BLOCK = 2026                         # the current block, 2026 to 2029
CARRY_END = f"{BLOCK}-12-31"        # the carry-over journey must be taken in the first year of the block, 2026
BLOCK_END = f"{BLOCK + LIM['blockLen'] - 1}-12-31"

CSS = ".lb-yrs{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:0 14px}.lb-yrs .fld{min-width:0}.lb-yrs .fld select{width:100%;max-width:100%}"


def tools(ui):
    E = ui.E
    n = [("0", "None"), ("1", "One"), ("2", "Two"), ("3", "Three or more")]
    yrs = "".join(ui.sel(f"y{y}", f"Journeys in {y}", n, "Claimed or planned" if y > BLOCK else "Claimed as LTA")
                  for y in range(BLOCK, BLOCK + LIM["blockLen"]))
    form = (
        ui.fs("Your regime", ui.seg("regime", "Regime you use for tax year 2026-27",
                                    [("old", "Old regime"), ("new", "New regime")],
                                    "LTA is tax-free only in the old regime", p="regime"))
        + ui.fs("The last block, 2022 to 2025",
                ui.sel("prev", "LTA journeys you got exempt in 2022 to 2025", [("2", "Two"), ("1", "One"), ("0", "None")],
                       "Fewer than two: one journey can carry over into 2026 (rule 278(3))"))
        + ui.fs("This block, 2026 to 2029",
                f'<div class="lb-yrs">{yrs}</div>',
                note="Count each journey you claimed (or plan to claim) as LTA, by the calendar year you travelled, "
                     "January to December. A journey in January to March 2027 is in 2027, though it falls in tax "
                     "year 2026-27.")
    )
    carry_now = ui.until(CARRY_END,
                         f"A journey carried over from 2022 to 2025 counts only if it is taken in 2026, the first year "
                         f"of this block. 2026 ends on {E(ui.date_words(CARRY_END))}.",
                         "The carry-over from 2022 to 2025 could be used only on a journey taken in 2026. That year has "
                         "ended: a carry-over not used in 2026 is gone.")
    return [dict(
        slug="lta-block-tracker",
        group="salary", order=16,
        name="LTA block tracker: journeys left in 2026 to 2029",
        blurb="How many tax-free leave travel journeys you have left in the 2026 to 2029 block, and whether a "
              "journey carried over from 2022 to 2025 is still open.",
        keywords=["lta block", "lta block year", "lta journeys left", "lta carry over", "lta carry forward",
                  "leave travel allowance block 2026-2029", "ltc block", "rule 278", "two journeys four years"],
        who=["salaried", "govt"],
        h1="LTA block tracker: how many tax-free journeys you have left",
        lede="Leave travel allowance is tax-free for two journeys in each block of four calendar years; the current "
             "block is 2026 to 2029. Enter the journeys you have claimed each year: you see how many are left, by "
             "when, and whether a journey carried over from 2022 to 2025 still counts.",
        desc="LTA block tracker: journeys left in 2026 to 2029 under rule 278, tax-free in the old regime only, and "
             "the carry-over from 2022 to 2025.",
        form=form,
        script="t/lta-block.js",
        data={"lim": LIM, "block": BLOCK, "carryEnd": CARRY_END, "blockEnd": BLOCK_END},
        css=CSS,
        example={"regime": "old", "prev": "1", "y2026": "1", "y2027": "0", "y2028": "0", "y2029": "0"},
        empty="Choose your regime and the journeys you have claimed.",
        out_title="LTA block 2026 to 2029",
        assume="Counts journeys by the calendar year you travelled, and assumes each was within India, on leave, and "
               "claimed as LTA. It does not check fares or your employer’s own LTA rules.",
        related=["leave-travel-allowance"],
        next=[("salary-allowances-tax-free-calculator", "How much of your LTA is tax-free"),
              ("old-vs-new", "Old regime or new?"),
              ("ctc-offer-optimiser", "New offer? Ask HR for LTA and other tax-smart parts", "en")],  # round-66 ctc-offer-optimiser
        sections=[
            ("The rule", ui.steps([
                ("Two journeys in four calendar years", "Rule 278(2) of the Income-tax Rules, 2026: the exemption is "
                 "available “in respect of two journeys performed in a block of four calendar years commencing from "
                 "the calendar year 2022”. So the blocks are 2022 to 2025, 2026 to 2029 and 2030 to 2033. A third "
                 "journey in a block is not exempt."),
                ("Calendar years, not tax years", "The block runs from 1 January 2026 to 31 December 2029. A trip in "
                 "February 2027 is in tax year 2026-27 but in the 2027 calendar year; what matters for the count is "
                 "the calendar year."),
                ("The carry-over", "Rule 278(3): where the concession “is not availed of” in a block, the one “first "
                 "availed of by the individual during first calendar year of the immediately succeeding block” is "
                 "exempt. Rule 278(4): it is not counted toward that block’s two. For 2022 to 2025 the first year of "
                 "the next block is 2026. " + carry_now),
                ("New regime", "Section 202(2)(a)(i) of the Income-tax Act, 2025 computes new-regime income “without "
                 "any exemption or deduction under” Schedule III Sl. No. 8, which is LTA. In the new regime LTA is "
                 "taxed as salary, whatever the count. The Finance Act, 2026 did not change this sub-clause."),
            ])),
            ("Carry-over: one reading to check", "<p>The words “not availed of” in rule 278(3) do not say whether "
             "using one journey of two counts. This page, like the " + ui.tool("salary-allowances-tax-free-calculator",
                                                                              "LTA calculator") +
             ", treats one journey as carried over when you got fewer than two exempt in 2022 to 2025, and never "
             "more than one. That is how the same words in the old rule 2B have long been applied. Check with your "
             "employer, which applies it before TDS, before you rely on it.</p>"),
            ("A worked example", "<p>Ravi is in the old regime. He got one LTA journey exempt in 2022 to 2025, so one "
             "journey carries over. He flew to Jaipur in October 2026.</p>" + ui.bullets([
                 "The October 2026 trip is his first journey in 2026, so it is the carried-over one (rule 278(3)).",
                 "It does not count toward 2026 to 2029 (rule 278(4)): <b>two journeys are left</b>, to be taken by "
                 "31 December 2029.",
                 "Had he got two journeys exempt in 2022 to 2025, the trip would use one of the two, leaving one.",
             ])),
            ("Questions", ui.faq([
                ("Can I carry over two journeys?", "No. Rule 278(3) exempts only the one “first availed of” in the "
                 "first year of the next block."),
                ("What if I use none in 2026 to 2029?", "The same rule applies to the next block: one journey taken in "
                 "2030 can be exempt on top of the two for 2030 to 2033."),
                ("Does a journey count when I travel or when I claim it?", "Rule 278(2) counts “journeys performed”, "
                 "so the year you travelled decides the block."),
                ("Is LTA tax-free in the new regime?", "No. Section 202(2)(a)(i) of the Act leaves out Schedule III "
                 "Sl. No. 8 in the new regime."),
                ("How much of each journey is tax-free?", "The fare, within the limit for how you travelled. Work it "
                 "out with the " + ui.tool("salary-allowances-tax-free-calculator", "LTA and salary allowances "
                                           "calculator") + "."),
            ])),
        ],
        sources=[RULES_PDF, R278,
                 ("Income-tax Act, 2025: Schedule III Sl. No. 8 (Gazette page 505) and section 202(2)(a)(i) (Gazette "
                  "page 227), as amended by the Finance Act, 2026 (PDF)", ACT[1])],
        verified=VERIFIED,
    )]
