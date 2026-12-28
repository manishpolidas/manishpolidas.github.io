"""Manipuri page hi/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mni.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    title=f"HRA ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯃꯤꯇꯩꯂꯣꯟꯗ, {Y} | {C.SITE_NAME}",
    desc="ꯌꯨꯝ ꯚꯥꯔꯥ ꯑꯂꯥꯋꯦꯟꯁ (HRA)ꯒꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯁꯔꯨꯛ ꯍꯤꯁꯥꯕ ꯇꯧꯕꯤꯌꯨ: ꯉꯝꯈꯩ ꯑꯍꯨꯝꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ, ꯑꯃꯁꯨꯡ ꯑꯔꯤꯕ ꯑꯃꯁꯨꯡ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯃꯒꯤ ꯃꯍꯩ꯫",
    blurb="ꯌꯨꯝ ꯚꯥꯔꯥ ꯑꯂꯥꯋꯦꯟꯁ (HRA)ꯒꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯕ ꯁꯔꯨꯛ, ꯑꯃꯁꯨꯡ ꯃꯁꯤꯅ ꯀꯌꯥ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯟꯕꯒꯦ꯫",
    h1="HRA ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    lede="ꯕꯦꯁꯤꯛ ꯄꯦ, HRA ꯑꯃꯁꯨꯡ ꯚꯥꯔꯥ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯑꯗꯨꯒ ꯅꯍꯥꯛꯀꯤ ꯌꯨꯝ ꯚꯥꯔꯥ ꯑꯂꯥꯋꯦꯟꯁꯒꯤ ꯀꯌꯥ ꯁꯔꯨꯛ ꯇꯦꯛꯁ ꯂꯩꯇꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯃꯁꯤꯅ ꯀꯌꯥ ꯇꯦꯛꯁ ꯍꯟꯊꯍꯟꯕꯒꯦ ꯌꯦꯡꯕꯤꯌꯨ꯫",
    small="ꯁꯦꯂꯥꯔꯤ, HRA ꯑꯃꯁꯨꯡ ꯚꯥꯔꯥ ꯅꯍꯥꯛꯅ ꯄꯤꯕ ꯊꯥꯁꯤꯡꯗ ꯃꯅꯅ ꯌꯦꯟꯈꯠꯂꯤ ꯑꯃꯁꯨꯡ ꯅꯍꯥꯛ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯑꯣꯏꯔꯦ ꯍꯥꯏꯅ ꯂꯧꯔꯤ꯫ " + SHORT,
    secs=[("ꯉꯝꯈꯩ ꯑꯍꯨꯝ", [
        "ꯇꯦꯛꯁ ꯂꯩꯇꯕ HRA ꯑꯍꯨꯝ ꯑꯁꯤꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯑꯣꯏꯔꯦ: ꯅꯍꯥꯛꯅ ꯐꯡꯕ HRA; ꯚꯥꯔꯥꯗꯒꯤ ꯕꯦꯁꯤꯛ ꯄꯦ ꯑꯃꯁꯨꯡ DAꯒꯤ 10% ꯀꯛꯊꯣꯛꯄ; ꯑꯃꯁꯨꯡ ꯕꯦꯁꯤꯛ ꯄꯦ ꯑꯃꯁꯨꯡ DAꯒꯤ 50% (ꯃꯨꯝꯕꯥꯏ, ꯗꯤꯜꯂꯤ, ꯀꯣꯜꯀꯥꯇꯥ, ꯆꯦꯟꯅꯥꯏ, ꯕꯦꯉꯂꯨꯔꯨ, ꯍꯥꯏꯗꯔꯥꯕꯥꯗ, ꯄꯨꯅꯦ, ꯑꯍꯃꯦꯗꯥꯕꯥꯗꯇ) ꯅꯠꯇ꯭ꯔꯒ 40% (ꯑꯇꯣꯞꯄ ꯃꯐꯝꯗ).",
        "HRAꯒꯤ ꯑꯦꯛꯁꯦꯝꯁꯟ ꯑꯁꯤ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯈꯛ ꯐꯡꯂꯤ꯫",
        "ꯆꯍꯤ ꯑꯃꯗ ꯚꯥꯔꯥ ₹1 ꯂꯥꯈꯗꯒꯤ ꯍꯦꯟꯂꯕꯗꯤ ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯗ ꯌꯨꯝ ꯃꯄꯨꯒꯤ PAN ꯄꯤꯒꯗꯕꯅꯤ꯫",
        "ꯚꯥꯔꯥꯒꯤ ꯑꯦꯒꯔꯤꯃꯦꯟ ꯑꯃꯁꯨꯡ ꯚꯥꯔꯥꯒꯤ ꯔꯤꯁꯤꯠ ꯅꯠꯇ꯭ꯔꯒ ꯕ꯭ꯌꯥꯟꯛꯀꯤ ꯔꯦꯀꯣꯔꯗ ꯊꯝꯕꯤꯌꯨ꯫"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "ꯑꯔꯤꯕ ꯑꯃꯁꯨꯡ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ ꯆꯥꯡꯗꯝꯅꯕꯤꯌꯨ",
    "Needs your gross salary":
        "ꯅꯍꯥꯛꯀꯤ ꯑꯄꯨꯟꯕ ꯁꯦꯂꯥꯔꯤ ꯃꯊꯧ ꯇꯥꯏ",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, ꯍꯣꯡꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯆꯍꯤꯒꯤ ꯁꯔꯨꯛ ꯈꯔꯒꯤ ꯚꯥꯔꯥ, ꯑꯃꯁꯨꯡ ꯌꯨꯝꯒꯤ ꯃꯄꯨ ꯀꯅꯥꯅꯣ, ꯄ꯭ꯔꯨꯐ ꯂꯤꯁ꯭ꯇꯀꯤꯗꯃꯛ",
})
