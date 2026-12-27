"""Taking over a family member's business after a death (round 82, English only): who files which return, the most that can be asked from what the
person left, and the dates. Script: static/t/biz-after-death.js. Tests: tests/business_after_death.json. Read by bereaved people: keep it gentle.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 302 (pages 339 to 340, old 159): (1) the legal representative "shall be liable to pay any sum which the deceased would have been liable
    to pay if he had not died"; (2) proceedings continue "from the stage at which it stood on the date of the death"; (3) deemed an assessee;
    (4) liability "limited to the extent to which the estate of the deceased is capable of meeting the liability"; (5) personally liable if, while
    the tax "remains undischarged, he creates a charge on or disposes of or parts with any assets of the estate"; (6) that is "limited to the value
    of the asset so charged, disposed of or parted with". No exception for ordinary sales of stock is written there.
  - section 312 (page 345, old 168): the executor is taxed on the estate's income until it is fully distributed.
  - section 313 (pages 345 to 346, old 170) deals with succession to a business "otherwise than on death", so it is not used here.
  - section 119(2) (page 156, old 78(2)): no one but the person who made a loss carries it forward, where the business passed "otherwise than by
    inheritance".
  - section 263(1) (pages 290 to 291): who must file. Dates come from tools/tax_calendar.py (31 August: Finance Act, 2026).
  - section 536(2)(c) (page 491): proceedings about years beginning before 1 April 2026 stay under the 1961 Act.
Fact.html (Finance Act, 2026) searched: no change to 302, 312, 313.
Not confirmed, hedged on the page: how the limit is shared among several heirs; other debts of the estate; ordinary stock sales under 302(5); an
heir using the person's old business losses; GST, licences and TAN after a death (GST sites not reachable)."""
import tools.tax_calendar as cal

SLUG = "family-business-after-a-death"
VERIFIED = "2026-12-27"

_D = {x["id"]: x["iso"] for x in cal.items()}
# tax year (first calendar year) -> return dates: n no audit, a audit, late last day for a late return
DATES = {"2025": {"n": _D["itr34-ay2627"], "a": _D["itr-audit-ay2627"], "late": _D["belated-ay2627"]},
         "2026": {"n": _D["itr34-ty2627"], "a": _D["itr-audit-ty2627"], "late": _D["belated-ty2627"]}}
# quarter of tax year 2026-27 -> TDS statement date
TDSQ = [_D["tdsq1-2026"], _D["tdsq2-2026"], _D["tdsq3-2027"], _D["tdsq4-2027"]]

ACT = ("Income-tax Act, 2025: section 302, legal representatives (Gazette pages 339 to 340); section 312, executors (page 345); section 119(2), "
       "losses when a business passes on (page 156); section 263(1), who files (pages 290 to 291); section 536(2)(c), earlier years (page 491)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
MANUAL = ("e-Filing portal: register as legal heir, user manual", "https://www.incometax.gov.in/iec/foportal/help/RegisterasLegalHeirUserManual")

CSS = ".bd-l{margin:6px 0 0;padding-inline-start:20px}.bd-l li{margin:6px 0}"


def tools(ui):
    fs, sel, fld, date = ui.fs, ui.sel, ui.fld, ui.date
    ny = [("ns", "Not sure"), ("yes", "Yes"), ("no", "No")]
    form = (fs("The business",
               date("dod", "Date they passed away", "This is all you need to start. Everything else can wait")
               + sel("bz", "What happens to the business now?", [("ns", "Not decided yet"), ("me", "I will carry it on"),
                                                                 ("exe", "An executor runs it for the estate"), ("stop", "It has stopped")])
               + sel("prev", "Had they filed the return for the year before?", ny)
               + sel("aud", "Do the accounts need a tax audit?", ny, "Their accountant will know")
               + sel("tds", "Did the business deduct TDS?", ny, "For example on salaries, rent or contractors"))
            + fs("What they left, and tax owed",
                 fld("est", "Value of everything they left", "Business and personal, before paying any tax. Include anything already sold or given away")
                 + fld("owe", "Tax still owed", "Old demands, and the tax on their final return if you know it")
                 + fld("sold", "Part already sold, pledged or given away", "Only what was parted with while tax was still unpaid"),
                 note="Rough figures are fine. Leave blank what you do not know."))
    return [dict(
        slug=SLUG, group="family", also=["business"], order=73, who=["biz", "senior"],
        name="Family business after a death",
        title="Taking over a family business after a death: the tax steps",
        blurb="Looking after the business of someone who has died? See who files which return, the dates, and the limit on what you can be asked to pay.",
        keywords=["legal heir business tax", "proprietor death income tax", "legal representative liability", "section 302", "section 159",
                  "father died business income tax", "tax demand after death", "heir liable for tax", "sole proprietor death"],
        h1="Taking over a family business after a death",
        desc="Looking after the business of someone who has died? See who files which return, the dates, and the limit on what the family can be asked to pay.",
        lede="We are sorry for your loss. This page sets out the income tax steps when someone who ran their own business has died: "
             "which returns are needed, who files them and by when. It also shows the limit on what you can be asked to pay. "
             "Take it one step at a time. Nothing leaves your browser.",
        form=form, script="t/biz-after-death.js", css=CSS, data={"dates": DATES, "tdsq": TDSQ},
        example={"dod": "2026-09-15", "bz": "me", "prev": "yes", "aud": "no", "tds": "yes", "est": "1500000", "owe": "240000", "sold": "0"},
        empty="Enter the date they passed away. The rest can wait.",
        out_title="What needs doing, and the limit",
        next=[("death-in-family-path", "The whole list: what to do after a death, in order", "en"),  # round-90
              ("tax-after-a-death", "Work out the final return"),
              ("closed-business-receipts-tax-calculator", "Money that comes in after the business has stopped", "en"),
              ("closing-a-firm-tax-checklist", "If the business is closing: the tax steps", "en"),
              ("who-signs-the-return", "Who can sign the return", "en")],
        assume="For a business owned by one person living in India. A partner’s share in a firm is different. The limit is on income tax only.",
        small="Information, not advice. Not the Income Tax Department.",
        sections=[
            ("Do you pay from your own money?", ui.bullets([
                "Usually not. Section 302 of the Income-tax Act, 2025 (old 159) makes the legal heir answerable for the person’s tax, but only as far as what they left can pay it.",
                "There is one exception. If you sell, pledge or give away something they left while the tax is still unpaid, you can be asked to pay yourself, up to the value of that item.",
                "So, where you can, settle the tax before the property is shared out. The section makes no exception for everyday sales of stock, so ask a chartered accountant how to keep trading safely.",
            ])),
            ("Whose income is it?", ui.table(["Income", "Whose return"], [
                ["Earned up to the date of death", "Theirs. The legal heir files it for them"],
                ["Earned afterwards, if you carry on the business", "Yours, along with your other income"],
                ["Earned afterwards, if an executor runs it for the estate", "The estate’s, filed by the executor, until everything is shared out (section 312, old 168)"],
            ]) + "<p>The Act does not spell out the middle line for a death. It is the usual reading.</p>"),
            ("Letters and demands", "<p>A notice or case that was open carries on with the legal heir, from the point it had reached. A new one can also be sent to you "
             "in that role. Reply by its date, say that the person has died, and attach the death certificate. For years up to 2025-26 the 1961 Act and its "
             "forms still apply; its section 159 covers the same ground.</p>"),
            ("Questions", ui.faq([
                ("There are several heirs. Who pays?", "The Act speaks of every legal representative, and limits the tax to what the estate can meet. It does not say how heirs share it. Agree on one person to deal with the tax, and take advice if there is a dispute."),
                ("What if they also owed money to banks or suppliers?", "This page does not rank those debts against tax. If what they left may not cover everything, speak to a lawyer or chartered accountant before paying anyone."),
                ("Can I use their old business losses?", "Possibly. Section 119(2) (old 78) stops a new owner from using past losses unless the business came by inheritance. Ask a chartered accountant to confirm it for your case."),
                ("Can I keep using their PAN for the business?", "Use it only for their own returns and tax. For business you carry on, use your own PAN."),
                ("What about GST, licences and the bank account?", "They need their own steps, and this page has not checked those rules. Ask the GST helpdesk, the bank and each licence office what they need from an heir."),
            ])),
        ],
        sources=[ACT, MANUAL, cal.FAQ], verified=VERIFIED,
    )]
