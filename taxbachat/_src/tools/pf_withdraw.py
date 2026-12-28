"""PF withdrawal check: how much of the EPF balance can come out for a reason, and what must stay.
Script: static/t/pf-withdraw.js. Tests: tests/pf_withdraw.json. See _src/TOOLS.md and the round-85 row in VERIFY.md.

RULE holds every figure. Read on pib.gov.in on 27 December 2026:
  PRID 2179689 (15 Oct 2025): "75% PF balance ( that includes employer and employee contribution and interest earned) can be
    withdrawn immediately. Remaining 25% can also be withdrawn after one year. Full withdrawal of the entire PF balance ... is
    also allowed in case of retirement after attaining 55 years of service, permanent disability, incapacity to work,
    retrenchment, voluntary retirement or leaving India permanently etc."
  PRID 2330727 (31 Oct 2026): "permits eligible members to withdraw up to 75% of their PF balance ... The minimum service
    requirement has been standardised at 12 months"; 10 withdrawals for education, 5 for marriage.
  PRID 2338667 (19 Nov 2026): the board approved a cut "from existing 25% to 10%" and "from 12 months to 2 months".
NOT read: the gazetted EPF Scheme, 2026, or any notification of the November change. So 25% / 12 months is the headline and
10% / 2 months is shown beside it as not confirmed. When the change is seen notified, set keep and wait here and reword."""

VERIFIED = "2026-12-27"
SLUG = "pf-withdrawal-eligibility-checker"
RULE = dict(keep=25, wait=12, keepNew=10, waitNew=2, service=12, edu=10, wed=5)
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="


def tools(ui):
    fld, sel, fs, opt, t = ui.fld, ui.sel, ui.fs, ui.opt, ui.tool

    def count(*a, **k):   # a count, so no "₹24" readout under it
        return ui.fld(*a, **k).replace('<input type="text"', '<input type="text" data-nowords', 1)

    form = (
        fs("Why you need it",
           sel("pf_why", "Reason", [("ill", "Illness"), ("edu", "Education"), ("wed", "Marriage"), ("home", "House"),
                                    ("any", "Another reason, or I’d rather not say"), ("job", "I have lost or left my job"),
                                    ("ret", "Retiring at 55 or later"), ("dis", "Permanent disability, or cannot work"),
                                    ("cut", "Retrenched, or took voluntary retirement"), ("abr", "Leaving India for good")], pick="ill")
           + count("pf_svc", "Months as a PF member", "5 years is 60", "36")
           + count("pf_idle", "Months without a job", "Only if you have lost or left your job", ""))
        + fs("Your PF balance",
             fld("pf_ee", "Your own share", "Employee share with interest, from your passbook", "2,00,000")
             + fld("pf_er", "Your employer’s share", "Employer share with interest. Leave out the pension (EPS) part", "1,00,000"))
        + opt("Add what you need, and past withdrawals",
              fld("pf_need", "Money you need", "", "1,50,000")
              + count("pf_used", "Times you have withdrawn for this reason", "For education or marriage only", "0"))
    )
    return [dict(
        slug=SLUG, group="money", order=49,
        name="PF withdrawal checker",
        title="PF withdrawal checker: how much can I take out?",
        blurb="How much PF you can take out now for illness, marriage, a house or job loss, and how much has to stay.",
        desc="How much PF can you withdraw for illness, marriage, education, a house or job loss? See the amount you can ask for "
             "now and what must stay.",
        keywords=["pf withdrawal", "epf withdrawal", "pf advance", "pf for marriage", "pf for house", "pf after leaving job", "minimum balance",
                  "pf kaise nikale", "pf kitna nikal sakte hain", "epfo", "partial withdrawal"],
        h1="How much PF can I withdraw?",
        lede="Pick your reason, then enter how long you have been a member and your balance. You see how much you can ask for now, how "
             "much has to stay, and when the rest can come out.",
        form=form, script="t/pf-withdraw.js", data=RULE,
        example={"pf_why": "wed", "pf_svc": "36", "pf_ee": "200000", "pf_er": "100000", "pf_need": "150000"},
        empty="Enter your months as a member and your PF balance.",
        out_title="What you can take out",
        small="Information, not advice. Not connected with EPFO or the government. EPFO decides each claim.",
        next=[("epf-withdrawal-tax-calculator", "Is the withdrawal taxed? TDS and tax"),
              ("pf-claim-rejected", "PF claim rejected? What to fix first", "en"),  # round-104
              ("job-loss-path", "Lost your job? How long your money will last", "en"),  # round-90
              ("epf-passbook-reconciler", "Check your passbook balance", "en"),
              ("fd-break-or-loan-calculator", "Break an FD or take a loan instead", "en")],
        assume="Uses the rule as the Press Information Bureau described it on 31 October 2026: 12 months of membership, up to 75% out, 25% "
               "stays. A cut to 10% was approved on 19 November 2026; we could not confirm it is in force.",
        sections=[
            ("How it works", ui.steps([
                ("A year as a member", "You need 12 months of PF membership for any part withdrawal, whatever the reason."),
                ("Up to three-quarters can come out", "That counts your share, your employer’s share and the interest. The other quarter stays."),
                ("If you lose your job", "You can take 75% at once. The rest can come out after 12 months without a job."),
                ("Sometimes all of it", "Retiring at 55 or later, permanent disability, being retrenched, voluntary retirement or leaving India for "
                 "good: the whole balance can come out."),
            ])),
            ("A worked example", "<p>You have been a member for 36 months. Your share is ₹2,00,000 and your employer’s is ₹1,00,000, so the balance "
             "is ₹3,00,000. You need ₹1,50,000 for a wedding.</p>" + ui.bullets([
                 "Must stay: ₹3,00,000 × 25% = ₹75,000.",
                 "You can ask for: ₹3,00,000 − ₹75,000 = <b>₹2,25,000</b>. Your ₹1,50,000 fits.",
                 "If the 10% rule is in force when you claim: ₹30,000 stays and you can ask for ₹2,70,000."])),
            ("Is it 25% or 10%?", "<p>News reports differ, so we went to the government’s own press notes. In October 2025 the EPF board decided that "
             "25% must stay. A note of 31 October 2026 still said up to 75% can come out. On 19 November 2026 the board approved a cut to 10%, "
             "and a wait of 2 months in place of 12 after losing a job.</p><p>A board decision usually needs a government notification before "
             "it applies. We did not find one, and we could not open the text of the EPF Scheme, 2026 itself. So we lead with 25% and show 10% beside it. "
             "EPFO’s member site will show the amount you can claim today.</p>"),
            ("What to keep ready", ui.bullets([
                "<b>Papers:</b> the October 2025 note says part withdrawals need no documents. EPFO can still ask, so keep your bills or letters.",
                "<b>Reason:</b> under “special circumstances” you do not have to give one.",
                "<b>How often:</b> up to 10 times for education and 5 for marriage. We did not find an official count for the other reasons.",
                "<b>Changing jobs?</b> You can move the PF to your new employer instead. It keeps growing and keeps your five years of service running for tax.",
            ])),
            ("Questions", ui.faq([
                ("Can I take my employer’s share too?", "Yes. The 75% covers both shares and the interest."),
                ("Can I take out my pension (EPS) money here?", "No, this page covers only the PF. Pension money has its own rules and a longer wait."),
                ("I have under 12 months and lost my job. What then?", "The official notes do not settle this, so ask EPFO. After 12 months without a job, "
                 "the full balance can come out."),
                ("Will I pay tax?", f"Often not after five years of service. Before that, tax and TDS can apply: see the {t('epf-withdrawal-tax-calculator', 'EPF withdrawal tax calculator')}."),
                ("Is my balance sent anywhere?", "No. The sum runs in your browser."),
            ])),
        ],
        sources=[
            ("PIB, 31 October 2026: India’s social security coverage (75%, 12 months, 10 and 5 withdrawals)", PIB + "2330727"),
            ("PIB, 19 November 2026: EPF board’s 240th meeting (approves 25% to 10%, and 12 months to 2)", PIB + "2338667"),
            ("PIB, 15 October 2025: labour ministry on the EPF withdrawal changes (job loss, full withdrawal)", PIB + "2179689"),
            ("PIB, 13 October 2025: EPF board’s 238th meeting (three categories, 25% kept back)", PIB + "2178522"),
        ],
        verified=VERIFIED, who=["salaried"],
    )]
