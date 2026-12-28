"""Santali page sat/march-tax-saver/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
English keys and regexes as in tools/i18n/hi/calc/march_tax_saver.py."""
import config as C

from tools.i18n.sat.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name='31 ᱢᱟᱨᱪ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱵᱟᱧᱪᱟᱣ',
    title=f'31 ᱢᱟᱨᱪ ᱞᱟᱦᱟ 80C ᱟᱨ ᱴᱮᱠᱥ ᱵᱟᱧᱪᱟᱣ, ᱥᱟᱱᱛᱟᱲᱤ ᱨᱮ | {C.SITE_NAME}',
    desc='ᱧᱮᱞ ᱢᱮ 80C, 80D ᱟᱨ NPS ᱨᱮ ᱱᱤᱛᱚᱜ ᱪᱮᱛᱟᱹᱠ ᱵᱟᱠᱤ, ᱵᱟᱝ ᱯᱩᱨᱟ ᱠᱷᱟᱱ ᱪᱮᱛᱟᱹᱠ ᱴᱮᱠᱥ ᱟᱲᱟᱹᱜᱼᱟ, ᱟᱨ ᱯᱩᱨᱟ ᱫᱳ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ ᱞᱟᱵᱷ ᱥᱮ ᱵᱟᱝ᱾',
    blurb='80C, 80D ᱟᱨ NPS ᱨᱮ ᱵᱟᱠᱤ ᱥᱤᱢᱟ, ᱟᱨ ᱵᱟᱝ ᱯᱩᱨᱟ ᱠᱷᱟᱱ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱱᱚᱠᱚᱥᱟᱱ᱾',
    h1='31 ᱢᱟᱨᱪ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱵᱟᱧᱪᱟᱣ (80C ᱥᱟᱶ)',
    lede=f'ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ {Y} ᱞᱟᱹᱜᱤᱫ ᱟᱢ ᱞᱟᱦᱟ ᱜᱮ ᱞᱟᱜᱟᱣᱟᱠᱟᱱ ᱴᱟᱠᱟ ᱚᱞ ᱢᱮ᱾ ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱯᱚᱨᱛᱤ ᱥᱤᱢᱟ ᱨᱮ ᱵᱟᱠᱤ, ᱯᱚᱨᱛᱤ ᱯᱷᱟᱸᱠᱟ ᱠᱷᱚᱱ ᱴᱮᱠᱥ ᱱᱚᱠᱚᱥᱟᱱ, ᱟᱨ ᱱᱚᱣᱟ ᱯᱩᱨᱟ ᱠᱷᱟᱱ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱥᱟᱹᱨᱤᱜᱮ ᱞᱟᱵᱷ ᱥᱮ ᱵᱟᱝ, ᱩᱫᱩᱜᱟ᱾',
    small=f'ᱫᱚᱨᱢᱟᱦᱟ ᱟᱨᱡᱟᱣ ᱢᱮᱱᱟᱜ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱦᱚᱲ, ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ {Y}. ᱫᱤᱱ ᱟᱢᱟᱜ ᱰᱤᱵᱷᱟᱤᱥ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ᱾ ' + SHORT,
    secs=[
        ('ᱫᱤᱥᱟ ᱢᱮ', [
            '80C ᱨᱮᱭᱟᱜ ᱥᱤᱢᱟ ₹1.5 ᱞᱟᱠᱷ ᱟᱨ ᱱᱚᱣᱟ ᱨᱮ EPF, PPF, ELSS, ᱡᱤᱵᱚᱱ ᱵᱤᱢᱟ, ᱜᱤᱫᱨᱟᱹ ᱯᱟᱹᱲᱷᱟᱣ ᱯᱷᱤ ᱟᱨ ᱚᱲᱟᱜ ᱨᱤᱱ ᱨᱮᱭᱟᱜ ᱢᱩᱞ ᱴᱟᱠᱟ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ᱾ 80D ᱟᱨ NPS ᱨᱮᱭᱟᱜ ᱥᱤᱢᱟ ᱮᱴᱟᱜ᱾',
            'ᱱᱚᱣᱟ ᱡᱚᱛᱚ ᱠᱟᱴᱟᱣ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ ᱜᱮᱭᱮ ᱧᱟᱢᱚᱜᱼᱟ᱾ ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱴᱮᱠᱥ ᱠᱟᱹᱢ ᱠᱷᱟᱱ ᱴᱮᱠᱥ ᱵᱟᱧᱪᱟᱣ ᱞᱟᱹᱜᱤᱫ ᱜᱮᱭᱮ ᱴᱟᱠᱟ ᱞᱟᱜᱟᱣ ᱨᱮ ᱞᱟᱵᱷ ᱵᱟᱹᱱᱩᱜ᱾',
            'ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ ᱜᱮᱭᱮ ᱟᱢ ᱵᱟᱝ ᱥᱟᱦᱟᱣ ᱫᱟᱨᱮᱟᱜ ᱞᱚᱠ-ᱤᱱ ᱴᱟᱠᱟ ᱞᱟᱜᱟᱣ ᱟᱞᱳᱯᱮ᱾',
        ]),
    ],
)

E = {}

W = {}

P = []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, ᱚᱲᱟᱜ ᱞᱚᱱ, ᱦᱮᱞᱛᱷ ᱯᱨᱤᱢᱤᱭᱟᱢ, NPS, ᱩᱢᱮᱨ᱾ ᱱᱚᱣᱟ ᱠᱷᱚᱱ ᱡᱟᱦᱟᱱ ᱦᱚ ᱛᱮᱞᱟ ᱵᱚᱫᱚᱞ ᱫᱟᱨᱮᱟᱜᱼᱟ",
})
