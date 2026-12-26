"""pa page pa/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' ਲੱਖ')

PAGE = dict(
    name='ਸ਼ੇਅਰਾਂ ਅਤੇ ਮਿਊਚੁਅਲ ਫ਼ੰਡਾਂ ’ਤੇ NRI ਦਾ ਟੈਕਸ',
    title='ਭਾਰਤੀ ਸ਼ੇਅਰਾਂ ਅਤੇ ਮਿਊਚੁਅਲ ਫ਼ੰਡਾਂ ’ਤੇ NRI ਦਾ ਟੈਕਸ: ਟੈਕਸ, TDS ਅਤੇ ਰਿਫੰਡ' + " | " + C.SITE_NAME,
    desc='NRI ਵਜੋਂ ਭਾਰਤੀ ਸ਼ੇਅਰ ਜਾਂ ਮਿਊਚੁਅਲ ਫ਼ੰਡ ਵੇਚੇ? ਗ਼ੈਰ-ਨਿਵਾਸੀ ਵਜੋਂ ਟੈਕਸ, ਮੂਲ ਛੋਟ ਜਾਂ ਰਿਬੇਟ ਕਿਉਂ ਨਹੀਂ, ਅਤੇ TDS ਦਾ ਰਿਫੰਡ ਜਾਂ ਬਾਕੀ ਟੈਕਸ ਵੇਖੋ।',
    blurb='ਭਾਰਤੀ ਸ਼ੇਅਰਾਂ ਅਤੇ ਮਿਊਚੁਅਲ ਫ਼ੰਡਾਂ ਦੇ ਲਾਭ ’ਤੇ ਗ਼ੈਰ-ਨਿਵਾਸੀ ਦਾ ਟੈਕਸ, ਲਾਭ ’ਤੇ ਮੂਲ ਛੋਟ ਸੀਮਾ ਅਤੇ ਰਿਬੇਟ ਤੋਂ ਬਿਨਾਂ, TDS ਨਾਲ ਮਿਲਾ ਕੇ: ਤੁਹਾਡਾ ਰਿਫੰਡ ਜਾਂ ਬਾਕੀ ਟੈਕਸ।',
    h1='ਭਾਰਤੀ ਸ਼ੇਅਰਾਂ ਅਤੇ ਮਿਊਚੁਅਲ ਫ਼ੰਡਾਂ ’ਤੇ NRI ਦਾ ਟੈਕਸ: ਟੈਕਸ, TDS ਅਤੇ ਰਿਫੰਡ',
    lede='ਜੇ ਸਾਰਾ ਸਾਲ ਤੁਸੀਂ ਗ਼ੈਰ-ਨਿਵਾਸੀ (non-resident) ਰਹੇ ਅਤੇ ਭਾਰਤੀ ਸ਼ੇਅਰ ਜਾਂ ਮਿਊਚੁਅਲ ਫ਼ੰਡ ਦੀਆਂ ਯੂਨਿਟਾਂ ਵੇਚੀਆਂ, ਤਾਂ ਕਿਸਮ ਮੁਤਾਬਕ ਆਪਣੇ ਲਾਭ, ਹੋਰ ਭਾਰਤੀ ਆਮਦਨ ਅਤੇ TDS ਭਰੋ। ਤੁਹਾਨੂੰ ਗ਼ੈਰ-ਨਿਵਾਸੀ ਵਜੋਂ ਟੈਕਸ, ਉਨੀ ਹੀ ਆਮਦਨ ਵਾਲੇ ਨਿਵਾਸੀ ਦਾ ਟੈਕਸ, ਅਤੇ ਰਿਫੰਡ ਮਿਲੇਗਾ ਜਾਂ ਟੈਕਸ ਬਾਕੀ ਹੈ, ਇਹ ਦਿਸੇਗਾ।',
    small=('ਟੈਕਸ ਸਾਲ {ty}, ਸਾਰਾ ਸਾਲ ਗ਼ੈਰ-ਨਿਵਾਸੀ ਰਿਹਾ ਵਿਅਕਤੀ, ਲਾਭ ਪਹਿਲਾਂ ਹੀ ਰੁਪਏ ਵਿੱਚ ਕੱਢੇ ਹੋਏ, ਅਤੇ ਟੈਕਸ ਸੰਧੀ (treaty) ਦੀ ਕੋਈ ਰਾਹਤ ਨਹੀਂ। ਸਰਚਾਰਜ (surcharge) ਅਤੇ 4% ਸੈੱਸ (cess) ਸ਼ਾਮਲ ਹਨ। ਨਿਵਾਸੀ ਵਾਲਾ ਅੰਕੜਾ 60 ਸਾਲ ਤੋਂ ਘੱਟ ਉਮਰ ਦੇ ਨਿਵਾਸੀ ਦਾ ਹੈ।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('ਗ਼ੈਰ-ਨਿਵਾਸੀ ਦਾ ਟੈਕਸ ਕਿਵੇਂ ਨਿਕਲਦਾ ਹੈ', [
            ('ਦਰਾਂ ਨਿਵਾਸੀ ਵਾਲੀਆਂ ਹੀ: ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ ਅਤੇ ਇਕੁਇਟੀ ਫ਼ੰਡਾਂ ਦਾ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਲਾਭ {st} (ਧਾਰਾ 196); ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ ਵਿੱਚ ਸਾਲ ਦੇ {ex} ਤੋਂ ਉੱਪਰਲੇ ਹਿੱਸੇ ’ਤੇ {lt} (ਧਾਰਾ 198); ਹੋਰ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ {lt} (ਧਾਰਾ 197); ਬਾਕੀ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੇ ਲਾਭ ਸਲੈਬ ਦੀ ਦਰ ਨਾਲ।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ਲਾਭ ’ਤੇ ਮੂਲ ਛੋਟ ਨਹੀਂ: ਧਾਰਾ 196(2), 197(2) ਅਤੇ 198(3) ਨਾ ਵਰਤੀ ਮੂਲ ਛੋਟ ਸੀਮਾ ਨਾਲ ਇਹ ਲਾਭ ਘਟਾਉਣ ਦੀ ਸਹੂਲਤ ਸਿਰਫ਼ “ਨਿਵਾਸੀ ਵਿਅਕਤੀ ਜਾਂ ਹਿੰਦੂ ਅਣਵੰਡਿਆ ਪਰਿਵਾਰ” ਨੂੰ ਦਿੰਦੀਆਂ ਹਨ।',
            'ਰਿਬੇਟ ਨਹੀਂ: ਧਾਰਾ 156 “ਭਾਰਤ ਵਿੱਚ ਨਿਵਾਸੀ ਵਿਅਕਤੀ” ਲਈ ਹੈ, ਇਸ ਲਈ ਗ਼ੈਰ-ਨਿਵਾਸੀ ਨੂੰ ਕਿਸੇ ਵੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਇਹ ਨਹੀਂ ਮਿਲਦੀ।',
            'ਵੱਡੀ ਆਮਦਨ ’ਤੇ ਸਰਚਾਰਜ (surcharge), ਇਨ੍ਹਾਂ ਲਾਭਾਂ ’ਤੇ ਕਦੇ 15% ਤੋਂ ਵੱਧ ਨਹੀਂ, ਫਿਰ 4% ਸਿਹਤ ਅਤੇ ਸਿੱਖਿਆ ਸੈੱਸ (cess)।',
            'TDS ਟੈਕਸ ਵਿੱਚੋਂ ਘਟਦਾ ਹੈ। ਜੇ ਤੁਹਾਡੇ ਟੈਕਸ ਨਾਲੋਂ ਵੱਧ TDS ਕੱਟਿਆ ਗਿਆ, ਤਾਂ ਵਾਧੂ ਰਕਮ ਸਿਰਫ਼ ਰਿਟਰਨ (ITR-2) ਭਰਨ ’ਤੇ ਵਾਪਸ ਮਿਲਦੀ ਹੈ।',
        ]),
        ('ਗ਼ੈਰ-ਨਿਵਾਸੀ ’ਤੇ TDS', [
            ('ਵਿੱਤ ਐਕਟ, 2026, ਪਹਿਲੀ ਅਨੁਸੂਚੀ, ਭਾਗ II: ਧਾਰਾ 196 ਦੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੇ ਲਾਭ ’ਤੇ {st}, ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ ’ਤੇ {lt} (ਧਾਰਾ 198 ਵਾਲੇ ’ਤੇ ਸਿਰਫ਼ {ex} ਤੋਂ ਉੱਪਰ), NRO ਵਿਆਜ ਵਰਗੀ ਹੋਰ ਆਮਦਨ ’ਤੇ {top}, ਨਾਲ ਸਰਚਾਰਜ ਅਤੇ ਸੈੱਸ।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ਹਰ ਭੁਗਤਾਨ ਕਰਨ ਵਾਲਾ ਸਿਰਫ਼ ਆਪਣੇ ਭੁਗਤਾਨਾਂ ’ਤੇ TDS ਕੱਢਦਾ ਹੈ, ਇਸ ਲਈ Form 168 (ਪੁਰਾਣਾ Form 26AS) ਦਾ ਜੋੜ ਤੁਹਾਡੇ ਸਾਲ ਭਰ ਦੇ ਟੈਕਸ ਤੋਂ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ।',
        ]),
        ('ਇਹ ਪੰਨਾ ਕੀ ਨਹੀਂ ਕਰਦਾ', [
            'ਇਹ ਹਰ ਲਾਭ ਵੱਖਰਾ ਨਹੀਂ ਕੱਢਦਾ: ਸ਼ੇਅਰ ਜਾਂ ਮਿਊਚੁਅਲ ਫ਼ੰਡ ਕੈਲਕੁਲੇਟਰ, ਜਾਂ ਆਪਣੇ ਬ੍ਰੋਕਰ ਦੀ ਸਟੇਟਮੈਂਟ ਵਰਤੋ, ਅਤੇ ਇੱਥੇ ਕੁੱਲ ਰਕਮਾਂ ਭਰੋ।',
            'ਇਹ ਲਾਭ ਨੂੰ ਵਿਦੇਸ਼ੀ ਮੁਦਰਾ ਵਿੱਚ ਨਹੀਂ ਬਦਲਦਾ। ਗ਼ੈਰ-ਨਿਵਾਸੀ ਲਈ ਭਾਰਤੀ ਕੰਪਨੀ ਦੇ ਸ਼ੇਅਰਾਂ ’ਤੇ ਲਾਭ, ਸੂਚੀਬੱਧ ਇਕੁਇਟੀ ਸ਼ੇਅਰਾਂ ਨੂੰ ਛੱਡ ਕੇ, ਉਸੇ ਵਿਦੇਸ਼ੀ ਮੁਦਰਾ ਵਿੱਚ ਨਿਕਲਦਾ ਹੈ ਜਿਸ ਨਾਲ ਸ਼ੇਅਰ ਖ਼ਰੀਦੇ ਸਨ (ਧਾਰਾ 72(6))। ਇਸ ਲਈ ਇੱਕ ਕੈਲਕੁਲੇਟਰ ਆਉਣ ਵਾਲਾ ਹੈ।',
            'ਇਹ ਕੋਈ ਟੈਕਸ ਸੰਧੀ (treaty) ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ; ਤੁਹਾਡੇ ਦੇਸ਼ ਨਾਲ ਸੰਧੀ ਕੁਝ ਲਾਭਾਂ ’ਤੇ ਟੈਕਸ ਘਟਾ ਸਕਦੀ ਹੈ।',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'ਇਸ ਸਾਲ ਲਈ ਤੁਹਾਡੀ ਟੈਕਸ ਪ੍ਰਣਾਲੀ',
    'Non-residents can choose either. The new regime is the default':
        'ਗ਼ੈਰ-ਨਿਵਾਸੀ ਕੋਈ ਵੀ ਚੁਣ ਸਕਦੇ ਹਨ। ਨਵੀਂ ਪ੍ਰਣਾਲੀ ਆਪਣੇ ਆਪ ਲਾਗੂ ਹੁੰਦੀ ਹੈ',
    'Your gains in the year, after costs':
        'ਸਾਲ ਵਿੱਚ ਤੁਹਾਡੇ ਲਾਭ, ਖ਼ਰਚੇ ਘਟਾ ਕੇ',
    'Short-term gains: listed shares and equity funds':
        'ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੇ ਲਾਭ: ਸੂਚੀਬੱਧ ਸ਼ੇਅਰ ਅਤੇ ਇਕੁਇਟੀ ਫ਼ੰਡ',
    'Long-term gains: listed shares and equity funds':
        'ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ: ਸੂਚੀਬੱਧ ਸ਼ੇਅਰ ਅਤੇ ਇਕੁਇਟੀ ਫ਼ੰਡ',
    'Short-term gains taxed at slab rates':
        'ਸਲੈਬ ਦੀ ਦਰ ਨਾਲ ਟੈਕਸ ਵਾਲੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੇ ਲਾਭ',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'ਘਾਟਾ ਮਾਈਨਸ ਦੇ ਨਿਸ਼ਾਨ ਨਾਲ ਭਰੋ। ਲਾਭ ਆਪਣੇ ਬ੍ਰੋਕਰ ਜਾਂ ਫ਼ੰਡ ਹਾਊਸ ਦੀ ਪੂੰਜੀ ਲਾਭ ਸਟੇਟਮੈਂਟ ਤੋਂ ਲਓ।',
    'Your other Indian income and TDS':
        'ਤੁਹਾਡੀ ਹੋਰ ਭਾਰਤੀ ਆਮਦਨ ਅਤੇ TDS',
    'Other Indian income':
        'ਹੋਰ ਭਾਰਤੀ ਆਮਦਨ',
    'TDS deducted in the year':
        'ਸਾਲ ਵਿੱਚ ਕੱਟਿਆ TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'ਸਾਰਾ, Form 168 (ਪੁਰਾਣਾ Form 26AS) ਜਾਂ ਤੁਹਾਡੇ AIS ਤੋਂ',
    'Advance or self-assessment tax paid':
        'ਭਰਿਆ ਅਗਾਊਂ ਟੈਕਸ ਜਾਂ ਸਵੈ-ਮੁਲਾਂਕਣ ਟੈਕਸ',
    'Losses from earlier years':
        'ਪਿਛਲੇ ਸਾਲਾਂ ਦੇ ਘਾਟੇ',
    'Short-term loss brought forward':
        'ਅੱਗੇ ਲਿਆਂਦਾ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਘਾਟਾ',
    'Long-term loss brought forward':
        'ਅੱਗੇ ਲਿਆਂਦਾ ਲੰਮੇ ਸਮੇਂ ਦਾ ਘਾਟਾ',
    'Enter your gains to see the tax and the refund.':
        'ਟੈਕਸ ਅਤੇ ਰਿਫੰਡ ਵੇਖਣ ਲਈ ਆਪਣੇ ਲਾਭ ਭਰੋ।',
    'Your tax and TDS':
        'ਤੁਹਾਡਾ ਟੈਕਸ ਅਤੇ TDS',
    'Work out the gain on each share sale':
        'ਹਰ ਸ਼ੇਅਰ ਵਿਕਰੀ ਦਾ ਲਾਭ ਕੱਢੋ',
    'Work out the gain on each fund redemption':
        'ਹਰ ਫ਼ੰਡ ਰਿਡੈਂਪਸ਼ਨ ਦਾ ਲਾਭ ਕੱਢੋ',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'ਰਿਫੰਡ ਜਾਂ ਬਾਕੀ ਟੈਕਸ ਵੇਖਣ ਲਈ Form 168 (ਪੁਰਾਣਾ Form 26AS) ਜਾਂ AIS ਤੋਂ TDS ਭਰੋ।',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>ਤੁਹਾਡਾ TDS ਤੁਹਾਡੇ ਟੈਕਸ ਦੇ ਬਿਲਕੁਲ ਬਰਾਬਰ ਹੈ</em>',
    'Your TDS covers your tax exactly':
        'ਤੁਹਾਡਾ TDS ਤੁਹਾਡੇ ਟੈਕਸ ਦੇ ਬਿਲਕੁਲ ਬਰਾਬਰ ਹੈ',
    'Short-term gains, listed shares and equity funds':
        'ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੇ ਲਾਭ, ਸੂਚੀਬੱਧ ਸ਼ੇਅਰ ਅਤੇ ਇਕੁਇਟੀ ਫ਼ੰਡ',
    'Short-term gains at slab rates':
        'ਸਲੈਬ ਦਰ ਵਾਲੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੇ ਲਾਭ',
    'Long-term gains, listed shares and equity funds':
        'ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ, ਸੂਚੀਬੱਧ ਸ਼ੇਅਰ ਅਤੇ ਇਕੁਇਟੀ ਫ਼ੰਡ',
    'Of which tax-free':
        'ਇਸ ਵਿੱਚੋਂ ਟੈਕਸ-ਮੁਕਤ',
    'Tax as a non-resident':
        'ਗ਼ੈਰ-ਨਿਵਾਸੀ ਵਜੋਂ ਟੈਕਸ',
    'TDS and tax paid':
        'TDS ਅਤੇ ਭਰਿਆ ਟੈਕਸ',
    'Balance to pay':
        'ਭਰਨਾ ਬਾਕੀ',
    'A resident with the same income would pay':
        'ਉਨੀ ਹੀ ਆਮਦਨ ਵਾਲਾ ਨਿਵਾਸੀ ਇੰਨਾ ਟੈਕਸ ਭਰਦਾ',
    'TDS on these gains at the Part II rates (estimate)':
        'ਭਾਗ II ਦੀਆਂ ਦਰਾਂ ’ਤੇ ਇਨ੍ਹਾਂ ਲਾਭਾਂ ’ਤੇ TDS (ਅੰਦਾਜ਼ਾ)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'ਰਿਫੰਡ ਸਿਰਫ਼ ਰਿਟਰਨ ਰਾਹੀਂ ਮਿਲਦਾ ਹੈ: ਸਾਲ ਦਾ ITR-2 ਭਰੋ ਅਤੇ ਜਾਂਚੋ ਕਿ ਸਾਰਾ TDS Form 168 (ਪੁਰਾਣਾ Form 26AS) ਵਿੱਚ ਦਿਸਦਾ ਹੈ।',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'ਬਾਕੀ ਟੈਕਸ ਰਿਟਰਨ ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸਵੈ-ਮੁਲਾਂਕਣ ਟੈਕਸ ਵਜੋਂ, ਜਾਂ ਸਾਲ ਦੌਰਾਨ ਅਗਾਊਂ ਟੈਕਸ ਵਜੋਂ ਭਰੋ: ਦੇਰ ਨਾਲ ਭਰੇ ਟੈਕਸ ’ਤੇ ਵਿਆਜ ਲੱਗ ਸਕਦਾ ਹੈ।',
    'Losses set off':
        'ਘਾਟੇ ਦਾ ਸਮਾਯੋਜਨ',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'ਥੋੜ੍ਹੇ ਸਮੇਂ ਦਾ ਘਾਟਾ ਕਿਸੇ ਵੀ ਲਾਭ ਵਿੱਚੋਂ ਘਟਦਾ ਹੈ, ਲੰਮੇ ਸਮੇਂ ਦਾ ਘਾਟਾ ਸਿਰਫ਼ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ ਵਿੱਚੋਂ',
    'Other Indian income and short-term gains at slab rates':
        'ਹੋਰ ਭਾਰਤੀ ਆਮਦਨ ਅਤੇ ਸਲੈਬ ਦਰ ਵਾਲੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੇ ਲਾਭ',
    'No rebate for a non-resident':
        'ਗ਼ੈਰ-ਨਿਵਾਸੀ ਨੂੰ ਰਿਬੇਟ ਨਹੀਂ',
    'Tax-free long-term gains':
        'ਟੈਕਸ-ਮੁਕਤ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ',
    'Tax at special rates':
        'ਖ਼ਾਸ ਦਰਾਂ ’ਤੇ ਟੈਕਸ',
    'On a larger income, capped on these gains':
        'ਵੱਡੀ ਆਮਦਨ ’ਤੇ, ਇਨ੍ਹਾਂ ਲਾਭਾਂ ’ਤੇ ਸੀਮਾ ਨਾਲ',
    'Health and education cess':
        'ਸਿਹਤ ਅਤੇ ਸਿੱਖਿਆ ਸੈੱਸ (cess)',
    'On the tax and surcharge':
        'ਟੈਕਸ ਅਤੇ ਸਰਚਾਰਜ ’ਤੇ',
    'Less TDS and tax paid':
        'ਘਟਾਓ: TDS ਅਤੇ ਭਰਿਆ ਟੈਕਸ',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'ਲਾਭ ਰੁਪਏ ਵਿੱਚ ਉਵੇਂ ਹੀ ਲਏ ਜਾਂਦੇ ਹਨ ਜਿਵੇਂ ਤੁਸੀਂ ਭਰਦੇ ਹੋ। ਭਾਰਤੀ ਕੰਪਨੀ ਦੇ ਸ਼ੇਅਰਾਂ ’ਤੇ ਗ਼ੈਰ-ਨਿਵਾਸੀ ਦਾ ਲਾਭ, ਸੂਚੀਬੱਧ ਇਕੁਇਟੀ ਸ਼ੇਅਰਾਂ ਨੂੰ ਛੱਡ ਕੇ, ਪਹਿਲਾਂ ਉਸ ਵਿਦੇਸ਼ੀ ਮੁਦਰਾ ਵਿੱਚ ਕੱਢਿਆ ਜਾਂਦਾ ਹੈ ਜਿਸ ਨਾਲ ਉਹ ਖ਼ਰੀਦੇ ਗਏ ਸਨ (ਧਾਰਾ 72(6)); ਇਸ ਲਈ ਇੱਕ ਕੈਲਕੁਲੇਟਰ ਆਉਣ ਵਾਲਾ ਹੈ।',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 ਮਹੀਨੇ ਜਾਂ ਘੱਟ ਰੱਖੇ, ਵਿਕਰੀ ’ਤੇ STT ਭਰਿਆ। ਟੈਕਸ $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਰੱਖੇ, STT ਭਰਿਆ। $3 ਤੋਂ ਉੱਪਰਲੇ ਹਿੱਸੇ ’ਤੇ $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'ਗ਼ੈਰ-ਸੂਚੀਬੱਧ ਸ਼ੇਅਰ, ਅਤੇ ਇਕੁਇਟੀ ਫ਼ੰਡਾਂ ਤੋਂ ਇਲਾਵਾ ਹੋਰ ਫ਼ੰਡ, $1 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਰੱਖੇ। ਟੈਕਸ $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ਮਹੀਨੇ ਜਾਂ ਘੱਟ ਰੱਖੇ ਗ਼ੈਰ-ਸੂਚੀਬੱਧ ਸ਼ੇਅਰ, ਅਤੇ $2 ਤੋਂ ਖ਼ਰੀਦੇ ਡੈੱਟ ਫ਼ੰਡ'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO ਵਿਆਜ, $1 ਕਟੌਤੀ ਤੋਂ ਬਾਅਦ ਕਿਰਾਇਆ, ਲਾਭਅੰਸ਼'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ਗ਼ੈਰ-ਨਿਵਾਸੀ ਵਜੋਂ ਤੁਹਾਡਾ ਟੈਕਸ: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ਮਿਲਣ ਵਾਲਾ TDS ਰਿਫੰਡ: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ਅਜੇ ਭਰਨਾ ਬਾਕੀ ਟੈਕਸ: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'ਗ਼ੈਰ-ਨਿਵਾਸੀ ਵਜੋਂ ਟੈਕਸ: $1। TDS ਅਤੇ ਭਰਿਆ ਟੈਕਸ: $2।'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'ਲਾਭ ’ਤੇ ਮੂਲ ਛੋਟ ਨਹੀਂ: ਉਨੀ ਹੀ ਆਮਦਨ ਵਾਲੇ ਨਿਵਾਸੀ ਦੇ ਇਨ੍ਹਾਂ ਲਾਭਾਂ ਵਿੱਚੋਂ $1 ਨਾ ਵਰਤੀ ਮੂਲ ਛੋਟ ਘਟ ਜਾਂਦੀ (ਧਾਰਾ 196(2), 197(2) ਅਤੇ 198(3) ਸਿਰਫ਼ “ਨਿਵਾਸੀ ਵਿਅਕਤੀ ਜਾਂ ਹਿੰਦੂ ਅਣਵੰਡਿਆ ਪਰਿਵਾਰ” ਲਈ ਹਨ)।'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'ਰਿਬੇਟ ਨਹੀਂ: ਨਿਵਾਸੀ ਨੂੰ ਧਾਰਾ 156 ਅਧੀਨ $1 ਦੀ ਛੋਟ ਮਿਲਦੀ, ਜੋ ਸਿਰਫ਼ “ਭਾਰਤ ਵਿੱਚ ਨਿਵਾਸੀ ਵਿਅਕਤੀ” ਲਈ ਹੈ।'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'ਭਾਗ II ਦੀਆਂ ਦਰਾਂ ’ਤੇ ਬ੍ਰੋਕਰ ਜਾਂ ਫ਼ੰਡ ਹਾਊਸ ਇਨ੍ਹਾਂ ਲਾਭਾਂ ’ਤੇ ਆਮ ਤੌਰ ’ਤੇ ਲਗਭਗ $1 TDS ਕੱਟੇਗਾ। ਅਸਲ ਵਿੱਚ ਕਿੰਨਾ ਕੱਟਿਆ, ਇਹ Form 168 (ਪੁਰਾਣਾ Form 26AS) ਵਿੱਚ ਦਿਸਦਾ ਹੈ।'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'ਬਚਿਆ ਘਾਟਾ: $1, ਜੇ ਤੁਸੀਂ ਰਿਟਰਨ ਨਿਯਤ ਤਾਰੀਖ਼ ਤੱਕ ਭਰੋ ਤਾਂ ਅੱਗੇ ਲਿਜਾਇਆ ਜਾ ਸਕਦਾ ਹੈ।'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'ਸੂਚੀਬੱਧ ਸ਼ੇਅਰਾਂ ਅਤੇ ਇਕੁਇਟੀ ਫ਼ੰਡਾਂ ਦੇ ਲੰਮੇ ਸਮੇਂ ਦੇ ਲਾਭ ਦੇ ਪਹਿਲੇ $1 (ਧਾਰਾ 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੇ ਲਾਭ $1, ਲੰਮੇ ਸਮੇਂ ਦੇ $2, ਇਨ੍ਹਾਂ ’ਤੇ ਮੂਲ ਛੋਟ ਘਟਾਏ ਬਿਨਾਂ'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 ਲਈ ਭਾਰਤੀ ਸ਼ੇਅਰਾਂ ਅਤੇ ਫ਼ੰਡਾਂ ’ਤੇ ਗ਼ੈਰ-ਨਿਵਾਸੀ ਵਜੋਂ ਮੇਰਾ ਟੈਕਸ: $2। TDS ਅਤੇ ਭਰਿਆ ਟੈਕਸ: $3।'),
]
