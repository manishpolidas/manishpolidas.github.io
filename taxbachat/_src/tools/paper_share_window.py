"""Old paper shares never moved to the buyer's name: does SEBI's special window take them? (round 93 F1, English only).
Script: static/t/paper-share-window.js. Tests: tests/paper_share_window.json. No advice on buying, selling or keeping any share.

Read on www.sebi.gov.in on 27 December 2026: circular HO/38/13/11(2)2026-MIRSD-POD/I/3750/2026, 30 January 2026 (PDF
sebi_data/attachdocs/jan-2026/1769772850270.pdf, 8 pages).
  3 "open for a period of one year from February 05, 2026 to February 04, 2027"; 4 also for requests "rejected/returned/not attended to";
  5 "only in demat mode", "lock-in for a period of one year from the date of registration of transfer", not "transferred/lien-marked/pledged";
  6 matrix: transfer deed executed before 1 April 2019 and original certificate available, whether or not lodged before;
  7 papers (a) to (f), Client Master List "not older than 2 months"; 8 disputes out; 9 shares moved to IEPF out;
  10(A) name mismatch, 10(C) two newspaper notices and 30 days, "only a minimal fee"; 10(D) buyer has died; 10(F) fraud; 11 "within 70 days".
Not clear in the circular: whether the newspaper route can stand in for a missing transfer deed (10(C) speaks of papers "as per Para A", the
identity papers), and whether papers completed after the last day are taken. The page says so."""

SLUG = "physical-share-transfer-window"
VERIFIED = "2026-12-27"

# ---- SEBI circular of 30 January 2026; paragraph numbers in the docstring, quotes in VERIFY.md.
WINDOW = dict(open="2026-02-05", close="2027-02-04", deed="2019-04-01", days=70, notice=30, lockMonths=12, cml=2)

CIRC = ("SEBI: Special window for transfer and dematerialisation of physical securities, 30 January 2026",
        "https://www.sebi.gov.in/legal/circulars/jan-2026/ease-of-doing-investment-special-window-for-transfer-and-dematerialisation-of-physical-securities_99411.html")

CSS = ".pw-l{margin:6px 0 0;padding-inline-start:20px}.pw-l li{margin:4px 0}.tt.pw-t th,.tt.pw-t td{text-align:start;white-space:normal}"


def tools(ui):
    fs, sel, seg, date, chk = ui.fs, ui.sel, ui.seg, ui.date, ui.chk
    W = WINDOW
    form = (fs("The certificate",
               sel("pw_who", "Whose name is on it?", [("", "Choose"), ("sel", "The person who sold them"), ("own", "Mine already"), ("dead", "A relative who has died")])
               + seg("pw_cert", "Do you have the original certificate?", [("yes", "Yes"), ("no", "No")])
               + seg("pw_deed", "Do you have the signed transfer deed?", [("yes", "Yes"), ("no", "No")], "The form the seller signed to pass the shares to you")
               + date("pw_dd", "Date the deed was signed", "It is on the deed"))
            + fs("What happened before",
                 seg("pw_prev", "Did you send them for transfer earlier?", [("no", "No"), ("rej", "Yes, sent back or no reply")])
                 + chk("pw_disp", "The seller and I disagree about the sale")
                 + chk("pw_iepf", "The shares were moved to the government’s investor fund (IEPF)"))
            + ui.opt("More details",
                     chk("pw_miss", "The seller cannot be found, or will not help")
                     + chk("pw_nm", "The name on my PAN card differs from the deed")
                     + chk("pw_bd", "The buyer named on the deed has died")
                     + date("pw_gd", "Date you gave, or will give, every paper", "Leave blank if you do not know")
                     + date("pw_rd", "Date the transfer was registered", "Only if it is done")))
    return [dict(
        slug=SLUG, group="family", also=["invest"], order=75, who=["inv", "senior"],
        name="Old paper shares: transfer window",
        title="Old paper shares: can you still transfer them?",
        blurb="Bought paper shares years ago and never moved them to your name? See if SEBI’s special window takes them, by when, and the papers to send.",
        keywords=["physical shares transfer last date", "old paper shares", "share certificate transfer", "transfer deed before april 2019", "sebi special window physical shares",
                  "physical share to demat", "rejected share transfer", "purane share certificate", "old share certificate in sellers name", "lock in physical shares"],
        h1="Old paper shares: can you still move them to your name?",
        desc="Bought paper shares before April 2019 and never moved them to your name? Check SEBI’s special window, its last date, the papers and the one-year lock-in.",
        lede="If you bought paper shares long ago and they are still in the seller’s name, SEBI, the share market regulator, has opened a special window to fix it. "
             "Answer a few questions to see if yours can go in, and what to send.",
        form=form, script="t/paper-share-window.js", scripts=["t/eq-common.js"], css=CSS, data=W,
        example={"pw_who": "sel", "pw_cert": "yes", "pw_deed": "yes", "pw_dd": "2009-06-15", "pw_prev": "rej", "pw_gd": "2027-01-11"},
        empty="Choose whose name is on the certificate.",
        out_title="Can they go in?",
        next=[("share-transmission-after-death", "Shares in the name of someone who has died", "en"),
              ("unclaimed-money-checklist", "Look for unpaid dividends and other old money", "en"),
              ("inherited-gifted-asset-cost-finder", "Inherited or gifted shares: find their cost", "en")],
        assume="Uses SEBI’s circular of 30 January 2026 on shares and other securities of listed companies. The company or its registrar (the office that keeps its list of owners) checks the papers and decides.",
        small="Information, not advice. Not SEBI, a company or a registrar. Nothing here says whether to keep or sell a share.",
        sections=[
            ("A worked example", "<p>Ravi bought 100 paper shares in 2009. The seller signed the deed on 15 June 2009. Ravi sent them for transfer, but they came back for a signature problem. "
             "He still has the certificate and the deed, so they can go in. If the registrar has every paper on 11 January 2027, it should finish within 70 days, by <b>22 March 2027</b>. "
             "The shares then come to his demat account and stay locked for one year.</p>"),
            ("Who can use the window", ui.table(["Your case", "Can it go in?"], [
                ["Deed signed before 1 April 2019, original certificate in hand, never sent", "Yes"],
                ["The same, but it was sent earlier and came back", "Yes"],
                ["Original certificate missing", "No"],
                ["Deed signed on or after 1 April 2019", "No"],
                ["Buyer and seller disagree", "No. A court or tribunal has to settle it"],
                ["Shares already moved to the investor fund (IEPF)", "No. That fund has its own claim"],
            ], "pw-t")),
            ("Good to know", ui.bullets([
                "The window is open from 5 February 2026 to 4 February 2027.",
                "You need a demat account, which holds shares in electronic form. The shares will not come back to you on paper.",
                "For one year after the transfer is registered, you cannot transfer or pledge them.",
                "If the seller cannot be traced, the company puts a notice in two newspapers and waits 30 days for objections. It may charge you only a minimal fee for this.",
                "Before you post an original certificate, keep a copy of both sides, and send it in a way you can track.",
            ])),
            ("Questions", ui.faq([
                ("The certificate is already in my name. Do I need this?", "No. This window is for shares still in someone else’s name. Ask the firm that runs your demat account how to turn your certificate into electronic form."),
                ("I lost the certificate. What can I do?", "This window does not take a case without the original. Ask the company’s registrar if a duplicate is possible, and who has to ask for it."),
                ("What if I miss the last date?", "We cannot say if there will be another window. There was one in 2025 and this is the second. Check SEBI’s website for a newer circular."),
                ("Is anything I type sent or saved?", "Nothing is sent. This page asks for no names or folio numbers. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[CIRC], verified=VERIFIED,
    )]
