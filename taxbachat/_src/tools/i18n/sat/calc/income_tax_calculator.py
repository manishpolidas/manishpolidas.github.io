"""Santali page sat/income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
English keys and regexes as in tools/i18n/hi/calc/income_tax_calculator.py."""
import config as C

from tools.i18n.sat.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name='ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    title=f'ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱥᱟᱱᱛᱟᱲᱤ ᱨᱮ, {Y} | {C.SITE_NAME}',
    desc='ᱫᱚᱨᱢᱟᱦᱟ ᱟᱨ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ ᱚᱞ ᱢᱮ: ᱢᱟᱨᱮ ᱟᱨ ᱱᱟᱣᱟ, ᱵᱟᱨᱮᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱟᱢᱟᱜ ᱴᱮᱠᱥ, ᱚᱠᱟ ᱠᱟᱹᱢ ᱟᱨ TDS ᱛᱟᱭᱚᱢ ᱪᱮᱛᱟᱹᱠ ᱮᱢᱚᱜ ᱵᱟᱠᱤ᱾',
    blurb='ᱯᱚᱨᱛᱤ ᱞᱮᱠᱟ ᱟᱨᱡᱟᱣ ᱠᱷᱚᱱ ᱵᱟᱨᱮᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱟᱢᱟᱜ ᱴᱮᱠᱥ, ᱟᱨ ᱱᱤᱛᱚᱜ ᱪᱮᱛᱟᱹᱠ ᱮᱢᱚᱜ ᱵᱟᱠᱤ᱾',
    h1='ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    lede=f'ᱟᱢᱟᱜ ᱫᱚᱨᱢᱟᱦᱟ ᱟᱨ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ ᱚᱞ ᱢᱮ, ᱟᱨ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱱᱟᱣᱟ ᱟᱨ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ ᱢᱤᱛ ᱥᱟᱶ ᱧᱮᱞ ᱢᱮ: ᱚᱠᱟ ᱠᱟᱹᱢ, ᱪᱮᱫᱟᱜ, ᱟᱨ TDS ᱛᱟᱭᱚᱢ ᱱᱤᱛᱚᱜ ᱪᱮᱛᱟᱹᱠ ᱮᱢᱚᱜ ᱵᱟᱠᱤ᱾ 2023-24 ᱠᱷᱚᱱ {Y} ᱦᱟᱵᱤᱪ ᱞᱟᱹᱜᱤᱫ᱾',
    small='ᱢᱤᱛ ᱦᱚᱲ ᱞᱟᱹᱜᱤᱫ, ᱡᱚᱛᱚ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱷᱟ ᱥᱟᱶ᱾ ᱠᱮᱯᱤᱴᱟᱞ ᱜᱮᱱ ᱱᱚᱣᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱞᱚᱥ ᱛᱟᱭᱚᱢ ᱠᱟᱱᱟ᱾ ᱰᱷᱮᱨ ᱮᱢᱟ ᱨᱮᱭᱟᱜ ᱥᱩᱫ, ᱥᱟᱢᱟᱝ ᱤᱫᱤ ᱞᱚᱥ ᱟᱨ ᱪᱟᱥᱟ ᱟᱨᱡᱟᱣ ᱥᱮᱞᱮᱫ ᱵᱟᱝ᱾ ' + SHORT,
    secs=[
        ('ᱱᱚᱣᱟ ᱪᱮᱛ ᱞᱮᱠᱟ ᱠᱟᱢᱤ ᱮᱟ', [
            'ᱟᱢ ᱚᱞ ᱞᱮᱠᱷᱟ ᱠᱷᱚᱱ ᱵᱟᱨᱮᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱴᱮᱠᱥ ᱮᱴᱟᱜ ᱮᱴᱟᱜ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ, ᱟᱨ ᱚᱠᱟ ᱨᱮ ᱠᱟᱹᱢ ᱚᱱᱟ ᱪᱮᱛᱟᱱ ᱨᱮ ᱧᱮᱞᱚᱜᱼᱟ᱾',
            'ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ₹75,000 ᱤᱥᱴᱮᱱᱰᱟᱨᱰ ᱠᱟᱴᱟᱣ ᱟᱨ ₹12 ᱞᱟᱠᱷ ᱦᱟᱵᱤᱪ ᱴᱮᱠᱥ ᱞᱟᱜᱟᱣ ᱟᱨᱡᱟᱣ ᱨᱮ ᱨᱤᱵᱮᱴ ᱧᱟᱢᱚᱜᱼᱟ; HRA ᱟᱨ 80C ᱞᱮᱠᱟ ᱟᱹᱫᱷᱤᱠ ᱠᱟᱴᱟᱣ ᱵᱟᱝ ᱧᱟᱢᱚᱜᱼᱟ᱾',
            'ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ HRA, 80C, 80D ᱟᱨ ᱚᱲᱟᱜ ᱨᱤᱱ ᱥᱩᱫ ᱞᱮᱠᱟ ᱠᱟᱴᱟᱣ ᱧᱟᱢᱚᱜᱼᱟ᱾',
            'ᱞᱟᱛᱟᱨ ᱞᱮᱠᱷᱟ ᱨᱮ ᱯᱚᱨᱛᱤ ᱥᱟᱨ ᱧᱮᱞᱚᱜᱼᱟ, ᱡᱮᱢᱚᱱ ᱟᱢ ᱟᱢᱟᱜ Form 16 ᱥᱟᱶ ᱢᱤᱞᱟᱣ ᱫᱟᱨᱮᱟᱜ᱾',
        ]),
    ],
)

E = {}

W = {}

P = []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "ᱢᱟᱞᱤᱠ ᱱᱚᱣᱟ 12 ᱪᱟᱸᱫᱚ ᱨᱮ ᱦᱟᱹᱴᱤᱧ ᱠᱷᱟᱱ, ᱢᱤᱫ ᱪᱟᱸᱫᱚ ᱨᱮ ᱱᱚᱸᱠᱟᱱ ᱜᱟᱱ TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "ᱢᱟᱞᱤᱠ ᱱᱚᱣᱟ 12 ᱪᱟᱸᱫᱚ ᱨᱮ ᱦᱟᱹᱴᱤᱧ ᱠᱷᱟᱱ, ᱢᱤᱫ ᱪᱟᱸᱫᱚ ᱨᱮ ᱱᱚᱸᱠᱟᱱ ᱜᱟᱱ TDS (ᱟᱨ ᱟᱢ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱞᱟᱹᱜᱤᱫ ᱮᱢ ᱞᱟᱹᱭ ᱟᱠᱟᱫᱮᱭᱟ)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "ᱟᱢᱟᱜ ᱩᱢᱮᱨ 60 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ, ᱟᱢ ᱱᱟᱱ-ᱨᱮᱡᱤᱰᱮᱱᱴ ᱠᱷᱟᱱ, ᱥᱮ ᱮᱴᱟᱜ ᱥᱮᱨᱢᱟ ᱡᱚᱨᱩᱨᱤ ᱠᱷᱟᱱ ᱡᱷᱤᱡ ᱢᱮ",
})
