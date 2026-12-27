"""Convertibles turned into shares: is the conversion taxed, what each new share cost and from when it is held (round 78, English only). The
transfer checker answers the first part for one total cost; this page adds part conversion, cost per share for each lot, the long-term date and
a sale preview. Script: static/t/convertible-cost.js. Tests: tests/convertible_cost.json. CSS prefix: cv-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - 70(1)(z) (page 111, old 47(x)): "conversion of bonds or debentures, debenture-stock or deposit certificates in any form, of a company into
    shares or debentures of that company"; (zb) (page 111, old 47(xb)): "conversion of preference shares of a company into equity shares of that
    company"; (za): bonds of section 209(1) Table Sl. No. 1 into shares or debentures "of any company".
  - 73(1) Table Sl. No. 3 (page 119, old 49(2A)): "That part of the cost of debenture ... in relation to which such asset is acquired"; Sl. No. 9
    (page 120, old 49(2AE)): the same for preference shares.
  - 2(101)(c)(B)(VIII) (page 21): the time the preference shares were held is included. Debentures are not named there; rule 6(2) Table Sl. No. 1
    of the Income-tax Rules, 2026 (under 2(101)(c)(D), old rule 8AA) includes the time the bond or debenture was held.
  - 2(101)(a), (b) (page 20): 24 months, or 12 for a listed security.
  - 76(2)(b) (page 123): unlisted debentures are always short-term.
  Finance Act, 2026: section 73 not amended; 70 only in 70(1)(x).
Not confirmed, hedged on the page: the cost of shares got in a conversion that is taxed; unpaid interest turned into shares; cash paid for
fractions; the 31 January 2018 price for shares allotted later."""
import config as C

SLUG = "convertible-to-shares-cost-calculator"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 70(1)(z), (za) and (zb), conversions (Gazette page 111); section 73(1) Table Sl. No. 3 and 9, cost (pages "
       "119 to 120); section 2(101), holding period (pages 20 to 21); section 76, unlisted debentures (page 123)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026, rule 6(2) Table Sl. No. 1: holding period of shares got on converting debentures (Notification No. 22/2026)",
         "https://www.incometaxindia.gov.in/w/notification-no.-22/2026-f.-no.-370142/41/2025-tpl-/-g.s.r.-198-e-")

CSS = ".cv-k[hidden]{display:none!important}"
YN = [("yes", "Yes"), ("no", "No")]


def tools(ui):
    fs, seg, fld = ui.fs, ui.seg, ui.fld

    def k(keys, html):
        return f'<div class="cv-k" data-k="{keys}">{html}</div>'

    lot = (ui.date("bd_{i}", "Bought or allotted on", "The day you first got them")
           + fld("qn_{i}", "How many", "Debentures, bonds or preference shares", "100", dec=True)
           + fld("am_{i}", "What you paid for them", "₹, for the whole lot", "1,00,000", dec=True))
    form = (fs("The conversion",
               seg("inst", "What did you hold?", [("deb", "Debentures or bonds"), ("pref", "Preference shares")])
               + k("deb", seg("got", "What did they turn into?", [("eq", "Equity shares"), ("pf", "Preference shares"), ("db", "Other debentures")]))
               + seg("same", "Are the new ones of the same company?", YN)
               + ui.date("ad", "Date of conversion", "The allotment date of the new shares")
               + fld("sh", "New shares you got, in all", "For all the lots below together", "500", dec=True)
               + fld("pct", "Part of each one that was converted, %", "100 if nothing was left or paid back in cash", "100", dec=True, val="100")
               + seg("lst", "Are the new ones listed in India?", YN))
            + k("taxed", fs("Value on the conversion date", fld("fv", "Value of one new share that day", "₹", "250", dec=True)
                            + seg("ols", "Were the old ones listed in India?", YN)))
            + ui.rep("lot", "What you held before", lot, label="Lot", add="Add another lot", most=30, note="Bought on different days? One lot for each day.")
            + ui.opt("Thinking of selling?", fld("sp", "Sale price a share", "₹", "290", dec=True)
                     + ui.date("sd", "Sale date", "Leave blank for today")))
    return [dict(
        slug=SLUG, group="invest", order=41, who=["inv"],
        name="Convertible to shares cost calculator",
        title=f"Debentures converted to shares: cost and date, FY {C.TAX_YEAR}",
        blurb="Did your debentures, bonds or preference shares turn into shares? See whether it is taxed, the cost of each new share and when it turns long-term.",
        keywords=["conversion of debentures into shares tax", "ccd conversion capital gains", "ccps conversion tax", "convertible preference shares to equity",
                  "cost of acquisition after conversion", "holding period of converted shares", "section 47(x)", "section 47(xb)", "49(2A)", "rule 8AA",
                  "section 70(1)(z)", "partly convertible debentures", "optionally convertible debentures"],
        h1="Convertible to shares cost calculator",
        desc=f"Debentures or preference shares converted into equity in FY {C.TAX_YEAR}? See if it is taxed, the cost of each share and when it is long-term.",
        lede="Turning a company’s debentures or preference shares into its shares is usually not a sale. Your old cost moves to the new shares, and "
             "the time you already held counts. Enter what you held and what you got. Nothing leaves your browser.",
        form=form, scripts=["t/eq-common.js"], script="t/convertible-cost.js", css=CSS, layout="stack",
        example={"inst": "deb", "got": "eq", "same": "yes", "ad": "2026-08-20", "sh": "500", "pct": "100", "lst": "yes",
                 "bd_1": "2024-06-10", "qn_1": "100", "am_1": "100000", "sp": "290", "sd": "2026-12-28"},
        empty="Enter the conversion date, the shares you got and what you held before.",
        out_title="Your new shares",
        next=[("share-capital-gains-calculator", "Selling the shares? Work out the tax"),
              ("mutual-fund-merger-cost-calculator", "Mutual fund scheme or plan merged?", "en"),
              ("is-this-transfer-taxable", "Check another kind of transfer", "en"),
              ("corporate-action-cost-calculator", "Bonus, rights or demerger shares")],
        related=["long-term-holding-periods"],
        assume="For securities held as an investment, not as stock of a business. Bonds in foreign currency sold to non-residents have their own rule. "
               "The sale preview shows the gain and its type, not the tax.",
        sections=[
            ("The rule for each conversion", ui.table(
                ["What you held", "What it became", "Taxed that day?", "Time held"],
                [["Debentures or bonds", "Shares or debentures of the same company", "No (section 70(1)(z), old 47(x))", "Counts from the day you got the debentures"],
                 ["Preference shares", "Equity shares of the same company", "No (section 70(1)(zb), old 47(xb))", "Counts from the day you got the preference shares"],
                 ["Either", "Shares of another company", "Usually yes: it is an exchange", "Starts afresh"],
                 ["Debentures paid back in cash", "Money", "Yes, on that part", "Not needed"]])),
            ("Cost and holding period", "<p>The new shares cost the part of the old cost that they replaced (section 73(1), Table Sl. No. 3 and 9, old 49(2A) and 49(2AE)). "
             "If 60% of each debenture was converted, 60% of what you paid moves to the shares and the rest stays with what is left.</p>"
             "<p>For preference shares the earlier holding is added by section 2(101)(c) itself. For bonds and debentures it is added by rule 6(2) of the "
             "Income-tax Rules, 2026 (old rule 8AA). Listed shares are then long-term after 12 months and unlisted shares after 24.</p>"),
            ("A worked example", "<p>Farah paid ₹1,00,000 for 100 convertible debentures on 10 June 2024. On 20 August 2026 they became 500 listed equity shares of the same "
             "company. Nothing is taxed that day. Each share costs her ₹200, whatever the market price was, and is held from 10 June 2024. If she sells "
             "all 500 at ₹290 in December 2026, her gain is ₹45,000 and it is long-term, though she has had the shares for only four months.</p>"),
            ("Common mistakes", ui.bullets([
                "Using the market price, or the conversion price in the offer papers, as the cost. It is what you paid for the old ones.",
                "Counting the holding period from the allotment of the shares, as you would for bonus shares.",
                "Leaving out interest. Interest paid or due on debentures up to the conversion is income, even if it was settled in shares.",
                "Moving the whole cost to the shares when part of each debenture was paid back in cash.",
            ])),
            ("Questions", ui.faq([
                ("I got cash for a fraction of a share. What then?", "The Act has no separate line for it. It is often treated as a small sale of that fraction. Check with a chartered accountant "
                 "if the amount matters."),
                ("Do warrants or stock options work the same way?", "No. This page covers bonds, debentures and preference shares only. A warrant or an option has its own cost and date rules."),
                ("Do I report the conversion in my return?", "There is no gain to report when it is not taxed. The shares may still belong in the parts of the return that list unlisted shares or assets, if those apply to you."),
                ("My broker’s statement shows a nil cost. Is that right?", "Not for a conversion. Statements often lose the cost when a security changes its code. Keep the allotment letter and use the cost worked out here."),
                ("Is anything I type sent anywhere?", "No. The working runs in your browser. Start again clears what you typed."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
