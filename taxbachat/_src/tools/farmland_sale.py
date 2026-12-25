"""Farmland sale checker: is agricultural land a capital asset (taxed on sale) or rural agricultural land (not a capital
asset)? A checker: it computes no tax. Rule: Income-tax Act, 2025, section 2(22)(iii) (the old 2(14)(iii)) and clause (C)
of its Explanation, Gazette pages 5 to 6 (local copy of the Act checked 2026-12-25; not changed by the Finance Act 2026).
Script: static/t/farmland-sale.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-25"
ACT = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"


def tools(ui):
    fld, seg = ui.fld, ui.seg
    town = (fld("pop_{i}", "Population of the municipality or cantonment board",
                "From the last census published before the tax year began. Type 45000, 2.5 lakh or 12 lakh", "45,000", dec=True)
            + fld("dist_{i}", "Distance from its limits, km",
                  "As the crow flies, from the town’s boundary to the land. Leave blank for the town the land is inside", "5", dec=True))
    form = (
        ui.fs("Where the land is",
              seg("inside", "Is the land inside the limits of a municipality or cantonment board?",
                  [("no", "No, outside"), ("yes", "Yes, inside")],
                  "A municipality includes a municipal corporation, notified area committee, town area committee or town committee"))
        + ui.rep("town", "Towns near the land", town, label="Town", add="Add another town", least=1, most=8,
                 note="If the land is inside a town, enter that town first. Then add every municipality and cantonment board "
                      "within 8 km of the land: any one of them can make it a capital asset.")
    )
    srcs = [("Income-tax Act, 2025, section 2(22)(iii) (the old 2(14)(iii)): agricultural land that is not a capital asset, the "
             "population and distance Table, and clause (C) of the Explanation on population (Gazette pages 5 to 6)", ACT)]
    return [dict(
        slug="farmland-sale-checker",
        group="invest", order=38,
        who=["farmer", "inv"],
        name="Is my farmland sale taxed?",
        blurb="Enter the nearby towns’ populations and distances. See if your agricultural land is a capital asset, why, and what to do next.",
        keywords=["agricultural land sale", "farmland sale tax", "rural agricultural land", "urban agricultural land",
                  "is agricultural land a capital asset", "2(14)(iii)", "2(22)", "8 km rule", "municipality distance",
                  "land outside municipal limits", "khet bechne par tax", "krishi bhumi"],
        h1="Is my farmland sale taxed?",
        lede="Agricultural land far enough from towns is not a capital asset, so its sale is not taxed as a capital gain. "
             "Say whether the land is inside a town, then enter the population of each nearby town and how far the land is "
             "from its limits. You see whether the land is a capital asset, the rule behind the answer, and where to go next. "
             "This page works out no tax itself.",
        form=form,
        script="t/farmland-sale.js",
        example={"inside": "no", "pop_1": "45000", "dist_1": "5"},
        empty="Enter the population of the nearest town and the distance from its limits.",
        out_title="Capital asset or not",
        related=["rural-agricultural-land"],
        assume="Agricultural land in India. A town means a municipality (by whatever name) or a cantonment board. Population is the "
               "figure you enter, from the last census published before the tax year began. Distances are as the crow flies from the "
               "town’s limits; land exactly at the band’s distance counts as within it. Whether the land is agricultural land at all "
               "is not checked: your land records and the Act decide that.",
        sections=[
            ("The rule", ui.bullets([
                "Agricultural land in India is not a capital asset, so its sale is not taxed as a capital gain, unless one of the two tests below catches it "
                "(section 2(22)(iii) of the 2025 Act, the old 2(14)(iii)).",
                "Inside a town: land inside a municipality or cantonment board with a population of 10,000 or more is a capital asset.",
                "Near a town: land within the distance below, measured as the crow flies from the town’s limits, is a capital asset.",
                "Population is from the last census whose figures were published before the first day of the tax year.",
            ]) + ui.table(["Population of the town", "Capital asset if the land is within"],
                          [["More than 10,000 and up to 1 lakh", "2 km"],
                           ["More than 1 lakh and up to 10 lakh", "6 km"],
                           ["More than 10 lakh", "8 km"]])),
            ("A worked example", "<p>Land 5 km from the limits of a town of 45,000 people and 7 km from a city of 12 lakh. "
             "The town’s band is 2 km, so the town alone does not catch it. The city’s band is 8 km and 7 km is within it, "
             "so the land is a capital asset and the gain on its sale is taxed.</p>"),
            ("Questions", ui.faq([
                ("What if the land is exactly 2 km away from a town of 50,000?",
                 "The Act says within a distance “not being more than” 2 km, so land exactly 2 km away is within it, and is a capital asset."),
                ("What about a town of exactly 10,000 people?",
                 "Land inside it is a capital asset, since the Act says “not less than ten thousand”. Land outside it is not caught by it, "
                 "since the distance bands start at more than 10,000."),
                ("Does it matter that the land is still farmed?",
                 "Not for this test. Land inside or near a town is a capital asset even if it is farmed. If you or your parents farmed it for 2 years, "
                 "buying other farmland can save the tax: see " + ui.brk("section-54b-agricultural-land") + "."),
                ("Is my data sent anywhere?", "No. What you type stays in your browser; nothing is uploaded."),
            ])),
            ("Related", "<p>" + ui.brk("rural-agricultural-land") + " · "
             + ui.tool("property-capital-gains-calculator", "Property capital gains calculator") + " · "
             + ui.tool("capital-gain-type-finder", "Is my gain short-term or long-term?") + "</p>"),
        ],
        sources=srcs,
        verified=VERIFIED,
    )]
