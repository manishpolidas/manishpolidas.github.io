"""Shared layout of the life-path pages (round 90): a few easy questions, then one dated checklist showing only the steps
that apply. Script: static/t/life-path.js (its header explains hooks). CSS prefix: lp-. How to add a page: MAINTAINING.md
"How to add a path page". Pages: tools/death_path.py, tools/job_loss_path.py. Links are checked by tests/life_path.js.

This module holds no rule or rate. The return dates it hands to the script are rows of tools/tax_calendar.py."""
import tools.tax_calendar as cal

_D = {x["id"]: x["iso"] for x in cal.items()}
# tax year (first calendar year) -> last dates for a return: sal no business income, biz business with no audit, late a late return
RETURNS = {"2025": dict(sal=_D["itr12-ay2627"], biz=_D["itr34-ay2627"], late=_D["belated-ay2627"]),
           "2026": dict(sal=_D["itr12-ty2627"], biz=_D["itr34-ty2627"], late=_D["belated-ty2627"])}

CSS = (".lp-l{list-style:none;margin:0;padding:0}.lp-l li{border-top:1px solid var(--rule);padding:10px 0;break-inside:avoid}.lp-l p{margin:4px 0 0;padding-inline-start:39px}"
       ".lp-d{display:block;padding-inline-start:39px;font-size:14px}.lp-l .done b{text-decoration:line-through;font-weight:400}.lp-l .done p{display:none}"
       ".lp-b{margin:14px 0 0}")


def step(id, t, d="", to=None, *, q=None, when=None, days=None, frm=None, val=None, iso=None, law=False, say=None, gone=None):
    """One step. t: what to do, d: one plain sentence, to: (slug, link text) of the page that does the sum.
    Date: days after the page's base date (or after the date field `frm`), or val= a hook value, or iso= a fixed date.
    law=True only for a legal last date; every other date is shown as our suggestion. say= words in place of the date;
    gone= words once a suggested date has passed (else the page's `now`).
    q= {field on the target page: "$answer" or a value}, only for fields that page already has; never a name.
    when= {field: want}: see fits() in static/t/life-path.js. {name} in t or d is filled from the answers and the hook."""
    assert sum(x is not None for x in (days, val, iso)) <= 1, f"path step {id}: give one kind of date"
    assert not q or to, f"path step {id}: q needs a target page"
    at = {k: x for k, x in dict(days=days, val=val, iso=iso).items() if x is not None}
    if frm:
        at["from"] = frm
    s = dict(id=id, t=t, d=d, to=list(to) if to else None, q=q, when=when, at=at or None, law=law or None, say=say, gone=gone)
    return {k: x for k, x in s.items() if x is not None}


def path(ui, *, slug, steps, base, ask, bands, now, sub, share, hook=None, sections=(), data=None, css="", all_steps="Every step this list can show", **tool):
    """The tool dict of a path page. base: id of the date field the days count from; ask: shown until it is filled;
    bands: [(up to this many days, heading), ..., (None, heading)]; now: words for a suggested date that has passed;
    hook: a script in static/ with TB.path[slug]. Everything else is a normal tool key (TOOLS.md)."""
    ids = [s["id"] for s in steps]
    assert len(ids) == len(set(ids)), f"{slug}: two steps share an id"
    assert bands[-1][0] is None, f"{slug}: the last band must be open (None)"
    listed = ui.bullets([ui.E(s.get("plain") or s["t"]) + (": " + ui.tool(s["to"][0], ui.E(s["to"][1])) if s.get("to") else "") for s in steps])
    return dict(
        slug=slug, script="t/life-path.js", scripts=[hook] if hook else [], css=CSS + css, layout="stack",
        data=dict(dict(slug=slug, base=base, ask=ask, bands=[list(b) for b in bands], now=now, sub=sub, share=share, returns=RETURNS, steps=steps), **(data or {})),
        empty=ask, sections=list(sections) + [(all_steps, listed)], **tool)


def tools(ui):
    return []   # a helper module: the pages are in their own modules
