"""Manipuri page hi/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mni.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ꯈꯨꯠꯇ ꯐꯡꯕ ꯁꯦꯂꯥꯔꯤ",
    title=f"ꯏꯟ-ꯍꯦꯟꯗ ꯁꯦꯂꯥꯔꯤ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯃꯤꯇꯩꯂꯣꯟꯗ, {Y} | {C.SITE_NAME}",
    desc="ꯆꯍꯤ ꯑꯃꯒꯤ CTC ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ ꯑꯗꯨꯒ PF, ꯄ꯭ꯔꯣꯐꯦꯁꯅꯜ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯀꯛꯊꯣꯛꯄꯒꯤ ꯃꯇꯨꯡꯗ ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯕ꯭ꯌꯥꯟꯛ ꯑꯀꯥꯎꯟꯠꯇ ꯀꯌꯥ ꯂꯛꯀꯅꯤ ꯌꯦꯡꯕꯤꯌꯨ, ꯇꯦꯛꯁ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ꯫",
    blurb="ꯆꯍꯤ ꯑꯃꯒꯤ CTCꯗꯒꯤ ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯈꯨꯠꯇ ꯐꯡꯕ ꯁꯦꯂꯥꯔꯤ, ꯇꯦꯛꯁ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ꯫",
    h1="ꯏꯟ-ꯍꯦꯟꯗ ꯁꯦꯂꯥꯔꯤ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯅꯍꯥꯛꯀꯤ ꯆꯍꯤ ꯑꯃꯒꯤ CTC ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯑꯗꯨꯒ PF, ꯄ꯭ꯔꯣꯐꯦꯁꯅꯜ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯀꯛꯊꯣꯛꯄꯒꯤ ꯃꯇꯨꯡꯗ ꯊꯥ ꯈꯨꯗꯤꯡꯗ ꯅꯍꯥꯛꯀꯤ ꯕ꯭ꯌꯥꯟꯛ ꯑꯀꯥꯎꯟꯠꯇ ꯀꯌꯥ ꯂꯛꯀꯅꯤ ꯌꯦꯡꯕꯤꯌꯨ, ꯑꯅꯧꯕ ꯑꯃꯁꯨꯡ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛꯇ꯫",
    small="ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁ ꯊꯥ 12ꯗ ꯃꯅꯅ ꯌꯦꯟꯈꯠꯂꯒ ꯍꯤꯁꯥꯕ ꯇꯧꯕꯅꯤ, ꯐꯤꯗꯝ ꯁꯦꯂꯥꯔꯤꯗ ꯈꯛ꯫ ꯅꯍꯥꯛ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯕ, ꯆꯍꯤ 60ꯒꯤ ꯃꯈ ꯑꯣꯏꯕ ꯑꯃꯁꯨꯡ ꯊꯕꯛ ꯑꯁꯤ ꯅꯠꯇꯅ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯂꯩꯇꯕ ꯍꯥꯏꯅ ꯂꯧꯔꯤ꯫ " + SHORT,
    secs=[("ꯃꯁꯤ ꯀꯔꯝꯅ ꯆꯠꯂꯤꯕꯒꯦ", [
        "CTC ꯍꯥꯏꯕꯁꯤ ꯀꯝꯄꯅꯤꯅ ꯆꯍꯤ ꯑꯃꯗ ꯅꯍꯥꯛꯀꯤ ꯃꯔꯝꯗ ꯁꯦꯟꯕ ꯑꯄꯨꯟꯕ ꯁꯦꯜꯅꯤ꯫ ꯃꯁꯤꯗ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯒꯤ PF ꯑꯃꯁꯨꯡ ꯒ꯭ꯔꯇꯨꯏꯇꯤꯁꯨ ꯌꯥꯎꯕ ꯌꯥꯏ, ꯃꯗꯨꯁꯤꯡ ꯅꯍꯥꯛꯀꯤ ꯈꯨꯠꯇ ꯂꯛꯇꯦ꯫",
        "ꯐꯤꯗꯝ ꯁꯦꯂꯥꯔꯤꯗꯒꯤ ꯅꯍꯥꯛ ꯃꯁꯥꯒꯤ PF, ꯄ꯭ꯔꯣꯐꯦꯁꯅꯜ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯏꯟꯀꯝ ꯇꯦꯛꯁ (TDS) ꯀꯛꯊꯣꯛꯂꯤ, ꯑꯗꯨꯒ ꯂꯦꯝꯂꯤꯕ ꯑꯗꯨ ꯊꯥ ꯑꯃꯒꯤ ꯏꯟ-ꯍꯦꯟꯗ ꯁꯦꯂꯥꯔꯤꯅꯤ꯫",
        "ꯚꯦꯔꯤꯌꯦꯕꯜ ꯄꯦ (ꯕꯣꯅꯁ, ꯏꯟꯁꯦꯟꯇꯤꯚ) ꯊꯥ ꯑꯃꯒꯤ ꯃꯁꯤꯡꯗ ꯂꯧꯍꯟꯗꯦ; ꯃꯗꯨ ꯄꯤꯕ ꯃꯇꯝꯗ ꯃꯊꯛꯇ ꯂꯛꯂꯤ꯫",
        "ꯑꯀꯣꯟꯕ ꯋ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯄꯦꯁꯂꯤꯞꯅꯤ: ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯅ ꯊꯥ ꯈꯔꯗ ꯍꯦꯟꯅ TDS ꯀꯛꯄ ꯌꯥꯏ꯫"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "ꯍꯣꯡꯕ ꯁꯦꯂꯥꯔꯤ, ꯕꯦꯁꯤꯛ ꯁꯦꯂꯥꯔꯤ, PF, ꯚꯥꯔꯥ ꯅꯠꯇ꯭ꯔꯒ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ꯫ ꯃꯁꯤꯁꯤꯡ ꯑꯁꯤꯒꯤ ꯑꯃꯍꯦꯛꯇ ꯆꯥꯅꯔꯕꯗꯤ ꯍꯥꯡꯗꯣꯛꯎ",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "ꯑꯩꯒꯤ ꯄꯦꯁꯂꯤꯞꯒ ꯆꯡꯗꯝꯅꯕꯤꯌꯨ",
})
