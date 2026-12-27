"""Exempt receipt finder (round 72, English only): search or pick a sum you received (scholarship, award, disaster
compensation, gallantry pension, Agniveer Seva Nidhi, NPS withdrawal, sum from your HUF, reverse mortgage loan and
others) and see whether the 2025 Act leaves it out of total income, the conditions, and the entry it rests on.
Script: static/t/exempt-receipts.js (TB.calc[SLUG]). Tests: tests/exempt_receipts.json.

Read on 2026-12-27 in the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), local copy.
Section 11 brings in Schedules II and III. Each entry below quotes column B and the conditions (column C of Schedule II,
column D of Schedule III):
  - Schedule II (page 498 onwards): "In computing the total income of a person for a tax year, the income mentioned in
    column B of the Table below shall not be included, subject to fulfilment of the conditions mentioned in column C".
    Sl. No. 2 life insurance sum (pages 498 to 499); Sl. No. 5 "Any payment from any account opened as per the
    Sukanya Samriddhi Account Scheme, 2019", conditions "Nil" (page 500); Sl. No. 6 NPS Trust payment "on closure of
    account ... or on his opting out" that "does not exceed 60% of the total amount payable" (page 500); Sl. No. 7
    "Any payment from the Agniveer Corpus Fund to a person enrolled under the Agnipath Scheme or to his nominee",
    "Nil" (page 501); Sl. No. 9 "Scholarships", "Such scholarship is granted to meet the cost of education" (page
    501); Sl. No. 10 award or reward "in pursuance of any award instituted in the public interest by the Central
    Government or any State Government or instituted by any other body and approved by the Central Government", or
    "as a reward by the Central Government or any State Government for such purposes as may be approved" (page 501).
  - Schedule III (page 504 onwards), "INCOME NOT TO BE INCLUDED IN TOTAL INCOME OF ELIGIBLE PERSONS": Sl. No. 1 sum
    received by a member from a Hindu undivided family, paid out of the family's income and "not covered under the
    provisions of section 99(3) and (4)"; Sl. No. 2 a partner's share in the total income of a firm, "as per the
    profit-sharing ratio provided in the partnership deed"; Sl. No. 3 compensation from "the Central Government or a
    State Government or a local authority ... on account of any disaster", "No deduction of this amount was allowed
    earlier under this Act on account of any loss or damage"; Sl. No. 4 NPS partial withdrawal, "exclusion shall not
    exceed 25% of the amount of contributions made by him" (all page 504); Sl. No. 14 gallantry pension, Sl. No. 15
    family pension of the awardee, Sl. No. 16 family pension on a death "in the course of operational duties" (page
    507); Sl. No. 35 "Any amount received as a loan ... in a transaction of reverse mortgage" (page 512); Sl. No. 38
    "Any gratuity" to "Any widow, children or dependants on death of an employee" (page 513).
  - Section 202(2)(a)(i) and (ii) (page 227): the new regime leaves out Schedule III Sl. Nos. 5, 6, 7, 8, 11, 12, 13
    and 17 only, none of the Schedule III entries listed here; Schedule II is not left out.
  - Section 19(1) Table (pages 41 to 44): gratuity (Sl. Nos. 3 to 6) and leave encashment (Sl. Nos. 13 and 14) come off
    salary; worked out on the gratuity and leave encashment calculators.
  - Section 92(2)(m) and (3) (page 139): gifts of money, worked out on the money arrived note.
Finance Act, 2026 (e-Gazette 271439), section 123: Schedule III gets Sl. No. 38A (disability pension of armed forces
personnel invalided out), 38B (interest on compensation awarded by a Motor Accident Claims Tribunal, to "An individual
or his legal heir") and 38C (income from an award or agreement on compulsory acquisition of land under the Right to
Fair Compensation and Transparency in Land Acquisition, Rehabilitation and Resettlement Act, 2013, "except under section
46 of the said Act"). Schedule II is not amended.
Not sourced, hedged on the page: which awards and rewards the Central Government has approved (notifications not read);
whether a particular payment is a "scholarship"; the page number of the Finance Act entries."""
import config as C

VERIFIED = "2026-12-27"
SLUG = "exempt-receipt-finder"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 11; Schedule II, Sl. Nos. 2, 5, 6, 7, 9 and 10 "
       "(pages 498 to 501); Schedule III, Sl. Nos. 1 to 4 (page 504), 14 to 16 (page 507), 35 (page 512) and 38 (page "
       "513); section 19(1) Table (pages 41 to 44); section 92(2)(m) and (3) (page 139); section 202(2)(a) (page 227)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 123: Schedule III, Sl. Nos. 38A, 38B and 38C added",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

S2, S3 = "Schedule II", "Schedule III"
# k, name, search words, entry, page, old number, conditions, if not met, cap (share %, what it is a share of), link
ENTRIES = [
    dict(k="scholarship", n="Scholarship", kw="scholarship stipend fellowship student education fees university",
         ref=S2 + ", Sl. No. 9", pg="501", old="10(16)",
         cond=["It is granted to meet the cost of education."],
         no="Money paid for work, such as an internship stipend or a research job, is income: usually salary or other income.",
         link=["scholarships", "Scholarships: the break"]),
    dict(k="award", n="Award or reward from the government or an approved body", kw="award prize reward medal sports government public interest",
         ref=S2 + ", Sl. No. 10", pg="501", old="10(17A)",
         cond=["An award instituted in the public interest by the Central or a State Government, or by another body and approved by the Central Government; or",
               "a reward by the Central or a State Government for a purpose the Central Government has approved in the public interest."],
         no="A prize or award outside these is income, usually other income; winnings from a lottery, game or game show are taxed at a special rate.",
         link=["winnings-tax-calculator", "Prize from a lottery, game show or game? The winnings calculator"]),
    dict(k="disaster", n="Government compensation after a disaster", kw="disaster flood cyclone earthquake fire compensation relief government ex gratia",
         ref=S3 + ", Sl. No. 3", pg="504", old="10(10BC)",
         cond=["Paid by the Central or a State Government or a local authority, to you or your legal heir, on account of a disaster.",
               "No deduction was allowed to you earlier under the Act for the same loss or damage."],
         no="Compensation from an insurer or a private party is not covered here.",
         link=["disaster-compensation", "Disaster compensation: the break"]),
    dict(k="mact", n="Interest on a motor accident claim (MACT)", kw="motor accident claim tribunal mact interest compensation insurer",
         ref=S3 + ", Sl. No. 38B (added by the Finance Act, 2026)", pg="", old="",
         cond=["Interest on compensation awarded by a Motor Accident Claims Tribunal, to you or your legal heir, under the Motor Vehicles Act, 1988."],
         no="Other interest is income from other sources.",
         link=["mact-interest", "Motor accident claim interest: the break"]),
    dict(k="land", n="Compensation for land compulsorily acquired", kw="land acquisition compulsory acquisition award compensation farm rfctla",
         ref=S3 + ", Sl. No. 38C (added by the Finance Act, 2026)", pg="", old="",
         cond=["You are an individual or a Hindu undivided family.",
               "The award or agreement is under the Right to Fair Compensation and Transparency in Land Acquisition, Rehabilitation and Resettlement Act, 2013, other than under its section 46."],
         no="An acquisition under another law may be taxed as a capital gain, or be exempt under a different entry.",
         link=["compulsory-acquisition-compensation-calculator", "Land acquired: work out the award, interest and tax"]),
    dict(k="agniveer", n="Agniveer Seva Nidhi (Agniveer Corpus Fund payout)", kw="agniveer seva nidhi agnipath corpus fund army navy air force",
         ref=S2 + ", Sl. No. 7", pg="501", old="10(12C)", cond=[],
         no="",
         link=["agniveer-tax-calculator", "Agniveer pay and the Corpus Fund: the tax"]),
    dict(k="gallantry", n="Gallantry award pension", kw="gallantry param vir chakra maha vir chakra vir chakra pension armed forces",
         ref=S3 + ", Sl. No. 14", pg="507", old="10(18)",
         cond=["You served the Central or a State Government and were awarded the Param Vir Chakra, Maha Vir Chakra, Vir Chakra or another gallantry award the Central Government has notified."],
         no="Other pension is salary.",
         link=["gallantry-and-disability-pensions", "Gallantry and disability pensions: the break"]),
    dict(k="gallfam", n="Family pension of a gallantry awardee", kw="family pension gallantry widow award",
         ref=S3 + ", Sl. No. 15", pg="507", old="",
         cond=["You are a member of the family of a gallantry awardee covered by Sl. No. 14."],
         no="Other family pension is other income, after its own deduction.",
         link=["family-pension-tax-calculator", "Other family pension: the tax"]),
    dict(k="dutydeath", n="Family pension after a death on operational duty", kw="family pension armed forces paramilitary death operational duty widow martyr",
         ref=S3 + ", Sl. No. 16", pg="507", old="10(19)",
         cond=["You are the widow, a child or a nominated heir of a member of the armed forces (including paramilitary forces) of the Union.",
               "The death was in the course of operational duties, in the circumstances and on the conditions the Rules set."],
         no="Without the certificate it is ordinary family pension.",
         link=["family-pension-for-armed-forces-killed-on-duty", "Family pension on a death on duty: the break"]),
    dict(k="disability", n="Disability pension of armed forces personnel", kw="disability pension armed forces invalided paramilitary service element",
         ref=S3 + ", Sl. No. 38A (added by the Finance Act, 2026)", pg="", old="",
         cond=["You were a member of the armed forces (including paramilitary forces) of the Union.",
               "You were invalided out on account of a bodily disability caused or made worse by service, and did not retire on superannuation or otherwise."],
         no="Pension after superannuation is salary.",
         link=["gallantry-and-disability-pensions", "Gallantry and disability pensions: the break"]),
    dict(k="widowgrat", n="Gratuity paid to the family on an employee's death", kw="gratuity death widow children dependants family",
         ref=S3 + ", Sl. No. 38", pg="513", old="",
         cond=["You are the widow, a child or a dependant of the employee, and receive it on the employee's death.",
               "It is gratuity worked out as in section 19(1), Table Sl. Nos. 3 to 6."],
         no="Gratuity to the employee is worked out on the gratuity calculator.",
         link=["gratuity-calculator", "Gratuity calculator"]),
    dict(k="gratuity", n="Gratuity on retirement or leaving a job", kw="gratuity retirement resignation leaving job",
         ref="section 19(1) Table, Sl. Nos. 3 to 6", pg="41", old="", calc=True,
         cond=["Fully exempt for government and defence gratuity; for others, up to the limit worked out under the Table."],
         no="",
         link=["gratuity-calculator", "Work out the exempt part on the gratuity calculator"]),
    dict(k="leave", n="Leave encashment on retirement", kw="leave encashment earned leave retirement",
         ref="section 19(1) Table, Sl. Nos. 13 and 14", pg="43", old="", calc=True,
         cond=["Fully exempt for Central and State Government employees on retirement; for others, up to the limit worked out under the Table."],
         no="",
         link=["leave-encashment-calculator", "Work out the exempt part on the leave encashment calculator"]),
    dict(k="sukanya", n="Sukanya Samriddhi payout", kw="sukanya samriddhi girl daughter maturity",
         ref=S2 + ", Sl. No. 5", pg="500", old="10(11A)", cond=[], no="",
         link=["sukanya-samriddhi-calculator", "Sukanya Samriddhi calculator"]),
    dict(k="npsclose", n="NPS lump sum on closing or leaving the scheme", kw="nps national pension system lump sum closure exit retirement 60",
         ref=S2 + ", Sl. No. 6", pg="500", old="10(12A)",
         cond=["Paid on closing your account or opting out of the pension scheme."],
         cap=[60, "Total amount payable to you on closure"],
         no="The part above the limit is income.",
         link=["nps-calculator", "NPS calculator"]),
    dict(k="npspart", n="NPS partial withdrawal", kw="nps partial withdrawal employee",
         ref=S3 + ", Sl. No. 4", pg="504", old="10(12B)",
         cond=["A partial withdrawal from your account (or your minor child's, as guardian), under the PFRDA rules."],
         cap=[25, "Contributions you made"],
         no="The part above the limit is income.",
         link=["nps-partial-withdrawal", "NPS partial withdrawal: the break"]),
    dict(k="huf", n="Money from your Hindu undivided family (HUF)", kw="huf hindu undivided family member karta share",
         ref=S3 + ", Sl. No. 1", pg="504", old="10(2)",
         cond=["You are a member of the family, and it is paid out of the family's income (or the income of its impartible estate).",
               "It is not a sum covered by section 99(3) and (4)."],
         no="Whether it is taxed then depends on what the payment is; check with a chartered accountant.",
         link=["income-heads-finder", "Which head is each of your incomes under?"]),
    dict(k="partner", n="Partner's share of a firm's profit", kw="partner firm share profit partnership llp",
         ref=S3 + ", Sl. No. 2", pg="504", old="10(2A)",
         cond=["You are a partner of a firm assessed separately as a firm.",
               "The share is in the profit-sharing ratio in the partnership deed."],
         no="Salary, interest or commission from the firm is taxed as business income.",
         link=["income-heads-finder", "Which head is each of your incomes under?"]),
    dict(k="reverse", n="Reverse mortgage loan instalments", kw="reverse mortgage senior home loan monthly",
         ref=S3 + ", Sl. No. 35", pg="512", old="10(43)",
         cond=["A loan received, as a lump sum or in instalments, in a reverse mortgage transaction."],
         no="",
         link=["reverse-mortgage-calculator", "Reverse mortgage calculator"]),
    dict(k="insurance", n="Life insurance maturity or death payout", kw="life insurance maturity policy lic ulip death claim bonus",
         ref=S2 + ", Sl. No. 2", pg="498", old="10(10D)", calc=True,
         cond=["Paid on death; or the premium was within the limit for the policy's issue date. A keyman policy is never exempt."],
         no="",
         link=["life-insurance-maturity-tax-calculator", "Work it out on the life insurance payout calculator"]),
    dict(k="gift", n="Gift of money", kw="gift money relative wedding marriage will inheritance",
         ref="section 92(2)(m) and (3)", pg="139", old="56(2)(x)", calc=True,
         cond=["Exempt from a relative, at your own wedding, under a will or inheritance; from others, exempt only if the year's total is within the limit."],
         no="",
         link=["money-arrived-note", "Work it out on the money arrived note"]),
]


def tools(ui):
    fld, seg, sel = ui.fld, ui.seg, ui.sel
    form = (
        ui.fs("The money",
              fld("q", "Search", "A word like scholarship, award, flood, pension, NPS or HUF", "e.g. scholarship", kind="text")
              + sel("kind", "Or pick what you received", [("", "Choose a receipt")] + [(e["k"], e["n"]) for e in ENTRIES])
              + fld("amt", "Amount received", "₹ this tax year", "1,00,000")
              + fld("base", "For an NPS withdrawal: the amount the limit is a share of", "₹ total payable on closure, or your contributions for a partial withdrawal", "0"))
        + ui.fs("The facts",
                seg("ok", "Do the conditions shown hold?", [("unk", "Not sure"), ("yes", "Yes"), ("no", "No")],
                    "The conditions for what you pick are shown with the answer."))
    )
    rows = [[e["n"], e["ref"] + (f" (old {e['old']})" if e["old"] else ""), " ".join(e["cond"]) or "None"] for e in ENTRIES]
    t = dict(
        slug=SLUG, group="money", also=["family"], order=48,
        name="Exempt receipt finder",
        title="Is this money tax-free? Exempt receipt finder",
        blurb="Search or pick a sum you received, like a scholarship, award, disaster compensation or Seva Nidhi, and see "
              "if it is exempt, the conditions and the entry.",
        keywords=["exempt income", "tax free income list", "schedule II", "schedule III", "is scholarship taxable",
                  "award tax free", "disaster compensation", "10(16)", "10(17A)", "10(10BC)", "section 11 exempt income"],
        h1="Exempt receipt finder",
        lede="Some money you receive is left out of your income altogether by Schedules II and III of the Income-tax "
             "Act, 2025, if its conditions hold. Search or pick what you received and answer one question. See exempt, "
             "taxable or unclear, the conditions and the entry it rests on.",
        desc=f"FY {C.TAX_YEAR}: is a scholarship, award, disaster compensation, Seva Nidhi or NPS payout tax-free? "
             "Search, check the conditions, see the entry.",
        form=form, script="t/exempt-receipts.js",
        data=dict(entries=ENTRIES),
        who=["student", "armed", "senior", "salaried"],
        example={"kind": "scholarship", "amt": "120000", "ok": "yes"},
        empty="Enter a word to search, or choose what you received, to see if it is exempt.",
        out_title="Your receipt",
        assume="A resident individual. Exempt means left out of total income under section 11 and Schedule II or III; "
               "the entries listed hold in both regimes. Where a limit applies (NPS) the exempt part is worked out from "
               "the amount you enter. Gratuity, leave encashment, life insurance and gifts are worked out on their own "
               "pages.",
        small="Information, not advice. Whether a payment meets a condition (an approved award, a scholarship for "
              "education) is a question of fact: keep the letter or order that shows it.",
        sections=[
            ("Every receipt on this page", "<p>Section 11 of the Income-tax Act, 2025 brings in Schedule II (income "
             "not included for anyone, if its conditions hold) and Schedule III (for the persons named). Use Ctrl+F "
             "or the search above.</p>" + ui.table(["Receipt", "Entry", "Conditions"], rows)),
            ("Questions", ui.faq([
                ("Do I show exempt money in my return?", "The return forms have a schedule for exempt income; whether "
                 "an item must be filled in depends on the form. Check its instructions for the year."),
                ("Does the new regime take these away?", "Section 202(2) leaves out only some Schedule III entries "
                 "(Sl. Nos. 5 to 8, 11 to 13 and 17), mostly allowances. None of those is listed here, so these hold in "
                 "both regimes."),
                ("Which awards are approved?", "The Central Government approves awards and rewards by notification. "
                 "This page has not read those notifications; the award letter often says if it is exempt. If not, ask "
                 "the body that gave it."),
                ("Is my data sent anywhere?", "No. What you type stays in your browser; nothing is uploaded."),
            ])),
        ],
        next=[("money-arrived-note", "A large sum arrived: is it taxed, and a note"),
              ("income-heads-finder", "Which head is each of your incomes under?"),
              ("agniveer-tax-calculator", "Agniveer pay and the Corpus Fund: the tax"),
              ("scholarship-and-stipend-tax-checker", "A stipend or fellowship? Is it taxable", "en")],  # round-86 scholarship-and-stipend-tax-checker
        sources=[ACT, FA], verified=VERIFIED,
    )
    return [t]
