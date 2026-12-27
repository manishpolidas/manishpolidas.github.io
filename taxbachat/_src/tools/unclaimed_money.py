"""Unclaimed money checklist (round 69, English only): a parent's (or other relative's) old bank or post-office deposits,
provident fund, shares and dividends, and life insurance. You say whose money it is, whether they are alive, which
kinds of asset and which papers you hold; the page gives the place to start for each, the papers to gather, and what
the money means for tax when it is received. Script: static/t/unclaimed-money.js. Tests: tests/unclaimed_money.json.
CSS prefix: um-.

Read in the Gazette text of the Income-tax Act, 2025 (egazette 265620) on 27 December 2026:
  - section 92(2)(m) (page 139): a sum of money or property received "without consideration" above the limit is income
    of the receiver; section 92(3)(c) (page 139): "The provisions of sub-section (2)(m) shall not apply to any sum of
    money or any property received— ... (c) under a will or by way of inheritance".
  - Schedule II (Table: Sl. No. 2) (page 498): "Any sum received under a life insurance policy, including the sum
    allocated by way of bonus" is not included in total income; the premium conditions apply "except where such sum is
    received on the death of a person".
  Finance Act 2026 does not amend section 92 or Schedule II Sl. No. 2 (searched fa26/fact.html).
  - Which return holds the income up to and after the death: as on tax-after-a-death (sections 302 and 312, read there).
Not sourced, so hedged on the page and named as plain text only (no links): the routes outside the Income Tax
Department (a bank's unclaimed-deposit desk and the RBI's search portal, the IEPF Authority for shares and dividends,
EPFO for EPF, the insurer's unclaimed-amounts search), their forms and the papers each asks for. Every route says
"check the official site". Round 92 (E25) added the "Search step by step" list from the pages below. The AIS tip (interest and dividends reported on the PAN point to old accounts) is ordinary
use of the AIS, read on the e-filing portal's AIS help. No figure of the law is used.

Round 92 (E25): search steps for each kind of money, read on 27 December 2026; quotes in VERIFY.md:
  - RBI questions on the UDGAM portal (FAQDisplay.aspx?Id=166: what to type, 30 banks as on 4 March 2024, "can be claimed only from the respective bank"),
    on the DEA Fund (commonman FAQs.aspx?Id=3578: 10 years, legal heirs, "no specific time limit"), and the Responsible Business Conduct
    Directions, 2025, commercial banks (id=13140), paragraphs 207, 210 and 211.
  - PIB press note 156739, 26 December 2025 (insurance, mutual funds, IEPF: search sites, no fee, time limits); PRID 2244475, 24 March 2026
    (opened: UDGAM, Bima Bharosa and MITRA named); PRID 2136592, 16 June 2025 (EPFO services are free, warning on agents).
Not read (blocked): udgam.rbi.org.in, iepf.gov.in, bimabharosa.irdai.gov.in, epfindia.gov.in. Post-office claims and PPF: not sourced, hedged."""
import re

VERIFIED = "2026-12-27"
ACT = ("Income-tax Act, 2025: section 92(2)(m) and 92(3)(c), money or property received under a will or by inheritance "
       "(Gazette page 139); Schedule II (Table: Sl. No. 2), sums received under a life insurance policy, including on the "
       "death of a person (Gazette page 498)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
AIS = ("e-filing portal: AIS (Annual Information Statement) help",
       "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement")

# ---- BEGIN round-92 E25
RBIQ = ("Reserve Bank of India: questions on the UDGAM portal for unclaimed deposits", "https://www.rbi.org.in/Scripts/FAQDisplay.aspx?Id=166")
DEAF = ("Reserve Bank of India: questions on the Depositor Education and Awareness Fund", "https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=3578")
RBC = ("Reserve Bank of India: Commercial Banks – Responsible Business Conduct Directions, 2025, as updated, paragraphs 207 to 211",
       "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13140")
YMYR = ("Press Information Bureau: Your Money, Your Right, 26 December 2025", "https://www.pib.gov.in/PressNoteDetails.aspx?id=156739&NoteId=156739&ModuleId=3&reg=3&lang=1")
RECL = ("Press Information Bureau: measures to help citizens reclaim unclaimed deposits, 24 March 2026", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2244475")
EPFREE = ("Press Information Bureau: EPFO services are free, avoid agents, 16 June 2025", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2136592")
# Years and days in the search steps, each from the page named: dea (DEAF), act (RBC 207), iepf, scwf and scwfClaim (YMYR).
UM = dict(dea=10, act=3, iepf=7, scwf=10, scwfClaim=25)
# ---- END round-92 E25

WHO = [("parent", "My parent"), ("grand", "My grandparent"), ("spouse", "My spouse"), ("rel", "Another relative"),
       ("me", "Me: my own old money")]
ASSETS = [("dep", "Bank or post-office deposits"), ("pf", "Provident fund (EPF or PPF)"),
          ("sh", "Shares or dividends"), ("ins", "Life insurance"),
          ("mf", "Mutual funds")]  # mf: round-92

CSS = (".um-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"
       ".um-l{margin:6px 0 0;padding-inline-start:20px}.um-l li{margin:5px 0}")


def tools(ui):
    fs, sel, seg, chk, tool = ui.fs, ui.sel, ui.seg, ui.chk, ui.tool
    form = ('<div class="um-w">'
            + fs("Whose money",
                 sel("who", "Whose money is it?", WHO, pick="parent")
                 + seg("alive", "Are they alive?", [("yes", "Yes, and they can sign"), ("help", "Yes, but they need help"),
                                                    ("dead", "No, they have died")], pick=0)
                 + sel("nom", "If they have died: was a nominee named?", [
                     ("ns", "Not sure"), ("me", "Yes, me"), ("other", "Yes, someone else"), ("none", "No nominee")],
                     pick="ns", small="Leave as it is if they are alive")
                 + sel("will", "If they have died: is there a will?", [("ns", "Not sure"), ("yes", "Yes"), ("no", "No")],
                       pick="ns"))
            + fs("What you think is there",
                 "".join(chk("a_" + k, t) for k, t in ASSETS))
            + fs("Papers you hold",
                 seg("pap", "How much paper do you have?", [
                     ("all", "Account, folio or policy numbers"), ("some", "Some old letters or a passbook"),
                     ("none", "Nothing, only a memory")], pick=1))
            + "</div>")
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave data-noshare", form)

    t = dict(
        slug="unclaimed-money-checklist", group="family", also=["filing"], order=74,
        name="Unclaimed money checklist",
        title="Unclaimed money checklist: a parent’s old deposits, PF and shares",
        blurb="A parent’s forgotten deposits, PF, shares, dividends or insurance: where to start, the papers to gather "
              "and the tax when the money comes.",
        keywords=["find old bank account of grandfather", "udgam portal", "old mutual fund search", "unclaimed deposits", "unclaimed money", "parent old bank account", "unclaimed dividend",
                  "unclaimed shares", "iepf claim", "unclaimed pf", "unclaimed insurance", "legal heir claim",
                  "deceased parent money", "inheritance tax india", "nominee claim"],
        h1="Unclaimed money checklist: a parent’s old deposits, PF, shares and insurance",
        lede="Old deposits, a provident fund, shares with dividends piling up, a life policy nobody claimed. Say whose "
             "money it is, whether they are alive and what papers you hold. You see where to start for each, the "
             "papers to gather, and what it means for tax when the money comes. You do not need to pay an agent to "
             "search. Nothing leaves your browser.",
        desc="Unclaimed money checklist for a parent’s old deposits, PF, shares or insurance: where to claim, the "
             "papers and the tax, " + ui.C.FY_LABEL + ".",
        form=form, script="t/unclaimed-money.js", css=CSS, layout="stack",
        data=dict(assets=dict(ASSETS), who=dict(WHO), um=UM),
        example={"who": "parent", "alive": "dead", "nom": "none", "will": "no", "a_dep": "1", "a_sh": "1",
                 "a_ins": "1", "pap": "some"},
        empty="Choose at least one kind of money you think is there.",
        out_title="Where to start, and the tax",
        assume="The search steps come from Reserve Bank and government pages read on 27 December 2026. Post-office and PPF "
               "claims, and the papers each body asks for, are the usual ones as we understand them. They can change. Check the official site before you apply. The tax lines follow the "
               "Income-tax Act, 2025.",
        small="Information, not advice. For a large estate or a dispute between heirs, ask a lawyer or chartered "
              "accountant.",
        sections=[
            ("Nobody needs to pay an agent to search", ui.bullets([  # round-92 E25
                "You can search on the official sites yourself.",
                "The government says there is no charge to file a claim with the IEPF Authority, no fee to claim insurance money, and "
                "no fee for provident fund services. Commercial banks may not charge you to restart an inactive account.",
                "Some papers can still cost money, such as stamp paper or a court certificate.",
                "Never give anyone an OTP, a password or a share of the money to “release” it. If a stranger calls about "
                "forgotten money, end the call and search the official site yourself.",
            ])),
            ("A worked example: a grandfather’s bank account", "<p>Ravi’s grandfather has died. The family remembers a bank’s name but has no "  # round-92 E25
             "passbook. Ravi’s mother signs up on the UDGAM site with her name and mobile number. She types her father’s name, picks the bank and "
             "adds his date of birth. A match shows a reference number. She takes that number to the bank with the death certificate, her ID and "
             "papers that show she is his daughter. The bank pays, not the site.</p>"),
            ("Finding old accounts when you have no papers", ui.bullets([
                "Old bank statements, cheque books, diaries and email: look for a bank name, a branch or a folio number.",
                "The person’s Annual Information Statement (AIS) on the e-filing portal lists interest and dividends "
                "reported on their PAN, with the payer’s name. A payer there points to an account or holding. After a "
                "death, a legal heir registered on the portal can usually see it; see " + tool("tax-after-a-death", "tax after a death") + ".",
                "Old income tax returns and Form 26AS show the same payers for earlier years.",
                "Ask former employers for the PF account or Universal Account Number (UAN).",
            ])),
            ("Is it taxed when it comes?", ui.bullets([
                "Money or property received “under a will or by way of inheritance” is left out of the gifts rule "
                "(section 92(3)(c), with section 92(2)(m)). So the amount you inherit is not your income.",
                "Life insurance paid on a death is not included in income (Schedule II, Table: Sl. No. 2): the premium "
                "conditions do not apply “where such sum is received on the death of a person”.",
                "Interest and dividends earned while the person was alive were their income; after the death they are "
                "the estate’s or the heirs’ income. See " + tool("tax-after-a-death", "tax after a death") + ".",
                "Shares or a house you inherit keep the previous owner’s cost and holding date when you sell. Find them "
                "with the " + tool("inherited-gifted-asset-cost-finder", "inherited asset cost finder") + ".",
            ])),
            ("Questions", ui.faq([
                ("Does the nominee keep the money?", "Not always. A nominee usually receives it, but may hold it for the "
                 "legal heirs under the will or the law of succession. Ask a lawyer if the family disagrees."),
                ("Is a legal heir certificate always needed?", "No. It depends on the amount, the body and whether a "
                 "nominee was named. Check the official site of the bank, company or fund before you apply."),
                ("Is anything I type here saved?", "No. The answers are not saved or put in a share link."),
            ])),
        ],
        next=[("tax-after-a-death", "Tax after a death: the final return"),
              ("inherited-gifted-asset-cost-finder", "Inherited shares or a house? Find its cost and holding date", "en"),
              ("inoperative-account-reactivation", "Your own old account? Restart it free", "en"),  # round-93
              ("family-emergency-tax-file", "Write down where everything is for the rest of the family", "en"),
              ("legal-heir-share-calculator", "No will? Who gets how much", "en"),  # round-86 legal-heir-share-calculator
              ("share-transmission-after-death", "Found shares or funds of someone who has died? Move them", "en"),  # round-93
              ("physical-share-transfer-window", "Found paper shares in a seller’s name? See if they can still be moved", "en"),  # round-93
              ("bank-claim-after-death", "Found an account? The papers the bank needs", "en")],  # round-89 bank-claim-after-death
        sources=[ACT, AIS, RBIQ, DEAF, RBC, YMYR, RECL, EPFREE], verified=VERIFIED,
    )
    return [t]
