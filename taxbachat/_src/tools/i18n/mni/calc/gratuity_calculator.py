"""Manipuri page hi/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "ꯅꯍꯥꯛꯀꯤ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯅ TDS ꯑꯇꯣꯞꯄ ꯃꯇꯧꯗ ꯀꯛꯄ ꯌꯥꯏ꯫"

PAGE = dict(
    name="ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    title=f"ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯃꯤꯇꯩꯂꯣꯟꯗ, {Y} | {C.SITE_NAME}",
    desc="ꯊꯕꯛ ꯍꯧꯔꯛꯈꯤꯕ ꯇꯔꯤꯛ, ꯑꯀꯣꯟꯕ ꯊꯕꯛ ꯇꯧꯕ ꯅꯨꯃꯤꯠ ꯑꯃꯁꯨꯡ ꯁꯦꯂꯥꯔꯤ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯅꯍꯥꯛꯀꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯀꯌꯥ ꯑꯣꯏꯕꯒꯦ, ꯃꯗꯨꯗꯒꯤ ꯀꯌꯥ ꯇꯦꯛꯁ ꯂꯩꯇꯕꯒꯦ ꯑꯃꯁꯨꯡ ꯂꯦꯝꯂꯤꯕ ꯑꯗꯨꯒꯤ ꯇꯦꯛꯁ ꯀꯌꯥ ꯑꯣꯏꯒꯅꯤ꯫",
    blurb="ꯊꯕꯛ ꯊꯗꯣꯛꯄ ꯃꯇꯝꯗ ꯐꯡꯕ ꯒ꯭ꯔꯇꯨꯏꯇꯤ, ꯃꯒꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯁꯔꯨꯛ ꯑꯃꯁꯨꯡ ꯂꯦꯝꯂꯤꯕꯒꯤ ꯇꯦꯛꯁ꯫",
    h1="ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯊꯕꯛ ꯍꯧꯔꯛꯈꯤꯕ ꯇꯔꯤꯛ, ꯑꯀꯣꯟꯕ ꯊꯕꯛ ꯇꯧꯕ ꯅꯨꯃꯤꯠ ꯑꯃꯁꯨꯡ ꯁꯦꯂꯥꯔꯤ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯑꯗꯨꯒ ꯅꯍꯥꯛꯀꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯀꯌꯥ ꯑꯣꯏꯒꯗꯒꯦ, ꯅꯍꯥꯛꯅ ꯐꯡꯅꯕ ꯌꯥꯕꯔ, ꯃꯗꯨꯗꯒꯤ ꯀꯌꯥ ꯇꯦꯛꯁ ꯂꯩꯇꯕꯒꯦ ꯑꯃꯁꯨꯡ ꯂꯦꯝꯂꯤꯕ ꯑꯗꯨꯒꯤ ꯇꯦꯛꯁ ꯀꯌꯥ ꯑꯣꯏꯒꯅꯤ ꯌꯦꯡꯕꯤꯌꯨ꯫"
         "",
    small=f"ꯇꯦꯛꯁ {Y}ꯒꯤꯅꯤ, ꯑꯗꯨꯒ ꯒ꯭ꯔꯇꯨꯏꯇꯤꯒꯤ ꯇꯦꯛꯁ ꯂꯩꯕ ꯁꯔꯨꯛ ꯑꯗꯨ ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕ ꯁꯦꯂꯥꯔꯤꯒꯤ ꯃꯊꯛꯇ ꯁꯦꯂꯥꯔꯤ ꯑꯣꯏꯅ ꯍꯥꯞꯆꯤꯜꯂꯦ꯫ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯉꯝꯈꯩ ꯕꯦꯁꯤꯛ ꯄꯦ ꯑꯃꯁꯨꯡ DAꯗꯒꯤ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ꯫ ꯑꯥꯏꯟꯒꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯂꯦꯕꯔ ꯀꯣꯗꯁꯤꯡꯒꯤ ꯋꯦꯖꯗꯒꯤ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ, ꯃꯗꯨ ꯍꯦꯟꯕ ꯌꯥꯏ꯫ "
          "" + SHORT,
    secs=[("ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯀꯔꯝꯅ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤꯅꯣ", [
        "ꯊꯕꯛ ꯍꯧꯔꯛꯈꯤꯕ ꯇꯔꯤꯛꯗꯒꯤ ꯑꯀꯣꯟꯕ ꯊꯕꯛ ꯇꯧꯕ ꯅꯨꯃꯤꯠ ꯐꯥꯎꯕꯒꯤ ꯊꯕꯛ ꯇꯧꯈꯤꯕ ꯃꯇꯝ ꯄꯨꯟꯁꯤꯟꯕꯤꯌꯨ꯫ ꯊꯥ ꯇꯔꯨꯛꯀꯤꯗꯒꯤ ꯍꯦꯟꯕ ꯃꯄꯨꯡ ꯐꯥꯎꯗꯕ ꯆꯍꯤ ꯑꯗꯨ ꯆꯍꯤ ꯑꯃ ꯑꯣꯏꯅ ꯂꯧꯔꯤ; ꯊꯥ 6 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯕꯗꯤ ꯊꯗꯣꯛꯂꯤ꯫",
        "ꯑꯀꯣꯟꯕ ꯊꯥꯒꯤ ꯋꯦꯖ: ꯕꯦꯁꯤꯛ ꯄꯦ ꯑꯃꯁꯨꯡ DA. ꯂꯦꯕꯔ ꯀꯣꯗꯁꯤꯡꯗ, ꯑꯇꯣꯞꯄ ꯑꯂꯥꯋꯦꯟꯁ (HRA, ꯁ꯭ꯄꯦꯁꯜ ꯑꯂꯥꯋꯦꯟꯁ ꯑꯃꯁꯨꯡ ꯑꯗꯨꯒꯨꯝꯕꯁꯤꯡ) ꯑꯄꯨꯟꯕ ꯁꯦꯂꯥꯔꯤꯒꯤ ꯇꯡꯈꯥꯏꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ, ꯍꯦꯟꯕ ꯁꯔꯨꯛ ꯑꯗꯨ ꯋꯦꯖꯇ ꯍꯟꯅ ꯍꯥꯞꯆꯤꯜꯂꯤ, ꯃꯗꯨ ꯋꯦꯖ ꯑꯄꯨꯟꯕ ꯁꯦꯂꯥꯔꯤꯒꯤ 50%ꯗꯒꯤ ꯍꯟꯊꯗꯅꯕ꯫"
        "",
        "ꯐꯣꯔꯃꯨꯂ: ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤꯗꯃꯛ ꯅꯨꯃꯤꯠ 15ꯒꯤ ꯋꯦꯖ, ꯍꯥꯏꯕꯁꯤ ꯊꯥ ꯑꯃꯒꯤ ꯋꯦꯖ × 15 ÷ 26 × ꯊꯕꯛ ꯇꯧꯈꯤꯕ ꯆꯍꯤ꯫ ꯊꯥ ꯑꯃꯗ ꯊꯕꯛ ꯇꯧꯕ ꯅꯨꯃꯤꯠ 26 ꯑꯣꯏꯔꯦ꯫",
        "ꯑꯥꯏꯟꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯋꯥꯡꯕ ꯉꯝꯈꯩ ₹20 ꯂꯥꯈ ꯑꯣꯏꯔꯦ꯫ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯅ ꯄꯝꯂꯕꯗꯤ ꯍꯦꯟꯅ ꯄꯤꯕ ꯌꯥꯏ, ꯑꯗꯨꯕꯨ ꯀꯔꯤꯌꯔ ꯑꯄꯨꯝꯕꯗ ₹20 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯕꯗ ꯇꯦꯛꯁ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯂꯩꯇꯦ꯫"]),
          ("ꯀꯅꯅ ꯐꯡꯕ ꯌꯥꯕꯒꯦ", [
        "ꯃꯤ ꯀꯌꯥꯒꯤꯗꯃꯛ ꯆꯍꯤ ꯃꯉ ꯇꯨꯝꯗꯅ ꯊꯕꯛ ꯇꯧꯕꯒꯤ ꯃꯇꯨꯡꯗ, ꯅꯍꯥꯛꯅ ꯔꯤꯁꯥꯏꯟ ꯇꯧꯕꯗ, ꯔꯤꯇꯥꯌꯔ ꯑꯣꯏꯕꯗ ꯅꯠꯇ꯭ꯔꯒ ꯊꯕꯛꯗꯒꯤ ꯊꯗꯣꯈꯟꯕꯗ꯫",
        "ꯐꯤꯛꯁ-ꯇꯔꯝ ꯊꯕꯛ ꯇꯧꯕꯁꯤꯡꯅ ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯇꯨꯡꯗ ꯐꯡꯕ ꯌꯥꯏ: ꯁꯣꯁꯤꯑꯜ ꯁꯤꯛꯌꯨꯔꯤꯇꯤ ꯀꯣꯗ, 2020 (21 ꯅꯣꯚꯦꯝꯕꯔ 2025ꯗꯒꯤ ꯆꯠꯂꯤ)ꯅ ꯃꯈꯣꯏꯅ ꯇꯧꯈꯤꯕ ꯊꯕꯛꯀꯤ ꯃꯇꯝꯒ ꯆꯥꯅ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯄꯤꯔꯤ꯫",
        "ꯁꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯁꯀꯠꯄꯗ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯊꯕꯛ ꯃꯇꯝ ꯃꯊꯧ ꯇꯥꯗꯦ: ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯅꯍꯥꯛꯇ ꯅꯠꯇ꯭ꯔꯒ ꯅꯍꯥꯛꯀꯤ ꯅꯣꯃꯤꯅꯤꯗ ꯐꯡꯂꯤ꯫",
        "ꯑꯆꯧꯕ ꯑꯁꯣꯏꯕ ꯇꯧꯈꯤꯕꯒꯤ ꯃꯔꯝꯗ ꯊꯕꯛꯗꯒꯤ ꯊꯗꯣꯈꯟꯕꯗ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯍꯟꯊꯍꯟꯕ ꯅꯠꯇ꯭ꯔꯒ ꯊꯤꯡꯂꯛꯄ ꯌꯥꯏ꯫ ꯃꯁꯤ ꯑꯥꯏꯟꯒꯤ ꯋꯍꯡꯅꯤ; ꯂꯋꯌꯔ ꯑꯃꯗ ꯍꯡꯕꯤꯌꯨ꯫"]),
          ("ꯇꯦꯛꯁ ꯀꯔꯝꯅ ꯀꯛꯄꯒꯦ", [
        "ꯁꯔꯀꯥꯔ ꯊꯕꯛ ꯇꯧꯕꯁꯤꯡ: ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯄꯨꯝꯅꯃꯛ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫",
        "ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯑꯥꯏꯟꯒꯤ ꯃꯈꯗ ꯂꯩꯕ ꯄ꯭ꯔꯥꯏꯚꯦꯠ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔ: ꯑꯍꯨꯝ ꯑꯁꯤꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯑꯗꯨ ꯇꯦꯛꯁ ꯂꯩꯇꯦ: ₹20 ꯂꯥꯈ (ꯀꯔꯤꯌꯔ ꯑꯄꯨꯝꯕꯗ), 15 ÷ 26 × ꯑꯀꯣꯟꯕ ꯊꯥꯒꯤ ꯕꯦꯁꯤꯛ ꯄꯦ ꯑꯃꯁꯨꯡ DA × ꯆꯍꯤ, ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯅ ꯐꯡꯕ꯫",
        "ꯑꯥꯏꯟꯒꯤ ꯃꯈꯗ ꯂꯩꯇꯕ ꯄ꯭ꯔꯥꯏꯚꯦꯠ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔ: ₹20 ꯂꯥꯈ, ꯊꯥ 10ꯒꯤ ꯑꯚꯦꯔꯦꯖ ꯕꯦꯁꯤꯛ ꯄꯦ ꯑꯃꯁꯨꯡ DAꯒꯤ ꯇꯡꯈꯥꯏ × ꯃꯄꯨꯡ ꯐꯥꯎꯕ ꯆꯍꯤ, ꯑꯃꯁꯨꯡ ꯐꯡꯕ, ꯃꯁꯤꯁꯤꯡꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ꯫",
        "ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯁꯔꯨꯛ ꯑꯗꯨ Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 19 (ꯑꯔꯤꯕ ꯁꯦꯛꯁꯟ 10(10))ꯒꯤ ꯃꯈꯗ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯁꯦꯂꯥꯔꯤꯗꯒꯤ ꯀꯛꯊꯣꯛꯂꯤ꯫ ꯂꯦꯝꯂꯤꯕ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯁꯦꯂꯥꯔꯤꯒꯨꯝꯅ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫ "
        "ꯊꯕꯛ ꯇꯧꯕꯒꯤ ꯃꯇꯝꯗ ꯐꯡꯕ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯄꯨꯝꯅꯃꯛꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫"])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "ꯅꯍꯥꯛꯀꯤ ꯊꯕꯛ",
    "Who is your employer": "ꯅꯍꯥꯛꯀꯤ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔ ꯀꯅꯅꯣ",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "ꯗꯨꯀꯥꯟ, ꯐꯑꯦꯛꯇꯔꯤ, ꯈꯅꯤ, ꯄ꯭ꯂꯥꯟꯇꯦꯁꯟ, ꯄꯣꯔꯠ, ꯔꯦꯜꯋꯦ ꯑꯃꯁꯨꯡ ꯊꯕꯛ ꯇꯧꯕꯁꯤꯡ 10 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ ꯂꯩꯕ ꯃꯐꯝ ꯀꯌꯥ ꯑꯥꯏꯟꯒꯤ ꯃꯈꯗ ꯂꯩ꯫ ꯆꯨꯝꯅ ꯈꯡꯗ꯭ꯔꯕꯗꯤ ꯑꯍꯟꯕ ꯑꯗꯨ ꯈꯟꯕꯤꯌꯨ꯫",
    "A private employer covered by the gratuity law": "ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯑꯥꯏꯟꯒꯤ ꯃꯈꯗ ꯂꯩꯕ ꯄ꯭ꯔꯥꯏꯚꯦꯠ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔ",
    "A private employer not covered by it": "ꯑꯥꯏꯟ ꯑꯁꯤꯒꯤ ꯃꯈꯗ ꯂꯩꯇꯕ ꯄ꯭ꯔꯥꯏꯚꯦꯠ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔ",
    "Government (central, state or local body)": "ꯁꯔꯀꯥꯔ (ꯁꯦꯟꯇ꯭ꯔꯜ, ꯁ꯭ꯇꯇꯦ ꯅꯠꯇ꯭ꯔꯒ ꯂꯣꯀꯦꯜ ꯕꯣꯗꯤ)",
    "How your service ends": "ꯅꯍꯥꯛꯀꯤ ꯊꯕꯛ ꯀꯔꯝꯅ ꯂꯣꯏꯔꯤꯕꯒꯦ",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "ꯅꯍꯥꯛꯅ ꯍꯧꯖꯤꯛꯁꯨ ꯊꯕꯛ ꯇꯧꯔꯤꯕꯗꯤ, “ꯅꯍꯥꯛꯅ ꯇꯁꯦꯡꯅ ꯐꯡꯕ”ꯒꯤ ꯃꯈꯗ ꯐꯡꯕ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯈꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Resignation, retirement or termination": "ꯔꯤꯁꯥꯏꯟ, ꯔꯤꯇꯥꯌꯔꯃꯦꯟꯠ ꯅꯠꯇ꯭ꯔꯒ ꯊꯕꯛꯗꯒꯤ ꯊꯗꯣꯈꯟꯕ",
    "A fixed-term contract ends": "ꯐꯤꯛꯁ-ꯇꯔꯝ ꯀꯟꯇ꯭ꯔꯥꯛꯠ ꯂꯣꯏꯕ",
    "Death or disablement": "ꯁꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯁꯀꯠꯄ",
    "Still working (paid during the job)": "ꯍꯧꯖꯤꯛꯁꯨ ꯊꯕꯛ ꯇꯧꯔꯤ (ꯊꯕꯛ ꯇꯧꯕꯒꯤ ꯃꯇꯝꯗ ꯐꯡꯕ)",
    "Date you joined": "ꯊꯕꯛ ꯍꯧꯔꯛꯈꯤꯕ ꯇꯔꯤꯛ",
    "Your last working day": "ꯅꯍꯥꯛꯀꯤ ꯑꯀꯣꯟꯕ ꯊꯕꯛ ꯇꯧꯕ ꯅꯨꯃꯤꯠ",
    "The gratuity runs to the end of this day": "ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯅꯨꯃꯤꯠ ꯑꯁꯤꯒꯤ ꯑꯔꯣꯏꯕ ꯐꯥꯎꯕ ꯂꯧꯔꯤ",
    "Your pay each month": "ꯊꯥ ꯑꯃꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯁꯦꯂꯥꯔꯤ",
    "Per month, in the last month you were paid": "ꯊꯥ ꯑꯃꯒꯤ, ꯅꯍꯥꯛꯅ ꯁꯦꯂꯥꯔꯤ ꯐꯡꯈꯤꯕ ꯑꯀꯣꯟꯕ ꯊꯥ ꯑꯗꯨꯒꯤ",
    "Dearness allowance": "ꯗꯤꯌꯔꯅꯦꯁ ꯑꯂꯥꯋꯦꯟꯁ (DA)",
    "Per month, if your pay has it": "ꯊꯥ ꯑꯃꯒꯤ, ꯅꯍꯥꯛꯀꯤ ꯁꯦꯂꯥꯔꯤꯗ ꯂꯩꯔꯕꯗꯤ",
    "Total monthly pay, all allowances included": "ꯊꯥ ꯑꯃꯒꯤ ꯑꯄꯨꯟꯕ ꯁꯦꯂꯥꯔꯤ, ꯑꯂꯥꯋꯦꯟꯁ ꯄꯨꯝꯅꯃꯛ ꯌꯥꯎꯅ",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "ꯕꯦꯁꯤꯛ, DA, HRA, ꯁ꯭ꯄꯦꯁꯜ ꯑꯂꯥꯋꯦꯟꯁ, ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯒꯤ PF ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ, ꯗꯤꯗꯦꯛꯁꯟ ꯑꯃꯇ ꯀꯛꯊꯣꯛꯄꯒꯤ ꯃꯃꯡꯗ꯫ ꯃꯈꯀꯤ 50% ꯅꯤꯌꯝꯒꯤꯗꯃꯛ ꯁꯤꯖꯤꯟꯅꯔꯤ꯫",
    "Apply the 50% rule of the labour codes": "ꯂꯦꯕꯔ ꯀꯣꯗꯁꯤꯡꯒꯤ 50% ꯅꯤꯌꯝ ꯆꯠꯅꯕꯤꯌꯨ",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "ꯀꯣꯗꯁꯤꯡꯒꯤ ꯃꯈꯗ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯍꯤꯁꯥꯕ ꯇꯧꯕ ꯃꯇꯝꯗ ꯕꯦꯁꯤꯛ ꯑꯃꯁꯨꯡ DA ꯅꯍꯥꯛꯀꯤ ꯑꯄꯨꯟꯕ ꯁꯦꯂꯥꯔꯤꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕꯗꯤ ꯇꯡꯈꯥꯏ ꯑꯣꯏꯒꯗꯕꯅꯤ꯫ ꯕꯦꯁꯤꯛ ꯑꯃꯁꯨꯡ DA ꯈꯛ ꯁꯤꯖꯤꯟꯅꯅꯕ ꯇꯤꯛ ꯂꯧꯊꯣꯛꯄꯤꯌꯨ꯫",
    "Average monthly basic and DA of the last 10 months": "ꯑꯀꯣꯟꯕ ꯊꯥ 10ꯒꯤ ꯊꯥ ꯑꯃꯒꯤ ꯑꯚꯦꯔꯦꯖ ꯕꯦꯁꯤꯛ ꯑꯃꯁꯨꯡ DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "ꯑꯥꯏꯟꯒꯤ ꯃꯈꯗ ꯂꯩꯇꯕ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯁꯤꯡꯒꯤꯗꯃꯛ ꯈꯛ꯫ ꯊꯥ ꯑꯁꯤꯒꯤ ꯕꯦꯁꯤꯛ ꯑꯃꯁꯨꯡ DA ꯁꯤꯖꯤꯟꯅꯅꯕ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ꯫",
    "What you actually received, and earlier gratuity": "ꯅꯍꯥꯛꯅ ꯇꯁꯦꯡꯅ ꯐꯡꯕ, ꯑꯃꯁꯨꯡ ꯃꯃꯡꯀꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ",
    "Gratuity your employer paid or offered": "ꯅꯍꯥꯛꯀꯤ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯅ ꯄꯤꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯄꯤꯅꯤꯡꯕ ꯒ꯭ꯔꯇꯨꯏꯇꯤ",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "ꯃꯁꯤꯗ ꯍꯤꯁꯥꯕ ꯇꯧꯕ ꯁꯦꯜ ꯁꯤꯖꯤꯟꯅꯅꯕ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ꯫ ꯁꯔꯀꯥꯔ ꯊꯕꯛ ꯇꯧꯕꯁꯤꯡꯅ ꯃꯁꯤ ꯍꯥꯞꯆꯤꯉꯗꯕꯅꯤ꯫",
    "Gratuity already treated as tax-free earlier in your career": "ꯅꯍꯥꯛꯀꯤ ꯀꯔꯤꯌꯔꯗ ꯃꯃꯡꯗ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯑꯣꯏꯅ ꯂꯧꯈꯔꯕ ꯒ꯭ꯔꯇꯨꯏꯇꯤ",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "ꯃꯃꯡꯀꯤ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯁꯤꯡꯗꯒꯤ꯫ ₹20 ꯂꯥꯈꯀꯤ ꯉꯝꯈꯩ ꯅꯍꯥꯛꯀꯤ ꯀꯔꯤꯌꯔ ꯑꯄꯨꯝꯕꯒꯤꯗꯃꯛꯅꯤ꯫",
    "Your tax this year": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ",
    "Your other salary this year": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯁꯦꯂꯥꯔꯤ",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "ꯇꯦꯛꯁ ꯆꯍꯤ ꯑꯁꯤꯗ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔ ꯄꯨꯝꯅꯃꯛꯗꯒꯤ ꯐꯡꯕ ꯑꯄꯨꯟꯕ ꯁꯦꯂꯥꯔꯤ, ꯁ꯭ꯇꯦꯟꯗꯔꯗ ꯗꯤꯗꯦꯛꯁꯟꯒꯤ ꯃꯃꯡꯗ, ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯌꯥꯎꯗꯅ꯫ ꯅꯍꯥꯛꯅ ꯊꯕꯛ ꯇꯧꯈꯔꯕ ꯊꯥꯁꯤꯡꯒꯤ ꯁꯦꯂꯥꯔꯤꯁꯨ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Over 60 or 80 changes the old regime only": "ꯆꯍꯤ 60 ꯅꯠꯇ꯭ꯔꯒ 80ꯗꯒꯤ ꯍꯦꯟꯕꯅ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ ꯈꯛ ꯍꯣꯡꯏ",
    "Other income and deductions": "ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯑꯃꯁꯨꯡ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ",
    "Interest, rent after 30%, and so on": "ꯏꯟꯇꯔꯦꯁꯠ, 30% ꯀꯛꯊꯣꯛꯄꯒꯤ ꯃꯇꯨꯡꯗꯒꯤ ꯚꯥꯔꯥ, ꯑꯃꯁꯨꯡ ꯑꯗꯨꯒꯨꯝꯕꯁꯤꯡ",
    "Deductions in the old regime": "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ; ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯂꯧꯍꯟꯗꯦ",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ (ꯍꯧꯖꯤꯛ ꯁꯦꯛꯁꯟ 123ꯗꯒꯤ 154 ꯐꯥꯎꯕ); ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯂꯧꯍꯟꯗꯦ",  # R62 section numbers: add-only
    "Work out your full and final settlement": "ꯅꯍꯥꯛꯀꯤ ꯐꯨꯜ ꯑꯦꯟꯗ ꯐꯥꯏꯅꯜ ꯁꯦꯇꯜꯃꯦꯟꯠ (ꯊꯕꯛ ꯊꯗꯣꯛꯄ ꯃꯇꯝꯒꯤ ꯑꯀꯣꯟꯕ ꯍꯤꯁꯥꯕ) ꯍꯤꯁꯥꯕ ꯇꯧꯕꯤꯌꯨ",
    "Leave encashment calculator": "ꯂꯤꯕ ꯑꯦꯟꯀ꯭ꯌꯥꯁꯃꯦꯟꯠ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "ꯅꯍꯥꯛꯀꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯌꯦꯡꯅꯕ ꯊꯕꯛ ꯍꯧꯔꯛꯈꯤꯕ ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯑꯀꯣꯟꯕ ꯅꯨꯃꯤꯠ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Enter the date you joined and your last working day.": "ꯊꯕꯛ ꯍꯧꯔꯛꯈꯤꯕ ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ ꯑꯀꯣꯟꯕ ꯊꯕꯛ ꯇꯧꯕ ꯅꯨꯃꯤꯠ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Now enter your last working day to see your gratuity.": "ꯍꯧꯖꯤꯛ ꯅꯍꯥꯛꯀꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯌꯦꯡꯅꯕ ꯑꯀꯣꯟꯕ ꯊꯕꯛ ꯇꯧꯕ ꯅꯨꯃꯤꯠ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Your last working day must be on or after the day you joined.": "ꯑꯀꯣꯟꯕ ꯊꯕꯛ ꯇꯧꯕ ꯅꯨꯃꯤꯠ ꯑꯗꯨ ꯊꯕꯛ ꯍꯧꯔꯛꯈꯤꯕ ꯅꯨꯃꯤꯠ ꯅꯠꯇ꯭ꯔꯒ ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ ꯑꯣꯏꯒꯗꯕꯅꯤ꯫",
    "Enter your monthly basic pay.": "ꯊꯥ ꯑꯃꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯕꯦꯁꯤꯛ ꯄꯦ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "ꯊꯕꯛ ꯇꯧꯕꯒꯤ ꯃꯇꯝꯗ ꯅꯍꯥꯛꯅ ꯐꯡꯈꯤꯕ ꯒ꯭ꯔꯇꯨꯏꯇꯤ “ꯅꯍꯥꯛꯅ ꯇꯁꯦꯡꯅ ꯐꯡꯕ”ꯒꯤ ꯃꯈꯗ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "ꯅꯍꯥꯛꯅ ꯐꯡꯈꯤꯕ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯁꯔꯀꯥꯔꯒꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯅꯍꯥꯛꯀꯤ ꯁꯔꯚꯤꯁ ꯅꯤꯌꯝꯁꯤꯡꯅ ꯂꯦꯞꯄꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯃꯁꯤ ꯍꯤꯁꯥꯕ ꯇꯧꯕ ꯉꯝꯗꯦ꯫",
    "Gratuity paid": "ꯐꯡꯈꯤꯕ ꯒ꯭ꯔꯇꯨꯏꯇꯤ", "Gratuity received": "ꯐꯡꯈꯤꯕ ꯒ꯭ꯔꯇꯨꯏꯇꯤ",
    "Tax-free": "ꯇꯦꯛꯁ ꯂꯩꯇꯕ", "Taxable": "ꯇꯦꯛꯁ ꯂꯩꯕ", "Extra tax this year": "ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯍꯦꯟꯕ ꯇꯦꯛꯁ", "You keep": "ꯅꯍꯥꯛꯀꯤ ꯈꯨꯠꯇ ꯂꯦꯝꯕ",
    "Your service": "ꯅꯍꯥꯛꯀꯤ ꯊꯕꯛ ꯃꯇꯝ", "Years counted": "ꯂꯧꯕ ꯆꯍꯤ",
    "A part year over six months counts as a full year": "ꯊꯥ ꯇꯔꯨꯛꯀꯤꯗꯒꯤ ꯍꯦꯟꯕ ꯃꯄꯨꯡ ꯐꯥꯎꯗꯕ ꯆꯍꯤ ꯑꯗꯨ ꯆꯍꯤ ꯑꯃ ꯑꯣꯏꯅ ꯂꯧꯔꯤ",
    "Completed years only": "ꯃꯄꯨꯡ ꯐꯥꯎꯕ ꯆꯍꯤ ꯈꯛ",
    "Monthly wages": "ꯊꯥ ꯑꯃꯒꯤ ꯋꯦꯖ", "Average monthly salary": "ꯊꯥ ꯑꯃꯒꯤ ꯑꯚꯦꯔꯦꯖ ꯁꯦꯂꯥꯔꯤ",
    "Last 10 months’ basic and DA": "ꯑꯀꯣꯟꯕ ꯊꯥ 10ꯒꯤ ꯕꯦꯁꯤꯛ ꯑꯃꯁꯨꯡ DA",
    "Gratuity by the formula": "ꯐꯣꯔꯃꯨꯂꯗꯒꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ",
    "Ceiling": "ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯋꯥꯡꯕ ꯉꯝꯈꯩ", "The legal ceiling is ₹20 lakh": "ꯑꯥꯏꯟꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯋꯥꯡꯕ ꯉꯝꯈꯩ ₹20 ꯂꯥꯈ ꯑꯣꯏꯔꯦ",
    "You have not qualified yet": "ꯅꯍꯥꯛꯅ ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯐꯡꯕ ꯌꯥꯗꯔꯤ",
    "As above": "ꯃꯊꯛꯇ ꯂꯩꯕꯒꯨꯝꯅ", "The amount you entered": "ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕ ꯁꯦꯜ", "As you entered it": "ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕꯒꯨꯝꯅ",
    "Limit for tax-free": "ꯇꯦꯛꯁ ꯂꯩꯇꯕꯒꯤ ꯉꯝꯈꯩ", "₹20 lakh over your career": "ꯀꯔꯤꯌꯔ ꯑꯄꯨꯝꯕꯗ ₹20 ꯂꯥꯈ",
    "Tax-free formula amount": "ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯐꯣꯔꯃꯨꯂꯒꯤ ꯁꯦꯜ",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × ꯕꯦꯁꯤꯛ ꯑꯃꯁꯨꯡ DA × ꯆꯍꯤ",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × ꯑꯚꯦꯔꯦꯖ ꯁꯦꯂꯥꯔꯤ × ꯃꯄꯨꯡ ꯐꯥꯎꯕ ꯆꯍꯤ",
    "Tax-free part": "ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯁꯔꯨꯛ",
    "The least of the limit, the formula amount and the amount paid": "ꯉꯝꯈꯩ, ꯐꯣꯔꯃꯨꯂꯒꯤ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯄꯤꯈꯤꯕ ꯁꯦꯜ, ꯃꯁꯤꯁꯤꯡꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ",
    "Taxable part": "ꯇꯦꯛꯁ ꯂꯩꯕ ꯁꯔꯨꯛ", "Added to your salary": "ꯅꯍꯥꯛꯀꯤ ꯁꯦꯂꯥꯔꯤꯗ ꯍꯥꯞꯆꯤꯜꯂꯤ",
    "Extra tax": "ꯍꯦꯟꯕ ꯇꯦꯛꯁ",
    "Tax with the gratuity less tax without it, cess included": "ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯌꯥꯎꯕ ꯇꯦꯛꯁꯗꯒꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯌꯥꯎꯗꯕ ꯇꯦꯛꯁ ꯀꯛꯊꯣꯛꯄ, ꯁꯦꯁ ꯌꯥꯎꯅ",
    "Your gratuity": "ꯅꯍꯥꯛꯀꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ", "Tax-free part plus taxable part": "ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯁꯔꯨꯛ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ ꯂꯩꯕ ꯁꯔꯨꯛ ꯄꯨꯟꯁꯤꯟꯕ",
    "No gratuity is due yet": "ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯄꯤꯒꯗꯕ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯂꯩꯇꯦ",
    "Government employees pay no tax on gratuity, under both regimes.": "ꯁꯔꯀꯥꯔ ꯊꯕꯛ ꯇꯧꯕꯁꯤꯡꯅ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯒ꯭ꯔꯇꯨꯏꯇꯤꯗ ꯇꯦꯛꯁ ꯄꯤꯗꯦ꯫",
    "Tax on it": "ꯃꯁꯤꯒꯤ ꯇꯦꯛꯁ", "All of it for government staff": "ꯁꯔꯀꯥꯔ ꯊꯕꯛ ꯇꯧꯕꯁꯤꯡꯒꯤꯗꯃꯛ ꯄꯨꯝꯅꯃꯛ",
    "None while you are still in the job": "ꯍꯧꯖꯤꯛꯁꯨ ꯊꯕꯛ ꯇꯧꯔꯤꯕꯗꯤ ꯑꯃꯇ ꯂꯩꯇꯦ", "All of it, added to your salary": "ꯄꯨꯝꯅꯃꯛ, ꯅꯍꯥꯛꯀꯤ ꯁꯦꯂꯥꯔꯤꯗ ꯍꯥꯞꯆꯤꯜꯂꯤ",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“ꯊꯕꯛ ꯇꯧꯕꯒꯤ ꯃꯇꯝꯗ ꯐꯡꯕ ꯒ꯭ꯔꯇꯨꯏꯇꯤꯗ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫” ꯃꯔꯝ ꯑꯗꯨꯅ ꯁꯦꯜ ꯄꯨꯝꯅꯃꯛꯇ ꯁꯦꯂꯥꯔꯤꯒꯨꯝꯅ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>ꯍꯧꯖꯤꯛꯁꯨ ꯊꯕꯛ ꯇꯧꯔꯤ꯫</b> ꯆꯍꯤ ꯃꯉꯒꯤ ꯊꯕꯛ ꯃꯇꯝ, ꯅꯨꯃꯤꯠ 15ꯒꯤ ꯐꯣꯔꯃꯨꯂ ꯑꯃꯁꯨꯡ ₹20 ꯂꯥꯈꯀꯤ ꯉꯝꯈꯩ ꯊꯕꯛ ꯊꯗꯣꯛꯄ ꯃꯇꯝꯒꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤꯗ ꯆꯠꯂꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯁꯤꯗ ꯁꯤꯖꯤꯟꯅꯗꯦ꯫",
    "Still in the job.": "ꯍꯧꯖꯤꯛꯁꯨ ꯊꯕꯛ ꯇꯧꯔꯤ꯫",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "ꯆꯍꯤ ꯃꯉꯒꯤ ꯊꯕꯛ ꯃꯇꯝ, ꯅꯨꯃꯤꯠ 15ꯒꯤ ꯐꯣꯔꯃꯨꯂ ꯑꯃꯁꯨꯡ ₹20 ꯂꯥꯈꯀꯤ ꯉꯝꯈꯩ ꯊꯕꯛ ꯊꯗꯣꯛꯄ ꯃꯇꯝꯒꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤꯗ ꯆꯠꯂꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯁꯤꯗ ꯁꯤꯖꯤꯟꯅꯗꯦ꯫",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>ꯐꯤꯛꯁ-ꯇꯔꯝ ꯀꯟꯇ꯭ꯔꯥꯛꯠ꯫</b> ꯁꯣꯁꯤꯑꯜ ꯁꯤꯛꯌꯨꯔꯤꯇꯤ ꯀꯣꯗꯀꯤ ꯃꯈꯗ ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯇꯨꯡꯗ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯄꯤꯒꯗꯕꯅꯤ, ꯅꯍꯥꯛꯀꯤ ꯊꯕꯛ ꯃꯇꯝꯒ ꯆꯥꯅ꯫",
    "Fixed-term contract.": "ꯐꯤꯛꯁ-ꯇꯔꯝ ꯀꯟꯇ꯭ꯔꯥꯛꯠ꯫",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "ꯁꯣꯁꯤꯑꯜ ꯁꯤꯛꯌꯨꯔꯤꯇꯤ ꯀꯣꯗꯀꯤ ꯃꯈꯗ ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯇꯨꯡꯗ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯄꯤꯒꯗꯕꯅꯤ, ꯅꯍꯥꯛꯀꯤ ꯊꯕꯛ ꯃꯇꯝꯒ ꯆꯥꯅ꯫",
    "The 50% rule.": "50% ꯅꯤꯌꯝ꯫", "Ceiling.": "ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯋꯥꯡꯕ ꯉꯝꯈꯩ꯫",
    "less than a day": "ꯅꯨꯃꯤꯠ ꯑꯃꯗꯒꯤ ꯍꯟꯊꯕ",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "ꯆꯍꯤ $1"),
    (r"^(\d+) days?$", "ꯅꯨꯃꯤꯠ $1"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1ꯗꯒꯤ $2 ꯐꯥꯎꯕ, ꯑꯀꯣꯟꯕ ꯅꯨꯃꯤꯠ ꯌꯥꯎꯅ"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "ꯊꯥ ꯑꯃꯒꯤ ꯋꯦꯖ × 15 ÷ 26 × ꯆꯍꯤ $1"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "ꯊꯥ ꯑꯃꯒꯤ ꯑꯚꯦꯔꯦꯖ ꯁꯦꯂꯥꯔꯤ × 15 ÷ 30 × ꯃꯄꯨꯡ ꯐꯥꯎꯕ ꯆꯍꯤ $1"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "ꯕꯦꯁꯤꯛ ꯑꯃꯁꯨꯡ DA $1 ꯅꯍꯥꯛꯀꯤ ꯑꯄꯨꯟꯕ ꯁꯦꯂꯥꯔꯤꯒꯤ ꯇꯡꯈꯥꯏꯗꯒꯤ ꯍꯟꯊꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯋꯦꯖ ꯑꯗꯨ $2ꯒꯤ 50% ꯑꯣꯏꯔꯦ"),
    (r"^You need (\d+) years of service for this kind of exit$", "ꯊꯕꯛ ꯂꯣꯏꯕ ꯃꯇꯧ ꯑꯁꯤꯒꯤꯗꯃꯛ ꯆꯍꯤ $1ꯒꯤ ꯊꯕꯛ ꯃꯇꯝ ꯃꯊꯧ ꯇꯥꯏ"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "ꯀꯔꯤꯌꯔ ꯑꯄꯨꯝꯕꯗ ₹20 ꯂꯥꯈ, ꯃꯃꯡꯗ ꯁꯤꯖꯤꯟꯅꯈꯔꯕ $1 ꯀꯛꯊꯣꯛꯄ"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "ꯅꯍꯥꯛꯀꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯑꯁꯤꯒꯤ $1$2$3 ꯄꯨꯝꯅꯃꯛꯇ ꯇꯦꯛꯁ ꯀꯛꯀꯅꯤ"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "ꯅꯍꯥꯛꯀꯤ $1$2$3ꯒꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯄꯨꯝꯅꯃꯛ ꯇꯦꯛꯁ ꯂꯩꯇꯦ"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "ꯊꯕꯛ ꯇꯧꯕꯒꯤ ꯃꯇꯝꯗ ꯐꯡꯕ ꯒ꯭ꯔꯇꯨꯏꯇꯤꯒꯤ ꯁꯔꯨꯛ ꯑꯃꯇ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯅꯠꯇꯦ꯫ ꯃꯁꯤ ꯅꯍꯥꯛꯀꯤ ꯁꯦꯂꯥꯔꯤꯗ ꯍꯥꯞꯆꯤꯜꯂꯤ, ꯑꯗꯨꯒ ꯃꯁꯤꯗ ꯇꯦꯛꯁ $1 ꯈꯔ ꯀꯛꯂꯤ꯫"),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 ꯇꯦꯛꯁ ꯂꯩꯇꯦ ꯑꯗꯨꯒ $2ꯗ ꯇꯦꯛꯁ ꯀꯛꯀꯅꯤ, $3 ꯈꯔ꯫ ꯂꯧꯕ ꯊꯕꯛ ꯃꯇꯝ: $4."),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "ꯄꯨꯝꯅꯃꯛ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫ ꯂꯧꯕ ꯊꯕꯛ ꯃꯇꯝ: $1."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "ꯅꯍꯥꯛꯀꯤ ꯊꯕꯛ ꯃꯇꯝ $1 ꯑꯣꯏꯔꯦ, ꯑꯗꯨꯒ ꯊꯕꯛ ꯂꯣꯏꯕ ꯃꯇꯧ ꯑꯁꯤꯒꯤꯗꯃꯛ ꯆꯍꯤ $2 ꯃꯊꯧ ꯇꯥꯏ꯫ ꯑꯀꯣꯟꯕ ꯅꯨꯃꯤꯠ ꯐꯥꯎꯕ ꯐꯣꯔꯃꯨꯂꯗꯒꯤ $3 ꯑꯣꯏꯒꯗꯕꯅꯤ꯫ ꯅꯍꯥꯛ ꯅꯛꯅꯈꯔꯦ; ꯅꯍꯥꯛꯀꯤ ꯊꯕꯛ ꯃꯇꯝ ꯑꯗꯨ ꯆꯍꯤ ꯃꯉ ꯑꯣꯏꯅ ꯂꯧꯕꯔ HRꯗ ꯍꯡꯕꯤꯌꯨ꯫"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "ꯅꯍꯥꯛꯀꯤ ꯊꯕꯛ ꯃꯇꯝ $1 ꯑꯣꯏꯔꯦ, ꯑꯗꯨꯒ ꯊꯕꯛ ꯂꯣꯏꯕ ꯃꯇꯧ ꯑꯁꯤꯒꯤꯗꯃꯛ ꯆꯍꯤ $2 ꯃꯊꯧ ꯇꯥꯏ꯫ ꯑꯀꯣꯟꯕ ꯅꯨꯃꯤꯠ ꯐꯥꯎꯕ ꯐꯣꯔꯃꯨꯂꯗꯒꯤ $3 ꯑꯣꯏꯒꯗꯕꯅꯤ꯫"),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ꯇꯦꯛꯁ ꯑꯗꯨ ꯇꯦꯛꯁ ꯂꯩꯕ ꯁꯔꯨꯛ ꯌꯥꯎꯕ ꯑꯃꯁꯨꯡ ꯌꯥꯎꯗꯕꯒꯤ ꯅꯍꯥꯛꯀꯤ $1ꯒꯤ ꯇꯦꯛꯁꯒꯤ ꯈꯦꯟꯅꯕ ꯑꯣꯏꯔꯦ, $2 ꯔꯦꯖꯤꯝꯒꯤ ꯔꯦꯠꯇ꯫ " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ꯇꯦꯛꯁ ꯑꯗꯨ ꯃꯁꯤ ꯌꯥꯎꯕ ꯑꯃꯁꯨꯡ ꯌꯥꯎꯗꯕꯒꯤ ꯅꯍꯥꯛꯀꯤ $1ꯒꯤ ꯇꯦꯛꯁꯒꯤ ꯈꯦꯟꯅꯕ ꯑꯣꯏꯔꯦ, $2 ꯔꯦꯖꯤꯝꯒꯤ ꯔꯦꯠꯇ꯫ " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% ꯅꯤꯌꯝ꯫</b> ꯅꯍꯥꯛꯀꯤ ꯕꯦꯁꯤꯛ ꯄꯦ ꯑꯃꯁꯨꯡ DA ꯑꯄꯨꯟꯕ ꯁꯦꯂꯥꯔꯤꯒꯤ ꯇꯡꯈꯥꯏꯗꯒꯤ ꯍꯟꯊꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯂꯦꯕꯔ ꯀꯣꯗꯁꯤꯡꯅ ꯅꯍꯥꯛꯀꯤ ꯋꯦꯖ $1 ꯐꯥꯎꯕ ꯍꯦꯡꯍꯜꯂꯤ꯫ "
     "ꯑꯗꯨꯕꯨ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯁꯔꯨꯛ ꯑꯗꯨ ꯕꯦꯁꯤꯛ ꯄꯦ ꯑꯃꯁꯨꯡ DA ($2)ꯗꯒꯤ ꯈꯛ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯒ꯭ꯔꯇꯨꯏꯇꯤꯒꯤ $3ꯗ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫"),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "ꯅꯍꯥꯛꯀꯤ ꯕꯦꯁꯤꯛ ꯄꯦ ꯑꯃꯁꯨꯡ DA ꯑꯄꯨꯟꯕ ꯁꯦꯂꯥꯔꯤꯒꯤ ꯇꯡꯈꯥꯏꯗꯒꯤ ꯍꯟꯊꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯂꯦꯕꯔ ꯀꯣꯗꯁꯤꯡꯅ ꯅꯍꯥꯛꯀꯤ ꯋꯦꯖ $1 ꯐꯥꯎꯕ ꯍꯦꯡꯍꯜꯂꯤ꯫ "
     "ꯑꯗꯨꯕꯨ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯁꯔꯨꯛ ꯑꯗꯨ ꯕꯦꯁꯤꯛ ꯄꯦ ꯑꯃꯁꯨꯡ DA ($2)ꯗꯒꯤ ꯈꯛ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯒ꯭ꯔꯇꯨꯏꯇꯤꯒꯤ $3ꯗ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫"),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯋꯥꯡꯕ ꯉꯝꯈꯩ꯫</b> ꯐꯣꯔꯃꯨꯂꯗꯒꯤ $1 ꯑꯣꯏꯔꯦ, ꯑꯗꯨꯕꯨ ꯑꯥꯏꯟꯒꯤ ꯃꯈꯗ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ₹20 ꯂꯥꯈ ꯐꯥꯎꯕ ꯈꯛ ꯑꯣꯏꯕ ꯌꯥꯏ꯫ ꯃꯗꯨꯒꯤ ꯃꯊꯛꯇ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯅ ꯄꯤꯕ ꯑꯗꯨ ꯃꯁꯥꯅ ꯄꯝꯖꯕ ꯑꯣꯏꯔꯦ, ꯑꯗꯨꯒ ꯃꯗꯨꯒꯤ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫"),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "ꯐꯣꯔꯃꯨꯂꯗꯒꯤ $1 ꯑꯣꯏꯔꯦ, ꯑꯗꯨꯕꯨ ꯑꯥꯏꯟꯒꯤ ꯃꯈꯗ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ₹20 ꯂꯥꯈ ꯐꯥꯎꯕ ꯈꯛ ꯑꯣꯏꯕ ꯌꯥꯏ꯫ ꯃꯗꯨꯒꯤ ꯃꯊꯛꯇ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯅ ꯄꯤꯕ ꯑꯗꯨ ꯃꯁꯥꯅ ꯄꯝꯖꯕ ꯑꯣꯏꯔꯦ, ꯑꯗꯨꯒ ꯃꯗꯨꯒꯤ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫"),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "ꯑꯩꯒꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ $1 ꯑꯣꯏꯔꯦ, ꯃꯗꯨꯗꯒꯤ $2 ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫"),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "ꯊꯕꯛ ꯇꯧꯕꯒꯤ ꯃꯇꯝꯗ ꯑꯩꯅ ꯐꯡꯈꯤꯕ ꯒ꯭ꯔꯇꯨꯏꯇꯤ $1 ꯑꯣꯏꯔꯦ, ꯄꯨꯝꯅꯃꯛꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>ꯆꯍꯤ ꯑꯃꯗꯒꯤ ꯍꯟꯊꯕꯒꯤ ꯋꯥꯐꯝ ꯂꯦꯞꯄ ꯂꯩꯇꯔꯤ꯫</b> ꯐꯤꯛꯁ-ꯇꯔꯝ ꯂꯣꯏꯔꯕ ꯃꯇꯝꯗ ꯁꯦꯛꯁꯟ 53ꯅ ꯆꯍꯤ ꯃꯉꯥꯒꯤ ꯁꯔꯠ ꯂꯧꯊꯣꯛꯏ ꯑꯃꯁꯨꯡ ꯆꯍꯤ ꯑꯃꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯃꯇꯝ ꯑꯃꯇ ꯄꯟꯗꯦ꯫ ꯑꯗꯨꯕꯨ ꯁꯔꯀꯥꯔꯒꯤ ꯄ꯭ꯔꯦꯁ ꯅꯣꯠꯅ ꯍꯥꯏ ꯃꯗꯨꯗꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ “ꯆꯍꯤ ꯑꯃꯒꯤ ꯂꯦꯞꯇꯕ ꯊꯕꯛꯀꯤ ꯃꯇꯨꯡꯗ” ꯍꯧꯏ꯫ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯅ ꯌꯥꯗꯕ ꯌꯥꯏ; ꯃꯔꯝ ꯑꯗꯨ ꯏꯗꯨꯅ ꯄꯤꯅꯕ ꯍꯥꯏꯕꯤꯌꯨ꯫",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "ꯃꯁꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯆꯠꯈꯤꯕ ꯏꯕ ꯀꯟꯇ꯭ꯔꯥꯛꯇꯀꯤꯅꯤ꯫ ꯅꯍꯥꯛꯅ ꯍꯥꯟꯅ ꯔꯤꯁꯥꯏꯟ ꯇꯧꯈ꯭ꯔꯕꯗꯤ, ꯆꯍꯤ ꯃꯉꯥꯒꯤ ꯁꯔꯠ ꯑꯗꯨꯝ ꯆꯠꯄ ꯌꯥꯏ꯫",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "ꯃꯄꯨꯡ ꯐꯥꯗꯕ ꯆꯍꯤ ꯀꯔꯝꯅ ꯃꯁꯤꯡ ꯊꯤꯒꯗꯒꯦ ꯀꯣꯗꯅ ꯃꯌꯦꯛ ꯁꯦꯡꯅ ꯍꯥꯏꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯁꯤ ꯑꯟꯗꯥꯖ ꯑꯣꯏꯅ ꯂꯧꯕꯤꯌꯨ꯫ ꯂꯃꯥꯏ ꯑꯁꯤꯗ ꯎꯠꯄ ꯇꯦꯛꯁ ꯃꯔꯨꯑꯣꯏꯕ ꯐꯜꯗꯅꯤ, ꯃꯁꯤꯡ ꯑꯁꯤꯗ ꯅꯠꯇꯦ꯫",
    "Contract ended, death, still working, government job":
        "ꯀꯟꯇ꯭ꯔꯥꯛꯠ ꯂꯣꯏꯕ, ꯁꯤꯕ, ꯍꯧꯖꯤꯛꯁꯨ ꯊꯕꯛ ꯇꯧꯔꯤ, ꯁꯔꯀꯥꯔꯒꯤ ꯊꯕꯛ",
    "DA and total pay. Can raise your gratuity":
        "DA ꯑꯃꯁꯨꯡ ꯑꯄꯨꯟꯕ ꯁꯦꯂꯥꯔꯤ꯫ ꯃꯁꯤꯅ ꯒ꯭ꯔꯇꯨꯏꯇꯤ ꯍꯦꯅꯒꯠꯍꯟꯕ ꯌꯥꯏ",
    "Salary, regime and age":
        "ꯁꯦꯂꯥꯔꯤ, ꯔꯦꯖꯤꯝ ꯑꯃꯁꯨꯡ ꯆꯍꯤ",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "ꯆꯍꯤ ꯑꯃꯗꯒꯤ ꯍꯟꯊꯕꯒꯤ ꯋꯥꯐꯝ ꯂꯦꯞꯄ ꯂꯩꯇꯔꯤ꯫ ꯐꯤꯛꯁ-ꯇꯔꯝ ꯂꯣꯏꯔꯕ ꯃꯇꯝꯗ ꯁꯦꯛꯁꯟ 53ꯅ ꯆꯍꯤ ꯃꯉꯥꯒꯤ ꯁꯔꯠ ꯂꯧꯊꯣꯛꯏ ꯑꯃꯁꯨꯡ ꯆꯍꯤ ꯑꯃꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯃꯇꯝ ꯑꯃꯇ ꯄꯟꯗꯦ꯫ ꯑꯗꯨꯕꯨ ꯁꯔꯀꯥꯔꯒꯤ ꯄ꯭ꯔꯦꯁ ꯅꯣꯠꯅ ꯍꯥꯏ ꯃꯗꯨꯗꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ “ꯆꯍꯤ ꯑꯃꯒꯤ ꯂꯦꯞꯇꯕ ꯊꯕꯛꯀꯤ ꯃꯇꯨꯡꯗ” ꯍꯧꯏ꯫ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯅ ꯌꯥꯗꯕ ꯌꯥꯏ; ꯃꯔꯝ ꯑꯗꯨ ꯏꯗꯨꯅ ꯄꯤꯅꯕ ꯍꯥꯏꯕꯤꯌꯨ꯫",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "ꯊꯕꯛ ꯇꯧꯕ ꯃꯇꯝ ꯆꯞ ꯆꯥꯅ: ꯆꯥꯎꯔꯥꯛꯅ $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "ꯁꯣꯁꯤꯑꯜ ꯁꯤꯛꯌꯨꯔꯤꯇꯤ ꯀꯣꯗ, 2020ꯅ ꯍꯥꯏ ꯃꯗꯨꯗꯤ ꯐꯤꯛꯁ-ꯇꯔꯝ ꯀꯟꯇ꯭ꯔꯥꯛꯇꯀꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ “ꯃꯇꯝꯒ ꯆꯥꯅꯕ ꯃꯑꯣꯡꯗ” ꯄꯤꯏ: ꯅꯍꯥꯛꯅ ꯊꯕꯛ ꯇꯧꯈꯤꯕ ꯃꯇꯝꯒ ꯆꯥꯅ꯫ ꯆꯞ ꯆꯥꯅ $1 ꯃꯁꯤꯡ ꯊꯤꯔꯕꯗ: $2 × 15 ÷ 26 × $3 ꯆꯍꯤ = $4$5꯫"),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "ꯊꯕꯛ ꯇꯧꯕ ꯃꯤ ꯑꯗꯨ ꯁꯤꯈ꯭ꯔꯕꯗꯤ, ꯁꯣꯁꯤꯑꯜ ꯁꯤꯛꯌꯨꯔꯤꯇꯤ ꯀꯣꯗ, 2020ꯅ ꯍꯥꯏ ꯃꯗꯨꯗꯤ ꯒ꯭ꯔꯇꯨꯏꯇꯤ “ꯃꯇꯝꯒ ꯆꯥꯅꯕ ꯃꯑꯣꯡꯗ” ꯄꯤꯏ: ꯊꯕꯛ ꯇꯧꯈꯤꯕ ꯃꯇꯝꯒ ꯆꯥꯅ꯫ ꯍꯛꯆꯥꯡ ꯁꯣꯛꯄꯒꯤꯗꯃꯛ ꯃꯁꯤꯅ ꯑꯁꯨꯝꯅ ꯍꯥꯏꯗꯦ꯫ ꯆꯞ ꯆꯥꯅ $1 ꯃꯁꯤꯡ ꯊꯤꯔꯕꯗ: $2 × 15 ÷ 26 × $3 ꯆꯍꯤ = $4$5꯫"),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", $1ꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯦꯟꯕ ꯂꯝꯕꯤꯗ ꯊꯝꯕ"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "ꯂꯃꯥꯏ ꯑꯁꯤꯒꯤ ꯃꯔꯨꯑꯣꯏꯕ ꯐꯜꯅ $1 ꯎꯠꯂꯤ, ꯃꯔꯃꯗꯤ ꯃꯁꯤꯅ ꯃꯄꯨꯡ ꯐꯥꯕ ꯆꯍꯤ ꯈꯛ ꯃꯁꯤꯡ ꯊꯤꯏ꯫"),
]
