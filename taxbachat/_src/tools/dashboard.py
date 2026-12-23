"""My TaxBachat, the page at my/: profiles, saved calculations, favourite calculators, saved breaks, a savings
tracker for the tax year, backups and a printable report. Everything on it is read from and kept in the visitor's
browser (localStorage keys that start with tb-): static/t/my-core.js does the sums (on TB.my, for tests) and
static/t/my-page.js draws the page. See _src/TOOLS.md."""

# Calculators the page points to when nothing is saved yet, most used first. Ones not built yet are left out.
POPULAR = ["income-tax-calculator", "old-vs-new", "hra-calculator", "salary-simulator", "in-hand-salary-calculator",
           "tax-saving-plan", "income-tax-slab-calculator", "advance-tax-calculator", "ppf-calculator",
           "nps-calculator", "sections"]
# Calculators build.py makes itself, which ui.TOOLS doesn't list.
BUILT_IN = {
    "old-vs-new": ("Old vs new regime calculator",
                   "Which regime costs you less this year, by how much, and where the old one starts to win."),
    "salary-simulator": ("Salary tax-saving simulator",
                         "The most you can cut the tax on your salary, step by step, in both regimes."),
    "sections": ("Section finder, 1961 to 2025", "Find a section’s new number in the Income-tax Act, 2025."),
}

CSS = """
.my-priv{margin:26px 0 0;max-width:760px;border-left:3px solid var(--acc);padding:2px 0 2px 16px}
.my-priv p{margin:0 0 8px}
.my-jump{display:flex;flex-wrap:wrap;gap:0 20px;margin-top:14px;font-size:15px}
.my-jump a{display:inline-flex;align-items:center;min-height:40px;text-underline-offset:3px}
.my-sec,.my-start{margin-top:44px;max-width:900px;scroll-margin-top:16px}
.my-h{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding-bottom:8px;border-bottom:2px solid var(--ink)}
.my-h h2{margin:0;font-size:22px;letter-spacing:-.015em;line-height:1.25}
.my-h span{font-size:13.5px;color:var(--muted);text-align:right}
.my-sec h3{font-size:18px;margin:30px 0 6px;letter-spacing:-.01em}
.my-sub{margin:10px 0 0;max-width:68ch}
.my-start{background:var(--face);border:1px solid var(--rule);border-radius:var(--r);padding:20px 22px}
.my-start h2{margin:0;font-size:22px}
.my-start>p{margin:8px 0 0;max-width:68ch}
.my-start .tcards{margin-top:6px}
.my-pbar{display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px;margin-top:16px}
.my-chips{display:flex;flex-wrap:wrap;gap:8px;min-height:40px}
.my-chips button{min-height:40px;padding:0 16px;border:1px solid var(--rule);border-radius:999px;background:var(--paper);cursor:pointer;font-size:15px}
.my-chips button[aria-pressed=true]{background:var(--ink);color:var(--onInk);border-color:var(--ink);font-weight:600}
.my-pbar .lnk,.my-pacts .lnk,.my-list .lnk,.my-inline .lnk{min-height:40px;font-size:14.5px}
.my-inline{display:flex;flex-wrap:wrap;align-items:flex-end;gap:8px 12px;margin:14px 0 0;padding:14px 16px;background:var(--face);border:1px solid var(--rule);border-radius:var(--r)}
.my-inline label{flex:1 1 100%;font-size:14.5px;font-weight:600}
.my-inline input[type=text]{flex:1 1 200px;height:40px;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper);padding:0 12px;font-size:16px}
.my-inline input:focus,.my-trf input:focus,.my-yr select:focus{outline:0;border-color:var(--ink);box-shadow:0 0 0 1px var(--ink)}
.my-err{flex:1 1 100%;margin:0;font-size:14px;color:var(--red)}
.my-pcard{margin-top:14px;padding:6px 20px 16px}
.my-ph{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:4px 16px;padding:10px 0 4px}
.my-ph p{margin:0}
.my-ph b{font-size:19px;letter-spacing:-.01em}
.my-pacts{display:flex;flex-wrap:wrap;gap:0 16px}
.my-pgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));gap:0 32px;align-items:start}
.my-pgrid .fld{grid-template-columns:minmax(0,1fr) 150px}
.my-pgrid .fld select{text-align:left}
.my-confirm{margin:14px 0 0;padding:14px 16px;border:1px solid var(--red);border-radius:var(--r);background:var(--paper)}
.my-confirm p{margin:0 0 10px}
.my-confirm .my-acts2{margin:0}
.my-acts2{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0 0}
.my-acts2 .btn{min-height:44px;padding:8px 18px;line-height:1.3;white-space:normal}
.my-msg{min-height:1.5em}
.my-msg .lnk{font-size:inherit;margin-left:6px;min-height:0}
.my-list{list-style:none;margin:6px 0 0;padding:0}
.my-list>li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 18px;align-items:center;padding:14px 0;border-bottom:1px solid var(--hair)}
.my-list b{font-weight:600;font-size:16.5px;line-height:1.3}
.my-list p{margin:2px 0 0}
.my-list .my-s1{font-size:15px}
.my-list .my-s2{font-size:13.5px;color:var(--muted)}
.my-list a.my-t{text-decoration:none}
.my-list a.my-t:hover b{text-decoration:underline;text-underline-offset:3px}
.my-acts{display:flex;flex-wrap:wrap;align-items:center;justify-content:flex-end;gap:4px 16px}
.my-acts .btn{min-height:40px}
.my-none{margin:14px 0 0;color:var(--muted)}
.my-more{margin:12px 0 0;font-size:15px}
.my-yr{display:flex;align-items:center;gap:10px;margin:16px 0 0}
.my-yr select{height:40px;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper);padding:0 10px;font-size:15px}
.my-days{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 12px;margin:18px 0 0}
.my-days b{font-family:var(--c);font-weight:600;font-size:46px;line-height:1;color:var(--accText)}
.my-days span{max-width:52ch}
.my-tr{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:10px 24px;padding:16px 0;border-bottom:1px solid var(--hair)}
.my-trs{margin-top:14px;border-top:2px solid var(--ink)}
.my-trh b{display:block;font-weight:600;font-size:16.5px;line-height:1.3}
.my-trh span{display:block;font-size:14px;color:var(--muted);margin-top:2px}
.my-trh .my-lim{color:var(--ink);font-weight:600;font-size:14.5px;margin-top:4px}
.my-trh label{display:flex;align-items:center;gap:8px;font-size:14.5px;margin-top:6px;min-height:32px;cursor:pointer}
.my-trh input[type=checkbox]{width:18px;height:18px;margin:0;accent-color:var(--ink)}
.my-trh .lnk{font-size:13.5px;min-height:32px}
.my-trf{display:grid;grid-template-columns:1fr 1fr;gap:8px;align-self:start}
.my-trf label{display:block;font-size:13px;color:var(--muted);margin-bottom:3px}
.my-trf input{height:40px;width:100%;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper);padding:0 10px;font-size:16px;text-align:right}
.my-trf input::placeholder{color:var(--muted);opacity:.7}
.my-bar{grid-column:1/-1;height:10px;background:var(--hair);border-radius:5px;overflow:hidden}
.my-bar i{display:block;height:100%;background:var(--ink)}
.my-bar.ok i{background:var(--green)}
.my-bar.bad i{background:var(--red)}
.my-note{grid-column:1/-1;margin:0;font-size:14.5px}
.my-note.mu{color:var(--muted)}
.my-tadd{margin-top:18px}
.my-tadd input.my-lim2{flex:0 1 160px;text-align:right}
.my-tot{margin-top:18px;padding:16px 0 0;border-top:2px solid var(--ink)}
.my-tot dl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:0}
.my-tot dt{font-size:13px;color:var(--muted)}
.my-tot dd{margin:0;font-family:var(--c);font-weight:600;font-size:28px;line-height:1.1}
.my-tot p{margin:12px 0 0;font-size:15px}
.my-imp{display:grid;gap:6px;margin-top:10px}
.my-imp label{font-weight:600;font-size:15px}
.my-imp input[type=file]{font-size:15px;max-width:100%}
.my-imp input[type=file]::file-selector-button{min-height:44px;margin-right:12px;padding:0 16px;border:1px solid var(--ink);border-radius:var(--r);background:var(--paper);color:var(--ink);font:inherit;font-weight:600;cursor:pointer}
.my-prev{margin-top:16px;padding:16px 18px;background:var(--face);border:1px solid var(--rule);border-radius:var(--r)}
.my-prev h4{margin:14px 0 6px;font-size:15px}
.my-prev .bullets{margin:0}
.my-mode{border:0;margin:0;padding:0}
.my-mode legend{font-weight:600;font-size:15px;padding:0}
.my-mode label{display:flex;gap:10px;align-items:flex-start;margin-top:8px;font-size:15px;cursor:pointer}
.my-mode input{width:18px;height:18px;margin:2px 0 0;flex:none;accent-color:var(--ink)}
.my-report{display:none}
@media(max-width:640px){
  .my-list>li{grid-template-columns:minmax(0,1fr)}
  .my-acts{justify-content:flex-start}
  .my-tr{grid-template-columns:minmax(0,1fr)}
  .my-tot dl{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .my-tot dd{font-size:24px}
  .my-pgrid .fld{grid-template-columns:minmax(0,1fr) 140px}
  .my-acts2 .btn{flex:1 1 100%}
}
.my-au-n{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:18px 0 0}
.my-au-n div{border:1px solid var(--rule);padding:10px 12px;border-radius:6px}
.my-au-n b{display:block;font:600 26px var(--c);line-height:1.1}
.my-au-n span{font-size:13.5px;color:var(--muted)}
.my-au-who{margin:18px 0 0;padding:0;border:0;min-width:0}
.my-au-who legend{font-weight:600;padding:0 0 6px}
.my-au-who .au button{min-height:36px}
.my-au-tot{margin:20px 0 0;font-size:19px}
.my-au-tot b{font:600 28px var(--c);white-space:nowrap}
.my-au-l{list-style:none;margin:8px 0 0;padding:0}
.my-au-l>li{padding:14px 0;border-bottom:1px solid var(--hair)}
.my-au-l .my-au-h{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 16px;align-items:baseline}
.my-au-l a{font-weight:600;font-size:16.5px;text-decoration:none}
.my-au-l a:hover{text-decoration:underline;text-underline-offset:3px}
.my-au-l .my-au-s{font:600 19px var(--c);white-space:nowrap;text-align:right}
.my-au-l .my-au-s.m{font:400 14px var(--f);color:var(--muted)}
.my-au-l p{margin:3px 0 8px;font-size:14px;color:var(--muted)}
.my-au-l .my-au-d{color:var(--ink);font-weight:600}
.my-au-hd{margin:22px 0 0;font-size:16px}
.my-au-l .au button{min-height:34px}
@media (max-width:700px){.my-au-n{grid-template-columns:repeat(2,minmax(0,1fr))}.my-au-l .au button{min-height:40px}}
@media print{
  .my-app,.my-priv,.my-jump,.crumb,.bp .lede,noscript{display:none!important}
  .my-report{display:block}
  .my-report h2{font-size:19px;margin:22px 0 4px;padding-bottom:6px;border-bottom:2px solid #000}
  .my-report section{break-inside:avoid}
  .my-report .tscroll{overflow:visible}
  .my-report p{margin:6px 0 0}
  .my-report .tdl{max-width:520px}
}
"""


def tools(ui):
    return []


def pages(ui):
    E, base = ui.E, ui.BASE
    have = {t["slug"]: (t["name"], t["blurb"]) for t in ui.TOOLS}
    for slug, nb in BUILT_IN.items():
        have.setdefault(slug, nb)
    pop = [(s,) + have[s] for s in POPULAR if s in have][:6]
    cards = "".join(f'<a href="{base}{s}/"><b>{E(n)}</b><span>{E(b)}</span></a>' for s, n, b in pop)

    def amt(k, label, small=""):
        return ui.fld(f"my-p-{k}", label, small)

    states = [("", "Not set")] + sorted(ui.C.STATES.items(), key=lambda x: x[1])
    pform = (
        ui.fs("You",
              ui.fld("my-p-age", "Your age on 31 March 2027", "", "")
              + ui.sel("my-p-res", "Where you live for tax", [("", "Not set"), ("res", "Resident"), ("nr", "Non-resident")])
              + ui.sel("my-p-state", "State or union territory", states, "For professional tax and stamp duty")
              + ui.sel("my-p-regime", "Regime you use", [("", "Not set"), ("new", "New regime (the default)"),
                                                         ("old", "Old regime")]))
        + ui.fs("Salary",
                amt("salary", "Gross salary a year", "Before tax, with allowances and bonus")
                + amt("basic", "Basic pay a year", "With dearness allowance, if you get it")
                + amt("hra", "HRA a year", "House rent allowance from your employer")
                + amt("epf", "Your EPF a year", "Your share, usually 12% of basic pay"))
        + ui.fs("Home",
                amt("rent", "Rent you pay a year")
                + ui.sel("my-p-city", "City you live in", [("", "Not set"), ("metro", "Metro"), ("other", "Other city")],
                         "For HRA, Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune and Ahmedabad count as "
                         "metro from April 2026")
                + amt("home", "Home-loan interest a year")
                + amt("prin", "Home-loan principal a year", "Repaid this year; it counts under 80C (now section 123)"))
    )

    def head(id_, title, count_id=""):
        span = f'<span id="{count_id}"></span>' if count_id else ""
        return f'<div class="my-h"><h2 id="{id_}">{title}</h2>{span}</div>'

    def msg(id_):
        return f'<p class="small my-msg" id="{id_}" role="status" aria-live="polite"></p>'

    rules = ", ".join(ui.brk(s, n) for s, n in [("section-80c", "80C"), ("nps-extra-50000", "NPS"),
                                                  ("health-insurance-80d", "80D"),
                                                  ("parents-health-insurance-80d", "80D for parents"),
                                                  ("home-loan-interest-24b", "home-loan interest")])
    body = (
        f'<article class="bp my-page">{ui.crumb((None, "My TaxBachat"))}<h1>My TaxBachat</h1>'
        f'<p class="lede">Your profiles, saved calculations, favourite calculators and tax-saving tracker for tax year '
        f'{ui.TAX_YEAR}, in one place.</p>'
        f'<div class="my-priv"><p><b>Everything here stays in this browser.</b> There’s no account, no sign-up and no '
        f'password, and nothing you save is sent anywhere: TaxBachat has no server to keep it on. So there’s nothing '
        f'to hack, leak or sell, and nobody else sees your salary or your plans.</p>'
        f'<p>The catch: your phone and your laptop each keep their own copy, and clearing this browser’s data deletes '
        f'it. <a href="#my-backup">Download a backup file</a> to keep it safe or to move it to another device.</p></div>'
        f'<nav class="my-jump" aria-label="On this page"><a href="#my-profile">Profiles</a>'
        f'<a href="#my-saved">Saved calculations</a><a href="#my-favs">Favourites</a><a href="#my-breaks">Saved breaks</a><a href="#my-audit">My tax audit</a>'
        f'<a href="#my-tracker">Savings tracker</a><a href="#my-backup">Backup</a><a href="#my-out">Print or Excel</a></nav>'
        f'<section class="my-sec" id="my-look" aria-labelledby="my-h-look"><h2 id="my-h-look">Look</h2>'
        f'<p>Pick how the site looks on this device. The choice is kept in this browser only.</p>{ui.look_list("p")}</section>'
        f'<noscript><p class="none">This page needs JavaScript: everything on it is read from this browser.</p></noscript>'
        f'<div class="my-app" id="my-app">'

        f'<section class="my-start" id="my-start" aria-labelledby="my-h-start"><h2 id="my-h-start">Nothing saved yet</h2>'
        f'<p>Use any calculator and your numbers are saved here as you type, ready to pick up later. Fill in your profile '
        f'below once, and calculators fill in your salary, rent and age for you. Good places to start:</p>'
        f'<div class="tcards">{cards}</div>'
        f'<p class="small">Used TaxBachat on another phone or computer? <a href="#my-backup">Restore a backup file</a>. '
        f'Or see <a href="{base}calculators/">every calculator</a>.</p></section>'

        f'<section class="my-sec" id="my-profile" aria-labelledby="my-h-profile">{head("my-h-profile", "Your profiles", "my-p-n")}'
        f'<p class="my-sub">Calculators fill themselves in from the profile in use, so you type your salary, rent and age '
        f'once. Add a profile for each person you work out tax for, like your spouse or a parent.</p>'
        f'<div class="my-pbar"><div class="my-chips" id="my-chips" role="group" aria-label="Profile in use"></div>'
        f'<button type="button" class="lnk" id="my-padd" aria-expanded="false" aria-controls="my-addf">Add a profile</button></div>'
        f'<form class="my-inline" id="my-addf" hidden><label for="my-newname">Name of the new profile</label>'
        f'<input type="text" id="my-newname" maxlength="40" autocomplete="off" placeholder="Spouse, Dad, Mum…">'
        f'<button type="submit" class="btn small">Add profile</button><button type="button" class="lnk" data-x>Cancel</button>'
        f'<p class="my-err" id="my-adderr" hidden></p></form>'
        f'<div class="plate my-pcard"><div class="my-ph"><p><b id="my-pname">Me</b> <span class="pill">In use</span></p>'
        f'<p class="my-pacts"><button type="button" class="lnk" id="my-pren" aria-expanded="false" aria-controls="my-renf">Rename</button>'
        f'<button type="button" class="lnk" id="my-pclear">Clear figures</button>'
        f'<button type="button" class="lnk" id="my-pdel" aria-expanded="false" aria-controls="my-pdelc">Delete profile</button></p></div>'
        f'<form class="my-inline" id="my-renf" hidden><label for="my-rename">New name</label>'
        f'<input type="text" id="my-rename" maxlength="40" autocomplete="off">'
        f'<button type="submit" class="btn small">Save name</button><button type="button" class="lnk" data-x>Cancel</button>'
        f'<p class="my-err" id="my-renerr" hidden></p></form>'
        f'<div class="my-confirm" id="my-pdelc" hidden role="group" aria-labelledby="my-pdelq"><p id="my-pdelq"></p>'
        f'<div class="my-acts2"><button type="button" class="btn" id="my-pdel-ok">Delete it</button>'
        f'<button type="button" class="btn ghost" data-x>Keep it</button></div></div>'
        f'<form class="my-pgrid" id="my-pf" autocomplete="off" onsubmit="return false">{pform}</form>'
        f'<p class="small">Saved in this browser as you type. A calculator you have already used keeps the numbers you saved '
        f'in it; press Start again on it to begin afresh.</p>{msg("my-pmsg")}</div></section>'

        f'<section class="my-sec" id="my-saved" aria-labelledby="my-h-saved">{head("my-h-saved", "Saved calculations", "my-saved-n")}'
        f'<p class="my-sub">Every calculator saves your numbers in this browser as you type. Open one to pick up where you '
        f'left off.</p><div id="my-saved-l"></div>{msg("my-saved-msg")}</section>'

        f'<section class="my-sec" id="my-favs" aria-labelledby="my-h-favs">{head("my-h-favs", "Favourite calculators", "my-fav-n")}'
        f'<div id="my-fav-l"></div>{msg("my-fav-msg")}</section>'

        f'<section class="my-sec" id="my-breaks" aria-labelledby="my-h-breaks">{head("my-h-breaks", "Saved tax breaks", "my-brk-n")}'
        f'<div id="my-brk-l"></div>'
        f'<p class="my-more"><a href="{base}my-list/">Open My list</a>: your saved breaks with their deadlines, a calendar '
        f'file and a link to share them.</p>{msg("my-brk-msg")}</section>'

        f'<section class="my-sec" id="my-audit" aria-labelledby="my-h-audit">{head("my-h-audit", "My tax audit", "my-au-c")}'
        f'<p class="my-sub">On each break, in <a href="{base}">the list</a> or on its own page, mark it <b>Applied</b>, '
        f'<b>Not applicable</b> or <b>Interested</b>. This adds up what is left: breaks that fit you and that you haven’t '
        f'dealt with, the 31 March ones first, then the biggest saving at your tax slab.</p>'
        f'<div class="my-au-n" id="my-au-n"></div><fieldset class="my-au-who" id="my-au-who"></fieldset>'
        f'<div id="my-au-sum" aria-live="polite"></div><div id="my-au-l"></div>'
        f'<div class="my-acts2" id="my-au-acts"><button type="button" class="btn" id="my-au-plan">Generate my plan</button>'
        f'<button type="button" class="btn ghost" id="my-au-copy">Copy for my CA</button>'
        f'<button type="button" class="btn ghost" id="my-au-xlsx">Download Excel (.xlsx)</button></div>'
        f'<p class="small">The plan opens the print box: choose Save as PDF there. Savings are estimates, worked at your '
        f'slab from the profile in use; they are not a promise. Check them with a chartered accountant.</p>{msg("my-au-msg")}</section>'

        f'<section class="my-sec" id="my-tracker" aria-labelledby="my-h-tracker">{head("my-h-tracker", "Savings tracker", "my-tr-who")}'
        f'<p class="my-sub">For each limit, type what you plan to put in this tax year and what you’ve done so far. It '
        f'shows what’s left and how long you have.</p>'
        f'<div class="my-yr" id="my-yr-w" hidden><label for="my-yr">Tax year</label><select id="my-yr"></select></div>'
        f'<p class="my-days" id="my-days"></p><p class="hint" id="my-tr-hint"></p>'
        f'<div class="my-trs" id="my-tr-rows"></div>'
        f'<form class="my-inline my-tadd" id="my-taddf"><label for="my-tname">Track another limit</label>'
        f'<input type="text" id="my-tname" maxlength="40" autocomplete="off" placeholder="Like donations, 80G">'
        f'<input type="text" class="my-lim2" id="my-tlim" inputmode="decimal" autocomplete="off" placeholder="Limit, if any" '
        f'aria-label="Its limit in rupees, if it has one"><button type="submit" class="btn small">Add</button>'
        f'<p class="my-err" id="my-tadderr" hidden></p></form>'
        f'<div class="my-tot" id="my-tr-tot"></div>{msg("my-tr-msg")}'
        f'<p class="small">Limits are for tax year {ui.TAX_YEAR}, and these deductions count only in the old regime. '
        f'The rules: {rules}.</p></section>'

        f'<section class="my-sec" id="my-backup" aria-labelledby="my-h-backup">{head("my-h-backup", "Back up, move or delete")}'
        f'<h3>Download a backup</h3><p class="my-sub">One file with your profiles, saved calculations, favourites, saved '
        f'breaks, tracker and everything else TaxBachat keeps in this browser. Keep it somewhere safe, or open it on '
        f'another device to move everything there.</p>'
        f'<div class="my-acts2"><button type="button" class="btn" id="my-export">Download a backup file</button></div>'
        f'{msg("my-export-msg")}'
        f'<h3>Restore from a backup</h3><div class="my-imp"><label for="my-file">Choose a TaxBachat backup file</label>'
        f'<input type="file" id="my-file" accept=".json,application/json">'
        f'<p class="small">The file is read here, in your browser. It isn’t uploaded anywhere.</p></div>'
        f'<div class="my-prev" id="my-prev" hidden><fieldset class="my-mode"><legend>How to restore it</legend>'
        f'<label><input type="radio" name="my-mode" value="merge" checked><span><b>Merge.</b> Keep what’s in this browser '
        f'and add what’s in the file. Where both have the same calculation or tracker year, the newer one stays.</span></label>'
        f'<label><input type="radio" name="my-mode" value="replace"><span><b>Replace.</b> Make this browser hold exactly '
        f'what’s in the file. Anything not in the file is deleted.</span></label></fieldset>'
        f'<h4 id="my-prev-h">What will change</h4><ul class="bullets" id="my-prev-l"></ul>'
        f'<div class="my-acts2"><button type="button" class="btn" id="my-import">Restore it</button>'
        f'<button type="button" class="btn ghost" id="my-import-x">Cancel</button></div></div>{msg("my-imp-msg")}'
        f'<h3>Delete everything</h3><p class="my-sub">Removes your profiles, saved calculations, favourites, saved breaks, '
        f'tracker and settings from this browser. Nothing is kept anywhere else, so download a backup first if you might '
        f'want them back.</p>'
        f'<div class="my-acts2"><button type="button" class="btn ghost" id="my-wipe" aria-expanded="false" '
        f'aria-controls="my-wipec">Delete everything TaxBachat stores in this browser</button></div>'
        f'<div class="my-confirm" id="my-wipec" hidden role="group" aria-labelledby="my-wipeq"><p id="my-wipeq"></p>'
        f'<div class="my-acts2"><button type="button" class="btn" id="my-wipe-ok">Yes, delete everything</button>'
        f'<button type="button" class="btn ghost" data-x>Cancel</button></div></div>{msg("my-wipe-msg")}</section>'

        f'<section class="my-sec" id="my-out" aria-labelledby="my-h-out">{head("my-h-out", "Print or open in Excel")}'
        f'<p class="my-sub">A summary of the profile in use, its savings tracker, your saved calculations and saved breaks, '
        f'for your records, your CA or your employer’s investment declaration. For a fuller bundle, see the '
        f'<a href="{base}ca-handoff-pack/">CA hand-off pack</a>.</p>'
        f'<div class="my-acts2"><button type="button" class="btn" id="my-print">Print or save as PDF</button>'
        f'<button type="button" class="btn ghost" id="my-csv">Download CSV for Excel</button></div>{msg("my-out-msg")}</section>'
        f'</div><div class="my-report" id="my-report"></div></article>'
    )
    dls = ui.C.DEADLINES
    data = {
        "year": ui.TAX_YEAR,
        "states": ui.C.STATES,
        # name, the most it saves a year, its deadline in words and as a date ("" for a sale or exit, or any time)
        # name, up to, deadline in words and as a date, then who it is for, regime, the rate "up to" was worked at
        # (None for a rebate), deadline key, ended, one line, old-law section (for shared limits): the tax audit reads these
        "breaks": {b["slug"]: [b["name"], b["upto"], dls[b["dl"]]["long"] if b["dl"] in dls else "",
                               dls[b["dl"]]["iso"] if b["dl"] in dls else "", list(b["who"]), b["regime"], b.get("rate"),
                               b["dl"], b["status"] == "ended", b["line"], b.get("old") or ""] for b in ui.BR},
        "who": {k: v[0] for k, v in ui.C.WHO.items()},
    }
    return [dict(
        rel="my/",
        title="My TaxBachat: profiles, saved calculations and savings tracker | TaxBachat",
        desc="Your profiles, saved calculations, favourite calculators and a tax-saving tracker for 2026-27, kept in this "
             "browser with no sign-up. Back it up, print it or open it in Excel.",
        body=body, css=CSS, data=data, scripts=("tax.js", "tools.js", "mylist.js", "t/my-core.js", "t/my-page.js"),
    )]
