"""Manipuri page mni/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='ꯂꯣꯛ-ꯏꯟ ꯊꯨꯒꯥꯏꯔꯕꯗ ꯇꯦꯛꯁ',
    title='ꯃꯃꯥꯡꯗ ꯌꯣꯟꯈꯤꯕꯔꯥ ꯅꯠꯇ꯭ꯔꯒ ꯂꯦꯄꯍꯟꯈꯤꯕꯔꯥ? ꯂꯣꯛ-ꯏꯟ ꯊꯨꯒꯥꯏꯔꯕꯗ ꯇꯦꯛꯁ (Schedule XV), ꯃꯤꯇꯩꯂꯣꯟꯗ' + " | " + C.SITE_NAME,
    desc='ꯌꯨꯝ ꯆꯍꯤ {H} ꯃꯅꯨꯡꯗ ꯌꯣꯟꯈꯤꯕꯔꯥ, ꯄꯣꯂꯤꯁꯤ ꯂꯦꯄꯍꯟꯈꯤꯕꯔꯥ, SCSS ꯅꯠꯇ꯭ꯔꯒ ꯄꯣꯁ꯭ꯠ ꯑꯣꯐꯤꯁ ꯗꯤꯄꯣꯖꯤꯠ ꯃꯃꯥꯡꯗ ꯂꯧꯊꯣꯛꯈꯤꯕꯔꯥ? ꯑꯃꯨꯛ ꯍꯟꯅ ꯍꯥꯞꯆꯤꯟꯕ ꯗꯤꯗꯛꯁꯟ, ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯑꯀꯥꯏꯕ ꯂꯩꯇꯕ ꯇꯥꯡ ꯌꯦꯡꯕꯤꯌꯨ꯫'.format(**_F),
    blurb='ꯌꯨꯝ, ꯄꯣꯂꯤꯁꯤ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯄꯣꯖꯤꯠ ꯃꯃꯥꯡꯗ ꯊꯨꯒꯥꯏꯈꯤꯕꯔꯥ? ꯀꯌꯥ ꯑꯃꯨꯛ ꯍꯟꯅ ꯇꯦꯛꯁꯇ ꯂꯥꯛꯀꯅꯤ, ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯑꯀꯥꯏꯕ ꯂꯩꯇꯕ ꯇꯥꯡ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    h1='ꯃꯃꯥꯡꯗ ꯌꯣꯟꯈꯤꯕꯔꯥ ꯅꯠꯇ꯭ꯔꯒ ꯂꯦꯄꯍꯟꯈꯤꯕꯔꯥ? ꯀꯔꯤ ꯑꯃꯨꯛ ꯍꯟꯅ ꯇꯦꯛꯁꯇ ꯂꯥꯛꯀꯅꯤ',
    lede='ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯒꯤ ꯇꯦꯛꯁ ꯀꯟꯊꯣꯛꯄ ꯈꯔꯅ ꯃꯑꯣꯡ ꯃꯇꯧ ꯂꯩꯅꯅ ꯂꯥꯀꯏ: ꯌꯨꯝ ꯌꯥꯝꯅ ꯊꯨꯅ ꯌꯣꯟꯂꯕꯗ, ꯄꯣꯂꯤꯁꯤ ꯂꯦꯄꯍꯟꯂꯕꯗ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯄꯣꯖꯤꯠ ꯊꯨꯒꯥꯏꯔꯕꯗ, ꯂꯧꯈꯤꯕ ꯗꯤꯗꯛꯁꯟ ꯑꯗꯨ ꯏꯟꯀꯝ ꯑꯣꯏꯅ ꯍꯜꯂꯛꯀꯅꯤ꯫ ꯅꯍꯥꯛꯅ ꯀꯔꯤ ꯇꯧꯈꯤꯕꯒꯦ ꯈꯅꯕꯤꯌꯨ, ꯇꯥꯡ ꯑꯃꯁꯨꯡ ꯁꯦꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ, ꯑꯗꯨꯒ ꯀꯌꯥ ꯑꯃꯨꯛ ꯍꯟꯅ ꯍꯥꯞꯆꯤꯟꯕꯒꯦ, ꯔꯦꯖꯤꯝ ꯈꯨꯗꯤꯡꯗ ꯍꯦꯟꯕ ꯇꯦꯛꯁ, ꯑꯃꯁꯨꯡ ꯀꯔꯝꯕ ꯇꯥꯡꯗꯒꯤ ꯃꯁꯤ ꯑꯀꯥꯏꯕ ꯂꯩꯇꯕ ꯑꯣꯏꯔꯃꯒꯅꯤ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    small='ꯗꯤꯗꯛꯁꯟ ꯅꯠꯇ꯭ꯔꯒ ꯑꯦꯛꯖꯦꯝꯁꯟ ꯑꯗꯨ ꯅꯍꯥꯛꯅ ꯌꯣꯟꯈꯤꯕ, ꯂꯦꯄꯍꯟꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯜ ꯂꯧꯊꯣꯛꯈꯤꯕ ꯇꯦꯛꯁ ꯆꯍꯤꯒꯤ ꯏꯟꯀꯝ ꯑꯣꯏꯅ ꯍꯜꯂꯛꯀꯅꯤ (Schedule XV, ꯄꯦꯔꯥ 4 ꯑꯃꯁꯨꯡ 5; ꯁꯦꯛꯁꯟ 82 ꯑꯃꯁꯨꯡ 86)꯫ ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯍꯥꯌꯕꯁꯤ ꯆꯍꯤ ꯑꯗꯨꯗ ꯁꯦꯜ ꯑꯁꯤ ꯌꯥꯎꯅ ꯑꯃꯁꯨꯡ ꯌꯥꯎꯗꯅ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯀꯤ ꯈꯦꯠꯅꯕꯅꯤ, ꯔꯤꯕꯦꯠ, ꯁꯔꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ ꯁꯦꯁ ꯌꯥꯎꯅ꯫' + " " + SHORT,
    secs=[
        ('ꯃꯁꯤꯡ ꯀꯔꯝꯅ ꯊꯤꯕꯒꯦ', [
            'ꯍꯜꯂꯛꯂꯤꯕ ꯑꯗꯨ ꯅꯍꯥꯛꯅ ꯌꯣꯟꯈꯤꯕ, ꯂꯦꯄꯍꯟꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯜ ꯂꯧꯊꯣꯛꯈꯤꯕ ꯇꯦꯛꯁ ꯆꯍꯤꯒꯤ ꯏꯟꯀꯝꯅꯤ (ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯠ, 2025 ꯒꯤ Schedule XV, ꯄꯦꯔꯥ 4 ꯑꯃꯁꯨꯡ 5)꯫ ꯌꯨꯝ ꯐꯪꯈꯤꯕ ꯇꯦꯛꯁ ꯆꯍꯤ ꯂꯣꯏꯔꯕ ꯃꯇꯨꯡꯗꯒꯤ ꯆꯍꯤ {H} ꯃꯄꯨꯡ ꯐꯥꯗ꯭ꯔꯤꯉꯩꯗ ꯌꯨꯝ ꯌꯣꯟꯂꯕꯗ, ꯃꯗꯨꯗ ꯂꯧꯈꯤꯕ ꯁꯦꯛꯁꯟ 123 (ꯑꯔꯤꯕ 80C) ꯒꯤ ꯗꯤꯗꯛꯁꯟ ꯈꯨꯗꯤꯡꯃꯛ ꯍꯜꯂꯛꯀꯅꯤ꯫'.format(**_F),
            'ꯂꯥꯏꯐ ꯏꯟꯁꯨꯔꯦꯟꯁ ꯄꯣꯂꯤꯁꯤ: ꯍꯧꯔꯀꯄꯗꯒꯤ ꯆꯍꯤ {L} ꯃꯅꯨꯡꯗ ꯂꯦꯄꯍꯟꯂꯕꯗ (ꯄ꯭ꯔꯤꯃꯤꯌꯝ ꯑꯃꯈꯛ) ꯅꯠꯇ꯭ꯔꯒ ꯆꯍꯤ {L} ꯒꯤ ꯄ꯭ꯔꯤꯃꯤꯌꯝ ꯄꯤꯗ꯭ꯔꯤꯉꯩꯗ꯫ UTI ꯅꯠꯇ꯭ꯔꯒ LIC Mutual Fund ꯒꯤ ULIP: ꯆꯍꯤ {U} ꯒꯤ ꯁꯦꯜ ꯄꯤꯗ꯭ꯔꯤꯉꯩꯗ꯫ ꯌꯥꯔꯕ eligible issue ꯒꯤ ꯁꯦꯌꯔ: ꯆꯍꯤ {S} ꯃꯅꯨꯡꯗ ꯌꯣꯟꯂꯕꯗ꯫ SCSS ꯅꯠꯇ꯭ꯔꯒ ꯆꯍꯤ ꯃꯉꯥꯒꯤ ꯄꯣꯁ꯭ꯠ ꯑꯣꯐꯤꯁ ꯗꯤꯄꯣꯖꯤꯠ: ꯆꯍꯤ {D} ꯃꯃꯥꯡꯗ ꯂꯧꯊꯣꯛꯈꯤꯕ ꯁꯦꯂꯗ ꯇꯦꯛꯁ, ꯃꯃꯥꯡꯗ ꯇꯦꯛꯁ ꯊꯥꯈꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ ꯀꯛꯊꯣꯛꯂꯒ꯫ ꯏꯟꯁꯨꯔꯦꯟꯁ ꯀꯝꯄꯦꯅꯤꯒꯤ ꯄꯦꯟꯁꯟ ꯊꯧꯔꯥꯡ (ꯑꯔꯤꯕ 80CCC): ꯐꯪꯂꯤꯕ ꯄꯨꯝꯅꯃꯛꯇ ꯇꯦꯛꯁ꯫'.format(**_F),
            'ꯁꯦꯛꯁꯟ 82 ꯅꯠꯇ꯭ꯔꯒ 86 ꯒꯤ ꯑꯦꯛꯖꯦꯝꯁꯟꯅ ꯂꯧꯈꯤꯕ ꯑꯅꯧꯕ ꯌꯨꯝ ꯆꯍꯤ {G} ꯃꯅꯨꯡꯗ ꯌꯣꯟꯂꯕꯗ: ꯑꯦꯛꯖꯦꯝꯁꯟ ꯑꯗꯨ ꯀꯦꯄꯤꯇꯦꯜ ꯒꯦꯟ ꯑꯣꯏꯅ ꯍꯜꯂꯛꯀꯅꯤ꯫ ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯍꯥꯌꯕꯁꯤ ꯔꯦꯖꯤꯝ ꯈꯨꯗꯤꯡꯗ ꯁꯦꯜ ꯑꯁꯤ ꯌꯥꯎꯅ ꯑꯃꯁꯨꯡ ꯌꯥꯎꯗꯅ ꯅꯍꯥꯛꯀꯤ ꯇꯦꯛꯁꯀꯤ ꯈꯦꯠꯅꯕꯅꯤ꯫'.format(**_F),
        ]),
        ('ꯃꯁꯤ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ', [
            'ꯗꯤꯗꯛꯁꯟ ꯁꯤꯡ ꯑꯁꯤ ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯈꯛꯇ ꯐꯪꯏ (ꯁꯦꯛꯁꯟ 202(2))꯫ ꯅꯍꯥꯛꯅ ꯀꯩꯗꯧꯉꯩꯗꯁꯨ ꯗꯤꯗꯛꯁꯟ ꯂꯧꯈꯤꯗꯕꯗꯤ ꯀꯔꯤꯁꯨ ꯍꯜꯂꯛꯂꯣꯏ꯫ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯁꯦꯜ ꯑꯁꯤ ꯊꯥꯗꯣꯛꯀꯅꯤ ꯍꯥꯌꯅ ꯑꯦꯛꯠꯅ ꯍꯥꯌꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛ ꯎꯠꯂꯤ꯫',
            'ꯏꯟꯁꯨꯔꯦꯟꯁ ꯀꯝꯄꯦꯅꯤꯒꯤ ULIP ꯑꯁꯤ Schedule XV ꯗ ꯂꯥꯏꯐ ꯏꯟꯁꯨꯔꯦꯟꯁ ꯄꯣꯂꯤꯁꯤꯅꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯆꯍꯤ {L} ꯒꯤ ꯅꯤꯌꯃꯗ ꯇꯥꯛꯂꯤ; ꯅꯍꯥꯛꯀꯤ ꯏꯟꯁꯨꯔꯦꯟꯁ ꯀꯝꯄꯦꯅꯤ ꯅꯠꯇ꯭ꯔꯒ ꯇꯦꯛꯁ ꯈꯉꯕ ꯃꯤꯗ ꯍꯪꯕꯤꯌꯨ꯫'.format(**_F),
            'ꯌꯨꯝ ꯌꯣꯟꯂꯕꯗ ꯍꯣꯝ ꯂꯣꯅꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯍꯜꯂꯛꯇꯦ꯫ 2026-27 ꯒꯤ ꯃꯃꯥꯡꯒꯤ ꯇꯦꯛꯁ ꯆꯍꯤꯁꯤꯡꯒꯤꯗꯃꯛ ꯅꯤꯌꯝ ꯑꯁꯤꯁꯤꯡ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯠ, 1961 ꯗ ꯂꯩꯔꯝꯃꯤ꯫',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'ꯅꯍꯥꯛꯅ ꯀꯔꯤ ꯌꯣꯟꯈꯤꯕꯒꯦ, ꯂꯦꯄꯍꯟꯈꯤꯕꯒꯦ ꯅꯠꯇ꯭ꯔꯒ ꯂꯧꯊꯣꯛꯈꯤꯕꯒꯦ',
    'What was it?':
        'ꯃꯗꯨ ꯀꯔꯤꯅꯣ?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'ꯍꯣꯝ ꯂꯣꯅꯅ ꯂꯧꯈꯤꯕ ꯌꯨꯝ (ꯃꯔꯨꯑꯣꯏꯕ ꯁꯦꯜ ꯅꯠꯇ꯭ꯔꯒ ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤꯒꯤ ꯗꯤꯗꯛꯁꯟ ꯂꯧꯈꯤ)',
    'Life insurance policy, regular premiums':
        'ꯂꯥꯏꯐ ꯏꯟꯁꯨꯔꯦꯟꯁ ꯄꯣꯂꯤꯁꯤ, ꯃꯇꯝ ꯃꯇꯝꯒꯤ ꯄ꯭ꯔꯤꯃꯤꯌꯝ',
    'Life insurance policy, single premium':
        'ꯂꯥꯏꯐ ꯏꯟꯁꯨꯔꯦꯟꯁ ꯄꯣꯂꯤꯁꯤ, ꯄ꯭ꯔꯤꯃꯤꯌꯝ ꯑꯃꯈꯛ',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 ꯊꯧꯔꯥꯡ) ꯅꯠꯇ꯭ꯔꯒ LIC Mutual Fund ꯒꯤ ULIP',
    'Shares or debentures of an approved eligible issue':
        'ꯌꯥꯔꯕ eligible issue ꯒꯤ ꯁꯦꯌꯔ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯕꯦꯟꯆꯔ',
    'Senior Citizens’ Savings Scheme deposit':
        'ꯁꯤꯅꯤꯌꯔ ꯁꯤꯇꯤꯖꯦꯟ ꯁꯦꯚꯤꯡ ꯁ꯭ꯀꯤꯝ (SCSS) ꯒꯤ ꯗꯤꯄꯣꯖꯤꯠ',
    'Five-year post office time deposit':
        'ꯆꯍꯤ ꯃꯉꯥꯒꯤ ꯄꯣꯁ꯭ꯠ ꯑꯣꯐꯤꯁ ꯇꯥꯏꯝ ꯗꯤꯄꯣꯖꯤꯠ',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC ꯅꯠꯇ꯭ꯔꯒ ꯑꯇꯣꯞꯄ ꯏꯟꯁꯨꯔꯦꯟꯁ ꯀꯝꯄꯦꯅꯤꯒꯤ ꯄꯦꯟꯁꯟ ꯊꯧꯔꯥꯡ (ꯑꯔꯤꯕ 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'ꯌꯨꯝ ꯌꯣꯟꯈꯤꯕꯒꯤ ꯇꯦꯛꯁ ꯀꯟꯊꯣꯛꯅꯕ ꯂꯧꯈꯤꯕ ꯑꯅꯧꯕ ꯌꯨꯝ (ꯁꯦꯛꯁꯟ 82)',
    'New house bought to save tax on another sale (section 86)':
        'ꯑꯇꯣꯞꯄ ꯌꯣꯟꯕꯒꯤ ꯇꯦꯛꯁ ꯀꯟꯊꯣꯛꯅꯕ ꯂꯧꯈꯤꯕ ꯑꯅꯧꯕ ꯌꯨꯝ (ꯁꯦꯛꯁꯟ 86)',
    'Start date':
        'ꯍꯧꯔꯀꯄ ꯇꯥꯡ',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'ꯌꯨꯝ: ꯌꯨꯝ ꯐꯪꯈꯤꯕ ꯅꯨꯃꯤꯠ꯫ ꯄꯣꯂꯤꯁꯤ, ꯊꯧꯔꯥꯡ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯄꯣꯖꯤꯠ: ꯍꯧꯈꯤꯕ ꯅꯨꯃꯤꯠ꯫ ꯁꯦꯌꯔ: ꯔꯦꯖꯤꯁ꯭ꯇꯔꯗ ꯅꯍꯥꯛꯀꯤ ꯃꯃꯤꯡ ꯏꯈꯤꯕ ꯅꯨꯃꯤꯠ꯫ ꯑꯅꯧꯕ ꯌꯨꯝ: ꯂꯧꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯁꯥꯒꯠꯂꯕ ꯅꯨꯃꯤꯠ꯫',
    'Date you sold, stopped or withdrew':
        'ꯌꯣꯟꯈꯤꯕ, ꯂꯦꯄꯍꯟꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯂꯧꯊꯣꯛꯈꯤꯕ ꯇꯥꯡ',
    'Leave it blank to see what happens if you do it today.':
        'ꯑꯍꯥꯡꯕ ꯊꯃꯂꯕꯗ ꯉꯁꯤ ꯇꯧꯔꯕꯗ ꯀꯔꯤ ꯑꯣꯏꯒꯅꯤ ꯎꯠꯀꯅꯤ꯫',
    'Years of premiums paid':
        'ꯆꯍꯤ ꯀꯌꯥꯒꯤ ꯄ꯭ꯔꯤꯃꯤꯌꯝ ꯄꯤꯈꯤꯕꯒꯦ',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'ꯃꯇꯝ ꯃꯇꯝꯒꯤ ꯄ꯭ꯔꯤꯃꯤꯌꯝꯒꯤ ꯂꯥꯏꯐ ꯏꯟꯁꯨꯔꯦꯟꯁ ꯄꯣꯂꯤꯁꯤ ꯅꯠꯇ꯭ꯔꯒ ULIP: ꯅꯍꯥꯛꯅ ꯆꯍꯤ ꯀꯌꯥꯒꯤ ꯄ꯭ꯔꯤꯃꯤꯌꯝ ꯄꯤꯔꯦ',
    'The money':
        'ꯁꯦꯜ',
    'Deduction or exemption you claimed on it':
        'ꯃꯁꯤꯗ ꯂꯧꯈꯤꯕ ꯗꯤꯗꯛꯁꯟ ꯅꯠꯇ꯭ꯔꯒ ꯑꯦꯛꯖꯦꯝꯁꯟ',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'ꯌꯨꯝ, ꯄꯣꯂꯤꯁꯤ, ULIP ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯌꯔ: ꯆꯍꯤ ꯀꯌꯥꯗ ꯁꯦꯛꯁꯟ 123 (ꯑꯔꯤꯕ 80C) ꯒꯤ ꯃꯈꯥꯗ ꯂꯧꯈꯤꯕ ꯗꯤꯗꯛꯁꯟ ꯄꯨꯝꯅꯃꯛ꯫ ꯑꯅꯧꯕ ꯌꯨꯝ: ꯇꯦꯛꯁ ꯄꯤꯈꯤꯗꯕ ꯀꯦꯄꯤꯇꯦꯜ ꯒꯦꯟ꯫',
    'Amount you received or withdrew':
        'ꯐꯪꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯂꯧꯊꯣꯛꯈꯤꯕ ꯁꯦꯜ',
    'Deposit or pension plan: what you got, interest included':
        'ꯗꯤꯄꯣꯖꯤꯠ ꯅꯠꯇ꯭ꯔꯒ ꯄꯦꯟꯁꯟ ꯊꯧꯔꯥꯡ: ꯐꯪꯈꯤꯕ, ꯏꯟꯇꯔꯦꯁꯠ ꯌꯥꯎꯅ',
    'Interest already taxed in earlier years':
        'ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤꯁꯤꯡꯗ ꯇꯦꯛꯁ ꯊꯥꯈꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ',
    'Deposit: interest you showed in earlier returns':
        'ꯗꯤꯄꯣꯖꯤꯠ: ꯃꯃꯥꯡꯒꯤ ꯔꯤꯇꯔꯅꯗ ꯎꯠꯈꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ',
    'Did you claim the deduction on what you put in?':
        'ꯊꯃꯈꯤꯕ ꯁꯦꯂꯗ ꯗꯤꯗꯛꯁꯟ ꯂꯧꯈꯤꯕꯔꯥ?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'ꯗꯤꯄꯣꯖꯤꯠ ꯅꯠꯇ꯭ꯔꯒ ꯄꯦꯟꯁꯟ ꯊꯧꯔꯥꯡ: ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯁꯦꯛꯁꯟ 123 (ꯑꯔꯤꯕ 80C ꯅꯠꯇ꯭ꯔꯒ 80CCC) ꯒꯤ ꯗꯤꯗꯛꯁꯟ',
    'Your other income that year':
        'ꯆꯍꯤ ꯑꯗꯨꯗ ꯅꯍꯥꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ',
    'What is taxed back':
        'ꯀꯔꯤ ꯑꯃꯨꯛ ꯍꯟꯅ ꯇꯦꯛꯁꯇ ꯂꯥꯛꯀꯅꯤ',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'ꯅꯍꯥꯛꯅ ꯀꯔꯤ ꯌꯣꯟꯈꯤꯕꯒꯦ, ꯂꯦꯄꯍꯟꯈꯤꯕꯒꯦ ꯅꯠꯇ꯭ꯔꯒ ꯂꯧꯊꯣꯛꯈꯤꯕꯒꯦ ꯈꯅꯕꯤꯌꯨ, ꯑꯃꯁꯨꯡ ꯃꯗꯨꯒꯤ ꯍꯧꯔꯀꯄ ꯇꯥꯡ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'When each tax saver unlocks':
        'ꯇꯦꯛꯁ ꯀꯟꯊꯣꯛꯄ ꯈꯨꯗꯤꯡꯃꯛ ꯀꯗꯥꯏꯗ ꯍꯥꯡꯗꯣꯛꯀꯅꯤ',
    'SCSS interest and tax':
        'SCSS ꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ',
    'The rules did not load. Reload the page.':
        'ꯅꯤꯌꯝꯁꯤꯡ ꯂꯣꯗ ꯇꯧꯈꯤꯗꯦ꯫ ꯂꯃꯥꯏ ꯑꯁꯤ ꯑꯃꯨꯛ ꯍꯟꯅ ꯍꯥꯡꯗꯣꯛꯄꯤꯌꯨ꯫',
    'Enter the start date.':
        'ꯍꯧꯔꯀꯄ ꯇꯥꯡ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'The date you sold, stopped or withdrew is before the start date.':
        'ꯌꯣꯟꯈꯤꯕ, ꯂꯦꯄꯍꯟꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯂꯧꯊꯣꯛꯈꯤꯕ ꯇꯥꯡ ꯑꯗꯨ ꯍꯧꯔꯀꯄ ꯇꯥꯡꯒꯤ ꯃꯃꯥꯡꯗ ꯂꯩ꯫',
    'Enter the deduction or exemption you claimed on it.':
        'ꯃꯁꯤꯗ ꯂꯧꯈꯤꯕ ꯗꯤꯗꯛꯁꯟ ꯅꯠꯇ꯭ꯔꯒ ꯑꯦꯛꯖꯦꯝꯁꯟ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'Enter the amount you received or withdrew.':
        'ꯐꯪꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯂꯧꯊꯣꯛꯈꯤꯕ ꯁꯦꯜ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'ꯌꯣꯟꯕ ꯅꯠꯇ꯭ꯔꯒ ꯂꯧꯊꯣꯛꯄꯒꯤ ꯇꯥꯡ ꯍꯥꯞꯆꯤꯟꯈꯤꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯉꯁꯤꯒꯤ ꯇꯥꯡ ꯂꯧꯔꯦ꯫',
    'Amount you received':
        'ꯐꯪꯈꯤꯕ ꯁꯦꯜ',
    'Less interest already taxed':
        'ꯀꯛꯊꯣꯛꯂꯒ: ꯃꯃꯥꯡꯗ ꯇꯦꯛꯁ ꯊꯥꯈꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ',
    'Deduction or exemption you claimed':
        'ꯂꯧꯈꯤꯕ ꯗꯤꯗꯛꯁꯟ ꯅꯠꯇ꯭ꯔꯒ ꯑꯦꯛꯖꯦꯝꯁꯟ',
    'Safe date':
        'ꯑꯀꯥꯏꯕ ꯂꯩꯇꯕ ꯇꯥꯡ',
    'Safe after':
        'ꯑꯀꯥꯏꯕ ꯂꯩꯇꯦ, ꯃꯁꯤꯒꯤ ꯃꯇꯨꯡꯗ',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'ꯊꯧꯔꯥꯡ ꯑꯁꯤꯒꯤ ꯑꯀꯥꯏꯕ ꯂꯩꯇꯕ ꯇꯥꯡ ꯂꯩꯇꯦ: ꯃꯁꯤꯗꯒꯤ ꯐꯪꯕ ꯈꯨꯗꯤꯡꯃꯛ, ꯁꯔꯦꯟꯗꯔꯗ ꯅꯠꯇ꯭ꯔꯒ ꯄꯦꯟꯁꯟ ꯑꯣꯏꯅ, ꯐꯪꯈꯤꯕ ꯆꯍꯤ ꯑꯗꯨꯗꯃꯛ ꯇꯦꯛꯁ ꯊꯥꯏ꯫',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'ꯀꯔꯤꯁꯨ ꯑꯃꯨꯛ ꯍꯟꯅ ꯇꯦꯛꯁꯇ ꯂꯥꯛꯂꯣꯏ: ꯊꯃꯈꯤꯕ ꯁꯦꯂꯗ ꯅꯍꯥꯛꯅ ꯗꯤꯗꯛꯁꯟ ꯂꯧꯈꯤꯗꯦ꯫',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'ꯀꯔꯤꯁꯨ ꯑꯃꯨꯛ ꯍꯟꯅ ꯇꯦꯛꯁꯇ ꯂꯥꯛꯂꯣꯏ: ꯃꯃꯥꯡꯗ ꯇꯦꯛꯁ ꯊꯥꯈꯤꯕ ꯏꯟꯇꯔꯦꯁꯠ ꯑꯁꯤ ꯁꯦꯜ ꯑꯁꯤꯒ ꯃꯥꯟꯅꯕ ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ ꯂꯩ꯫',
    'Nothing is taxed back: you are past the safe date.':
        'ꯀꯔꯤꯁꯨ ꯑꯃꯨꯛ ꯍꯟꯅ ꯇꯦꯛꯁꯇ ꯂꯥꯛꯂꯣꯏ: ꯅꯍꯥꯛꯅ ꯑꯀꯥꯏꯕ ꯂꯩꯇꯕ ꯇꯥꯡ ꯂꯥꯟꯊꯣꯛꯂꯦ꯫',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'ꯏꯟꯇꯔꯦꯁꯠꯇ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯒꯤ ꯃꯑꯣꯡꯗꯃꯛ ꯇꯦꯛꯁ ꯊꯥꯏ; ꯃꯇꯝ ꯃꯃꯥꯡꯗ ꯂꯧꯊꯣꯛꯄꯗ ꯈꯛꯇ ꯃꯑꯣꯡ ꯑꯁꯤꯗ ꯇꯦꯛꯁ ꯊꯥꯏ꯫',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'ꯅꯍꯥꯛꯅ ꯁꯦꯛꯁꯟ 123 (ꯑꯔꯤꯕ 80C) ꯒꯤ ꯃꯈꯥꯗ ꯗꯤꯗꯛꯁꯟ ꯂꯧꯈꯤꯕ ꯃꯔꯨꯑꯣꯏꯕ ꯁꯦꯜ, ꯁ꯭ꯇꯥꯝꯞ ꯗ꯭ꯌꯨꯇꯤ ꯑꯃꯁꯨꯡ ꯔꯦꯖꯤꯁ꯭ꯠꯔꯦꯁꯟ ꯈꯛꯇ ꯍꯜꯂꯛꯀꯅꯤ꯫ ꯍꯣꯝ ꯂꯣꯅꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯍꯜꯂꯛꯂꯣꯏ꯫',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'ꯅꯤꯌꯝ ꯑꯁꯤ UTI ꯑꯃꯁꯨꯡ LIC Mutual Fund ꯒꯤ ꯊꯧꯔꯥꯡꯁꯤꯡꯒꯤꯗꯃꯛ ꯏꯕꯅꯤ꯫ ꯏꯟꯁꯨꯔꯦꯟꯁ ꯀꯝꯄꯦꯅꯤꯒꯤ ULIP ꯑꯁꯤ ꯑꯦꯛꯇꯇ ꯂꯥꯏꯐ ꯏꯟꯁꯨꯔꯦꯟꯁ ꯄꯣꯂꯤꯁꯤꯅꯤ: ꯅꯍꯥꯛꯀꯤ ꯊꯧꯔꯥꯡꯗ ꯀꯔꯝꯕ ꯅꯤꯌꯝ ꯆꯠꯂꯤꯕꯒꯦ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'ꯆꯍꯤ ꯑꯍꯨꯝ ꯑꯁꯤ ꯃꯦꯝꯕꯔ ꯅꯠꯇ꯭ꯔꯒ ꯗꯤꯕꯦꯟꯆꯔ ꯍꯣꯜꯗꯔꯁꯤꯡꯒꯤ ꯔꯦꯖꯤꯁ꯭ꯇꯔꯗ ꯅꯍꯥꯛꯀꯤ ꯃꯃꯤꯡ ꯏꯈꯤꯕ ꯅꯨꯃꯤꯠꯇꯒꯤ ꯊꯤꯏ꯫',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'ꯗꯤꯄꯣꯖꯤꯠ ꯇꯧꯔꯕ ꯃꯤ ꯁꯤꯔꯕꯗ ꯅꯣꯃꯤꯅꯤ ꯅꯠꯇ꯭ꯔꯒ ꯑꯥꯏꯅꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅꯕꯅ ꯐꯪꯂꯤꯕ ꯁꯦꯂꯗ ꯃꯑꯣꯡ ꯑꯁꯤꯗ ꯇꯦꯛꯁ ꯊꯥꯗꯦ, ꯃꯃꯥꯡꯗ ꯇꯦꯛꯁ ꯊꯥꯗꯕ ꯏꯟꯇꯔꯦꯁꯠ ꯅꯠꯇꯅ꯫',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'ꯁꯦꯛꯁꯟ 82 ꯅ ꯑꯦꯛꯖꯦꯝꯁꯟꯒꯤ ꯁꯦꯜ ꯑꯗꯨ ꯑꯅꯧꯕ ꯌꯨꯃꯒꯤ ꯃꯃꯜꯗꯒꯤ ꯀꯛꯊꯣꯛꯏ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯗꯨꯗ ꯅꯍꯥꯛꯀꯤ ꯒꯦꯟ ꯑꯗꯨ ꯃꯇꯧ ꯑꯗꯨꯃꯛ ꯍꯦꯅꯒꯠꯂꯀꯏ꯫ ꯃꯥꯡꯍꯟꯗꯨꯅ ꯌꯣꯟꯂꯕꯗ ꯃꯥꯡꯈꯤꯕ ꯑꯗꯨ ꯃꯇꯧ ꯑꯗꯨꯃꯛ ꯍꯟꯊꯔꯀꯏ꯫',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'ꯑꯦꯛꯠꯅ ꯃꯁꯤ ꯅꯍꯥꯛꯅ ꯌꯣꯟꯈꯤꯕ, ꯂꯦꯄꯍꯟꯈꯤꯕ ꯅꯠꯇ꯭ꯔꯒ ꯂꯧꯊꯣꯛꯈꯤꯕ ꯆꯍꯤꯒꯤ ꯏꯟꯀꯝ ꯑꯣꯏꯅ ꯂꯧꯏ꯫ ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ ꯃꯁꯤ ꯊꯥꯗꯣꯛꯀꯅꯤ ꯍꯥꯌꯅ ꯍꯥꯌꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯔꯦꯖꯤꯝ ꯑꯅꯤꯃꯛ ꯎꯠꯂꯤ꯫',
    'Added to your capital gains':
        'ꯅꯍꯥꯛꯀꯤ ꯀꯦꯄꯤꯇꯦꯜ ꯒꯦꯅꯗ ꯍꯥꯞꯆꯤꯟꯂꯦ',
    'Added back to your income':
        'ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯃꯗ ꯑꯃꯨꯛ ꯍꯟꯅ ꯍꯥꯞꯆꯤꯟꯂꯦ',
    'Without it':
        'ꯃꯁꯤ ꯌꯥꯎꯗꯅ',
    'With it':
        'ꯃꯁꯤ ꯌꯥꯎꯅ',
}

P = [
    (r"^(\d+) years of premiums$",
     'ꯆꯍꯤ $1 ꯒꯤ ꯄ꯭ꯔꯤꯃꯤꯌꯝ'),
    (r"^Safe from " + D + r"\.$",
     '$1 ꯗꯒꯤ ꯑꯀꯥꯏꯕ ꯂꯩꯇꯦ꯫'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     'ꯆꯍꯤ $1 ꯒꯤ ꯄ꯭ꯔꯤꯃꯤꯌꯝ ꯄꯤꯔꯕ ꯃꯇꯨꯡꯗ ꯑꯀꯥꯏꯕ ꯂꯩꯇꯦ꯫ ꯍꯧꯖꯤꯛ ꯐꯥꯑꯣꯕ ꯄꯤꯔꯕ ꯆꯍꯤ: $2꯫'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'ꯅꯍꯥꯛꯀꯤ ꯀꯦꯄꯤꯇꯦꯜ ꯒꯦꯅꯗ ꯍꯥꯞꯆꯤꯟꯂꯦ: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'ꯅꯍꯥꯛꯀꯤ ꯏꯟꯀꯃꯗ ꯑꯃꯨꯛ ꯍꯟꯅ ꯍꯥꯞꯆꯤꯟꯂꯦ: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'ꯇꯦꯛꯁ ꯆꯍꯤ $1꯫ ꯍꯦꯟꯕ ꯇꯦꯛꯁ: ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝꯗ $2, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ $3꯫'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'ꯅꯍꯥꯛꯅ ꯑꯅꯧꯕ ꯌꯨꯝ ꯑꯗꯨ ꯊꯥ $1 ꯅꯠꯇ꯭ꯔꯒ ꯍꯟꯊꯅ ꯊꯃꯈꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯒꯦꯟ ꯑꯁꯤ ꯃꯇꯝ ꯁꯥꯡꯗꯕꯅꯤ ꯑꯃꯁꯨꯡ ꯁ꯭ꯂꯦꯕ ꯔꯦꯇꯇ ꯇꯦꯛꯁ ꯊꯥꯏ꯫'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'ꯅꯍꯥꯛꯅ ꯑꯅꯧꯕ ꯌꯨꯝ ꯑꯗꯨ ꯊꯥ $1 ꯍꯦꯟꯅ ꯊꯃꯈꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯒꯦꯟ ꯑꯁꯤ ꯃꯇꯝ ꯁꯥꯡꯕꯅꯤ, $2 ꯗ ꯇꯦꯛꯁ꯫'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'ꯁꯦꯛꯁꯟ 86(7) ꯅ ꯑꯦꯛꯖꯦꯝꯁꯟꯒꯤ ꯁꯦꯂꯗ ꯑꯅꯧꯕ ꯌꯨꯝ ꯌꯣꯟꯈꯤꯕ ꯆꯍꯤꯒꯤ ꯃꯇꯝ ꯁꯥꯡꯕ ꯀꯦꯄꯤꯇꯦꯜ ꯒꯦꯟ ꯑꯣꯏꯅ $1 ꯗ ꯇꯦꯛꯁ ꯊꯥꯏ꯫'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'ꯇꯦꯛꯁ ꯑꯁꯤ $1 ꯒꯤ ꯔꯦꯇꯅ ꯊꯤꯔꯦ; ꯇꯦꯛꯁ ꯆꯍꯤ $2 ꯒꯤ ꯔꯦꯇꯁꯤꯡ ꯁꯥꯏꯠ ꯑꯁꯤꯗ ꯂꯩꯇꯦ꯫'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 ꯒꯤ ꯃꯃꯥꯡꯒꯤ ꯇꯦꯛꯁ ꯆꯍꯤꯁꯤꯡꯒꯤꯗꯃꯛ ꯅꯤꯌꯝ ꯑꯁꯤꯁꯤꯡ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯠ, $2 ꯗ ꯂꯩꯔꯝꯃꯤ꯫'),
    (r"^Safe date: " + D + r"$",
     'ꯑꯀꯥꯏꯕ ꯂꯩꯇꯕ ꯇꯥꯡ: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'ꯑꯀꯥꯏꯕ ꯂꯩꯇꯦ, ꯃꯁꯤꯒꯤ ꯃꯇꯨꯡꯗ: ꯆꯍꯤ $1 ꯒꯤ ꯄ꯭ꯔꯤꯃꯤꯌꯝ'),
]
