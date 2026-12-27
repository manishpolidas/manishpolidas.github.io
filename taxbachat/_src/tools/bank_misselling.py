"""Insurance or another product pushed on you by a bank: is it mis-selling? (round 93 F5, English only). Script: static/t/bank-misselling.js.
Tests: tests/bank_misselling.json.

Read on www.rbi.org.in on 27 December 2026:
  NEW, "These Directions shall come into effect from January 1, 2027". Responsible Business Conduct amendment directions of 15 June 2026, one for each
  kind of lender: commercial 13485 (RBI/2026-27/115), small finance 13486, payments 13487, local area 13488, regional rural 13489, urban co-operative
  13490, rural co-operative 13491, All India Financial Institutions 13492, NBFCs 13493; housing finance companies 13494 (157A applies the NBFC paragraphs).
  Same words in all for what is used here (commercial numbering):
    4(20A) mis-selling: (i) "neither suitable nor appropriate in view of the customer's profile ... notwithstanding her / his explicit consent"; (ii)
      "without providing correct or complete information or by giving misleading information"; (iii) "without customer's explicit consent"; (iv)
      "Compulsory bundling"; (v) anything the product's own regulator calls mis-selling;
    4(6A) compulsory bundling: one product "conditional upon" another, "whether own or third-party"; 85G consent, several products on one form each
      "clearly enumerated"; 85V if the third-party product is "a risk mitigant, the customer shall be provided the option to purchase the same from any
      TPPS Provider"; a voluntary or free package is not bundling; 85W no purchase "out of any loan facility ... without her / his explicit consent" (not in
      the payments bank text); 85T signed copy given to the customer;
    85Z complaint "within the timeline specified by the respective financial sector regulators. In cases where no such timeline has been specified ...
      within 30 days of receiving the signed copy of the terms and conditions / agreement. In cases where mis-selling ... is established, the bank shall refund
      the entire amount paid by the customer ... cancellation of the sale, wherever applicable ... also compensate the customer, for any loss ... as per
      its approved policy".
  OLD, before 1 January 2027, Undertaking of Financial Services Directions, 2025 (28 November 2025), insurance only: commercial 61(5) (id=13162, bank as
  corporate agent) and small finance (13130) "shall not follow any restrictive practices of forcing a customer to either opt for products of a specific insurance company or link sale of
  such products to any banking product"; regional rural (13058) and rural co-operative (13007) the same two points; urban co-operative (13033) and NBFC
  (12961) no forcing of one insurer; housing finance (12961) both. No refund rule or 30-day window was found in them.
Not read: time limits and free-look rules of IRDAI, SEBI and PFRDA (irdai.gov.in not reachable), so the page asks the visitor for the days printed in the papers;
circulars before 28 November 2025; any lender's own policy; whether 85Z reaches a sale made before 2027."""
from tools.bank_complaint import OMB

SLUG = "bank-mis-selling-refund"
VERIFIED = "2026-12-27"

# ---- RBI figures, each with its paragraph in the docstring. VERIFY.md has the row.
RULE = dict(newFrom="2027-01-01", days=30, textFrom="2025-11-28", wait=OMB["wait"])   # commencement; 85Z

_N = "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id="
SRC = [
    ("Reserve Bank of India: Commercial Banks – Responsible Business Conduct, Second Amendment Directions, 2026 (RBI/2026-27/115, 15 June 2026), paragraphs 4(20A) and 85A to 85ZA", _N + "13485"),
    ("Reserve Bank of India: the same rule for finance companies (NBFCs), Second Amendment Directions, 2026", _N + "13493"),
    ("Reserve Bank of India: the same rule for housing finance companies, Second Amendment Directions, 2026", _N + "13494"),
    ("Reserve Bank of India: Commercial Banks – Undertaking of Financial Services Directions, 2025, paragraph 61 (before 2027)", "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13162"),
    ("Reserve Bank of India: Non-Banking Financial Companies – Undertaking of Financial Services Directions, 2025 (before 2027)", "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12961"),
]

CSS = (".ms-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;"
       "overflow-wrap:anywhere;text-align:start}"
       "@media screen{:root[data-skin=editorial] .out .ms-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".tt.ms-t th,.tt.ms-t td{text-align:start;white-space:normal}"
       ".ms-l{margin:6px 0 0;padding-inline-start:20px}.ms-l li{margin:4px 0}")


def tools(ui):
    fs, fld, sel, seg, date = ui.fs, ui.fld, ui.sel, ui.seg, ui.date
    D, W = RULE["days"], RULE["wait"]
    NY = [("no", "No"), ("yes", "Yes")]
    form = (fs("What you were sold",
               sel("co", "Who sold it to you?", [("bank", "A bank"), ("nbfc", "A finance company (NBFC)"), ("hfc", "A housing finance company"),
                                                ("dir", "An insurance agent, broker or other seller, not through a bank or lender")])
               + sel("prod", "What was it?", [("ins", "Insurance"), ("mf", "Mutual fund"), ("pen", "Pension product"), ("card", "Credit card"), ("own", "Something else from the bank or lender")])
               + fld("paid", "How much have you paid for it?", "In all, so far", "25,000")
               + date("sd", "Date it was sold", "The rule depends on this")
               + date("rd", "Date you got your signed copy", "Leave blank if you never got one"))
            + fs("How it was sold",
                 sel("con", "Did you agree to buy it?", [("yes", "Yes, I knew and agreed"), ("hid", "I signed papers, but no one told me this was in them"), ("no", "No, I never agreed")])
                 + sel("tie", "Were you told you had to buy it?", [("no", "No, I was free to refuse"), ("must", "Yes, or I would not get the loan, account or locker"),
                                                                  ("pick", "Yes, to protect the loan, but I could choose any company"), ("free", "It came free with something else")])
                 + seg("info", "Was something important hidden or told wrongly?", NY)
                 + sel("fit", "Did it suit your age, income and needs?", [("ok", "Yes, or not sure"), ("no", "No, it was clearly wrong for me")])
                 + seg("loan", "Was the price added to your loan without asking you?", NY))
            + ui.opt("More details",
                     date("cd", "Date you complained to them", "Leave blank if not yet")
                     + fld("reg", "Days to complain or cancel, printed in the papers", "Insurance, funds and pensions may have their own limit")
                     + fld("loss", "Other loss this caused you", "Such as interest on the added amount")))
    return [dict(
        slug=SLUG, group="money", order=63, who=["salaried", "biz", "senior"],
        name="Bank forced insurance on you? Refund check",
        title="Bank forced insurance with a loan? Get a refund",
        blurb="Insurance or a fund pushed on you with a loan or locker? See if it fits RBI’s meaning of mis-selling, the date to complain by, and a refund letter.",
        desc="Bank forced insurance with your loan, or sold you the wrong product? See if it fits RBI’s mis-selling rule from 2027, when to complain, and a refund letter.",
        keywords=["bank forced insurance with loan", "mis-selling by bank", "bank mis selling refund", "insurance added to loan without consent", "loan insurance compulsory",
                  "bank locker insurance forced", "cancel insurance sold by bank", "ulip sold as fd", "bank ne zabardasti insurance", "refund insurance premium from bank"],
        h1="Did the bank push insurance or something else on you?",
        lede="A new Reserve Bank rule for sales from 1 January 2027 says what counts as mis-selling. If it is proved, you must get all your money back. Answer a few "
             "questions to see if your case fits, the date to complain by, and a letter to copy.",
        form=form, script="t/bank-misselling.js", scripts=("t/eq-common.js",), css=CSS, data=RULE, layout="stack",
        example={"co": "bank", "prod": "ins", "paid": "25000", "sd": "2027-01-08", "rd": "2027-01-12", "con": "yes", "tie": "must", "info": "no", "fit": "ok", "loan": "no"},
        empty="Enter what you paid and the date it was sold.",
        out_title="Does it look like mis-selling?",
        next=[("bank-complaint-escalation", "They said no, or gave no answer? The RBI Ombudsman", "en"),
              ("autopay-mandate-checker", "Stop the next premium being taken on its own", "en"),
              ("bank-debit-decoder", "Not sure what a debit was for? Find the likely reason", "en"),
              ("loan-recovery-agent-checker", "Trouble from a loan recovery agent? Check the rule", "en"),
              ("personal-loan-true-cost-calculator", "See what the loan costs with the insurance added", "en")],
        assume=f"Your answers are taken as true. The {D} days leave out the day you got the copy. The bank decides first, then the Ombudsman or a court if you go further.",
        small="Information, not advice. Not connected with the Reserve Bank, any bank or any insurer.",
        sections=[
            ("A worked example", "<p>On 8 January 2027 Asha’s bank says her home loan will pass only if she buys its partner’s life policy for ₹25,000. She can’t choose another company. "
             "Her signed copy comes on 12 January.</p><p>Making her buy it is “compulsory bundling”, one kind of mis-selling. "
             "Thirty days from 12 January is <b>11 February 2027</b>, so she complains well before that. If the bank accepts it was mis-selling, she gets the full <b>₹25,000</b> back.</p>"),
            ("The five kinds of mis-selling", ui.bullets([
                "It did not suit you, given things like your age and income. This counts <b>even if you agreed</b>.",
                "You were given wrong, misleading or incomplete facts.",
                "You did not clearly agree to it.",
                "You had to buy it to get something else.",
                "Anything else that the product’s own regulator calls mis-selling."])),
            ("Can a lender ever ask for insurance?", "<p>Yes, if it protects the loan, such as fire cover on the house. But from 2027 you must be free to buy that cover from any company that offers it. "
             "A free extra, or a package you chose with nobody forcing you, is not compulsory bundling.</p>"),
            ("Sold before 1 January 2027", "<p>RBI’s older directions had no such refund rule that we could find. They did say that most lenders must not force you to use one insurance company. "
             "For banks acting as an insurance agent they also said insurance must not be tied to a bank product. You can still complain on that ground and ask for your money back, but the full refund is not promised.</p>"),
            ("The date to complain by", "<p>Insurance, mutual funds and pensions have their own regulators. If the regulator has set a time to complain, that is the one that counts. We have not been able to confirm those limits, "
             f"so read your papers. Where no such time is set, RBI gives {D} days from the day you get the signed copy. Complaining within the shorter of the two is safest.</p>"
             "<p>Many policies also print a short “free look” time in which you can cancel. If yours is still open, use it now: it can be quicker than proving mis-selling.</p>"),
            ("Questions", ui.faq([
                ("I never got a signed copy. What now?", f"The bank must give you one, on paper or by email. Ask for it in writing. The {D} days start when you get it, but do not wait: complain now."),
                ("I signed. Have I lost?", "Not always. A product that did not suit you, or was sold with wrong facts, can be mis-selling even with your signature. Say what you were told, by whom and when."),
                ("Should I stop paying the premium?", "Take care. If the policy ends, so does its cover, and money already paid may be lost if the complaint fails. Ask the insurer in writing what happens first."),
                ("Which lenders does this cover?", "We read the 2027 rule for commercial, small finance, payments, regional rural, local area and co-operative banks, finance companies and housing finance companies. A few types of finance company are left out."),
                ("Is anything I type sent or saved?", "Nothing is sent. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
