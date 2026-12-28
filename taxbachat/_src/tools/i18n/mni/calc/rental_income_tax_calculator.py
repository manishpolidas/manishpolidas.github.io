"""Manipuri page hi/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ꯚꯥꯔꯥ ꯏꯟꯀꯝꯒꯤ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    title=f"ꯚꯥꯔꯥ ꯏꯟꯀꯝꯒꯤ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ: 30% ꯗꯤꯗꯦꯛꯁꯟ, ꯏꯟꯇꯔꯦꯁꯠ, TDS, ꯃꯤꯇꯩꯂꯣꯟꯗ, {Y} | {C.SITE_NAME}",
    desc="ꯚꯥꯔꯥꯗ ꯄꯤꯈꯤꯕ ꯌꯨꯝꯒꯤ ꯚꯥꯔꯥ ꯑꯃꯁꯨꯡ ꯈꯔꯆ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯌꯨꯝꯗꯒꯤ ꯏꯟꯀꯝ ꯅꯠꯇ꯭ꯔꯒ ꯃꯡꯕ, 30% ꯗꯤꯗꯦꯛꯁꯟ, ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯇꯦꯛꯁ, ꯂꯣꯟꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ, ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯅ ꯀꯛꯄ TDS ꯑꯃꯁꯨꯡ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯇꯦꯛꯁ꯫",
    blurb="ꯚꯥꯔꯥꯗ ꯄꯤꯈꯤꯕ ꯌꯨꯝꯒꯤ ꯇꯦꯛꯁ: 30% ꯗꯤꯗꯦꯛꯁꯟ, ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯇꯦꯛꯁ, ꯂꯣꯟꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ, ꯃꯡꯕ, ꯀꯣ-ꯑꯣꯅꯔ ꯑꯃꯁꯨꯡ TDS, ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ꯫",
    h1="ꯚꯥꯔꯥ ꯏꯟꯀꯝꯒꯤ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯚꯥꯔꯥꯗ ꯄꯤꯈꯤꯕ ꯌꯨꯝꯒꯤ ꯚꯥꯔꯥ ꯑꯃꯁꯨꯡ ꯃꯗꯨꯒꯤꯗꯃꯛ ꯅꯍꯥꯛꯀꯤ ꯈꯔꯆ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯅꯍꯥꯛꯅ ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯗꯒꯤ ꯏꯟꯀꯝ ꯅꯠꯇ꯭ꯔꯒ ꯃꯡꯕ, ꯃꯡꯕ ꯑꯗꯨꯒꯤ ꯁꯔꯨꯛ ꯀꯌꯥ ꯍꯧꯖꯤꯛ ꯁꯤꯖꯤꯟꯅꯕ ꯌꯥꯕꯒꯦ, ꯅꯍꯥꯛꯀꯤ ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯅ TDS ꯀꯌꯥ ꯀꯛꯄ ꯌꯥꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯑꯔꯤꯕ ꯑꯃꯁꯨꯡ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯌꯦꯉꯅꯤ꯫"
         "",
    small="ꯚꯥꯔꯥ ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤ ꯏꯟꯀꯝ ꯑꯣꯏꯅ ꯂꯧꯔꯤ꯫ ꯌꯨꯝ ꯑꯗꯨ ꯂꯩꯅꯕ ꯌꯨꯝ ꯑꯣꯏꯔꯦ, ꯅꯍꯥꯛꯅ ꯊꯥ ꯍꯟꯊꯅ ꯍꯥꯞꯆꯤꯟꯗ꯭ꯔꯕꯗꯤ ꯇꯦꯛꯁ ꯆꯍꯤ ꯑꯄꯨꯝꯕꯗ ꯚꯥꯔꯥꯗ ꯄꯤꯏ, ꯌꯨꯝ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤꯅꯤ, ꯑꯗꯨꯒ 2% ꯅꯠꯇ꯭ꯔꯒ 10% TDS ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯒꯤ ꯃꯈꯜꯗ ꯃꯇꯨꯡ ꯏꯟꯔꯤ ꯍꯥꯏꯅ ꯂꯧꯔꯤ꯫ ꯑꯇꯣꯞꯄ ꯂꯩꯕꯛꯇ ꯄꯤꯈꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ, ꯌꯨꯝꯕꯨ ꯕꯤꯖꯤꯅꯦꯁꯇ ꯁꯤꯖꯤꯟꯅꯕ ꯑꯃꯁꯨꯡ ꯄꯣꯠ ꯑꯣꯏꯅ ꯄꯤꯕ ꯚꯥꯔꯥ ꯂꯧꯍꯟꯗꯦ꯫ "
          "" + SHORT,
    secs=[("ꯃꯁꯤ ꯀꯔꯝꯅ ꯆꯠꯂꯤꯕꯒꯦ", [
        "ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯃꯜ (ꯑꯟꯅꯨꯑꯜ ꯚꯂꯨꯑꯦ): ꯌꯨꯝ ꯑꯗꯨ ꯀꯌꯥ ꯚꯥꯔꯥ ꯐꯡꯕ ꯌꯥꯕꯒꯦ ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯅ ꯐꯡꯕ ꯚꯥꯔꯥ, ꯃꯗꯨꯁꯤꯡꯒꯤ ꯃꯔꯛꯇ ꯍꯦꯟꯕ ꯑꯗꯨ꯫ ꯆꯍꯤꯒꯤ ꯁꯔꯨꯛ ꯈꯠꯇ ꯌꯨꯝ ꯑꯍꯥꯡꯕ ꯂꯩꯔꯕꯗꯤ ꯑꯗꯨꯒ ꯚꯥꯔꯥ ꯐꯡꯕ ꯌꯥꯕ ꯑꯗꯨꯗꯒꯤ ꯍꯟꯊꯅ ꯐꯡꯈꯤꯔꯕꯗꯤ, ꯐꯡꯕ ꯚꯥꯔꯥ ꯑꯗꯨꯃꯛ ꯂꯧꯔꯤ꯫"
        "",
        "ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯇꯦꯛꯁ ꯀꯛꯊꯣꯛꯄ: ꯆꯍꯤ ꯑꯁꯤꯗ ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕ ꯃ꯭ꯌꯨꯅꯤꯁꯤꯄꯜ ꯇꯦꯛꯁ ꯀꯛꯊꯣꯛꯂꯤ꯫ ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯅ ꯄꯤꯈꯤꯕ ꯇꯦꯛꯁ ꯅꯠꯇꯦ꯫",
        "30% ꯀꯛꯊꯣꯛꯄ: ꯂꯦꯝꯂꯤꯕ ꯁꯔꯨꯛ ꯑꯗꯨꯒꯤ 30%, ꯁꯦꯝꯖꯤꯟꯅꯕ ꯑꯃꯁꯨꯡ ꯌꯦꯡꯁꯤꯟꯕꯒꯤꯗꯃꯛ꯫ ꯕꯤꯜ ꯑꯃꯇ ꯃꯊꯧ ꯇꯥꯗꯦ꯫",
        "ꯏꯟꯇꯔꯦꯁꯠ ꯀꯛꯊꯣꯛꯄ: ꯌꯨꯝꯒꯤ ꯂꯣꯟꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯄꯨꯝꯅꯃꯛ, ꯉꯝꯈꯩ ꯂꯩꯇꯦ꯫ ꯌꯨꯝ ꯂꯣꯏꯗꯔꯤꯉꯩꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯁꯔꯨꯛ 5ꯗ ꯂꯛꯂꯤ꯫",
        "ꯂꯦꯝꯂꯤꯕ ꯑꯗꯨꯒꯤ ꯇꯦꯛꯁ: ꯄ꯭ꯔꯐꯤꯠ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯗ ꯍꯥꯞꯆꯤꯜꯂꯤ꯫ ꯃꯡꯕ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ₹2 ꯂꯥꯈ ꯐꯥꯎꯕ ꯀꯛꯊꯣꯛꯂꯤ, ꯑꯅꯧꯕꯗ ꯀꯔꯤ ꯑꯃꯇ ꯀꯛꯊꯣꯛꯇꯦ꯫"]),
          ("ꯈꯡꯖꯤꯟꯕꯤꯌꯨ", [
        "30%ꯒꯤ ꯃꯅꯨꯡꯗꯃꯛ ꯁꯦꯝꯖꯤꯟꯅꯕ, ꯚꯥꯔꯥ ꯈꯣꯝꯕ ꯑꯃꯁꯨꯡ ꯌꯦꯡꯁꯤꯟꯕꯒꯤ ꯈꯔꯆ ꯄꯨꯝꯅꯃꯛ ꯌꯥꯎꯔꯤ; ꯁꯦꯝꯖꯤꯟꯅꯕ ꯇꯣꯉꯥꯟꯅ ꯀꯛꯊꯣꯛꯄꯤꯒꯅꯨ꯫",
        "TDS ꯀꯛꯈ꯭ꯔꯕꯁꯨ ꯚꯥꯔꯥ ꯄꯨꯝꯅꯃꯛ ꯎꯠꯄꯤꯌꯨ, ꯑꯗꯨꯗꯒꯤ Form 26ASꯗꯒꯤ TDSꯒꯤ ꯀ꯭ꯔꯦꯗꯤꯠ ꯂꯧꯕꯤꯌꯨ꯫",
        "ꯃꯤ ꯑꯃ ꯅꯠꯇ꯭ꯔꯒ HUF ꯑꯣꯏꯕ ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯅ ꯊꯥ ꯑꯃꯗ ₹50,000ꯗꯒꯤ ꯍꯦꯟꯕ ꯚꯥꯔꯥ ꯄꯤꯔꯕꯗꯤ 2% ꯀꯛꯂꯤ; ꯀꯝꯄꯅꯤ ꯅꯠꯇ꯭ꯔꯒ ꯐꯔꯝꯅ ꯕꯤꯜꯗꯤꯡꯒꯤꯗꯃꯛ 10% (ꯁꯦꯛꯁꯟ 393).",
        "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯚꯥꯔꯥꯒꯤ ꯌꯨꯝꯒꯤ ꯃꯡꯕꯅ ꯅꯍꯥꯛꯀꯤ ꯁꯦꯂꯥꯔꯤ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯟꯗꯦ ꯑꯗꯨꯒ ꯃꯇꯝ ꯄꯨꯝꯅꯃꯛꯀꯤꯗꯃꯛ ꯊꯥꯎꯔꯤ꯫ ꯃꯡꯕ ꯑꯆꯧꯕ ꯑꯣꯏꯔꯕꯗꯤ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛ ꯆꯡꯗꯝꯅꯕꯤꯌꯨ꯫",
        "ꯗꯤꯠꯇ ꯁꯔꯨꯛꯁꯤꯡ ꯏꯈꯔꯕꯗꯤ ꯑꯗꯨꯒ ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯅ ꯃꯁꯥꯒꯤ ꯁꯦꯜꯅ ꯄꯤꯈꯔꯕꯗꯤ ꯀꯣ-ꯑꯣꯅꯔ ꯈꯨꯗꯤꯡꯃꯛꯅ ꯃꯁꯥꯒꯤ ꯁꯔꯨꯛ ꯎꯠꯂꯤ꯫"])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "ꯚꯥꯔꯥ", "Rent you get each month": "ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯐꯡꯕ ꯚꯥꯔꯥ", "From your tenant, before any TDS they cut": "ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯗꯒꯤ, ꯃꯈꯣꯏꯅ TDS ꯀꯛꯄꯒꯤ ꯃꯃꯡꯗ",
    "Months the home was let out": "ꯌꯨꯝ ꯚꯥꯔꯥꯗ ꯄꯤꯈꯤꯕ ꯊꯥ",
    "Blank means all 12. Fewer means it stood empty for part of the year": "ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ 12 ꯄꯨꯝꯅꯃꯛ꯫ ꯍꯟꯊꯕꯗꯤ ꯆꯍꯤꯒꯤ ꯁꯔꯨꯛ ꯈꯠꯇ ꯌꯨꯝ ꯑꯍꯥꯡꯕ ꯂꯩꯈꯤ",
    "Rent it could fetch each month": "ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯃꯁꯤꯅ ꯐꯡꯕ ꯌꯥꯕ ꯚꯥꯔꯥ",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "ꯅꯍꯥꯛꯅ ꯐꯡꯕ ꯚꯥꯔꯥꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ ꯈꯛ, ꯈꯨꯗꯝ ꯑꯣꯏꯅ ꯃꯥꯔꯀꯦꯠꯀꯤꯗꯒꯤ ꯍꯟꯊꯕ ꯚꯥꯔꯥ꯫ ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ: ꯅꯍꯥꯛꯅ ꯐꯡꯕ ꯚꯥꯔꯥ",
    "Rent you could not recover this year": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯅꯍꯥꯛꯅ ꯈꯣꯝꯕ ꯉꯝꯗꯕ ꯚꯥꯔꯥ",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯅ ꯀꯩꯗꯧꯅꯨꯡꯗ ꯄꯤꯗꯕ, ꯅꯍꯥꯛꯅ ꯈꯣꯝꯅꯕ ꯍꯣꯠꯅꯈꯤꯕ ꯚꯥꯔꯥ꯫ ꯅꯤꯌꯝꯁꯤꯡ ꯏꯡꯂꯤꯁ ꯂꯃꯥꯏꯗ ꯂꯩ",
    "Your share of the home, %": "ꯌꯨꯝꯗ ꯅꯍꯥꯛꯀꯤ ꯁꯔꯨꯛ, %",
    "Co-owners each report their own share. Blank means you own all of it": "ꯀꯣ-ꯑꯣꯅꯔ ꯈꯨꯗꯤꯡꯃꯛꯅ ꯃꯁꯥꯒꯤ ꯁꯔꯨꯛ ꯎꯠꯂꯤ꯫ ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ ꯌꯨꯝ ꯄꯨꯝꯅꯃꯛ ꯅꯍꯥꯛꯀꯤꯅꯤ",
    "What you pay": "ꯅꯍꯥꯛꯅ ꯀꯔꯤ ꯄꯤꯕꯒꯦ", "Property tax you paid this year": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕ ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯇꯦꯛꯁ",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "ꯇꯦꯛꯁ ꯆꯍꯤ ꯑꯁꯤꯗ ꯅꯍꯥꯛꯅ ꯃ꯭ꯌꯨꯅꯤꯁꯤꯄꯜꯇꯤꯗ ꯄꯤꯈꯤꯕ ꯇꯦꯛꯁ, ꯀꯅꯥꯒꯤ ꯆꯍꯤꯒꯤꯗꯃꯛ ꯑꯣꯏꯔꯕꯁꯨ",
    "Home-loan interest for the year": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯌꯨꯝ ꯂꯣꯟꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "ꯌꯨꯝ ꯑꯄꯨꯝꯕꯒꯤ; ꯅꯍꯥꯛꯀꯤ ꯁꯔꯨꯛ ꯃꯁꯥꯅ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ꯫ ꯚꯥꯔꯥꯗ ꯄꯤꯈꯤꯕ ꯌꯨꯝꯗ ꯉꯝꯈꯩ ꯂꯩꯇꯦ",
    "Interest paid before the home was finished": "ꯌꯨꯝ ꯂꯣꯏꯗꯔꯤꯉꯩꯗ ꯄꯤꯈꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ",
    "Home finished this year: part 1 of 5": "ꯌꯨꯝ ꯆꯍꯤ ꯑꯁꯤꯗ ꯂꯣꯏꯈꯤ: ꯁꯔꯨꯛ 5ꯒꯤ 1", "Finished last year: part 2 of 5": "ꯅꯨꯉꯥꯏꯔꯛꯇ ꯂꯣꯏꯈꯤ: ꯁꯔꯨꯛ 5ꯒꯤ 2",
    "Finished 2 years ago: part 3 of 5": "ꯆꯍꯤ 2ꯒꯤ ꯃꯃꯡꯗ ꯂꯣꯏꯈꯤ: ꯁꯔꯨꯛ 5ꯒꯤ 3", "Finished 3 years ago: part 4 of 5": "ꯆꯍꯤ 3ꯒꯤ ꯃꯃꯡꯗ ꯂꯣꯏꯈꯤ: ꯁꯔꯨꯛ 5ꯒꯤ 4",
    "Finished 4 years ago: part 5 of 5": "ꯆꯍꯤ 4ꯒꯤ ꯃꯃꯡꯗ ꯂꯣꯏꯈꯤ: ꯁꯔꯨꯛ 5ꯒꯤ 5",
    "It is claimed in five equal parts from the year the home is finished": "ꯃꯁꯤ ꯌꯨꯝ ꯂꯣꯏꯕ ꯆꯍꯤꯗꯒꯤ ꯃꯅꯕ ꯁꯔꯨꯛ 5ꯗ ꯀ꯭ꯂꯦꯝ ꯇꯧꯔꯤ",
    "Total interest paid before it was finished": "ꯂꯣꯏꯗꯔꯤꯉꯩꯗ ꯄꯤꯈꯤꯕ ꯑꯄꯨꯟꯕ ꯏꯟꯇꯔꯦꯁꯠ", "All of it, from your lender’s certificates": "ꯄꯨꯝꯅꯃꯛ, ꯅꯍꯥꯛꯀꯤ ꯂꯣꯟ ꯄꯤꯕꯒꯤ ꯁꯦꯔꯇꯤꯐꯤꯀꯦꯠꯁꯤꯡꯗꯒꯤ",
    "House property loss brought forward": "ꯃꯃꯡꯗꯒꯤ ꯄꯨꯔꯛꯂꯕ ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤ ꯃꯡꯕ",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "ꯃꯃꯡꯀꯤ ꯇꯦꯛꯁ ꯆꯍꯤꯁꯤꯡꯗꯒꯤ, ꯆꯍꯤ 8 ꯃꯃꯡ ꯐꯥꯎꯕ; ꯑꯍꯟꯕ ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯚꯥꯔꯥꯗꯒꯤ ꯀꯛꯊꯣꯛꯂꯤ",
    "Your tenant": "ꯅꯍꯥꯛꯀꯤ ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤ", "Who pays you rent": "ꯅꯍꯥꯛꯇ ꯚꯥꯔꯥ ꯀꯅꯅ ꯄꯤꯕꯒꯦ", "An individual or HUF": "ꯃꯤ ꯑꯃ ꯅꯠꯇ꯭ꯔꯒ HUF",
    "A company, firm or audited business": "ꯀꯝꯄꯅꯤ, ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ ꯑꯣꯗꯤꯠ ꯇꯧꯕ ꯕꯤꯖꯤꯅꯦꯁ", "Decides the TDS rate, if any": "TDSꯒꯤ ꯔꯦꯠ ꯃꯁꯤꯅ ꯂꯦꯞꯄꯤ, ꯀꯛꯄ ꯑꯣꯏꯔꯕꯗꯤ",
    "Your other income, to work out the tax": "ꯇꯦꯛꯁ ꯍꯤꯁꯥꯕ ꯇꯧꯅꯕ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ", "Other income a year": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ",
    "Old-regime deductions": "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤꯗꯃꯛ ꯈꯛ",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ (ꯍꯧꯖꯤꯛ ꯁꯦꯛꯁꯟ 123ꯗꯒꯤ 154 ꯐꯥꯎꯕ), ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤꯗꯃꯛ ꯈꯛ",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯐꯡꯕ ꯚꯥꯔꯥ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Your share should be more than 0% and at most 100%.": "ꯅꯍꯥꯛꯀꯤ ꯁꯔꯨꯛ 0%ꯗꯒꯤ ꯍꯦꯟꯕ ꯑꯃꯁꯨꯡ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯦꯟꯕꯗꯤ 100% ꯑꯣꯏꯒꯗꯕꯅꯤ꯫",
    "Months let out should be between 0 and 12.": "ꯚꯥꯔꯥꯗ ꯄꯤꯈꯤꯕ ꯊꯥ 0ꯗꯒꯤ 12ꯒꯤ ꯃꯔꯛꯇ ꯑꯣꯏꯒꯗꯕꯅꯤ꯫",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "ꯌꯨꯝꯗꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯝ ꯌꯦꯡꯅꯕ ꯅꯍꯥꯛꯅ ꯐꯡꯕ ꯊꯥꯒꯤ ꯚꯥꯔꯥ, ꯅꯠꯇ꯭ꯔꯒ ꯅꯍꯥꯛꯅ ꯄꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯇꯦꯛꯁ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "ꯈꯣꯝꯕ ꯉꯝꯗꯕ ꯚꯥꯔꯥ ꯑꯗꯨ ꯚꯥꯔꯥꯗ ꯄꯤꯈꯤꯕ ꯊꯥꯁꯤꯡꯒꯤ ꯚꯥꯔꯥꯗꯒꯤ ꯍꯦꯟꯅꯦ꯫ ꯃꯁꯤꯡ ꯑꯅꯤ ꯑꯁꯤ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯃꯡꯕꯅ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯍꯟꯊꯍꯟꯕ ꯉꯝꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯐꯝ ꯑꯗꯨꯗ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯍꯣꯡꯗꯦ꯫",
    "Vacancy relief.": "ꯑꯍꯥꯡꯕ ꯂꯩꯕꯒꯤ ꯔꯤꯂꯤꯞ꯫", "The annual value is the higher figure.": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯃꯜ ꯑꯗꯨ ꯍꯦꯟꯕ ꯃꯁꯤꯡ ꯑꯗꯨ ꯑꯣꯏꯔꯦ꯫",
    "Your tenant should cut tax.": "ꯅꯍꯥꯛꯀꯤ ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯅ ꯇꯦꯛꯁ ꯀꯛꯀꯗꯕꯅꯤ꯫",
    "Annual value": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯃꯜ (ꯑꯟꯅꯨꯑꯜ ꯚꯂꯨꯑꯦ)", "Annual value, your share": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯃꯜ, ꯅꯍꯥꯛꯀꯤ ꯁꯔꯨꯛ",
    "Less property tax you paid": "ꯀꯛꯊꯣꯛꯄ: ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕ ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯇꯦꯛꯁ", "Less 30% standard deduction": "ꯀꯛꯊꯣꯛꯄ: 30% ꯁ꯭ꯇꯦꯟꯗꯔꯗ ꯗꯤꯗꯦꯛꯁꯟ",
    "Less home-loan interest": "ꯀꯛꯊꯣꯛꯄ: ꯌꯨꯝ ꯂꯣꯟꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ", "Less loss brought forward": "ꯀꯛꯊꯣꯛꯄ: ꯃꯃꯡꯗꯒꯤ ꯄꯨꯔꯛꯂꯕ ꯃꯡꯕ",
    "Loss from house property": "ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯗꯒꯤ ꯃꯡꯕ", "Income or loss from house property": "ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯗꯒꯤ ꯏꯟꯀꯝ ꯅꯠꯇ꯭ꯔꯒ ꯃꯡꯕ",
    "Carried forward, old regime": "ꯃꯃꯡꯗ ꯄꯨꯊꯣꯛꯄ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ",
    "Earlier loss still to carry forward": "ꯍꯧꯖꯤꯛꯁꯨ ꯃꯃꯡꯗ ꯄꯨꯊꯣꯛꯀꯗꯕ ꯃꯃꯡꯀꯤ ꯃꯡꯕ", "New regime tax": "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯇꯦꯛꯁ",
    "TDS your tenant may cut": "ꯅꯍꯥꯛꯀꯤ ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯅ ꯀꯛꯄ ꯌꯥꯕ TDS",
    "Rent for the year": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯚꯥꯔꯥ", "Less rent you couldn’t recover": "ꯀꯛꯊꯣꯛꯄ: ꯅꯍꯥꯛꯅ ꯈꯣꯝꯕ ꯉꯝꯗꯕ ꯚꯥꯔꯥ",
    "Left out if the tenant defaulted and you took the steps the rules ask": "ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯅ ꯄꯤꯗꯔꯕꯗꯤ ꯑꯗꯨꯒ ꯅꯤꯌꯝꯁꯤꯡꯅ ꯍꯥꯏꯕ ꯈꯣꯡꯊꯝ ꯅꯍꯥꯛꯅ ꯂꯧꯈꯔꯕꯗꯤ ꯂꯧꯍꯟꯗꯦ",
    "Rent it could fetch": "ꯃꯁꯤꯅ ꯐꯡꯕ ꯌꯥꯕ ꯚꯥꯔꯥ",
    "Empty part of the year and the rent is lower, so the rent received": "ꯆꯍꯤꯒꯤ ꯁꯔꯨꯛ ꯈꯠꯇ ꯑꯍꯥꯡꯕ ꯂꯩꯈꯤ ꯑꯗꯨꯒ ꯚꯥꯔꯥ ꯍꯟꯊꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯐꯡꯕ ꯚꯥꯔꯥ",
    "The higher of the rent it could fetch and the rent received": "ꯐꯡꯕ ꯌꯥꯕ ꯚꯥꯔꯥ ꯑꯃꯁꯨꯡ ꯐꯡꯈ꯭ꯔꯕ ꯚꯥꯔꯥ, ꯃꯗꯨꯁꯤꯡꯒꯤ ꯃꯔꯛꯇ ꯍꯦꯟꯕ",
    "Your share": "ꯅꯍꯥꯛꯀꯤ ꯁꯔꯨꯛ", "Less property tax paid": "ꯀꯛꯊꯣꯛꯄ: ꯄꯤꯈꯔꯕ ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯇꯦꯛꯁ",
    "Tax you paid to the local body in the year": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯂꯣꯀꯦꯜ ꯕꯣꯗꯤꯗ ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕ ꯇꯦꯛꯁ",
    "Tax you paid to the local body in the year, your share": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯂꯣꯀꯦꯜ ꯕꯣꯗꯤꯗ ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕ ꯇꯦꯛꯁ, ꯅꯍꯥꯛꯀꯤ ꯁꯔꯨꯛ",
    "Net annual value": "ꯅꯦꯠ ꯑꯟꯅꯨꯑꯜ ꯚꯂꯨꯑꯦ (ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯃꯜ)", "Less 30%": "ꯀꯛꯊꯣꯛꯄ: 30%", "A flat allowance for repairs; no bills needed": "ꯁꯦꯝꯖꯤꯟꯅꯕꯒꯤꯗꯃꯛ ꯐ꯭ꯂꯥꯠ ꯑꯂꯥꯋꯦꯟꯁ; ꯕꯤꯜ ꯃꯊꯧ ꯇꯥꯗꯦ",
    "Less interest": "ꯀꯛꯊꯣꯛꯄ: ꯏꯟꯇꯔꯦꯁꯠ", "In full for a let-out home": "ꯚꯥꯔꯥꯗ ꯄꯤꯈꯤꯕ ꯌꯨꯝꯒꯤꯗꯃꯛ ꯃꯄꯨꯡ", "In full for a let-out home, your share": "ꯚꯥꯔꯥꯗ ꯄꯤꯈꯤꯕ ꯌꯨꯝꯒꯤꯗꯃꯛ ꯃꯄꯨꯡ, ꯅꯍꯥꯛꯀꯤ ꯁꯔꯨꯛ",
    "Less pre-construction interest": "ꯀꯛꯊꯣꯛꯄ: ꯁꯦꯝꯃꯤꯟ ꯂꯣꯏꯗꯔꯤꯉꯩꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ",
    "Set off against house property income only": "ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤ ꯏꯟꯀꯝꯗꯒꯤ ꯈꯛ ꯀꯛꯊꯣꯛꯂꯤ", "A minus sign is a loss": "ꯃꯥꯏꯅꯁ ꯑꯣꯏꯔꯕꯗꯤ ꯃꯡꯕꯅꯤ",
    "Set off this year, old regime": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯀꯛꯊꯣꯛꯄ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ", "Up to ₹2 lakh against other income (section 109)": "ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯗꯒꯤ ₹2 ꯂꯥꯈ ꯐꯥꯎꯕ (ꯁꯦꯛꯁꯟ 109)",
    "Carried forward": "ꯃꯃꯡꯗ ꯄꯨꯊꯣꯛꯄ", "Up to 8 years, against house property income (section 110)": "ꯆꯍꯤ 8 ꯐꯥꯎꯕ, ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤ ꯏꯟꯀꯝꯗꯒꯤ (ꯁꯦꯛꯁꯟ 110)",
    "Old regime tax without the house": "ꯌꯨꯝ ꯌꯥꯎꯗꯕ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯇꯦꯛꯁ", "New regime tax without the house": "ꯌꯨꯝ ꯌꯥꯎꯗꯕ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯇꯦꯛꯁ",
    "A loss can’t reduce other income": "ꯃꯡꯕꯅ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯍꯟꯊꯍꯟꯕ ꯉꯝꯗꯦ",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "ꯅꯍꯥꯛꯀꯤ ꯃꯁꯥꯒꯤ ꯗꯨꯀꯥꯟ ꯅꯠꯇ꯭ꯔꯒ ꯑꯣꯐꯤꯁꯒꯤ ꯚꯥꯔꯥꯁꯨ ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤ ꯏꯟꯀꯝꯅꯤ, ꯃꯗꯨꯗꯒꯤ ꯅꯍꯥꯛ ꯃꯁꯥꯅ ꯕꯤꯖꯤꯅꯦꯁ ꯇꯧꯗꯔꯕꯗꯤ꯫",
    "To use the old regime a salaried person must file by the due date.":
        "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ ꯁꯤꯖꯤꯟꯅꯅꯕ ꯁꯦꯂꯥꯔꯤ ꯐꯡꯕ ꯃꯤꯅ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯐꯥꯏꯜ ꯇꯧꯒꯗꯕꯅꯤ꯫",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "ꯗꯤꯠꯇ ꯁꯔꯨꯛꯁꯤꯡ ꯏꯈꯔꯕꯗꯤ ꯑꯗꯨꯒ ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯅ ꯃꯁꯥꯒꯤ ꯁꯦꯜꯅ ꯄꯤꯈꯔꯕꯗꯤ ꯀꯣ-ꯑꯣꯅꯔ ꯈꯨꯗꯤꯡꯃꯛꯅ ꯃꯁꯥꯒꯤ ꯁꯔꯨꯛ ꯎꯠꯂꯤ꯫",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS ꯃꯃꯡꯗ ꯄꯤꯈꯔꯕ ꯇꯦꯛꯁꯅꯤ: ꯃꯁꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯇ ꯀ꯭ꯔꯦꯗꯤꯠ ꯑꯣꯏ ꯑꯗꯨꯒ Form 26AS ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ AISꯗ ꯎꯠꯂꯤ꯫ ꯃꯁꯤ ꯚꯥꯔꯥ ꯄꯨꯝꯅꯃꯛꯇ ꯀꯛꯂꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯀꯣ-ꯑꯣꯅꯔꯁꯤꯡꯒꯤ ꯃꯔꯛꯇ ꯌꯦꯟꯈꯠꯂꯤ꯫",
    "Old regime": "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ", "New regime": "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ", "House saves": "ꯌꯨꯝꯅ ꯍꯟꯊꯍꯟꯕ", "House adds": "ꯌꯨꯝꯅ ꯍꯥꯞꯆꯤꯟꯕ",
    "Loss set off": "ꯀꯛꯊꯣꯛꯄ ꯃꯡꯕ", "Loss used": "ꯁꯤꯖꯤꯟꯅꯈꯔꯕ ꯃꯡꯕ",
    "Item": "ꯄꯣꯠ", "Amount": "ꯁꯦꯜ", "Property tax": "ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯇꯦꯛꯁ", "30% deduction": "30% ꯗꯤꯗꯦꯛꯁꯟ", "Annual value (your share)": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯃꯜ (ꯅꯍꯥꯛꯀꯤ ꯁꯔꯨꯛ)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "ꯌꯨꯝ ꯑꯁꯤꯗꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯝ: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "ꯌꯨꯝ ꯑꯁꯤꯗꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯃꯡꯕ: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "ꯌꯨꯝ ꯑꯁꯤꯗ ꯇꯦꯛꯁ ꯂꯩꯕ ꯀꯔꯤ ꯑꯃꯇ ꯂꯩꯇꯦ: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "ꯃꯁꯤꯅ ꯀꯌꯥ ꯇꯦꯛꯁ ꯍꯥꯞꯆꯤꯟꯕꯒꯦ ꯌꯦꯡꯅꯕ ꯅꯍꯥꯛꯀꯤ ꯁꯦꯂꯥꯔꯤ ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ 30% ꯗꯤꯗꯦꯛꯁꯟ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠꯀꯤ ꯃꯇꯨꯡꯗ ꯌꯨꯝꯗꯒꯤ $1 ꯑꯣꯏꯔꯦ꯫"),
    (r"^a loss of " + A + r"$", "$1ꯒꯤ ꯃꯡꯕ"),
    (r"^income of " + A + r"$", "$1ꯒꯤ ꯏꯟꯀꯝ"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯃꯁꯤꯅ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ $1 ꯍꯟꯊꯍꯜꯂꯤ, ꯃꯔꯝꯗꯤ ꯃꯡꯕꯒꯤ ₹2 ꯂꯥꯈ ꯐꯥꯎꯕ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯗꯒꯤ ꯀꯛꯊꯣꯛꯂꯤ꯫"),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯃꯁꯤꯅ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯟꯗꯦ, ꯃꯗꯨ ꯃꯡꯕ ꯌꯥꯎꯁꯨ ꯌꯥꯎꯗꯁꯨ $1 ꯑꯣꯏꯔꯦ꯫"),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "ꯃꯁꯤꯅ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯇ $1 ꯑꯃꯁꯨꯡ ꯑꯅꯧꯕꯗ $2 ꯍꯥꯞꯆꯤꯜꯂꯤ꯫"),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 ꯔꯦꯖꯤꯝꯗ ꯅꯍꯥꯛꯅ ꯑꯄꯨꯟꯕ $1 ꯄꯤꯔꯤ$3."),
    (r"^, " + A + r" less than in the other$", ", ꯑꯇꯣꯞꯄ ꯑꯗꯨꯗꯒꯤ $1 ꯍꯟꯊꯅ"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1ꯒꯤ ꯃꯡꯕ꯫</b> ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ: ꯆꯍꯤ ꯑꯁꯤꯗ $2 ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯗꯒꯤ ꯀꯛꯊꯣꯛꯂꯤ$3. ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ: ꯃꯁꯤꯒꯤ ꯀꯔꯤ ꯑꯃꯇꯅ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯍꯟꯊꯍꯟꯕ ꯉꯝꯗꯦ, ꯑꯗꯨꯒ Actꯅ ꯃꯁꯤ ꯂꯣꯏꯈꯔꯦ ꯍꯥꯏꯅ ꯂꯧꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯀꯔꯤ ꯑꯃꯇ ꯃꯃꯡꯗ ꯄꯨꯊꯣꯛꯄ ꯂꯩꯇꯦ ꯍꯥꯏꯅ ꯈꯟꯕꯤꯌꯨ꯫"
     ""),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " ꯑꯃꯁꯨꯡ $1 ꯆꯍꯤ 8 ꯃꯃꯡꯗ ꯆꯠꯂꯤ, ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤ ꯏꯟꯀꯝꯗꯒꯤ ꯈꯛ ꯀꯛꯊꯣꯛꯅꯕ"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " ꯑꯃꯁꯨꯡ $1 ꯆꯍꯤ 8 ꯃꯃꯡꯗ ꯆꯠꯂꯤ, ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯒꯤ ꯏꯟꯀꯝꯗꯒꯤ ꯈꯛ ꯀꯛꯊꯣꯛꯅꯕ"),
    (r"^A loss of " + A + r"\.$", "$1ꯒꯤ ꯃꯡꯕ꯫"),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>ꯑꯍꯥꯡꯕ ꯂꯩꯕꯒꯤ ꯔꯤꯂꯤꯞ꯫</b> ꯌꯨꯝ ꯑꯗꯨ ꯊꯥ $1 ꯑꯍꯥꯡꯕ ꯂꯩꯈꯤ ꯑꯗꯨꯒ ꯚꯥꯔꯥ ꯐꯡꯕ ꯌꯥꯕ ꯑꯗꯨꯗꯒꯤ ꯍꯟꯊꯈꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯃꯜ ꯑꯗꯨ ꯅꯍꯥꯛꯅ ꯐꯡꯕ $2 ꯑꯣꯏꯔꯦ, ꯃꯁꯤꯅ ꯀꯥꯝꯕ ꯌꯥꯕ $3 ꯅꯠꯇꯦ꯫"),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯃꯜ ꯑꯗꯨ ꯍꯦꯟꯕ ꯃꯁꯤꯡ ꯑꯗꯨ ꯑꯣꯏꯔꯦ꯫</b> ꯌꯨꯝ ꯑꯗꯨ $1 ꯐꯡꯕ ꯌꯥꯏ, ꯅꯍꯥꯛꯅ ꯐꯡꯕ $2ꯗꯒꯤ ꯍꯦꯟꯅ, ꯑꯗꯨꯒ ꯆꯍꯤꯒꯤ ꯁꯔꯨꯛ ꯈꯠꯇ ꯌꯨꯝ ꯑꯍꯥꯡꯕ ꯂꯩꯔꯕꯗꯤ ꯈꯛ ꯑꯍꯥꯡꯕ ꯂꯩꯕꯒꯤ ꯔꯤꯂꯤꯞ ꯐꯡꯂꯤ꯫"),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>ꯅꯍꯥꯛꯀꯤ ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯅ ꯇꯦꯛꯁ ꯀꯛꯀꯗꯕꯅꯤ꯫</b> ꯊꯥ ꯑꯃꯗ ₹50,000ꯗꯒꯤ ꯍꯦꯟꯕ ꯚꯥꯔꯥ: $2ꯗ $1 ꯈꯔ, ꯃꯁꯤꯒꯤ ꯀ꯭ꯔꯦꯗꯤꯠ ꯅꯍꯥꯛꯅ ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟꯗ ꯂꯧꯔꯤ꯫"),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "ꯊꯥ ꯑꯃꯗ ₹50,000ꯗꯒꯤ ꯍꯦꯟꯕ ꯚꯥꯔꯥ: $2ꯗ $1 ꯈꯔ, ꯃꯁꯤꯒꯤ ꯀ꯭ꯔꯦꯗꯤꯠ ꯅꯍꯥꯛꯅ ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟꯗ ꯂꯧꯔꯤ꯫"),
    (r"^Less pre-construction interest, part (\d) of 5$", "ꯀꯛꯊꯣꯛꯄ: ꯁꯦꯝꯃꯤꯟ ꯂꯣꯏꯗꯔꯤꯉꯩꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ, ꯁꯔꯨꯛ 5ꯒꯤ $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × ꯊꯥ $2"),
    (r"^([\d.]+%) of the annual value$", "ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯃꯜꯒꯤ $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; ꯚꯥꯔꯥ ꯊꯥ ꯑꯃꯗ ₹50,000ꯗꯒꯤ ꯍꯦꯟꯅꯦ"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% ꯗꯤꯗꯦꯛꯁꯟ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠꯀꯤ ꯃꯇꯨꯡꯗ ꯆꯍꯤ ꯑꯁꯤꯗ ꯚꯥꯔꯥꯒꯤ ꯌꯨꯝꯗꯒꯤ ꯑꯩꯒꯤ ꯏꯟꯀꯝ $1 ꯑꯣꯏꯔꯦ꯫"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "ꯊꯦꯡꯅ ꯐꯥꯏꯜ ꯇꯧꯕ ꯈꯛꯇꯅ ꯌꯨꯝꯒꯤ ꯃꯡꯕ ꯑꯗꯨ ꯂꯣꯏꯁꯤꯟꯗꯦ (ꯁꯦꯛꯁꯟ 121ꯗ ꯃꯁꯤ ꯄꯟꯗꯦ)꯫ ꯑꯗꯨꯕꯨ ꯊꯦꯡꯅ ꯐꯥꯏꯜ ꯇꯧꯕ ꯁꯦꯂꯥꯔꯤ ꯐꯡꯕ ꯃꯤꯗ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯇꯦꯛꯁ ꯂꯧꯏ, ꯃꯐꯝ ꯑꯗꯨꯗ ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯃꯡꯕ ꯑꯗꯨ ꯃꯃꯡꯗ ꯆꯠꯇꯦ ꯍꯥꯏꯅ ꯂꯧꯏ꯫",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>ꯃꯃꯥꯡꯒꯤ ꯃꯡꯕ ꯑꯗꯨ ꯀꯗꯥꯏꯗꯒꯤ ꯂꯥꯛꯂꯤꯕꯅꯣ ꯌꯦꯡꯕꯤꯌꯨ꯫</b> ꯅꯍꯥꯛꯅ ꯂꯩꯔꯤꯕ ꯌꯨꯝꯒꯤ ꯂꯣꯟꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯇꯒꯤ ꯂꯥꯛꯄ ꯃꯡꯕ ꯑꯗꯨ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯗꯦ (ꯁꯦꯛꯁꯟ 202(2)(b))꯫ ꯅꯍꯥꯛꯀꯤ ꯑꯗꯨꯒꯨꯝꯕ ꯑꯣꯏꯔꯕꯗꯤ, ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯇꯦꯛꯁ ꯃꯐꯝ ꯑꯁꯤꯗ ꯎꯠꯄꯗꯒꯤ ꯍꯦꯟꯒꯅꯤ꯫",
    "Empty months, co-owners or unpaid rent":
        "ꯑꯍꯥꯡꯕ ꯊꯥ, ꯑꯄꯨꯟꯕ ꯃꯄꯨ ꯅꯠꯇ꯭ꯔꯒ ꯐꯡꯗꯕ ꯚꯥꯔꯥ",
    "Also a rent below the market":
        "ꯀꯩꯊꯦꯜꯗꯒꯤ ꯍꯟꯊꯕ ꯚꯥꯔꯥꯁꯨ",
    "Earlier interest or loss":
        "ꯃꯃꯥꯡꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯅꯠꯇ꯭ꯔꯒ ꯃꯡꯕ",
    "Before it was finished":
        "ꯌꯨꯝ ꯂꯣꯏꯗꯔꯤꯉꯩꯒꯤ",
    "Matters above ₹50,000 a month":
        "ꯊꯥꯗ ₹50,000ꯗꯒꯤ ꯍꯦꯟꯅ ꯑꯣꯏꯔꯕꯗꯤ ꯃꯔꯨꯑꯣꯏ",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "ꯃꯃꯥꯡꯒꯤ ꯃꯡꯕ ꯑꯗꯨ ꯀꯗꯥꯏꯗꯒꯤ ꯂꯥꯛꯂꯤꯕꯅꯣ ꯌꯦꯡꯕꯤꯌꯨ꯫ ꯅꯍꯥꯛꯅ ꯂꯩꯔꯤꯕ ꯌꯨꯝꯒꯤ ꯂꯣꯟꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯇꯒꯤ ꯂꯥꯛꯄ ꯃꯡꯕ ꯑꯗꯨ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯗꯦ (ꯁꯦꯛꯁꯟ 202(2)(b))꯫ ꯅꯍꯥꯛꯀꯤ ꯑꯗꯨꯒꯨꯝꯕ ꯑꯣꯏꯔꯕꯗꯤ, ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯇꯦꯛꯁ ꯃꯐꯝ ꯑꯁꯤꯗ ꯎꯠꯄꯗꯒꯤ ꯍꯦꯟꯒꯅꯤ꯫",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>ꯑꯇꯣꯞꯄ ꯋꯥꯍꯟꯊꯣꯛ ꯑꯃ꯫</b> ꯚꯥꯔꯥ ꯑꯗꯨ “ꯑꯗꯨꯒꯨꯝꯅ ꯑꯍꯥꯡꯕ ꯂꯩꯕꯅ ꯃꯔꯝ ꯑꯣꯏꯗꯨꯅ” ꯍꯟꯊꯔꯕ ꯃꯇꯝꯗ ꯁꯦꯛꯁꯟ 21(2)ꯅ ꯔꯤꯂꯤꯞ ꯑꯁꯤ ꯄꯤꯏ꯫ ꯑꯍꯥꯡꯕ ꯊꯥ ꯂꯩꯇꯔꯕꯁꯨ ꯅꯍꯥꯛꯀꯤ ꯚꯥꯔꯥ $1ꯗꯒꯤ ꯍꯟꯊꯔꯃꯒꯅꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯑꯣꯐꯤꯁꯔꯅ ꯑꯍꯥꯡꯕ ꯂꯩꯕ ꯑꯁꯤ ꯃꯔꯝ ꯅꯠꯇꯦ ꯍꯥꯏꯕ ꯌꯥꯏ ꯑꯃꯁꯨꯡ $2 ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯃꯜ ꯑꯣꯏꯅ ꯂꯧꯕ ꯌꯥꯏ꯫ ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯅꯍꯥꯛꯅ ꯐꯡꯕ ꯚꯥꯔꯥ ꯁꯤꯖꯤꯟꯅꯩ; $3ꯑꯍꯥꯡꯕ ꯌꯨꯝ ꯑꯃꯁꯨꯡ ꯐꯡꯗꯕ ꯚꯥꯔꯥ ꯆꯦꯛꯀꯔ</a>ꯅ ꯑꯅꯤꯃꯛ ꯎꯠꯂꯤ꯫"),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "ꯑꯇꯣꯞꯄ ꯋꯥꯍꯟꯊꯣꯛ ꯑꯃ꯫ ꯚꯥꯔꯥ ꯑꯗꯨ “ꯑꯗꯨꯒꯨꯝꯅ ꯑꯍꯥꯡꯕ ꯂꯩꯕꯅ ꯃꯔꯝ ꯑꯣꯏꯗꯨꯅ” ꯍꯟꯊꯔꯕ ꯃꯇꯝꯗ ꯁꯦꯛꯁꯟ 21(2)ꯅ ꯔꯤꯂꯤꯞ ꯑꯁꯤ ꯄꯤꯏ꯫ ꯑꯍꯥꯡꯕ ꯊꯥ ꯂꯩꯇꯔꯕꯁꯨ ꯅꯍꯥꯛꯀꯤ ꯚꯥꯔꯥ $1ꯗꯒꯤ ꯍꯟꯊꯔꯃꯒꯅꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯑꯣꯐꯤꯁꯔꯅ ꯑꯍꯥꯡꯕ ꯂꯩꯕ ꯑꯁꯤ ꯃꯔꯝ ꯅꯠꯇꯦ ꯍꯥꯏꯕ ꯌꯥꯏ ꯑꯃꯁꯨꯡ $2 ꯆꯍꯤ ꯑꯃꯒꯤ ꯃꯃꯜ ꯑꯣꯏꯅ ꯂꯧꯕ ꯌꯥꯏ꯫ ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯅꯍꯥꯛꯅ ꯐꯡꯕ ꯚꯥꯔꯥ ꯁꯤꯖꯤꯟꯅꯩ; ꯑꯍꯥꯡꯕ ꯌꯨꯝ ꯑꯃꯁꯨꯡ ꯐꯡꯗꯕ ꯚꯥꯔꯥ ꯆꯦꯛꯀꯔꯅ ꯑꯅꯤꯃꯛ ꯎꯠꯂꯤ꯫"),
]
