"""Manipuri page mni/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="ꯂꯦꯃꯍꯧꯔꯤꯕ ꯚꯥꯔꯥꯗ ꯇꯦꯛꯁ".format(P=_P, K=_K),
    title="ꯂꯦꯃꯍꯧꯔꯤꯕ ꯚꯥꯔꯥꯒꯤ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ (ꯁꯦꯛꯁꯟ 23, ꯑꯔꯤꯕ 25A), ꯃꯤꯇꯩꯂꯣꯟꯗ".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯗꯒꯤ ꯑꯔꯤꯕ ꯂꯦꯃꯍꯧꯔꯤꯕ ꯚꯥꯔꯥ ꯅꯠꯇ꯭ꯔꯒ ꯐꯪꯗꯕ ꯚꯥꯔꯥ ꯍꯜꯂꯛꯂꯕꯔꯥ? ꯑꯃꯥꯡꯗ {P} ꯀꯛꯊꯣꯛꯂꯕ ꯃꯇꯨꯡꯗ ꯇꯦꯛꯁ ꯊꯥꯕ {K} ꯁꯔꯨꯛ ꯑꯃꯁꯨꯡ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯌꯦꯡꯕꯤꯌꯨ꯫".format(P=_P, K=_K),
    blurb="ꯑꯔꯤꯕ ꯂꯦꯃꯍꯧꯔꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯐꯪꯗꯕ ꯚꯥꯔꯥ ꯐꯪꯂꯕꯔꯥ? {P} ꯀꯛꯊꯣꯛꯂꯒ ꯇꯦꯛꯁ ꯊꯥꯕ ꯁꯔꯨꯛ ꯑꯃꯁꯨꯡ ꯔꯦꯖꯤꯝ ꯈꯨꯗꯤꯡꯗ ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯌꯦꯡꯕꯤꯌꯨ꯫".format(P=_P, K=_K),
    h1="ꯂꯦꯃꯍꯧꯔꯤꯕ ꯚꯥꯔꯥꯒꯤ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ".format(P=_P, K=_K),
    lede="ꯑꯔꯤꯕ ꯚꯥꯔꯥ ꯊꯦꯡꯅ ꯐꯪꯕ ꯌꯨꯝ ꯃꯄꯨꯁꯤꯡꯒꯤꯗꯃꯛ: ꯚꯥꯔꯥ ꯍꯦꯅꯒꯠꯂꯕ ꯅꯠꯇ꯭ꯔꯒ ꯌꯦꯛꯅꯕ ꯊꯣꯀꯈꯤꯕ ꯃꯇꯨꯡꯒꯤ ꯂꯦꯃꯍꯧꯔꯤꯕ, ꯅꯠꯇ꯭ꯔꯒ ꯐꯪꯔꯣꯏ ꯍꯥꯏꯅ ꯊꯥꯗꯣꯛꯈꯤꯕ ꯑꯃꯁꯨꯡ ꯃꯇꯨꯡꯗ ꯐꯪꯂꯀꯄ ꯚꯥꯔꯥ꯫ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯑꯗꯨꯒ ꯀꯌꯥꯗ ꯇꯦꯛꯁ ꯊꯥꯒꯅꯤ ꯑꯃꯁꯨꯡ ꯔꯦꯖꯤꯝ ꯈꯨꯗꯤꯡꯗ ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯀꯌꯥ ꯑꯣꯏꯒꯅꯤ ꯌꯦꯡꯕꯤꯌꯨ꯫".format(P=_P, K=_K),
    small="ꯁꯦꯜ ꯐꯪꯈꯤꯕ ꯇꯦꯛꯁ ꯆꯍꯤ ꯑꯗꯨꯗꯃꯛ ꯁꯦꯜ ꯑꯁꯤꯗ ꯇꯦꯛꯁ ꯊꯥꯏ, ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯗꯒꯤ ꯏꯟꯀꯝ ꯑꯣꯏꯅ, ꯑꯃꯥꯡꯗ {P} ꯀꯛꯊꯣꯛꯂꯕ ꯃꯇꯨꯡꯗ (ꯁꯦꯛꯁꯟ 23)꯫ ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯍꯥꯏꯕꯁꯤ ꯁꯦꯜ ꯑꯁꯤ ꯌꯥꯎꯅ ꯑꯃꯁꯨꯡ ꯌꯥꯎꯗꯅ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯀꯤ ꯈꯦꯟꯅꯕꯅꯤ, ꯔꯤꯕꯦꯠ, ꯁꯔꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ ꯁꯦꯁ ꯌꯥꯎꯅ꯫".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("ꯍꯤꯁꯥꯕ ꯀꯔꯝꯅ ꯇꯧꯕꯒꯦ", [
            "ꯂꯦꯃꯍꯧꯔꯤꯕ ꯚꯥꯔꯥ, ꯅꯠꯇ꯭ꯔꯒ ꯃꯇꯨꯡꯗ ꯐꯪꯂꯀꯄ ꯐꯪꯗꯕ ꯚꯥꯔꯥ, ꯁꯦꯜ ꯐꯪꯈꯤꯕ ꯇꯦꯛꯁ ꯆꯍꯤꯒꯤ ꯏꯟꯀꯝꯅꯤ, ꯚꯥꯔꯥ ꯑꯗꯨ ꯀꯅꯥꯒꯤ ꯆꯍꯤꯒꯤꯅꯣ ꯑꯗꯨꯒꯤ ꯅꯠꯇꯦ (Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 23(1), ꯑꯔꯤꯕ 25A)꯫".format(P=_P, K=_K),
            "ꯕꯤꯜ ꯑꯃꯠꯇ ꯌꯥꯎꯗꯅ {P} ꯀꯛꯊꯣꯛꯏ (ꯁꯦꯛꯁꯟ 23(3)); ꯑꯇꯣꯞꯄ ꯀꯔꯤꯁꯨ ꯀꯛꯊꯣꯛꯇꯦ, ꯂꯣꯅꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯇꯁꯨ ꯅꯠꯇꯦ, ꯃ꯭ꯌꯨꯅꯤꯁꯤꯄꯜ ꯇꯦꯛꯁꯇꯁꯨ ꯅꯠꯇꯦ꯫ ꯂꯦꯃꯍꯧꯔꯤꯕ {K}ꯗ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯦꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯊꯥꯏ꯫".format(P=_P, K=_K),
            "ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯑꯗꯨ ꯍꯧꯖꯤꯛ ꯅꯍꯥꯛꯀꯤ ꯅꯠꯇ꯭ꯔꯕꯁꯨ ꯇꯦꯛꯁ ꯑꯗꯨ ꯅꯍꯥꯛꯇꯃꯛ ꯊꯥꯏ (ꯁꯦꯛꯁꯟ 23(2))꯫ {P} ꯀꯛꯊꯣꯛꯄ ꯑꯁꯤ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗꯁꯨ ꯐꯪꯏ: ꯁꯦꯛꯁꯟ 202(2)ꯅ ꯃꯁꯤ ꯂꯧꯊꯣꯛꯇꯦ꯫".format(P=_P, K=_K),
        ]),
        ("ꯃꯁꯤ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ", [
            "ꯐꯪꯗꯕ ꯚꯥꯔꯥ ꯑꯗꯨ ꯆꯍꯤ ꯑꯗꯨꯒꯤ ꯏꯟꯀꯝꯗꯒꯤ ꯊꯥꯗꯣꯛꯄ ꯌꯥꯕꯗꯤ Income-tax Rules, 2026ꯒꯤ ꯅꯤꯌꯝ 21ꯒꯤ ꯊꯧꯔꯥꯡꯁꯤꯡ ꯃꯄꯨꯡ ꯐꯥꯔꯕꯗꯃꯛꯅꯤ: ꯑꯆꯨꯝꯕ ꯚꯥꯔꯥꯒꯤ ꯌꯥꯅꯕ, ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯅ ꯌꯨꯝ ꯊꯥꯗꯣꯛꯂꯦ ꯅꯠꯇ꯭ꯔꯒ ꯊꯥꯗꯣꯛꯍꯟꯅꯕ ꯈꯣꯡꯊꯥꯡ ꯂꯧꯈ꯭ꯔꯦ, ꯑꯃꯁꯨꯡ ꯁꯦꯜ ꯂꯧꯅꯕ ꯑꯥꯏꯟꯒꯤ ꯈꯣꯡꯊꯥꯡ ꯂꯧꯈ꯭ꯔꯦ ꯅꯠꯇ꯭ꯔꯒ ꯀꯥꯟꯅꯕ ꯂꯩꯇꯦ꯫ ꯃꯇꯝ ꯑꯗꯨꯗꯃꯛ ꯇꯦꯛꯁ ꯊꯥꯔꯕ ꯚꯥꯔꯥ ꯑꯃꯨꯛ ꯍꯟꯅ ꯄꯨꯟꯁꯤꯟꯕꯤꯒꯅꯨ꯫".format(P=_P, K=_K),
            "ꯁꯦꯜ ꯑꯁꯤ ꯔꯤꯇꯔꯅꯒꯤ Schedule HPꯗ ꯎꯠꯄꯤꯌꯨ, ꯑꯃꯁꯨꯡ ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯒꯤ ꯁꯦꯜ ꯄꯤꯈꯤꯕꯒꯤ ꯔꯦꯀꯣꯔꯗ ꯑꯃꯁꯨꯡ ꯀꯣꯔꯠ ꯅꯠꯇ꯭ꯔꯒ ꯌꯥꯅꯕꯒꯤ ꯆꯦꯁꯤꯡ ꯊꯝꯕꯤꯌꯨ꯫".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "ꯊꯦꯡꯅ ꯐꯪꯕ ꯚꯥꯔꯥ",
    "Arrears of rent received":
        "ꯐꯪꯈꯤꯕ ꯂꯦꯃꯍꯧꯔꯤꯕ ꯚꯥꯔꯥ",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "ꯚꯥꯔꯥ ꯂꯛꯄ ꯃꯤꯅ ꯊꯦꯡꯅ ꯄꯤꯈꯤꯕ ꯃꯃꯥꯡꯒꯤ ꯃꯇꯝꯒꯤ ꯚꯥꯔꯥ, ꯈꯨꯗꯝ ꯑꯣꯏꯅ ꯚꯥꯔꯥ ꯍꯦꯅꯒꯠꯂꯕ ꯃꯇꯨꯡꯒꯤ ꯂꯦꯃꯍꯧꯔꯤꯕ",
    "Unpaid rent recovered":
        "ꯐꯪꯂꯀꯄ ꯐꯪꯗꯕ ꯚꯥꯔꯥ",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤ ꯑꯃꯒꯤ ꯏꯟꯀꯝꯗꯒꯤ ꯐꯪꯔꯣꯏ ꯍꯥꯏꯅ ꯊꯥꯗꯣꯛꯈꯤꯕ ꯑꯃꯁꯨꯡ ꯍꯧꯖꯤꯛ ꯍꯜꯂꯛꯂꯕ ꯚꯥꯔꯥ",
    "Do you still own the property?":
        "ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯑꯗꯨ ꯍꯧꯖꯤꯛꯁꯨ ꯅꯍꯥꯛꯀꯤꯅꯤꯕꯔꯥ?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "ꯌꯣꯟꯊꯣꯛꯂꯕꯔꯥ ꯅꯠꯇ꯭ꯔꯒ ꯈꯨꯗꯣꯜ ꯑꯣꯏꯅ ꯄꯤꯔꯕꯔꯥ? ꯑꯗꯨꯕꯨ ꯁꯦꯜ ꯑꯁꯤꯒꯤ ꯇꯦꯛꯁ ꯅꯍꯥꯛꯇꯃꯛ ꯊꯥꯒꯅꯤ꯫",
    "Tax on rent received late":
        "ꯊꯦꯡꯅ ꯐꯪꯕ ꯚꯥꯔꯥꯗ ꯇꯦꯛꯁ",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "ꯇꯦꯛꯁ ꯌꯦꯡꯅꯕ ꯐꯪꯈꯤꯕ ꯂꯦꯃꯍꯧꯔꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯐꯪꯗꯕ ꯚꯥꯔꯥ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Tax on this year’s rent":
        "ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯚꯥꯔꯥꯗ ꯇꯦꯛꯁ",
    "With this rent, your tax for the year is the same in both regimes.":
        "ꯚꯥꯔꯥ ꯑꯁꯤ ꯌꯥꯎꯅ, ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯃꯥꯟꯅꯩ꯫",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯑꯗꯨ ꯍꯧꯖꯤꯛ ꯅꯍꯥꯛꯀꯤ ꯅꯠꯇꯦ, ꯑꯗꯨꯕꯨ ꯁꯦꯜ ꯑꯁꯤ ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯝꯅꯤ (ꯁꯦꯛꯁꯟ 23(2))꯫",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "ꯁꯦꯜ ꯑꯁꯤꯗꯒꯤ ꯑꯇꯣꯞꯄ ꯀꯔꯤꯁꯨ ꯀꯛꯊꯣꯛꯇꯦ: ꯂꯣꯅꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯇꯁꯨ ꯅꯠꯇꯦ, ꯃ꯭ꯌꯨꯅꯤꯁꯤꯄꯜ ꯇꯦꯛꯁꯇꯁꯨ ꯅꯠꯇꯦ꯫",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "ꯐꯪꯗꯕ ꯚꯥꯔꯥ ꯃꯐꯝ ꯑꯁꯤꯗ ꯄꯨꯟꯁꯤꯟꯕꯤꯌꯨ, ꯃꯗꯨ ꯅꯤꯌꯝ 21 ꯃꯇꯨꯡ ꯏꯟꯅ ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤ ꯑꯃꯒꯤ ꯏꯟꯀꯝꯗꯒꯤ ꯊꯥꯗꯣꯛꯈꯤꯕ ꯑꯣꯏꯔꯕꯗꯃꯛ꯫ ꯃꯇꯝ ꯑꯗꯨꯗ ꯃꯗꯨꯗ ꯇꯦꯛꯁ ꯊꯥꯔꯕꯗꯤ ꯑꯃꯨꯛ ꯍꯟꯅ ꯄꯨꯟꯁꯤꯟꯕꯤꯒꯅꯨ꯫",
    "Received":
        "ꯐꯪꯂꯦ",
    "Arrears and unpaid rent recovered":
        "ꯂꯦꯃꯍꯧꯔꯤꯕ ꯑꯃꯁꯨꯡ ꯐꯪꯂꯀꯄ ꯐꯪꯗꯕ ꯚꯥꯔꯥ",
    "Section 23(3), no bills needed":
        "ꯁꯦꯛꯁꯟ 23(3), ꯕꯤꯜ ꯃꯊꯧ ꯇꯥꯗꯦ",
    "Taxed as income from house property":
        "ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯗꯒꯤ ꯏꯟꯀꯝ ꯑꯣꯏꯅ ꯇꯦꯛꯁ ꯊꯥꯕ",
    "Extra tax, new regime":
        "ꯍꯦꯟꯕ ꯇꯦꯛꯁ, ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ",
    "Extra tax, old regime":
        "ꯍꯦꯟꯕ ꯇꯦꯛꯁ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ",
    "Without this rent":
        "ꯚꯥꯔꯥ ꯑꯁꯤ ꯌꯥꯎꯗꯅ",
    "With this rent":
        "ꯚꯥꯔꯥ ꯑꯁꯤ ꯌꯥꯎꯅ",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 ꯀꯛꯊꯣꯛꯄ"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯗꯒꯤ ꯏꯟꯀꯝ ꯑꯣꯏꯅ ꯇꯦꯛꯁ ꯊꯥꯕ: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "ꯇꯦꯛꯁ ꯆꯍꯤ $2ꯗ $1 ꯐꯪꯂꯦ, $3 ꯀꯛꯊꯣꯛꯂꯒ (ꯁꯦꯛꯁꯟ 23(3))꯫ ꯍꯦꯟꯕ ꯇꯦꯛꯁ: ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ $4, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ $5꯫"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "ꯚꯥꯔꯥ ꯑꯁꯤ ꯌꯥꯎꯅ, ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ $1 ꯍꯟꯊꯩ꯫"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "ꯚꯥꯔꯥ ꯑꯁꯤ ꯌꯥꯎꯅ, ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ $1 ꯍꯟꯊꯩ꯫"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 23ꯅ ꯁꯦꯜ ꯑꯁꯤ ꯐꯪꯈꯤꯕ ꯇꯦꯛꯁ ꯆꯍꯤꯗ ꯇꯦꯛꯁ ꯊꯥꯏ, ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯗꯒꯤ ꯏꯟꯀꯝ ꯑꯣꯏꯅ, ꯑꯃꯥꯡꯗ $1 ꯀꯛꯊꯣꯛꯂꯕ ꯃꯇꯨꯡꯗ꯫"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 23ꯅ ꯁꯦꯜ ꯑꯁꯤ ꯐꯪꯈꯤꯕ ꯇꯦꯛꯁ ꯆꯍꯤꯗ ꯇꯦꯛꯁ ꯊꯥꯏ, ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯗꯒꯤ ꯏꯟꯀꯝ ꯑꯣꯏꯅ, ꯑꯃꯥꯡꯗ $1 ꯀꯛꯊꯣꯛꯂꯕ ꯃꯇꯨꯡꯗ꯫ 2026-27ꯒꯤ ꯃꯃꯥꯡꯒꯤ ꯇꯦꯛꯁ ꯆꯍꯤꯒꯤꯗꯃꯛ ꯅꯤꯌꯝ ꯑꯁꯤꯃꯛ Income-tax Act, 1961ꯒꯤ ꯁꯦꯛꯁꯟ 25Aꯗ ꯂꯩ꯫"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "ꯇꯦꯛꯁ ꯆꯍꯤ $1ꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯝꯗ ꯍꯥꯞꯆꯤꯜꯂꯦ"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "ꯃꯁꯤ ꯌꯥꯎꯅ ꯇꯦꯛꯁ $1, ꯌꯥꯎꯗꯅ $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "ꯊꯦꯡꯅ ꯐꯪꯕ ꯚꯥꯔꯥ $1, ꯇꯦꯛꯁ ꯆꯍꯤ $2: $4 ꯀꯛꯊꯣꯛꯂꯒ $3ꯗ ꯇꯦꯛꯁ꯫ ꯍꯦꯟꯕ ꯇꯦꯛꯁ $5 (ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ), $6 (ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ)꯫"),
]
