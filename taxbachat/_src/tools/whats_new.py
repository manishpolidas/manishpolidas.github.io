"""What's new on TaxBachat: new calculators, new tax breaks, Hindi pages and fixes people would notice, newest first,
with an Atom feed at whats-new/feed.xml. Changes in the law itself are on /changes/ (tools/changes.py).

The lists of calculators, breaks and Hindi pages are worked out at build time:
- whats_new.json holds the day each page first appeared on the site, read from git history. Refresh it with
  `python3 tools/whats_new.py --refresh` (run in _src) after pages are added and built.
- A calculator, break or Hindi page this build has that is not in whats_new.json is new since the last refresh: it is
  listed under its own date (a calculator's `verified`, a break's `checked`, a Hindi page's English calculator's
  `verified`), or under config.UPDATED if it has none.
HIGHLIGHTS below are written by hand: keep each one short, in plain words, about something a visitor would notice."""
import datetime as _dt
import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import config as C  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
SNAP = HERE / "whats_new.json"
SINCE = "2026-12-10"  # the site opened before this; pages from the first days are not "new"

# (date, text, slug the link goes to or None, link text). Plain words; no internal names.
HIGHLIGHTS = [
    ("2026-12-22", "Ask now answers questions about gratuity and leave encashment when you leave a job, with their tax-free limits.",
     "ask", "Ask a question"),
    ("2026-12-22", "On the home page list you can show only breaks that have a calculator, or only the ones you saved. "
     "Your saved list can now be printed or cleared.", "my-list", "My saved breaks"),
    ("2026-12-22", "Gift rules are explained the same way everywhere: gifts of money, of a house or plot, and of other things "
     "each have their own ₹50,000 limit.", "gifts-from-relatives", "Gifts from relatives"),
    ("2026-12-22", "The capital gains statement reader recognises bonds and debentures, so they are no longer counted as shares.",
     "capital-gains-statement-analyser", "Capital gains statement reader"),
    ("2026-12-22", "Senior citizen pages count interest from the Senior Citizens Savings Scheme in the ₹50,000 deduction, "
     "and deposit pages ask whether you are 80 or over.", "senior-citizen-tax-calculator", "Senior citizen tax calculator"),
    ("2026-12-22", "The advance tax calculator has a box for a property gain taxed at 20% with indexation.",
     "advance-tax-calculator", "Advance tax calculator"),
    ("2026-12-22", "Dates in deadline reminders switch by themselves once the day has passed, by India time.", "calendar", "Tax calendar"),
    ("2026-12-18", "A checklist of what to do before 31 March, by situation: salaried, business, investor or senior.",
     "before-31-march-checklist", "Before 31 March checklist"),
    ("2026-12-18", "On a phone, long calculators keep the main result in a bar at the bottom of the screen.", None, None),
    ("2026-12-18", "The old vs new regime calculator shows, step by step, how it worked out the answer.", "old-vs-new", "Old vs new regime"),
    ("2026-12-18", "Your own NPS contribution above ₹50,000 now counts toward the ₹1.5 lakh limit on every page.",
     "nps-calculator", "NPS calculator"),
    ("2026-12-18", "Copy link on a Hindi calculator now opens the Hindi page.", "hi", "Hindi calculators"),
    ("2026-12-18", "Unusual entries no longer give a negative take-home pay or “−₹0”, and professional tax is capped at ₹2,500 a year.",
     "in-hand-salary-calculator", "In-hand salary calculator"),
    ("2026-12-18", "Ask answers December to March questions: a missed deadline, investment proofs and room left under 80C, 80D and NPS (now sections 123, 126 and 124).",
     "ask", "Ask a question"),
]


def _snapshot():
    """{rel: date first seen} from whats_new.json, or {} if it is missing."""
    if not SNAP.exists():
        return {}
    d = json.loads(SNAP.read_text(encoding="utf-8"))
    return {rel: day for day, rels in d["added"].items() for rel in rels}


def refresh(root=None):
    """Rewrite whats_new.json from git: the first day each page's index.html landed on this branch."""
    root = root or HERE.parents[2]
    out = subprocess.run(["git", "log", "--first-parent", "-m", "--diff-filter=A", "--name-only", "--format=@%ad",
                          "--date=short", "--", "taxbachat/*index.html"], cwd=root, capture_output=True, text=True, check=True).stdout
    first, day = {}, None
    for line in out.splitlines():
        if line.startswith("@"):
            day = line[1:]
            continue
        m = re.fullmatch(r"taxbachat/((?:hi/)?[a-z0-9-]+)/index\.html", line.strip())
        if m and day:
            first[m.group(1)] = day  # git log runs newest first, so the last one seen is the oldest
    by = {}
    for rel, d in first.items():
        by.setdefault(d, []).append(rel)
    data = {"note": "Day each page first appeared, from git. Regenerate: python3 tools/whats_new.py --refresh",
            "added": {d: sorted(by[d]) for d in sorted(by, reverse=True)}}
    SNAP.write_text(json.dumps(data, indent=0, ensure_ascii=False) + "\n", encoding="utf-8")
    return len(first)


def entries(ui):
    """[(date, {"hl": [...], "tools": [...], "breaks": [...], "hindi": [...]})], newest first, from SINCE on."""
    from tools import calc_hi
    snap = _snapshot()
    days = {}

    def add(day, kind, item):
        if day and day >= SINCE:
            days.setdefault(day, {"hl": [], "tools": [], "breaks": [], "hindi": []})[kind].append(item)

    tools = {t["slug"]: t for t in ui.TOOLS}
    for s, t in tools.items():
        add(snap.get(s, t.get("verified") or C.UPDATED), "tools", (t["name"], f"{ui.BASE}{s}/", t["blurb"]))
    for s, b in ui.BYSLUG.items():
        add(snap.get(s, b.get("checked") or C.UPDATED), "breaks", (b["name"], b["url"], b.get("line") or ""))
    for s in calc_hi.H.SLUGS:
        rel = f"hi/{s}"
        en = tools[s]["name"] if s in tools else "Old vs new regime"
        add(snap.get(rel, tools.get(s, {}).get("verified") or C.UPDATED), "hindi",
            (f'{en} in Hindi ({calc_hi.PAGES[s]["name"]})', f"{ui.BASE}{rel}/", ""))
    for day, text, slug, label in HIGHLIGHTS:
        href = f"{ui.BASE}{slug}/" if slug else None
        days.setdefault(day, {"hl": [], "tools": [], "breaks": [], "hindi": []})["hl"].append((text, href, label))
    for v in days.values():
        for k in ("tools", "breaks", "hindi"):
            v[k].sort(key=lambda x: x[0].lower())
    return sorted(days.items(), key=lambda x: x[0], reverse=True)


def _words(day):
    d = _dt.date.fromisoformat(day)
    return f"{d.day} {d.strftime('%B %Y')}"


def _plural(n, one, many):
    return f"{n} {one if n == 1 else many}"


SECTIONS = (("tools", "New calculators", "calculator", "calculators"), ("breaks", "New tax breaks", "tax break", "tax breaks"),
            ("hindi", "New pages in Hindi", "Hindi page", "Hindi pages"))


def _summary(v):
    bits = [_plural(len(v[k]), one, many) for k, _, one, many in SECTIONS if v[k]]
    return (", ".join(bits[:-1]) + " and " + bits[-1] if len(bits) > 1 else (bits[0] if bits else "")) or "Improvements"


def feed(ui):
    from xml.sax.saxutils import escape as X
    es = entries(ui)
    base = f"{ui.SITE}/whats-new/"
    out = ['<?xml version="1.0" encoding="utf-8"?>', '<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="en-IN">',
           "<title>What’s new on TaxBachat</title>",
           "<subtitle>New calculators, tax breaks, Hindi pages and improvements on TaxBachat.</subtitle>",
           f'<link rel="self" type="application/atom+xml" href="{base}feed.xml"/>', f'<link rel="alternate" type="text/html" href="{base}"/>',
           f"<id>{base}</id>", f"<updated>{es[0][0]}T00:00:00+05:30</updated>", "<author><name>TaxBachat</name></author>"]
    for day, v in es:
        eid = f"{base}#d{day}"
        lines = [t for t, _, _ in v["hl"]]
        for k, head, _, _ in SECTIONS:
            if v[k]:
                lines.append(f"{head}: " + "; ".join(x[0] for x in v[k]) + ".")
        out += ["<entry>", f"<title>{X(_words(day))}: {X(_summary(v))}</title>",
                f'<link rel="alternate" type="text/html" href="{X(eid)}"/>', f"<id>{X(eid)}</id>",
                f"<updated>{day}T00:00:00+05:30</updated>", f"<published>{day}T00:00:00+05:30</published>",
                f'<summary type="text">{X(" ".join(lines))}</summary>', "</entry>"]
    out.append("</feed>")
    return "\n".join(out) + "\n"


def files(ui):
    return [("whats-new/feed.xml", feed(ui))]


CSS = """
.wn-d{padding:18px 0;border-bottom:1px solid var(--hair)}
.wn-d h2{font-size:20px;margin:4px 0 2px}.wn-d h3{font-size:16px;margin:14px 0 6px}
.wn-sum{color:var(--muted);font-size:14.5px;margin:0 0 8px}
.wn-l{margin:0;padding-left:20px}.wn-l li{margin:4px 0;font-size:15.5px}
.wn-l span{color:var(--muted);font-size:14.5px}
"""


def pages(ui):
    E = ui.E
    es = entries(ui)
    secs = ""
    for day, v in es:
        hl = "".join(f'<li>{E(t)}' + (f' <a href="{h}">{E(lab)}</a>' if h else "") + "</li>" for t, h, lab in v["hl"])
        parts = f'<h3>Improvements</h3><ul class="wn-l">{hl}</ul>' if hl else ""
        for k, head, _, _ in SECTIONS:
            if v[k]:
                lis = "".join(f'<li><a href="{u}">{E(n)}</a>' + (f' <span>{E(b)}</span>' if b else "") + "</li>" for n, u, b in v[k])
                parts += f'<h3>{head}</h3><ul class="wn-l">{lis}</ul>'
        secs += (f'<section class="wn-d" id="d{day}"><h2><time datetime="{day}">{_words(day)}</time></h2>'
                 f'<p class="wn-sum">{E(_summary(v))}</p>{parts}</section>')
    n_t = sum(len(v["tools"]) for _, v in es)
    n_b = sum(len(v["breaks"]) for _, v in es)
    body = (
        f'<article class="bp">{ui.crumb((None, "What’s new"))}<h1>What’s new on TaxBachat</h1>'
        f'<p class="lede">New calculators, new tax breaks, pages in Hindi and improvements you would notice, newest first: '
        f'{n_t} calculators and {n_b} tax breaks added since {_words(SINCE)}.</p>'
        f'<p>Changes in the tax law itself, such as a new rate or form, are on {ui.tool("changes", "Changes in the law")}.</p>'
        f'<p><a class="btn ghost" href="{ui.BASE}whats-new/feed.xml" type="application/atom+xml">Follow in a feed reader (Atom feed)</a></p>'
        f'{secs}<p class="small">See every calculator on {ui.tool("calculators", "All calculators")}. '
        f'Information, not advice.</p></article>')
    return [dict(rel="whats-new/", title="What’s new on TaxBachat: new calculators and tax breaks",
                 desc="New calculators, tax breaks, Hindi pages and improvements added to TaxBachat, newest first, with a date for each.",
                 body=body, css=CSS, modified=es[0][0])]


def tools(ui):
    return []


if __name__ == "__main__":
    if "--refresh" in sys.argv:
        print(f"whats_new.json: {refresh()} pages")
    else:
        print(__doc__)
