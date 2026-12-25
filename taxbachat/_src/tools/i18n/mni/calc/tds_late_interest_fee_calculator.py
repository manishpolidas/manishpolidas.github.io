"""Manipuri page hi/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS ꯊꯦꯡꯅꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯂꯦꯠ ꯐꯤ",
    title=f"TDS ꯊꯦꯡꯅꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯂꯦꯠ ꯐꯤ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ, ꯃꯤꯇꯩꯂꯣꯟꯗ | {C.SITE_NAME}",
    desc=f"TDS ꯊꯦꯡꯅ ꯀꯛꯈꯤꯕꯔ, ꯀꯛꯈꯤꯗꯕꯔ ꯅꯠꯇ꯭ꯔꯒ ꯊꯦꯡꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤꯕꯔ? ꯊꯥ ꯑꯃꯗ {_R1} ꯑꯃꯁꯨꯡ {_R15}ꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯊꯦꯡꯅ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯀꯤ "
         f"ꯅꯨꯃꯤꯠ ꯑꯃꯗ {_FEE}ꯒꯤ ꯐꯤ, ꯈꯣꯡꯊꯝ ꯈꯨꯗꯤꯡꯃꯛꯒ ꯂꯣꯏꯅ ꯌꯦꯡꯕꯤꯌꯨ꯫",
    blurb=f"TDS ꯊꯦꯡꯅ ꯀꯛꯄ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕꯗ ꯊꯥ ꯑꯃꯗ {_R1} ꯑꯃꯁꯨꯡ {_R15}ꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ, ꯑꯃꯁꯨꯡ ꯊꯦꯡꯅ ꯐꯥꯏꯜ ꯇꯧꯕ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯀꯤ ꯅꯨꯃꯤꯠ ꯑꯃꯗ {_FEE}ꯒꯤ ꯐꯤ꯫",
    h1="TDS ꯊꯦꯡꯅꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯂꯦꯠ ꯐꯤ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔ, ꯕꯤꯖꯤꯅꯦꯁ, ꯚꯥꯔꯥꯗ TDS ꯀꯛꯄ ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯂꯩꯕ ꯃꯤꯒꯤꯗꯃꯛ꯫ TDSꯒꯤ ꯁꯦꯜ, ꯃꯗꯨ ꯀꯛꯀꯗꯕ ꯇꯔꯤꯛ, ꯅꯍꯥꯛꯅ ꯀꯔꯝꯕ ꯃꯇꯝꯗ ꯀꯛꯈꯤꯕꯒꯦ ꯑꯃꯁꯨꯡ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯀꯔꯝꯕ ꯃꯇꯝꯗ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕꯒꯦ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯊꯦꯡꯅꯕꯒꯤ ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯂꯦꯠ ꯐꯤ, ꯍꯤꯁꯥꯕꯀꯤ ꯈꯣꯡꯊꯝ ꯈꯨꯗꯤꯡꯃꯛꯒ ꯂꯣꯏꯅ ꯌꯦꯡꯕꯤꯌꯨ꯫"
         ""
         "",
    small="1 ꯑꯦꯞꯔꯤꯜ 2026ꯗꯒꯤ ꯄꯤꯒꯗꯕ TDSꯒꯤꯗꯃꯛ, Income-tax Act, 2025ꯒꯤ ꯃꯈꯗ, ꯁꯔꯀꯥꯔ ꯑꯣꯐꯤꯁ ꯅꯠꯇꯕ ꯄꯤꯕ ꯃꯤ ꯑꯃꯒꯤꯗꯃꯛ꯫ TDSꯒꯤ ꯁꯦꯜ ꯑꯃ, ꯑꯃꯨꯛ ꯑꯃꯗ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕ꯫ ꯏꯟꯇꯔꯦꯁꯠ ꯍꯥꯞꯆꯤꯟꯕ TDS ꯁꯦꯜꯗ, ꯅꯛꯅꯕ ꯔꯨꯄꯤꯌ ꯐꯥꯎꯕ꯫ ꯃꯁꯤ ꯋꯔꯛꯁꯤꯠ (worksheet) ꯑꯃꯅꯤ: ꯅꯤꯖꯕ ꯁꯦꯜ ꯑꯗꯨ TRACESꯇ TDSꯒꯤ ꯄ꯭ꯔꯣꯁꯦꯁꯤꯡꯅ ꯂꯦꯞꯄꯤ꯫ "
          ""
          "" + SHORT,
    secs=[("ꯀꯔꯤ ꯀꯛꯄꯒꯦ, ꯑꯃꯁꯨꯡ ꯀꯔꯝꯕ ꯃꯇꯝꯗꯒꯤ", [
        f"TDS ꯀꯛꯈꯤꯗꯦ, ꯅꯠꯇ꯭ꯔꯒ ꯊꯦꯡꯅ ꯀꯛꯈꯤ: ꯀꯛꯀꯗꯕ ꯇꯔꯤꯛꯗꯒꯤ ꯀꯛꯈꯤꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ, ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛ ꯅꯠꯇ꯭ꯔꯒ ꯊꯥꯒꯤ ꯁꯔꯨꯛ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ {_R1} ꯏꯟꯇꯔꯦꯁꯠ "
        "(ꯁꯦꯛꯁꯟ 398(3)(a)(i), ꯑꯔꯤꯕ 201(1A)(i)).",
        f"ꯀꯛꯈꯤ, ꯑꯗꯨꯕꯨ ꯊꯦꯡꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤ: ꯀꯛꯈꯤꯕ ꯇꯔꯤꯛꯗꯒꯤ (ꯗꯤꯄꯣꯖꯤꯠꯀꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛꯗꯒꯤ ꯅꯠꯇꯦ) ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ, ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛ ꯅꯠꯇ꯭ꯔꯒ ꯊꯥꯒꯤ "
        f"ꯁꯔꯨꯛ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ {_R15} ꯏꯟꯇꯔꯦꯁꯠ (ꯁꯦꯛꯁꯟ 398(3)(a)(ii), ꯑꯔꯤꯕ 201(1A)(ii)).",
        f"ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯊꯦꯡꯅ ꯐꯥꯏꯜ ꯇꯧꯈꯤ: ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛꯀꯤ ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯄ ꯅꯨꯃꯤꯠꯗꯒꯤ ꯐꯥꯏꯜ ꯇꯧꯕ ꯅꯨꯃꯤꯠ ꯐꯥꯎꯕ ꯅꯨꯃꯤꯠ ꯑꯃꯗ {_FEE}, ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯀꯤ TDS ꯐꯥꯎꯕ ꯈꯛ (ꯁꯦꯛꯁꯟ 427, ꯑꯔꯤꯕ 234E).",
        "ꯏꯟꯇꯔꯦꯁꯠ ꯑꯁꯤ ꯁꯤꯝꯄꯜ ꯏꯟꯇꯔꯦꯁꯠꯅꯤ꯫ TDS ꯑꯃꯗ ꯁꯔꯨꯛ ꯑꯅꯤꯃꯛ ꯀꯛꯄ ꯌꯥꯏ꯫ ꯏꯟꯇꯔꯦꯁꯠ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯐꯥꯏꯜ ꯇꯧꯕꯒꯤ ꯃꯃꯡꯗ ꯄꯤꯒꯗꯕꯅꯤ (ꯁꯦꯛꯁꯟ 398(3)(b)), "
        "ꯑꯗꯨꯒ ꯐꯤꯁꯨ (ꯁꯦꯛꯁꯟ 427(2)(b))."]),
          ("ꯁꯤꯖꯤꯟꯅꯕ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛꯁꯤꯡ", [
        "ꯗꯤꯄꯣꯖꯤꯠ, Form 138, 140, 144: ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯄ ꯊꯥꯒꯤ 7 ꯇꯔꯤꯛ ꯐꯥꯎꯕ; ꯃꯥꯔꯆꯇ ꯀꯛꯈ꯭ꯔꯕ TDS 30 ꯑꯦꯞꯔꯤꯜ ꯐꯥꯎꯕ (Income-tax Rules, 2026ꯒꯤ ꯅꯤꯌꯝ 218(2)).",
        "ꯗꯤꯄꯣꯖꯤꯠ ꯑꯃꯁꯨꯡ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ, Form 141: ꯀꯛꯈꯤꯕ ꯊꯥ ꯂꯣꯏꯕꯗꯒꯤ ꯅꯨꯃꯤꯠ 30ꯒꯤ ꯃꯅꯨꯡꯗ (ꯅꯤꯌꯝ 218(3) ꯑꯃꯁꯨꯡ 219(5)).",
        "ꯊꯥ ꯑꯍꯨꯝꯒꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ, Form 138, 140, 144: 31 ꯖꯨꯂꯥꯏ (ꯑꯦꯞꯔꯤꯜꯗꯒꯤ ꯖꯨꯟ), 31 ꯑꯣꯛꯇꯣꯕꯔ (ꯖꯨꯂꯥꯏꯗꯒꯤ ꯁꯦꯞꯇꯦꯝꯕꯔ), 31 ꯖꯅꯋꯔꯤ (ꯑꯣꯛꯇꯣꯕꯔꯗꯒꯤ ꯗꯤꯁꯦꯝꯕꯔ), 31 ꯃꯦ (ꯖꯅꯋꯔꯤꯗꯒꯤ ꯃꯥꯔꯆ) (ꯅꯤꯌꯝ 219(4))."
        "",
        "ꯊꯦꯡꯅ ꯀꯛꯈꯤꯔꯕꯗꯤ ꯗꯤꯄꯣꯖꯤꯠ ꯑꯃꯁꯨꯡ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯀꯤ ꯇꯔꯤꯛꯁꯤꯡ ꯅꯍꯥꯛꯅ ꯇꯁꯦꯡꯅ ꯀꯛꯈꯤꯕ ꯊꯥꯗꯒꯤ ꯆꯠꯂꯤ; ꯀꯩꯗꯧꯅꯨꯡꯗ ꯀꯛꯈꯤꯗꯔꯕꯗꯤ TDS ꯄꯤꯒꯗꯕ ꯊꯥꯗꯒꯤ꯫ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯀꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯇꯣꯉꯥꯟ ꯑꯣꯏꯔꯕꯗꯤ, ꯈꯨꯗꯝ ꯑꯣꯏꯅ ꯍꯦꯡꯍꯜꯂꯕꯗꯤ, ꯃꯗꯨ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫"
        ""]),
          ("ꯊꯥꯁꯤꯡ ꯀꯔꯝꯅ ꯄꯨꯟꯁꯤꯟꯕꯒꯦ", [
        "ꯊꯥꯒꯤ ꯁꯔꯨꯛ ꯑꯗꯨ ꯊꯥ ꯑꯄꯨꯝꯕꯅꯤ: ꯁꯦꯛꯁꯟ 398(3)(a)ꯗ “every month or part of a month” ꯏꯔꯤ, ꯑꯃꯁꯨꯡ ꯅꯤꯌꯝ 269(b)ꯗ “any fraction of a month shall be deemed to be a full month” ꯏꯔꯤ꯫"
        "",
        "ꯀꯅꯥꯒꯤ ꯊꯥꯅꯣ ꯍꯥꯏꯕ ꯋꯍꯩꯅ ꯂꯦꯞꯄꯗꯦ꯫ ꯄꯥꯕ ꯑꯃꯗ ꯃꯇꯝ ꯑꯗꯨ ꯈꯨꯗꯗꯣꯛꯄ ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔ ꯊꯥ ꯄꯨꯝꯅꯃꯛ ꯂꯧꯔꯤ: 31 ꯃꯦꯗ ꯄꯤꯒꯗꯕ, 1 ꯖꯨꯟꯗ ꯀꯛꯈꯤꯕꯗꯤ ꯊꯥ 2. ꯑꯇꯣꯞꯄ ꯑꯃꯗ ꯍꯧꯔꯛꯄ ꯇꯔꯤꯛꯗꯒꯤ ꯊꯥ ꯄꯨꯟꯁꯤꯜꯂꯤ: 31 ꯃꯦꯗꯒꯤ 1 ꯖꯨꯟ ꯐꯥꯎꯕ ꯊꯥ 1. ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯅꯍꯥꯛꯅ ꯑꯇꯣꯞꯄ ꯑꯗꯨ ꯈꯟꯗ꯭ꯔꯕꯗꯤ ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔ ꯊꯥ ꯂꯧꯔꯤ, ꯑꯗꯨꯒ ꯑꯇꯣꯞꯄ ꯄꯥꯕꯒꯤ ꯃꯍꯩꯁꯨ ꯎꯠꯂꯤ꯫ ꯅꯍꯥꯛꯀꯤ ꯑꯀꯥꯎꯟꯇꯦꯟꯠ ꯅꯠꯇ꯭ꯔꯒ TRACESꯒꯤ ꯗꯤꯐꯣꯜꯠ ꯁꯥꯔꯥꯝꯁꯇ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫"
        ""
        ""
        "",
        "ꯔꯧꯟꯗ ꯇꯧꯕ: ꯅꯤꯌꯝ 269(c)ꯒꯤ “payable by the assessee” ꯏꯟꯇꯔꯦꯁꯠꯀꯤꯗꯃꯛ ꯁꯦꯜ ꯑꯗꯨ ₹100ꯒꯤ ꯃꯅꯕ ꯃꯁꯤꯡ ꯐꯥꯎꯕ ꯃꯈꯗ ꯊꯈꯜꯂꯤ꯫ TDSꯒꯤ ꯄ꯭ꯔꯣꯁꯦꯁꯤꯡꯅ ꯃꯁꯤ ꯄꯤꯕ ꯃꯤꯗ ꯆꯠꯅꯕꯔ ꯆꯨꯝꯅ ꯈꯡꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯁꯦꯜ ꯑꯄꯨꯝꯕꯗ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ ꯑꯗꯨꯒ ꯇꯣꯉꯥꯟꯂꯕꯗꯤ ꯔꯧꯟꯗ ꯇꯧꯈꯔꯕ ꯃꯁꯤꯡ ꯅꯣꯠꯇ ꯎꯠꯂꯤ꯫"
        ""
        "",
        "ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯊꯦꯡꯅ ꯐꯥꯏꯜ ꯇꯧꯕꯗ ꯑꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔ (Assessing Officer)ꯅ ₹10,000ꯗꯒꯤ ₹1,00,000 ꯐꯥꯎꯕ ꯄꯦꯅꯜꯇꯤꯁꯨ ꯀꯛꯄ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 461, ꯑꯔꯤꯕ 271H); TDS, ꯐꯤ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ ꯄꯤꯗꯨꯅ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛꯀꯤ ꯊꯥ ꯑꯃꯒꯤ ꯃꯅꯨꯡꯗ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯐꯥꯏꯜ ꯇꯧꯕꯗꯤ ꯊꯦꯡꯅꯕꯒꯤ ꯄꯦꯅꯜꯇꯤ ꯂꯩꯇꯦ꯫"
        ""
        "",
        "1 ꯑꯦꯞꯔꯤꯜ 2026ꯒꯤ ꯃꯃꯡꯗ ꯄꯤꯒꯗꯕ TDS (ꯄꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯀ꯭ꯔꯦꯗꯤꯠ, ꯑꯍꯟꯕ ꯂꯛꯄ ꯑꯗꯨ, 31 ꯃꯥꯔꯆ 2026 ꯅꯠꯇ꯭ꯔꯒ ꯃꯗꯨꯒꯤ ꯃꯃꯡꯗ)ꯗ 1961ꯒꯤ Act ꯆꯠꯂꯤ (ꯁꯦꯛꯁꯟ 201(1A) ꯑꯃꯁꯨꯡ 234E)."
        ""])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "ꯈꯨꯗꯗꯣꯛꯄ ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔ ꯊꯥ", "months from the start date": "ꯍꯧꯔꯛꯄ ꯇꯔꯤꯛꯗꯒꯤ ꯊꯥ",
    "calendar months": "ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔ ꯊꯥ", "months counted from the start date": "ꯍꯧꯔꯛꯄ ꯇꯔꯤꯛꯗꯒꯤ ꯄꯨꯟꯁꯤꯟꯕ ꯊꯥ",
    "for deducting late": "ꯊꯦꯡꯅ ꯀꯛꯄꯒꯤ", "for not deducting": "ꯀꯛꯈꯤꯗꯕꯒꯤ", "for depositing late": "ꯊꯦꯡꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕꯒꯤ",
    "late fee": "ꯂꯦꯠ ꯐꯤ",
    ", the date you deducted it": " (ꯅꯍꯥꯛꯅ ꯀꯛꯈꯤꯕ ꯅꯨꯃꯤꯠ)", ", the date you deposited it": " (ꯅꯍꯥꯛꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤꯕ ꯅꯨꯃꯤꯠ)",
    ", the date of the payee’s return (398(3)(c))": " (ꯐꯡꯕ ꯃꯤꯒꯤ ꯔꯤꯇꯔꯟꯀꯤ ꯇꯔꯤꯛ, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDSꯒꯤ ꯁꯦꯜ",
    "The tax that should have been deducted on this payment": "ꯄꯤꯕ ꯁꯦꯜ ꯑꯁꯤꯗ ꯀꯛꯀꯗꯕ ꯇꯦꯛꯁ",
    "Date it should have been deducted": "ꯀꯛꯀꯗꯕ ꯇꯔꯤꯛ",
    "The date you paid or credited the amount, whichever came first": "ꯅꯍꯥꯛꯅ ꯁꯦꯜ ꯄꯤꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯑꯀꯥꯎꯟꯠꯇ ꯍꯥꯞꯆꯤꯟꯈꯤꯕ ꯇꯔꯤꯛ, ꯑꯍꯟꯕ ꯂꯛꯄ ꯑꯗꯨ",
    "Did you deduct it?": "ꯅꯍꯥꯛꯅ ꯀꯛꯈꯤꯕꯔ?", "Yes, late": "ꯍꯣꯌ, ꯊꯦꯡꯅ", "Yes, on time": "ꯍꯣꯌ, ꯃꯇꯝꯗ", "No, not deducted": "ꯅꯠꯇꯦ, ꯀꯛꯈꯤꯗꯦ",
    "Date you actually deducted it": "ꯅꯍꯥꯛꯅ ꯇꯁꯦꯡꯅ ꯀꯛꯈꯤꯕ ꯇꯔꯤꯛ", "Only if you deducted it late": "ꯊꯦꯡꯅ ꯀꯛꯈꯤꯔꯕꯗꯤ ꯈꯛ",
    "Date you deposited it": "ꯅꯍꯥꯛꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤꯕ ꯇꯔꯤꯛ", "Or the day you plan to deposit it": "ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯅꯤꯡꯒꯤꯕ ꯅꯨꯃꯤꯠ",
    "The statement": "ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ", "Statement or return": "ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯅꯠꯇ꯭ꯔꯒ ꯔꯤꯇꯔꯟ",
    "This also sets the deposit due date": "ꯃꯁꯤꯅ ꯗꯤꯄꯣꯖꯤꯠꯀꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛꯁꯨ ꯂꯦꯞꯄꯤ",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: ꯊꯥ ꯑꯍꯨꯝꯒꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ, ꯔꯦꯁꯤꯗꯦꯟꯠꯁꯤꯡꯗ ꯄꯤꯕ (ꯑꯔꯤꯕ 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: ꯊꯥ ꯑꯍꯨꯝꯒꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ, ꯁꯦꯂꯥꯔꯤ (ꯑꯔꯤꯕ 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: ꯊꯥ ꯑꯍꯨꯝꯒꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ, ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯁꯤꯡꯗ ꯄꯤꯕ (ꯑꯔꯤꯕ 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: ꯆꯂꯥꯟ-ꯀꯝ-ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ, ꯃꯤ ꯑꯃꯅ ꯂꯩꯕ ꯚꯥꯔꯥ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯔꯣꯄꯔꯇꯤ, 194M ꯄꯤꯕ, ꯀ꯭ꯔꯤꯞꯇꯣ",
    "Due date of the statement": "ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯀꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ",
    "Blank: worked out from the Rules for the quarter or month of deduction": "ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ: ꯀꯛꯈꯤꯕ ꯊꯥ ꯑꯍꯨꯝ ꯅꯠꯇ꯭ꯔꯒ ꯊꯥꯗꯒꯤ ꯅꯤꯌꯝꯁꯤꯡꯒꯤ ꯃꯇꯨꯡꯗ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ",
    "Date you filed it": "ꯅꯍꯥꯛꯅ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯇꯔꯤꯛ",
    "Or the day you plan to file it. Blank: no late fee is worked out": "ꯅꯠꯇ꯭ꯔꯒ ꯐꯥꯏꯜ ꯇꯧꯅꯤꯡꯒꯤꯕ ꯅꯨꯃꯤꯠ꯫ ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ: ꯂꯦꯠ ꯐꯤ ꯍꯤꯁꯥꯕ ꯇꯧꯗꯦ",
    "TDS in the whole statement": "ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯑꯄꯨꯝꯕꯒꯤ TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "ꯐꯤ ꯃꯁꯤꯗꯒꯤ ꯍꯦꯟꯕ ꯌꯥꯗꯦ꯫ ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ: ꯃꯊꯛꯀꯤ TDSꯒꯤ ꯁꯦꯜ",
    "Counting months, and the payee’s own return": "ꯊꯥ ꯄꯨꯟꯁꯤꯟꯕ, ꯑꯃꯁꯨꯡ ꯐꯡꯕ ꯃꯤꯒꯤ ꯃꯁꯥꯒꯤ ꯔꯤꯇꯔꯟ",
    "Count part of a month as": "ꯊꯥꯒꯤ ꯁꯔꯨꯛ ꯑꯗꯨ ꯀꯔꯝꯅ ꯂꯧꯒꯦ",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "Actꯅ “every month or part of a month” ꯍꯥꯏ, ꯑꯗꯨꯕꯨ ꯀꯅꯥꯒꯤ ꯊꯥꯅꯣ ꯍꯥꯏꯗꯦ꯫ ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔ ꯊꯥꯅ ꯃꯅꯕ ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯕ ꯄꯤꯔꯤ꯫",
    "Each calendar month touched": "ꯈꯨꯗꯗꯣꯛꯄ ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔ ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛ", "Months from the start date": "ꯍꯧꯔꯛꯄ ꯇꯔꯤꯛꯗꯒꯤ ꯊꯥ",
    "Payee filed their return on": "ꯐꯡꯕ ꯃꯤꯅ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯅꯨꯃꯤꯠ",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "ꯅꯍꯥꯛꯅ ꯀꯛꯈꯤꯗꯔꯕꯗꯤ, ꯐꯡꯕ ꯃꯤꯅ ꯐꯥꯏꯜ ꯇꯧꯈꯔꯕꯗꯤ, ꯏꯟꯀꯝ ꯑꯁꯤ ꯂꯧꯔꯒ ꯇꯦꯛꯁ ꯄꯤꯈꯔꯕꯗꯤ, ꯑꯗꯨꯒ ꯑꯀꯥꯎꯟꯇꯦꯟꯠ ꯑꯃꯅ Form 149ꯗ ꯁꯦꯔꯇꯤꯐꯥꯏ ꯇꯧꯔꯕꯗꯤ ꯈꯛ",
    "Interest and fee on this TDS": "TDS ꯑꯁꯤꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯐꯤ",
    "Keep a TDS ledger for the year": "ꯆꯍꯤ ꯑꯃꯒꯤ TDS ꯂꯦꯖꯔ ꯊꯝꯕꯤꯌꯨ", "Check the TDS rate and limit": "TDSꯒꯤ ꯔꯦꯠ ꯑꯃꯁꯨꯡ ꯉꯝꯈꯩ ꯌꯦꯡꯕꯤꯌꯨ",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "ꯔꯦꯠꯁꯤꯡ ꯂꯣꯗ ꯑꯣꯏꯗꯦ꯫ ꯂꯃꯥꯏ ꯑꯁꯤ ꯑꯃꯨꯛ ꯍꯟꯅ ꯍꯡꯗꯣꯛꯄꯤꯌꯨ꯫",
    "Enter the TDS amount and the date it should have been deducted.": "TDSꯒꯤ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯃꯗꯨ ꯀꯛꯀꯗꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "The TDS amount can’t be below zero.": "TDSꯒꯤ ꯁꯦꯜ ꯃꯥꯏꯅꯁ ꯑꯣꯏꯕ ꯌꯥꯗꯦ꯫",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS ꯀꯛꯀꯗꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯅꯍꯥꯛꯅ ꯁꯦꯜ ꯄꯤꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯑꯀꯥꯎꯟꯠꯇ ꯍꯥꯞꯆꯤꯟꯈꯤꯕ ꯇꯔꯤꯛ, ꯑꯍꯟꯕ ꯂꯛꯄ ꯑꯗꯨ꯫",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "ꯅꯍꯥꯛꯅ ꯇꯁꯦꯡꯅ TDS ꯀꯛꯈꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯅꯠꯇ꯭ꯔꯒ “ꯍꯣꯌ, ꯃꯇꯝꯗ” ꯅꯠꯇ꯭ꯔꯒ “ꯅꯠꯇꯦ, ꯀꯛꯈꯤꯗꯦ” ꯈꯟꯕꯤꯌꯨ꯫",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "ꯀꯛꯈꯤꯕ ꯇꯔꯤꯛ ꯃꯗꯨ ꯀꯛꯀꯗꯕ ꯇꯔꯤꯛꯀꯤ ꯃꯃꯡꯗ ꯑꯣꯏꯕ ꯌꯥꯗꯦ꯫ ꯃꯃꯡꯗ ꯀꯛꯈꯤꯔꯕꯗꯤ “ꯍꯣꯌ, ꯃꯇꯝꯗ” ꯈꯟꯕꯤꯌꯨ꯫",
    "Enter the date you deposited the TDS, or the day you plan to.": "ꯅꯍꯥꯛꯅ TDS ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤꯕ ꯇꯔꯤꯛ, ꯅꯠꯇ꯭ꯔꯒ ꯇꯧꯅꯤꯡꯒꯤꯕ ꯅꯨꯃꯤꯠ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "The deposit date can’t be before the date you deducted the TDS.": "ꯗꯤꯄꯣꯖꯤꯠꯀꯤ ꯇꯔꯤꯛ TDS ꯀꯛꯈꯤꯕ ꯇꯔꯤꯛꯀꯤ ꯃꯃꯡꯗ ꯑꯣꯏꯕ ꯌꯥꯗꯦ꯫",
    "The deposit date can’t be before the date the TDS should have been deducted.": "ꯗꯤꯄꯣꯖꯤꯠꯀꯤ ꯇꯔꯤꯛ TDS ꯀꯛꯀꯗꯕ ꯇꯔꯤꯛꯀꯤ ꯃꯃꯡꯗ ꯑꯣꯏꯕ ꯌꯥꯗꯦ꯫",
    "No interest or fee <em>on these dates</em>": "<em>ꯇꯔꯤꯛ ꯑꯁꯤꯁꯤꯡꯗ</em> ꯏꯟꯇꯔꯦꯁꯠ ꯅꯠꯇ꯭ꯔꯒ ꯐꯤ ꯂꯩꯇꯦ",
    "No interest or fee on these dates": "ꯇꯔꯤꯛ ꯑꯁꯤꯁꯤꯡꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯅꯠꯇ꯭ꯔꯒ ꯐꯤ ꯂꯩꯇꯦ",
    "No interest or fee on these dates.": "ꯇꯔꯤꯛ ꯑꯁꯤꯁꯤꯡꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯅꯠꯇ꯭ꯔꯒ ꯐꯤ ꯂꯩꯇꯦ꯫",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS ꯃꯇꯝꯗ ꯀꯛꯈꯤ ꯑꯃꯁꯨꯡ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤ, ꯑꯗꯨꯒ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯐꯥꯏꯜ ꯇꯧꯈꯤ꯫",
    "TDS deducted and deposited on time.": "TDS ꯃꯇꯝꯗ ꯀꯛꯈꯤ ꯑꯃꯁꯨꯡ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤ꯫",
    "Late statement fee": "ꯊꯦꯡꯅ ꯐꯥꯏꯜ ꯇꯧꯕ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯀꯤ ꯐꯤ", "Days late": "ꯅꯨꯃꯤꯠ ꯀꯌꯥ ꯊꯦꯡꯅꯈꯤꯕꯒꯦ", "Not entered": "ꯍꯥꯞꯆꯤꯟꯗ꯭ꯔꯤ",
    "Deposit was due by": "ꯗꯤꯄꯣꯖꯤꯠꯀꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ", "Statement was due by": "ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯀꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯐꯥꯏꯜ ꯇꯧꯕꯒꯤ ꯃꯃꯡꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯄꯤꯕꯤꯌꯨ (ꯁꯦꯛꯁꯟ 398(3)(b)). ꯂꯦꯠ ꯐꯤ ꯂꯩꯕꯔ ꯌꯦꯡꯅꯕ ꯐꯥꯏꯜ ꯇꯧꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Should have been deducted on": "ꯀꯛꯀꯗꯕ ꯅꯨꯃꯤꯠ", "The date of payment or credit, whichever came first": "ꯄꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯀ꯭ꯔꯦꯗꯤꯠꯀꯤ ꯇꯔꯤꯛ, ꯑꯍꯟꯕ ꯂꯛꯄ ꯑꯗꯨ",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "ꯊꯦꯡꯅ ꯀꯛꯄꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ, 398(3)(a)(i), ꯑꯔꯤꯕ 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "ꯀꯛꯈꯤꯗꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ, 398(3)(a)(i), ꯑꯔꯤꯕ 201(1A)",
    "Deducted on time, so nothing is charged": "ꯃꯇꯝꯗ ꯀꯛꯈꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯀꯔꯤ ꯑꯃꯇ ꯀꯛꯇꯦ",
    "Deposit due date": "ꯗꯤꯄꯣꯖꯤꯠꯀꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ",
    "The 7th of the next month after you deducted it (rule 218)": "ꯅꯍꯥꯛꯅ ꯀꯛꯈꯤꯕ ꯊꯥꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯄ ꯊꯥꯒꯤ 7 ꯇꯔꯤꯛ (ꯅꯤꯌꯝ 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "TDS ꯄꯤꯒꯗꯕ ꯊꯥꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯄ ꯊꯥꯒꯤ 7 ꯇꯔꯤꯛ (ꯅꯤꯌꯝ 218)",
    "30 April, for March after you deducted it (rule 218)": "ꯃꯥꯔꯆꯇ ꯀꯛꯈ꯭ꯔꯕ TDSꯒꯤꯗꯃꯛ 30 ꯑꯦꯞꯔꯤꯜ (ꯅꯤꯌꯝ 218)",
    "30 April, for March after the TDS fell due (rule 218)": "ꯃꯥꯔꯆꯇ ꯄꯤꯒꯗꯕ TDSꯒꯤꯗꯃꯛ 30 ꯑꯦꯞꯔꯤꯜ (ꯅꯤꯌꯝ 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "ꯅꯍꯥꯛꯅ ꯀꯛꯈꯤꯕ ꯊꯥ ꯂꯣꯏꯕꯗꯒꯤ ꯅꯨꯃꯤꯠ 30 (ꯅꯤꯌꯝ 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "TDS ꯄꯤꯒꯗꯕ ꯊꯥ ꯂꯣꯏꯕꯗꯒꯤ ꯅꯨꯃꯤꯠ 30 (ꯅꯤꯌꯝ 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "ꯊꯦꯡꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "ꯊꯦꯡꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ, 398(3)(a)(ii), ꯑꯔꯤꯕ 201(1A)",
    "Nothing was deducted, so this part does not apply": "ꯀꯔꯤ ꯑꯃꯇ ꯀꯛꯈꯤꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯁꯔꯨꯛ ꯑꯁꯤ ꯆꯠꯇꯦ",
    "Statement due date": "ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯀꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: ꯊꯥ ꯂꯣꯏꯕꯗꯒꯤ ꯅꯨꯃꯤꯠ 30 (ꯅꯤꯌꯝ 219(5))",
    "Late fee, section 427, old 234E": "ꯂꯦꯠ ꯐꯤ, ꯁꯦꯛꯁꯟ 427, ꯑꯔꯤꯕ 234E",
    "Enter the date you filed or plan to file to work it out": "ꯃꯁꯤ ꯍꯤꯁꯥꯕ ꯇꯧꯅꯕ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯇꯧꯅꯤꯡꯒꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ",
    "Interest and fee in all": "ꯑꯄꯨꯟꯕ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯐꯤ",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "ꯅꯍꯥꯛꯄꯨ ꯗꯤꯐꯣꯜꯠ (in default) ꯑꯣꯏꯅ ꯂꯧꯗꯔꯕꯗꯤ ꯈꯛ 1% ꯐꯡꯕ ꯃꯤꯒꯤ ꯔꯤꯇꯔꯟ ꯐꯥꯎꯕ ꯆꯠꯂꯤ: ꯐꯡꯕ ꯃꯤꯅ ꯏꯟꯀꯝ ꯂꯧꯔꯤ, ꯇꯦꯛꯁ ꯄꯤꯈꯔꯦ, ꯑꯗꯨꯒ ꯑꯀꯥꯎꯟꯇꯦꯟꯠ ꯑꯃꯅ Form 149ꯗ ꯁꯦꯔꯇꯤꯐꯥꯏ ꯇꯧꯔꯤ (ꯁꯦꯛꯁꯟ 398(2))."
        "",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "Actꯅ 1% ꯑꯗꯨ ꯇꯦꯛꯁ “is deducted” ꯑꯣꯏꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯆꯠꯂꯤ꯫ ꯀꯩꯗꯧꯅꯨꯡꯗ ꯀꯛꯈꯤꯗꯔꯕꯗꯤ, ꯑꯩꯈꯣꯏꯅ ꯅꯍꯥꯛꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯄꯨꯟꯁꯤꯜꯂꯤ꯫ ꯄꯥꯕ ꯑꯁꯤ ꯆꯨꯝꯅ ꯂꯦꯞꯇ꯭ꯔꯤ; ꯐꯡꯕ ꯃꯤꯅ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯗꯨꯅ ꯇꯦꯛꯁ ꯄꯤꯈꯔꯕꯗꯤ, ꯐꯡꯕ ꯃꯤꯒꯤ ꯔꯤꯇꯔꯟꯒꯤ ꯄꯝꯂꯕꯗꯤ ꯈꯛ ꯂꯩꯕ ꯕꯣꯛꯁꯇ ꯌꯦꯡꯕꯤꯌꯨ꯫"
        "",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯀꯤ ꯇꯔꯤꯛ TDS ꯄꯤꯒꯗꯕ ꯊꯥꯗꯒꯤ ꯆꯠꯂꯤ꯫ ꯃꯁꯤꯒꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯑꯇꯣꯞꯄ ꯇꯔꯤꯛ ꯑꯃꯗ ꯄꯤꯒꯗꯕ ꯑꯣꯏꯔꯕꯗꯤ ꯃꯗꯨ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯐꯤ: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1. ꯊꯥ ꯄꯨꯟꯁꯤꯟꯕ ꯃꯇꯧ: $2."),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 ꯑꯃꯁꯨꯡ $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "ꯊꯦꯡꯅ ꯀꯛꯄ, ꯊꯥ ꯑꯃꯗ $1"),
    (r"^Depositing late, " + RATE + r" a month$", "ꯊꯦꯡꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕ, ꯊꯥ ꯑꯃꯗ $1"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>ꯄꯦꯅꯜꯇꯤꯒꯤ ꯈꯨꯗꯣꯡꯆꯕ꯫</b> $1ꯒꯤ ꯃꯇꯨꯡꯗ ꯊꯥ ꯑꯃꯗꯒꯤ ꯍꯦꯟꯅ ꯊꯦꯡꯅ ꯐꯥꯏꯜ ꯇꯧꯈꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯑꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔ (Assessing Officer)ꯅ $2ꯗꯒꯤ $3 ꯐꯥꯎꯕꯒꯤ ꯄꯦꯅꯜꯇꯤꯁꯨ ꯀꯛꯄ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 461, ꯑꯔꯤꯕ 271H)."
     ""),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>ꯊꯦꯡꯅꯕꯒꯤ ꯄꯦꯅꯜꯇꯤ ꯂꯩꯇꯦ</b>, ꯐꯥꯏꯜ ꯇꯧꯕꯒꯤ ꯃꯃꯡꯗ TDS, ꯐꯤ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ ꯄꯤꯈꯔꯕꯗꯤ ꯑꯗꯨꯒ ꯅꯍꯥꯛꯅ $1 ꯐꯥꯎꯕ ꯐꯥꯏꯜ ꯇꯧꯔꯕꯗꯤ (ꯁꯦꯛꯁꯟ 461(2))."),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1ꯗꯒꯤ $2$3 ꯐꯥꯎꯕ: $4 ($5). $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1ꯗ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤ, ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯀꯔꯤ ꯑꯃꯇ ꯀꯛꯇꯦ"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1ꯗ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤ, ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛꯀꯤ ꯃꯇꯨꯡꯗ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯏꯟꯇꯔꯦꯁꯠ ꯀꯛꯈꯤꯕ ꯇꯔꯤꯛ $2ꯗꯒꯤ ꯆꯠꯂꯤ: $3 ($4). $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: ꯊꯥ ꯑꯍꯨꯝꯒꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ (ꯅꯤꯌꯝ 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1ꯗ ꯐꯥꯏꯜ ꯇꯧꯈꯤ, ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯐꯤ ꯂꯩꯇꯦ"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1ꯗꯒꯤ $2 ꯐꯥꯎꯕ: $3 × $4 = $5, ꯀꯛꯀꯗꯕ ꯇꯦꯛꯁ $6 ꯐꯥꯎꯕ ꯈꯛ"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1ꯗꯒꯤ $2 ꯐꯥꯎꯕ: $3 × $4 = $5, $6ꯒꯤ ꯉꯝꯈꯩ ꯃꯅꯨꯡꯗ"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>ꯄꯨꯟꯁꯤꯟꯕꯒꯤ ꯑꯇꯣꯞꯄ ꯃꯇꯧ꯫</b> $1ꯅ ꯏꯟꯇꯔꯦꯁꯠ $3ꯒꯤ ꯃꯍꯨꯠꯇ $2 ꯑꯣꯏ ($4), ꯑꯄꯨꯟꯕ $5. Actꯅ ꯀꯅꯥꯒꯤ ꯊꯥꯅꯣ ꯍꯥꯏꯗꯦ꯫"),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2ꯗ $1, $4ꯗ $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2ꯗ $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "TDS ꯑꯍꯟꯕꯗ $1 ꯐꯥꯎꯕ ꯃꯈꯗ ꯔꯧꯟꯗ ꯇꯧꯕꯗꯤ (ꯅꯤꯌꯝ 269(c); TDSꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯀꯤꯗꯃꯛ ꯆꯨꯝꯅ ꯂꯦꯞꯇ꯭ꯔꯤ), ꯏꯟꯇꯔꯦꯁꯠ $2 ꯑꯣꯏ꯫"),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "ꯗꯤꯄꯣꯖꯤꯠ ꯑꯃꯁꯨꯡ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯀꯤ ꯇꯔꯤꯛꯁꯤꯡ ꯅꯍꯥꯛꯅ ꯀꯛꯈꯤꯕ ꯊꯥ $1ꯗꯒꯤ ꯆꯠꯂꯤ꯫ ꯄꯤꯕ ꯑꯗꯨꯒꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯑꯇꯣꯞꯄ ꯇꯔꯤꯛ ꯑꯃꯗ ꯄꯤꯒꯗꯕ ꯑꯣꯏꯔꯕꯗꯤ ꯃꯗꯨ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫"),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠ ꯑꯄꯨꯝꯕꯒꯤ TDS TDS ꯑꯁꯤꯗꯒꯤ ꯍꯟꯊꯕ ꯌꯥꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯉꯝꯈꯩ $1 ꯑꯣꯏꯔꯦ꯫"),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "ꯃꯁꯤ Income-tax Act, 2025ꯒꯤ ꯃꯈꯗ $1ꯗꯒꯤ ꯄꯤꯒꯗꯕ TDSꯒꯤꯗꯃꯛꯅꯤ꯫ ꯄꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯀ꯭ꯔꯦꯗꯤꯠ 31 ꯃꯥꯔꯆ 2026 ꯅꯠꯇ꯭ꯔꯒ ꯃꯗꯨꯒꯤ ꯃꯃꯡꯗ ꯑꯣꯏꯈꯤꯔꯕꯗꯤ 1961ꯒꯤ Act ꯆꯠꯂꯤ (ꯁꯦꯛꯁꯟ 201(1A) ꯑꯃꯁꯨꯡ 234E)."),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS ꯊꯦꯡꯅꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯐꯤ: $1 (ꯊꯦꯡꯅ ꯀꯛꯄꯒꯤ $2, ꯊꯦꯡꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕꯒꯤ $3, ꯂꯦꯠ ꯐꯤ $4). TaxBachatꯇ ꯍꯤꯁꯥꯕ ꯇꯧꯈꯤꯕ; ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ꯫"),
]
