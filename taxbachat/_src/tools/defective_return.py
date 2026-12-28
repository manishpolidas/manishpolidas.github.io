"""Defective return checker: which condition of rule 166(1) makes a return defective, how to fix it, what happens if it
is not fixed, and the last date to answer a defect notice. Script: static/t/defective-return.js. See _src/TOOLS.md.

Read on 2026-12-25:
  - Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620):
      section 263(7) (Gazette page 294): "A return of income furnished under this section, shall be treated as
        defective if it is not in conformity with all the conditions as may be prescribed and shall be dealt with in the
        following manner:–– (a) where the Assessing Officer considers that the return of income furnished by the
        assessee is defective, he may intimate the defect to the assessee and give him an opportunity to rectify the
        defect within fifteen days from the date of such intimation or within a further period as may be allowed on an
        application made by the assessee in this behalf; (b) if the defect is not rectified within the period allowed
        under clause (a), then the return shall be treated as an invalid return and the provisions of this Act shall
        apply as if the assessee had failed to furnish the return; (c) where the assessee rectifies the defect after the
        expiry of the period allowed under clause (a), but before the assessment is made, the Assessing Officer may
        condone the delay and treat the return as a valid return."
      section 263(6) (Gazette pages 292 to 293): the updated return.
      section 267(1)(b) (Gazette page 298): the tax, interest and fee on an updated return "shall be payable along with
        the payment of additional income-tax computed as per sub-section (5), before furnishing" it.
      section 121 (Gazette page 158): "no loss which has not been determined in pursuance of a return filed under
        section 263(1), shall be carried forward and set off".
      section 423(1) (Gazette page 443): interest "Where the return of income for any tax year is furnished after the
        due date or is not furnished".
    Finance Act, 2026 (egazette 271439) amends section 263 in sub-sections (1)(c), (5) and (6) only; sub-section (7) is
    unchanged (fact.html read in full for "section 263"). It substitutes section 267(5) (the additional income-tax), not
    267(1).
  - Income-tax Rules, 2026, rule 166 ("Conditions for treating a return as defective return under section 263(7)"):
    (1) "A return of income shall be regarded as defective, if any of the following conditions is satisfied: (a) all
    fields, parts, schedules, statements, and columns in the return of income, as applicable to the case of the
    assessee, have not been duly filled in, including those relating to computation of income chargeable under
    applicable heads of income, computation of gross total income and total income; or (b) the report of the audit, in
    auditable cases, referred to in section 63, has not been furnished prior to the filing of the return of income; or
    (c) if the return of income is furnished under section 263(6), the details of payment of tax as per section 267 are
    not duly filled in the return; or (d) the brought forward credit of minimum alternate tax (MAT) or alternate minimum
    tax (AMT) claimed in the return is not in accordance with the carry forward of MAT or AMT in the latest return, as
    the case may be, allowed to the assesse." (2) "The Board may notify, the class or classes of persons, to which any of
    the conditions ... shall not apply or shall apply with such modifications".
  - e-Proceedings FAQs (e-filing portal), as on the notice explainer: 15 days from receiving the notice, Agree or
    Disagree, upload the corrected return.
Hedged on the page (not in the Act text): how the fifteen days are counted (from the day after the date of the
intimation here; the portal FAQ says from receiving it); the notice's own date governs. Old numbers (139(9), 139(8A),
140B, 44AB, 80, 234A) are the site's usual mapping; the 1961 text was not re-read. No notification under rule 166(2)
was looked for.
"""

VERIFIED = "2026-12-25"
SLUG = "defective-return-checker"

ACT = ("Income-tax Act, 2025: section 263(7), defective return, Gazette page 294; section 267, tax on an updated return, "
       "page 298; section 121, page 158; section 423, page 443", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 263 amended in sub-sections (1)(c), (5) and (6) only; (7) unchanged",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, rule 166: conditions for treating a return as defective (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
EPROC_FAQ = ("e-Proceedings FAQs (e-filing portal): 15 days for a defective return notice, Agree or Disagree",
             "https://www.incometax.gov.in/iec/foportal/help/respond-to-e-proceedings-faq")

CSS = (".dr-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"
       ".dr-c{margin:10px 0;padding:8px 12px;border:1px solid var(--rule);border-radius:var(--r)}"
       ".dr-c h3{margin:0 0 4px;font-size:1rem}.dr-c p{margin:4px 0}"
       ".dr-ck{margin:6px 0 0;padding-inline-start:22px}.dr-ck li{margin:6px 0}")


def tools(ui):
    fs, seg, date = ui.fs, ui.seg, ui.date
    yn = [("no", "No"), ("yes", "Yes")]
    form = ('<div class="dr-w">'
            + fs("Your return",
                 seg("rt", "Which return is it?", [("orig", "Original, late or revised"), ("upd", "Updated return")],
                     small="An updated return is the one filed with extra tax under section 263(6) (old 139(8A))")
                 + seg("bl", "Is any part of the return that applies to you left blank?",
                       [("no", "No"), ("yes", "Yes"), ("ns", "Not sure")],
                       small="A schedule, part, statement or column, including income under each head, gross total "
                             "income and total income"))
            + fs("Audit, tax paid and MAT credit",
                 seg("au", "Do your accounts need a tax audit under section 63?", yn, small="Old section 44AB")
                 + seg("ar", "Was the audit report filed before the return?", [("yes", "Yes"), ("no", "No")],
                       small="Only if your accounts are audited")
                 + seg("tp", "Are the details of the tax you paid filled in?", [("yes", "Yes"), ("no", "No")],
                       small="Only for an updated return: the tax, interest, fee and extra tax paid under section 267 "
                             "(old 140B)")
                 + seg("mc", "Do you claim MAT or AMT credit brought forward?", yn,
                       small="Minimum alternate tax or alternate minimum tax paid in earlier years")
                 + seg("mm", "Does it match the credit carried forward in your latest return, as allowed?",
                       [("yes", "Yes"), ("no", "No"), ("ns", "Not sure")], small="Only if you claim MAT or AMT credit"))
            + fs("The defect notice",
                 date("nd", "Date of the defect notice", "Blank if you have not had one")
                 + date("when", "Check as on", "Blank is today"))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="filing", order=41, rbar=True, who=["salaried", "biz", "inv", "senior"],
        name="Defective return checker",
        blurb="Got a defective return notice? See which of the four conditions applies, how to fix it, and the date to fix it by.",
        keywords=["defective return", "defective return notice", "139(9)", "section 263(7)", "rule 166", "invalid return",
                  "defect notice", "itr defective", "audit report before return", "mat credit mismatch",
                  "updated return defective", "15 days defective return"],
        h1="Defective return checker",
        title="Defective return checker: section 263(7) and rule 166, how to fix it",
        desc="Defective return checker: which of rule 166’s four defects applies, the fix, the 15 days to answer a "
             "notice and what an invalid return means.",
        lede="Got a notice that your income tax return is defective, or want to avoid one? Answer a few questions. You "
             "see which condition of rule 166 applies, how to fix it, the last date to answer the notice, and what "
             "happens if you don’t.",
        form=form,
        script="t/defective-return.js",
        example={"rt": "orig", "bl": "no", "au": "yes", "ar": "no", "mc": "no", "nd": "2026-12-15", "when": "2026-12-25"},
        empty="Answer the questions to see the result.",
        out_title="Your return",
        next=[("notice-explainer", "Notice explainer"), ("revised-return-checker", "Revised return checker"),
              ("tax-audit-checker", "Tax audit checker")],
        assume="Counts the fifteen days from the day after the date of the notice and does not move a last day that "
               "falls on a holiday. The notice itself decides your date. A guide, not a ruling on your return.",
        css=CSS,
        sections=[
            ("The four conditions in rule 166", ui.table(["Rule 166(1)", "The return is defective if", "How to fix it"], [
                ["(a)", "A field, part, schedule, statement or column that applies to you is not filled in, including "
                 "income under each head, gross total income and total income",
                 "Fill in every part the form shows for your income, then upload the corrected return"],
                ["(b)", "Your accounts need a tax audit (section 63, old 44AB) and the audit report was not filed before "
                 "the return", "Have the audit report filed first, then upload the corrected return"],
                ["(c)", "It is an updated return (section 263(6)) and the details of the tax paid under section 267 are "
                 "not filled in", "Enter each challan for the tax, interest, fee and extra tax, paid before you file"],
                ["(d)", "The MAT or AMT credit brought forward does not match the credit carried forward in your latest "
                 "return, as allowed to you", "Claim only the credit carried forward as allowed, and correct the figure"],
            ]) + "<p>The Central Board of Direct Taxes can notify classes of people for whom a condition does not apply "
                 "or applies with changes (rule 166(2)). This page does not check such notifications.</p>"),
            ("Is the return for 2025-26 or earlier?", "<p>Rule 166 is for returns of tax year 2026-27 onward. A defect notice about a "
             "2025-26 or earlier return is under section 139(9) of the 1961 Act (now section 263(7)), because section 536(2)(c) keeps "
             "that Act’s procedure for those years. Its own list of defects applies, and this page has not checked it. Fix the defect "
             "your notice names. The portal’s 15 days are the same.</p>"),
            ("What section 263(7) says", ui.bullets([
                "A return that does not meet the conditions is defective. The Assessing Officer may tell you the defect "
                "and give you <b>fifteen days from the date of the notice</b> to fix it, or more time if you apply for "
                "it (section 263(7)(a), old 139(9)).",
                "If you do not fix it in time, the return is treated as <b>invalid</b>, as if you had not filed it "
                "(section 263(7)(b)). Then, as we read the Act, interest for a late or missing return can run (section "
                "423, old 234A), and a loss in that return cannot be carried forward (section 121, old 80).",
                "If you fix it late but before the assessment is made, the Assessing Officer may excuse the delay and "
                "treat the return as valid (section 263(7)(c)).",
                "Finance Act, 2026 changed other parts of section 263, not sub-section (7).",
            ])),
            ("How to answer the notice", ui.steps([
                ("Open it on the portal", "Log in to the e-filing portal: Pending Actions, then e-Proceedings, then "
                 "View Notice. Read the defect it lists."),
                ("Agree or disagree", "Choose Agree and upload the corrected return, or Disagree and write why the "
                 "return is not defective."),
                ("Keep the proof", "Note the Transaction ID shown after you submit, and e-verify the corrected return."),
                ("Need more time?", "Ask for it before the fifteen days end."),
            ]) + "<p>The portal’s e-Proceedings FAQ says 15 days from receiving the notice, or the time the notice "
                 "gives; the Act says fifteen days from the date of the notice. Go by the date in your notice, and "
                 "answer early. See the " + ui.tool("notice-explainer", "notice explainer") + " for other notices.</p>"),
            ("Questions", ui.faq([
                ("Is a defective return the same as a wrong return?", "No. Defective means the return is incomplete "
                 "in one of the four ways in rule 166. A wrong figure in a complete return is fixed with a revised "
                 "return or answered in a notice about it; see the revised return checker."),
                ("Can I fix it before any notice?", "Yes. If the time for a revised return is still open, a revised "
                 "return with the missing parts filled in replaces the original."),
                ("What if I missed the fifteen days?", "Answer the notice anyway, with the corrected return. Before "
                 "the assessment is made, the Assessing Officer may still treat it as valid (section 263(7)(c))."),
                ("I don’t pay MAT or AMT. Does condition (d) matter?", "No. It applies only if you claim MAT or AMT "
                 "credit from earlier years."),
            ])),
        ],
        sources=[ACT, FA, RULES, EPROC_FAQ],
        verified=VERIFIED,
    )]
