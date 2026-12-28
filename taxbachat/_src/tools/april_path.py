"""New tax year: what to do around 1 April (round 93 F2, English only). Layout and script: tools/life_path.py,
static/t/life-path.js; hook static/t/april-path.js. Tests: tests/april_path.json.

No rate, slab or limit is given: the February 2027 Budget comes before 1 April 2027, and the page says so. What must be done
before 31 March is on before-31-march-checklist and is only linked. Return dates are rows of tools/tax_calendar.py.
Read in the Income-tax Rules, 2026 as first notified (20 March 2026):
  rule 204(1) Form 122: "The assessee may furnish the following particulars in Form No. 122" (other salary, house property loss, other income, TDS/TCS);
  rule 205(1) Form 124: "The assessee shall furnish ... the evidence or the particulars of the claims ... in Form No. 124" (rent allowance, travel,
    home-loan interest, Chapter VIII deductions);
  rule 208(1) Form 125: "may be furnished by the specified senior citizen to the specified bank in Form No. 125";
  rule 211(1) Form 121: "A declaration under section 393(6) shall be furnished in Form No. 121".
Income-tax Act, 2025: section 393(6) "tax on such person's estimated total income of the tax year ... shall be nil"; section 202(4)(a) business: the choice "shall
  apply to subsequent tax years" and "may be withdrawn only once"; 202(4)(b) others choose "along with the return of income".
incometax.gov.in, new vs old regime FAQs (read 27 December 2026, written for the 1961 Act): "the employee has to intimate the employer regarding his intended
  tax regime during the year. If the employee does not make an intimation, it shall be presumed that the employee continues to be in the default tax regime";
  "the intimation made to the employer would not amount to exercising the option".
LUT for one financial year: Circular 8/8/2017-GST, read for tools/gst_year_end.py. Advance tax 15 June and Form 130: tools/tax_calendar.py."""
from tools.life_path import path, step
from tools.gst_year_end import LUT
from tools.leaving import SRC_ACT
import tools.tax_calendar as cal

VERIFIED = "2026-12-27"
SLUG = "april-new-tax-year-checklist"
RULES = ("Income-tax Rules, 2026 (as first notified, 20 March 2026): rules 204, 205, 208 and 211, for Forms 122, 124, 125 and 121",
         "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")
REGIME = ("e-Filing portal: questions on the new and old regime (telling your employer)", "https://www.incometax.gov.in/iec/foportal/help/new-tax-vs-old-tax-regime-faqs")

STEPS = [
    step("budget", "See what the February Budget changed", "It can change the tax rates and the forms for {ty}. Check before you pick a regime.",
         ("changes", "What has changed in tax"), val="budIso", say="After the February Budget"),
    step("old", "Finish the list for the year that is ending", "Some tax-saving steps for {oldTy} cannot be done after this date.",
         ("before-31-march-checklist", "What to do before 31 March"), when={"early": True}, val="oldIso", law=True),
    step("gst", "Registered for GST? Do the GST list", "Composition, quarterly returns and new bill numbers have their own dates.",
         ("gst-year-end-checklist", "GST steps for the year end"), when={"biz": True}, val="oldIso"),
    step("regime", "Tell {payer} which tax regime you want", "If you say nothing, tax is cut under the new regime. This is not your final choice: you make that when you file your return.",
         ("old-vs-new", "Compare the two regimes"), when={"paid": True}, val="nyIso"),
    step("f124", "Give your employer Form 124", "It carries your rent, travel, home-loan and tax-saving details. Most of these count only in the old regime.",
         ("payroll-investment-declaration", "What to declare"), when={"job": True, "claim": True}, val="nyIso"),
    step("f122", "Other income or a home-loan loss? Use Form 122", "It is optional. It helps {payer} cut the right tax, so you do not get a big bill later.",
         ("salary-tds-other-credits-form-122", "See how it changes your monthly tax"), when={"paid": True}, val="nyIso"),
    step("f121", "Give each bank a new Form 121", "It tells the bank your tax will be nil, so it should not cut tax from interest. Last year’s form does not cover the new year.",
         ("form-15g-15h-checker", "Can you give it?"), when={"nil": True}, val="nyIso"),
    step("f125", "Ask your pension bank about Form 125", "It is for people of 75 or more whose only income is a pension and interest from one bank. The bank works out the tax.",
         ("senior-75-no-return-check", "Do you qualify?"), when={"pen": True, "age": "75"}, val="nyIso"),
    step("bizreg", "Check the regime your business is in", "An earlier choice usually carries on. After leaving the new regime you can go back only once.",
         ("business-regime-switch-checker", "Is a switch still open to you?"), when={"biz": True}, val="nyIso"),
    step("lut", "File a new LUT before your first export bill", "A letter of undertaking lets you export without paying GST first. Each one lasts one financial year.",
         ("export-services-under-lut", "How the LUT works"), when={"exp": True}, val="nyIso"),
    step("ppf", "Have a PPF account? Pay in by the 5th", "Money paid in by the 5th earns interest for that month.",
         ("ppf-calculator", "See how your PPF grows"), val="ppfIso"),
    step("slip", "Check the tax cut from your first pay or pension", "Make sure the regime is the one you asked for. If it is wrong, ask for a change now.",
         ("tds-rest-of-year-calculator", "Work out the monthly tax"), when={"paid": True}, val="slipIso"),
    step("adv", "See if you must pay advance tax", "It is for people whose tax is not fully cut by a payer. The first part is due by this date.",
         ("advance-tax-calculator", "Work out each part"), when={"adv": True}, val="junIso", law=True),
    step("f130", "Collect Form 130 for {oldTy}", "It shows the pay and the tax cut last year. It took the place of Form 16.",
         ("form-16-reader", "What each part means"), when={"paid": True}, val="junIso", say="By the middle of June"),
    step("ret", "File your return for {oldTy}", "The new year’s forms do not change last year’s return.{retNote}",
         ("pre-filing-checklist", "Get ready to file"), when={"ret": True}, val="retIso", law=True),
]
_PLAIN = {"regime": "Tell your employer or pension bank which tax regime you want", "f130": "Collect Form 130 for the year that ended",
          "ret": "File your return for the year that ended"}
for _s in STEPS:
    if _s["id"] in _PLAIN:
        _s["plain"] = _PLAIN[_s["id"]]


def tools(ui):
    fs, sel, date, chk = ui.fs, ui.sel, ui.date, ui.chk
    form = (fs("You",
               date("start", "Plan from this day", "Today is fine. We use the nearest 1 April")
               + sel("work", "Where does your money come from?", [("sal", "A salary"), ("pen", "A pension"), ("biz", "My own business or freelance work"),
                                                                 ("both", "A salary and my own business"), ("oth", "Interest, rent or other income")], pick="sal")
               + sel("age", "Your age in the new year", [("u60", "Under 60"), ("60", "60 to 74"), ("75", "75 or more")], pick="u60"))
            + fs("Tick what applies",
                 chk("claim", "I claim rent, a home loan or tax-saving investments")
                 + chk("nil", "My tax for the new year is likely to be nil")
                 + chk("exp", "I sell abroad without charging GST")))
    return [path(
        ui, slug=SLUG, steps=STEPS, base="start", hook="t/april-path.js", group="tax", also=["salary", "filing"], order=44, who=["salaried", "senior", "biz"],
        ask="Enter the day you are planning from.",
        bands=[(None, "In date order")],
        now="Now, if it is not done",
        sub="", share="What to do when the new tax year starts on 1 April.",
        name="New tax year checklist for 1 April",
        title="What to do on 1 April: new tax year checklist",
        blurb="A short dated list for the new tax year: regime, Forms 121, 122 and 124, LUT, PPF, your first payslip and advance tax.",
        desc="What to do on 1 April when the new tax year starts: tell your employer your regime, give banks Form 121, renew your LUT and check your first payslip.",
        keywords=["what to do on 1 april", "new financial year checklist", "1 april 2027", "new tax year 2027-28", "form 124 to employer", "form 121 april", "tax regime declaration to employer",
                  "april tax planning", "start of financial year checklist", "naya financial year kya kare", "form 122"],
        h1="What to do when the new tax year starts on 1 April",
        lede="A few small jobs in April save trouble for the whole year. Tell us how you earn, and get a short list in date order.",
        form=form,
        example={"start": "2026-12-27", "work": "sal", "age": "u60", "claim": "true"},
        out_title="Your new-year list",
        assume="Form numbers are those in the Income-tax Rules, 2026 as first notified. For a resident individual with a business that needs no tax audit.",
        small="Information, not advice. Not connected with the Income Tax Department. Check a form’s number on the e-filing portal before you use it.",
        next=[("budget-proposal-or-law", "Heard about a Budget change? See if it is law yet", "en"),  # round-99
              ("year-end-31-march-planner", "First, plan before 31 March", "en"),
              ("parents-tax-concierge", "Doing this for your parents too?", "en")],
        sections=[
            ("What we do not know yet", "<p>We wrote this on 27 December 2026. The Budget usually comes in February, so the one for 2027-28 was still to come.</p>" + ui.bullets([
                "<b>Not known:</b> the tax rates, slabs, rebate and deduction limits for 2027-28. This page gives none.",
                "<b>Could change:</b> a form’s number or a due date.",
                "<b>So:</b> pick your regime only after the Budget. The calculators we link to use 2026-27 rules until the new ones are added."])),
            ("A worked example", "<p>Meera has a salary and pays rent. She plans on 27 December 2026.</p>" + ui.bullets([
                "By 31 March 2027 she finishes her 2026-27 list.",
                "On 1 April she tells HR her regime and gives Form 124 with her rent details.",
                "At the end of April she checks her payslip. The tax matches the regime she chose.",
                "Her fixed deposits earn enough to be taxed, so she does not give Form 121."])),
            ("Which form goes to whom", ui.table(["Form", "You give it to", "What it is for"], [
                ["121", "Each bank or payer", "Your tax will be nil, so no tax should be cut. It replaced Forms 15G and 15H"],
                ["122", "Your employer or pension payer", "Other income, a loss on a house, and tax already cut. Optional"],
                ["124", "Your employer", "Proof or details of rent, travel, home loan and deductions"],
                ["125", "Your pension bank", "For some people of 75 or more"]], "ap-t")),
            ("Questions", ui.faq([
                ("Is what I tell my employer final?", "No. The e-filing portal says telling your employer is not the same as choosing. If you have no business income, you choose in your return. "
                 "With business income, a choice made once carries on, so take more care."),
                ("What if I do not tell my employer?", "The portal says you are taken to be in the new regime, and tax is cut that way. You can still choose the old regime in your return if you file on time."),
                ("Can one Form 121 cover all my banks?", "No, each bank needs its own. From 1 April 2027 the law also lets you give one to your depository for listed shares and bonds in demat. "
                 "See " + ui.brk("form-15g-15h", "Form 121") + "."),
                ("Do I need all this on 1 April itself?", "No. Only dates marked “fixed” are legal last dates. But banks and payroll teams start cutting tax early, so the first days of April are best. " + ui.tool("calendar", "See every tax date") + "."),
                ("Is anything I enter sent or saved?", "Nothing is sent. Your answers and ticks stay in this browser until you press Start again or clear them."),
            ])),
        ],
        css=".tt.ap-t th,.tt.ap-t td{text-align:start;white-space:normal}",
        sources=[RULES, SRC_ACT, REGIME, LUT, cal.FAQ], verified=VERIFIED)]
