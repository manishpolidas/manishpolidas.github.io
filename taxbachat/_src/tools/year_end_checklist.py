"""Before 31 March: a year-end checklist by situation (salaried, business or freelancer, investor, senior citizen).
Page: before-31-march-checklist/. Script: static/t/year-end.js (the situation filter only). See _src/TOOLS.md.

Nothing here is new: every date is config.DEADLINES (mar15, mar31), checked against the matching row of the tax
calendar (tools/tax_calendar.py); every sentence is read from the linked guide, calendar row or calculator, so it
changes when they do. Each item is built hidden with data-until its date, so site.js removes it after that day,
India time; a data-from note says the date has passed.

Round 100 (G22): on the day after 31 March the page rolls itself to the next tax year: the same dates one year on
(section 408(1) and (3) of the Income-tax Act, 2025 fix 15 and 31 March for every year, Gazette p. 434), with the returns and
advance tax dates that come before them, read from the tax calendar. The next year's items (_next_items) are worded without
any rate, limit or fee, because the February Budget can change them. Listed in build.py STALE_TEXT.
"""
import datetime

import seo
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


# ---- BEGIN round-100 G22: the list for the next tax year, shown from the day after 31 March.
def _roll(iso):
    return f"{int(iso[:4]) + 1}{iso[4:]}"


def _ty_next(ty):
    y = int(ty[:4]) + 1
    return f"{y}-{(y + 1) % 100:02d}"


def _next_items(ui, items):
    """The same items a year on: same ids with -n, dates, situations and links, in words that give no figure."""
    ny, ty = _ty_next(ui.TAX_YEAR), ui.TAX_YEAR
    cal = {i["id"]: i for i in CAL.items()}
    text = {
        "adv-last": (None, "All of the year’s advance tax is due by this date. Work out the tax for the year, take off tax already cut and paid, and pay the rest."),
        "adv-presumptive": ("On the presumptive scheme? Pay it all at once", "You have one advance tax date in the year, and this is it."),
        "adv-salary": (None, "Rent, interest or a gain that your employer does not know about can leave tax to pay."),
        "adv-senior": (None, "From the age of 60, residents with no business income do not pay advance tax."),
        "deductions": ("Use the room left in your deductions", f"Money must be paid in by this date to count for {ny}. Check that year’s limits first, and that you are in the old regime."),
        "payroll-proofs": (None, "Your employer sets the date, usually in January or February. Hand them in on time, so that too much tax is not cut from your last salaries."),
        "health-80d": (None, "A premium must be paid by this date to count for the year. Do not pay it in cash."),
        "keep-alive": (None, "Each account needs a small payment every year. Check that yours has had one."),
        "loss-harvest": (None, "A loss counts for the year only if you sell by this date."),
        "gain-harvest": ("Think about booking long-term gains", f"A sale after this date falls in the year after. Check the tax-free limit for {ny} before you sell."),
        "adv-late": (None, "Tax paid by 31 March still counts as advance tax. That keeps the monthly interest for short advance tax lower, or away."),
        "msme": (None, "If you pay a registered small supplier late, the cost counts only in the year you pay."),
        "revised": (f"Fix a mistake in your {ty} return", "This is the last day to send a corrected return. There is a fee if you do it after 31 December."),
        "form121": ("Get ready for the next Form 121", "It asks a bank not to cut tax from your interest. Each new tax year needs a new one."),
    }
    assert cal["revised-ty2627"]["iso"] == _roll(ui.DEADLINES["mar31"]["iso"]), "tax calendar: the revised return for the year just ended"
    out = []
    for iid, key, who, title, _text, links in items:
        t, words = text[iid]
        if iid == "revised":
            links = [("tool", "revised-return-checker", "Revised return checker")]
        links = [(k, s, f"Guide for {ty}" if k == "break" else lab) for k, s, lab in links]   # guide names can carry this year’s limits
        out.append((iid + "-n", key, who, t or title, words, links))
    # the dates before March: (id, calendar row, who, title, text, links)
    cals = [("ret", "itr12-ty2627", ["sal", "inv", "senior"], f"File your {ty} return", "This is the date if you have no business income.", [("tool", "pre-filing-checklist", "Pre-filing checklist")]),
            ("ret-biz", "itr34-ty2627", ["biz"], f"File your {ty} return", "This is the date if your accounts need no tax audit.", [("tool", "pre-filing-checklist", "Pre-filing checklist")])]
    for n, word in (("1", "first"), ("2", "second"), ("3", "third")):
        cals.append((f"adv{n}", f"adv{n}-2027", ["biz", "inv"], f"Pay the {word} advance tax instalment for {ny}", "On the presumptive scheme you can wait until 15 March.",
                     [("tool", "advance-tax-calculator", "Advance tax calculator"), ("break", "advance-tax", f"Guide for {ty}")]))
    near = sorted(((cal[c]["iso"], i, who, t, x, links) for i, c, who, t, x, links in cals), key=lambda z: z[:2])
    return near, out
# ---- END round-100 G22


def pages(ui):
    E, D = ui.E, ui.DEADLINES
    items = _items(ui)
    names = dict(WHO)

    def link(kind, slug, label):
        return ui.tool(slug, label) if kind == "tool" else ui.brk(slug, label)

    def row(iid, who, title, text, links, iso, day=""):
        return (f'<li class="ye-it" id="ye-{iid}" data-who="{" ".join(who)}" data-until="{iso}" hidden><div>'
                f'<b>{E(title)}</b><span>{day}{E(text)}</span>'
                f'<span class="ye-for">For: {E(", ".join(names[w] for w in who))}</span>'
                f'<span class="ye-go">' + " · ".join(link(*x) for x in links) + "</span></div></li>")

    end, after = D["mar31"]["iso"], _next(D["mar31"]["iso"])   # round-100 G22: this year's sections go after 31 March
    secs = ""
    for key in ("mar15", "mar31"):
        d = D[key]
        lis = "".join(row(iid, who, title, text, links, d["iso"]) for iid, k, who, title, text, links in items if k == key)
        past = "" if key == "mar31" else (
            f'<p class="hint ye-past" data-from="{_next(d["iso"])}" hidden><b>The {E(d["long"])} date has passed.</b> '
            f'What was due by then is no longer listed.</p>')
        secs += (f'<section class="sp ye-sec" id="ye-{key}" data-until="{end}" hidden><h2>By {E(d["long"])}</h2>'
                 f'<p class="countdown" data-until="{d["iso"]}" hidden><b data-left="{d["iso"]}">{E(d["long"])}</b>, {E(d["rail"])}.</p>'
                 f'{past}<ol class="steps ye-list">{lis}</ol><p class="none ye-none" hidden>Nothing for the situations you picked by this date.</p></section>')
    # ---- BEGIN round-100 G22: next year's sections
    near, later = _next_items(ui, items)
    ny, n15, n31 = _ty_next(ui.TAX_YEAR), _roll(D["mar15"]["iso"]), _roll(end)
    none = '<p class="none ye-none" hidden>Nothing for the situations you picked by this date.</p></section>'
    secs += (f'<section class="sp ye-sec" id="ye-near-n" data-from="{after}" data-until="{near[-1][0]}" hidden><h2>Dates before March</h2><ol class="steps ye-list">'
             + "".join(row(i + "-n", who, t, x, links, iso, f"By {E(ui.date_words(iso))}. ") for iso, i, who, t, x, links in near) + "</ol>" + none.replace("by this date", "before March"))
    for key, iso, rail in (("mar15", n15, D["mar15"]["rail"]), ("mar31", n31, f"end of tax year {ny}")):
        gone = "" if key == "mar31" else (f'<p class="hint ye-past" data-from="{_next(iso)}" hidden><b>The {E(ui.date_words(iso))} date has passed.</b> '
                                          f'What was due by then is no longer listed.</p>')
        secs += (f'<section class="sp ye-sec" id="ye-{key}-n" data-from="{after}" data-until="{n31}" hidden><h2>By {E(ui.date_words(iso))}</h2>'
                 f'<p class="countdown" data-until="{iso}" hidden><b data-left="{iso}">{E(ui.date_words(iso))}</b>, {E(rail)}.</p>{gone}<ol class="steps ye-list">'
                 + "".join(row(i, who, t, x, links, iso) for i, k, who, t, x, links in later if k == key) + "</ol>" + none)
    # ---- END round-100 G22
    picks = "".join(f'<label class="ye-pick"><input type="checkbox" name="ye-who" value="{k}"> {E(n)}</label>' for k, n in WHO)
    m15, m31 = D["mar15"], D["mar31"]
    # Title and description cannot switch in the browser: they follow the build day (DEPLOY.md, "Dates")
    rolled = seo.india_today() >= after
    show15, show31, show_ty = (n15, n31, ny) if rolled else (m15["iso"], end, ui.TAX_YEAR)
    body = (
        f'<article class="bp">{ui.crumb((ui.BASE + "calendar/", "Tax calendar"), (None, "Before " + m31["label"].replace("Mar", "March")))}'
        f'<h1>Before {ui.until(end, E(m31["long"]), E(ui.date_words(n31)))}: a checklist by situation</h1>'
        f'<p class="lede">Pick what describes you, as many as fit. You get what to do by '
        + ui.until(end, f'{E(m15["long"])} and by {E(m31["long"])}', f'{E(ui.date_words(n15))} and by {E(ui.date_words(n31))}, and the dates before them')
        + ', each with the calculator that works it out. Items drop off once their date has passed, India time.</p>'
        f'<p class="hint" data-from="{after}" data-until="{n31}" hidden><b>Tax year {E(ui.TAX_YEAR)} ended on {E(m31["long"])}. This list is now for {E(ny)}.</b> '
        f'It gives no rates or limits for {E(ny)}: the February Budget can change them, so check {ui.tool("changes", "what has changed in tax")} before you act. '
        f'Just starting the year? See {ui.tool("april-new-tax-year-checklist", "what to do on 1 April")}.</p>'
        f'<p class="hint" data-from="{_next(n31)}" hidden><b>Tax year {E(ny)} ended on {E(ui.date_words(n31))}.</b> '
        f'See the {ui.tool("calendar", "tax calendar")} for the dates that come next.</p>'
        f'<fieldset class="ye-who"><legend>My situation</legend>{picks}</fieldset>'
        f'<p class="vh" id="ye-status" role="status" aria-live="polite"></p>'
        f'<p class="hint ye-ask">Pick at least one situation to see your list.</p>'
        f'<div class="ye-out">{secs}</div>'
        f'<section class="sp"><h2>About this list</h2>' + ui.bullets([
            ui.until(end, "Every line is taken from the guide or calendar entry it links to, where the rule and its source are given. "
                     "Open the link before you act.",
                     f"The dates for {E(ny)} are those in the Income-tax Act, 2025, and can be changed. The linked calculators work on "
                     f"{E(ui.TAX_YEAR)} rules until the new year’s are added, so read their year before you use a figure."),
            f"In {E(ui.TAX_YEAR)}, deductions such as 80C and 80D count only in the old regime. "
            f'Not sure which regime you are in? Try the {ui.tool("old-vs-new", "old vs new regime calculator")}.',
            f'Every other date in the year is on the {ui.tool("calendar", "tax calendar")}; the {E(ui.TAX_YEAR)} tax breaks for each date are under '
            f'{ui.tool("deadlines/15-march", "15 March")} and {ui.tool("deadlines/31-march", "31 March")}.',
            "Your choice stays in the page address, so you can bookmark it or send it. Nothing is saved or sent. "
            "Information, not advice.",
            f'The new year has its own list: {ui.tool("april-new-tax-year-checklist", "what to do on 1 April")}.',  # round-93
        ]) + "</section></article>"
    )
    css = (".ye-who{border:0;padding:0;margin:20px 0 0;display:flex;flex-wrap:wrap;gap:8px}"
           ".ye-who legend{font-weight:600;margin-bottom:8px;padding:0}"
           ".ye-pick{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 12px;border:1px solid var(--rule);"
           "border-radius:var(--r);cursor:pointer}.ye-pick input{width:18px;height:18px;margin:0;accent-color:var(--ink)}"
           ".ye-off,.steps li.ye-off{display:none}.ye-for{display:block;color:var(--muted);font-size:13.5px;margin-top:4px}"
           ".ye-go{display:block;margin-top:4px}.ye-out.ye-off{display:none}")
    return [dict(rel=REL, title=f"Before {ui.date_words(show31)}: a tax checklist by situation | {ui.C.SITE_NAME}",
                 desc=f"Salaried, freelancer, investor or senior citizen: what to do by {ui.date_words(show15)} and {ui.date_words(show31)} "
                      f"for tax year {show_ty}, each linked to its calculator.",
                 body=body, css=css, scripts=("t/year-end.js",),
                 data={"who": ALL, "items": {f"ye-{i[0]}": dict(key=i[1], who=i[2]) for i in items}})]


def _next(iso):
    """The day after iso: from then on site.js shows a [data-from] note."""
    return (datetime.date.fromisoformat(iso) + datetime.timedelta(days=1)).isoformat()


def tools(ui):
    return []
