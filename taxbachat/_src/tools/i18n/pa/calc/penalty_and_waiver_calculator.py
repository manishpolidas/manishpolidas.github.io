"""Punjabi page pa/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/penalty_waiver.py (the form; the rates in RULE, read here too) and static/t/penalty-waiver.js.
Written in round 64 with the English page; every figure comes from RULE or through $n."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.penalty_waiver import RULE

_pc = lambda x: f"{round(x * 100)}%"
p50, p200, p100, p120 = _pc(RULE["under"]), _pc(RULE["mis"]), _pc(RULE["lieu"]), _pc(RULE["lieu_g"])
ty = C.TAX_YEAR

PAGE = dict(
    name=f'ਜੁਰਮਾਨਾ ਅਤੇ ਉਸ ਦੀ ਮੁਆਫ਼ੀ',
    title=f"ਘੱਟ ਜਾਂ ਗ਼ਲਤ ਆਮਦਨ ਦਿਖਾਉਣ 'ਤੇ ਜੁਰਮਾਨਾ ਅਤੇ ਉਸ ਦੀ ਮੁਆਫ਼ੀ, ਦੋਵਾਂ ਐਕਟਾਂ ਵਿੱਚ" + ' | ' + C.SITE_NAME,
    desc=f"ਅਸੈੱਸਮੈਂਟ ਹੁਕਮ ਵਿੱਚ ਆਮਦਨ ਵਧੀ? ਘੱਟ ਜਾਂ ਗ਼ਲਤ ਆਮਦਨ ਦਿਖਾਉਣ 'ਤੇ ਜੁਰਮਾਨਾ ਕਿੰਨਾ, ਮੁਆਫ਼ੀ ਦਾ ਰਾਹ ਖੁੱਲ੍ਹਾ ਹੈ ਜਾਂ ਨਹੀਂ, ਉਸ ਦਾ ਖ਼ਰਚ ਅਤੇ ਅਰਜ਼ੀ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਦੇਖੋ।",
    blurb=f"ਘੱਟ ਜਾਂ ਗ਼ਲਤ ਆਮਦਨ ਦਿਖਾਉਣ 'ਤੇ ਜੁਰਮਾਨਾ, ਅਤੇ ਅਪੀਲ ਦੀ ਥਾਂ ਟੈਕਸ ਭਰ ਕੇ ਉਸ ਦੀ ਮੁਆਫ਼ੀ, ਦੋਵਾਂ ਐਕਟਾਂ ਵਿੱਚ।",
    h1=f'ਜੁਰਮਾਨਾ ਅਤੇ ਉਸ ਦੀ ਮੁਆਫ਼ੀ',
    lede=f'ਅਸੈੱਸਮੈਂਟ ਹੁਕਮ ਨੇ ਤੁਹਾਡੀ ਆਮਦਨ ਵਧਾਈ ਹੈ ਅਤੇ ਜੁਰਮਾਨੇ ਦਾ ਨੋਟਿਸ ਆ ਸਕਦਾ ਹੈ। ਆਪਣੀ ਰਿਟਰਨ ਅਤੇ ਹੁਕਮ ਦੇ ਅੰਕੜੇ ਪਾਓ: ਘੱਟ ਜਾਂ ਗ਼ਲਤ ਆਮਦਨ ਦਾ ਜੁਰਮਾਨਾ, ਮੁਆਫ਼ੀ ਦਾ ਰਾਹ ਖੁੱਲ੍ਹਾ ਹੈ ਜਾਂ ਨਹੀਂ, ਉਸ ਵਿੱਚ ਕਿੰਨਾ ਲੱਗੇਗਾ ਅਤੇ ਅਰਜ਼ੀ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼।',
    small=f"ਸੀਨੀਅਰ ਸਿਟੀਜ਼ਨ ਨਾ ਹੋਣ ਵਾਲੇ ਨਿਵਾਸੀ ਵਿਅਕਤੀ ਲਈ, ਸਲੈਬ ਦਰਾਂ ਵਾਲੀ ਆਮਦਨ 'ਤੇ (ਧਾਰਾ 195 ਦੀ ਆਮਦਨ ਆਪਣੀ ਦਰ 'ਤੇ)। ਜੁਰਮਾਨਾ ਪੂਰੇ ਫ਼ਰਕ 'ਤੇ ਕੱਢਿਆ ਗਿਆ ਹੈ; ਕਿੰਨੀ ਆਮਦਨ ਘੱਟ ਦਿਖਾਈ ਗਈ, ਇਹ ਹੁਕਮ ਤੈਅ ਕਰਦਾ ਹੈ। ਵਿਆਜ ਨਹੀਂ ਜੋੜਿਆ ਗਿਆ।" + ' ' + SHORT,
    secs=[
        (f'ਇਹ ਕਿਵੇਂ ਕੱਢਿਆ ਜਾਂਦਾ ਹੈ', [
            f"ਅਸੈੱਸਮੈਂਟ ਵਿੱਚ ਰਿਟਰਨ ਨਾਲੋਂ ਵੱਧ ਆਮਦਨ ਮਿਲੇ ਤਾਂ ਫ਼ਰਕ ਹੀ ਘੱਟ ਦਿਖਾਈ ਆਮਦਨ ਹੈ। ਜੁਰਮਾਨਾ ਉਸ 'ਤੇ ਬਣੇ ਟੈਕਸ ਦਾ {p50} ਹੈ, ਅਤੇ ਗ਼ਲਤ ਜਾਣਕਾਰੀ (misreporting) ਹੋਵੇ ਤਾਂ {p200}: ਤੱਥ ਲੁਕਾਉਣਾ, ਨਿਵੇਸ਼ ਜਾਂ ਪ੍ਰਾਪਤੀ ਦਰਜ ਨਾ ਕਰਨਾ, ਝੂਠੀਆਂ ਐਂਟਰੀਆਂ, ਬਿਨਾਂ ਸਬੂਤ ਖ਼ਰਚ, ਅਤੇ ਟੈਕਸ ਸਾਲ 2026-27 ਤੋਂ ਰਿਟਰਨ ਵਿੱਚ ਨਾ ਹੋਣ ਵਾਲੀ ਧਾਰਾ 195 ਦੀ ਆਮਦਨ (ਆਮਦਨ ਟੈਕਸ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 439; ਪਹਿਲਾਂ 1961 ਦੇ ਐਕਟ ਦੀ ਧਾਰਾ 270A)।",
            f"ਜੁਰਮਾਨੇ ਦੀ ਥਾਂ ਤੁਸੀਂ ਅਸੈੱਸਿੰਗ ਅਫ਼ਸਰ ਨੂੰ ਅਰਜ਼ੀ ਦੇ ਸਕਦੇ ਹੋ, ਜੇ ਹੁਕਮ ਦਾ ਟੈਕਸ ਅਤੇ ਵਿਆਜ ਮੰਗ ਨੋਟਿਸ ਦੀ ਤਾਰੀਖ਼ ਤੱਕ ਭਰ ਦਿਓ ਅਤੇ ਅਪੀਲ ਨਾ ਕਰੋ। ਗ਼ਲਤ ਜਾਣਕਾਰੀ ਦੇ ਮਾਮਲੇ ਵਿੱਚ ਜੁਰਮਾਨੇ ਦੀ ਥਾਂ ਘੱਟ ਦਿਖਾਈ ਆਮਦਨ ਦੇ ਟੈਕਸ ਦਾ {p100} ਵਾਧੂ ਆਮਦਨ ਟੈਕਸ ਵੀ ਭਰਨਾ ਪੈਂਦਾ ਹੈ (ਧਾਰਾ 195 ਦੀ ਆਮਦਨ 'ਤੇ {p120})। ਵਿੱਤ ਐਕਟ, 2026 ਨੇ ਇਹ ਰਾਹ ਗ਼ਲਤ ਜਾਣਕਾਰੀ ਦੇ ਮਾਮਲਿਆਂ ਲਈ ਵੀ ਖੋਲ੍ਹਿਆ: 2025 ਦੇ ਐਕਟ ਦੀ ਧਾਰਾ 440, ਅਤੇ 1961 ਦੇ ਐਕਟ ਦੀ ਧਾਰਾ 270AA।",
            f'ਜਿਸ ਮਹੀਨੇ ਹੁਕਮ ਮਿਲਿਆ ਉਹ ਮਹੀਨਾ ਖ਼ਤਮ ਹੋਣ ਤੋਂ ਇੱਕ ਮਹੀਨੇ ਦੇ ਅੰਦਰ ਅਰਜ਼ੀ ਦੇਣੀ ਪੈਂਦੀ ਹੈ। ਅਰਜ਼ੀ ਮਿਲਣ ਵਾਲਾ ਮਹੀਨਾ ਖ਼ਤਮ ਹੋਣ ਤੋਂ ਤਿੰਨ ਮਹੀਨਿਆਂ ਵਿੱਚ ਅਫ਼ਸਰ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ।',
        ]),
        (f'ਫ਼ੈਸਲਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ', [
            f'ਮੁਆਫ਼ੀ ਦਾ ਰਾਹ ਲੈਣ ਦਾ ਮਤਲਬ ਹੈ ਅਪੀਲ ਛੱਡਣਾ। ਜੇ ਆਮਦਨ ਤੱਥਾਂ ਜਾਂ ਕਾਨੂੰਨ ਮੁਤਾਬਕ ਗ਼ਲਤ ਜੋੜੀ ਗਈ ਹੈ ਤਾਂ ਬਚੇ ਜੁਰਮਾਨੇ ਨਾਲੋਂ ਅਪੀਲ ਵੱਧ ਕੰਮ ਦੀ ਹੋ ਸਕਦੀ ਹੈ। ਕਿਸੇ ਚਾਰਟਰਡ ਅਕਾਊਂਟੈਂਟ ਜਾਂ ਟੈਕਸ ਵਕੀਲ ਨਾਲ ਹੁਕਮ ਪੜ੍ਹੋ।',
            f'ਅਧਿਆਇ XXII ਤਹਿਤ ਮੁਕੱਦਮੇ (prosecution) ਦੀ ਕਾਰਵਾਈ ਸ਼ੁਰੂ ਹੋ ਚੁੱਕੀ ਹੋਵੇ ਤਾਂ ਮੁਆਫ਼ੀ ਨਹੀਂ ਮਿਲਦੀ (ਧਾਰਾ 440(4); 1961 ਦੇ ਐਕਟ ਵਿੱਚ ਧਾਰਾ 270AA(3A))।',
            f'ਅਰਜ਼ੀ ਰੱਦ ਹੋ ਜਾਵੇ ਤਾਂ ਉਸ ਵਿੱਚ ਲੱਗਿਆ ਸਮਾਂ ਅਪੀਲ ਦੀ ਸਮਾਂ-ਸੀਮਾ ਵਿੱਚ ਨਹੀਂ ਗਿਣਿਆ ਜਾਂਦਾ (ਧਾਰਾ 358(4))।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ਹੁਕਮ',
    'Tax year of the order':
        'ਹੁਕਮ ਦਾ ਟੈਕਸ ਸਾਲ',
    'What the order says':
        'ਹੁਕਮ ਵਿੱਚ ਕੀ ਲਿਖਿਆ ਹੈ',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'ਗ਼ਲਤ ਜਾਣਕਾਰੀ (misreporting) ਧਾਰਾ 439(11) ਦੇ ਮਾਮਲਿਆਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ, ਜਿਵੇਂ ਤੱਥ ਲੁਕਾਉਣਾ ਜਾਂ ਖਾਤਿਆਂ ਵਿੱਚ ਝੂਠੀਆਂ ਐਂਟਰੀਆਂ।',
    'Under-reporting':
        'ਘੱਟ ਆਮਦਨ ਦਿਖਾਉਣਾ',
    'Misreporting':
        'ਗ਼ਲਤ ਜਾਣਕਾਰੀ ਦੇਣਾ',
    'Unexplained income (section 195)':
        'ਬਿਨਾਂ ਸਰੋਤ ਦੀ ਆਮਦਨ (ਧਾਰਾ 195)',
    'Date you received the order':
        'ਹੁਕਮ ਮਿਲਣ ਦੀ ਤਾਰੀਖ਼',
    'The assessment or reassessment order with its demand notice':
        'ਅਸੈੱਸਮੈਂਟ ਜਾਂ ਮੁੜ-ਅਸੈੱਸਮੈਂਟ ਹੁਕਮ, ਮੰਗ ਨੋਟਿਸ ਸਮੇਤ',
    'Tax and interest in the order':
        'ਹੁਕਮ ਦਾ ਟੈਕਸ ਅਤੇ ਵਿਆਜ',
    'Paid in time, or still in time':
        'ਸਮੇਂ ਸਿਰ ਭਰਿਆ, ਜਾਂ ਅਜੇ ਸਮਾਂ ਹੈ',
    'Not paid in time':
        'ਸਮੇਂ ਸਿਰ ਨਹੀਂ ਭਰਿਆ',
    'Appeal against the order':
        'ਹੁਕਮ ਵਿਰੁੱਧ ਅਪੀਲ',
    'No appeal':
        'ਅਪੀਲ ਨਹੀਂ ਕੀਤੀ',
    'Appeal filed':
        'ਅਪੀਲ ਕਰ ਦਿੱਤੀ ਹੈ',
    'Income':
        'ਆਮਦਨ',
    'Did you file a return?':
        'ਕੀ ਤੁਸੀਂ ਰਿਟਰਨ ਭਰੀ ਸੀ?',
    'Answer No also if you filed only after a reassessment notice.':
        'ਜੇ ਰਿਟਰਨ ਸਿਰਫ਼ ਮੁੜ-ਅਸੈੱਸਮੈਂਟ ਦੇ ਨੋਟਿਸ ਤੋਂ ਬਾਅਦ ਭਰੀ, ਤਾਂ ਵੀ ਨਹੀਂ ਚੁਣੋ।',
    'Income in your return':
        'ਤੁਹਾਡੀ ਰਿਟਰਨ ਵਿੱਚ ਆਮਦਨ',
    'Total income as processed, in the intimation':
        'ਸੂਚਨਾ (intimation) ਵਿੱਚ ਪ੍ਰੋਸੈੱਸ ਕੀਤੀ ਕੁੱਲ ਆਮਦਨ',
    'Income in the order':
        'ਹੁਕਮ ਵਿੱਚ ਆਮਦਨ',
    'Total income assessed or reassessed':
        'ਅਸੈੱਸ ਜਾਂ ਮੁੜ-ਅਸੈੱਸ ਕੀਤੀ ਕੁੱਲ ਆਮਦਨ',
    'Tax regime':
        'ਟੈਕਸ ਪ੍ਰਣਾਲੀ',
    'Penalty and waiver':
        'ਜੁਰਮਾਨਾ ਅਤੇ ਮੁਆਫ਼ੀ',
    'Enter the income in the order to see the penalty.':
        'ਜੁਰਮਾਨਾ ਦੇਖਣ ਲਈ ਹੁਕਮ ਵਿੱਚ ਆਮਦਨ ਪਾਓ।',
    'No under-reported income on these figures':
        "ਇਨ੍ਹਾਂ ਅੰਕੜਿਆਂ 'ਤੇ ਕੋਈ ਘੱਟ ਦਿਖਾਈ ਆਮਦਨ ਨਹੀਂ",
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'ਹੁਕਮ ਵਿੱਚ ਆਮਦਨ ਤੁਹਾਡੀ ਰਿਟਰਨ ਦੀ ਆਮਦਨ ਨਾਲੋਂ ਵੱਧ ਨਹੀਂ (ਰਿਟਰਨ ਨਾ ਹੋਵੇ ਤਾਂ ਮੁੱਢਲੀ ਛੋਟ ਸੀਮਾ ਨਾਲੋਂ)।',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        "ਇਹ ਜਾਣਕਾਰੀ ਹੈ, ਸਲਾਹ ਨਹੀਂ। ਟੈਕਸ ਭਰ ਕੇ ਅਰਜ਼ੀ ਦੇਣੀ ਹੈ ਜਾਂ ਅਪੀਲ ਕਰਨੀ ਹੈ, ਇਹ ਹੁਕਮ ਦੇ ਗੁਣ-ਦੋਸ਼ 'ਤੇ ਨਿਰਭਰ ਹੈ: ਕੋਈ ਚਾਰਟਰਡ ਅਕਾਊਂਟੈਂਟ ਜਾਂ ਟੈਕਸ ਵਕੀਲ ਇਸ ਨੂੰ ਤੁਹਾਡੇ ਨਾਲ ਪੜ੍ਹ ਸਕਦਾ ਹੈ।",
    'An appeal has been filed; the waiver needs no appeal.':
        'ਅਪੀਲ ਹੋ ਚੁੱਕੀ ਹੈ; ਮੁਆਫ਼ੀ ਲਈ ਅਪੀਲ ਨਾ ਹੋਣਾ ਜ਼ਰੂਰੀ ਹੈ।',
    'The tax and interest were not paid in time.':
        'ਟੈਕਸ ਅਤੇ ਵਿਆਜ ਸਮੇਂ ਸਿਰ ਨਹੀਂ ਭਰੇ ਗਏ।',
    'Enter the date you received the order to see the last day to apply.':
        'ਅਰਜ਼ੀ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ ਦੇਖਣ ਲਈ ਹੁਕਮ ਮਿਲਣ ਦੀ ਤਾਰੀਖ਼ ਪਾਓ।',
    'Under-reported income':
        'ਘੱਟ ਦਿਖਾਈ ਆਮਦਨ',
    'Tax on under-reported income':
        "ਘੱਟ ਦਿਖਾਈ ਆਮਦਨ 'ਤੇ ਟੈਕਸ",
    'Additional income-tax in lieu':
        'ਜੁਰਮਾਨੇ ਦੀ ਥਾਂ ਵਾਧੂ ਆਮਦਨ ਟੈਕਸ',
    'Saved by the waiver route':
        'ਮੁਆਫ਼ੀ ਦੇ ਰਾਹ ਨਾਲ ਬੱਚਤ',
    'Last day to apply':
        'ਅਰਜ਼ੀ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'ਇਹ ਅੰਕੜੇ ਅੰਦਾਜ਼ਾ ਹਨ; ਅਸਲ ਰਕਮ ਜੁਰਮਾਨਾ ਹੁਕਮ ਅਤੇ ਮੰਗ ਨੋਟਿਸ ਤੈਅ ਕਰਦੇ ਹਨ।',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'ਧਾਰਾ 440, ਵਿੱਤ ਐਕਟ, 2026 ਨਾਲ ਬਦਲੀ ਹੋਈ: ਟੈਕਸ ਅਤੇ ਵਿਆਜ ਮੰਗ ਨੋਟਿਸ ਦੀ ਤਾਰੀਖ਼ ਤੱਕ ਭਰੋ, ਜੁਰਮਾਨੇ ਦੀ ਥਾਂ ਲੱਗਣ ਵਾਲਾ ਵਾਧੂ ਆਮਦਨ ਟੈਕਸ ਵੀ ਉਸੇ ਮਿਆਦ ਵਿੱਚ ਭਰੋ, ਅਪੀਲ ਨਾ ਕਰੋ, ਅਤੇ ਹੁਕਮ ਮਿਲਣ ਵਾਲਾ ਮਹੀਨਾ ਖ਼ਤਮ ਹੋਣ ਤੋਂ ਇੱਕ ਮਹੀਨੇ ਦੇ ਅੰਦਰ ਅਰਜ਼ੀ ਦਿਓ।',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        "ਇਹ ਧਾਰਾ 270(10) ਦੀ ਅਸੈੱਸਮੈਂਟ ਜਾਂ ਧਾਰਾ 279 ਦੀ ਮੁੜ-ਅਸੈੱਸਮੈਂਟ 'ਤੇ ਲਾਗੂ ਹੈ। ਧਾਰਾ 271 ਦੀ ਸਭ ਤੋਂ ਵਧੀਆ ਫ਼ੈਸਲੇ (best judgment) ਵਾਲੀ ਅਸੈੱਸਮੈਂਟ ਇਸ ਵਿੱਚ ਨਹੀਂ ਦੱਸੀ ਗਈ।",
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        "ਇਹ ਧਾਰਾ 143(3) ਦੀ ਅਸੈੱਸਮੈਂਟ ਜਾਂ ਧਾਰਾ 147 ਦੀ ਮੁੜ-ਅਸੈੱਸਮੈਂਟ 'ਤੇ ਲਾਗੂ ਹੈ। ਧਾਰਾ 144 ਦੀ ਸਭ ਤੋਂ ਵਧੀਆ ਫ਼ੈਸਲੇ (best judgment) ਵਾਲੀ ਅਸੈੱਸਮੈਂਟ ਇਸ ਵਿੱਚ ਨਹੀਂ ਦੱਸੀ ਗਈ।",
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'ਖੰਡ (g) ਸਿਰਫ਼ 2025 ਦੇ ਐਕਟ ਵਿੱਚ ਹੈ, ਇਸ ਲਈ 1961 ਦੇ ਐਕਟ ਵਾਲੇ ਸਾਲ ਲਈ ਇਸ ਨੂੰ ਗ਼ਲਤ ਜਾਣਕਾਰੀ ਦਾ ਮਾਮਲਾ ਮੰਨ ਕੇ ਕੱਢਿਆ ਗਿਆ ਹੈ।',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'ਅਧਿਆਇ XXII ਤਹਿਤ ਮੁਕੱਦਮੇ ਦੀ ਕਾਰਵਾਈ ਸ਼ੁਰੂ ਹੋ ਚੁੱਕੀ ਹੋਵੇ ਤਾਂ ਮੁਆਫ਼ੀ ਨਹੀਂ ਮਿਲਦੀ (ਧਾਰਾ 440(4); 1961 ਦੇ ਐਕਟ ਵਿੱਚ ਧਾਰਾ 270AA(3A))।',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        "ਘੱਟ ਦਿਖਾਈ ਆਮਦਨ 'ਤੇ ਟੈਕਸ ਧਾਰਾ 439(12) ਮੁਤਾਬਕ: ਰਿਟਰਨ ਦੀ ਆਮਦਨ ਅਤੇ ਘੱਟ ਦਿਖਾਈ ਆਮਦਨ ਮਿਲਾ ਕੇ ਟੈਕਸ, ਘਟਾਓ ਰਿਟਰਨ ਦੀ ਆਮਦਨ 'ਤੇ ਟੈਕਸ; ਰਿਟਰਨ ਨਾ ਹੋਵੇ ਤਾਂ ਰਿਟਰਨ ਦੀ ਆਮਦਨ ਦੀ ਥਾਂ ਮੁੱਢਲੀ ਛੋਟ ਸੀਮਾ। ਸਾਲ ਦੀਆਂ ਸਲੈਬ ਦਰਾਂ ਅਤੇ ਸੈੱਸ ਸਮੇਤ, ਸੀਨੀਅਰ ਸਿਟੀਜ਼ਨ ਨਾ ਹੋਣ ਵਾਲੇ ਨਿਵਾਸੀ ਵਿਅਕਤੀ ਲਈ।",
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'ਜਿਹੜੀਆਂ ਰਕਮਾਂ ਨੂੰ ਅਫ਼ਸਰ ਨੇਕ-ਨੀਅਤੀ ਨਾਲ ਸਮਝਾਈਆਂ ਮੰਨਦਾ ਹੈ, ਕੁਝ ਅੰਦਾਜ਼ੇ ਅਤੇ ਟ੍ਰਾਂਸਫ਼ਰ ਪ੍ਰਾਈਸਿੰਗ ਦੇ ਕੁਝ ਵਾਧੇ ਇਸ ਵਿੱਚ ਨਹੀਂ ਗਿਣੇ ਜਾਂਦੇ (ਧਾਰਾ 439(8))। ਇਹ ਸਫ਼ਾ ਪੂਰਾ ਫ਼ਰਕ ਲੈਂਦਾ ਹੈ; ਅਸਲ ਰਕਮ ਹੁਕਮ ਤੈਅ ਕਰਦਾ ਹੈ।',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (ਆਮਦਨ ਟੈਕਸ ਐਕਟ, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'ਟੈਕਸ ਸਾਲ $1 ਤੋਂ ਆਮਦਨ ਟੈਕਸ ਐਕਟ, 2025 ਲਾਗੂ ਹੈ; ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਸਾਲ ਆਮਦਨ ਟੈਕਸ ਐਕਟ, 1961 ਤਹਿਤ ਹੀ ਰਹਿੰਦੇ ਹਨ।'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'ਜੁਰਮਾਨਾ: $1$2$3। ਮੁਆਫ਼ੀ ਦਾ ਰਾਹ: ਇਸ ਦੀ ਥਾਂ $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'ਜੁਰਮਾਨਾ: $1$2$3। ਮੁਆਫ਼ੀ ਦਾ ਰਾਹ: ਕੋਈ ਵਾਧੂ ਟੈਕਸ ਨਹੀਂ'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'ਜੁਰਮਾਨਾ: $1$2$3। ਮੁਆਫ਼ੀ ਦਾ ਰਾਹ ਬੰਦ'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 ਤੱਕ ਅਸੈੱਸਿੰਗ ਅਫ਼ਸਰ ਨੂੰ ਅਰਜ਼ੀ ਦਿਓ (ਆਮਦਨ ਟੈਕਸ ਐਕਟ, $3 ਦੀ ਧਾਰਾ $2)।'),
    (r"^The last day to apply was " + D + r"\.$",
     'ਅਰਜ਼ੀ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼ $1 ਸੀ।'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'ਜੁਰਮਾਨਾ, ਉਸ ਟੈਕਸ ਦਾ $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'ਜੁਰਮਾਨੇ ਦੀ ਥਾਂ ਵਾਧੂ ਆਮਦਨ ਟੈਕਸ, ਉਸ ਟੈਕਸ ਦਾ $1'),
    (r"^Last day to apply: " + D + r"$",
     'ਅਰਜ਼ੀ ਦੀ ਆਖ਼ਰੀ ਤਾਰੀਖ਼: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     "ਆਮਦਨ ਟੈਕਸ ਐਕਟ, 2025 ਦੀ ਧਾਰਾ 439: ਜੁਰਮਾਨਾ ਘੱਟ ਦਿਖਾਈ ਆਮਦਨ 'ਤੇ ਬਣਦੇ ਟੈਕਸ ਦਾ $1 ਹੈ (ਉਪ-ਧਾਰਾ (9)), ਅਤੇ ਗ਼ਲਤ ਜਾਣਕਾਰੀ ਹੋਵੇ ਤਾਂ $2 (ਉਪ-ਧਾਰਾ (10) ਅਤੇ (11))।"),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     "ਧਾਰਾ 195(1)(b) ਦੀ ਆਮਦਨ ਧਾਰਾ 439(11)(g) ਤਹਿਤ ਗ਼ਲਤ ਜਾਣਕਾਰੀ ਹੈ, ਜਿਸ ਨੂੰ ਵਿੱਤ ਐਕਟ, 2026 ਨੇ ਜੋੜਿਆ: ਵਾਧੂ ਆਮਦਨ ਟੈਕਸ $1 ਹੈ। ਇੱਥੇ ਇਸ ਦਾ ਟੈਕਸ ਧਾਰਾ 195 ਦੀ ਦਰ 'ਤੇ, ਉਸ ਦੇ ਸਰਚਾਰਜ ਅਤੇ ਸੈੱਸ ਸਮੇਤ ਹੈ।"),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'ਆਮਦਨ ਟੈਕਸ ਐਕਟ, 1961 ਦੀ ਧਾਰਾ 270A ਵਿੱਚ ਵੀ ਇਹੀ $1 ਅਤੇ $2 ਦਰਾਂ ਹਨ। ਇਹ ਸਫ਼ਾ ਉਹ ਪਾਠ ਜਾਂਚ ਨਹੀਂ ਸਕਿਆ; ਦਰ ਆਪਣੇ ਜੁਰਮਾਨਾ ਨੋਟਿਸ ਨਾਲ ਮਿਲਾ ਲਓ।'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     "ਧਾਰਾ 270AA, ਵਿੱਤ ਐਕਟ, 2026 ਨਾਲ $1 ਤੋਂ ਬਦਲੀ ਹੋਈ: ਉਹੀ ਸ਼ਰਤਾਂ, ਅਤੇ ਧਾਰਾ 270A(9) ਦੀ ਗ਼ਲਤ ਜਾਣਕਾਰੀ 'ਤੇ $2 ਵਾਧੂ ਆਮਦਨ ਟੈਕਸ।"),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     "ਨਵੀਂ ਧਾਰਾ 270AA $1 ਤੋਂ ਲਾਗੂ ਹੈ। ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਮਿਲੇ ਹੁਕਮ 'ਤੇ ਕਿਹੜਾ ਪਾਠ ਲਾਗੂ ਹੋਵੇਗਾ, ਇਹ ਕਿਸੇ ਟੈਕਸ ਮਾਹਰ ਨੂੰ ਪੁੱਛੋ।"),
]
