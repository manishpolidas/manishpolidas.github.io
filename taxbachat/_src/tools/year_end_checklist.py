"""Before 31 March: a year-end checklist by situation (salaried, business or freelancer, investor, senior citizen).
Page: before-31-march-checklist/. Script: static/t/year-end.js (the situation filter only). See _src/TOOLS.md.

Nothing here is new: every date is config.DEADLINES (mar15, mar31), checked against the matching row of the tax
calendar (tools/tax_calendar.py); every sentence is read from the linked guide, calendar row or calculator, so it
changes when they do. Each item is built hidden with data-until its date, so site.js removes it after that day,
India time; a data-from note says the date has passed. Listed in build.py STALE_TEXT for the move to 2027-28.
"""
import datetime

from tools import tax_calendar as CAL

REL = "before-31-march-checklist/"
WHO = [("sal", "Salaried"), ("biz", "Business or freelancer"), ("inv", "Investor"), ("senior", "Senior citizen")]
ALL = [k for k, _ in WHO]


def _items(ui):
    """[(id, deadline key, who, title, text, [(kind, slug, label)])]. kind is "tool" or "break"."""
    B, cal = ui.BYSLUG, {i["id"]: i for i in CAL.items()}
    tools = {t["slug"]: t for t in ui.TOOLS}
    adv15, adv = B["advance-tax-by-15-march"], B["advance-tax"]
    first = lambda s: s.split(". ")[0].rstrip(".") + "."
    # the tax calendar's rows for the two dates must agree with config.DEADLINES
    for cid, key in (("adv4-2027", "mar15"), ("mar31-80c", "mar31"), ("mar31-harvest", "mar31"), ("mar31-msme", "mar31"),
                     ("revised-ay2627", "mar31")):
        assert cal[cid]["iso"] == ui.DEADLINES[key]["iso"], f"tax calendar {cid} and config.DEADLINES[{key}] disagree"
    ka = tools["ppf-ssy-keep-alive-checker"]["lede"].split(" Tick ")[0]
    sal_note = cal["adv1-2026"]["what"].split(". ", 1)[1]
    assert cal["mar31-80c"]["what"].startswith("The tax year ends today. "), "tax calendar mar31-80c: first sentence changed"
    L = [
        ("adv-last", "mar15", ["biz", "inv"], "Pay the last advance tax instalment",
         adv15["line"], [("tool", "advance-tax-calculator", "Advance tax calculator"), ("break", adv15["slug"], None)]),
        ("adv-presumptive", "mar15", ["biz"], "On the presumptive scheme? All of it is due now",
         adv15["watch"][1], [("tool", "presumptive-tax-calculator", "Presumptive tax calculator")]),
        ("adv-salary", "mar15", ["sal"], "Income on top of your salary? Check advance tax",
         first(adv["line"]) + " " + sal_note, [("tool", "advance-tax-calculator", "Advance tax calculator"), ("break", adv["slug"], None)]),
        ("adv-senior", "mar15", ["senior"], "Check whether you owe advance tax at all",
         adv["watch"][0], [("tool", "senior-citizen-tax-calculator", "Senior citizen tax calculator"), ("break", adv["slug"], None)]),
        ("deductions", "mar31", ["sal", "biz", "inv", "senior"], "Use the room left in 80C, 80D and NPS (now sections 123, 126 and 124)",
         cal["mar31-80c"]["what"].split(". ", 1)[1], [("tool", "march-tax-saver", "Last-minute tax saver"), ("break", "section-80c", None)]),
        ("payroll-proofs", "mar31", ["sal"], "Give your employer your investment proofs",
         cal["proofs-2027"]["what"], [("tool", "payroll-investment-declaration", "What to declare to your employer")]),
        ("health-80d", "mar31", ["sal", "senior"], "Health insurance for you and your parents",
         tools["health-insurance-80d-calculator"]["blurb"], [("tool", "health-insurance-80d-calculator", "80D calculator")]),
        ("keep-alive", "mar31", ["sal", "inv", "senior"], "Keep your PPF and Sukanya Samriddhi accounts alive",
         ka, [("tool", "ppf-ssy-keep-alive-checker", "PPF and Sukanya keep-alive checker")]),
        ("loss-harvest", "mar31", ["inv"], "Book losses to cut tax on this year’s gains",
         B["tax-loss-harvesting"]["line"], [("tool", "tax-loss-harvesting-calculator", "Tax-loss harvesting calculator"),
                                            ("break", "tax-loss-harvesting", None)]),
        ("gain-harvest", "mar31", ["inv"], "Book long-term gains within the yearly exemption",
         B["harvest-long-term-gains"]["line"], [("tool", "tax-loss-harvesting-calculator", "Tax-loss harvesting calculator"),
                                                ("break", "harvest-long-term-gains", None)]),
        ("adv-late", "mar31", ["biz", "inv"], "Missed 15 March? Pay by 31 March",
         adv15["steps"][2][1] + " " + adv15["watch"][0], [("tool", "interest-234-calculator", "Interest calculator (234B, 234C)")]),
        ("msme", "mar31", ["biz"], "Pay small suppliers on time",
         cal["mar31-msme"]["what"], [("break", "pay-msme-suppliers-within-45-days", None)]),
        ("revised", "mar31", ALL, "Fix a mistake in your 2025-26 return",
         B["revised-return-2025-26"]["line"], [("tool", "revised-return-checker", "Revised return checker"),
                                               ("break", "revised-return-2025-26", None)]),
        ("form121", "mar31", ["senior", "inv"], "Before the new year: Form 121 (the old 15G and 15H)",
         first(cal["apr1-forms"]["what"]), [("tool", "form-15g-15h-checker", "Form 15G and 15H checker")]),
    ]
    for _, _, _, _, _, links in L:
        for kind, slug, _ in links:
            assert (slug in tools) if kind == "tool" else (slug in B), f"year-end checklist: no {kind} {slug}"
    return L


def pages(ui):
    E, D = ui.E, ui.DEADLINES
    items = _items(ui)
    names = dict(WHO)

    def link(kind, slug, label):
        return ui.tool(slug, label) if kind == "tool" else ui.brk(slug, label)

    secs = ""
    for key in ("mar15", "mar31"):
        d = D[key]
        lis = "".join(
            f'<li class="ye-it" id="ye-{iid}" data-who="{" ".join(who)}" data-until="{d["iso"]}" hidden><div>'
            f'<b>{E(title)}</b><span>{E(text)}</span>'
            f'<span class="ye-for">For: {E(", ".join(names[w] for w in who))}</span>'
            f'<span class="ye-go">' + " · ".join(link(*x) for x in links) + "</span></div></li>"
            for iid, k, who, title, text, links in items if k == key)
        secs += (f'<section class="sp ye-sec" id="ye-{key}"><h2>By {E(d["long"])}</h2>'
                 f'<p class="countdown" data-until="{d["iso"]}" hidden><b data-left="{d["iso"]}">{E(d["long"])}</b>, {E(d["rail"])}.</p>'
                 f'<p class="hint ye-past" data-from="{_next(d["iso"])}" hidden><b>The {E(d["long"])} date has passed.</b> '
                 f'What was due by then is no longer listed.</p>'
                 f'<ol class="steps ye-list">{lis}</ol><p class="none ye-none" hidden>Nothing for the situations you picked by this date.</p></section>')
    picks = "".join(f'<label class="ye-pick"><input type="checkbox" name="ye-who" value="{k}"> {E(n)}</label>' for k, n in WHO)
    m15, m31 = D["mar15"], D["mar31"]
    body = (
        f'<article class="bp">{ui.crumb((ui.BASE + "calendar/", "Tax calendar"), (None, "Before " + m31["label"].replace("Mar", "March")))}'
        f'<h1>Before {E(m31["long"])}: a checklist by situation</h1>'
        f'<p class="lede">Pick what describes you, as many as fit. You get what to do by {E(m15["long"])} and by '
        f'{E(m31["long"])}, each with the calculator that works it out. Items drop off once their date has passed, India time.</p>'
        f'<p class="hint" data-from="{_next(m31["iso"])}" hidden><b>Tax year {E(ui.TAX_YEAR)} ended on {E(m31["long"])}.</b> '
        f'See the {ui.tool("calendar", "tax calendar")} and the {ui.tool("tax-saving-plan", "tax-saving plan")} for the new year.</p>'
        f'<fieldset class="ye-who"><legend>My situation</legend>{picks}</fieldset>'
        f'<p class="vh" id="ye-status" role="status" aria-live="polite"></p>'
        f'<p class="hint ye-ask">Pick at least one situation to see your list.</p>'
        f'<div class="ye-out">{secs}</div>'
        f'<section class="sp"><h2>About this list</h2>' + ui.bullets([
            "Every line is taken from the guide or calendar entry it links to, where the rule and its source are given. "
            "Open the link before you act.",
            "Deductions such as 80C and 80D count only in the old regime. "
            f'Not sure which regime you are in? Try the {ui.tool("old-vs-new", "old vs new regime calculator")}.',
            f'Every other date in the year is on the {ui.tool("calendar", "tax calendar")}; the tax breaks due on each date are under '
            f'{ui.tool("deadlines/15-march", "15 March")} and {ui.tool("deadlines/31-march", "31 March")}.',
            "Your choice stays in the page address, so you can bookmark it or send it. Nothing is saved or sent. "
            "Information, not advice.",
            f'The new year has its own list: {ui.tool("april-new-tax-year-checklist", "what to do on 1 April")}.',  # round-93
        ]) + "</section></article>"
    )
    css = (".ye-who{border:0;padding:0;margin:20px 0 0;display:flex;flex-wrap:wrap;gap:8px}"
           ".ye-who legend{font-weight:600;margin-bottom:8px;padding:0}"
           ".ye-pick{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 12px;border:1px solid var(--rule);"
           "border-radius:4px;cursor:pointer}.ye-pick input{width:18px;height:18px;margin:0;accent-color:var(--ink)}"
           ".ye-off,.steps li.ye-off{display:none}.ye-for{display:block;color:var(--muted);font-size:13.5px;margin-top:4px}"
           ".ye-go{display:block;margin-top:4px}.ye-out.ye-off{display:none}")
    return [dict(rel=REL, title=f"Before {m31['long']}: a tax checklist by situation | {ui.C.SITE_NAME}",
                 desc=f"Salaried, freelancer, investor or senior citizen: what to do by {m15['long']} and {m31['long']} "
                      f"for tax year {ui.TAX_YEAR}, each linked to its calculator.",
                 body=body, css=css, scripts=("t/year-end.js",),
                 data={"who": ALL, "items": {f"ye-{i[0]}": dict(key=i[1], who=i[2]) for i in items}})]


def _next(iso):
    """The day after iso: from then on site.js shows a [data-from] note."""
    return (datetime.date.fromisoformat(iso) + datetime.timedelta(days=1)).isoformat()


def tools(ui):
    return []
