"""Manipuri page hi/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mni.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    title=f"ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯃꯤꯇꯩꯂꯣꯟꯗ, {Y} | {C.SITE_NAME}",
    desc="ꯁꯦꯂꯥꯔꯤ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯑꯔꯤꯕ ꯑꯃꯁꯨꯡ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ, ꯀꯅꯥꯒꯤ ꯇꯦꯛꯁ ꯍꯟꯊꯕꯒꯦ ꯑꯃꯁꯨꯡ TDSꯒꯤ ꯃꯇꯨꯡꯗ ꯀꯌꯥ ꯄꯤꯅꯕ ꯂꯦꯝꯂꯤꯕꯒꯦ꯫",
    blurb="ꯏꯟꯀꯝ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ, ꯑꯃꯁꯨꯡ ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯀꯌꯥ ꯄꯤꯅꯕ ꯂꯦꯝꯂꯤꯕꯒꯦ꯫",
    h1="ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯅꯍꯥꯛꯀꯤ ꯁꯦꯂꯥꯔꯤ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯑꯗꯨꯒ ꯆꯍꯤ ꯑꯃꯒꯤ ꯇꯦꯛꯁ ꯑꯅꯧꯕ ꯑꯃꯁꯨꯡ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯂꯣꯏꯅꯅ ꯌꯦꯡꯕꯤꯌꯨ: ꯀꯅꯥꯒꯤ ꯇꯦꯛꯁ ꯍꯟꯊꯕꯒꯦ, ꯀꯔꯤꯒꯤ, ꯑꯃꯁꯨꯡ TDSꯒꯤ ꯃꯇꯨꯡꯗ ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯀꯌꯥ ꯄꯤꯅꯕ ꯂꯦꯝꯂꯤꯕꯒꯦ꯫ 2023-24ꯗꯒꯤ 2026-27 ꯐꯥꯎꯕꯒꯤꯗꯃꯛ꯫",
    small="ꯃꯤ ꯑꯃꯒꯤꯗꯃꯛ, ꯆꯍꯤ ꯑꯄꯨꯝꯕꯒꯤ ꯃꯁꯤꯡꯁꯤꯡ ꯌꯥꯎꯅ꯫ ꯀ꯭ꯌꯥꯄꯤꯇꯜ ꯒꯦꯟ ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯃꯡꯕꯁꯤꯡ ꯀꯛꯊꯣꯛꯄꯒꯤ ꯃꯇꯨꯡꯗꯒꯤꯅꯤ꯫ ꯊꯦꯡꯅ ꯄꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ, ꯃꯃꯡꯗ ꯄꯨꯊꯣꯛꯄ ꯃꯡꯕꯁꯤꯡ ꯑꯃꯁꯨꯡ ꯂꯧꯕꯨꯛꯀꯤ ꯏꯟꯀꯝ ꯌꯥꯎꯗꯦ꯫ " + SHORT,
    secs=[("ꯃꯁꯤ ꯀꯔꯝꯅ ꯆꯠꯂꯤꯕꯒꯦ", [
        "ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕ ꯃꯁꯤꯡꯁꯤꯡꯗꯒꯤ ꯇꯦꯛꯁ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ ꯇꯣꯉꯥꯟꯅ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ, ꯑꯗꯨꯒ ꯇꯦꯛꯁ ꯍꯟꯊꯕ ꯑꯗꯨ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯃꯊꯛꯇ ꯎꯠꯂꯤ꯫",
        "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ₹75,000ꯒꯤ ꯁ꯭ꯇꯦꯟꯗꯔꯗ ꯗꯤꯗꯦꯛꯁꯟ ꯑꯃꯁꯨꯡ ₹12 ꯂꯥꯈ ꯐꯥꯎꯕꯒꯤ ꯇꯦꯛꯁ ꯂꯩꯕ ꯏꯟꯀꯝꯗ ꯔꯤꯕꯦꯠ ꯐꯡꯂꯤ; HRA ꯑꯃꯁꯨꯡ 80Cꯒꯨꯝꯕ ꯗꯤꯗꯦꯛꯁꯟ ꯀꯌꯥ ꯐꯡꯗꯦ꯫",
        "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ HRA, 80C, 80D ꯑꯃꯁꯨꯡ ꯌꯨꯝ ꯂꯣꯟꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯒꯨꯝꯕ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ ꯐꯡꯂꯤ꯫",
        "ꯃꯈꯀꯤ ꯍꯤꯁꯥꯕꯇ ꯈꯣꯡꯊꯝ ꯈꯨꯗꯤꯡꯃꯛ ꯎꯠꯂꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯅꯍꯥꯛꯀꯤ Form 16ꯒ ꯆꯡꯗꯝꯅꯕ ꯌꯥꯏ꯫"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯅ ꯊꯥ 12ꯗ ꯌꯦꯟꯊꯣꯛꯂꯕꯗꯤ, ꯊꯥ ꯈꯨꯗꯤꯡꯒꯤ ꯆꯥꯎꯔꯥꯛꯅ ꯑꯁꯨꯛ TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯅ ꯊꯥ 12ꯗ ꯌꯦꯟꯊꯣꯛꯂꯕꯗꯤ, ꯊꯥ ꯈꯨꯗꯤꯡꯒꯤ ꯆꯥꯎꯔꯥꯛꯅ ꯑꯁꯨꯛ TDS (ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛꯅ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ ꯄꯥꯝꯃꯤ ꯍꯥꯏꯅ ꯃꯈꯣꯏꯗ ꯈꯪꯍꯟꯈ꯭ꯔꯦ)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "ꯅꯍꯥꯛ ꯆꯍꯤ 60 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ ꯑꯣꯏꯔꯕꯗꯤ, ꯅꯣꯟ-ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯔꯕꯗꯤ, ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯆꯍꯤ ꯃꯊꯧ ꯇꯥꯔꯕꯗꯤ ꯍꯥꯡꯗꯣꯛꯎ",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "ꯅꯍꯥꯛꯀꯤ ꯁꯦꯌꯔ ꯌꯣꯟꯕꯗꯒꯤ ꯍꯤꯁꯥꯕ ꯇꯧꯕꯤꯌꯨ",
    "Use this in the income tax calculator":
        "ꯃꯁꯤ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔꯗ ꯁꯤꯖꯤꯟꯅꯕꯤꯌꯨ",
    "Filled in from the other calculator.":
        "ꯑꯇꯣꯞꯄ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔꯗꯒꯤ ꯍꯥꯞꯆꯤꯟꯈ꯭ꯔꯦ꯫",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "ꯕꯣꯛꯁ ꯑꯁꯤꯗ ꯍꯥꯟꯅꯗꯒꯤ ꯃꯁꯤꯡ ꯑꯃ ꯂꯩꯔꯝꯃꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯑꯩꯈꯣꯌꯅ ꯃꯗꯨ ꯊꯝꯈ꯭ꯔꯦ꯫ ꯒꯦꯟ ꯑꯁꯤ ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 ꯍꯟꯅ ꯐꯪꯅꯕ $1 ꯐꯥꯎꯕ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕꯤꯌꯨ꯫"),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "ꯍꯧꯖꯤꯛ ꯄꯤꯅꯕ ꯂꯦꯝꯍꯧꯗꯦ꯫ $1 ꯐꯥꯎꯕ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯕꯤꯌꯨ꯫"),
]
