"""Leaving India: tax clearance checker. Does a person leaving India need a tax clearance certificate, a no-objection
certificate on an employer's undertaking, or only to furnish information? Section 420 of the Income-tax Act, 2025 (old
section 230) and rules 227 to 229 of the Income-tax Rules, 2026 (Forms 154 to 159). A checker: it works out no tax.
Script: static/t/leaving-india.js. English only (round 65).

Rules (local copy of the Act as published in the Gazette, and of the Rules, 2026; read 2026-12-26):
- 420(1), Gazette page 441: "Subject to such exceptions as the Central Government may, by notification, specify in
  this behalf, no person,- (a) who is not domiciled in India; (b) who has come to India in connection with business,
  profession or employment; and (c) who has income derived from any source in India, shall leave the territory of
  India by land, sea or air unless he furnishes to such authority as may be prescribed- (i) an undertaking in the
  prescribed form from his employer; or (ii) through whom such person is in receipt of the income, to the effect that
  tax payable by such person ... shall be paid by the employer ... or the person ...", and the prescribed authority
  "shall, on receipt of the undertaking, immediately give to such person a no objection certificate, for leaving India".
- 420(2), page 441: (1) does not apply to a person not domiciled in India who "visits India as a foreign tourist or for
  any other purpose not connected with business, profession or employment".
- 420(3), page 442: subject to notified exceptions, "every person, who is domiciled in India at the time of his
  departure from India, shall furnish- (a) the Permanent Account Number ...; (b) the purpose of his visit outside India;
  and (c) the estimated period of his stay outside India".
- 420(4), page 442: "Where no such Permanent Account Number has been allotted ..., or his total income is not
  chargeable to income-tax, or he is not required to obtain a Permanent Account Number under this Act, such person
  shall furnish a certificate in such form, as may be prescribed."
- 420(5), page 442: a person domiciled in India "in respect of whom circumstances exist which, in the opinion of an
  income-tax authority render it necessary for such person to obtain a certificate" shall not leave unless he obtains
  a certificate "stating that he has no liability under this Act or the Wealth-tax Act, 1957 or the Gift-tax Act, 1958
  or the Income-tax Act, 1961 or the Expenditure-tax Act, 1987 or the Black Money ... Act, 2015, or that satisfactory
  arrangements have been made for the payment of all or any of such taxes".
- 420(6), page 442: no authority makes the certificate necessary for a domiciled person unless it "(a) ... records the
  reasons therefor; and (b) obtains the prior approval of Principal Chief Commissioner or Chief Commissioner".
- 420(7), page 442: the owner or charterer of a ship or aircraft who carries a person to whom (1) or (5) applies
  without the certificate can be made personally liable for that person's tax.
- Rule 227: (1) authority for 420(1): the Chief Commissioner or Director-General with jurisdiction over persons not
  domiciled in India, or an authority they authorise; (2) for 420(3): the Chief Commissioner with jurisdiction over
  persons domiciled in India, or an authority he authorises; (3) for 420(5): the application goes to the Assessing
  Officer who has jurisdiction to assess the person.
- Rule 228: undertaking Form No. 154; no-objection certificate Form No. 155, "valid for the period mentioned therein";
  information by a domiciled person Form No. 156; application under 420(4) Form No. 157; application under 420(5)
  "may be made in Form No. 158"; tax clearance certificate Form No. 159, valid for the period mentioned in it.
- Rule 229: a person leaving India shall, at the request of a Customs Officer, produce the tax clearance certificate or
  the exemption certificate.
- The Finance Act, 2026 does not amend section 420 (its "Amendment of section" headings checked).
Not checked: any notification of exceptions under 420(1) or (3); the Act does not define "domiciled"; how and where
Forms 156 and 157 are furnished in practice; the old section 230 mapping is the usual one (1961 text not re-read).
"""

SLUG = "leaving-india-tax-clearance-checker"
VERIFIED = "2026-12-26"
ACT_URL = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
RULES_URL = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"

CSS = ".lic-k[hidden]{display:none!important}.lic-s{padding-inline-start:20px;margin:10px 0}"

YN = [("yes", "Yes"), ("no", "No")]


def tools(ui):
    fs, seg, sel = ui.fs, ui.seg, ui.sel

    def k(kind, inner):
        return f'<div class="lic-k" data-k="{kind}">{inner}</div>'

    form = (
        fs("You",
           seg("dom", "Are you domiciled in India?", [("yes", "Yes, domiciled in India"), ("no", "No, domiciled abroad")],
               "Domicile is not defined in the Income-tax Act. Broadly, it is the country you treat as your permanent "
               "home. It is not the same as citizenship or tax residence: check with a chartered accountant if unsure"))
        + k("no", fs("Your stay in India (section 420(1) and (2))",
                     sel("why", "Why you came to India", [
                         ("emp", "For employment"),
                         ("biz", "For business or a profession"),
                         ("tour", "As a tourist"),
                         ("other", "For another purpose: study, family, medical treatment and the like")],
                         "Section 420(1)(b): the rule is for those who came in connection with business, profession or "
                         "employment", pick="emp")
                     + seg("inc", "Do you have income from any source in India?", YN,
                           "Salary for work here, fees, rent, interest or any other Indian income")
                     + sel("payer", "Who pays your Indian income?", [
                         ("emp", "My employer"),
                         ("other", "Someone else: a client, a company or an agent")],
                         "The undertaking comes from the employer, or from the person through whom you receive the income",
                         pick="emp")))
        + k("yes", fs("Your departure (section 420(3) to (6))",
                      seg("pan", "Have you been allotted a PAN?", YN)
                      + seg("chg", "Is your total income chargeable to income-tax?", YN,
                            "Above the level at which tax is payable. If none of your income is taxable, choose No")
                      + seg("dir", "Has an income-tax authority told you that you need a tax clearance certificate?",
                            [("no", "No"), ("yes", "Yes")],
                            "Section 420(5) and (6): only an income-tax authority can require one, after recording its "
                            "reasons and with a Chief Commissioner’s prior approval")
                      + sel("dues", "Your tax dues under the income-tax law", [
                          ("none", "None that I know of"),
                          ("unpaid", "Some tax, interest or penalty is unpaid"),
                          ("arranged", "Some is unpaid, but I have arranged to pay it"),
                          ("unsure", "Not sure")], pick="none")))
    )
    return [dict(
        slug=SLUG,
        group="nri", order=46, who=["nri"],
        name="Leaving India: tax clearance checker (section 420, old 230)",
        blurb="Moving abroad or leaving after an assignment? See whether section 420 asks for a tax clearance "
              "certificate, an employer’s undertaking or only information, with the form and who to approach.",
        keywords=["tax clearance certificate", "tcc", "leaving india", "section 420", "section 230", "230(1a)",
                  "no objection certificate", "noc for leaving india", "emigration", "moving abroad",
                  "foreign national leaving india", "expat leaving india", "form 154", "form 155", "form 156",
                  "form 157", "form 158", "form 159", "domiciled in india", "income tax clearance"],
        h1="Leaving India: do you need a tax clearance certificate?",
        title="Tax clearance certificate for leaving India: checker (section 420)",
        desc="Leaving India? Check whether section 420 (old 230) needs a tax clearance certificate, an employer’s "
             "undertaking or only information, and which form.",
        lede="Section 420 of the Income-tax Act, 2025 sets out what some people must do before they leave India. A "
             "foreign national here for work needs an undertaking from the employer; a person domiciled in India "
             "furnishes information, and needs a tax clearance certificate only if an income-tax authority says so. "
             "Answer a few questions to see which applies, the form and who to approach. This page works out no tax.",
        form=form,
        script="t/leaving-india.js",
        css=CSS,
        layout="stack",
        example={"dom": "no", "why": "emp", "inc": "yes", "payer": "emp"},
        empty="Choose whether you are domiciled in India.",
        out_title="What section 420 asks of you",
        next=[("india-days-tracker", "Count your days in India for your residential status"),
              ("residential-status-calculator", "Check your residential status for the year you leave"),
              ("repatriation-calculator", "Move your money abroad from NRO"),
              ("documents-checklist", "Documents to keep for your last return in India")],
        assume="Covers section 420 only: what you must do before you leave India. It does not check whether you owe "
               "tax, and it does not cover customs, foreign exchange (FEMA) or emigration rules. Exceptions the "
               "Central Government may notify under section 420(1) or (3) are not checked.",
        sections=[
            ("How section 420 works", ui.steps([
                ("Not domiciled in India, here for work", "A person not domiciled in India who came in connection "
                 "with business, profession or employment and has income from a source in India may leave only "
                 "after furnishing an undertaking from the employer, or from the person through whom the income is "
                 "received, that the tax will be paid. The authority then gives a no-objection certificate for "
                 "leaving India at once (section 420(1); Forms No. 154 and 155, rule 228)."),
                ("Not domiciled, here as a tourist or for another purpose", "Section 420(1) does not apply to a "
                 "foreign tourist or anyone visiting for a purpose not connected with business, profession or "
                 "employment (section 420(2))."),
                ("Domiciled in India", "You furnish your PAN, the purpose of your visit abroad and the estimated "
                 "period of your stay (section 420(3); Form No. 156). With no PAN, or no income chargeable to tax, "
                 "you furnish a certificate instead (section 420(4); Form No. 157)."),
                ("A tax clearance certificate", "A person domiciled in India needs one only where an income-tax "
                 "authority thinks it necessary, records its reasons and has a Chief Commissioner’s prior approval "
                 "(section 420(5) and (6)). Apply to your Assessing Officer (Form No. 158); the certificate (Form No. "
                 "159) says you have no tax liability or that satisfactory arrangements have been made to pay it."),
                ("At the border", "A Customs Officer may ask to see the certificate (rule 229), and a ship or "
                 "airline that carries someone without a certificate the law requires can be made liable for that "
                 "person’s tax (section 420(7))."),
            ])),
            ("Who to approach (rules 227 and 228)", ui.bullets([
                "<b>Form No. 154</b>, the employer’s or payer’s undertaking for a person not domiciled in India: to the "
                "Chief Commissioner or Director-General of Income-tax with jurisdiction over persons not domiciled in "
                "India, or an authority they authorise.",
                "<b>Form No. 155</b>, the no-objection certificate for leaving India: issued by that authority, valid "
                "for the period it states.",
                "<b>Form No. 156</b>, the information from a person domiciled in India: to the Chief Commissioner with "
                "jurisdiction over persons domiciled in India, or an authority he authorises.",
                "<b>Form No. 157</b>, with no PAN or no chargeable income: the Rules name no separate authority; we "
                "take it to be the same as for Form No. 156.",
                "<b>Form No. 158</b>, the application for a tax clearance certificate: to your Assessing Officer.",
                "<b>Form No. 159</b>, the tax clearance certificate: issued by the Assessing Officer, valid for the "
                "period it states.",
            ])),
            ("A worked example", "<p>Maria, a Spanish national, came to India on a three-year job with an Indian "
             "company and is paid salary here. She is not domiciled in India, came for employment and has Indian "
             "income, so section 420(1) applies: her employer gives an undertaking in Form No. 154 that her tax will "
             "be paid, and she gets a no-objection certificate in Form No. 155 before she leaves. Her husband, who "
             "came with her and has no income in India, is not caught by section 420(1).</p>"),
            ("Questions", ui.faq([
                ("Does every Indian moving abroad need a tax clearance certificate?", "No, as we read section 420. "
                 "Someone domiciled in India needs one only where an income-tax authority, recording its reasons and "
                 "with a Chief Commissioner’s approval, decides it is necessary (section 420(5) and (6)). The duty "
                 "under section 420(3) is to furnish information, not to get a certificate."),
                ("Are there exceptions?", "Section 420(1) and (3) both apply “subject to such exceptions as the "
                 "Central Government may, by notification, specify”. We have not checked such notifications under "
                 "the 2025 Act, or whether any under the old section 230 carry over: ask your employer’s tax team or "
                 "a chartered accountant."),
                ("How do I furnish Form No. 156 or 157?", "Rule 227 names the authority; we have not confirmed how "
                 "the form is filed in practice (online or on paper). Check the e-filing portal or ask the "
                 "income-tax office."),
                ("Does unpaid tax stop me from leaving?", "Not by itself under section 420, as we read it: the "
                 "certificate is needed only when an authority requires it. If one is required, it is issued once "
                 "there is no liability or satisfactory arrangements have been made to pay. Paying what you owe "
                 "before you leave avoids the question."),
                ("Do I still file a return after I leave?", "Leaving does not settle the year: if you have income taxable "
                 "in India, a return may still be due. See "
                 + ui.tool("residential-status-calculator", "your residential status") + " for the year you leave."),
                ("Is my information sent anywhere?", "No. It is worked out in this browser."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. Whether you are "
              "domiciled in India, and whether any notified exception covers you, depends on your facts: check with "
              "a chartered accountant before you travel.",
        sources=[("Income-tax Act, 2025: section 420 (old 230), tax clearance certificate, Gazette pages 441 to 442",
                  ACT_URL),
                 ("Income-tax Rules, 2026: rules 227 to 229 (prescribed authority; Forms No. 154 to 159; production "
                  "to Customs)", RULES_URL)],
        verified=VERIFIED,
    )]
