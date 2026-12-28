"""Manipuri page hi/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="ꯁꯤꯅꯤꯌꯔ ꯁꯤꯇꯤꯖꯦꯟ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    title=f"ꯁꯤꯅꯤꯌꯔ ꯁꯤꯇꯤꯖꯦꯟ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯃꯤꯇꯩꯂꯣꯟꯗ, {Y} | {C.SITE_NAME}",
    desc="ꯆꯍꯤ 60 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯕ ꯃꯤꯁꯤꯡꯒꯤꯗꯃꯛ: ꯄꯦꯟꯁꯟ, ꯏꯟꯇꯔꯦꯁꯠ, SCSS ꯑꯃꯁꯨꯡ ꯚꯥꯔꯥꯗ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯇꯦꯛꯁ, 80TTB, TDS, ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯆꯍꯤ 75ꯗ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯗꯕ ꯅꯤꯌꯝ꯫",
    blurb="ꯆꯍꯤ 60 ꯑꯃꯁꯨꯡ ꯍꯦꯟꯕ: ꯄꯦꯟꯁꯟ, ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯚꯥꯔꯥꯗ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯇꯦꯛꯁ, 80TTBꯒ ꯂꯣꯏꯅ꯫",
    h1="ꯁꯤꯅꯤꯌꯔ ꯁꯤꯇꯤꯖꯦꯟ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯅꯍꯥꯛꯀꯤ ꯄꯦꯟꯁꯟ, ꯏꯟꯇꯔꯦꯁꯠ, SCSS ꯑꯃꯁꯨꯡ ꯚꯥꯔꯥ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯌꯦꯡꯕꯤꯌꯨ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ 80TTBꯅ ꯀꯔꯤ ꯍꯟꯊꯍꯟꯕꯒꯦ, TDS ꯀꯔꯝꯕ ꯃꯇꯝꯗ ꯀꯛꯄꯒꯦ, ꯑꯃꯁꯨꯡ ꯆꯍꯤ 75ꯗ ꯅꯍꯥꯛꯅ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯒꯗꯕ ꯃꯊꯧ ꯇꯥꯕꯔ ꯌꯦꯡꯕꯤꯌꯨ꯫"
         "",
    small=f"{Y}ꯒꯤ ꯀꯔꯤ ꯃꯇꯝꯗꯁꯨ ꯅꯍꯥꯛꯀꯤ ꯆꯍꯤ 60 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ ꯑꯣꯏꯔꯦ ꯍꯥꯏꯅ ꯂꯧꯔꯤ꯫ ꯚꯥꯔꯥ 30% ꯗꯤꯗꯦꯛꯁꯟꯒꯤ ꯃꯇꯨꯡꯗ ꯎꯠꯂꯤ, ꯃ꯭ꯌꯨꯅꯤꯁꯤꯄꯜ ꯇꯦꯛꯁ ꯌꯥꯎꯗꯅ꯫ SCSSꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ ꯑꯗꯨꯒ 80TTBꯗ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯗꯤꯄꯣꯖꯤꯠꯀꯤ ꯏꯟꯇꯔꯦꯁꯠꯒ ꯂꯣꯏꯅ ꯃꯅꯕ ₹50,000ꯒꯤ ꯉꯝꯈꯩ ꯑꯃꯒꯤ ꯃꯅꯨꯡꯗ ꯂꯧꯔꯤ꯫ "
          "" + SHORT,
    secs=[("ꯃꯁꯤ ꯀꯔꯝꯅ ꯆꯠꯂꯤꯕꯒꯦ", [
        "ꯑꯔꯤꯕ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯗꯒꯤ ꯐꯡꯕ ꯄꯦꯟꯁꯟ ꯁꯦꯂꯥꯔꯤꯒꯨꯝꯅ ꯇꯦꯛꯁ ꯀꯛꯂꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯗꯨꯒꯤ ꯃꯊꯛꯇ ꯁ꯭ꯇꯦꯟꯗꯔꯗ ꯗꯤꯗꯦꯛꯁꯟ ꯐꯡꯂꯤ: ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ₹75,000, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ₹50,000, ꯄꯦꯟꯁꯟꯗꯒꯤ ꯍꯦꯟꯅ ꯅꯠꯇꯦ꯫ ꯑꯟꯅꯨꯏꯇꯤ (ꯑꯟꯅꯨꯏꯠꯌ) ꯑꯃꯁꯨꯡ ꯐꯑꯦꯃꯤꯂꯤ ꯄꯦꯟꯁꯟ ꯁꯦꯂꯥꯔꯤ ꯅꯠꯇꯦ꯫"
        "",
        "ꯗꯤꯄꯣꯖꯤꯠꯀꯤ ꯏꯟꯇꯔꯦꯁꯠ, SCSSꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯚꯥꯔꯥ (30% ꯀꯛꯊꯣꯛꯂꯒ) ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯍꯥꯞꯆꯤꯜꯂꯤ꯫",
        "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ: ꯆꯍꯤ ꯀꯌꯥ ꯑꯣꯏꯔꯕꯁꯨ ₹4 ꯂꯥꯈ ꯐꯥꯎꯕ ꯇꯦꯛꯁ ꯂꯩꯇꯦ, ꯑꯗꯨꯒ ꯔꯤꯕꯦꯠꯅ ₹12 ꯂꯥꯈ ꯐꯥꯎꯕꯒꯤ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯂꯩꯇꯅ ꯇꯧꯔꯤ꯫ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ: ꯔꯦꯁꯤꯗꯦꯟꯠꯁꯤꯡꯒꯤꯗꯃꯛ ꯆꯍꯤ 60ꯗꯒꯤ ₹3 ꯂꯥꯈ ꯑꯃꯁꯨꯡ 80ꯗꯒꯤ ₹5 ꯂꯥꯈ ꯐꯥꯎꯕ ꯇꯦꯛꯁ ꯂꯩꯇꯦ, ꯗꯤꯄꯣꯖꯤꯠ ꯏꯟꯇꯔꯦꯁꯠꯀꯤ ₹50,000 ꯐꯥꯎꯕ 80TTB, ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ꯫"
        "",
        "ꯕꯤꯖꯤꯅꯦꯁ ꯏꯟꯀꯝ ꯂꯩꯇꯕꯗꯤ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕ ꯃꯇꯝꯗ ꯔꯦꯖꯤꯝ ꯈꯟꯕ ꯌꯥꯏ꯫"]),
          ("TDS, ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯔꯤꯇꯔꯟ", [
        "ꯕ꯭ꯌꯥꯟꯛ, ꯀꯣ-ꯑꯣꯄꯔꯦꯇꯤꯚ ꯕ꯭ꯌꯥꯟꯛ ꯅꯠꯇ꯭ꯔꯒ ꯄꯣꯁꯠ ꯑꯣꯐꯤꯁꯅ ꯁꯤꯅꯤꯌꯔ ꯁꯤꯇꯤꯖꯦꯟꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯇ TDS ꯀꯛꯄ ꯑꯗꯨ ꯕ꯭ꯌꯥꯟꯛ ꯑꯗꯨꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯆꯍꯤ ꯑꯃꯗ ₹1 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ ꯈꯛ꯫ ꯆꯍꯤ ꯑꯃꯒꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯕꯗꯤ ꯕ꯭ꯌꯥꯟꯛ ꯈꯨꯗꯤꯡꯃꯛꯇ Form 121 ꯄꯤꯕꯤꯌꯨ (ꯃꯁꯤꯅ Form 15G ꯑꯃꯁꯨꯡ 15Hꯒꯤ ꯃꯍꯨꯠ ꯂꯧꯔꯤ)."
        "",
        "ꯕꯤꯖꯤꯅꯦꯁ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯔꯣꯐꯦꯁꯟꯒꯤ ꯏꯟꯀꯝ ꯂꯩꯇꯕ ꯆꯍꯤ 60 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯕ ꯔꯦꯁꯤꯗꯦꯟꯠꯁꯤꯡꯅ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯄꯤꯗꯦ꯫ ꯂꯦꯝꯂꯤꯕ ꯇꯦꯛꯁ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕꯒꯤ ꯃꯃꯡꯗ ꯁꯦꯜꯐ-ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯇꯦꯛꯁ ꯑꯣꯏꯅ ꯄꯤꯕꯤꯌꯨ꯫",
        "ꯄꯦꯟꯁꯟ ꯑꯃꯁꯨꯡ ꯄꯦꯟꯁꯟ ꯄꯤꯕ ꯕ꯭ꯌꯥꯟꯛ ꯑꯗꯨꯒ ꯏꯟꯇꯔꯦꯁꯠ ꯈꯛ ꯂꯩꯕ ꯆꯍꯤ 75 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯕ ꯔꯦꯁꯤꯗꯦꯟꯠꯁꯤꯡꯅ ꯕ꯭ꯌꯥꯟꯛ ꯑꯗꯨꯗ Form 125 (ꯑꯔꯤꯕ Form 12BBA) ꯄꯤꯔꯤ ꯑꯗꯨꯒ ꯕ꯭ꯌꯥꯟꯛꯅ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫ ꯑꯗꯨꯗꯤ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯒꯗꯕ ꯃꯊꯧ ꯇꯥꯗꯦ; ꯔꯤꯐꯟꯗꯀꯤꯗꯃꯛ ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯂꯩꯔꯕꯗꯤ ꯐꯥꯏꯜ ꯇꯧꯕꯤꯌꯨ꯫"
        ""])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSSꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯌꯥꯎꯅ", "60 to 79": "60ꯗꯒꯤ 79 ꯐꯥꯎꯕ", "80 or older": "80 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "ꯅꯍꯥꯛꯀꯤ ꯃꯔꯝꯗ", "60 to 79, or 80 and over": "60ꯗꯒꯤ 79 ꯐꯥꯎꯕ, ꯅꯠꯇ꯭ꯔꯒ 80 ꯑꯃꯁꯨꯡ ꯍꯦꯟꯅ",
    "Only residents get the higher old-regime limit and 80TTB": "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯍꯦꯟꯕ ꯉꯝꯈꯩ ꯑꯃꯁꯨꯡ 80TTB ꯔꯦꯁꯤꯗꯦꯟꯠꯁꯤꯡꯅ ꯈꯛ ꯐꯡꯂꯤ",
    "Your income for the year": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯝ",
    "Pension from a former employer": "ꯑꯔꯤꯕ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯗꯒꯤ ꯄꯦꯟꯁꯟ",
    "Taxed as salary; the standard deduction comes off": "ꯁꯦꯂꯥꯔꯤꯒꯨꯝꯅ ꯇꯦꯛꯁ ꯀꯛꯂꯤ; ꯁ꯭ꯇꯦꯟꯗꯔꯗ ꯗꯤꯗꯦꯛꯁꯟ ꯀꯛꯊꯣꯛꯂꯤ",
    "Interest on bank, co-operative bank and post office deposits": "ꯕ꯭ꯌꯥꯟꯛ, ꯀꯣ-ꯑꯣꯄꯔꯦꯇꯤꯚ ꯕ꯭ꯌꯥꯟꯛ ꯑꯃꯁꯨꯡ ꯄꯣꯁꯠ ꯑꯣꯐꯤꯁ ꯗꯤꯄꯣꯖꯤꯠꯀꯤ ꯏꯟꯇꯔꯦꯁꯠ",
    "Savings, fixed and recurring deposits": "ꯁꯦꯚꯤꯡꯁ, ꯐꯤꯛꯁꯗ (FD) ꯑꯃꯁꯨꯡ ꯔꯤꯀꯔꯤꯡ (RD) ꯗꯤꯄꯣꯖꯤꯠ",
    "Senior Citizens Savings Scheme interest": "ꯁꯤꯅꯤꯌꯔ ꯁꯤꯇꯤꯖꯦꯟꯁ ꯁꯦꯚꯤꯡꯁ ꯁ꯭ꯀꯤꯝ (SCSS)ꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ",
    "Taxable; counts for 80TTB with your deposit interest": "ꯇꯦꯛꯁ ꯀꯛꯂꯤ; ꯅꯍꯥꯛꯀꯤ ꯗꯤꯄꯣꯖꯤꯠ ꯏꯟꯇꯔꯦꯁꯠꯒ ꯂꯣꯏꯅ 80TTBꯗ ꯂꯧꯔꯤ",
    "Annuity and other income": "ꯑꯟꯅꯨꯏꯇꯤ (ꯑꯟꯅꯨꯏꯠꯌ) ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ",
    "Annuity from an insurer, dividends and the like": "ꯏꯟꯁꯨꯔꯦꯟꯁ ꯀꯝꯄꯅꯤꯗꯒꯤ ꯑꯟꯅꯨꯏꯇꯤ, ꯗꯤꯚꯤꯗꯦꯟꯗ ꯑꯃꯁꯨꯡ ꯑꯗꯨꯒꯨꯝꯕꯁꯤꯡ",
    "Rent received a year": "ꯆꯍꯤ ꯑꯃꯗ ꯐꯡꯕ ꯚꯥꯔꯥ", "30% comes off automatically": "30% ꯃꯁꯥꯅ ꯀꯛꯊꯣꯛꯂꯤ",
    "Deductions and other facts": "ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯄꯥꯎꯁꯤꯡ", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB ꯑꯃꯁꯨꯡ ꯑꯗꯨꯒꯨꯝꯕꯁꯤꯡ",
    "I have business or professional income": "ꯑꯩꯒꯤ ꯕꯤꯖꯤꯅꯦꯁ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯔꯣꯐꯦꯁꯟꯒꯤ ꯏꯟꯀꯝ ꯂꯩ",
    "No advance tax exemption then": "ꯑꯗꯨꯗꯤ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁꯇ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯐꯡꯗꯦ",
    "My pension and interest are all with the one bank that pays my pension": "ꯑꯩꯒꯤ ꯄꯦꯟꯁꯟ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ ꯄꯨꯝꯅꯃꯛ ꯑꯩꯒꯤ ꯄꯦꯟꯁꯟ ꯄꯤꯕ ꯕ꯭ꯌꯥꯟꯛ ꯑꯃꯇꯗ ꯂꯩ",
    "For the 75-and-over no-return rule": "ꯆꯍꯤ 75 ꯑꯃꯁꯨꯡ ꯍꯦꯟꯕꯒꯤ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯗꯕ ꯅꯤꯌꯝꯒꯤꯗꯃꯛ",
    "Can you file Form 15H?": "ꯅꯍꯥꯛꯅ Form 15H ꯄꯤꯕ ꯌꯥꯕꯔ?",
    "Senior Citizens Savings Scheme": "ꯁꯤꯅꯤꯌꯔ ꯁꯤꯇꯤꯖꯦꯟꯁ ꯁꯦꯚꯤꯡꯁ ꯁ꯭ꯀꯤꯝ (SCSS)",
    "Health insurance deduction (80D)": "ꯍꯦꯜꯊ ꯏꯟꯁꯨꯔꯦꯟꯁ ꯗꯤꯗꯦꯛꯁꯟ (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯄꯦꯟꯁꯟ, ꯏꯟꯇꯔꯦꯁꯠ ꯅꯠꯇ꯭ꯔꯒ ꯚꯥꯔꯥ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 ꯃꯥꯔꯆ 2027ꯗ ꯅꯍꯥꯛꯀꯤ ꯆꯍꯤ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯉꯝꯈꯩ ꯆꯍꯤ 60ꯗ ꯍꯧꯔꯛꯂꯤ ꯑꯗꯨꯒ 80ꯗ ꯑꯃꯨꯛ ꯍꯟꯅ ꯍꯦꯡꯍꯜꯂꯤ꯫",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯑꯁꯤ ꯆꯍꯤꯒꯤ ꯀꯔꯤ ꯃꯇꯝꯗꯁꯨ ꯆꯍꯤ 60 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯕ ꯃꯤꯁꯤꯡꯒꯤꯗꯃꯛꯅꯤ꯫ ꯆꯍꯤ ꯍꯟꯊꯕ ꯇꯦꯛꯁ ꯄꯤꯕꯁꯤꯡꯅ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯁꯤꯖꯤꯟꯅꯕꯤꯌꯨ꯫",
    "Check the age: it should be your age in years.": "ꯆꯍꯤ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ: ꯃꯁꯤ ꯆꯍꯤꯒꯤ ꯃꯁꯤꯡ ꯑꯣꯏꯒꯗꯕꯅꯤ꯫",
    "Both regimes give the same tax.": "ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯇꯦꯛꯁ ꯃꯅꯕ꯫",
    "Non-resident.": "ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ꯫",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯒꯤꯗꯃꯛ ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯉꯝꯈꯩ, 80TTB ꯅꯠꯇ꯭ꯔꯒ ꯔꯤꯕꯦꯠ ꯂꯩꯇꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯇꯦꯛꯁ ₹2.5 ꯂꯥꯈꯗꯒꯤ ꯍꯧꯔꯛꯂꯤ꯫",
    "80TTB.": "80TTB.", "TDS.": "TDS.", "Form 121.": "Form 121.",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "ꯆꯍꯤ ꯑꯃꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯅꯍꯥꯛꯀꯤ ꯏꯟꯇꯔꯦꯁꯠꯇ TDS ꯊꯤꯡꯂꯟꯅꯕ ꯕ꯭ꯌꯥꯟꯛ ꯈꯨꯗꯤꯡꯃꯛꯇ Form 121 ꯗꯤꯛꯂꯦꯔꯦꯁꯟ (ꯑꯔꯤꯕ Form 15H) ꯄꯤꯕ ꯌꯥꯏ꯫",
    "No advance tax.": "ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "ꯅꯍꯥꯛ ꯕꯤꯖꯤꯅꯦꯁ ꯏꯟꯀꯝ ꯂꯩꯇꯕ ꯆꯍꯤ 60 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯕ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯃꯅꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯄꯤꯅꯕ ꯂꯦꯝꯂꯤꯕ ꯇꯦꯛꯁ ꯐꯥꯏꯜ ꯇꯧꯕꯒꯤ ꯃꯃꯡꯗ ꯑꯃꯨꯛ ꯑꯃꯗ ꯄꯤꯕ ꯌꯥꯏ꯫",
    "Advance tax applies.": "ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯆꯠꯂꯤ꯫",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ꯕꯤꯖꯤꯅꯦꯁ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯔꯣꯐꯦꯁꯟꯒꯤ ꯏꯟꯀꯝ ꯂꯩꯔꯕꯗꯤ ꯁꯤꯅꯤꯌꯔ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯐꯡꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ TDSꯒꯤ ꯃꯇꯨꯡꯗ ꯂꯦꯝꯂꯤꯕ ꯇꯦꯛꯁ ₹10,000 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯂꯕꯗꯤ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠꯇ ꯇꯦꯛꯁ ꯄꯤꯕꯤꯌꯨ꯫",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯕꯒꯤ ꯃꯔꯝꯅ, TDSꯒꯤ ꯃꯇꯨꯡꯗ ꯂꯦꯝꯂꯤꯕ ꯇꯦꯛꯁ ₹10,000 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯂꯕꯗꯤ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠꯇ ꯇꯦꯛꯁ ꯄꯤꯕꯤꯌꯨ꯫",
    "You may not need to file a return.": "ꯅꯍꯥꯛꯅ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯒꯗꯕ ꯃꯊꯧ ꯇꯥꯗꯕ ꯌꯥꯏ꯫",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "ꯆꯍꯤ 75 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯕ ꯑꯣꯏꯔꯒ, ꯄꯦꯟꯁꯟ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ ꯈꯛ ꯂꯩꯔꯒ ꯄꯨꯝꯅꯃꯛ ꯅꯍꯥꯛꯀꯤ ꯄꯦꯟꯁꯟ ꯄꯤꯕ ꯕ꯭ꯌꯥꯟꯛ ꯑꯃꯇꯗ ꯂꯩꯔꯕꯗꯤ, ꯕ꯭ꯌꯥꯟꯛ ꯑꯗꯨꯗ Form 125 (ꯃꯁꯤꯅ Form 12BBAꯒꯤ ꯃꯍꯨꯠ ꯂꯧꯔꯤ) ꯄꯤꯕ ꯌꯥꯏ ꯑꯗꯨꯒ ꯕ꯭ꯌꯥꯟꯛꯅ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫ ꯍꯦꯟꯅ ꯀꯛꯈ꯭ꯔꯕ ꯇꯦꯛꯁꯒꯤ ꯔꯤꯐꯟꯗ ꯄꯝꯂꯕꯗꯤ ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯂꯩꯔꯕꯗꯤ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯒꯗꯕꯅꯤ꯫"
        "",
    "The no-return rule for age 75 and over does not apply yet.": "ꯆꯍꯤ 75 ꯑꯃꯁꯨꯡ ꯍꯦꯟꯕꯒꯤ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯗꯕ ꯅꯤꯌꯝ ꯍꯧꯖꯤꯛ ꯆꯠꯇꯦ꯫",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "ꯃꯁꯤꯒꯤꯗꯃꯛ ꯄꯦꯟꯁꯟ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ ꯈꯛ ꯂꯩꯒꯗꯕꯅꯤ, ꯏꯟꯇꯔꯦꯁꯠ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯄꯦꯟꯁꯟ ꯄꯤꯕ ꯕ꯭ꯌꯥꯟꯛ ꯑꯗꯨꯗꯒꯤ, ꯑꯗꯨꯒ ꯚꯥꯔꯥ, SCSS ꯅꯠꯇ꯭ꯔꯒ ꯑꯟꯅꯨꯏꯇꯤꯒꯨꯝꯕ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯂꯩꯔꯣꯏꯗꯕꯅꯤ꯫",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "ꯃꯁꯤꯒꯤꯗꯃꯛ ꯄꯦꯟꯁꯟ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ ꯈꯛ ꯂꯩꯒꯗꯕꯅꯤ, ꯏꯟꯇꯔꯦꯁꯠ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯄꯦꯟꯁꯟ ꯄꯤꯕ ꯕ꯭ꯌꯥꯟꯛ ꯑꯗꯨꯗꯒꯤ, ꯑꯗꯨꯒ ꯚꯥꯔꯥ, SCSS ꯅꯠꯇ꯭ꯔꯒ ꯑꯟꯅꯨꯏꯇꯤꯒꯨꯝꯕ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯂꯩꯔꯣꯏꯗꯕꯅꯤ꯫ ꯅꯍꯥꯛꯀꯤ ꯄꯦꯟꯁꯟ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ ꯕ꯭ꯌꯥꯟꯛ ꯑꯃꯇꯗ ꯂꯩꯔꯕꯗꯤ ꯕꯣꯛꯁꯇ ꯇꯤꯛ ꯇꯧꯕꯤꯌꯨ꯫"
        "",
    "Taxed as salary": "ꯁꯦꯂꯥꯔꯤꯒꯨꯝꯅ ꯇꯦꯛꯁ ꯀꯛꯂꯤ", "Standard deduction on it": "ꯃꯗꯨꯒꯤ ꯁ꯭ꯇꯦꯟꯗꯔꯗ ꯗꯤꯗꯦꯛꯁꯟ",
    "Bank, co-operative and post office deposit interest": "ꯕ꯭ꯌꯥꯟꯛ, ꯀꯣ-ꯑꯣꯄꯔꯦꯇꯤꯚ ꯑꯃꯁꯨꯡ ꯄꯣꯁꯠ ꯑꯣꯐꯤꯁ ꯗꯤꯄꯣꯖꯤꯠꯀꯤ ꯏꯟꯇꯔꯦꯁꯠ",
    "SCSS interest": "SCSSꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ", "No standard deduction": "ꯁ꯭ꯇꯦꯟꯗꯔꯗ ꯗꯤꯗꯦꯛꯁꯟ ꯂꯩꯇꯦ",
    "Rent after the 30% deduction": "30% ꯗꯤꯗꯦꯛꯁꯟꯒꯤ ꯃꯇꯨꯡꯗꯒꯤ ꯚꯥꯔꯥ",
    "New regime: income taxed at slab rates": "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ: ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯄ ꯏꯟꯀꯝ",
    "New regime: tax with cess": "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ: ꯁꯦꯁ ꯌꯥꯎꯕ ꯇꯦꯛꯁ",
    "Old regime: income before deductions": "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ: ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡꯒꯤ ꯃꯃꯡꯀꯤ ꯏꯟꯀꯝ",
    "Less 80TTB": "ꯀꯛꯊꯣꯛꯄ: 80TTB", "Less other old-regime deductions": "ꯀꯛꯊꯣꯛꯄ: ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯑꯇꯣꯞꯄ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ",
    "80C, 80D and the like": "80C, 80D ꯑꯃꯁꯨꯡ ꯑꯗꯨꯒꯨꯝꯕꯁꯤꯡ",
    "Old regime: income taxed at slab rates": "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ: ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯄ ꯏꯟꯀꯝ",
    "Old regime: tax with cess": "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ: ꯁꯦꯁ ꯌꯥꯎꯕ ꯇꯦꯛꯁ", "The cheaper regime": "ꯇꯦꯛꯁ ꯍꯟꯊꯕ ꯔꯦꯖꯤꯝ",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "TDS ꯀꯛꯈ꯭ꯔꯕꯁꯨ ꯀꯛꯈꯤꯗꯔꯕꯁꯨ ꯏꯟꯇꯔꯦꯁꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ; ꯅꯍꯥꯛꯀꯤ Form 26AS ꯑꯃꯁꯨꯡ AIS ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫ ꯚꯥꯔꯥ 30% ꯗꯤꯗꯦꯛꯁꯟꯒꯤ ꯃꯇꯨꯡꯗ ꯎꯠꯂꯤ, ꯃ꯭ꯌꯨꯅꯤꯁꯤꯄꯜ ꯇꯦꯛꯁ ꯌꯥꯎꯗꯅ; ꯌꯨꯝ ꯂꯣꯟꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯀꯤ ꯗꯤꯗꯦꯛꯁꯟ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡꯗ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫"
        "",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ: $2 ꯔꯦꯖꯤꯝꯗ <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ: $2 ꯔꯦꯖꯤꯝꯗ $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "ꯇꯦꯛꯁ ꯂꯩꯇꯦ: $1 ꯔꯦꯖꯤꯝꯗ <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "ꯇꯦꯛꯁ ꯂꯩꯇꯦ: $1 ꯔꯦꯖꯤꯝꯗ ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 ꯔꯦꯖꯤꯝ $2 ꯍꯟꯊꯕꯅꯤ꯫"),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "ꯕ꯭ꯌꯥꯟꯛ, ꯀꯣ-ꯑꯣꯄꯔꯦꯇꯤꯚ ꯕ꯭ꯌꯥꯟꯛ ꯑꯃꯁꯨꯡ ꯄꯣꯁꯠ ꯑꯣꯐꯤꯁ ꯗꯤꯄꯣꯖꯤꯠꯀꯤ ꯅꯍꯥꯛꯀꯤ ꯏꯟꯇꯔꯦꯁꯠꯗꯒꯤ $1 ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯏ$2. ꯑꯟꯅꯨꯏꯇꯤ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯂꯧꯍꯟꯗꯦ꯫"),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "ꯅꯍꯥꯛꯀꯤ ꯗꯤꯄꯣꯖꯤꯠ ꯏꯟꯇꯔꯦꯁꯠ $1 ꯄꯨꯝꯅꯃꯛ ꯕ꯭ꯌꯥꯟꯛ ꯑꯃꯇꯗ ꯂꯩꯔꯕꯗꯤ, ꯕ꯭ꯌꯥꯟꯛ ꯑꯗꯨꯅ ꯃꯗꯨꯒꯤ ꯃꯊꯛꯇ 10% TDS ($2) ꯀꯛꯂꯤ ꯃꯔꯝꯗꯤ ꯃꯁꯤ ₹1 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯅꯦ, ꯅꯍꯥꯛꯅ Form 121 ꯄꯤꯗꯔꯕꯗꯤ꯫ ꯕ꯭ꯌꯥꯟꯛ ꯀꯌꯥꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯕ꯭ꯌꯥꯟꯛ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯇꯣꯉꯥꯟꯅ ꯂꯧꯔꯤ꯫"
     ""),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "ꯕ꯭ꯌꯥꯟꯛ, ꯄꯣꯁꯠ ꯑꯣꯐꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯀꯣ-ꯑꯣꯄꯔꯦꯇꯤꯚ ꯕ꯭ꯌꯥꯟꯛ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯏꯟꯇꯔꯦꯁꯠ ꯆꯍꯤ ꯑꯃꯗ ₹1 ꯂꯥꯈ ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯅ ꯂꯩꯔꯤꯐꯥꯎꯕ ꯅꯍꯥꯛꯀꯤ ꯗꯤꯄꯣꯖꯤꯠ ꯏꯟꯇꯔꯦꯁꯠ $1ꯗ TDS ꯀꯛꯇꯦ꯫"),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ $1, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ $2, ꯄꯦꯟꯁꯟꯗꯒꯤ ꯍꯦꯟꯅ ꯅꯠꯇꯦ"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 ꯐꯥꯎꯕ ꯇꯦꯛꯁ ꯂꯩꯇꯦ; ꯔꯤꯕꯦꯠꯅ $2 ꯐꯥꯎꯕꯒꯤ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯂꯩꯇꯅ ꯇꯧꯔꯤ"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "ꯗꯤꯄꯣꯖꯤꯠ ꯑꯃꯁꯨꯡ SCSSꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯀꯤ $1 ꯐꯥꯎꯕ"),
    (r"^Nil up to " + A + r" for your age$", "ꯅꯍꯥꯛꯀꯤ ꯆꯍꯤꯒꯤꯗꯃꯛ $1 ꯐꯥꯎꯕ ꯇꯦꯛꯁ ꯂꯩꯇꯦ"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "ꯆꯍꯤ $1ꯅ ꯅꯍꯥꯛꯄꯨ $2 ꯒꯨꯔꯨꯞꯇ ꯍꯥꯞꯂꯤ: ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯏꯟꯀꯝꯒꯤ ꯑꯍꯟꯕ $3 ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "ꯆꯍꯤ $1ꯅ ꯅꯍꯥꯛꯄꯨ $2 ꯒꯨꯔꯨꯞꯇ ꯍꯥꯞꯂꯤ: ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯏꯟꯀꯝꯒꯤ ꯑꯍꯟꯕ $3 ꯔꯦꯁꯤꯗꯦꯟꯠꯁꯤꯡꯒꯤꯗꯃꯛ ꯈꯛ ꯇꯦꯛꯁ ꯂꯩꯇꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯁꯤꯡꯒꯤꯗꯃꯛ ₹2.5 ꯂꯥꯈꯗꯒꯤ ꯍꯧꯔꯛꯂꯤ꯫"),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "ꯁꯤꯅꯤꯌꯔ ꯁꯤꯇꯤꯖꯦꯟ ꯑꯣꯏꯅ $1ꯒꯤꯗꯃꯛ ꯑꯩꯒꯤ ꯇꯦꯛꯁ: $3 ꯔꯦꯖꯤꯝꯗ $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, ꯑꯦꯅꯨꯏꯇꯤ ꯅꯠꯇ꯭ꯔꯒ ꯚꯥꯔꯥ",
    "Open if you have any other income":
        "ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯂꯩꯔꯕꯗꯤ ꯍꯥꯡꯗꯣꯛꯎ",
})
