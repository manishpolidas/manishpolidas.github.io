"""Santali page sat/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="ᱵᱟᱠᱤ ᱵᱷᱟᱲᱟ ᱨᱮ ᱴᱮᱠᱥ".format(P=_P, K=_K),
    title="ᱵᱟᱠᱤ ᱵᱷᱟᱲᱟ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ (ᱫᱷᱟᱨᱟ 23, ᱢᱟᱨᱮ 25A), ᱥᱟᱱᱛᱟᱲᱤ ᱨᱮ".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="ᱵᱷᱟᱲᱟ ᱦᱚᱲ ᱴᱷᱮᱱ ᱠᱷᱚᱱ ᱢᱟᱨᱮ ᱵᱟᱠᱤ ᱵᱷᱟᱲᱟ ᱥᱮ ᱵᱟᱝ ᱧᱟᱢ ᱵᱷᱟᱲᱟ ᱨᱩᱣᱟᱹᱲ ᱧᱟᱢᱠᱮᱫᱟ? ᱥᱚᱡᱷᱮ {P} ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ {K} ᱦᱟᱹᱴᱤᱧ ᱟᱨ ᱵᱟᱨᱭᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱧᱮᱞ ᱢᱮ᱾".format(P=_P, K=_K),
    blurb="ᱢᱟᱨᱮ ᱵᱟᱠᱤ ᱥᱮ ᱵᱟᱝ ᱧᱟᱢ ᱵᱷᱟᱲᱟ ᱧᱟᱢᱠᱮᱫᱟ? {P} ᱠᱟᱴᱟᱣ ᱠᱟᱛᱮ ᱴᱮᱠᱥ ᱦᱟᱹᱴᱤᱧ ᱟᱨ ᱯᱚᱨᱛᱤ ᱨᱤᱡᱤᱢ ᱨᱮ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱧᱮᱞ ᱢᱮ᱾".format(P=_P, K=_K),
    h1="ᱵᱟᱠᱤ ᱵᱷᱟᱲᱟ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ".format(P=_P, K=_K),
    lede="ᱚᱠᱟ ᱚᱲᱟᱜ ᱢᱟᱹᱞᱤᱠ ᱢᱟᱨᱮ ᱵᱷᱟᱲᱟ ᱫᱮᱨᱤ ᱛᱮ ᱧᱟᱢᱮᱫ ᱠᱚ ᱞᱟᱹᱜᱤᱫ: ᱵᱷᱟᱲᱟ ᱦᱤᱡᱩᱜ ᱥᱮ ᱞᱟᱹᱲᱦᱟᱹᱭ ᱛᱟᱭᱚᱢ ᱵᱟᱠᱤ, ᱥᱮ ᱵᱟᱝ ᱧᱟᱢᱚᱜ ᱢᱮᱱᱛᱮ ᱵᱟᱹᱜᱤ ᱟᱠᱟᱱ ᱟᱨ ᱛᱟᱭᱚᱢ ᱛᱮ ᱧᱟᱢᱟᱠᱟᱱ ᱵᱷᱟᱲᱟ᱾ ᱴᱟᱠᱟ ᱟᱨ ᱟᱢᱟᱜ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ ᱚᱞ ᱢᱮ, ᱟᱨ ᱡᱟᱦᱟᱸᱱ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ ᱟᱨ ᱯᱚᱨᱛᱤ ᱨᱤᱡᱤᱢ ᱨᱮ ᱡᱟᱦᱟᱸᱱ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱦᱩᱭᱩᱜᱼᱟ ᱧᱮᱞ ᱢᱮ᱾".format(P=_P, K=_K),
    small="ᱚᱠᱟ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱨᱮ ᱴᱟᱠᱟ ᱧᱟᱢᱠᱮᱫᱟ ᱚᱱᱟ ᱥᱮᱨᱢᱟ ᱨᱮ ᱜᱮ ᱱᱚᱣᱟ ᱴᱟᱠᱟ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱼᱟ, ᱚᱲᱟᱜ ᱥᱚᱢᱯᱚᱛᱤ ᱠᱷᱚᱱ ᱟᱨᱡᱟᱣ ᱞᱮᱠᱟ, ᱥᱚᱡᱷᱮ {P} ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ (ᱫᱷᱟᱨᱟ 23)᱾ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱫᱚ ᱱᱚᱣᱟ ᱴᱟᱠᱟ ᱥᱟᱶ ᱟᱨ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱯᱷᱚᱨᱚᱠ, ᱨᱤᱵᱮᱴ, ᱥᱟᱨᱪᱟᱨᱡ ᱟᱨ ᱥᱮᱥ ᱥᱮᱞᱮᱫ ᱠᱟᱛᱮ᱾".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("ᱞᱮᱠᱷᱟ ᱪᱮᱛ ᱞᱮᱠᱟ ᱦᱩᱭᱩᱜᱼᱟ", [
            "ᱵᱟᱠᱤ ᱵᱷᱟᱲᱟ, ᱥᱮ ᱛᱟᱭᱚᱢ ᱛᱮ ᱧᱟᱢᱟᱠᱟᱱ ᱵᱟᱝ ᱧᱟᱢ ᱵᱷᱟᱲᱟ, ᱚᱠᱟ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱨᱮ ᱴᱟᱠᱟ ᱧᱟᱢᱠᱮᱫᱟ ᱚᱱᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱠᱟᱱᱟ, ᱵᱷᱟᱲᱟ ᱚᱠᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱛᱟᱦᱮᱸᱠᱟᱱᱟ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱫᱚ ᱵᱟᱝ (ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱤᱱ, 2025 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 23(1), ᱢᱟᱨᱮ 25A)᱾".format(P=_P, K=_K),
            "ᱡᱟᱦᱟᱱ ᱵᱤᱞ ᱵᱟᱹᱱᱩᱜ ᱛᱮ {P} ᱠᱟᱴᱟᱣᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 23(3)); ᱮᱴᱟᱜ ᱡᱟᱦᱟᱱ ᱦᱚ ᱵᱟᱝ ᱠᱟᱴᱟᱣᱚᱜᱼᱟ, ᱨᱤᱱ ᱨᱮᱭᱟᱜ ᱥᱩᱫ ᱦᱚ ᱵᱟᱝ, ᱢᱚᱱᱤᱥᱤᱯᱟᱞ ᱴᱮᱠᱥ ᱦᱚ ᱵᱟᱝ᱾ ᱵᱟᱠᱤ {K} ᱨᱮ ᱟᱢᱟᱜ ᱥᱞᱮᱵ ᱫᱚᱨ ᱛᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱼᱟ᱾".format(P=_P, K=_K),
            "ᱥᱚᱢᱯᱚᱛᱤ ᱱᱤᱛ ᱟᱢᱟᱜ ᱵᱟᱝ ᱠᱷᱟᱱ ᱦᱚᱸ ᱴᱮᱠᱥ ᱟᱢ ᱠᱷᱚᱱ ᱜᱮ (ᱫᱷᱟᱨᱟ 23(2))᱾ {P} ᱠᱟᱴᱟᱣ ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱦᱚᱸ ᱧᱟᱢᱚᱜᱼᱟ: ᱫᱷᱟᱨᱟ 202(2) ᱱᱚᱣᱟ ᱵᱟᱝ ᱚᱪᱚᱜᱟᱭ᱾".format(P=_P, K=_K),
        ]),
        ("ᱱᱚᱣᱟ ᱧᱮᱞ ᱢᱮ", [
            "ᱵᱟᱝ ᱧᱟᱢ ᱵᱷᱟᱲᱟ ᱚᱱᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱠᱷᱚᱱ ᱛᱤᱥ ᱜᱮ ᱵᱟᱦᱨᱮ ᱛᱟᱦᱮᱸᱭᱟ ᱡᱚᱠᱷᱚᱱ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱱᱤᱭᱚᱢ, 2026 ᱨᱮᱭᱟᱜ ᱱᱤᱭᱚᱢ 21 ᱨᱮᱭᱟᱜ ᱥᱚᱨᱛᱚ ᱯᱩᱨᱟᱹᱣᱜ: ᱥᱟᱹᱨᱤ ᱵᱷᱟᱲᱟ ᱵᱮᱵᱚᱥᱛᱷᱟ, ᱵᱷᱟᱲᱟ ᱦᱚᱲ ᱚᱲᱟᱜ ᱵᱟᱹᱜᱤ ᱠᱮᱫᱟᱭ ᱥᱮ ᱟᱹᱪᱩᱲ ᱞᱟᱹᱜᱤᱫ ᱠᱟᱹᱢᱤ ᱦᱟᱛᱟᱣ ᱟᱠᱟᱱᱟ, ᱟᱨ ᱧᱟᱢ ᱞᱟᱹᱜᱤᱫ ᱟᱤᱱ ᱠᱟᱹᱢᱤ ᱦᱟᱛᱟᱣ ᱟᱠᱟᱱᱟ ᱥᱮ ᱚᱱᱟ ᱠᱚᱢᱚᱫ ᱵᱟᱹᱱᱩᱜᱼᱟ᱾ ᱚᱱ ᱚᱠᱛᱮ ᱜᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱟᱠᱟᱱ ᱵᱷᱟᱲᱟ ᱫᱚᱦᱲᱟ ᱟᱞᱚᱢ ᱞᱮᱠᱷᱟᱭᱟ᱾".format(P=_P, K=_K),
            "ᱱᱚᱣᱟ ᱴᱟᱠᱟ ᱟᱢᱟᱜ ᱨᱤᱴᱟᱨᱱ ᱨᱮᱭᱟᱜ Schedule HP ᱨᱮ ᱩᱫᱩᱜ ᱢᱮ, ᱟᱨ ᱵᱷᱟᱲᱟ ᱦᱚᱲ ᱨᱮᱭᱟᱜ ᱮᱢ ᱨᱮᱠᱚᱨᱰ ᱟᱨ ᱠᱚᱨᱴ ᱥᱮ ᱢᱤᱞᱟᱹᱣ ᱨᱮᱭᱟᱜ ᱠᱟᱜᱚᱡ ᱫᱚᱦᱚ ᱢᱮ᱾".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "ᱫᱮᱨᱤ ᱛᱮ ᱧᱟᱢᱟᱠᱟᱱ ᱵᱷᱟᱲᱟ",
    "Arrears of rent received":
        "ᱧᱟᱢᱟᱠᱟᱱ ᱵᱟᱠᱤ ᱵᱷᱟᱲᱟ",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "ᱞᱟᱦᱟ ᱚᱠᱛᱚ ᱨᱮᱭᱟᱜ ᱵᱷᱟᱲᱟ ᱡᱟᱦᱟᱸ ᱵᱷᱟᱲᱟ ᱦᱚᱲ ᱫᱮᱨᱤ ᱛᱮ ᱮᱢᱟᱫᱟᱭ, ᱡᱮᱞᱮᱠᱟ ᱵᱷᱟᱲᱟ ᱦᱤᱡᱩᱜ ᱛᱟᱭᱚᱢ ᱵᱟᱠᱤ",
    "Unpaid rent recovered":
        "ᱧᱟᱢᱟᱠᱟᱱ ᱵᱟᱝ ᱧᱟᱢ ᱵᱷᱟᱲᱟ",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "ᱡᱟᱦᱟᱸ ᱵᱷᱟᱲᱟ ᱞᱟᱦᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱠᱷᱚᱱ ᱵᱟᱝ ᱧᱟᱢᱚᱜ ᱢᱮᱱᱛᱮ ᱵᱟᱹᱜᱤ ᱞᱮᱫᱟ ᱟᱨ ᱱᱤᱛ ᱨᱩᱣᱟᱹᱲ ᱧᱟᱢᱠᱮᱫᱟ",
    "Do you still own the property?":
        "ᱥᱚᱢᱯᱚᱛᱤ ᱱᱤᱛ ᱦᱚᱸ ᱟᱢᱟᱜ ᱥᱮ?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "ᱟᱠᱟᱨᱤᱧ ᱠᱮᱫᱟᱢ ᱥᱮ ᱮᱢ ᱠᱮᱫᱟᱢ? ᱮᱱᱦᱚᱸ ᱱᱚᱣᱟ ᱴᱟᱠᱟ ᱨᱮ ᱴᱮᱠᱥ ᱟᱢ ᱠᱷᱚᱱ ᱜᱮ ᱞᱟᱹᱜᱤᱫᱼᱟ᱾",
    "Tax on rent received late":
        "ᱫᱮᱨᱤ ᱛᱮ ᱧᱟᱢᱟᱠᱟᱱ ᱵᱷᱟᱲᱟ ᱨᱮ ᱴᱮᱠᱥ",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "ᱴᱮᱠᱥ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱧᱟᱢᱟᱠᱟᱱ ᱵᱟᱠᱤ ᱥᱮ ᱵᱟᱝ ᱧᱟᱢ ᱵᱷᱟᱲᱟ ᱚᱞ ᱢᱮ᱾",
    "Tax on this year’s rent":
        "ᱱᱚᱣᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱵᱷᱟᱲᱟ ᱨᱮ ᱴᱮᱠᱥ",
    "With this rent, your tax for the year is the same in both regimes.":
        "ᱱᱚᱣᱟ ᱵᱷᱟᱲᱟ ᱥᱟᱶ, ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱵᱟᱨᱭᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱜᱮ ᱥᱚᱢᱟᱱ᱾",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "ᱥᱚᱢᱯᱚᱛᱤ ᱱᱤᱛ ᱟᱢᱟᱜ ᱵᱟᱝ, ᱮᱱᱦᱚᱸ ᱱᱚᱣᱟ ᱴᱟᱠᱟ ᱟᱢᱟᱜ ᱜᱮ ᱟᱨᱡᱟᱣ ᱠᱟᱱᱟ (ᱫᱷᱟᱨᱟ 23(2))᱾",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "ᱱᱚᱣᱟ ᱴᱟᱠᱟ ᱠᱷᱚᱱ ᱮᱴᱟᱜ ᱡᱟᱦᱟᱱ ᱦᱚ ᱵᱟᱝ ᱠᱟᱴᱟᱣᱚᱜᱼᱟ: ᱨᱤᱱ ᱨᱮᱭᱟᱜ ᱥᱩᱫ ᱦᱚ ᱵᱟᱝ, ᱢᱚᱱᱤᱥᱤᱯᱟᱞ ᱴᱮᱠᱥ ᱦᱚ ᱵᱟᱝ᱾",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "ᱵᱟᱝ ᱧᱟᱢ ᱵᱷᱟᱲᱟ ᱱᱚᱰᱮ ᱛᱤᱥ ᱜᱮ ᱞᱮᱠᱷᱟ ᱢᱮ ᱡᱚᱠᱷᱚᱱ ᱚᱱᱟ ᱱᱤᱭᱚᱢ 21 ᱞᱮᱠᱟᱛᱮ ᱞᱟᱦᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱠᱷᱚᱱ ᱵᱟᱦᱨᱮ ᱫᱚᱦᱚ ᱞᱮᱱ ᱛᱟᱦᱮᱸᱠᱟᱱᱟ᱾ ᱚᱱ ᱚᱠᱛᱮ ᱜᱮ ᱚᱱᱟ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ ᱞᱮᱱ ᱛᱟᱦᱮᱸᱠᱟᱱ ᱠᱷᱟᱱ, ᱫᱚᱦᱲᱟ ᱟᱞᱚᱢ ᱞᱮᱠᱷᱟᱭᱟ᱾",
    "Received":
        "ᱧᱟᱢᱠᱮᱫᱟ",
    "Arrears and unpaid rent recovered":
        "ᱵᱟᱠᱤ ᱟᱨ ᱧᱟᱢᱟᱠᱟᱱ ᱵᱟᱝ ᱧᱟᱢ ᱵᱷᱟᱲᱟ",
    "Section 23(3), no bills needed":
        "ᱫᱷᱟᱨᱟ 23(3), ᱵᱤᱞ ᱡᱚᱨᱩᱨ ᱵᱟᱝ",
    "Taxed as income from house property":
        "ᱚᱲᱟᱜ ᱥᱚᱢᱯᱚᱛᱤ ᱠᱷᱚᱱ ᱟᱨᱡᱟᱣ ᱞᱮᱠᱟ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ",
    "Extra tax, new regime":
        "ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ, ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ",
    "Extra tax, old regime":
        "ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ, ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ",
    "Without this rent":
        "ᱱᱚᱣᱟ ᱵᱷᱟᱲᱟ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ",
    "With this rent":
        "ᱱᱚᱣᱟ ᱵᱷᱟᱲᱟ ᱥᱟᱶ",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 ᱠᱟᱴᱟᱣ"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "ᱚᱲᱟᱜ ᱥᱚᱢᱯᱚᱛᱤ ᱠᱷᱚᱱ ᱟᱨᱡᱟᱣ ᱞᱮᱠᱟ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ $2 ᱨᱮ $1 ᱧᱟᱢᱠᱮᱫᱟ, $3 ᱠᱟᱴᱟᱣ ᱠᱟᱛᱮ (ᱫᱷᱟᱨᱟ 23(3))᱾ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ: ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱨᱮ $4, ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ $5᱾"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "ᱱᱚᱣᱟ ᱵᱷᱟᱲᱟ ᱥᱟᱶ, ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱨᱮ $1 ᱠᱟᱹᱢ᱾"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "ᱱᱚᱣᱟ ᱵᱷᱟᱲᱟ ᱥᱟᱶ, ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ $1 ᱠᱟᱹᱢ᱾"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱤᱱ, 2025 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 23 ᱱᱚᱣᱟ ᱴᱟᱠᱟ ᱨᱮ ᱚᱠᱟ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱨᱮ ᱧᱟᱢᱠᱮᱫᱟ ᱚᱱᱟ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱮᱫᱟ, ᱚᱲᱟᱜ ᱥᱚᱢᱯᱚᱛᱤ ᱠᱷᱚᱱ ᱟᱨᱡᱟᱣ ᱞᱮᱠᱟ, ᱥᱚᱡᱷᱮ $1 ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ᱾"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱤᱱ, 2025 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 23 ᱱᱚᱣᱟ ᱴᱟᱠᱟ ᱨᱮ ᱚᱠᱟ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱨᱮ ᱧᱟᱢᱠᱮᱫᱟ ᱚᱱᱟ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱮᱫᱟ, ᱚᱲᱟᱜ ᱥᱚᱢᱯᱚᱛᱤ ᱠᱷᱚᱱ ᱟᱨᱡᱟᱣ ᱞᱮᱠᱟ, ᱥᱚᱡᱷᱮ $1 ᱠᱟᱴᱟᱣ ᱛᱟᱭᱚᱢ᱾ 2026-27 ᱞᱟᱦᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱞᱟᱹᱜᱤᱫ ᱱᱚᱣᱟ ᱜᱮ ᱱᱤᱭᱚᱢ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱤᱱ, 1961 ᱨᱮᱭᱟᱜ ᱫᱷᱟᱨᱟ 25A ᱨᱮ ᱢᱮᱱᱟᱜᱼᱟ᱾"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ $1 ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱨᱮ ᱥᱮᱞᱮᱫ ᱟᱠᱟᱱᱟ"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "ᱱᱚᱣᱟ ᱥᱟᱶ ᱴᱮᱠᱥ $1, ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "ᱫᱮᱨᱤ ᱛᱮ ᱧᱟᱢᱟᱠᱟᱱ ᱵᱷᱟᱲᱟ $1, ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ $2: $4 ᱠᱟᱴᱟᱣ ᱠᱟᱛᱮ $3 ᱨᱮ ᱴᱮᱠᱥ᱾ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ $5 (ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ), $6 (ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ)᱾"),
]
