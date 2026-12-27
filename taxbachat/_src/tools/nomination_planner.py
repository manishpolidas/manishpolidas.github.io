"""Which accounts have no nominee, and do the shares add up? (round 89 E16, English only). Script: static/t/nominee-plan.js.
Tests: tests/nomination_planner.json. Every field is data-nosave and data-noshare: names stay on the page and go only on the visitor's own print.

Read on 27 December 2026:
  Banks. Banking Laws (Amendment) Act, 2025, sections 10 to 13 (India Code handle 123456789/617030), in force from 1 November 2025
  (PIB PRID 2181734): section 45ZA "one or more persons not exceeding four, either successively or simultaneously"; 45ZA(1B) the nomination "shall explicitly
  state the proportion of amount of deposit in percentage", "in respect of the whole amount", and one that does not "shall be invalid"; a dead nominee's share
  "as if nomination had not been made in respect of that portion"; 45ZC and 45ZE (safe custody, lockers) "not exceeding four, successively"; 45ZG order.
    45ZA(4) proviso: payment does not affect "the right or claim which any person may have against the person to whom any payment is made" (handle 524070).
    RBI Responsible Business Conduct Directions, 2025 (BS_ViewMasDirections.aspx?id=13140): 275 acknowledgment "within three working days"; 277, 278 passbook;
    284(3) paid "as a trustee of the legal heirs"; 285 joint accounts.
  Government savings schemes. Government Savings Promotion Act, 1873, section 4: "as an owner or a trustee, and to the extent, as may be specified by the depositor"
    (handle 536114). General Rules, 2018, rule 14 "not exceeding four individuals"; rule 15(3) equal if no share, 15(4) dead nominee's share to the others
    (handle 509603, as first notified on 5 October 2018; later changes not checked).
  Demat and mutual funds. SEBI circular of 29 May 2026 (HO/OIAE/OIAE_IAD-3/P/CIR/2026/12676), from 1 September 2026: "up to 3 nominees"; share optional, equal
    if not given; optional for joint holdings; supersedes the January 2025 circular and the others it lists.
  Life insurance. Insurance Act, 1938, section 39(7) (handle 517756): parents, spouse and children named by a person on their own life "shall be beneficially entitled"
    "unless it is proved" otherwise; section 39 sets no number.
Not read: EPF, NPS, company shares held on paper, court rulings on nominee against heir. The page says so."""

SLUG = "nomination-planner"
VERIFIED = "2026-12-27"

# How many nominees, and which ways of naming them, by kind of account. most=0: no limit read. mode: both, order (one after another only), share.
KINDS = [
    ("bank", "Bank account or deposit", 4, "both"), ("lock", "Bank locker or safe custody", 4, "order"),
    ("gov", "PPF, post office or other government savings", 4, "share"), ("mf", "Demat account or mutual fund", 3, "share"),
    ("life", "Life insurance", 0, "share"), ("oth", "PF, NPS or anything else", 0, "share"),
]

AMD = ("India Code: Banking Laws (Amendment) Act, 2025, sections 10 to 13", "https://indiacode.gov.in/handle/123456789/617030")
PIB = ("Press Information Bureau: nomination rules for banks from 1 November 2025", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2181734")
RBI = ("Reserve Bank of India: Commercial Banks – Responsible Business Conduct Directions, 2025, paragraphs 264 to 286", "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13140")
GSA = ("India Code: Government Savings Promotion Act, 1873, section 4", "https://indiacode.gov.in/handle/123456789/536114")
GSR = ("India Code: Government Savings Promotion General Rules, 2018, rules 14 and 15", "https://indiacode.gov.in/handle/123456789/509603")
SEBI = ("SEBI: nomination in demat accounts and mutual fund folios, 29 May 2026",
        "https://www.sebi.gov.in/legal/circulars/may-2026/ease-of-doing-investments-modified-norms-for-nomination-in-demat-accounts-and-mutual-fund-folios_101703.html")
INS = ("India Code: Insurance Act, 1938, section 39", "https://indiacode.gov.in/handle/123456789/517756")

CSS = (".tt.np-t th,.tt.np-t td{text-align:start;white-space:normal;vertical-align:top;overflow-wrap:anywhere}.np-l{margin:6px 0 0;padding-inline-start:20px}.np-l li{margin:4px 0}"
       "@media print{.np-t tr{break-inside:avoid}}")


def tools(ui):
    fs, fld, sel, chk = ui.fs, ui.fld, ui.sel, ui.chk
    row = (sel("npk_{i}", "Kind of account", [(k, n) for k, n, *_ in KINDS])
           + fld("npl_{i}", "Your name for it", "Not the account number", "Savings, main branch", kind="text")
           + sel("nps_{i}", "Is a nominee registered?", [("yes", "Yes"), ("no", "No"), ("ns", "Not sure")])
           + fld("npn_{i}", "Nominees, with shares if set", "Put a comma between people", "Asha 60, Ravi 40", kind="text")
           + sel("npo_{i}", "If more than one, how?", [("tog", "Together, each with a share"), ("ord", "One after another"), ("dk", "Not sure")])
           + chk("npm_{i}", "A nominee is under 18")
           + chk("npc_{i}", "Family has changed since", "A marriage, birth, separation or death"))
    form = (ui.rep("np", "Your accounts, lockers and policies", row, label="Account", add="Add another account", least=1, most=25,
                   note="Nothing here is saved or sent. Do not type account numbers.")
            + fs("Before you print", fld("npd", "Name for the top of the sheet", "Optional", "Our family", kind="text")))
    # Never saved, never in a link. Text fields already carry data-noshare.
    form = form.replace("<input ", "<input data-nosave ").replace("<select ", "<select data-nosave data-noshare ").replace('type="checkbox"', 'type="checkbox" data-noshare')
    return [dict(
        slug=SLUG, group="family", order=74, who=["salaried", "biz", "senior"],
        name="Nominee check for all your accounts",
        title="Nominee check: accounts, lockers, shares",
        blurb="List your accounts and who is named on each. See which have no nominee, which shares do not add up, and print one sheet.",
        keywords=["nominee", "how many nominees", "bank nominee rules", "4 nominees bank account", "add nominee", "nominee vs legal heir", "nominee share percentage",
                  "demat nominee", "mutual fund nominee", "locker nominee", "nomination form", "nominee kaise jode"],
        h1="Check the nominees on all your accounts",
        desc="List your bank accounts, lockers, funds and policies to see which have no nominee, whether the shares add up to 100, and how many nominees each allows.",
        lede="A nominee is the person the bank or fund deals with if you die. List what you have and who is named. You get a list of gaps to fix and a sheet to print for your family.",
        form=form, script="t/nominee-plan.js", css=CSS, layout="stack",
        data={"kinds": {k: {"name": n, "most": m, "mode": o} for k, n, m, o in KINDS}},
        example={"npk_0": "bank", "npl_0": "Savings, main branch", "nps_0": "yes", "npn_0": "Asha 60, Ravi 30", "npo_0": "tog",
                 "npk_1": "lock", "npl_1": "Locker", "nps_1": "no", "npk_2": "mf", "npl_2": "Mutual funds", "nps_2": "yes", "npn_2": "Asha"},
        empty="Choose if a nominee is registered, and enter the names.",
        out_title="Your nominee list",
        next=[("family-emergency-tax-file", "Write down where every paper is kept", "en"),
              ("legal-heir-share-calculator", "No will? Who gets how much", "en"),
              ("bank-claim-after-death", "How a family claims a bank account", "en"),
              ("family-money-talk-sheet", "Questions to ask your family, one at a time", "en")],
        assume="Checks what you typed against the rules listed below. Only the bank, fund or insurer can tell you what is on its record.",
        small="Information, not advice. A nomination is not a will. See a lawyer about who should own what.",
        sections=[
            ("A worked example", "<p>Sunita’s savings account names Asha for 60 and Ravi for 30. That is only 90. For a bank deposit shared together, the shares must cover the whole amount, or the nomination is not valid. "
             "She changes Ravi’s share to 40, and names someone for her locker, which had nobody. Her mutual funds name Asha alone, which is fine.</p>"),
            ("How many nominees you can name", ui.table(["Account", "How many", "How they share"], [
                ["Bank account or deposit", "Up to 4", "Together with fixed shares adding to 100, or one after another"],
                ["Bank locker or safe custody", "Up to 4", "One after another only"],
                ["PPF, post office and other government savings", "Up to 4", "You give each a share. If you do not, it is split equally"],
                ["Demat account or mutual fund", "Up to 3, from 1 September 2026", "Shares are optional. If you give none, it is split equally"],
                ["Life insurance", "The Act sets no number", "Ask the insurer how it records shares"],
                ["PF, NPS and others", "We have not checked", "Look at your account online or ask the office"],
            ], "np-t") + "<p>You may read that funds and demat accounts allow more than three. A SEBI circular of 29 May 2026 replaced the older ones. The government savings rule is the 2018 one as first issued; we have not checked for later changes.</p>"),
            ("Does the nominee own the money?", ui.bullets([
                "<b>Bank:</b> not by being the nominee alone. The Reserve Bank’s rules say the bank pays a nominee as a trustee for the legal heirs, and others can still claim from the nominee.",
                "<b>Government savings:</b> you choose. The form asks if each nominee takes the money as owner, or as trustee for your heirs.",
                "<b>Life insurance on your own life:</b> the Insurance Act says parents, a spouse or children you name are entitled to the money for themselves, unless your own right to the policy did not allow it.",
                "<b>Demat, funds, PF, NPS and others:</b> we have not confirmed this. Do not assume either way.",
            ]) + "<p>We have not read court rulings on nominees and heirs, so take this as what the written rules say. Write a will if you want to be clear, and "
             + ui.tool("legal-heir-share-calculator", "see who the heirs may be without one") + ".</p>"),
            ("Questions", ui.faq([
                ("Together or one after another: what is the difference?", "Together means each person gets their share. One after another means only the first living person on the list is paid, and the next is there in case the first has died."),
                ("What if one nominee dies before me?", "Change the nomination. In a bank deposit shared together, that person’s share is treated as having no nominee. In government savings, it goes to the other nominees."),
                ("Can I name a child?", "Yes for bank deposits, government savings and life insurance. You can also name an adult to receive the money while the child is under 18, so fill that part of the form."),
                ("How do I know it was recorded?", "A bank must acknowledge a nomination within three working days, and show the nominee’s name in the passbook or statement."),
                ("Are the names saved?", "No. They stay on this page until you close it or press Start again, and are left out of links and of the text you copy. They do appear on the sheet you print, so keep that safe."),
            ])),
        ],
        sources=[AMD, PIB, RBI, GSA, GSR, SEBI, INS], verified=VERIFIED,
    )]
