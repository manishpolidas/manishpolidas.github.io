"""Family return filing tracker: one row per person, with the due date for the return, days left, the e-verify date and the
next step, kept in this browser. Dates for tax year 2026-27 are the ones in tools/tax_calendar.py (see DUES in the script);
the e-verify window is the one in data/basics.py and the portal FAQ cited on tools/assistant.py. Script: static/t/fam-returns.js.
See _src/TOOLS.md."""
import tools.tax_calendar as cal

VERIFIED = "2026-12-17"

# Each date the script uses must still be the calendar's date and status; the build stops if the calendar moves.
_NEED = {"itr12-ty2627": ("2027-07-31", "set"), "itr34-ty2627": ("2027-08-31", "usual"), "itr-audit-ty2627": ("2027-10-31", "usual"),
         "itr-tp-ty2627": ("2027-11-30", "usual"), "belated-ty2627": ("2027-12-31", "set"), "revised-ty2627": ("2028-03-31", "set")}
_have = {x["id"]: (x["iso"], x["status"]) for x in cal.items()}
for _k, _v in _NEED.items():
    assert _have.get(_k) == _v, "tax_calendar changed for " + _k + ": update DUES in static/t/fam-returns.js"

CATS = [("sal", "Salary, pension or investments, no business (ITR-1 or ITR-2)"),
        ("biz", "Business or profession, no audit (or a partner in such a firm)"),
        ("aud", "Accounts need a tax audit"),
        ("tp", "Transfer pricing report needed")]
FORMS = [("", "Not sure yet"), ("ITR-1", "ITR-1"), ("ITR-2", "ITR-2"), ("ITR-3", "ITR-3"), ("ITR-4", "ITR-4"), ("other", "Another form")]
STATUS = [("docs", "Documents pending"), ("filed", "Filed, not e-verified"), ("ever", "E-verified"),
          ("proc", "Processed"), ("refund", "Refund received"), ("notice", "Notice received")]


def tools(ui):
    fld, sel, datef, fs = ui.fld, ui.sel, ui.date, ui.fs
    row = (fld("nm_{i}", "Name or initials", "Not a PAN or Aadhaar number. Initials are enough, for example Mum", "", kind="text")
           + sel("cat_{i}", "Category (2026-27)", CATS, pick="sal")
           + sel("frm_{i}", "ITR form", FORMS, pick="")
           + sel("st_{i}", "Status", STATUS, pick="docs")
           + datef("fd_{i}", "Date filed", "Only once filed")
           + fld("nt_{i}", "Note", "Optional", "", kind="text"))
    keep = ('<p class="fr-keep"><button type="button" class="lnk" id="fr-exp">Download my list (JSON)</button> '
            '<label class="lnk fr-imp">Load a list <input type="file" id="fr-file" accept=".json,application/json" hidden></label></p>'
            '<p id="fr-msg" class="fr-msg" role="status" aria-live="polite"></p>')
    form = (ui.rep("fr", "People in your family who file a return", row, label="Person", add="Add a person", least=1, most=30,
                   note="Your list stays in this browser. It is saved here as you type and goes nowhere else. Not linked to the income tax portal: you update the status yourself.")
            + fs("Keep or move your list", keep))
    return [dict(
        slug="family-return-tracker",
        group="filing", also=["family"], order=70,
        name="Family return filing tracker",
        blurb="Track each family member's return for 2026-27: due date, days left, e-verify date and next step, with a calendar file.",
        keywords=["family itr tracker", "itr filing tracker", "e verify itr 30 days", "itr due date family", "track returns parents",
                  "itr status tracker", "filing deadline reminder", "itr e verification deadline", "return filing checklist family"],
        h1="Family return filing tracker",
        lede="Add each person who files a return. You see the due date, days left, the date to e-verify and the next step for each, "
             "sorted by the earliest date. Download a calendar file or a printable summary.",
        form=form,
        script="t/fam-returns.js",
        example={"nm_1": "Me", "cat_1": "sal", "frm_1": "ITR-2", "st_1": "docs", "fd_1": "", "nt_1": "Waiting for Form 130",
                 "nm_2": "Dad", "cat_2": "sal", "frm_2": "ITR-1", "st_2": "filed", "fd_2": "2027-07-01", "nt_2": "",
                 "nm_3": "Uncle's shop", "cat_3": "biz", "frm_3": "ITR-4", "st_3": "docs", "fd_3": "", "nt_3": ""},
        empty="Add a person to see their due date and next step.",
        out_title="Return status by person",
        related=["belated-return-2025-26", "reply-to-a-mismatch-notice"],
        assume="Dates are for tax year 2026-27 and come from this site's tax calendar. A date marked as usual is the date expected each year: "
               "confirm it on the portal. Nothing here is linked to the income tax portal, so you update each status yourself. "
               "Your list is kept only in this browser.",
        sections=[
            ("Where each date comes from", ui.table(["Who", "Date", "How sure"], [
                ["Salary, pension or investments, no business", "31 July 2027", cal.STATUS["set"]],
                ["Business or profession, no audit, and partners of such firms", "31 August 2027", cal.STATUS["usual"] + " (shown as: confirm on the portal)"],
                ["Accounts need a tax audit", "31 October 2027", cal.STATUS["usual"] + " (shown as: confirm on the portal)"],
                ["Transfer pricing report needed", "30 November 2027", cal.STATUS["usual"] + " (shown as: confirm on the portal)"],
                ["Late return, any filer", "31 December 2027", cal.STATUS["set"]],
            ]) + "<p>See the " + ui.tool("calendar", "tax calendar") + " for the source of each date.</p>"),
            ("How the e-verify date is counted", ui.bullets([
                "A return is not complete until you e-verify it, by Aadhaar OTP or net banking, within 30 days of filing.",
                "This tracker counts the day you file as day 0, so the last day is 30 days later. Filed on 1 July: 31 July. Check the exact count on the portal, whose FAQ is linked below.",
                "If the 30 days are missed, the portal’s e-verify FAQ says the return is treated as not filed, with all the consequences of not filing; you can ask for condonation of the delay with a reason, and the return counts only once that is approved. See the " + ui.tool("itr-filing-guide", "filing guide") + ".",
            ])),
            ("Before you file for each person", ui.bullets([
                ui.tool("which-itr-form", "Which ITR form?"), ui.tool("pre-filing-checklist", "Pre-filing checklist"),
                ui.tool("itr-filing-guide", "Filing guide"), ui.tool("refund-estimator", "Refund estimator"),
                ui.tool("late-filing-fee-calculator", "Late filing fee calculator"), ui.tool("revised-return-checker", "Revised return checker"),
                ui.tool("notice-explainer", "Notice explainer"),
            ])),
            ("Questions", ui.faq([
                ("Should I type a PAN or Aadhaar number?", "No. Use a name or initials. If the text looks like a PAN, the page leaves it out of the list and tells you."),
                ("Is my list sent anywhere?", "No. It is kept in this browser and never leaves it."),
                ("Does it check the portal for me?", "No. It is not linked to the income tax portal. You update each status yourself."),
            ])),
        ],
        sources=[("e-filing portal: e-verify your return FAQs (30 days; otherwise treated as not filed; condonation)", "https://www.incometax.gov.in/iec/foportal/help/e-filing-e-verify-your-return-faq"),
                 ("e-filing portal: 30 days to e-verify", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/itr-v-faqs30-days-timeline-e-verification-returns"),
                 ("e-filing portal: return filing FAQs (Income-tax Act, 2025)", cal.FAQ[1])],
        verified=VERIFIED,
        css=".fr-keep{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center}.fr-imp{cursor:pointer}.fr-msg{margin:6px 0 0;font-size:14px}"
            ".fr-sum li{margin:4px 0}",
    )]
