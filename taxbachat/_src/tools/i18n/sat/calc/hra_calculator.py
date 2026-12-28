"""Santali page sat/hra-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
English keys and regexes as in tools/i18n/hi/calc/hra_calculator.py."""
import config as C

from tools.i18n.sat.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name='HRA ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    title=f'HRA ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱥᱟᱱᱛᱟᱲᱤ ᱨᱮ, {Y} | {C.SITE_NAME}',
    desc='ᱚᱲᱟᱜ ᱵᱷᱟᱲᱟ ᱵᱷᱟᱴᱟ (HRA) ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ ᱦᱟᱹᱴᱤᱧ ᱞᱮᱠᱷᱟ ᱢᱮ: ᱯᱮ ᱥᱤᱢᱟ ᱨᱮ ᱡᱟᱦᱟᱱ ᱠᱟᱹᱢ, ᱟᱨ ᱢᱟᱨᱮ ᱟᱨ ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱱᱚᱣᱟ ᱨᱮᱭᱟᱜ ᱟᱥᱟᱹᱨ᱾',
    blurb='ᱚᱲᱟᱜ ᱵᱷᱟᱲᱟ ᱵᱷᱟᱴᱟ (HRA) ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ ᱦᱟᱹᱴᱤᱧ, ᱟᱨ ᱱᱚᱣᱟ ᱠᱷᱚᱱ ᱪᱮᱛᱟᱹᱠ ᱴᱮᱠᱥ ᱵᱟᱧᱪᱟᱣ ᱚᱜᱼᱟ᱾',
    h1='HRA ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    lede='ᱢᱩᱞ ᱫᱚᱨᱢᱟᱦᱟ, HRA ᱟᱨ ᱵᱷᱟᱲᱟ ᱚᱞ ᱢᱮ, ᱟᱨ ᱧᱮᱞ ᱢᱮ ᱟᱢᱟᱜ ᱚᱲᱟᱜ ᱵᱷᱟᱲᱟ ᱵᱷᱟᱴᱟ ᱨᱮᱭᱟᱜ ᱪᱮᱛᱟᱹᱠ ᱦᱟᱹᱴᱤᱧ ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ, ᱟᱨ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ ᱱᱚᱣᱟ ᱠᱷᱚᱱ ᱪᱮᱛᱟᱹᱠ ᱴᱮᱠᱥ ᱵᱟᱧᱪᱟᱣ ᱚᱜᱼᱟ᱾',
    small='ᱫᱚᱨᱢᱟᱦᱟ, HRA ᱟᱨ ᱵᱷᱟᱲᱟ ᱟᱢ ᱚᱞ ᱪᱟᱸᱫᱚ ᱨᱮ ᱥᱟᱢᱟᱱᱟᱛᱮ ᱦᱟᱛᱤᱧ ᱮᱱᱟ ᱟᱨ ᱟᱢ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱠᱟᱱᱟ ᱢᱮᱱᱛᱮᱟᱧ ᱞᱮᱠᱷᱟᱠᱮᱫᱟ᱾ ' + SHORT,
    secs=[
        ('ᱯᱮ ᱥᱤᱢᱟ', [
            'ᱴᱮᱠᱥ ᱵᱟᱹᱱᱩᱜ HRA ᱱᱚᱣᱟ ᱯᱮ ᱨᱮ ᱡᱟᱦᱟᱱ ᱠᱟᱹᱢ: ᱟᱢ ᱧᱟᱢᱟᱠᱟᱱ HRA; ᱵᱷᱟᱲᱟ ᱟᱨ ᱢᱩᱞ ᱫᱚᱨᱢᱟᱦᱟ ᱟᱨ DA ᱨᱮᱭᱟᱜ 10% ᱨᱮᱭᱟᱜ ᱯᱷᱟᱨᱟᱠ; ᱟᱨ ᱢᱩᱞ ᱫᱚᱨᱢᱟᱦᱟ ᱟᱨ DA ᱨᱮᱭᱟᱜ 50% (ᱢᱩᱢᱵᱟᱤ, ᱫᱤᱞᱞᱤ, ᱠᱳᱞᱠᱟᱛᱟ, ᱪᱮᱱᱱᱟᱤ, ᱵᱮᱝᱜᱟᱞᱩᱨᱩ, ᱦᱟᱤᱫᱨᱟᱵᱟᱫ, ᱯᱩᱱᱮ, ᱟᱦᱢᱮᱫᱟᱵᱟᱫ ᱨᱮ) ᱥᱮ 40% (ᱮᱴᱟᱜ ᱴᱷᱮᱱ)᱾',
            'HRA ᱨᱮᱭᱟᱜ ᱱᱚᱣᱟ ᱪᱷᱩᱴ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ ᱜᱮᱭᱮ ᱧᱟᱢᱚᱜᱼᱟ᱾',
            'ᱥᱮᱨᱢᱟ ᱨᱮ ₹1 ᱞᱟᱠᱷ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱵᱷᱟᱲᱟ ᱠᱷᱟᱱ ᱢᱟᱞᱤᱠ ᱚᱲᱟᱜ ᱢᱟᱞᱤᱠ ᱨᱮᱭᱟᱜ PAN ᱮᱢᱚᱜ ᱡᱚᱨᱩᱨᱤ᱾',
            'ᱵᱷᱟᱲᱟ ᱮᱜᱨᱤᱢᱮᱱᱴ (rent agreement) ᱟᱨ ᱵᱷᱟᱲᱟ ᱨᱟᱥᱤᱫ ᱥᱮ ᱵᱮᱝᱠ ᱨᱮᱠᱚᱨᱰ ᱦᱚᱥᱤᱭᱟᱨᱛᱮ ᱫᱚᱦᱚ ᱢᱮ᱾',
        ]),
    ],
)

E = {}

W = {}

P = []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "ᱢᱟᱨᱮ ᱟᱨ ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱛᱩᱞᱟᱹᱣ ᱢᱮ",
    "Needs your gross salary":
        "ᱟᱢᱟᱜ ᱡᱚᱛᱚ ᱫᱚᱨᱢᱟᱦᱟ ᱡᱚᱨᱩᱨᱤ",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, ᱵᱚᱫᱚᱞᱟᱠᱟᱱ ᱥᱮ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱛᱷᱚᱲᱟ ᱦᱤᱥ ᱨᱮᱭᱟᱜ ᱵᱷᱟᱲᱟ, ᱟᱨ ᱚᱲᱟᱜ ᱢᱟᱞᱤᱠ ᱚᱠᱚᱭ ᱠᱟᱱᱟ, ᱥᱟᱵᱩᱫ ᱛᱟᱞᱤᱠᱟ ᱞᱟᱹᱜᱤᱫ",
})
