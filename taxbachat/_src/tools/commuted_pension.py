"""Commuted pension calculator (round 73, English only): the tax-free part of a commuted pension lump sum under section
19(1) Table Sl. No. 7, 8 and 9 of the Income-tax Act, 2025 (old 10(10A)), the taxable rest and the extra tax on it
through TB.tax.compute. Script: static/t/commuted-pension.js (TB.calc[SLUG]). Tests: tests/commuted_pension.json.

Read on 2026-12-27 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 16(b) (page 37): "salary" includes "(b) any annuity or pension".
  - section 19(1) (page 41): "The income chargeable under the head "Salaries" shall be computed after making the
    deductions in respect of sums of the nature mentioned in column B of the following Table, not exceeding the amount
    as mentioned in column C thereof".
  - Table Sl. No. 7 (page 42): "Payment in commutation of pension received— (a) under the Civil Pensions (Commutation)
    Rules of the Central Government; or (b) under any similar scheme applicable to–– (i) the members of the civil
    services of the Union or holders of posts connected with defence or of civil posts under the Union, [such members
    or holders not covered under (a)]; (ii) the members of the all-India services; (iii) the members of the defence
    services; (iv) the members of the civil services of a State, or the holders of civil posts under a State; or (v) the
    employees of a local authority or a corporation established by a Central Act or State Act or Provincial Act."
    Column C: "Entire amount."
  - Sl. No. 8 (pages 42 and 43): "Payment in commutation of pension is received under any scheme from any other
    employer." Column C: "The commuted value shall be determined having regard to the age of the recipient, the state
    of his health, the rate of interest and officially recognised tables of mortality, and— (a) where the employee has
    received gratuity, the commuted value of one-third of the pension, which he is normally entitled to receive; and
    (b) in any other case, the commuted value of one-half of such pension."
  - Sl. No. 9 (page 43): "Payment in commutation of pension received from a fund as specified in Schedule VII (Table:
    Sl. No. 3)." Column C: "Entire amount."
  - Schedule VII Sl. No. 3 (page 532): "Any fund, by whatever name called, set up by the Life Insurance Corporation of
    India on or after the 1st August, 1996 or any other insurer under a pension scheme", where the scheme is approved
    by the Controller of Insurance or the IRDA.
  - section 202(2)(a)(iv) (page 227): the new regime leaves out only "section 19(1) (Table: Sl. No. 1)", so Sl. No. 7
    to 9 apply in both regimes.
  Finance Act, 2026 (egazette 271439, fa26/fact.html): no amendment of section 19 or of Schedule VII Sl. No. 3 found
  (it inserts Schedule VII Sl. No. 49 only).
Our readings, hedged on the page: (a) the commuted value of the whole pension is taken as the lump sum divided by the
share commuted (the same commutation factor), so the tax-free part is that value times a third or a half; (b) the
lump sum is taxed in the year received, as salary, at slab rates on the income typed; (c) relief under section 157
(old 89) is on the retirement lump sum relief page, not here.
"""

import config as C

SLUG = "commuted-pension-calculator"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 19(1) Table Sl. No. 7, 8 and 9, commuted pension (Gazette pages 41 to 43); "
       "section 16(b), pension is salary (page 37); Schedule VII Sl. No. 3, insurers' pension funds (page 532); "
       "section 202(2)(a)(iv), new regime (page 227)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: no amendment of section 19 found",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".cpn .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"


def tools(ui):
    fs, seg, fld = ui.fs, ui.seg, ui.fld
    form = ('<div class="cpn">'
            + fs("The commuted pension",
                 seg("who", "Who pays the pension?", [("govt", "Government, defence, a local authority or a statutory corporation"),
                                                      ("other", "Any other employer"),
                                                      ("fund", "An insurer's approved pension fund")])
                 + seg("grat", "Did you also receive gratuity from this employer?", [("yes", "Yes"), ("no", "No")],
                       "Needed only for any other employer")
                 + fld("lump", "Lump sum received for commuting", "The commuted value paid to you in 2026-27", "12,00,000")
                 + fld("pct", "Share of the pension you commuted, %", "From the commutation order, for example 40", "40", dec=True))
            + fs("Your other income, 2026-27",
                 fld("inc", "Total income without the lump sum", "Pension and other income, after the standard deduction and "
                     "deductions", "9,00,000")
                 + seg("rg", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("age", "Your age on 31 March 2027", "", "60", p="age"))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="salary", order=45, who=["senior", "govt", "salaried"],
        name="Commuted pension calculator",
        blurb="The tax-free part of a commuted pension under section 19 (old 10(10A)), for government, other employers "
              "or an insurer's fund, the taxable rest and the tax on it.",
        keywords=["commuted pension", "commutation of pension tax", "10(10a)", "section 19 commuted pension",
                  "pension commutation exemption", "one third pension commutation", "commuted pension taxable"],
        h1="Commuted pension calculator: the tax-free part and the tax",
        title=f"Commuted pension tax calculator, section 19 (old 10(10A)), FY {C.TAX_YEAR}",
        desc=f"Commuted pension calculator for FY {C.TAX_YEAR}: the tax-free part under section 19 (old 10(10A)), "
             "the taxable rest and the tax it adds.",
        lede="Commuting part of your pension pays you a lump sum now. For government pensioners it is all tax-free; "
             "from any other employer, a third or a half of the commuted value of your full pension is. Enter the lump "
             "sum and the share you commuted to see the split and the tax.",
        form=form,
        script="t/commuted-pension.js",
        css=CSS,
        layout="stack",
        example={"who": "other", "grat": "yes", "lump": "1200000", "pct": "40", "inc": "900000", "rg": "new", "age": "60"},
        empty="Enter the lump sum and the share of pension you commuted to see the tax-free part.",
        out_title="Your commuted pension",
        next=[("retirement-path", "Retiring soon: what you will get and what to do", "en"),  # round-90
              ("retirement-lumpsum-relief-calculator", "Taxable part? Relief on commuted pension under section 157", "en"),
              ("superannuation-payout-checker", "Superannuation fund payout: tax-free or taxed?", "en"),
              ("gratuity-calculator", "Gratuity calculator: the tax-free part"),
              ("central-pension-da-calculator", "Your monthly pension with the current DR", "en"),  # round-86 central-pension-da-calculator
              # ---- BEGIN round-75 death-benefits-to-family-tax-sorter
              ("death-benefits-to-family-tax-sorter", "Paid to the family after a death? Sort what is taxed", "en")],
              # ---- END round-75 death-benefits-to-family-tax-sorter
        related=["commuted-pension", "gratuity", "standard-deduction"],
        assume=f"Information, not advice. Tax year {C.TAX_YEAR}. The tax-free part follows section 19(1) Table Sl. No. 7 "
               "to 9 of the Income-tax Act, 2025, in both regimes. For any other employer, the commuted value of the full "
               "pension is taken as the lump sum divided by the share commuted. Tax is from this site's slab data, with "
               "cess, on the income you type.",
        sections=[
            ("How much is tax-free", ui.table(["Who pays", "Tax-free", "Where in the Act"], [
                ["Central or State Government, defence services, all-India services, a local authority, or a corporation "
                 "set up by a Central, State or Provincial Act", "All of it", "Section 19(1) Table Sl. No. 7"],
                ["Any other employer, and you also received gratuity", "The commuted value of one third of the full pension",
                 "Sl. No. 8(a)"],
                ["Any other employer, no gratuity", "The commuted value of one half of the full pension", "Sl. No. 8(b)"],
                ["A pension fund of LIC (set up on or after 1 August 1996) or another insurer, under an approved scheme",
                 "All of it", "Sl. No. 9, with Schedule VII Sl. No. 3"],
            ]) + "<p>The old Act's section 10(10A) is now section 19(1) of the Income-tax Act, 2025. The deduction is "
               "allowed in both regimes: section 202(2) leaves out only Sl. No. 1 of the Table.</p>"),
            ("How the page works it out", ui.steps([
                ("Full commuted value", "The lump sum divided by the share commuted: commuting 40% for ₹12 lakh puts the "
                 "whole pension's commuted value at ₹30 lakh."),
                ("Tax-free part", "A third (with gratuity) or a half (without) of that value, but never more than the "
                 "lump sum. Commuting a third or less with gratuity, or a half or less without, is all tax-free."),
                ("Taxable part", "The rest is pension, so salary (section 16(b)), taxed in the year you receive it."),
                ("Tax", "Tax on your income with the taxable part, less tax without it."),
            ])),
            ("Questions", ui.faq([
                ("Is the monthly pension that is left taxed?", "Yes. The uncommuted pension is salary and taxed each year, "
                 "with the standard deduction."),
                ("Can I spread the taxable part?", "Relief under section 157 (old 89) by rule 73 of the Income-tax Rules, "
                 "2026 can lower the tax when the lump sum pushes you into a higher slab; use the "
                 + ui.tool("retirement-lumpsum-relief-calculator", "retirement lump sum relief calculator") + " and file Form 39."),
                ("What should I check?", "The Act values the commuted pension by age, health, interest rate and mortality "
                 "tables; this page takes your scheme's own factor, the same for the whole pension. Check the commutation "
                 "order, and whether your employer is one listed in Sl. No. 7."),
                ("Is my data sent anywhere?", "No. The working runs in your browser; Start again clears what you typed."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
