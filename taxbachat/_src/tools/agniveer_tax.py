"""Agniveer tax calculator (round 72, English only): an Agniveer's pay, own and Government contribution to the Agniveer
Corpus Fund, the regime; shows the salary (with the Government's contribution), the section 125 deductions, the tax in
both regimes through TB.tax.compute, and that the Seva Nidhi payout is exempt.
Script: static/t/agniveer-tax.js (TB.calc[SLUG]). Tests: tests/agniveer_tax.json.

Read on 2026-12-27 in the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), local copy:
  - section 16(l), page 38: "salary" includes "the contribution made by the Central Government in any tax year, to the
    Agniveer Corpus Fund account of an individual enrolled in the Agnipath Scheme referred to in section 125".
  - section 125(1), page 161: an individual "who has enrolled in the Agnipath Scheme and subscribes to the Agniveer
    Corpus Fund on or after the 1st November, 2022, shall be allowed a deduction ... of the whole of the amount paid or
    deposited in his account in the said Fund during the tax year" (old 80CCH(1)).
  - section 125(2), page 161: "Where the Central Government makes any contribution to the account of an assessee in
    the Fund ... the assessee shall be allowed a deduction ... of the whole of the amount so contributed."
  - section 125(3)(b): the Fund holds "consolidated contributions of all the Agniveers and matching contributions of
    the Central Government along with interest on both these contributions".
  - section 202(2)(a)(xii), page 227: the new regime is computed without Chapter VIII deductions "other than the
    provisions of sections 124(1) and 124(2), or 125(2) or 146", so 125(2) stays and 125(1) goes.
  - Schedule II, Sl. No. 7, page 501: "Any payment from the Agniveer Corpus Fund to a person enrolled under the
    Agnipath Scheme or to his nominee", conditions "Nil" (old 10(12C)); Note 2 takes the meanings from section 125.
The Finance Act, 2026 amends section 202(2)(a) only by omitting sub-clause (iii), and does not amend sections 16 or
125 or Schedule II.
Not sourced, hedged on the page: the package amounts and the 30% share (set by the Ministry of Defence scheme, not the
Act; the user enters them from the pay slip); how the Seva Nidhi amount is made up."""
import config as C

VERIFIED = "2026-12-27"
SLUG = "agniveer-tax-calculator"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 16(l), salary includes the Government's "
       "contribution (page 38); section 125, deduction for the Agniveer Corpus Fund (page 161); section 202(2)(a)(xii), "
       "new regime keeps 125(2) (page 227); Schedule II, Sl. No. 7 and Note 2, the payout is exempt (page 501)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fld, seg = ui.fld, ui.seg
    form = (
        ui.fs("Your pay",
              fld("pkg", "Monthly package", "₹ a month before your Corpus Fund share is cut, as on your pay slip", "30,000")
              + fld("months", "Months of service in this tax year", "April to March; 12 for a full year", "12", dec=True)
              + fld("pct", "Your share to the Corpus Fund", "% of the package; 30 under the scheme, check your pay slip", "30", dec=True)
              + fld("gov", "Government's contribution a month", "₹; leave blank if it matches your share", "0"))
        + ui.fs("Your tax",
                seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")
                + fld("other", "Other taxable income this year", "Interest, rent and the like", "0")
                + fld("ded", "Other deductions (old regime only)", "Such as section 123 (old 80C) and 126 (old 80D)", "0")
                + fld("exit", "Seva Nidhi received this year", "₹ paid out from the Corpus Fund when you leave, if any", "0"))
    )
    t = dict(
        slug=SLUG, group="salary", also=["family"], order=60,
        name="Agniveer tax calculator",
        title="Agniveer tax calculator: pay, Corpus Fund and Seva Nidhi",
        blurb="Agniveer? Enter your package and the Corpus Fund shares to see your salary, the section 125 deductions "
              "and the tax in both regimes.",
        keywords=["agniveer tax", "agniveer income tax", "agniveer corpus fund", "seva nidhi tax free", "80CCH",
                  "agnipath scheme tax", "section 125", "agniveer salary tax", "10(12C)"],
        h1="Agniveer tax calculator",
        lede="As an Agniveer, the Government's matching contribution to the Agniveer Corpus Fund is added to your "
             "salary and then comes off it in full, in both regimes. Your own share comes off only in the old regime. "
             "Enter your package and see the tax both ways, and that the Seva Nidhi payout is tax-free.",
        desc=f"FY {C.TAX_YEAR}: Agniveer pay, your Corpus Fund share and the Government's, the section 125 deduction "
             "and the tax in both regimes.",
        form=form, script="t/agniveer-tax.js",
        who=["armed"],
        example={"pkg": "40000", "months": "12", "pct": "30", "regime": "new", "other": "0"},
        empty="Enter your monthly package to see your salary, the deductions and the tax.",
        out_title="Your tax as an Agniveer",
        assume="A resident Agniveer enrolled under the Agnipath Scheme. Salary is the package for the months entered "
               "plus the Government's contribution (equal to your share unless you enter another figure). The standard "
               "deduction and slab rates are those of the tax year in the header, with cess and the rebate. Allowances "
               "outside the package are left out; add them to other income if your Form 130 shows them as taxable.",
        small="Information, not advice. The package and the share are set by the Agnipath Scheme, not the Act: take "
              "them from your pay slip.",
        sections=[
            ("The rule", ui.bullets([
                "The Government's contribution to your Agniveer Corpus Fund account is part of your salary "
                "(section 16(l) of the Income-tax Act, 2025).",
                "Section 125(2) then takes all of it off your income. The new regime keeps this deduction "
                "(section 202(2)(a)(xii)).",
                "Section 125(1) (old 80CCH) takes off all you pay into the Fund yourself, but only in the old "
                "regime.",
                "Any payment from the Fund to you or your nominee, the Seva Nidhi, is exempt with no condition "
                "(Schedule II, Sl. No. 7, old 10(12C)), in both regimes.",
                f'The steps and papers are on the <a href="{C.BASE}agniveer-corpus-fund/">Agniveer Corpus Fund</a> page.',
            ])),
            ("Questions", ui.faq([
                ("Why is the Government's share added and then taken off?", "The Act counts it as salary, so it shows "
                 "on your Form 130, and then allows the whole of it as a deduction. The net effect is nil, in either "
                 "regime."),
                ("Which regime is better for me?", "The page works out both. The old regime takes off your own share "
                 "too, but has a smaller standard deduction and its own slabs; the result shows both."),
                ("Is the interest in the Fund taxed?", "The Fund holds both contributions with interest (section "
                 "125(3)(b)), and any payment from it is exempt. This page does not tax the interest."),
                ("Is my data sent anywhere?", "No. What you type stays in your browser; nothing is uploaded."),
            ])),
        ],
        next=[("exempt-receipt-finder", "Other money that is tax-free"),
              ("income-tax-calculator", "Income tax on all your income for the year"),
              ("advance-tax-calculator", "Advance tax on your other income")],
        sources=[ACT], verified=VERIFIED,
    )
    return [t]
