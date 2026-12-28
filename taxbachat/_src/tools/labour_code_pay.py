"""Labour code salary check: is basic pay at least half of total pay, and what the 50% rule can do to PF, gratuity and take-home. (round 115 I11, English only.)
Script: static/t/labour-code-pay.js with t/gstb-lib.js and t/pay-core.js (TB.pay.run does the year: PF 12%, the PF ceiling, gratuity 4.81%, tax). Tests: tests/labour_code_pay.json.

Read on India Code on 28 December 2026, Code on Social Security, 2020 (as on 21 November 2025):
  2(88) wages: "includes,- (a) basic pay; (b) dearness allowance; and (c) retaining allowance"; left out: "(c) any contribution paid by the employer to any pension or provident
    fund", "(d) any conveyance allowance", "(f) house rent allowance", (h) overtime, (i) commission, (j) gratuity; proviso: if payments under (a) to (i) "exceeds one-half,
    or such other per cent. as may be notified ... of the all remuneration", the excess "shall be accordingly added in wages" (pages 18 and 19).
  16(1)(a) PF on "the wages for the time being payable"; ten or twelve per cent (page 29). Footnote, page 8: in force 21 November 2025, S.O. 5319(E).
PIB 2206144 (18 December 2025): "Allowances exceeding 50% made part of wages which will enhance maternity benefits, gratuity, Employees Provident Fund (EPF)".
PIB 2314111 (23 September 2026): contributions at "Rs 25,000 per month or the actual salary/wages, whichever is lower" for those kept to the ceiling.
Our reading: gratuity (j) is outside the total; employer PF (c) is inside it. A special allowance is not named in the left-out list, so it may count as wages: shown apart.
NOT read: the Social Security (Central) Rules, 2026, the ministry's FAQs (labour.gov.in not reachable), any other notified percentage, any EPFO circular on old PF wages."""
from tools.overtime_pay import SRC_WAGES

SLUG = "labour-code-salary-impact"
VERIFIED = "2026-12-28"
SRC_SS = ("Code on Social Security, 2020, sections 2(88), 16 and 53, on India Code", "https://indiacode.gov.in/items/1105cbcb-a765-4321-9758-8b92289371ac")
SRC = [SRC_SS, SRC_WAGES,
       ("PIB, 18 December 2025: allowances above 50% count as wages for gratuity and EPF", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2206144&reg=3&lang=1"),
       ("PIB, 23 September 2026: EPFO wage ceiling raised to ₹25,000 a month", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2314111&reg=3&lang=1")]
CSS = ".lcp-m{width:100%;font:inherit;min-height:16em}.lcp-l{margin:6px 0 0;padding-inline-start:20px}.lcp-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, chk, opt, t = ui.fs, ui.fld, ui.seg, ui.chk, ui.opt, ui.tool
    form = (
        fs("From your offer letter or pay break-up",
           fld("ctc", "Fixed CTC for a year, ₹", "Leave out bonus and variable pay", "12,00,000")
           + fld("basic", "Basic pay for a year, ₹", "Add dearness allowance if you get it. Monthly figure? Multiply by 12", "3,60,000")
           + seg("pf", "PF is cut on", [("full", "Full basic"), ("cap", "The ceiling only"), ("none", "No PF")], "Ceiling: ₹25,000 a month. Your payslip shows the PF cut: 12% of one of these"))
        + opt("More detail",
              fld("other", "Special or other fixed allowance for a year, ₹", "Not HRA or travel. It may count as wages too", "3,00,000")
              + chk("pfIn", "My CTC includes the employer’s PF", "Most do", on=True)
              + chk("gratIn", "My CTC includes gratuity", "Most do", on=True)
              + fld("ptx", "Professional tax for a year, ₹", "From your payslip. Blank counts as nil", "2,400")))
    return [dict(
        slug=SLUG, group="salary", order=22, who=["salaried"],
        name="Labour code salary check",
        title="New labour code: will your take-home fall?",
        blurb="Is your basic pay less than half of your total pay? See what the labour code’s 50% rule can do to your PF, gratuity and monthly take-home.",
        desc="Check your pay break-up against the labour code’s 50% wage rule. See the possible change in PF, gratuity and monthly take-home, and what to ask HR.",
        keywords=["new labour code take home salary", "labour code salary calculator", "50% basic pay rule", "new wage code salary", "labour code pf impact", "basic pay half of ctc",
                  "take home salary reduce labour code", "wage definition 50 percent", "new labour law salary structure", "naya labour code salary"],
        h1="Will the new labour code change your take-home pay?",
        lede="The labour codes say that at least half of your pay must count as wages. If your basic pay is lower, your PF and gratuity can go up, and your monthly pay can go down. "
             "Enter three figures to see how much.",
        form=form, script="t/labour-code-pay.js", scripts=("t/gstb-lib.js", "t/pay-core.js"), css=CSS, layout="stack",
        example={"ctc": "1200000", "basic": "360000", "pf": "full"},
        empty="Enter your fixed CTC and basic pay for a year.",
        out_title="Your pay under the 50% rule",
        next=[("in-hand-salary-calculator", "See your full take-home, with your state’s professional tax"),
              ("salary-structure-optimiser", "Find a pay break-up that saves tax"),
              ("gratuity-calculator", "Work out your gratuity"),
              ("leave-carry-forward-checker", "Unused leave? See what carries forward", "en")],
        assume="Your CTC stays the same. Tax is in the new regime on fixed pay only, with no other income. PF is 12% from you and 12% from your employer. Gratuity set aside is 4.81% of wages. "
               "Every figure is a year’s sum divided by 12.",
        small="Information, not advice. Not connected with EPFO or any labour office. Your payslip and your employer’s reading of the law decide.",
        sections=[
            ("A worked example", "<p>Rahul has a fixed CTC of ₹12,00,000. His basic pay is ₹3,60,000, or 30%. His PF is cut on his full basic.</p>"
             + ui.table(["A month", "Now", "Under the 50% rule"], [
                 ["Wages for PF and gratuity", "₹30,000", "₹48,826"], ["PF from Rahul", "₹3,600", "₹5,859"], ["PF from his employer", "₹3,600", "₹5,859"],
                 ["Gratuity set aside", "₹1,443", "₹2,349"], ["Take-home", "₹91,357", "₹85,933"]])
             + "<p>His take-home may fall by about ₹5,424 a month. The money is not lost. It goes to his PF and gratuity.</p>"),
            ("What the law says", "<p>The Code on Social Security, 2020 has been in force since 21 November 2025. Section 2(88) explains wages (pages 18 and 19).</p>" + ui.bullets([
                "<b>Always wages.</b> Basic pay, dearness allowance and retaining allowance.",
                "<b>Left out.</b> HRA, travel allowance, overtime, commission and the employer’s PF, among others.",
                "<b>The 50% rule.</b> If the left-out items are more than half of your pay, the part above half is added back to wages. The government can change the half by a notice."])
             + "<p>So the law does not order your employer to raise your basic pay. It counts more of your pay when it works out PF and gratuity.</p>"),
            ("When your take-home may not change", ui.bullets([
                "<b>PF only on the ceiling.</b> If your basic is already ₹25,000 a month or more, PF stays the same. Only gratuity can go up.",
                "<b>Basic is already half.</b> The 50% rule adds nothing.",
                "<b>Your employer bears the cost.</b> Some may add to your CTC. Ask."])),
            ("Does special allowance count as wages?", "<p>The law’s left-out list does not name a “special allowance”. Read strictly, it may count as wages in full, not only up to half. "
             "We could not open the labour ministry’s own answers on this. Type it under More detail and the result shows both readings.</p>"),
            ("Questions", ui.faq([
                ("Is a lower take-home bad for me?", "You get less each month and more later. PF earns interest. Gratuity is usually paid only after five years in the job, or when a fixed-term contract ends."),
                ("Can I keep PF at the ceiling?", "Many employers offer it. Ask HR if you can choose, and what happens to the employer’s share if you do."),
                ("Which tax regime is used?", f"The new one. In the old regime a higher PF can also lower your tax. The {t('in-hand-salary-calculator', 'in-hand salary calculator')} shows both."),
                ("Does my bonus count?", "Leave it out here. How a yearly bonus or incentive counts can depend on your contract. Ask HR."),
                ("Is anything I type sent?", "No. It stays in this browser until you press Start again."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
