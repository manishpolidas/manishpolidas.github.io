"""PF claim rejected: what to compare, who can fix it, and a draft (round 104 H6, English only). A small page on purpose.
Script: static/t/pf-claim-rejected.js. Tests: tests/pf_claim_rejected.json. CSS prefix: pcr-.
Near it: name-mismatch-checker (compares names letter by letter), pf-withdrawal-eligibility-checker (how much can come out). No UAN, Aadhaar or account number is asked for.

EPFO's own sites returned 403, so no rejection wording, code or time limit is stated. Read on www.pib.gov.in on 28 December 2026:
  PRID 2094229 (January 2025, title "EPFO Simplifies Online Process for Member Profile Updation"): members "whose Universal Account Number (UAN) has already been validated through Aadhaar can update their profile like name,
    date of birth, gender, nationality, father/mother's name, marital status, spouse name, date of joining and date of leaving themselves without the requirement of
    uploading any document. Only, in certain cases where UAN was obtained prior to 1-10-2017, the updation would require certification of employer only"; those
    without a full e-KYC "shall get approved at employer level in approximately another 50% of the cases"; a request pending with the employer can be deleted.
  PRID 2118168 (April 2025): "completely dispensed with the requirement of uploading an image of a cheque leaf or attested bank passbook while filing online claims";
    "removed the requirement of employer approval after bank verification"; the bank holder's name is matched when the account is linked; change by new account
    number and IFSC "duly authenticated through Aadhaar OTP".
  PRID 2136592 (June 2025): grievances "on CPGRAMS or EPFiGMS portals"; all services "entirely free of cost"; helpdesks and PROs at regional offices.
  PRID 2330727 (31 October 2026): Aadhaar: "Employers can approve requests directly when Aadhaar and UAN profile details match. Mismatched details can be referred
    online to the EPFO office for rectification. If the employer is unavailable, members can seek assistance through the concerned EPFO office's Public Relations Officer";
    the redesigned site is epfo.gov.in.
Hedged on the page: whether these steps changed under the EPF Scheme, 2026; whether a rejected claim reopens (we say claim again); the order of steps is ours."""

SLUG = "pf-claim-rejected"
VERIFIED = "2026-12-28"
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
SRC = [("PIB, January 2025: EPFO makes profile corrections simpler (name, birth date, leaving date)", PIB + "2094229"),
       ("PIB, April 2025: no cheque image, and no employer approval to link a bank account", PIB + "2118168"),
       ("PIB, June 2025: EPFO services are free, and where to complain (EPFiGMS, CPGRAMS)", PIB + "2136592"),
       ("PIB, 31 October 2026: Aadhaar linking, who approves it, and EPFO’s new website", PIB + "2330727")]
CSS = ".pcr-t{width:100%;font:inherit;min-height:17em}.pcr-l{margin:6px 0 0;padding-inline-start:20px}.pcr-l li{margin:4px 0}"


def tools(ui):
    fs, sel, tool = ui.fs, ui.sel, ui.tool
    form = (
        fs("Why was it rejected?",
           sel("why", "Pick the closest reason", [
               ("", "Choose one"), ("name", "My name does not match"), ("dob", "My date of birth does not match"), ("exit", "Date of leaving the job is missing or wrong"),
               ("bank", "Bank account not linked, or not verified"), ("aad", "Aadhaar not linked, or does not match"), ("img", "Cheque or passbook image not clear"),
               ("amt", "Asked for too much, or too few months of service"), ("oth", "Something else, or no reason given")],
               "Use the message on the PF site or in your SMS", pick=""))
        + ui.fs("About your PF account",
                sel("kyc", "Is your Aadhaar verified in your PF profile?", [("ns", "Not sure"), ("yes", "Yes"), ("no", "No")], "Look under KYC on the PF member site", pick="ns")
                + sel("old", "Is your PF number (UAN) from before October 2017?", [("ns", "Not sure"), ("no", "No"), ("yes", "Yes")], pick="ns")
                + sel("emp", "Can you reach that employer?", [("yes", "Yes"), ("no", "No: closed, or does not reply")], pick="yes")))
    return [dict(
        slug=SLUG, group="money", order=49, who=["salaried"],
        name="PF claim rejected: what to fix",
        title="PF claim rejected? What to fix first",
        blurb="PF withdrawal rejected? Pick the reason. See what to compare, who can correct it, and a message you can copy.",
        desc="PF withdrawal rejected? Pick the reason to see what to compare, whether you, your employer or EPFO can correct it, and a message to copy.",
        keywords=["pf claim rejected reason", "epf claim rejected", "pf withdrawal rejected", "pf name mismatch", "date of exit not updated pf", "pf bank account not verified",
                  "epfo grievance", "epfigms complaint", "pf claim reject ho gaya", "pf nahi mil raha"],
        h1="PF claim rejected? Find what to fix",
        lede="Most fixes start with one record that does not match another. Pick the reason you were given. You see what to compare, who can correct it, and a message to copy. "
             "We never ask for your PF, Aadhaar or account number.",
        form=form, script="t/pf-claim-rejected.js", css=CSS, layout="stack",
        example={"why": "exit", "kyc": "yes", "old": "no", "emp": "yes"},
        empty="Choose the reason closest to yours.",
        out_title="What to do first",
        next=[("name-mismatch-checker", "Compare your name on each paper, letter by letter", "en"),
              ("pf-withdrawal-eligibility-checker", "How much PF you can take out now", "en"),
              ("epf-passbook-reconciler", "Check your passbook balance", "en"),
              ("epf-withdrawal-tax-calculator", "Is the withdrawal taxed?")],
        assume="Who can fix what comes from government press notes of 2025 and October 2026. We could not open EPFO’s own site, so its current screens and rules may differ. The order of steps is our suggestion.",
        small="Information, not advice. Not connected with EPFO or the government. EPFO decides each claim.",
        sections=[
            ("A worked example", "<p>Imran left his job in August and claimed his PF in November. It was rejected: the date of leaving was missing.</p>" + ui.bullets([
                "He checks his relieving letter and last payslip for the date.",
                "His Aadhaar is verified and his PF number is from 2019. So he can add the date himself on the PF member site.",
                "He checks that the new date shows, then files the claim again."])),
            ("Who can correct what", ui.table(["What is wrong", "Who can fix it"], [
                ["Name, birth date, joining or leaving date", "You, online, if your Aadhaar is verified. For some PF numbers from before October 2017, your employer must confirm it"],
                ["The same, but Aadhaar not verified", "Your employer first. Some requests then go to EPFO"],
                ["Bank account", "You. The bank checks it. Your employer’s approval is no longer needed"],
                ["Aadhaar", "Your employer, if it matches your PF profile. If not, the employer sends it to EPFO. No employer? Go to the public relations officer at the PF office"],
                ["Cheque or passbook image", "Not needed for online claims since April 2025, says the press note"],
            ])),
            ("Before you claim again", ui.bullets([
                "Change one record at a time, and wait until the corrected detail shows.",
                "Save a picture of the rejection message and its date.",
                "Already asked your employer to correct it? If you can now do it yourself, the press note says you can delete that request first.",
                "Do not pay an agent. The government says every PF service, including a complaint, is free.",
            ])),
            ("Questions", ui.faq([
                ("Where do I complain?", "On EPFO’s complaint site, called EPFiGMS, or on the government’s CPGRAMS site. Both are free. You can also ask at the PF office’s help desk."),
                ("How long will it take?", "We could not read an official time limit for a rejected claim, so we do not give one. Ask for the date in your complaint."),
                ("Does the old claim open again?", "We could not confirm that. Plan to file a new claim after the correction."),
                ("My bank name and PF name are different.", "The press note says the name is matched when the bank account is linked. Compare both in the "
                 + tool("name-mismatch-checker", "name mismatch checker") + "."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
