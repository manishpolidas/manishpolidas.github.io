"""Wrong tax payment fixer (round 69, English only): tax paid by challan under the wrong year, the wrong type of
payment (minor head) or tax (major head), the wrong PAN, or paid twice. You give the challan's details, what you meant
and the date; the page says what can usually be corrected and by whom, drafts a request note to adapt, and gives the
fallback (claim the credit in the return; the refund route). Script: static/t/wrong-tax-payment.js.
Tests: tests/wrong_tax_payment.json. CSS prefix: wp-.

Read on 27 December 2026:
  - e-filing portal, Challan Correction Request FAQs: Q1 "Challan Correction request will be allowed only once on the
    e-filing portal for any submitted challan. If user wants to make further corrections in the challan, he/she may
    approach the Jurisdictional Assessing Officer." Q2 the attributes that can be corrected: "Assessment Year", "Major
    Head - Tax Applicable", "Minor Head - Type of Payment". Q3/Q4 give the windows from the challan deposit date; the
    brief for this page says not to type a window that is not in the local Rules, so the page says "check the current
    correction window" and points to the FAQ. Q5 "All paid and open/unconsumed challans pertaining to A.Y 2020-21
    onwards" and "Challans with Minor Heads 100 (Advance Tax), 300 (Self-Assessment Tax) and 400 (Demand Payment as
    Regular Assessment Tax)".
  - Income-tax Act, 2025 (Gazette text, egazette 265620), Chapter XX, page 450: section 431, "If any person satisfies
    the Assessing Officer that the amount of tax paid by him ... for any tax year exceeds the amount with which he is
    properly chargeable under this Act for that year, he shall be entitled to a refund of the excess."; section 433,
    "Every claim for refund under this Chapter shall be made by furnishing return as per section 263." Finance Act 2026
    does not amend sections 431 or 433 (searched fa26/fact.html).
  - Income-tax Rules, 2026 (local text) have no rule on correcting a taxpayer's challan; rule 215(6) (TDS certificates) defines
    the challan identification number as BSR code, date of deposit and challan serial number; the note uses those fields.
    Not cited on the page.
Not sourced, so hedged on the page: a PAN typed wrong on a challan (not in the portal's list; the page says it usually
needs the Assessing Officer and, for a bank-counter payment, the bank may be asked first); how a wrong minor head
affects interest; whether a payment under the wrong year is better corrected or claimed as a refund."""
import re

VERIFIED = "2026-12-27"
FAQ = ("e-filing portal: Challan Correction Request FAQs (what can be corrected, once per challan, which challans; the "
       "correction window), read 27 December 2026", "https://www.incometax.gov.in/iec/foportal/help/ChallanCorrectionRequest-FAQ")
ACT = ("Income-tax Act, 2025: section 431, refunds, and section 433, refund claimed by the return (Gazette page 450)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

HEADS = [("100", "100: advance tax"), ("300", "300: self-assessment tax"), ("400", "400: tax on a demand (regular assessment)"),
         ("500", "500: a fee, such as the late filing fee"), ("oth", "Something else")]

CSS = (".wp-l{margin:6px 0 0;padding-inline-start:20px}.wp-l li{margin:5px 0}.wp-m{width:100%;font:inherit;min-height:13em}"
       ".wp-k{margin:6px 0 12px}")


def _years(ty):
    y = int(ty[:4])
    out = [(f"{a}-{str(a + 1)[2:]}", f"Tax year {a}-{str(a + 1)[2:]} (assessment year {a + 1}-{str(a + 2)[2:]})")
           for a in range(y + 1, y - 3, -1)]
    return out + [("old", "An earlier year")]


def tools(ui):
    fs, sel, fld, chk, date = ui.fs, ui.sel, ui.fld, ui.chk, ui.date
    yrs = _years(ui.TAX_YEAR)
    form = (
        fs("The challan as paid",
           date("dt", "Date paid", "The deposit date on the challan")
           + sel("p_yr", "Year on the challan", yrs, pick=ui.TAX_YEAR)
           + sel("p_mh", "Type of payment on the challan (minor head)", HEADS, pick="300")
           + fld("amt", "Amount (optional)", "For the request note", "25,000")
           + fld("bsr", "BSR code (optional)", "7 digits, on the challan receipt", "0510308", kind="text")
           + fld("csn", "Challan serial number (optional)", "On the challan receipt", "12345", kind="text"))
        + fs("What you meant",
             sel("m_yr", "The year it was for", yrs, pick=ui.TAX_YEAR)
             + sel("m_mh", "The type of payment it was for", HEADS, pick="100")
             + chk("maj", "The tax type (major head) is wrong too", "For example company tax chosen instead of income tax")
             + chk("pan", "The PAN on the challan is wrong", "A typing slip, or a family member’s PAN")
             + chk("twice", "I paid the same tax twice", "Two challans for one payment"))
        + fs("What has happened since",
             chk("used", "I already made one correction on this challan")
             + chk("cons", "I have already claimed it in a filed return")))
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave data-noshare", form)

    t = dict(
        slug="wrong-tax-payment-fixer", group="tax", also=["filing"], order=13,
        name="Wrong tax payment fixer",
        title="Wrong tax payment fixer: challan paid under the wrong year, head or PAN",
        blurb="Tax paid under the wrong year, type or PAN, or paid twice? See what can usually be corrected, by whom, "
              "and a request note to adapt.",
        keywords=["challan correction", "wrong assessment year challan", "wrong minor head", "wrong major head",
                  "tax paid twice", "wrong pan in challan", "self assessment tax wrong head", "advance tax wrong year",
                  "challan mistake", "refund of tax paid twice", "jurisdictional assessing officer", "itns 280"],
        h1="Wrong tax payment fixer: wrong year, head or PAN on a challan",
        lede="You paid tax by challan and something is wrong: the year, the type of payment, the PAN, or you paid twice. "
             "Enter what the challan shows and what you meant. You see what can usually be corrected, by whom, a "
             "request note to adapt and what to do if it cannot be corrected. Nothing leaves your browser.",
        desc="Tax paid under the wrong year, head or PAN, or paid twice? See what you can correct on the portal, what "
             "needs your Assessing Officer, and the fallback.",
        form=form, script="t/wrong-tax-payment.js", css=CSS, layout="stack",
        data=dict(heads=dict(HEADS), years=dict(yrs), ty=ui.TAX_YEAR),
        example={"dt": "2026-12-16", "p_yr": ui.TAX_YEAR, "p_mh": "300", "amt": "25000", "bsr": "0510308",
                 "csn": "12345", "m_yr": ui.TAX_YEAR, "m_mh": "100"},
        empty="Enter the date paid, then pick what the challan shows and what you meant.",
        out_title="What can be corrected, and how",
        assume="Follows the e-filing portal’s Challan Correction FAQs as read on 27 December 2026. The page does not see "
               "your challan or the portal. Time limits are not typed here: check the current correction window on "
               "the portal before you rely on it.",
        small="Information, not advice. Only the portal and your Assessing Officer can say what will be accepted.",
        sections=[
            ("What the portal lets you correct", ui.bullets([
                "Three things: the assessment year, the major head (the tax) and the minor head (the type of payment).",
                "Once per challan. A second correction goes to your Jurisdictional Assessing Officer.",
                "Only paid challans not yet used (“unconsumed”), from assessment year 2020-21 onward, with minor head "
                "100, 300 or 400.",
                "Within a set number of days from the deposit date, different for the year and for the heads: check the "
                "current correction window in the portal’s Challan Correction FAQs.",
            ]) + "<p class=\"small\">From the e-filing portal’s Challan Correction Request FAQs, read 27 December 2026. "
                 "The PAN is not in the portal’s list.</p>"),
            ("If it cannot be corrected", ui.bullets([
                "Paid twice, or more than you owed: claim every challan in your return. Tax paid above what you are "
                "chargeable to for the year is refunded (section 431), and the refund is claimed by filing the return "
                "(section 433).",
                "Paid under the wrong year: the payment counts for the year it shows. It may come back as a refund of "
                "that year, while the year you meant still needs paying. Ask your Assessing Officer before you pay "
                "again.",
                "Paid under the wrong PAN: the credit sits with that PAN. Do not claim it in your return until it "
                "shows in your own Form 26AS.",
            ])),
            ("Questions", ui.faq([
                ("Who is my Assessing Officer?", "Log in to the e-filing portal (type incometax.gov.in) and look "
                 "under your profile for jurisdiction details; the name of the menu may differ."),
                ("Does a wrong head cost interest?", "It may, where advance tax is worked out from payments under head "
                 "100. Check with the " + ui.tool("advance-tax-payment-log", "advance tax payment log") + "."),
                ("Is anything I type here saved?", "No. The fields are not saved or put in a share link."),
            ])),
        ],
        next=[("advance-tax-payment-log", "Log your advance tax payments against the dates"),
              ("interest-234-calculator", "Work out the interest on a late or short payment"),
              ("refund-estimator", "Estimate your refund")],
        sources=[FAQ, ACT], verified=VERIFIED,
    )
    return [t]
