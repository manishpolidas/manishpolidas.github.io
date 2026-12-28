"""Manipuri page hi/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mni.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 ꯃꯥꯔꯆꯀꯤ ꯃꯃꯡꯗ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯟꯕ",
    title=f"31 ꯃꯥꯔꯆꯀꯤ ꯃꯃꯡꯗ 80C ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯟꯕ, ꯃꯤꯇꯩꯂꯣꯟꯗ | {C.SITE_NAME}",
    desc="80C, 80D ꯑꯃꯁꯨꯡ NPSꯇ ꯍꯧꯖꯤꯛ ꯀꯌꯥ ꯉꯝꯈꯩ ꯂꯦꯝꯂꯤꯕꯒꯦ, ꯄꯤꯗꯔꯕꯗꯤ ꯀꯌꯥ ꯇꯦꯛꯁ ꯃꯡꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯄꯤꯕ ꯑꯗꯨ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯀꯥꯅꯕ ꯂꯩꯕꯔ ꯌꯦꯡꯕꯤꯌꯨ꯫",
    blurb="80C, 80D ꯑꯃꯁꯨꯡ NPSꯇ ꯂꯦꯝꯂꯤꯕ ꯉꯝꯈꯩ, ꯑꯃꯁꯨꯡ ꯄꯤꯗꯔꯕꯗꯤ ꯇꯦꯛꯁ ꯃꯡꯕ꯫",
    h1="31 ꯃꯥꯔꯆꯀꯤ ꯃꯃꯡꯗ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯟꯕ (80C ꯌꯥꯎꯅ)",
    lede=f"ꯇꯦꯛꯁ ꯆꯍꯤ {Y}ꯒꯤꯗꯃꯛ ꯍꯧꯈꯔꯒ ꯏꯟꯚꯦꯁꯠ ꯇꯧꯈꯔꯕ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯉꯝꯈꯩ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯂꯦꯝꯂꯤꯕ, ꯑꯍꯥꯡꯕ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯇꯦꯛꯁ ꯃꯡꯕ, ꯑꯃꯁꯨꯡ ꯃꯁꯤꯁꯤꯡ ꯊꯜꯂꯕꯅ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ ꯇꯁꯦꯡꯅ ꯍꯦꯟꯅ ꯐꯩ ꯑꯣꯏꯕꯔ ꯎꯠꯂꯤ꯫",
    small=f"ꯁꯦꯂꯥꯔꯤ ꯏꯟꯀꯝ ꯂꯩꯕ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯃꯤ ꯑꯃꯒꯤꯗꯃꯛ, ꯇꯦꯛꯁ ꯆꯍꯤ {Y}. ꯅꯨꯃꯤꯠꯁꯤꯡ ꯅꯍꯥꯛꯀꯤ ꯗꯤꯚꯥꯏꯁꯀꯤ ꯇꯔꯤꯛꯗꯒꯤ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ꯫ " + SHORT,
    secs=[("ꯈꯡꯖꯤꯟꯕꯤꯌꯨ", [
        "80Cꯒꯤ ꯉꯝꯈꯩ ₹1.5 ꯂꯥꯈ ꯑꯣꯏꯔꯦ ꯑꯗꯨꯒ ꯃꯁꯤꯗ EPF, PPF, ELSS, ꯂꯥꯏꯐ ꯏꯟꯁꯨꯔꯦꯟꯁ, ꯑꯉꯡꯁꯤꯡꯒꯤ ꯇ꯭ꯌꯨꯁꯟ ꯐꯤ ꯑꯃꯁꯨꯡ ꯌꯨꯝ ꯂꯣꯟꯒꯤ ꯄ꯭ꯔꯤꯟꯁꯤꯄꯜ ꯂꯧꯔꯤ꯫ 80D ꯑꯃꯁꯨꯡ NPSꯒꯤ ꯉꯝꯈꯩ ꯇꯣꯉꯥꯟ꯫",
        "ꯗꯤꯗꯦꯛꯁꯟ ꯑꯁꯤꯁꯤꯡ ꯄꯨꯝꯅꯃꯛ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯈꯛ ꯐꯡꯂꯤ꯫ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯇꯦꯛꯁ ꯍꯟꯊꯕꯗꯤ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯟꯅꯕ ꯈꯛ ꯏꯟꯚꯦꯁꯠ ꯇꯧꯕꯒꯤ ꯀꯥꯅꯕ ꯂꯩꯇꯦ꯫",
        "ꯅꯍꯥꯛꯅ ꯈꯥꯡꯕ ꯉꯝꯗꯕ ꯂꯣꯛ-ꯏꯟ ꯂꯩꯕ ꯏꯟꯚꯦꯁꯠꯃꯦꯟꯠ ꯇꯦꯛꯁ ꯈꯛꯀꯤꯗꯃꯛ ꯇꯧꯒꯅꯨ꯫"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, ꯌꯨꯝꯒꯤ ꯂꯣꯟ, ꯍꯦꯜꯊ ꯄ꯭ꯔꯤꯃꯤꯌꯝ, NPS, ꯆꯍꯤ꯫ ꯃꯁꯤꯁꯤꯡ ꯑꯁꯤꯒꯤ ꯑꯃꯍꯦꯛꯇꯅ ꯄꯥꯎꯈꯨꯝ ꯍꯣꯡꯍꯟꯕ ꯌꯥꯏ",
})
