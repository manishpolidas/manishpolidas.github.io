"""Manipuri page hi/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mni.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    title=f"ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯃꯤꯇꯩꯂꯣꯟꯗ, {Y} | {C.SITE_NAME}",
    desc="ꯆꯍꯤ ꯑꯃꯒꯤ ꯇꯦꯛꯁ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ ꯑꯗꯨꯒ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁꯒꯤ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯈꯨꯗꯤꯡꯃꯛ ꯀꯔꯝꯕ ꯃꯇꯝꯗ ꯀꯌꯥ ꯄꯤꯒꯗꯒꯦ, ꯑꯃꯁꯨꯡ ꯊꯦꯡꯅꯔꯕꯗꯤ 234Cꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯀꯌꯥ ꯑꯣꯏꯒꯅꯤ ꯌꯦꯡꯕꯤꯌꯨ꯫",
    blurb="ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁꯒꯤ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯈꯨꯗꯤꯡꯃꯛ, ꯃꯒꯤ ꯇꯔꯤꯛ ꯑꯃꯁꯨꯡ ꯊꯦꯡꯅꯔꯕꯗꯤ ꯏꯟꯇꯔꯦꯁꯠ꯫",
    h1="ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯆꯍꯤ ꯑꯃꯒꯤ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯀꯝꯗꯒꯤ ꯍꯤꯁꯥꯕ ꯇꯧꯕꯤꯌꯨ, ꯑꯗꯨꯒ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁꯒꯤ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯈꯨꯗꯤꯡꯃꯛ ꯀꯔꯝꯕ ꯃꯇꯝꯗ ꯀꯌꯥ ꯄꯤꯒꯗꯒꯦ, ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯀꯌꯥ ꯄꯤꯈꯔꯒꯦ, ꯑꯃꯁꯨꯡ ꯊꯦꯡꯅꯔꯕꯗꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯀꯌꯥ ꯑꯣꯏꯒꯅꯤ ꯌꯦꯡꯕꯤꯌꯨ꯫",
    small="ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁ ꯅꯍꯥꯛꯅ ꯈꯟꯕ ꯑꯗꯨ ꯆꯨꯝꯂꯦ ꯍꯥꯏꯅ ꯂꯧꯔꯤ; ꯏꯟꯀꯝ ꯍꯣꯡꯂꯗꯤ ꯑꯃꯨꯛ ꯍꯟꯅ ꯍꯤꯁꯥꯕ ꯇꯧꯗꯨꯅ ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯀꯗꯕ ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯍꯣꯡꯕꯤꯌꯨ꯫ " + SHORT,
    secs=[("ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠ ꯑꯃꯁꯨꯡ ꯇꯔꯤꯛꯁꯤꯡ", [
        "TDS ꯑꯃꯁꯨꯡ TCSꯒꯤ ꯃꯇꯨꯡꯗ ꯆꯍꯤꯒꯤ ꯇꯦꯛꯁ ₹10,000 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ ꯑꯣꯏꯔꯤꯕꯁꯤꯡꯅ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯄꯤꯒꯗꯕꯅꯤ꯫",
        "ꯏꯟꯁꯇꯣꯜꯃꯦꯟꯠꯁꯤꯡ 15 ꯖꯨꯟ (15%), 15 ꯁꯦꯞꯇꯦꯝꯕꯔ (45%), 15 ꯗꯤꯁꯦꯝꯕꯔ (75%) ꯑꯃꯁꯨꯡ 15 ꯃꯥꯔꯆ (100%) ꯐꯥꯎꯕ ꯑꯣꯏꯔꯦ꯫",
        "ꯕꯤꯖꯤꯅꯦꯁ ꯏꯟꯀꯝ ꯂꯩꯇꯕ ꯆꯍꯤ 60 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯕ ꯔꯦꯁꯤꯗꯦꯟꯠꯁꯤꯡꯅ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯄꯤꯒꯗꯕ ꯂꯩꯇꯦ꯫",
        "ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯏꯟꯀꯝ ꯂꯩꯕꯁꯤꯡꯅ ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ ꯄꯨꯝꯅꯃꯛ 15 ꯃꯥꯔꯆ ꯐꯥꯎꯕ ꯑꯃꯨꯛ ꯑꯃꯗ ꯄꯤꯕ ꯌꯥꯏ꯫"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "ꯏꯟꯀꯝ ꯇꯦꯛꯁꯀꯤ ꯏ-ꯐꯥꯏꯂꯤꯡ ꯄꯣꯔꯇꯜꯗ e-Pay Tax ꯍꯥꯡꯗꯣꯛꯎ꯫",
    "Pay, then keep the challan: you enter it in your return.":
        "ꯄꯤꯕꯤꯌꯨ, ꯑꯗꯨꯒ ꯆꯂꯥꯟ ꯊꯝꯕꯤꯌꯨ: ꯃꯁꯤ ꯔꯤꯇꯔꯟꯗ ꯏꯁꯤꯟꯒꯗꯕꯅꯤ꯫",
    "300, self-assessment tax":
        "300, ꯁꯦꯜꯐ-ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯇꯦꯛꯁ (self-assessment tax)",
    "100, advance tax":
        "100, ꯑꯦꯗꯚꯥꯟꯁ ꯇꯦꯛꯁ (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 ꯀꯔꯝꯅ ꯄꯤꯒꯗꯒꯦ"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "ꯆꯂꯥꯟ ITNS 280N, ꯇꯦꯛꯁ ꯆꯍꯤ $1 ꯑꯃꯁꯨꯡ ꯃꯥꯏꯅꯔ ꯍꯦꯗ (minor head) $2 ꯈꯟꯕꯤꯌꯨ꯫"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "ꯆꯂꯥꯟ ITNS 280N, ꯇꯦꯛꯁ ꯆꯍꯤ $1 ꯑꯃꯁꯨꯡ ꯃꯥꯏꯅꯔ ꯍꯦꯗ (minor head) $2 ꯈꯟꯕꯤꯌꯨ꯫ ꯏꯟꯇꯔꯦꯁꯠ $3 ꯍꯥꯞꯄꯤꯌꯨ: ꯑꯄꯨꯟꯕ $4꯫"),
]
