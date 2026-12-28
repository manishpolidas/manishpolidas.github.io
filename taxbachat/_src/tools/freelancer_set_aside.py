"""Freelancer tax set-aside ledger: a running list of fees received (date, amount, client in India or abroad, GST
charged, TDS cut), each with what to put aside for income tax and GST, the advance tax instalments for the year, and
warnings near the 50% presumptive scheme's limit and the GST registration limit. Kept only in this browser (the
calculator autosave, with a Clear button). English only (owner, 26 Dec 2026). Script: static/t/fl-setaside.js.
Tests: tests/freelancer_set_aside.json.

Engines reused, not copied: TB.biz.freelance (biz-common.js, with TB.auditRule from audit-rule.js) for the profit and
tax both ways, as the freelancer tax calculator does; TB.biz.advance for the instalments; TB.gstb.regLimit (gstb-lib.js,
with tools/gst_basics.py GROUPS) for the GST registration limit, as the business limits meter does.

Read on 2026-12-26 in the local Gazette text of the Income-tax Act, 2025:
  - section 58(2), Table Sl. No. 3 (Gazette pages 89 to 90): the 50% scheme for a profession "as referred to in section
    62(4)", within its receipts limit (the limits are TB.auditRule's). The Finance Act, 2026 (section 40) omits only
    58(11)(a)(i).
  - section 62(4) (Gazette page 97): "specified profession" means "(a) legal, medical, engineering, architectural,
    accountancy, technical consultancy, interior decoration, information technology or company secretary; or (b) any
    other profession, as may be notified by the Board in this behalf."
  - section 408(1) (Gazette page 434): advance tax "in four instalments during each financial year", the due dates in
    its Table; 408(2): an assessee with income under "section 58(2) (Table: Sl. No. 1 or 3), shall pay the whole amount
    of advance tax on ... or before the 15th March."
Not confirmed, hedged on the page: the GST rate on the user's service (the user types the GST charged); whether a
supply abroad meets the export conditions (IGST Act section 2(6)); input tax credit is ignored (set-aside is the GST
charged in full). The set-aside share is the extra tax the fees add, spread evenly over the year's fees.
"""

from tools.gst_basics import GROUPS, S_22, S_GUIDE

VERIFIED = "2026-12-26"
SLUG = "freelancer-tax-set-aside"

ACT = ("Income-tax Act, 2025: section 58(2), Table Sl. No. 3, Gazette pages 89 to 90; section 62(4), page 97; section "
       "408, page 434 (e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 40: amendment of section 58 (omits section 58(11)(a)(i) only)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = (".fsa-t td:nth-child(n+3){text-align:end}.fsa-l{margin:6px 0;padding-inline-start:22px}.fsa-l li{margin:5px 0}"
       ".fsa-clr{margin:4px 0 0}")


def tools(ui):
    fs, seg, sel, fld, opt, rep, chk = ui.fs, ui.seg, ui.sel, ui.fld, ui.opt, ui.rep, ui.chk
    states = [("", "Pick your state")] + sorted(ui.C.STATES.items(), key=lambda x: x[1])
    row = (ui.date("dt_{i}", "Date received", "The day the money reached your account")
           + fld("amt_{i}", "Fee received", "Before GST; before TDS if the client cut any", "50,000")
           + sel("cl_{i}", "Client", [("in", "In India"), ("ab", "Abroad")], pick="in")
           + fld("gst_{i}", "GST charged on it", "Blank if not registered, or for an export under LUT")
           + fld("tds_{i}", "TDS the client cut", "Shown on the client's TDS certificate and in your AIS"))
    form = ('<div class="fsa">'
            + fs("Your work",
                 seg("prof", "Your profession", [("yes", "On the 50% list"), ("no", "Other freelance work")],
                     "The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical "
                     "consultancy, interior decoration, information technology, company secretary")
                 + seg("route", "Profit to be taxed", [("pres", "50% of fees (presumptive)"), ("act", "Actual profit")])
                 + fld("costs", "Your costs, % of fees", "For actual profit: rent, internet, software, travel, "
                       "depreciation", "", dec=True)
                 + fld("year", "Fees you expect for the whole year", "April 2026 to March 2027. Blank: the total of the "
                       "ledger below", "")
                 + fld("age", "Age on 31 March 2027", "Blank counts as under 60", "35", p="age")
                 + fld("sal", "Salary and other income", "For the year. Its own TDS is taken to cover its own tax",
                       p="salary"))
            + fs("GST",
                 chk("gstreg", "I am registered for GST", "Tick if you have a GSTIN")
                 + sel("state", "Your state or union territory", states, "For the registration limit, lower in some "
                       "states", p="state"))
            + rep("lg", "Your receipts ledger", row, label="Receipt", add="Add a receipt", least=1, most=60,
                  note="Your ledger stays in this browser: it is saved here as you type and sent nowhere.")
            + '<p class="fsa-clr"><button type="button" class="lnk" id="fsa-clear">Clear my ledger</button> '
              '<span id="fsa-msg" class="small" role="status" aria-live="polite"></span></p>'
            + "</div>")
    return [dict(
        slug=SLUG,
        group="business", also=["money"], order=44, who=["biz"],
        name="Freelancer tax set-aside ledger",
        blurb="Log each fee as it comes in and see what to put aside for income tax and GST, the advance tax dates, and "
              "how close you are to the 50% scheme and GST limits.",
        keywords=["freelancer tax set aside", "how much tax to save freelancer", "freelancer ledger", "44ada",
                  "section 58", "advance tax freelancer", "gst registration limit freelancer", "freelance income tracker",
                  "set aside for tax", "consultant tax savings"],
        h1="Freelancer tax set-aside ledger",
        title=f"Freelancer tax set-aside ledger: income tax and GST per fee, FY {ui.TAX_YEAR}",
        desc=f"Freelancer tax set-aside ledger for FY {ui.TAX_YEAR}: log each fee and see what to keep aside for "
             "income tax and GST, and the advance tax dates. Kept in your browser.",
        lede="For freelancers and consultants paid fee by fee. Log each receipt as it arrives: the ledger shows what to "
             "move to a separate account for income tax and GST, the advance tax due by each date, and a warning as you "
             "near the 50% scheme's limit or the GST registration limit. It stays in this browser.",
        form=form,
        script="t/fl-setaside.js",
        scripts=("t/biz-common.js", "t/audit-rule.js", "t/gstb-lib.js"),
        layout="stack",
        data=dict(groups=GROUPS, fy=ui.TAX_YEAR),
        example={"prof": "yes", "route": "pres", "year": "1800000", "dt_1": "2026-04-20", "amt_1": "150000",
                 "cl_1": "in", "tds_1": "15000", "dt_2": "2026-05-18", "amt_2": "200000", "cl_2": "ab"},
        empty="Add a fee you received to see what to set aside.",
        out_title=f"Your set-aside, tax year {ui.TAX_YEAR}",
        related=["presumptive-tax-for-professionals", "advance-tax", "one-advance-tax-payment-for-presumptive-tax",
                 "gst-registration-threshold", "export-services-under-lut"],
        next=[("creator-tax-kit", "YouTuber or influencer? Creator tax kit", "en"),
              ("gst-lut-renewal-checker", "Foreign clients? See if you need a new LUT", "en"),  # round-113
              ("freelancer-tax-calculator", "Freelancer tax calculator"),
              ("advance-tax-payment-log", "Log your advance tax payments"),
              ("gst-registration-checker", "Do you need GST registration?"),
              ("income-proof-pack", "Income proof pack for a visa or loan", "en"),  # round-67 income-proof-pack
              ("freelancer-invoice-maker", "Make an invoice with GST and TDS", "en"),  # round-68 freelancer-invoice-maker
              ("gig-worker-earnings-calculator", "Ride or drive for an app? Your real hourly pay", "en"),
              ("gig-social-security-checker", "App worker? See if you can register for benefits", "en")],  # round-84 gig-worker-earnings-calculator
        assume="Information, not advice. The income tax to set aside is the extra tax your fees add for the year (in the "
               "regime that costs less), spread evenly over the year's fees, less the TDS each client cut. GST to set "
               "aside is the GST you charged, in full: input tax credit is not taken off. Your salary's own TDS is "
               "taken to cover its tax.",
        css=CSS,
        sections=[
            ("How it works", ui.steps([
                ("The year's tax on your fees", "The fees you expect for the year (or the ledger's total) go through the "
                 "freelancer tax calculator's engine: 50% of fees under section 58(2) Sl. No. 3 if your profession is on "
                 "the list and within the limit, else fees less your costs. The tax with the fees, less the tax without "
                 "them, is what the fees cost you."),
                ("A share of each fee", "That tax divided by the year's fees is the share to set aside from each fee. "
                 "TDS the client already cut comes off that fee's share."),
                ("GST", "If you are registered, the GST you charged on a fee belongs to the government: set it all "
                 "aside until you file your GST return."),
                ("Advance tax", "The year's tax on your fees less TDS, by the dates in section 408: all of it by 15 March "
                 "under the presumptive scheme (408(2)), or 15%, 45%, 75% and 100% by the four dates."),
            ])),
            ("Before you rely on it", ui.bullets([
                "The 50% scheme is for a profession on the section 62(4) list, or one the Board notifies. If your work "
                "is not on it, pick “Other freelance work”: your actual profit is taxed, and books are needed.",
                "Fees from clients abroad count toward the GST registration limit too. If you are registered, an export "
                "under a letter of undertaking (LUT) is usually charged no GST, if it meets the export conditions of the "
                "IGST Act; see " + ui.tool("gst-registration-checker", "the GST registration checker") + ".",
                "Fees spread unevenly? The set-aside share uses the whole year's estimate: update “Fees you expect” as "
                "the year goes on.",
                "Your ledger is kept only in this browser. “Clear my ledger” or “Start again” deletes it.",
            ])),
            ("Questions", ui.faq([
                ("Why not just keep 30% aside?", "Because most freelancers on the 50% scheme pay far less than that, and "
                 "a flat figure either locks up cash or falls short. The share here is worked out from your own year."),
                ("Is my ledger sent anywhere?", "No. It is saved in this browser and never leaves it. Download the CSV to "
                 "keep a copy."),
                ("What if I cross the 50% scheme's limit mid-year?", "The scheme is for the year as a whole: if the "
                 "year's fees go over its limit, your actual profit is taxed for the whole year. The ledger warns you "
                 "as you near it."),
            ])),
        ],
        sources=[ACT, FA, S_22, S_GUIDE],
        verified=VERIFIED,
    )]
