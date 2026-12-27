"""Bank locker robbed, burnt or damaged: what will the bank pay? (round 91 E38, English only). Script: static/t/locker-loss.js. Tests: tests/locker_loss.json.

Read on www.rbi.org.in on 27 December 2026, the Responsible Business Conduct Directions, 2025 for:
  commercial banks (BS_ViewMasDirections.aspx?id=13140, updated as on 1 October 2026), paragraphs 216 to 262;
  small finance (13108, paragraphs 257, 258), payments (13089: 193, 194) and local area banks (13063: 101, 102), updated as on 1 October 2026;
  regional rural (13039: 298, 299), urban co-operative (13013: 187, 188) and rural co-operative banks (12987: 237, 238), updated as on 1 July 2026.
  All seven carry the same rule. Commercial bank text:
  216 the section applies "from January 1, 2022 ... to both new and existing safe deposit lockers";
  224 paragraphs 256 to 258 apply "even if not explicitly stated in the agreements already executed";
  229 the place "must be secure enough to protect against hazard of rainwater / flood water"; 230 on a complaint of unauthorised opening, theft or
      a security breach "the bank shall preserve the CCTV recording till the police investigation is completed and the dispute is settled";
  237 an email and SMS alert "before the end of the day" for each locker operation;
  256 a policy on "loss or damage to the contents of the lockers due to its negligence";
  257 not liable for "natural calamities or acts of God like earthquake, floods, lightning and thunderstorm or any act that is attributable to the sole
      fault or negligence of the customer", though the bank "shall, however, exercise appropriate care";
  258 "in instances where loss of contents of locker is due to incidents mentioned above [fire, theft / burglary / robbery, dacoity, building
      collapse] or attributable to fraud committed by its employee(s), the bank's liability shall be for an amount equivalent to one hundred times
      the prevailing annual rent of the safe deposit locker";
  260 the bank keeps no record of the contents, is under no liability to insure them, and may not sell insurance for them; 262 charges on its website.
Not in the text, said on the page: what "prevailing" rent means, GST, whether the bank may pay less when the loss is smaller, a time limit to pay.
Not read: the rule for losses before 1 January 2022, any bank's own policy, private vault companies."""
from tools.bank_complaint import OMB

SLUG = "bank-locker-loss-compensation"
VERIFIED = "2026-12-27"

DATA = dict(times=100, start="2022-01-01", wait=OMB["wait"])

_U = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id="
COM = ("Reserve Bank of India: Commercial Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, paragraphs 216 to 262", _U + "13140")
SFB = ("Reserve Bank of India: the same for small finance banks, paragraphs 257 and 258", _U + "13108")
RRB = ("Reserve Bank of India: the same for regional rural banks, updated on 1 July 2026, paragraphs 298 and 299", _U + "13039")
UCB = ("Reserve Bank of India: the same for urban co-operative banks, paragraphs 187 and 188", _U + "13013")
RCB = ("Reserve Bank of India: the same for rural co-operative banks, paragraphs 237 and 238", _U + "12987")

CSS = (".ll-m{width:100%;font:inherit;min-height:18em}.ll-l{margin:6px 0 0;padding-inline-start:20px}.ll-l li{margin:4px 0}"
       ".tt.ll-t th,.tt.ll-t td{text-align:start;white-space:normal}")


def tools(ui):
    fld, sel = ui.fld, ui.sel
    X = DATA["times"]
    form = (ui.fs("Your locker",
                  fld("rent", "Locker rent for one year", "Today’s full yearly rent, without GST", "3,000")
                  + sel("why", "What happened?", [
                      ("theft", "Theft, burglary or robbery at the bank"), ("fire", "Fire at the bank"), ("fall", "The building collapsed"),
                      ("staff", "Fraud by bank staff"), ("unk", "Things are missing, cause not known"), ("leak", "Water leak, damp or insects"),
                      ("nat", "Flood, earthquake, lightning or storm"), ("me", "My own mistake, such as sharing my key")]))
            + ui.opt("More details",
                     fld("val", "Value of what you lost", "Your own estimate", "5,00,000")
                     + ui.date("dt", "Date it happened, or you found out")
                     + ui.seg("pol", "Told the police?", [("no", "Not yet"), ("yes", "Yes")])
                     + ui.seg("run", "Who runs the locker?", [("bank", "A bank"), ("pvt", "A private company")])))
    return [dict(
        slug=SLUG, group="money", order=48, who=["salaried", "senior"],
        name="Bank locker loss: what will the bank pay?",
        title="Bank locker theft: what will the bank pay?",
        blurb="Locker robbed, burnt or emptied? See the amount RBI’s rule sets from your locker rent, what is not covered, and a draft claim letter.",
        keywords=["bank locker theft", "locker compensation", "100 times locker rent", "bank locker chori", "locker insurance", "gold stolen from bank locker", "locker fire compensation",
                  "rbi locker rules", "safe deposit locker", "locker claim letter"],
        h1="Bank locker theft or fire: what will the bank pay?",
        desc=f"Bank locker robbed, burnt or emptied? See what RBI’s rule makes the bank pay, {X} times the yearly rent, what is not covered, and a draft claim letter.",
        lede=f"If a locker is lost to theft, fire, a building collapse or staff fraud, the Reserve Bank’s rule sets the bank’s liability at {X} times the yearly rent. "
             "It does not go by the value of your gold. Enter your rent and what happened.",
        form=form, script="t/locker-loss.js", scripts=["t/eq-common.js"], css=CSS, data=DATA,
        example={"rent": "3000", "why": "theft", "val": "500000", "dt": "2026-12-10", "pol": "yes"},
        empty="Enter the yearly rent of your locker.",
        out_title="What the rule says",
        next=[("bank-complaint-escalation", "Bank refused, or no reply? When to go to the RBI Ombudsman", "en"),
              ("bank-claim-after-death", "Locker holder has died? How the family claims", "en"),
              ("deposit-insurance-cover-checker", "Is the money in your bank insured?", "en"),
              ("family-emergency-tax-file", "Emergency file for your family: what is kept where", "en")],
        assume="The locker is with a bank in India, and “prevailing annual rent” means today’s yearly rent for your locker. The bank decides first which cause applies.",
        small="Information, not advice. Not connected with the Reserve Bank or any bank. For a large loss, see a lawyer as well.",
        sections=[
            ("A worked example", f"<p>Thieves break into a bank and empty Sunita’s locker. Her rent is ₹3,000 a year. The rule sets the bank’s liability at {X} × ₹3,000 = <b>₹3,00,000</b>. "
             "She says her jewellery was worth ₹5,00,000. The other ₹2,00,000 is not covered by this rule.</p>"),
            ("What is covered and what is not", ui.table(["What happened", "What RBI’s rule says"], [
                ["Theft, burglary, robbery, fire or a building collapse at the bank", f"{X} times the yearly rent"],
                ["Fraud by bank staff", f"{X} times the yearly rent"],
                ["Flood, earthquake, lightning or a storm", "The bank is not liable. It must still take proper care of its lockers and building"],
                ["Only the customer’s own fault", "The bank is not liable"],
                ["Water leak, damp, insects or some other carelessness by the bank", "No amount is set. The bank must have a policy for loss caused by its own carelessness"]], "ll-t")),
            ("Good to know", ui.bullets([
                "The rule covers lockers old and new, from 1 January 2022. It applies even if your locker agreement does not mention it.",
                "Once you complain of a theft, or that your locker was opened without you, the bank must keep the camera recording until the police case and the dispute are over.",
                "The bank must send you an email and SMS each time your locker is used. If you get one you did not expect, tell the bank at once.",
                "The bank does not know what is inside and does not insure it. It is not allowed to sell you insurance for it. An insurance company may offer cover for jewellery. Ask one what it covers in a locker."])),
            ("What the rule does not say", ui.bullets([
                f"It says the liability is “equivalent to” {X} times the rent, not “up to”. It does not say if a bank can pay less when the loss is smaller. The bank may ask for proof.",
                "It does not explain “prevailing” rent, or say if GST counts. We use today’s yearly rent without GST.",
                "It speaks of “loss” of what was in the locker. If things were damaged and not lost, ask the bank how it reads the rule.",
                "We found no time limit for paying in the locker rules. Ask for a date in writing."])),
            ("Questions", ui.faq([
                ("My locker is free, or I pay a lower rent. What do I enter?", "The rule does not deal with this. Try the bank’s normal rent for your locker size, which it must show on its website, and ask the bank which rent it will use."),
                ("Can I ask for more than this?", "This rule sets the amount shown here. A consumer commission or a court may look at a bigger claim, but we can’t say what it would decide. Ask a lawyer."),
                ("Does this cover every bank?", "We read the same rule for commercial, small finance, payments, local area, regional rural, urban co-operative and rural co-operative banks. It does not cover private vault companies."),
                ("How do I prove what was inside?", "The bank keeps no list. Bills, valuation papers, photos and insurance papers can help. Make a list now and keep it at home."),
                ("Is anything I type sent anywhere?", "No. The letter is made in your browser. Do not type your locker number here. Write it on the letter later."),
            ])),
        ],
        sources=[COM, SFB, RRB, UCB, RCB], verified=VERIFIED,
    )]
