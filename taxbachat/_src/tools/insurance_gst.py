"""Should there be GST on this insurance premium? (round 100 G35, English only). Script: static/t/insurance-gst.js. Tests: tests/insurance_gst.json. CSS prefix: ig-. No insurer is named.

Read on 28 December 2026:
  A. PIB 2163555, 3 September 2025 (56th GST Council): "The changes in GST rates on services will be implemented with effect from 22nd September 2025"; "All individual health insurance, along
     with reinsurance thereof 18% with ITC -> Exemption"; the same for "All individual life insurance"; "whether term life, ULIP or endowment policies"; "including family floater policies and
     policies for senior citizens".
  B. PIB 2167151, 16 September 2025 (FAQs-2), Q4: "Services of individual health and life insurance business provided by insurers to the insured, where the insured is not a group, are included within
     the ambit of the exemption. When these services are provided to an individual, or to an individual with his/her family, the same will be exempted." Q5: "Input Tax Credit of other inputs or input
     services is to be reversed because the output services will be exempted."
  C. PIB 2163560, 3 September 2025 (FAQs): rates changed midway follow "Section 14 of the CGST Act, 2017". PIB FAQ note 155252, 21 September 2025: "Advances received before 22nd September will be
     taxed at the old rate. If the advance is received on or after 22nd September, or if the supply is completed later, GST will apply at the revised rate."
  D. PIB 2254950, 23 April 2026: "GST exemption is granted on all individual life insurance policies and health insurance policies (including family floater) along with reinsurance w.e.f.
     22 September, 2025." PIB 2320934 (57th Council, 8 October 2026): nothing on the exemption; only input credit on health and life insurance for businesses.
  E. CGST Act as on 1 November 2026 (India Code), section 14: supplied before the change: (a)(i) invoice and payment both after: the earlier of them; (ii) invoice before, payment after: the invoice;
     (iii) payment before, invoice after: the payment. Supplied after: (b)(i) invoice before, payment after: the payment; (ii) both before: the earlier; (iii) payment before, invoice after: the
     invoice. So two of the three dates decide. Proviso: "the date of credit in the bank account if such credit ... is after four working days from the date of change in the rate of tax".
  F. CBIC table of rates on services (last updated 5 August 2025, before the change): Heading 9971(vii) 18; nil for the forces' group insurance funds and for named government schemes.
  G. CGST Rules, rule 32(4), in the CBIC copy as on 30 October 2018 only: on savings policies GST was charged on part of the premium.
NOT read: the exemption notification itself and its definition of a group (the CBIC pages tried gave no copy); any official answer on personal accident, travel or loan-linked cover, or on when
insurance is "supplied" for section 14. The page hedges these and treats the start of cover as the supply date only when the other two dates disagree."""
from tools.society_gst import C56, C57, RATES

SLUG = "insurance-premium-gst-checker"
VERIFIED = "2026-12-28"

# start of the exemption; the rate before it, in percent (PIB 2163555); GST itself began on 1 July 2017
RULE = dict(start="2025-09-22", old=18, gst="2017-07-01")

_P = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
F2 = ("Press Information Bureau: GST questions and answers, 16 September 2025, questions 4 and 5: individual, family and group policies", _P + "2167151")
F1 = ("Press Information Bureau: GST questions and answers, 3 September 2025: bills and payments around the change", _P + "2163560")
BG = ("Press Information Bureau: Insurance for All, 23 April 2026: the exemption from 22 September 2025", _P + "2254950")
S14 = ("CGST Act, 2017, as on 1 November 2026 (India Code): section 14, change in rate of tax", "https://indiacode.gov.in/items/1f98f6d0-ec9d-42f0-bd50-dc34d25998e1")

CSS = (".ig-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;overflow-wrap:anywhere;text-align:start}"
       "@media screen{:root[data-skin=editorial] .out .ig-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".tt.ig-t th,.tt.ig-t td{text-align:start;white-space:normal}.ig-l{margin:6px 0 0;padding-inline-start:20px}.ig-l li{margin:4px 0}")


def tools(ui):
    old = RULE["old"]
    form = (ui.fs("The policy",
                  ui.sel("igk", "What kind of policy?", [
                      ("", "Choose one"), ("health", "Health: for me, or me and my family"), ("life", "Life: term, savings or ULIP, bought by me"),
                      ("group", "Group cover: through an employer, bank or club"), ("loan", "Cover that came with a loan or a card"),
                      ("pa", "Personal accident, travel or critical illness"), ("other", "Car, bike, home, shop or other"), ("ns", "Not sure")])
                  + ui.sel("igb", "Does the bill show GST?", [("ns", "Not sure"), ("yes", "Yes"), ("no", "No")])
                  + ui.fld("iga", "GST on the bill", "In rupees. Blank if none", "3,600"))
            + ui.fs("The dates",
                    ui.date("igp", "Date you paid", "Or the date you will pay")
                    + ui.date("igi", "Date on the bill", "Invoice or premium notice. Not the receipt")
                    + ui.date("igs", "Date this cover started", "For a renewal, the first day of the new period")))
    return [dict(
        slug=SLUG, group="money", also=["family"], order=47, who=["salaried", "senior", "home"],
        name="Insurance premium GST checker",
        title="GST on health and life insurance premium: should I pay it?",
        blurb="Pick your policy and dates to see if your health or life insurance bill should have GST, with a letter to ask the insurer.",
        desc="Is there GST on your health or life insurance premium? Pick the policy and the dates to see if the bill should have it, and get a letter to ask the insurer.",
        keywords=["gst on health insurance premium", "gst on life insurance premium", "gst on term insurance", "is insurance gst free", "gst on group health insurance", "insurance gst 22 september 2025",
                  "insurer charged gst on premium", "gst refund insurance premium", "gst on family floater", "senior citizen health insurance gst"],
        h1="Should my insurance bill have GST?",
        lede="Since 22 September 2025, health and life insurance that you buy for yourself or your family has no GST. Group cover is different. Pick your policy to check the bill.",
        form=form, script="t/insurance-gst.js", scripts=("t/eq-common.js",), css=CSS, data=RULE, layout="stack",
        example={"igk": "health", "igb": "yes", "iga": "3600", "igp": "2026-11-10", "igi": "2026-11-05", "igs": "2026-11-15"},
        empty="Choose the kind of policy.",
        out_title="GST on this premium",
        next=[("health-insurance-80d-calculator", "Income tax deduction for the health premium"),
              ("life-premium-80c-cap-checker", "How much of the life premium counts for tax", "en"),
              ("bank-mis-selling-refund", "Did a bank force this policy on you?", "en"),
              ("health-insurance-cover-calculator", "Is your health cover enough?"),
              ("gst-calculator", "Work out GST on any amount")],
        assume="Your answers are taken as true. The page uses the dates you give, and the start of cover as the day the insurance was supplied.",
        small="Information, not advice. Not connected with the GST department or any insurer.",
        sections=[
            ("A worked example", f"<p>Asha renews her family health policy in November 2026. The bill says ₹20,000 premium and ₹3,600 GST, total ₹23,600. {old}% of ₹20,000 is ₹3,600.</p>"
             "<p>She bought the policy herself, for her own family. The bill, the payment and the new cover are all after 22 September 2025. So the ₹3,600 should not be there. "
             "She should pay ₹20,000, and she sends the letter from this page.</p>"),
            ("Which policies have no GST", ui.table(["Policy", "GST from 22 September 2025"], [
                ["Health policy for you, or you and your family. Senior citizen policies too", "None"],
                ["Life policy bought by you: term, savings (endowment) or ULIP", "None"],
                ["Group health or life cover", "Can be charged. The exemption is only “where the insured is not a group”"],
                ["Cover sold with a loan or a card", "Ask if it is an individual or a group policy"],
                ["Personal accident, travel, critical illness", "Not confirmed. We found no official answer. Ask the insurer"],
                ["Car, bike, home, shop", "Can be charged. This exemption is not for them"]], "ig-t")
             + "<p>Some government schemes and the armed forces’ own group funds were already free of GST under other rules.</p>"),
            ("How to tell a group policy", ui.bullets([
                "Look at who holds the policy. If it is your employer, a bank or an association, and you are only a member, it is likely a group policy.",
                "Look for the word “group” or “master policy” on your papers.",
                "A family floater is not a group policy. The government’s answer says cover for a person with their family is free of GST.",
            ])),
            ("Paid around 22 September 2025?", "<p>Three dates matter: when the insurance was given, when the bill was made and when you paid. If two of the three are before 22 September 2025, the old rate stands. "
             "If two are on or after it, the new rule applies.</p>" + ui.table(["Bill", "Payment", "GST"], [
                 ["Before", "Before", f"Old rate, {old}%, even if the cover started later"], ["On or after", "On or after", "None"],
                 ["One before, one after", "", "It turns on the day the insurance was given"]], "ig-t")
             + "<p>The law does not say which day that is for insurance. This page uses the start of cover, so treat a mixed result as a question to ask, not a final answer.</p>"),
            ("Questions", ui.faq([
                ("I paid three years of premium before September 2025. Do I get GST back?", "If the bill and the payment were both before 22 September 2025, the old rate stands. The change was not made for earlier premiums."),
                ("My premium did not fall by the full GST. Is that wrong?", "Not by itself. Insurers can no longer set off the GST on many of their own costs, so the base premium can change. Compare the premium before GST on both bills, and ask why it rose."),
                (f"The GST on my old life policy bill was less than {old}%. Why?", "On policies that also save or invest, GST was often charged on only part of the premium."),
                ("Can I get the wrong GST back?", "Ask the insurer first for a corrected bill and your money back. We have not confirmed a time limit for its answer. If it does not help, write to its grievance office, and ask it in writing whether the Insurance Ombudsman can take up a GST query and by when."),
                ("My employer’s group cover lets me add my parents. Is that part free?", "Not confirmed. It is usually still part of the group policy. Ask the insurer in writing."),
                ("Is anything I type sent or saved?", "Nothing is sent. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[C56, F2, F1, BG, C57, S14, RATES], verified=VERIFIED,
    )]
