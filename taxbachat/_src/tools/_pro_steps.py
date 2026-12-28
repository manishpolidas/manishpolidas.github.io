"""Professional tax planning: the one step strip every step page and the report share. Not a tool (underscore modules are helpers).

A step is linked only when some tools/*.py has slug="<slug>" in this tree, so the strip never points at a page that is not built.
The nav keeps the linked slugs in data-have so the report can tell a step that has no page yet from one the user has not done.
"""
from pathlib import Path

STEPS = [("pro-salary-restructuring", "1 Restructure salary"), ("pro-monthly-tax-plan", "2 Month by month"),
         ("pro-family-multi-year-plan", "3 Family and 3 years"), ("pro-investment-plan", "4 Where to invest"),
         ("pro-other-income-plan", "5 Other income"), ("pro-life-events-plan", "6 Life events"),
         ("pro-retirement-plan", "7 Retirement"), ("professional-tax-planning", "8 Your full report")]

TOOLS = [("pro-scenario-compare", "Compare scenarios"), ("pro-plan-tracker", "Track the year")]

CSS = (".pro-steps{margin:0 0 1rem;padding:.5rem .8rem;border:1px solid var(--rule);border-radius:var(--r);background:var(--face);line-height:1.8;font-size:.92em}"
       ".pro-steps a,.pro-steps span{white-space:nowrap}.pro-steps a[aria-current]{font-weight:700;text-decoration:none;color:inherit;border-bottom:2px solid currentColor}"
       "@media print{.pro-steps{display:none}}")


def exists(slug):
    here = Path(__file__).parent
    needle = 'slug="' + slug + '"'
    return any(needle in f.read_text(encoding="utf-8") for f in here.glob("*.py") if f.name != Path(__file__).name)


def strip(current):
    parts, have = [], []
    for slug, label in STEPS:
        if slug == current:
            parts.append(f'<a href="/taxbachat/{slug}/" aria-current="page">{label}</a>')
            have.append(slug)
        elif exists(slug):
            parts.append(f'<a href="/taxbachat/{slug}/">{label}</a>')
            have.append(slug)
        else:
            parts.append(f"<span>{label}</span>")
    tparts = []
    for slug, label in TOOLS:
        if slug == current:
            tparts.append(f'<a href="/taxbachat/{slug}/" aria-current="page">{label}</a>')
            have.append(slug)
        elif exists(slug):
            tparts.append(f'<a href="/taxbachat/{slug}/">{label}</a>')
            have.append(slug)
        else:
            tparts.append(f"<span>{label}</span>")
    return ('<nav class="pro-steps" aria-label="Professional tax planning steps" data-have="' + ",".join(have) + '"><b>Professional tax planning:</b> '
            + " · ".join(parts) + "<br><b>Planner tools:</b> " + " · ".join(tparts) + "</nav>")
