"""Can my child have a bank account, and who runs it? (round 95 F34, English only). Script: static/t/minor-bank.js. Tests: tests/minor_bank.json. CSS prefix: mb-.

Read on www.rbi.org.in on 27 and 28 December 2026: Responsible Business Conduct Directions, 2025, part on "Opening of bank accounts in the names of minors", in seven versions with the same rules.
Commercial banks (id=13140, updated 1 October 2026), quotes and paragraphs:
  186 "applicable from July 1, 2025. Minors of any age may be allowed to open and operate savings and term deposit accounts through their natural or legal guardian. They may also be allowed to open
    such accounts with mother as guardian" (RBI's 1976 letter: "whenever such requests are received", fixed and savings accounts only);
  187 "Minors above such an age limit not less than 10 years and up to such amount and such terms as may be fixed by a bank keeping in view its risk management policy, may be allowed to open and operate
    savings / term deposit accounts independently, if they so desire, and such terms shall be duly conveyed to the account holder";
  188 "On attaining the age of majority, fresh operating instructions and specimen signature of the account holder shall be obtained ... if the account is operated by the guardian, the balance shall
    be got confirmed. A bank shall take advance action";
  189 "free to offer additional banking facilities like internet banking, ATM / debit cards, cheque book"; 190 "not allowed to be overdrawn and that they always remain in credit balance"; 191 KYC;
  86 to 91 Basic Savings Bank Deposit account: "without any requirement of minimum balance", one per person; 88 covers accounts "opened by or operated on behalf of minors" (186 to 191 apply).
  Others, first and last paragraph: small finance 13108 (186 to 191), payments 13089 (123 to 128), local area 13063 (30 to 35), regional rural 13039 (229 to 234), urban co-operative 13013 (117 to 122),
  rural co-operative 12987 (166 to 171).
Know Your Customer Directions, 2025 (13141, updated 27 November 2026): 23 papers for "an individual" (Aadhaar or another officially valid document; "PAN ... or Form No. 60"); the minor clause: "the bank
  shall obtain fresh photographs upon their becoming a major and, at that time, shall ensure that CDD documents as per the current CDD standards are available". The same clause is in 13109, 13090, 13064,
  13040, 13014 and 12988. No separate list of papers for a child or a guardian was found.
Majority Act, 1875, section 3 (India Code): "on his completing the age of eighteen years and not before"; "deemed to have attained majority at the beginning of the eighteenth anniversary of that day".
The list of RBI circulars to 22 December 2026 showed no later change to these parts.
NOT read: guardianship law (who is a natural or legal guardian); any bank's own age, amount or card limits."""
from tools.minor_own_income import ACT
from tools.unclaimed_money import RBC

SLUG = "minor-bank-account-rules"
VERIFIED = "2026-12-28"

# Lowest age at which a bank may let a child run an account alone; age of majority. Paragraphs in the docstring; VERIFY.md has the row.
AGE = dict(self=10, major=18)

DIR = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id="
_R = "Reserve Bank of India: {} – Responsible Business Conduct Directions, 2025, updated on {}, paragraphs {}"
CB = (_R.format("Commercial Banks", "1 October 2026", "86 to 91 and 186 to 191"), RBC[1])
SFB = (_R.format("Small Finance Banks", "1 October 2026", "186 to 191"), DIR + "13108")
PB = (_R.format("Payments Banks", "1 October 2026", "123 to 128"), DIR + "13089")
LAB = (_R.format("Local Area Banks", "1 October 2026", "30 to 35"), DIR + "13063")
RRB = (_R.format("Regional Rural Banks", "1 July 2026", "229 to 234"), DIR + "13039")
UCB = (_R.format("Urban Co-operative Banks", "1 July 2026", "117 to 122"), DIR + "13013")
RCB = (_R.format("Rural Co-operative Banks", "1 July 2026", "166 to 171"), DIR + "12987")
KYC = ("Reserve Bank of India: Commercial Banks – Know Your Customer Directions, 2025, updated on 27 November 2026, paragraph 23 and the rule for customers who were minors", DIR + "13141")
MAJ = ("Majority Act, 1875 (India Code): section 3, adult at eighteen", "https://indiacode.gov.in/handle/123456789/535379")

CSS = (".mb-l{margin:6px 0 0;padding-inline-start:20px}.mb-l li{margin:4px 0}.mb-m{width:100%;font:inherit;min-height:13em}"
       ".tt.mb-t th,.tt.mb-t td{text-align:start;white-space:normal}")


def tools(ui):
    sel, t = ui.sel, ui.tool
    lo, hi = AGE["self"], AGE["major"]
    form = (ui.fs("Your child",
                  sel("age", "Child’s age", [("pick", "Choose"), ("u10", f"Under {lo}"), ("teen", f"{lo} to {hi - 1}"), ("adult", f"{hi} or older")])
                  + sel("run", "Who should run the account?", [("par", "A parent or guardian"), ("kid", "The child, alone")])
                  + sel("acc", "Is there an account already?", [("new", "No, we want to open one"), ("par", "Yes, a parent or guardian runs it"), ("kid", "Yes, the child runs it")]))
            + ui.opt("More details",
                     ui.date("dob", "Child’s date of birth", "For exact dates. Used instead of the age above")
                     + sel("grd", "Who will sign for the child?", [("fa", "Father"), ("mo", "Mother"), ("law", "A guardian named by a court or by law"), ("rel", "Grandparent or other relative")])
                     + sel("use", "What is the money?", [("gift", "Gifts, pocket money or savings from parents"), ("work", "The child’s own earnings, such as acting or sport"), ("sch", "A scholarship or government benefit")])))
    return [dict(
        slug=SLUG, group="family", order=46, who=["parent"],
        name="Child’s bank account rules",
        title="Can my child have a bank account? Rules by age",
        blurb="See who can run a child’s bank account at each age, what papers to take, and what must be done at 18.",
        keywords=["minor bank account", "child bank account", "can my child open bank account", "minor account 10 years", "minor savings account rules", "minor turned 18 bank account",
                  "mother as guardian bank account", "kids savings account", "minor atm card", "bacche ka bank account"],
        h1="Can my child have a bank account, and who runs it?",
        desc=f"Can your child open a bank account? See who can run it below {lo}, from {lo} to {hi - 1} and at {hi}, which papers to take, and whose income the interest is.",
        lede=f"Yes, at any age. A parent or guardian runs it for a young child. From age {lo}, a bank may let the child run it alone. At {hi}, the account must be updated in the child’s own name and signature.",
        form=form, script="t/minor-bank.js", scripts=("t/eq-common.js",), css=CSS, data=AGE,
        example={"age": "teen", "run": "kid", "acc": "new"},
        empty="Choose the child’s age.",
        out_title="Your child’s account",
        next=[("child-income-clubbing-calculator", "Whose income is the interest? Work out the tax", "en"),
              ("minor-disabled-or-talent-income-checker", "The child earns money of their own", "en"),
              ("child-turns-18-checklist", "Child turning 18? The full list, by date", "en"),  # round-98
              ("kyc-update-due-checker", "When the bank needs new KYC papers", "en"),
              ("bank-complaint-escalation", "Bank says no? How to complain", "en")],
        assume="Savings accounts and fixed or recurring deposits in a bank in India, for a child who lives in India. Post office accounts, demat accounts and accounts for a child living abroad have their own rules.",
        small="Information, not advice. Not connected with RBI or any bank.",
        sections=[
            ("A worked example", f"<p>Kabir is 12. He wants to run his own savings account and use a card.</p>" + ui.bullets([
                f"He is over {lo}, so a bank <b>may</b> let him run it alone. The bank can set a higher age and a limit on the money.",
                "The bank also decides if he gets a card. RBI allows it but does not order it.",
                "If his bank says no, his mother or father can open it and run it for him.",
                f"On his {hi}th birthday he becomes an adult. He gives a new signature, a new photo and his KYC papers."])),
            ("The rules by age", ui.table(["Age", "Who can run it", "Good to know"], [
                [f"Under {lo}", "A parent or legal guardian", "Can be opened at any age, even for a baby"],
                [f"{lo} to {hi - 1}", "A parent or guardian, or the child alone if the bank agrees", "The bank sets its own age, amount and terms, and must tell you"],
                [f"{hi} or older", "The child, now an adult", "New signature, photo and KYC papers"]], "mb-t")
             + "<p>These are RBI’s rules since 1 July 2025. They are the same for big banks, small finance banks, payments banks, regional rural banks and co-operative banks.</p>"),
            ("What the bank must and may do", ui.bullets([
                "<b>The mother can be the guardian</b> for savings accounts and fixed deposits. RBI has told banks this since 1976, even when the father is alive.",
                "<b>The balance can never go below zero.</b> No overdraft is allowed on a child’s account.",
                "<b>Card, cheque book and net banking</b> are the bank’s choice.",
                "<b>Worried about a minimum balance?</b> Ask for a Basic Savings Bank Deposit account. It has none, and children can have one. A person can have only one such account."])),
            ("Papers to take", "<p>RBI has no separate list for children that we could find. The bank does its normal identity check, so ask it first. These are often useful:</p>" + ui.bullets([
                "The child’s birth certificate and Aadhaar, if there is one.",
                "The guardian’s Aadhaar, passport or other identity and address proof.",
                "PAN, or the bank’s declaration for someone with no PAN.",
                "Photos of the child and the guardian.",
                "The court order or other proof, if the guardian is not a parent."])),
            (f"At {hi}: do not let the account get stuck", ui.steps([
                ("Go to the bank in the birthday month", "The bank should remind you ahead of time. Do not wait for it."),
                ("Give a new signature and instructions", "From then on the account is run by the new adult, not the parent."),
                ("Agree on the balance", "If a parent ran the account, the new adult confirms how much is in it."),
                ("Give a new photo and KYC papers", "In their own name. The bank may do KYC again.")])),
            ("Is there tax on the interest?", f"<p>Usually it is added to the income of the parent who earns more, not the child’s, until the child is {hi}. Money the child earns by their own work or talent is treated differently, and so is the income of a "
             "child with certain disabilities. Work it out with the " + t("child-income-clubbing-calculator", "child income calculator") + ".</p>"),
            ("Questions", ui.faq([
                (f"My child is {lo}. Must the bank say yes to a child-run account?", f"No. RBI says the bank’s age limit can’t be lower than {lo}. A bank may choose a higher one."),
                ("Can a grandparent open it?", "The rule speaks of a natural or legal guardian. A grandparent may need proof of being the legal guardian. A grandparent can still give money to the child."),
                ("Can the child take a loan or overdraft on it?", "No overdraft. The account must always have money in it or be at zero."),
                ("Does the parent lose control at 18?", "Yes. The money is the child’s, and the bank needs the new adult’s own instructions."),
                ("Is this the same as Sukanya Samriddhi or PPF?", "No. Those are government schemes with their own rules on age and guardians."),
                ("Is anything I type sent anywhere?", "No. The answer is made in your browser."),
            ])),
        ],
        sources=[CB, SFB, PB, LAB, RRB, UCB, RCB, KYC, MAJ, ACT], verified=VERIFIED,
    )]
