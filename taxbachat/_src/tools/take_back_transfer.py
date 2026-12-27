"""Take-back transfer checker (round 79, B30): money or property moved to a trust or a relative when the giver can take it,
or its income, back; and income handed over without the asset. Who is taxed and from when. English only.
whose-income-is-it-clubbing-checker has one tick box for each; this page tests the clauses, the lifetime exception and
the date the power arises. Script: static/t/take-back-transfer.js. Tests: tests/take_back_transfer.json.

Read in the Gazette text of the Income-tax Act, 2025 (21 August 2025), page 143: sections 96, 97 and 98; section 99 (pages
143 to 145) and 100 (page 145). The Finance Act, 2026 has no amendment of 96 to 98 (only 99(2), its section 45). Not confirmed,
hedged on the page: how a year is split when the power arises part-way; several beneficiaries; a power held by
someone else; a loan; the tax on the trust itself."""
import config as C

VERIFIED = "2026-12-27"
SLUG = "family-trust-or-take-back-transfer-checker"
Y0 = int(C.TAX_YEAR[:4])

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): sections 96, 97 and 98, income without the asset and revocable "
       "transfers, Gazette page 143; section 100, who can be asked to pay, page 145",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

YN = [("no", "No"), ("yes", "Yes"), ("unsure", "Not sure")]


def tools(ui):
    fld, sel, seg, date = ui.fld, ui.sel, ui.seg, ui.date
    tool = ui.tool
    form = (
        ui.fs("What you did",
              seg("kind", "Who has it now", [("trust", "A trust"), ("person", "A relative or someone else")])
              + sel("gave", "What you handed over", [("asset", "The money or property itself"),
                                                     ("income", "Only its income: the asset is still mine")],
                    "Giving away the rent on a flat you still own is only the income", pick="asset")
              + sel("rec", "Who benefits from it", [("other", "An adult child, parent, brother, sister or anyone else"),
                                                    ("spouse", "My wife or husband"), ("sonwife", "My son’s wife"),
                                                    ("minor", "My child under 18")], pick="other")
              + date("tdate", "Date you handed it over", "Optional"))
        + ui.fs("What the deed or arrangement says",
                seg("c_asset", "Can the asset, or part of it, come back to you?", YN, "Directly or through someone else", pick=2)
                + seg("c_inc", "Can the income, or part of it, come back to you?", YN, "Directly or through someone else", pick=2)
                + seg("c_pow", "Can you take back control of the asset or income?", YN,
                      "For example, by cancelling the trust", pick=2))
        + ui.fs("If you said yes to any of these",
                sel("life", "When can it be used?", [
                    ("any", "At any time, or after a fixed period"),
                    ("death", "Only after the person who benefits has died")],
                    "For a trust, the beneficiary. Otherwise, the person who received it", pick="any")
                + seg("ben", "Do you get any benefit from the income?", YN, "Direct or indirect", pick=2)
                + date("pdate", "Date the power to take it back arose", "Only if that person has already died"))
        + ui.fs("The income this tax year",
                fld("inc", "Income it earned", "Taxed at slab rates: interest, dividends, rent after its deductions", "3,00,000")
                + fld("aft", "Part earned from the date the power arose", "Only if that date falls in this tax year")
                + fld("g_inc", "Your own taxable income", "Without the income above", "20,00,000")
                + seg("g_reg", "Your regime", [("new", "New"), ("old", "Old")], p="regime")))
    return [dict(
        slug=SLUG, group="family", order=26, who=["highearner", "inv", "parent"],
        name="Family trust or take-back transfer checker",
        title=f"Revocable trust or transfer: who is taxed, FY {C.TAX_YEAR}",
        desc="Moved money to a family trust or relative but can take it back? Answer the clauses to see whether you are still taxed on "
             "the income, and from when.",
        blurb="Moved money to a trust or relative but can take it back? See if the income is still taxed as yours, and from when.",
        keywords=["revocable transfer", "revocable trust", "family trust tax", "section 97", "section 96", "section 61", "section 60",
                  "transfer of income without asset", "private trust", "take back gift"],
        h1="Family trust or take-back transfer checker",
        lede="If you put money or property in a trust or a relative’s name but can take it back, its income can still be taxed as yours. "
             "Answer from the deed to see who is taxed and from when. Nothing leaves your browser.",
        form=form, script="t/take-back-transfer.js", scripts=["t/cii.js", "t/prop-lib.js"],
        data=dict(year=C.TAX_YEAR, start=f"{Y0}-04-01", end=f"{Y0 + 1}-03-31"),
        example={"kind": "trust", "gave": "asset", "rec": "other", "tdate": "2024-06-10", "c_asset": "no", "c_inc": "no", "c_pow": "yes",
                 "life": "any", "ben": "no", "inc": "300000", "g_inc": "2000000", "g_reg": "new"},
        empty="Choose what the deed says, or enter the income it earned.",
        out_title="Who is taxed",
        assume=f"Information, not advice. Tax year {C.TAX_YEAR}, resident under 60. The extra tax is your tax with this income less your tax "
               "without it. It reads only your answers, not the deed, and does not work out a trust’s own tax.",
        related=["avoid-clubbing-with-your-spouse", "transfers-that-are-not-taxed"],
        next=[("whose-income-is-it-clubbing-checker", "Gave it to your spouse or son’s wife? Clubbing checker", "en"),
              ("property-into-huf-clubbing-checker", "Put property into your HUF? Who is taxed", "en"),
              ("is-this-transfer-taxable", "Is moving the asset itself taxed?", "en"),
              ("gift-tax-calculator", "Does the receiver pay tax on the gift?")],
        sections=[
            ("How it decides", ui.steps([
                ("Did you keep the asset?", "If only the income was handed over, it is still yours. This holds whether or not you can take it "
                 "back, and whenever you did it (section 96)."),
                ("Can any of it come back?", "A transfer counts as revocable if it has “any provision for the direct or indirect re-transfer” of "
                 "the whole or any part of the income or assets to you, or gives you “a right to re-assume power” over them (section 98(b)). "
                 "One such clause is enough."),
                ("Does the lifetime exception apply?", "The income is not yours for now if the transfer can’t be revoked while the "
                 "beneficiary, or the person who received it, is alive, and you get no direct or indirect benefit from the income. Both "
                 "conditions are needed (section 97(2))."),
                ("Has the power arisen?", "Even then, the income becomes yours “as and when the power to revoke such transfer arises” "
                 "(section 97(3))."),
            ])),
            ("Who is taxed, and from when", ui.table(["Your case", "Taxed on the income", "From when"], [
                ["Only the income was given", "You", "From the start"],
                ["You can take it back at any time, or after some years", "You", "From the date you handed it over"],
                ["You can take it back only after the person dies, and you get no benefit", "Not you, for now", "You, once the power arises"],
                ["The same, but you do benefit", "You", "From the date you handed it over"],
                ["Nothing can come back", "Not you under this rule", "Check the spouse, son’s wife and minor child rules"]])),
            ("A worked example", "<p>Meera puts bonds in a trust for her adult son. The deed lets her cancel the trust whenever she likes. The bonds earn "
             "₹3,00,000 this year and her own income is ₹20,00,000 in the new regime. She has never used the power, but having it is enough: "
             "the ₹3,00,000 is hers. At her 25% rate plus cess, that is ₹78,000 more tax.</p>"),
            ("What is not settled", ui.bullets([
                "<b>The year the power arises.</b> The Act does not say how to split that year. This page counts the income from that date, if you "
                "enter it, and otherwise the whole year’s.",
                "<b>Several beneficiaries.</b> The Act speaks of “the lifetime of the beneficiary”. A deed with more than one needs advice.",
                "<b>A power held by someone else.</b> A trustee or relative who can hand it back to you may be an indirect route. Answer yes if so.",
                "<b>A loan.</b> A real loan has to be repaid, but it is not usually treated as this kind of transfer. This page does not cover loans.",
            ])),
            ("Questions", ui.faq([
                ("I have never used my power to take it back. Does that matter?", "No. The test is what the arrangement allows, not what you have done."),
                ("Does a clause for only part of the money count?", "Yes, the transfer is treated as revocable. The definition covers “the whole or any part”. "
                 "Whether only that part’s income should then be yours is worth asking a chartered accountant."),
                ("Must it be a written trust deed?", "No. “Transfer” includes any settlement, trust, covenant, agreement or arrangement (section 98(a))."),
                ("Can the trust or relative be asked to pay?", "Yes. Whoever holds the asset can be sent a demand for the part of your tax that comes from "
                 "this income (section 100)."),
                ("If the income is not mine, who pays?", "The person or trust that receives it, under their own rules. Trusts have separate rules, "
                 "which this page does not work out."),
                ("What about a gift to my wife that I can’t take back?", "This rule does not catch it, but the clubbing rule does. Use the "
                 + tool("whose-income-is-it-clubbing-checker", "clubbing checker") + "."),
            ])),
        ],
        sources=[ACT], verified=VERIFIED,
    )]
