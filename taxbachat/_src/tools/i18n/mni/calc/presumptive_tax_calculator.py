"""Manipuri page hi/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ (presumptive tax) ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    title=f"ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ: 44AD, 44ADA, 44AE, ꯃꯤꯇꯩꯂꯣꯟꯗ, {Y} | {C.SITE_NAME}",
    desc="ꯑꯄꯤꯛꯄ ꯕꯤꯖꯤꯅꯦꯁ, ꯄ꯭ꯔꯣꯐꯦꯁꯟ ꯅꯠꯇ꯭ꯔꯒ ꯒꯨꯗꯖ ꯒꯥꯗꯤꯁꯤꯡꯒꯤ ꯐꯡꯕ ꯁꯦꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: 44AD, 44ADA ꯅꯠꯇ꯭ꯔꯒ 44AEꯗ ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠ, ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯇꯁꯦꯡꯕ ꯄ꯭ꯔꯐꯤꯠꯒ ꯆꯡꯗꯝꯅꯕ꯫",
    blurb="44AD, 44ADA ꯅꯠꯇ꯭ꯔꯒ 44AEꯗ ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠ ꯑꯃꯁꯨꯡ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯇꯦꯛꯁ꯫",
    h1="ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ (presumptive tax) ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯑꯄꯤꯛꯄ ꯕꯤꯖꯤꯅꯦꯁ ꯇꯧꯕꯁꯤꯡ, ꯂꯤꯁꯠ ꯂꯩꯕ ꯄ꯭ꯔꯣꯐꯦꯁꯅꯜꯁꯤꯡ ꯑꯃꯁꯨꯡ ꯒꯨꯗꯖ ꯒꯥꯗꯤ 10 ꯐꯥꯎꯕ ꯂꯩꯕ ꯃꯄꯨꯁꯤꯡꯅ ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ ꯊꯝꯗꯅ ꯃꯈꯣꯏꯅ ꯐꯡꯕ ꯁꯦꯜꯒꯤ ꯂꯦꯞꯄ ꯁꯔꯨꯛ ꯑꯃꯗ ꯇꯦꯛꯁ ꯄꯤꯕ ꯌꯥꯏ꯫ ꯅꯍꯥꯛꯀꯤ ꯐꯡꯕ ꯁꯦꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ ꯑꯗꯨꯒ ꯑꯥꯏꯟꯅ ꯀꯌꯥ ꯄ꯭ꯔꯐꯤꯠ ꯂꯧꯔꯤꯕꯒꯦ, ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯀꯌꯥ ꯑꯣꯏꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯇꯁꯦꯡꯕ ꯄ꯭ꯔꯐꯤꯠ ꯍꯥꯏꯕꯅ ꯇꯦꯛꯁ ꯍꯟꯊꯕꯔ ꯌꯦꯡꯕꯤꯌꯨ꯫"
         ""
         "",
    small=f"ꯃꯤ ꯑꯃ (individual)ꯒꯤꯗꯃꯛ, ꯇꯦꯛꯁ ꯆꯍꯤ {Y}ꯒꯤ ꯐꯡꯕ ꯁꯦꯜꯒ ꯂꯣꯏꯅ꯫ ꯕꯤꯖꯤꯅꯦꯁꯒꯤ ꯃꯡꯕ ꯁꯦꯂꯥꯔꯤꯗꯒꯤ ꯀꯛꯊꯣꯛꯇꯦ꯫ " + SHORT,
    secs=[("ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ ꯀꯔꯝꯅ ꯆꯠꯂꯤꯕꯒꯦ", [
        "ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛꯇ ꯄ꯭ꯔꯐꯤꯠ ꯊꯤꯕ ꯃꯍꯨꯠꯇ ꯐꯡꯕ ꯁꯦꯜꯒꯤ ꯂꯦꯞꯄ ꯁꯔꯨꯛ ꯑꯃ ꯄ꯭ꯔꯐꯤꯠ ꯑꯣꯏꯅ ꯍꯥꯏ: ꯕꯤꯖꯤꯅꯦꯁꯇ 6% ꯅꯠꯇ꯭ꯔꯒ 8%, ꯄ꯭ꯔꯣꯐꯦꯁꯟꯗ 50%, ꯅꯠꯇ꯭ꯔꯒ ꯒꯨꯗꯖ ꯒꯥꯗꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯂꯦꯞꯄ ꯁꯦꯜ ꯑꯃ꯫ ꯈꯔꯆ ꯑꯃꯁꯨꯡ ꯗꯤꯞꯔꯦꯁꯤꯌꯦꯁꯟ (depreciation) ꯍꯧꯈꯔꯒ ꯂꯧꯔꯤ꯫"
        "",
        "ꯕꯤꯖꯤꯅꯦꯁ: ꯕ꯭ꯌꯥꯟꯛ, UPI ꯅꯠꯇ꯭ꯔꯒ ꯀꯥꯔꯗꯀꯤ ꯃꯍꯨꯠꯇ ꯂꯛꯄ ꯁꯦꯜꯒꯤ 6% ꯑꯃꯁꯨꯡ ꯂꯦꯝꯂꯤꯕ (ꯀ꯭ꯌꯥꯁ)ꯒꯤ 8%. ꯉꯝꯈꯩ ₹2 ꯀ꯭ꯔꯣꯔ, ꯅꯠꯇ꯭ꯔꯒ ꯀ꯭ꯌꯥꯁ 5% ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯕꯗꯤ ₹3 ꯀ꯭ꯔꯣꯔ꯫",
        "ꯄ꯭ꯔꯣꯐꯦꯁꯟ (ꯗꯣꯛꯇꯔ, ꯂꯋꯌꯔ, ꯏꯟꯖꯤꯅꯤꯌꯔ, ꯑꯥꯔꯀꯤꯇꯦꯛꯠ, ꯑꯀꯥꯎꯟꯇꯦꯟꯠ ꯑꯃꯁꯨꯡ ꯑꯗꯨꯒꯨꯝꯕꯁꯤꯡ): ꯐꯡꯕ ꯁꯦꯜꯒꯤ 50%. ꯉꯝꯈꯩ ₹50 ꯂꯥꯈ, ꯅꯠꯇ꯭ꯔꯒ ꯀ꯭ꯌꯥꯁ 5% ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯕꯗꯤ ₹75 ꯂꯥꯈ꯫",
        "ꯒꯨꯗꯖ ꯒꯥꯗꯤ: 12,000 ꯛꯒꯗꯒꯤ ꯔꯡꯕ ꯒꯥꯗꯤꯒꯤꯗꯃꯛ ꯇꯣꯟ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯊꯥ ꯈꯨꯗꯤꯡꯗ ₹1,000, ꯑꯇꯣꯞꯄ ꯒꯥꯗꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯊꯥ ꯈꯨꯗꯤꯡꯗ ₹7,500. ꯆꯍꯤꯒꯤ ꯀꯔꯤ ꯃꯇꯝꯗꯁꯨ 10ꯗꯒꯤ ꯍꯦꯟꯕ ꯂꯩꯔꯣꯏꯗꯕꯅꯤ꯫",
        "ꯄ꯭ꯔꯐꯤꯠ ꯑꯁꯤ ꯅꯍꯥꯛꯀꯤ ꯁꯦꯂꯥꯔꯤ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯗ ꯍꯥꯞꯆꯤꯟꯗꯨꯅ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫ Income-tax Act, 2025ꯗ ꯁ꯭ꯀꯤꯝ ꯑꯍꯨꯝ ꯑꯁꯤ ꯍꯧꯖꯤꯛ ꯁꯦꯛꯁꯟ 58ꯗ ꯂꯩ꯫"]),
          ("ꯈꯡꯖꯤꯟꯕꯤꯌꯨ", [
        "ꯕꯤꯖꯤꯅꯦꯁ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯔꯣꯐꯦꯁꯟꯗ ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ ꯂꯩꯕꯁꯤꯡꯅ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯄꯨꯝꯅꯃꯛ 15 ꯃꯥꯔꯆ 2027 ꯐꯥꯎꯕ ꯑꯃꯨꯛ ꯑꯃꯗ ꯄꯤꯕ ꯌꯥꯏ; ꯒꯨꯗꯖ ꯒꯥꯗꯤ ꯂꯩꯕꯁꯤꯡꯅ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯃꯔꯤꯗ ꯄꯤꯔꯤ꯫",
        "ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠꯗꯒꯤ ꯍꯟꯊꯅ ꯍꯥꯔꯕꯗꯤ ꯑꯃꯁꯨꯡ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ, ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ (tax audit) ꯃꯊꯧ ꯇꯥꯏ (ꯁꯦꯛꯁꯟ 58(3)).",
        "ꯕꯤꯖꯤꯅꯦꯁ ꯏꯟꯀꯝ ꯂꯩꯔꯕꯗꯤ ꯃꯇꯝꯗ ꯐꯥꯏꯜ ꯇꯧꯕ ꯔꯤꯇꯔꯟꯗ ꯑꯔꯤꯕ ꯈꯟꯗ꯭ꯔꯕꯗꯤ ꯅꯍꯥꯛ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯂꯩꯔꯤ; ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯑꯃꯨꯛ ꯑꯃ ꯈꯛ ꯍꯜꯂꯛꯄ ꯌꯥꯏ꯫",
        "ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯁꯤꯡꯅ ꯕꯤꯖꯤꯅꯦꯁ ꯑꯃꯁꯨꯡ ꯄ꯭ꯔꯣꯐꯦꯁꯟꯒꯤ ꯁ꯭ꯀꯤꯝ ꯂꯧꯕ ꯌꯥꯗꯦ; LLP ꯑꯃꯁꯨꯡ ꯀꯝꯄꯅꯤꯁꯤꯡꯅꯁꯨ ꯌꯥꯗꯦ꯫"])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "ꯈꯟꯕ ꯄ꯭ꯔꯐꯤꯠ", "your actual profit": "ꯅꯍꯥꯛꯀꯤ ꯇꯁꯦꯡꯕ ꯄ꯭ꯔꯐꯤꯠ",
    "not change your tax": "ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯍꯣꯡꯂꯣꯏ", "5% or less": "5% ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯅ", "more than 5%": "5%ꯗꯒꯤ ꯍꯦꯟꯅ",
    "business": "ꯕꯤꯖꯤꯅꯦꯁ", "profession": "ꯄ꯭ꯔꯣꯐꯦꯁꯟ", "goods vehicles": "ꯒꯨꯗꯖ ꯒꯥꯗꯤ", ", salary": ", ꯁꯦꯂꯥꯔꯤ", ", other income": ", ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ",
}

E = {
    # shared by the three pages
    "Tax with cess": "ꯁꯦꯁ ꯌꯥꯎꯕ ꯇꯦꯛꯁ", "new regime": "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ", "old regime": "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ",
    "Step": "ꯈꯣꯡꯊꯝ", "How": "ꯀꯔꯝꯅ", "Share": "ꯁꯔꯨꯛ", "All of it": "ꯄꯨꯝꯅꯃꯛ", "Advance tax": "ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "ꯅꯍꯥꯛꯀꯤ ꯊꯕꯛ", "What you do": "ꯅꯍꯥꯛꯅ ꯀꯔꯤ ꯇꯧꯔꯤꯕꯒꯦ",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "ꯄ꯭ꯔꯣꯐꯦꯁꯟ: ꯗꯣꯛꯇꯔ, ꯂꯋꯌꯔ, ꯏꯟꯖꯤꯅꯤꯌꯔ, ꯑꯥꯔꯀꯤꯇꯦꯛꯠ, ꯑꯀꯥꯎꯟꯇꯦꯟꯠ, ꯇꯦꯛꯅꯤꯀꯜ ꯀꯟꯁꯜꯇꯦꯟꯠ, ꯏꯟꯇꯤꯔꯤꯌꯔ ꯗꯦꯀꯣꯔꯦꯇꯔ, IT ꯄ꯭ꯔꯣꯐꯦꯁꯅꯜ, ꯐꯤꯜꯝ ꯑꯥꯔꯇꯤꯁꯠ, ꯀꯝꯄꯅꯤ ꯁꯦꯛꯔꯦꯇꯔꯤ",
    "Business": "ꯕꯤꯖꯤꯅꯦꯁ", "Profession": "ꯄ꯭ꯔꯣꯐꯦꯁꯟ", "Vehicles": "ꯒꯨꯗꯖ ꯒꯥꯗꯤ",
    "Receipts for tax year 2026-27": "ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27ꯒꯤ ꯐꯡꯕ ꯁꯦꯜ",
    "Received by bank, UPI or card": "ꯕ꯭ꯌꯥꯟꯛ, UPI ꯅꯠꯇ꯭ꯔꯒ ꯀꯥꯔꯗꯀꯤ ꯃꯍꯨꯠꯇ ꯐꯡꯕ",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "ꯕ꯭ꯌꯥꯟꯛ ꯇ꯭ꯔꯥꯟꯁꯐꯔ, UPI, ꯀꯥꯔꯗ ꯑꯃꯁꯨꯡ ꯑꯀꯥꯎꯟꯠ-ꯄꯦꯌꯤ ꯆꯦꯛ, ꯆꯍꯤ ꯑꯁꯤꯗ ꯅꯠꯇ꯭ꯔꯒ ꯔꯤꯇꯔꯟꯒꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯐꯡꯕ",
    "Received in cash": "ꯀ꯭ꯌꯥꯁꯇ ꯐꯡꯕ",
    "Cash, and cheques or drafts that aren’t account payee": "ꯀ꯭ꯌꯥꯁ, ꯑꯃꯁꯨꯡ ꯑꯀꯥꯎꯟꯠ ꯄꯦꯌꯤ ꯅꯠꯇꯕ ꯆꯦꯛ ꯅꯠꯇ꯭ꯔꯒ ꯗ꯭ꯔꯥꯐꯠꯁꯤꯡ",
    "Your goods vehicles": "ꯅꯍꯥꯛꯀꯤ ꯒꯨꯗꯖ ꯒꯥꯗꯤꯁꯤꯡ",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ꯅꯍꯥꯛꯅ ꯂꯩꯕ, ꯚꯥꯔꯥꯗ ꯄꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯂꯤꯖꯇ ꯄꯤꯕ ꯇ꯭ꯔꯛ, ꯇꯦꯝꯄꯣ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯒꯨꯗꯖ ꯒꯥꯗꯤꯁꯤꯡ꯫ ꯇꯦꯛꯁꯤ ꯅꯠꯇ꯭ꯔꯒ ꯕꯁ ꯅꯠꯇꯦ꯫",
    "Vehicle": "ꯒꯥꯗꯤ", "Type": "ꯃꯈꯜ", "Weight": "ꯑꯔꯨꯛ", "Profit taken": "ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠ",
    "Gross vehicle weight on the registration certificate": "ꯔꯦꯒꯤꯁꯇ꯭ꯔꯦꯁꯟ ꯁꯦꯔꯇꯤꯐꯤꯀꯦꯠ (RC)ꯗ ꯏꯕ ꯒꯥꯗꯤꯒꯤ ꯑꯄꯨꯟꯕ ꯑꯔꯨꯛ",
    "Over 12,000 kg": "12,000 ꯛꯒꯗꯒꯤ ꯍꯦꯟꯅ", "12,000 kg or less": "12,000 ꯛꯒ ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯅ",
    "Gross vehicle weight in tonnes": "ꯒꯥꯗꯤꯒꯤ ꯑꯄꯨꯟꯕ ꯑꯔꯨꯛ, ꯇꯣꯟꯗ",
    "Heavy vehicles only, for example 16.2": "ꯔꯡꯕ ꯒꯥꯗꯤꯁꯤꯡꯒꯤꯗꯃꯛ ꯈꯛ, ꯈꯨꯗꯝ ꯑꯣꯏꯅ 16.2",
    "Months you owned it in 2026-27": "2026-27ꯗ ꯊꯥ ꯀꯌꯥ ꯅꯍꯥꯛꯀꯤ ꯑꯣꯏꯈꯤꯕꯒꯦ",
    "A part of a month counts as a whole month": "ꯊꯥ ꯑꯃꯒꯤ ꯁꯔꯨꯛ ꯈꯔ ꯑꯣꯏꯔꯕꯁꯨ ꯊꯥ ꯑꯄꯨꯝꯕ ꯑꯣꯏꯅ ꯂꯧꯔꯤ",
    "Add a vehicle": "ꯒꯥꯗꯤ ꯑꯃ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ",
    "Your actual profit": "ꯅꯍꯥꯛꯀꯤ ꯇꯁꯦꯡꯕ ꯄ꯭ꯔꯐꯤꯠ",
    "Profit from your books, if you keep them": "ꯅꯍꯥꯛꯀꯤ ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛꯀꯤ ꯄ꯭ꯔꯐꯤꯠ, ꯊꯝꯂꯕꯗꯤ",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "ꯐꯡꯕ ꯁꯦꯜꯗꯒꯤ ꯇꯁꯦꯡꯕ ꯕꯤꯖꯤꯅꯦꯁ ꯈꯔꯆ ꯀꯛꯊꯣꯛꯄ꯫ ꯃꯡꯕ ꯑꯗꯨ ꯃꯥꯏꯅꯁ ꯃꯁꯤꯡ ꯑꯣꯏꯅ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯈꯡꯗ꯭ꯔꯕꯗꯤ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ",
    "Your other income, deductions and tax paid": "ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ, ꯗꯤꯗꯦꯛꯁꯟ ꯑꯃꯁꯨꯡ ꯄꯤꯈꯔꯕ ꯇꯦꯛꯁ",
    "Salary for the year": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯁꯦꯂꯥꯔꯤ",
    "Gross salary, before the standard deduction": "ꯑꯄꯨꯟꯕ ꯁꯦꯂꯥꯔꯤ, ꯁ꯭ꯇꯦꯟꯗꯔꯗ ꯗꯤꯗꯦꯛꯁꯟꯒꯤ ꯃꯃꯡꯗ",
    "Interest, rent after its 30% deduction, and the rest": "ꯏꯟꯇꯔꯦꯁꯠ, 30% ꯗꯤꯗꯦꯛꯁꯟꯒꯤ ꯃꯇꯨꯡꯗꯒꯤ ꯚꯥꯔꯥ, ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ",
    "Deductions, old regime only": "ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯈꯛ",
    "80C, 80D and the rest": "80C, 80D ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ (ꯍꯧꯖꯤꯛ ꯁꯦꯛꯁꯟ 123ꯗꯒꯤ 154 ꯐꯥꯎꯕ)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "ꯍꯧꯈꯔꯒ ꯄꯤꯈꯔꯕ TDS ꯑꯃꯁꯨꯡ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ",
    "From your AIS or Form 26AS": "ꯅꯍꯥꯛꯀꯤ AIS ꯅꯠꯇ꯭ꯔꯒ Form 26ASꯗꯒꯤ",
    "Do you need a tax audit?": "ꯅꯍꯥꯛꯇ ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ (tax audit) ꯃꯊꯧ ꯇꯥꯕꯔ?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "ꯒꯨꯗꯖ ꯒꯥꯗꯤ ꯈꯨꯗꯤꯡꯃꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯃꯒꯤ ꯃꯈꯜ, ꯃꯒꯤ ꯑꯔꯨꯛ ꯑꯃꯁꯨꯡ 2026-27ꯗ ꯊꯥ ꯀꯌꯥ ꯅꯍꯥꯛꯀꯤ ꯑꯣꯏꯈꯤꯕꯒꯦ꯫",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27ꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯔꯅꯣꯚꯔ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯕ꯭ꯌꯥꯟꯛ, UPI ꯅꯠꯇ꯭ꯔꯒ ꯀꯥꯔꯗꯀꯤ ꯃꯍꯨꯠꯇ ꯀꯌꯥ ꯂꯛꯈꯤꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯀ꯭ꯌꯥꯁꯇ ꯀꯌꯥ꯫",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27ꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯐꯤ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯕ꯭ꯌꯥꯟꯛ, UPI ꯅꯠꯇ꯭ꯔꯒ ꯀꯥꯔꯗꯀꯤ ꯃꯍꯨꯠꯇ ꯀꯌꯥ ꯂꯛꯈꯤꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯀ꯭ꯌꯥꯁꯇ ꯀꯌꯥ꯫",
    "Limit for presumptive tax": "ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ: ꯉꯝꯈꯩ", "Presumptive profit": "ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠ", "No turnover limit for goods vehicles": "ꯒꯨꯗꯖ ꯒꯥꯗꯤꯁꯤꯡꯒꯤꯗꯃꯛ ꯇꯔꯅꯣꯚꯔꯀꯤ ꯉꯝꯈꯩ ꯂꯩꯇꯦ",
    "Up to 12 tonnes": "ꯇꯣꯟ 12 ꯐꯥꯎꯕ", "Up to 10 vehicles at any time.": "ꯀꯔꯤ ꯃꯇꯝꯗꯁꯨ ꯒꯥꯗꯤ 10 ꯐꯥꯎꯕ꯫",
    "Not a heavy vehicle.": "ꯔꯡꯕ ꯒꯥꯗꯤ ꯅꯠꯇꯦ꯫",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "ꯑꯄꯨꯟꯕ ꯑꯔꯨꯛ ꯇꯣꯟ 12 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯕ ꯒꯥꯗꯤ ꯊꯥ ꯑꯃꯗ ₹7,500ꯗ ꯂꯧꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯗꯨ ꯁꯤꯖꯤꯟꯅꯔꯦ꯫",
    "A year has 12 months, so months above 12 are left out.": "ꯆꯍꯤ ꯑꯃꯗ ꯊꯥ 12 ꯂꯩ, ꯃꯔꯝ ꯑꯗꯨꯅ 12ꯗꯒꯤ ꯍꯦꯟꯕ ꯊꯥꯁꯤꯡ ꯂꯧꯍꯟꯗꯦ꯫",
    "Turnover": "ꯇꯔꯅꯣꯚꯔ", "Gross receipts": "ꯑꯄꯨꯟꯕ ꯐꯡꯕ ꯁꯦꯜ",
    "6% of what came in by bank, UPI or card": "ꯕ꯭ꯌꯥꯟꯛ, UPI ꯅꯠꯇ꯭ꯔꯒ ꯀꯥꯔꯗꯀꯤ ꯃꯍꯨꯠꯇ ꯂꯛꯄ ꯁꯦꯜꯒꯤ 6%",
    "8% of what came in cash": "ꯀ꯭ꯌꯥꯁꯇ ꯂꯛꯄ ꯁꯦꯜꯒꯤ 8%", "The two added together": "ꯑꯅꯤ ꯑꯁꯤ ꯄꯨꯟꯁꯤꯟꯕ",
    "Presumptive tax isn’t open to you": "ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ (presumptive tax) ꯅꯍꯥꯛꯀꯤꯗꯃꯛ ꯐꯡꯗꯦ",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "ꯕꯤꯖꯤꯅꯦꯁ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯔꯣꯐꯦꯁꯟꯒꯤ ꯁ꯭ꯀꯤꯝꯁꯤꯡ ꯔꯦꯁꯤꯗꯦꯟꯠꯁꯤꯡꯒꯤꯗꯃꯛ ꯈꯛ; ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠꯁꯤꯡꯅ ꯂꯥꯏꯔꯤꯛꯀꯤ ꯇꯁꯦꯡꯕ ꯄ꯭ꯔꯐꯤꯠꯇ ꯇꯦꯛꯁ ꯄꯤꯔꯤ꯫",
    "Keep books instead.": "ꯃꯁꯤꯒꯤ ꯃꯍꯨꯠꯇ ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ ꯊꯝꯕꯤꯌꯨ꯫",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "ꯅꯍꯥꯛꯀꯤ ꯄ꯭ꯔꯐꯤꯠ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯑꯀꯥꯎꯟꯠꯁꯤꯡꯅ ꯎꯠꯄ ꯑꯗꯨ ꯑꯣꯏꯔꯦ꯫ ꯅꯍꯥꯛꯇ ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ (tax audit) ꯃꯊꯧ ꯇꯥꯕꯔ CA ꯑꯃꯗ ꯍꯡꯕꯤꯌꯨ꯫",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "ꯅꯍꯥꯛꯀꯤ ꯄ꯭ꯔꯐꯤꯠ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯑꯀꯥꯎꯟꯠꯁꯤꯡꯅ ꯎꯠꯄ ꯑꯗꯨ ꯑꯣꯏꯔꯦ꯫ ꯇꯔꯅꯣꯚꯔ ₹1 ꯀ꯭ꯔꯣꯔꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ (tax audit) ꯃꯊꯧ ꯇꯥꯏ, ꯅꯠꯇ꯭ꯔꯒ ꯀ꯭ꯌꯥꯁꯀꯤ ꯐꯡꯕ ꯑꯃꯁꯨꯡ ꯄꯤꯕ ꯑꯅꯤꯃꯛ 5% ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯕꯗꯤ ₹10 ꯀ꯭ꯔꯣꯔꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ: ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ ꯆꯦꯀꯔꯗ ꯌꯦꯡꯕꯤꯌꯨ꯫"
        "",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "ꯅꯍꯥꯛꯀꯤ ꯄ꯭ꯔꯐꯤꯠ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯑꯀꯥꯎꯟꯠꯁꯤꯡꯅ ꯎꯠꯄ ꯑꯗꯨ ꯑꯣꯏꯔꯦ, ꯑꯗꯨꯒ ꯐꯡꯕ ꯁꯦꯜ ₹50 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ (tax audit) ꯃꯊꯧ ꯇꯥꯏ꯫",
    "Enter your actual profit to see the tax on it.": "ꯃꯒꯤ ꯇꯦꯛꯁ ꯌꯦꯡꯅꯕ ꯅꯍꯥꯛꯀꯤ ꯇꯁꯦꯡꯕ ꯄ꯭ꯔꯐꯤꯠ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "TDS and advance tax paid": "ꯄꯤꯈꯔꯕ TDS ꯑꯃꯁꯨꯡ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ", "Advance tax still to pay": "ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯄꯤꯅꯕ ꯂꯦꯝꯂꯤꯕ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ",
    "Tax still to pay, no advance tax needed": "ꯄꯤꯅꯕ ꯂꯦꯝꯂꯤꯕ ꯇꯦꯛꯁ, ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯃꯊꯧ ꯇꯥꯗꯦ",
    "Less TDS and advance tax paid": "ꯀꯛꯊꯣꯛꯄ: ꯄꯤꯈꯔꯕ TDS ꯑꯃꯁꯨꯡ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ",
    "Advance tax to pay": "ꯄꯤꯅꯕ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ", "Left to pay with your return": "ꯔꯤꯇꯔꯟꯒ ꯂꯣꯏꯅ ꯄꯤꯅꯕ ꯂꯦꯝꯂꯤꯕ",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁꯇ ꯃꯁꯤ 15 ꯃꯥꯔꯆ 2027 ꯐꯥꯎꯕ ꯄꯤꯒꯗꯕꯅꯤ; ꯍꯟꯊꯕ ꯂꯩꯔꯕꯗꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯀꯛꯄ ꯌꯥꯏ",
    "All by 15 March 2027 on presumptive tax": "ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁꯇ ꯄꯨꯝꯅꯃꯛ 15 ꯃꯥꯔꯆ 2027 ꯐꯥꯎꯕ",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 ꯖꯨꯟ, ꯁꯦꯞꯇꯦꯝꯕꯔ, ꯗꯤꯁꯦꯝꯕꯔ ꯑꯃꯁꯨꯡ ꯃꯥꯔꯆ ꯐꯥꯎꯕ 15%, 45%, 75% ꯑꯃꯁꯨꯡ 100%",
    "Under ₹10,000, so no advance tax": "₹10,000ꯒꯤ ꯃꯈ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯂꯩꯇꯦ",
    "TDS is more than the tax": "TDS ꯇꯦꯛꯁꯗꯒꯤ ꯍꯦꯟꯅꯦ",
    "The old regime costs less.": "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯇꯦꯛꯁ ꯍꯟꯊꯔꯤ꯫",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "ꯕꯤꯖꯤꯅꯦꯁ ꯏꯟꯀꯝ ꯂꯩꯔꯕꯗꯤ ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯐꯥꯏꯜ ꯇꯧꯕ ꯔꯤꯇꯔꯟꯗ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ ꯈꯟꯗ꯭ꯔꯕꯗꯤ ꯅꯍꯥꯛ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯂꯩꯔꯤ (ꯑꯔꯤꯕ ꯅꯤꯌꯝꯁꯤꯡꯗ Form 10-IEA; ꯍꯧꯖꯤꯛ ꯈꯟꯕ ꯑꯗꯨ ꯔꯤꯇꯔꯟꯃꯛꯇ ꯇꯧꯔꯤ), ꯑꯗꯨꯒ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯅꯍꯥꯛꯅ ꯑꯃꯨꯛ ꯑꯃ ꯈꯛ ꯍꯜꯂꯛꯄ ꯌꯥꯏ꯫"
        "",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "ꯊꯦꯡꯅ ꯄꯤꯈꯤꯕ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁꯇ 1% ꯏꯟꯇꯔꯦꯁꯠ ꯀꯛꯂꯤ; 31 ꯃꯥꯔꯆꯀꯤ ꯃꯇꯨꯡꯗ ꯅꯍꯥꯛꯅ ꯄꯤꯐꯥꯎꯕ ꯊꯥ ꯈꯨꯗꯤꯡꯗ 1% ꯆꯠꯂꯤ꯫",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "ꯒꯥꯗꯤ $1"),
    (r"^Vehicle (\d+), heavy$", "ꯒꯥꯗꯤ $1, ꯔꯡꯕ"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "ꯒꯥꯗꯤ $1, ꯔꯡꯕ, ꯇꯣꯟ $2"),
    (r"^Vehicle (\d+), not heavy$", "ꯒꯥꯗꯤ $1, ꯔꯡꯕ ꯅꯠꯇꯦ"),
    (r"^([\d.]+) tonnes$", "ꯇꯣꯟ $1"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × ꯇꯣꯟ $1 × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "ꯒꯥꯗꯤ $1 ꯑꯗꯨ $2ꯗ ꯊꯥ ꯀꯌꯥ ꯅꯍꯥꯛꯀꯤ ꯑꯣꯏꯈꯤꯕꯒꯦ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫"),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "ꯒꯥꯗꯤ $1ꯒꯤ ꯒꯥꯗꯤꯒꯤ ꯑꯄꯨꯟꯕ ꯑꯔꯨꯛ ꯇꯣꯟꯗ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫"),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "ꯁ꯭ꯀꯤꯝ ꯑꯁꯤ ꯆꯍꯤꯒꯤ ꯃꯇꯝ ꯄꯨꯝꯅꯃꯛꯇ ꯒꯥꯗꯤ 10 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯅ ꯂꯩꯕꯁꯤꯡꯒꯤꯗꯃꯛ ꯈꯛ ꯑꯣꯏꯔꯦ꯫ ꯒꯥꯗꯤ $1 ꯑꯁꯤꯁꯤꯡ ꯃꯇꯝ ꯑꯃꯇꯗ 10ꯗꯒꯤ ꯍꯦꯟꯅ ꯄꯨꯟꯅ ꯂꯩꯈꯤꯗꯔꯕꯗꯤ ꯆꯨꯝꯃꯦ꯫"),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "ꯅꯍꯥꯛꯅ ꯒꯨꯗꯖ ꯒꯥꯗꯤ $1 ꯏꯈꯔꯦ꯫ ꯁ꯭ꯀꯤꯝ ꯑꯁꯤ ꯆꯍꯤꯒꯤ ꯀꯔꯤ ꯃꯇꯝꯗꯁꯨ ꯒꯥꯗꯤ 10 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯅ ꯂꯩꯕꯁꯤꯡꯒꯤꯗꯃꯛ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ 10ꯗꯒꯤ ꯍꯦꯟꯅ ꯄꯨꯟꯅ ꯂꯩꯈꯤꯔꯕꯗꯤ ꯃꯁꯤ ꯐꯡꯗꯦ꯫"),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "ꯃꯁꯤꯗ ꯀ꯭ꯌꯥꯁ $1 ꯑꯣꯏꯔꯦ, $2, ꯃꯔꯝ ꯑꯗꯨꯅ ꯉꯝꯈꯩ $3 ꯑꯣꯏꯔꯦ"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1ꯒꯤ 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "ꯅꯍꯥꯛꯀꯤ ꯇꯔꯅꯣꯚꯔ $1 ꯑꯣꯏꯔꯦ, ꯃꯁꯤ $2ꯒꯤ ꯉꯝꯈꯩꯗꯒꯤ ꯍꯦꯟꯅꯦ꯫"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "ꯅꯍꯥꯛꯀꯤ ꯇꯔꯅꯣꯚꯔ $1 ꯑꯣꯏꯔꯦ, ꯃꯁꯤ $2ꯒꯤ ꯉꯝꯈꯩꯗꯒꯤ ꯍꯦꯟꯅꯦ; ꯀ꯭ꯌꯥꯁꯇ 5%ꯗꯒꯤ ꯍꯦꯟꯅ ꯂꯛꯄꯒꯤ ꯃꯔꯝꯅ ꯉꯝꯈꯩ ꯑꯁꯤ ꯆꯠꯂꯤ꯫"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "ꯅꯍꯥꯛꯀꯤ ꯐꯡꯕ ꯁꯦꯜ $1 ꯑꯣꯏꯔꯦ, ꯃꯁꯤ $2ꯒꯤ ꯉꯝꯈꯩꯗꯒꯤ ꯍꯦꯟꯅꯦ꯫"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "ꯅꯍꯥꯛꯀꯤ ꯐꯡꯕ ꯁꯦꯜ $1 ꯑꯣꯏꯔꯦ, ꯃꯁꯤ $2ꯒꯤ ꯉꯝꯈꯩꯗꯒꯤ ꯍꯦꯟꯅꯦ; ꯀ꯭ꯌꯥꯁꯇ 5%ꯗꯒꯤ ꯍꯦꯟꯅ ꯂꯛꯄꯒꯤ ꯃꯔꯝꯅ ꯉꯝꯈꯩ ꯑꯁꯤ ꯆꯠꯂꯤ꯫"),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1ꯒꯤꯗꯃꯛ ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ (presumptive tax) ꯑꯩꯒꯤꯗꯃꯛ ꯐꯡꯗꯦ꯫"),
    (r"^Your tax: <em>" + A + r"</em>$", "ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2ꯗ, $3 ꯔꯦꯖꯤꯝꯗ, ꯃꯁꯤ $5 ꯔꯦꯖꯤꯝꯗꯒꯤ $4 ꯍꯟꯊꯔꯤ꯫"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2ꯗ, ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯃꯅꯕ꯫"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2ꯗ꯫ ꯔꯦꯖꯤꯝ ꯑꯃꯇꯗ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫"),
    (r"^Tax, (new|old) regime$", "ꯇꯦꯛꯁ, $1 ꯔꯦꯖꯤꯝ"),
    (r"^Tax in the (new|old) regime$", "$1 ꯔꯦꯖꯤꯝꯗ ꯇꯦꯛꯁ"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "ꯅꯍꯥꯛꯀꯤ $1ꯒꯤ ꯄ꯭ꯔꯐꯤꯠ$2$3, ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ"),
    (r"^Your books show less: " + A + r"\.$", "ꯅꯍꯥꯛꯀꯤ ꯑꯀꯥꯎꯟꯠꯁꯤꯡꯅ ꯍꯟꯊꯅ ꯎꯠꯂꯤ: $1."),
    (r"^cut your tax by " + A + r"$", "ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ $1 ꯍꯟꯊꯍꯉꯅꯤ"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "ꯅꯍꯥꯛꯀꯤ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ $1 ꯑꯣꯏꯔꯦ, ꯃꯁꯤ $2ꯒꯤ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟꯗꯒꯤ ꯍꯦꯟꯅꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯅꯍꯥꯛꯅ ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ ꯊꯝꯒꯗꯕꯅꯤ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ ꯑꯣꯗꯤꯠ (tax audit) ꯇꯧꯒꯗꯕꯅꯤ (ꯁꯦꯛꯁꯟ 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "ꯅꯍꯥꯛꯅ ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ ꯊꯝꯒꯗꯕꯅꯤ; ꯑꯣꯗꯤꯠ ꯃꯊꯧ ꯇꯥꯗꯦ, ꯃꯔꯝꯗꯤ ꯅꯍꯥꯛꯀꯤ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ $1ꯒꯤ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯁꯦꯝꯁꯟꯒꯤ ꯃꯅꯨꯡꯗ ꯂꯩ"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1ꯒꯤ ꯃꯍꯨꯠꯇ ꯃꯁꯤ ꯍꯥꯕ ꯍꯥꯏꯕꯅ $2, ꯑꯗꯨꯕꯨ $3. ꯅꯍꯥꯛꯅ ꯃꯃꯡꯀꯤ ꯆꯍꯤ ꯃꯉꯒꯤ ꯃꯅꯨꯡꯗ ꯆꯍꯤ ꯑꯃꯗ ꯁ꯭ꯀꯤꯝ ꯑꯁꯤ ꯂꯧꯈꯤꯔꯕꯗꯤ, ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯀꯗꯕ ꯆꯍꯤ ꯃꯉꯗꯁꯨ ꯃꯁꯤ ꯂꯧꯕ ꯌꯥꯔꯣꯔꯦ꯫"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1ꯒꯤ ꯃꯍꯨꯠꯇ ꯃꯁꯤ ꯍꯥꯕ ꯍꯥꯏꯕꯅ $2, ꯑꯗꯨꯕꯨ $3."),
    (r"^Your books show more: " + A + r"\.$", "ꯅꯍꯥꯛꯀꯤ ꯑꯀꯥꯎꯟꯠꯁꯤꯡꯅ ꯍꯦꯟꯅ ꯎꯠꯂꯤ: $1."),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "ꯅꯍꯥꯛꯅ ꯇꯁꯦꯡꯅ ꯀꯌꯥ ꯀꯥꯝꯂꯕꯁꯨ ꯁ꯭ꯀꯤꯝꯅ $1 ꯅꯍꯥꯛꯀꯤ ꯄ꯭ꯔꯐꯤꯠ ꯑꯣꯏꯅ ꯂꯧꯔꯤ; ꯄꯝꯂꯕꯗꯤ ꯍꯦꯟꯅ ꯍꯥꯕ ꯌꯥꯏ꯫"),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 ꯐꯥꯎꯕ: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 ꯐꯥꯎꯕ"),
    (r"^(\d+%) in all$", "ꯑꯄꯨꯟꯕ $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 ꯐꯥꯎꯕ"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "ꯊꯦꯡꯅ: ꯑꯀꯣꯟꯕ ꯇꯔꯤꯛ ꯂꯣꯏꯔꯦ, ꯑꯗꯨꯒ ꯊꯦꯡꯅ ꯔꯤꯇꯔꯟ $1 ꯐꯥꯎꯕ ꯐꯥꯏꯜ ꯇꯧꯕ ꯌꯥꯏ, ₹1,000ꯒꯤ ꯐꯤꯒ ꯂꯣꯏꯅ, ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝ ₹5 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ ₹5,000ꯒ ꯂꯣꯏꯅ"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕꯗꯤ $1 ꯍꯥꯔꯕꯗꯤ ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ ꯅꯠꯇ꯭ꯔꯒ ꯑꯣꯗꯤꯠ ꯃꯊꯧ ꯇꯥꯗꯦ꯫ $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ ꯅꯠꯇ꯭ꯔꯒ ꯑꯣꯗꯤꯠ ꯃꯊꯧ ꯇꯥꯗꯦ꯫ $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "ꯅꯍꯥꯛꯀꯤ ꯑꯄꯨꯟꯕ ꯏꯟꯀꯝ $1 ꯐꯥꯎꯕ ꯑꯣꯏꯔꯕꯗꯤ, ꯁꯣꯔꯠ-ꯇꯔꯝ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ ꯂꯩꯇꯕꯗꯤ, ꯌꯨꯝ ꯄ꯭ꯔꯣꯄꯔꯇꯤꯁꯤꯡ ꯑꯅꯤꯗꯒꯤ ꯍꯦꯟꯅ ꯂꯩꯇꯕꯗꯤ ꯑꯃꯁꯨꯡ ꯂꯧꯕꯨꯛꯀꯤ ꯏꯟꯀꯝ $2ꯗꯒꯤ ꯍꯦꯟꯅ ꯂꯩꯇꯕꯗꯤ, "
     "ITR-4 (ꯁꯨꯒꯝ) ꯐꯥꯏꯜ ꯇꯧꯕꯤꯌꯨ (ꯑꯇꯣꯞꯄ ꯃꯊꯧ ꯇꯥꯕꯁꯤꯡ $3ITR ꯐꯣꯝ ꯊꯤꯕ$4ꯅ ꯌꯦꯡꯁꯤꯟꯂꯤ); ꯅꯠꯔꯒ ITR-3, $5."),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯕ ꯇꯔꯅꯣꯚꯔ: ꯅꯍꯥꯛꯇ GST ꯔꯦꯒꯤꯁꯇ꯭ꯔꯦꯁꯟ ꯃꯊꯧ ꯇꯥꯕꯔ $1GST ꯔꯦꯒꯤꯁꯇ꯭ꯔꯦꯁꯟ ꯆꯦꯀꯔ$2ꯗ ꯌꯦꯡꯕꯤꯌꯨ꯫"),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯕ ꯇꯔꯅꯣꯚꯔ: ꯃꯅꯤꯄꯨꯔ, ꯃꯤꯖꯣꯔꯝ, ꯅꯥꯒꯥꯂꯟꯗ ꯑꯃꯁꯨꯡ ꯇ꯭ꯔꯤꯄꯨꯔꯥꯗ ꯁꯔꯚꯤꯁ ꯄꯤꯕ ꯕꯤꯖꯤꯅꯦꯁꯇ ₹10 ꯂꯥꯈꯗꯒꯤ GST ꯔꯦꯒꯤꯁꯇ꯭ꯔꯦꯁꯟ ꯃꯊꯧ ꯇꯥꯏ; $1GST ꯔꯦꯒꯤꯁꯇ꯭ꯔꯦꯁꯟ ꯆꯦꯀꯔ$2ꯗ ꯌꯦꯡꯕꯤꯌꯨ꯫"),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1ꯒꯤꯗꯃꯛ ꯑꯩꯒꯤ ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠ $2 ꯑꯣꯏꯔꯦ꯫ ꯑꯩꯒꯤ ꯏꯟꯀꯝ ꯇꯦꯛꯁ: $4 ꯔꯦꯖꯤꯝꯗ $3."),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "ꯑꯩꯒꯤ ꯏꯟꯀꯝ ꯇꯦꯛꯁ: $2 ꯔꯦꯖꯤꯝꯗ $1."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "ꯗꯨꯀꯥꯟ, ꯂꯜꯂꯣꯟ, ꯋꯥꯔꯛꯁꯣꯞ, ꯆꯥꯛꯀꯤ ꯗꯨꯀꯥꯟ ꯅꯠꯇ꯭ꯔꯒ ꯊꯤꯀꯥ ꯊꯕꯛ: ꯕꯤꯖꯤꯅꯦꯁ ꯈꯟꯕꯤꯌꯨ꯫ ꯅꯍꯥꯛ ꯃꯁꯥꯒꯤ ꯇ꯭ꯔꯛ ꯅꯠꯇ꯭ꯔꯒ ꯇꯦꯝꯄꯣ: ꯒꯨꯗꯖ ꯒꯥꯗꯤ ꯈꯟꯕꯤꯌꯨ꯫",
})
