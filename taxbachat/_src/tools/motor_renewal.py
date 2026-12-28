"""Motor insurance renewal check: the no-claim bonus at stake, whether to claim a small repair, and what to question in the quote. (round 115 I26, English only.)
Script: static/t/motor-renewal.js with t/gstb-lib.js. Tests: tests/motor_renewal.json.

Every premium, bonus percentage, car value and add-on price is typed by the visitor. Nothing is preset, because irdai.gov.in was not reachable.
Read on pib.gov.in on 28 December 2026:
  PIB 2024337 (11 June 2024): driving without third party insurance is punishable under section 196 of the Motor Vehicles Act, 1988: "First offence: imprisonment upto three
    months, or fine of Rs. 2,000 or both"; "Subsequent offence: imprisonment upto three months, or fine of Rs. 4,000 or both". Section 146 makes third party cover compulsory.
  PIB 2338406 (NHAI): SMS alerts on insurance renewal are "purely informational"; "no provision for issuing challans or imposing any penalties at toll plazas".
  PIB 2204758: a motor loss of "less than Rs. 50,000/- need not be mandatorily surveyed by a registered surveyor"; deductions must be "supported by documentary explanation".
NOT confirmed, so said on the page as a question to ask: the bonus steps (the well-known 20% to 50% ladder), how long after expiry the bonus survives, inspection rules,
what one claim does to the bonus, and whether an add-on protects it."""
SLUG = "motor-insurance-renewal-check"
VERIFIED = "2026-12-28"
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=%s&reg=3&lang=1"
SRC = [("PIB, 11 June 2024: driving without third party insurance is an offence (sections 146 and 196, Motor Vehicles Act, 1988)", PIB % "2024337"),
       ("PIB: claim settlement in motor insurance, surveys and written reasons", PIB % "2204758"),
       ("PIB: NHAI on SMS alerts for vehicle insurance renewal", PIB % "2338406")]
CSS = ".mir-l{margin:6px 0 0;padding-inline-start:20px}.mir-l li{margin:4px 0}"


def tools(ui):
    fs, fld, sel, opt, t = ui.fs, ui.fld, ui.sel, ui.opt, ui.tool
    form = (
        fs("Your bonus",
           fld("od", "Own-damage premium for a year, before the bonus, ₹", "From your renewal quote. This part covers your own vehicle. Not the third-party part", "10,000", dec=True)
           + fld("ncb", "No-claim bonus if you do not claim, %", "On your renewal notice", "50", dec=True)
           + fld("after", "Bonus if you claim, %", "Ask your insurer. Blank counts as 0", "0", dec=True))
        + fs("A repair you may claim",
             fld("bill", "Repair bill, ₹", "Leave blank if there is none", "9,000", dec=True)
             + fld("own", "Part you must pay even if you claim, ₹", "The deductible, and parts not paid in full", "2,000", dec=True)
             + fld("yrs", "Years to win the bonus back", "Ask your insurer. Blank counts as 1", "3"))
        + opt("Check the new quote",
              sel("st", "Is the present policy still running?", [("run", "Yes"), ("end", "No, it has ended"), ("dk", "Not sure")])
              + fld("qncb", "Bonus shown in the new quote, %", "", "50", dec=True)
              + fld("idv0", "Vehicle value (IDV) in the old policy, ₹", "The most you get if it is stolen or beyond repair", "6,00,000")
              + fld("idv1", "Vehicle value (IDV) in the new quote, ₹", "", "5,40,000")
              + fld("prem", "Total premium in the new quote, ₹", "", "14,000", dec=True)
              + fld("add", "Add-ons inside that premium, ₹", "Such as zero depreciation or roadside help", "3,500", dec=True)))
    return [dict(
        slug=SLUG, group="money", order=75, who=["salaried", "home"],
        name="Motor insurance renewal check",
        title="Car insurance: claim, or keep the bonus?",
        blurb="Renewing car or bike insurance? See what your no-claim bonus is worth, if a small repair is worth claiming, and what to question in the quote.",
        desc="Car or bike insurance renewal: see what your no-claim bonus is worth, whether to claim a small repair or pay it yourself, and what to check in the quote.",
        keywords=["car insurance renewal no claim bonus", "ncb calculator", "should i claim car insurance", "no claim bonus loss", "small repair claim or not", "bike insurance renewal",
                  "idv meaning", "zero depreciation worth it", "car insurance expired", "two wheeler insurance renewal", "gaadi insurance renewal"],
        h1="Should you claim a small repair, or keep your bonus?",
        lede="Each year without a claim can cut your premium. This is the no-claim bonus. A claim may cost you that cut. Enter the figures from your renewal notice to see which is better, "
             "and what to check before you pay.",
        form=form, script="t/motor-renewal.js", scripts=("t/gstb-lib.js",), css=CSS, layout="stack",
        example={"od": "10000", "ncb": "50", "after": "0", "bill": "9000", "own": "2000", "yrs": "3"},
        empty="Enter the own-damage premium and your bonus.",
        out_title="Your bonus and the repair",
        next=[("vehicle-total-cost-of-ownership", "See what your vehicle costs you in all", "en"),
              ("vehicle-scrappage-benefit-checker", "Old vehicle? Compare scrapping with selling", "en"),
              ("consumer-complaint-route", "Insurer not helping? How to complain", "en"),
              ("damaged-property-insurance-gain-calculator", "Insurance money for a damaged business vehicle", "en")],
        assume="The own-damage premium stays the same each year and you make no other claim. After a claim the gap in the bonus closes by equal steps over the years you typed. "
               "Your insurer’s own steps may differ. GST counts only if you include it.",
        small="Information, not advice. Not connected with any insurer. Every premium and percentage here is the one you typed.",
        sections=[
            ("A worked example", "<p>Meena’s own-damage premium is ₹10,000. Her bonus is 50%, so she pays ₹5,000. She has a dent that costs ₹9,000 to repair. If she claims, she must still pay ₹2,000 of it. "
             "Her insurer tells her the bonus will drop to nil and take 3 years to come back.</p>"
             + ui.table(["If she claims", "Amount"], [["The insurer pays: ₹9,000 − ₹2,000", "₹7,000"], ["Bonus lost, year 1", "₹5,000"], ["Year 2", "₹3,333"], ["Year 3", "₹1,667"], ["Bonus lost in all", "₹10,000"]])
             + "<p>The claim gives her ₹7,000 and costs her ₹10,000. She is ₹3,000 better off paying for the repair herself.</p>"),
            ("Before you pay for the renewal", ui.bullets([
                "<b>Bonus.</b> Does the quote show the bonus you earned? Moving to a new insurer? Ask for a letter from the old one that shows it.",
                "<b>Vehicle value (IDV).</b> A lower value makes the premium look cheap. You also get less if the vehicle is stolen or cannot be repaired.",
                "<b>Deductible.</b> A higher one lowers the premium. You pay that much in each claim.",
                "<b>Past claims.</b> State them truthfully. A wrong answer can put a later claim at risk."])),
            ("Add-ons to question", ui.table(["Add-on", "Ask yourself"], [
                ["Zero depreciation", "Is the vehicle new enough for the insurer to offer it? How many claims does it allow in a year?"],
                ["Engine cover", "Does your area flood?"],
                ["Bonus protection", "Does it cost less than the bonus you may lose? How many claims does it allow?"],
                ["Roadside help", "Do you already get it from the maker or a card?"],
                ["Value of a new vehicle on total loss", "Is it still offered at your vehicle’s age?"]])),
            ("If the policy has ended", "<p>Do not drive until you renew. At least third-party insurance is a must by law. Driving without it can mean a fine of ₹2,000 or up to three months in jail, or both. "
             "The next time the fine is ₹4,000.</p><p>Your own vehicle has no cover in the gap. The insurer may want to look at it first. You may also lose the bonus if the gap is long. "
             "We could not open the insurance regulator’s site to confirm the limit, so ask the insurer today.</p>"),
            ("Questions", ui.faq([
                ("Someone else was hurt or their vehicle was hit. Should I pay on my own?", "Tell your insurer at once and do not settle it privately. This page is only about small damage to your own vehicle."),
                ("What is a no-claim bonus percentage?", "It is a cut in the own-damage part of the premium, not the whole bill. The renewal notice shows yours."),
                ("I got an SMS about my insurance ending. Is it real?", "NHAI has said it is testing such messages, only to inform. It said there is no fine at toll plazas linked to them. Do not pay through a link in a message. Go to your insurer’s own site."),
                ("The insurer paid less than I expected.", "Ask for the reasons in writing. PIB says cuts in a claim must be explained with papers."),
                ("Is anything I type sent?", "No. It stays in this browser until you press Start again."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
