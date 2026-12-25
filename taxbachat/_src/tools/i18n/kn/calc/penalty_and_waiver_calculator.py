"""Kannada page kn/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name=f'ದಂಡ ಮತ್ತು ಅದರ ಮನ್ನಾ',
    title=f'ಕಡಿಮೆ ಅಥವಾ ತಪ್ಪು ಆದಾಯ ತೋರಿಸಿದ್ದಕ್ಕೆ ದಂಡ ಮತ್ತು ಅದರ ಮನ್ನಾ, ಎರಡೂ ಕಾಯ್ದೆಗಳಲ್ಲಿ' + ' | ' + C.SITE_NAME,
    desc=f'ಮೌಲ್ಯಮಾಪನ ಆದೇಶದಲ್ಲಿ ಆದಾಯ ಹೆಚ್ಚಾಯಿತೇ? ಕಡಿಮೆ ಅಥವಾ ತಪ್ಪು ಆದಾಯಕ್ಕೆ ದಂಡ ಎಷ್ಟು, ಮನ್ನಾ ದಾರಿ ತೆರೆದಿದೆಯೇ, ಅದರ ವೆಚ್ಚ ಮತ್ತು ಅರ್ಜಿಯ ಕೊನೆಯ ದಿನಾಂಕ ನೋಡಿ.',
    blurb=f'ಕಡಿಮೆ ಅಥವಾ ತಪ್ಪು ಆದಾಯ ತೋರಿಸಿದ್ದಕ್ಕೆ ದಂಡ, ಮತ್ತು ಮೇಲ್ಮನವಿಯ ಬದಲು ತೆರಿಗೆ ಕಟ್ಟಿ ಅದರ ಮನ್ನಾ, ಎರಡೂ ಕಾಯ್ದೆಗಳಲ್ಲಿ.',
    h1=f'ದಂಡ ಮತ್ತು ಅದರ ಮನ್ನಾ',
    lede=f'ಮೌಲ್ಯಮಾಪನ ಆದೇಶ ನಿಮ್ಮ ಆದಾಯ ಹೆಚ್ಚಿಸಿದೆ, ದಂಡದ ನೋಟಿಸ್ ಬರಬಹುದು. ನಿಮ್ಮ ರಿಟರ್ನ್ ಮತ್ತು ಆದೇಶದ ಅಂಕಿಗಳನ್ನು ಹಾಕಿ: ಕಡಿಮೆ ಅಥವಾ ತಪ್ಪು ಆದಾಯಕ್ಕೆ ದಂಡ, ಮನ್ನಾ ದಾರಿ ತೆರೆದಿದೆಯೇ, ಅದಕ್ಕೆ ಎಷ್ಟು ಬೇಕು ಮತ್ತು ಅರ್ಜಿಯ ಕೊನೆಯ ದಿನಾಂಕ.',
    small=f'ಹಿರಿಯ ನಾಗರಿಕರಲ್ಲದ ನಿವಾಸಿ ವ್ಯಕ್ತಿಗೆ, ಸ್ಲ್ಯಾಬ್ ದರದ ಆದಾಯದ ಮೇಲೆ (ಸೆಕ್ಷನ್ 195 ಆದಾಯ ಅದರದೇ ದರದಲ್ಲಿ). ದಂಡವನ್ನು ಇಡೀ ವ್ಯತ್ಯಾಸದ ಮೇಲೆ ಲೆಕ್ಕಹಾಕಲಾಗಿದೆ; ಎಷ್ಟು ಆದಾಯ ಕಡಿಮೆ ತೋರಿಸಲಾಗಿದೆ ಎಂಬುದನ್ನು ಆದೇಶ ನಿರ್ಧರಿಸುತ್ತದೆ. ಬಡ್ಡಿ ಲೆಕ್ಕಹಾಕಿಲ್ಲ.' + ' ' + SHORT,
    secs=[
        (f'ಇದನ್ನು ಹೇಗೆ ಲೆಕ್ಕಹಾಕಲಾಗುತ್ತದೆ', [
            f'ಮೌಲ್ಯಮಾಪನದಲ್ಲಿ ರಿಟರ್ನ್\u200cಗಿಂತ ಹೆಚ್ಚು ಆದಾಯ ಕಂಡುಬಂದರೆ ಆ ವ್ಯತ್ಯಾಸವೇ ಕಡಿಮೆ ತೋರಿಸಿದ ಆದಾಯ. ದಂಡ ಅದರ ಮೇಲಿನ ತೆರಿಗೆಯ {p50}, ತಪ್ಪು ಮಾಹಿತಿ (misreporting) ಆದರೆ {p200}: ಸತ್ಯ ಮರೆಮಾಚುವುದು, ಹೂಡಿಕೆ ಅಥವಾ ಸ್ವೀಕೃತಿ ದಾಖಲಿಸದಿರುವುದು, ಸುಳ್ಳು ನಮೂದುಗಳು, ಪುರಾವೆ ಇಲ್ಲದ ಖರ್ಚು, ಮತ್ತು ತೆರಿಗೆ ವರ್ಷ 2026-27 ರಿಂದ ರಿಟರ್ನ್\u200cನಲ್ಲಿ ಇಲ್ಲದ ಸೆಕ್ಷನ್ 195 ಆದಾಯ (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 439; ಹಿಂದೆ 1961ರ ಕಾಯ್ದೆಯ ಸೆಕ್ಷನ್ 270A).',
            f'ದಂಡದ ಬದಲು ನೀವು ಮೌಲ್ಯಮಾಪನ ಅಧಿಕಾರಿಗೆ ಅರ್ಜಿ ಸಲ್ಲಿಸಬಹುದು, ಆದೇಶದ ತೆರಿಗೆ ಮತ್ತು ಬಡ್ಡಿಯನ್ನು ಬೇಡಿಕೆ ನೋಟಿಸ್\u200cನ ದಿನಾಂಕದೊಳಗೆ ಕಟ್ಟಿ ಮೇಲ್ಮನವಿ ಸಲ್ಲಿಸದಿದ್ದರೆ. ತಪ್ಪು ಮಾಹಿತಿಯ ಪ್ರಕರಣದಲ್ಲಿ ದಂಡದ ಬದಲು ಕಡಿಮೆ ತೋರಿಸಿದ ಆದಾಯದ ತೆರಿಗೆಯ {p100} ಹೆಚ್ಚುವರಿ ಆದಾಯ ತೆರಿಗೆಯನ್ನೂ ಕಟ್ಟಬೇಕು (ಸೆಕ್ಷನ್ 195 ಆದಾಯಕ್ಕೆ {p120}). ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026 ಈ ದಾರಿಯನ್ನು ತಪ್ಪು ಮಾಹಿತಿಯ ಪ್ರಕರಣಗಳಿಗೂ ತೆರೆಯಿತು: 2025ರ ಕಾಯ್ದೆಯ ಸೆಕ್ಷನ್ 440, ಮತ್ತು 1961ರ ಕಾಯ್ದೆಯ ಸೆಕ್ಷನ್ 270AA.',
            f'ಆದೇಶ ಸಿಕ್ಕ ತಿಂಗಳು ಮುಗಿದ ನಂತರ ಒಂದು ತಿಂಗಳೊಳಗೆ ಅರ್ಜಿ ಸಲ್ಲಿಸಬೇಕು. ಅರ್ಜಿ ಸಿಕ್ಕ ತಿಂಗಳು ಮುಗಿದ ನಂತರ ಮೂರು ತಿಂಗಳೊಳಗೆ ಅಧಿಕಾರಿ ನಿರ್ಧರಿಸುತ್ತಾರೆ.',
        ]),
        (f'ನಿರ್ಧರಿಸುವ ಮೊದಲು', [
            f'ಮನ್ನಾ ದಾರಿ ಎಂದರೆ ಮೇಲ್ಮನವಿಯನ್ನು ಬಿಟ್ಟುಕೊಡುವುದು. ಸತ್ಯ ಅಥವಾ ಕಾನೂನಿನ ಪ್ರಕಾರ ಆದಾಯ ತಪ್ಪಾಗಿ ಸೇರಿಸಿದ್ದರೆ, ಉಳಿಯುವ ದಂಡಕ್ಕಿಂತ ಮೇಲ್ಮನವಿ ಹೆಚ್ಚು ಉಪಯುಕ್ತವಾಗಬಹುದು. ಚಾರ್ಟರ್ಡ್ ಅಕೌಂಟೆಂಟ್ ಅಥವಾ ತೆರಿಗೆ ವಕೀಲರೊಂದಿಗೆ ಆದೇಶವನ್ನು ಓದಿ.',
            f'ಅಧ್ಯಾಯ XXII ಅಡಿ ಪ್ರಾಸಿಕ್ಯೂಷನ್ ಕ್ರಮ ಶುರುವಾಗಿದ್ದರೆ ಮನ್ನಾ ಸಿಗುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 440(4); 1961ರ ಕಾಯ್ದೆಯಲ್ಲಿ ಸೆಕ್ಷನ್ 270AA(3A)).',
            f'ಅರ್ಜಿ ತಿರಸ್ಕೃತವಾದರೆ, ಅದಕ್ಕೆ ಹಿಡಿದ ಸಮಯ ಮೇಲ್ಮನವಿಯ ಕಾಲಮಿತಿಯಲ್ಲಿ ಎಣಿಕೆಯಾಗುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 358(4)).',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ಆದೇಶ',
    'Tax year of the order':
        'ಆದೇಶದ ತೆರಿಗೆ ವರ್ಷ',
    'What the order says':
        'ಆದೇಶದಲ್ಲಿ ಏನು ಹೇಳಲಾಗಿದೆ',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'ತಪ್ಪು ಮಾಹಿತಿ (misreporting) ಎಂದರೆ ಸೆಕ್ಷನ್ 439(11)ರ ಪ್ರಕರಣಗಳಲ್ಲಿ ಒಂದು, ಉದಾಹರಣೆಗೆ ಸತ್ಯ ಮರೆಮಾಚುವುದು ಅಥವಾ ಲೆಕ್ಕಪುಸ್ತಕದಲ್ಲಿ ಸುಳ್ಳು ನಮೂದುಗಳು.',
    'Under-reporting':
        'ಕಡಿಮೆ ಆದಾಯ ತೋರಿಸುವುದು',
    'Misreporting':
        'ತಪ್ಪು ಮಾಹಿತಿ ನೀಡುವುದು',
    'Unexplained income (section 195)':
        'ಮೂಲ ಇಲ್ಲದ ಆದಾಯ (ಸೆಕ್ಷನ್ 195)',
    'Date you received the order':
        'ಆದೇಶ ಸಿಕ್ಕ ದಿನಾಂಕ',
    'The assessment or reassessment order with its demand notice':
        'ಮೌಲ್ಯಮಾಪನ ಅಥವಾ ಮರುಮೌಲ್ಯಮಾಪನ ಆದೇಶ, ಬೇಡಿಕೆ ನೋಟಿಸ್ ಜೊತೆ',
    'Tax and interest in the order':
        'ಆದೇಶದ ತೆರಿಗೆ ಮತ್ತು ಬಡ್ಡಿ',
    'Paid in time, or still in time':
        'ಸಮಯಕ್ಕೆ ಕಟ್ಟಲಾಗಿದೆ, ಅಥವಾ ಇನ್ನೂ ಸಮಯವಿದೆ',
    'Not paid in time':
        'ಸಮಯಕ್ಕೆ ಕಟ್ಟಿಲ್ಲ',
    'Appeal against the order':
        'ಆದೇಶದ ವಿರುದ್ಧ ಮೇಲ್ಮನವಿ',
    'No appeal':
        'ಮೇಲ್ಮನವಿ ಇಲ್ಲ',
    'Appeal filed':
        'ಮೇಲ್ಮನವಿ ಸಲ್ಲಿಸಲಾಗಿದೆ',
    'Income':
        'ಆದಾಯ',
    'Did you file a return?':
        'ನೀವು ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ್ದಿರಾ?',
    'Answer No also if you filed only after a reassessment notice.':
        'ಮರುಮೌಲ್ಯಮಾಪನ ನೋಟಿಸ್ ಬಂದ ನಂತರವೇ ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ್ದರೂ ಇಲ್ಲ ಆಯ್ಕೆಮಾಡಿ.',
    'Income in your return':
        'ನಿಮ್ಮ ರಿಟರ್ನ್\u200cನಲ್ಲಿನ ಆದಾಯ',
    'Total income as processed, in the intimation':
        'ಸೂಚನೆಯಲ್ಲಿ (intimation) ಪ್ರಕ್ರಿಯೆಗೊಂಡ ಒಟ್ಟು ಆದಾಯ',
    'Income in the order':
        'ಆದೇಶದಲ್ಲಿನ ಆದಾಯ',
    'Total income assessed or reassessed':
        'ಮೌಲ್ಯಮಾಪನ ಅಥವಾ ಮರುಮೌಲ್ಯಮಾಪನ ಮಾಡಿದ ಒಟ್ಟು ಆದಾಯ',
    'Tax regime':
        'ತೆರಿಗೆ ಪದ್ಧತಿ',
    'Penalty and waiver':
        'ದಂಡ ಮತ್ತು ಮನ್ನಾ',
    'Enter the income in the order to see the penalty.':
        'ದಂಡ ನೋಡಲು ಆದೇಶದಲ್ಲಿನ ಆದಾಯವನ್ನು ಹಾಕಿ.',
    'No under-reported income on these figures':
        'ಈ ಅಂಕಿಗಳಲ್ಲಿ ಕಡಿಮೆ ತೋರಿಸಿದ ಆದಾಯ ಇಲ್ಲ',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'ಆದೇಶದ ಆದಾಯ ನಿಮ್ಮ ರಿಟರ್ನ್\u200cನ ಆದಾಯಕ್ಕಿಂತ ಹೆಚ್ಚಿಲ್ಲ (ರಿಟರ್ನ್ ಇಲ್ಲದಿದ್ದರೆ ಮೂಲ ವಿನಾಯಿತಿ ಮಿತಿಗಿಂತ).',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'ಇದು ಮಾಹಿತಿ, ಸಲಹೆ ಅಲ್ಲ. ತೆರಿಗೆ ಕಟ್ಟಿ ಅರ್ಜಿ ಸಲ್ಲಿಸಬೇಕೇ ಅಥವಾ ಮೇಲ್ಮನವಿ ಸಲ್ಲಿಸಬೇಕೇ ಎಂಬುದು ಆದೇಶದ ಗುಣಾವಗುಣಗಳನ್ನು ಅವಲಂಬಿಸಿದೆ: ಚಾರ್ಟರ್ಡ್ ಅಕೌಂಟೆಂಟ್ ಅಥವಾ ತೆರಿಗೆ ವಕೀಲರು ನಿಮ್ಮೊಂದಿಗೆ ಅದನ್ನು ಓದಬಹುದು.',
    'An appeal has been filed; the waiver needs no appeal.':
        'ಮೇಲ್ಮನವಿ ಸಲ್ಲಿಸಲಾಗಿದೆ; ಮನ್ನಾಗೆ ಮೇಲ್ಮನವಿ ಇರಬಾರದು.',
    'The tax and interest were not paid in time.':
        'ತೆರಿಗೆ ಮತ್ತು ಬಡ್ಡಿಯನ್ನು ಸಮಯಕ್ಕೆ ಕಟ್ಟಿಲ್ಲ.',
    'Enter the date you received the order to see the last day to apply.':
        'ಅರ್ಜಿಯ ಕೊನೆಯ ದಿನಾಂಕ ನೋಡಲು ಆದೇಶ ಸಿಕ್ಕ ದಿನಾಂಕ ಹಾಕಿ.',
    'Under-reported income':
        'ಕಡಿಮೆ ತೋರಿಸಿದ ಆದಾಯ',
    'Tax on under-reported income':
        'ಕಡಿಮೆ ತೋರಿಸಿದ ಆದಾಯದ ಮೇಲಿನ ತೆರಿಗೆ',
    'Additional income-tax in lieu':
        'ದಂಡದ ಬದಲು ಹೆಚ್ಚುವರಿ ಆದಾಯ ತೆರಿಗೆ',
    'Saved by the waiver route':
        'ಮನ್ನಾ ದಾರಿಯಲ್ಲಿ ಉಳಿತಾಯ',
    'Last day to apply':
        'ಅರ್ಜಿಯ ಕೊನೆಯ ದಿನಾಂಕ',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'ಈ ಅಂಕಿಗಳು ಅಂದಾಜು ಮಾತ್ರ; ನಿಜವಾದ ಮೊತ್ತವನ್ನು ದಂಡದ ಆದೇಶ ಮತ್ತು ಬೇಡಿಕೆ ನೋಟಿಸ್ ನಿರ್ಧರಿಸುತ್ತವೆ.',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'ಸೆಕ್ಷನ್ 440, ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026 ಬದಲಿಸಿದಂತೆ: ತೆರಿಗೆ ಮತ್ತು ಬಡ್ಡಿಯನ್ನು ಬೇಡಿಕೆ ನೋಟಿಸ್\u200cನ ದಿನಾಂಕದೊಳಗೆ ಕಟ್ಟಿ, ದಂಡದ ಬದಲು ಹೆಚ್ಚುವರಿ ಆದಾಯ ತೆರಿಗೆ ಇದ್ದರೆ ಅದನ್ನೂ ಅದೇ ಅವಧಿಯಲ್ಲಿ ಕಟ್ಟಿ, ಮೇಲ್ಮನವಿ ಸಲ್ಲಿಸಬೇಡಿ, ಮತ್ತು ಆದೇಶ ಸಿಕ್ಕ ತಿಂಗಳು ಮುಗಿದ ನಂತರ ಒಂದು ತಿಂಗಳೊಳಗೆ ಅರ್ಜಿ ಸಲ್ಲಿಸಿ.',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'ಇದು ಸೆಕ್ಷನ್ 270(10)ರ ಮೌಲ್ಯಮಾಪನ ಅಥವಾ ಸೆಕ್ಷನ್ 279ರ ಮರುಮೌಲ್ಯಮಾಪನಕ್ಕೆ ಅನ್ವಯಿಸುತ್ತದೆ. ಸೆಕ್ಷನ್ 271ರ ಅತ್ಯುತ್ತಮ ತೀರ್ಮಾನ (best judgment) ಮೌಲ್ಯಮಾಪನ ಇದರಲ್ಲಿ ಹೆಸರಿಸಿಲ್ಲ.',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'ಇದು ಸೆಕ್ಷನ್ 143(3)ರ ಮೌಲ್ಯಮಾಪನ ಅಥವಾ ಸೆಕ್ಷನ್ 147ರ ಮರುಮೌಲ್ಯಮಾಪನಕ್ಕೆ ಅನ್ವಯಿಸುತ್ತದೆ. ಸೆಕ್ಷನ್ 144ರ ಅತ್ಯುತ್ತಮ ತೀರ್ಮಾನ (best judgment) ಮೌಲ್ಯಮಾಪನ ಇದರಲ್ಲಿ ಹೆಸರಿಸಿಲ್ಲ.',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'ಕಲಂ (g) 2025ರ ಕಾಯ್ದೆಯಲ್ಲಿ ಮಾತ್ರ ಇದೆ, ಆದ್ದರಿಂದ 1961ರ ಕಾಯ್ದೆಯ ವರ್ಷಕ್ಕೆ ಇದನ್ನು ತಪ್ಪು ಮಾಹಿತಿಯ ಪ್ರಕರಣವೆಂದು ಲೆಕ್ಕಹಾಕಲಾಗಿದೆ.',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'ಅಧ್ಯಾಯ XXII ಅಡಿ ಪ್ರಾಸಿಕ್ಯೂಷನ್ ಕ್ರಮ ಶುರುವಾಗಿದ್ದರೆ ಮನ್ನಾ ಸಿಗುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 440(4); 1961ರ ಕಾಯ್ದೆಯಲ್ಲಿ ಸೆಕ್ಷನ್ 270AA(3A)).',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'ಕಡಿಮೆ ತೋರಿಸಿದ ಆದಾಯದ ತೆರಿಗೆ ಸೆಕ್ಷನ್ 439(12) ಪ್ರಕಾರ: ರಿಟರ್ನ್ ಆದಾಯ ಮತ್ತು ಕಡಿಮೆ ತೋರಿಸಿದ ಆದಾಯ ಸೇರಿಸಿ ತೆರಿಗೆ, ಕಳೆದು ರಿಟರ್ನ್ ಆದಾಯದ ತೆರಿಗೆ; ರಿಟರ್ನ್ ಇಲ್ಲದಿದ್ದರೆ ರಿಟರ್ನ್ ಆದಾಯದ ಬದಲು ಮೂಲ ವಿನಾಯಿತಿ ಮಿತಿ. ಆ ವರ್ಷದ ಸ್ಲ್ಯಾಬ್ ದರಗಳು ಮತ್ತು ಸೆಸ್ ಜೊತೆ, ಹಿರಿಯ ನಾಗರಿಕರಲ್ಲದ ನಿವಾಸಿ ವ್ಯಕ್ತಿಗೆ.',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'ಅಧಿಕಾರಿ ಪ್ರಾಮಾಣಿಕವಾಗಿ ವಿವರಿಸಲಾಗಿದೆ ಎಂದು ಒಪ್ಪುವ ಮೊತ್ತಗಳು, ಕೆಲವು ಅಂದಾಜುಗಳು ಮತ್ತು ಕೆಲವು ಟ್ರಾನ್ಸ್\u200cಫರ್ ಪ್ರೈಸಿಂಗ್ ಸೇರ್ಪಡೆಗಳು ಇದರಲ್ಲಿ ಸೇರುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 439(8)). ಈ ಪುಟ ಇಡೀ ವ್ಯತ್ಯಾಸ ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ; ನಿಜವಾದ ಮೊತ್ತವನ್ನು ಆದೇಶ ನಿರ್ಧರಿಸುತ್ತದೆ.',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'ತೆರಿಗೆ ವರ್ಷ $1 ರಿಂದ ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025 ಅನ್ವಯಿಸುತ್ತದೆ; ಅದಕ್ಕಿಂತ ಹಿಂದಿನ ವರ್ಷಗಳು ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 1961ರ ಅಡಿಯೇ ಇರುತ್ತವೆ.'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'ದಂಡ: $1$2$3. ಮನ್ನಾ ದಾರಿ: ಅದರ ಬದಲು $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'ದಂಡ: $1$2$3. ಮನ್ನಾ ದಾರಿ: ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ ಇಲ್ಲ'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'ದಂಡ: $1$2$3. ಮನ್ನಾ ದಾರಿ ಮುಚ್ಚಿದೆ'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 ರೊಳಗೆ ಮೌಲ್ಯಮಾಪನ ಅಧಿಕಾರಿಗೆ ಅರ್ಜಿ ಸಲ್ಲಿಸಿ (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, $3ರ ಸೆಕ್ಷನ್ $2).'),
    (r"^The last day to apply was " + D + r"\.$",
     'ಅರ್ಜಿಯ ಕೊನೆಯ ದಿನಾಂಕ $1 ಆಗಿತ್ತು.'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'ದಂಡ, ಆ ತೆರಿಗೆಯ $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'ದಂಡದ ಬದಲು ಹೆಚ್ಚುವರಿ ಆದಾಯ ತೆರಿಗೆ, ಆ ತೆರಿಗೆಯ $1'),
    (r"^Last day to apply: " + D + r"$",
     'ಅರ್ಜಿಯ ಕೊನೆಯ ದಿನಾಂಕ: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 439: ದಂಡ ಕಡಿಮೆ ತೋರಿಸಿದ ಆದಾಯದ ಮೇಲೆ ಕಟ್ಟಬೇಕಾದ ತೆರಿಗೆಯ $1 (ಉಪ ಸೆಕ್ಷನ್ (9)), ತಪ್ಪು ಮಾಹಿತಿ ಆದರೆ $2 (ಉಪ ಸೆಕ್ಷನ್ (10) ಮತ್ತು (11)).'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'ಸೆಕ್ಷನ್ 195(1)(b)ರ ಆದಾಯ ಸೆಕ್ಷನ್ 439(11)(g) ಪ್ರಕಾರ ತಪ್ಪು ಮಾಹಿತಿ, ಇದನ್ನು ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026 ಸೇರಿಸಿತು: ಹೆಚ್ಚುವರಿ ಆದಾಯ ತೆರಿಗೆ $1. ಇಲ್ಲಿ ಅದರ ತೆರಿಗೆ ಸೆಕ್ಷನ್ 195ರ ದರದಲ್ಲಿ, ಅದರ ಸರ್\u200cಚಾರ್ಜ್ ಮತ್ತು ಸೆಸ್ ಜೊತೆ.'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 1961ರ ಸೆಕ್ಷನ್ 270Aಯಲ್ಲೂ ಇದೇ $1 ಮತ್ತು $2 ದರಗಳು. ಈ ಪುಟಕ್ಕೆ ಆ ಪಠ್ಯ ಪರಿಶೀಲಿಸಲು ಆಗಲಿಲ್ಲ; ನಿಮ್ಮ ದಂಡದ ನೋಟಿಸ್\u200cನೊಂದಿಗೆ ದರ ಹೋಲಿಸಿ.'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'ಸೆಕ್ಷನ್ 270AA, ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026 $1 ರಿಂದ ಬದಲಿಸಿದಂತೆ: ಅದೇ ಷರತ್ತುಗಳು, ಸೆಕ್ಷನ್ 270A(9)ರ ತಪ್ಪು ಮಾಹಿತಿಗೆ $2 ಹೆಚ್ಚುವರಿ ಆದಾಯ ತೆರಿಗೆ.'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'ಹೊಸ ಸೆಕ್ಷನ್ 270AA $1 ರಿಂದ ಅನ್ವಯಿಸುತ್ತದೆ. ಅದಕ್ಕಿಂತ ಮೊದಲು ಸಿಕ್ಕ ಆದೇಶಕ್ಕೆ ಯಾವ ಪಠ್ಯ ಅನ್ವಯಿಸುತ್ತದೆ ಎಂದು ತೆರಿಗೆ ತಜ್ಞರನ್ನು ಕೇಳಿ.'),
]
