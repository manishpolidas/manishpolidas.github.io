"""Punjabi page pa/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name="ਲੌਕ-ਇਨ ਤੋੜਨ 'ਤੇ ਟੈਕਸ",
    title="ਜਲਦੀ ਵੇਚਿਆ ਜਾਂ ਬੰਦ ਕੀਤਾ? ਲੌਕ-ਇਨ ਤੋੜਨ 'ਤੇ ਟੈਕਸ (Schedule XV), ਪੰਜਾਬੀ ਵਿੱਚ" + " | " + C.SITE_NAME,
    desc='ਘਰ {H} ਸਾਲਾਂ ਵਿੱਚ ਵੇਚਿਆ, ਪਾਲਿਸੀ ਬੰਦ ਕੀਤੀ, SCSS ਜਾਂ ਡਾਕਘਰ ਜਮ੍ਹਾਂ ਜਲਦੀ ਤੋੜੀ? ਆਮਦਨ ਵਿੱਚ ਮੁੜ ਜੁੜਦੀ ਕਟੌਤੀ, ਵਾਧੂ ਟੈਕਸ ਅਤੇ ਸੁਰੱਖਿਅਤ ਤਾਰੀਖ ਵੇਖੋ।'.format(**_F),
    blurb='ਘਰ, ਪਾਲਿਸੀ ਜਾਂ ਜਮ੍ਹਾਂ ਜਲਦੀ ਤੋੜੀ? ਕਿੰਨਾ ਮੁੜ ਟੈਕਸ ਵਿੱਚ ਆਉਂਦਾ ਹੈ, ਵਾਧੂ ਟੈਕਸ ਅਤੇ ਸੁਰੱਖਿਅਤ ਤਾਰੀਖ ਵੇਖੋ।',
    h1='ਜਲਦੀ ਵੇਚਿਆ ਜਾਂ ਬੰਦ ਕੀਤਾ? ਕੀ ਮੁੜ ਟੈਕਸ ਵਿੱਚ ਆਉਂਦਾ ਹੈ',
    lede='ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਦੀਆਂ ਕੁਝ ਟੈਕਸ ਬੱਚਤਾਂ ਸ਼ਰਤਾਂ ਨਾਲ ਆਉਂਦੀਆਂ ਹਨ: ਘਰ ਬਹੁਤ ਜਲਦੀ ਵੇਚੋ, ਪਾਲਿਸੀ ਬੰਦ ਕਰੋ ਜਾਂ ਜਮ੍ਹਾਂ ਤੋੜੋ, ਤਾਂ ਲਈ ਕਟੌਤੀ ਆਮਦਨ ਬਣ ਕੇ ਮੁੜ ਆਉਂਦੀ ਹੈ। ਤੁਸੀਂ ਕੀ ਕੀਤਾ ਚੁਣੋ, ਤਾਰੀਖਾਂ ਅਤੇ ਰਕਮਾਂ ਭਰੋ, ਅਤੇ ਵੇਖੋ ਕਿੰਨਾ ਮੁੜ ਜੁੜਦਾ ਹੈ, ਹਰ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਵਾਧੂ ਟੈਕਸ, ਅਤੇ ਕਿਸ ਤਾਰੀਖ ਤੋਂ ਇਹ ਸੁਰੱਖਿਅਤ ਹੁੰਦਾ।',
    small='ਕਟੌਤੀ ਜਾਂ ਛੋਟ ਉਸ ਟੈਕਸ ਸਾਲ ਦੀ ਆਮਦਨ ਬਣ ਕੇ ਮੁੜਦੀ ਹੈ ਜਿਸ ਵਿੱਚ ਤੁਸੀਂ ਵੇਚਿਆ, ਬੰਦ ਕੀਤਾ ਜਾਂ ਪੈਸੇ ਕੱਢੇ (Schedule XV, ਪੈਰਾ 4 ਅਤੇ 5; ਧਾਰਾ 82 ਅਤੇ 86)। ਵਾਧੂ ਟੈਕਸ ਉਸ ਸਾਲ ਇਸ ਰਕਮ ਨਾਲ ਅਤੇ ਬਿਨਾਂ ਤੁਹਾਡੇ ਟੈਕਸ ਦਾ ਫ਼ਰਕ ਹੈ, ਰਿਬੇਟ, ਸਰਚਾਰਜ ਅਤੇ ਸੈੱਸ ਸਮੇਤ।' + " " + SHORT,
    secs=[
        ('ਹਿਸਾਬ ਕਿਵੇਂ ਹੁੰਦਾ ਹੈ', [
            "ਜੋ ਮੁੜਦਾ ਹੈ ਉਹ ਉਸ ਟੈਕਸ ਸਾਲ ਦੀ ਆਮਦਨ ਹੈ ਜਿਸ ਵਿੱਚ ਤੁਸੀਂ ਵੇਚਿਆ, ਬੰਦ ਕੀਤਾ ਜਾਂ ਪੈਸੇ ਕੱਢੇ (ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਦੀ Schedule XV, ਪੈਰਾ 4 ਅਤੇ 5)। ਕਬਜ਼ਾ ਮਿਲਣ ਵਾਲੇ ਟੈਕਸ ਸਾਲ ਦੇ ਅੰਤ ਤੋਂ {H} ਸਾਲ ਪੂਰੇ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਘਰ ਵੇਚੋ, ਤਾਂ ਉਸ 'ਤੇ ਲਈ ਧਾਰਾ 123 (ਪੁਰਾਣੀ 80C) ਦੀ ਹਰ ਕਟੌਤੀ ਮੁੜਦੀ ਹੈ।".format(**_F),
            "ਜੀਵਨ ਬੀਮਾ ਪਾਲਿਸੀ: ਸ਼ੁਰੂ ਤੋਂ {L} ਸਾਲਾਂ ਵਿੱਚ ਬੰਦ (ਇੱਕੋ ਪ੍ਰੀਮੀਅਮ) ਜਾਂ {L} ਸਾਲਾਂ ਦੇ ਪ੍ਰੀਮੀਅਮ ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ। UTI ਜਾਂ LIC Mutual Fund ਦਾ ULIP: {U} ਸਾਲਾਂ ਦੇ ਯੋਗਦਾਨ ਤੋਂ ਪਹਿਲਾਂ। ਮਨਜ਼ੂਰ eligible issue ਦੇ ਸ਼ੇਅਰ: {S} ਸਾਲਾਂ ਵਿੱਚ ਵੇਚੇ। SCSS ਜਾਂ ਪੰਜ ਸਾਲਾਂ ਦੀ ਡਾਕਘਰ ਜਮ੍ਹਾਂ: {D} ਸਾਲਾਂ ਤੋਂ ਪਹਿਲਾਂ ਕੱਢੇ ਪੈਸੇ 'ਤੇ ਟੈਕਸ, ਪਹਿਲਾਂ ਟੈਕਸ ਲੱਗ ਚੁੱਕਾ ਵਿਆਜ ਘਟਾ ਕੇ। ਬੀਮਾ ਕੰਪਨੀ ਦੀ ਪੈਨਸ਼ਨ ਯੋਜਨਾ (ਪੁਰਾਣੀ 80CCC): ਜੋ ਵੀ ਮਿਲੇ, ਸਭ 'ਤੇ ਟੈਕਸ।".format(**_F),
            'ਧਾਰਾ 82 ਜਾਂ 86 ਦੀ ਛੋਟ ਨਾਲ ਖਰੀਦਿਆ ਨਵਾਂ ਘਰ {G} ਸਾਲਾਂ ਵਿੱਚ ਵੇਚਿਆ: ਛੋਟ ਪੂੰਜੀ ਲਾਭ ਬਣ ਕੇ ਮੁੜਦੀ ਹੈ। ਵਾਧੂ ਟੈਕਸ ਹਰ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਇਸ ਰਕਮ ਨਾਲ ਅਤੇ ਬਿਨਾਂ ਤੁਹਾਡੇ ਟੈਕਸ ਦਾ ਫ਼ਰਕ ਹੈ।'.format(**_F),
        ]),
        ('ਧਿਆਨ ਰੱਖੋ', [
            'ਇਹ ਕਟੌਤੀਆਂ ਸਿਰਫ਼ ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਮਿਲਦੀਆਂ ਹਨ (ਧਾਰਾ 202(2))। ਜੇ ਤੁਸੀਂ ਕਦੇ ਕਟੌਤੀ ਨਹੀਂ ਲਈ, ਤਾਂ ਕੁਝ ਨਹੀਂ ਮੁੜਦਾ। ਐਕਟ ਇਹ ਨਹੀਂ ਕਹਿੰਦਾ ਕਿ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਇਹ ਰਕਮ ਛੁੱਟ ਜਾਂਦੀ ਹੈ, ਇਸ ਲਈ ਦੋਵੇਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿਖਾਈਆਂ ਗਈਆਂ ਹਨ।',
            'ਬੀਮਾ ਕੰਪਨੀ ਦਾ ULIP, Schedule XV ਵਿੱਚ ਜੀਵਨ ਬੀਮਾ ਪਾਲਿਸੀ ਹੈ, ਇਸ ਲਈ ਲਿਖਤ {L} ਸਾਲ ਵਾਲੇ ਨਿਯਮ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੀ ਹੈ; ਆਪਣੀ ਬੀਮਾ ਕੰਪਨੀ ਜਾਂ ਟੈਕਸ ਮਾਹਰ ਤੋਂ ਪੁੱਛ ਲਵੋ।'.format(**_F),
            "ਘਰ ਵੇਚਣ 'ਤੇ ਹੋਮ ਲੋਨ ਦਾ ਵਿਆਜ ਵਾਪਸ ਨਹੀਂ ਲਿਆ ਜਾਂਦਾ। 2026-27 ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਟੈਕਸ ਸਾਲਾਂ ਲਈ ਇਹੀ ਨਿਯਮ ਆਮਦਨ ਕਰ ਐਕਟ, 1961 ਵਿੱਚ ਸਨ।",
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'ਤੁਸੀਂ ਕੀ ਵੇਚਿਆ, ਬੰਦ ਕੀਤਾ ਜਾਂ ਕੱਢਿਆ',
    'What was it?':
        'ਉਹ ਕੀ ਸੀ?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'ਹੋਮ ਲੋਨ ਨਾਲ ਲਿਆ ਘਰ (ਮੂਲ ਰਕਮ ਜਾਂ ਸਟੈਂਪ ਡਿਊਟੀ ਦੀ ਕਟੌਤੀ ਲਈ)',
    'Life insurance policy, regular premiums':
        'ਜੀਵਨ ਬੀਮਾ ਪਾਲਿਸੀ, ਨਿਯਮਤ ਪ੍ਰੀਮੀਅਮ',
    'Life insurance policy, single premium':
        'ਜੀਵਨ ਬੀਮਾ ਪਾਲਿਸੀ, ਇੱਕੋ ਪ੍ਰੀਮੀਅਮ',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 ਯੋਜਨਾ) ਜਾਂ LIC Mutual Fund ਦਾ ULIP',
    'Shares or debentures of an approved eligible issue':
        'ਮਨਜ਼ੂਰ eligible issue ਦੇ ਸ਼ੇਅਰ ਜਾਂ ਡਿਬੈਂਚਰ',
    'Senior Citizens’ Savings Scheme deposit':
        'ਸੀਨੀਅਰ ਸਿਟੀਜ਼ਨ ਬੱਚਤ ਯੋਜਨਾ (SCSS) ਦੀ ਜਮ੍ਹਾਂ',
    'Five-year post office time deposit':
        'ਪੰਜ ਸਾਲਾਂ ਦੀ ਡਾਕਘਰ ਮਿਆਦੀ ਜਮ੍ਹਾਂ',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC ਜਾਂ ਹੋਰ ਬੀਮਾ ਕੰਪਨੀ ਦੀ ਪੈਨਸ਼ਨ ਯੋਜਨਾ (ਪੁਰਾਣੀ 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        "ਘਰ ਦੀ ਵਿਕਰੀ 'ਤੇ ਟੈਕਸ ਬਚਾਉਣ ਲਈ ਖਰੀਦਿਆ ਨਵਾਂ ਘਰ (ਧਾਰਾ 82)",
    'New house bought to save tax on another sale (section 86)':
        "ਕਿਸੇ ਹੋਰ ਵਿਕਰੀ 'ਤੇ ਟੈਕਸ ਬਚਾਉਣ ਲਈ ਖਰੀਦਿਆ ਨਵਾਂ ਘਰ (ਧਾਰਾ 86)",
    'Start date':
        'ਸ਼ੁਰੂ ਦੀ ਤਾਰੀਖ',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'ਘਰ: ਜਿਸ ਦਿਨ ਕਬਜ਼ਾ ਮਿਲਿਆ। ਪਾਲਿਸੀ, ਯੋਜਨਾ ਜਾਂ ਜਮ੍ਹਾਂ: ਜਿਸ ਦਿਨ ਸ਼ੁਰੂ ਹੋਈ। ਸ਼ੇਅਰ: ਜਿਸ ਦਿਨ ਰਜਿਸਟਰ ਵਿੱਚ ਤੁਹਾਡਾ ਨਾਮ ਚੜ੍ਹਿਆ। ਨਵਾਂ ਘਰ: ਜਿਸ ਦਿਨ ਖਰੀਦਿਆ ਜਾਂ ਬਣ ਕੇ ਪੂਰਾ ਹੋਇਆ।',
    'Date you sold, stopped or withdrew':
        'ਵੇਚਣ, ਬੰਦ ਕਰਨ ਜਾਂ ਕੱਢਣ ਦੀ ਤਾਰੀਖ',
    'Leave it blank to see what happens if you do it today.':
        'ਖਾਲੀ ਛੱਡੋ ਤਾਂ ਵਿਖੇਗਾ ਕਿ ਅੱਜ ਕਰੋ ਤਾਂ ਕੀ ਹੋਵੇਗਾ।',
    'Years of premiums paid':
        'ਕਿੰਨੇ ਸਾਲਾਂ ਦੇ ਪ੍ਰੀਮੀਅਮ ਭਰੇ',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'ਨਿਯਮਤ ਪ੍ਰੀਮੀਅਮ ਵਾਲੀ ਜੀਵਨ ਬੀਮਾ ਪਾਲਿਸੀ ਜਾਂ ULIP: ਤੁਸੀਂ ਕਿੰਨੇ ਸਾਲਾਂ ਦੇ ਪ੍ਰੀਮੀਅਮ ਭਰੇ ਹਨ',
    'The money':
        'ਰਕਮਾਂ',
    'Deduction or exemption you claimed on it':
        "ਇਸ 'ਤੇ ਲਈ ਕਟੌਤੀ ਜਾਂ ਛੋਟ",
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        "ਘਰ, ਪਾਲਿਸੀ, ULIP ਜਾਂ ਸ਼ੇਅਰ: ਸਾਲਾਂ ਦੌਰਾਨ ਧਾਰਾ 123 (ਪੁਰਾਣੀ 80C) ਹੇਠ ਲਈ ਕੁੱਲ ਕਟੌਤੀ। ਨਵਾਂ ਘਰ: ਉਹ ਪੂੰਜੀ ਲਾਭ ਜਿਸ 'ਤੇ ਟੈਕਸ ਨਹੀਂ ਭਰਿਆ।",
    'Amount you received or withdrew':
        'ਮਿਲੀ ਜਾਂ ਕੱਢੀ ਰਕਮ',
    'Deposit or pension plan: what you got, interest included':
        'ਜਮ੍ਹਾਂ ਜਾਂ ਪੈਨਸ਼ਨ ਯੋਜਨਾ: ਜੋ ਮਿਲਿਆ, ਵਿਆਜ ਸਮੇਤ',
    'Interest already taxed in earlier years':
        'ਪਿਛਲੇ ਸਾਲਾਂ ਵਿੱਚ ਟੈਕਸ ਲੱਗ ਚੁੱਕਾ ਵਿਆਜ',
    'Deposit: interest you showed in earlier returns':
        'ਜਮ੍ਹਾਂ: ਪਿਛਲੀਆਂ ਰਿਟਰਨਾਂ ਵਿੱਚ ਵਿਖਾਇਆ ਵਿਆਜ',
    'Did you claim the deduction on what you put in?':
        "ਕੀ ਤੁਸੀਂ ਜਮ੍ਹਾਂ ਕੀਤੀ ਰਕਮ 'ਤੇ ਕਟੌਤੀ ਲਈ ਸੀ?",
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'ਜਮ੍ਹਾਂ ਜਾਂ ਪੈਨਸ਼ਨ ਯੋਜਨਾ: ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਧਾਰਾ 123 (ਪੁਰਾਣੀ 80C ਜਾਂ 80CCC) ਦੀ ਕਟੌਤੀ',
    'Your other income that year':
        'ਉਸ ਸਾਲ ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ',
    'What is taxed back':
        'ਕੀ ਮੁੜ ਟੈਕਸ ਵਿੱਚ ਆਉਂਦਾ ਹੈ',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'ਤੁਸੀਂ ਕੀ ਵੇਚਿਆ, ਬੰਦ ਕੀਤਾ ਜਾਂ ਕੱਢਿਆ ਚੁਣੋ, ਅਤੇ ਉਸ ਦੀ ਸ਼ੁਰੂ ਦੀ ਤਾਰੀਖ ਭਰੋ।',
    'When each tax saver unlocks':
        'ਹਰ ਟੈਕਸ ਬੱਚਤ ਕਦੋਂ ਖੁੱਲ੍ਹਦੀ ਹੈ',
    'SCSS interest and tax':
        'SCSS ਦਾ ਵਿਆਜ ਅਤੇ ਟੈਕਸ',
    'The rules did not load. Reload the page.':
        'ਨਿਯਮ ਲੋਡ ਨਹੀਂ ਹੋਏ। ਪੰਨਾ ਮੁੜ ਖੋਲ੍ਹੋ।',
    'Enter the start date.':
        'ਸ਼ੁਰੂ ਦੀ ਤਾਰੀਖ ਭਰੋ।',
    'The date you sold, stopped or withdrew is before the start date.':
        'ਵੇਚਣ, ਬੰਦ ਕਰਨ ਜਾਂ ਕੱਢਣ ਦੀ ਤਾਰੀਖ ਸ਼ੁਰੂ ਦੀ ਤਾਰੀਖ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਹੈ।',
    'Enter the deduction or exemption you claimed on it.':
        "ਇਸ 'ਤੇ ਲਈ ਕਟੌਤੀ ਜਾਂ ਛੋਟ ਭਰੋ।",
    'Enter the amount you received or withdrew.':
        'ਮਿਲੀ ਜਾਂ ਕੱਢੀ ਰਕਮ ਭਰੋ।',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'ਵਿਕਰੀ ਜਾਂ ਕਢਵਾਈ ਦੀ ਤਾਰੀਖ ਨਹੀਂ ਭਰੀ, ਇਸ ਲਈ ਅੱਜ ਦੀ ਤਾਰੀਖ ਲਈ ਗਈ ਹੈ।',
    'Amount you received':
        'ਮਿਲੀ ਰਕਮ',
    'Less interest already taxed':
        'ਘਟਾਓ: ਪਹਿਲਾਂ ਟੈਕਸ ਲੱਗ ਚੁੱਕਾ ਵਿਆਜ',
    'Deduction or exemption you claimed':
        'ਲਈ ਕਟੌਤੀ ਜਾਂ ਛੋਟ',
    'Safe date':
        'ਸੁਰੱਖਿਅਤ ਤਾਰੀਖ',
    'Safe after':
        'ਸੁਰੱਖਿਅਤ, ਇਸ ਤੋਂ ਬਾਅਦ',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        "ਇਸ ਯੋਜਨਾ ਦੀ ਕੋਈ ਸੁਰੱਖਿਅਤ ਤਾਰੀਖ ਨਹੀਂ: ਇਸ ਤੋਂ ਜੋ ਵੀ ਮਿਲੇ, ਸਰੰਡਰ 'ਤੇ ਜਾਂ ਪੈਨਸ਼ਨ ਵਜੋਂ, ਉਸ 'ਤੇ ਮਿਲਣ ਵਾਲੇ ਸਾਲ ਹੀ ਟੈਕਸ ਲੱਗਦਾ ਹੈ।",
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        "ਕੁਝ ਮੁੜ ਟੈਕਸ ਵਿੱਚ ਨਹੀਂ ਆਉਂਦਾ: ਤੁਸੀਂ ਜਮ੍ਹਾਂ ਕੀਤੀ ਰਕਮ 'ਤੇ ਕੋਈ ਕਟੌਤੀ ਨਹੀਂ ਲਈ।",
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'ਕੁਝ ਮੁੜ ਟੈਕਸ ਵਿੱਚ ਨਹੀਂ ਆਉਂਦਾ: ਪਹਿਲਾਂ ਟੈਕਸ ਲੱਗ ਚੁੱਕਾ ਵਿਆਜ ਇਸ ਰਕਮ ਦੇ ਬਰਾਬਰ ਜਾਂ ਵੱਧ ਹੈ।',
    'Nothing is taxed back: you are past the safe date.':
        'ਕੁਝ ਮੁੜ ਟੈਕਸ ਵਿੱਚ ਨਹੀਂ ਆਉਂਦਾ: ਤੁਸੀਂ ਸੁਰੱਖਿਅਤ ਤਾਰੀਖ ਪਾਰ ਕਰ ਚੁੱਕੇ ਹੋ।',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        "ਵਿਆਜ 'ਤੇ ਹਰ ਸਾਲ ਵਾਂਗ ਟੈਕਸ ਲੱਗਦਾ ਹੈ; ਸਿਰਫ਼ ਮਿਆਦ ਤੋਂ ਪਹਿਲਾਂ ਕਢਵਾਈ 'ਤੇ ਇਸ ਤਰ੍ਹਾਂ ਟੈਕਸ ਲੱਗਦਾ ਹੈ।",
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        "ਸਿਰਫ਼ ਮੂਲ ਰਕਮ ਅਤੇ ਸਟੈਂਪ ਡਿਊਟੀ ਤੇ ਰਜਿਸਟ੍ਰੇਸ਼ਨ, ਜਿਨ੍ਹਾਂ 'ਤੇ ਤੁਸੀਂ ਧਾਰਾ 123 (ਪੁਰਾਣੀ 80C) ਹੇਠ ਕਟੌਤੀ ਲਈ, ਮੁੜਦੇ ਹਨ। ਹੋਮ ਲੋਨ ਦਾ ਵਿਆਜ ਨਹੀਂ ਮੁੜਦਾ।",
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        "ਇਹ ਨਿਯਮ UTI ਅਤੇ LIC Mutual Fund ਦੀਆਂ ਯੋਜਨਾਵਾਂ ਲਈ ਲਿਖਿਆ ਹੈ। ਬੀਮਾ ਕੰਪਨੀ ਦਾ ULIP ਐਕਟ ਵਿੱਚ ਜੀਵਨ ਬੀਮਾ ਪਾਲਿਸੀ ਹੈ: ਵੇਖ ਲਵੋ ਤੁਹਾਡੀ ਯੋਜਨਾ 'ਤੇ ਕਿਹੜਾ ਨਿਯਮ ਲੱਗਦਾ ਹੈ।",
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'ਤਿੰਨ ਸਾਲ ਉਸ ਦਿਨ ਤੋਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ ਜਿਸ ਦਿਨ ਮੈਂਬਰਾਂ ਜਾਂ ਡਿਬੈਂਚਰ-ਧਾਰਕਾਂ ਦੇ ਰਜਿਸਟਰ ਵਿੱਚ ਤੁਹਾਡਾ ਨਾਮ ਚੜ੍ਹਿਆ।',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        "ਜਮ੍ਹਾਂਕਰਤਾ ਦੀ ਮੌਤ 'ਤੇ ਨਾਮਜ਼ਦ ਜਾਂ ਕਾਨੂੰਨੀ ਵਾਰਸ ਨੂੰ ਮਿਲੀ ਰਕਮ 'ਤੇ ਇਸ ਤਰ੍ਹਾਂ ਟੈਕਸ ਨਹੀਂ ਲੱਗਦਾ, ਸਿਵਾਏ ਉਸ ਵਿਆਜ ਦੇ ਜਿਸ 'ਤੇ ਪਹਿਲਾਂ ਟੈਕਸ ਨਹੀਂ ਲੱਗਾ।",
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        "ਧਾਰਾ 82 ਛੋਟ ਦੀ ਰਕਮ ਨਵੇਂ ਘਰ ਦੀ ਲਾਗਤ ਵਿੱਚੋਂ ਘਟਾ ਦਿੰਦੀ ਹੈ, ਇਸ ਲਈ ਉਸ 'ਤੇ ਤੁਹਾਡਾ ਲਾਭ ਓਨਾ ਵਧ ਜਾਂਦਾ ਹੈ। ਘਾਟੇ ਵਿੱਚ ਵੇਚੋ ਤਾਂ ਘਾਟਾ ਓਨਾ ਘਟ ਜਾਂਦਾ ਹੈ।",
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'ਐਕਟ ਇਸ ਨੂੰ ਉਸ ਸਾਲ ਦੀ ਆਮਦਨ ਮੰਨਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਤੁਸੀਂ ਵੇਚਿਆ, ਬੰਦ ਕੀਤਾ ਜਾਂ ਕੱਢਿਆ। ਉਹ ਇਹ ਨਹੀਂ ਕਹਿੰਦਾ ਕਿ ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਇਹ ਛੁੱਟ ਜਾਂਦੀ ਹੈ, ਇਸ ਲਈ ਦੋਵੇਂ ਪ੍ਰਣਾਲੀਆਂ ਵਿਖਾਈਆਂ ਗਈਆਂ ਹਨ।',
    'Added to your capital gains':
        'ਤੁਹਾਡੇ ਪੂੰਜੀ ਲਾਭ ਵਿੱਚ ਜੁੜਿਆ',
    'Added back to your income':
        'ਤੁਹਾਡੀ ਆਮਦਨ ਵਿੱਚ ਮੁੜ ਜੁੜਿਆ',
    'Without it':
        'ਇਸ ਤੋਂ ਬਿਨਾਂ',
    'With it':
        'ਇਸ ਸਮੇਤ',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 ਸਾਲਾਂ ਦੇ ਪ੍ਰੀਮੀਅਮ'),
    (r"^Safe from " + D + r"\.$",
     '$1 ਤੋਂ ਸੁਰੱਖਿਅਤ।'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 ਸਾਲਾਂ ਦੇ ਪ੍ਰੀਮੀਅਮ ਭਰਨ ਤੋਂ ਬਾਅਦ ਸੁਰੱਖਿਅਤ। ਹੁਣ ਤੱਕ ਭਰੇ ਸਾਲ: $2।'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'ਤੁਹਾਡੇ ਪੂੰਜੀ ਲਾਭ ਵਿੱਚ ਜੁੜਿਆ: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'ਤੁਹਾਡੀ ਆਮਦਨ ਵਿੱਚ ਮੁੜ ਜੁੜਿਆ: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'ਟੈਕਸ ਸਾਲ $1। ਵਾਧੂ ਟੈਕਸ: ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਵਿੱਚ $2, ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ $3।'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     "ਤੁਸੀਂ ਨਵਾਂ ਘਰ $1 ਮਹੀਨੇ ਜਾਂ ਘੱਟ ਰੱਖਿਆ, ਇਸ ਲਈ ਲਾਭ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਹੈ ਅਤੇ ਸਲੈਬ ਦਰਾਂ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ।"),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     "ਤੁਸੀਂ ਨਵਾਂ ਘਰ $1 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਰੱਖਿਆ, ਇਸ ਲਈ ਲਾਭ ਲੰਮੇ ਸਮੇਂ ਦਾ ਹੈ, $2 'ਤੇ ਟੈਕਸ।"),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     "ਧਾਰਾ 86(7) ਛੋਟ ਦੀ ਰਕਮ 'ਤੇ ਨਵਾਂ ਘਰ ਵੇਚਣ ਵਾਲੇ ਸਾਲ ਦੇ ਲੰਮੇ ਸਮੇਂ ਦੇ ਪੂੰਜੀ ਲਾਭ ਵਜੋਂ $1 'ਤੇ ਟੈਕਸ ਲਾਉਂਦੀ ਹੈ।"),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     "ਟੈਕਸ ਦਾ ਹਿਸਾਬ $1 ਦੀਆਂ ਦਰਾਂ ਨਾਲ; ਟੈਕਸ ਸਾਲ $2 ਦੀਆਂ ਦਰਾਂ ਇਸ ਸਾਈਟ 'ਤੇ ਨਹੀਂ ਹਨ।"),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਟੈਕਸ ਸਾਲਾਂ ਲਈ ਇਹੀ ਨਿਯਮ ਆਮਦਨ ਕਰ ਐਕਟ, $2 ਵਿੱਚ ਸਨ।'),
    (r"^Safe date: " + D + r"$",
     'ਸੁਰੱਖਿਅਤ ਤਾਰੀਖ: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'ਸੁਰੱਖਿਅਤ, ਇਸ ਤੋਂ ਬਾਅਦ: $1 ਸਾਲਾਂ ਦੇ ਪ੍ਰੀਮੀਅਮ'),
]
