"""No return at 75 checker: whether a resident aged 75 or more can skip filing a return because the bank that pays the
pension deducts the tax (the "specified senior citizen" route), and the Form 125 steps. English only (owner, 26 Dec
2026). Script: static/t/senior-75.js. Tests: tests/senior_75.json.

Read on 2026-12-26:
  - Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620):
      section 402(39) (Gazette page 431): "“specified senior citizen” means an individual, being a resident in India—
        (a) who is of the age of seventy-five years or more at any time during the tax year; (b) who is having pension
        income and no other income except the interest received or receivable from any account maintained by such
        individual in the same specified bank in which he is receiving his pension income; and (c) has furnished a
        declaration to the specified bank containing particulars, in such form and verified in such manner as may be
        prescribed;"
      section 402(35) (Gazette page 430): "“specified bank” means a banking company as the Central Government may, by
        notification, specify;"
      section 393(1), Table, Sl. No. 8(iii) (Gazette page 403): "Total income of a specified senior citizen after giving
        effect to deduction allowable under Chapter VIII and rebate allowable under section 156." Payer: "Specified
        bank." Rate: "Rates in force." Threshold: "As applicable."
      section 263(8)(b) (Gazette page 294): "the provisions of this section shall not apply to a specified senior
        citizen, as referred to in section 402(39), for the relevant tax year in which tax has been deducted at source
        under section 393(1) [Table: Sl. No. 8 (iii)]."
    Finance Act, 2026 (egazette 271439): section 402 is amended only in clauses (27) and (47) (section 90 of the Finance
    Act); section 393 is amended (section 85) but not in Sl. No. 8(iii); section 263 only in (1)(c), (5) and (6).
  - Income-tax Rules, 2026, rule 208: "(1) The declaration under section 402(39)(c) read with section 393 (1) [Table:
    Sl. No. 8(iii)], may be furnished by the specified senior citizen to the specified bank in Form No. 125. (2) The
    specified bank shall, after giving effect to the deduction allowable under Chapter VIII and rebate allowable under
    section 156, compute the total income of such specified senior citizen for the relevant tax year and deduct
    income-tax on such total income, on the basis of the rates in force. (3) The effect to the deduction allowable under
    Chapter VIII shall be given based on the evidence furnished by the specified senior citizen during the tax year. (4)
    The declaration ... and evidence ... shall be properly maintained by the Specified Bank ..."
Not confirmed, hedged on the page: which banks are notified as specified banks under section 402(35) (the page says to
ask the bank); whether a family pension counts as "pension income"; whether pension paid into two banks, or exempt
income such as PPF interest, breaks the "no other income" condition; which regime the bank applies; whether a return
can still be filed to claim a refund (the page says "as we read it"). The contents of Form 125 were not read (the form
is not in the Rules text read). Old numbers 194P and 12BBA are the site's usual mapping.
"""

VERIFIED = "2026-12-26"
SLUG = "senior-75-no-return-check"

ACT = ("Income-tax Act, 2025: section 402(39) specified senior citizen, Gazette page 431; section 402(35) specified "
       "bank, page 430; section 393(1) Table serial 8(iii), page 403; section 263(8)(b), page 294",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: sections 263, 393 and 402 amended elsewhere; 263(8), 393(1) serial 8(iii) and 402(39) unchanged",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, rule 208: declaration in Form 125 and evidence of deductions (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
SENIOR = ("e-Filing portal: senior and super senior citizens",
          "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-2")

CSS = (".s75 .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"
       ".s75-r{margin:6px 0;padding-inline-start:22px}.s75-r li{margin:6px 0}")


def tools(ui):
    fs, seg, chk, fld, opt = ui.fs, ui.seg, ui.chk, ui.fld, ui.opt
    form = ('<div class="s75">'
            + fs("The pensioner",
                 seg("who", "Who are you checking for?", [("me", "Myself"), ("par", "My parent")])
                 + fld("age", "Age on 31 March 2027", "75 or more at any time in the year", "78", p="age")
                 + seg("res", "Residence for tax", [("res", "Resident"), ("nr", "Non-resident")],
                       "Not sure? The residential status calculator works it out"))
            + fs("The pension and the bank",
                 seg("pk", "What pension is it?", [("own", "Own pension from a former employer"),
                                                   ("fam", "Family pension"), ("none", "No pension")])
                 + seg("pb", "Is all the pension paid into one bank?", [("one", "Yes, one bank"), ("more", "No, more than one")])
                 + seg("sb", "Does that bank take the Form 125 declaration?", [("ns", "Not asked yet"), ("yes", "Yes"), ("no", "No")],
                       "Only a bank notified by the Central Government (a \"specified bank\") can"))
            + fs("Any other income in the year",
                 chk("iob", "Interest from another bank, the post office or a co-operative bank", "Savings, FDs, RDs, SCSS or NSC outside the pension bank")
                 + chk("rent", "Rent from a house or shop")
                 + chk("cg", "Capital gains", "From selling shares, mutual funds, gold or property")
                 + chk("div", "Dividends")
                 + chk("biz", "Business or professional income")
                 + chk("oth", "Any other income", "Annuity from an insurer, interest on a loan given, winnings and the like"))
            + opt("Amounts, to estimate the tax the bank deducts",
                  fld("pen", "Pension for the year", "₹, before tax", "6,00,000")
                  + fld("int", "Interest from accounts in the pension bank", "₹, savings and deposits together", "2,00,000")
                  + fld("ded", "Old-regime deductions you will give proof of", "80C, 80D, 80DDB and the like (now sections 123 to 154), without 80TTB")
                  + chk("ref", "More tax was deducted than is due and I want it back"))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="filing", order=13, who=["senior"],
        name="No return at 75 checker",
        blurb="Aged 75 or more with only pension and interest from one bank? Check whether the bank can deduct the tax so no return is needed, and the Form 125 steps.",
        keywords=["no itr at 75", "itr exemption 75 years", "senior citizen 75 no return", "194p", "specified senior citizen",
                  "form 125", "form 12bba", "section 402(39)", "section 263(8)", "pension and interest same bank",
                  "do my parents need to file itr", "super senior citizen itr exemption"],
        h1="No return at 75: can the bank file for you?",
        title="No return at 75 checker: Form 125 and the specified bank (section 263(8))",
        desc="Aged 75 or more with only pension and interest from one bank? See if you can skip the return, why not if you "
             "can't, and the Form 125 steps.",
        lede="For people aged 75 or more, and their children checking for them. Answer a few questions to see whether the "
             "bank that pays the pension can work out and deduct the tax, so no return is needed for the year, or what "
             "stops it, and the Form 125 steps.",
        form=form,
        script="t/senior-75.js",
        layout="stack",
        example={"who": "par", "age": "78", "res": "res", "pk": "own", "pb": "one", "sb": "yes", "pen": "600000", "int": "200000"},
        empty="Enter the age to see the answer.",
        out_title="No return at 75?",
        next=[("must-i-file-itr-checker", "Must I file an ITR?"), ("senior-citizen-tax-calculator", "Senior citizen tax calculator"),
              ("form-15g-15h-checker", "Form 121 (old 15H) checker"),
              ("parents-tax-concierge", "Handling a parent’s taxes? Parents’ tax concierge", "en"),  # round-66 parents-tax-concierge
              ("senior-advance-tax-exemption-checker", "60 or more? Check whether advance tax applies", "en")],  # round-75 senior-advance-tax-exemption-checker
        assume="Information, not advice. The conditions are those of section 402(39) of the Income-tax Act, 2025 and rule 208 "
               "of the Income-tax Rules, 2026. Which banks are notified as specified banks is not checked here: ask the bank. "
               "The tax shown is an estimate from this site's slab data; the bank works out the actual figure.",
        css=CSS,
        sections=[
            ("The conditions", ui.table(["Condition", "What the Act says", "Where"], [
                ["Resident", "An individual resident in India", "Section 402(39)"],
                ["Age", "Seventy-five or more at any time during the tax year", "Section 402(39)(a)"],
                ["Income", "Pension income and no other income except interest from any account in the same specified bank "
                 "that pays the pension", "Section 402(39)(b)"],
                ["Declaration", "A declaration to that bank, in Form 125, with evidence of the deductions claimed",
                 "Section 402(39)(c), rule 208(1) and (3)"],
                ["The bank deducts the tax", "The bank works out total income after the Chapter VIII deductions and the "
                 "section 156 rebate, and deducts tax at the rates in force", "Section 393(1) Table serial 8(iii), rule 208(2)"],
                ["No return", "The return section does not apply for the tax year in which the bank deducted this tax",
                 "Section 263(8)(b)"],
            ]) + "<p>Old numbers: section 194P of the 1961 Act and Form 12BBA. The Finance Act, 2026 did not change these "
                 "provisions.</p>"),
            ("Form 125 step by step", ui.steps([
                ("Ask the pension bank", "Ask the branch that credits the pension whether it is a specified bank and takes "
                 "Form 125. Only a bank notified by the Central Government can (section 402(35))."),
                ("Fill in Form 125", "Give the declaration to that bank for the tax year (rule 208(1)). Check the form on "
                 "the bank's or the e-filing portal's site for the details it asks for."),
                ("Give proof of deductions", "Hand in proof of the deductions you claim, such as 80C, 80D or 80TTB (now "
                 "sections 123, 126 and 153), during the tax year (rule 208(3))."),
                ("Let the bank deduct the tax", "The bank works out the tax on pension and interest after the deductions "
                 "and rebate and deducts it (rule 208(2)). For that year no return is required (section 263(8)(b))."),
                ("Keep copies", "Keep the declaration, the proofs and the bank's TDS certificate."),
            ])),
            ("When you still file", ui.bullets([
                "Any income besides the pension and the interest from accounts in the pension bank: rent, gains, dividends, "
                "interest from another bank or the post office, business income.",
                "No declaration given, or a bank that is not a specified bank: then the usual rules on filing apply; see "
                + ui.tool("must-i-file-itr-checker", "must I file an ITR") + ".",
                "To claim back tax deducted in excess: as we read it, a refund is claimed in a return.",
            ])),
            ("Questions", ui.faq([
                ("Does a family pension count?", "The Act says \"pension income\" and does not say. This page does not "
                 "confirm that a family pension qualifies; ask the bank, or check the e-filing portal."),
                ("The pension comes into two banks. Can I still use this?", "The Act ties the interest to \"the same "
                 "specified bank in which he is receiving his pension income\". With two banks this page cannot confirm "
                 "it applies; ask the bank or a chartered accountant."),
                ("Which regime will the bank use?", "Rule 208 says the bank deducts at the rates in force after deductions "
                 "and rebate. It does not say which regime; the new regime is the default. Ask the bank, and give proofs "
                 "if you want the old one."),
                ("I am checking for my parent. Who signs?", "The declaration is the pensioner's own, given to the "
                 "pension bank. Help with the papers, but the pensioner gives it."),
                ("Is my data sent anywhere?", "No. The check runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA, RULES, SENIOR],
        verified=VERIFIED,
    )]
