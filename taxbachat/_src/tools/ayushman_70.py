"""Ayushman Vay Vandana card at 70 and over: who, which scheme to keep, steps, scams (round 109 H38, English only).
Script: static/t/ayushman-70.js. Tests: tests/ayushman_70.json. CSS prefix: ay7-. Near it: senior-doorstep-banking.

Opened on www.pib.gov.in, 28 December 2026:
A. PRID 2053883 (11 September 2024, Cabinet): "all senior citizens of the age 70 years and above irrespective of their socio-economic status would be eligible"; "belonging to families already
   covered under AB PM-JAY will get an additional top-up cover upto 5 lakh per year for themselves (which they do not have to share with the other members of the family who are below the age
   of 70 years). All other senior citizens ... upto 5 lakh per year on a family basis. Senior citizens ... already availing benefits of other public health insurance schemes such as Central
   Government Health Scheme (CGHS), Ex-Servicemen Contributory Health Scheme (ECHS), Ayushman Central Armed Police Force (CAPF) may either choose their existing scheme or opt for AB PMJAY ...
   under private health insurance policies or Employees' State Insurance scheme will be eligible".
B. PRID 2082288 (9 December 2024): the same choice; "They can visit nearest empanelled hospital for registration. For self-registration ... Ayushman app ... or visit
   www.beneficiary.nha.gov.in ... toll-free number 14555 or give a missed call on 1800110770".
C. PRID 2346163 (6 December 2026): "operational across all 36 States and Union Territories"; cashless "at any empanelled hospital across the country"; "complete Aadhaar-based e-KYC".
D. PRID 2353018 (22 December 2026): age 70 and above and the top-up unchanged; 1.41 crore cards; "pre-hospitalization expenses up to 3 days ... post-hospitalization care up to 15 days".
E. PRID 2353019 (22 December 2026): helpline 14555, app, finding hospitals. F. PRID 2355644 (27 December 2026): "Do not pay, and do not share an OTP, PIN or bank details."; 1930; cybercrime.gov.in.
NOT opened (network): nha.gov.in and its FAQ. So these are questions, not rules, on the page: whether the choice can be undone, state employee schemes, how two people over 70 share a
top-up, a fee for the card. No price or free-card claim is made beyond "free health cover" (B)."""

SLUG = "ayushman-70-checker"
VERIFIED = "2026-12-28"
RULE = dict(age=70, cover=500000, pre=3, post=15)
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
SRC = [
    ("Cabinet approves health coverage to all senior citizens aged 70 and above, 11 September 2024 (PIB)", PIB + "2053883"),
    ("Enrollment for Ayushman Vay Vandana Cards, how to register, 9 December 2024 (PIB)", PIB + "2082288"),
    ("50 crore Ayushman Cards, use across all states, 6 December 2026 (PIB)", PIB + "2346163"),
    ("Ayushman Vay Vandana Cards and what a package covers, reply in Parliament, 22 December 2026 (PIB)", PIB + "2353018"),
    ("Update on the scheme: helpline, app and hospitals, 22 December 2026 (PIB)", PIB + "2353019"),
    ("Cyber fraud advice and the 1930 helpline, 27 December 2026 (PIB)", PIB + "2355644"),
]
CSS = (".ay7-l{margin:6px 0 0;padding-inline-start:20px}.ay7-l li{margin:4px 0}"
       ".tt.ay7-t th,.tt.ay7-t td{text-align:start;white-space:normal}")


def tools(ui):
    fs, fld, sel, chk, t, inr, R = ui.fs, ui.fld, ui.sel, ui.chk, ui.tool, ui.inr, RULE
    A, C5 = R["age"], inr(R["cover"])
    form = fs("The person who needs the card",
              fld("sr_age", "Their age now", "In full years, as on their ID", "72")
              + sel("has", "Health cover they have now", [("none", "None"), ("pmjay", "Ayushman card for the family (PM-JAY)"), ("cghs", "CGHS (central government)"), ("echs", "ECHS (ex-servicemen)"),
                                                         ("capf", "Ayushman CAPF (armed police)"), ("oth", "Another government scheme"), ("esi", "ESI"), ("priv", "Private health insurance")],
                    "If they have a government scheme and a private policy, choose the government one")
              + chk("two", f"Someone else in the family is also {A} or older", "Such as the husband or wife"))
    return [dict(
        slug=SLUG, group="family", also=["money"], order=57, who=["senior"],
        name="Ayushman card at 70 checker",
        title="Ayushman card above 70: who gets it, and how",
        blurb=f"Parent {A} or older? See if they can get the Ayushman card, whether they must give up CGHS or ECHS, the steps, and the scams to avoid.",
        desc=f"Parent aged {A} or older? See if they can get the Ayushman Vay Vandana card, whether they must choose between it and CGHS or ECHS, the steps, and scams to avoid.",
        keywords=["ayushman card above 70", "ayushman vay vandana card", "ayushman card for senior citizens", "ayushman card 70 years", "ayushman card cghs", "ayushman card echs",
                  "ayushman card private insurance", "free health insurance senior citizen", "pmjay 70 plus", "70 saal ayushman card"],
        h1=f"Can my parent get the Ayushman card at {A}?",
        lede=f"Yes, everyone aged {A} or older can, rich or poor. It gives up to {C5} of hospital cover a year. People with CGHS, ECHS or another government scheme must choose one. Check here.",
        form=form, script="t/ayushman-70.js", css=CSS, data=RULE, layout="stack",
        example={"sr_age": "72", "has": "priv"},
        empty="Enter the person’s age.",
        out_title="What they can get",
        next=[("life-certificate-due-checker", "Pensioner? When the life certificate is due", "en"),  # round-111
              ("health-insurance-cover-calculator", "Is the family’s health cover enough?"),
              ("health-insurance-80d-calculator", "Tax saved on a parent’s health premium"),
              ("senior-doorstep-banking", "Can’t go to the bank? Ask for services at home", "en"),
              ("parents-tax-concierge", "Handle a parent’s taxes", "en")],
        assume="Based on the government’s notes read on 28 December 2026. The age is counted in full years.",
        small="Information, not advice. TaxBachat is not a government site, does not make cards, and is not connected with the scheme. The scheme authority decides.",
        sections=[
            ("Beware of scams", ui.bullets([
                "This page does not make the card. No one from TaxBachat will ever call you.",
                "Never tell a caller an OTP, PIN or bank details, whatever they say about the card.",
                "Do not open a card link sent by SMS or WhatsApp, or install an app from it.",
                "If someone asks for money to make the card or to keep it running, stop. Call 14555 yourself and ask.",
                "Money gone? Call 1930 at once, and report it on cybercrime.gov.in."])),
            ("A worked example", f"<p>Leela is 72. She has a private policy of {inr(300000)}.</p>" + ui.bullets([
                f"She is over {A}, so she can get the card. Her income does not matter.",
                "She can keep the private policy too. It does not stop her.",
                f"The card gives up to <b>{C5}</b> a year for hospital stays. Her husband is 74, so they share this {C5}."])),
            ("Do they have to choose?", ui.table(["Cover they have now", "What the rule says"], [
                ["None", f"Up to {C5} a year, shared in the family by those {A} or older"],
                ["Family Ayushman card (PM-JAY)", f"An extra {C5} a year. They need not share it with anyone under {A}"],
                ["CGHS, ECHS, Ayushman CAPF, or another government scheme", "Choose one: keep it, or take this"],
                ["ESI", "Can have both"],
                ["Private health insurance", "Can have both"]], "ay7-t")),
            ("Before giving up CGHS or ECHS", "<p>Do not switch in a hurry. This card is for hospital stays. Ask the CGHS or ECHS office:</p>" + ui.bullets([
                "If we switch, can we come back? We could not find a rule on this.",
                "What happens to doctor visits and monthly medicines?",
                "Does the switch affect the husband or wife too?",
                "Which nearby hospitals take each scheme?"])),
            ("How to get the card", ui.bullets([
                "At a hospital that is part of the scheme: ask at its Ayushman desk. This is easiest if they do not use a smartphone.",
                "On a phone: use the Ayushman App from the official app store.",
                "On a computer: type beneficiary.nha.gov.in yourself.",
                "They will need their Aadhaar for the ID check there. Give it only at these places. This page never asks for it.",
                "Questions: call 14555, free, at any hour. Or give a missed call to 1800-110-770."])),
            ("What it covers", ui.bullets([
                "Treatment that needs a hospital, without paying first, at hospitals that are part of the scheme. This works in every state.",
                f"Costs up to {R['pre']} days before the stay, and medicines and care up to {R['post']} days after.",
                "Ask before you go in: call the hospital and check that it takes the card for this treatment."])
             + "<p>Ordinary doctor visits and daily medicines are not part of the hospital packages we read about. Keep some money aside for them.</p>"),
            ("Questions", ui.faq([
                (f"My father is 69. Can he apply now?", f"Not for this card. He can once he turns {A}. If the family already has an Ayushman card, he may be covered by that today."),
                ("We have a good income. Do we still get it?", "Yes. Income does not matter for this card."),
                ("Should we stop the private policy?", "Think hard first. The card works only at hospitals in the scheme, and buying a new policy at this age can be hard."),
                ("My mother has a state government scheme.", "The rule says people in other government health schemes choose one. It names CGHS, ECHS and Ayushman CAPF. For a state scheme, ask at 14555."),
                ("Do my parents get 5 lakh each?", f"In a family without PM-JAY, no: it is {C5} for the family’s members aged {A} or older together. In a PM-JAY family, ask at 14555 how two people share the extra cover."),
                ("Is there a last date?", "We found none. The government was still reporting new cards in December 2026."),
                ("Is anything I type sent anywhere?", "No. It stays in your browser."),
            ])),
            ("What we read, and what to confirm", "<p>We read the government’s press notes listed below. We could not open the scheme’s own site. "
             f"<b>Confirm at 14555 or at the hospital’s Ayushman desk.</b> For health premiums and tax, see the {t('health-insurance-80d-calculator', '80D calculator')}.</p>"),
        ],
        sources=SRC, verified=VERIFIED,
    )]
