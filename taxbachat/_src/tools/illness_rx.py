"""Serious illness prescription checker (round 74, English only): section 128 of the Income-tax Act, 2025 (old 80DDB) and
rule 62 of the Income-tax Rules, 2026. Is the illness listed, which specialist must write the prescription, what it must
show, and the deduction after insurance and the employer. Script: static/t/illness-rx.js. Tests: tests/illness_rx.json.
CSS prefix: rx-.

Read on 27 December 2026:
  - Gazette text (egazette 265620), section 128 (pages 164 to 165): (1) a resident; "the amount actually paid during the tax
    year or a sum of ₹ 40000, whichever is less", for himself or a dependant; (2) only with a prescription from a specialist
    "as may be prescribed"; (3) "The deduction under this section shall be reduced by any amount received under an
    insurance from an insurer, or reimbursed by an employer"; (4) "₹ 100000" for a senior citizen; (5)(a) dependant as in
    section 127(9)(b) (page 163). Section 2(100) (page 20). Section 202(2)(a)(xii) (page 227): not in the new regime.
    Finance Act 2026 (egazette 271439) does not amend sections 127 and 128.
  - Income-tax Rules, 2026 (G.S.R. 198(E)), rule 62: (1) the table of illnesses and specialists; (2) equal degrees recognised by
    the Medical Council of India; (3) government hospital: "a full-time specialist with a post-graduate degree in General or
    Internal Medicine"; (4) the fields of the prescription.
Not settled, so hedged on the page: 128(3) is read literally (money back comes off after the limit), which gives less than
static/t/disab-calc.js, which takes it off the bills first; insurance received in a later year; whether a given degree is
recognised as equal (M.Ch. in surgical oncology and M.D. in radiotherapy are not in the table)."""

SLUG = "serious-illness-prescription-checker"
VERIFIED = "2026-12-27"

# Section 128(1) and (4): the limits; rule 62(1) serial 1: the certified disability level, per cent.
RULE = dict(lim=40000, senior=100000)
PCT = 40

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 128, medical treatment of listed "
       "illnesses (Gazette pages 164 to 165); section 127(9), dependant (page 163) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 62, listed illnesses, specialists and the prescription "
         "(Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = (".rx-l{margin:6px 0 0;padding-inline-start:20px}.rx-l li{margin:4px 0}"
       ".rx-f td{height:2.4em;text-align:start}.rx-f td:first-child{width:45%}")

DEGREES = [
    ("none", "No prescription yet"),
    ("neu", "D.M. in Neurology"),
    ("onc", "D.M. in Oncology"),
    ("nep", "D.M. in Nephrology"),
    ("uro", "M.Ch. in Urology"),
    ("hae", "D.M. in Haematology"),
    ("med", "Post-graduate degree in General or Internal Medicine"),
    ("eq", "Another degree, recognised as equal to the one needed"),
    ("oth", "Any other degree, such as MBBS or surgery"),
]
GROUPS = {
    "neuro": dict(sl=1, who="A neurologist with a D.M. in Neurology", short="a neurologist (D.M.)", deg=["neu"]),
    "cancer": dict(sl=2, who="An oncologist with a D.M. in Oncology", short="an oncologist (D.M.)", deg=["onc"]),
    "aids": dict(sl=3, who="Any specialist with a post-graduate degree in General or Internal Medicine",
                 short="a general or internal medicine specialist", deg=["med"]),
    "renal": dict(sl=4, who="A nephrologist with a D.M. in Nephrology, or a urologist with an M.Ch. in Urology",
                  short="a nephrologist (D.M.) or urologist (M.Ch.)", deg=["nep", "uro"]),
    "blood": dict(sl=5, who="A specialist with a D.M. in Haematology", short="a haematologist (D.M.)", deg=["hae"]),
}
ILLS = [("canc", "cancer", "Malignant cancer"), ("ckd", "renal", "Chronic renal (kidney) failure"),
        ("dem", "neuro", "Dementia"), ("park", "neuro", "Parkinson's disease"), ("mnd", "neuro", "Motor neuron disease"),
        ("atax", "neuro", "Ataxia"), ("chor", "neuro", "Chorea"), ("dys", "neuro", "Dystonia musculorum deformans"),
        ("hemi", "neuro", "Hemiballismus"), ("aph", "neuro", "Aphasia"), ("haem", "blood", "Haemophilia"),
        ("thal", "blood", "Thalassaemia"), ("aids", "aids", "Full-blown AIDS")]


def tools(ui):
    fs, fld, sel, chk = ui.fs, ui.fld, ui.sel, ui.chk
    form = (
        fs("The patient",
           sel("ill", "Illness", [("", "Choose the illness")] + [(k, t) for k, _, t in ILLS] + [("other", "Something else")], pick="")
           + fld("pct", "Certified disability level, per cent", "Only for neurological illnesses such as dementia or Parkinson's", "50")
           + sel("rel", "Who is the patient?", [("me", "Me"), ("sp", "My spouse"), ("ch", "My child"), ("pa", "My parent"),
                                                ("sib", "My brother or sister"), ("oth", "Someone else")], pick="me")
           + sel("dep", "Does the patient depend on you?", [("1", "Yes, wholly or mainly"), ("0", "No")], "Not needed if it is you", pick="1")
           + fld("page", "Patient's age on 31 March 2027", "60 or older raises the limit", "68"))
        + fs("The prescription",
             sel("hosp", "Where is the treatment?", [("pvt", "Private hospital or clinic"), ("govt", "Government hospital")], pick="pvt")
             + sel("deg", "Degree of the specialist who wrote it", DEGREES, "Look at the letterhead or ask", pick="none")
             + chk("full", "The specialist works full-time at the government hospital"))
        + fs("The money",
             fld("spend", "Paid for the treatment this year", "All the bills for this illness", "1,50,000")
             + fld("ins", "Paid back by insurance", "Include claims still to come")
             + fld("emp", "Paid back by your employer"))
        + fs("You, to work out the tax saved",
             sel("res", "Are you resident in India?", [("1", "Yes, resident"), ("0", "No, non-resident")], pick="1")
             + fld("inc", "Your income taxed at slab rates, old regime", "After other deductions, before this one", "10,00,000")
             + fld("age", "Your age on 31 March 2027", "", "40", p="age")))
    rows = "".join(f"<tr><td>{', '.join(t for _, g, t in ILLS if g == k)}</td><td>{d['who']}</td></tr>" for k, d in GROUPS.items())
    return [dict(
        slug=SLUG,
        group="family", also=["tax"], order=35,
        name="Serious illness prescription checker",
        title=f"Serious illness prescription checker: 80DDB, FY {ui.TAX_YEAR}",
        blurb="Cancer, kidney failure, dementia or another listed illness? See which specialist must prescribe, what the paper must "
              "show and the deduction left after insurance.",
        keywords=["80ddb", "80ddb certificate", "section 128", "rule 62", "80ddb prescription format", "specialist prescription",
                  "cancer treatment tax", "dialysis tax deduction", "parkinson", "old form 10-I"],
        h1="Serious illness prescription checker",
        desc=f"Serious illness prescription checker for FY {ui.TAX_YEAR}: which specialist must prescribe under section 128 (old "
             "80DDB), and the deduction after insurance.",
        lede="The tax deduction for a serious illness needs a prescription from the right specialist. Choose the illness to see who that "
             "is, what the paper must show, and what is left to claim after insurance or your employer paid. Nothing leaves "
             "your browser.",
        form=form, script="t/illness-rx.js", scripts=["t/care-common.js"], css=CSS, layout="stack",
        data=dict(rule=RULE, pct=PCT, groups=GROUPS, ills=[dict(k=k, g=g, t=t) for k, g, t in ILLS]),
        example={"ill": "canc", "rel": "pa", "dep": "1", "page": "68", "hosp": "pvt", "deg": "onc", "spend": "150000", "ins": "50000",
                 "emp": "0", "res": "1", "inc": "1500000", "age": "40"},
        empty="Choose the illness.",
        out_title="Your prescription and deduction",
        next=[("health-deduction-proof-checker", "Premiums, check-ups and a senior's other bills: does each count?", "en"),
              ("disability-deduction-calculator", "A certified disability too? Disability deduction calculator"),
              ("old-vs-new", "Old regime or new?"),
              ("medical-bill-from-employer-checker", "Your employer paid the hospital? Is it taxed?", "en"),
              ("life-premium-80c-cap-checker", "Life cover for someone with a listed illness: the 15% cap", "en")],  # round-75 life-premium-80c-cap-checker,
        related=["specified-diseases-80ddb", "disabled-dependant-80dd", "medical-bills-of-an-uninsured-senior"],
        assume=f"Tax year {ui.TAX_YEAR}, old regime, one patient and an individual claiming. HUFs are left out. It goes by the degree "
               "you pick; it does not check a doctor's registration or a diagnosis.",
        sections=[
            ("Which specialist for which illness", '<div class="tscroll"><table class="be"><thead><tr><th>Illness</th><th>Who must write the '
             f"prescription</th></tr></thead><tbody>{rows}</tbody></table></div>" + ui.bullets([
                 "Neurological illnesses count only with a certified disability level of 40% or more.",
                 "A degree recognised as equal also works (rule 62(2)).",
                 "At a government hospital, a full-time specialist with a post-graduate degree in general or internal medicine can also write it, "
                 "for any illness on the list (rule 62(3)).",
                 "Cancer surgeons and radiotherapists often hold other degrees. The rule names only the D.M. in Oncology, so ask a D.M. "
                 "oncologist to write it, or check that the degree is recognised as equal.",
             ])),
            ("How the deduction is worked out", ui.steps([
                ("Start with what you paid", "Only this tax year's payments, for yourself or a spouse, child, parent, brother or sister who depends on you."),
                ("Apply the limit", "₹40,000, or ₹1 lakh if the patient is a senior citizen (section 128(1) and (4))."),
                ("Take off money you got back", "Anything from an insurer or your employer reduces the deduction (section 128(3))."),
                ("Example", "A parent of 68, ₹1.5 lakh paid and ₹50,000 back from insurance: the limit gives ₹1 lakh, less ₹50,000, so ₹50,000."),
            ])),
            ("What the prescription must show", "<p>Rule 62(4) sets the fields: the patient's name and age, the illness, and the specialist's "
             "signature, name, qualification, address and registration number. For a government hospital, add its name and address. "
             "The result above lists them with what you entered filled in; use Print to take it with you.</p>"),
            ("Questions", ui.faq([
                ("Can my family doctor write it?", "Not with an MBBS alone. It has to be the specialist in the table, one with an equal "
                 "degree, or a full-time medicine specialist at a government hospital."),
                ("Insurance paid the full bill. Can I still claim?", "Usually not. If the money back is as much as the limit, nothing is left."),
                ("Does it work in the new regime?", "No. The new regime does not give this deduction."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your answers. Start again clears them, which is "
                 "worth doing on a shared computer."),
            ])),
        ],
        small="Information, not advice. Not medical advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
