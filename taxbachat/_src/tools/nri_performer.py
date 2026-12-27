"""Foreign sportsperson, entertainer or team paid for an event in India (round 79, English only): the flat rate on the gross amount, the TDS,
and whether a return is needed. tds-rate-finder is for the payer and does not cover this. Script: static/t/nri-performer.js. Engine: the
"nr211" key and TB.tax.nr211 in static/tax.js. Tests: tests/nri_performer.json. CSS prefix: none.

Read on 27 December 2026:
  - Income-tax Act, 2025 (egazette 265620), section 211, pages 247 to 248: (1)(a) a sportsman "who is not a citizen of India and is a
    non-resident": participation, advertisement, articles on sport in India; (b) a non-resident sports association, "any amount guaranteed to
    be paid or payable"; (c) an entertainer, "his performance in India"; 20%, the rest at rates in force; (2) no expenditure or allowance;
    (3) no return if the income is only this and the tax deductible "has been deducted". Section 393(2) Table Sl. No. 1, page 405: 20%, by
    "Any person". Section 393(10), page 417: tax borne by the payer. Section 194(1) Table Sl. No. 1, page 217: winnings.
  - Finance Act, 2026 (egazette 271439), section 3(4)(b) Table and 3(7) Table: surcharge on section 211 tax and on the TDS.
Not settled or not sourced, hedged on the page: (a) travel and hotels paid by the organiser; (b) who is an "entertainer"; (c) treaty relief; (d) a
return when less TDS was cut under a treaty or certificate; (e) the TDS surcharge line on what one payer expects to pay in the year."""
from taxjs import F

VERIFIED = "2026-12-27"
SLUG = "nri-sportsperson-entertainer-tax"
ACT = ("Income-tax Act, 2025: section 211, sportspersons, sports associations and entertainers (Gazette pages 247 to 248); section 393(2) "
       "Table Sl. No. 1, the TDS (page 405); section 393(10), tax paid by the organiser (page 417)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 3, surcharge and cess on this tax and TDS", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")


def tools(ui):
    fld, seg = ui.fld, ui.seg
    rate = f"{F.special['nr211'] * 100:g}%"
    form = (
        ui.fs("Who is being paid",
              ui.sel("who", "The person or team", [("sport", "Sportsperson or athlete"), ("ent", "Entertainer: singer, actor, dancer, comedian..."),
                                                   ("assoc", "Sports association or team, not a company"), ("co", "Sports association or team that is a foreign company")],
                     pick="sport")
              + seg("nres", "Resident in India for tax this year?", [("no", "No"), ("yes", "Yes")], "A short visit usually leaves you non-resident", p="no")
              + seg("cit", "Indian citizen?", [("no", "No"), ("yes", "Yes")], "Not needed for an association or team", p="no"))
        + ui.rep("py", "Payments from India this tax year",
                 ui.sel("pyk_{i}", "What it is for", [
                     ("play", "Playing or performing in India"), ("ad", "Advertisement or endorsement"),
                     ("art", "Articles on a game or sport in India"), ("gua", "Amount guaranteed to a team for a game in India"),
                     ("win", "Winnings from a lottery, card game, horse race or betting"), ("oth", "Something else: coaching, commentary, royalties...")],
                     pick="play")
                 + fld("pya_{i}", "Amount before TDS", "In rupees, the full fee", "40,00,000"),
                 label="Payment", add="Add another payment", least=1, most=15)
        + ui.fs("TDS and expenses",
                seg("cut", "Was TDS deducted?", [("ns", "Not paid yet"), ("yes", "Yes"), ("no", "No")], p="ns")
                + fld("ptds", "TDS deducted", "From the payments above. Blank takes it as the full amount due", "8,32,000")
                + fld("pexp", "Your expenses for the event", "Travel, agent, crew. Shown to see if they count", "5,00,000"))
        + ui.opt("Other income and regime",
                 fld("oinc", "Other Indian income this year", "Taxed at slab rates, after its own expenses. Not for a team")
                 + seg("reg", "Regime", [("new", "New"), ("old", "Old")], p="new"), "Optional"))
    return [dict(
        slug=SLUG, group="nri", also=["money"], order=37, who=["nri"],
        name="Foreign artist or athlete: tax in India",
        title=f"Foreign artist or athlete in India: tax, FY {ui.TAX_YEAR}",
        desc=f"Paid for a match, show or advertisement in India as a foreign artist, athlete or team? See the {rate} tax for FY {ui.TAX_YEAR}, the "
             "TDS and if a return is needed.",
        blurb="A foreign artist, athlete or team paid for an event in India: the flat tax on the full fee, the TDS, and if a return is needed.",
        keywords=["non resident sportsman", "foreign artist tax india", "entertainer tds", "section 115bba", "section 194e", "section 211",
                  "foreign player fee tax", "international artist concert india tax", "cricketer ipl foreign player tax"],
        h1="Foreign sportsperson or entertainer: tax on an event in India",
        lede=f"A foreign athlete, performer or team paid for an event in India is taxed at a flat {rate} of the full fee, plus cess and any surcharge. "
             "Expenses do not count. If that is the only Indian income and the full TDS was cut, no return is needed.",
        form=form, script="t/nri-performer.js",
        example={"who": "sport", "nres": "no", "cit": "no", "pyk_1": "play", "pya_1": "4000000", "cut": "yes", "ptds": "832000", "pexp": "500000"},
        empty="Enter at least one payment from India.",
        out_title="Tax in India, and the return",
        next=[("dtaa-benefit-checker", "Does a tax treaty change this?"),
              ("nri-treaty-paper-pack", "Papers the payer wants for treaty relief", "en"),
              ("residential-status-calculator", "Check whether you are non-resident"),
              ("tds-rate-finder", "Paying someone else for the event? TDS rates")],
        assume=f"For tax year {ui.TAX_YEAR}, before any tax treaty. Other income of a non-resident is taxed at slab rates with no rebate. For a team, "
               "only the guaranteed amounts are worked out.",
        sections=[
            ("What the flat rate covers", ui.table(["Who", "Income at the flat rate"], [
                ["Sportsperson or athlete, not an Indian citizen and non-resident", "Playing in India, advertisements, and articles on a game or sport in India"],
                ["Entertainer, not an Indian citizen and non-resident", "Performing in India"],
                ["Non-resident sports association or institution", "Amounts guaranteed to it for a game or sport played in India"],
            ]) + f"<p>The rate is {rate} under section 211 of the 2025 Act (old section 115BBA). Anything else you earn in India is taxed under the normal rules. "
             "For an entertainer, that includes advertisements: the Act lists them only for sportspersons.</p>"),
            ("A worked example", "<p>A foreign tennis player gets ₹40,00,000 to play in India and spends ₹5,00,000 on travel and a coach.</p>"
             + ui.table(["Step", "Amount"], [
                 ["Taxed amount. The ₹5,00,000 does not count", "₹40,00,000"],
                 [f"Tax at {rate}", "₹8,00,000"],
                 ["With cess", "₹8,32,000"],
                 ["In hand after TDS", "₹31,68,000"]])
             + "<p>If the organiser deducts the full ₹8,32,000 and the player has no other Indian income, no return is needed.</p>"),
            ("When you do need a return", ui.bullets([
                "You have other income in India, such as a coaching fee or rent.",
                "The organiser deducted no TDS, or too little.",
                "You want a refund. The rule only says a return is not necessary, so you can still file one.",
            ])),
            ("If you are the organiser", ui.bullets([
                "Anyone who pays must deduct this TDS, and the Act sets no minimum amount for it.",
                "It is on the full fee, with cess, and with surcharge once the year’s payments are large enough.",
                "If you agreed to pay the tax yourself, the fee is first increased so that the agreed amount is left after TDS (section 393(10), old 195A). "
                "Enter that increased fee here.",
            ])),
            ("What to check", ui.bullets([
                "<b>Your country’s tax treaty.</b> Many treaties let India tax artists and athletes where they perform, but terms differ. Read the "
                "article for artistes and sportspersons before you rely on relief.",
                "<b>Flights and hotels paid by the organiser.</b> The Act does not say here whether they are part of your fee. Ask before the payment is made.",
                "<b>Who is an entertainer.</b> The Act does not define it. Crew, technicians and speakers may fall under other rules.",
            ])),
            ("Questions", ui.faq([
                ("I am an Indian citizen living abroad. Does the flat rate apply?", "No. For a person, it is only for someone who is not an Indian citizen. "
                 "Your fee is taxed under the normal rules, where expenses can count."),
                ("Can I claim my agent’s commission?", "Not against this income. No expense or allowance is allowed under any provision of the Act."),
                ("Will I get tax credit at home?", "That depends on your own country’s rules. Ask the organiser for the TDS certificate and keep it."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department.",
        sources=[ACT, FA], verified=VERIFIED,
    )]
