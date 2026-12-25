"""Manipuri page hi/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "ꯃꯌꯥꯝꯅ ꯑꯁꯨꯝꯅ ꯑꯣꯏ; ꯅꯍꯥꯛꯀꯤ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯒꯤ ꯄꯦ-ꯔꯣꯜ ꯇꯣꯉꯥꯟ ꯑꯣꯏꯕ ꯌꯥꯏ꯫"

PAGE = dict(
    name="ꯆꯍꯤꯒꯤ ꯂꯦꯝꯂꯤꯕ ꯃꯇꯝꯒꯤ TDS",
    title=f"ꯆꯍꯤꯒꯤ ꯂꯦꯝꯂꯤꯕ ꯃꯇꯝꯒꯤ TDS: ꯖꯅꯋꯔꯤꯗꯒꯤ ꯃꯥꯔꯆ ꯐꯥꯎꯕꯒꯤ ꯄꯦꯁꯂꯤꯞ, ꯃꯤꯇꯩꯂꯣꯟꯗ | {C.SITE_NAME}",
    desc="ꯆꯍꯤ ꯑꯃꯒꯤ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯀꯛꯈ꯭ꯔꯕ TDS ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯃꯥꯔꯆ ꯐꯥꯎꯕ ꯂꯦꯝꯂꯤꯕ ꯊꯥꯁꯤꯡꯗ ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯁꯦꯂꯥꯔꯤꯗꯒꯤ TDS ꯀꯌꯥ ꯀꯛꯀꯅꯤ, ꯑꯗꯨꯒ ꯅꯍꯥꯛꯅ ꯍꯧꯈꯔꯒ ꯍꯦꯟꯅ ꯄꯤꯈꯔꯕꯔ꯫",
    blurb="ꯃꯥꯔꯆ ꯐꯥꯎꯕ ꯂꯦꯝꯂꯤꯕ ꯊꯥꯁꯤꯡꯗ ꯅꯍꯥꯛꯀꯤ ꯄꯦꯁꯂꯤꯞꯗꯒꯤ ꯊꯥ ꯈꯨꯗꯤꯡꯗ TDS ꯀꯌꯥ ꯀꯛꯀꯅꯤ꯫",
    h1="ꯆꯍꯤꯒꯤ ꯂꯦꯝꯂꯤꯕ ꯃꯇꯝꯒꯤ TDS",
    lede="ꯆꯍꯤ ꯑꯃꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯅ ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯀꯛꯈ꯭ꯔꯕ TDS ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯁꯦꯂꯥꯔꯤꯗꯒꯤ ꯍꯧꯖꯤꯛ ꯀꯌꯥ ꯇꯦꯛꯁ ꯀꯛꯀꯗꯒꯦ, ꯃꯥꯔꯆ ꯐꯥꯎꯕ ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯃꯗꯨ ꯀꯌꯥ ꯑꯣꯏꯒꯅꯤ, ꯑꯗꯨꯒ ꯅꯍꯥꯛꯅ ꯃꯊꯧ ꯇꯥꯕꯗꯒꯤ ꯍꯦꯟꯅ ꯍꯧꯈꯔꯒ ꯄꯤꯈꯔꯕꯔ ꯌꯦꯡꯕꯤꯌꯨ꯫"
         "",
    small=f"ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔ ꯑꯃꯗꯒꯤ ꯁꯦꯂꯥꯔꯤ ꯐꯡꯕ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯃꯒꯤꯗꯃꯛ, ꯇꯦꯛꯁ ꯆꯍꯤ {Y}. ꯂꯦꯝꯂꯤꯕ ꯇꯦꯛꯁ ꯂꯦꯝꯂꯤꯕ ꯊꯥꯁꯤꯡꯗ ꯃꯅꯅ ꯌꯦꯟꯈꯠꯂꯤ, ꯅꯛꯅꯕ ꯔꯨꯄꯤꯌ ꯐꯥꯎꯕ, ꯑꯗꯨꯒ ꯂꯦꯝꯂꯤꯕ ꯔꯨꯄꯤꯌ ꯑꯃ ꯑꯅꯤ ꯑꯀꯣꯟꯕ ꯊꯥꯗ ꯆꯠꯂꯤ꯫ ꯃꯌꯥꯝꯅ ꯑꯁꯨꯝꯅ ꯑꯣꯏ; ꯅꯍꯥꯛꯀꯤ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯒꯤ ꯄꯦ-ꯔꯣꯜ ꯇꯣꯉꯥꯟ ꯑꯣꯏꯕ ꯌꯥꯏ, ꯕꯣꯅꯁ, ꯊꯦꯡꯅ ꯄꯤꯕ ꯗꯤꯛꯂꯦꯔꯦꯁꯟ ꯅꯠꯇ꯭ꯔꯒ ꯂꯧꯍꯟꯗꯕ ꯄ꯭ꯔꯨꯞꯁꯤꯡꯒꯤ ꯃꯇꯨꯡꯗ꯫ "
          ""
          "" + SHORT,
    secs=[("ꯃꯁꯤ ꯀꯔꯝꯅ ꯆꯠꯂꯤꯕꯒꯦ", [
        "ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯅ ꯁꯦꯂꯥꯔꯤ ꯄꯤꯕ ꯃꯇꯝꯗ TDS ꯀꯛꯂꯤ (Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 392(1)), ꯆꯍꯤꯒꯤ ꯈꯟꯕ ꯏꯟꯀꯝ, ꯗꯤꯗꯦꯛꯁꯟ ꯑꯃꯁꯨꯡ ꯔꯦꯖꯤꯝꯒꯤ ꯃꯊꯛꯇ꯫",
        "ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯄꯦ-ꯔꯣꯜꯅ ꯆꯍꯤ ꯑꯄꯨꯝꯕꯒꯤ ꯇꯦꯛꯁ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ, ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯀꯛꯈ꯭ꯔꯕ TDS ꯀꯛꯊꯣꯛꯂꯤ ꯑꯗꯨꯒ ꯂꯦꯝꯂꯤꯕ ꯑꯗꯨ ꯂꯦꯝꯂꯤꯕ ꯊꯥꯁꯤꯡꯅ ꯌꯦꯟꯈꯠꯂꯤ꯫ ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯅꯍꯥꯛꯀꯤ ꯃꯁꯤꯡꯁꯤꯡꯗꯒꯤ ꯃꯁꯤꯃꯛ ꯇꯧꯔꯤ꯫",
        "ꯊꯥ ꯑꯁꯤꯁꯨ ꯂꯧꯔꯤ: ꯖꯅꯋꯔꯤꯗ ꯊꯥ 3 ꯂꯦꯝꯂꯤ (ꯖꯅꯋꯔꯤ, ꯐꯦꯕꯔꯨꯋꯔꯤ, ꯃꯥꯔꯆ), ꯐꯦꯕꯔꯨꯋꯔꯤꯗ 2 ꯑꯃꯁꯨꯡ ꯃꯥꯔꯆꯇ 1. ꯑꯦꯞꯔꯤꯜꯗꯒꯤ ꯗꯤꯁꯦꯝꯕꯔ ꯐꯥꯎꯕ, ꯃꯥꯔꯆ ꯐꯥꯎꯕꯒꯤ ꯊꯥꯁꯤꯡ, ꯊꯥ ꯑꯁꯤ ꯌꯥꯎꯅ: ꯑꯦꯞꯔꯤꯜꯗ 12, ꯗꯤꯁꯦꯝꯕꯔꯗ 4. ꯇꯔꯤꯛ ꯑꯗꯨ ꯏꯟꯗꯤꯌꯥꯒꯤ ꯑꯣꯏꯅ ꯂꯧꯔꯤ꯫"
        "",
        "ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕꯒꯤ TDS ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ ꯄꯦ-ꯔꯣꯜꯅ ꯃꯌꯥꯝꯅ ꯍꯦꯟꯅ ꯀꯔꯤ ꯑꯃꯇ ꯀꯛꯇꯦ꯫ ꯍꯦꯟꯅ ꯀꯛꯈ꯭ꯔꯕ ꯁꯦꯜ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕ ꯃꯇꯝꯗ ꯔꯤꯐꯟꯗ ꯑꯣꯏꯅ ꯍꯜꯂꯛꯂꯤ꯫",
        "ꯊꯥ ꯑꯃꯇ ꯂꯦꯝꯗ꯭ꯔꯕꯗꯤ ꯂꯦꯝꯂꯤꯕ ꯇꯦꯛꯁ ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯁꯦꯂꯥꯔꯤꯗꯒꯤ ꯀꯛꯄ ꯌꯥꯗꯦ: ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕꯒꯤ ꯃꯃꯡꯗ ꯅꯍꯥꯛ ꯃꯁꯥꯅ ꯄꯤꯕꯤꯌꯨ꯫"])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "ꯃꯁꯤꯡꯁꯤꯡ ꯑꯁꯤ ꯂꯤꯟꯛ ꯑꯃꯗꯒꯤ ꯂꯛꯄꯅꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯊꯝꯗꯦ ꯑꯗꯨꯒ ꯅꯍꯥꯛꯀꯤ ꯃꯁꯥꯅ ꯊꯝꯕ ꯃꯁꯤꯡꯁꯤꯡ ꯍꯣꯡꯗꯦ꯫",
    "Keep these": "ꯃꯁꯤꯁꯤꯡ ꯊꯝꯕꯤꯌꯨ",
    "March": "ꯃꯥꯔꯆ", "Information, not advice.": "ꯄꯥꯎꯖꯦꯜ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ꯫",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ TDS",
    "Tax for the year, estimated": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯇꯦꯛꯁ, ꯈꯟꯕ",
    "TDS deducted so far": "ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯀꯛꯈ꯭ꯔꯕ TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "ꯑꯦꯞꯔꯤꯜꯗꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯄꯦꯁꯂꯤꯞꯁꯤꯡꯒꯤ TDS ꯄꯨꯟꯁꯤꯟꯕꯤꯌꯨ, ꯅꯠꯇ꯭ꯔꯒ ꯅꯍꯥꯛꯀꯤ ꯑꯀꯣꯟꯕ ꯄꯦꯁꯂꯤꯞꯇ ꯄꯥꯕꯤꯌꯨ",
    "Months left, this month included": "ꯂꯦꯝꯂꯤꯕ ꯊꯥ, ꯊꯥ ꯑꯁꯤ ꯌꯥꯎꯅ",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ ꯏꯟꯗꯤꯌꯥꯒꯤ ꯉꯁꯤꯒꯤ ꯇꯔꯤꯛꯗꯒꯤ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ: ꯖꯅꯋꯔꯤ 3, ꯐꯦꯕꯔꯨꯋꯔꯤ 2, ꯃꯥꯔꯆ 1; ꯑꯦꯞꯔꯤꯜꯗꯒꯤ ꯗꯤꯁꯦꯝꯕꯔ ꯐꯥꯎꯕ, ꯃꯥꯔꯆ ꯐꯥꯎꯕꯒꯤ ꯊꯥꯁꯤꯡ, ꯊꯥ ꯑꯁꯤ ꯌꯥꯎꯅ",
    "Your TDS to March": "ꯃꯥꯔꯆ ꯐꯥꯎꯕꯒꯤ ꯅꯍꯥꯛꯀꯤ TDS",
    "Enter your tax for the year to see the months left.": "ꯂꯦꯝꯂꯤꯕ ꯊꯥꯁꯤꯡ ꯌꯦꯡꯅꯕ ꯆꯍꯤ ꯑꯃꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Check your figures": "ꯅꯍꯥꯛꯀꯤ ꯃꯁꯤꯡꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ",
    "The tax for the year and the TDS so far can’t be below zero.": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕꯒꯤ TDS ꯃꯥꯏꯅꯁ ꯑꯣꯏꯕ ꯌꯥꯗꯦ꯫",
    "Check the months left": "ꯂꯦꯝꯂꯤꯕ ꯊꯥ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "ꯂꯦꯝꯂꯤꯕ ꯊꯥ 0ꯗꯒꯤ 12 ꯐꯥꯎꯕꯒꯤ ꯃꯄꯨꯡ ꯃꯁꯤꯡ ꯑꯣꯏꯒꯗꯕꯅꯤ꯫ ꯏꯟꯗꯤꯌꯥꯒꯤ ꯉꯁꯤꯒꯤ ꯇꯔꯤꯛꯗꯒꯤ ꯍꯤꯁꯥꯕ ꯇꯧꯅꯕ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ꯫",
    "No months are left in this tax year": "ꯇꯦꯛꯁ ꯆꯍꯤ ꯑꯁꯤꯗ ꯊꯥ ꯑꯃꯇ ꯂꯦꯝꯗꯦ",
    "The TDS so far matches the tax for the year.": "ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕꯒꯤ TDS ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁꯒ ꯆꯥꯅ ꯆꯥꯅꯕ ꯑꯣꯏꯔꯦ꯫",
    "No more TDS is needed": "ꯍꯦꯟꯅ TDS ꯃꯊꯧ ꯇꯥꯗꯦ", "Nothing to deduct": "ꯀꯛꯄ ꯀꯔꯤ ꯑꯃꯇ ꯂꯩꯇꯦ",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯒꯤ ꯃꯁꯥꯒꯤ ꯍꯤꯁꯥꯕꯇ ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁ ꯍꯦꯟꯂꯕꯗꯤ ꯃꯗꯨꯅꯁꯨ TDS ꯀꯛꯄ ꯌꯥꯏ꯫ ꯃꯁꯤ ꯍꯦꯟꯅꯦ ꯍꯥꯏꯅ ꯈꯟꯂꯕꯗꯤ ꯄꯦ-ꯔꯣꯜꯗ ꯃꯒꯤ ꯍꯤꯁꯥꯕ ꯍꯡꯕꯤꯌꯨ꯫",
    "Tax for the year": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯇꯦꯛꯁ", "Paid over the tax for the year": "ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁꯗꯒꯤ ꯍꯦꯟꯅ ꯄꯤꯈꯔꯕ",
    "Tax left": "ꯂꯦꯝꯂꯤꯕ ꯇꯦꯛꯁ", "Months left": "ꯂꯦꯝꯂꯤꯕ ꯊꯥ", "TDS each month from now": "ꯍꯧꯖꯤꯛꯗꯒꯤ ꯊꯥ ꯈꯨꯗꯤꯡꯗ TDS",
    "In March, with the rupees left over": "ꯃꯥꯔꯆꯇ, ꯂꯦꯝꯂꯤꯕ ꯔꯨꯄꯤꯌꯁꯤꯡ ꯌꯥꯎꯅ", "Average a month so far": "ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕꯒꯤ ꯊꯥ ꯑꯃꯒꯤ ꯑꯚꯦꯔꯦꯖ",
    "Refund when you file, on these figures": "ꯐꯥꯏꯜ ꯇꯧꯕ ꯃꯇꯝꯗ ꯔꯤꯐꯟꯗ, ꯃꯁꯤꯡꯁꯤꯡ ꯑꯁꯤꯒꯤ ꯃꯊꯛꯇ",
    "As you entered": "ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕꯒꯨꯝꯅ", "Less TDS so far": "ꯀꯛꯊꯣꯛꯄ: ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕꯒꯤ TDS", "Paid over": "ꯍꯦꯟꯅ ꯄꯤꯈꯔꯕ",
    "TDS so far minus the tax for the year": "ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕꯒꯤ TDSꯗꯒꯤ ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁ ꯀꯛꯊꯣꯛꯄ",
    "Tax for the year minus TDS so far": "ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁꯗꯒꯤ ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕꯒꯤ TDS ꯀꯛꯊꯣꯛꯄ",
    "Each month": "ꯊꯥ ꯈꯨꯗꯤꯡꯗ", "Average so far": "ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕꯒꯤ ꯑꯚꯦꯔꯦꯖ", "Each month from now": "ꯍꯧꯖꯤꯛꯗꯒꯤ ꯊꯥ ꯈꯨꯗꯤꯡꯗ",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "ꯄꯥꯎꯖꯦꯜ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ꯫ ꯃꯅꯅ ꯌꯦꯟꯈꯠꯄ ꯑꯗꯨ ꯄꯦ-ꯔꯣꯜꯒꯤ ꯃꯌꯥꯝꯒꯤ ꯃꯇꯧꯅꯤ; ꯅꯍꯥꯛꯀꯤ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯅ ꯑꯀꯣꯟꯕ TDS ꯃꯁꯥꯒꯤ ꯔꯦꯀꯣꯔꯗ, ꯂꯧꯈꯔꯕ ꯄ꯭ꯔꯨꯞ ꯑꯃꯁꯨꯡ ꯀꯔꯤ ꯕꯣꯅꯁ ꯂꯩꯔꯕꯗꯤ ꯃꯗꯨꯒꯤ ꯃꯊꯛꯇ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ꯫",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "ꯂꯦꯝꯂꯤꯕ ꯊꯥ, ꯊꯥ ꯑꯁꯤ ꯌꯥꯎꯅ: ꯖꯅꯋꯔꯤ 3, ꯐꯦꯕꯔꯨꯋꯔꯤ 2, ꯃꯥꯔꯆ 1; ꯑꯦꯞꯔꯤꯜꯗꯒꯤ ꯗꯤꯁꯦꯝꯕꯔ ꯐꯥꯎꯕ, ꯃꯥꯔꯆ ꯐꯥꯎꯕꯒꯤ ꯊꯥꯁꯤꯡ꯫ ꯅꯛꯅꯕ ꯔꯨꯄꯤꯌ ꯐꯥꯎꯕ ꯔꯧꯟꯗ ꯇꯧꯔꯤ; ꯂꯦꯝꯂꯤꯕ ꯑꯗꯨ ꯑꯀꯣꯟꯕ ꯊꯥꯅ ꯂꯧꯔꯤ꯫",
    "I worked out my TDS for the rest of the year.": "ꯆꯍꯤꯒꯤ ꯂꯦꯝꯂꯤꯕ ꯃꯇꯝꯒꯤ ꯑꯩꯒꯤ TDS ꯑꯩꯅ ꯍꯤꯁꯥꯕ ꯇꯧꯈꯔꯦ꯫",
    "Cut the tax before 31 March": "31 ꯃꯥꯔꯆꯀꯤ ꯃꯃꯡꯗ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯜꯂꯨ",
    "Check your declaration and proofs": "ꯅꯍꯥꯛꯀꯤ ꯗꯤꯛꯂꯦꯔꯦꯁꯟ ꯑꯃꯁꯨꯡ ꯄ꯭ꯔꯨꯞꯁꯤꯡ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1ꯗꯒꯤ ꯃꯥꯔꯆ ꯐꯥꯎꯕ"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "ꯇꯦꯛꯁ ꯆꯍꯤ $1ꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯑꯄꯨꯝꯕ, ꯁꯦꯁ ꯌꯥꯎꯅ"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "ꯆꯍꯤ ꯑꯃꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯈꯡꯗꯕꯔ? $1ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ$2ꯗ ꯍꯤꯁꯥꯕ ꯇꯧꯗꯨꯅ ꯃꯁꯤꯗ ꯍꯜꯂꯛꯄꯤꯌꯨ꯫"),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1ꯒꯤ ꯇꯦꯛꯁ ꯍꯧꯖꯤꯛ ꯄꯤꯅꯕ ꯂꯦꯝꯂꯤ꯫ ꯃꯁꯤ ꯍꯧꯖꯤꯛ ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯁꯦꯂꯥꯔꯤꯗꯒꯤ ꯀꯛꯄ ꯌꯥꯔꯣꯏ: ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕꯒꯤ ꯃꯃꯡꯗ ꯅꯍꯥꯛ ꯃꯁꯥꯅ ꯄꯤꯕꯤꯌꯨ꯫"),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "ꯅꯍꯥꯛꯅ ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁꯗꯒꯤ $1 ꯍꯦꯟꯅ ꯄꯤꯈꯔꯦ꯫ ꯃꯁꯤ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕ ꯃꯇꯝꯗ ꯔꯤꯐꯟꯗ ꯑꯣꯏꯅ ꯍꯜꯂꯛꯂꯤ꯫"),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "ꯍꯦꯟꯅ TDS ꯂꯩꯇꯦ: ꯅꯍꯥꯛꯅ <em>$1</em> ꯍꯦꯟꯅ ꯄꯤꯈꯔꯦ"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕꯒꯤ TDS ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁꯗꯒꯤ ꯍꯦꯟꯅꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯄꯦ-ꯔꯣꯜꯅ ꯃꯌꯥꯝꯅ $1 ꯍꯦꯟꯅ ꯀꯔꯤ ꯑꯃꯇ ꯀꯛꯇꯦ꯫ ꯍꯦꯟꯅ ꯀꯛꯈ꯭ꯔꯕ $2 ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕ ꯃꯇꯝꯗ ꯔꯤꯐꯟꯗ ꯑꯣꯏꯅ ꯍꯜꯂꯛꯂꯤ꯫ " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕꯒꯤ TDSꯅ ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁ ꯍꯧꯈꯔꯒ ꯃꯄꯨꯡ ꯐꯥꯎꯍꯜꯂꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯄꯦ-ꯔꯣꯜꯅ ꯃꯌꯥꯝꯅ $1 ꯀꯔꯤ ꯑꯃꯇ ꯀꯛꯇꯦ꯫ " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ $1 ꯀꯛꯀꯗꯕ TDS ꯂꯩꯇꯦ꯫"),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 ꯊꯥ ꯈꯨꯗꯤꯡꯗ <em>$1</em> ꯈꯔ TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "ꯃꯥꯔꯆꯇ <em>$1</em> ꯈꯔ TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "ꯂꯦꯝꯂꯤꯕ ꯇꯦꯛꯁ $1, $2ꯗ ꯃꯅꯅ ꯌꯦꯟꯈꯠꯂꯤ, ꯃꯥꯔꯆꯇ $3. " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "ꯂꯦꯝꯂꯤꯕ ꯇꯦꯛꯁ $1, $2ꯗ ꯃꯅꯅ ꯌꯦꯟꯈꯠꯂꯤ꯫ " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>ꯃꯃꯡꯗꯒꯤ ꯍꯦꯟꯅ:</b> ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯊꯥ ꯑꯃꯒꯤ ꯑꯚꯦꯔꯦꯖ $2ꯗꯒꯤ ꯊꯥ ꯈꯨꯗꯤꯡꯗ $1 ꯍꯦꯟꯅ ($4ꯗ $3)."),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>ꯃꯃꯡꯗꯒꯤ ꯍꯟꯊꯅ:</b> ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯊꯥ ꯑꯃꯒꯤ ꯑꯚꯦꯔꯦꯖ $2ꯗꯒꯤ ꯊꯥ ꯈꯨꯗꯤꯡꯗ $1 ꯍꯟꯊꯅ ($4ꯗ $3)."),
    (r"^The same as your average so far of " + A + r" a month\.$", "ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯊꯥ ꯑꯃꯒꯤ ꯑꯚꯦꯔꯦꯖ $1ꯒ ꯃꯅꯕ꯫"),
    (r"^" + _N + r" as you entered$", "$1, ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕꯒꯨꯝꯅ"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "ꯏꯟꯗꯤꯌꯥꯒꯤ ꯉꯁꯤꯒꯤ ꯇꯔꯤꯛ ($2)ꯗꯒꯤ $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, ꯅꯛꯅꯕ ꯔꯨꯄꯤꯌ ꯐꯥꯎꯕ ꯔꯧꯟꯗ ꯇꯧꯕ"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 ꯐꯥꯎꯕ ꯑꯩꯒꯤ TDS: ꯊꯥ ꯈꯨꯗꯤꯡꯗ $2 ꯈꯔ꯫"),
]
