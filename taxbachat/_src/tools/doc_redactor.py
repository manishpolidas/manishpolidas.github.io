"""Document redactor: open a photo or screenshot of a tax document (Form 16, payslip, PAN card, bank letter), draw solid
black boxes over what the other side does not need, stamp it "Only for <purpose>, <date>", and download a flattened
PNG. All of it happens on a canvas in the browser: the photo is never uploaded or saved, and the PNG is a fresh
encoding of the canvas pixels, so the photo's EXIF data (camera, place, time) is not carried over. PDFs are not
opened: the page asks for a screenshot of the page instead. English only (round 67).
Script: static/t/doc-redactor.js. Tests: tests/doc_redactor.json. CSS prefix: dr-.

No law is cited: what to hide is common-sense privacy advice, and the page says so. Masked Aadhaar is mentioned as an
option UIDAI offers (not re-checked here; uidai.gov.in could not be opened from here), and hedged in the page text.
"""
import re

VERIFIED = "2026-12-26"
PORTAL = "https://www.incometax.gov.in/iec/foportal/"
SRC = [("Income Tax Department e-filing portal (where Form 16 details, the AIS and Form 26AS can be checked)", PORTAL)]

CSS = (".dr-wrap{margin:8px 0;border:1px solid var(--line,#ccc);background:#f4f4f4;text-align:center}"
       ".dr-wrap canvas{max-width:100%;height:auto;touch-action:none;cursor:crosshair;display:block;margin:0 auto}"
       ".dr-bar{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}.dr-l{margin:6px 0 0;padding-inline-start:20px}")


def tools(ui):
    fs, fld, chk = ui.fs, ui.fld, ui.chk
    form = (
        fs("1. Your document",
           '<p class="small"><b>Your photo never leaves this device.</b> It is drawn in this browser tab; nothing is '
           "uploaded, sent or saved.</p>"
           '<p class="dr-bar"><label class="btn dr-file">Choose a photo or screenshot<input type="file" class="dr-in" '
           'accept="image/*,application/pdf" aria-label="Choose a photo or screenshot of the document" hidden></label>'
           '<button type="button" class="btn ghost small dr-sample">Try a made-up payslip</button></p>'
           '<p class="small dr-st" role="status" aria-live="polite"></p>'
           '<div class="dr-wrap" hidden><canvas class="dr-cv" width="10" height="10" role="img" '
           'aria-label="Your document. Drag across it to draw a black box"></canvas></div>'
           '<p class="dr-bar dr-tools" hidden><button type="button" class="btn ghost small dr-undo">Undo last box</button>'
           '<button type="button" class="btn ghost small dr-clr">Remove all boxes</button>'
           '<button type="button" class="btn ghost small dr-reset">Clear the photo</button></p>'
           '<p class="small">Drag across anything the other side does not need to hide it under a solid black box.</p>'
           '<input type="hidden" id="img" data-kind="text" value=""><input type="hidden" id="nbox" data-kind="text" value="0">')
        + fs("2. Watermark",
             fld("purpose", "Only for", "Who it is for and why, e.g. a bank account opening", "KYC at the bank",
                 kind="text")
             + ui.date("wdate", "Date on the watermark", "Leave empty for today")
             + chk("tile", "Repeat it across the page", "Harder to crop out", on=True))
        + fs("3. Download",
             '<p class="dr-bar"><button type="button" class="btn dr-save" disabled>Download redacted PNG</button></p>'
             '<p class="small">The PNG is drawn fresh from the screen, so the black boxes are part of the picture and '
             "the photo’s hidden details (camera, place, time) are left behind.</p>")
    )
    form = re.sub(r"<(input|select|textarea)\b", r"<\1 data-nosave data-noshare", form)

    t = dict(
        slug="document-redactor", group="filing", also=["family"], order=48,
        name="Document redactor",
        blurb="Black out numbers on a Form 16, payslip or PAN card photo and stamp “only for this purpose, this date”. "
              "Works offline; nothing is uploaded.",
        keywords=["redact", "mask", "hide", "black out", "watermark", "pan card", "aadhaar", "payslip", "form 16",
                  "bank statement", "kyc", "share documents safely", "privacy", "exif", "metadata"],
        h1="Document redactor: black out and watermark before you share",
        lede="A landlord, a bank or a new employer asks for your PAN card, a payslip or Form 16. Before you send it, hide "
             "what they do not need and stamp it with who it is for and when, so a leaked copy is less useful. The photo "
             "is drawn in this browser and never leaves your device.",
        desc="Black out PAN, account and salary details on a document photo, add an “only for” watermark and download a "
             "clean PNG. Offline, nothing uploaded.",
        form=form, script="t/doc-redactor.js", css=CSS, layout="stack",
        empty="Choose a photo or screenshot of the document, or try the made-up payslip.",
        out_title="Your redacted copy",
        assume="Boxes are solid black and the download is a new picture, so what is under them is gone from the copy. "
               "Your original photo is not changed. A watermark can still be removed by someone determined; it makes "
               "misuse harder, not impossible.",
        small="Information, not advice. Ask the other side what they actually need: often the last four digits are "
              "enough.",
        sections=[
            ("What to hide, and what to leave", ui.bullets([
                "Payslip or Form 16 for a rental or a loan: they may need your name, employer and net pay. Bank account "
                "numbers, PF and UAN numbers and the tax breakdown are rarely needed.",
                "PAN card: the number is usually the point; your father’s name, date of birth and signature may not be.",
                "Aadhaar: a masked Aadhaar, which shows only the last four digits, is offered by UIDAI for most uses "
                "(not re-checked here). Use it rather than covering the number yourself where you can.",
                "Bank statement: cover the lines and balances that have nothing to do with the request.",
                "Signatures: cover them unless the other side needs a signed copy.",
            ]) + "<p>These are privacy habits, not rules from the income tax law.</p>"),
            ("PDF documents", "<p>This page opens pictures only. For a PDF such as Form 16, open it, take a screenshot of "
             "the page you need (or print it to an image), and choose that. Covering text in a PDF editor with a box "
             "often leaves the text underneath, which a flattened picture does not.</p>"),
            ("Questions", ui.faq([
                ("Is my photo uploaded?", "No. It is drawn on a canvas in this browser tab and the download is made "
                 "there too. Nothing is sent and nothing is saved; closing the tab clears it."),
                ("Can someone remove the black boxes?", "Not from the downloaded PNG: the boxes replace the pixels under "
                 "them. They can from your original photo, so share only the download."),
                ("Why a date and purpose on the watermark?", "If a copy turns up somewhere else, it shows who you gave it "
                 "to, and makes it harder to reuse for another account or loan."),
            ])),
        ],
        next=[("family-emergency-tax-file", "Family emergency tax file: where everything is kept"),
              ("documents-checklist", "Documents checklist for filing your return"),
              ("tax-message-scam-checker", "Got a message asking for your documents? Check it"),
              ("proof-file-shrinker", "Shrink proof photos into one small PDF"),  # round-68 proof-file-shrinker
              ("my-saved-data", "My saved data: see and erase what this browser keeps")],  # round-68 my-saved-data
        sources=SRC, verified=VERIFIED,
    )
    return [t]
