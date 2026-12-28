"""EPF withdrawal tax: tax-free after five years of continuous service (or a forced exit), else the taxable parts,
the TDS the EPFO would cut (rate, limit and no-PAN rate from the TDS rate finder's row) and the extra tax.
Script: static/t/epf-withdrawal.js. See _src/TOOLS.md."""

from tools import tds_tcs

VERIFIED = "2026-12-17"

SRC = [
    ("Income-tax Act, 2025, section 392 (TDS on salary and on provident fund payouts), on the Income Tax Department site",
     "https://www.incometaxindia.gov.in/w/section-392-6"),
    ("Income Tax Department: TDS rate charts", "https://www.incometaxindia.gov.in/w/tds-rates-1"),
    ("EPFO: frequently asked questions on claims and withdrawals", "https://www.epfindia.gov.in/site_en/FAQ.php"),
]


def _epf_row():
    r = next(x for x in tds_tcs._rows() if x["id"] == "epf")
    return {"rate": r["rate"], "thr": r["thr"], "np": r["np"], "sec": r["n25"], "old": r["old"]}


def tools(ui):
    fld, seg, fs, opt, chk = ui.fld, ui.seg, ui.fs, ui.opt, ui.chk
    row = _epf_row()
    yn = [("y", "Yes"), ("n", "No")]
    en = lambda t: f'<span lang="en-IN">{t}</span>'
    # round-106 H17: years, one total, why and PAN first; the passbook split, Form 121 and other income are folded with the same
    # names, defaults and words. A fold with a figure in it opens by itself (openFilled in static/tools.js). The split wins over
    # the total when both are filled (static/t/epf-withdrawal.js). New words are in English on every language page.
    form = (
        fs("Your service and why you are withdrawing",
           fld("yrs", "Years of continuous service", "Count earlier jobs too if their PF was transferred into this account", "3", dec=True)
           + '<div lang="en-IN">' + fld("tot", "Total you are withdrawing", "₹ Your share, the employer’s and the interest, without the pension part", "1,00,000") + "</div>"
           + seg("why", "Why did the job end?", [("job", "Job change, resignation or other"),
                                                ("forced", "Ill-health, employer's business closed, or another reason beyond your control")],
                 small="A forced exit keeps the withdrawal tax-free even before five years")
           + seg("pan", "Is your PAN linked to your UAN?", yn),
           "")
        + opt("What you are withdrawing",
             fld("ee", "Your own contributions", "₹ you put in (employee share, including VPF)", "60,000")
             + fld("er", "Employer's contributions", "₹ your employer put into EPF (not the pension part)", "25,000")
             + fld("int", "Interest (total)", "₹ interest in the passbook. Leave the two boxes below blank to split it in the ratio of the shares.", "15,000")
             + opt("Split the interest (optional)",
                   fld("inte", "Interest on your own contributions", "₹ from the passbook", "0")
                   + fld("intr", "Interest on the employer's contributions", "₹ from the passbook", "0"))
             + fld("c80", "Your contributions on which you claimed 80C (now section 123)", "₹ claimed as a deduction in earlier years (old regime only). 0 if none or new regime.", "0"),
             en("Passbook split, for the tax"))
        + opt("TDS details",
             seg("f15", "Did you give Form 121 (earlier 15G or 15H)?", [("n", "No"), ("y", "Yes")],
                   small="Only if your total tax for the year will be nil"),
             en("Gave Form 121? Open this"))
        + opt("Your other income this year (for the tax estimate)",
              fld("sal", "Salary for the year", "₹ gross salary from this and any new job", "0", p="salary")
              + fld("oth", "Other taxable income", "₹ interest, rent after 30% and the like", "0")
              + seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], p="regime"))
    )
    desc = ("EPF withdrawal tax calculator: whether your PF is tax-free, the TDS the EPFO would cut, how to avoid it "
            "and the extra tax on the taxable part.")
    return [dict(
        slug="epf-withdrawal-tax-calculator",
        group="salary", also=["money", "schemes"], order=72,
        name="EPF withdrawal tax calculator",
        title="EPF withdrawal tax calculator: TDS and tax",
        desc=desc,
        blurb="Is your PF withdrawal tax-free? The five-year rule, the TDS that would be cut, how to avoid it and the tax on the taxable part.",
        keywords=["epf withdrawal", "pf withdrawal tax", "tds on pf", "192a", "392(7)", "five years", "5 years", "form 15g", "form 121",
                  "provident fund", "premature withdrawal", "uan", "pf final settlement"],
        h1="EPF withdrawal tax calculator",
        lede="Enter your years of service and what you are withdrawing. You see whether it is tax-free, the TDS that would be cut "
             "and whether you can avoid it, and a rough estimate of any extra tax.",
        form=form,
        script="t/epf-withdrawal.js",
        data=row,
        example={"yrs": "3", "ee": "60000", "er": "25000", "int": "15000", "pan": "y", "f15": "n"},
        empty="Enter your years of service and the amount to see the result.",
        out_title="Tax on your EPF withdrawal",
        next=[("pf-early-withdrawal-recompute", "Out before five years? The tax, year by year", "en")],  # round-74 pf-early-withdrawal-recompute
        related=["epf-withdrawal-after-five-years", "epf-and-vpf", "employer-pf-contribution"],
        assume=f"TDS at {row['rate']:.0%} when the payout is ₹{row['thr']:,} or more ({row['np']:.0%} without PAN; section 392(7) of the Income-tax Act, 2025), as in the "
               "TDS rate finder. The split of the taxable part is as usually applied; check with a CA. Tax is a rough estimate "
               "for the year, not a recalculation of earlier years.",
        sections=[
            ("How this is worked out", ui.steps([
                ("Five years of continuous service", "If your service adds up to five years or more, counting earlier jobs whose PF was "
                 "transferred into this account, the whole withdrawal is tax-free in both regimes and no TDS is cut."),
                ("Exit beyond your control", "If the job ended because of ill-health, the closure of the employer's business, or another "
                 "reason beyond your control, the withdrawal stays tax-free even before five years."),
                ("Otherwise, the taxable parts", "As usually applied: the employer's share and its interest are taxed as salary; your own "
                 "share is taxed only to the extent you claimed 80C on it; interest on your own share is taxed as other income. "
                 "This split is not confirmed here: check with a CA."),
                ("TDS", f"The EPFO cuts TDS of {row['rate']:.0%} on the whole payout when it is ₹{row['thr']:,} or more (section 392(7)), and "
                 f"{row['np']:.0%} if your PAN is not on record. Form 121 (earlier 15G or 15H) stops it if your tax for the year is nil and, if you are under 60, this and your other payments that Form 121 covers are together within your basic exemption limit (section 393(6))."),
            ])),
            ("What to check", ui.bullets([
                "Moving your PF to a new employer's account is a transfer, not a withdrawal: no tax and no TDS.",
                "Any TDS cut shows in your AIS and Form 26AS. Claim it in your return: it counts against your tax or comes back as a refund. "
                f"See the {ui.tool('tds-rate-finder', 'TDS rate finder')}.",
                f"Can you give Form 121? See the {ui.tool('form-15g-15h-checker', 'Form 121 checker')}.",
                f"Leaving a job? Work out the rest of your dues with the {ui.tool('full-and-final-settlement-calculator', 'full and final settlement calculator')}, "
                f"or see what the PF grows to if you keep it with the {ui.tool('epf-calculator', 'EPF calculator')}.",
                "Before five years, the tax may strictly be worked out year by year as if the fund had never been recognised. "
                "This page gives a rough estimate for the year of withdrawal only.",
            ])),
            ("Questions", ui.faq([
                ("Is PF withdrawal after five years taxed?", "No. After five years of continuous service, counting transferred accounts, "
                 "the whole balance is tax-free in both regimes."),
                ("Is TDS cut on a small withdrawal?", f"Not when the payout is less than ₹{row['thr']:,}. The taxable part is still "
                 "taxable and belongs in your return."),
                ("What if my PAN is not linked?", f"TDS is cut at {row['np']:.0%} instead of {row['rate']:.0%}. Link your PAN to your UAN before you claim."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=SRC,
        verified=VERIFIED,
    )]
