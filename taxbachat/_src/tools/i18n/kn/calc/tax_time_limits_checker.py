"""kn page kn/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='ತೆರಿಗೆ ನೋಟಿಸ್ ಕಾಲಮಿತಿ ಪರಿಶೀಲನೆ',
    title='ಆದಾಯ ತೆರಿಗೆ ನೋಟಿಸ್ ಕಾಲಮಿತಿಯೊಳಗೆ ಬಂತೇ? 2025ರ ಕಾಯ್ದೆಯ ಕಾಲಮಿತಿಗಳು' + " | " + C.SITE_NAME,
    desc='ಸೂಚನೆ, ಪರಿಶೀಲನಾ (scrutiny) ನೋಟಿಸ್, ಮರುನಿರ್ಧರಣೆ ನೋಟಿಸ್ ಅಥವಾ ತಿದ್ದುಪಡಿ ಕಾಲಮಿತಿಯೊಳಗೆ ಬಂತೇ ಎಂದು ನೋಡಿ: ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 270, 282 ಮತ್ತು 287.',
    blurb='ನೋಟಿಸ್ ಕಾಲಮಿತಿಯೊಳಗಿದೆಯೇ? ಸೂಚನೆ, ಪರಿಶೀಲನಾ ನೋಟಿಸ್, ಮರುನಿರ್ಧರಣೆ ನೋಟಿಸ್ ಮತ್ತು ತಿದ್ದುಪಡಿಯ ಕೊನೆಯ ದಿನಾಂಕ.',
    h1='ತೆರಿಗೆ ನೋಟಿಸ್ ಕಾಲಮಿತಿ ಪರಿಶೀಲನೆ',
    lede='ಸೂಚನೆ (intimation), ಪರಿಶೀಲನಾ (scrutiny) ನೋಟಿಸ್, ತಪ್ಪಿಹೋದ ಆದಾಯದ (escaped income) ನೋಟಿಸ್ ಅಥವಾ ತಿದ್ದುಪಡಿ ಆದೇಶ ಬಂದಿದೆಯೇ? ತೆರಿಗೆ ವರ್ಷ, ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ ದಿನಾಂಕ ಮತ್ತು ನೋಟಿಸ್\u200cನ ದಿನಾಂಕ ನಮೂದಿಸಿ. ಪ್ರತಿ ಹಂತಕ್ಕೆ ಕಾಯ್ದೆ ನೀಡುವ ಕೊನೆಯ ದಿನಾಂಕ, ಮತ್ತು ನಿಮ್ಮ ನೋಟಿಸ್ ಅದರೊಳಗೆ ಬಂತೇ ಎಂಬುದು ಕಾಣುತ್ತದೆ.',
    small='ತೆರಿಗೆ ವರ್ಷ 2026-27ರಿಂದ ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಕಾಲಮಿತಿಗಳನ್ನು ಲೆಕ್ಕ ಹಾಕುತ್ತದೆ. ಒಂದು ವರ್ಷದ ಕೊನೆಯಿಂದ ನಾಲ್ಕು ವರ್ಷ 31 ಮಾರ್ಚ್\u200cಗೆ, ನಾಲ್ಕು ವರ್ಷ ಮೂರು ತಿಂಗಳು 30 ಜೂನ್\u200cಗೆ ಮುಗಿಯುತ್ತದೆ ಎಂದು ತೆಗೆದುಕೊಂಡಿದೆ. ಇದು ಕಾಯ್ದೆಯ ನಮ್ಮ ಓದು, ನಿಮ್ಮ ಪ್ರಕರಣದ ತೀರ್ಪು ಅಲ್ಲ. ' + SHORT,
    secs=[
        ('ಕಾಲಮಿತಿಗಳು', [
            'ಪ್ರಕ್ರಿಯೆಯ ನಂತರದ ಸೂಚನೆ: ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ ಹಣಕಾಸು ವರ್ಷದ ಕೊನೆಯಿಂದ ಒಂಬತ್ತು ತಿಂಗಳು (ಸೆಕ್ಷನ್ 270(4); ಹಳೆಯ 143(1)). ಪರಿಶೀಲನಾ (scrutiny) ನೋಟಿಸ್: ಅದೇ ಹಣಕಾಸು ವರ್ಷದ ಕೊನೆಯಿಂದ ಮೂರು ತಿಂಗಳು (ಸೆಕ್ಷನ್ 270(9); ಹಳೆಯ 143(2)).',
            'ಕಾರಣ ಕೇಳುವ ನೋಟಿಸ್: ತೆರಿಗೆ ವರ್ಷದ ಕೊನೆಯಿಂದ ನಾಲ್ಕು ವರ್ಷ; ತಪ್ಪಿಹೋದ ಆದಾಯ ₹50 ಲಕ್ಷ ಅಥವಾ ಹೆಚ್ಚಿದ್ದರೆ ಆರು ವರ್ಷ (ಸೆಕ್ಷನ್ 282(2); ಹಳೆಯ 148A). ತಪ್ಪಿಹೋದ ಆದಾಯದ ನೋಟಿಸ್: ನಾಲ್ಕು ವರ್ಷ ಮೂರು ತಿಂಗಳು, ಅಥವಾ ₹50 ಲಕ್ಷ ಅಥವಾ ಹೆಚ್ಚಿದ್ದರೆ ಆರು ವರ್ಷ ಮೂರು ತಿಂಗಳು (ಸೆಕ್ಷನ್ 282(1); ಹಳೆಯ 148). ತೆರಿಗೆ ವರ್ಷದ ಕೊನೆಯಿಂದ ಒಂದು ವರ್ಷದೊಳಗೆ ಇವುಗಳಲ್ಲಿ ಯಾವ ನೋಟಿಸ್ ಸಹ ಇಲ್ಲ (ಸೆಕ್ಷನ್ 282(3)).',
            'ತಿದ್ದುಪಡಿ (rectification): ಆದೇಶ ಅಥವಾ ಸೂಚನೆ ಹೊರಡಿಸಿದ ಹಣಕಾಸು ವರ್ಷದ ಕೊನೆಯಿಂದ ನಾಲ್ಕು ವರ್ಷ (ಸೆಕ್ಷನ್ 287(8); ಹಳೆಯ 154).',
        ]),
        ('ನಂಬುವ ಮೊದಲು', [
            'ಈ ಪುಟ ತೆರಿಗೆ ವರ್ಷ 2026-27ರಿಂದ ಮುಂದಿನವುಗಳಿಗೆ. ಹಿಂದಿನ ವರ್ಷಗಳಿಗೆ ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 1961 ಮತ್ತು 2025ರ ಕಾಯ್ದೆಯ ಪರಿವರ್ತನಾ ನಿಯಮಗಳು (ಸೆಕ್ಷನ್ 536) ನಿರ್ಧರಿಸುತ್ತವೆ: ಚಾರ್ಟರ್ಡ್ ಅಕೌಂಟೆಂಟ್ ಬಳಿ ಪರಿಶೀಲಿಸಿ.',
            'ಮೇಲ್ಮನವಿ ಅಥವಾ ನ್ಯಾಯಾಲಯದ ಆದೇಶ, ಅಥವಾ ಅನುಮೋದನಾ ಸಮಿತಿಯ (Approving Panel) ನಿರ್ದೇಶನ ಜಾರಿಗೆ ತರಲು ನೋಟಿಸ್ ಯಾವಾಗ ಬೇಕಾದರೂ ಬರಬಹುದು (ಸೆಕ್ಷನ್ 283, ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026 ಬದಲಿಸಿದೆ).',
            'ಕೊನೆಯ ದಿನವನ್ನು ಹೇಗೆ ಎಣಿಸಬೇಕು, ನೋಟಿಸ್\u200cನ ಯಾವ ದಿನಾಂಕ ಲೆಕ್ಕಕ್ಕೆ, ತಡವಾಗಿ ಬಂದ ನೋಟಿಸ್ ಅಮಾನ್ಯವೇ ಎಂಬುದನ್ನು ನ್ಯಾಯಾಲಯಗಳು ನಿರ್ಧರಿಸುತ್ತವೆ. ದಿನಾಂಕ ಹತ್ತಿರವಿದ್ದರೆ ಚಾರ್ಟರ್ಡ್ ಅಕೌಂಟೆಂಟ್ ಅವರನ್ನು ಭೇಟಿ ಮಾಡಿ, ಉತ್ತರವನ್ನು ಮಾತ್ರ ಸಮಯಕ್ಕೆ ಕೊಡಿ.',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'ತೆರಿಗೆ ವರ್ಷ ಮತ್ತು ನಿಮ್ಮ ರಿಟರ್ನ್',
    'Before 2026-27':
        '2026-27ಕ್ಕಿಂತ ಮೊದಲು',
    'The year the income was earned':
        'ಆದಾಯ ಗಳಿಸಿದ ವರ್ಷ',
    'Date you filed the return':
        'ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ ದಿನಾಂಕ',
    'Blank if you have not filed':
        'ಸಲ್ಲಿಸದಿದ್ದರೆ ಖಾಲಿ ಬಿಡಿ',
    'The notice or order':
        'ನೋಟಿಸ್ ಅಥವಾ ಆದೇಶ',
    'What did you get?':
        'ನಿಮಗೆ ಏನು ಬಂತು?',
    'Nothing yet: show the dates':
        'ಇನ್ನೂ ಏನೂ ಇಲ್ಲ: ದಿನಾಂಕಗಳನ್ನು ತೋರಿಸಿ',
    'Intimation after processing (section 270(1))':
        'ಪ್ರಕ್ರಿಯೆಯ ನಂತರದ ಸೂಚನೆ (ಸೆಕ್ಷನ್ 270(1))',
    'Scrutiny notice (section 270(8))':
        'ಪರಿಶೀಲನಾ (scrutiny) ನೋಟಿಸ್ (ಸೆಕ್ಷನ್ 270(8))',
    'Notice to show cause (section 281)':
        'ಕಾರಣ ಕೇಳುವ ನೋಟಿಸ್ (ಸೆಕ್ಷನ್ 281)',
    'Notice about escaped income (section 280)':
        'ತಪ್ಪಿಹೋದ ಆದಾಯದ ನೋಟಿಸ್ (ಸೆಕ್ಷನ್ 280)',
    'Rectification order (section 287)':
        'ತಿದ್ದುಪಡಿ (rectification) ಆದೇಶ (ಸೆಕ್ಷನ್ 287)',
    'Date on the notice or order':
        'ನೋಟಿಸ್ ಅಥವಾ ಆದೇಶದ ದಿನಾಂಕ',
    'For a scrutiny notice, the date it was served on you':
        'ಪರಿಶೀಲನಾ ನೋಟಿಸ್\u200cಗೆ, ಅದು ನಿಮಗೆ ತಲುಪಿದ ದಿನಾಂಕ',
    'Escaped income named in the notice':
        'ನೋಟಿಸ್\u200cನಲ್ಲಿ ಹೇಳಿದ ತಪ್ಪಿಹೋದ ಆದಾಯ',
    'Blank if the notice does not say':
        'ನೋಟಿಸ್\u200cನಲ್ಲಿ ಇಲ್ಲದಿದ್ದರೆ ಖಾಲಿ ಬಿಡಿ',
    'Rectification':
        'ತಿದ್ದುಪಡಿ (rectification)',
    'Date of the order or intimation being corrected':
        'ತಿದ್ದುಪಡಿಯಾಗುತ್ತಿರುವ ಆದೇಶ ಅಥವಾ ಸೂಚನೆಯ ದಿನಾಂಕ',
    'Only for a rectification order':
        'ತಿದ್ದುಪಡಿ ಆದೇಶಕ್ಕೆ ಮಾತ್ರ',
    'Time limits':
        'ಕಾಲಮಿತಿಗಳು',
    'Pick the tax year to see the time limits.':
        'ಕಾಲಮಿತಿಗಳನ್ನು ನೋಡಲು ತೆರಿಗೆ ವರ್ಷ ಆರಿಸಿ.',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'ಈ ಪುಟ ತೆರಿಗೆ ವರ್ಷ 2026-27ರಿಂದ ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಕಾಲಮಿತಿಗಳನ್ನು ಲೆಕ್ಕ ಹಾಕುತ್ತದೆ. ಹಿಂದಿನ ವರ್ಷಕ್ಕೆ ಹಳೆಯ ಕಾಯ್ದೆಯ ಕಾಲಮಿತಿಗಳು ಮತ್ತು 2025ರ ಕಾಯ್ದೆಯ ಪರಿವರ್ತನಾ ನಿಯಮಗಳು (ಸೆಕ್ಷನ್ 536) ನಿರ್ಧರಿಸುತ್ತವೆ: ಚಾರ್ಟರ್ಡ್ ಅಕೌಂಟೆಂಟ್ ಬಳಿ ಪರಿಶೀಲಿಸಿ.',
    'Pick the tax year.':
        'ತೆರಿಗೆ ವರ್ಷ ಆರಿಸಿ.',
    'Check the dates.':
        'ದಿನಾಂಕಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.',
    'Amounts can’t be below zero.':
        'ಮೊತ್ತಗಳು ಸೊನ್ನೆಗಿಂತ ಕಡಿಮೆ ಇರುವಂತಿಲ್ಲ.',
    'Check the filing date: a return is filed after its tax year ends.':
        'ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ ದಿನಾಂಕ ಪರಿಶೀಲಿಸಿ: ತೆರಿಗೆ ವರ್ಷ ಮುಗಿದ ನಂತರವೇ ರಿಟರ್ನ್ ಸಲ್ಲಿಸಲಾಗುತ್ತದೆ.',
    'Enter the date on the notice or order.':
        'ನೋಟಿಸ್ ಅಥವಾ ಆದೇಶದ ದಿನಾಂಕ ನಮೂದಿಸಿ.',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ ದಿನಾಂಕ ನಮೂದಿಸಿ: ಸೂಚನೆ ಮತ್ತು ಪರಿಶೀಲನಾ ನೋಟಿಸ್\u200cನ ಕಾಲಮಿತಿ ಅಲ್ಲಿಂದಲೇ ಎಣಿಕೆ.',
    'Enter the date of the order or intimation being corrected.':
        'ತಿದ್ದುಪಡಿಯಾಗುತ್ತಿರುವ ಆದೇಶ ಅಥವಾ ಸೂಚನೆಯ ದಿನಾಂಕ ನಮೂದಿಸಿ.',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'ದಿನಾಂಕಗಳನ್ನು ಪರಿಶೀಲಿಸಿ: ನೋಟಿಸ್ ರಿಟರ್ನ್ ನಂತರ ಬರುತ್ತದೆ, ತಿದ್ದುಪಡಿ ಅದು ತಿದ್ದುವ ಆದೇಶದ ನಂತರ ಬರುತ್ತದೆ.',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'ಸೆಕ್ಷನ್ 270(4): ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ ಹಣಕಾಸು ವರ್ಷದ ಕೊನೆಯಿಂದ ಒಂಬತ್ತು ತಿಂಗಳ ನಂತರ ಯಾವ ಸೂಚನೆಯೂ ಇಲ್ಲ.',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'ಸೆಕ್ಷನ್ 270(9): ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ ಹಣಕಾಸು ವರ್ಷದ ಕೊನೆಯಿಂದ ಮೂರು ತಿಂಗಳ ನಂತರ ಯಾವ ಪರಿಶೀಲನಾ ನೋಟಿಸ್ ಸಹ ಇಲ್ಲ.',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'ಸೆಕ್ಷನ್ 287(8): ತಿದ್ದುಪಡಿಯಾಗುತ್ತಿರುವ ಆದೇಶ ಅಥವಾ ಸೂಚನೆಯ ಹಣಕಾಸು ವರ್ಷದ ಕೊನೆಯಿಂದ ನಾಲ್ಕು ವರ್ಷಗಳ ನಂತರ ಯಾವ ತಿದ್ದುಪಡಿಯೂ ಇಲ್ಲ.',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'ಪ್ರತಿ ಹಂತದ ಕೊನೆಯ ದಿನಾಂಕ, ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025 ನಿಗದಿಪಡಿಸಿದಂತೆ.',
    'Days to spare':
        'ಉಳಿದ ದಿನಗಳು',
    'Days after the last date':
        'ಕೊನೆಯ ದಿನಾಂಕದ ನಂತರದ ದಿನಗಳು',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'ನೋಟಿಸ್ ನಿಮ್ಮ ರಿಟರ್ನ್\u200cಗೆ ನೀಡಬಹುದಾದ ಅತಿ ಮುಂಚಿನ ದಿನಾಂಕ (ಸೆಕ್ಷನ್ 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'ನೋಟಿಸ್ ನಿಮ್ಮ ರಿಟರ್ನ್\u200cಗೆ ನೀಡಬಹುದಾದ ಅತಿ ತಡವಾದ ದಿನಾಂಕ (ಸೆಕ್ಷನ್ 280(1)(c))',
    'Needs the filing date':
        'ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ ದಿನಾಂಕ ಬೇಕು',
    'Intimation after processing, last date (section 270(4))':
        'ಪ್ರಕ್ರಿಯೆಯ ನಂತರದ ಸೂಚನೆ, ಕೊನೆಯ ದಿನಾಂಕ (ಸೆಕ್ಷನ್ 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'ಪರಿಶೀಲನಾ ನೋಟಿಸ್, ಕೊನೆಯ ದಿನಾಂಕ (ಸೆಕ್ಷನ್ 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'ಕಾರಣ ಕೇಳುವ ಅಥವಾ ತಪ್ಪಿಹೋದ ಆದಾಯದ ನೋಟಿಸ್, ಇದಕ್ಕಿಂತ ಮೊದಲು ಅಲ್ಲ (ಸೆಕ್ಷನ್ 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'ಕಾರಣ ಕೇಳುವ ನೋಟಿಸ್, ಕೊನೆಯ ದಿನಾಂಕ (ಸೆಕ್ಷನ್ 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'ಕಾರಣ ಕೇಳುವ ನೋಟಿಸ್, ದೊಡ್ಡ ತಪ್ಪಿಹೋದ ಆದಾಯ (ಸೆಕ್ಷನ್ 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'ತಪ್ಪಿಹೋದ ಆದಾಯದ ನೋಟಿಸ್, ಕೊನೆಯ ದಿನಾಂಕ (ಸೆಕ್ಷನ್ 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'ತಪ್ಪಿಹೋದ ಆದಾಯದ ನೋಟಿಸ್, ದೊಡ್ಡ ತಪ್ಪಿಹೋದ ಆದಾಯ (ಸೆಕ್ಷನ್ 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'ತಿದ್ದುಪಡಿ, ಕೊನೆಯ ದಿನಾಂಕ (ಸೆಕ್ಷನ್ 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ ದಿನಾಂಕವಿಲ್ಲದೆ ಸೂಚನೆ ಮತ್ತು ಪರಿಶೀಲನಾ ನೋಟಿಸ್\u200cನ ಕಾಲಮಿತಿ ಲೆಕ್ಕ ಹಾಕಲು ಆಗದು.',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'ಮೇಲ್ಮನವಿ ಅಥವಾ ನ್ಯಾಯಾಲಯದ ಆದೇಶ, ಅಥವಾ ಅನುಮೋದನಾ ಸಮಿತಿಯ (Approving Panel) ನಿರ್ದೇಶನ ಜಾರಿಗೆ ತರಲು ನೋಟಿಸ್ ನಂತರವೂ ಬರಬಹುದು (ಸೆಕ್ಷನ್ 283, ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026 ಬದಲಿಸಿದೆ).',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'ನೋಟಿಸ್ ಅಥವಾ ಆದೇಶ ಕಾಲಮಿತಿಯ ಹೊರಗೆ ಬಂದಿದ್ದರೆ, ಉತ್ತರದಲ್ಲಿ ಅದನ್ನು ಬರೆಯಿರಿ, ಚಾರ್ಟರ್ಡ್ ಅಕೌಂಟೆಂಟ್ ಅವರಿಗೆ ತೋರಿಸಿ: ಈ ಪುಟ ಕಾಯ್ದೆಯ ಓದು, ನಿಮ್ಮ ಪ್ರಕರಣದ ತೀರ್ಪು ಅಲ್ಲ.',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'ಕಾಯ್ದೆಯ ನಮ್ಮ ಓದಿನಂತೆ ಎಣಿಸಲಾಗಿದೆ: ತೆರಿಗೆ ವರ್ಷದ ಕೊನೆಯಿಂದ ನಾಲ್ಕು ವರ್ಷ 31 ಮಾರ್ಚ್\u200cಗೆ, ನಾಲ್ಕು ವರ್ಷ ಮೂರು ತಿಂಗಳು 30 ಜೂನ್\u200cಗೆ ಮುಗಿಯುತ್ತವೆ. ಪರಿಶೀಲನಾ ನೋಟಿಸ್\u200cಗೆ ಕಾಯ್ದೆ ಅದು ನಿಮಗೆ ತಲುಪಿದ ದಿನವನ್ನು ಎಣಿಸುತ್ತದೆ; ಉಳಿದವುಗಳಿಗೆ ಅದು ಹೊರಡಿಸಿದ ದಿನವನ್ನು.',
    'Value':
        'ಮೌಲ್ಯ',
    'Notice explainer':
        'ನೋಟಿಸ್ ವಿವರಣೆ',
    'Appeal deadline and fee calculator':
        'ಮೇಲ್ಮನವಿ ಕೊನೆಯ ದಿನಾಂಕ ಮತ್ತು ಶುಲ್ಕ',
    'Intimation checker':
        'ಸೂಚನೆ (intimation) ಪರಿಶೀಲನೆ',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'ತೆರಿಗೆ ವರ್ಷ $1$2$3ರ ಕಾಲಮಿತಿಗಳು'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'ಕಾಲಮಿತಿಯೊಳಗೆ, ಅದು $1$2$3ರವರೆಗೆ'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'ಕಾಲಮಿತಿಯ ನಂತರ, ಅದು $1$2$3ರಂದು ಮುಗಿಯಿತು'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'ತಪ್ಪಿಹೋದ ಆದಾಯ $1$2$3 ಅಥವಾ ಹೆಚ್ಚಿದ್ದರೆ ಮಾತ್ರ ಸಮಯಕ್ಕೆ'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'ಕಾಯ್ದೆ ಅನುಮತಿಸುವುದಕ್ಕಿಂತ ಮೊದಲು: $1$2$3ಕ್ಕಿಂತ ಮೊದಲು ಅಲ್ಲ'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'ಸೆಕ್ಷನ್ 282(2): ತೆರಿಗೆ ವರ್ಷದ ಕೊನೆಯಿಂದ ನಾಲ್ಕು ವರ್ಷ, ಅಥವಾ ತಪ್ಪಿಹೋದ ಆದಾಯ $1 ಅಥವಾ ಹೆಚ್ಚಿದ್ದರೆ ಆರು ವರ್ಷ.'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'ಸೆಕ್ಷನ್ 282(1): ತೆರಿಗೆ ವರ್ಷದ ಕೊನೆಯಿಂದ ನಾಲ್ಕು ವರ್ಷ ಮೂರು ತಿಂಗಳು, ಅಥವಾ ತಪ್ಪಿಹೋದ ಆದಾಯ $1 ಅಥವಾ ಹೆಚ್ಚಿದ್ದರೆ ಆರು ವರ್ಷ ಮೂರು ತಿಂಗಳು.'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'ದೊಡ್ಡ ತಪ್ಪಿಹೋದ ಆದಾಯ ಎಂದರೆ $1 ಅಥವಾ ಹೆಚ್ಚು (ಸೆಕ್ಷನ್ 282(1)(b) ಮತ್ತು (2)(b)). ಸೆಕ್ಷನ್ 280ರ ನೋಟಿಸ್\u200cಗೆ ಅಧಿಕಾರಿಯ ಬಳಿ ಅದನ್ನು ತೋರಿಸುವ ಲೆಕ್ಕಪುಸ್ತಕ, ದಾಖಲೆ ಅಥವಾ ಸಾಕ್ಷ್ಯವೂ ಇರಬೇಕು.'),
    ('^(\\d+) days?$',
     '$1 ದಿನ'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
