"""Rent your tenant reported against the rent you got (round 101 G38, English only), for the landlord. Script: static/t/tenant-rent-check.js. Tests: tests/tenant_rent_check.json. CSS prefix: tr-.
The visitor types the figures. No file is read; no PAN, name or account number is asked for.

Read on 28 December 2026:
  A. incometax.gov.in, "FAQs on AIS": Q-10 "You can submit feedback on active information displayed under TDS/TCS Information, SFT Information or Other information"; "Click on Optional button mentioned in the Feedback
     column"; "Choose the relevant feedback option and enter the feedback details". Q-11 "the modified value of the information will also be visible with the reported value". Q-13 names one option, "Information is
     correct". Q-14 "no limit on the number of times you can modify previously given feedbacks". Q-6 Form 26AS "displays only TDS/TCS related data". Q-3 "There may be other transactions relating to the taxpayer
     which are not presently displayed".
  B. Income-tax Act, 2025 (Gazette text): 21(1)(b) "the actual rent received or receivable by the owner" and 21(4), rent which cannot be realised (p. 47); 23(1) arrears "in respect of the tax year in which such rent is
     received" and 24(1) co-owners taxed "as per their respective share" (p. 48); 393(1)(c) TDS "at the time of credit ... or at the time of its payment ... whichever is earlier" (p. 398).
  C. Income-tax Rules, 2026, as first notified, rule 203(2): the deductee's declaration that part of the income is another person's; the deductor reports the TDS in that person's name.
NOT found, so hedged: the names of the other feedback options; which year rent paid in advance is taxed in; a rule in so many words that a refundable deposit is not rent; how a rent claim (HRA) by a tenant reaches the AIS.
The matching (one or two reasons, within CLOSE rupees) is this page's own method."""

SLUG = "tenant-reported-rent-check"
VERIFIED = "2026-12-28"
CLOSE = 100   # rupees: this page's own margin for "the same amount", for rounding

FAQ = ("e-filing portal: FAQs on AIS (questions 3, 6, 10 to 14), read 28 December 2026", "https://www.incometax.gov.in/iec/foportal/ais-faq")
ACT = ("Income-tax Act, 2025 (Gazette of India): rent, arrears and co-owners (pages 47 to 48); when TDS is cut (page 398)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026, as first notified on 20 March 2026: rule 203, TDS credit in another person’s name (PDF)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = (".tr-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;overflow-wrap:anywhere;text-align:start}"
       "@media screen{:root[data-skin=editorial] .out .tr-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".tt.tr-t th,.tt.tr-t td{text-align:start;white-space:normal}.tr-l{margin:6px 0 0;padding-inline-start:20px}.tr-l li{margin:4px 0}")


def tools(ui):
    fs, fld, t = ui.fs, ui.fld, ui.tool
    form = (fs("What the tenant reported",
               ui.sel("trs", "Where did you see it?", [("ais", "In my AIS"), ("26", "In my Form 26AS"), ("told", "The tenant, or their office, told me")])
               + fld("tra", "Rent shown against you", "For the whole tax year. Type 0 if no rent shows", "5,40,000")
               + fld("trt", "TDS shown with it", "Blank if none", "0"))
            + fs("What you know",
                 fld("trm", "Rent a month, whole home", "As agreed, before any TDS", "40,000")
                 + fld("trn", "Months rented in that year", "April to March. Blank means 12", "12", dec=True)
                 + fld("trp", "Your share of the home, %", "Blank if you are the only owner", "100", dec=True)
                 + fld("trc", "TDS the tenant kept back", "Whole year, whole home. Blank if none", "0"))
            + ui.opt("Did any other money pass between you?",
                     fld("trd", "Refundable deposit you took that year", "Money you must give back", "60,000")
                     + fld("trv", "Advance rent for the next tax year", "Paid before 1 April", "40,000")
                     + fld("tro", "Old rent from an earlier year", "Paid to you in this year", "40,000")
                     + fld("tru", "Rent for this year not yet paid", "Still due to you", "40,000")
                     + fld("trb", "Electricity, water or society bills", "Paid to you on top of the rent", "24,000")))
    return [dict(
        slug=SLUG, group="filing", also=["money"], order=49, who=["landlord", "home"],
        name="Rent your tenant reported: does it match?",
        title="Rent showing wrong in AIS? A check for landlords",
        blurb="Rent in your AIS does not match what you got? Find the likely reason and get words for the tenant and for AIS feedback.",
        desc="Rent in your AIS higher or lower than what your tenant paid? Find the likely reason (deposit, advance, co-owner) and get a message to send.",
        keywords=["rent showing in ais wrong", "tenant reported wrong rent", "rent in ais not matching", "landlord ais rent", "tds on rent wrong amount", "deposit shown as rent in ais", "tenant reported full rent co-owner",
                  "ais feedback rent", "tenant hra claim landlord ais", "makan malik ais rent galat"],
        h1="Does the rent your tenant reported match?",
        lede="You are the landlord, and the rent against your name looks wrong. Type both figures. See the likely reason, what to do next, and a short message you can copy.",
        form=form, script="t/tenant-rent-check.js", css=CSS, data=dict(close=CLOSE), layout="stack",
        example={"trs": "ais", "tra": "540000", "trm": "40000", "trn": "12", "trd": "60000"},
        empty="Enter the rent shown against you, and the rent a month.",
        out_title="Does it match?",
        next=[("ais-matcher", "Check the rest of your AIS"),
              ("rental-income-tax-calculator", "Tax on this rent"),
              ("tds-credit-in-other-name-helper", "TDS is on you, but part of the rent is a co-owner’s", "en"),
              ("tds-credit-year-mismatch-helper", "TDS this year, rent next year? Split the credit", "en"),
              ("missing-tds-chaser", "The tenant kept back TDS, but it does not show", "en"),
              ("strange-entry-on-my-pan", "Not your tenant at all? An entry you don’t know", "en")],
        assume=f"You type every figure; the page cannot see your AIS. Amounts within ₹{CLOSE} are treated as the same. It looks for one or two reasons that fill the gap, so the reason is a guess until the tenant confirms it.",
        small="Information, not advice. Not the Income Tax Department. This page does not ask for a PAN, a name or an account number.",
        sections=[
            ("A worked example", "<p>Ravi lets his flat for ₹40,000 a month. The tenant moved in in April and also gave a ₹60,000 deposit, to be returned at the end.</p>"
             + ui.table(["", "Amount"], [["Rent for 12 months", "₹4,80,000"], ["Rent shown in his AIS", "₹5,40,000"], ["Gap", "₹60,000"], ["Likely reason", "<b>The deposit was reported as rent</b>"]], "tr-t")
             + "<p>Ravi asks the tenant to correct it, and gives feedback in his AIS with ₹4,80,000 as the rent.</p>"),
            ("Common reasons", ui.table(["What happened", "What it means for you"], [
                ["A deposit was added", "Money you must give back is normally not rent. It becomes rent if you keep it as rent"],
                ["Next year’s rent was paid early", "The tenant may be right. TDS is cut on payment or credit, whichever comes first (section 393(1)(c))"],
                ["Old rent was paid now", "Arrears are taxed in the year you get them (section 23(1)), unless you already declared that rent"],
                ["The tenant showed the rent after TDS", "Your rent is the full amount, before TDS"],
                ["All the rent is on one co-owner", "Each owner with a fixed share is taxed on that share (section 24(1))"],
                ["Some rent is still unpaid", "The law counts rent “received or receivable” (section 21(1)(b)). So unpaid rent can still count"]], "tr-t")),
            ("How to give feedback in the AIS", ui.steps([
                ("Open the AIS", "Type incometax.gov.in yourself and log in. Open e-File, then Income Tax Return, then View AIS."),
                ("Find the rent entry", "In the Feedback column, click the button marked Optional."),
                ("Pick the closest choice", "Then give the right amount. The help page names only one choice, “Information is correct”, so we do not guess the others."),
                ("Keep the receipt", "The AIS then shows your figure next to the tenant’s. You can change your feedback later.")])),
            ("Questions", ui.faq([
                ("The AIS shows no rent. Can I leave it out?", "No. The help page says the AIS may not have everything. Declare the rent that is yours."),
                ("Does feedback change what the tenant filed?", "Not by itself. The AIS shows both figures. Ask the tenant to correct their side as well."),
                ("The tenant cut no TDS. Why does rent show?", "It may come from another report. We found no official page on how a tenant’s HRA claim reaches your AIS. Open the entry to see who reported it."),
                ("Which year’s rules are these?", "The section numbers are for tax year 2026-27 onwards. For 2025-26 and earlier, the 1961 Act and its forms still apply. The comparison of figures works for any year."),
                ("Is anything I type sent?", "No. It stays in this browser. Start again clears it.")])),
        ],
        sources=[FAQ, ACT, RULES], verified=VERIFIED,
    )]
