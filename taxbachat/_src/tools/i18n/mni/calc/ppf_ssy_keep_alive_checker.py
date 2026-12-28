"""Manipuri page hi/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " ꯅꯨꯃꯤꯠ ꯈꯔ ꯃꯃꯡꯗ ꯄꯤꯕꯤꯌꯨ: 31 ꯃꯥꯔꯆꯀꯤ ꯃꯇꯨꯡꯗ ꯇꯧꯕ ꯗꯤꯄꯣꯖꯤꯠ ꯃꯇꯨꯡ ꯏꯟꯅ ꯂꯛꯀꯗꯕ ꯇꯦꯛꯁ ꯆꯍꯤꯗ ꯂꯧꯔꯤ꯫"

PAGE = dict(
    name="PPF ꯑꯃꯁꯨꯡ ꯁꯨꯀꯟꯌꯥ ꯑꯀꯥꯎꯟꯠ ꯆꯠꯂꯤꯕꯅ ꯊꯝꯕꯤꯌꯨ",
    title=f"PPF ꯑꯃꯁꯨꯡ ꯁꯨꯀꯟꯌꯥ ꯁꯝꯔꯤꯗꯙꯤ: 31 ꯃꯥꯔꯆꯀꯤ ꯃꯃꯡꯗ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯗꯤꯄꯣꯖꯤꯠ, ꯃꯤꯇꯩꯂꯣꯟꯗ | {C.SITE_NAME}",
    desc="PPF ꯅꯠꯇ꯭ꯔꯒ ꯁꯨꯀꯟꯌꯥ ꯁꯝꯔꯤꯗꯙꯤ ꯑꯀꯥꯎꯟꯠ ꯂꯦꯞꯈꯤꯗꯅꯕ 31 ꯃꯥꯔꯆ ꯐꯥꯎꯕ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕꯗꯤ ꯀꯌꯥ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯒꯗꯒꯦ, ꯑꯃꯁꯨꯡ ꯂꯦꯞꯈ꯭ꯔꯕ ꯑꯀꯥꯎꯟꯠ ꯑꯃꯨꯛ ꯍꯟꯅ ꯆꯠꯄꯤꯅꯕ ꯀꯌꯥ ꯃꯃꯜ ꯌꯥꯝꯒꯅꯤ꯫",
    blurb="31 ꯃꯥꯔꯆ ꯐꯥꯎꯕ PPF ꯑꯃꯁꯨꯡ ꯁꯨꯀꯟꯌꯥꯗ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯗꯤꯄꯣꯖꯤꯠ, ꯑꯃꯁꯨꯡ ꯂꯦꯞꯈ꯭ꯔꯕ ꯑꯀꯥꯎꯟꯠ ꯑꯃꯨꯛ ꯍꯟꯅ ꯆꯠꯄꯒꯤ ꯈꯔꯆ꯫",
    h1="31 ꯃꯥꯔꯆꯀꯤ ꯃꯃꯡꯗ ꯅꯍꯥꯛꯀꯤ PPF ꯑꯃꯁꯨꯡ ꯁꯨꯀꯟꯌꯥ ꯁꯝꯔꯤꯗꯙꯤ ꯑꯀꯥꯎꯟꯠ ꯆꯠꯂꯤꯕꯅ ꯊꯝꯕꯤꯌꯨ",
    lede=f"PPF ꯑꯀꯥꯎꯟꯠꯇ ꯇꯦꯛꯁ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕꯗꯤ {_inr(_KP['min'])} ꯑꯃꯁꯨꯡ ꯁꯨꯀꯟꯌꯥ ꯁꯝꯔꯤꯗꯙꯤ ꯑꯀꯥꯎꯟꯠꯇ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕꯗꯤ {_inr(_KS['min'])} ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯒꯗꯕꯅꯤ, ꯅꯠꯔꯒ ꯑꯀꯥꯎꯟꯠ ꯂꯦꯞꯂꯤ꯫ ꯅꯍꯥꯛꯀꯤ ꯑꯀꯥꯎꯟꯠꯁꯤꯡ ꯈꯟꯕꯤꯌꯨ ꯑꯗꯨꯒ ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯆꯍꯤꯁꯤꯡ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ: ꯆꯍꯤ ꯑꯁꯤꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯗꯤꯄꯣꯖꯤꯠ, ꯑꯀꯥꯎꯟꯠ ꯑꯃꯨꯛ ꯍꯟꯅ ꯆꯠꯄꯒꯤ ꯈꯔꯆ, ꯑꯃꯁꯨꯡ 31 ꯃꯥꯔꯆꯀꯤ ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔ ꯅꯤꯡꯁꯤꯡꯍꯟꯕ ꯎꯠꯂꯛꯀꯅꯤ꯫"
         ""
         "",
    small="ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕꯗꯒꯤ ꯍꯟꯊꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤꯕ ꯇꯦꯛꯁ ꯆꯍꯤ ꯑꯄꯨꯝꯕ (ꯑꯦꯞꯔꯤꯜꯗꯒꯤ ꯃꯥꯔꯆ ꯐꯥꯎꯕ) ꯂꯧꯔꯤ꯫ ꯃꯁꯤꯡꯁꯤꯡ ꯁ꯭ꯀꯤꯝꯁꯤꯡꯒꯤ ꯊꯣꯛꯈ꯭ꯔꯕ ꯅꯤꯌꯝꯁꯤꯡꯗꯒꯤꯅꯤ; ꯆꯨꯝꯕ ꯁꯦꯜ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯄꯣꯁꯠ ꯑꯣꯐꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯕ꯭ꯌꯥꯟꯛꯅ ꯑꯞꯂꯥꯏ ꯇꯧꯕ ꯃꯇꯝꯗ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ꯫ 31 ꯃꯥꯔꯆ ꯐꯥꯎꯕꯒꯤ ꯅꯨꯃꯤꯠꯁꯤꯡ ꯏꯟꯗꯤꯌꯥꯒꯤ ꯉꯁꯤꯒꯤ ꯇꯔꯤꯛꯗꯒꯤ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ꯫ "
          "" + SHORT,
    secs=[("ꯂꯃꯥꯏ ꯑꯁꯤꯒꯤ ꯅꯤꯌꯝꯁꯤꯡ", [
        f"ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯗꯤꯄꯣꯖꯤꯠ, ꯇꯦꯛꯁ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯇ: PPF {_inr(_KP['min'])}, ꯁꯨꯀꯟꯌꯥ ꯁꯝꯔꯤꯗꯙꯤ {_inr(_KS['min'])}. ꯇꯦꯛꯁ ꯆꯍꯤ ꯑꯃꯗ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯦꯟꯕ: PPF {_inr(_KP['max'])}, ꯁꯨꯀꯟꯌꯥ {_inr(_KS['max'])}.",
        "ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯑꯗꯨ ꯊꯗꯣꯛꯂꯕꯗꯤ PPF ꯑꯀꯥꯎꯟꯠ “ꯂꯦꯞꯈ꯭ꯔꯦ” (discontinued) ꯑꯣꯏ: ꯑꯃꯨꯛ ꯍꯟꯅ ꯆꯠꯄ ꯐꯥꯎꯕ ꯂꯣꯟ ꯅꯠꯇ꯭ꯔꯒ ꯁꯔꯨꯛ ꯈꯔ ꯂꯧꯊꯣꯛꯄ ꯌꯥꯗꯦ꯫ ꯁꯨꯀꯟꯌꯥ ꯑꯀꯥꯎꯟꯠ “ꯗꯤꯐꯣꯜꯠ” (under default) ꯑꯣꯏ꯫",
        f"ꯃꯦꯠꯌꯨꯔ ꯑꯣꯏꯗꯔꯤꯉꯩꯗ PPF ꯑꯃꯨꯛ ꯍꯟꯅ ꯆꯠꯄꯤꯌꯨ: ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ {_inr(_KP['min'])}, ꯑꯃꯁꯨꯡ {_inr(_KP['fee'])}ꯒꯤ ꯐꯤ꯫",
        f"ꯑꯀꯥꯎꯟꯠ ꯍꯡꯗꯣꯛꯈꯤꯕꯗꯒꯤ ꯆꯍꯤ {_KS['payYears']}ꯒꯤ ꯃꯅꯨꯡꯗ ꯁꯨꯀꯟꯌꯥ ꯔꯦꯒꯨꯂꯔ ꯇꯧꯕꯤꯌꯨ: ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ {_inr(_KS['min'])} ꯑꯃꯁꯨꯡ ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ "
        f"{_inr(_KS['penalty'])} ꯄꯦꯅꯜꯇꯤ꯫",
        f"ꯃꯁꯤ ꯊꯗꯣꯛꯂꯕꯁꯨ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯔꯕ ꯁꯦꯜꯗ ꯏꯟꯇꯔꯦꯁꯠ ꯐꯡꯗꯨꯅꯅꯤ꯫ ꯑꯗꯨꯕꯨ PPF ꯃꯦꯠꯌꯨꯔ ꯑꯣꯏꯗꯨꯅ ꯂꯦꯞꯈꯤꯗꯔꯤꯐꯥꯎꯕ ꯅꯍꯥꯛꯅ ꯑꯇꯣꯞꯄ PPF ꯑꯀꯥꯎꯟꯠ ꯍꯡꯗꯣꯛꯄ ꯌꯥꯗꯦ, ꯑꯗꯨꯒ ꯁꯨꯀꯟꯌꯥ "
        f"ꯆꯍꯤ {_KS['payYears']}ꯒꯤ ꯃꯇꯨꯡꯗ ꯔꯦꯒꯨꯂꯔ ꯇꯧꯕ ꯌꯥꯗꯦ꯫"]),
          ("PPFꯒꯤ ₹50ꯒꯤ ꯐꯤ ꯑꯃꯨꯛ ꯑꯃ ꯅꯠꯇ꯭ꯔꯒ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛ?", [
        "PPF ꯁ꯭ꯀꯤꯝ, 2019ꯅ ꯍꯥꯏꯕꯗꯤ ꯂꯦꯞꯈ꯭ꯔꯕ ꯑꯀꯥꯎꯟꯠ ꯃꯦꯠꯌꯨꯔꯤꯇꯤ ꯃꯇꯝꯒꯤ ꯃꯅꯨꯡꯗ ꯔꯨꯄꯤꯌ ꯌꯥꯡꯈꯩꯒꯤ ꯐꯤ ꯑꯃꯁꯨꯡ ꯗꯤꯐꯣꯜꯠ ꯑꯣꯏꯈꯤꯕ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯔꯨꯄꯤꯌ ꯆꯃꯉꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯗꯤꯄꯣꯖꯤꯠꯀꯤ ꯂꯦꯝꯂꯤꯕꯒ ꯂꯣꯏꯅ ꯑꯃꯨꯛ ꯍꯟꯅ ꯆꯠꯄ ꯌꯥꯏ꯫",
        f"ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ {_inr(_KP['min'])} ꯑꯗꯨ ꯃꯌꯦꯛ ꯁꯦꯟꯒꯤ꯫ {_inr(_KP['fee'])}ꯒꯤ ꯐꯤ ꯑꯗꯨ ꯑꯃꯨꯛ ꯑꯃ ꯅꯠꯇ꯭ꯔꯒ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯅꯤ ꯍꯥꯏꯕ ꯋꯍꯩꯗꯒꯤ ꯃꯌꯦꯛ ꯁꯦꯡꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯗꯤꯄꯣꯖꯤꯠ ꯎꯠꯂꯤ "
        "ꯑꯗꯨꯕꯨ PPFꯒꯤ ꯑꯄꯨꯟꯕ ꯎꯠꯇꯦ: ꯐꯤ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯄꯣꯁꯠ ꯑꯣꯐꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯕ꯭ꯌꯥꯟꯛꯇ ꯍꯡꯕꯤꯌꯨ꯫",
        "ꯁꯨꯀꯟꯌꯥ ꯁꯝꯔꯤꯗꯙꯤꯒꯤ ꯋꯍꯩ ꯃꯌꯦꯛ ꯁꯦꯟꯒꯤ: ꯗꯤꯐꯣꯜꯠ ꯑꯣꯏꯈꯤꯕ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯔꯨꯄꯤꯌ ꯌꯥꯡꯈꯩꯒꯤ ꯄꯦꯅꯜꯇꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯒꯤ ꯑꯄꯨꯟꯕ ꯎꯠꯂꯤ꯫",
        "ꯑꯀꯥꯎꯟꯠ ꯂꯩꯕ ꯄꯣꯁꯠ ꯑꯣꯐꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯕ꯭ꯌꯥꯟꯛꯇ ꯃꯃꯒ ꯂꯣꯏꯅ ꯏꯈꯤꯕ ꯑꯞꯂꯤꯀꯦꯁꯟꯒ ꯂꯣꯏꯅ ꯁꯦꯜ ꯄꯤꯕꯤꯌꯨ꯫ ꯄꯤꯗꯔꯤꯉꯩꯗ ꯃꯈꯣꯏꯒ ꯁꯦꯜ ꯑꯗꯨ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫"])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "ꯑꯃꯨꯛ ꯍꯟꯅ ꯆꯠꯄꯤꯅꯕ ꯀꯔꯤ ꯑꯃꯇ ꯂꯩꯇꯦ꯫ "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "ꯑꯩꯒꯤ PPF ꯑꯀꯥꯎꯟꯠ ꯂꯩ",
    "PPF: tax years with no deposit": "PPF: ꯗꯤꯄꯣꯖꯤꯠ ꯂꯩꯇꯕ ꯇꯦꯛꯁ ꯆꯍꯤꯁꯤꯡ",
    "Sukanya Samriddhi": "ꯁꯨꯀꯟꯌꯥ ꯁꯝꯔꯤꯗꯙꯤ",
    "I have a Sukanya Samriddhi account": "ꯑꯩꯒꯤ ꯁꯨꯀꯟꯌꯥ ꯁꯝꯔꯤꯗꯙꯤ ꯑꯀꯥꯎꯟꯠ ꯂꯩ",
    "Sukanya: tax years with no deposit": "ꯁꯨꯀꯟꯌꯥ: ꯗꯤꯄꯣꯖꯤꯠ ꯂꯩꯇꯕ ꯇꯦꯛꯁ ꯆꯍꯤꯁꯤꯡ",
    "Full years since the account was opened": "ꯑꯀꯥꯎꯟꯠ ꯍꯡꯗꯣꯛꯈꯤꯕꯗꯒꯤ ꯃꯄꯨꯡ ꯐꯥꯎꯕ ꯆꯍꯤꯁꯤꯡ",
    "From the passbook. Needed if you missed a year": "ꯄꯥꯁꯕꯨꯛꯇ ꯌꯦꯡꯕꯤꯌꯨ꯫ ꯆꯍꯤ ꯑꯃ ꯊꯗꯣꯛꯈ꯭ꯔꯕꯗꯤ ꯃꯊꯧ ꯇꯥꯏ",
    "What to pay by 31 March": "31 ꯃꯥꯔꯆ ꯐꯥꯎꯕ ꯀꯔꯤ ꯄꯤꯒꯗꯒꯦ",
    "PPF calculator": "PPF ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ", "Sukanya Samriddhi calculator": "ꯁꯨꯀꯟꯌꯥ ꯁꯝꯔꯤꯗꯙꯤ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    "Track when each account matures": "ꯑꯀꯥꯎꯟꯠ ꯈꯨꯗꯤꯡꯃꯛ ꯀꯔꯝꯕ ꯃꯇꯝꯗ ꯃꯦꯠꯌꯨꯔ ꯑꯣꯏꯒꯅꯤ ꯌꯦꯡꯕꯤꯌꯨ",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "ꯍꯧꯔꯛꯄꯤꯅꯕ PPF ꯅꯠꯇ꯭ꯔꯒ ꯁꯨꯀꯟꯌꯥ ꯁꯝꯔꯤꯗꯙꯤ ꯈꯟꯕꯤꯌꯨ꯫",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "ꯁꯨꯀꯟꯌꯥ: ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯆꯍꯤꯁꯤꯡ ꯑꯀꯥꯎꯟꯠ ꯍꯡꯗꯣꯛꯈꯤꯕꯗꯒꯤ ꯃꯄꯨꯡ ꯐꯥꯎꯕ ꯆꯍꯤꯁꯤꯡꯗꯒꯤ ꯍꯦꯟꯕ ꯌꯥꯗꯦ꯫",
    "PPF: revival fee": "PPF: ꯑꯃꯨꯛ ꯍꯟꯅ ꯆꯠꯄꯒꯤ ꯐꯤ", "PPF: total to revive": "PPF: ꯑꯃꯨꯛ ꯍꯟꯅ ꯆꯠꯄꯒꯤ ꯑꯄꯨꯟꯕ",
    "Ask your post office or bank": "ꯅꯍꯥꯛꯀꯤ ꯄꯣꯁꯠ ꯑꯣꯐꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯕ꯭ꯌꯥꯟꯛꯇ ꯍꯡꯕꯤꯌꯨ",
    "Sukanya: to regularise": "ꯁꯨꯀꯟꯌꯥ: ꯔꯦꯒꯨꯂꯔ ꯇꯧꯅꯕ",
    "Sukanya: deposits": "ꯁꯨꯀꯟꯌꯥ: ꯗꯤꯄꯣꯖꯤꯠ", "Sukanya: missed years": "ꯁꯨꯀꯟꯌꯥ: ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯆꯍꯤꯁꯤꯡ",
    "Can’t be regularised now": "ꯍꯧꯖꯤꯛ ꯔꯦꯒꯨꯂꯔ ꯇꯧꯕ ꯌꯥꯗꯦ",
    "PPF missed deposits": "PPFꯒꯤ ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯗꯤꯄꯣꯖꯤꯠ", "Sukanya missed deposits": "ꯁꯨꯀꯟꯌꯥꯒꯤ ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯗꯤꯄꯣꯖꯤꯠ", "Sukanya penalty": "ꯁꯨꯀꯟꯌꯥ ꯄꯦꯅꯜꯇꯤ",
    "To regularise": "ꯔꯦꯒꯨꯂꯔ ꯇꯧꯅꯕ", "Missed deposits + penalty": "ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯗꯤꯄꯣꯖꯤꯠ + ꯄꯦꯅꯜꯇꯤ",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "ꯆꯨꯝꯕ ꯁꯦꯜ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯄꯣꯁꯠ ꯑꯣꯐꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯕ꯭ꯌꯥꯟꯛꯅ ꯑꯞꯂꯥꯏ ꯇꯧꯕ ꯃꯇꯝꯗ ꯍꯤꯁꯥꯕ ꯇꯧꯔꯤ; ꯄꯤꯗꯔꯤꯉꯩꯗ ꯃꯈꯣꯏꯗ ꯍꯡꯕꯤꯌꯨ꯫",
    "Add a 31 March reminder to my calendar": "31 ꯃꯥꯔꯆꯀꯤ ꯅꯤꯡꯁꯤꯡꯍꯟꯕ ꯑꯩꯒꯤ ꯀ꯭ꯌꯥꯂꯦꯟꯗꯔꯗ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ",
    "Nothing to revive.": "ꯑꯃꯨꯛ ꯍꯟꯅ ꯆꯠꯄꯤꯅꯕ ꯀꯔꯤ ꯑꯃꯇ ꯂꯩꯇꯦ꯫",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "$1ꯗꯒꯤ ꯍꯟꯊꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤꯕ ꯃꯃꯡꯀꯤ ꯆꯍꯤꯁꯤꯡ (ꯑꯦꯞꯔꯤꯜꯗꯒꯤ ꯃꯥꯔꯆ ꯐꯥꯎꯕ). ꯂꯩꯇꯕꯗꯤ 0. ꯆꯍꯤ ꯑꯁꯤ ꯂꯧꯒꯅꯨ"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "$1ꯗꯒꯤ ꯍꯟꯊꯅ ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯈꯤꯕ ꯃꯃꯡꯀꯤ ꯆꯍꯤꯁꯤꯡ꯫ ꯂꯩꯇꯕꯗꯤ 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 ꯐꯥꯎꯕ: $2; $3."),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 ꯐꯥꯎꯕ: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 ꯐꯥꯎꯕ: $2."),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 ꯐꯥꯎꯕ: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕꯗꯤ $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: ꯆꯍꯤ ꯑꯁꯤꯒꯤ $1$2$3, ꯑꯃꯁꯨꯡ ꯑꯀꯥꯎꯟꯠ ꯑꯃꯨꯛ ꯍꯟꯅ ꯆꯠꯄꯤꯅꯕ $4ꯒꯤ ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯗꯤꯄꯣꯖꯤꯠ ꯑꯃꯁꯨꯡ ꯐꯤ"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "ꯁꯨꯀꯟꯌꯥ: ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕꯗꯤ $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "ꯁꯨꯀꯟꯌꯥ: $1$2$3, ꯃꯁꯤꯅ ꯊꯗꯣꯛꯈ꯭ꯔꯕ $4 ꯔꯦꯒꯨꯂꯔ ꯇꯧꯔꯤ"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "ꯁꯨꯀꯟꯌꯥ: ꯊꯗꯣꯛꯈ꯭ꯔꯕ $1 $2ꯍꯧꯖꯤꯛ ꯔꯦꯒꯨꯂꯔ ꯇꯧꯕ ꯌꯥꯗꯦ$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "ꯁꯨꯀꯟꯌꯥ: $1ꯄꯤꯒꯗꯕ ꯂꯩꯇꯦ$2, ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯕ ꯃꯇꯝ ꯂꯣꯏꯔꯦ"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ꯇꯔꯤꯛ ꯑꯁꯤ ꯅꯨꯃꯤꯠ $2 ꯂꯩꯔꯦ꯫" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ꯇꯔꯤꯛ ꯑꯁꯤ ꯍꯌꯦꯡ ꯑꯣꯏꯔꯦ꯫" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ꯇꯔꯤꯛ ꯑꯁꯤ ꯉꯁꯤꯅꯤ꯫" + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1ꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯗꯤꯄꯣꯖꯤꯠ"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "ꯁꯨꯀꯟꯌꯥ: $1ꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯗꯤꯄꯣꯖꯤꯠ"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯗꯤꯄꯣꯖꯤꯠ, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "ꯁꯨꯀꯟꯌꯥ: ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯗꯤꯄꯣꯖꯤꯠ, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "ꯁꯨꯀꯟꯌꯥ: ꯄꯦꯅꯜꯇꯤ, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "ꯁꯨꯀꯟꯌꯥ: $1 ꯐꯥꯎꯕꯒꯤ ꯑꯄꯨꯟꯕ"),
    (r"^Total by " + D + r"$", "$1 ꯐꯥꯎꯕꯒꯤ ꯑꯄꯨꯟꯕ"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "ꯔꯦꯒꯨꯂꯔ ꯇꯧꯅꯕ + $2ꯒꯤꯗꯃꯛ $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, ꯑꯃꯨꯛ ꯑꯃ ꯅꯠꯇ꯭ꯔꯒ ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤꯗꯃꯛ: ꯅꯍꯥꯛꯀꯤ ꯄꯣꯁꯠ ꯑꯣꯐꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯕ꯭ꯌꯥꯟꯛꯇ ꯍꯡꯕꯤꯌꯨ"),
    (r"^None: deposits stop (\d+) years after opening$", "ꯂꯩꯇꯦ: ꯑꯀꯥꯎꯟꯠ ꯍꯡꯗꯣꯛꯈꯤꯕꯗꯒꯤ ꯆꯍꯤ $1ꯒꯤ ꯃꯇꯨꯡꯗ ꯗꯤꯄꯣꯖꯤꯠ ꯂꯦꯞꯂꯦ"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: ꯁ꯭ꯀꯤꯝꯅ ꯍꯥꯏꯕꯗꯤ ꯑꯀꯥꯎꯟꯠ ꯑꯃꯨꯛ ꯍꯟꯅ ꯆꯠꯄꯤꯅꯕ “ꯔꯨꯄꯤꯌ ꯌꯥꯡꯈꯩꯒꯤ ꯐꯤ ꯑꯃꯁꯨꯡ ꯗꯤꯐꯣꯜꯠ ꯑꯣꯏꯈꯤꯕ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯔꯨꯄꯤꯌ ꯆꯃꯉꯒꯤ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯗꯤꯄꯣꯖꯤꯠꯀꯤ ꯂꯦꯝꯂꯤꯕ” ꯃꯊꯧ ꯇꯥꯏ꯫ "
     "$1 ꯑꯗꯨ ꯑꯃꯨꯛ ꯑꯃ ꯅꯠꯇ꯭ꯔꯒ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯅꯤ ꯍꯥꯏꯕ ꯃꯌꯦꯛ ꯁꯦꯡꯅ ꯍꯥꯏꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯁꯤꯗ PPFꯒꯤ ꯑꯄꯨꯟꯕ ꯎꯠꯇꯦ꯫ ꯅꯍꯥꯛꯀꯤ ꯄꯣꯁꯠ ꯑꯣꯐꯤꯁ ꯅꯠꯇ꯭ꯔꯒ ꯕ꯭ꯌꯥꯟꯛꯇ ꯍꯡꯕꯤꯌꯨ, ꯑꯗꯨꯒ ꯑꯀꯥꯎꯟꯠ ꯃꯦꯠꯌꯨꯔ ꯑꯣꯏꯗꯔꯤꯉꯩꯗ ꯑꯃꯨꯛ ꯍꯟꯅ ꯆꯠꯄꯤꯌꯨ꯫"),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "ꯁꯨꯀꯟꯌꯥꯗ ꯑꯀꯥꯎꯟꯠ ꯍꯡꯗꯣꯛꯈꯤꯕꯗꯒꯤ ꯆꯍꯤ $1 ꯐꯥꯎꯕ ꯗꯤꯄꯣꯖꯤꯠ ꯂꯧꯔꯤ; ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯆꯍꯤ ꯑꯗꯨ ꯆꯍꯤ $2ꯒꯤ ꯃꯅꯨꯡꯗ ꯈꯛ ꯔꯦꯒꯨꯂꯔ ꯇꯧꯕ ꯌꯥꯏ꯫"),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "ꯗꯤꯐꯣꯜꯠ ꯑꯣꯏꯔꯕ ꯁꯨꯀꯟꯌꯥ ꯑꯀꯥꯎꯟꯠ ꯍꯡꯗꯣꯛꯈꯤꯕꯗꯒꯤ ꯆꯍꯤ $1ꯒꯤ ꯃꯅꯨꯡꯗ ꯔꯦꯒꯨꯂꯔ ꯇꯧꯗꯔꯕꯗꯤ ꯃꯇꯨꯡꯗ ꯔꯦꯒꯨꯂꯔ ꯇꯧꯕ ꯌꯥꯗꯦ꯫ ꯗꯤꯐꯣꯜꯠ ꯃꯃꯡꯀꯤ ꯗꯤꯄꯣꯖꯤꯠ ꯌꯥꯎꯅ ꯁꯦꯜ ꯄꯨꯝꯅꯃꯛꯇ ꯑꯀꯥꯎꯟꯠ ꯂꯦꯞꯐꯥꯎꯕ ꯁ꯭ꯀꯤꯝꯒꯤ ꯔꯦꯠꯇ ꯏꯟꯇꯔꯦꯁꯠ ꯐꯡꯗꯨꯅꯅꯤ꯫"),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "ꯇꯦꯛꯁ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯑꯄꯨꯟꯕ ꯗꯤꯄꯣꯖꯤꯠ, ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯆꯍꯤꯁꯤꯡꯒꯤ ꯗꯤꯄꯣꯖꯤꯠ ꯌꯥꯎꯅ, ꯁ꯭ꯀꯤꯝ ꯈꯨꯗꯤꯡꯃꯛꯇ $1ꯒꯤ ꯃꯅꯨꯡꯗ ꯂꯩꯔꯤ꯫"),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯇꯦꯛꯁ ꯆꯍꯤꯁꯤꯡ 0ꯗꯒꯤ $1 ꯐꯥꯎꯕꯒꯤ ꯃꯄꯨꯡ ꯃꯁꯤꯡ ꯑꯣꯏꯅ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫"),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "ꯁꯨꯀꯟꯌꯥ: ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯇꯦꯛꯁ ꯆꯍꯤꯁꯤꯡ 0ꯗꯒꯤ $1 ꯐꯥꯎꯕꯒꯤ ꯃꯄꯨꯡ ꯃꯁꯤꯡ ꯑꯣꯏꯅ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫"),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "ꯁꯨꯀꯟꯌꯥ: ꯑꯀꯥꯎꯟꯠ ꯍꯡꯗꯣꯛꯈꯤꯕꯗꯒꯤ ꯃꯄꯨꯡ ꯐꯥꯎꯕ ꯆꯍꯤꯁꯤꯡ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, 0ꯗꯒꯤ $1 ꯐꯥꯎꯕ꯫"),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "ꯁꯨꯀꯟꯌꯥ: ꯑꯀꯥꯎꯟꯠ ꯍꯡꯗꯣꯛꯈꯤꯕꯗꯒꯤ ꯃꯄꯨꯡ ꯐꯥꯎꯕ ꯆꯍꯤꯁꯤꯡ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯊꯗꯣꯛꯈ꯭ꯔꯕ ꯆꯍꯤ ꯑꯗꯨ ꯑꯀꯥꯎꯟꯠ ꯍꯡꯗꯣꯛꯈꯤꯕꯗꯒꯤ ꯆꯍꯤ $1ꯒꯤ ꯃꯅꯨꯡꯗ ꯈꯛ ꯆꯨꯝꯍꯟꯕ ꯌꯥꯏ꯫"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯗꯤꯄꯣꯖꯤꯠ",
    "PPF: still due":
        "PPF: ꯍꯧꯖꯤꯛꯁꯨ ꯄꯤꯕ ꯂꯩꯔꯤꯕ",
    "Sukanya: paid in so far":
        "ꯁꯨꯀꯟꯌꯥ: ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯗꯤꯄꯣꯖꯤꯠ",
    "Sukanya: still due":
        "ꯁꯨꯀꯟꯌꯥ: ꯍꯧꯖꯤꯛꯁꯨ ꯄꯤꯕ ꯂꯩꯔꯤꯕ",
})
