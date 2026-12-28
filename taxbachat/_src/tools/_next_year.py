"""Next tax year on the income tax, slab and "what changed for me" pages, from the BUDGET block of static/tax.js.

While that block is empty (taxjs.next_year() is None) every function here gives nothing back and the pages are exactly
as they were. Filled, the pages offer the year, marked as proposed until the status is "enacted"; this year stays the
default. English on every language's pages (lang="en-IN"). How to fill it: MAINTAINING.md, "Budget day".
Tests: tests/budget_day.js, tests/budget_day.py."""
import datetime
import html

import config as C
import taxjs
from taxjs import rupees

FIRST = f'<option value="{C.TAX_YEAR}" selected>'


def label():
    """"2027-28 (proposed)", "2027-28" once enacted, or "" while the block is empty."""
    n = taxjs.next_year()
    return n["next"]["label"] if n else ""


def with_year(form):
    """The form with next year added above this year in its tax-year list; the default stays this year."""
    n = taxjs.next_year()
    if not n:
        return form
    assert form.count(FIRST) == 1, "no tax-year list with this year picked in the form"
    return form.replace(FIRST, f'<option lang="en-IN" value="{n["next"]["year"]}">{label()}</option>{FIRST}')


def strip_text(text):
    """The filing-season strip's words once the block is filled, or ""."""
    n = taxjs.next_year()
    if not n:
        return ""
    head = text.split(" Rates for ")[0]
    say = "proposed" if n["next"]["status"] == "proposed" else "enacted"
    return (f"{head} The {say} {n['next']['year']} rates are in these places only: the income tax calculator, the income tax slab "
            f"calculator, What changed for me, the April lines of the salary hike calculator, the bonus tax calculator for a bonus paid from April, "
            f"the senior citizen tax calculator, and the salary arrears relief calculator for arrears received from April.")


def _pct(r):
    return f"{round(r * 100, 2):g}%"


def _bands(slabs):
    out = []
    for lo, hi, r in slabs:
        end = f"above {rupees(lo)}" if hi is None else (f"up to {rupees(hi)}" if not lo else f"{rupees(lo)} to {rupees(hi)}")
        out.append(f"{'Nil' if not r else _pct(r)} {end}")
    return "<br>".join(out)


def _sur(rows):
    return "<br>".join(f"{_pct(r)} above {rupees(x)}" for x, r in rows) or "None"


def section(ui):
    """[] or one page section: next year's figures beside this year's, their status, the date and the document."""
    n = taxjs.next_year()
    if not n:
        return []
    raw, now, then, yr = n["raw"], n["now"], n["then"], n["next"]["year"]
    prop = n["next"]["status"] == "proposed"
    d = datetime.date.fromisoformat(raw["date"])
    day = f"{d.day} {d:%B %Y}"
    rows = [["New regime slabs", _bands(now["slabs"]), _bands(then["slabs"])],
            ["New regime standard deduction", rupees(now["std"]), rupees(then["std"])],
            ["New regime rebate"] + [f"Up to {rupees(x['rebate']['max'])}, for taxable income up to {rupees(x['rebate']['upto'])}" for x in (now, then)]]
    for age, who in (("0", "under 60"), ("60", "60 to 79"), ("80", "80 or older")):
        if raw["oldSlabs"] != "same":
            rows.append([f"Old regime slabs, {who}", _bands(now["old"][age]), _bands(then["old"][age])])
    if raw["oldSlabs"] == "same":
        rows.append(["Old regime slabs", "", f"Same as {C.TAX_YEAR}"])
    if raw["surcharge"] == "same":
        rows.append(["Surcharge", "", f"Same as {C.TAX_YEAR}"])
    else:
        rows += [["Surcharge, new regime", "", _sur(raw["surcharge"]["new"])], ["Surcharge, old regime", "", _sur(raw["surcharge"]["old"])]]
    rows.append(["Cess", _pct(now["L"]["cess"]), _pct(then["L"]["cess"])])
    names = {s["key"]: s["label"].rsplit(",", 1)[0] for s in n["special"]}
    if raw["special"] != "same":
        rows += [[html.escape(names[k]), _pct(next(s["rate"] for s in n["special"] if s["key"] == k)), _pct(v)] for k, v in raw["special"].items()]
    if prop:
        say = (f"<b>Proposed, not law.</b> These figures are from the {html.escape(raw['source'])}, {day}. Parliament can change them before "
               f"they are enacted. They would apply to income from 1 April {yr[:4]}. Your {C.TAX_YEAR} tax does not change.")
    else:
        say = f"These figures are from the {html.escape(raw['source'])}, {day}. They apply to income from 1 April {yr[:4]}."
    # data-budget: tests/page_figures.py leaves this block out (its figures are next year's); tests/budget_day.py checks it.
    return [(f'<span lang="en-IN">Tax year {n["next"]["label"]}</span>',
             f'<div lang="en-IN" data-budget><p>{say}</p>{ui.table(["", C.TAX_YEAR, n["next"]["label"]], rows)}'
             f'<p data-budget-end>Source: <a href="{html.escape(raw["url"])}">{html.escape(raw["source"])}</a>. '
             f"This is information, not advice, and not an official page.</p></div>")]
