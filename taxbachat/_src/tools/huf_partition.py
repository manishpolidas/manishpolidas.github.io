"""HUF partition checker (round 65): is a partition of a Hindu undivided family recognised for income-tax, does any
tax arise when the family's assets are shared out, what each member's cost and holding start date are for a later
sale, and who stays liable for the family's tax. A checker: it works out no tax. English only (owner, 26 Dec 2026).
Script: static/t/huf-partition.js. Tests: tests/huf_partition.json.

The cost walk-back through earlier owners (an HUF asset that was itself inherited, or put in by a member), the 1 April
2001 value and the 90(11) value are the inherited-gifted-asset-cost-finder's (tools/inherited_asset_cost.py, route
"part"): this page links to it and does not repeat it. The break transfers-that-are-not-taxed (data/home_invest.py)
covers "not a transfer" for gifts, wills and partitions in general; this page links to it.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 315(1) (Gazette page 347): "A Hindu family, hitherto assessed as undivided, shall be deemed for the
    purposes of this Act to continue to be a Hindu undivided family, except where and in so far as a finding of
    partition has been given under this section". 315(2): where, "at the time of making an assessment under section
    270 or section 271, it is claimed by or on behalf of any member ... that a partition, whether total or partial,
    has taken place", the Assessing Officer "shall make an inquiry thereinto after giving notice of the inquiry to all
    the members of the family". 315(3): he records a finding whether there has been a total or partial partition and
    "the date on which it has taken place". 315(4) (pages 347 to 348): partition during the tax year: "(a) the total
    income of the joint family in respect of the period up to the date of partition shall be assessed as if no
    partition had taken place; and (b) each member or group of members shall ... be jointly and severally liable for
    the tax on the income so assessed".
  - 315(5) to (9) (page 348): (5) partition after the tax year: the year's income assessed "as if no partition had
    taken place" and (4)(b) applies; (6) partition found after the assessment: recover from "every person who was a
    member of the family before the partition", "jointly and severally liable"; (7) penalty, interest, fine and other
    sums too; (8) "where a partial partition has taken place after the 31st December, 1978 ... (a) a claim that such
    partial partition has taken place shall not be inquired into ... and any finding ... shall be null and void; (b)
    such family shall continue to be liable to be assessed under this Act as if no such partial partition had taken
    place; and (c) each member or group of members ... and the family shall be jointly and severally liable for any
    tax, penalty, interest, fine or other sum ... in respect of any period, whether before or after such partial
    partition"; (9) "the several liability of any member or group of members ... shall be computed according to the
    portion of the joint family property allotted to him or it at the partition".
  - 315(10) (pages 348 to 349): "(a) 'partition' means,-- (i) where the property admits of a physical division, a
    physical division of the property, but a physical division of the income without a physical division of the
    property producing the income shall not be deemed to be a partition; or (ii) where the property does not admit
    of a physical division, then such division as the property admits of, but a mere severance of status shall not be
    deemed to be a partition; (b) 'partial partition' means a partition which is partial as regards the persons
    constituting the Hindu undivided family, or the properties belonging to the Hindu undivided family, or both."
  - section 70(1)(a) (page 109): section 67 does not apply to a transfer "by way of distribution of capital assets on
    the total or partial partition of a Hindu undivided family".
  - section 73(1) Table Sl. No. 1 (pages 118 to 119): an asset that became the assessee's "(f) under any such transfer
    as is referred to in section 70(1)(a), ..." costs "The cost for which the previous owner of the property acquired
    it, as increased by the cost of any improvement incurred or borne by the previous owner or the assessee"; (b)
    succession, inheritance or devolution, and (e) an HUF's property got by the section 99(3) mode after 31 December
    1969, are in the same item. 73(2)(a) (page 122): the previous owner is the last one who acquired it otherwise.
  - section 2(101)(a), (b) and (c)(B)(I) (page 20): 24 months (12 for listed securities, UTI units, equity-oriented
    fund units, zero-coupon bonds); the previous owner's period "shall be included".
  - section 92(3)(g) (page 140): 92(2)(m) (gifts as income) "shall not apply to any sum of money or any property
    received ... (g) by way of a transaction not regarded as transfer under section 70(1)(a), ...".
  - section 99(3)(ii) (page 144): property an individual converted into HUF property, after a partition: the income
    from it "as is received by the spouse of the individual on partition" is the individual's (99(1)(a)).
  - section 503(1) (page 475): after a finding of total partition, notices about the family's income are served on
    "the person, who was its last manager, or, if such person is dead, then on all adults who were members".
  - Finance Act, 2026 (egazette 271439): no amendment of sections 315, 73, 92 or 503; section 43 amends only
    70(1)(x) and section 45 only 99(2) (its "Amendment of section" headings checked; "315" does not occur in it).
Not confirmed, hedged on the page: (a) a family never assessed as an HUF: section 315 speaks of a family "hitherto
assessed as undivided"; the page does not say what happens then; (b) whether 70(1)(a) still applies to a partial
partition that 315(8) does not recognise: the Act's words do not tie 70(1)(a) to section 315; (c) a partition before
1 January 1979 (partial) or one far back in time: not worked through; (d) the share of several liability is worked out
on the values the user enters for what each member got, our reading of "portion of the joint family property"; (e) the
documents listed are the usual ones, not a list in the Act or Rules; no form for the claim was found in the Rules,
2026; (f) the old numbers 171, 47(i), 49(1), 2(42A), 56(2)(x), 64(2) and 283 are the site's usual mapping; the 1961
text was not re-read.
"""

VERIFIED = "2026-12-26"
SLUG = "huf-partition-checker"

ACT = ("Income-tax Act, 2025: section 315 (old 171), assessment after partition of an HUF, Gazette pages 347 to 349; "
       "section 70(1)(a), page 109; section 73(1) Table Sl. No. 1, pages 118 to 119; section 2(101), page 20; "
       "section 92(3)(g), page 140; section 99(3), page 144; section 503(1), page 475",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: amends section 70 only in 70(1)(x) (section 43) and section 99 only in 99(2) (section 45); "
      "sections 315, 73, 92 and 503 not amended",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

ASSETS = [
    ("land", "Land, a house or a flat", 24),
    ("gold", "Gold, silver or jewellery", 24),
    ("list", "Listed shares or equity fund units", 12),
    ("unl", "Unlisted shares", 24),
    ("oth", "Something else (bonds, a business, other property)", 24),
]
MEMBERS = [(c, "Member " + c) for c in "ABCDEF"]

CSS = (".hpc .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"
       ".hpc-s{padding-inline-start:20px;margin:10px 0}.hpc-s li{margin-block-end:4px}")


def tools(ui):
    fs, seg, sel, fld, date, opt = ui.fs, ui.seg, ui.sel, ui.fld, ui.date, ui.opt
    asset = (sel("at_{i}", "What is it?", [(i, t) for i, t, _ in ASSETS], pick="land")
             + sel("am_{i}", "Who gets it", MEMBERS, "Name each member by a letter and keep the key yourself", pick="A")
             + sel("as_{i}", "How the HUF got it", [
                 ("buy", "Bought or built by the HUF"),
                 ("anc", "Inherited (ancestral)"),
                 ("conv", "Put in by a member")],
                 "A member’s own property thrown into the common stock is section 99(3)", pick="buy")
             + date("ad_{i}", "Date the HUF got it", "For an inherited or converted asset: the date the last owner "
                    "bought it, if you know it (see the note below the result)")
             + fld("ac_{i}", "What it cost", "With stamp duty and registration. For an inherited or converted asset: "
                   "what the last owner who bought it paid")
             + fld("ai_{i}", "Improvements paid for", "Additions or alterations, not repairs")
             + fld("av_{i}", "Its value at the partition", "Used only to share out the family’s unpaid tax (section "
                   "315(9))"))
    form = ('<div class="hpc">'
            + fs("The partition",
                 seg("kind", "Total or partial?", [("total", "Total: the family ends and all property is shared"),
                                                   ("partial", "Partial: some members leave, or some property is shared")],
                     "Section 315(10)(b): partial as to the members, the property, or both")
                 + sel("how", "What was actually done", [
                     ("phys", "Physically divided: each got specific property"),
                     ("value", "Divided as it allows: sold, or one member paid the others"),
                     ("income", "Only the income is shared; property stays joint"),
                     ("status", "Declared separate, but nothing divided")],
                     "Section 315(10)(a): a division of property that can’t be split physically is “such division as the property admits of”", pick="phys")
                 + date("pdate", "Date of the partition", "The date in the partition deed or memorandum")
                 + seg("assessed", "Has the family been assessed to tax as an HUF?",
                       [("yes", "Yes: it has a PAN and files returns"), ("no", "No, never")])
                 + sel("claim", "Has the Assessing Officer recorded a finding of partition?", [
                     ("none", "Not yet: no claim made"),
                     ("pending", "Claimed: the inquiry is going on"),
                     ("found", "Yes: a finding has been recorded")],
                     "Section 315(2) and (3): the claim is made at the HUF’s assessment", pick="none"))
            + fs("The family’s tax",
                 fld("dues", "Tax, interest or penalty of the HUF still unpaid or to be assessed",
                     "For the years up to the partition, as far as you know. Leave blank if none"))
            + ui.rep("as", "What each member gets", asset, label="Asset", add="Add an asset", least=1, most=12,
                     note="One row for each asset shared out. Pick the member who gets it; a member can get several.")
            + opt("Planning to sell?",
                  date("sdate", "Date a member plans to sell", "To see whether each asset would be short-term or long-term"))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="family", also=["invest"], order=41,
        who=["inv", "home", "parent"],
        name="HUF partition checker",
        blurb="Splitting a Hindu undivided family? See whether the partition counts for income-tax, why no tax arises on "
              "the split, each member’s cost and who stays liable.",
        keywords=["huf partition", "partition of huf", "section 315", "section 171", "partial partition", "total partition",
                  "severance of status", "huf dissolution", "ancestral property partition", "partition deed tax",
                  "joint family partition capital gains", "47(i)", "70(1)(a)", "huf joint and several liability"],
        h1="HUF partition checker: is it recognised, and what does each member carry?",
        title="HUF partition checker: section 315, cost and liability",
        desc="Is an HUF partition recognised for income-tax (section 315, old 171)? No tax on the split, each member’s "
             "cost and holding date, liability and papers.",
        lede="When a Hindu undivided family splits up, the income-tax law treats it as still undivided until the "
             "Assessing Officer records a finding of partition, and it never recognises a partial partition made after "
             "1978. Say what was done and who got which asset to see whether the partition counts, why sharing out the "
             "assets is not taxed, each member’s cost and holding date for a later sale, and who stays liable for the "
             "family’s tax. This page works out no tax.",
        form=form,
        script="t/huf-partition.js",
        scripts=["t/cii.js", "t/prop-lib.js"],
        layout="stack",
        css=CSS,
        data=dict(assets=[dict(id=i, name=t, lt=m) for i, t, m in ASSETS]),
        example={"kind": "total", "how": "phys", "pdate": "2026-10-15", "assessed": "yes", "claim": "none",
                 "dues": "300000",
                 "at_1": "land", "am_1": "A", "as_1": "buy", "ad_1": "2008-05-10", "ac_1": "2500000", "ai_1": "500000",
                 "av_1": "9000000",
                 "at_2": "gold", "am_2": "B", "as_2": "anc", "ad_2": "1995-02-01", "ac_2": "200000", "av_2": "3000000",
                 "at_3": "list", "am_3": "B", "as_3": "buy", "ad_3": "2025-12-01", "ac_3": "1000000", "av_3": "1200000",
                 "sdate": "2027-03-10"},
        empty="Choose whether the partition is total or partial and what was done.",
        out_title="Your partition",
        related=["transfers-that-are-not-taxed", "huf-as-a-separate-taxpayer", "inherited-property"],
        next=[("inherited-gifted-asset-cost-finder", "Walk an inherited HUF asset back to the last owner who bought it"),
              ("is-this-transfer-taxable", "Gifting or swapping an asset instead? Is it taxed?", "en"),  # round-77 is-this-transfer-taxable
              ("huf-tax-calculator", "The HUF’s own tax for the year of the partition"),
              ("whose-income-is-it-clubbing-checker", "Property you put into the HUF: whose income after the partition?"),
              ("property-into-huf-clubbing-checker", "Your own property went in? Tax on each share", "en"),  # round-79 property-into-huf-clubbing-checker
              ("gift-tax-calculator", "Is a gift to or from the HUF taxed?"),
              ("capital-gain-type-finder", "Is a later sale short-term or long-term?")],
        assume="Information, not advice. For a Hindu undivided family and its members. It reads section 315 and the "
               "cost rules on your answers; nothing is checked against records, and no tax is worked out. Section 315 "
               "is about families already assessed as an HUF.",
        sections=[
            ("When a partition counts (section 315)", ui.steps([
                ("The family is treated as undivided until a finding", "A Hindu family assessed as undivided is deemed to "
                 "continue as an HUF, except where and as far as a finding of partition has been given (section 315(1), "
                 "old 171)."),
                ("A member claims it at the assessment", "When the HUF is being assessed, a member (or someone on the "
                 "family’s behalf) claims a partition. The Assessing Officer gives notice to all the members, inquires, "
                 "and records whether there was a total or partial partition and its date (section 315(2) and (3))."),
                ("The property must really be divided", "Where the property can be divided physically, it must be: "
                 "sharing only its income is not a partition. Where it can’t, it must be divided as far as it allows: a "
                 "mere severance of status is not a partition (section 315(10)(a))."),
                ("A partial partition after 1978 is never recognised", "If some members leave, or only some property is "
                 "divided, after 31 December 1978, the claim is not inquired into, any finding is null and void, and the "
                 "family goes on being assessed as if there were no partial partition (section 315(8))."),
            ])),
            ("Sharing out the assets is not taxed", ui.bullets([
                "Distributing capital assets on a total or partial partition of an HUF is not a transfer (section 70(1)(a), "
                "old 47(i)), so the family has no capital gain on it.",
                "What a member receives that way is not a gift taxed as income: section 92(3)(g) leaves out property "
                "received in a transaction section 70(1)(a) says is not a transfer.",
                "When the member later sells, the cost is what the previous owner paid, with improvements by the previous "
                "owner or the member (section 73(1), Table item 1, old 49(1)), and the family’s holding period counts as "
                "the member’s (section 2(101)(c)(B)(I), old 2(42A)).",
                "If the family itself inherited the asset, or a member put his own property into it, the previous owner is "
                "the last one who bought it (section 73(2)(a)). The "
                + ui.tool("inherited-gifted-asset-cost-finder", "inherited or gifted asset cost finder")
                + " walks that chain and applies the 1 April 2001 value.",
                "The general rule is on the " + ui.brk("transfers-that-are-not-taxed", "gifts, wills and HUF partitions")
                + " page.",
            ])),
            ("Who stays liable for the family’s tax", ui.bullets([
                "The family’s income up to the date of partition is assessed as if there were no partition, and each "
                "member or group of members is jointly and severally liable for the tax on it (section 315(4); 315(5) "
                "if the partition was after the end of the tax year).",
                "If the Assessing Officer finds after an assessment that the family had already partitioned, the tax is "
                "recovered from everyone who was a member before the partition, jointly and severally (section 315(6)); "
                "penalty, interest and fines too (315(7)).",
                "Each member’s several share is worked out by the portion of the family property allotted to that member "
                "(section 315(9)).",
                "After a partial partition that the Act does not recognise, the members and the family are jointly and "
                "severally liable for the family’s tax for any period, before or after it (section 315(8)(c)).",
                "After a finding of total partition, notices about the family’s income go to its last karta, or, if he "
                "has died, to all adult members (section 503(1)).",
            ])),
            ("Not settled in the Act’s words", ui.bullets([
                "<b>A family never assessed as an HUF.</b> Section 315 speaks of a family “hitherto assessed as "
                "undivided”. For a family that never filed as an HUF, the section does not in its words apply; ask a "
                "chartered accountant.",
                "<b>A partial partition and section 70(1)(a).</b> Section 70(1)(a) names a “total or partial partition” "
                "without referring to section 315, so sharing out property on a partial partition is read as not a "
                "transfer. But section 315(8) keeps the family assessed as if that partial partition had not happened, "
                "so the income from that property may still be assessed in the HUF’s hands. The page flags it.",
                "<b>Several liability.</b> The page shares unpaid tax by the values you enter for what each member got. "
                "The Act says “the portion of the joint family property allotted”; how that is valued is not spelt out.",
                "<b>Converted property.</b> If a member put his own property into the HUF (section 99(3)), income from "
                "the part his spouse gets on the partition is still his (section 99(3)(ii)): see the "
                + ui.tool("whose-income-is-it-clubbing-checker", "clubbing checker") + ".",
            ])),
            ("A worked example", "<p>An HUF of a father, A, and his son, B, totally partitions on 15 October 2026 by a "
             "registered deed. A takes a flat the HUF bought on 10 May 2008 for ₹25,00,000 and improved for ₹5,00,000; B "
             "takes ancestral gold whose last buyer paid ₹2,00,000 on 1 February 1995, and shares the HUF bought on "
             "1 December 2025 for ₹10,00,000. Each asset is physically divided, so a member can claim the partition at "
             "the HUF’s assessment for 2026-27. No capital gain arises on the split. A’s cost for the flat is ₹30,00,000, "
             "with his holding counted from 10 May 2008; B’s gold costs ₹2,00,000 (or its value on 1 April 2001, which the cost finder works out), and "
             "his shares count from 1 December 2025. The HUF still files for 1 April to 15 October 2026, and both are "
             "jointly and severally liable for that tax. Enter it to see it.</p>"),
            ("Papers to keep", ui.bullets([
                "The partition deed or memorandum, signed by all members, saying who got what and the date; registered "
                "and stamped where state law needs it for land or a house.",
                "The HUF’s PAN, its returns and assessment orders, and the notice and finding under section 315.",
                "For each asset: the HUF’s purchase deed or contract note, or the last buyer’s for an inherited asset, and "
                "bills for improvements.",
                "The record that moved each asset into the member’s name: mutation of land records, society share "
                "certificate, transmission letter and demat statement, locker or jewellery valuation.",
                "A valuation of each member’s share at the partition, which also shows the share of the family’s unpaid "
                "tax under section 315(9).",
                "For property a member put into the HUF: the declaration putting it into the common stock.",
            ])),
            ("Questions", ui.faq([
                ("Does the HUF pay capital gains tax when it shares out its property?", "No. A distribution of capital "
                 "assets on a total or partial partition of an HUF is not a transfer (section 70(1)(a)). Tax comes when "
                 "a member later sells."),
                ("Is a member taxed on what he receives on the partition?", "No. Section 92(3)(g) leaves property received "
                 "in a section 70(1)(a) transaction out of the gift rules."),
                ("We divided the rent but kept the house in the HUF’s name. Is that a partition?", "No. Where property can "
                 "be physically divided, a division of its income alone is not a partition (section 315(10)(a)(i))."),
                ("Can a son take his share and leave, and the HUF carry on?", "That is a partial partition. If it happens "
                 "after 31 December 1978 the Act does not recognise it: the HUF is assessed as before, and all of them are "
                 "jointly and severally liable for its tax (section 315(8))."),
                ("Is there a form for claiming a partition?", "We did not find one in the Income-tax Rules, 2026. Section "
                 "315(2) has the claim made at the time of the HUF’s assessment, and the Assessing Officer gives notice to "
                 "all members. Ask a chartered accountant how to raise it in your case."),
                ("Is my data sent anywhere?", "No. Everything runs in your browser; nothing is uploaded."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. Hindu law on partition, "
              "stamp duty and registration are outside this page; check a partition with a lawyer and a chartered "
              "accountant before you sign.",
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
