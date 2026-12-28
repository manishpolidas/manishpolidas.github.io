"""TDS credit in another name helper (round 71, English only): TDS was cut on your PAN, but all or part of the income
is taxed in someone else's hands (a joint FD where part of the money is the other holder's, income clubbed with the
person who gave you the money, a deposit that belongs to an HUF, money you hold as trustee or nominee, interest of a
person who has died). Enter the income, the TDS and the share that is the other person's; see the credit split, the
declaration to give the deductor and what each of you does in the return. Script: static/t/tds-other-name.js.
Tests: tests/tds_other_name.json. CSS prefix: ton-.

Read on 2026-12-27:
  - Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620), section 390(5) and (6), Gazette page
    396: TDS paid to the Central Government "shall be treated as payment of tax on behalf of the person (a) from whose
    income such tax has been deducted"; (6) "The Board may make rules for (a) giving credit of tax deducted ... to a
    person referred to in sub-section (5) and also a person other than the person referred to in the said
    sub-section; (b) the tax year for which the credit may be given." The Finance Act, 2026 text read (fa26/fact.html)
    does not amend section 390.
  - Income-tax Rules, 2026, rule 203: (1)(a) credit to the deductee, on the information the deductor furnishes;
    (2) "Where the deductee files a declaration with the deductor that the whole or any part of the income on which
    tax has been deducted at source is assessable in the hands of a person other than the deductee", the deductor
    "shall report the tax deduction ... in the name of the other person" and credit "shall be given to the other
    person and not to the deductee"; (3) the declaration "shall contain the name, address, Permanent Account Number
    of the other person to whom credit is to be given, details of payment or credit in relation to which credit is to
    be given and reasons for giving credit to such person", kept by the deductor; (4) the certificate is issued in the
    name in which credit is shown; (5) credit for the tax year in which the income is assessable; (8) credit on the
    deductor's information and the return, subject to verification.
Not found in the text read, so hedged on the page: a time limit for the declaration; whether a deductor will file a
correction statement after its statement for the quarter is in; what happens if the deductor does not move the
credit; how a bank treats a declaration in the name of a person who has died. Splitting the TDS in the same share as
the income is this page's reading of "the whole or any part of the income".
"""
import re

VERIFIED = "2026-12-27"
SLUG = "tds-credit-in-other-name-helper"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 390(5) and (6), TDS is tax paid for the person "
       "whose income it was cut from, and rules may give the credit to another person (Gazette page 396)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 203(2) to (5), the declaration that moves TDS credit "
         "to the person the income is taxed in (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

SIT = [("joint", "A joint FD or account: part of the money is the other holder’s"),
       ("club", "The income is clubbed with the person who gave you the money (spouse, parent of a minor)"),
       ("huf", "The deposit belongs to an HUF or a firm, but is in your own PAN"),
       ("trust", "You hold it as trustee or nominee for someone else"),
       ("heir", "Interest of a person who has died, paid to you as heir (part is theirs, up to the date of death)")]

CSS = (".ton-l{margin:8px 0 0;padding-inline-start:20px}.ton-l li{margin:4px 0}.ton-m{width:100%;font:inherit;min-height:15em}"
       ".ton-k{margin:6px 0 12px}.ton-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}")


def tools(ui):
    fs, sel, fld, seg = ui.fs, ui.sel, ui.fld, ui.seg
    form = (
        fs("Why it is someone else’s income",
           sel("sit", "Your case", SIT, pick="joint")
           + fld("pct", "Share of the income that is theirs (%)",
                 "Joint: their share of the money put in. Heir: the part of the interest up to the date of death. "
                 "Blank: 50% for a joint FD, all of it for the others", "50", dec=True))
        + fs("The payment and the TDS",
             fld("inc", "Income the TDS was cut from", "Interest, rent or other payment for the year", "1,00,000")
             + fld("tds", "TDS cut on your PAN", "From the certificate or Form 26AS", "10,000")
             + seg("filed", "Has the deductor already filed its TDS statement for that quarter?",
                   [("no", "Not yet"), ("yes", "Yes, it is in my Form 26AS"), ("ns", "Not sure")]))
        + fs("For the declaration (optional)",
             fld("you", "Your name", "Goes into the declaration only. Not saved or shared", "e.g. Priya Sharma", kind="text")
             + fld("ypan", "Your PAN", "", "e.g. ABCDE1234F", kind="text")
             + fld("oname", "Name of the person the income belongs to", "", "e.g. Ravi Sharma, or Sharma HUF", kind="text")
             + fld("opan", "Their PAN", "The credit can only be moved to a PAN", "e.g. AAAHS1234K", kind="text")
             + fld("oaddr", "Their address", "", "Flat, street, city, PIN", kind="text")
             + fld("dname", "Deductor (bank, tenant, company)", "", "e.g. State Bank of India, Andheri branch", kind="text")
             + fld("ref", "Account, FD or contract number", "", "e.g. FD 1234567890", kind="text"))
    )
    # Names, PANs and addresses are never saved (data-nosave); they are free text, so never in a share link either.
    form = '<div class="ton-w">' + re.sub(r'(<input type="text" id="(?:you|ypan|oname|opan|oaddr|dname|ref)")', r"\1 data-nosave", form) + "</div>"
    t = dict(
        slug=SLUG, group="filing", order=49,
        name="TDS credit in another name helper",
        title="TDS on your PAN but the income is someone else’s: who claims the credit",
        blurb="TDS cut on your PAN for a joint FD, clubbed income, an HUF deposit or a deceased person’s interest? See the "
              "credit split and the declaration to give the deductor.",
        keywords=["tds credit in another name", "rule 203", "old rule 37BA", "joint fd tds credit second holder",
                  "clubbed income tds credit", "tds credit to husband", "huf fd tds in karta pan", "tds credit split",
                  "declaration to bank for tds credit", "section 390"],
        h1="TDS credit in another name: who claims it, and the declaration",
        lede="Sometimes tax is cut on your PAN for income that is taxed in someone else’s hands: a joint FD funded by the "
             "other holder, interest clubbed with a spouse or parent, an HUF’s deposit in the karta’s name. The credit "
             "follows the income, but only if you tell the deductor. Enter the income, the TDS and their share. See who "
             "claims what and get the declaration to send. Nothing leaves your browser.",
        desc="TDS cut on your PAN but the income is someone else’s? See the credit split and get the declaration to send the "
             "bank or deductor.",
        form=form, script="t/tds-other-name.js", css=CSS, layout="stack",
        data=dict(sit=dict(SIT)),
        example={"sit": "club", "pct": "", "inc": 100000, "tds": 10000, "filed": "no", "you": "Priya Sharma",
                 "oname": "Ravi Sharma", "dname": "State Bank of India"},
        empty="Enter the TDS cut on your PAN to see the split and the declaration.",
        out_title="Who claims the TDS, and what to send",
        assume="The TDS is split in the same share as the income. The page does not decide whose income it is: use the "
               "clubbing checker or the joint-holding rules first. It does not see your Form 26AS or the deductor’s "
               "records, and it covers TDS only, not tax collected at source.",
        small="Information, not advice. Whether a deductor will change a statement it has already filed is up to it; ask "
              "early in the year.",
        sections=[
            ("What the rule says", "<p>TDS counts as tax paid for the person whose income it was cut from (section 390(5) "
             "of the Income-tax Act, 2025), and section 390(6) lets the rules give the credit to someone else. Rule 203(2) "
             "of the Income-tax Rules, 2026 does that: if the deductee gives the deductor a declaration that “the whole "
             "or any part of the income” is assessable in another person’s hands, the deductor reports the TDS in that "
             "person’s name and the credit goes to them, not to the deductee.</p><p>The declaration must give the other "
             "person’s name, address and PAN, the payment it covers and the reason (rule 203(3)). The deductor keeps it "
             "and issues the TDS certificate in the other person’s name (rule 203(4)). Credit is given for the tax year in "
             "which the income is taxed (rule 203(5)).</p>"),
            ("When it applies", ui.bullets([
                "Joint FD: TDS is usually on the first holder’s PAN. If part of the money is the second holder’s, that "
                "part of the interest, and of the TDS, is theirs.",
                "Clubbing: interest on money you got as a gift from your spouse, or a minor child’s FD, is added to the "
                "giver’s or parent’s income. TDS cut on your PAN can move to them.",
                "HUF or firm: a deposit that belongs to the HUF but was opened in the karta’s own PAN.",
                "Trustee or nominee: income you receive for someone else.",
                "After a death: interest up to the date of death belongs in the deceased’s final return, filed by the "
                "legal heir. Whether a bank accepts a declaration in their name varies; ask it.",
            ])),
            ("Questions", ui.faq([
                ("Is there a deadline for the declaration?", "The rule gives none in the text we read. In practice give it "
                 "before the deductor files its statement for the quarter; after that it has to file a correction, which "
                 "it may not agree to."),
                ("What if the deductor will not move it?", "Credit is given on what the deductor reports (rule 203(1) and "
                 "(8)), so the TDS stays on your PAN. The rules read give no other route. Keep the declaration and the "
                 "deductor’s reply, and ask a chartered accountant how to show it in both returns."),
                ("Can I just claim it in the other person’s return?", "Not reliably: the return is matched with Form 26AS, "
                 "which shows the TDS on your PAN. Moving it through the deductor is the route the rules set out."),
                ("Is anything I type here saved?", "Names, PANs and addresses are never saved or put in a share link. The "
                 "amounts stay in this browser only, as on the other calculators here; nothing is uploaded."),
            ])),
        ],
        next=[("whose-income-is-it-clubbing-checker", "Is it really their income? Clubbing checker"),
              ("missing-tds-chaser", "TDS cut but missing from Form 26AS? Chase it"),
              ("tds-credit-year-mismatch-helper", "TDS in one year, income in another? Split the credit", "en"),  # round-80 tds-credit-year-mismatch-helper
              ("tax-after-a-death", "Filing for someone who has died"),
              ("minor-disabled-or-talent-income-checker", "A minor child’s income: the child’s or a parent’s?", "en"),
              ("tenant-reported-rent-check", "Rent in the AIS does not match what you got?", "en")],  # round-74 minor-disabled-or-talent-income-checker
        sources=[ACT, RULES], verified=VERIFIED,
    )
    return [t]
