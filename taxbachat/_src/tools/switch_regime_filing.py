"""Change tax regime when filing (round 105 H7, English only): the employer cut TDS in one regime; can a salaried person choose the other
in the return, what is the refund or tax to pay, by when, and which papers to have. Script: static/t/switch-regime-filing.js (tax through
TB.tax.both only). Tests: tests/switch_regime_filing.json.

Read on 28 December 2026 in the local Gazette text of the Income-tax Act, 2025:
- 202(1), page 227: the new rates apply "unless the person exercises the option in the manner provided under sub-section (4)".
- 202(4)(b), page 228: "in case of a person not having income from business or profession, along with the return of income to be furnished
  under section 263(1) for the tax year". 202(4)(a)(i) to (iv), page 228: with business income, "on or before the due date", carries on to
  later years, "may be withdrawn only once".
- 263(1)(c), page 291: due date for "Any other assessee", 31st July. The date shown is config.DEADLINES["itr"].
- 202(2)(a), pages 227 and 228: what the new regime leaves out, including Chapter VIII "other than" 124(1), 124(2), 125(2) and 146.
A late return is one under section 263(4), so the page reads 202(4)(b) as closed to it. The Act does not say in words what a revised
return can do to the choice: hedged on the page."""
import json
import os
import shutil
import subprocess

import config as C
import taxjs
from tools import regime_switch as RS

SLUG = "change-tax-regime-when-filing"
VERIFIED = "2026-12-28"

S_ACT = ("Income-tax Act, 2025 (Gazette): section 202(2) and (4), the new regime and the option to leave it, pages 227 and 228; "
         "section 263(1)(c), return due dates, page 291", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

# The worked example (also the page's example); its tax comes from static/tax.js at build time.
_L = taxjs.F.L
EX = dict(sal=1800000, hra=300000, c80=_L["c80"], d80=_L["d80"], nps=_L["nps1b"], hl=_L["home24b"])

_NODE = r"""
const fs = require("fs"), vm = require("vm"), ctx = { window: { TB: {} } }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(process.env.TAX_JS, "utf8"), ctx);
const e = JSON.parse(process.env.EX), b = ctx.window.TB.tax.both({ year: process.env.YEAR, age: 35, salary: e.sal, hp: -e.hl,
  dedOld: e.hra + e.c80 + e.d80 + e.nps, dedNew: 0 });
console.log(JSON.stringify({ n: b["new"].total, o: b.old.total, tin: b["new"].ti, tio: b.old.ti }));
"""


def _example():
    r = subprocess.run([shutil.which("node") or "node", "-e", _NODE], capture_output=True, text=True, timeout=60,
                       env={**os.environ, "TAX_JS": str(taxjs.TAX_JS), "EX": json.dumps(EX), "YEAR": C.TAX_YEAR})
    if r.returncode:
        raise RuntimeError("switch_regime_filing: node failed on static/tax.js:\n" + r.stderr)
    return json.loads(r.stdout)


def tools(ui):
    fs, fld, seg, t, brk, inr = ui.fs, ui.fld, ui.seg, ui.tool, ui.brk, ui.inr
    ex, due = _example(), C.DEADLINES["itr"]
    if ex["o"] >= ex["n"]:
        raise RuntimeError("switch_regime_filing: the worked example says the old regime wins; rewrite it")
    form = (
        fs("From your Form 130 (the old Form 16)",
           fld("sal", "Salary for the year", "Gross salary, before any deduction", "18,00,000", p="salary")
           + seg("emp", "Which regime did your employer use?", [("new", "New"), ("old", "Old")], "Form 130 says so. Never told them? It is the new one")
           + fld("tds", "Tax your employer cut (TDS)", "Optional. Shows your refund or the tax to pay", "1,50,000"))
        + fs("What you can prove for the old regime",
             fld("hra", "House rent and travel (HRA and LTA) that is tax-free", "Only the tax-free part, not the whole allowance", "0")
             + fld("c80", "PF, PPF, life insurance, school fees and the like", "The 80C list, now section 123", "0")
             + fld("d80", "Health insurance", "The 80D premium, now section 126", "0")
             + fld("hl", "Interest on the loan for the home you live in", "From the bank’s certificate", "0", p="home")
             + fld("nps", "Your own extra NPS", "The 80CCD(1B) part, now section 124", "0"))
        + fs("When and who",
             seg("when", "When will you file?", [("time", "By the due date"), ("late", "After it")], ui.until(due["iso"], f"The due date for {C.TAX_YEAR} is {due['long']}", f"The due date for {C.TAX_YEAR} was {due['long']}"))
             + seg("biz", "Any business, freelance or F&O income?", [("no", "No"), ("yes", "Yes")]))
        + ui.opt("Other income, age and other deductions",
                 fld("oth", "Interest and other income", "", "0")
                 + fld("age", "Your age", "60 or over changes the old regime", "35", p="age")
                 + fld("more", "Other old-regime deductions", "Professional tax, education loan interest, donations and so on", "0")
                 + fld("enps", "NPS your employer paid in", "Comes off in both regimes. Enter the part that is allowed", "0"))
    )
    return [dict(
        slug=SLUG, group="salary", also=["tax", "filing"], order=18, who=["salaried"],
        name="Change tax regime when filing",
        blurb="Employer cut tax in one regime and you want the other? See if you can switch in your return, your refund, the last date and the papers to keep.",
        keywords=["employer deducted new regime can i claim old", "change regime while filing itr", "switch regime at filing", "form 16 new regime want old regime", "forgot to declare old regime",
                  "employer used old regime", "choose regime in itr", "regime change last date", "new regime tds refund", "regime badalna itr"],
        h1="Your employer used one tax regime. Can you file in the other?",
        title=f"Employer used the new regime: can I claim old? {C.fy()}",
        desc="Employer cut tax in the new regime and you want the old one, or the other way round? See if you can switch in your return, the refund and the last date.",
        lede="Yes, if you have no business income and file on time. Your employer’s choice only decides the tax cut each month. Enter your figures to see which regime costs less and what you get back.",
        form=form, script="t/switch-regime-filing.js",
        data={"iso": due["iso"], "due": due["long"], "year": C.TAX_YEAR},
        css=".sr-l{margin:6px 0 0;padding-inline-start:20px}.sr-l li{margin:4px 0}",
        example={"sal": str(EX["sal"]), "emp": "new", "tds": str(ex["n"]), "hra": str(EX["hra"]), "c80": str(EX["c80"]), "d80": str(EX["d80"]),
                 "hl": str(EX["hl"]), "nps": str(EX["nps"]), "when": "time", "biz": "no", "age": "35"},
        empty="Enter your salary for the year.",
        out_title="Can you switch, and is it worth it?",
        next=[("form-16-reader", "Read the figures from your Form 16 or 130 PDF"),
              ("hra-calculator", "Work out the tax-free part of your rent allowance"),
              ("business-regime-switch-checker", "Have business income? Stricter rules apply"),
              ("itr-e-verification-checker", "Filed? The last day to verify the return", "en"),
              ("itr-without-form-130", "No Form 130 from your employer? File without it", "en")],
        related=["file-on-time-to-keep-old-regime"],
        assume=f"For a person living in India, tax year {C.TAX_YEAR}. Each deduction is cut to its yearly limit, except health insurance and the “other” boxes, where you enter what is allowed. "
               "Capital gains are left out. The page compares tax only; it cannot check your proofs.",
        small="Information, not advice. TaxBachat is not connected with the Income Tax Department.",
        sections=[
            ("A worked example", f"<p>Meena earns {inr(EX['sal'])}. She never told her employer about her rent or savings, so it used the new regime and cut {inr(ex['n'])}. "
             f"She has {inr(EX['hra'])} of tax-free rent allowance, {inr(EX['c80'])} in PF, {inr(EX['d80'])} of health insurance, {inr(EX['nps'])} in NPS and {inr(EX['hl'])} of home-loan interest.</p>"
             + ui.table(["", "New regime", "Old regime"], [["Taxed income", inr(ex["tin"]), inr(ex["tio"])], ["Tax with cess", inr(ex["n"]), inr(ex["o"])]])
             + f"<p>She files on time and picks the old regime. Refund: {inr(ex['n'])} − {inr(ex['o'])} = <b>{inr(ex['n'] - ex['o'])}</b>. If she files late, this refund is gone.</p>"),
            ("The rule in plain words", ui.bullets([
                "<b>No business income: you choose every year, in the return.</b> Section 202(4)(b) says the choice goes “along with the return of income”. What you told your employer does not bind you.",
                f"<b>File by the due date.</b> For {C.TAX_YEAR} that is {due['long']} for most salaried people. As we read the Act, a late return cannot pick the old regime. You are taxed in the new one. See {brk('file-on-time-to-keep-old-regime')}.",
                "<b>Moving to the new regime has no such risk.</b> It is the normal one, so a late return lands there anyway.",
                "<b>Business income changes this.</b> The old-regime choice then carries on to later years, and you can come back only once. "
                f"Use the {t('business-regime-switch-checker', 'business regime switch checker')}.",
            ])),
            ("How to switch in the return", ui.steps([
                ("Answer the regime question first", "The return starts you in the new regime. If you want the old one, say so there. The deduction boxes then open."),
                ("Add what your employer left out", "Your Form 130 will show no old-regime claims. Enter them yourself, with the tax-free rent allowance."),
                ("Check the tax and the TDS", "Match the TDS with Form 168 (the old Form 26AS). If tax is due, pay it before you file."),
                ("File and verify", "An unverified return does not count."),
            ])),
            ("Papers to keep", "<p>You do not send proofs with the return. Keep them in case the department asks. A claim your employer never saw is more likely to be questioned.</p>" + ui.bullets([
                "<b>Rent:</b> rent receipts, the agreement, bank proof of payment and the landlord’s PAN.",
                "<b>Savings:</b> PF on the payslip, PPF entries, premium and school-fee receipts, dated within the tax year.",
                "<b>Home loan:</b> the bank’s yearly certificate of interest and principal.",
                "<b>Health insurance and NPS:</b> the premium certificate and the NPS statement.",
            ])),
            ("Questions", ui.faq([
                ("My employer used the old regime. Can I file in the new one?", "Yes. If the tax cut was less than the new-regime tax, you pay the difference. If it was more, you get it back."),
                ("Can I still claim rent allowance if I did not give proof at work?", "The rule for rent allowance does not depend on your employer. If you paid rent and got the allowance, you can claim it in an old-regime return. Travel allowance (LTA) is harder to claim this way, so ask your employer first."),
                ("I filed in the wrong regime. Can I revise?", "If the first return was on time, many people correct it with a revised return. The Act does not say plainly that this changes the regime, so ask a tax professional before you rely on it."),
                ("What about last year, 2025-26?", "That year follows the 1961 Act (old section 115BAC, now section 202). Its on-time date has passed, so a late return for it is taxed in the new regime."),
                ("Do I have to tell my employer?", "No. But telling them early next April means the right tax is cut each month, and you do not wait for a refund."),
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device; Start again clears it."),
            ])),
        ],
        sources=[S_ACT, RS.S_FAQ, RS.S_RULES], verified=VERIFIED,
    )]
