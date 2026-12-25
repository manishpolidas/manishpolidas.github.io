"""Manipuri page hi/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="ꯀꯅꯥꯒꯤ ꯆꯍꯤꯅꯣ? ꯇꯦꯛꯁ ꯆꯍꯤ ꯑꯃꯁꯨꯡ ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ",
    title=f"ꯀꯅꯥꯒꯤ ꯆꯍꯤꯅꯣ? ꯇꯦꯛꯁ ꯆꯍꯤ, ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ ꯑꯃꯁꯨꯡ ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ (AY), ꯃꯤꯇꯩꯂꯣꯟꯗ | {C.SITE_NAME}",
    desc="ꯇꯔꯤꯛ ꯑꯃ ꯅꯠꯇ꯭ꯔꯒ ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ ꯑꯃ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯏꯟꯀꯝ ꯑꯗꯨ ꯀꯅꯥꯒꯤ ꯆꯍꯤꯒꯤꯅꯤ, ꯃꯒꯤ ꯑꯔꯤꯕ ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ (AY) ꯀꯔꯤꯅꯣ, ꯑꯃꯁꯨꯡ ꯀꯅꯥꯒꯤ ꯏꯟꯀꯝ ꯇꯦꯛꯁ Act ꯆꯠꯂꯤꯕꯒꯦ꯫",
    blurb="ꯇꯔꯤꯛꯗꯒꯤ ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ, ꯑꯔꯤꯕ ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ (AY) ꯑꯃꯁꯨꯡ ꯆꯠꯂꯤꯕ Act.",
    h1="ꯀꯅꯥꯒꯤ ꯆꯍꯤꯅꯣ? ꯇꯦꯛꯁ ꯆꯍꯤ ꯑꯃꯁꯨꯡ ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ",
    lede="ꯏꯟꯀꯝ ꯐꯡꯈꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯅꯠꯇ꯭ꯔꯒ ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ ꯑꯃ꯫ ꯏꯟꯀꯝ ꯑꯗꯨ ꯀꯅꯥꯒꯤ ꯆꯍꯤꯒꯤꯅꯤ, ꯃꯒꯤ ꯑꯔꯤꯕ ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ (assessment year) ꯂꯩꯔꯕꯗꯤ ꯀꯔꯤꯅꯣ, ꯑꯃꯁꯨꯡ ꯀꯅꯥꯒꯤ Act ꯆꯠꯂꯤꯕꯒꯦ ꯅꯍꯥꯛꯅ ꯌꯦꯉꯅꯤ꯫ 1 ꯑꯦꯞꯔꯤꯜ 2026ꯗꯒꯤ Income-tax Act, 2025ꯅ ꯇꯦꯛꯁ ꯆꯍꯤ (tax year) ꯈꯛ ꯍꯥꯏ: ꯃꯗꯨꯒꯤ ꯃꯅꯨꯡꯗ ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ ꯂꯩꯇꯦ꯫"
         ""
         "",
    small=f"ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ 1 ꯑꯦꯞꯔꯤꯜꯗꯒꯤ 31 ꯃꯥꯔꯆ ꯐꯥꯎꯕ ꯆꯠꯂꯤ꯫ ꯂꯃꯥꯏ ꯑꯁꯤꯅ 2000-01ꯗꯒꯤ {Y} ꯐꯥꯎꯕꯒꯤ ꯆꯍꯤꯁꯤꯡ ꯍꯥꯏ꯫ ꯆꯍꯤꯒꯤ ꯃꯌꯥꯝꯗ ꯍꯧꯔꯛꯄ ꯕꯤꯖꯤꯅꯦꯁꯒꯤ ꯑꯍꯟꯕ ꯇꯦꯛꯁ ꯆꯍꯤ ꯀꯞꯄꯤ, ꯑꯗꯨꯕꯨ ꯃꯤꯡ ꯑꯗꯨꯃꯛ ꯂꯩꯔꯤ꯫ "
          "" + SHORT,
    secs=[("ꯅꯤꯌꯝꯁꯤꯡ", [
        "1 ꯑꯦꯞꯔꯤꯜ 2025ꯗꯒꯤ 31 ꯃꯥꯔꯆ 2026 ꯐꯥꯎꯕꯒꯤ ꯏꯟꯀꯝ: ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ 2025-26 (ꯃꯃꯡꯀꯤ ꯆꯍꯤ, previous year), ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ 2026-27, Income-tax Act, 1961.",
        "1 ꯑꯦꯞꯔꯤꯜ 2026ꯗꯒꯤ 31 ꯃꯥꯔꯆ 2027 ꯐꯥꯎꯕꯒꯤ ꯏꯟꯀꯝ: ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27, ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ ꯂꯩꯇꯦ, Income-tax Act, 2025.",
        "1961ꯒꯤ Actꯇ ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ ꯑꯃ (ꯃꯃꯡꯀꯤ ꯆꯍꯤ)ꯒꯤ ꯏꯟꯀꯝꯗ ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯄ ꯆꯍꯤ, ꯍꯥꯏꯕꯗꯤ ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤꯗ ꯇꯦꯛꯁ ꯀꯛꯈꯤ: 2025-26ꯒꯤ ꯏꯟꯀꯝꯒꯤ ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ 2026-27 ꯑꯣꯏꯔꯦ꯫",
        "2025ꯒꯤ Actꯅ ꯋꯍꯩ ꯑꯅꯤ ꯑꯁꯤꯒꯤ ꯃꯍꯨꯠꯇ ꯇꯦꯛꯁ ꯆꯍꯤ ꯊꯝꯃꯤ: ꯏꯟꯀꯝ ꯐꯡꯈꯤꯕ ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ ꯑꯗꯨꯃꯛ꯫ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯗꯤꯄꯥꯔꯠꯃꯦꯟꯠꯀꯤ FAQꯒꯤ ꯃꯇꯨꯡꯗ "
        "1 ꯑꯦꯞꯔꯤꯜ 2026ꯒꯤ ꯃꯃꯡꯗ ꯍꯧꯔꯛꯈꯤꯕ ꯇꯦꯛꯁ ꯆꯍꯤ ꯄꯨꯝꯅꯃꯛꯇ 1961ꯒꯤ Actꯀꯤ ꯅꯤꯌꯝꯁꯤꯡ ꯆꯠꯂꯤꯕꯅꯤ꯫"]),
          ("ꯈꯡꯖꯤꯟꯕꯤꯌꯨ", [
        "2026ꯗ 2025-26ꯒꯤ ꯏꯟꯀꯝꯒꯤ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯔꯕꯗꯤ 1961ꯒꯤ Act ꯆꯠꯂꯤ: ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ 2025-26, ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ 2026-27.",
        "“ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27” ꯑꯃꯁꯨꯡ “AY 2026-27” ꯃꯅꯕ ꯅꯠꯇꯦ꯫ AY 2026-27 ꯑꯗꯨ ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ 2025-26ꯒꯤ ꯏꯟꯀꯝꯒꯤ ꯑꯔꯤꯕ ꯃꯤꯡꯅꯤ; ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27 ꯑꯗꯨ "
        "1 ꯑꯦꯞꯔꯤꯜ 2026ꯗꯒꯤ 31 ꯃꯥꯔꯆ 2027 ꯐꯥꯎꯕꯒꯤ ꯏꯟꯀꯝꯅꯤ꯫",
        "ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯔꯤꯇꯔꯟꯒꯤ ꯃꯇꯝ ꯉꯝꯈꯩ ꯂꯩ: ꯑꯍꯟꯕꯗ ꯊꯦꯡꯅ (belated) ꯑꯃꯁꯨꯡ ꯍꯣꯡꯗꯣꯛꯄ (revised) ꯔꯤꯇꯔꯟ, ꯑꯗꯨꯗꯒꯤ ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ (ITR-U). "
        "ꯃꯁꯤꯁꯤꯡ ꯂꯣꯏꯔꯕꯗꯤ ꯆꯍꯤ ꯑꯗꯨ ꯅꯣꯇꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯊꯦꯡꯅꯕꯒꯤ ꯃꯥꯐ (condonation)ꯅ ꯈꯛ ꯍꯡꯗꯣꯛꯄ ꯌꯥꯏ꯫"])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "ꯏꯟꯀꯝ ꯀꯔꯝꯕ ꯃꯇꯝꯗ ꯐꯡꯈꯤꯕꯒꯦ?",
    "Look up by": "ꯀꯔꯤꯒ ꯌꯦꯡꯁꯤꯟꯕꯒꯦ", "A date": "ꯇꯔꯤꯛ ꯑꯃ", "A financial year": "ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ ꯑꯃ",
    "Date the income was earned": "ꯏꯟꯀꯝ ꯐꯡꯈꯤꯕ ꯇꯔꯤꯛ",
    "A salary month, a sale date, the day interest was credited": "ꯁꯦꯂꯥꯔꯤꯒꯤ ꯊꯥ, ꯌꯣꯟꯕ ꯇꯔꯤꯛ, ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯀꯥꯎꯟꯠꯇ ꯂꯛꯄ ꯅꯨꯃꯤꯠ",
    "Or a financial year": "ꯅꯠꯇ꯭ꯔꯒ ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ ꯑꯃ",
    "Like 2021-22; used when you pick “A financial year”": "2021-22ꯒꯨꯝꯕ; ꯅꯍꯥꯛꯅ “ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ ꯑꯃ” ꯈꯟꯂꯕꯗꯤ ꯁꯤꯖꯤꯟꯅꯔꯤ",
    "Your year": "ꯅꯍꯥꯛꯀꯤ ꯆꯍꯤ",
    "Enter a date or a financial year.": "ꯇꯔꯤꯛ ꯑꯃ ꯅꯠꯇ꯭ꯔꯒ ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ ꯑꯃ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Enter a financial year, like 2021-22.": "ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ ꯑꯃ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, 2021-22ꯒꯨꯝꯕ꯫",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "ꯃꯁꯤ ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ ꯅꯠꯇꯦ꯫ 2021-22ꯒꯨꯝꯅ ꯏꯕꯤꯌꯨ: ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯄ ꯆꯍꯤ ꯑꯅꯤ꯫",
    "Enter the date the income was earned.": "ꯏꯟꯀꯝ ꯐꯡꯈꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "That isn’t a real date. Pick it from the calendar.": "ꯃꯁꯤ ꯇꯁꯦꯡꯕ ꯇꯔꯤꯛ ꯅꯠꯇꯦ꯫ ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔꯗꯒꯤ ꯈꯟꯕꯤꯌꯨ꯫",
    "Date or year": "ꯇꯔꯤꯛ ꯅꯠꯇ꯭ꯔꯒ ꯆꯍꯤ", "Year": "ꯆꯍꯤ", "Law": "ꯑꯥꯏꯟ", "Assessment year": "ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ (assessment year)",
    "Financial year (previous year)": "ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ (ꯃꯃꯡꯀꯤ ꯆꯍꯤ, previous year)",
    "Income-tax Act, 2025": "ꯏꯟꯀꯝ-ꯇꯦꯛꯁ ꯑꯛꯠ, 2025", "Income-tax Act, 1961": "ꯏꯟꯀꯝ-ꯇꯦꯛꯁ ꯑꯛꯠ, 1961",
    "None: the 2025 Act dropped the term": "ꯂꯩꯇꯦ: 2025ꯒꯤ Actꯅ ꯋꯍꯩ ꯑꯁꯤ ꯂꯧꯊꯣꯛꯂꯦ",
    "The belated and revised windows have closed; an updated return may still be open.":
        "ꯊꯦꯡꯅ (belated) ꯑꯃꯁꯨꯡ ꯍꯣꯡꯗꯣꯛꯄ (revised) ꯔꯤꯇꯔꯟꯒꯤ ꯃꯇꯝ ꯂꯣꯏꯔꯦ; ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ (updated return) ꯍꯧꯖꯤꯛꯁꯨ ꯍꯡꯗꯨꯅ ꯂꯩꯕ ꯌꯥꯏ꯫",
}

P = [
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ $1"),
    (r"^Earned on " + D + r"$", "ꯏꯟꯀꯝ ꯐꯡꯈꯤꯕ ꯇꯔꯤꯛ: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "ꯇꯦꯛꯁ ꯆꯍꯤ $1: <em>ꯍꯧꯖꯤꯛ ꯍꯥꯞꯆꯤꯟꯗ꯭ꯔꯤ</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "ꯁꯥꯏꯠ ꯑꯁꯤꯅ ꯇꯦꯛꯁ ꯆꯍꯤ $1 ($2 ꯐꯥꯎꯕ) ꯐꯥꯎꯕꯒꯤ ꯏꯟꯀꯝ ꯍꯥꯏ꯫ $3ꯒꯤ ꯔꯦꯠ ꯑꯃꯁꯨꯡ ꯇꯔꯤꯛꯁꯤꯡ ꯂꯥꯎꯊꯣꯛꯄꯒꯤ ꯃꯇꯨꯡꯗ ꯍꯥꯞꯆꯤꯉꯅꯤ꯫"),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ $1: <em>ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯌꯦꯡꯕ ꯉꯝꯈꯩꯗꯒꯤ ꯑꯔꯤꯕ</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "ꯂꯃꯥꯏ ꯑꯁꯤ $1 ꯐꯥꯎꯕ ꯃꯃꯡꯗ ꯆꯠꯂꯤ꯫ 1961ꯒꯤ Actꯇ ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ ꯑꯗꯨ ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯄ ꯆꯍꯤꯅꯤ: $2."),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "ꯇꯦꯛꯁ ꯆꯍꯤ <em>$1</em>, Income-tax Act, 2025ꯒꯤ ꯃꯈꯗ"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025ꯒꯤ Actꯇ ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ ꯂꯩꯇꯦ: $1ꯗꯒꯤ $2 ꯐꯥꯎꯕ ꯐꯡꯈꯤꯕ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯆꯍꯤ $3ꯒꯤꯅꯤ, ꯑꯗꯨꯒ ꯃꯒꯤ ꯔꯤꯇꯔꯟꯗ ꯃꯤꯡ ꯑꯁꯤꯃꯛ ꯂꯩꯒꯅꯤ꯫"),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "ꯇꯦꯛꯁ ꯆꯍꯤ $1 ($2 – $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 – $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "ꯃꯤ ꯀꯌꯥꯒꯤꯗꯃꯛ $1ꯒꯤ ꯔꯤꯇꯔꯟ $2 ꯐꯥꯎꯕ ꯐꯥꯏꯜ ꯇꯧꯒꯗꯕꯅꯤ꯫"),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "ꯇꯦꯛꯁ ꯍꯤꯁꯥꯕ ꯇꯧꯕꯤꯌꯨ: $1ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ$2, $3ꯑꯔꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ$4 ꯑꯃꯁꯨꯡ $5ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ$6."),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ $1: <em>ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ $2</em>, Income-tax Act, 1961ꯒꯤ ꯃꯈꯗ"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27ꯒꯤ ꯃꯃꯡꯀꯤ ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤꯒꯤ ꯏꯟꯀꯝꯗ 1961ꯒꯤ Actꯒꯤ ꯃꯈꯗ ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯄ ꯆꯍꯤ, ꯍꯥꯏꯕꯗꯤ ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤꯗ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫ ꯃꯗꯨꯒꯤ ꯔꯤꯇꯔꯟ ꯑꯃꯁꯨꯡ ꯅꯣꯇꯤꯁꯤꯡꯗ AY $1 ꯏꯔꯤ, 1 ꯑꯦꯞꯔꯤꯜ 2026ꯒꯤ ꯃꯇꯨꯡꯗ ꯐꯥꯏꯜ ꯇꯧꯕꯁꯨ ꯅꯠꯇ꯭ꯔꯒ ꯊꯈꯔꯕꯁꯨ꯫"),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26ꯒꯤ ꯊꯦꯡꯅ (belated) ꯔꯤꯇꯔꯟ $1 ꯐꯥꯎꯕ ꯐꯥꯏꯜ ꯇꯧꯕ ꯌꯥꯏ; ꯐꯥꯏꯜ ꯇꯧꯈꯔꯕ ꯔꯤꯇꯔꯟ $2 ꯐꯥꯎꯕ ꯍꯣꯡꯗꯣꯛꯄ (revise) ꯌꯥꯏ꯫"),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "ꯊꯦꯡꯅ (belated) ꯔꯤꯇꯔꯟꯒꯤ ꯃꯇꯝ $1ꯗ ꯂꯣꯏꯈꯔꯦ; ꯐꯥꯏꯜ ꯇꯧꯈꯔꯕ ꯔꯤꯇꯔꯟ $2 ꯐꯥꯎꯕ ꯍꯣꯡꯗꯣꯛꯄ (revise) ꯌꯥꯏ꯫"),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "ꯌꯦꯡꯕꯤꯌꯨ: $1ꯉꯁꯤꯒꯤ ꯅꯍꯥꯛꯀꯤ 2025-26ꯒꯤ ꯂꯝꯕꯤꯁꯤꯡꯁꯤꯡ$2."),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1ꯒꯤ ꯊꯦꯡꯅ (belated) ꯑꯃꯁꯨꯡ ꯍꯣꯡꯗꯣꯛꯄ (revised) ꯔꯤꯇꯔꯟꯒꯤ ꯃꯇꯝ ꯂꯣꯏꯔꯦ꯫ ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ (ITR-U) $2 ꯐꯥꯎꯕ ꯍꯡꯗꯨꯅ ꯂꯩ, ꯍꯦꯟꯕ ꯇꯦꯛꯁꯒ ꯂꯣꯏꯅ꯫"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1ꯒꯤ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕ ꯅꯠꯇ꯭ꯔꯒ ꯍꯣꯡꯗꯣꯛꯄꯒꯤ ꯃꯇꯝ ꯄꯨꯝꯅꯃꯛ ꯂꯣꯏꯔꯦ: ꯊꯦꯡꯅ, ꯍꯣꯡꯗꯣꯛꯄ ꯑꯃꯁꯨꯡ ꯑꯞꯗꯦꯠ (ITR-U, $2 ꯐꯥꯎꯕ ꯍꯡꯈꯤꯕ)."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1ꯒꯤ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕ ꯅꯠꯇ꯭ꯔꯒ ꯍꯣꯡꯗꯣꯛꯄꯒꯤ ꯃꯇꯝ ꯄꯨꯝꯅꯃꯛ ꯂꯣꯏꯔꯦ: ꯊꯦꯡꯅ, ꯍꯣꯡꯗꯣꯛꯄ ꯑꯃꯁꯨꯡ ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ꯫"),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "ꯌꯦꯡꯕꯤꯌꯨ: $1ꯍꯣꯡꯗꯣꯛꯄ ꯔꯤꯇꯔꯟ ꯆꯦꯀꯔ$2 ꯑꯃꯁꯨꯡ $3ꯑꯞꯗꯦꯠ ꯔꯤꯇꯔꯟ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ$4."),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯅꯣꯇꯤꯁ ꯑꯃꯒꯤꯗꯃꯛ $1ꯅꯣꯇꯤꯁ ꯋꯍꯟꯗꯣꯛ$2 ꯌꯦꯡꯕꯤꯌꯨ꯫"),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1ꯒꯤ ꯐꯤꯋꯝꯒꯤ ꯃꯇꯨꯡꯗ꯫ ꯃꯁꯤ ꯄꯥꯎꯖꯦꯜ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ꯫"),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "ꯐꯥꯏꯅꯥꯟꯁ ꯆꯍꯤ $1ꯒꯤ ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ $2 ꯑꯣꯏꯔꯦ (Income-tax Act, 1961)."),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1ꯗꯒꯤ ꯐꯡꯕ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯆꯍꯤ $2ꯒꯤꯅꯤ (Income-tax Act, 2025, ꯑꯁꯦꯁꯃꯦꯟꯠ ꯆꯍꯤ ꯂꯩꯇꯦ)."),
]

# "Copy result": a row as "label: value", where the value is a year span or a note (TB.msg would translate the label only)
P[:0] = [(r"^(Date or year|Year|Financial year \(previous year\)|Assessment year|Law): (.+)$", "$1: $2")]
