"""Manipuri page hi/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>ꯃꯃꯡꯀꯤ ꯃꯄꯨꯗꯒꯤ ꯐꯡꯕ ꯅꯠꯇ꯭ꯔꯒ ꯈꯨꯗꯣꯜ꯫</b> ꯅꯍꯥꯛꯀꯤ ꯂꯩꯕ ꯃꯃꯜ ꯑꯗꯨ ꯃꯃꯡꯀꯤ ꯃꯄꯨꯅ ꯄꯤꯈꯤꯕ ꯑꯗꯨ ꯑꯣꯏꯔꯦ, ꯑꯗꯨꯒ ꯃꯈꯣꯏꯅ ꯊꯝꯈꯤꯕ ꯃꯇꯝ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯑꯣꯏꯅ ꯂꯧꯔꯤ "
           "(Income-tax Act, 2025, ꯁꯦꯛꯁꯟ 73(1), ꯇꯦꯕꯜꯒꯤ ꯑꯃ 1; ꯁꯦꯛꯁꯟ 2(101)(c) ꯑꯃꯁꯨꯡ 90(9)-(10); ꯑꯔꯤꯕ ꯁꯦꯛꯁꯟ 49(1) ꯑꯃꯁꯨꯡ 2(42A)). "
           "31 ꯖꯅꯋꯔꯤ 2018ꯒꯤ ꯅꯤꯌꯝ ꯑꯗꯨ ꯃꯃꯡꯀꯤ ꯃꯄꯨꯅ ꯂꯩꯈꯤꯕ ꯇꯔꯤꯛꯇ ꯆꯠꯂꯤ꯫")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on hi/<slug>/ only advance-tax-calculator has a Manipuri page, so the other two go up a level.
_NEXT_HI = ('<b>ꯃꯇꯨꯡꯗ ꯀꯔꯤ ꯇꯧꯒꯦ:</b> <a href="../advance-tax-calculator/">ꯒꯦꯟꯗ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯀꯛꯄ ꯌꯥꯏ</a> · '
            '<a hreflang="en-IN" href="../../which-itr-form/">ITR ꯐꯣꯝ ꯀꯔꯝꯕ? (ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ, ꯅꯠꯇ꯭ꯔꯒ ₹1.25 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯕ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ ꯂꯩꯔꯕꯗꯤ ꯃꯌꯥꯝꯅ ITR-2)</a> · '
            '<a hreflang="en-IN" href="../../capital-gains-statement-analyser/">ꯕ꯭ꯔꯣꯀꯔꯒꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯂꯩꯕꯔ?</a>')

PAGE = dict(
    name="ꯁꯦꯌꯔ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ (capital gains) ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    title=f"ꯁꯦꯌꯔ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ: STCG, LTCG, ₹1.25 ꯂꯥꯈꯀꯤ ꯑꯦꯛꯁꯦꯝꯁꯟ, ꯃꯤꯇꯩꯂꯣꯟꯗ, {Y} | {C.SITE_NAME}",
    desc="ꯌꯣꯟꯈꯤꯕ ꯁꯦꯌꯔꯁꯤꯡ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯌꯣꯟꯕ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯒꯦꯟ ꯅꯠꯇ꯭ꯔꯒ ꯃꯡꯕ, ꯁꯣꯔꯠ-ꯇꯔꯝ ꯅꯠꯇ꯭ꯔꯒ ꯂꯣꯡ-ꯇꯔꯝ, ₹1.25 ꯂꯥꯈꯀꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯉꯝꯈꯩ, 2018ꯒꯤ ꯂꯩꯕ ꯃꯃꯜꯒꯤ ꯅꯤꯌꯝ ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯒꯤ ꯃꯊꯛꯇ ꯀꯛꯄ ꯇꯦꯛꯁ꯫"
         "",
    blurb="ꯌꯣꯟꯈꯤꯕ ꯁꯦꯌꯔꯁꯤꯡꯒꯤ ꯒꯦꯟ ꯅꯠꯇ꯭ꯔꯒ ꯃꯡꯕ, ꯁꯣꯔꯠ-ꯇꯔꯝ ꯅꯠꯇ꯭ꯔꯒ ꯂꯣꯡ-ꯇꯔꯝ, ₹1.25 ꯂꯥꯈꯀꯤ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ꯫",
    h1="ꯁꯦꯌꯔ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ (capital gains) ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯅꯍꯥꯛꯅ ꯌꯣꯟꯈꯤꯕ ꯁꯦꯌꯔꯁꯤꯡ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯀꯔꯝꯕ ꯃꯇꯝꯗ ꯂꯩꯈꯤꯕ ꯑꯃꯁꯨꯡ ꯌꯣꯟꯈꯤꯕ, ꯀꯌꯥ, ꯑꯃꯁꯨꯡ ꯃꯃꯜ ꯑꯅꯤ꯫ ꯅꯍꯥꯛꯅ ꯌꯣꯟꯕ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯒꯦꯟ ꯅꯠꯇ꯭ꯔꯒ ꯃꯡꯕ, ꯃꯗꯨ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯅꯠꯇ꯭ꯔꯒ ꯂꯣꯡ-ꯇꯔꯝ, ꯃꯗꯨꯒꯤ ꯀꯌꯥ ꯁꯔꯨꯛ ꯇꯦꯛꯁ ꯂꯩꯇꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯒꯤ ꯃꯊꯛꯇ ꯃꯗꯨꯒꯤ ꯇꯦꯛꯁ ꯀꯌꯥ ꯀꯛꯄꯒꯦ ꯐꯉꯅꯤ꯫"
         "",
    small="ꯁꯦꯌꯔꯁꯤꯡ ꯏꯟꯗꯤꯌꯥꯒꯤ ꯑꯦꯛꯁꯦꯟꯖꯗ STT ꯄꯤꯗꯨꯅ ꯌꯣꯟꯈꯤ, ꯅꯍꯥꯛꯅ ꯃꯗꯨꯁꯤꯡ ꯏꯟꯚꯦꯁꯇꯔ ꯑꯣꯏꯅ ꯊꯝꯃꯤ, ꯇ꯭ꯔꯦꯗꯔ ꯑꯣꯏꯅ ꯅꯠꯇꯦ, ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ ꯌꯣꯟꯕ ꯄꯨꯝꯅꯃꯛ ꯇꯦꯛꯁ ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯅꯨꯡꯗꯅꯤ ꯍꯥꯏꯅ ꯂꯧꯔꯤ꯫ ꯔꯦꯠꯁꯤꯡ 23 ꯖꯨꯂꯥꯏ 2024ꯗꯒꯤ ꯌꯣꯟꯕꯒꯤꯗꯃꯛꯅꯤ꯫ "
          "" + SHORT,
    secs=[("ꯁꯦꯌꯔꯁꯤꯡꯗ ꯇꯦꯛꯁ ꯀꯔꯝꯅ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤꯅꯣ", [
        "ꯒꯦꯟ: ꯌꯣꯟꯕ ꯁꯦꯜ, ꯀꯛꯊꯣꯛꯄ ꯌꯣꯟꯕꯒꯤ ꯕ꯭ꯔꯣꯀꯔꯦꯖ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯆꯥꯔꯖ, ꯀꯛꯊꯣꯛꯄ ꯁꯦꯌꯔꯁꯤꯡꯒꯤ ꯂꯩꯕ ꯃꯃꯜ (ꯂꯩꯕꯒꯤ ꯆꯥꯔꯖ ꯌꯥꯎꯅ). STT ꯀꯛꯊꯣꯛꯇꯦ꯫",
        "ꯊꯥ ꯀꯌꯥ ꯊꯝꯈꯤꯕꯒꯦ: ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ (listed) ꯁꯦꯌꯔ ꯊꯥ 12ꯗꯒꯤ ꯍꯦꯟꯅ ꯊꯝꯂꯕꯗꯤ ꯂꯣꯡ-ꯇꯔꯝ, ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ (unlisted) ꯁꯦꯌꯔ ꯊꯥ 24ꯗꯒꯤ ꯍꯦꯟꯅ꯫ ꯃꯇꯝꯒꯤ ꯑꯀꯣꯟꯕ ꯅꯨꯃꯤꯠꯇ ꯌꯣꯟꯕꯗꯤ ꯍꯧꯖꯤꯛꯁꯨ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯑꯣꯏꯔꯦ꯫"
        "",
        "2018ꯒꯤ ꯅꯤꯌꯝ: 1 ꯐꯦꯕꯔꯨꯋꯔꯤ 2018ꯒꯤ ꯃꯃꯡꯗ ꯂꯩꯈꯤꯕ ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔꯁꯤꯡꯒꯤ ꯂꯩꯕ ꯃꯃꯜ ꯑꯗꯨ, ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕ ꯃꯃꯜ ꯑꯃꯁꯨꯡ (31 ꯖꯅꯋꯔꯤ 2018ꯒꯤ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯌꯣꯟꯕ ꯃꯃꯜ, ꯃꯗꯨꯁꯤꯡꯒꯤ ꯃꯔꯛꯇ ꯍꯟꯊꯕ), ꯃꯁꯤ ꯑꯅꯤꯒꯤ ꯃꯔꯛꯇ ꯍꯦꯟꯕ ꯑꯗꯨ ꯑꯣꯏꯅ ꯂꯧꯔꯤ꯫"
        "",
        "ꯃꯡꯕ ꯁꯦꯠ-ꯑꯣꯐ: ꯁꯣꯔꯠ-ꯇꯔꯝ ꯃꯡꯕ ꯀꯔꯤ ꯒꯦꯟꯗ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯏ, ꯂꯣꯡ-ꯇꯔꯝ ꯃꯡꯕ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟꯗ ꯈꯛ꯫ ꯂꯦꯝꯂꯤꯕ ꯃꯡꯕ ꯔꯤꯇꯔꯟ ꯃꯇꯝꯗ ꯐꯥꯏꯜ ꯇꯧꯈꯔꯕꯗꯤ ꯆꯍꯤ 8 ꯃꯃꯡꯗ ꯆꯠꯂꯤ꯫",
        "₹1.25 ꯂꯥꯈꯀꯤ ꯑꯦꯛꯁꯦꯝꯁꯟ: ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗꯀꯤ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟꯀꯤ ꯑꯍꯟꯕ ₹1,25,000 ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫ ꯃꯁꯤ ꯆꯍꯤ ꯑꯄꯨꯝꯕꯒꯤ ꯌꯣꯟꯕ ꯑꯃꯁꯨꯡ ꯐꯟꯗ ꯄꯨꯝꯅꯃꯛꯀꯤꯗꯃꯛ ꯉꯝꯈꯩ ꯑꯃꯇꯅꯤ꯫",
        "ꯇꯦꯛꯁ: ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔꯒꯤ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ 20%, ꯂꯣꯡ-ꯇꯔꯝ 12.5%. ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ ꯁꯦꯌꯔꯒꯤ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯝꯗ ꯍꯥꯞꯆꯤꯟꯗꯨꯅ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ꯫ "
        "ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ ꯁꯔꯆꯥꯔꯖ, ꯒꯦꯟ ꯑꯁꯤꯁꯤꯡꯗ 15% ꯐꯥꯎꯕ ꯈꯛ, ꯑꯃꯁꯨꯡ 4% ꯁꯦꯁ꯫"]),
          ("ꯈꯡꯖꯤꯟꯕꯤꯌꯨ", [
        "₹1.25 ꯂꯥꯈ, 2018ꯒꯤ ꯅꯤꯌꯝ ꯑꯃꯁꯨꯡ ꯁꯔꯆꯥꯔꯖꯀꯤ 15%ꯒꯤ ꯉꯝꯈꯩ ꯑꯔꯤꯕ ꯑꯃꯁꯨꯡ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯃꯅꯕ ꯑꯣꯏꯔꯦ꯫ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ 87Aꯒꯤ ꯔꯤꯕꯦꯠꯅ ꯒꯦꯟ ꯑꯁꯤꯁꯤꯡꯒꯤ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯟꯗꯦ꯫"
        "",
        "ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯃꯒꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯉꯝꯈꯩꯗꯒꯤ ꯍꯟꯊꯕꯗꯤ, ꯂꯦꯝꯂꯤꯕ ꯁꯔꯨꯛ ꯑꯗꯨ ꯑꯍꯟꯕꯗ ꯒꯦꯟꯗꯒꯤ ꯀꯛꯊꯣꯛꯂꯤ꯫",
        "ꯗꯤꯃꯥꯠ ꯑꯀꯥꯎꯟꯠꯀꯤ ꯁꯦꯌꯔꯁꯤꯡ ꯂꯩꯈꯤꯕ ꯃꯇꯧ ꯑꯗꯨꯃꯛꯇ ꯌꯣꯟꯈꯤ ꯍꯥꯏꯅ ꯂꯧꯔꯤ (ꯑꯍꯟꯕ ꯂꯛꯄ, ꯑꯍꯟꯕ ꯆꯠꯄ). ꯅꯨꯃꯤꯠ ꯀꯌꯥꯗ ꯂꯩꯈꯤꯔꯕꯗꯤ ꯂꯣꯠ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯂꯥꯏꯟ ꯇꯣꯉꯥꯟꯅ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
        "ꯃꯃꯡꯀꯤ ꯃꯄꯨꯗꯒꯤ ꯐꯡꯕ ꯅꯠꯇ꯭ꯔꯒ ꯈꯨꯗꯣꯜ ꯑꯣꯏꯅ ꯐꯡꯕ ꯁꯦꯌꯔ: ꯃꯃꯡꯀꯤ ꯃꯄꯨꯒꯤ ꯂꯩꯕ ꯃꯃꯜ ꯑꯃꯁꯨꯡ ꯃꯈꯣꯏꯅ ꯊꯝꯈꯤꯕ ꯃꯇꯝ ꯅꯍꯥꯛꯀꯤ ꯑꯣꯏꯅ ꯂꯧꯔꯤ꯫",
        "ꯏꯟꯇ꯭ꯔꯥꯗꯦ ꯑꯃꯁꯨꯡ F&Oꯒꯤ ꯗꯤꯜꯁꯤꯡ ꯕꯤꯖꯤꯅꯦꯁ ꯏꯟꯀꯝ ꯑꯣꯏꯔꯦ, ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ ꯅꯠꯇꯦ꯫ 2026-27ꯗꯒꯤ ꯀꯝꯄꯅꯤꯒꯤ ꯕꯥꯏꯕꯌꯥꯛ (buyback)ꯁꯨ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟꯅꯤ: ꯃꯗꯨ ꯕꯥꯏꯕꯌꯥꯛꯀꯤ ꯃꯃꯜꯗ ꯌꯣꯟꯕꯒꯨꯝꯅ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫"])])

W = {
    "Jan": "ꯖꯅꯋꯔꯤ", "Feb": "ꯐꯦꯕꯔꯨꯋꯔꯤ", "Mar": "ꯃꯥꯔꯆ", "Apr": "ꯑꯦꯞꯔꯤꯜ", "Jun": "ꯖꯨꯟ", "Jul": "ꯖꯨꯂꯥꯏ", "Aug": "ꯑꯒꯁꯠ",
    "Sep": "ꯁꯦꯞꯇꯦꯝꯕꯔ", "Oct": "ꯑꯣꯛꯇꯣꯕꯔ", "Nov": "ꯅꯣꯚꯦꯝꯕꯔ", "Dec": "ꯗꯤꯁꯦꯝꯕꯔ",
    "the purchase date": "ꯂꯩꯈꯤꯕ ꯇꯔꯤꯛ", "the sale date": "ꯌꯣꯟꯈꯤꯕ ꯇꯔꯤꯛ", "the quantity": "ꯃꯁꯤꯡ",
    "the buy price": "ꯂꯩꯈꯤꯕ ꯃꯃꯜ", "the sell price": "ꯌꯣꯟꯈꯤꯕ ꯃꯃꯜ",
    "long-term, 12.5% over ₹1.25 lakh": "ꯂꯣꯡ-ꯇꯔꯝ, ₹1.25 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯕꯗ 12.5%", "short-term, 20%": "ꯁꯣꯔꯠ-ꯇꯔꯝ, 20%",
    "long-term, 12.5%": "ꯂꯣꯡ-ꯇꯔꯝ, 12.5%", "short-term, slab rate": "ꯁꯣꯔꯠ-ꯇꯔꯝ, ꯁ꯭ꯂꯥꯕ ꯔꯦꯠ",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "ꯁꯦꯌꯔꯁꯤꯡ ꯀꯔꯝꯅ ꯐꯡꯈꯤꯕꯒꯦ",
    "Did you buy the shares you sold, or inherit them?": "ꯅꯍꯥꯛꯅ ꯌꯣꯟꯈꯤꯕ ꯁꯦꯌꯔꯁꯤꯡ ꯅꯍꯥꯛꯅ ꯂꯩꯈꯤꯕꯔ, ꯅꯠꯇ꯭ꯔꯒ ꯃꯃꯡꯀꯤ ꯃꯄꯨꯗꯒꯤ ꯐꯡꯈꯤꯕꯔ?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>ꯂꯩꯈꯤꯕ</b>: ꯅꯍꯥꯛ ꯃꯁꯥꯒꯤ ꯂꯩꯈꯤꯕ ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯃꯃꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ <b>ꯃꯃꯡꯀꯤ ꯃꯄꯨꯗꯒꯤ, ꯈꯨꯗꯣꯜ ꯅꯠꯇ꯭ꯔꯒ ꯋꯤꯜꯒꯤ ꯃꯍꯨꯠꯇ ꯐꯡꯈꯤꯕ</b>: ꯃꯃꯡꯀꯤ ꯃꯄꯨꯒꯤ ꯂꯩꯈꯤꯕ ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯂꯩꯕ ꯃꯃꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯃꯔꯝꯗꯤ ꯃꯈꯣꯏꯅ ꯊꯝꯈꯤꯕ ꯃꯇꯝ ꯑꯃꯁꯨꯡ ꯂꯩꯕ ꯃꯃꯜ ꯅꯍꯥꯛꯀꯤ ꯑꯣꯏꯅ ꯂꯧꯔꯤ꯫"
        "",
    "Bought them": "ꯂꯩꯈꯤꯕ", "Inherited, or got by gift or will": "ꯃꯃꯡꯀꯤ ꯃꯄꯨꯗꯒꯤ, ꯈꯨꯗꯣꯜ ꯅꯠꯇ꯭ꯔꯒ ꯋꯤꯜꯒꯤ ꯃꯍꯨꯠꯇ ꯐꯡꯈꯤꯕ",
    "Your sales": "ꯅꯍꯥꯛꯀꯤ ꯌꯣꯟꯕ", "Sale": "ꯌꯣꯟꯕ",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "ꯅꯍꯥꯛꯅ ꯌꯣꯟꯈꯤꯕ ꯂꯩꯕ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯂꯥꯏꯟ ꯑꯃ꯫ ꯇꯣꯉꯥꯟꯕ ꯅꯨꯃꯤꯠꯇ ꯂꯩꯈꯤꯕ ꯁꯦꯌꯔ ꯌꯣꯟꯈꯤꯕꯔ? ꯅꯨꯃꯤꯠ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯂꯥꯏꯟ ꯑꯃ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Share name": "ꯁꯦꯌꯔꯒꯤ ꯃꯤꯡ", "Optional, to tell the sales apart": "ꯄꯝꯂꯕꯗꯤ ꯈꯛ, ꯌꯣꯟꯕꯁꯤꯡ ꯈꯡꯅꯕ",
    "Kind of share": "ꯁꯦꯌꯔꯒꯤ ꯃꯈꯜ", "Listed share, bought and sold on an exchange": "ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ (listed) ꯁꯦꯌꯔ, ꯑꯦꯛꯁꯦꯟꯖꯗ ꯂꯩꯈꯤꯕ ꯑꯃꯁꯨꯡ ꯌꯣꯟꯈꯤꯕ",
    "Listed share, STT not paid when you bought it": "ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ, ꯂꯩꯈꯤꯕ ꯃꯇꯝꯗ STT ꯄꯤꯈꯤꯗꯕ", "Unlisted share": "ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ (unlisted) ꯁꯦꯌꯔ",
    "Bought on": "ꯂꯩꯈꯤꯕ ꯇꯔꯤꯛ", "Sold on": "ꯌꯣꯟꯈꯤꯕ ꯇꯔꯤꯛ", "Quantity": "ꯃꯁꯤꯡ", "Number of shares sold": "ꯌꯣꯟꯈꯤꯕ ꯁꯦꯌꯔꯒꯤ ꯃꯁꯤꯡ",
    "Buy price a share": "ꯁꯦꯌꯔ ꯑꯃꯒꯤ ꯂꯩꯕ ꯃꯃꯜ", "₹, without charges. 0 for bonus shares.": "₹, ꯆꯥꯔꯖ ꯌꯥꯎꯗꯅ꯫ ꯕꯣꯅꯁ ꯁꯦꯌꯔꯒꯤꯗꯃꯛ 0.",
    "Sell price a share": "ꯁꯦꯌꯔ ꯑꯃꯒꯤ ꯌꯣꯟꯕ ꯃꯃꯜ", "₹, without charges": "₹, ꯆꯥꯔꯖ ꯌꯥꯎꯗꯅ",
    "Charges and the 2018 price": "ꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ 2018ꯒꯤ ꯃꯃꯜ",
    "Charges when buying": "ꯂꯩꯕ ꯃꯇꯝꯒꯤ ꯆꯥꯔꯖ", "Brokerage, stamp duty, GST on them. Leave out STT.": "ꯕ꯭ꯔꯣꯀꯔꯦꯖ, ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ, ꯃꯗꯨꯒꯤ GST. STT ꯍꯥꯞꯆꯤꯉꯅꯨ꯫",
    "Charges when selling": "ꯌꯣꯟꯕ ꯃꯇꯝꯒꯤ ꯆꯥꯔꯖ", "Brokerage, DP charges, GST on them. Leave out STT.": "ꯕ꯭ꯔꯣꯀꯔꯦꯖ, DP ꯆꯥꯔꯖ, ꯃꯗꯨꯒꯤ GST. STT ꯍꯥꯞꯆꯤꯉꯅꯨ꯫",
    "Price on 31 January 2018 a share": "31 ꯖꯅꯋꯔꯤ 2018ꯗ ꯁꯦꯌꯔ ꯑꯃꯒꯤ ꯃꯃꯜ",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "1 ꯐꯦꯕꯔꯨꯋꯔꯤ 2018ꯒꯤ ꯃꯃꯡꯗ ꯂꯩꯈꯤꯕ ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔꯒꯤꯗꯃꯛ ꯈꯛ: ꯅꯨꯃꯤꯠ ꯑꯗꯨꯗ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯋꯥꯡꯕ ꯃꯃꯜ",
    "Add another sale": "ꯑꯇꯣꯞꯄ ꯌꯣꯟꯕ ꯑꯃ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ",
    "Your income": "ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯝ", "Your other taxable income this year": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯇꯦꯛꯁ ꯂꯩꯕ ꯏꯟꯀꯝ",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "ꯁꯦꯂꯥꯔꯤ, ꯏꯟꯇꯔꯦꯁꯠ, ꯚꯥꯔꯥ ꯑꯃꯁꯨꯡ ꯑꯗꯨꯒꯨꯝꯕꯁꯤꯡ ꯗꯤꯗꯦꯛꯁꯟꯒꯤ ꯃꯇꯨꯡꯗ, ꯒꯦꯟ ꯑꯁꯤꯁꯤꯡ ꯌꯥꯎꯗꯅ꯫ ꯂꯩꯇꯕꯗꯤ 0.",
    "Tax regime": "ꯇꯦꯛꯁ ꯔꯦꯖꯤꯝ",     "Where you live for tax": "ꯇꯦꯛꯁꯒꯤꯗꯃꯛ ꯅꯍꯥꯛ ꯂꯩꯕ ꯃꯐꯝ",
    "The rest of your year": "ꯅꯍꯥꯛꯀꯤ ꯆꯍꯤꯒꯤ ꯂꯦꯝꯂꯤꯕ ꯁꯔꯨꯛ",
    "Other long-term gains on listed shares and equity funds this year": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗꯀꯤ ꯑꯇꯣꯞꯄ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "ꯑꯇꯣꯞꯄ ꯃꯐꯝꯗ ꯌꯣꯟꯈꯤꯕ꯫ ₹1.25 ꯂꯥꯈꯀꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯉꯝꯈꯩ ꯃꯁꯤ ꯄꯨꯝꯅꯃꯛꯇ ꯌꯦꯟꯈꯠꯂꯤ꯫",
    "Other short-term gains on listed shares and equity funds this year": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗꯀꯤ ꯑꯇꯣꯞꯄ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ",
    "Taxed at 20%": "20%ꯗ ꯇꯦꯛꯁ ꯀꯛꯂꯤ",
    "Long-term capital losses brought forward": "ꯃꯃꯡꯗꯒꯤ ꯄꯨꯔꯛꯂꯕ ꯂꯣꯡ-ꯇꯔꯝ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯃꯡꯕ",
    "From returns for the last 8 years, filed on time": "ꯃꯃꯡꯀꯤ ꯆꯍꯤ 8ꯒꯤ ꯃꯇꯝꯗ ꯐꯥꯏꯜ ꯇꯧꯈꯔꯕ ꯔꯤꯇꯔꯟꯁꯤꯡꯗꯒꯤ",
    "Short-term capital losses brought forward": "ꯃꯃꯡꯗꯒꯤ ꯄꯨꯔꯛꯂꯕ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯃꯡꯕ",
    "Can meet any capital gain": "ꯀꯔꯤ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟꯗꯁꯨ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯏ",
    "Previous owner’s purchase date": "ꯃꯃꯡꯀꯤ ꯃꯄꯨꯒꯤ ꯂꯩꯈꯤꯕ ꯇꯔꯤꯛ", "Previous owner’s cost a share": "ꯃꯃꯡꯀꯤ ꯃꯄꯨꯒꯤ ꯁꯦꯌꯔ ꯑꯃꯒꯤ ꯂꯩꯕ ꯃꯃꯜ",
    "Previous owner’s charges when buying": "ꯃꯃꯡꯀꯤ ꯃꯄꯨꯒꯤ ꯂꯩꯕ ꯃꯇꯝꯒꯤ ꯆꯥꯔꯖ",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "ꯒꯦꯟ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ ꯌꯦꯡꯅꯕ ꯌꯣꯟꯕ ꯑꯃ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "ꯌꯣꯟꯕ ꯑꯃ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯂꯩꯈꯤꯕ ꯑꯃꯁꯨꯡ ꯌꯣꯟꯈꯤꯕ ꯇꯔꯤꯛ, ꯃꯁꯤꯡ ꯑꯃꯁꯨꯡ ꯃꯃꯜ ꯑꯅꯤ꯫",
    "No tax": "ꯇꯦꯛꯁ ꯂꯩꯇꯦ", "<em>No tax</em> on these sales": "ꯌꯣꯟꯕ ꯑꯁꯤꯁꯤꯡꯗ <em>ꯇꯦꯛꯁ ꯂꯩꯇꯦ</em>",
    "Losses cancel the gains.": "ꯃꯡꯕꯅ ꯒꯦꯟ ꯆꯥꯅꯍꯜꯂꯦ꯫",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "ꯒꯦꯟ ꯑꯁꯤꯁꯤꯡ ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗꯀꯤ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ ꯑꯣꯏꯔꯦ, ꯆꯍꯤ ꯑꯃꯒꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ₹1.25 ꯂꯥꯈꯀꯤ ꯃꯅꯨꯡꯗ꯫",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯍꯟꯊꯗꯨꯅ ꯁꯤꯖꯤꯟꯅꯗꯔꯤꯕ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯅꯠꯇ꯭ꯔꯒ ꯔꯤꯕꯦꯠꯅ ꯇꯦꯛꯁ ꯃꯄꯨꯡ ꯐꯥꯎꯔꯤ꯫",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗꯇ ꯅꯍꯥꯛꯀꯤ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ ₹1.25 ꯂꯥꯈꯀꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯉꯝꯈꯩꯒꯤ ꯃꯅꯨꯡꯗ ꯂꯩ꯫",
    "Held": "ꯊꯝꯈꯤꯕ", "Taxed as": "ꯇꯦꯛꯁ ꯀꯔꯝꯅ", "Cost": "ꯂꯩꯕ ꯃꯃꯜ", "Sale value less charges": "ꯌꯣꯟꯕ ꯁꯦꯜꯗꯒꯤ ꯆꯥꯔꯖ ꯀꯛꯊꯣꯛꯄ", "Gain or loss": "ꯒꯦꯟ ꯅꯠꯇ꯭ꯔꯒ ꯃꯡꯕ",
    "Short-term, listed shares (20%)": "ꯁꯣꯔꯠ-ꯇꯔꯝ, ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ (20%)", "Short-term, unlisted shares (your slab rate)": "ꯁꯣꯔꯠ-ꯇꯔꯝ, ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ ꯁꯦꯌꯔ (ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠ)",
    "Long-term, listed shares": "ꯂꯣꯡ-ꯇꯔꯝ, ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ", "Long-term, unlisted shares (12.5%)": "ꯂꯣꯡ-ꯇꯔꯝ, ꯂꯤꯁꯠ ꯇꯧꯗꯔꯕ ꯁꯦꯌꯔ (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "ꯂꯣꯡ-ꯇꯔꯝ, ₹1.25 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯕꯗ 12.5%", "Short-term, 20%": "ꯁꯣꯔꯠ-ꯇꯔꯝ, 20%",
    "Long-term, 12.5%": "ꯂꯣꯡ-ꯇꯔꯝ, 12.5%", "Short-term, slab rate": "ꯁꯣꯔꯠ-ꯇꯔꯝ, ꯁ꯭ꯂꯥꯕ ꯔꯦꯠ",
    "Of which tax-free, up to ₹1.25 lakh a year": "ꯃꯗꯨꯗꯒꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯕ, ꯆꯍꯤ ꯑꯃꯗ ₹1.25 ꯂꯥꯈ ꯐꯥꯎꯕ",
    "Your tax with these gains": "ꯒꯦꯟ ꯑꯁꯤꯁꯤꯡ ꯌꯥꯎꯕ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ", "Your tax without them": "ꯃꯁꯤꯁꯤꯡ ꯌꯥꯎꯗꯕ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ", "Extra tax": "ꯍꯦꯟꯕ ꯇꯦꯛꯁ",
    "Next steps:": "ꯃꯇꯨꯡꯗ ꯀꯔꯤ ꯇꯧꯒꯦ:", "Gains can mean advance tax": "ꯒꯦꯟꯗ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯀꯛꯄ ꯌꯥꯏ",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "ITR ꯐꯣꯝ ꯀꯔꯝꯕ? (ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ, ꯅꯠꯇ꯭ꯔꯒ ₹1.25 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯕ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ ꯂꯩꯔꯕꯗꯤ ꯃꯌꯥꯝꯅ ITR-2)",
    "Got a broker statement?": "ꯕ꯭ꯔꯣꯀꯔꯒꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯂꯩꯕꯔ?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "ꯃꯃꯡꯀꯤ ꯃꯄꯨꯗꯒꯤ ꯐꯡꯕ ꯅꯠꯇ꯭ꯔꯒ ꯈꯨꯗꯣꯜ꯫", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“ꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ 2018ꯒꯤ ꯃꯃꯜ”ꯒꯤ ꯃꯈꯗ 31 ꯖꯅꯋꯔꯤ 2018ꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯋꯥꯡꯕ ꯃꯃꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ; ꯅꯍꯥꯛꯀꯤ ꯂꯩꯕ ꯃꯃꯜ ꯍꯦꯟꯕ ꯌꯥꯏ, ꯃꯁꯤꯅ ꯒꯦꯟ ꯍꯟꯊꯍꯜꯂꯤ꯫",
    "Other gains you entered": "ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕ ꯑꯇꯣꯞꯄ ꯒꯦꯟꯁꯤꯡ", "Losses set off": "ꯃꯡꯕ ꯁꯦꯠ-ꯑꯣꯐ",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "ꯁꯣꯔꯠ-ꯇꯔꯝ ꯃꯡꯕ ꯀꯔꯤ ꯒꯦꯟꯗ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯏ, ꯂꯣꯡ-ꯇꯔꯝ ꯃꯡꯕ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟꯗ ꯈꯛ꯫ ꯄꯨꯔꯛꯂꯕ ꯃꯡꯕꯁꯤꯡꯁꯨ ꯃꯇꯧ ꯑꯁꯤꯃꯛꯇ ꯆꯠꯂꯤ꯫",
    "Tax-free long-term gains on listed shares and equity funds": "ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔ ꯑꯃꯁꯨꯡ ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗꯀꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ",
    "Tax on your income and these gains": "ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯝ ꯑꯃꯁꯨꯡ ꯒꯦꯟ ꯑꯁꯤꯁꯤꯡꯒꯤ ꯇꯦꯛꯁ",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "ꯁ꯭ꯂꯥꯕ, ꯁ꯭ꯄꯦꯁꯜ ꯔꯦꯠ, ꯔꯤꯕꯦꯠ, ꯁꯔꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ ꯁꯦꯁ, ꯁ꯭ꯂꯥꯕ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔꯅ ꯁꯤꯖꯤꯟꯅꯕ ꯍꯤꯁꯥꯕ ꯃꯇꯧ ꯑꯗꯨꯃꯛꯇ",
    "Less tax without them": "ꯀꯛꯊꯣꯛꯄ: ꯃꯁꯤꯁꯤꯡ ꯌꯥꯎꯗꯕ ꯇꯦꯛꯁ", "Your other income, and any other gains you entered": "ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ, ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕ ꯑꯇꯣꯞꯄ ꯒꯦꯟ",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (ꯁꯤꯛꯌꯨꯔꯤꯇꯤꯖ ꯇ꯭ꯔꯥꯟꯁꯥꯛꯁꯟ ꯇꯦꯛꯁ) ꯒꯦꯟꯗꯒꯤ ꯀꯛꯊꯣꯛꯇꯦ꯫ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟꯗ ꯌꯣꯟꯕ ꯃꯇꯝꯗ STT ꯄꯤꯒꯗꯕꯅꯤ; ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔꯒꯤ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟꯗ ꯂꯩꯕ ꯃꯇꯝꯗꯁꯨ ꯄꯤꯒꯗꯕꯅꯤ, ꯁꯔꯀꯥꯔꯅ ꯅꯣꯇꯤꯐꯥꯏ ꯇꯧꯈꯔꯕ ꯑꯦꯛꯁꯦꯞꯁꯟꯁꯤꯡ ꯅꯠꯇꯅ꯫ ꯔꯦꯠꯁꯤꯡ 23 ꯖꯨꯂꯥꯏ 2024ꯗꯒꯤ ꯌꯣꯟꯕꯒꯤꯗꯃꯛꯅꯤ꯫"
        "",
    "Bought": "ꯂꯩꯈꯤꯕ", "Sold": "ꯌꯣꯟꯈꯤꯕ",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "ꯌꯣꯟꯕ $1"),
    (r"^Trade (\d+)$", "ꯗꯤꯜ $1"),
    (r"^Table: (.+) \(scrollable\)$", "ꯇꯦꯕꯜ: $1 (ꯁꯀ꯭ꯔꯣꯜ ꯇꯧꯕꯤꯌꯨ)"),
    (r"^1 month$", "ꯊꯥ 1"),
    (r"^(\d+) months?$", "ꯊꯥ $1"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 ꯑꯃꯁꯨꯡ $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 ꯑꯃꯁꯨꯡ $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "ꯌꯣꯟꯕ $1 ꯍꯧꯖꯤꯛ ꯂꯧꯍꯟꯗ꯭ꯔꯤ: $2 ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫"),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "ꯌꯣꯟꯕ $1: ꯌꯣꯟꯈꯤꯕ ꯇꯔꯤꯛ ꯂꯩꯈꯤꯕ ꯇꯔꯤꯛꯀꯤ ꯃꯃꯡꯗ ꯂꯩ꯫ ꯇꯔꯤꯛ ꯑꯅꯤ ꯑꯁꯤ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫"),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "ꯌꯣꯟꯕ $1 ꯑꯗꯨ ꯉꯁꯤꯒꯤ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ ꯔꯦꯠ ꯍꯧꯔꯛꯈꯤꯕ 23 ꯖꯨꯂꯥꯏ 2024ꯒꯤ ꯃꯃꯡꯗꯒꯤꯅꯤ꯫ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯑꯁꯤ ꯇꯔꯤꯛ ꯑꯗꯨ ꯅꯠꯇ꯭ꯔꯒ ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗꯒꯤ ꯌꯣꯟꯕꯒꯤꯗꯃꯛꯅꯤ꯫"),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "ꯅꯍꯥꯛꯀꯤ ꯌꯣꯟꯕ ꯇꯣꯉꯥꯟꯕ ꯇꯦꯛꯁ ꯆꯍꯤꯁꯤꯡ ($1)ꯗ ꯂꯩ꯫ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯃꯁꯥꯒꯤ ₹1.25 ꯂꯥꯈꯀꯤ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯑꯃꯁꯨꯡ ꯁ꯭ꯂꯥꯕ ꯂꯩ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯑꯃꯨꯛ ꯑꯃꯗ ꯆꯍꯤ ꯑꯃꯒꯤ ꯌꯣꯟꯕ ꯈꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫"),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "ꯌꯣꯟꯕ ꯑꯁꯤꯁꯤꯡꯒꯤ ꯇꯦꯛꯁ: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em>ꯒꯤ ꯃꯡꯕ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯇꯦꯛꯁ ꯂꯩꯇꯦ"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "ꯃꯁꯤ ꯅꯍꯥꯛꯅ ꯐꯡꯈꯤꯕ ꯒꯦꯟ $2ꯒꯤ $1 ꯑꯣꯏꯔꯦ꯫"),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "ꯅꯍꯥꯛꯅ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕꯗꯤ $1ꯒꯤ ꯃꯡꯕ ꯆꯍꯤ 8 ꯃꯃꯡꯗ ꯆꯠꯂꯤ꯫"),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "ꯌꯣꯟꯕ ꯑꯁꯤ ꯇꯦꯛꯁ ꯆꯍꯤ $1ꯒꯤ ꯃꯇꯨꯡꯗꯒꯤꯅꯤ; ꯃꯁꯤꯡꯁꯤꯡ $2ꯒꯤ ꯁ꯭ꯂꯥꯕꯇꯒꯤꯅꯤ꯫"),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>ꯌꯣꯟꯕ $1 ꯑꯗꯨ 1 ꯐꯦꯕꯔꯨꯋꯔꯤ 2018ꯒꯤ ꯃꯃꯡꯗ ꯂꯩꯈꯤꯕꯅꯤ꯫</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "ꯌꯣꯟꯕ $1 ꯑꯗꯨ 1 ꯐꯦꯕꯔꯨꯋꯔꯤ 2018ꯒꯤ ꯃꯃꯡꯗ ꯂꯩꯈꯤꯕꯅꯤ꯫"),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>ꯌꯣꯟꯕ $1:</b> $2"),
    (r"^Sale (\d+):$", "ꯌꯣꯟꯕ $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 ꯖꯅꯋꯔꯤ 2018ꯒꯤ ꯃꯃꯜꯒꯤ ꯃꯔꯝꯅ ꯂꯩꯕ ꯃꯃꯜ $1ꯗꯒꯤ $2 ꯐꯥꯎꯕ ꯍꯦꯟꯂꯦ꯫"),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>ꯌꯣꯟꯕ $1 ꯂꯣꯡ-ꯇꯔꯝ ꯑꯣꯏꯅꯕ ꯅꯨꯃꯤꯠ $2 ꯍꯟꯊꯔꯤ꯫</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "ꯌꯣꯟꯕ $1 ꯂꯣꯡ-ꯇꯔꯝ ꯑꯣꯏꯅꯕ ꯅꯨꯃꯤꯠ $2 ꯍꯟꯊꯔꯤ꯫"),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 ꯅꯠꯇ꯭ꯔꯒ ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ ꯌꯣꯟꯕꯗꯤ, ꯒꯦꯟꯗ 20%ꯒꯤ ꯃꯍꯨꯠꯇ 12.5% ꯇꯦꯛꯁ ꯀꯛꯀꯗꯕꯅꯤ꯫"),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; ꯂꯩꯕ ꯃꯃꯜ $2. ꯊꯝꯈꯤꯕ $3: $4."),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 ꯌꯣꯟꯕ$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 ꯆꯥꯔꯖ = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", ꯀꯛꯊꯣꯛꯄ $1 ꯆꯥꯔꯖ"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 ꯖꯅꯋꯔꯤ 2018ꯒꯤꯗꯃꯛ $1 ꯐꯥꯎꯕ ꯍꯦꯡꯍꯟꯕ"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "ꯂꯣꯡ-ꯇꯔꯝ $1, ꯁꯣꯔꯠ-ꯇꯔꯝ $2. ꯃꯁꯤꯁꯤꯡ ꯉꯝꯈꯩ ꯑꯗꯨꯃꯛꯇ ꯂꯧꯔꯤ꯫"),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "ꯆꯍꯤꯒꯤ ꯑꯍꯟꯕ $1 (Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 198; ꯃꯃꯡꯗ 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1ꯗ ꯑꯩꯒꯤ ꯁꯦꯌꯔ ꯌꯣꯟꯕꯒꯤ ꯇꯦꯛꯁ: $3ꯒꯤ ꯒꯦꯟꯗ $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "ꯂꯤꯁ꯭ꯇꯦꯗ ꯑꯣꯏꯅ ꯂꯧꯕ",
    "Regime and residence":
        "ꯔꯦꯖꯤꯝ ꯑꯃꯁꯨꯡ ꯔꯦꯁꯤꯗꯦꯟꯁ",
    "New, resident":
        "ꯑꯅꯧꯕ, ꯔꯦꯁꯤꯗꯦꯟꯠ",
    "Inherited, a gift?":
        "ꯂꯟ ꯁꯦꯡꯗꯣꯛꯅ ꯐꯡꯕ, ꯅꯠꯇ꯭ꯔꯒ ꯈꯨꯗꯣꯜ?",
})
