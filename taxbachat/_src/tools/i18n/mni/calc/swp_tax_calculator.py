"""Manipuri page hi/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "ꯂꯥꯈ")   # ₹1.25 ꯂꯥꯈ
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    title=f"SWP ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ: ꯐꯟꯗꯗꯒꯤ ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯂꯧꯊꯣꯛꯄꯗ ꯇꯦꯛꯁ | {C.SITE_NAME}",
    desc="ꯃ꯭ꯌꯨꯆꯨꯑꯜ ꯐꯟꯗꯗꯒꯤ ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯂꯧꯊꯣꯛꯄ (SWP)ꯗ ꯒꯦꯟꯗ ꯈꯛ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯒꯦꯟ, ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯈꯨꯠꯇ ꯂꯦꯝꯂꯤꯕ ꯁꯦꯜ ꯌꯦꯡꯕꯤꯌꯨ, FDꯒ ꯆꯡꯗꯝꯅꯗꯨꯅ꯫"
         "",
    blurb="SWPꯒꯤ ꯂꯧꯊꯣꯛꯄ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯒꯦꯟ, ꯁꯣꯔꯠ-ꯇꯔꯝ ꯅꯠꯇ꯭ꯔꯒ ꯂꯣꯡ-ꯇꯔꯝ, ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯗ ꯈꯨꯠꯇ ꯂꯦꯝꯂꯤꯕ ꯁꯦꯜ, FDꯒ ꯆꯡꯗꯝꯅꯗꯨꯅ꯫",
    h1="SWP ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯁꯤꯁꯇꯦꯃꯦꯇꯤꯛ ꯋꯤꯗꯔꯥꯜ ꯄ꯭ꯂꯥꯟ (SWP)ꯗ ꯂꯧꯊꯣꯛꯄ ꯁꯦꯜ ꯄꯨꯝꯅꯃꯛꯇ ꯅꯠꯇꯦ, ꯃꯗꯨꯒꯤ ꯃꯅꯨꯡꯗꯒꯤ ꯒꯦꯟꯗ ꯈꯛ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫ ꯏꯟꯚꯦꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯜ, ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯂꯧꯊꯣꯛꯄ ꯑꯃꯁꯨꯡ ꯈꯟꯕ ꯔꯤꯇꯔꯟ ꯑꯃ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯑꯗꯨꯒ ꯄ꯭ꯂꯥꯟ ꯂꯣꯏꯗꯔꯤꯐꯥꯎꯕ ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯜ ꯂꯣꯏꯗꯔꯤꯐꯥꯎꯕ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯒꯦꯟ, ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯈꯨꯠꯇ ꯂꯛꯄ ꯁꯦꯜ ꯌꯦꯡꯕꯤꯌꯨ꯫"
         ""
         "",
    small=f"ꯔꯤꯇꯔꯟ ꯑꯗꯨ ꯅꯍꯥꯛꯅ ꯈꯟꯕꯅꯤ꯫ ꯇꯁꯦꯡꯕ ꯐꯟꯗꯀꯤ NAV ꯅꯨꯃꯤꯠ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯍꯣꯡꯂꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯂꯧꯊꯣꯛꯄ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯒꯦꯟ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ ꯇꯣꯉꯥꯟ ꯑꯣꯏꯒꯅꯤ꯫ {Y}ꯒꯤ ꯃꯇꯨꯡꯀꯤ ꯆꯍꯤꯁꯤꯡ "
          f"{Y}ꯒꯤ ꯔꯦꯠꯇ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ, ꯑꯗꯨꯒ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯃꯅꯕ ꯍꯥꯏꯅ ꯂꯧꯔꯤ꯫ ꯑꯦꯛꯁꯤꯠ ꯂꯣꯗ ꯑꯃꯁꯨꯡ STT ꯌꯥꯎꯗꯦ꯫ " + SHORT,
    secs=[("SWPꯗ ꯇꯦꯛꯁ ꯀꯔꯝꯅ ꯀꯛꯄꯒꯦ", [
        "ꯂꯧꯊꯣꯛꯄ ꯈꯨꯗꯤꯡꯃꯛ ꯌꯣꯟꯕ (ꯔꯦꯗꯦꯝꯞꯇꯤꯑꯣꯟ) ꯑꯃꯅꯤ: ꯅꯍꯥꯛꯇ ꯁꯦꯜ ꯄꯤꯅꯕ ꯐꯟꯗꯅ ꯅꯨꯃꯤꯠ ꯑꯗꯨꯒꯤ NAVꯗ ꯃꯊꯧ ꯇꯥꯕ ꯌꯨꯅꯤꯠꯁꯤꯡ ꯌꯣꯟꯂꯤ꯫ ꯌꯨꯅꯤꯠ × NAV "
        "= ꯅꯍꯥꯛꯅ ꯐꯡꯕ ꯁꯦꯜ꯫",
        "ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯑꯔꯤꯕ ꯌꯨꯅꯤꯠꯁꯤꯡ ꯑꯍꯟꯕꯗ ꯌꯣꯟꯂꯤ, ꯍꯥꯏꯕꯗꯤ ꯑꯍꯟꯕ ꯂꯩꯈꯤꯕ ꯑꯗꯨ ꯑꯍꯟꯕ ꯌꯣꯟꯂꯤ (Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 67(7)(c)). SIPꯗ "
        "ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯈꯨꯗꯤꯡꯃꯛ ꯇꯣꯉꯥꯟꯕ ꯂꯣꯠ ꯑꯃꯅꯤ꯫",
        "ꯂꯧꯊꯣꯛꯄ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯌꯣꯟꯈꯤꯕ ꯌꯨꯅꯤꯠꯁꯤꯡꯒꯤ ꯂꯩꯕ ꯃꯃꯜ ꯑꯗꯨ ꯅꯍꯥꯛ ꯃꯁꯥꯒꯤ ꯁꯦꯜ ꯍꯜꯂꯛꯄꯅꯤ; ꯃꯗꯨꯒꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫ ꯂꯦꯝꯂꯤꯕ ꯁꯔꯨꯛ ꯈꯛ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ "
        "(capital gain) ꯑꯣꯏꯔꯦ꯫",
        "ꯏꯛꯋꯤꯇꯤ-ꯑꯣꯔꯤꯌꯦꯟꯇꯦꯗ ꯐꯟꯗ: ꯊꯥ 12ꯗꯒꯤ ꯍꯦꯟꯅ ꯊꯝꯕ ꯌꯨꯅꯤꯠꯁꯤꯡ ꯂꯣꯡ-ꯇꯔꯝ꯫ ꯑꯇꯣꯞꯄ ꯍꯥꯏꯕꯔꯤꯗ ꯐꯟꯗ: ꯊꯥ 24ꯗꯒꯤ ꯍꯦꯟꯅ꯫ 1 ꯑꯦꯞꯔꯤꯜ 2023ꯗꯒꯤ "
        "ꯂꯩꯈꯤꯕ ꯗꯦꯠ ꯐꯟꯗ ꯌꯨꯅꯤꯠꯁꯤꯡ: ꯀꯌꯥ ꯃꯇꯝ ꯊꯝꯂꯕꯁꯨ ꯁꯣꯔꯠ-ꯇꯔꯝ (ꯁꯦꯛꯁꯟ 76).",
        f"ꯆꯍꯤꯒꯤ ꯒꯦꯟ ꯄꯨꯝꯅꯃꯛ ꯄꯨꯟꯁꯤꯟꯗꯨꯅ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯒꯤ ꯃꯊꯛꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ: ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗꯇ ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ {_ST}, ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ ꯆꯍꯤ ꯑꯃꯗ "
        f"{_EX}ꯗꯒꯤ ꯍꯦꯟꯕꯗ {_LT}; ꯑꯇꯣꯞꯄ ꯍꯥꯏꯕꯔꯤꯗ ꯐꯟꯗꯇ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠ ꯅꯠꯇ꯭ꯔꯒ {_LT}; ꯗꯦꯠ ꯐꯟꯗꯇ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠ꯫"]),
          ("SWPꯗ ꯇꯦꯛꯁ ꯀꯔꯤꯒꯤ ꯍꯟꯊꯕ ꯌꯥꯕꯒꯦ", [
        "ꯑꯍꯟꯕꯒꯤ ꯂꯧꯊꯣꯛꯄꯁꯤꯡꯗ ꯀꯌꯥ ꯅꯍꯥꯛ ꯃꯁꯥꯒꯤ ꯁꯦꯜ ꯑꯣꯏꯔꯤ: ꯌꯨꯅꯤꯠꯁꯤꯡ ꯈꯔ ꯈꯛ ꯍꯦꯡꯂꯕꯗꯤ ꯂꯧꯊꯣꯛꯄ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯑꯆꯧꯕ ꯁꯔꯨꯛ ꯑꯗꯨ ꯌꯣꯟꯈꯤꯕ ꯌꯨꯅꯤꯠꯁꯤꯡꯒꯤ "
        "ꯂꯩꯕ ꯃꯃꯜ ꯑꯣꯏꯔꯦ, ꯃꯗꯨꯒꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫",
        f"{_EX}ꯒꯤ ꯉꯝꯈꯩ ꯆꯍꯤ ꯑꯄꯨꯝꯕꯒꯤꯅꯤ: ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗ ꯑꯃꯁꯨꯡ ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔꯒꯤ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ, ꯄꯨꯟꯅ, ꯆꯍꯤ ꯑꯃꯗ {_EX} ꯐꯥꯎꯕ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫ "
        "ꯂꯧꯊꯣꯛꯄ 12ꯗ ꯌꯦꯟꯈꯠꯄ ꯑꯄꯤꯛꯄ SWP ꯑꯃ ꯃꯁꯤꯒꯤ ꯃꯅꯨꯡꯗ ꯂꯩꯕ ꯌꯥꯏ꯫",
        "FDꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯄꯨꯝꯅꯃꯛ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ, ꯅꯍꯥꯛꯅ ꯂꯧꯊꯣꯛꯂꯕꯁꯨ ꯂꯧꯊꯣꯛꯄꯁꯨ꯫ SWPꯗ ꯂꯧꯊꯣꯛꯄ ꯁꯦꯜꯒꯤ ꯒꯦꯟꯗ ꯈꯛ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫",
        f"ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗꯀꯤ ꯑꯍꯟꯕ ꯊꯥ 12 ꯃꯃꯜ ꯌꯥꯝꯂꯤ: ꯊꯥ 12 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯅ ꯊꯝꯕ ꯌꯨꯅꯤꯠꯁꯤꯡꯒꯤ ꯒꯦꯟꯗ {_ST} ꯇꯦꯛꯁ꯫ ꯏꯟꯚꯦꯁꯠ ꯇꯧꯈꯤꯕꯗꯒꯤ ꯊꯥ 12ꯒꯤ ꯃꯇꯨꯡꯗ SWP ꯍꯧꯔꯛꯄꯅ "
        "ꯃꯁꯤ ꯀꯟꯂꯤ꯫"]),
          ("ꯃꯁꯤꯗ ꯀꯔꯤ ꯌꯥꯎꯗꯕꯒꯦ", [
        "ꯇꯁꯦꯡꯕ NAV ꯅꯨꯃꯤꯠ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯍꯣꯡꯂꯤ; ꯃꯁꯤꯗ ꯔꯤꯇꯔꯟ ꯑꯗꯨ ꯅꯍꯥꯛꯅ ꯈꯟꯕꯅꯤ ꯑꯗꯨꯒ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯃꯅꯕ꯫",
        f"{Y}ꯒꯤ ꯃꯇꯨꯡꯀꯤ ꯇꯦꯛꯁ ꯅꯤꯌꯝꯁꯤꯡ ꯍꯧꯖꯤꯛ ꯈꯡꯗ꯭ꯔꯤ; ꯃꯇꯨꯡꯀꯤ ꯆꯍꯤꯁꯤꯡ {Y}ꯒꯤ ꯁ꯭ꯂꯥꯕ ꯑꯃꯁꯨꯡ ꯔꯦꯠꯇ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ꯫",
        "ꯑꯦꯛꯁꯤꯠ ꯂꯣꯗ, STT ꯑꯃꯁꯨꯡ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ, ꯑꯃꯁꯨꯡ ꯃꯃꯡꯀꯤ ꯆꯍꯤꯁꯤꯡꯗꯒꯤ ꯄꯨꯔꯛꯂꯕ ꯃꯡꯕ꯫",
        "1 ꯐꯦꯕꯔꯨꯋꯔꯤ 2018ꯒꯤ ꯃꯃꯡꯗ ꯂꯩꯈꯤꯕ ꯌꯨꯅꯤꯠꯁꯤꯡ (31 ꯖꯅꯋꯔꯤ 2018ꯒꯤ ꯃꯃꯜꯒꯤ ꯅꯤꯌꯝ), ꯑꯃꯁꯨꯡ 1 ꯑꯦꯞꯔꯤꯜ 2023ꯒꯤ ꯃꯃꯡꯗ ꯂꯩꯈꯤꯕ, ꯂꯣꯡ-ꯇꯔꯝ ꯊꯝꯈꯤꯕ "
        "ꯗꯦꯠ ꯌꯨꯅꯤꯠꯁꯤꯡ: ꯃꯁꯤꯁꯤꯡꯒꯤꯗꯃꯛ ꯏꯡꯂꯤꯁ ꯂꯃꯥꯏꯒꯤ ꯃ꯭ꯌꯨꯆꯨꯑꯜ ꯐꯟꯗ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯌꯦꯡꯕꯤꯌꯨ꯫",
        "TDS: ꯔꯦꯁꯤꯗꯦꯟꯠꯒꯤ ꯌꯣꯟꯕꯗ ꯐꯟꯗ ꯍꯥꯎꯁꯅ ꯇꯦꯛꯁ ꯀꯛꯇꯦ; ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯒꯤ ꯌꯣꯟꯕꯗ ꯁꯣꯔꯁꯇꯥꯗ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫"])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: ꯏꯟꯇꯔꯦꯁꯠ ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕ ꯔꯦꯠꯇ ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯍꯥꯞꯆꯤꯜꯂꯤ ꯑꯗꯨꯒ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ; TDS ꯌꯥꯎꯗꯦ꯫",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "ꯅꯍꯥꯛꯀꯤ ꯏꯟꯚꯦꯁꯠꯃꯦꯟꯠ", "Amount you invested": "ꯅꯍꯥꯛꯅ ꯏꯟꯚꯦꯁꯠ ꯇꯧꯈꯤꯕ ꯁꯦꯜ",
    "The total you put in, in rupees": "ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯈꯤꯕ ꯑꯄꯨꯟꯕ ꯁꯦꯜ, ꯔꯨꯄꯤꯌꯗ",
    "How you put it in": "ꯀꯔꯝꯅ ꯍꯥꯞꯆꯤꯟꯈꯤꯕꯒꯦ", "All at once": "ꯑꯃꯨꯛ ꯑꯃꯗ ꯄꯨꯝꯅꯃꯛ", "Monthly SIP": "ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ SIP",
    "A SIP splits the amount into equal monthly instalments": "SIPꯅ ꯁꯦꯜ ꯑꯗꯨ ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯃꯅꯕ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠꯇ ꯌꯦꯟꯈꯠꯂꯤ",
    "Invested on": "ꯏꯟꯚꯦꯁꯠ ꯇꯧꯈꯤꯕ ꯇꯔꯤꯛ", "For a SIP, the date of the first instalment": "SIPꯒꯤꯗꯃꯛ, ꯑꯍꯟꯕ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠꯀꯤ ꯇꯔꯤꯛ",
    "SIP instalments": "SIPꯒꯤ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠꯁꯤꯡ", "Only for a SIP: how many months it ran (1 to 120)": "SIPꯒꯤꯗꯃꯛ ꯈꯛ: ꯊꯥ ꯀꯌꯥ ꯆꯠꯈꯤꯕꯒꯦ (1ꯗꯒꯤ 120 ꯐꯥꯎꯕ)",
    "Type of fund": "ꯐꯟꯗꯀꯤ ꯃꯈꯜ",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "ꯐꯟꯗꯀꯤ ꯐꯑꯦꯛꯠꯁꯤꯠ ꯌꯦꯡꯕꯤꯌꯨ: ꯑꯥꯏꯟꯅ ꯐꯟꯗꯀꯤ ꯃꯤꯡꯅ ꯅꯠꯇꯦ, ꯃꯗꯨꯒꯤ ꯃꯅꯨꯡꯗ ꯂꯩꯕ ꯄꯣꯠꯁꯤꯡꯅ ꯂꯦꯞꯄꯤ",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "ꯏꯛꯋꯤꯇꯤ-ꯑꯣꯔꯤꯌꯦꯟꯇꯦꯗ ꯐꯟꯗ: ꯏꯟꯗꯤꯌꯥꯒꯤ ꯁꯦꯌꯔꯗ 65% ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ (ꯏꯛꯋꯤꯇꯤ, ꯏꯟꯗꯦꯛꯁ, ꯑꯦꯒꯔꯦꯁꯤꯚ ꯍꯥꯏꯕꯔꯤꯗ)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "ꯗꯦꯠ ꯐꯟꯗ: ꯗꯦꯠ ꯑꯃꯁꯨꯡ ꯃꯅꯤ ꯃꯥꯔꯀꯦꯠꯇ 65%ꯗꯒꯤ ꯍꯦꯟꯅ (specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "ꯑꯇꯣꯞꯄ ꯍꯥꯏꯕꯔꯤꯗ: ꯏꯟꯗꯤꯌꯥꯒꯤ ꯁꯦꯌꯔꯗ 65%ꯗꯒꯤ ꯍꯟꯊꯅ ꯑꯃꯁꯨꯡ ꯗꯦꯠꯇ 65%ꯗꯒꯤ ꯍꯦꯟꯅ ꯅꯠꯇꯦ",
    "The withdrawals": "ꯂꯧꯊꯣꯛꯄꯁꯤꯡ", "First withdrawal on": "ꯑꯍꯟꯕ ꯂꯧꯊꯣꯛꯄꯒꯤ ꯇꯔꯤꯛ",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "ꯃꯗꯨꯒꯤ ꯃꯇꯨꯡꯗ ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯅꯨꯃꯤꯠ ꯑꯗꯨꯃꯛꯇ ꯂꯧꯊꯣꯛꯂꯤ꯫ ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ: ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯀꯗꯕ ꯊꯥꯒꯤ 1 ꯇꯔꯤꯛ꯫",
    "Monthly withdrawal": "ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯂꯧꯊꯣꯛꯄ", "₹ taken out each month": "ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯂꯧꯊꯣꯛꯄ ₹",
    "For how many years": "ꯆꯍꯤ ꯀꯌꯥ ꯐꯥꯎꯕ", "Up to 40": "40 ꯐꯥꯎꯕ",
    "Assumed return a year, %": "ꯈꯟꯕ ꯆꯍꯤ ꯑꯃꯒꯤ ꯔꯤꯇꯔꯟ, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "ꯃꯁꯤ ꯈꯟꯕ ꯈꯛꯅꯤ, ꯐꯣꯡꯗꯣꯛꯄ ꯅꯠꯇꯦ: ꯐꯟꯗꯀꯤ ꯃꯃꯜ ꯍꯦꯟꯕ ꯍꯟꯊꯕ ꯑꯣꯏ꯫ 0 ꯌꯥꯏ; 50ꯗꯒꯤ ꯍꯦꯟꯕꯗꯤ 50 ꯑꯣꯏꯅ ꯂꯧꯔꯤ꯫",
    "Compare with a fixed deposit": "ꯐꯤꯛꯁꯗ ꯗꯤꯄꯣꯖꯤꯠ (FD)ꯒ ꯆꯡꯗꯝꯅꯕꯤꯌꯨ", "FD interest rate, % a year": "FDꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯔꯦꯠ, ꯆꯍꯤ ꯑꯃꯗ %",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "ꯑꯍꯟꯕ ꯂꯧꯊꯣꯛꯄꯒꯤ ꯇꯔꯤꯛꯇ ꯐꯟꯗꯀꯤ ꯃꯃꯜ FDꯗ ꯊꯝꯂꯒ, ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯂꯧꯊꯣꯛꯄ ꯃꯅꯕꯒ",
    "Your SWP, year by year": "ꯅꯍꯥꯛꯀꯤ SWP, ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛ",
    "Tax on a one-off redemption": "ꯑꯃꯨꯛ ꯑꯃꯒꯤ ꯌꯣꯟꯕ (ꯔꯦꯗꯦꯝꯞꯇꯤꯑꯣꯟ)ꯒꯤ ꯇꯦꯛꯁ",
    "FD, debt fund or arbitrage fund after tax": "ꯇꯦꯛꯁꯒꯤ ꯃꯇꯨꯡꯗ FD, ꯗꯦꯠ ꯐꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯑꯥꯔꯕꯤꯠꯔꯖ ꯐꯟꯗ",
    "Advance tax on the gains": "ꯒꯦꯟꯗ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "ꯏꯟꯚꯦꯁꯠ ꯇꯧꯈꯤꯕ ꯁꯦꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Add the date you invested (for a SIP, the first instalment).": "ꯏꯟꯚꯦꯁꯠ ꯇꯧꯈꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ (SIPꯒꯤꯗꯃꯛ, ꯑꯍꯟꯕ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠꯀꯤ).",
    "Enter the monthly withdrawal.": "ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯂꯧꯊꯣꯛꯄ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Enter for how many years you will withdraw.": "ꯆꯍꯤ ꯀꯌꯥ ꯐꯥꯎꯕ ꯂꯧꯊꯣꯛꯀꯅꯤ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Enter how many monthly SIP instalments you made.": "ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ SIP ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯀꯌꯥ ꯄꯤꯈꯤꯕꯒꯦ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 ꯐꯦꯕꯔꯨꯋꯔꯤ 2018ꯒꯤ ꯃꯃꯡꯀꯤ ꯂꯩꯕꯁꯤꯡ ꯃꯁꯤꯗ ꯌꯥꯎꯗꯦ: ꯃꯗꯨꯁꯤꯡꯗ 31 ꯖꯅꯋꯔꯤ 2018ꯒꯤ ꯃꯃꯜꯒꯤ ꯅꯤꯌꯝ ꯆꯠꯂꯤ꯫ ꯌꯨꯅꯤꯠ ꯑꯗꯨꯁꯤꯡꯒꯤꯗꯃꯛ ꯃ꯭ꯌꯨꯆꯨꯑꯜ ꯐꯟꯗ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯁꯤꯖꯤꯟꯅꯕꯤꯌꯨ꯫"
        "",
    "The first withdrawal must come after the date you invested.": "ꯑꯍꯟꯕ ꯂꯧꯊꯣꯛꯄ ꯑꯗꯨ ꯏꯟꯚꯦꯁꯠ ꯇꯧꯈꯤꯕ ꯇꯔꯤꯛꯀꯤ ꯃꯇꯨꯡꯗ ꯑꯣꯏꯒꯗꯕꯅꯤ꯫",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "ꯑꯍꯟꯕ ꯂꯧꯊꯣꯛꯄ ꯑꯗꯨ ꯉꯁꯤꯒꯤ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ ꯔꯦꯠ ꯍꯧꯔꯛꯈꯤꯕ 23 ꯖꯨꯂꯥꯏ 2024ꯒꯤ ꯃꯃꯡꯗ ꯂꯩ꯫ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯑꯁꯤ ꯇꯔꯤꯛ ꯑꯗꯨꯗꯒꯤ ꯂꯧꯊꯣꯛꯄꯒꯤꯗꯃꯛꯅꯤ꯫",
    "<em>No tax</em> on these withdrawals": "ꯂꯧꯊꯣꯛꯄ ꯑꯁꯤꯁꯤꯡꯗ <em>ꯇꯦꯛꯁ ꯂꯩꯇꯦ</em>",
    "No tax on these withdrawals": "ꯂꯧꯊꯣꯛꯄ ꯑꯁꯤꯁꯤꯡꯗ ꯇꯦꯛꯁ ꯂꯩꯇꯦ",
    "SWP from the fund: tax": "ꯐꯟꯗꯗꯒꯤ SWP: ꯇꯦꯛꯁ", "Taken out": "ꯂꯧꯊꯣꯛꯄ", "Left at the end": "ꯑꯀꯣꯟꯕꯗ ꯂꯦꯝꯂꯤꯕ",
    "Tax on interest": "ꯏꯟꯇꯔꯦꯁꯠꯀꯤ ꯇꯦꯛꯁ",
    "Withdrawals made": "ꯂꯧꯊꯣꯛꯄ ꯃꯇꯝ ꯀꯌꯥ", "Total withdrawn": "ꯑꯄꯨꯟꯕ ꯂꯧꯊꯣꯛꯄ", "Of which your money back": "ꯃꯗꯨꯗꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯁꯦꯜ ꯍꯜꯂꯛꯄ",
    "Of which gain": "ꯃꯗꯨꯗꯒꯤ ꯒꯦꯟ", "Short-term gains, all years": "ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ, ꯆꯍꯤ ꯄꯨꯝꯅꯃꯛ", "Long-term gains, all years": "ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ, ꯆꯍꯤ ꯄꯨꯝꯅꯃꯛ",
    "Tax, all years": "ꯇꯦꯛꯁ, ꯆꯍꯤ ꯄꯨꯝꯅꯃꯛ", "In hand after tax": "ꯇꯦꯛꯁꯒꯤ ꯃꯇꯨꯡꯗ ꯈꯨꯠꯇ", "Left in the fund at the end": "ꯑꯀꯣꯟꯕꯗ ꯐꯟꯗꯇ ꯂꯦꯝꯂꯤꯕ",
    "Withdrawn": "ꯂꯧꯊꯣꯛꯄ", "Your money back": "ꯅꯍꯥꯛꯀꯤ ꯁꯦꯜ ꯍꯜꯂꯛꯄ", "Short-term gain": "ꯁꯣꯔꯠ-ꯇꯔꯝ ꯒꯦꯟ", "Long-term gain": "ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ",
    "FD: tax on interest": "FD: ꯏꯟꯇꯔꯦꯁꯠꯀꯤ ꯇꯦꯛꯁ",
    "NAV path": "NAVꯒꯤ ꯆꯠꯄ", "Units bought": "ꯂꯩꯈꯤꯕ ꯌꯨꯅꯤꯠꯁꯤꯡ", "Value on the first withdrawal date": "ꯑꯍꯟꯕ ꯂꯧꯊꯣꯛꯄꯒꯤ ꯇꯔꯤꯛꯇ ꯃꯃꯜ",
    "Withdrawals": "ꯂꯧꯊꯣꯛꯄꯁꯤꯡ", "Less your money back": "ꯀꯛꯊꯣꯛꯄ: ꯅꯍꯥꯛꯀꯤ ꯁꯦꯜ ꯍꯜꯂꯛꯄ", "What the units sold cost": "ꯌꯣꯟꯈꯤꯕ ꯌꯨꯅꯤꯠꯁꯤꯡꯒꯤ ꯂꯩꯕ ꯃꯃꯜ",
    "Gains": "ꯒꯦꯟꯁꯤꯡ",
    "Extra tax on these gains on top of your other income, cess included": "ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯒꯤ ꯃꯊꯛꯇ ꯒꯦꯟ ꯑꯁꯤꯁꯤꯡꯗ ꯍꯦꯟꯕ ꯇꯦꯛꯁ, ꯁꯦꯁ ꯌꯥꯎꯅ",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% ꯔꯤꯇꯔꯟꯗ ꯒꯦꯟ ꯂꯩꯇꯦ: ꯂꯧꯊꯣꯛꯄ ꯈꯨꯗꯤꯡꯃꯛ ꯅꯍꯥꯛ ꯃꯁꯥꯒꯤ ꯁꯦꯜ ꯍꯜꯂꯛꯄꯅꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 ꯑꯦꯞꯔꯤꯜ 2023ꯗꯒꯤ ꯂꯩꯈꯤꯕ ꯗꯦꯠ ꯐꯟꯗ ꯌꯨꯅꯤꯠꯁꯤꯡꯗ</b> ꯀꯌꯥ ꯃꯇꯝ ꯊꯝꯂꯕꯁꯨ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ (Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 76).",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachatꯗꯒꯤ: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "ꯅꯍꯥꯛꯀꯤ ꯂꯧꯊꯣꯛꯄꯒꯤ ꯇꯦꯛꯁ: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "ꯅꯍꯥꯛꯅ ꯂꯧꯊꯣꯛꯄ $2ꯗ ꯑꯄꯨꯟꯕ $1 ꯂꯧꯊꯣꯛꯂꯤ; ꯃꯗꯨꯗꯒꯤ $3 ꯅꯍꯥꯛ ꯃꯁꯥꯒꯤ ꯁꯦꯜ ꯍꯜꯂꯛꯄꯅꯤ ꯑꯃꯁꯨꯡ $4 ꯒꯦꯟꯅꯤ꯫"),
    (r"^The tax is " + RATE + r" of what you take out\.$", "ꯇꯦꯛꯁ ꯑꯗꯨ ꯅꯍꯥꯛꯅ ꯂꯧꯊꯣꯛꯄ ꯁꯦꯜꯒꯤ $1 ꯑꯣꯏꯔꯦ꯫"),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1ꯒꯤ ꯂꯧꯊꯣꯛꯄꯒ ꯂꯣꯏꯅ ꯁꯦꯜ ꯂꯣꯏꯔꯦ꯫"),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1ꯒꯤ ꯑꯀꯣꯟꯕ ꯂꯧꯊꯣꯛꯄꯒꯤ ꯃꯇꯨꯡꯗ ꯐꯟꯗꯇ $2 ꯈꯔ ꯂꯦꯝꯂꯤ꯫"),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (ꯊꯥ 1)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 (ꯊꯥ $2)"),
    (r"^FD at " + RATE + r": tax$", "$1ꯗ FD: ꯇꯦꯛꯁ"),
    (r"^(\d+) \(money runs out\)$", "$1 (ꯁꯦꯜ ꯂꯣꯏꯔꯦ)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>ꯂꯧꯊꯣꯛꯄ $1ꯗ ꯊꯥ 12 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯅ ꯊꯝꯕ ꯌꯨꯅꯤꯠꯁꯤꯡ ꯌꯣꯟꯂꯤ</b>, ꯃꯗꯨꯁꯤꯡꯗ $2 ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫ ꯊꯥ 12ꯗꯒꯤ ꯍꯦꯟꯅ ꯊꯝꯕ ꯌꯨꯅꯤꯠꯁꯤꯡ ꯂꯣꯡ-ꯇꯔꯝ ꯑꯣꯏꯔꯦ꯫"),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>ꯂꯧꯊꯣꯛꯄ $1ꯗ ꯊꯥ 24 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯅ ꯊꯝꯕ ꯌꯨꯅꯤꯠꯁꯤꯡ ꯌꯣꯟꯂꯤ</b>, ꯃꯗꯨꯁꯤꯡꯗ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫ ꯍꯦꯟꯅ ꯃꯇꯝ ꯊꯝꯂꯕꯗꯤ ꯒꯦꯟꯗ $2 ꯇꯦꯛꯁ꯫"),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "ꯏꯛꯋꯤꯇꯤ ꯐꯟꯗ ꯑꯃꯁꯨꯡ ꯂꯤꯁꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯌꯔꯒꯤ ꯂꯣꯡ-ꯇꯔꯝ ꯒꯦꯟ, ꯄꯨꯟꯅ, ꯆꯍꯤ ꯑꯃꯗ $1 ꯐꯥꯎꯕ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫ ꯆꯍꯤ ꯑꯗꯨꯃꯛꯇ ꯌꯣꯟꯈꯤꯕ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯐꯟꯗꯀꯤ ꯒꯦꯟꯁꯤꯡꯅꯁꯨ ꯉꯝꯈꯩ ꯑꯁꯤꯃꯛꯇ ꯁꯤꯖꯤꯟꯅꯔꯤ꯫"),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>ꯃꯁꯤꯗ FDꯒꯤ ꯇꯦꯛꯁ ꯍꯟꯊꯔꯤ꯫</b> FDꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ, ꯃꯐꯝ ꯑꯗꯨꯗ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯑꯃꯁꯨꯡ ꯔꯤꯕꯦꯠ (ꯁꯦꯛꯁꯟ 156, ꯃꯃꯡꯗ 87A)ꯅ ꯃꯗꯨ ꯃꯡꯅꯍꯟꯕ ꯌꯥꯏ; "
     "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯔꯤꯕꯦꯠ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯀꯤ ꯇꯦꯛꯁ ꯈꯛꯇ ꯆꯠꯂꯤ (ꯁꯦꯛꯁꯟ 156(3)), ꯃꯔꯝ ꯑꯗꯨꯅ $1 ꯑꯃꯁꯨꯡ $2ꯒꯤ ꯒꯦꯟꯀꯤ ꯇꯦꯛꯁꯇ ꯆꯠꯇꯦ꯫"),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "ꯂꯧꯊꯣꯛꯄ ꯆꯍꯤ $1 ꯐꯥꯎꯕ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯦ, ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯑꯁꯤꯅ ꯍꯤꯁꯥꯕ ꯇꯧꯕ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯦꯟꯕ꯫"),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "ꯆꯍꯤ ꯑꯃꯗ $1%ꯗꯒꯤ ꯍꯦꯟꯕ ꯔꯤꯇꯔꯟ ꯇꯁꯦꯡꯕ ꯅꯠꯇꯦ; $2% ꯂꯧꯏ꯫"),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ $1 ꯐꯥꯎꯕꯒꯤ SIP ꯂꯧꯔꯤ; $2 ꯂꯧꯏ꯫"),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "ꯑꯍꯟꯕ ꯂꯧꯊꯣꯛꯄꯒꯤ ꯇꯔꯤꯛ ꯄꯤꯗꯦ: $1 ꯂꯧꯏ꯫"),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "ꯑꯍꯟꯕ ꯂꯧꯊꯣꯛꯄ SIPꯒꯤ ꯑꯀꯣꯟꯕ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ($1)ꯒꯤ ꯃꯇꯨꯡꯗ ꯑꯣꯏꯒꯗꯕꯅꯤ꯫"),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2ꯗ ꯌꯨꯅꯤꯠ ꯑꯃꯗ $1ꯗꯒꯤ ꯍꯧꯔꯛꯂꯤ ꯑꯗꯨꯒ ꯅꯨꯃꯤꯠ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯍꯤꯁꯥꯕꯇ ꯆꯍꯤ ꯑꯃꯗ $3 ꯍꯦꯟꯂꯤ"),
    (r"^All on " + _SD + r"$", "ꯄꯨꯝꯅꯃꯛ $1ꯗ"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2ꯒꯤ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ $1, $3ꯗꯒꯤ ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯑꯃ"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "ꯂꯧꯊꯣꯛꯄ $1, ꯈꯨꯗꯤꯡꯃꯛ $2 ꯐꯥꯎꯕ, ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯑꯔꯤꯕ ꯌꯨꯅꯤꯠꯁꯤꯡ ꯑꯍꯟꯕꯗ ꯌꯣꯟꯈꯤ"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "ꯁꯣꯔꯠ-ꯇꯔꯝ $1, ꯂꯣꯡ-ꯇꯔꯝ $2"),
    (r"^Tax for " + _Y2 + r"$", "$1ꯒꯤ ꯇꯦꯛꯁ"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1ꯒꯤ ꯁ꯭ꯂꯥꯕ ꯑꯃꯁꯨꯡ ꯔꯦꯠꯇ꯫ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯒꯤ ꯃꯊꯛꯇ ꯒꯦꯟ ꯑꯁꯤꯁꯤꯡꯗ ꯍꯦꯟꯕ ꯇꯦꯛꯁ, ꯁꯦꯁ ꯌꯥꯎꯅ"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "ꯔꯤꯇꯔꯟ ꯑꯗꯨ ꯅꯍꯥꯛꯅ ꯈꯟꯕꯅꯤ: ꯇꯁꯦꯡꯕ ꯐꯟꯗꯀꯤ NAV ꯅꯨꯃꯤꯠ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯍꯣꯡꯂꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯒꯦꯟ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ ꯇꯣꯉꯥꯟ ꯑꯣꯏꯒꯅꯤ꯫ $1ꯒꯤ ꯃꯇꯨꯡꯀꯤ ꯆꯍꯤꯁꯤꯡ $2ꯒꯤ ꯁ꯭ꯂꯥꯕ ꯑꯃꯁꯨꯡ ꯔꯦꯠꯇ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ, "
     "ꯑꯗꯨꯒ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯃꯅꯕ ꯍꯥꯏꯅ ꯂꯧꯔꯤ.$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "ꯑꯩꯒꯤ SWP: $1 ꯂꯧꯊꯣꯛꯂꯦ, ꯇꯦꯛꯁ ꯆꯍꯤ 1ꯗ ꯇꯦꯛꯁ $2."),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "ꯑꯩꯒꯤ SWP: $1 ꯂꯧꯊꯣꯛꯂꯦ, ꯇꯦꯛꯁ ꯆꯍꯤ $3ꯗ ꯇꯦꯛꯁ $2."),
]
