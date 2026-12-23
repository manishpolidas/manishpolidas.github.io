"""CA hand-off pack: one printable document from what this browser has saved (profile, regime comparison, scenarios,
audit marks, saved calculator results), the documents to bring and a box for open questions."""


def tools(ui):
    fld, chk, area, fs = ui.fld, ui.chk, ui.area, ui.fs
    names = {t["slug"]: t["name"] for t in ui.TOOLS}
    names.setdefault("old-vs-new", "Old vs new regime calculator")
    names.setdefault("salary-simulator", "Salary tax-saving simulator")
    pan = fld("cap_pan", "PAN", "Optional. Not kept in this browser after you leave the page.", "ABCDE1234F", kind="text")
    pan = pan.replace('id="cap_pan"', 'id="cap_pan" data-nosave maxlength="14" autocomplete="off"')
    name = fld("cap_name", "Name", "Optional. Not kept in this browser after you leave the page.", "Your name", kind="text")
    name = name.replace('id="cap_name"', 'id="cap_name" data-nosave')
    form = (
        fs("What goes in the pack",
           chk("s_profile", "Profile", "Salary, rent, home loan and the rest of the profile in use", on=True)
           + chk("s_regime", "Regime comparison", "Tax in each regime, worked from the profile", on=True)
           + chk("s_scen", "Saved scenarios", on=True)
           + chk("s_audit", "Tax-break audit", "Breaks you marked Applied, Interested or Not applicable", on=True)
           + chk("s_saved", "Saved calculator results", "Income tax, HRA, home loan, capital gains, slip decoder, Form 16, TDS match", on=True)
           + chk("s_docs", "Documents to bring", on=True)
           + chk("s_q", "Open questions box", on=True),
           "Each section reads only what this browser has saved. A section with nothing saved says so.")
        + fs("Your details",
             name + pan
             + chk("cap_mask", "Mask my PAN", "Shows ABCXXXXXXF instead of the full number", on=True)
             + chk("cap_anon", "Remove personal details", "Leaves out your name, PAN, profile name, state, scenario names and document-reader summaries"))
        + fs("Open questions", area("cap_q", "What do you want to ask your CA?", "One question a line", "Can I switch regime this year?\nHow is my RSU income taxed?", 5))
    )
    srcs = [("Income Tax Department: e-filing portal, AIS and Form 26AS", "https://www.incometax.gov.in/iec/foportal/")]
    return [dict(
        slug="ca-handoff-pack",
        group="filing",
        order=46,
        name="CA hand-off pack",
        blurb="Bundle your saved profile, regime comparison, scenarios, audit marks and documents list into one printable page for your CA.",
        keywords=["ca", "chartered accountant", "hand-off", "handoff", "summary", "print", "pdf", "documents", "checklist", "share with ca"],
        h1="CA hand-off pack",
        lede="One printable page from what this browser already holds: your profile, the old and new regime side by side, saved "
             "scenarios, the breaks you marked, saved calculator results, the documents to bring and a box for your questions.",
        form=form,
        script="t/cap-page.js",
        scripts=("t/cap-core.js",),
        example={"cap_name": "Asha", "cap_q": "Can I switch regime this year?"},
        layout="stack",
        out_title="Your pack",
        empty="Fill in the steps above to see your pack.",
        data={"tools": names, "breaks": {b["slug"]: b["name"] for b in ui.BR}},
        sections=[
            ("How it works", ui.steps([
                ("Use the site as normal", "Calculators save your numbers in this browser as you type. Fill in your profile on " + ui.tool("my", "My TaxBachat") + " once."),
                ("Pick the sections", "Switch sections off, mask your PAN or remove personal details before you share it."),
                ("Print or download", "Choose Print or save as PDF (A4), or Download Excel for the same data in a sheet."),
            ])),
            ("Questions", ui.faq([
                ("Does the pack leave my device?", "No. It is built in your browser from what this browser saved. Nothing is uploaded, and your PAN is not stored."),
                ("What does Remove personal details do?", "It leaves out your name, PAN, profile name, state and scenario names, and the summary lines of saved Form 16, salary slip, TDS and AIS results, which can hold names. Amounts stay, because a CA needs them. "
                 "Check the questions you type: they appear as you wrote them."),
                ("Why is a calculator missing?", "Only a calculator you have used in this browser has a saved result. Open it, enter your figures, and come back."),
                ("Is the regime comparison my tax?", "It is an estimate from the profile alone. Your CA will work from your documents."),
            ])),
        ],
        sources=srcs,
        verified="2026-12-11",
        assume="Information, not advice. The pack only repeats what this browser saved and a profile-based estimate. It is not an official document. Check every figure with your records and a chartered accountant.",
        css=".cap-doc{background:#fff;color:#111;border:1px solid var(--rule);padding:1.1rem 1.2rem;border-radius:8px}"
            ".cap-doc{overflow-wrap:anywhere;min-width:0}.cap-doc .cap-t,.cap-doc .cap-s h3{color:#111!important}.cap-doc :focus-visible{outline-color:#111!important}.cap-t{font-size:1.35rem;margin:0 0 .5rem}.cap-s{margin:1rem 0;break-inside:avoid}.cap-s h3{font-size:1.05rem;margin:0 0 .35rem;border-bottom:1px solid #999}"
            ".cap-head,.cap-kv{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:.25rem 1rem;margin:.3rem 0}"
            ".cap-head div,.cap-kv div{display:flex;gap:.5rem;justify-content:space-between;border-bottom:1px dotted #bbb}"
            ".cap-head dt,.cap-kv dt{color:#444}.cap-head dd,.cap-kv dd{margin:0;font-weight:600;text-align:right}"
            ".cap-tt{width:100%;border-collapse:collapse;font-size:.92rem}.cap-tt th,.cap-tt td{border:1px solid #999;padding:.25rem .4rem;text-align:left;vertical-align:top}"
            ".cap-ck{list-style:none;padding:0;margin:.3rem 0}.cap-ck li{padding:.2rem 0 .2rem 1.6rem;position:relative}"
            ".cap-ck li:before{content:\"\";position:absolute;left:0;top:.35rem;width:.9rem;height:.9rem;border:1.5px solid #333}"
            ".cap-box i{display:block;height:1.9rem;border-bottom:1px solid #777}.cap-none,.cap-note,.cap-foot{font-size:.88rem;color:#444}"
            "@media print{@page{size:A4;margin:14mm}#tf,.lede,.tprose,.tsrc,.trel,.tnear,.crumb,.tfav,#tcmp,#tsub,.verdict,.tacts,.acts2,.tb-priv{display:none!important}"
            ".out{border:0!important;box-shadow:none!important;padding:0!important}.out>h2{display:none}.cap-doc{border:0;padding:0;font-size:11pt}.cap-s{break-inside:avoid}}",
    )]
