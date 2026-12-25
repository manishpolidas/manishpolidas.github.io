"""Manipuri page hi/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ"   # stamp duty value

PAGE = dict(
    name="ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯂꯩꯕꯗ TDS",
    title=f"ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯂꯩꯕꯗ TDS ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ (ꯂꯩꯕ ꯃꯤꯒꯤꯗꯃꯛ), ꯃꯤꯇꯩꯂꯣꯟꯗ | {C.SITE_NAME}",
    desc="ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯃꯗꯒꯤ ꯌꯨꯝ, ꯐ꯭ꯂꯥꯠ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯂꯣꯠ ꯂꯩꯔꯤꯕꯔ? ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯈꯨꯗꯤꯡꯃꯛꯇ 1% TDS, ꯂꯩꯕ ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯁꯔꯨꯛ, ꯌꯣꯟꯕ ꯃꯤꯅ ꯐꯡꯕ ꯁꯦꯜ ꯑꯃꯁꯨꯡ Form 141ꯒꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯌꯦꯡꯕꯤꯌꯨ꯫"
         "",
    blurb="ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯃꯗꯒꯤ ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯂꯩꯔꯤꯕꯔ? ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯈꯨꯗꯤꯡꯃꯛꯇ 1% TDS, ꯂꯩꯕ ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯁꯔꯨꯛ, ꯌꯣꯟꯕ ꯃꯤꯅ ꯐꯡꯕ ꯁꯦꯜ ꯑꯃꯁꯨꯡ Form 141ꯒꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛꯁꯤꯡ꯫"
          "",
    h1="ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯂꯩꯕꯗ TDS ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ: ꯂꯩꯕ ꯃꯤꯒꯤꯗꯃꯛ 1% TDS",
    lede=f"ꯅꯍꯥꯛꯅ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯃꯗꯒꯤ ꯌꯨꯝ, ꯐ꯭ꯂꯥꯠ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯂꯣꯠ ꯂꯩꯔꯒ ꯃꯃꯜ ꯅꯠꯇ꯭ꯔꯒ {_SDV} ₹50 ꯂꯥꯈ ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ ꯑꯣꯏꯔꯕꯗꯤ, ꯌꯣꯟꯕ ꯃꯤꯗ ꯁꯦꯜ ꯄꯤꯕ ꯃꯃꯡꯗ ꯑꯅꯤꯃꯛꯀꯤ ꯃꯔꯛꯇ ꯍꯦꯟꯕ ꯑꯗꯨꯒꯤ 1% ꯅꯍꯥꯛꯅ ꯀꯛꯂꯤ꯫ ꯃꯃꯜ, ꯂꯩꯕ ꯃꯤꯁꯤꯡ, ꯌꯣꯟꯕ ꯃꯤꯁꯤꯡ ꯑꯃꯁꯨꯡ ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯑꯗꯨꯒ TDS, ꯌꯣꯟꯕ ꯃꯤꯅ ꯐꯡꯕ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯒꯗꯕ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯌꯦꯡꯕꯤꯌꯨ꯫"
         ""
         "",
    small=f"ꯇꯦꯛꯁ ꯆꯍꯤ {Y}, ꯔꯦꯁꯤꯗꯦꯟꯠ ꯌꯣꯟꯕ ꯃꯤꯗꯒꯤ ꯌꯨꯝ, ꯐ꯭ꯂꯥꯠ ꯅꯠꯇ꯭ꯔꯒ ꯂꯧꯕꯨꯛ ꯅꯠꯇꯕ ꯂꯝ ꯂꯩꯕ꯫ ꯊꯦꯡꯅ ꯀꯛꯄ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯐꯤ ꯃꯁꯤꯗ ꯍꯤꯁꯥꯕ ꯇꯧꯗꯦ꯫ "
          "" + SHORT,
    secs=[("ꯍꯤꯁꯥꯕ ꯀꯔꯝꯅ ꯇꯧꯔꯤꯕꯒꯦ", [
        f"<b>ꯃꯃꯜ ꯑꯃꯁꯨꯡ {_SDV} ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫</b> ꯃꯃꯜ ꯅꯠꯇ꯭ꯔꯒ {_SDV} ₹50 ꯂꯥꯈ ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ ꯑꯣꯏꯔꯕꯗꯤ TDS ꯆꯠꯂꯤ, ꯑꯗꯨꯒ ꯃꯁꯤ ꯑꯅꯤꯃꯛꯀꯤ ꯃꯔꯛꯇ ꯍꯦꯟꯕ ꯑꯗꯨꯒꯤ 1% ꯑꯣꯏꯔꯦ, ꯁꯦꯜ ꯑꯄꯨꯝꯕꯗ, ₹50 ꯂꯥꯈꯀꯤ ꯃꯊꯛꯀꯤ ꯁꯔꯨꯛ ꯈꯛꯇ ꯅꯠꯇꯦ꯫ Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 393(1), ꯇꯕꯂꯦ ꯏꯇꯦꯝ 3(i) (ꯑꯔꯤꯕ ꯁꯦꯛꯁꯟ 194IA) ꯑꯃꯁꯨꯡ ꯃꯒꯤ ꯅꯣꯇꯦ 3; Finance Act, 2026ꯒꯤ ꯁꯦꯛꯁꯟ 84(a)ꯅ ꯅꯣꯇꯦ ꯑꯁꯤ 1 ꯑꯦꯞꯔꯤꯜ 2026ꯗꯒꯤ ꯏꯇꯦꯝ 3(i)ꯗ ꯆꯠꯅꯍꯜꯂꯤ꯫ ꯈꯨꯟꯅꯥꯏꯒꯤ ꯂꯧꯕꯨꯛꯀꯤ ꯂꯝꯗ ꯆꯠꯇꯦ; ꯌꯣꯟꯕ ꯃꯤ ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯔꯕꯁꯨ ꯆꯠꯇꯦ꯫"
        ""
        ""
        "",
        f"<b>ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯔꯦꯠ ꯆꯠꯅꯕꯤꯌꯨ꯫</b> ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ 1%, ꯇꯣꯀꯦꯟ ꯑꯃꯁꯨꯡ ꯑꯦꯗꯚꯥꯟꯁꯁꯨ꯫ {_SDV} ꯍꯦꯟꯕꯗ, ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ TDS ꯃꯗꯨꯒꯤ ꯃꯥꯄꯥꯟꯅ ꯍꯦꯟꯂꯤ: {_SDV}ꯗ ꯄꯤꯕ ꯑꯗꯨꯒꯤ ꯁꯔꯨꯛ꯫ ꯌꯣꯟꯕ ꯃꯤ ꯑꯃꯒꯤ PAN ꯂꯩꯇꯕꯗꯤ ꯅꯠꯇ꯭ꯔꯒ ꯏꯅꯣꯄꯔꯦꯇꯤꯚ (inoperative) ꯑꯣꯏꯔꯕꯗꯤ, ꯌꯣꯟꯕ ꯃꯤ ꯑꯗꯨꯒꯤ ꯁꯔꯨꯛꯇ 20% (ꯁꯦꯛꯁꯟ 397)."
        f""
        "",
        "<b>ꯌꯦꯟꯈꯠꯄꯤꯌꯨ꯫</b> ꯂꯩꯕ ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯅ ꯃꯁꯥꯒꯤ ꯁꯔꯨꯛꯇ TDS ꯀꯛꯂꯤ; ꯌꯣꯟꯕ ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯁꯔꯨꯛꯇ PAN ꯇꯣꯉꯥꯟꯅ ꯌꯦꯡꯂꯤ꯫",
        "<b>ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕꯤꯌꯨ꯫</b> ꯀꯛꯈꯤꯕ ꯊꯥ ꯂꯣꯏꯕꯗꯒꯤ ꯅꯨꯃꯤꯠ 30ꯒꯤ ꯃꯅꯨꯡꯗ, ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯜꯗ Form 141 ꯆꯂꯥꯟ-ꯀꯝ-ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯒꯤ ꯃꯍꯨꯠꯇ꯫ TAN ꯃꯊꯧ ꯇꯥꯗꯦ꯫ ꯌꯣꯟꯕ ꯃꯤꯅ TDS ꯁꯦꯔꯇꯤꯐꯤꯀꯦꯠ TRACES ꯄꯣꯔꯇꯜꯗꯒꯤ ꯗꯎꯟꯂꯣꯗ ꯇꯧꯕ ꯌꯥꯏ (Form 141 FAQs 11 ꯑꯃꯁꯨꯡ 22)."
        ""]),
          ("ꯈꯨꯗꯝ", [
        "₹75 ꯂꯥꯈ, ₹25 ꯂꯥꯈꯀꯤ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯑꯍꯨꯝꯗ꯫ ꯃꯃꯜ ₹50 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯅꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯈꯨꯗꯤꯡꯃꯛꯇ 1%: ₹25,000 ꯀꯛꯂꯤ ꯑꯗꯨꯒ ꯌꯣꯟꯕ ꯃꯤꯗ ₹24,75,000 ꯄꯤꯏ, ꯑꯄꯨꯟꯕ ₹75,000 TDS. ꯃꯅꯕ ꯁꯔꯨꯛ ꯂꯩꯕ ꯂꯩꯕ ꯃꯤ ꯑꯅꯤ ꯑꯣꯏꯔꯕꯗꯤ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯈꯨꯗꯤꯡꯃꯛꯗꯒꯤ ꯈꯨꯗꯤꯡꯃꯛꯅ ₹12,500 ꯀꯛꯂꯤ꯫"
        ""]),
          ("ꯀꯟꯅ ꯑꯣꯏꯕ ꯐꯤꯋꯝꯁꯤꯡ", [
        f"<b>ꯃꯃꯜ ₹49 ꯂꯥꯈ, {_SDV} ₹52 ꯂꯥꯈ꯫</b> {_SDV} ₹50 ꯂꯥꯈ ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ TDS ꯆꯠꯂꯤ: ₹52 ꯂꯥꯈꯀꯤ 1%, ₹52,000, ꯌꯣꯟꯕ ꯃꯤꯗ ₹49 ꯂꯥꯈꯗꯒꯤ ₹52,000 ꯀꯛꯊꯣꯛꯂꯒ ꯄꯤꯔꯕꯁꯨ꯫"
        "",
        f"<b>ꯃꯃꯜ ₹60 ꯂꯥꯈ, {_SDV} ₹55 ꯂꯥꯈ꯫</b> ꯃꯃꯜ ꯍꯦꯟꯅꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ TDS ₹60 ꯂꯥꯈꯀꯤ 1%, ₹60,000.",
        "<b>ꯂꯩꯕ ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯁꯔꯨꯛ ₹50 ꯂꯥꯈꯗꯒꯤ ꯍꯟꯊꯔꯤ, ꯑꯗꯨꯕꯨ ꯑꯄꯨꯟꯕ ꯍꯦꯟꯅꯦ꯫</b> ꯉꯝꯈꯩ ꯑꯗꯨ ꯂꯩꯕ ꯃꯤ ꯄꯨꯝꯅꯃꯛꯅ ꯌꯣꯟꯕ ꯃꯤ ꯄꯨꯝꯅꯃꯛꯇ ꯄꯨꯟꯅ ꯄꯤꯕ ꯑꯄꯨꯟꯕ ꯁꯦꯜꯗ ꯌꯦꯡꯂꯤ (ꯅꯣꯇꯦ 1), ꯃꯔꯝ ꯑꯗꯨꯅ ꯂꯩꯕ ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯅ ꯃꯁꯥꯒꯤ ꯁꯔꯨꯛꯇ TDS ꯀꯛꯂꯤ꯫"
        "",
        "<b>ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ (NRI) ꯌꯣꯟꯕ ꯃꯤ꯫</b> ꯇꯣꯉꯥꯟꯕ ꯅꯤꯌꯝ, ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟꯀꯤ ꯔꯦꯠꯇ: "
        '<a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI ꯄ꯭ꯔꯣꯄꯔꯇꯤ TDS ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ</a> (ꯏꯡꯂꯤꯁꯇ) ꯌꯦꯡꯕꯤꯌꯨ꯫',
        "<b>ꯈꯨꯟꯅꯥꯏꯒꯤ ꯂꯧꯕꯨꯛꯀꯤ ꯂꯝ</b>ꯗ TDS ꯑꯁꯤ ꯆꯠꯇꯦ꯫",
        "ꯊꯦꯡꯅ ꯀꯛꯄ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯂꯦꯠ ꯐꯤ ꯃꯁꯤꯗ ꯍꯤꯁꯥꯕ ꯇꯧꯗꯦ; ꯑꯔꯤꯕ ꯔꯦꯠꯁꯤꯡ ꯊꯥ ꯑꯃꯗ 1% ꯑꯃꯁꯨꯡ 1.5% ꯑꯣꯏꯈꯤ, ꯍꯧꯖꯤꯛꯀꯤ ꯅꯤꯌꯝꯁꯤꯡ ꯌꯦꯡꯕꯤꯌꯨ꯫"]),
          ("ꯋꯍꯡꯁꯤꯡ", [
        "<b>TAN ꯃꯊꯧ ꯇꯥꯕꯔ?</b> ꯅꯠꯇꯦ꯫ ꯃꯤ ꯑꯃꯃꯝꯅ ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯜꯗ Form 141 ꯆꯂꯥꯟ-ꯀꯝ-ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯐꯥꯏꯜ ꯇꯧꯔꯤ꯫",
        "<b>TDSꯒꯤ ꯄꯣꯠꯂꯨꯝ ꯀꯅꯗ ꯂꯩꯕꯒꯦ?</b> ꯌꯣꯟꯕ ꯃꯤꯗ꯫ ꯅꯍꯥꯛꯅ ꯃꯃꯜꯗꯒꯤ TDS ꯀꯛꯊꯣꯛꯂꯒ ꯄꯤꯏ, ꯑꯗꯨꯒ ꯃꯍꯛꯅ ꯃꯁꯥꯒꯤ ꯔꯤꯇꯔꯟꯗ TDS ꯀ꯭ꯂꯦꯝ ꯇꯧꯔꯤ꯫",
        f"<b>TDS {_SDV}ꯗ ꯀꯛꯄꯒꯦ ꯅꯠꯇ꯭ꯔꯒ ꯃꯃꯜꯗ?</b> ꯍꯦꯟꯕ ꯑꯗꯨꯗ (ꯁꯦꯛꯁꯟ 393(1) ꯇꯕꯂꯦ ꯏꯇꯦꯝ 3(i) ꯑꯃꯁꯨꯡ ꯅꯣꯇꯦ 3). {_SDV} ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯑꯁꯤꯅ ꯍꯦꯟꯕ ꯃꯁꯤꯡ ꯑꯗꯨ ꯂꯧꯔꯤ꯫"
        ""])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN ꯂꯩꯇꯕ ꯌꯣꯟꯕ ꯃꯤꯗ 20%, ꯑꯇꯣꯞꯄꯗ 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "ꯄ꯭ꯔꯣꯄꯔꯇꯤ",
    "Price you pay, in all": "ꯅꯍꯥꯛꯅ ꯄꯤꯕ ꯑꯄꯨꯟꯕ ꯃꯃꯜ", "As in the agreement": "ꯑꯦꯒꯔꯤꯃꯦꯟꯠꯇ ꯏꯕꯒꯨꯝꯅ",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "ꯁ꯭ꯇꯦꯠꯅ ꯊꯝꯕ ꯃꯃꯜ, ꯔꯦꯒꯤꯁꯇ꯭ꯔꯦꯁꯟꯒꯤ ꯂꯥꯏꯔꯤꯛꯗꯒꯤ꯫ ꯃꯁꯤ ꯃꯃꯜꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ TDS ꯃꯁꯤꯗ ꯀꯛꯂꯤ꯫ ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ: ꯃꯃꯜꯒ ꯃꯅꯕ",
    "What is it?": "ꯃꯁꯤ ꯀꯔꯤꯅꯣ?", "House, flat, shop or plot": "ꯌꯨꯝ, ꯐ꯭ꯂꯥꯠ, ꯗꯨꯀꯥꯟ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯂꯣꯠ",
    "Agricultural land in a rural area": "ꯈꯨꯟꯅꯥꯏꯒꯤ ꯂꯧꯕꯨꯛꯀꯤ ꯂꯝ",
    "Is the seller a resident?": "ꯌꯣꯟꯕ ꯃꯤ ꯔꯦꯁꯤꯗꯦꯟꯠꯔ?", "Resident in India": "ꯏꯟꯗꯤꯌꯥꯒꯤ ꯔꯦꯁꯤꯗꯦꯟꯠ", "Non-resident (NRI)": "ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ (NRI)",
    "Sellers": "ꯌꯣꯟꯕ ꯃꯤꯁꯤꯡ", "Seller": "ꯌꯣꯟꯕ ꯃꯤ", "Add a seller": "ꯌꯣꯟꯕ ꯃꯤ ꯑꯃ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ",
    "Share of the price (%)": "ꯃꯃꯜꯒꯤ ꯁꯔꯨꯛ (%)", "Blank: shared equally": "ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ: ꯃꯅꯅ ꯌꯦꯟꯈꯠꯂꯤ",
    "Valid PAN": "ꯆꯨꯝꯕ PAN", "No PAN or inoperative": "PAN ꯂꯩꯇꯦ ꯅꯠꯇ꯭ꯔꯒ ꯏꯅꯣꯄꯔꯦꯇꯤꯚ",
    "Buyers (you and co-buyers)": "ꯂꯩꯕ ꯃꯤꯁꯤꯡ (ꯅꯍꯥꯛ ꯑꯃꯁꯨꯡ ꯂꯣꯏꯅꯅ ꯂꯩꯕ ꯃꯤꯁꯤꯡ)", "Buyer": "ꯂꯩꯕ ꯃꯤ", "Add a buyer": "ꯂꯩꯕ ꯃꯤ ꯑꯃ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ",
    "Payments (instalments)": "ꯄꯤꯕꯁꯤꯡ (ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠꯁꯤꯡ)", "Payment": "ꯄꯤꯕ", "Add a payment": "ꯄꯤꯕ ꯑꯃ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ",
    "Date": "ꯇꯔꯤꯛ", "Amount": "ꯁꯦꯜ",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "ꯇꯣꯀꯦꯟ, ꯑꯦꯗꯚꯥꯟꯁ ꯑꯃꯁꯨꯡ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯈꯨꯗꯤꯡꯃꯛ꯫ ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ: ꯃꯃꯜ ꯄꯨꯝꯅꯃꯛ ꯑꯃꯨꯛ ꯑꯃꯗ ꯄꯤꯕ ꯑꯣꯏꯅ ꯂꯧꯔꯤ, ꯇꯔꯤꯛ ꯌꯥꯎꯗꯅ꯫",
    f"Property TDS, tax year {Y}": f"ꯄ꯭ꯔꯣꯄꯔꯇꯤ TDS, ꯇꯦꯛꯁ ꯆꯍꯤ {Y}",
    "Enter the price to see the TDS.": "TDS ꯌꯦꯡꯅꯕ ꯃꯃꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "ꯅꯍꯥꯛꯅ ꯄꯤꯕ ꯃꯃꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "No TDS on agricultural land in a rural area": "ꯈꯨꯟꯅꯥꯏꯒꯤ ꯂꯧꯕꯨꯛꯀꯤ ꯂꯝꯗ TDS ꯂꯩꯇꯦ",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "TDS ꯑꯁꯤ ꯌꯨꯝ, ꯐ꯭ꯂꯥꯠ, ꯗꯨꯀꯥꯟ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯂꯝꯒꯤꯗꯃꯛꯅꯤ꯫ ꯂꯝ ꯑꯗꯨ Actꯀꯤ ꯋꯍꯟꯗꯣꯛꯀꯤ ꯃꯥꯄꯥꯟꯅ ꯈꯨꯟꯅꯥꯏꯒꯤ ꯂꯧꯕꯨꯛꯀꯤ ꯂꯝꯔ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫",
    "An NRI seller is a different rule": "NRI ꯌꯣꯟꯕ ꯃꯤꯒꯤꯗꯃꯛ ꯇꯣꯉꯥꯟꯕ ꯅꯤꯌꯝ ꯂꯩ",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% ꯅꯠꯇꯦ, ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟꯀꯤ ꯔꯦꯠꯇ ꯀꯛꯄꯤꯌꯨ꯫ NRI ꯄ꯭ꯔꯣꯄꯔꯇꯤ TDS ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ (ꯏꯡꯂꯤꯁꯇ) ꯌꯦꯡꯕꯤꯌꯨ꯫",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS ꯂꯩꯇꯦ: ꯃꯃꯜ ꯑꯃꯁꯨꯡ {_SDV} ꯑꯅꯤꯃꯛ ₹50 ꯂꯥꯈꯗꯒꯤ ꯍꯟꯊꯔꯤ",
    "No TDS: the price is under ₹50 lakh": "TDS ꯂꯩꯇꯦ: ꯃꯃꯜ ₹50 ꯂꯥꯈꯗꯒꯤ ꯍꯟꯊꯔꯤ",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"ꯃꯃꯜ ꯅꯠꯇ꯭ꯔꯒ {_SDV} ₹50 ꯂꯥꯈ ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ ꯑꯣꯏꯔꯕꯗꯤ TDS ꯆꯠꯂꯤ, ꯑꯅꯤꯃꯛꯀꯤ ꯃꯔꯛꯇ ꯍꯦꯟꯕ ꯑꯗꯨꯒꯤ 1%.",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 393(1) ꯇꯕꯂꯦ ꯏꯇꯦꯝ 3(i) ꯑꯃꯁꯨꯡ ꯃꯒꯤ ꯅꯣꯇꯦ 3 (ꯑꯔꯤꯕ 194IA). ꯄꯥꯎꯖꯦꯜ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ꯫",
    "Information, not advice.": "ꯄꯥꯎꯖꯦꯜ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ꯫",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "ꯂꯩꯕ ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯁꯔꯨꯛ ₹50 ꯂꯥꯈꯗꯒꯤ ꯍꯟꯊꯔꯤ, ꯑꯗꯨꯕꯨ ꯃꯃꯜ ꯑꯄꯨꯝꯕ ꯅꯠꯇꯦ꯫ ꯉꯝꯈꯩ ꯑꯗꯨ ꯂꯩꯕ ꯃꯤ ꯄꯨꯝꯅꯃꯛꯅ ꯌꯣꯟꯕ ꯃꯤ ꯄꯨꯝꯅꯃꯛꯇ ꯄꯨꯟꯅ ꯀꯌꯥ ꯄꯤꯕꯒꯦ ꯃꯗꯨꯒꯤ ꯃꯊꯛꯇ ꯌꯦꯡꯂꯤ (ꯇꯕꯂꯦ ꯏꯇꯦꯝ 3ꯒꯤ ꯅꯣꯇꯦ 1), ꯃꯔꯝ ꯑꯗꯨꯅ ꯂꯩꯕ ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯅ TDS ꯀꯛꯂꯤ꯫"
        "",
    # the payments table
    "Paid to seller": "ꯌꯣꯟꯕ ꯃꯤꯗ ꯄꯤꯕ", "Form 141 due": "Form 141ꯒꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ", "Add the date": "ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ",
    "Total": "ꯑꯄꯨꯟꯕ",
    # result rows and working
    "Price": "ꯃꯃꯜ", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS ꯃꯁꯤꯗ ꯍꯤꯁꯥꯕ ꯇꯧꯕ)",
    "TDS rate": "TDSꯒꯤ ꯔꯦꯠ", "1% (20% for a seller with no PAN)": "1% (PAN ꯂꯩꯇꯕ ꯌꯣꯟꯕ ꯃꯤꯒꯤꯗꯃꯛ 20%)",
    "Total TDS": "ꯑꯄꯨꯟꯕ TDS", "Net paid to seller": "ꯌꯣꯟꯕ ꯃꯤꯗ ꯄꯤꯕ ꯑꯄꯨꯟꯕ",
    "Test": "ꯌꯦꯡꯁꯤꯟꯕ",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"ꯃꯃꯜ ꯅꯠꯇ꯭ꯔꯒ {_SDV} ₹50 ꯂꯥꯈ ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ; TDS ꯍꯦꯟꯕ ꯑꯗꯨꯗ, ꯍꯥꯏꯕꯗꯤ {_SDV}ꯗ",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"ꯃꯃꯜ ꯅꯠꯇ꯭ꯔꯒ {_SDV} ₹50 ꯂꯥꯈ ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ; TDS ꯍꯦꯟꯕ ꯑꯗꯨꯗ, ꯍꯥꯏꯕꯗꯤ ꯃꯃꯜꯗ",
    "Rate": "ꯔꯦꯠ", "1%, 20% where the seller gave no PAN (section 397)": "1%, ꯌꯣꯟꯕ ꯃꯤꯅ PAN ꯄꯤꯗꯔꯕ ꯃꯐꯝꯗ 20% (ꯁꯦꯛꯁꯟ 397)",
    "Section 393(1) item 3(i)": "ꯁꯦꯛꯁꯟ 393(1) ꯏꯇꯦꯝ 3(i)",
    "Each payment, each seller’s share": "ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛ, ꯌꯣꯟꯕ ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯁꯔꯨꯛ",
    # what to do (hint)
    "What to do.": "ꯀꯔꯤ ꯇꯧꯒꯗꯒꯦ꯫",
    "Get each seller’s PAN before the first payment.": "ꯑꯍꯟꯕ ꯄꯤꯕ ꯃꯃꯡꯗ ꯌꯣꯟꯕ ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ PAN ꯂꯧꯕꯤꯌꯨ꯫",
    "Deduct from every payment, the token and advances too.": "ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛꯗꯒꯤ ꯀꯛꯄꯤꯌꯨ, ꯇꯣꯀꯦꯟ ꯑꯃꯁꯨꯡ ꯑꯦꯗꯚꯥꯟꯁꯗꯒꯤꯁꯨ꯫",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "ꯀꯛꯈꯤꯕ ꯊꯥ ꯂꯣꯏꯕꯗꯒꯤ ꯅꯨꯃꯤꯠ 30ꯒꯤ ꯃꯅꯨꯡꯗ ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯜꯗ Form 141 ꯆꯂꯥꯟ-ꯀꯝ-ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯒꯤ ꯃꯍꯨꯠꯇ TDS ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕꯤꯌꯨ꯫ TAN ꯃꯊꯧ ꯇꯥꯗꯦ꯫",
    "Give the seller the certificate from the portal.": "ꯌꯣꯟꯕ ꯃꯤꯗ ꯄꯣꯔꯇꯜꯗꯒꯤ ꯐꯡꯕ ꯁꯦꯔꯇꯤꯐꯤꯀꯦꯠ ꯄꯤꯕꯤꯌꯨ꯫",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>ꯀꯔꯤ ꯇꯧꯒꯗꯒꯦ꯫</b><ol><li>ꯑꯍꯟꯕ ꯄꯤꯕ ꯃꯃꯡꯗ ꯌꯣꯟꯕ ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ PAN ꯂꯧꯕꯤꯌꯨ꯫</li><li>ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛꯗꯒꯤ ꯀꯛꯄꯤꯌꯨ, ꯇꯣꯀꯦꯟ ꯑꯃꯁꯨꯡ ꯑꯦꯗꯚꯥꯟꯁꯗꯒꯤꯁꯨ꯫</li><li>ꯀꯛꯈꯤꯕ ꯊꯥ ꯂꯣꯏꯕꯗꯒꯤ ꯅꯨꯃꯤꯠ 30ꯒꯤ ꯃꯅꯨꯡꯗ ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯜꯗ Form 141 ꯆꯂꯥꯟ-ꯀꯝ-ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯒꯤ ꯃꯍꯨꯠꯇ TDS ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕꯤꯌꯨ꯫ TAN ꯃꯊꯧ ꯇꯥꯗꯦ꯫</li><li>ꯌꯣꯟꯕ ꯃꯤꯗ ꯄꯣꯔꯇꯜꯗꯒꯤ ꯐꯡꯕ ꯁꯦꯔꯇꯤꯐꯤꯀꯦꯠ ꯄꯤꯕꯤꯌꯨ꯫</li></ol>"
        ""
        "",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "ꯁꯔꯨꯛꯁꯤꯡ ꯄꯨꯟꯁꯤꯟꯂꯕꯗꯤ 100% ꯑꯣꯏꯗꯦ: ꯃꯗꯨꯁꯤꯡ 100%ꯒꯤ ꯃꯥꯄꯥꯟꯅ ꯍꯣꯡꯗꯣꯛꯂꯦ꯫",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV}ꯗ ꯍꯤꯁꯥꯕ ꯇꯧꯈꯔꯕ TDS ꯄꯤꯕ ꯑꯃꯗꯒꯤ ꯍꯦꯟꯅꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯁꯤ ꯄꯤꯕ ꯑꯄꯨꯝꯕꯒ ꯆꯥꯅ ꯎꯠꯂꯤ: ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕ {_SDV} ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141ꯒꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛꯁꯤꯡ ꯌꯦꯡꯅꯕ ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "ꯊꯦꯡꯅ ꯀꯛꯄ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯐꯤ ꯃꯁꯤꯗ ꯍꯤꯁꯥꯕ ꯇꯧꯗꯦ꯫ ꯄꯥꯎꯖꯦꯜ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ꯫",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     '1% ꯅꯠꯇꯦ, ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟꯀꯤ ꯔꯦꯠꯇ ꯀꯛꯄꯤꯌꯨ꯫ <a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI ꯄ꯭ꯔꯣꯄꯔꯇꯤ TDS '
     'ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ</a> (ꯏꯡꯂꯤꯁꯇ) ꯌꯦꯡꯕꯤꯌꯨ꯫'),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "ꯂꯩꯕ ꯃꯤ $1ꯒꯤ TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "ꯂꯩꯕ ꯃꯤ $1ꯒꯤ TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "ꯌꯣꯟꯕ ꯃꯤ $1ꯅ ꯐꯡꯕ ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "ꯑꯄꯨꯟꯕ TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"ꯄꯤꯕ $1, ꯑꯄꯨꯟꯕ $2: ꯌꯣꯟꯕ ꯃꯤꯅ $3 ꯐꯡꯂꯤ꯫ $4, {_SDV}ꯒꯤ ꯃꯥꯄꯥꯟꯅ ꯍꯦꯡꯍꯟꯗꯨꯅ꯫"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "ꯄꯤꯕ $1, ꯑꯄꯨꯟꯕ $2: ꯌꯣꯟꯕ ꯃꯤꯅ $3 ꯐꯡꯂꯤ꯫ $4."),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, ꯃꯃꯜꯗꯒꯤ ꯍꯦꯟꯅꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ TDS {_SDV}ꯒꯤ 1% ꯑꯣꯏꯔꯦ: ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛꯇ, $2ꯗ ꯃꯗꯨꯒꯤ ꯁꯔꯨꯛ꯫ ꯌꯣꯟꯕ ꯃꯤꯅ ꯍꯧꯖꯤꯛꯁꯨ ꯃꯃꯜꯗꯒꯤ TDS ꯑꯁꯤ ꯀꯛꯊꯣꯛꯂꯒ ꯈꯛ ꯐꯡꯂꯤ꯫"
     ""),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "ꯄꯤꯕꯁꯤꯡ ꯄꯨꯟꯁꯤꯟꯂꯕꯗꯤ $1 ꯑꯣꯏ, ꯃꯃꯜ $2 ꯅꯠꯇꯦ: ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫"),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"ꯄ꯭ꯔꯣꯄꯔꯇꯤ TDS: $2ꯒꯤ ꯃꯃꯜꯗ $1 ({_SDV} $3). ꯌꯣꯟꯕ ꯃꯤꯅ $4 ꯐꯡꯂꯤ꯫"),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "ꯄ꯭ꯔꯣꯄꯔꯇꯤ TDS: $2ꯒꯤ ꯃꯃꯜꯗ $1. ꯌꯣꯟꯕ ꯃꯤꯅ $3 ꯐꯡꯂꯤ꯫"),
]
