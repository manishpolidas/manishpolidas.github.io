"""Manipuri page hi/old-vs-new/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

Y = C.TAX_YEAR

PAGE = dict(
    name="ꯑꯔꯤꯕ ꯑꯃꯁꯨꯡ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ",
    title=f"ꯑꯔꯤꯕ ꯑꯃꯁꯨꯡ ꯑꯅꯧꯕ ꯇꯦꯛꯁ ꯔꯦꯖꯤꯝ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ, {Y} | {C.SITE_NAME}",
    desc=f"ꯁꯦꯂꯥꯔꯤ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ ꯑꯗꯨꯒ {Y}ꯗ ꯑꯔꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯑꯅꯧꯕ ꯇꯦꯛꯁ ꯔꯦꯖꯤꯝ ꯀꯅꯥꯒꯤ ꯀꯌꯥ ꯍꯟꯊꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯗꯤꯗꯦꯛꯁꯟ ꯀꯌꯥ ꯑꯣꯏꯔꯕꯗꯤ ꯑꯔꯤꯕ ꯑꯗꯨ ꯍꯦꯟꯅ ꯐꯩ ꯌꯦꯡꯕꯤꯌꯨ꯫",
    blurb="ꯑꯔꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯑꯅꯧꯕ ꯇꯦꯛꯁ ꯔꯦꯖꯤꯝ: ꯅꯍꯥꯛꯀꯤꯗꯃꯛ ꯀꯅꯥꯗ ꯇꯦꯛꯁ ꯍꯟꯊꯕꯒꯦ꯫")

E, W, P = {}, {}, []
