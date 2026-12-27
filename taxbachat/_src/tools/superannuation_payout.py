"""Superannuation payout checker (round 73, English only): is a payment from an approved superannuation fund tax-free
(Schedule II Sl. No. 8 of the Income-tax Act, 2025, old 10(13)) or taxed, by the event; the trustees' TDS at the
average rate of the previous three years (Schedule XI Part B paragraph 7, section 392(6)(b)); and the tax it adds
through TB.tax.compute. Script: static/t/superannuation-payout.js (TB.calc[SLUG]). Tests: tests/superannuation_payout.json.

Read on 2026-12-27 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 2(10) (page 3): ""approved superannuation fund" means a superannuation fund or any part of a superannuation
    fund, which is approved and continues to be approved by the approving authority as per Part B of Schedule XI".
  - section 18(1)(c)(ii) (page 40): profits in lieu of salary include a payment received "from a provident or other
    fund, to the extent to which it does not consist of contributions by the assessee or interest on such
    contributions"; section 18(2)(c) (page 41): it does not include any payment referred to in Schedule II (Table: Sl.
    No. 8).
  - Schedule II Sl. No. 8 (page 501): "Any payment from an approved superannuation fund." Column C: "Such payment is
    made— (a) on the death of a beneficiary; (b) to an employee in lieu of or in commutation of an annuity on his
    retirement at or after a specified age or on his becoming incapacitated prior to such retirement; (c) by way of
    refund of contributions on the death of a beneficiary; (d) by way of refund of contributions to an employee on his
    leaving the service in connection with which the fund is established otherwise than by retirement at or after a
    specified age or on his becoming incapacitated prior to such retirement, to the extent to which such payment does
    not exceed the contributions made prior to the commencement of this Act and any interest thereon; or (e) by way of
    transfer to the account of the employee under a pension scheme referred to in section 124 and notified by the
    Central Government in this behalf."
  - section 392(6)(b) (page 397): "where any contribution made by an employer, including interest on such
    contributions, if any, in an approved superannuation fund is paid to the employee, tax on the amount so paid shall
    be deducted by the trustees of the fund to the extent provided in paragraph 7 of Part B of Schedule XI."
  - Schedule XI Part B paragraph 7(1) (page 553): "When any contributions made by an employer to an approved
    superannuation fund, including interest are paid to an employee during his lifetime under conditions other than
    those specified in Schedule II (Table: Sl. No. 8), tax on the amounts so paid shall be deducted at the average rate
    of tax applicable to the employee— (a) during the previous three years; or (b) during the period for which the
    employee was a member of the fund, if the period is less than three years."
  Income-tax Rules, 2026: rule 219(7), the trustees' yearly statement, including "(e) the average rate of deduction of
  tax during the preceding three years"; rule 308, commutation of annuity not to exceed one-third (gratuity received)
  or one-half of the annuity's commuted value (a condition of the fund's approval).
  Finance Act, 2026 (egazette 271439): amends Schedule XI Part A and Part C only; no amendment of Schedule II Sl. No. 8,
  Schedule XI Part B or section 392 found.
Our readings, hedged on the page: (a) Sl. No. 8(d) is read as written, "contributions made prior to the commencement
of this Act" (before 1 April 2026) and interest on them, and the page shows the tax if that part is not tax-free too;
(b) the average rate is total tax over total income for the years typed; (c) the employee's own contributions and
interest are left out of the taxable part (section 18(1)(c)(ii)); (d) a transfer to another employer's approved fund is
not in Sl. No. 8 and is not worked out.
"""

import config as C

SLUG = "superannuation-payout-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: Schedule II Sl. No. 8, payments from an approved superannuation fund (Gazette page 501); "
       "Schedule XI Part B paragraph 7, tax deducted by the trustees (page 553); section 392(6)(b) (page 397); "
       "section 18(1)(c)(ii) and 18(2)(c), profits in lieu of salary (pages 40 and 41); section 2(10) (page 3)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: no amendment of Schedule II Sl. No. 8 or Schedule XI Part B found",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026: rule 219(7), the trustees' statement; rule 308, commutation of annuity (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = ".sap-l{margin:6px 0 0;padding-inline-start:20px}.sap-l li{margin:4px 0}"


def tools(ui):
    fs, fld, sel, seg = ui.fs, ui.fld, ui.sel, ui.seg

    def year(k, label):
        return fs(label, fld("yi" + k, "Total income that year", "As in that year's return", "")
                  + fld("yt" + k, "Tax for that year", "Total tax with cess, from the return", ""))

    form = (fs("The payment",
               sel("ev", "Why is the fund paying?", [
                   ("retire", "I retired at or after the fund's age: lump sum in place of the annuity"),
                   ("incap", "I was incapacitated before retiring: lump sum in place of the annuity"),
                   ("death", "The member died: payment or refund to the family"),
                   ("nps", "The balance moves to my NPS account"),
                   ("leave", "I left the job before retiring: refund paid to me"),
                   ("other", "Any other payment to me while in service")], pick="retire")
               + fld("emp", "Employer's contributions and interest in the payment", "From the trustees' statement", "8,00,000")
               + fld("own", "Your own contributions and interest in the payment", "If any", "0")
               + fld("pre", "Employer's contributions made before 1 April 2026, with interest",
                     "Only for a refund on leaving: the part paid in before the Income-tax Act, 2025 began", "6,00,000"))
            + fs("Your income, 2026-27",
                 fld("inc", "Total income without this payment", "After the standard deduction and deductions", "15,00,000")
                 + seg("rg", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("age", "Your age on 31 March 2027", "", "45", p="age"))
            + year("1", "2025-26 (for the trustees' TDS rate)")
            + year("2", "2024-25")
            + year("3", "2023-24"))
    return [dict(
        slug=SLUG,
        group="salary", order=46, who=["salaried", "senior"],
        name="Superannuation payout checker",
        blurb="Is money from your employer's approved superannuation fund tax-free or taxed, by the event, with the "
              "trustees' TDS at your three-year average rate.",
        keywords=["superannuation fund withdrawal tax", "superannuation refund on resignation", "10(13)",
                  "schedule ii superannuation", "superannuation tds average rate", "superannuation commutation",
                  "superannuation transfer to nps", "superannuation on job change"],
        h1="Superannuation fund payout: tax-free or taxed?",
        title=f"Superannuation payout tax checker (old 10(13)), FY {C.TAX_YEAR}",
        desc=f"FY {C.TAX_YEAR}: is your superannuation fund payout tax-free under Schedule II (old 10(13)) or taxed, "
             "and what TDS the trustees take.",
        lede="Money from your employer's approved superannuation fund is tax-free on retirement, incapacity or death, "
             "or when it moves to NPS. Paid to you when you leave early or in service, the employer's part is mostly "
             "taxed, and the trustees deduct tax at your average rate of the last three years. Choose the event and "
             "enter the amounts to see which.",
        form=form,
        script="t/superannuation-payout.js",
        css=CSS,
        layout="stack",
        example={"ev": "leave", "emp": "800000", "own": "0", "pre": "600000", "inc": "1500000", "rg": "new", "age": "45",
                 "yi1": "1400000", "yt1": "109200", "yi2": "1300000", "yt2": "104000", "yi3": "1150000", "yt3": "65000"},
        empty="Choose the event and enter the employer's part of the payment to see whether it is taxed.",
        out_title="Your superannuation payout",
        next=[("commuted-pension-calculator", "Commuted pension from your employer: the tax-free part", "en"),
              ("full-and-final-settlement-calculator", "Leaving a job? Your full and final settlement"),
              ("retirement-lumpsum-relief-calculator", "Relief on a taxed retirement lump sum", "en"),
              # ---- BEGIN round-75 death-benefits-to-family-tax-sorter
              ("death-benefits-to-family-tax-sorter", "Paid to the family after a death? Sort what is taxed", "en")],
              # ---- END round-75 death-benefits-to-family-tax-sorter
        related=["superannuation-fund-payouts", "employer-pf-contribution"],
        assume=f"Information, not advice. Tax year {C.TAX_YEAR}. Schedule II Sl. No. 8 of the Income-tax Act, 2025 read as "
               "written; the fund is taken to be approved. The trustees' rate is total tax over total income for the "
               "years you type. Your own contributions and interest are left out of the taxable part.",
        sections=[
            ("When the payout is tax-free", ui.table(["Event", "Tax", "Schedule II Sl. No. 8"], [
                ["Death of the member: payment or refund of contributions", "Tax-free", "(a), (c)"],
                ["Lump sum in place of, or commuting, the annuity on retirement at or after the fund's age, or on "
                 "incapacity before it", "Tax-free", "(b)"],
                ["Transfer to your NPS account (section 124 scheme, notified)", "Tax-free", "(e)"],
                ["Refund on leaving the job otherwise than by retirement or incapacity", "Tax-free only up to "
                 "contributions made before the Act began, with interest; the rest is taxed", "(d)"],
                ["Any other payment to you in your lifetime", "Employer's part taxed as profits in lieu of salary",
                 "Not covered"],
            ]) + "<p>Old section 10(13) is now Schedule II Sl. No. 8, under section 11 of the Income-tax Act, 2025. It "
               "applies in both regimes. The annuity (pension) the fund pays later is salary, taxed each year.</p>"),
            ("Tax deducted by the trustees", ui.steps([
                ("When", "Only when the employer's contributions and interest are paid to you in your lifetime outside "
                 "Sl. No. 8 (Schedule XI Part B paragraph 7(1); section 392(6)(b))."),
                ("At what rate", "Your average rate of tax for the previous three years, or for the years you were a "
                 "member if fewer. The trustees report it in their statement (rule 219(7))."),
                ("Then", "The payment goes into your return as salary; the tax deducted is credited against your tax "
                 "for the year. Pay any balance as self-assessment tax, or claim the excess as a refund."),
            ])),
            ("Questions", ui.faq([
                ("Why does the date 1 April 2026 matter?", "Sl. No. 8(d) frees a refund on leaving only up to "
                 "\"the contributions made prior to the commencement of this Act and any interest thereon\". Read as "
                 "written, that is contributions before 1 April 2026. The 1961 Act's version used an older date; whether "
                 "the new wording is meant this way is not confirmed, so the page also shows the tax if that part is "
                 "taxed. Ask the trustees how they will treat it."),
                ("I am changing jobs. What is best?", "A transfer to your NPS account is tax-free (Sl. No. 8(e)). A "
                 "transfer to the new employer's approved fund is not listed in Sl. No. 8; ask the trustees."),
                ("How much of the annuity can I commute?", "Rule 308 limits commutation of the annuity to the commuted "
                 "value of a third of it if you received gratuity, or a half if not. A pension commuted from an "
                 "employer is on the " + ui.tool("commuted-pension-calculator", "commuted pension calculator") + "."),
                ("Is my data sent anywhere?", "No. The working runs in your browser; Start again clears what you typed."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, FA, RULES],
        verified=VERIFIED,
    )]
