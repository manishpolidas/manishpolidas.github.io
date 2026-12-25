"""Manipuri page hi/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ꯀ꯭ꯔꯤꯞꯇꯣ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    title=f"ꯀ꯭ꯔꯤꯞꯇꯣ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ: 30% ꯇꯦꯛꯁ, 1% TDS, ꯃꯤꯇꯩꯂꯣꯟꯗ, {Y} | {C.SITE_NAME}",
    desc="ꯀ꯭ꯔꯤꯞꯇꯣ ꯌꯣꯟꯕ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯒꯦꯟ ꯈꯨꯗꯤꯡꯃꯛꯇ 30% ꯇꯦꯛꯁ, ꯂꯩꯕ ꯃꯃꯜ ꯈꯛ ꯀꯛꯊꯣꯛꯂꯤ, ꯃꯡꯕ ꯁꯦꯠ-ꯑꯣꯐ ꯂꯩꯇꯦ, 1% TDSꯒꯤ ꯀ꯭ꯔꯦꯗꯤꯠ, ꯑꯃꯁꯨꯡ ꯁ꯭ꯇꯦꯀꯤꯡ, ꯃꯥꯏꯅꯤꯡ, ꯑꯦꯌꯔꯗ꯭ꯔꯣꯞ ꯑꯃꯁꯨꯡ ꯈꯨꯗꯣꯜ꯫",
    blurb="ꯀ꯭ꯔꯤꯞꯇꯣ ꯒꯦꯟ ꯈꯨꯗꯤꯡꯃꯛꯇ 30%, ꯃꯡꯕ ꯁꯦꯠ-ꯑꯣꯐ ꯂꯩꯇꯦ, 1% TDSꯒꯤ ꯀ꯭ꯔꯦꯗꯤꯠ, ꯁ꯭ꯇꯦꯀꯤꯡ ꯑꯃꯁꯨꯡ ꯈꯨꯗꯣꯜ꯫",
    h1="ꯀ꯭ꯔꯤꯞꯇꯣ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯀ꯭ꯔꯤꯞꯇꯣ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯚꯔꯆꯨꯑꯜ ꯗꯤꯖꯤꯇꯜ ꯑꯦꯁꯦꯠ (VDA)ꯒꯤ ꯒꯦꯟꯗ 30% ꯇꯦꯛꯁ ꯀꯛꯂꯤ, ꯑꯗꯨꯒ ꯂꯩꯕ ꯃꯃꯜ ꯈꯛ ꯀꯛꯊꯣꯛꯂꯤ꯫ ꯀꯣꯏꯟ ꯑꯃꯒꯤ ꯃꯡꯕ ꯑꯇꯣꯞꯄ ꯀꯣꯏꯟꯒꯤ ꯒꯦꯟꯗꯒꯤ ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯗꯒꯤ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯗꯦ꯫ ꯅꯍꯥꯛꯀꯤ ꯌꯣꯟꯕ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ ꯑꯗꯨꯒ ꯇꯦꯛꯁ ꯀꯌꯥ ꯀꯛꯄꯒꯦ, ꯀꯅꯥꯒꯤ ꯃꯡꯕ ꯊꯥꯎꯔꯤ ꯑꯗꯨꯒ TDSꯒꯤ ꯀ꯭ꯔꯦꯗꯤꯠ ꯀꯌꯥ ꯐꯡꯕꯒꯦ ꯌꯦꯡꯕꯤꯌꯨ꯫"
         "",
    small="ꯀ꯭ꯔꯤꯞꯇꯣꯕꯨ ꯏꯟꯚꯦꯁꯠꯃꯦꯟꯠ ꯑꯣꯏꯅ ꯂꯧꯕ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯃꯤ ꯑꯃꯒꯤꯗꯃꯛ (ꯒꯦꯟꯗ 30%). ꯁ꯭ꯇꯦꯀꯤꯡ, ꯃꯥꯏꯅꯤꯡ ꯑꯃꯁꯨꯡ ꯑꯦꯌꯔꯗ꯭ꯔꯣꯞ ꯐꯡꯕ ꯅꯨꯃꯤꯠꯀꯤ ꯃꯃꯜꯗ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠ ꯂꯩꯕ ꯏꯟꯀꯝ ꯑꯣꯏꯅ ꯂꯧꯔꯤ; ꯑꯥꯏꯟꯗ ꯃꯁꯤꯒꯤ ꯇꯣꯉꯥꯟ ꯅꯤꯌꯝ ꯂꯩꯇꯦ ꯑꯗꯨꯒ CA ꯑꯃꯅ ꯃꯥꯏꯅꯤꯡ ꯕꯤꯖꯤꯅꯦꯁ ꯏꯟꯀꯝ ꯑꯣꯏꯅ ꯂꯧꯕ ꯌꯥꯏ꯫ 1% TDS ꯑꯄꯨꯟꯕ ꯌꯣꯟꯕꯗ ꯈꯟꯕꯅꯤ; ꯑꯦꯛꯁꯦꯟꯖꯁꯤꯡꯅ ꯗꯤꯜ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯇꯣꯉꯥꯟꯅ ꯀꯛꯂꯤ꯫ "
          ""
          "" + SHORT,
    secs=[("ꯀ꯭ꯔꯤꯞꯇꯣꯗ ꯇꯦꯛꯁ ꯀꯔꯝꯅ ꯀꯛꯄꯒꯦ", [
        "ꯒꯦꯟꯗ 30%: ꯚꯔꯆꯨꯑꯜ ꯗꯤꯖꯤꯇꯜ ꯑꯦꯁꯦꯠ ꯌꯣꯟꯕꯒꯤ ꯏꯟꯀꯝꯗ 30% ꯇꯦꯛꯁ (ꯁꯦꯛꯁꯟ 115BBH, ꯑꯅꯧꯕ Actꯇꯁꯨ), 4% ꯁꯦꯁ ꯑꯃꯁꯨꯡ ꯁꯔꯆꯥꯔꯖ ꯆꯠꯂꯕꯗꯤ꯫ ꯃꯁꯤ ꯁ꯭ꯂꯥꯕꯇ ꯍꯥꯞꯆꯤꯟꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ₹12 ꯂꯥꯈ ꯐꯥꯎꯕꯒꯤ ꯔꯤꯕꯦꯠꯅ ꯃꯁꯤ ꯃꯄꯨꯡ ꯐꯥꯎꯗꯦ꯫"
        "",
        "ꯂꯩꯕ ꯃꯃꯜ ꯈꯛ ꯀꯛꯊꯣꯛꯂꯤ: ꯒꯦꯟ = ꯐꯡꯕ ꯁꯦꯜ ꯀꯛꯊꯣꯛꯄ ꯄꯤꯕ ꯁꯦꯜ, ꯂꯩꯕꯒꯤ ꯐꯤ ꯂꯩꯕ ꯃꯃꯜꯗ ꯌꯥꯎꯔꯤ꯫ ꯌꯣꯟꯕꯒꯤ ꯑꯦꯛꯁꯦꯟꯖ ꯐꯤ, ꯒ꯭ꯌꯥꯁ ꯐꯤ, ꯏꯟꯇꯔꯅꯦꯠ ꯑꯃꯁꯨꯡ ꯏꯂꯦꯛꯇ꯭ꯔꯤꯛ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯗꯦ꯫",
        "ꯃꯡꯕ ꯊꯥꯎꯔꯤ: ꯗꯤꯜ ꯑꯃꯒꯤ ꯃꯡꯕ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯑꯃꯇꯗꯒꯤ, ꯑꯇꯣꯞꯄ ꯀ꯭ꯔꯤꯞꯇꯣꯒꯤ ꯒꯦꯟꯗꯒꯤꯁꯨ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯗꯦ, ꯑꯗꯨꯒ ꯃꯃꯡꯗꯁꯨ ꯄꯨꯊꯣꯛꯄ ꯌꯥꯗꯦ꯫ ꯌꯣꯟꯕ ꯈꯨꯗꯤꯡꯃꯛ ꯇꯣꯉꯥꯟꯅꯤ꯫",
        "ꯌꯣꯟꯕꯗ 1% TDS: ꯑꯦꯛꯁꯦꯟꯖ, ꯅꯠꯇ꯭ꯔꯒ ꯊꯨꯅ ꯇꯧꯕ ꯗꯤꯜꯗ ꯂꯩꯕ ꯃꯤꯅ, ꯌꯣꯟꯕ ꯁꯦꯜꯒꯤ 1% ꯀꯛꯂꯤ (ꯁꯦꯛꯁꯟ 194S, ꯍꯧꯖꯤꯛ 393(1)). ꯃꯁꯤ ꯀ꯭ꯔꯦꯗꯤꯠ ꯑꯣꯏꯔꯦ, ꯇꯣꯉꯥꯟ ꯇꯦꯛꯁ ꯅꯠꯇꯦ: ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯗꯒꯤ ꯀꯛꯊꯣꯛꯂꯤ ꯅꯠꯇ꯭ꯔꯒ ꯔꯤꯐꯟꯗ ꯑꯣꯏ꯫"
        "",
        "Schedule VDAꯗ ꯎꯠꯄꯤꯌꯨ: ITR-2 ꯅꯠꯇ꯭ꯔꯒ ITR-3 ꯐꯥꯏꯜ ꯇꯧꯕꯤꯌꯨ꯫ ꯌꯣꯟꯕ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯇꯔꯤꯛ, ꯂꯩꯕ ꯃꯃꯜ, ꯌꯣꯟꯕ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯏꯟꯀꯝ ꯍꯥꯏꯒꯗꯕꯅꯤ꯫ ITR-1 ꯑꯃꯁꯨꯡ ITR-4 ꯆꯠꯇꯦ꯫"]),
          ("ꯁ꯭ꯇꯦꯀꯤꯡ, ꯃꯥꯏꯅꯤꯡ, ꯑꯦꯌꯔꯗ꯭ꯔꯣꯞ ꯑꯃꯁꯨꯡ ꯈꯨꯗꯣꯜ", [
        "ꯁ꯭ꯇꯦꯀꯤꯡ, ꯃꯥꯏꯅꯤꯡ ꯑꯃꯁꯨꯡ ꯑꯦꯌꯔꯗ꯭ꯔꯣꯞ: ꯃꯁꯤꯒꯤ ꯇꯣꯉꯥꯟ ꯅꯤꯌꯝ ꯂꯩꯇꯦ꯫ ꯃꯌꯥꯝꯒꯤ ꯋꯈꯜ ꯑꯗꯨ ꯐꯡꯕ ꯅꯨꯃꯤꯠꯀꯤ ꯃꯃꯜ ꯑꯗꯨ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯀꯤ ꯏꯟꯀꯝ ꯑꯣꯏꯔꯦ, ꯑꯗꯨꯒ ꯃꯗꯨ ꯃꯇꯨꯡꯗ ꯌꯣꯟꯕ ꯃꯇꯝꯗ ꯅꯍꯥꯛꯀꯤ ꯂꯩꯕ ꯃꯃꯜ ꯑꯣꯏ꯫ ꯁꯦꯜ ꯑꯆꯧꯕ ꯑꯣꯏꯔꯕꯗꯤ CA ꯑꯃꯗ ꯍꯡꯕꯤꯌꯨ꯫"
        "",
        "ꯀ꯭ꯔꯤꯞꯇꯣꯒꯤ ꯈꯨꯗꯣꯜ: ꯏꯃꯨꯡ ꯃꯅꯨꯡꯗꯒꯤ ꯐꯡꯕ ꯈꯨꯗꯣꯜꯗ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫ ꯑꯇꯣꯞꯄ ꯑꯃꯗꯒꯤ ꯐꯡꯕ ꯀ꯭ꯔꯤꯞꯇꯣ ꯑꯇꯣꯞꯄ ꯄ꯭ꯔꯣꯄꯔꯇꯤ (ꯁꯅ-ꯂꯨꯄ ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯌꯔꯒꯨꯝꯕ) ꯑꯣꯏꯅ ꯂꯧꯔꯤ: ꯆꯍꯤ ꯑꯃꯗ ꯑꯄꯨꯟꯕ ₹50,000ꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ ꯄꯨꯝꯅꯃꯛ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫ ꯁꯦꯜꯒꯤ ꯈꯨꯗꯣꯜꯒꯤ ꯃꯁꯥꯒꯤ ₹50,000ꯒꯤ ꯉꯝꯈꯩ ꯂꯩ꯫"
        "",
        "ꯀꯣꯏꯟ ꯑꯃ ꯑꯇꯣꯞꯄ ꯀꯣꯏꯟ ꯑꯃꯒ ꯍꯣꯡꯕ ꯑꯗꯨ ꯅꯨꯃꯤꯠ ꯑꯗꯨꯒꯤ ꯃꯃꯜꯗ ꯑꯍꯟꯕ ꯀꯣꯏꯟ ꯌꯣꯟꯕꯅꯤ꯫",
        "₹50,000ꯒꯤ TDS ꯉꯝꯈꯩ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯅꯠꯇꯦ: ꯃꯗꯨꯒꯤ ꯃꯊꯛꯇꯗꯒꯤ ꯑꯦꯛꯁꯦꯟꯖꯅ 1% ꯀꯛꯄ ꯍꯧꯔꯛꯂꯤ꯫ 30% ꯇꯦꯛꯁ ꯒꯦꯟꯀꯤ ꯑꯍꯟꯕ ꯔꯨꯄꯤꯌꯗꯒꯤ ꯀꯛꯂꯤ, ꯅꯍꯥꯛꯅ ꯅꯨꯃꯤꯠ ꯑꯃ ꯊꯝꯂꯕꯁꯨ ꯆꯍꯤ 10 ꯊꯝꯂꯕꯁꯨ꯫"])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "ꯅꯍꯥꯛꯅ ꯌꯣꯟꯈꯤꯕ, ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯀꯣꯏꯟ ꯑꯃꯒ ꯍꯣꯡꯈꯤꯕ ꯑꯦꯁꯦꯠ ꯈꯨꯗꯤꯡꯃꯛꯀꯤꯗꯃꯛ ꯂꯥꯏꯟ ꯑꯃ꯫",
    "Add a sale": "ꯌꯣꯟꯕ ꯑꯃ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ", "Asset": "ꯑꯦꯁꯦꯠ", "Bitcoin, an NFT or a token. Only for your own reference": "ꯕꯤꯠꯀꯣꯏꯟ, NFT ꯑꯃ ꯅꯠꯇ꯭ꯔꯒ ꯇꯣꯀꯦꯟ ꯑꯃ꯫ ꯅꯍꯥꯛꯀꯤ ꯈꯡꯅꯕ ꯈꯛ",
    "Bought for": "ꯂꯩꯈꯤꯕ ꯃꯃꯜ", "What you paid for what you sold": "ꯅꯍꯥꯛꯅ ꯌꯣꯟꯈꯤꯕ ꯑꯗꯨꯒꯤꯗꯃꯛ ꯅꯍꯥꯛꯅ ꯀꯌꯥ ꯄꯤꯈꯤꯕꯒꯦ",
    "Sold for": "ꯌꯣꯟꯈꯤꯕ ꯃꯃꯜ", "What you got, before the fee": "ꯅꯍꯥꯛꯅ ꯀꯌꯥ ꯐꯡꯕꯒꯦ, ꯐꯤꯒꯤ ꯃꯃꯡꯗ",
    "Fee when buying": "ꯂꯩꯕ ꯃꯇꯝꯒꯤ ꯐꯤ", "Counts as part of the cost": "ꯂꯩꯕ ꯃꯃꯜꯒꯤ ꯁꯔꯨꯛ ꯑꯣꯏꯅ ꯂꯧꯔꯤ",
    "Fee when selling": "ꯌꯣꯟꯕ ꯃꯇꯝꯒꯤ ꯐꯤ", "Not deductible: shown so you can see it is left out": "ꯀꯛꯊꯣꯛꯄ ꯌꯥꯗꯦ: ꯂꯧꯍꯟꯗꯕꯗꯨ ꯅꯍꯥꯛꯅ ꯌꯦꯡꯅꯕ ꯈꯛ ꯎꯠꯂꯤ",
    "Staking, mining, airdrops and gifts": "ꯁ꯭ꯇꯦꯀꯤꯡ, ꯃꯥꯏꯅꯤꯡ, ꯑꯦꯌꯔꯗ꯭ꯔꯣꯞ ꯑꯃꯁꯨꯡ ꯈꯨꯗꯣꯜ",
    "Staking, mining and airdrop income": "ꯁ꯭ꯇꯦꯀꯤꯡ, ꯃꯥꯏꯅꯤꯡ ꯑꯃꯁꯨꯡ ꯑꯦꯌꯔꯗ꯭ꯔꯣꯞꯀꯤ ꯏꯟꯀꯝ",
    "The value in rupees on the day you got each reward, added up": "ꯏꯅꯥꯝ ꯈꯨꯗꯤꯡꯃꯛ ꯐꯡꯕ ꯅꯨꯃꯤꯠꯀꯤ ꯔꯨꯄꯤꯌꯒꯤ ꯃꯃꯜ, ꯄꯨꯟꯁꯤꯟꯗꯨꯅ",
    "Gifts of crypto from people who are not relatives": "ꯏꯃꯨꯡ ꯃꯅꯨꯡ ꯅꯠꯇꯕ ꯃꯤꯁꯤꯡꯗꯒꯤ ꯐꯡꯕ ꯀ꯭ꯔꯤꯞꯇꯣꯒꯤ ꯈꯨꯗꯣꯜ",
    "The value on the day, added up. Gifts from relatives are not taxed": "ꯅꯨꯃꯤꯠ ꯑꯗꯨꯒꯤ ꯃꯃꯜ, ꯄꯨꯟꯁꯤꯟꯗꯨꯅ꯫ ꯏꯃꯨꯡ ꯃꯅꯨꯡꯗꯒꯤ ꯐꯡꯕ ꯈꯨꯗꯣꯜꯗ ꯇꯦꯛꯁ ꯂꯩꯇꯦ",
    "Only if you have them": "ꯂꯩꯔꯕꯗꯤ ꯈꯛ", "TDS already deducted": "ꯍꯧꯈꯔꯒ ꯀꯛꯈ꯭ꯔꯕ TDS",
    "TDS limit that applies to you": "ꯅꯍꯥꯛꯇ ꯆꯠꯄ TDS ꯉꯝꯈꯩ", "₹50,000 a year (most people)": "ꯆꯍꯤ ꯑꯃꯗ ₹50,000 (ꯃꯤ ꯀꯌꯥꯒꯤꯗꯃꯛ)", "₹10,000 a year": "ꯆꯍꯤ ꯑꯃꯗ ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "ꯕꯤꯖꯤꯅꯦꯁ ꯏꯟꯀꯝ ꯂꯩꯇꯕ ꯃꯤ ꯑꯃꯁꯨꯡ HUF, ꯅꯠꯇ꯭ꯔꯒ ₹1 ꯀ꯭ꯔꯣꯔ ꯐꯥꯎꯕꯒꯤ ꯇꯔꯅꯣꯚꯔ (ꯄ꯭ꯔꯣꯐꯦꯁꯟꯗ ₹50 ꯂꯥꯈ) ꯂꯩꯕꯁꯤꯡꯒꯤꯗꯃꯛ ₹50,000; ꯑꯇꯣꯞꯄꯁꯤꯡꯒꯤꯗꯃꯛ ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS ꯅꯠꯇ꯭ꯔꯒ ꯅꯍꯥꯛꯀꯤ AISꯗ ꯎꯠꯄ TDS", "Blank: 1% of your sales is estimated": "ꯑꯍꯥꯡꯕ ꯊꯝꯂꯕꯗꯤ: ꯅꯍꯥꯛꯀꯤ ꯌꯣꯟꯕꯒꯤ 1% ꯈꯟꯅꯤ",
    "Your other income": "ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ", "For the year, before the standard deduction. Blank if none": "ꯆꯍꯤ ꯑꯃꯒꯤ, ꯁ꯭ꯇꯦꯟꯗꯔꯗ ꯗꯤꯗꯦꯛꯁꯟꯒꯤ ꯃꯃꯡꯗ꯫ ꯂꯩꯇꯕꯗꯤ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ",
    "Interest, rent after its 30% deduction, business profit": "ꯏꯟꯇꯔꯦꯁꯠ, 30% ꯗꯤꯗꯦꯛꯁꯟꯒꯤ ꯃꯇꯨꯡꯗꯒꯤ ꯚꯥꯔꯥ, ꯕꯤꯖꯤꯅꯦꯁ ꯄ꯭ꯔꯐꯤꯠ",
    "Your regime": "ꯅꯍꯥꯛꯀꯤ ꯔꯦꯖꯤꯝ", "60 and 80 change the old regime only": "ꯆꯍꯤ 60 ꯑꯃꯁꯨꯡ 80ꯅ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ ꯈꯛ ꯍꯣꯡꯏ",
    "Deductions in the old regime": "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ꯫ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯂꯧꯍꯟꯗꯦ", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ (ꯍꯧꯖꯤꯛ ꯁꯦꯛꯁꯟ 123ꯗꯒꯤ 154 ꯐꯥꯎꯕ). ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯂꯧꯍꯟꯗꯦ",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "ꯅꯍꯥꯛꯀꯤ ꯒꯦꯟꯁꯤꯡ ꯀꯅꯥꯒꯤ ꯇꯦꯛꯁ ꯔꯦꯠꯇ ꯂꯛꯄꯒꯦ ꯊꯤꯕ꯫ ꯅꯍꯥꯛꯄꯨ ꯏꯟꯗꯤꯌꯥꯒꯤ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯅ ꯂꯧꯔꯤ꯫",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "ꯇꯦꯛꯁ ꯌꯦꯡꯅꯕ ꯅꯍꯥꯛꯀꯤ ꯀ꯭ꯔꯤꯞꯇꯣ ꯌꯣꯟꯕ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "ꯈꯨꯗꯣꯜ ꯑꯣꯏꯅ ꯐꯡꯕ ꯀ꯭ꯔꯤꯞꯇꯣ ꯑꯇꯣꯞꯄ ꯄ꯭ꯔꯣꯄꯔꯇꯤ, ꯁꯅ-ꯂꯨꯄ ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯌꯔꯒꯨꯝꯅ ꯂꯧꯔꯤ: ꯏꯃꯨꯡ ꯃꯅꯨꯡ ꯅꯠꯇꯕ ꯃꯤꯁꯤꯡꯗꯒꯤ ꯆꯍꯤ ꯑꯃꯗ ₹50,000 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯕꯗ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫ ꯁꯦꯜꯒꯤ ꯈꯨꯗꯣꯜꯒꯤ ꯃꯁꯥꯒꯤ ₹50,000ꯒꯤ ꯉꯝꯈꯩ ꯂꯩ꯫ ꯇꯦꯛꯁ ꯌꯦꯡꯅꯕ ꯅꯍꯥꯛꯀꯤ ꯗꯤꯜ, ꯅꯠꯇ꯭ꯔꯒ ꯁ꯭ꯇꯦꯀꯤꯡ, ꯃꯥꯏꯅꯤꯡ ꯅꯠꯇ꯭ꯔꯒ ꯑꯦꯌꯔꯗ꯭ꯔꯣꯞꯀꯤ ꯏꯟꯀꯝ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫"
        "",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "ꯌꯣꯟꯕ ꯈꯨꯗꯤꯡꯃꯛ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯅꯍꯥꯛꯅ ꯀꯌꯥ ꯄꯤꯈꯤꯕꯒꯦ ꯑꯃꯁꯨꯡ ꯀꯌꯥ ꯐꯡꯕꯒꯦ꯫ ꯑꯅꯤꯃꯛ ꯂꯩꯇꯕ ꯗꯤꯜꯅ ꯀꯔꯤ ꯑꯃꯇ ꯍꯥꯞꯆꯤꯟꯗꯦ꯫ ꯅꯍꯥꯛꯅ ꯁ꯭ꯇꯦꯀꯤꯡ, ꯃꯥꯏꯅꯤꯡ ꯅꯠꯇ꯭ꯔꯒ ꯑꯦꯌꯔꯗ꯭ꯔꯣꯞꯀꯤ ꯏꯟꯀꯝꯁꯨ ꯍꯥꯞꯆꯤꯟꯕ ꯌꯥꯏ꯫",
    "Cost is what you paid. Nothing else is deducted": "ꯂꯩꯕ ꯃꯃꯜ ꯑꯗꯨ ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕ ꯑꯣꯏꯔꯦ꯫ ꯑꯇꯣꯞꯄ ꯀꯔꯤ ꯑꯃꯇ ꯀꯛꯊꯣꯛꯇꯦ",
    "Gains that are taxed": "ꯇꯦꯛꯁ ꯀꯛꯄ ꯒꯦꯟꯁꯤꯡ", "Every trade that made money, added up. A trade that lost counts as nil": "ꯁꯦꯜ ꯐꯡꯈꯤꯕ ꯗꯤꯜ ꯈꯨꯗꯤꯡꯃꯛ, ꯄꯨꯟꯁꯤꯟꯗꯨꯅ꯫ ꯃꯡꯈꯤꯕ ꯗꯤꯜ 0 ꯑꯣꯏꯅ ꯂꯧꯔꯤ",
    "Losses ignored": "ꯂꯧꯍꯟꯗꯕ ꯃꯡꯕꯁꯤꯡ", "They can’t be set off against any gain or carried forward": "ꯃꯁꯤꯁꯤꯡ ꯒꯦꯟ ꯑꯃꯇꯗꯒꯤ ꯁꯦꯠ-ꯑꯣꯐ ꯇꯧꯕ ꯅꯠꯇ꯭ꯔꯒ ꯃꯃꯡꯗ ꯄꯨꯊꯣꯛꯄ ꯌꯥꯗꯦ",
    "Tax on the gains at 30%": "30%ꯗ ꯒꯦꯟꯀꯤ ꯇꯦꯛꯁ", "Flat rate, no slab, no exemption, no rebate": "ꯐ꯭ꯂꯥꯠ ꯔꯦꯠ, ꯁ꯭ꯂꯥꯕ ꯂꯩꯇꯦ, ꯑꯦꯛꯁꯦꯝꯁꯟ ꯂꯩꯇꯦ, ꯔꯤꯕꯦꯠ ꯂꯩꯇꯦ",
    "Tax on staking, mining, airdrops and gifts": "ꯁ꯭ꯇꯦꯀꯤꯡ, ꯃꯥꯏꯅꯤꯡ, ꯑꯦꯌꯔꯗ꯭ꯔꯣꯞ ꯑꯃꯁꯨꯡ ꯈꯨꯗꯣꯜꯒꯤ ꯇꯦꯛꯁ",
    "Added to your other income and taxed at your slab rate": "ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯗ ꯍꯥꯞꯆꯤꯟꯗꯨꯅ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ",
    "Total extra tax": "ꯑꯄꯨꯟꯕ ꯍꯦꯟꯕ ꯇꯦꯛꯁ",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "ꯀ꯭ꯔꯤꯞꯇꯣ ꯌꯥꯎꯕ ꯇꯦꯛꯁꯗꯒꯤ ꯀ꯭ꯔꯤꯞꯇꯣ ꯌꯥꯎꯗꯕ ꯇꯦꯛꯁ ꯀꯛꯊꯣꯛꯄ (ꯁꯔꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ 4% ꯁꯦꯁ ꯌꯥꯎꯅ)",
    "Less TDS deducted (from your statement)": "ꯀꯛꯊꯣꯛꯄ: ꯀꯛꯈ꯭ꯔꯕ TDS (ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯇꯦꯠꯃꯦꯟꯠꯗꯒꯤ)", "Less 1% TDS (estimated)": "ꯀꯛꯊꯣꯛꯄ: 1% TDS (ꯈꯟꯕ)",
    "As shown in Form 26AS or your AIS": "Form 26AS ꯅꯠꯇ꯭ꯔꯒ ꯅꯍꯥꯛꯀꯤ AISꯗ ꯎꯠꯄꯒꯨꯝꯅ", "Refund due": "ꯐꯡꯒꯗꯕ ꯔꯤꯐꯟꯗ",
    "Losses don’t offset gains.": "ꯃꯡꯕꯅ ꯒꯦꯟ ꯍꯟꯊꯍꯟꯗꯦ꯫", "No tax, and no relief.": "ꯇꯦꯛꯁ ꯂꯩꯇꯦ, ꯔꯤꯂꯤꯞꯁꯨ ꯂꯩꯇꯦ꯫",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>ꯇꯦꯛꯁ ꯂꯩꯇꯦ, ꯔꯤꯂꯤꯞꯁꯨ ꯂꯩꯇꯦ꯫</b> ꯀ꯭ꯔꯤꯞꯇꯣꯒꯤ ꯃꯡꯕ ꯁꯦꯂꯥꯔꯤ, ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯀ꯭ꯔꯤꯞꯇꯣꯗꯒꯤ ꯁꯦꯠ-ꯑꯣꯐ ꯇꯧꯕ ꯌꯥꯗꯦ, ꯑꯗꯨꯒ ꯃꯃꯡꯗ ꯄꯨꯊꯣꯛꯄ ꯌꯥꯗꯦ꯫",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "ꯀ꯭ꯔꯤꯞꯇꯣꯒꯤ ꯃꯡꯕ ꯁꯦꯂꯥꯔꯤ, ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯀ꯭ꯔꯤꯞꯇꯣꯗꯒꯤ ꯁꯦꯠ-ꯑꯣꯐ ꯇꯧꯕ ꯌꯥꯗꯦ, ꯑꯗꯨꯒ ꯃꯃꯡꯗ ꯄꯨꯊꯣꯛꯄ ꯌꯥꯗꯦ꯫",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "ꯌꯣꯟꯕ ꯃꯇꯝꯗ ꯄꯤꯈꯤꯕ ꯐꯤ ꯀꯛꯊꯣꯛꯇꯦ: ꯂꯩꯕ ꯃꯃꯜ ꯈꯛ ꯂꯧꯔꯤ꯫ TDS ꯌꯣꯟꯕ ꯁꯦꯜꯗ ꯑꯃꯁꯨꯡ 30% ꯒꯦꯟꯗ ꯀꯛꯂꯤ꯫",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "ꯗꯤꯜ ꯇꯧꯕ ꯑꯦꯛꯁꯦꯟꯖꯅ 1% TDS ꯀꯛꯂꯤ ꯑꯃꯁꯨꯡ ꯃꯗꯨ Form 26AS ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯀꯤ AISꯗ ꯎꯠꯂꯤ꯫ ꯃꯐꯝ ꯑꯗꯨꯒꯤ ꯃꯁꯤꯡ ꯂꯧꯌꯨ; ꯗꯤꯜ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯇꯣꯉꯥꯟꯅ ꯀꯛꯄ ꯌꯥꯏ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯊꯛꯀꯤ ꯈꯟꯕ ꯑꯗꯨ ꯑꯆꯨꯝꯕ ꯅꯠꯇꯦ꯫",
    "No tax on your crypto this year": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯅꯍꯥꯛꯀꯤ ꯀ꯭ꯔꯤꯞꯇꯣꯗ ꯇꯦꯛꯁ ꯂꯩꯇꯦ", "Taxed at your slab rate, not 30%.": "30%ꯗ ꯅꯠꯇꯦ, ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫",
    "Advance tax on the gain": "ꯒꯦꯟꯗ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ", "Which ITR form to file": "ꯀꯅꯥꯒꯤ ITR ꯐꯣꯝ ꯐꯥꯏꯜ ꯇꯧꯒꯗꯒꯦ",
    "Tax on more than one house": "ꯌꯨꯝ ꯑꯃꯗꯒꯤ ꯍꯦꯟꯕꯗ ꯇꯦꯛꯁ", "Home loan tax benefit": "ꯌꯨꯝ ꯂꯣꯟꯒꯤ ꯇꯦꯛꯁ ꯀꯥꯅꯕ",
    "A rate above 100% is not allowed here, so we used 100%.": "ꯃꯁꯤꯗ 100%ꯗꯒꯤ ꯍꯦꯟꯕ ꯔꯦꯠ ꯌꯥꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯑꯩꯈꯣꯏꯅ 100% ꯂꯧꯏ꯫",
    "Trade": "ꯗꯤꯜ", "Tax at 30%": "30%ꯗ ꯇꯦꯛꯁ", "Taxed gains": "ꯇꯦꯛꯁ ꯀꯛꯄ ꯒꯦꯟꯁꯤꯡ",
    "Tax on gains": "ꯒꯦꯟꯀꯤ ꯇꯦꯛꯁ", "Tax on staking, mining, airdrops, gifts": "ꯁ꯭ꯇꯦꯀꯤꯡ, ꯃꯥꯏꯅꯤꯡ, ꯑꯦꯌꯔꯗ꯭ꯔꯣꯞ, ꯈꯨꯗꯣꯜꯒꯤ ꯇꯦꯛꯁ", "TDS credit": "TDS ꯀ꯭ꯔꯦꯗꯤꯠ",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2ꯗ ꯌꯣꯟꯈꯤ, ꯂꯩꯕ ꯃꯃꯜ $3 ꯀꯛꯊꯣꯛꯄ"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "ꯂꯩꯕ ꯃꯃꯜ: ꯅꯍꯥꯛꯅ ꯄꯤꯈꯤꯕ $1 ꯑꯃꯁꯨꯡ ꯂꯩꯕ ꯃꯇꯝꯒꯤ ꯐꯤ $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "ꯆꯍꯤ ꯑꯃꯗ ꯌꯣꯟꯕ $1ꯗꯒꯤ ꯍꯦꯡꯂꯕꯗꯤ, ꯌꯣꯟꯕ ꯁꯦꯜꯒꯤ 1%"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>ꯃꯡꯕꯅ ꯒꯦꯟ ꯍꯟꯊꯍꯟꯗꯦ꯫</b> ꯑꯇꯣꯞꯄ ꯗꯤꯜꯗ $2 ꯃꯡꯈ꯭ꯔꯕꯁꯨ ꯅꯍꯥꯛꯅ $1ꯒꯤ ꯒꯦꯟꯗ 30% ꯄꯤꯔꯤ꯫ ꯃꯡꯕ ꯁꯦꯠ-ꯑꯣꯐ ꯇꯧꯕ ꯌꯥꯔꯕꯗꯤ ꯅꯍꯥꯛꯅ $3 ꯄꯤꯒꯗꯕꯅꯤ; ꯅꯤꯌꯝ ꯑꯁꯤꯅ ꯅꯍꯥꯛꯇ $4 ꯃꯡꯗꯨꯅ ꯂꯛꯂꯤ꯫"),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "ꯑꯇꯣꯞꯄ ꯗꯤꯜꯗ $2 ꯃꯡꯈ꯭ꯔꯕꯁꯨ ꯅꯍꯥꯛꯅ $1ꯒꯤ ꯒꯦꯟꯗ 30% ꯄꯤꯔꯤ꯫ ꯃꯡꯕ ꯁꯦꯠ-ꯑꯣꯐ ꯇꯧꯕ ꯌꯥꯔꯕꯗꯤ ꯅꯍꯥꯛꯅ $3 ꯄꯤꯒꯗꯕꯅꯤ; ꯅꯤꯌꯝ ꯑꯁꯤꯅ ꯅꯍꯥꯛꯇ $4 ꯃꯡꯗꯨꯅ ꯂꯛꯂꯤ꯫"),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "ꯌꯣꯟꯕ ꯃꯇꯝꯗ ꯄꯤꯈꯤꯕ ꯐꯤ, ꯃꯁꯤꯗ $1, ꯀꯛꯊꯣꯛꯇꯦ: ꯂꯩꯕ ꯃꯃꯜ ꯈꯛ ꯂꯧꯔꯤ꯫ TDS ꯌꯣꯟꯕ ꯁꯦꯜꯗ ꯑꯃꯁꯨꯡ 30% ꯒꯦꯟꯗ ꯀꯛꯂꯤ꯫"),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "ꯏꯃꯨꯡ ꯃꯅꯨꯡ ꯅꯠꯇꯕ ꯃꯤꯁꯤꯡꯗꯒꯤ ꯀ꯭ꯔꯤꯞꯇꯣ ꯑꯣꯏꯅ ꯐꯡꯕ $1ꯒꯤ ꯈꯨꯗꯣꯜ ꯆꯍꯤ ꯑꯃꯗ ₹50,000 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫ ꯀ꯭ꯔꯤꯞꯇꯣ ꯑꯇꯣꯞꯄ ꯄ꯭ꯔꯣꯄꯔꯇꯤ ꯑꯣꯏꯅ ꯂꯧꯔꯤ: ꯆꯍꯤ ꯑꯃꯗ ꯃꯈꯣꯏꯗꯒꯤ ꯐꯡꯕ ꯁꯅ-ꯂꯨꯄ, ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯑꯗꯨꯒꯨꯝꯕ ꯈꯨꯗꯣꯜ ꯑꯄꯨꯟꯕ ꯑꯁꯤꯗ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ; ꯁꯦꯜꯒꯤ ꯈꯨꯗꯣꯜꯒꯤ ꯃꯁꯥꯒꯤ ₹50,000ꯒꯤ ꯉꯝꯈꯩ ꯂꯩ꯫ ꯏꯃꯨꯡ ꯃꯅꯨꯡꯗꯒꯤ ꯐꯡꯕ ꯈꯨꯗꯣꯜꯗ ꯀꯩꯗꯧꯅꯨꯡꯗ ꯇꯦꯛꯁ ꯂꯩꯇꯦ꯫"
     ""),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "ꯅꯍꯥꯛꯀꯤ ꯀ꯭ꯔꯤꯞꯇꯣ ꯏꯟꯀꯝꯒꯤ ꯇꯦꯛꯁ: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "ꯅꯍꯥꯛꯀꯤ ꯀ꯭ꯔꯤꯞꯇꯣꯒꯤ ꯇꯦꯛꯁ: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1ꯒꯤ ꯒꯦꯟꯗ 30% ꯇꯦꯛꯁ$2. $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1ꯒꯤ ꯒꯦꯟꯗ 30% ꯇꯦꯛꯁ$2."),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", ꯑꯗꯨꯒ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ $1ꯒꯤ ꯁ꯭ꯇꯦꯀꯤꯡ, ꯃꯥꯏꯅꯤꯡ, ꯑꯦꯌꯔꯗ꯭ꯔꯣꯞ ꯅꯠꯇ꯭ꯔꯒ ꯈꯨꯗꯣꯜꯒꯤ ꯏꯟꯀꯝꯗ ꯇꯦꯛꯁ"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1ꯒꯤ TDSꯒꯤ ꯃꯇꯨꯡꯗ ꯅꯍꯥꯛꯅ $2 ꯄꯤꯔꯤ꯫"),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1ꯒꯤ TDS ꯇꯦꯛꯁꯗꯒꯤ ꯍꯦꯟꯅꯦ: $2ꯒꯤ ꯔꯤꯐꯟꯗ ꯐꯡꯒꯗꯕꯅꯤ꯫"),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1ꯒꯤ ꯑꯩꯒꯤ ꯀ꯭ꯔꯤꯞꯇꯣ ꯇꯦꯛꯁ: $2 ($3ꯒꯤ ꯒꯦꯟꯗ 30%)."),
]
