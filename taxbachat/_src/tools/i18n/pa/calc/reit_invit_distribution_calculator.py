"""Punjabi page pa/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reit_invit.py (the form and the page; the TDS rate of section 393(1), Table Sl. 4(ii),
in RULES, read here too), static/t/reit-invit.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.reit_invit import RULES

# The TDS rate, from the English page's data (section 393(1), Table Sl. 4(ii) of the Income-tax Act, 2025).
_F = dict(T=RULES["tds"])

PAGE = dict(
    name='REIT ਅਤੇ InvIT ਪੇਆਊਟ ਉੱਤੇ ਟੈਕਸ',
    title='REIT ਅਤੇ InvIT ਪੇਆਊਟ ਟੈਕਸ ਕੈਲਕੁਲੇਟਰ: ਟੈਕਸਯੋਗ, ਛੋਟ ਵਾਲਾ ਹਿੱਸਾ ਅਤੇ ਨਵੀਂ ਲਾਗਤ, ਪੰਜਾਬੀ ਵਿੱਚ' + " | " + C.SITE_NAME,
    desc='REIT ਜਾਂ InvIT ਦੇ ਪੇਆਊਟ ਨੂੰ ਵਿਆਜ, ਲਾਭਅੰਸ਼, ਕਿਰਾਏ ਅਤੇ ਵਾਪਸੀ ਵਿੱਚ ਵੰਡੋ: ਕਿਸ ਉੱਤੇ ਟੈਕਸ ਹੈ, ਕੀ ਛੋਟ ਵਾਲਾ ਹੈ, TDS ਅਤੇ ਹਰ ਯੂਨਿਟ ਦੀ ਨਵੀਂ ਲਾਗਤ ਦੇਖੋ।',
    blurb='REIT ਜਾਂ InvIT ਦਾ ਪੇਆਊਟ ਵੰਡੋ: ਟੈਕਸਯੋਗ ਹਿੱਸਾ, ਛੋਟ ਵਾਲਾ ਹਿੱਸਾ, TDS ਅਤੇ ਹਰ ਯੂਨਿਟ ਦੀ ਨਵੀਂ ਲਾਗਤ।',
    h1='REIT ਅਤੇ InvIT ਪੇਆਊਟ: ਕਿਸ ਉੱਤੇ ਟੈਕਸ ਹੈ ਅਤੇ ਕਿਸ ਉੱਤੇ ਨਹੀਂ',
    lede='REIT ਜਾਂ InvIT ਤੁਹਾਨੂੰ ਹਿੱਸਿਆਂ ਵਿੱਚ ਪੈਸਾ ਦਿੰਦਾ ਹੈ: ਵਿਆਜ, ਲਾਭਅੰਸ਼, ਕਿਰਾਇਆ ਅਤੇ ਕਰਜ਼ੇ ਦੀ ਵਾਪਸੀ। ਹਰ ਹਿੱਸਾ ਉਹੀ ਸੁਭਾਅ ਰੱਖਦਾ ਹੈ ਜੋ ਟਰੱਸਟ ਵਿੱਚ ਸੀ, ਇਸ ਲਈ ਕੁਝ ਉੱਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ ਅਤੇ ਕੁਝ ਉੱਤੇ ਨਹੀਂ। ਟਰੱਸਟ ਦੀ ਸਟੇਟਮੈਂਟ ਤੋਂ ਹਿੱਸੇ ਭਰੋ ਅਤੇ ਟੈਕਸਯੋਗ ਅਤੇ ਛੋਟ ਵਾਲੀ ਰਕਮ, TDS, ਵਾਧੂ ਟੈਕਸ ਅਤੇ ਹਰ ਯੂਨਿਟ ਦੀ ਨਵੀਂ ਲਾਗਤ ਦੇਖੋ।',
    small='ਹਰ ਹਿੱਸਾ ਉਹੀ ਸੁਭਾਅ ਰੱਖਦਾ ਹੈ ਜੋ ਟਰੱਸਟ ਵਿੱਚ ਸੀ (ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 223(1))। ਟੈਕਸਯੋਗ ਹਿੱਸੇ ਹੋਰ ਸਰੋਤਾਂ ਤੋਂ ਆਮਦਨ ਹਨ, ਤੁਹਾਡੀ ਸਲੈਬ ਦਰ ਉੱਤੇ; ਵਾਧੂ ਟੈਕਸ ਇਨ੍ਹਾਂ ਸਮੇਤ ਅਤੇ ਬਿਨਾਂ ਸਾਲ ਦੇ ਟੈਕਸ ਦਾ ਫ਼ਰਕ ਹੈ, ਸੈੱਸ ਸਮੇਤ। ਨਿਵਾਸੀ ਲਈ, 2026-27 ਦੀਆਂ ਦਰਾਂ ਉੱਤੇ।' + " " + SHORT,
    secs=[
        ('ਹਿਸਾਬ ਕਿਵੇਂ ਹੁੰਦਾ ਹੈ', [
            'ਪੇਆਊਟ ਦਾ ਹਰ ਹਿੱਸਾ ਉਹੀ ਸੁਭਾਅ ਰੱਖਦਾ ਹੈ ਜੋ ਟਰੱਸਟ ਵਿੱਚ ਸੀ (ਆਮਦਨ ਕਰ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 223(1))। ਟਰੱਸਟ ਨੂੰ ਆਪਣੀਆਂ ਪ੍ਰੋਜੈਕਟ ਕੰਪਨੀਆਂ ਤੋਂ ਮਿਲਿਆ ਵਿਆਜ, REIT ਨੂੰ ਸਿੱਧੀ ਆਪਣੀ ਜਾਇਦਾਦ ਤੋਂ ਮਿਲਿਆ ਕਿਰਾਇਆ, ਅਤੇ ਧਾਰਾ 200 ਦੀ ਘੱਟ ਦਰ ਚੁਣਨ ਵਾਲੀ ਕੰਪਨੀ ਦਾ ਲਾਭਅੰਸ਼ ਤੁਹਾਡੀ ਸਲੈਬ ਦਰ ਉੱਤੇ ਟੈਕਸਯੋਗ ਹਨ। ਬਾਕੀ ਛੋਟ ਵਾਲਾ ਹੈ (Schedule V, Sl. 5)।',
            'ਕਰਜ਼ੇ ਜਾਂ ਪੂੰਜੀ ਦੀ ਵਾਪਸੀ ਸ਼ੁਰੂ ਵਿੱਚ ਆਮਦਨ ਨਹੀਂ: ਉਹ ਹਰ ਯੂਨਿਟ ਦੀ ਤੁਹਾਡੀ ਲਾਗਤ ਵਿੱਚੋਂ ਘਟਦੀ ਹੈ (ਧਾਰਾ 72(4))। ਜਦੋਂ ਯੂਨਿਟ ਜਾਰੀ ਹੋਣ ਤੋਂ ਹੁਣ ਤੱਕ ਦੀ ਵਾਪਸੀ ਉਸ ਦੇ ਇਸ਼ੂ ਭਾਅ ਤੋਂ ਅੱਗੇ ਲੰਘ ਜਾਂਦੀ ਹੈ, ਉੱਪਰ ਦਾ ਹਿੱਸਾ ਟੈਕਸਯੋਗ ਹੈ: ਧਾਰਾ 92(2)(k) ਦੀ ਨਿਰਧਾਰਿਤ ਰਕਮ A − B − C।',
            'ਟਰੱਸਟ ਨਿਵਾਸੀ ਦੇ ਵਿਆਜ, ਕਿਰਾਏ ਅਤੇ ਟੈਕਸਯੋਗ ਲਾਭਅੰਸ਼ ਉੱਤੇ {T}% TDS ਕੱਟਦਾ ਹੈ (ਧਾਰਾ 393(1), Table Sl. 4(ii))। ਵਾਧੂ ਟੈਕਸ ਟੈਕਸਯੋਗ ਹਿੱਸਿਆਂ ਸਮੇਤ ਅਤੇ ਬਿਨਾਂ ਸਾਲ ਦੇ ਤੁਹਾਡੇ ਟੈਕਸ ਦਾ ਫ਼ਰਕ ਹੈ।'.format(**_F),
        ]),
        ('ਧਿਆਨ ਰੱਖੋ', [
            'ਟਰੱਸਟ ਦੀ ਸਟੇਟਮੈਂਟ (Form 77) ਜਾਂ ਆਪਣੇ AIS ਦੀ ਵੰਡ ਵਰਤੋ; ਇਹ ਪੰਨਾ ਸਿਰਫ਼ ਉਸ ਉੱਤੇ ਨਿਯਮ ਲਾਗੂ ਕਰਦਾ ਹੈ। ਜੇ ਜਾਰੀ ਹੋਣ ਤੋਂ ਹੁਣ ਤੱਕ ਹਰ ਯੂਨਿਟ ਉੱਤੇ ਵਾਪਸੀ ਨਹੀਂ ਪਤਾ, ਤਾਂ ਟਰੱਸਟ ਤੋਂ ਪੁੱਛੋ।',
            'ਜੇ ਜਿਸ ਵਾਪਸੀ ਉੱਤੇ ਟੈਕਸ ਨਹੀਂ ਲੱਗਾ ਉਹ ਤੁਹਾਡੀ ਲਾਗਤ ਤੋਂ ਵੱਧ ਹੈ, ਤਾਂ ਇਹ ਪੰਨਾ ਸਿਫ਼ਰ ਦਿਖਾਉਂਦਾ ਹੈ; ਬਾਕੀ ਦਾ ਕੀ ਹੁੰਦਾ ਹੈ ਇੱਥੇ ਤੈਅ ਨਹੀਂ। ਇਹ ਪੰਨਾ ਨਿਵਾਸੀਆਂ ਲਈ ਹੈ; ਗ਼ੈਰ-ਨਿਵਾਸੀ ਉੱਤੇ ਹੋਰ ਦਰਾਂ ਲੱਗਦੀਆਂ ਹਨ।',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'ਇਸ ਸਾਲ ਦੇ ਪੇਆਊਟ, ਤੁਹਾਡੀਆਂ ਸਾਰੀਆਂ ਯੂਨਿਟਾਂ ਉੱਤੇ',
    'Interest':
        'ਵਿਆਜ',
    'From the trust’s statement (Form 77) or your AIS':
        'ਟਰੱਸਟ ਦੀ ਸਟੇਟਮੈਂਟ (Form 77) ਜਾਂ ਤੁਹਾਡੇ AIS ਤੋਂ',
    'Dividend':
        'ਲਾਭਅੰਸ਼ (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'ਕੀ ਲਾਭਅੰਸ਼ ਦੇਣ ਵਾਲੀ ਕੰਪਨੀ ਨੇ ਧਾਰਾ 200 ਦੀ ਘੱਟ ਟੈਕਸ ਦਰ ਚੁਣੀ ਹੈ?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'ਲਾਭਅੰਸ਼ ਟੈਕਸਯੋਗ ਹੈ ਜਾਂ ਛੋਟ ਵਾਲਾ, ਇਹ ਟਰੱਸਟ ਦੀ ਸਟੇਟਮੈਂਟ ਵਿੱਚ ਲਿਖਿਆ ਹੁੰਦਾ ਹੈ',
    'Rent':
        'ਕਿਰਾਇਆ',
    'REIT only: rent from property the trust owns directly':
        'ਸਿਰਫ਼ REIT: ਟਰੱਸਟ ਦੀ ਸਿੱਧੀ ਆਪਣੀ ਜਾਇਦਾਦ ਦਾ ਕਿਰਾਇਆ',
    'Other income, exempt':
        'ਹੋਰ ਆਮਦਨ, ਛੋਟ ਵਾਲੀ',
    'Income the trust has already paid tax on':
        'ਉਹ ਆਮਦਨ ਜਿਸ ਉੱਤੇ ਟਰੱਸਟ ਪਹਿਲਾਂ ਹੀ ਟੈਕਸ ਭਰ ਚੁੱਕਾ ਹੈ',
    'Repayment of debt or capital':
        'ਕਰਜ਼ੇ ਜਾਂ ਪੂੰਜੀ ਦੀ ਵਾਪਸੀ',
    'Also called return of capital or capital reduction':
        'ਇਸ ਨੂੰ ਪੂੰਜੀ ਦੀ ਵਾਪਸੀ (return of capital) ਜਾਂ ਪੂੰਜੀ ਵਿੱਚ ਕਟੌਤੀ ਵੀ ਕਹਿੰਦੇ ਹਨ',
    'Your units':
        'ਤੁਹਾਡੀਆਂ ਯੂਨਿਟਾਂ',
    'Number of units':
        'ਯੂਨਿਟਾਂ ਦੀ ਗਿਣਤੀ',
    'Issue price per unit':
        'ਹਰ ਯੂਨਿਟ ਦਾ ਇਸ਼ੂ ਭਾਅ',
    'The price at which the trust first issued the unit (in the offer document)':
        'ਉਹ ਭਾਅ ਜਿਸ ਉੱਤੇ ਟਰੱਸਟ ਨੇ ਯੂਨਿਟ ਪਹਿਲੀ ਵਾਰ ਜਾਰੀ ਕੀਤੀ (ਆਫ਼ਰ ਦਸਤਾਵੇਜ਼ ਵਿੱਚ)',
    'Repaid per unit in earlier years':
        'ਪਿਛਲੇ ਸਾਲਾਂ ਵਿੱਚ ਹਰ ਯੂਨਿਟ ਉੱਤੇ ਵਾਪਸੀ',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'ਯੂਨਿਟ ਜਾਰੀ ਹੋਣ ਤੋਂ ਹੁਣ ਤੱਕ ਹਰ ਯੂਨਿਟ ਉੱਤੇ ਕਰਜ਼ੇ ਜਾਂ ਪੂੰਜੀ ਦੀ ਵਾਪਸੀ, ਤੁਹਾਨੂੰ ਜਾਂ ਪਹਿਲੇ ਧਾਰਕਾਂ ਨੂੰ',
    'Taxed per unit in earlier years':
        'ਪਿਛਲੇ ਸਾਲਾਂ ਵਿੱਚ ਹਰ ਯੂਨਿਟ ਉੱਤੇ ਟੈਕਸ ਲੱਗੀ ਰਕਮ',
    'Specified sum on each unit already taxed in an earlier year':
        'ਹਰ ਯੂਨਿਟ ਦੀ ਨਿਰਧਾਰਿਤ ਰਕਮ (specified sum) ਜਿਸ ਉੱਤੇ ਪਿਛਲੇ ਸਾਲ ਟੈਕਸ ਲੱਗ ਚੁੱਕਾ',
    'Your cost per unit now':
        'ਹੁਣ ਹਰ ਯੂਨਿਟ ਦੀ ਤੁਹਾਡੀ ਲਾਗਤ',
    'What you paid, less repayments already taken off it':
        'ਜੋ ਤੁਸੀਂ ਦਿੱਤਾ, ਪਹਿਲਾਂ ਘਟ ਚੁੱਕੀ ਵਾਪਸੀ ਘਟਾ ਕੇ',
    'Your other income':
        'ਤੁਹਾਡੀ ਹੋਰ ਆਮਦਨ',
    'Other income for the year, after deductions':
        'ਸਾਲ ਦੀ ਹੋਰ ਆਮਦਨ, ਕਟੌਤੀਆਂ ਤੋਂ ਬਾਅਦ',
    'Salary after the standard deduction, interest and the rest':
        'ਸਟੈਂਡਰਡ ਡਿਡਕਸ਼ਨ ਤੋਂ ਬਾਅਦ ਤਨਖ਼ਾਹ, ਵਿਆਜ ਅਤੇ ਬਾਕੀ',
    'Your payout, part by part':
        'ਤੁਹਾਡਾ ਪੇਆਊਟ, ਹਿੱਸਾ-ਦਰ-ਹਿੱਸਾ',
    'Enter the parts of your payout from the trust’s statement.':
        'ਟਰੱਸਟ ਦੀ ਸਟੇਟਮੈਂਟ ਤੋਂ ਆਪਣੇ ਪੇਆਊਟ ਦੇ ਹਿੱਸੇ ਭਰੋ।',
    'Tax on dividends from companies':
        'ਕੰਪਨੀਆਂ ਦੇ ਲਾਭਅੰਸ਼ ਉੱਤੇ ਟੈਕਸ',
    'Short-term or long-term gain when you sell':
        'ਵੇਚਣ ਉੱਤੇ ਮੁਨਾਫ਼ਾ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਜਾਂ ਲੰਮੇ ਸਮੇਂ ਦਾ',
    'The rules did not load. Reload the page.':
        'ਨਿਯਮ ਲੋਡ ਨਹੀਂ ਹੋਏ। ਪੰਨਾ ਮੁੜ ਖੋਲ੍ਹੋ।',
    'The amount can’t be below zero.':
        'ਰਕਮ ਸਿਫ਼ਰ ਤੋਂ ਘੱਟ ਨਹੀਂ ਹੋ ਸਕਦੀ।',
    'Enter the number of units you hold.':
        'ਤੁਹਾਡੇ ਕੋਲ ਕਿੰਨੀਆਂ ਯੂਨਿਟਾਂ ਹਨ, ਭਰੋ।',
    'Enter the issue price per unit.':
        'ਹਰ ਯੂਨਿਟ ਦਾ ਇਸ਼ੂ ਭਾਅ ਭਰੋ।',
    'Dividend, taxable':
        'ਲਾਭਅੰਸ਼, ਟੈਕਸਯੋਗ',
    'Dividend, exempt':
        'ਲਾਭਅੰਸ਼, ਛੋਟ ਵਾਲਾ',
    'Repayment taxed as specified sum':
        'ਨਿਰਧਾਰਿਤ ਰਕਮ (specified sum) ਵਜੋਂ ਟੈਕਸਯੋਗ ਵਾਪਸੀ',
    'Repayment that cuts your cost':
        'ਵਾਪਸੀ ਜੋ ਤੁਹਾਡੀ ਲਾਗਤ ਘਟਾਉਂਦੀ ਹੈ',
    'Taxable in your hands':
        'ਤੁਹਾਡੇ ਹੱਥ ਵਿੱਚ ਟੈਕਸਯੋਗ',
    'Exempt':
        'ਛੋਟ ਵਾਲਾ',
    'TDS by the trust':
        'ਟਰੱਸਟ ਦਾ ਕੱਟਿਆ TDS',
    'Extra tax, new regime':
        'ਵਾਧੂ ਟੈਕਸ, ਨਵੀਂ ਪ੍ਰਣਾਲੀ',
    'Extra tax, old regime':
        'ਵਾਧੂ ਟੈਕਸ, ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ',
    'Repaid per unit, earlier years and this year (A)':
        'ਹਰ ਯੂਨਿਟ ਉੱਤੇ ਵਾਪਸੀ, ਪਿਛਲੇ ਸਾਲ ਅਤੇ ਇਹ ਸਾਲ (A)',
    'Issue price per unit (B)':
        'ਹਰ ਯੂਨਿਟ ਦਾ ਇਸ਼ੂ ਭਾਅ (B)',
    'Taxed per unit in earlier years (C)':
        'ਪਿਛਲੇ ਸਾਲਾਂ ਵਿੱਚ ਹਰ ਯੂਨਿਟ ਉੱਤੇ ਟੈਕਸ ਲੱਗੀ ਰਕਮ (C)',
    'Specified sum per unit (A − B − C)':
        'ਹਰ ਯੂਨਿਟ ਦੀ ਨਿਰਧਾਰਿਤ ਰਕਮ (A − B − C)',
    'Cost per unit, before':
        'ਹਰ ਯੂਨਿਟ ਦੀ ਲਾਗਤ, ਪਹਿਲਾਂ',
    'Cost per unit, after':
        'ਹਰ ਯੂਨਿਟ ਦੀ ਲਾਗਤ, ਬਾਅਦ ਵਿੱਚ',
    'Tax for the year':
        'ਸਾਲ ਦਾ ਟੈਕਸ',
    'Without the payout':
        'ਪੇਆਊਟ ਤੋਂ ਬਿਨਾਂ',
    'With the payout':
        'ਪੇਆਊਟ ਸਮੇਤ',
    'Extra tax':
        'ਵਾਧੂ ਟੈਕਸ',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'ਜਿਸ ਵਾਪਸੀ ਉੱਤੇ ਟੈਕਸ ਨਹੀਂ ਲੱਗਾ ਉਹ ਤੁਹਾਡੀ ਲਾਗਤ ਤੋਂ ਵੱਧ ਹੈ, ਇਸ ਲਈ ਨਵੀਂ ਲਾਗਤ ਸਿਫ਼ਰ ਦਿਖਾਈ ਗਈ ਹੈ। ਬਾਕੀ ਦਾ ਕੀ ਹੁੰਦਾ ਹੈ, ਇਹ ਇਸ ਸਾਈਟ ਉੱਤੇ ਤੈਅ ਨਹੀਂ ਹੈ।',
    'Enter your cost per unit to see the new cost.':
        'ਨਵੀਂ ਲਾਗਤ ਦੇਖਣ ਲਈ ਹਰ ਯੂਨਿਟ ਦੀ ਆਪਣੀ ਲਾਗਤ ਭਰੋ।',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'ਲਾਭਅੰਸ਼ ਛੋਟ ਵਾਲਾ ਹੈ ਕਿਉਂਕਿ ਕੰਪਨੀ ਨੇ ਧਾਰਾ 200 ਨਹੀਂ ਚੁਣੀ। ਇਸ ਉੱਤੇ TDS ਨਹੀਂ ਕੱਟਦਾ।',
    'The dividend is taxed because the company chose section 200.':
        'ਲਾਭਅੰਸ਼ ਉੱਤੇ ਟੈਕਸ ਲੱਗਦਾ ਹੈ ਕਿਉਂਕਿ ਕੰਪਨੀ ਨੇ ਧਾਰਾ 200 ਚੁਣੀ ਹੈ।',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'ਹਰ ਯੂਨਿਟ ਉੱਤੇ ਵਾਪਸੀ ਅਜੇ ਉਸ ਦੇ ਇਸ਼ੂ ਭਾਅ ਦੇ ਅੰਦਰ ਹੈ, ਇਸ ਲਈ ਇਸ ਸਾਲ ਦੀ ਵਾਪਸੀ ਉੱਤੇ ਟੈਕਸ ਨਹੀਂ। ਉਹ ਤੁਹਾਡੀ ਲਾਗਤ ਵਿੱਚੋਂ ਘਟਦੀ ਹੈ।',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'ਹਰ ਯੂਨਿਟ ਉੱਤੇ ਵਾਪਸੀ ਉਸ ਦੇ ਇਸ਼ੂ ਭਾਅ ਤੋਂ ਅੱਗੇ ਲੰਘ ਗਈ ਹੈ। ਉਸ ਤੋਂ ਉੱਪਰ ਦਾ ਹਿੱਸਾ ਹੋਰ ਸਰੋਤਾਂ ਤੋਂ ਆਮਦਨ ਵਜੋਂ ਟੈਕਸਯੋਗ ਹੈ (ਧਾਰਾ 92(2)(k)); ਐਕਟ ਦੀ TDS ਸਾਰਣੀ ਵਿੱਚ ਇਸ ਦੀ ਕੋਈ ਕਤਾਰ ਨਹੀਂ।',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'ਤੁਹਾਡੇ ਹੱਥ ਵਿੱਚ ਟੈਕਸਯੋਗ: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'ਛੋਟ ਵਾਲਾ: $1। ਤੁਹਾਡੀ ਲਾਗਤ ਘਟਦੀ ਹੈ: $2।'),
    (r"^Exempt: " + A + r"\.$",
     'ਛੋਟ ਵਾਲਾ: $1।'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'ਵਿਆਜ, ਕਿਰਾਏ ਅਤੇ ਟੈਕਸਯੋਗ ਲਾਭਅੰਸ਼ ਉੱਤੇ $1 TDS (ਧਾਰਾ 393(1), Table Sl. 4(ii)), ਨਿਵਾਸੀ ਲਈ। ਇਸ ਨੂੰ ਆਪਣੀ ਰਿਟਰਨ ਵਿੱਚ ਕਲੇਮ ਕਰੋ।'),
]
