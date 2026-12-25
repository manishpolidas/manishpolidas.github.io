"""Manipuri page mni/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name=f'ꯆꯩꯔꯥꯛ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯃꯁꯤꯒꯤ ꯃꯥꯐ',
    title=f'ꯏꯅꯀꯝ ꯍꯟꯊꯅ ꯅꯠꯇ꯭ꯔꯒ ꯑꯔꯥꯅꯅ ꯎꯠꯄꯒꯤ ꯆꯩꯔꯥꯛ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯃꯥꯐ, ꯑꯦꯛꯠ ꯑꯅꯤꯃꯛꯇ' + ' | ' + C.SITE_NAME,
    desc=f'ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯑꯣꯔꯗꯔꯗ ꯏꯅꯀꯝ ꯍꯦꯅꯒꯠꯂꯕꯔ? ꯍꯟꯊꯅ ꯅꯠꯇ꯭ꯔꯒ ꯑꯔꯥꯅꯅ ꯎꯠꯄꯒꯤ ꯆꯩꯔꯥꯛ ꯀꯌꯥ, ꯃꯥꯐꯀꯤ ꯂꯝꯕꯤ ꯍꯥꯡꯗꯣꯛꯂꯤꯕ ꯅꯠꯔꯥ, ꯃꯁꯤꯒꯤ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯑꯦꯞꯂꯤꯀꯦꯁꯅꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ ꯌꯦꯡꯕꯤꯌꯨ꯫',
    blurb=f'ꯏꯅꯀꯝ ꯍꯟꯊꯅ ꯅꯠꯇ꯭ꯔꯒ ꯑꯔꯥꯅꯅ ꯎꯠꯄꯒꯤ ꯆꯩꯔꯥꯛ, ꯑꯃꯁꯨꯡ ꯑꯄꯤꯂꯒꯤ ꯃꯍꯨꯠꯇ ꯇꯦꯛꯁ ꯄꯤꯗꯨꯅ ꯃꯥꯐ ꯐꯪꯕ, ꯑꯦꯛꯠ ꯑꯅꯤꯃꯛꯇ꯫',
    h1=f'ꯆꯩꯔꯥꯛ ꯁꯦꯜ ꯑꯃꯁꯨꯡ ꯃꯁꯤꯒꯤ ꯃꯥꯐ',
    lede=f'ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯑꯣꯔꯗꯔꯅ ꯅꯍꯥꯛꯀꯤ ꯏꯅꯀꯝ ꯍꯦꯅꯒꯠꯍꯜꯂꯦ ꯑꯃꯁꯨꯡ ꯆꯩꯔꯥꯛꯀꯤ ꯅꯣꯇꯤꯁ ꯂꯥꯛꯄ ꯌꯥꯏ꯫ ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟ ꯑꯃꯁꯨꯡ ꯑꯣꯔꯗꯔꯒꯤ ꯃꯁꯤꯡ ꯍꯥꯞꯄꯤꯌꯨ: ꯍꯟꯊꯅ ꯅꯠꯇ꯭ꯔꯒ ꯑꯔꯥꯅꯅ ꯎꯠꯄꯒꯤ ꯆꯩꯔꯥꯛ, ꯃꯥꯐꯀꯤ ꯂꯝꯕꯤ ꯍꯥꯡꯗꯣꯛꯂꯤꯕ ꯅꯠꯔꯥ, ꯃꯗꯨꯗ ꯀꯌꯥ ꯆꯪꯒꯅꯤ ꯑꯃꯁꯨꯡ ꯑꯦꯞꯂꯤꯀꯦꯁꯅꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ꯫',
    small=f'ꯁꯤꯅꯤꯌꯔ ꯁꯤꯇꯤꯖꯦꯟ ꯅꯠꯇꯕ ꯂꯩꯃꯤ ꯑꯃꯒꯤꯗꯃꯛ, ꯁ꯭ꯂꯦꯕ ꯔꯦꯇꯀꯤ ꯏꯅꯀꯝꯗ (ꯁꯦꯛꯁꯟ 195ꯒꯤ ꯏꯅꯀꯝ ꯃꯁꯥꯒꯤ ꯔꯦꯇꯇ)꯫ ꯆꯩꯔꯥꯛ ꯑꯁꯤ ꯈꯦꯠꯅꯕ ꯄꯨꯝꯅꯃꯛꯇ ꯊꯤꯔꯦ; ꯏꯅꯀꯝ ꯀꯌꯥ ꯍꯟꯊꯅ ꯎꯠꯈꯤꯕꯒꯦ ꯍꯥꯌꯕ ꯑꯣꯔꯗꯔꯅ ꯂꯦꯞꯄꯤ꯫ ꯏꯟꯇꯔꯦꯁꯠ ꯊꯤꯗꯦ꯫' + ' ' + SHORT,
    secs=[
        (f'ꯃꯁꯤ ꯀꯔꯝꯅ ꯊꯤꯕꯒꯦ', [
            f'ꯑꯦꯁꯦꯁꯃꯦꯟꯠꯇ ꯔꯤꯇꯔꯟꯗꯒꯤ ꯍꯦꯟꯅ ꯏꯅꯀꯝ ꯐꯪꯂꯕꯗꯤ ꯈꯦꯠꯅꯕ ꯑꯗꯨꯅ ꯍꯟꯊꯅ ꯎꯠꯈꯤꯕ ꯏꯅꯀꯝꯅꯤ꯫ ꯆꯩꯔꯥꯛ ꯑꯁꯤ ꯃꯗꯨꯒꯤ ꯇꯦꯛꯁꯀꯤ {p50}ꯅꯤ, ꯑꯃꯁꯨꯡ ꯑꯔꯥꯅꯕ ꯄꯥꯎ (misreporting) ꯑꯣꯏꯔꯕꯗꯤ {p200}: ꯑꯆꯨꯝꯕ ꯂꯣꯠꯄ, ꯏꯅꯚꯦꯁꯠꯃꯦꯟꯠ ꯅꯠꯇ꯭ꯔꯒ ꯐꯪꯕ ꯁꯦꯜ ꯏꯗꯕ, ꯑꯔꯥꯅꯕ ꯑꯦꯟꯠꯔꯤ, ꯈꯨꯗꯝ ꯂꯩꯇꯕ ꯁꯤꯟꯖꯤꯟꯅꯕ, ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁ ꯆꯍꯤ 2026-27ꯗꯒꯤ ꯔꯤꯇꯔꯟꯗ ꯌꯥꯎꯗꯕ ꯁꯦꯛꯁꯟ 195ꯒꯤ ꯏꯅꯀꯝ (Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 439; ꯃꯃꯥꯡꯗ 1961ꯒꯤ ꯑꯦꯛꯇꯀꯤ ꯁꯦꯛꯁꯟ 270A)꯫',
            f'ꯆꯩꯔꯥꯛꯀꯤ ꯃꯍꯨꯠꯇ ꯅꯍꯥꯛꯅ ꯑꯦꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔꯗ ꯑꯦꯞꯂꯤꯀꯦꯁꯟ ꯄꯤꯕ ꯌꯥꯏ, ꯑꯣꯔꯗꯔꯒꯤ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁꯀꯤ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯄꯤꯔꯕꯗꯤ ꯑꯃꯁꯨꯡ ꯑꯄꯤꯜ ꯇꯧꯗ꯭ꯔꯕꯗꯤ꯫ ꯑꯔꯥꯅꯕ ꯄꯥꯎꯒꯤ ꯀꯦꯁꯇ ꯆꯩꯔꯥꯛꯀꯤ ꯃꯍꯨꯠꯇ ꯍꯟꯊꯅ ꯎꯠꯈꯤꯕ ꯏꯅꯀꯝꯒꯤ ꯇꯦꯛꯁꯀꯤ {p100} ꯍꯦꯅꯒꯠꯂꯕ ꯏꯅꯀꯝ ꯇꯦꯛꯁꯁꯨ ꯄꯤꯒꯗꯕꯅꯤ (ꯁꯦꯛꯁꯟ 195ꯒꯤ ꯏꯅꯀꯝꯗ {p120})꯫ Finance Act, 2026ꯅ ꯂꯝꯕꯤ ꯑꯁꯤ ꯑꯔꯥꯅꯕ ꯄꯥꯎꯒꯤ ꯀꯦꯁꯁꯤꯡꯒꯤꯗꯃꯛꯁꯨ ꯍꯥꯡꯗꯣꯀꯈꯤ: 2025ꯒꯤ ꯑꯦꯛꯇꯀꯤ ꯁꯦꯛꯁꯟ 440, ꯑꯃꯁꯨꯡ 1961ꯒꯤ ꯑꯦꯛꯇꯀꯤ ꯁꯦꯛꯁꯟ 270AA꯫',
            f'ꯑꯣꯔꯗꯔ ꯐꯪꯈꯤꯕ ꯊꯥ ꯑꯗꯨ ꯂꯣꯏꯔꯕ ꯃꯇꯨꯡꯗ ꯊꯥ ꯑꯃꯒꯤ ꯃꯅꯨꯡꯗ ꯑꯦꯞꯂꯤꯀꯦꯁꯟ ꯄꯤꯒꯗꯕꯅꯤ꯫ ꯑꯦꯞꯂꯤꯀꯦꯁꯟ ꯐꯪꯈꯤꯕ ꯊꯥ ꯂꯣꯏꯔꯕ ꯃꯇꯨꯡꯗ ꯊꯥ ꯑꯍꯨꯃꯒꯤ ꯃꯅꯨꯡꯗ ꯑꯣꯐꯤꯁꯔꯅ ꯋꯥꯔꯦꯞ ꯂꯧꯏ꯫',
        ]),
        (f'ꯋꯥꯔꯦꯞ ꯂꯧꯗ꯭ꯔꯤꯉꯩꯗ', [
            f'ꯃꯥꯐꯀꯤ ꯂꯝꯕꯤ ꯂꯧꯕ ꯍꯥꯌꯕꯁꯤ ꯑꯄꯤꯜ ꯊꯥꯗꯣꯛꯄꯅꯤ꯫ ꯑꯆꯨꯝꯕ ꯅꯠꯇ꯭ꯔꯒ ꯑꯥꯏꯟꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ ꯏꯅꯀꯝ ꯑꯔꯥꯅꯅ ꯍꯥꯄꯆꯤꯟꯂꯕꯗꯤ, ꯀꯟꯊꯣꯛꯂꯕ ꯆꯩꯔꯥꯛꯇꯒꯤ ꯑꯄꯤꯜ ꯍꯦꯟꯅ ꯀꯥꯟꯅꯕ ꯌꯥꯏ꯫ ꯆꯥꯔꯇꯔꯗ ꯑꯦꯀꯥꯎꯟꯇꯦꯟꯠ ꯅꯠꯇ꯭ꯔꯒ ꯇꯦꯛꯁ ꯂꯣꯌꯔ ꯑꯃꯒ ꯂꯣꯌꯅꯅ ꯑꯣꯔꯗꯔ ꯄꯥꯕꯤꯌꯨ꯫',
            f'ꯆꯦꯞꯇꯔ XXIIꯒꯤ ꯃꯈꯥꯗ ꯄ꯭ꯔꯣꯁꯤꯀ꯭ꯌꯨꯁꯟ (prosecution) ꯍꯧꯔꯕꯗꯤ ꯃꯥꯐ ꯐꯪꯂꯣꯏ (ꯁꯦꯛꯁꯟ 440(4); 1961ꯒꯤ ꯑꯦꯛꯇꯇ ꯁꯦꯛꯁꯟ 270AA(3A))꯫',
            f'ꯑꯦꯞꯂꯤꯀꯦꯁꯟ ꯌꯥꯗꯔꯕꯗꯤ ꯃꯗꯨꯗ ꯆꯪꯈꯤꯕ ꯃꯇꯝ ꯑꯗꯨ ꯑꯄꯤꯂꯒꯤ ꯃꯇꯝ ꯂꯤꯃꯤꯠꯇ ꯃꯁꯤꯡ ꯊꯤꯗꯦ (ꯁꯦꯛꯁꯟ 358(4))꯫',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ꯑꯣꯔꯗꯔ',
    'Tax year of the order':
        'ꯑꯣꯔꯗꯔꯒꯤ ꯇꯦꯛꯁ ꯆꯍꯤ',
    'What the order says':
        'ꯑꯣꯔꯗꯔꯗ ꯀꯔꯤ ꯍꯥꯌꯔꯤꯕꯒꯦ',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'ꯑꯔꯥꯅꯕ ꯄꯥꯎ (misreporting) ꯑꯁꯤ ꯁꯦꯛꯁꯟ 439(11)ꯒꯤ ꯀꯦꯁꯁꯤꯡꯒꯤ ꯃꯅꯨꯡꯗ ꯑꯃꯅꯤ, ꯈꯨꯗꯝꯗꯤ ꯑꯆꯨꯝꯕ ꯂꯣꯠꯄ ꯅꯠꯇ꯭ꯔꯒ ꯂꯦꯃꯥꯏꯗ ꯑꯔꯥꯅꯕ ꯑꯦꯟꯠꯔꯤ꯫',
    'Under-reporting':
        'ꯏꯅꯀꯝ ꯍꯟꯊꯅ ꯎꯠꯄ',
    'Misreporting':
        'ꯑꯔꯥꯅꯕ ꯄꯥꯎ ꯄꯤꯕ',
    'Unexplained income (section 195)':
        'ꯍꯧꯔꯛꯐꯝ ꯂꯩꯇꯕ ꯏꯅꯀꯝ (ꯁꯦꯛꯁꯟ 195)',
    'Date you received the order':
        'ꯑꯣꯔꯗꯔ ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ',
    'The assessment or reassessment order with its demand notice':
        'ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯅꯠꯇ꯭ꯔꯒ ꯔꯤꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯑꯣꯔꯗꯔ, ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁꯒ ꯂꯣꯌꯅꯅ',
    'Tax and interest in the order':
        'ꯑꯣꯔꯗꯔꯒꯤ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ',
    'Paid in time, or still in time':
        'ꯃꯇꯝꯗ ꯄꯤꯔꯦ, ꯅꯠꯇ꯭ꯔꯒ ꯍꯧꯖꯤꯀꯁꯨ ꯃꯇꯝ ꯂꯩ',
    'Not paid in time':
        'ꯃꯇꯝꯗ ꯄꯤꯈꯤꯗꯦ',
    'Appeal against the order':
        'ꯑꯣꯔꯗꯔꯒꯤ ꯃꯥꯌꯣꯛꯇ ꯑꯄꯤꯜ',
    'No appeal':
        'ꯑꯄꯤꯜ ꯇꯧꯗꯦ',
    'Appeal filed':
        'ꯑꯄꯤꯜ ꯇꯧꯔꯦ',
    'Income':
        'ꯏꯅꯀꯝ',
    'Did you file a return?':
        'ꯅꯍꯥꯛꯅ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕꯔꯥ?',
    'Answer No also if you filed only after a reassessment notice.':
        'ꯔꯤꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯅꯣꯇꯤꯁꯀꯤ ꯃꯇꯨꯡꯗ ꯈꯛꯇꯗ ꯔꯤꯇꯔꯟ ꯐꯥꯏꯜ ꯇꯧꯈꯤꯕ ꯑꯣꯏꯔꯕꯁꯨ ꯅꯠꯇꯦ ꯈꯟꯕꯤꯌꯨ꯫',
    'Income in your return':
        'ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟꯗꯥ ꯂꯩꯕ ꯏꯅꯀꯝ',
    'Total income as processed, in the intimation':
        'ꯏꯟꯇꯤꯃꯦꯁꯟ (intimation)ꯗ ꯄ꯭ꯔꯣꯁꯦꯁ ꯇꯧꯔꯕ ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ',
    'Income in the order':
        'ꯑꯣꯔꯗꯔꯗꯥ ꯂꯩꯕ ꯏꯅꯀꯝ',
    'Total income assessed or reassessed':
        'ꯑꯦꯁꯦꯁ ꯅꯠꯇ꯭ꯔꯒ ꯔꯤꯑꯦꯁꯦꯁ ꯇꯧꯔꯕ ꯄꯨꯝꯅꯃꯛ ꯏꯅꯀꯝ',
    'Tax regime':
        'ꯇꯦꯛꯁ ꯔꯤꯖꯤꯝ',
    'Penalty and waiver':
        'ꯆꯩꯔꯥꯛ ꯑꯃꯁꯨꯡ ꯃꯥꯐ',
    'Enter the income in the order to see the penalty.':
        'ꯆꯩꯔꯥꯛ ꯌꯦꯡꯅꯕ ꯑꯣꯔꯗꯔꯗꯥ ꯂꯩꯕ ꯏꯅꯀꯝ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'No under-reported income on these figures':
        'ꯃꯁꯤꯡ ꯑꯁꯤꯗ ꯍꯟꯊꯅ ꯎꯠꯈꯤꯕ ꯏꯅꯀꯝ ꯂꯩꯇꯦ',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'ꯑꯣꯔꯗꯔꯗꯥ ꯂꯩꯕ ꯏꯅꯀꯝ ꯅꯍꯥꯛꯀꯤ ꯔꯤꯇꯔꯟꯒꯤ ꯏꯅꯀꯝꯗꯒꯤ ꯍꯦꯟꯗꯦ (ꯔꯤꯇꯔꯟ ꯂꯩꯇꯔꯕꯗꯤ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯖꯦꯝꯄꯁꯟ ꯂꯤꯃꯤꯠꯇꯒꯤ)꯫',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'ꯃꯁꯤ ꯄꯥꯎꯖꯦꯜ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ꯫ ꯇꯦꯛꯁ ꯄꯤꯗꯨꯅ ꯑꯦꯞꯂꯤꯀꯦꯁꯟ ꯄꯤꯒꯗ꯭ꯔꯥ ꯑꯄꯤꯜ ꯇꯧꯒꯗ꯭ꯔꯥ ꯍꯥꯌꯕꯁꯤ ꯑꯣꯔꯗꯔꯒꯤ ꯑꯐꯕ ꯑꯐꯠꯇꯕꯗ ꯃꯈꯥ ꯄꯣꯟꯏ: ꯆꯥꯔꯇꯔꯗ ꯑꯦꯀꯥꯎꯟꯇꯦꯟꯠ ꯅꯠꯇ꯭ꯔꯒ ꯇꯦꯛꯁ ꯂꯣꯌꯔ ꯑꯃꯅ ꯅꯍꯥꯛꯀ ꯂꯣꯌꯅꯅ ꯄꯥꯕ ꯌꯥꯏ꯫',
    'An appeal has been filed; the waiver needs no appeal.':
        'ꯑꯄꯤꯜ ꯇꯧꯔꯦ; ꯃꯥꯐꯀꯤꯗꯃꯛ ꯑꯄꯤꯜ ꯂꯩꯔꯣꯏꯗꯕꯅꯤ꯫',
    'The tax and interest were not paid in time.':
        'ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ ꯃꯇꯝꯗ ꯄꯤꯈꯤꯗꯦ꯫',
    'Enter the date you received the order to see the last day to apply.':
        'ꯑꯦꯞꯂꯤꯀꯦꯁꯅꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ ꯌꯦꯡꯅꯕ ꯑꯣꯔꯗꯔ ꯐꯪꯈꯤꯕ ꯇꯔꯤꯛ ꯍꯥꯞꯄꯤꯌꯨ꯫',
    'Under-reported income':
        'ꯍꯟꯊꯅ ꯎꯠꯈꯤꯕ ꯏꯅꯀꯝ',
    'Tax on under-reported income':
        'ꯍꯟꯊꯅ ꯎꯠꯈꯤꯕ ꯏꯅꯀꯝꯒꯤ ꯇꯦꯛꯁ',
    'Additional income-tax in lieu':
        'ꯆꯩꯔꯥꯛꯀꯤ ꯃꯍꯨꯠꯇ ꯍꯦꯅꯒꯠꯂꯕ ꯏꯅꯀꯝ ꯇꯦꯛꯁ',
    'Saved by the waiver route':
        'ꯃꯥꯐꯀꯤ ꯂꯝꯕꯤꯅ ꯀꯟꯊꯣꯛꯂꯕ',
    'Last day to apply':
        'ꯑꯦꯞꯂꯤꯀꯦꯁꯅꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'ꯃꯁꯤꯡ ꯑꯁꯤ ꯈꯟꯅꯕ ꯃꯁꯤꯡꯅꯤ; ꯑꯆꯨꯝꯕ ꯁꯦꯜ ꯆꯩꯔꯥꯛ ꯑꯣꯔꯗꯔ ꯑꯃꯁꯨꯡ ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁꯅ ꯂꯦꯞꯄꯤ꯫',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'ꯁꯦꯛꯁꯟ 440, Finance Act, 2026ꯅ ꯍꯣꯡꯗꯣꯀꯈꯤꯕ ꯃꯇꯨꯡ ꯏꯟꯅ: ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ ꯗꯤꯃꯥꯟꯗ ꯅꯣꯇꯤꯁꯀꯤ ꯇꯔꯤꯛ ꯐꯥꯎꯕ ꯄꯤꯕꯤꯌꯨ, ꯆꯩꯔꯥꯛꯀꯤ ꯃꯍꯨꯠꯇ ꯍꯦꯅꯒꯠꯂꯕ ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯂꯩꯔꯕꯗꯤ ꯃꯗꯨꯁꯨ ꯃꯇꯝ ꯑꯗꯨꯃꯛꯇ ꯄꯤꯕꯤꯌꯨ, ꯑꯄꯤꯜ ꯇꯧꯔꯣꯏꯗꯕꯅꯤ, ꯑꯃꯁꯨꯡ ꯑꯣꯔꯗꯔ ꯐꯪꯈꯤꯕ ꯊꯥ ꯂꯣꯏꯔꯕ ꯃꯇꯨꯡꯗ ꯊꯥ ꯑꯃꯒꯤ ꯃꯅꯨꯡꯗ ꯑꯦꯞꯂꯤꯀꯦꯁꯟ ꯄꯤꯕꯤꯌꯨ꯫',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'ꯃꯁꯤ ꯁꯦꯛꯁꯟ 270(10)ꯒꯤ ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯛꯁꯟ 279ꯒꯤ ꯔꯤꯑꯦꯁꯦꯁꯃꯦꯟꯠꯇ ꯆꯠꯂꯤ꯫ ꯁꯦꯛꯁꯟ 271ꯒꯤ ꯕꯦꯁ꯭ꯠ ꯖꯖꯃꯦꯟꯠ (best judgment) ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯃꯁꯤꯗ ꯃꯃꯤꯡ ꯌꯥꯎꯗꯦ꯫',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'ꯃꯁꯤ ꯁꯦꯛꯁꯟ 143(3)ꯒꯤ ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯅꯠꯇ꯭ꯔꯒ ꯁꯦꯛꯁꯟ 147ꯒꯤ ꯔꯤꯑꯦꯁꯦꯁꯃꯦꯟꯠꯇ ꯆꯠꯂꯤ꯫ ꯁꯦꯛꯁꯟ 144ꯒꯤ ꯕꯦꯁ꯭ꯠ ꯖꯖꯃꯦꯟꯠ (best judgment) ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯃꯁꯤꯗ ꯃꯃꯤꯡ ꯌꯥꯎꯗꯦ꯫',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'ꯀ꯭ꯂꯣꯖ (g) ꯑꯁꯤ 2025ꯒꯤ ꯑꯦꯛꯇꯇ ꯈꯛꯇꯗ ꯂꯩ, ꯃꯔꯝ ꯑꯗꯨꯅ 1961ꯒꯤ ꯑꯦꯛꯇꯀꯤ ꯆꯍꯤꯒꯤꯗꯃꯛ ꯃꯁꯤ ꯑꯔꯥꯅꯕ ꯄꯥꯎꯒꯤ ꯀꯦꯁ ꯑꯣꯏꯅ ꯂꯧꯗꯨꯅ ꯊꯤꯔꯦ꯫',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'ꯆꯦꯞꯇꯔ XXIIꯒꯤ ꯃꯈꯥꯗ ꯄ꯭ꯔꯣꯁꯤꯀ꯭ꯌꯨꯁꯟ ꯍꯧꯔꯕꯗꯤ ꯃꯥꯐ ꯐꯪꯂꯣꯏ (ꯁꯦꯛꯁꯟ 440(4); 1961ꯒꯤ ꯑꯦꯛꯇꯇ ꯁꯦꯛꯁꯟ 270AA(3A))꯫',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'ꯍꯟꯊꯅ ꯎꯠꯈꯤꯕ ꯏꯅꯀꯝꯒꯤ ꯇꯦꯛꯁ ꯁꯦꯛꯁꯟ 439(12)ꯒꯤ ꯃꯇꯨꯡ ꯏꯟꯅ: ꯔꯤꯇꯔꯟꯒꯤ ꯏꯅꯀꯝ ꯑꯃꯁꯨꯡ ꯍꯟꯊꯅ ꯎꯠꯈꯤꯕ ꯏꯅꯀꯝ ꯄꯨꯟꯁꯤꯟꯗꯨꯅ ꯇꯦꯛꯁ, ꯃꯗꯨꯗꯒꯤ ꯔꯤꯇꯔꯟꯒꯤ ꯏꯅꯀꯝꯒꯤ ꯇꯦꯛꯁ ꯂꯧꯊꯣꯛꯇꯨꯅ; ꯔꯤꯇꯔꯟ ꯂꯩꯇꯔꯕꯗꯤ ꯔꯤꯇꯔꯟꯒꯤ ꯏꯅꯀꯝꯒꯤ ꯃꯍꯨꯠꯇ ꯕꯦꯁꯤꯛ ꯑꯦꯛꯖꯦꯝꯄꯁꯟ ꯂꯤꯃꯤꯠ꯫ ꯆꯍꯤꯒꯤ ꯁ꯭ꯂꯦꯕ ꯔꯦꯠ ꯑꯃꯁꯨꯡ ꯁꯦꯁꯀ ꯂꯣꯌꯅꯅ, ꯁꯤꯅꯤꯌꯔ ꯁꯤꯇꯤꯖꯦꯟ ꯅꯠꯇꯕ ꯂꯩꯃꯤ ꯑꯃꯒꯤꯗꯃꯛ꯫',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'ꯑꯣꯐꯤꯁꯔꯅ ꯑꯐꯕ ꯋꯥꯈꯜꯅ ꯇꯥꯀꯄꯤꯔꯕ ꯍꯥꯌꯅ ꯂꯧꯕ ꯁꯦꯂꯁꯤꯡ, ꯈꯟꯅꯕ ꯈꯔꯥ ꯑꯃꯁꯨꯡ ꯇ꯭ꯔꯥꯟꯁꯐꯔ ꯄ꯭ꯔꯥꯏꯁꯤꯡꯒꯤ ꯍꯥꯄꯆꯤꯟꯕ ꯈꯔꯥ ꯃꯁꯤꯗ ꯃꯁꯤꯡ ꯊꯤꯗꯦ (ꯁꯦꯛꯁꯟ 439(8))꯫ ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯈꯦꯠꯅꯕ ꯄꯨꯝꯅꯃꯛ ꯂꯧꯏ; ꯑꯆꯨꯝꯕ ꯁꯦꯜ ꯑꯣꯔꯗꯔꯅ ꯂꯦꯞꯄꯤ꯫',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (ꯏꯅꯀꯝ ꯇꯦꯛꯁ ꯑꯦꯛꯠ, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'ꯇꯦꯛꯁ ꯆꯍꯤ $1ꯗꯒꯤ Income-tax Act, 2025 ꯆꯠꯂꯤ; ꯃꯗꯨꯒꯤ ꯃꯃꯥꯡꯒꯤ ꯆꯍꯤꯁꯤꯡ Income-tax Act, 1961ꯒꯤ ꯃꯈꯥꯗꯃꯛ ꯂꯩ꯫'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'ꯆꯩꯔꯥꯛ: $1$2$3꯫ ꯃꯥꯐꯀꯤ ꯂꯝꯕꯤ: ꯃꯗꯨꯒꯤ ꯃꯍꯨꯠꯇ $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'ꯆꯩꯔꯥꯛ: $1$2$3꯫ ꯃꯥꯐꯀꯤ ꯂꯝꯕꯤ: ꯍꯦꯅꯒꯠꯂꯕ ꯇꯦꯛꯁ ꯂꯩꯇꯦ'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'ꯆꯩꯔꯥꯛ: $1$2$3꯫ ꯃꯥꯐꯀꯤ ꯂꯝꯕꯤ ꯊꯤꯡꯖꯤꯜꯂꯦ'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 ꯐꯥꯎꯕ ꯑꯦꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔꯗ ꯑꯦꯞꯂꯤꯀꯦꯁꯟ ꯄꯤꯕꯤꯌꯨ (Income-tax Act, $3ꯒꯤ ꯁꯦꯛꯁꯟ $2)꯫'),
    (r"^The last day to apply was " + D + r"\.$",
     'ꯑꯦꯞꯂꯤꯀꯦꯁꯅꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ $1 ꯑꯣꯏꯈꯤ꯫'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'ꯆꯩꯔꯥꯛ, ꯇꯦꯛꯁ ꯑꯗꯨꯒꯤ $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'ꯆꯩꯔꯥꯛꯀꯤ ꯃꯍꯨꯠꯇ ꯍꯦꯅꯒꯠꯂꯕ ꯏꯅꯀꯝ ꯇꯦꯛꯁ, ꯇꯦꯛꯁ ꯑꯗꯨꯒꯤ $1'),
    (r"^Last day to apply: " + D + r"$",
     'ꯑꯦꯞꯂꯤꯀꯦꯁꯅꯒꯤ ꯑꯔꯣꯏꯕ ꯇꯔꯤꯛ: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 439: ꯆꯩꯔꯥꯛ ꯑꯁꯤ ꯍꯟꯊꯅ ꯎꯠꯈꯤꯕ ꯏꯅꯀꯝꯗ ꯄꯤꯒꯗꯕ ꯇꯦꯛꯁꯀꯤ $1ꯅꯤ (ꯁꯕ-ꯁꯦꯛꯁꯟ (9)), ꯑꯃꯁꯨꯡ ꯑꯔꯥꯅꯕ ꯄꯥꯎ ꯑꯣꯏꯔꯕꯗꯤ $2 (ꯁꯕ-ꯁꯦꯛꯁꯟ (10) ꯑꯃꯁꯨꯡ (11))꯫'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'ꯁꯦꯛꯁꯟ 195(1)(b)ꯒꯤ ꯏꯅꯀꯝ ꯑꯁꯤ ꯁꯦꯛꯁꯟ 439(11)(g)ꯒꯤ ꯃꯈꯥꯗ ꯑꯔꯥꯅꯕ ꯄꯥꯎꯅꯤ, ꯃꯁꯤ Finance Act, 2026ꯅ ꯍꯥꯄꯆꯤꯅꯈꯤ: ꯍꯦꯅꯒꯠꯂꯕ ꯏꯅꯀꯝ ꯇꯦꯛꯁ $1ꯅꯤ꯫ ꯃꯐꯝ ꯑꯁꯤꯗ ꯃꯁꯤꯒꯤ ꯇꯦꯛꯁ ꯁꯦꯛꯁꯟ 195ꯒꯤ ꯔꯦꯇꯇ, ꯃꯁꯤꯒꯤ ꯁꯔꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ ꯁꯦꯁꯀ ꯂꯣꯌꯅꯅ꯫'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'Income-tax Act, 1961ꯒꯤ ꯁꯦꯛꯁꯟ 270Aꯗꯁꯨ ꯃꯁꯤꯒꯤ $1 ꯑꯃꯁꯨꯡ $2ꯒꯤ ꯔꯦꯇꯁꯤꯡ ꯂꯩ꯫ ꯂꯃꯥꯏ ꯑꯁꯤꯅ ꯇꯦꯛꯁꯠ ꯑꯗꯨ ꯌꯦꯡꯁꯤꯟꯕ ꯉꯃꯈꯤꯗꯦ; ꯔꯦꯠ ꯑꯗꯨ ꯅꯍꯥꯛꯀꯤ ꯆꯩꯔꯥꯛ ꯅꯣꯇꯤꯁꯒ ꯆꯥꯡꯗꯝꯅꯕꯤꯌꯨ꯫'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'ꯁꯦꯛꯁꯟ 270AA, Finance Act, 2026ꯅ $1ꯗꯒꯤ ꯍꯣꯡꯗꯣꯀꯈꯤꯕ: ꯃꯑꯣꯡ ꯑꯗꯨꯃꯛ, ꯑꯃꯁꯨꯡ ꯁꯦꯛꯁꯟ 270A(9)ꯒꯤ ꯑꯔꯥꯅꯕ ꯄꯥꯎꯗ $2 ꯍꯦꯅꯒꯠꯂꯕ ꯏꯅꯀꯝ ꯇꯦꯛꯁ꯫'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'ꯑꯅꯧꯕ ꯁꯦꯛꯁꯟ 270AA $1ꯗꯒꯤ ꯆꯠꯂꯤ꯫ ꯃꯗꯨꯒꯤ ꯃꯃꯥꯡꯗ ꯐꯪꯈꯤꯕ ꯑꯣꯔꯗꯔꯗ ꯀꯔꯤ ꯇꯦꯛꯁꯠ ꯆꯠꯀꯅꯤ ꯍꯥꯌꯕ ꯇꯦꯛꯁ ꯑꯦꯛꯁꯄꯔꯠ ꯑꯃꯗ ꯍꯪꯕꯤꯌꯨ꯫'),
]
