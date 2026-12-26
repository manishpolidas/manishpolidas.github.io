"""Santali page sat/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='ᱞᱚᱠ-ᱤᱱ ᱨᱟᱹᱯᱩᱫ ᱨᱮ ᱴᱮᱠᱥ',
    title='ᱞᱚᱜᱚᱱ ᱟᱠᱷᱨᱤᱧ ᱥᱮ ᱵᱚᱸᱫᱚ ᱠᱮᱜᱼᱟᱢ? ᱞᱚᱠ-ᱤᱱ ᱨᱟᱹᱯᱩᱫ ᱨᱮ ᱴᱮᱠᱥ (Schedule XV), ᱥᱟᱱᱛᱟᱲᱤ ᱨᱮ' + " | " + C.SITE_NAME,
    desc='ᱚᱲᱟᱜ {H} ᱥᱮᱨᱢᱟ ᱵᱷᱤᱛᱨᱤ ᱟᱠᱷᱨᱤᱧ, ᱯᱚᱞᱤᱥᱤ ᱵᱚᱸᱫᱚ, SCSS ᱥᱮ ᱰᱟᱠᱣᱟᱨ ᱡᱚᱢᱟ ᱞᱚᱜᱚᱱ ᱨᱟᱹᱯᱩᱫ ᱠᱮᱜᱼᱟᱢ? ᱫᱚᱦᱲᱟ ᱥᱮᱞᱮᱫᱚᱜ ᱠᱟᱴᱟᱣ, ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱟᱨ ᱵᱟᱹᱧᱪᱟᱣ ᱢᱟᱹᱦᱤᱛ ᱧᱮᱞ ᱢᱮ᱾'.format(**_F),
    blurb='ᱚᱲᱟᱜ, ᱯᱚᱞᱤᱥᱤ ᱥᱮ ᱡᱚᱢᱟ ᱞᱚᱜᱚᱱ ᱨᱟᱹᱯᱩᱫ ᱠᱮᱜᱼᱟᱢ? ᱡᱟᱦᱟᱸᱱ ᱫᱚᱦᱲᱟ ᱴᱮᱠᱥ ᱨᱮ ᱦᱤᱡᱩᱜᱼᱟ, ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱟᱨ ᱵᱟᱹᱧᱪᱟᱣ ᱢᱟᱹᱦᱤᱛ ᱧᱮᱞ ᱢᱮ᱾',
    h1='ᱞᱚᱜᱚᱱ ᱟᱠᱷᱨᱤᱧ ᱥᱮ ᱵᱚᱸᱫᱚ ᱠᱮᱜᱼᱟᱢ? ᱪᱮᱫ ᱫᱚᱦᱲᱟ ᱴᱮᱠᱥ ᱨᱮ ᱦᱤᱡᱩᱜᱼᱟ',
    lede='ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮᱭᱟᱜ ᱛᱤᱢᱤᱱ ᱴᱮᱠᱥ ᱵᱟᱧᱪᱟᱣ ᱥᱚᱨᱛᱚ ᱥᱟᱶ ᱦᱤᱡᱩᱜᱼᱟ: ᱚᱲᱟᱜ ᱟᱹᱰᱤ ᱞᱚᱜᱚᱱ ᱟᱠᱷᱨᱤᱧ ᱠᱷᱟᱱ, ᱯᱚᱞᱤᱥᱤ ᱵᱚᱸᱫᱚ ᱠᱷᱟᱱ ᱥᱮ ᱡᱚᱢᱟ ᱨᱟᱹᱯᱩᱫ ᱠᱷᱟᱱ, ᱦᱟᱛᱟᱣ ᱠᱟᱴᱟᱣ ᱟᱨᱡᱟᱣ ᱞᱮᱠᱟᱛᱮ ᱨᱩᱣᱟᱹᱲᱚᱜᱼᱟ᱾ ᱪᱮᱫ ᱠᱟᱹᱢᱤᱭᱮᱢ ᱚᱱᱟ ᱵᱟᱪᱷᱟᱣ ᱢᱮ, ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱴᱟᱠᱟ ᱚᱞ ᱢᱮ, ᱟᱨ ᱧᱮᱞ ᱢᱮ ᱡᱟᱦᱟᱸᱱ ᱫᱚᱦᱲᱟ ᱥᱮᱞᱮᱫᱚᱜᱼᱟ, ᱡᱚᱛᱚ ᱨᱤᱡᱤᱢ ᱨᱮ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ, ᱟᱨ ᱡᱟᱦᱟᱸ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱱᱚᱣᱟ ᱵᱟᱹᱧᱪᱟᱣ ᱦᱩᱭᱩᱜ ᱛᱟᱦᱮᱸᱫ ᱠᱟᱱᱟ᱾',
    small='ᱠᱟᱴᱟᱣ ᱥᱮ ᱪᱷᱩᱴ ᱚᱱᱟ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱞᱮᱠᱟᱛᱮ ᱨᱩᱣᱟᱹᱲᱚᱜᱼᱟ ᱡᱟᱦᱟᱸ ᱥᱮᱨᱢᱟ ᱨᱮ ᱟᱢ ᱟᱠᱷᱨᱤᱧ, ᱵᱚᱸᱫᱚ ᱥᱮ ᱴᱟᱠᱟ ᱚᱰᱚᱠ ᱠᱮᱜᱼᱟᱢ (Schedule XV, ᱯᱮᱨᱟ 4 ᱟᱨ 5; ᱫᱷᱟᱨᱟ 82 ᱟᱨ 86)᱾ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱫᱚ ᱚᱱᱟ ᱥᱮᱨᱢᱟ ᱨᱮ ᱱᱚᱣᱟ ᱴᱟᱠᱟ ᱥᱟᱶ ᱟᱨ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱯᱷᱟᱨᱟᱠ ᱠᱟᱱᱟ, ᱨᱤᱵᱮᱴ, ᱥᱟᱨᱪᱟᱨᱡ ᱟᱨ ᱥᱮᱥ ᱥᱟᱶ᱾' + " " + SHORT,
    secs=[
        ('ᱞᱮᱠᱷᱟ ᱪᱮᱛ ᱞᱮᱠᱟ ᱦᱩᱭᱩᱜᱼᱟ', [
            'ᱡᱟᱦᱟᱸ ᱨᱩᱣᱟᱹᱲᱚᱜᱼᱟ ᱚᱱᱟ ᱫᱚ ᱚᱱᱟ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱡᱟᱦᱟᱸ ᱨᱮ ᱟᱢ ᱟᱠᱷᱨᱤᱧ, ᱵᱚᱸᱫᱚ ᱥᱮ ᱴᱟᱠᱟ ᱚᱰᱚᱠ ᱠᱮᱜᱼᱟᱢ (ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱹᱭᱤᱱ, 2025 ᱨᱮᱭᱟᱜ Schedule XV, ᱯᱮᱨᱟ 4 ᱟᱨ 5)᱾ ᱫᱚᱠᱷᱚᱞ ᱧᱟᱢ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱪᱟᱵᱟ ᱠᱷᱚᱱ {H} ᱥᱮᱨᱢᱟ ᱯᱩᱨᱟᱹᱣ ᱞᱟᱦᱟ ᱨᱮ ᱚᱲᱟᱜ ᱟᱠᱷᱨᱤᱧ ᱠᱷᱟᱱ, ᱚᱱᱟ ᱨᱮ ᱦᱟᱛᱟᱣ ᱫᱷᱟᱨᱟ 123 (ᱢᱟᱨᱮ 80C) ᱨᱮᱭᱟᱜ ᱡᱚᱛᱚ ᱠᱟᱴᱟᱣ ᱨᱩᱣᱟᱹᱲᱚᱜᱼᱟ᱾'.format(**_F),
            'ᱡᱤᱣᱤ ᱵᱤᱢᱟ ᱯᱚᱞᱤᱥᱤ: ᱮᱛᱦᱚᱵ ᱠᱷᱚᱱ {L} ᱥᱮᱨᱢᱟ ᱵᱷᱤᱛᱨᱤ ᱵᱚᱸᱫᱚ (ᱢᱤᱫ ᱯᱨᱤᱢᱤᱭᱟᱢ) ᱥᱮ {L} ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱯᱨᱤᱢᱤᱭᱟᱢ ᱮᱢ ᱞᱟᱦᱟ ᱨᱮ᱾ UTI ᱥᱮ LIC Mutual Fund ᱨᱮᱭᱟᱜ ULIP: {U} ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱮᱢ ᱞᱟᱦᱟ ᱨᱮ᱾ ᱢᱟᱱᱡᱩᱨ eligible issue ᱨᱮᱭᱟᱜ ᱥᱮᱭᱟᱨ: {S} ᱥᱮᱨᱢᱟ ᱵᱷᱤᱛᱨᱤ ᱟᱠᱷᱨᱤᱧ᱾ SCSS ᱥᱮ ᱢᱚᱬᱮ ᱥᱮᱨᱢᱟ ᱰᱟᱠᱣᱟᱨ ᱡᱚᱢᱟ: {D} ᱥᱮᱨᱢᱟ ᱞᱟᱦᱟ ᱨᱮ ᱚᱰᱚᱠ ᱴᱟᱠᱟ ᱨᱮ ᱴᱮᱠᱥ, ᱞᱟᱦᱟ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ ᱥᱩᱫ ᱠᱟᱴᱟᱣ ᱠᱟᱛᱮ᱾ ᱵᱤᱢᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱯᱮᱱᱥᱚᱱ ᱡᱚᱡᱚᱱᱟ (ᱢᱟᱨᱮ 80CCC): ᱡᱟᱦᱟᱸ ᱧᱟᱢᱚᱜ ᱡᱚᱛᱚ ᱨᱮ ᱴᱮᱠᱥ᱾'.format(**_F),
            'ᱫᱷᱟᱨᱟ 82 ᱥᱮ 86 ᱨᱮᱭᱟᱜ ᱪᱷᱩᱴ ᱛᱮ ᱠᱤᱨᱤᱧ ᱱᱟᱣᱟ ᱚᱲᱟᱜ {G} ᱥᱮᱨᱢᱟ ᱵᱷᱤᱛᱨᱤ ᱟᱠᱷᱨᱤᱧ: ᱪᱷᱩᱴ ᱯᱩᱧᱡᱤ ᱞᱟᱵᱷ ᱞᱮᱠᱟᱛᱮ ᱨᱩᱣᱟᱹᱲᱚᱜᱼᱟ᱾ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ ᱫᱚ ᱡᱚᱛᱚ ᱨᱤᱡᱤᱢ ᱨᱮ ᱱᱚᱣᱟ ᱴᱟᱠᱟ ᱥᱟᱶ ᱟᱨ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ ᱟᱢᱟᱜ ᱴᱮᱠᱥ ᱨᱮᱭᱟᱜ ᱯᱷᱟᱨᱟᱠ ᱠᱟᱱᱟ᱾'.format(**_F),
        ]),
        ('ᱱᱚᱣᱟ ᱧᱮᱞ ᱢᱮ', [
            'ᱱᱚᱣᱟ ᱠᱟᱴᱟᱣ ᱠᱚ ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ ᱜᱮ ᱧᱟᱢᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 202(2))᱾ ᱟᱢ ᱡᱚᱠᱷᱚᱱ ᱦᱚᱸ ᱠᱟᱴᱟᱣ ᱵᱟᱝ ᱦᱟᱛᱟᱣ ᱞᱮᱫᱟ ᱠᱷᱟᱱ ᱡᱟᱦᱟᱱ ᱦᱚ ᱵᱟᱝ ᱨᱩᱣᱟᱹᱲᱚᱜᱼᱟ᱾ ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱱᱚᱣᱟ ᱴᱟᱠᱟ ᱟᱲᱟᱜᱚᱜᱼᱟ ᱢᱮᱱᱛᱮ ᱟᱹᱭᱤᱱ ᱵᱟᱝ ᱢᱮᱱᱟᱜᱼᱟ, ᱚᱱᱟᱛᱮ ᱵᱟᱨᱭᱟ ᱨᱤᱡᱤᱢ ᱩᱫᱩᱜ ᱟᱠᱟᱱᱟ᱾',
            'ᱵᱤᱢᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ULIP ᱫᱚ Schedule XV ᱨᱮ ᱡᱤᱣᱤ ᱵᱤᱢᱟ ᱯᱚᱞᱤᱥᱤ ᱠᱟᱱᱟ, ᱚᱱᱟᱛᱮ ᱚᱞ {L} ᱥᱮᱨᱢᱟ ᱱᱤᱭᱚᱢ ᱥᱮᱫ ᱩᱫᱩᱜᱮᱫᱟ; ᱟᱢᱟᱜ ᱵᱤᱢᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱥᱮ ᱴᱮᱠᱥ ᱵᱤᱥᱮᱥᱚᱜ ᱵᱟᱰᱟᱭᱤᱡ ᱠᱩᱞᱤ ᱢᱮ᱾'.format(**_F),
            'ᱚᱲᱟᱜ ᱟᱠᱷᱨᱤᱧ ᱠᱷᱟᱱ ᱦᱚᱢ ᱞᱚᱱ ᱨᱮᱭᱟᱜ ᱥᱩᱫ ᱫᱚᱦᱲᱟ ᱵᱟᱝ ᱦᱟᱛᱟᱣᱚᱜᱼᱟ᱾ 2026-27 ᱞᱟᱦᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱞᱟᱹᱜᱤᱫ ᱱᱚᱣᱟ ᱜᱮ ᱱᱤᱭᱚᱢ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱹᱭᱤᱱ, 1961 ᱨᱮ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ᱾',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'ᱟᱢ ᱪᱮᱫ ᱟᱠᱷᱨᱤᱧ, ᱵᱚᱸᱫᱚ ᱥᱮ ᱚᱰᱚᱠ ᱠᱮᱜᱼᱟᱢ',
    'What was it?':
        'ᱚᱱᱟ ᱪᱮᱫ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'ᱦᱚᱢ ᱞᱚᱱ ᱛᱮ ᱠᱤᱨᱤᱧ ᱚᱲᱟᱜ (ᱢᱩᱞ ᱴᱟᱠᱟ ᱥᱮ ᱥᱴᱟᱢᱯ ᱰᱤᱭᱩᱴᱤ ᱨᱮᱭᱟᱜ ᱠᱟᱴᱟᱣ ᱦᱟᱛᱟᱣ)',
    'Life insurance policy, regular premiums':
        'ᱡᱤᱣᱤ ᱵᱤᱢᱟ ᱯᱚᱞᱤᱥᱤ, ᱱᱤᱭᱚᱢ ᱛᱮ ᱯᱨᱤᱢᱤᱭᱟᱢ',
    'Life insurance policy, single premium':
        'ᱡᱤᱣᱤ ᱵᱤᱢᱟ ᱯᱚᱞᱤᱥᱤ, ᱢᱤᱫ ᱯᱨᱤᱢᱤᱭᱟᱢ',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 ᱡᱚᱡᱚᱱᱟ) ᱥᱮ LIC Mutual Fund ᱨᱮᱭᱟᱜ ULIP',
    'Shares or debentures of an approved eligible issue':
        'ᱢᱟᱱᱡᱩᱨ eligible issue ᱨᱮᱭᱟᱜ ᱥᱮᱭᱟᱨ ᱥᱮ ᱰᱤᱵᱮᱧᱪᱟᱨ',
    'Senior Citizens’ Savings Scheme deposit':
        'ᱦᱟᱲᱟᱢ ᱦᱚᱲ ᱵᱟᱧᱪᱟᱣ ᱡᱚᱡᱚᱱᱟ (SCSS) ᱨᱮᱭᱟᱜ ᱡᱚᱢᱟ',
    'Five-year post office time deposit':
        'ᱢᱚᱬᱮ ᱥᱮᱨᱢᱟ ᱰᱟᱠᱣᱟᱨ ᱢᱤᱭᱟᱫᱤ ᱡᱚᱢᱟ',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC ᱥᱮ ᱮᱴᱟᱜ ᱵᱤᱢᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ᱯᱮᱱᱥᱚᱱ ᱡᱚᱡᱚᱱᱟ (ᱢᱟᱨᱮ 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'ᱚᱲᱟᱜ ᱟᱠᱷᱨᱤᱧ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱵᱟᱧᱪᱟᱣ ᱞᱟᱹᱜᱤᱫ ᱠᱤᱨᱤᱧ ᱱᱟᱣᱟ ᱚᱲᱟᱜ (ᱫᱷᱟᱨᱟ 82)',
    'New house bought to save tax on another sale (section 86)':
        'ᱮᱴᱟᱜ ᱟᱠᱷᱨᱤᱧ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱵᱟᱧᱪᱟᱣ ᱞᱟᱹᱜᱤᱫ ᱠᱤᱨᱤᱧ ᱱᱟᱣᱟ ᱚᱲᱟᱜ (ᱫᱷᱟᱨᱟ 86)',
    'Start date':
        'ᱮᱛᱦᱚᱵ ᱢᱟᱹᱦᱤᱛ',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'ᱚᱲᱟᱜ: ᱡᱟᱦᱟᱸ ᱢᱟᱦᱟᱸ ᱫᱚᱠᱷᱚᱞ ᱧᱟᱢᱠᱮᱫᱟ᱾ ᱯᱚᱞᱤᱥᱤ, ᱡᱚᱡᱚᱱᱟ ᱥᱮ ᱡᱚᱢᱟ: ᱡᱟᱦᱟᱸ ᱢᱟᱦᱟᱸ ᱮᱛᱦᱚᱵᱮᱱᱟ᱾ ᱥᱮᱭᱟᱨ: ᱡᱟᱦᱟᱸ ᱢᱟᱦᱟᱸ ᱨᱮᱡᱤᱥᱴᱟᱨ ᱨᱮ ᱟᱢᱟᱜ ᱧᱩᱛᱩᱢ ᱚᱞᱮᱱᱟ᱾ ᱱᱟᱣᱟ ᱚᱲᱟᱜ: ᱡᱟᱦᱟᱸ ᱢᱟᱦᱟᱸ ᱠᱤᱨᱤᱧ ᱥᱮ ᱵᱮᱱᱟᱣ ᱪᱟᱵᱟᱭᱮᱱᱟ᱾',
    'Date you sold, stopped or withdrew':
        'ᱟᱠᱷᱨᱤᱧ, ᱵᱚᱸᱫᱚ ᱥᱮ ᱚᱰᱚᱠ ᱢᱟᱹᱦᱤᱛ',
    'Leave it blank to see what happens if you do it today.':
        'ᱠᱷᱟᱹᱞᱤ ᱵᱟᱹᱜᱤ ᱠᱷᱟᱱ ᱛᱮᱦᱮᱧ ᱠᱟᱹᱢᱤ ᱠᱷᱟᱱ ᱪᱮᱫ ᱦᱩᱭᱩᱜᱼᱟ ᱩᱫᱩᱜᱚᱜᱼᱟ᱾',
    'Years of premiums paid':
        'ᱛᱤᱱᱟᱹᱜ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱯᱨᱤᱢᱤᱭᱟᱢ ᱮᱢᱟᱠᱟᱫᱟ',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'ᱱᱤᱭᱚᱢ ᱛᱮ ᱯᱨᱤᱢᱤᱭᱟᱢ ᱡᱤᱣᱤ ᱵᱤᱢᱟ ᱯᱚᱞᱤᱥᱤ ᱥᱮ ULIP: ᱟᱢ ᱛᱤᱱᱟᱹᱜ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱯᱨᱤᱢᱤᱭᱟᱢ ᱮᱢᱟᱠᱟᱫᱟ',
    'The money':
        'ᱴᱟᱠᱟ',
    'Deduction or exemption you claimed on it':
        'ᱱᱚᱣᱟ ᱨᱮ ᱦᱟᱛᱟᱣ ᱠᱟᱴᱟᱣ ᱥᱮ ᱪᱷᱩᱴ',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'ᱚᱲᱟᱜ, ᱯᱚᱞᱤᱥᱤ, ULIP ᱥᱮ ᱥᱮᱭᱟᱨ: ᱥᱮᱨᱢᱟ ᱠᱚ ᱨᱮ ᱫᱷᱟᱨᱟ 123 (ᱢᱟᱨᱮ 80C) ᱞᱟᱛᱟᱨ ᱦᱟᱛᱟᱣ ᱢᱩᱴ ᱠᱟᱴᱟᱣ᱾ ᱱᱟᱣᱟ ᱚᱲᱟᱜ: ᱡᱟᱦᱟᱸ ᱯᱩᱧᱡᱤ ᱞᱟᱵᱷ ᱨᱮ ᱴᱮᱠᱥ ᱵᱟᱝ ᱮᱢ ᱞᱮᱫᱟ᱾',
    'Amount you received or withdrew':
        'ᱧᱟᱢ ᱥᱮ ᱚᱰᱚᱠ ᱴᱟᱠᱟ',
    'Deposit or pension plan: what you got, interest included':
        'ᱡᱚᱢᱟ ᱥᱮ ᱯᱮᱱᱥᱚᱱ ᱡᱚᱡᱚᱱᱟ: ᱡᱟᱦᱟᱸ ᱧᱟᱢᱠᱮᱫᱟ, ᱥᱩᱫ ᱥᱟᱶ',
    'Interest already taxed in earlier years':
        'ᱞᱟᱦᱟ ᱥᱮᱨᱢᱟ ᱠᱚ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ ᱥᱩᱫ',
    'Deposit: interest you showed in earlier returns':
        'ᱡᱚᱢᱟ: ᱞᱟᱦᱟ ᱨᱤᱴᱟᱨᱱ ᱨᱮ ᱩᱫᱩᱜ ᱥᱩᱫ',
    'Did you claim the deduction on what you put in?':
        'ᱡᱚᱢᱟ ᱴᱟᱠᱟ ᱨᱮ ᱠᱟᱴᱟᱣ ᱦᱟᱛᱟᱣ ᱞᱮᱫᱟ ᱥᱮ?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'ᱡᱚᱢᱟ ᱥᱮ ᱯᱮᱱᱥᱚᱱ ᱡᱚᱡᱚᱱᱟ: ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ ᱫᱷᱟᱨᱟ 123 (ᱢᱟᱨᱮ 80C ᱥᱮ 80CCC) ᱨᱮᱭᱟᱜ ᱠᱟᱴᱟᱣ',
    'Your other income that year':
        'ᱚᱱᱟ ᱥᱮᱨᱢᱟ ᱨᱮ ᱟᱢᱟᱜ ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ',
    'What is taxed back':
        'ᱪᱮᱫ ᱫᱚᱦᱲᱟ ᱴᱮᱠᱥ ᱨᱮ ᱦᱤᱡᱩᱜᱼᱟ',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'ᱟᱢ ᱪᱮᱫ ᱟᱠᱷᱨᱤᱧ, ᱵᱚᱸᱫᱚ ᱥᱮ ᱚᱰᱚᱠ ᱠᱮᱜᱼᱟᱢ ᱚᱱᱟ ᱵᱟᱪᱷᱟᱣ ᱢᱮ, ᱟᱨ ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱮᱛᱦᱚᱵ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾',
    'When each tax saver unlocks':
        'ᱡᱚᱛᱚ ᱴᱮᱠᱥ ᱵᱟᱧᱪᱟᱣ ᱛᱤᱥ ᱡᱷᱤᱡᱚᱜᱼᱟ',
    'SCSS interest and tax':
        'SCSS ᱨᱮᱭᱟᱜ ᱥᱩᱫ ᱟᱨ ᱴᱮᱠᱥ',
    'The rules did not load. Reload the page.':
        'ᱱᱤᱭᱚᱢ ᱠᱚ ᱵᱟᱝ ᱞᱚᱰᱚᱜ ᱞᱮᱱᱟ᱾ ᱥᱟᱦᱴᱟ ᱫᱚᱦᱲᱟ ᱡᱷᱤᱡ ᱢᱮ᱾',
    'Enter the start date.':
        'ᱮᱛᱦᱚᱵ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾',
    'The date you sold, stopped or withdrew is before the start date.':
        'ᱟᱠᱷᱨᱤᱧ, ᱵᱚᱸᱫᱚ ᱥᱮ ᱚᱰᱚᱠ ᱢᱟᱹᱦᱤᱛ ᱫᱚ ᱮᱛᱦᱚᱵ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱞᱟᱦᱟ ᱨᱮ ᱢᱮᱱᱟᱜᱼᱟ᱾',
    'Enter the deduction or exemption you claimed on it.':
        'ᱱᱚᱣᱟ ᱨᱮ ᱦᱟᱛᱟᱣ ᱠᱟᱴᱟᱣ ᱥᱮ ᱪᱷᱩᱴ ᱚᱞ ᱢᱮ᱾',
    'Enter the amount you received or withdrew.':
        'ᱧᱟᱢ ᱥᱮ ᱚᱰᱚᱠ ᱴᱟᱠᱟ ᱚᱞ ᱢᱮ᱾',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'ᱟᱠᱷᱨᱤᱧ ᱥᱮ ᱚᱰᱚᱠ ᱢᱟᱹᱦᱤᱛ ᱵᱟᱝ ᱚᱞᱟᱠᱟᱱᱟ, ᱚᱱᱟᱛᱮ ᱛᱮᱦᱮᱧ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱛᱟᱣ ᱟᱠᱟᱱᱟ᱾',
    'Amount you received':
        'ᱧᱟᱢ ᱴᱟᱠᱟ',
    'Less interest already taxed':
        'ᱠᱟᱴᱟᱣ: ᱞᱟᱦᱟ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ ᱥᱩᱫ',
    'Deduction or exemption you claimed':
        'ᱦᱟᱛᱟᱣ ᱠᱟᱴᱟᱣ ᱥᱮ ᱪᱷᱩᱴ',
    'Safe date':
        'ᱵᱟᱹᱧᱪᱟᱣ ᱢᱟᱹᱦᱤᱛ',
    'Safe after':
        'ᱵᱟᱹᱧᱪᱟᱣ, ᱱᱚᱣᱟ ᱛᱟᱭᱚᱢ',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'ᱱᱚᱣᱟ ᱡᱚᱡᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱵᱟᱹᱧᱪᱟᱣ ᱢᱟᱹᱦᱤᱛ ᱵᱟᱹᱱᱩᱜᱼᱟ: ᱱᱚᱣᱟ ᱠᱷᱚᱱ ᱡᱟᱦᱟᱸ ᱧᱟᱢᱚᱜ, ᱥᱟᱨᱮᱱᱰᱟᱨ ᱨᱮ ᱥᱮ ᱯᱮᱱᱥᱚᱱ ᱞᱮᱠᱟᱛᱮ, ᱧᱟᱢ ᱥᱮᱨᱢᱟ ᱨᱮ ᱜᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱚᱜᱼᱟ᱾',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'ᱡᱟᱦᱟᱱ ᱦᱚ ᱫᱚᱦᱲᱟ ᱴᱮᱠᱥ ᱨᱮ ᱵᱟᱝ ᱦᱤᱡᱩᱜᱼᱟ: ᱡᱚᱢᱟ ᱴᱟᱠᱟ ᱨᱮ ᱟᱢ ᱠᱟᱴᱟᱣ ᱵᱟᱝ ᱦᱟᱛᱟᱣ ᱞᱮᱫᱟ᱾',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'ᱡᱟᱦᱟᱱ ᱦᱚ ᱫᱚᱦᱲᱟ ᱴᱮᱠᱥ ᱨᱮ ᱵᱟᱝ ᱦᱤᱡᱩᱜᱼᱟ: ᱞᱟᱦᱟ ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫ ᱥᱩᱫ ᱱᱚᱣᱟ ᱴᱟᱠᱟ ᱥᱟᱶ ᱥᱟᱢᱟᱱ ᱥᱮ ᱵᱟᱹᱲᱛᱤ᱾',
    'Nothing is taxed back: you are past the safe date.':
        'ᱡᱟᱦᱟᱱ ᱦᱚ ᱫᱚᱦᱲᱟ ᱴᱮᱠᱥ ᱨᱮ ᱵᱟᱝ ᱦᱤᱡᱩᱜᱼᱟ: ᱟᱢ ᱵᱟᱹᱧᱪᱟᱣ ᱢᱟᱹᱦᱤᱛ ᱯᱟᱨᱚᱢ ᱠᱮᱜᱼᱟᱢ᱾',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'ᱥᱩᱫ ᱨᱮ ᱡᱚᱛᱚ ᱥᱮᱨᱢᱟ ᱞᱮᱠᱟ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱚᱜᱼᱟ; ᱢᱤᱭᱟᱫ ᱞᱟᱦᱟ ᱨᱮ ᱚᱰᱚᱠ ᱨᱮ ᱜᱮ ᱱᱚᱶᱟ ᱞᱮᱠᱟ ᱴᱮᱠᱥ᱾',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'ᱟᱢ ᱫᱷᱟᱨᱟ 123 (ᱢᱟᱨᱮ 80C) ᱞᱟᱛᱟᱨ ᱠᱟᱴᱟᱣ ᱦᱟᱛᱟᱣ ᱢᱩᱞ ᱴᱟᱠᱟ, ᱥᱴᱟᱢᱯ ᱰᱤᱭᱩᱴᱤ ᱟᱨ ᱨᱮᱡᱤᱥᱴᱨᱮᱥᱚᱱ ᱜᱮ ᱨᱩᱣᱟᱹᱲᱚᱜᱼᱟ᱾ ᱦᱚᱢ ᱞᱚᱱ ᱨᱮᱭᱟᱜ ᱥᱩᱫ ᱵᱟᱝ ᱨᱩᱣᱟᱹᱲᱚᱜᱼᱟ᱾',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'ᱱᱚᱣᱟ ᱱᱤᱭᱚᱢ UTI ᱟᱨ LIC Mutual Fund ᱡᱚᱡᱚᱱᱟ ᱞᱟᱹᱜᱤᱫ ᱚᱞ ᱟᱠᱟᱱᱟ᱾ ᱵᱤᱢᱟ ᱠᱚᱢᱯᱟᱱᱤ ᱨᱮᱭᱟᱜ ULIP ᱫᱚ ᱟᱹᱭᱤᱱ ᱨᱮ ᱡᱤᱣᱤ ᱵᱤᱢᱟ ᱯᱚᱞᱤᱥᱤ ᱠᱟᱱᱟ: ᱟᱢᱟᱜ ᱡᱚᱡᱚᱱᱟ ᱨᱮ ᱚᱠᱟ ᱱᱤᱭᱚᱢ ᱞᱟᱹᱜᱩᱜᱼᱟ ᱧᱮᱞ ᱢᱮ᱾',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'ᱯᱮ ᱥᱮᱨᱢᱟ ᱚᱱᱟ ᱢᱟᱦᱟᱸ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ ᱡᱟᱦᱟᱸ ᱢᱟᱦᱟᱸ ᱥᱫᱚᱥ ᱥᱮ ᱰᱤᱵᱮᱧᱪᱟᱨ ᱫᱟᱨᱤ ᱠᱚᱣᱟᱜ ᱨᱮᱡᱤᱥᱴᱟᱨ ᱨᱮ ᱟᱢᱟᱜ ᱧᱩᱛᱩᱢ ᱚᱞᱮᱱᱟ᱾',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'ᱡᱚᱢᱟ ᱦᱚᱲ ᱜᱩᱡᱩᱜ ᱠᱷᱟᱱ ᱱᱚᱢᱤᱱᱤ ᱥᱮ ᱟᱹᱭᱤᱱ ᱣᱟᱨᱤᱥ ᱧᱟᱢ ᱴᱟᱠᱟ ᱨᱮ ᱱᱚᱶᱟ ᱞᱮᱠᱟ ᱴᱮᱠᱥ ᱵᱟᱝ ᱞᱟᱹᱜᱤᱫᱚᱜᱼᱟ, ᱞᱟᱦᱟ ᱨᱮ ᱴᱮᱠᱥ ᱵᱟᱝ ᱞᱟᱹᱜᱤᱫ ᱥᱩᱫ ᱵᱟᱹᱜᱤ ᱠᱟᱛᱮ᱾',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'ᱫᱷᱟᱨᱟ 82 ᱪᱷᱩᱴ ᱴᱟᱠᱟ ᱱᱟᱣᱟ ᱚᱲᱟᱜ ᱨᱮᱭᱟᱜ ᱠᱷᱚᱨᱚᱪ ᱠᱷᱚᱱ ᱠᱟᱴᱟᱣᱟᱭ, ᱚᱱᱟᱛᱮ ᱚᱱᱟ ᱨᱮ ᱟᱢᱟᱜ ᱞᱟᱵᱷ ᱚᱛᱟᱠᱜᱮ ᱦᱤᱲᱤᱧᱚᱜᱼᱟ᱾ ᱦᱟᱹᱱᱤ ᱨᱮ ᱟᱠᱷᱨᱤᱧ ᱠᱷᱟᱱ ᱦᱟᱹᱱᱤ ᱚᱛᱟᱠᱜᱮ ᱠᱚᱢᱚᱜᱼᱟ᱾',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'ᱟᱹᱭᱤᱱ ᱱᱚᱣᱟ ᱚᱱᱟ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱟᱨᱡᱟᱣ ᱞᱮᱠᱟᱛᱮ ᱢᱟᱱᱟᱣᱟᱭ ᱡᱟᱦᱟᱸ ᱨᱮ ᱟᱢ ᱟᱠᱷᱨᱤᱧ, ᱵᱚᱸᱫᱚ ᱥᱮ ᱚᱰᱚᱠ ᱠᱮᱜᱼᱟᱢ᱾ ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱨᱮ ᱱᱚᱣᱟ ᱟᱲᱟᱜᱚᱜᱼᱟ ᱢᱮᱱᱛᱮ ᱵᱟᱝ ᱢᱮᱱᱟᱜᱼᱟ, ᱚᱱᱟᱛᱮ ᱵᱟᱨᱭᱟ ᱨᱤᱡᱤᱢ ᱩᱫᱩᱜ ᱟᱠᱟᱱᱟ᱾',
    'Added to your capital gains':
        'ᱟᱢᱟᱜ ᱯᱩᱧᱡᱤ ᱞᱟᱵᱷ ᱨᱮ ᱥᱮᱞᱮᱫ',
    'Added back to your income':
        'ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱨᱮ ᱫᱚᱦᱲᱟ ᱥᱮᱞᱮᱫ',
    'Without it':
        'ᱱᱚᱣᱟ ᱵᱟᱹᱱᱩᱜ ᱠᱷᱟᱱ',
    'With it':
        'ᱱᱚᱣᱟ ᱥᱟᱶ',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱯᱨᱤᱢᱤᱭᱟᱢ'),
    (r"^Safe from " + D + r"\.$",
     '$1 ᱠᱷᱚᱱ ᱵᱟᱹᱧᱪᱟᱣ᱾'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱯᱨᱤᱢᱤᱭᱟᱢ ᱮᱢ ᱛᱟᱭᱚᱢ ᱵᱟᱹᱧᱪᱟᱣ᱾ ᱱᱤᱛ ᱦᱟᱹᱵᱤᱡ ᱮᱢ ᱥᱮᱨᱢᱟ: $2᱾'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'ᱟᱢᱟᱜ ᱯᱩᱧᱡᱤ ᱞᱟᱵᱷ ᱨᱮ ᱥᱮᱞᱮᱫ: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'ᱟᱢᱟᱜ ᱟᱨᱡᱟᱣ ᱨᱮ ᱫᱚᱦᱲᱟ ᱥᱮᱞᱮᱫ: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ $1᱾ ᱵᱟᱹᱲᱛᱤ ᱴᱮᱠᱥ: ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ ᱨᱮ $2, ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ ᱨᱮ $3᱾'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'ᱟᱢ ᱱᱟᱣᱟ ᱚᱲᱟᱜ $1 ᱪᱟᱸᱫᱚ ᱥᱮ ᱠᱚᱢ ᱫᱚᱦᱚ ᱞᱮᱫᱟ, ᱚᱱᱟᱛᱮ ᱞᱟᱵᱷ ᱠᱷᱟᱴᱚ ᱚᱠᱛᱚ ᱨᱮᱭᱟᱜ ᱟᱨ ᱥᱞᱮᱵ ᱫᱚᱨ ᱛᱮ ᱴᱮᱠᱥ᱾'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'ᱟᱢ ᱱᱟᱣᱟ ᱚᱲᱟᱜ $1 ᱪᱟᱸᱫᱚ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱫᱚᱦᱚ ᱞᱮᱫᱟ, ᱚᱱᱟᱛᱮ ᱞᱟᱵᱷ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱚ ᱨᱮᱭᱟᱜ, $2 ᱨᱮ ᱴᱮᱠᱥ᱾'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'ᱫᱷᱟᱨᱟ 86(7) ᱪᱷᱩᱴ ᱴᱟᱠᱟ ᱨᱮ ᱱᱟᱣᱟ ᱚᱲᱟᱜ ᱟᱠᱷᱨᱤᱧ ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱡᱤᱞᱤᱧ ᱚᱠᱛᱚ ᱯᱩᱧᱡᱤ ᱞᱟᱵᱷ ᱞᱮᱠᱟᱛᱮ $1 ᱨᱮ ᱴᱮᱠᱥ ᱞᱟᱹᱜᱤᱫᱟ᱾'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'ᱴᱮᱠᱥ $1 ᱨᱮᱭᱟᱜ ᱫᱚᱨ ᱛᱮ ᱞᱮᱠᱷᱟ ᱟᱠᱟᱱᱟ; ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ $2 ᱨᱮᱭᱟᱜ ᱫᱚᱨ ᱱᱚᱣᱟ ᱥᱟᱭᱤᱴ ᱨᱮ ᱵᱟᱹᱱᱩᱜᱼᱟ᱾'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 ᱞᱟᱦᱟ ᱨᱮᱭᱟᱜ ᱴᱮᱠᱥ ᱥᱮᱨᱢᱟ ᱞᱟᱹᱜᱤᱫ ᱱᱚᱣᱟ ᱜᱮ ᱱᱤᱭᱚᱢ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱹᱭᱤᱱ, $2 ᱨᱮ ᱛᱟᱦᱮᱸ ᱠᱟᱱᱟ᱾'),
    (r"^Safe date: " + D + r"$",
     'ᱵᱟᱹᱧᱪᱟᱣ ᱢᱟᱹᱦᱤᱛ: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'ᱵᱟᱹᱧᱪᱟᱣ, ᱱᱚᱣᱟ ᱛᱟᱭᱚᱢ: $1 ᱥᱮᱨᱢᱟ ᱨᱮᱭᱟᱜ ᱯᱨᱤᱢᱤᱭᱟᱢ'),
]
