"""Moving shares and fund units to the family after a death: route, papers, form, 21 days (round 93 F24, English only).
Script: static/t/share-transmission.js. Tests: tests/share_transmission.json.

Read on www.sebi.gov.in on 27 December 2026: circular HO/38/13/11(14)2026-MIRSD-POD/I/17111/2026, 23 July 2026 (PDF
sebi_data/attachdocs/jul-2026/1784869499027.pdf, 38 pages), "in force with effect from 30 days from the date of issuance", so 22 August 2026.
  3.2 table: Quick Transmission Processing 10 (paper) and 30 (demat) thousand; simplified 10 and 30 lakh. Notes: paper is "Per listed entity/Mutual
  Fund (MF)/... units in Statement of Account (SOA) form per AMC"; demat "Per beneficial owner"; a company may raise the 10 lakh.
  "up to" those figures: press release PR No. 33/2026 (jun-2026/1781871483886.pdf), 1.2 and 1.3; the circular says "exceeding" for the top group.
  Annexure 1.1 after the "demise of sole holder/ all joint holders"; 1.3 not where there is "any dispute or contesting/competing claims";
  3.2 value "on the basis of the previous closing price", units at the last NAV; 4.1 nominee "as trustee on behalf of legal heir(s)", four papers;
  4.1.3 dead nominee's part goes to the others pro rata; 4.2.1 common papers; 4.2.2.1 quick route only for "parents, spouse, children and
  parents-in-law"; 4.2.2.2 simplified; 4.2.2.3 above; 6.1.3 acknowledgment and list of missing papers; 6.1.10 death abroad;
  6.1.11.1 "21 calendar days"; 6.1.11.2 reasons in writing; 6.1.11.4 original certificate; 7 surviving joint holder: "except copy of the Death
  Certificate". Annexure 2: request form for the quick route; 3: other claims; 4: indemnity; 5: affidavit-cum-NOC.
SCORES: SEBI FAQ on investor service (faqfiles/jan-2026/1767611333081.pdf): first the company or registrar, then "SEBI SCORES".
SEBI's circular list was read back to October 2026 only; no later change to this circular turned up in a search of the site."""

SLUG = "share-transmission-after-death"
VERIFIED = "2026-12-27"

# ---- SEBI figures; paragraph numbers in the docstring, quotes in VERIFY.md. p: paper shares and fund units on a statement; d: demat.
SEBI = dict(quickP=10000, quickD=30000, simpleP=1000000, simpleD=3000000, days=21, start="2026-08-22")

CIRC = ("SEBI: Framework for transmission of securities, 23 July 2026",
        "https://www.sebi.gov.in/legal/circulars/jul-2026/ease-of-doing-investment-and-ease-of-doing-business-simplification-and-standardisation-of-the-framework-for-transmission-of-securities_103030.html")
BOARD = ("SEBI: board meeting press release, June 2026 (limits “up to” each amount)", "https://www.sebi.gov.in/sebi_data/attachdocs/jun-2026/1781871483886.pdf")
FAQ = ("SEBI: questions on investor service, January 2026", "https://www.sebi.gov.in/sebi_data/faqfiles/jan-2026/1767611333081.pdf")

CSS = ".st-l{margin:6px 0 0;padding-inline-start:20px}.st-l li{margin:4px 0}.tt.st-t th,.tt.st-t td{text-align:start;white-space:normal}"


def tools(ui):
    fs, fld, sel, seg, date, chk = ui.fs, ui.fld, ui.sel, ui.seg, ui.date, ui.chk
    S = SEBI
    lp, ld = f"₹{S['simpleP'] // 100000} lakh", f"₹{S['simpleD'] // 100000} lakh"
    qp, qd = f"₹{S['quickP']:,}", f"₹{S['quickD']:,}"
    form = (fs("What they held",
               sel("st_kind", "How is it held?", [("demat", "In a demat account"), ("paper", "Paper share certificates"), ("mf", "Mutual fund, on a statement")])
               + sel("st_how", "Whose names are on it?", [("", "Choose"), ("sole", "Only the person who died"), ("live", "Joint, and another holder is alive"), ("all", "Joint, and all have died")])
               + seg("st_nom", "Is a nominee named?", [("no", "No"), ("yes", "Yes")])
               + fld("st_val", "What it is worth", "At the last closing price or NAV. For a demat account, everything in it. For paper shares, one company at a time", "4,00,000"))
            + fs("The family",
                 sel("st_rel", "You are their", [("", "Choose"), ("sp", "Wife or husband"), ("ch", "Son or daughter"), ("pa", "Father or mother"), ("il", "Parent-in-law"), ("oth", "Someone else")])
                 + seg("st_will", "Is there a will?", [("no", "No"), ("yes", "Yes")])
                 + sel("st_ct", "Do you have a court paper?", [("no", "No"), ("suc", "Succession certificate or decree"), ("pro", "Probate of the will")], "A letter of administration counts as the first kind")
                 + chk("st_disp", "Someone disputes the claim"))
            + ui.opt("More details",
                     chk("st_min", "The person claiming is under 18")
                     + chk("st_abr", "The death was outside India")
                     + chk("st_lost", "The paper certificate is lost")
                     + date("st_gd", "Date you gave every paper", "Leave blank if not yet")
                     + date("st_sd", "Date the shares came to you", "Leave blank if not yet")))
    return [dict(
        slug=SLUG, group="family", also=["invest"], order=73, who=["inv", "senior", "salaried"],
        name="Move shares after a death",
        title="Shares after a death: move them to your name",
        blurb="Someone has died and left shares or mutual funds. See which papers and form move them to the family, and how long it should take.",
        keywords=["transfer shares after death", "father shares transfer to my name", "transmission of shares", "demat account after death", "mutual fund after death", "nominee shares claim",
                  "no nominee demat", "deceased shareholder shares", "legal heir shares", "papa ke share mere naam", "transmission request form", "succession certificate shares"],
        h1="Moving shares to the family after a death",
        desc="Move shares after a death, or mutual funds, to your name: the papers and form with or without a nominee, SEBI’s limits by value, and the 21-day time limit.",
        lede="We are sorry for your loss. There is no need to do this today. When you are ready, answer a few questions to see which papers and form move the shares or funds "
             "to the family. The offices call this “transmission”.",
        form=form, script="t/share-transmission.js", scripts=["t/eq-common.js"], css=CSS, data=S,
        example={"st_kind": "demat", "st_how": "sole", "st_nom": "no", "st_val": "400000", "st_rel": "ch", "st_will": "no", "st_ct": "no", "st_gd": "2027-01-04"},
        empty="Choose whose names are on it.",
        out_title="What you need",
        next=[("death-in-family-path", "The whole list: what to do after a death, in order", "en"),
              ("bank-claim-after-death", "Claim their bank account", "en"),
              ("legal-heir-share-calculator", "No will? Who gets how much", "en"),
              ("investment-complaint-route", "Company or registrar not replying? Go to SEBI", "en"),  # round-95
              ("inherited-gifted-asset-cost-finder", "The cost to use if you ever sell", "en"),
              ("physical-share-transfer-window", "Old paper shares still in a seller’s name", "en"),
              ("nomination-planner", "Check the nominees on your own accounts", "en"),
              ("basic-demat-charge-checker", "Small demat account? The yearly charge may be zero", "en")],  # round-101
        assume="Uses SEBI’s rules for listed shares and mutual fund units, in force from 22 August 2026. Shares of a company that is not listed follow other rules. The office that holds the record decides if your papers are in order.",
        small="Information, not advice. Not SEBI, a company or a depository. Nothing here says whether to keep or sell a share. If the family disagrees, see a lawyer.",
        sections=[
            ("A worked example", f"<p>Asha’s father left shares worth ₹4,00,000 in a demat account in his name alone, with no nominee and no will. Nobody disputes it. That is within {ld}, so she takes the simpler route: "
             "the request form, her demat account page, the death certificate, a notarised bond, and a notarised no-objection paper from all the heirs. No court paper is needed. "
             "If she gives everything on 4 January 2027, it should be done by <b>25 January 2027</b>.</p>"),
            ("Which route, in short", ui.table(["Your case", "Route"], [
                ["Another joint holder is alive", "It passes to them. Only the death certificate should be asked for"],
                ["A nominee is named", "The nominee’s request form and up to three other papers, whatever the value"],
                [f"No nominee, up to {qd} in demat, or {qp} on paper", "Quick route for a wife or husband, child, parent or parent-in-law"],
                [f"No nominee, up to {ld} in demat, or {lp} on paper", "Simpler route: a notarised bond and a no-objection paper from the heirs"],
                ["No nominee, above that", "As well as the no-objection paper, one of: the will, a legal heirship certificate, or a court paper"],
                ["Someone disputes it", "A court has to settle it first"],
            ], "st-t")),
            ("How the value is counted", ui.bullets([
                "Paper shares: one company at a time. A company may set its own limit for the simpler route higher.",
                "Mutual fund units on a statement: one fund house at a time, with the same limits as paper shares.",
                "Demat: everything the person held in demat.",
                "Use the last closing price of a share, or the last NAV of a fund.",
            ])),
            ("Good to know", ui.bullets([
                "You need a demat account in your own name for shares. Paper shares also come to you in electronic form.",
                "The office must tell you when you hand in the claim if any paper is missing, and confirm when it has everything.",
                "Probate of a will is no longer compulsory under these rules. For a large holding, the office can still ask for more papers if it writes down why.",
                "Do not use the person’s login to sell or move shares after the death. Claim them instead.",
            ])),
            ("Questions", ui.faq([
                ("I am the nominee. Are the shares mine?", "Not by that alone. SEBI’s rules say a nominee receives them as a trustee for the legal heirs. " + ui.tool("legal-heir-share-calculator", "See who the heirs may be when there is no will") + "."),
                ("One of the nominees has also died. What now?", "If that nominee died first and the nomination was never changed, that part is shared among the other nominees, in proportion to their own parts."),
                ("They held shares of five companies on paper. Is it one claim?", "No. Each company keeps its own record, so check each one here on its own. Two companies may use the same registrar."),
                ("I can only find an old dividend letter. Where do I start?", ui.tool("unclaimed-money-checklist", "Use the list for finding old money") + ". Shares with unpaid dividends for years may have moved to a government fund."),
                ("Is anything I type sent or saved?", "Nothing is sent. This page asks for no names or account numbers. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[CIRC, BOARD, FAQ], verified=VERIFIED,
    )]
