"""Two English-only calculators for money paid when a job ends (round 73; owner, 26 Dec 2026: English only):
  - vrs-exemption-calculator: compensation under a voluntary retirement or separation scheme, the exempt part under
    section 19(1) Table Sl. No. 12 (old 10(10C)), the taxable rest, the tax in both regimes and the section 157(2) bar.
    Script: static/t/vrs-exemption.js.
  - retrenchment-compensation-calculator: compensation to a workman who is retrenched (or whose unit closes or is
    transferred), the exempt part under section 19(1) Table Sl. No. 10 and 11 (old 10(10B)), the taxable rest, the tax
    in both regimes and whether rule 73 Sl. No. 4 relief can apply. Script: static/t/retrenchment-comp.js.
Tests: tests/sepcomp_vrs.json and tests/sepcomp_retr.json (node tests/run.js sepcomp). Both scripts register TB.calc[slug]. Tax is TB.tax.compute in both regimes.

Read on 2026-12-27 in the local Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025):
  - section 18(1)(a), page 40: "profits in lieu of salary" includes "the amount of any compensation due to, or received
    by, an assessee from his employer or former employer at or in connection with the— (i) termination of his
    employment; or (ii) modification of the terms and conditions relating thereto".
  - section 19(1) Table, page 43: Sl. No. 10 "Compensation received by a workman at the time of his retrenchment— (a)
    under the Industrial Disputes Act, 1947 ... (d) under any award, contract of service or otherwise." Column C:
    "Minimum of— (a) compensation received; (b) amount calculated as per provisions of section 25F(b) of the Industrial
    Disputes Act, 1947 (14 of 1947); (c) such amount, not being less than ₹50000, as may be notified by the Central
    Government." Sl. No. 11: "In case of compensation referred to in Sl. No. 10, where such compensation received is in
    accordance with any scheme which the Central Government may approve in this behalf ..." Column C: "Compensation
    received." Sl. No. 12: "Amount received or receivable on voluntary retirement or termination of service under a
    scheme or schemes of voluntary retirement, by an employee as referred to in sub-section (2)(h)." Column C: "Minimum
    of— (a) compensation received; and (b) ₹ 500000."
  - section 19(2)(c), page 45: for Sl. No. 10 and 11, "compensation received by a workman at the time of the closing
    down of the undertaking" and, on a transfer of ownership or management, if "(A) the service of the workman has been
    interrupted by such transfer; or (B) the terms and conditions of service ... are in any way less favourable ...; or
    (C) the new employer is ... legally not liable to pay ... on the basis that his service has been continuous" are
    "deemed to be compensation received at the time of retrenchment". 19(2)(d): "employer" and "workman" as in the
    Industrial Disputes Act, 1947.
  - section 19(2)(e), page 45: Sl. No. 12 is subject to: "(i) the applicable schemes ... are made as per such
    guidelines (including, inter alia, criteria of economic viability) as may be issued"; "(ii) where deduction has
    been allowed to an employee in respect of the said item for any tax year, no deduction thereunder shall be allowed
    to him in relation to any other tax year"; "(iii) where any relief under section 157 has been allowed ... in
    respect of any amount referred to in the said item, such amount shall not be allowed as a deduction".
  - section 19(2)(h), page 46: the schemes are for employees of a public sector company (voluntary separation), any
    other company, an authority under a Central, State or Provincial Act, a local authority, a co-operative society,
    a University, an IIT, "the Central or any State Government", a notified institution or a notified institute of
    management.
  - section 157(2), page 187: "No relief shall be granted on any income on which deduction has been claimed by the
    assessee in section 19(1)(Table: Sl. No. 12) for any amount mentioned therein, for such, or any other, tax year."
  - section 202(2)(a), page 227: the new regime drops section 19(1) Table Sl. No. 1 only among the section 19 items, so
    Sl. No. 10, 11 and 12 stay in both regimes. Finance Act, 2026 (egazette 271439) section 56 omits 202(2)(a)(iii)
    (section 144) only; no amendment of section 18, 19 or 157 found in the enacted text.
Income-tax Rules, 2026, rule 20: (1) the employers (the list does not name the Central or a State Government, which
section 19(2)(h)(viii) does); (2) the scheme "applies to an employee who has completed ten years of service or completed
forty years of age"; applies to all employees except directors; reduces overall strength; the vacancy is not filled;
the employee is not employed in another company of the same management; "(vi) the amount receivable ... does not
exceed either A or B, where,– A= 3*N*S; B = M*S" (N completed years, M balance months to superannuation, S salary);
(3) (2)(i) does not apply to a public sector company's voluntary separation scheme; (4) salary includes dearness
allowance if the terms of employment so provide. Rule 73(1) Table Sl. No. 4: relief for compensation on termination
"after continuous service for not less than three years and where the unexpired portion of term of employment is also
not less than three years".
Not sourced, hedged on the page (VERIFY): the amount notified for Sl. No. 10(c) under the 2025 Act (₹5 lakh was the
figure under the 1961 Act; the user types it); section 25F(b) of the Industrial Disputes Act, 1947 (fifteen days'
average pay for every completed year of continuous service or any part in excess of six months) and how the Industrial
Relations Code, 2020 bears on it; whether "either A or B" in rule 20(2)(vi) means the higher or the lower; whether a VRS
payment is "compensation on termination" for rule 73 Sl. No. 4."""
import config as C

VERIFIED = "2026-12-27"
VRS = "vrs-exemption-calculator"
RETR = "retrenchment-compensation-calculator"

ACT_VRS = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 19(1) Table Sl. No. 12, page 43; section "
           "19(2)(e) and (h), pages 45 and 46; section 157(2), page 187; section 202(2)(a), page 227",
           "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
ACT_RETR = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 18(1)(a), page 40; section 19(1) Table Sl. "
            "No. 10 and 11, page 43; section 19(2)(c) and (d), page 45; section 202(2)(a), page 227",
            "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: no amendment of sections 18, 19 or 157 found",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES_VRS = ("Income-tax Rules, 2026, rule 20: voluntary retirement schemes; rule 73: relief under section 157 (PDF, e-filing portal)",
             "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
RULES_RETR = ("Income-tax Rules, 2026, rule 73: relief under section 157 for compensation on termination (PDF, e-filing portal)",
              "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = (".sepc .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"
       ".sepc-r{margin:6px 0;padding-inline-start:22px}.sepc-r li{margin:6px 0}")


def _tax_fs(ui):
    fld = ui.fld
    return ui.fs("The rest of your income in " + C.TAX_YEAR,
                 fld("sal", "Other salary this year", "Gross, before the standard deduction, without this compensation", "12,00,000")
                 + fld("oth", "Other income", "Interest, rent and the like", "0")
                 + fld("ded", "Deductions you claim in the old regime", "Such as section 123 (old 80C); not used in the new regime", "0")
                 + fld("age", "Your age on 31 March " + C.TAX_YEAR[:2] + C.TAX_YEAR[-2:], "", "58", p="age"))


def tools(ui):
    fs, fld, seg, sel, chk = ui.fs, ui.fld, ui.seg, ui.sel, ui.chk

    vrs_form = ('<div class="sepc">'
                + fs("The payment",
                     fld("amt", "Voluntary retirement compensation received", "The lump sum under the scheme, in this tax year", "8,00,000")
                     + sel("emp", "Your employer", [
                         ("co", "A company"), ("psu", "A public sector company (voluntary separation scheme)"),
                         ("auth", "An authority set up under a Central, State or Provincial Act"), ("local", "A local authority"),
                         ("coop", "A co-operative society"), ("univ", "A University or an IIT"),
                         ("govt", "The Central or a State Government"), ("inst", "A notified institution or institute of management"),
                         ("other", "None of these (a firm, a trust, a person)")], pick="co")
                     + chk("cond", "The scheme meets rule 20", "Open to all staff except directors, cuts overall strength, "
                           "the post is not filled, and you are not re-employed in the same group", on=True)
                     + chk("prior", "I have claimed this exemption in an earlier year", "Section 19(2)(e)(ii): once only")
                     + chk("rel", "Relief under section 157 was allowed on this payment", "Section 19(2)(e)(iii) (old section 89)"))
                + fs("Your service (for the rule 20 checks)",
                     fld("yrs", "Completed years of service", "", "22", dec=True)
                     + fld("rage", "Your age when you retired", "", "52", dec=True)
                     + fld("pay", "Monthly salary when you retired", "Basic pay, with dearness allowance if your terms count it", "60,000")
                     + fld("mleft", "Months left to your normal retirement date", "", "96", dec=True))
                + _tax_fs(ui)
                + "</div>")

    retr_form = ('<div class="sepc">'
                 + fs("Why your job ended",
                      seg("why", "What happened?", [("retr", "I was laid off (retrenched)"), ("close", "The unit closed down"),
                                                    ("xfer", "The unit was sold or transferred")])
                      + chk("xc", "On the transfer, my service was broken, my terms got worse, or the new employer is not "
                            "bound to count my past service", "Section 19(2)(c)(ii): only then is it treated as retrenchment")
                      + chk("wk", "I was a workman", "As the Industrial Disputes Act, 1947 uses the word; most managers and "
                            "supervisors drawing higher pay are not", on=True))
                 + fs("The compensation",
                      fld("amt", "Retrenchment compensation received", "Not notice pay, leave encashment or gratuity", "6,00,000")
                      + fld("f25", "Amount under section 25F(b)", "If your employer has worked it out; leave blank to work it out below", "")
                      + fld("pay", "Average monthly pay", "For the section 25F(b) working", "45,000")
                      + fld("yrs", "Years of continuous service", "A part year over six months counts as a year; type 7.75 for seven years and nine months", "12", dec=True)
                      + fld("lim", "Limit notified by the Central Government", "Type the notified figure; the Act says it can't be "
                            "under ₹50,000. ₹5 lakh was the figure under the 1961 Act", "5,00,000")
                      + chk("sch", "Paid under a scheme approved by the Central Government", "Section 19(1) Table Sl. No. 11: then all of it is exempt")
                      + fld("unex", "Years left on your term of employment when it ended", "For rule 73 relief: three or more needed", "0", dec=True))
                 + _tax_fs(ui)
                 + "</div>")

    vrs = dict(
        slug=VRS, group="salary", order=45, who=["salaried", "govt", "senior"],
        name="VRS exemption calculator",
        blurb="Voluntary retirement compensation: the part exempt up to ₹5 lakh, the taxable rest, the tax in both "
              "regimes and the section 157 trade-off.",
        keywords=["vrs exemption", "voluntary retirement compensation tax", "10(10C)", "section 10(10c) calculator",
                  "voluntary separation scheme tax", "rule 2BA", "rule 20 vrs", "vrs 5 lakh exemption", "vrs tax calculator"],
        h1="VRS exemption calculator",
        title="VRS exemption calculator: tax-free part and tax, section 19 (old 10(10C))",
        desc=f"FY {C.TAX_YEAR}: voluntary retirement pay? See the part exempt up to ₹5 lakh, the taxable rest, the tax in "
             "both regimes and the section 157 bar.",
        lede="Compensation under a voluntary retirement or voluntary separation scheme is exempt up to ₹5 lakh, once in a "
             "lifetime, in both regimes, if the employer and the scheme qualify. The rest is taxed as salary. Enter the "
             "payment and your other income to see both parts and the tax.",
        form=vrs_form, script="t/vrs-exemption.js", layout="stack",
        example={"amt": "800000", "emp": "co", "cond": True, "yrs": "22", "rage": "52", "pay": "60000", "mleft": "96",
                 "sal": "1200000", "oth": "0", "ded": "0", "age": "52"},
        empty="Enter the compensation you received to see the exempt part and the tax.",
        out_title="Your VRS compensation",
        assume="Information, not advice. A resident individual. The exempt part follows section 19(1) Table Sl. No. 12 of "
               "the Income-tax Act, 2025 and rule 20 of the Income-tax Rules, 2026. The taxable part is added to your "
               "salary; tax in both regimes is from this site's slab data for the year, with the standard deduction, "
               "rebate and cess.",
        css=CSS,
        sections=[
            ("The conditions", ui.bullets([
                "Employer: a company (a public sector company under a voluntary separation scheme), an authority set up "
                "under an Act, a local authority, a co-operative society, a University, an IIT, the Central or a State "
                "Government, or a notified institution (section 19(2)(h)). Rule 20(1) of the Income-tax Rules, 2026 lists "
                "the same bodies but does not name the Governments: check with your employer.",
                "Scheme: open to employees with ten years of service or aged forty (not needed for a public sector "
                "company's voluntary separation scheme), and to all staff except directors; it cuts overall strength; "
                "the post is not filled; you are not re-employed in the same group (rule 20(2) and (3)).",
                "Amount: rule 20(2)(vi) says the payment does not exceed \"either A or B\": A is three months' salary "
                "for each completed year of service, B is salary times the months left to normal retirement. The rule "
                "does not say whether the higher or the lower is meant; the page flags both.",
                "Once in a lifetime: if the exemption was allowed in any year, it is not allowed again "
                "(section 19(2)(e)(ii)).",
                "Both regimes: section 202(2)(a) does not take this item away in the new regime.",
            ])),
            ("Exemption or relief under section 157, not both", ui.bullets([
                "Section 157(2): no relief under section 157 (old 89) on income on which the voluntary retirement "
                "deduction was claimed, for that or any other year.",
                "Section 19(2)(e)(iii): if section 157 relief was allowed on the amount, the exemption is not allowed.",
                "For most people the exemption is worth more. Where it is not available, the "
                + ui.tool("retirement-lumpsum-relief-calculator", "retirement lump sum relief calculator")
                + " works out rule 73 relief on the taxable payment.",
            ])),
            ("Questions", ui.faq([
                ("Is this section 10(10C)?", "Section 10(10C) of the Income-tax Act, 1961 is section 19(1) Table Sl. No. "
                 "12 of the Income-tax Act, 2025, and rule 2BA is rule 20 of the Income-tax Rules, 2026."),
                ("What about gratuity and leave encashment paid with it?", "They have their own exemptions: see the "
                 + ui.tool("gratuity-calculator", "gratuity calculator") + " and the "
                 + ui.tool("leave-encashment-calculator", "leave encashment calculator") + "."),
                ("I was laid off, not retired voluntarily.", "That is retrenchment compensation, with its own limit: see "
                 "the " + ui.tool(RETR, "retrenchment compensation calculator") + "."),
                ("Is my data sent anywhere?", "No. The working runs in your browser; nothing is uploaded."),
            ])),
        ],
        next=[(RETR, "Retrenchment compensation calculator: laid off or unit closed", "en"),
              ("retirement-lumpsum-relief-calculator", "Relief under section 157 on a taxable lump sum", "en"),
              ("full-and-final-settlement-calculator", "Full and final settlement calculator")],
        sources=[ACT_VRS, FA, RULES_VRS], verified=VERIFIED,
    )

    retr = dict(
        slug=RETR, group="salary", order=46, who=["salaried"],
        name="Retrenchment compensation calculator",
        blurb="Laid off, or the unit closed or was transferred? The exempt and taxable parts of retrenchment "
              "compensation, and the tax in both regimes.",
        keywords=["retrenchment compensation tax", "10(10B)", "section 10(10b) calculator", "layoff compensation tax",
                  "25F(b) compensation", "closure compensation tax", "retrenchment exemption", "severance pay tax india"],
        h1="Retrenchment compensation calculator",
        title="Retrenchment compensation calculator: exempt part, section 19 (old 10(10B))",
        desc=f"FY {C.TAX_YEAR}: laid off or the unit closed? Work out the exempt and taxable retrenchment compensation and "
             "the tax in both regimes.",
        lede="Compensation paid to a workman who is retrenched is exempt up to the least of what was paid, the amount "
             "worked out under section 25F(b) of the Industrial Disputes Act and the notified limit. A closure, and some "
             "transfers of the unit, count as retrenchment. Enter the figures to see both parts and the tax.",
        form=retr_form, script="t/retrenchment-comp.js", layout="stack",
        example={"why": "retr", "wk": True, "amt": "600000", "pay": "45000", "yrs": "12", "lim": "500000", "unex": "0",
                 "sal": "1200000", "oth": "0", "ded": "0", "age": "45"},
        empty="Enter the compensation you received to see the exempt part and the tax.",
        out_title="Your retrenchment compensation",
        assume="Information, not advice. A resident individual. The exempt part follows section 19(1) Table Sl. No. 10 and "
               "11 of the Income-tax Act, 2025, with the limit you type. The taxable part is profits in lieu of salary "
               "(section 18(1)(a)), added to your salary; tax in both regimes is from this site's slab data for the year, "
               "with the standard deduction, rebate and cess.",
        css=CSS,
        sections=[
            ("How the exempt part is worked out", ui.steps([
                ("Is it retrenchment?", "A workman laid off; or a workman paid when the undertaking closes; or, when the "
                 "unit is transferred to a new employer, only if service was broken, the terms got worse, or the new "
                 "employer is not bound to treat service as continuous (section 19(2)(c))."),
                ("The least of three", "What you received; the amount under section 25F(b) of the Industrial Disputes "
                 "Act, 1947; and the limit notified by the Central Government, which the Act says can't be under "
                 "₹50,000 (section 19(1) Table Sl. No. 10)."),
                ("An approved scheme", "If the compensation is paid under a scheme the Central Government has approved, "
                 "all of it is exempt (Sl. No. 11)."),
                ("The rest is salary", "What is not exempt is profits in lieu of salary (section 18(1)(a)), taxed at your "
                 "slab rate. The exemption applies in both regimes (section 202(2)(a) does not remove it)."),
            ])),
            ("What to check", ui.bullets([
                "Section 25F(b) gives fifteen days' average pay for every completed year of continuous service or any "
                "part over six months. The page takes fifteen days as half a month's pay; your employer's figure wins.",
                "The notified limit: ₹5 lakh was notified under the 1961 Act. Check whether a notification under the 2025 "
                "Act gives another figure, and type it.",
                "The Industrial Relations Code, 2020 has taken over much of the Industrial Disputes Act; the Income-tax "
                "Act still names section 25F(b). Check how your employer has worked out the amount.",
                "Relief under section 157 (rule 73 Table Sl. No. 4) on the taxable part needs at least three years of "
                "continuous service and at least three years of the term left: the "
                + ui.tool("retirement-lumpsum-relief-calculator", "retirement lump sum relief calculator") + " works it out.",
            ])),
            ("Questions", ui.faq([
                ("Is this section 10(10B)?", "Section 10(10B) of the Income-tax Act, 1961 is section 19(1) Table Sl. No. "
                 "10 and 11 of the Income-tax Act, 2025."),
                ("I took voluntary retirement instead.", "That has its own exemption up to ₹5 lakh: see the "
                 + ui.tool(VRS, "VRS exemption calculator") + "."),
                ("Are notice pay and leave encashment part of it?", "No. Notice pay is salary; leave encashment and "
                 "gratuity have their own rules: see the "
                 + ui.tool("full-and-final-settlement-calculator", "full and final settlement calculator") + "."),
                ("Is my data sent anywhere?", "No. The working runs in your browser; nothing is uploaded."),
            ])),
        ],
        next=[(VRS, "VRS exemption calculator: voluntary retirement pay", "en"),
              ("retirement-lumpsum-relief-calculator", "Relief under section 157 on the taxable compensation", "en"),
              ("full-and-final-settlement-calculator", "Full and final settlement calculator")],
        sources=[ACT_RETR, FA, RULES_RETR], verified=VERIFIED,
    )
    return [vrs, retr]
