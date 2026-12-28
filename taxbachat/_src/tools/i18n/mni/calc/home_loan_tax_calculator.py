"""Manipuri page hi/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ "

PAGE = dict(
    name="ꯌꯨꯝ ꯂꯣꯟ (home loan) ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    title=f"ꯌꯨꯝ ꯂꯣꯟ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ: ꯏꯟꯇꯔꯦꯁꯠ, ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ, 80EE, 80EEA, ꯃꯤꯇꯩꯂꯣꯟꯗ, {Y} | {C.SITE_NAME}",
    desc="ꯂꯣꯟ ꯄꯤꯕꯒꯤ ꯁꯦꯔꯇꯤꯐꯤꯀꯦꯠꯇꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯌꯨꯝ ꯂꯣꯟꯅ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯀꯌꯥ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯟꯕꯒꯦ, ꯃꯁꯥꯅ ꯂꯩꯕ ꯅꯠꯇ꯭ꯔꯒ ꯚꯥꯔꯥꯗ ꯄꯤꯈꯤꯕ ꯌꯨꯝꯗ, ꯃꯁ ꯈꯛ ꯅꯠꯇ꯭ꯔꯒ ꯀꯣ-ꯑꯣꯅꯔ ꯑꯃꯒ꯫",
    blurb="ꯌꯨꯝ ꯂꯣꯟꯅ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯀꯌꯥ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯟꯕꯒꯦ: ꯏꯟꯇꯔꯦꯁꯠ, ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ, ꯚꯥꯔꯥꯒꯤ ꯌꯨꯝ, ꯖꯥꯏꯟꯠ ꯂꯣꯟ꯫",
    h1="ꯌꯨꯝ ꯂꯣꯟ (home loan) ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯅꯍꯥꯛꯀꯤ ꯂꯣꯟ ꯄꯤꯕꯒꯤ ꯁꯦꯔꯇꯤꯐꯤꯀꯦꯠꯇꯒꯤ ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯑꯗꯨꯒ ꯅꯍꯥꯛꯀꯤ ꯌꯨꯝ ꯂꯣꯟꯅ ꯔꯦꯖꯤꯝ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯀꯌꯥ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯟꯕꯒꯦ ꯌꯦꯡꯕꯤꯌꯨ, ꯅꯍꯥꯛ ꯂꯩꯕ ꯌꯨꯝꯒꯤꯗꯃꯛ ꯅꯠꯇ꯭ꯔꯒ ꯚꯥꯔꯥꯗ ꯄꯤꯈꯤꯕ ꯌꯨꯝꯒꯤꯗꯃꯛ, ꯃꯁ ꯈꯛ ꯅꯠꯇ꯭ꯔꯒ ꯀꯣ-ꯑꯣꯅꯔ ꯑꯃꯒ꯫"
         "",
    small="ꯌꯨꯝ ꯑꯃ ꯑꯃꯁꯨꯡ ꯂꯣꯟ ꯑꯃ ꯂꯩ, ꯅꯍꯥꯛꯅ ꯆꯍꯤ ꯍꯥꯞꯆꯤꯟꯗ꯭ꯔꯕꯗꯤ ꯅꯍꯥꯛ ꯆꯍꯤ 60ꯒꯤ ꯃꯈꯒꯤ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯔꯦ, ꯑꯗꯨꯒ ꯌꯨꯝꯗꯒꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯂꯩꯇꯦ ꯍꯥꯏꯅ ꯂꯧꯔꯤ꯫ " + SHORT,
    secs=[("ꯃꯁꯤ ꯀꯔꯝꯅ ꯆꯠꯂꯤꯕꯒꯦ", [
        "ꯅꯍꯥꯛ ꯂꯩꯕ ꯌꯨꯝ: ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯆꯍꯤ ꯑꯃꯗ ₹2 ꯂꯥꯈ ꯐꯥꯎꯕꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯝꯗꯒꯤ ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤ ꯃꯡꯕ ꯑꯣꯏꯅ ꯀꯛꯊꯣꯛꯂꯤ꯫ ꯂꯣꯟ ꯑꯗꯨ ꯌꯨꯝ ꯁꯦꯝꯖꯤꯟꯅꯕ ꯑꯣꯏꯔꯕꯗꯤ, ꯅꯠꯇ꯭ꯔꯒ ꯂꯣꯟ ꯂꯧꯈꯤꯕ ꯆꯍꯤꯒꯤ ꯑꯔꯣꯏꯕꯗꯒꯤ ꯆꯍꯤ ꯃꯉꯒꯤ ꯃꯇꯨꯡꯗ ꯌꯨꯝ ꯂꯣꯏꯔꯕꯗꯤ, ꯉꯝꯈꯩ ₹30,000 ꯑꯣꯏꯔꯦ꯫ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯀꯔꯤ ꯑꯃꯇ ꯐꯡꯗꯦ꯫"
        "",
        "ꯚꯥꯔꯥꯗ ꯄꯤꯈꯤꯕ ꯌꯨꯝ: ꯚꯥꯔꯥꯗꯒꯤ ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯇꯦꯛꯁ, 30%, ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ ꯄꯨꯝꯅꯃꯛ ꯀꯛꯊꯣꯛꯄ꯫ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯏꯟꯇꯔꯦꯁꯠ ꯚꯥꯔꯥꯗꯒꯤ ꯃꯄꯨꯡ ꯀꯛꯊꯣꯛꯂꯤ꯫ ꯃꯡꯕ ꯂꯦꯝꯂꯕꯗꯤ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯅ ꯃꯗꯨꯒꯤ ₹2 ꯂꯥꯈ ꯐꯥꯎꯕ ꯁꯦꯂꯥꯔꯤꯗꯒꯤ ꯀꯛꯊꯣꯛꯂꯤ ꯑꯗꯨꯒ ꯂꯦꯝꯂꯤꯕ ꯑꯗꯨ ꯆꯍꯤ 8 ꯐꯥꯎꯕ ꯃꯃꯡꯗ ꯄꯨꯊꯣꯛꯂꯤ; ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯅ ꯃꯗꯨ ꯂꯧꯗꯦ꯫"
        "",
        "ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ ꯑꯃꯁꯨꯡ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ: ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ 80Cꯗ, ꯅꯍꯥꯛꯀꯤ EPF, PPF ꯑꯃꯁꯨꯡ ꯏꯟꯁꯨꯔꯦꯟꯁꯒ ꯂꯣꯏꯅ ꯃꯅꯕ ₹1.5 ꯂꯥꯈꯀꯤ ꯃꯅꯨꯡꯗ꯫ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯑꯁꯤꯅ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ ꯌꯨꯝ ꯂꯣꯏꯕ ꯆꯍꯤꯗꯒꯤ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ꯫",
        "ꯄꯖꯦꯁꯟ ꯐꯡꯗ꯭ꯔꯤꯉꯩꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ: ꯌꯨꯝ ꯂꯣꯏꯕ ꯆꯍꯤꯗꯒꯤ ꯃꯅꯕ ꯁꯔꯨꯛ ꯃꯉꯗ ꯀꯛꯊꯣꯛꯂꯤ꯫ ꯅꯍꯥꯛ ꯂꯩꯕ ꯌꯨꯝꯒꯤꯗꯃꯛ ꯃꯁꯤ ꯃꯅꯕ ₹2 ꯂꯥꯈꯀꯤ ꯉꯝꯈꯩꯒꯤ ꯃꯅꯨꯡꯗ ꯂꯩ꯫",
        "ꯖꯥꯏꯟꯠ ꯂꯣꯟ: ꯀꯣ-ꯕꯣꯔꯣꯚꯔ ꯑꯣꯏꯕ ꯀꯣ-ꯑꯣꯅꯔ ꯈꯨꯗꯤꯡꯃꯛꯅ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜꯒꯤ ꯃꯁꯥꯒꯤ ꯁꯔꯨꯛ ꯀ꯭ꯂꯦꯝ ꯇꯧꯔꯤ, ꯃꯁꯥꯒꯤ ₹2 ꯂꯥꯈ ꯑꯃꯁꯨꯡ ₹1.5 ꯂꯥꯈꯀꯤ ꯉꯝꯈꯩꯒ ꯂꯣꯏꯅ꯫"]),
          ("ꯑꯥꯏꯟ ꯍꯧꯖꯤꯛ ꯀꯗꯥꯏꯗ ꯂꯩꯕꯒꯦ", [
        "ꯏꯟꯇꯔꯦꯁꯠ: 1961ꯒꯤ Actꯀꯤ ꯁꯦꯛꯁꯟ 24(b) ꯍꯧꯖꯤꯛ Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 22 ꯑꯣꯏꯔꯦ꯫ ꯃꯡꯕ ꯁꯦꯠ-ꯑꯣꯐ ꯑꯃꯁꯨꯡ ꯄꯨꯊꯣꯛꯄ: ꯁꯦꯛꯁꯟ 109 ꯑꯃꯁꯨꯡ 110.",
        "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ: ꯁꯦꯛꯁꯟ 202 (ꯑꯔꯤꯕ 115BAC)ꯅ ꯅꯍꯥꯛ ꯂꯩꯕ ꯌꯨꯝꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤ ꯃꯡꯕ ꯂꯧꯗꯦ꯫",
        "ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ ꯑꯃꯁꯨꯡ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ: 80C ꯍꯧꯖꯤꯛ ꯁꯦꯛꯁꯟ 123 ꯑꯣꯏꯔꯦ꯫ 80EE ꯑꯃꯁꯨꯡ 80EEA ꯍꯧꯖꯤꯛ ꯁꯦꯛꯁꯟ 130 ꯑꯃꯁꯨꯡ 131 ꯑꯣꯏꯔꯦ, ꯃꯃꯡꯀꯤ ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯉꯝꯈꯩꯁꯤꯡꯒ ꯂꯣꯏꯅ꯫"])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", ꯃꯔꯝꯗꯤ ꯂꯣꯟ ꯑꯗꯨ ꯁꯦꯝꯖꯤꯟꯅꯕ ꯑꯣꯏꯔꯦ ꯅꯠꯇ꯭ꯔꯒ ꯂꯣꯟ ꯂꯧꯈꯤꯕ ꯆꯍꯤꯗꯒꯤ ꯆꯍꯤ ꯃꯉꯗꯒꯤ ꯍꯦꯟꯅ ꯃꯇꯨꯡꯗ ꯌꯨꯝ ꯂꯣꯏꯈꯤ",
    ", after 80EE or 80EEA": ", 80EE ꯅꯠꯇ꯭ꯔꯒ 80EEAꯒꯤ ꯃꯇꯨꯡꯗ", ", inside the same cap": ", ꯃꯅꯕ ꯉꯝꯈꯩꯒꯤ ꯃꯅꯨꯡꯗ",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "ꯅꯍꯥꯛꯀꯤ ꯌꯨꯝ ꯂꯣꯟ", "The home": "ꯌꯨꯝ",
    "I live in it, or it’s empty": "ꯑꯩ ꯃꯁꯤꯗ ꯂꯩ, ꯅꯠꯇ꯭ꯔꯒ ꯃꯁꯤ ꯑꯍꯥꯡꯕ", "It’s let out": "ꯃꯁꯤ ꯚꯥꯔꯥꯗ ꯄꯤꯔꯦ",
    "Interest this year": "ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ",
    "From your lender’s certificate, for the whole loan": "ꯅꯍꯥꯛꯀꯤ ꯂꯣꯟ ꯄꯤꯕꯒꯤ ꯁꯦꯔꯇꯤꯐꯤꯀꯦꯠꯇꯒꯤ, ꯂꯣꯟ ꯄꯨꯝꯅꯃꯛꯀꯤ",
    "Principal repaid this year": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯍꯟꯅ ꯄꯤꯈꯤꯕ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ",
    "Your share of the loan and home, %": "ꯂꯣꯟ ꯑꯃꯁꯨꯡ ꯌꯨꯝꯗ ꯅꯍꯥꯛꯀꯤ ꯁꯔꯨꯛ, %",
    "For a joint loan with a co-owner; blank for 100%": "ꯀꯣ-ꯑꯣꯅꯔ ꯑꯃꯒ ꯖꯥꯏꯟꯠ ꯂꯣꯟꯒꯤꯗꯃꯛ; 100%ꯒꯤꯗꯃꯛ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ",
    "Rent you receive a year": "ꯆꯍꯤ ꯑꯃꯗ ꯐꯡꯕ ꯚꯥꯔꯥ", "Your whole home’s rent": "ꯅꯍꯥꯛꯀꯤ ꯌꯨꯝ ꯑꯄꯨꯝꯕꯒꯤ ꯚꯥꯔꯥ",
    "Property tax you pay a year": "ꯆꯍꯤ ꯑꯃꯗ ꯄꯤꯕ ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯇꯦꯛꯁ",
    "The loan was to": "ꯂꯣꯟ ꯂꯧꯈꯤꯕ ꯃꯔꯝ", "Buy or build": "ꯂꯩꯅꯕ ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯟꯅꯕ", "Repair or renovate": "ꯁꯦꯝꯖꯤꯟꯅꯕ ꯅꯠꯇ꯭ꯔꯒ ꯑꯅꯧꯍꯟꯅꯕ",
    "Bought under construction, first-home deductions, stamp duty": "ꯁꯦꯝꯃꯤꯟ ꯂꯩꯔꯤꯉꯩꯗ ꯂꯩꯈꯤꯕ, ꯑꯍꯟꯕ ꯌꯨꯝꯒꯤ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ, ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ",
    "When you got possession": "ꯄꯖꯦꯁꯟ ꯐꯡꯈꯤꯕ ꯃꯇꯝ", "Or when building was completed": "ꯅꯠꯇ꯭ꯔꯒ ꯌꯨꯝ ꯁꯦꯝꯕ ꯂꯣꯏꯈꯤꯕ ꯃꯇꯝ",
    "Before April 2022, or none": "ꯑꯦꯞꯔꯤꯜ 2022ꯒꯤ ꯃꯃꯡꯗ, ꯅꯠꯇ꯭ꯔꯒ ꯂꯩꯇꯦ", "2026-27, this year": "2026-27, ꯆꯍꯤ ꯑꯁꯤ",
    "Not finished yet": "ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯂꯣꯏꯗꯔꯤ",
    "Interest paid before that year, in total": "ꯆꯍꯤ ꯑꯗꯨꯒꯤ ꯃꯃꯡꯗ ꯄꯤꯈꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ, ꯑꯄꯨꯟꯕ",
    "Before possession; it comes off in five parts": "ꯄꯖꯦꯁꯟꯒꯤ ꯃꯃꯡꯗꯒꯤ; ꯃꯁꯤ ꯁꯔꯨꯛ ꯃꯉꯗ ꯀꯛꯊꯣꯛꯂꯤ",
    "Finished more than five years after the year you borrowed": "ꯂꯣꯟ ꯂꯧꯈꯤꯕ ꯆꯍꯤꯗꯒꯤ ꯆꯍꯤ ꯃꯉꯗꯒꯤ ꯍꯦꯟꯅ ꯃꯇꯨꯡꯗ ꯂꯣꯏꯈꯤ",
    "The limit for a home you live in drops to ₹30,000": "ꯅꯍꯥꯛ ꯂꯩꯕ ꯌꯨꯝꯒꯤ ꯉꯝꯈꯩ ₹30,000 ꯐꯥꯎꯕ ꯍꯟꯊꯍꯜꯂꯤ",
    "Extra deduction for a first home": "ꯑꯍꯟꯕ ꯌꯨꯝꯒꯤꯗꯃꯛ ꯍꯦꯟꯕ ꯗꯤꯗꯦꯛꯁꯟ",
    "Only if the loan and home meet its conditions": "ꯂꯣꯟ ꯑꯃꯁꯨꯡ ꯌꯨꯝꯅ ꯃꯒꯤ ꯃꯊꯧ ꯇꯥꯕ ꯐꯥꯎꯍꯜꯂꯕꯗꯤ ꯈꯛ",
    "No, or not sure": "ꯅꯠꯇꯦ, ꯅꯠꯇ꯭ꯔꯒ ꯆꯨꯝꯅ ꯈꯡꯗꯦ",
    "80EE: loan sanctioned in 2016-17": "80EE: 2016-17ꯗ ꯌꯥꯊꯡ ꯐꯡꯈꯤꯕ ꯂꯣꯟ",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: ꯑꯦꯞꯔꯤꯜ 2019ꯗꯒꯤ ꯃꯥꯔꯆ 2022 ꯐꯥꯎꯕ ꯌꯥꯊꯡ ꯐꯡꯈꯤꯕ ꯂꯣꯟ",
    "Stamp duty and registration paid this year": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯄꯤꯈꯤꯕ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯑꯃꯁꯨꯡ ꯔꯦꯒꯤꯁꯇ꯭ꯔꯦꯁꯟ",
    "For 80C, in the year you bought": "80Cꯒꯤꯗꯃꯛ, ꯂꯩꯈꯤꯕ ꯆꯍꯤꯗ",
    "Tax-free HRA you claim": "ꯅꯍꯥꯛꯅ ꯀ꯭ꯂꯦꯝ ꯇꯧꯕ ꯇꯦꯛꯁ ꯂꯩꯇꯕ HRA",
    "Old regime only; work it out with the HRA calculator": "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯈꯛ; HRA ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔꯅ ꯍꯤꯁꯥꯕ ꯇꯧꯕꯤꯌꯨ",
    "Interest and the like": "ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯑꯗꯨꯒꯨꯝꯕꯁꯤꯡ", "Your other old-regime deductions": "ꯅꯍꯥꯛꯀꯤ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯑꯇꯣꯞꯄ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ",
    "Your own EPF a year": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯅꯍꯥꯛ ꯃꯁꯥꯒꯤ EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "ꯃꯁꯤꯅ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜꯒ ꯂꯣꯏꯅ 80Cꯒꯤ ₹1.5 ꯂꯥꯈꯀꯤ ꯉꯝꯈꯩ ꯁꯔꯨꯛ ꯌꯦꯟꯈꯠꯂꯤ",
    "Other 80C: PPF, ELSS, insurance, school fees": "ꯑꯇꯣꯞꯄ 80C: PPF, ELSS, ꯏꯟꯁꯨꯔꯦꯟꯁ, ꯁ꯭ꯀꯨꯜ ꯐꯤ",
    "Other deductions: 80D, NPS and the like": "ꯑꯇꯣꯞꯄ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ: 80D, NPS ꯑꯃꯁꯨꯡ ꯑꯗꯨꯒꯨꯝꯕꯁꯤꯡ",
    "Prepay the loan or not?": "ꯂꯣꯟ ꯃꯃꯡꯗ ꯄꯤꯊꯣꯛꯀꯗꯔ ꯅꯠꯇ꯭ꯔꯒ ꯅꯠꯇꯦ?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "ꯅꯍꯥꯛꯀꯤ ꯁꯔꯨꯛ 0%ꯗꯒꯤ ꯍꯦꯟꯕ ꯑꯃꯁꯨꯡ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯦꯟꯕꯗꯤ 100% ꯑꯣꯏꯒꯗꯕꯅꯤ꯫",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "ꯅꯍꯥꯛꯀꯤ ꯂꯣꯟ ꯄꯤꯕꯒꯤ ꯁꯦꯔꯇꯤꯐꯤꯀꯦꯠꯇꯒꯤ ꯆꯍꯤ ꯑꯁꯤꯗ ꯄꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "The property tax is more than the rent. Check the two figures.": "ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯇꯦꯛꯁ ꯚꯥꯔꯥꯗꯒꯤ ꯍꯦꯟꯅꯦ꯫ ꯃꯁꯤꯡ ꯑꯅꯤ ꯑꯁꯤ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "ꯌꯨꯝ ꯂꯣꯏꯗꯔꯤꯐꯥꯎꯕ ꯀꯛꯊꯣꯛꯄ ꯀꯔꯤ ꯑꯃꯇ ꯂꯩꯇꯦ: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "ꯌꯨꯝ ꯂꯣꯏꯗꯔꯤꯐꯥꯎꯕ ꯀꯛꯊꯣꯛꯄ ꯀꯔꯤ ꯑꯃꯇ ꯂꯩꯇꯦ: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "ꯄꯖꯦꯁꯟꯒꯤ ꯃꯃꯡꯗ ꯄꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ ꯌꯨꯝ ꯂꯣꯏꯕ ꯆꯍꯤꯗꯒꯤ ꯃꯅꯕ ꯁꯔꯨꯛ ꯃꯉꯗ ꯀꯛꯊꯣꯛꯂꯤ, ꯑꯗꯨꯒ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯑꯁꯤꯅ 80Cꯒꯤꯗꯃꯛ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ ꯃꯗꯨꯗꯒꯤ ꯈꯛ ꯂꯧꯔꯤ꯫",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "ꯃꯁꯤꯅ ꯀꯌꯥ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯟꯕꯒꯦ ꯑꯃꯁꯨꯡ ꯀꯅꯥꯒꯤ ꯔꯦꯖꯤꯝ ꯇꯦꯛꯁ ꯍꯟꯊꯕꯒꯦ ꯌꯦꯡꯅꯕ ꯅꯍꯥꯛꯀꯤ ꯁꯦꯂꯥꯔꯤ ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Keep every interest certificate.": "ꯏꯟꯇꯔꯦꯁꯠꯀꯤ ꯁꯦꯔꯇꯤꯐꯤꯀꯦꯠ ꯈꯨꯗꯤꯡꯃꯛ ꯊꯝꯕꯤꯌꯨ꯫",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "ꯌꯨꯝ ꯂꯣꯏꯕ ꯆꯍꯤꯒꯤ ꯃꯃꯡꯀꯤ 31 ꯃꯥꯔꯆ ꯐꯥꯎꯕ ꯄꯤꯈꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ ꯄꯨꯟꯁꯤꯟꯕꯤꯌꯨ; ꯃꯗꯨꯗꯒꯤ ꯆꯍꯤ ꯃꯉ ꯐꯥꯎꯕ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯃꯒꯤ ꯁꯔꯨꯛ ꯃꯉꯒꯤ ꯑꯃ ꯀꯛꯊꯣꯛꯂꯤ꯫",
    "The new regime can’t use the loss.": "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯅ ꯃꯡꯕ ꯁꯤꯖꯤꯟꯅꯕ ꯉꯝꯗꯦ꯫",
    "The new regime is still cheaper.": "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ ꯍꯧꯖꯤꯛꯁꯨ ꯇꯦꯛꯁ ꯍꯟꯊꯔꯤ꯫",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "ꯅꯍꯥꯛꯅ HRAꯁꯨ ꯀ꯭ꯂꯦꯝ ꯇꯧꯔꯤ: ꯃꯁꯤ ꯅꯍꯥꯛ ꯚꯥꯔꯥꯒꯤ ꯌꯨꯝꯗ ꯂꯩꯔꯕꯗꯤ ꯈꯛ ꯆꯠꯂꯤ, ꯈꯨꯗꯝ ꯑꯣꯏꯅ ꯅꯍꯥꯛꯀꯤ ꯃꯁꯥꯒꯤ ꯌꯨꯝ ꯑꯇꯣꯞꯄ ꯁꯍꯔꯗ ꯂꯩꯕꯒꯤ ꯃꯔꯝꯅ ꯅꯠꯇ꯭ꯔꯒ ꯍꯧꯖꯤꯛꯁꯨ ꯁꯦꯝꯃꯤꯟ ꯂꯩꯔꯤꯕꯒꯤ ꯃꯔꯝꯅ꯫",
    "Your share of the interest": "ꯏꯟꯇꯔꯦꯁꯠꯇ ꯅꯍꯥꯛꯀꯤ ꯁꯔꯨꯛ", "Rent after property tax": "ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯇꯦꯛꯁꯒꯤ ꯃꯇꯨꯡꯗꯒꯤ ꯚꯥꯔꯥ",
    "Less 30% for repairs": "ꯀꯛꯊꯣꯛꯄ: ꯁꯦꯝꯖꯤꯟꯅꯕꯒꯤꯗꯃꯛ 30%", "Interest deducted, old regime": "ꯀꯛꯊꯣꯛꯄ ꯏꯟꯇꯔꯦꯁꯠ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ",
    "Interest above the limit": "ꯉꯝꯈꯩꯒꯤ ꯃꯊꯛꯀꯤ ꯏꯟꯇꯔꯦꯁꯠ", "Principal and stamp duty in 80C": "80Cꯗ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ ꯑꯃꯁꯨꯡ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ",
    "Income or loss from the house": "ꯌꯨꯝꯗꯒꯤ ꯏꯟꯀꯝ ꯅꯠꯇ꯭ꯔꯒ ꯃꯡꯕ", "Loss carried forward, old regime": "ꯃꯃꯡꯗ ꯄꯨꯊꯣꯛꯄ ꯃꯡꯕ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ",
    "Loss lost in the new regime": "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯊꯥꯎꯔꯤꯕ ꯃꯡꯕ", "Old regime tax": "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯇꯦꯛꯁ",
    "Your co-owner’s share: interest": "ꯀꯣ-ꯑꯣꯅꯔꯒꯤ ꯁꯔꯨꯛ: ꯏꯟꯇꯔꯦꯁꯠ", "Your co-owner’s share: principal": "ꯀꯣ-ꯑꯣꯅꯔꯒꯤ ꯁꯔꯨꯛ: ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ",
    "Your share": "ꯅꯍꯥꯛꯀꯤ ꯁꯔꯨꯛ", "Rent less property tax": "ꯚꯥꯔꯥꯗꯒꯤ ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯇꯦꯛꯁ ꯀꯛꯊꯣꯛꯄ",
    "Less 30% standard deduction": "ꯀꯛꯊꯣꯛꯄ: 30% ꯁ꯭ꯇꯦꯟꯗꯔꯗ ꯗꯤꯗꯦꯛꯁꯟ", "Whatever you spend on repairs": "ꯁꯦꯝꯖꯤꯟꯅꯕꯗ ꯅꯍꯥꯛꯅ ꯀꯔꯤ ꯁꯦꯟꯕꯁꯨ",
    "Less interest": "ꯀꯛꯊꯣꯛꯄ: ꯏꯟꯇꯔꯦꯁꯠ", "In full, in both regimes": "ꯃꯄꯨꯡ, ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ", "Interest": "ꯏꯟꯇꯔꯦꯁꯠ",
    "Pre-construction interest": "ꯁꯦꯝꯃꯤꯟ ꯂꯣꯏꯗꯔꯤꯉꯩꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ", "Income from the house": "ꯌꯨꯝꯗꯒꯤ ꯏꯟꯀꯝ",
    "Loss from the house, old regime": "ꯌꯨꯝꯗꯒꯤ ꯃꯡꯕ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ", "Negative is a loss": "ꯃꯥꯏꯅꯁ ꯑꯣꯏꯔꯕꯗꯤ ꯃꯡꯕꯅꯤ",
    "Set off against other income, old regime": "ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯗꯒꯤ ꯁꯦꯠ-ꯑꯣꯐ ꯇꯧꯕ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ",
    "Carried forward, old regime": "ꯃꯃꯡꯗ ꯄꯨꯊꯣꯛꯄ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ",
    "Against house income for up to 8 years": "ꯌꯨꯝꯒꯤ ꯏꯟꯀꯝꯗꯒꯤ ꯆꯍꯤ 8 ꯐꯥꯎꯕ",
    "80C room left": "80Cꯗ ꯂꯦꯝꯂꯤꯕ ꯉꯝꯈꯩ", "Principal and stamp duty used": "ꯁꯤꯖꯤꯟꯅꯕ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ ꯑꯃꯁꯨꯡ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ",
    "Old regime tax without the loan": "ꯂꯣꯟ ꯌꯥꯎꯗꯕ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯇꯦꯛꯁ",
    "New regime tax without the loan": "ꯂꯣꯟ ꯌꯥꯎꯗꯕ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯇꯦꯛꯁ", "New regime tax with it": "ꯃꯁꯤ ꯌꯥꯎꯕ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯇꯦꯛꯁ",
    "Interest comes off the rent; a loss isn’t set off": "ꯏꯟꯇꯔꯦꯁꯠ ꯚꯥꯔꯥꯗꯒꯤ ꯀꯛꯊꯣꯛꯂꯤ; ꯃꯡꯕ ꯁꯦꯠ-ꯑꯣꯐ ꯇꯧꯗꯦ",
    "Nothing for a home you live in": "ꯅꯍꯥꯛ ꯂꯩꯕ ꯌꯨꯝꯒꯤꯗꯃꯛ ꯀꯔꯤ ꯑꯃꯇ ꯂꯩꯇꯦ", "Saved": "ꯍꯟꯊꯍꯟꯕ",
    "Cheaper regime without the loan minus cheaper regime with it": "ꯂꯣꯟ ꯌꯥꯎꯗꯕ ꯇꯦꯛꯁ ꯍꯟꯊꯕ ꯔꯦꯖꯤꯝꯗꯒꯤ ꯂꯣꯟ ꯌꯥꯎꯕ ꯇꯦꯛꯁ ꯍꯟꯊꯕ ꯔꯦꯖꯤꯝ ꯀꯛꯊꯣꯛꯄ",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯅ ꯅꯍꯥꯛ ꯂꯩꯕ ꯌꯨꯝꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ, ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ ꯑꯃꯁꯨꯡ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ, ꯑꯃꯁꯨꯡ 80EE ꯅꯠꯇ꯭ꯔꯒ 80EEA ꯂꯧꯔꯤ; ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯅ ꯚꯥꯔꯥꯗ ꯄꯤꯈꯤꯕ ꯌꯨꯝꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯈꯛ, ꯃꯒꯤ ꯚꯥꯔꯥꯒꯤ ꯃꯊꯛꯇ ꯂꯧꯔꯤ꯫",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ ꯁꯤꯖꯤꯟꯅꯅꯕ ꯅꯍꯥꯛꯅ ꯔꯤꯇꯔꯟ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯐꯥꯏꯜ ꯇꯧꯒꯗꯕꯅꯤ, ꯁꯦꯂꯥꯔꯤ ꯐꯡꯕ ꯃꯤ ꯀꯌꯥꯒꯤꯗꯃꯛ 31 ꯖꯨꯂꯥꯏ꯫",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EEꯒꯤꯗꯃꯛ ꯂꯣꯟ ꯑꯗꯨ 1 ꯑꯦꯞꯔꯤꯜ 2016ꯗꯒꯤ 31 ꯃꯥꯔꯆ 2017 ꯐꯥꯎꯕꯒꯤ ꯃꯔꯛꯇ ꯌꯥꯊꯡ ꯐꯡꯈꯤꯒꯗꯕꯅꯤ, ₹35 ꯂꯥꯈ ꯐꯥꯎꯕ, ꯃꯃꯜ ₹50 ꯂꯥꯈ ꯐꯥꯎꯕ ꯂꯩꯕ ꯌꯨꯝꯒꯤꯗꯃꯛ, ꯑꯗꯨꯒ ꯃꯇꯝ ꯑꯗꯨꯗ ꯑꯇꯣꯞꯄ ꯌꯨꯝ ꯂꯩꯔꯣꯏꯗꯕꯅꯤ꯫",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEAꯒꯤꯗꯃꯛ ꯂꯣꯟ ꯑꯗꯨ 1 ꯑꯦꯞꯔꯤꯜ 2019ꯗꯒꯤ 31 ꯃꯥꯔꯆ 2022 ꯐꯥꯎꯕꯒꯤ ꯃꯔꯛꯇ ꯌꯥꯊꯡ ꯐꯡꯈꯤꯒꯗꯕꯅꯤ, ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯃꯃꯜ ₹45 ꯂꯥꯈ ꯐꯥꯎꯕ ꯂꯩꯕ ꯌꯨꯝꯒꯤꯗꯃꯛ, ꯃꯇꯝ ꯑꯗꯨꯗ ꯑꯇꯣꯞꯄ ꯌꯨꯝ ꯂꯩꯔꯣꯏꯗꯕꯅꯤ, ꯑꯗꯨꯒ 80EEꯒꯤ ꯃꯈꯗ ꯀ꯭ꯂꯦꯝ ꯇꯧꯈꯤꯗꯕꯅꯤ꯫",
    "Interest deducted": "ꯀꯛꯊꯣꯛꯄ ꯏꯟꯇꯔꯦꯁꯠ", "Principal in 80C": "80Cꯗ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ", "80EE or 80EEA": "80EE ꯅꯠꯇ꯭ꯔꯒ 80EEA",
    "Saved by the loan": "ꯂꯣꯟꯅ ꯍꯟꯊꯍꯟꯕ", "Loss not used": "ꯁꯤꯖꯤꯟꯅꯗꯕ ꯃꯡꯕ", "Principal": "ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ",
    "Tax without the loan": "ꯂꯣꯟ ꯌꯥꯎꯗꯕ ꯇꯦꯛꯁ", "Tax with the loan": "ꯂꯣꯟ ꯌꯥꯎꯕ ꯇꯦꯛꯁ",
    "My home isn’t finished yet, so nothing is deductible this year.": "ꯑꯩꯒꯤ ꯌꯨꯝ ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯂꯣꯏꯗꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯆꯍꯤ ꯑꯁꯤꯗ ꯀꯔꯤ ꯑꯃꯇ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯗꯦ꯫",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "ꯅꯍꯥꯛꯅ <em>$1</em> ꯀꯛꯊꯣꯛꯄ ꯌꯥꯏ"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "ꯅꯍꯥꯛꯅ $1 ꯀꯛꯊꯣꯛꯄ ꯌꯥꯏ"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "ꯅꯍꯥꯛꯀꯤ ꯌꯨꯝ ꯂꯣꯟꯅ ꯆꯍꯤ ꯑꯁꯤꯗ ꯇꯦꯛꯁ <em>$1</em> ꯍꯟꯊꯍꯜꯂꯤ"),
    (r"^Your home loan saves " + A + r" in tax this year$", "ꯅꯍꯥꯛꯀꯤ ꯌꯨꯝ ꯂꯣꯟꯅ ꯆꯍꯤ ꯑꯁꯤꯗ ꯇꯦꯛꯁ $1 ꯍꯟꯊꯍꯜꯂꯤ"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ: $1 (ꯂꯣꯟ ꯌꯥꯎꯗꯕꯗꯒꯤ $2 ꯍꯟꯊꯕ). ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ: $3 ($4 ꯍꯟꯊꯕ). $5 ꯔꯦꯖꯤꯝ $6 ꯍꯟꯊꯕꯅꯤ꯫"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ: $1 (ꯂꯣꯟ ꯌꯥꯎꯗꯕꯗꯒꯤ $2 ꯍꯟꯊꯕ). ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ: $3 ($4 ꯍꯟꯊꯕ). $5 ꯔꯦꯖꯤꯝ ꯇꯦꯛꯁ ꯍꯟꯊꯕꯅꯤ꯫"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ: $1 (ꯂꯣꯟ ꯌꯥꯎꯗꯕꯗꯒꯤ $2 ꯍꯟꯊꯕ). ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ: $3, ꯃꯁꯤꯗ ꯅꯍꯥꯛ ꯂꯩꯕ ꯌꯨꯝꯒꯤꯗꯃꯛ ꯀꯔꯤ ꯑꯃꯇ ꯐꯡꯗꯦ꯫ $4 ꯔꯦꯖꯤꯝ $5 ꯍꯟꯊꯕꯅꯤ꯫"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ: $1 (ꯂꯣꯟ ꯌꯥꯎꯗꯕꯗꯒꯤ $2 ꯍꯟꯊꯕ). ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ: $3, ꯃꯁꯤꯗ ꯅꯍꯥꯛ ꯂꯩꯕ ꯌꯨꯝꯒꯤꯗꯃꯛ ꯀꯔꯤ ꯑꯃꯇ ꯐꯡꯗꯦ꯫ $4 ꯔꯦꯖꯤꯝ ꯇꯦꯛꯁ ꯍꯟꯊꯕꯅꯤ꯫"),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1ꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯇ ꯗꯤꯗꯦꯛꯁꯟ ꯐꯡꯗꯦ꯫"),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "ꯅꯍꯥꯛ ꯂꯩꯕ ꯌꯨꯝꯒꯤ ꯉꯝꯈꯩ ꯆꯍꯤ ꯑꯃꯗ $1 ꯑꯣꯏꯔꯦ$2$3. ꯌꯨꯝ ꯚꯥꯔꯥꯗ ꯄꯤꯈꯔꯕꯗꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯄꯨꯝꯅꯃꯛ ꯚꯥꯔꯥꯒꯤ ꯃꯊꯛꯇ ꯂꯧꯔꯒꯗꯕꯅꯤ꯫"),
    (r"^" + A + r" of the loss carries forward\.$", "$1ꯒꯤ ꯃꯡꯕ ꯃꯃꯡꯗ ꯆꯠꯂꯤ꯫"),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤ ꯃꯡꯕꯒꯤ ₹2 ꯂꯥꯈ ꯈꯛ ꯆꯍꯤ ꯑꯁꯤꯗ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯗꯒꯤ ꯀꯛꯊꯣꯛꯂꯤ; ꯂꯦꯝꯂꯤꯕ ꯑꯗꯨ ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯀꯗꯕ ꯆꯍꯤ 8ꯗ ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤ ꯏꯟꯀꯝꯗꯒꯤ ꯁꯦꯠ-ꯑꯣꯐ ꯇꯧꯕ ꯌꯥꯏ꯫ "
     "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ $1ꯒꯤ ꯃꯡꯕ ꯄꯨꯝꯅꯃꯛ ꯊꯥꯎꯔꯤ꯫"),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "ꯌꯨꯝꯗꯒꯤ ꯅꯍꯥꯛꯀꯤ $1ꯒꯤ ꯃꯡꯕꯅ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯅꯍꯥꯛꯀꯤ ꯁꯦꯂꯥꯔꯤ ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯍꯟꯊꯍꯟꯕ ꯉꯝꯗꯦ, ꯑꯗꯨꯒ ꯃꯃꯡꯗ ꯄꯨꯊꯣꯛꯄꯁꯨ ꯌꯥꯗꯦ꯫ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯃꯁꯤ ꯄꯨꯝꯅꯃꯛ ꯆꯍꯤ ꯑꯁꯤꯃꯛꯇ ꯀꯛꯊꯣꯛꯂꯤ꯫"),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯅꯍꯥꯛ ꯂꯩꯕ ꯌꯨꯝꯒꯤꯗꯃꯛ ꯀꯔꯤ ꯑꯃꯇ ꯐꯡꯗꯦ, ꯑꯗꯨꯕꯨ ꯂꯣꯟ ꯌꯥꯎꯅꯁꯨ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ $1 ꯍꯦꯟꯅ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫ ꯅꯍꯥꯛꯀꯤ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ ꯃꯗꯨꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ ꯈꯛ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜꯅ ꯃꯇꯦꯡ ꯄꯟꯒꯤ꯫"
     ""),
    (r"^Pre-construction interest, part (\d) of 5$", "ꯁꯦꯝꯃꯤꯟ ꯂꯣꯏꯗꯔꯤꯉꯩꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ, ꯁꯔꯨꯛ 5ꯒꯤ $1"),
    (r"^(80EEA?) on interest above the limit$", "ꯉꯝꯈꯩꯒꯤ ꯃꯊꯛꯀꯤ ꯏꯟꯇꯔꯦꯁꯠꯇ $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "ꯏꯟꯇꯔꯦꯁꯠ $2 ꯑꯃꯁꯨꯡ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ $3ꯒꯤ $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "ꯅꯍꯥꯛ ꯂꯩꯕ ꯌꯨꯝꯒꯤꯗꯃꯛ $1 ꯐꯥꯎꯕ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯈꯛ"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, ꯁꯔꯨꯛ 5ꯒꯤ $2$3"),
    (r"^Up to " + _RS + r" a year$", "ꯆꯍꯤ ꯑꯃꯗ $1 ꯐꯥꯎꯕ"),
    (r"^Interest above the limit, up to " + A + r"$", "ꯉꯝꯈꯩꯒꯤ ꯃꯊꯛꯀꯤ ꯏꯟꯇꯔꯦꯁꯠ, $1 ꯐꯥꯎꯕ"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1ꯗꯒꯤ EPF $2 ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ 80C $3 ꯀꯛꯊꯣꯛꯄ"),
    (r"^" + A + r" paid$", "$1 ꯄꯤꯈꯔꯦ"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "ꯕꯣꯔꯣꯚꯔ ꯑꯣꯏꯕ ꯑꯃꯁꯨꯡ ꯃꯁꯥꯒꯤ ꯁꯦꯜꯅ ꯄꯤꯕ ꯀꯣ-ꯑꯣꯅꯔ ꯈꯨꯗꯤꯡꯃꯛꯅ ꯃꯁꯥꯒꯤ ꯔꯤꯇꯔꯟꯗ ꯃꯁꯥꯒꯤ ꯁꯔꯨꯛ ꯀ꯭ꯂꯦꯝ ꯇꯧꯔꯤ, ꯃꯁꯥꯒꯤ $1 ꯑꯃꯁꯨꯡ $2ꯒꯤ ꯉꯝꯈꯩꯒ ꯂꯣꯏꯅ꯫"),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "ꯑꯩꯒꯤ ꯌꯨꯝ ꯂꯣꯟꯅ ꯆꯍꯤ ꯑꯁꯤꯗ ꯑꯩꯒꯤ ꯇꯦꯛꯁ $1 ꯍꯟꯊꯍꯜꯂꯤ꯫"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯑꯃꯁꯨꯡ ꯆꯍꯤꯁꯨ",
    "Joint loan, or a loan for repairs":
        "ꯄꯨꯟꯅ ꯂꯧꯕ ꯂꯣꯟ, ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯃꯗꯣꯛꯅꯕ ꯂꯣꯟ",
    "Can lower what you can claim":
        "ꯅꯍꯥꯛꯅ ꯀ꯭ꯂꯦꯝ ꯇꯧꯕ ꯌꯥꯕ ꯑꯗꯨ ꯃꯁꯤꯅ ꯍꯟꯊꯍꯟꯕ ꯌꯥꯏ",
})
