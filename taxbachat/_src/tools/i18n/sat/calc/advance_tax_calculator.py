"""Santali page sat/advance-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
English keys and regexes as in tools/i18n/hi/calc/advance_tax_calculator.py."""
import config as C

from tools.i18n.sat.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name='ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    title=f'ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ ᱥᱟᱱᱛᱟᱲᱤ ᱨᱮ, {Y} | {C.SITE_NAME}',
    desc='ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱚᱞ ᱢᱮ ᱟᱨ ᱧᱮᱞ ᱢᱮ ᱞᱟᱦᱟ ᱴᱮᱠᱥ (advance tax) ᱨᱮᱭᱟᱜ ᱯᱚᱨᱛᱤ ᱠᱤᱥᱛᱤ ᱛᱤᱥ ᱟᱨ ᱪᱮᱛᱟᱹᱠ ᱮᱢᱚᱜ, ᱟᱨ ᱰᱷᱮᱨ ᱠᱷᱟᱱ 234C ᱨᱮᱭᱟᱜ ᱥᱩᱫ ᱪᱮᱛᱟᱹᱠ ᱦᱩᱭᱩᱜᱼᱟ᱾',
    blurb='ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱯᱚᱨᱛᱤ ᱠᱤᱥᱛᱤ, ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱰᱷᱮᱨ ᱠᱷᱟᱱ ᱥᱩᱫ᱾',
    h1='ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ',
    lede='ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱚᱞ ᱢᱮ, ᱥᱮ ᱟᱨᱡᱟᱣ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟ ᱢᱮ, ᱟᱨ ᱧᱮᱞ ᱢᱮ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱯᱚᱨᱛᱤ ᱠᱤᱥᱛᱤ ᱛᱤᱥ ᱟᱨ ᱪᱮᱛᱟᱹᱠ ᱮᱢᱚᱜ, ᱱᱤᱛᱚᱜ ᱦᱟᱵᱤᱪ ᱪᱮᱛᱟᱹᱠ ᱮᱢᱟᱠᱟᱱ, ᱟᱨ ᱰᱷᱮᱨ ᱠᱷᱟᱱ ᱥᱩᱫ ᱪᱮᱛᱟᱹᱠ ᱦᱩᱭᱩᱜᱼᱟ᱾',
    small='ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱟᱢᱟᱜ ᱟᱱᱫᱟ ᱥᱟᱹᱨᱤᱜᱮ ᱠᱟᱱᱟ ᱢᱮᱱᱛᱮᱟᱧ ᱞᱮᱠᱷᱟᱠᱮᱫᱟ; ᱟᱨᱡᱟᱣ ᱵᱳᱫᱳᱞ ᱠᱷᱟᱱ ᱟᱨᱦᱚ ᱞᱮᱠᱷᱟ ᱢᱮ ᱟᱨ ᱛᱟᱭᱚᱢ ᱠᱤᱥᱛᱤ ᱵᱳᱫᱳᱞ ᱢᱮ᱾ ' + SHORT,
    secs=[
        ('ᱠᱤᱥᱛᱤ ᱟᱨ ᱢᱟᱹᱦᱤᱛ', [
            'TDS ᱟᱨ TCS ᱛᱟᱭᱚᱢ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ₹10,000 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱠᱷᱟᱱ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱮᱢᱚᱜᱼᱟ᱾',
            'ᱠᱤᱥᱛᱤ 15 ᱡᱩᱱ (15%), 15 ᱥᱮᱯᱴᱮᱢᱵᱚᱨ (45%), 15 ᱰᱤᱥᱮᱢᱵᱚᱨ (75%) ᱟᱨ 15 ᱢᱟᱨᱪ (100%) ᱦᱟᱵᱤᱪ᱾',
            'ᱵᱮᱯᱟᱨ ᱟᱨᱡᱟᱣ ᱵᱟᱹᱱᱩᱜ 60 ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱩᱢᱮᱨ ᱨᱮᱡᱤᱰᱮᱱᱴ ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱵᱟᱝ ᱮᱢᱟ᱾',
            'ᱟᱱᱫᱟ (presumptive) ᱞᱟᱵᱷ ᱢᱮᱱᱟᱜ ᱦᱚᱲ ᱡᱚᱛᱚ ᱞᱟᱦᱟ ᱴᱮᱠᱥ 15 ᱢᱟᱨᱪ ᱦᱟᱵᱤᱪ ᱢᱤᱛ ᱰᱷᱟᱳ ᱨᱮ ᱮᱢᱟ ᱫᱟᱨᱮᱟᱜᱼᱟ᱾',
        ]),
    ],
)

E = {}

W = {}

P = []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "ᱤᱱᱠᱟᱢ ᱴᱮᱠᱥ ᱤ-ᱯᱷᱟᱤᱞᱤᱝ ᱯᱚᱨᱴᱟᱞ ᱨᱮ e-Pay Tax ᱡᱷᱤᱡ ᱢᱮ᱾",
    "Pay, then keep the challan: you enter it in your return.":
        "ᱮᱢᱟ ᱢᱮ, ᱛᱟᱭᱚᱢ ᱪᱟᱞᱟᱱ ᱫᱚᱦᱚ ᱢᱮ: ᱚᱱᱟ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱮᱢ ᱚᱞᱟ᱾",
    "300, self-assessment tax":
        "300, ᱟᱪᱛᱮ ᱞᱮᱠᱷᱟ ᱴᱮᱠᱥ (self-assessment tax)",
    "100, advance tax":
        "100, ᱞᱟᱦᱟ ᱴᱮᱠᱥ (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 ᱪᱮᱫ ᱞᱮᱠᱟ ᱮᱢᱟ"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "ᱪᱟᱞᱟᱱ ITNS 280N, ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ $1 ᱟᱨ ᱢᱟᱤᱱᱚᱨ ᱦᱮᱰ (minor head) $2 ᱵᱟᱪᱷᱟᱣ ᱢᱮ᱾"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "ᱪᱟᱞᱟᱱ ITNS 280N, ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ $1 ᱟᱨ ᱢᱟᱤᱱᱚᱨ ᱦᱮᱰ (minor head) $2 ᱵᱟᱪᱷᱟᱣ ᱢᱮ᱾ ᱥᱩᱫ $3 ᱡᱚᱲᱟᱣ ᱢᱮ: ᱡᱚᱛᱚ $4᱾"),
]
