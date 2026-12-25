"""Manipuri page mni/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate, days and rounding step in RATES, read here too),
static/t/demand-interest.js. The month-counting words are the same as on this language's TDS late interest page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="ꯇꯦꯛꯁ ꯗꯤꯃꯥꯟꯗꯇ ꯏꯟꯇꯔꯦꯁꯠ",
    title="ꯇꯦꯛꯁ ꯗꯤꯃꯥꯟꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ (ꯁꯦꯛꯁꯟ 411), ꯃꯤꯇꯩꯂꯣꯟꯗ" + " | " + C.SITE_NAME,
    desc=f"ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁ (demand notice) ꯐꯪꯂꯕꯔ? ꯄꯤꯅꯕ ꯅꯨꯃꯤꯠ {_N}ꯒꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ, ꯃꯇꯨꯡꯗ ꯊꯥ ꯑꯃꯗ {_R} ꯏꯟꯇꯔꯦꯁꯠ, ꯑꯃꯁꯨꯡ ꯀꯤꯁ꯭ꯇꯤ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯇꯔꯦꯁꯠ ꯃꯥꯐ ꯀꯔꯝꯕ ꯃꯇꯝꯗ ꯍꯥꯏꯒꯗꯒꯦ ꯌꯦꯡꯕꯤꯌꯨ꯫",
    blurb=f"ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁꯀꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ, ꯃꯇꯨꯡꯗ ꯊꯥ ꯑꯃꯗ {_R} ꯏꯟꯇꯔꯦꯁꯠ, ꯑꯃꯁꯨꯡ ꯀꯤꯁ꯭ꯇꯤ ꯑꯃꯁꯨꯡ ꯃꯥꯐꯀꯤ ꯂꯝꯕꯤꯁꯤꯡ꯫",
    h1="ꯇꯦꯛꯁ ꯗꯤꯃꯥꯟꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯗꯤꯄꯥꯔꯠꯃꯦꯟꯇꯗꯒꯤ ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁ (notice of demand) ꯐꯪꯂꯕꯗꯤ꯫ ꯁꯦꯜ, ꯅꯣꯇꯤꯁ ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕ ꯑꯗꯨ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯄꯤꯅꯕ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ, ꯃꯇꯨꯡꯗ ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯏꯟꯇꯔꯦꯁꯠ, ꯑꯃꯁꯨꯡ ꯀꯤꯁ꯭ꯇꯤ, ꯍꯦꯟꯅ ꯃꯇꯝ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯇꯔꯦꯁꯠ ꯃꯥꯐ ꯀꯔꯝꯕ ꯃꯇꯝꯗ ꯍꯥꯏꯕ ꯌꯥꯕꯒꯦ ꯌꯦꯡꯕꯤꯌꯨ꯫",
    small="1 ꯑꯦꯞꯔꯤꯜ 2026ꯗꯒꯤ ꯐꯪꯂꯕ ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁꯀꯤꯗꯃꯛ, Income-tax Act, 2025ꯒꯤ ꯃꯈꯗ꯫ ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛ ꯅꯣꯇꯤꯁꯀꯤ ꯁꯦꯂꯗꯒꯤ ꯍꯟꯊꯍꯜꯂꯤ, ꯑꯍꯥꯅꯕꯗꯨ ꯑꯍꯥꯅꯕꯗ꯫ ꯃꯁꯤ ꯋꯔꯛꯁꯤꯠ (worksheet) ꯑꯃꯅꯤ: ꯄꯤꯒꯗꯕ ꯁꯦꯜ ꯑꯗꯨ ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯦꯂꯗ ꯎꯠꯄ ꯗꯤꯃꯥꯟꯗ ꯑꯗꯨꯅꯤ꯫" + " " + SHORT,
    secs=[("Actꯅ ꯀꯔꯤ ꯍꯥꯏꯔꯤꯕꯒꯦ", [
        f"ꯅꯣꯇꯤꯁ ꯐꯪꯈꯤꯕ ꯅꯨꯃꯤꯠꯇꯒꯤ ꯅꯨꯃꯤꯠ {_N}ꯒꯤ ꯃꯅꯨꯡꯗ ꯄꯤꯕꯤꯌꯨ, ꯅꯠꯇ꯭ꯔꯒ ꯅꯣꯇꯤꯁꯇ ꯏꯔꯤꯕ ꯍꯦꯟꯅ ꯌꯧꯕ ꯃꯇꯃꯒꯤ ꯃꯅꯨꯡꯗ (ꯁꯦꯛꯁꯟ 411(1), ꯑꯔꯤꯕ 220(1))꯫",
        f"ꯃꯇꯨꯡꯗ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛꯀꯤ ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯄ ꯅꯨꯃꯤꯠꯇꯒꯤ ꯄꯤꯕ ꯅꯨꯃꯤꯠ ꯐꯥꯎꯕ, ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛ ꯅꯠꯇ꯭ꯔꯒ ꯊꯥꯒꯤ ꯁꯔꯨꯛ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ {_R} ꯁꯤꯝꯄꯜ ꯏꯟꯇꯔꯦꯁꯠ (ꯁꯦꯛꯁꯟ 411(3), ꯑꯔꯤꯕ 220(2))꯫ ꯊꯥꯒꯤ ꯁꯔꯨꯛ ꯑꯗꯨ ꯊꯥ ꯑꯄꯨꯝꯕꯅꯤ (ꯅꯤꯌꯝ 269(b)), ꯑꯃꯁꯨꯡ ꯁꯦꯜ ꯑꯗꯨ {_RS}ꯒꯤ ꯃꯅꯕ ꯃꯁꯤꯡ ꯐꯥꯎꯕ ꯊꯈꯜꯂꯤ (ꯅꯤꯌꯝ 269(c))꯫",
        "ꯀꯅꯥꯒꯤ ꯊꯥꯅꯣ ꯍꯥꯏꯕ Actꯀꯤ ꯋꯥꯍꯩꯅ ꯂꯦꯞꯄꯗꯦ: ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯃꯇꯃꯒꯤ ꯍꯧꯔꯛꯄꯗꯒꯤ ꯊꯥ ꯄꯨꯟꯁꯤꯜꯂꯤ, ꯅꯍꯥꯛꯅ ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔ ꯊꯥ ꯈꯟꯗ꯭ꯔꯕꯗꯤ, ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯃꯑꯣꯡꯒꯤ ꯃꯍꯩꯁꯨ ꯎꯠꯂꯤ꯫ ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛ ꯅꯣꯇꯤꯁꯀꯤ ꯁꯦꯂꯗꯒꯤ ꯍꯟꯊꯍꯜꯂꯤ, ꯑꯍꯥꯅꯕꯗꯨ ꯑꯍꯥꯅꯕꯗ; ꯗꯤꯄꯥꯔꯠꯃꯦꯟꯇꯅ ꯄꯤꯕ ꯑꯗꯨ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯇ ꯀꯔꯝꯅ ꯌꯦꯟꯁꯤꯜꯂꯤꯕꯒꯦ ꯍꯥꯏꯕ ꯃꯐꯝ ꯑꯁꯤꯗ ꯆꯨꯝꯅ ꯈꯡꯗꯦ꯫",
    ]), ("ꯀꯤꯁ꯭ꯇꯤ, ꯃꯥꯐ ꯑꯃꯁꯨꯡ ꯑꯦꯄꯤꯜ", [
        "ꯍꯦꯟꯅ ꯃꯇꯝ ꯅꯠꯇ꯭ꯔꯒ ꯀꯤꯁ꯭ꯇꯤ: ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛꯀꯤ ꯃꯃꯡꯗ ꯑꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔ (Assessing Officer)ꯗ ꯑꯦꯞꯂꯤꯀꯦꯁꯟ ꯄꯤꯕꯤꯌꯨ (ꯁꯦꯛꯁꯟ 411(5))꯫ ꯃꯇꯨꯡꯗ ꯀꯤꯁ꯭ꯇꯤ ꯑꯃ ꯂꯥꯟꯊꯣꯛꯂꯕꯗꯤ, ꯑꯔꯣꯏꯕ ꯁꯦꯜ ꯄꯨꯝꯅꯃꯛ ꯅꯨꯃꯤꯠ ꯑꯗꯨꯗꯒꯤ ꯗꯤꯐꯣꯜꯇ ꯂꯩꯔꯤ (ꯁꯦꯛꯁꯟ 411(11))꯫",
        "ꯏꯟꯇꯔꯦꯁꯠ ꯃꯥꯐ: ꯃꯑꯣꯡ ꯑꯍꯨꯝ ꯄꯨꯝꯅꯃꯛ ꯂꯩꯔꯕꯗꯤ ꯑꯦꯞꯂꯤꯀꯦꯁꯅꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯍꯟꯊꯍꯟꯕ ꯅꯠꯇ꯭ꯔꯒ ꯃꯥꯐ ꯇꯧꯕ ꯌꯥꯏ: ꯄꯤꯕꯗ ꯇꯁꯦꯡꯕ ꯑꯋꯥꯕ, ꯊꯦꯡꯅꯕ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯃꯈꯨꯠꯇ ꯂꯩꯇꯕ, ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯅ ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯑꯃꯁꯨꯡ ꯔꯤꯀꯣꯚꯔꯤꯗ ꯃꯇꯦꯡ ꯄꯥꯡꯈꯤ (ꯁꯦꯛꯁꯟ 411(7))꯫ ꯑꯦꯞꯂꯤꯀꯦꯁꯟ ꯐꯪꯈꯤꯕ ꯊꯥ ꯂꯣꯏꯕꯗꯒꯤ ꯊꯥ 12ꯒꯤ ꯃꯅꯨꯡꯗ ꯑꯣꯔꯗꯔ (ꯁꯦꯛꯁꯟ 411(8))꯫",
        "ꯑꯦꯄꯤꯜ ꯇꯧꯔꯕꯗꯤ: ꯑꯦꯄꯤꯜ ꯂꯦꯞꯂꯤꯉꯩꯗ ꯌꯥꯅꯤꯡꯗꯕ ꯁꯦꯂꯒꯤꯗꯃꯛ ꯑꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔꯅ ꯅꯍꯥꯛꯄꯨ ꯗꯤꯐꯣꯜꯠ ꯑꯣꯏꯅ ꯂꯧꯗꯕ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 411(12)); ꯃꯁꯤꯅ ꯔꯤꯀꯣꯚꯔꯤ ꯂꯦꯞꯍꯜꯂꯤ, ꯏꯟꯇꯔꯦꯁꯠ ꯅꯠꯇꯦ꯫ ꯑꯦꯄꯤꯂꯗ ꯗꯤꯃꯥꯟꯗ ꯍꯟꯊꯔꯕꯗꯤ ꯏꯟꯇꯔꯦꯁꯠꯁꯨ ꯍꯟꯊꯔꯤ, ꯍꯦꯟꯅ ꯄꯤꯈꯤꯕ ꯑꯗꯨ ꯍꯟꯅ ꯐꯪꯒꯅꯤ (ꯁꯦꯛꯁꯟ 411(6))꯫ ꯁꯦꯛꯁꯟ 439ꯒꯤ ꯄꯦꯅꯜꯇꯤꯒꯤ ꯗꯤꯃꯥꯟꯗꯇ ꯑꯦꯄꯤꯂꯒꯤ ꯑꯣꯔꯗꯔꯒꯤ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯏꯟꯇꯔꯦꯁꯠ ꯂꯩꯇꯦ (ꯁꯦꯛꯁꯟ 411(3)(b), Finance Act, 2026)꯫",
        "1 ꯑꯦꯞꯔꯤꯜ 2026ꯒꯤ ꯃꯃꯡꯗ ꯐꯪꯈꯤꯕ ꯅꯣꯇꯤꯁ ꯑꯗꯨ 1961ꯒꯤ Act (ꯁꯦꯛꯁꯟ 220)ꯒꯤ ꯃꯈꯗ ꯂꯩ; ꯃꯗꯨꯒꯤ ꯍꯤꯁꯥꯕ ꯃꯐꯝ ꯑꯁꯤꯗ ꯂꯩꯇꯦ꯫",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "ꯈꯨꯗꯗꯣꯛꯄ ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔ ꯊꯥ",
    "months from the start date": "ꯍꯧꯔꯛꯄ ꯇꯔꯤꯛꯗꯒꯤ ꯊꯥ",
    "calendar months": "ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔ ꯊꯥ",
    "months counted from the start date": "ꯍꯧꯔꯛꯄ ꯇꯔꯤꯛꯗꯒꯤ ꯄꯨꯟꯁꯤꯟꯕ ꯊꯥ",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "ꯊꯥꯒꯤ ꯁꯔꯨꯛ ꯑꯗꯨ ꯀꯔꯝꯅ ꯂꯧꯒꯦ",
    "Each calendar month touched":
        "ꯈꯨꯗꯗꯣꯛꯄ ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔ ꯊꯥ ꯈꯨꯗꯤꯡꯃꯛ",
    "Months from the start date":
        "ꯍꯧꯔꯛꯄ ꯇꯔꯤꯛꯗꯒꯤ ꯊꯥ",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "Actꯅ “every month or part of a month” ꯍꯥꯏ, ꯑꯗꯨꯕꯨ ꯀꯅꯥꯒꯤ ꯊꯥꯅꯣ ꯍꯥꯏꯗꯦ꯫ ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔ ꯊꯥꯅ ꯃꯅꯕ ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯕ ꯄꯤꯔꯤ꯫",
    "The notice of demand":
        "ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁ",
    "Amount in the notice":
        "ꯅꯣꯇꯤꯁꯀꯤ ꯁꯦꯜ",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁꯅ ꯄꯤꯅꯕ ꯍꯥꯏꯔꯤꯕ ꯇꯦꯛꯁ, ꯏꯟꯇꯔꯦꯁꯠ ꯅꯠꯇ꯭ꯔꯒ ꯄꯦꯅꯜꯇꯤ",
    "Date the notice was served on you":
        "ꯅꯣꯇꯤꯁ ꯅꯍꯥꯛꯅ ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ",
    "The day you received it, not the date printed on it":
        "ꯅꯍꯥꯛꯅ ꯐꯪꯈꯤꯕ ꯅꯨꯃꯤꯠ, ꯃꯗꯨꯗ ꯏꯔꯤꯕ ꯇꯔꯤꯛ ꯅꯠꯇꯦ",
    "Days allowed to pay":
        "ꯄꯤꯅꯕ ꯄꯤꯔꯤꯕ ꯅꯨꯃꯤꯠ",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ: {_N}꯫ ꯅꯣꯇꯤꯁꯇ ꯍꯦꯟꯅ ꯌꯧꯕ ꯃꯇꯝ ꯄꯤꯔꯕꯗꯤ ꯈꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ",
    "What you have paid":
        "ꯅꯍꯥꯛꯅ ꯀꯔꯤ ꯄꯤꯈꯤꯕꯒꯦ",
    "Paid on":
        "ꯄꯤꯈꯤꯕ ꯇꯔꯤꯛ",
    "Blank if nothing is paid yet":
        "ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯀꯔꯤꯁꯨ ꯄꯤꯗ꯭ꯔꯤꯕꯗꯤ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ",
    "Blank if nothing more was paid":
        "ꯍꯦꯟꯅ ꯀꯔꯤꯁꯨ ꯄꯤꯗ꯭ꯔꯤꯕꯗꯤ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ",
    "Work out interest up to":
        "ꯇꯔꯤꯛ ꯑꯁꯤ ꯐꯥꯎꯕ ꯏꯟꯇꯔꯦꯁꯠ ꯍꯤꯁꯥꯕ ꯇꯧꯕꯤꯌꯨ",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "ꯑꯔꯣꯏꯕ ꯁꯦꯂꯒꯤꯗꯃꯛ: ꯄꯤꯅꯤꯡꯒꯤꯕ ꯅꯨꯃꯤꯠ꯫ ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ: ꯉꯁꯤ",
    "Appeal, and counting months":
        "ꯑꯦꯄꯤꯜ, ꯑꯃꯁꯨꯡ ꯊꯥ ꯄꯨꯟꯁꯤꯟꯕ",
    "Have you filed an appeal against this demand?":
        "ꯗꯤꯃꯥꯟꯗ ꯑꯁꯤꯒꯤ ꯃꯥꯌꯣꯛꯇ ꯅꯍꯥꯛꯅ ꯑꯦꯄꯤꯜ ꯇꯧꯈꯤꯕꯔꯥ?",
    "Interest on this demand":
        "ꯗꯤꯃꯥꯟꯗ ꯑꯁꯤꯗ ꯏꯟꯇꯔꯦꯁꯠ",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "ꯏꯟꯇꯔꯦꯁꯠ ꯌꯦꯡꯅꯕ ꯅꯣꯇꯤꯁꯀꯤ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯃꯗꯨ ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Understand the notice":
        "ꯅꯣꯇꯤꯁ ꯑꯗꯨ ꯈꯉꯕꯤꯌꯨ",
    "Check a 143(1) intimation":
        "143(1)ꯒꯤ ꯏꯟꯇꯤꯃꯦꯁꯟ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "ꯔꯦꯠꯁꯤꯡ ꯂꯣꯗ ꯑꯣꯏꯗꯦ꯫ ꯂꯃꯥꯏ ꯑꯁꯤ ꯑꯃꯨꯛ ꯍꯟꯅ ꯍꯡꯗꯣꯛꯄꯤꯌꯨ꯫",
    "Enter the amount in the notice and the date it was served on you.":
        "ꯅꯣꯇꯤꯁꯀꯤ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯃꯗꯨ ꯅꯍꯥꯛꯅ ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "The amount can’t be below zero.":
        "ꯁꯦꯜ ꯃꯥꯏꯅꯁ ꯑꯣꯏꯕ ꯌꯥꯗꯦ꯫",
    "A payment can’t be below zero.":
        "ꯄꯤꯕ ꯁꯦꯜ ꯃꯥꯏꯅꯁ ꯑꯣꯏꯕ ꯌꯥꯗꯦ꯫",
    "Each payment needs both an amount and the date it was paid.":
        "ꯄꯤꯕ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯄꯤꯈꯤꯕ ꯇꯔꯤꯛ ꯑꯅꯤꯃꯛ ꯃꯊꯧ ꯇꯥꯏ꯫",
    "A payment can’t be dated before the notice was served.":
        "ꯄꯤꯈꯤꯕ ꯇꯔꯤꯛ ꯑꯗꯨ ꯅꯣꯇꯤꯁ ꯐꯪꯈꯤꯕꯒꯤ ꯃꯃꯡꯗ ꯑꯣꯏꯕ ꯌꯥꯗꯦ꯫",
    "The payments add up to more than the amount in the notice.":
        "ꯄꯤꯈꯤꯕ ꯁꯦꯜꯁꯤꯡꯒꯤ ꯄꯨꯟꯁꯤꯟꯕ ꯑꯗꯨ ꯅꯣꯇꯤꯁꯀꯤ ꯁꯦꯂꯗꯒꯤ ꯍꯦꯜꯂꯤ꯫",
    "The date to work out interest up to can’t be before the notice was served.":
        "ꯏꯟꯇꯔꯦꯁꯠ ꯍꯤꯁꯥꯕ ꯇꯧꯒꯗꯕ ꯇꯔꯤꯛ ꯑꯗꯨ ꯅꯣꯇꯤꯁ ꯐꯪꯈꯤꯕꯒꯤ ꯃꯃꯡꯗ ꯑꯣꯏꯕ ꯌꯥꯗꯦ꯫",
    "As you entered":
        "ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯈꯤꯕ ꯃꯇꯧꯗ",
    "Last date to pay, section 411(1)":
        "ꯄꯤꯅꯕ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ, ꯁꯦꯛꯁꯟ 411(1)",
    "Paid by the last date: no interest":
        "ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯄꯤꯈꯤ: ꯏꯟꯇꯔꯦꯁꯠ ꯂꯩꯇꯦ",
    "Interest in all, section 411(3)":
        "ꯏꯟꯇꯔꯦꯁꯠ ꯄꯨꯝꯅꯃꯛ, ꯁꯦꯛꯁꯟ 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>ꯑꯦꯄꯤꯜ ꯇꯧꯈ꯭ꯔꯦ꯫</b> ꯑꯦꯄꯤꯜ ꯂꯦꯞꯂꯤꯉꯩꯗ ꯌꯥꯅꯤꯡꯗꯕ ꯁꯦꯂꯒꯤꯗꯃꯛ ꯑꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔꯅ ꯅꯍꯥꯛꯄꯨ ꯗꯤꯐꯣꯜꯠ ꯑꯣꯏꯅ ꯂꯧꯗꯕ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 411(12))꯫ ꯃꯁꯤꯅ ꯔꯤꯀꯣꯚꯔꯤ ꯂꯦꯞꯍꯜꯂꯤ, ꯑꯗꯨꯕꯨ ꯏꯟꯇꯔꯦꯁꯠ ꯂꯦꯞꯍꯟꯗꯦ꯫ ꯑꯦꯄꯤꯂꯗ ꯗꯤꯃꯥꯟꯗ ꯍꯟꯊꯔꯕꯗꯤ ꯏꯟꯇꯔꯦꯁꯠꯁꯨ ꯍꯟꯊꯒꯅꯤ ꯑꯃꯁꯨꯡ ꯍꯦꯟꯅ ꯄꯤꯈꯤꯕ ꯑꯗꯨ ꯍꯟꯅ ꯄꯤꯒꯅꯤ (ꯁꯦꯛꯁꯟ 411(6))꯫",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "ꯗꯤꯃꯥꯟꯗ ꯑꯁꯤ ꯁꯦꯛꯁꯟ 439ꯒꯤ ꯄꯦꯅꯜꯇꯤꯒꯤꯅꯤ ꯍꯥꯏꯔꯕꯗꯤ, ꯑꯦꯄꯤꯂꯒꯤ ꯑꯣꯔꯗꯔꯒꯤ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯏꯟꯇꯔꯦꯁꯠ ꯀꯛꯇꯦ (ꯁꯦꯛꯁꯟ 411(3)(b))꯫",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>ꯃꯥꯐ꯫</b> ꯏꯟꯇꯔꯦꯁꯠ ꯑꯁꯤ ꯄꯤꯕꯗ ꯇꯁꯦꯡꯕ ꯑꯋꯥꯕ ꯂꯩꯔꯕꯗꯤ, ꯊꯦꯡꯅꯕ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯃꯈꯨꯠꯇ ꯂꯩꯇꯔꯕꯗꯤ, ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯅ ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯑꯃꯁꯨꯡ ꯔꯤꯀꯣꯚꯔꯤꯗ ꯃꯇꯦꯡ ꯄꯥꯡꯈꯤꯔꯕꯗꯤ, ꯃꯁꯤ ꯍꯟꯊꯍꯟꯅꯕ ꯅꯠꯇ꯭ꯔꯒ ꯃꯥꯐ ꯇꯧꯅꯕ ꯑꯦꯞꯂꯤꯀꯦꯁꯟ ꯄꯤꯕ ꯌꯥꯏ (ꯁꯦꯛꯁꯟ 411(7))꯫",
    "No interest on these dates.":
        "ꯇꯔꯤꯛ ꯑꯁꯤꯁꯤꯡꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯂꯩꯇꯦ꯫",
    "No interest <em>on these dates</em>":
        "<em>ꯇꯔꯤꯛ ꯑꯁꯤꯁꯤꯡꯗ</em> ꯏꯟꯇꯔꯦꯁꯠ ꯂꯩꯇꯦ",
    "No interest on these dates": "ꯇꯔꯤꯛ ꯑꯁꯤꯁꯤꯡꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯂꯩꯇꯦ",
    "Last date to pay":
        "ꯄꯤꯅꯕ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ",
    "Interest starts":
        "ꯏꯟꯇꯔꯦꯁꯠ ꯍꯧꯔꯛꯄ",
    "Paid":
        "ꯄꯤꯈꯤꯕ",
    "Still unpaid":
        "ꯍꯧꯖꯤꯛ ꯑꯔꯣꯏꯕ",
    "Interest":
        "ꯏꯟꯇꯔꯦꯁꯠ",
    "Total with the unpaid amount":
        "ꯑꯔꯣꯏꯕ ꯁꯦꯜ ꯌꯥꯑꯣꯅ ꯄꯨꯝꯅꯃꯛ",
    "Step":
        "ꯈꯣꯡꯊꯥꯡ",
    "How":
        "ꯀꯔꯝꯅ",
    "Amount":
        "ꯁꯦꯜ",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "ꯄꯤꯕ $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "ꯏꯟꯇꯔꯦꯁꯠ: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "ꯄꯤꯅꯕ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ: $1꯫ ꯊꯥ ꯄꯨꯟꯁꯤꯟꯕ ꯃꯇꯧ: $2꯫"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "ꯃꯁꯤ Income-tax Act, 2025ꯒꯤ ꯃꯈꯗ $1ꯗꯒꯤ ꯐꯪꯂꯕ ꯅꯣꯇꯤꯁꯀꯤꯗꯃꯛꯅꯤ꯫ ꯃꯃꯥꯡꯒꯤ ꯅꯣꯇꯤꯁꯇ ꯇꯔꯤꯛ ꯑꯗꯨꯒꯤ ꯃꯃꯥꯡꯒꯤ ꯃꯇꯃꯒꯤꯗꯃꯛ 1961ꯒꯤ Act (ꯁꯦꯛꯁꯟ 220) ꯆꯠꯂꯤ꯫"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "ꯄꯤꯅꯕ ꯄꯤꯔꯤꯕ ꯅꯨꯃꯤꯠ $1ꯗꯒꯤ ꯍꯦꯟꯕ ꯌꯥꯗꯦ (ꯁꯦꯛꯁꯟ 411(1))꯫"),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2ꯗꯒꯤ ꯅꯨꯃꯤꯠ $1, ꯅꯣꯇꯤꯁ ꯐꯪꯈꯤꯕ ꯅꯨꯃꯤꯠ"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2ꯗ $1 ꯄꯤꯈꯤ"),
    (r"^Still unpaid: " + A + r"$",
     "ꯍꯧꯖꯤꯛ ꯑꯔꯣꯏꯕ: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1ꯗ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯂꯥꯟꯊꯣꯛꯂꯃꯗ꯭ꯔꯤ: ꯏꯟꯇꯔꯦꯁꯠ ꯂꯩꯇꯦ"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1ꯗꯒꯤ $2 ꯐꯥꯎꯕ: $3 ($4)꯫ $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>ꯄꯨꯟꯁꯤꯟꯕꯒꯤ ꯑꯇꯣꯞꯄ ꯃꯑꯣꯡ꯫</b> $1ꯒ ꯂꯣꯏꯅ ꯏꯟꯇꯔꯦꯁꯠ $3ꯒꯤ ꯃꯍꯨꯠꯇ $2 ꯑꯣꯏꯔꯤ꯫ ꯀꯅꯥꯒꯤ ꯊꯥꯅꯣ ꯍꯥꯏꯕ Actꯅ ꯍꯥꯏꯗꯦ꯫"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "ꯏꯟꯇꯔꯦꯁꯠ ꯍꯤꯁꯥꯕ ꯇꯧꯗ꯭ꯔꯤꯉꯩꯗ ꯁꯦꯜ ꯈꯨꯗꯤꯡꯃꯛ $1ꯒꯤ ꯃꯅꯕ ꯃꯁꯤꯡ ꯐꯥꯎꯕ ꯊꯈꯠꯈꯤ (ꯅꯤꯌꯝ 269(c))꯫"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>ꯍꯦꯟꯅ ꯃꯇꯝ ꯅꯠꯇ꯭ꯔꯒ ꯀꯤꯁ꯭ꯇꯤ ꯃꯊꯧ ꯇꯥꯕꯔꯥ?</b> $1ꯒꯤ ꯃꯃꯡꯗ ꯑꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔ (Assessing Officer)ꯗ ꯑꯦꯞꯂꯤꯀꯦꯁꯟ ꯄꯤꯕꯤꯌꯨ (ꯁꯦꯛꯁꯟ 411(5))꯫"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯂꯥꯟꯊꯣꯛꯂꯦ꯫</b> ꯑꯔꯣꯏꯕ ꯁꯦꯂꯗ ꯊꯥ ꯑꯃꯗ $1 ꯏꯟꯇꯔꯦꯁꯠ ꯆꯠꯂꯤ, ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯄꯨ ꯗꯤꯐꯣꯜꯠ (in default) ꯑꯣꯏꯅ ꯂꯧꯏ (ꯁꯦꯛꯁꯟ 411(10))꯫"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "ꯇꯦꯛꯁ ꯗꯤꯃꯥꯟꯗꯇ ꯏꯟꯇꯔꯦꯁꯠ: $2ꯒꯤ ꯅꯣꯇꯤꯁꯇ $1, ꯄꯤꯅꯕ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ $3꯫ TaxBachatꯇ ꯍꯤꯁꯥꯕ ꯇꯧꯈꯤꯕ; ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ꯫"),
]
