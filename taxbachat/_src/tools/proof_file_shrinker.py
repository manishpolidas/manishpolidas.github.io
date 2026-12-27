"""Proof file shrinker: photos of rent receipts, investment proofs or bills are resized and re-saved as JPEG on a canvas
(a quality slider, a longest side, an optional target size for the whole file) and joined into one PDF written in the
browser by a small PDF writer (one A4 page a photo, the JPEG embedded as is with DCTDecode; no libraries). Sizes are
shown per page. PDFs that already exist are not opened or compressed, and the page says so. The canvas handling
follows document-redactor (static/t/doc-redactor.js). English only (round 68).
Script: static/t/pfs-page.js. Tests: tests/proof_file_shrinker.json. CSS prefix: pfs-.

No law is cited and no portal size limit is typed: the reader enters the limit the employer's or the portal's upload
form shows. Nothing is uploaded or saved; the photos stay in memory and are dropped with "Clear".
"""
import re

VERIFIED = "2026-12-27"
CSS = (".pfs-bar{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}.pfs-l{margin:6px 0 0;padding-inline-start:20px}"
       ".pfs-q{display:flex;align-items:center;gap:10px}.pfs-q input{flex:1;min-width:0}"
       ".pfs-th{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0}.pfs-th canvas{border:1px solid var(--rule,#ccc);max-height:90px;width:auto}")


def tools(ui):
    fs, fld, chk, sel = ui.fs, ui.fld, ui.chk, ui.sel
    form = (
        fs("1. Your photos",
           '<p class="small"><b>Your photos never leave this device.</b> They are resized in this browser tab; nothing '
           "is uploaded, sent or saved.</p>"
           '<p class="pfs-bar"><label class="btn">Add photos or scans<input type="file" class="pfs-in" multiple '
           'accept="image/*,application/pdf" aria-label="Add photos or scans of your proofs" hidden></label>'
           '<button type="button" class="btn ghost small pfs-sample">Try two made-up receipts</button>'
           '<button type="button" class="btn ghost small pfs-clr" hidden>Clear</button></p>'
           '<p class="small pfs-st" role="status" aria-live="polite"></p><div class="pfs-th" aria-hidden="true"></div>'
           '<input type="hidden" id="sizes" data-kind="text" data-nosave data-noshare value="">'
           '<input type="hidden" id="pdfb" data-kind="text" data-nosave data-noshare value="0">')
        + fs("2. How small",
             '<div class="fld"><label for="qual">JPEG quality <output class="pfs-qv" for="qual">70</output>'
             '<small>Lower is smaller and blurrier. 60 to 75 usually keeps printed text readable.</small></label>'
             '<div class="pfs-q"><input type="range" id="qual" data-kind="text" min="30" max="95" step="5" value="70"></div></div>'
             + sel("side", "Longest side of each page", [("1600", "1,600 pixels (clear for A4 text)"),
                                                          ("1200", "1,200 pixels (smaller)"),
                                                          ("2200", "2,200 pixels (fine print)"),
                                                          ("900", "900 pixels (smallest)")], pick="1600")
             + fld("target", "Target size of the whole file, KB", "Optional. The limit the upload form shows, "
                   "for example 500 KB. Leave empty to use the quality above.", "")
             + chk("gray", "Black and white", "Often halves the size of a receipt photo")
             + chk("onepdf", "Join into one PDF", "Off: download each page as its own JPEG", on=True))
        + fs("3. Download",
             '<p class="pfs-bar"><button type="button" class="btn pfs-go" disabled>Make the file</button>'
             '<button type="button" class="btn ghost pfs-save" disabled>Download</button></p>'
             '<p class="small">The file is made fresh from the picture, so the photo’s hidden details (camera, place, '
             "time) are left behind.</p>")
    )
    form = re.sub(r"<(input|select|textarea)\b(?![^>]*data-nosave)", r"<\1 data-noshare", form)
    t = dict(
        slug="proof-file-shrinker", group="filing", order=50,
        name="Proof file shrinker",
        blurb="Shrink photos of rent receipts and investment proofs and join them into one small PDF for your employer "
              "or the portal. Nothing is uploaded.",
        keywords=["compress", "reduce size", "kb", "pdf", "jpg to pdf", "image to pdf", "proof", "rent receipt",
                  "investment proof", "upload limit", "file too large", "resize photo", "combine images"],
        h1="Proof file shrinker: photos into one small PDF",
        lede="The employer’s proof portal or an upload form says the file is too large. Add photos of your rent receipts, "
             "insurance or tuition fee receipts, pick how small, and download one PDF with a page a photo. It all "
             "happens in this browser; nothing is uploaded.",
        desc="Compress photos of rent receipts and investment proofs and join them into one PDF under the upload "
             "limit. Made in your browser; nothing is uploaded.",
        form=form, script="t/pfs-page.js", css=CSS, layout="stack",
        empty="Add photos or scans of your proofs, or try the made-up receipts.",
        out_title="Your smaller file",
        assume="Sizes are the files this browser made. The PDF has one A4 page a photo, each picture fitted to the page. "
               "PDFs you already have are not opened or compressed here.",
        small="Information, not advice. Check that every amount, date and signature is still readable before you "
              "upload; a proof the employer cannot read may be rejected.",
        sections=[
            ("What it does, and what it does not", ui.bullets([
                "Each photo is redrawn smaller and saved as a JPEG at the quality you pick; with a target size, the "
                "quality and then the size are stepped down until the whole file fits, if it can.",
                "The PDF is put together in this browser, one page a photo, in the order you added them.",
                "PDFs you already have (a Form 16, a bank statement) are not compressed: this page does not open PDFs. "
                "Take a screenshot of the page you need and add that instead, or ask the issuer for a smaller copy.",
                "The size limit is whatever the upload form says; this page does not know your employer’s or a "
                "portal’s limit.",
            ])),
            ("Questions", ui.faq([
                ("Are my photos uploaded?", "No. They are resized on a canvas in this browser tab and the PDF is written "
                 "there too. Nothing is sent and nothing is saved; Clear or closing the tab drops them."),
                ("Why is the file still too big?", "Very large or detailed photos may not fit a small limit at a readable "
                 "quality. Try Black and white, a smaller longest side, or split the proofs into two uploads."),
                ("Can I hide my account number first?", "Yes: black it out with the " + ui.tool("document-redactor",
                 "document redactor") + ", download the PNG, and add that here."),
            ])),
        ],
        next=[("document-redactor", "Black out a document photo before you share it"),
              ("rent-receipt-generator", "Make rent receipts for your HRA proof"),
              ("my-saved-data", "My saved data: see and erase what this browser keeps")],
        sources=[("Income Tax Department e-filing portal", "https://www.incometax.gov.in/iec/foportal/")],
        verified=VERIFIED,
    )
    return [t]
