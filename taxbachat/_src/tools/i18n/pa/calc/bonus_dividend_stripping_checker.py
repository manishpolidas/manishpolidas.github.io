"""Punjabi page pa/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/bonus_dividend_stripping.py (the form and the page; the months of
section 175(8) and (9) in RULES, read here too), static/t/bonus-strip.js (the results). Generated for round 64 from
one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2
from tools.bonus_dividend_stripping import RULES

# The months, from the English page's data: bought 3 months before; sold 3 (securities) or 9 (units) after; bonus 9.
_F = dict(P=RULES["pre"], S=RULES["sec"], U=RULES["unit"], B=RULES["bonus"])

PAGE = dict(
    name='ਬੋਨਸ ਅਤੇ ਡਿਵੀਡੈਂਡ ਸਟ੍ਰਿਪਿੰਗ ਜਾਂਚ',
    title='ਬੋਨਸ ਅਤੇ ਡਿਵੀਡੈਂਡ ਸਟ੍ਰਿਪਿੰਗ: ਕੀ ਤੁਹਾਡਾ ਘਾਟਾ ਗਿਣਿਆ ਨਹੀਂ ਜਾਵੇਗਾ? (ਧਾਰਾ 175), ਪੰਜਾਬੀ ਵਿੱਚ' + " | " + C.SITE_NAME,
    desc='ਰਿਕਾਰਡ ਤਾਰੀਖ ਤੋਂ ਐਨ ਪਹਿਲਾਂ ਸ਼ੇਅਰ ਜਾਂ ਯੂਨਿਟ ਖਰੀਦ ਕੇ ਘਾਟੇ ਵਿੱਚ ਵੇਚੇ? ਵੇਖੋ ਕੀ ਧਾਰਾ 175 ਘਾਟਾ ਛੱਡ ਦਿੰਦੀ ਹੈ ਅਤੇ ਬੋਨਸ ਯੂਨਿਟ ਨੂੰ ਕਿੰਨੀ ਲਾਗਤ ਮਿਲਦੀ ਹੈ।',
    blurb='ਰਿਕਾਰਡ ਤਾਰੀਖ ਤੋਂ ਪਹਿਲਾਂ ਖਰੀਦਿਆ, ਘਾਟੇ ਵਿੱਚ ਵੇਚਿਆ? ਵੇਖੋ ਘਾਟਾ ਗਿਣਿਆ ਜਾਵੇਗਾ ਜਾਂ ਨਹੀਂ, ਅਤੇ ਬੋਨਸ ਯੂਨਿਟ ਦੀ ਲਾਗਤ।',
    h1='ਬੋਨਸ ਅਤੇ ਡਿਵੀਡੈਂਡ ਸਟ੍ਰਿਪਿੰਗ ਜਾਂਚ',
    lede='ਸਾਲ ਖਤਮ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਘਾਟਾ ਬੁੱਕ ਕਰ ਰਹੇ ਹੋ? ਰਿਕਾਰਡ ਤਾਰੀਖ ਤੋਂ ਐਨ ਪਹਿਲਾਂ ਖਰੀਦੇ ਅਤੇ ਉਸ ਤੋਂ ਛੇਤੀ ਬਾਅਦ ਵੇਚੇ ਸ਼ੇਅਰ ਜਾਂ ਯੂਨਿਟ ਦਾ ਘਾਟਾ ਛੱਡਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਤਾਰੀਖਾਂ ਅਤੇ ਰਕਮਾਂ ਭਰੋ ਅਤੇ ਵੇਖੋ ਕਿ ਧਾਰਾ 175 ਲਾਗੂ ਹੁੰਦੀ ਹੈ ਜਾਂ ਨਹੀਂ, ਘਾਟੇ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਛੱਡਿਆ ਜਾਂਦਾ ਹੈ, ਕਿੰਨਾ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਬੋਨਸ ਸ਼ੇਅਰ ਜਾਂ ਯੂਨਿਟ ਨੂੰ ਕਿੰਨੀ ਲਾਗਤ ਮਿਲਦੀ ਹੈ।',
    small='ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 175(8) ਤੋਂ (10) ਅਨੁਸਾਰ, ਟੈਕਸ ਸਾਲ 2026-27 ਜਾਂ ਬਾਅਦ ਦੀ ਵਿਕਰੀ ਲਈ। ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ ਤੁਹਾਡੇ ਲਈ ਟੈਕਸ-ਮੁਕਤ ਸੀ ਜਾਂ ਨਹੀਂ, ਇਹ ਤੁਹਾਡਾ ਜਵਾਬ ਹੈ; ਇਹ ਪੰਨਾ ਇਸ ਦੀ ਜਾਂਚ ਨਹੀਂ ਕਰਦਾ।' + " " + SHORT,
    secs=[
        ('ਹਿਸਾਬ ਕਿਵੇਂ ਹੁੰਦਾ ਹੈ', [
            'ਖਰੀਦ ਦੀ ਮਿਆਦ: ਰਿਕਾਰਡ ਤਾਰੀਖ ਤੋਂ {P} ਮਹੀਨੇ ਪਹਿਲਾਂ ਤੋਂ ਰਿਕਾਰਡ ਤਾਰੀਖ ਤੱਕ। ਵਿਕਰੀ ਦੀ ਮਿਆਦ: ਰਿਕਾਰਡ ਤਾਰੀਖ ਤੋਂ, ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ ਵਿੱਚ ਸ਼ੇਅਰ ਅਤੇ ਹੋਰ ਸਕਿਓਰਿਟੀਆਂ ਲਈ {S} ਮਹੀਨੇ, ਯੂਨਿਟਾਂ ਲਈ {U} ਮਹੀਨੇ, ਅਤੇ ਬੋਨਸ ਵਿੱਚ {B} ਮਹੀਨੇ ਤੱਕ। ਕਿਸੇ ਵੀ ਮਿਆਦ ਤੋਂ ਬਾਹਰ ਨਿਯਮ ਲਾਗੂ ਨਹੀਂ ਹੁੰਦਾ ਅਤੇ ਤੁਹਾਡਾ ਘਾਟਾ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ।'.format(**_F),
            'ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ: ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 175(8) ਘਾਟਾ ਤਾਂ ਹੀ ਛੱਡਦੀ ਹੈ ਜੇ ਉਹ ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ ਤੁਹਾਡੇ ਲਈ ਟੈਕਸ-ਮੁਕਤ ਸੀ, ਅਤੇ ਸਿਰਫ਼ ਉਸ ਰਕਮ ਤੱਕ। ਬਾਕੀ ਘਾਟਾ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ।',
            "ਬੋਨਸ: ਜੇ ਵਿਕਰੀ ਵਾਲੇ ਦਿਨ ਤੁਹਾਡੇ ਕੋਲ ਕੁਝ ਬੋਨਸ ਸ਼ੇਅਰ ਜਾਂ ਯੂਨਿਟ ਬਚੇ ਹਨ, ਤਾਂ ਧਾਰਾ 175(9) ਪੂਰਾ ਘਾਟਾ ਛੱਡ ਦਿੰਦੀ ਹੈ। ਧਾਰਾ 175(10) ਇਸ ਘਾਟੇ ਨੂੰ ਉਨ੍ਹਾਂ ਬੋਨਸ ਸ਼ੇਅਰਾਂ ਜਾਂ ਯੂਨਿਟਾਂ ਦੀ ਲਾਗਤ ਬਣਾ ਦਿੰਦੀ ਹੈ, ਇਸ ਲਈ ਉਨ੍ਹਾਂ ਨੂੰ ਵੇਚਣ 'ਤੇ ਇਹ ਵਾਪਸ ਮਿਲਦਾ ਹੈ।",
        ]),
        ('ਇਹ ਵੇਖ ਲਓ', [
            "ਰਿਕਾਰਡ ਤਾਰੀਖ 'ਤੇ ਜਾਂ ਕਿਸੇ ਮਿਆਦ ਦੇ ਆਖਰੀ ਦਿਨ ਦੀ ਖਰੀਦ ਜਾਂ ਵਿਕਰੀ ਇੱਥੇ ਮਿਆਦ ਦੇ ਅੰਦਰ ਗਿਣੀ ਗਈ ਹੈ; ਐਕਟ ਇਹ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਦਿਨ ਕਿਵੇਂ ਗਿਣੇ ਜਾਣ, ਇਸ ਲਈ ਇੱਕ ਦਿਨ ਦਾ ਫ਼ਰਕ ਸ਼ੱਕ ਦੂਰ ਕਰਦਾ ਹੈ। ਲਾਗਤ ਸਾਰੇ ਬੋਨਸ ਸ਼ੇਅਰਾਂ ਜਾਂ ਯੂਨਿਟਾਂ 'ਤੇ ਬਰਾਬਰ ਵੰਡੀ ਗਈ ਹੈ।",
            "ਡਿਵੀਡੈਂਡ ਅਤੇ ਮਿਊਚੁਅਲ ਫੰਡ ਦੀ ਆਮਦਨ 'ਤੇ ਆਮ ਤੌਰ 'ਤੇ ਤੁਹਾਡੇ ਹੱਥ ਵਿੱਚ ਟੈਕਸ ਲੱਗਦਾ ਹੈ; ਤਦ ਧਾਰਾ 175(8) ਲਾਗੂ ਨਹੀਂ ਹੁੰਦੀ। 1 ਅਪ੍ਰੈਲ 2026 ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਵਿਕਰੀ ਲਈ ਆਮਦਨ ਕਰ ਐਕਟ, 1961 ਦੀ ਧਾਰਾ 94(7) ਅਤੇ (8) ਵਿੱਚ ਇਹੋ ਜਿਹੇ ਨਿਯਮ ਸਨ।",
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'ਤੁਸੀਂ ਕੀ ਖਰੀਦਿਆ ਅਤੇ ਵੇਚਿਆ',
    'What came on the record date?':
        "ਰਿਕਾਰਡ ਤਾਰੀਖ 'ਤੇ ਕੀ ਮਿਲਿਆ?",
    'A dividend or income':
        'ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ',
    'Bonus shares or units':
        'ਬੋਨਸ ਸ਼ੇਅਰ ਜਾਂ ਯੂਨਿਟ',
    'What did you buy?':
        'ਤੁਸੀਂ ਕੀ ਖਰੀਦਿਆ?',
    'Shares or other securities':
        'ਸ਼ੇਅਰ ਜਾਂ ਹੋਰ ਸਕਿਓਰਿਟੀਆਂ',
    'Units':
        'ਯੂਨਿਟ',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'ਯੂਨਿਟ: ਮਿਊਚੁਅਲ ਫੰਡ, REIT ਜਾਂ InvIT, ਜਾਂ AIF ਦੇ',
    'Date you bought':
        'ਖਰੀਦਣ ਦੀ ਤਾਰੀਖ',
    'Record date':
        'ਰਿਕਾਰਡ ਤਾਰੀਖ',
    'The date the company or fund fixed for the dividend, income or bonus':
        'ਉਹ ਤਾਰੀਖ ਜੋ ਕੰਪਨੀ ਜਾਂ ਫੰਡ ਨੇ ਡਿਵੀਡੈਂਡ, ਆਮਦਨ ਜਾਂ ਬੋਨਸ ਲਈ ਤੈਅ ਕੀਤੀ',
    'Date you sold':
        'ਵੇਚਣ ਦੀ ਤਾਰੀਖ',
    'Leave it blank to see what happens if you sell today.':
        'ਖਾਲੀ ਛੱਡੋ ਤਾਂ ਵਿਖੇਗਾ ਕਿ ਅੱਜ ਵੇਚੋ ਤਾਂ ਕੀ ਹੋਵੇਗਾ।',
    'The amounts':
        'ਰਕਮਾਂ',
    'Loss on the sale':
        "ਵਿਕਰੀ 'ਤੇ ਘਾਟਾ",
    'What you paid for the shares or units you sold, minus what you got for them':
        'ਵੇਚੇ ਸ਼ੇਅਰਾਂ ਜਾਂ ਯੂਨਿਟਾਂ ਲਈ ਤੁਸੀਂ ਜੋ ਦਿੱਤਾ, ਉਸ ਵਿੱਚੋਂ ਵਿਕਰੀ ਵਿੱਚ ਮਿਲੀ ਰਕਮ ਘਟਾ ਕੇ',
    'Dividend or income received on them':
        "ਉਨ੍ਹਾਂ 'ਤੇ ਮਿਲਿਆ ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ",
    'Dividend: what was paid on the shares or units you sold':
        "ਡਿਵੀਡੈਂਡ: ਵੇਚੇ ਸ਼ੇਅਰਾਂ ਜਾਂ ਯੂਨਿਟਾਂ 'ਤੇ ਜੋ ਦਿੱਤਾ ਗਿਆ",
    'Was that dividend or income exempt from tax for you?':
        'ਕੀ ਉਹ ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ ਤੁਹਾਡੇ ਲਈ ਟੈਕਸ-ਮੁਕਤ ਸੀ?',
    'No, it is taxed':
        "ਨਹੀਂ, ਉਸ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ",
    'Yes, it is exempt':
        'ਹਾਂ, ਟੈਕਸ-ਮੁਕਤ ਹੈ',
    'Dividends and mutual fund income are usually added to your income and taxed':
        "ਡਿਵੀਡੈਂਡ ਅਤੇ ਮਿਊਚੁਅਲ ਫੰਡ ਦੀ ਆਮਦਨ ਆਮ ਤੌਰ 'ਤੇ ਤੁਹਾਡੀ ਆਮਦਨ ਵਿੱਚ ਜੁੜਦੀ ਹੈ ਅਤੇ ਉਸ 'ਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ",
    'Bonus shares or units you still hold on the sale day':
        'ਵਿਕਰੀ ਵਾਲੇ ਦਿਨ ਤੁਹਾਡੇ ਕੋਲ ਬਚੇ ਬੋਨਸ ਸ਼ੇਅਰ ਜਾਂ ਯੂਨਿਟ',
    'Bonus: how many of the free ones you kept':
        'ਬੋਨਸ: ਮੁਫ਼ਤ ਮਿਲੇ ਵਿੱਚੋਂ ਕਿੰਨੇ ਤੁਸੀਂ ਰੱਖੇ',
    'Enter the date you bought, the record date and the date you sold.':
        'ਖਰੀਦਣ ਦੀ ਤਾਰੀਖ, ਰਿਕਾਰਡ ਤਾਰੀਖ ਅਤੇ ਵੇਚਣ ਦੀ ਤਾਰੀਖ ਭਰੋ।',
    'Is the loss ignored?':
        'ਕੀ ਘਾਟਾ ਛੱਡਿਆ ਜਾਂਦਾ ਹੈ?',
    'Plan your tax-loss harvesting':
        'ਟੈਕਸ-ਲੌਸ ਹਾਰਵੈਸਟਿੰਗ ਦੀ ਯੋਜਨਾ ਬਣਾਓ',
    'Tax on your dividends':
        "ਤੁਹਾਡੇ ਡਿਵੀਡੈਂਡ 'ਤੇ ਟੈਕਸ",
    'The rules did not load. Reload the page.':
        'ਨਿਯਮ ਲੋਡ ਨਹੀਂ ਹੋਏ। ਪੰਨਾ ਦੁਬਾਰਾ ਖੋਲ੍ਹੋ।',
    'The sale date is before the date you bought.':
        'ਵੇਚਣ ਦੀ ਤਾਰੀਖ ਖਰੀਦਣ ਦੀ ਤਾਰੀਖ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਹੈ।',
    'The amount can’t be below zero.':
        'ਰਕਮ ਸਿਫ਼ਰ ਤੋਂ ਘੱਟ ਨਹੀਂ ਹੋ ਸਕਦੀ।',
    'Enter your loss on the sale.':
        "ਵਿਕਰੀ 'ਤੇ ਆਪਣਾ ਘਾਟਾ ਭਰੋ।",
    'No sale date entered, so today’s date is used.':
        'ਵੇਚਣ ਦੀ ਤਾਰੀਖ ਨਹੀਂ ਭਰੀ, ਇਸ ਲਈ ਅੱਜ ਦੀ ਤਾਰੀਖ ਲਈ ਗਈ ਹੈ।',
    'You bought after the record date, so this record date does not touch the sale.':
        "ਤੁਸੀਂ ਰਿਕਾਰਡ ਤਾਰੀਖ ਤੋਂ ਬਾਅਦ ਖਰੀਦਿਆ, ਇਸ ਲਈ ਇਹ ਰਿਕਾਰਡ ਤਾਰੀਖ ਇਸ ਵਿਕਰੀ 'ਤੇ ਅਸਰ ਨਹੀਂ ਪਾਉਂਦੀ।",
    'You sold before the record date.':
        'ਤੁਸੀਂ ਰਿਕਾਰਡ ਤਾਰੀਖ ਤੋਂ ਪਹਿਲਾਂ ਵੇਚਿਆ।',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        "ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ 'ਤੇ ਤੁਹਾਡੇ ਹੱਥ ਵਿੱਚ ਟੈਕਸ ਲੱਗਦਾ ਹੈ, ਇਸ ਲਈ ਧਾਰਾ 175(8) ਲਾਗੂ ਨਹੀਂ ਹੁੰਦੀ।",
    'No dividend or income was received on these, so nothing is ignored.':
        "ਇਨ੍ਹਾਂ 'ਤੇ ਕੋਈ ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ ਨਹੀਂ ਮਿਲੀ, ਇਸ ਲਈ ਕੁਝ ਵੀ ਨਹੀਂ ਛੱਡਿਆ ਜਾਂਦਾ।",
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'ਤੁਹਾਡੇ ਕੋਲ ਹੁਣ ਕੋਈ ਬੋਨਸ ਸ਼ੇਅਰ ਜਾਂ ਯੂਨਿਟ ਨਹੀਂ ਬਚਿਆ, ਇਸ ਲਈ ਧਾਰਾ 175(9) ਲਾਗੂ ਨਹੀਂ ਹੁੰਦੀ।',
    'Exempt dividend or income':
        'ਟੈਕਸ-ਮੁਕਤ ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ',
    'Dividend or income (taxed)':
        'ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ (ਟੈਕਸਯੋਗ)',
    'Loss ignored':
        'ਛੱਡਿਆ ਗਿਆ ਘਾਟਾ',
    'Loss you can still set off':
        'ਘਾਟਾ ਜੋ ਤੁਸੀਂ ਹਾਲੇ ਵੀ ਸੈੱਟ ਆਫ਼ (set off) ਕਰ ਸਕਦੇ ਹੋ',
    'Cost of the bonus shares or units you hold':
        'ਤੁਹਾਡੇ ਕੋਲ ਪਏ ਬੋਨਸ ਸ਼ੇਅਰਾਂ ਜਾਂ ਯੂਨਿਟਾਂ ਦੀ ਲਾਗਤ',
    'Cost per bonus share or unit':
        'ਹਰ ਬੋਨਸ ਸ਼ੇਅਰ ਜਾਂ ਯੂਨਿਟ ਦੀ ਲਾਗਤ',
    'Buying window':
        'ਖਰੀਦ ਦੀ ਮਿਆਦ',
    'Selling window':
        'ਵਿਕਰੀ ਦੀ ਮਿਆਦ',
    'Safe to sell from':
        'ਇਸ ਤਾਰੀਖ ਤੋਂ ਵੇਚਣਾ ਸੁਰੱਖਿਅਤ',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'ਧਾਰਾ 175(9) ਲਾਗੂ ਹੁੰਦੀ ਹੈ: ਪੂਰਾ ਘਾਟਾ ਛੱਡਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਤੁਹਾਡੇ ਬੋਨਸ ਸ਼ੇਅਰਾਂ ਜਾਂ ਯੂਨਿਟਾਂ ਦੀ ਲਾਗਤ ਬਣ ਜਾਂਦਾ ਹੈ।',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'ਧਾਰਾ 175(8) ਲਾਗੂ ਹੁੰਦੀ ਹੈ: ਟੈਕਸ-ਮੁਕਤ ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ ਦੀ ਰਕਮ ਤੱਕ ਘਾਟਾ ਛੱਡਿਆ ਜਾਂਦਾ ਹੈ।',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'ਘਾਟੇ ਦਾ ਸਿਰਫ਼ ਟੈਕਸ-ਮੁਕਤ ਡਿਵੀਡੈਂਡ ਜਾਂ ਆਮਦਨ ਤੱਕ ਦਾ ਹਿੱਸਾ ਛੱਡਿਆ ਜਾਂਦਾ ਹੈ; ਬਾਕੀ ਪੂੰਜੀ ਘਾਟੇ ਵਜੋਂ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ।',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'ਜਦੋਂ ਤੁਸੀਂ ਬੋਨਸ ਸ਼ੇਅਰ ਜਾਂ ਯੂਨਿਟ ਵੇਚੋਗੇ, ਇਹ ਲਾਗਤ ਵਿਕਰੀ ਕੀਮਤ ਵਿੱਚੋਂ ਘਟੇਗੀ, ਇਸ ਲਈ ਛੱਡਿਆ ਘਾਟਾ ਤਦ ਵਾਪਸ ਮਿਲਦਾ ਹੈ।',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        "ਐਕਟ ਇਹ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਲਾਗਤ ਬੋਨਸ ਸ਼ੇਅਰਾਂ ਜਾਂ ਯੂਨਿਟਾਂ 'ਤੇ ਕਿਵੇਂ ਵੰਡੀ ਜਾਵੇ; ਇੱਥੇ ਬਰਾਬਰ ਵੰਡੀ ਗਈ ਹੈ।",
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        "ਰਿਕਾਰਡ ਤਾਰੀਖ 'ਤੇ, ਜਾਂ ਕਿਸੇ ਮਿਆਦ ਦੇ ਆਖਰੀ ਦਿਨ ਦੀ ਖਰੀਦ ਜਾਂ ਵਿਕਰੀ ਇੱਥੇ ਮਿਆਦ ਦੇ ਅੰਦਰ ਗਿਣੀ ਗਈ ਹੈ; ਐਕਟ ਇਹ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਦਿਨ ਕਿਵੇਂ ਗਿਣੇ ਜਾਣ।",
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 ਨੂੰ ਖਰੀਦਿਆ, ਖਰੀਦ ਦੀ ਮਿਆਦ ਤੋਂ ਪਹਿਲਾਂ, ਜੋ $2 ਨੂੰ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ।'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 ਨੂੰ ਵੇਚਿਆ, ਵਿਕਰੀ ਦੀ ਮਿਆਦ ਤੋਂ ਬਾਅਦ, ਜੋ $2 ਨੂੰ ਖਤਮ ਹੁੰਦੀ ਹੈ।'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'ਤੁਹਾਡਾ ਘਾਟਾ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'ਛੱਡਿਆ ਗਿਆ ਘਾਟਾ: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'ਟੈਕਸ ਸਾਲ $1 ਵਿੱਚ ਇਹ ਘਾਟਾ ਬੁੱਕ ਕਰਨ ਦਾ ਫ਼ਾਇਦਾ ਨਹੀਂ: ਇਹ ਛੱਡਿਆ ਜਾਂਦਾ ਹੈ। $2 ਤੋਂ ਵਿਕਰੀ ਨਿਯਮ ਤੋਂ ਬਾਹਰ ਹੈ, ਟੈਕਸ ਸਾਲ $3 ਵਿੱਚ।'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 ਤੋਂ ਵਿਕਰੀ ਨਿਯਮ ਤੋਂ ਬਾਹਰ ਹੈ ਅਤੇ ਫਿਰ ਵੀ ਟੈਕਸ ਸਾਲ $2 ਵਿੱਚ ਹੀ ਆਉਂਦੀ ਹੈ।'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਵਿਕਰੀ ਲਈ ਆਮਦਨ ਕਰ ਐਕਟ, $2 ਦੀ ਧਾਰਾ 94(7) ਅਤੇ (8) ਵਿੱਚ ਇਹੋ ਜਿਹੇ ਨਿਯਮ ਸਨ।'),
    (r"^" + D + r" to " + D + r"$",
     '$1 ਤੋਂ $2 ਤੱਕ'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'ਖਰੀਦ ਦੀ ਮਿਆਦ: $1 ਤੋਂ $2 ਤੱਕ'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'ਵਿਕਰੀ ਦੀ ਮਿਆਦ: $1 ਤੋਂ $2 ਤੱਕ'),
    (r"^Safe to sell from: " + D + r"$",
     'ਇਸ ਤਾਰੀਖ ਤੋਂ ਵੇਚਣਾ ਸੁਰੱਖਿਅਤ: $1'),
]
