"""My saved data: every localStorage key TaxBachat keeps in this browser (keys that start "tb-", the same rule as
My TaxBachat's backups, TB.my.isOurs), its size and what it is, with export to a JSON file, import from one, and
erase one or all after a confirm. Nothing is sent anywhere. English only (round 68).
Script: static/t/msd-page.js (uses TB.my.backup / TB.my.readBackup from t/my-core.js, so a file from here restores
on My TaxBachat too, and the other way round). Tests: tests/my_saved_data.json. CSS prefix: msd-.

No law is cited: this is a page about the site's own storage.
"""
import re

VERIFIED = "2026-12-27"
CSS = (".msd-bar{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}"
       ".msd-t{width:100%;border-collapse:collapse;font-size:.92rem}"
       ".msd-t th,.msd-t td{border-bottom:1px solid var(--rule,#ccc);padding:.3rem .4rem;text-align:start;vertical-align:top}"
       ".msd-t td.msd-n{text-align:end;white-space:nowrap}.msd-k{font-family:monospace;font-size:.82rem;overflow-wrap:anywhere}")


def tools(ui):
    fs = ui.fs
    names = {t["slug"]: t["name"] for t in ui.TOOLS}
    form = (
        fs("What this browser holds",
           '<p class="small"><b>Nothing here leaves this device.</b> The list is read from this browser’s own storage; '
           "the export is a file made on your device.</p>"
           '<p class="msd-bar"><button type="button" class="btn msd-exp">Export all to a JSON file</button>'
           '<label class="btn ghost">Import from a JSON file<input type="file" class="msd-in" accept=".json,application/json" '
           'aria-label="Choose a TaxBachat JSON file to import" hidden></label>'
           '<button type="button" class="btn ghost msd-all">Erase everything</button>'
           '<button type="button" class="btn ghost small msd-re">Read again</button></p>'
           '<p class="small msd-st" role="status" aria-live="polite"></p>'
           '<input type="hidden" id="snap" data-kind="text" value="">')
    )
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave data-noshare", form)
    t = dict(
        slug="my-saved-data", group="filing", order=49,
        name="My saved data",
        blurb="See everything TaxBachat keeps in this browser, how big each item is and what it is. Export, import or erase it.",
        keywords=["saved data", "local storage", "localstorage", "privacy", "erase", "delete my data", "export",
                  "backup", "import", "restore", "clear data", "what do you store"],
        h1="My saved data: what TaxBachat keeps in this browser",
        lede="Calculators remember your figures in this browser so you do not type them again. This page lists every item, "
             "its size and what it is, and lets you export it to a file, import it on another device, or erase one item or "
             "all of them. Nothing is ever sent to us or anyone else.",
        desc="List everything TaxBachat saved in your browser, with sizes and what each item is. Export to JSON, import, "
             "or erase one or all. Nothing leaves your device.",
        form=form, script="t/msd-page.js", scripts=("t/my-core.js",), css=CSS, layout="stack",
        empty="Start by using any calculator: nothing is saved in this browser yet.",
        out_title="Saved in this browser",
        data={"tools": names},
        assume="Sizes are worked out as the browser counts them (two bytes a character), so they are close, not exact. "
               "Erasing cannot be undone unless you exported a file first.",
        small="Information, not advice. Private or incognito windows, another browser or another device each keep their "
              "own separate data.",
        sections=[
            ("How it works", ui.steps([
                ("Read", "The page lists every item in this browser’s storage whose name starts with “tb-”, the "
                 "prefix every TaxBachat page uses."),
                ("Export or import", "The JSON file is the same kind " + ui.tool("my", "My TaxBachat") + " makes, so "
                 "either page can restore it. Importing replaces an item with the same name and keeps the rest."),
                ("Erase", "Erase one item, or everything, after you confirm. Other sites’ data is never touched."),
            ])),
            ("Questions", ui.faq([
                ("Does TaxBachat have a copy on a server?", "No. There is no account and no server copy: what you see here "
                 "is all there is, and it lives only in this browser."),
                ("Is the exported file safe to share?", "Treat it like a payslip. It can hold your salary, rent, names "
                 "and anything you typed into a calculator. Keep it on your own devices."),
                ("Why is something listed that I never typed?", "Some items are settings, such as the tax year, the "
                 "language or the look of the site, or a list of the calculators you opened last."),
            ])),
        ],
        next=[("ca-handoff-pack", "CA hand-off pack: print what this browser saved"),
              ("proof-file-shrinker", "Shrink proof photos into one small PDF")],
        sources=[("Income Tax Department e-filing portal", "https://www.incometax.gov.in/iec/foportal/")],
        verified=VERIFIED,
    )
    return [t]
