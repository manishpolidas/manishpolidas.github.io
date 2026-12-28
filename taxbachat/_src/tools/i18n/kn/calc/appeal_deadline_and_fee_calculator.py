"""kn page kn/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ಮೇಲ್ಮನವಿ ಕೊನೆಯ ದಿನಾಂಕ ಮತ್ತು ಶುಲ್ಕ',
    title='ಆದಾಯ ತೆರಿಗೆ ಮೇಲ್ಮನವಿ ಕೊನೆಯ ದಿನಾಂಕ ಮತ್ತು ಶುಲ್ಕ: ಆಯುಕ್ತರು (ಮೇಲ್ಮನವಿ), ನ್ಯಾಯಮಂಡಳಿ' + " | " + C.SITE_NAME,
    desc='ಆದಾಯ ತೆರಿಗೆ ಆದೇಶದ ವಿರುದ್ಧ ಮೇಲ್ಮನವಿಯ ಕೊನೆಯ ದಿನಾಂಕ, ಶುಲ್ಕ, ಫಾರ್ಮ್ (Form 35 / 99 ಅಥವಾ Form 36 / 115) ಮತ್ತು ಮೊದಲು ಕಟ್ಟಬೇಕಾದ ತೆರಿಗೆ, ಸೆಕ್ಷನ್ 358, 362 ಪ್ರಕಾರ.',
    blurb='ಆದಾಯ ತೆರಿಗೆ ಆದೇಶದ ವಿರುದ್ಧ ಮೇಲ್ಮನವಿಯ ಕೊನೆಯ ದಿನಾಂಕ, ಶುಲ್ಕ, ಫಾರ್ಮ್, ಮೊದಲು ಕಟ್ಟಬೇಕಾದ ತೆರಿಗೆ.',
    h1='ಮೇಲ್ಮನವಿ ಕೊನೆಯ ದಿನಾಂಕ ಮತ್ತು ಶುಲ್ಕ',
    lede='ತೆರಿಗೆ ನಿರ್ಧರಣೆ, ದಂಡ ಅಥವಾ ಬೇರೆ ಆದೇಶ ತಪ್ಪು ಎನಿಸುತ್ತಿದೆಯೇ? ಅದು ನಿಮಗೆ ತಲುಪಿದ ದಿನಾಂಕ ನಮೂದಿಸಿ. ಮೇಲ್ಮನವಿಯ ಕೊನೆಯ ದಿನಾಂಕ, ಶುಲ್ಕ, ಫಾರ್ಮ್, ಮೊದಲ ಮೇಲ್ಮನವಿಗೆ ಮುನ್ನ ಕಟ್ಟಬೇಕಾದ ತೆರಿಗೆ, ತಿದ್ದುಪಡಿ (rectification) ಸುಲಭವೇ ಎಂಬುದು ಕಾಣುತ್ತದೆ.',
    small='ಮೂವತ್ತು ದಿನಗಳನ್ನು ಆದೇಶ ತಲುಪಿದ ಮರುದಿನದಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ, ಸಾಮಾನ್ಯವಾಗಿ ಮಾಡುವಂತೆ; ರಜೆಯಂದು ಬೀಳುವ ಕೊನೆಯ ದಿನವನ್ನು ಮುಂದೂಡುವುದಿಲ್ಲ. ಇದು ಕಾಲಮಿತಿಗಳ ಮಾರ್ಗದರ್ಶಿ, ನಿಮ್ಮ ಪ್ರಕರಣದ ತೀರ್ಪು ಅಲ್ಲ. ' + SHORT,
    secs=[
        ('ಕಾಲಮಿತಿ, ಶುಲ್ಕ ಮತ್ತು ಫಾರ್ಮ್', [
            'ಮೊದಲ ಮೇಲ್ಮನವಿ: ಆಯುಕ್ತರು (ಮೇಲ್ಮನವಿ) ಅಥವಾ ಜಂಟಿ ಆಯುಕ್ತರು (ಮೇಲ್ಮನವಿ) ಬಳಿ Form 35 / 99 (ನಿಯಮ 167), ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್\u200cನಲ್ಲಿ, ಬೇಡಿಕೆ ನೋಟಿಸ್ ಅಥವಾ ಆದೇಶ ತಲುಪಿದ 30 ದಿನಗಳೊಳಗೆ (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 358(3); ಹಳೆಯ 249). ಶುಲ್ಕ (ಸೆಕ್ಷನ್ 358(2)): ಒಟ್ಟು ಆದಾಯ ₹1,00,000 ವರೆಗೆ ₹250, ₹2,00,000 ವರೆಗೆ ₹500, ಮೇಲೆ ₹1,000; ಒಟ್ಟು ಆದಾಯದ ಬಗ್ಗೆ ಅಲ್ಲದಿದ್ದರೆ ₹250.',
            'ಮೇಲ್ಮನವಿ ನ್ಯಾಯಮಂಡಳಿ: Form 36 / 115 (ನಿಯಮ 193), ಆದೇಶ ತಲುಪಿದ ತಿಂಗಳ ಕೊನೆಯಿಂದ ಎರಡು ತಿಂಗಳೊಳಗೆ (ಸೆಕ್ಷನ್ 362(3); ಹಳೆಯ 253). ಶುಲ್ಕ (ಸೆಕ್ಷನ್ 362(6)): ₹500, ₹1,500, ಅಥವಾ ನಿರ್ಧರಿತ ಆದಾಯದ 1%, ಗರಿಷ್ಠ ₹10,000; ಇತರ ಸಂದರ್ಭಗಳಲ್ಲಿ ₹500. ತಡವಾದ ಮೇಲ್ಮನವಿ ಸಾಕಷ್ಟು ಕಾರಣವಿದ್ದರೆ ಮಾತ್ರ ಸ್ವೀಕೃತ (ಸೆಕ್ಷನ್ 358(5), 362(5)).',
        ]),
        ('ಮೊದಲು ತೆರಿಗೆ ಕಟ್ಟಿ, ಮನ್ನಾ ಅರ್ಜಿ', [
            'ನಿಮ್ಮ ರಿಟರ್ನ್ ಆದಾಯದ ತೆರಿಗೆ ಕಟ್ಟಿದ್ದರೆ ಮಾತ್ರ ಮೊದಲ ಮೇಲ್ಮನವಿ ಸ್ವೀಕೃತ (ಸೆಕ್ಷನ್ 358(6)(a)); ರಿಟರ್ನ್ ಇಲ್ಲದಿದ್ದರೆ ಬಾಕಿ ಮುಂಗಡ ತೆರಿಗೆಗೆ ಸಮಾನ ಮೊತ್ತ, ಇದಕ್ಕೆ ಆಯುಕ್ತರು (ಮೇಲ್ಮನವಿ) ವಿನಾಯಿತಿ ನೀಡಬಹುದು (ಸೆಕ್ಷನ್ 358(7)).',
            'ಸೆಕ್ಷನ್ 440ರ ಅಡಿ ಮೇಲ್ಮನವಿಯ ಬದಲು ದಂಡ ಮನ್ನಾ ಕೇಳಬಹುದು (ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026 ಸೆಕ್ಷನ್ 440 ಬದಲಿಸಿದೆ). ತಿರಸ್ಕೃತವಾದರೆ ಅರ್ಜಿಯಿಂದ ತಿರಸ್ಕಾರದವರೆಗಿನ ದಿನಗಳನ್ನು ಮೂವತ್ತು ದಿನಗಳಲ್ಲಿ ಎಣಿಸುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 358(4)); ಒಪ್ಪಿದರೆ ಮೇಲ್ಮನವಿ ಸಾಧ್ಯವಿಲ್ಲ. ಈ ನಿರ್ಧಾರವನ್ನು ಚಾರ್ಟರ್ಡ್ ಅಕೌಂಟೆಂಟ್ ಜೊತೆ ತೆಗೆದುಕೊಳ್ಳಿ.',
        ]),
        ('ತಿದ್ದುಪಡಿಯೋ, ಮೇಲ್ಮನವಿಯೋ?', [
            'ತಿದ್ದುಪಡಿ (rectification) (ಸೆಕ್ಷನ್ 287, ಹಳೆಯ 154) ದಾಖಲೆಯಲ್ಲಿನ ಸ್ಪಷ್ಟ ತಪ್ಪನ್ನು ಸರಿಪಡಿಸುತ್ತದೆ, ಉದಾ. ಬಿಟ್ಟುಹೋದ TDS ಕ್ರೆಡಿಟ್. ಶುಲ್ಕವಿಲ್ಲ; ಆದೇಶದ ಆರ್ಥಿಕ ವರ್ಷದ ಕೊನೆಯಿಂದ ನಾಲ್ಕು ವರ್ಷಗಳವರೆಗೆ ಕೇಳಬಹುದು (ಸೆಕ್ಷನ್ 287(8)).',
            'ಮೇಲ್ಮನವಿ ಭಿನ್ನಾಭಿಪ್ರಾಯಕ್ಕಾಗಿ. ನಮ್ಮ ತಿಳುವಳಿಕೆಯಂತೆ ತಿದ್ದುಪಡಿ ಕೇಳಿದರೆ ಮೇಲ್ಮನವಿ ಅವಧಿ ನಿಲ್ಲುವುದಿಲ್ಲ, ಹೀಗಾಗಿ ಬೇಕಾದರೆ ಸಮಯಕ್ಕೆ ಮೇಲ್ಮನವಿಯನ್ನೂ ಸಲ್ಲಿಸಿ.',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ಆದೇಶ',
    'Where does the appeal go?':
        'ಮೇಲ್ಮನವಿ ಎಲ್ಲಿಗೆ ಹೋಗುತ್ತದೆ?',
    'Commissioner (Appeals)':
        'ಆಯುಕ್ತರು (ಮೇಲ್ಮನವಿ)',
    'Appellate Tribunal':
        'ಮೇಲ್ಮನವಿ ನ್ಯಾಯಮಂಡಳಿ',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿಯ (Assessing Officer) ಆದೇಶದ ವಿರುದ್ಧ ಮೊದಲ ಮೇಲ್ಮನವಿ ಆಯುಕ್ತರು (ಮೇಲ್ಮನವಿ) ಅಥವಾ ಜಂಟಿ ಆಯುಕ್ತರು (ಮೇಲ್ಮನವಿ) ಬಳಿ ಹೋಗುತ್ತದೆ. ಅವರ ಆದೇಶದ ವಿರುದ್ಧ ಮೇಲ್ಮನವಿ ಮೇಲ್ಮನವಿ ನ್ಯಾಯಮಂಡಳಿಗೆ ಹೋಗುತ್ತದೆ.',
    'What is the order?':
        'ಆದೇಶ ಯಾವ ಬಗೆಯದು?',
    'Assessment or reassessment':
        'ತೆರಿಗೆ ನಿರ್ಧರಣೆ ಅಥವಾ ಮರುನಿರ್ಧರಣೆ',
    'Penalty order':
        'ದಂಡದ ಆದೇಶ',
    'Intimation that changed your return':
        'ನಿಮ್ಮ ರಿಟರ್ನ್ ಬದಲಿಸಿದ ಸೂಚನೆ',
    'Rectification order':
        'ತಿದ್ದುಪಡಿ (rectification) ಆದೇಶ',
    'TDS or TCS order':
        'TDS ಅಥವಾ TCS ಆದೇಶ',
    'Other order':
        'ಬೇರೆ ಆದೇಶ',
    'Used for an appeal to the Commissioner (Appeals)':
        'ಆಯುಕ್ತರು (ಮೇಲ್ಮನವಿ) ಬಳಿಯ ಮೇಲ್ಮನವಿಗೆ ಬಳಸಲಾಗುತ್ತದೆ',
    'Date you received it':
        'ನಿಮಗೆ ತಲುಪಿದ ದಿನಾಂಕ',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'ನಿರ್ಧರಣೆ ಅಥವಾ ದಂಡಕ್ಕೆ, ಬೇಡಿಕೆ ನೋಟಿಸ್ (notice of demand) ತಲುಪಿದ ದಿನಾಂಕ; ಬೇರೆ ಆದೇಶಕ್ಕೆ, ಆದೇಶ ತಲುಪಿದ ದಿನಾಂಕ',
    'Check as on':
        'ಈ ದಿನಾಂಕಕ್ಕೆ ಪರಿಶೀಲಿಸಿ',
    'Blank is today':
        'ಖಾಲಿ ಬಿಟ್ಟರೆ ಇಂದು',
    'Fee':
        'ಶುಲ್ಕ',
    'Total income in the order':
        'ಆದೇಶದಲ್ಲಿನ ಒಟ್ಟು ಆದಾಯ',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿ ಲೆಕ್ಕ ಹಾಕಿದಂತೆ. ಮೇಲ್ಮನವಿ ಒಟ್ಟು ಆದಾಯದ ಬಗ್ಗೆ ಅಲ್ಲದಿದ್ದರೆ ಖಾಲಿ ಬಿಡಿ',
    'Tax to pay before a first appeal':
        'ಮೊದಲ ಮೇಲ್ಮನವಿಗೆ ಮುನ್ನ ಕಟ್ಟಬೇಕಾದ ತೆರಿಗೆ',
    'Did you file a return for that year?':
        'ಆ ವರ್ಷದ ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ್ದೀರಾ?',
    'Tax due on the income in your return':
        'ನಿಮ್ಮ ರಿಟರ್ನ್\u200cನ ಆದಾಯದ ಮೇಲೆ ಕಟ್ಟಬೇಕಾದ ತೆರಿಗೆ',
    'Tax on the income you returned, before TDS and other payments':
        'ನೀವು ತೋರಿಸಿದ ಆದಾಯದ ಮೇಲಿನ ತೆರಿಗೆ, TDS ಮತ್ತು ಇತರ ಪಾವತಿಗಳ ಮೊದಲು',
    'Tax already paid for that year':
        'ಆ ವರ್ಷಕ್ಕೆ ಈಗಾಗಲೇ ಕಟ್ಟಿದ ತೆರಿಗೆ',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, ಮುಂಗಡ ತೆರಿಗೆ ಮತ್ತು ಸ್ವಯಂ ನಿರ್ಧರಣಾ ತೆರಿಗೆ',
    'Waiver application (section 440)':
        'ಮನ್ನಾ ಅರ್ಜಿ (ಸೆಕ್ಷನ್ 440)',
    'Date you applied for the waiver':
        'ಮನ್ನಾಗೆ ಅರ್ಜಿ ಹಾಕಿದ ದಿನಾಂಕ',
    'Date the rejection reached you':
        'ತಿರಸ್ಕಾರ ತಲುಪಿದ ದಿನಾಂಕ',
    'Blank if there is no decision yet':
        'ಇನ್ನೂ ನಿರ್ಧಾರ ಬರದಿದ್ದರೆ ಖಾಲಿ ಬಿಡಿ',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿಗೆ ದಂಡ ಮನ್ನಾ ಅರ್ಜಿ ಹಾಕಿದ್ದರೆ ಮಾತ್ರ',
    'Your appeal':
        'ನಿಮ್ಮ ಮೇಲ್ಮನವಿ',
    'Enter the date you received the order.':
        'ಆದೇಶ ತಲುಪಿದ ದಿನಾಂಕ ನಮೂದಿಸಿ.',
    'Check the dates.':
        'ದಿನಾಂಕಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.',
    'Enter the date you applied for the waiver as well.':
        'ಮನ್ನಾ ಅರ್ಜಿಯ ದಿನಾಂಕವನ್ನೂ ನಮೂದಿಸಿ.',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'ದಿನಾಂಕಗಳನ್ನು ಪರಿಶೀಲಿಸಿ: ಮನ್ನಾ ಅರ್ಜಿ ಆದೇಶದ ನಂತರ, ತಿರಸ್ಕಾರ ಅರ್ಜಿಯ ನಂತರ ಬರುತ್ತದೆ.',
    'Amounts can’t be below zero.':
        'ಮೊತ್ತಗಳು ಸೊನ್ನೆಗಿಂತ ಕಡಿಮೆ ಇರುವಂತಿಲ್ಲ.',
    'Appeal not about total income':
        'ಮೇಲ್ಮನವಿ ಒಟ್ಟು ಆದಾಯದ ಬಗ್ಗೆ ಅಲ್ಲ',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'ನಿಮ್ಮ ಮನ್ನಾ ಅರ್ಜಿ ಮೂವತ್ತು ದಿನ ಮುಗಿದ ನಂತರ ಹಾಕಲಾಗಿದೆ, ಹೀಗಾಗಿ ಯಾವ ಸಮಯವೂ ಹೊರಗಿಡಲ್ಪಡುವುದಿಲ್ಲ.',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'ಸೆಕ್ಷನ್ 440ರ ಮನ್ನಾ ಅರ್ಜಿ ನಿರ್ಧರಣೆ ಅಥವಾ ದಂಡದ ಆದೇಶಕ್ಕೆ ಮಾತ್ರ ಸಮಯ ನಿಲ್ಲಿಸುತ್ತದೆ, ಹೀಗಾಗಿ ಅದರ ದಿನಾಂಕಗಳನ್ನು ಇಲ್ಲಿ ಬಳಸಿಲ್ಲ.',
    'Time paused while your waiver application is pending':
        'ಮನ್ನಾ ಅರ್ಜಿ ಬಾಕಿ ಇರುವವರೆಗೆ ಸಮಯ ನಿಂತಿದೆ',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'ಅರ್ಜಿ ತಿರಸ್ಕೃತವಾದರೆ, ತಿರಸ್ಕಾರ ತಲುಪಿದ ಮರುದಿನದಿಂದ ಉಳಿದ ದಿನಗಳು ಮತ್ತೆ ಎಣಿಕೆಯಾಗುತ್ತವೆ (ಸೆಕ್ಷನ್ 358(4)).',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್\u200cನಲ್ಲಿ ಆಯುಕ್ತರು (ಮೇಲ್ಮನವಿ) ಬಳಿ Form 35 / 99 ಸಲ್ಲಿಸಿ.',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'ಮೇಲ್ಮನವಿ ನ್ಯಾಯಮಂಡಳಿಗೆ Form 36 / 115 ಸಲ್ಲಿಸಿ.',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'ವಿಳಂಬ ಕ್ಷಮಿಸುವ ವಿನಂತಿಯೊಂದಿಗೆ ಈಗಲೂ ಮೇಲ್ಮನವಿ ಸಲ್ಲಿಸಬಹುದು. ಸಾಕಷ್ಟು ಕಾರಣ ಇದ್ದರೆ ಮಾತ್ರ ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 358(5)).',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'ವಿಳಂಬ ಕ್ಷಮಿಸುವ ವಿನಂತಿಯೊಂದಿಗೆ ಈಗಲೂ ಮೇಲ್ಮನವಿ ಸಲ್ಲಿಸಬಹುದು. ಸಾಕಷ್ಟು ಕಾರಣ ಇದ್ದರೆ ಮಾತ್ರ ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 362(5)).',
    'Appeal to':
        'ಮೇಲ್ಮನವಿ ಯಾರಿಗೆ',
    'Form':
        'ಫಾರ್ಮ್',
    'Time limit':
        'ಕಾಲಮಿತಿ',
    '30 days, section 358(3)':
        '30 ದಿನ, ಸೆಕ್ಷನ್ 358(3)',
    'Two months, section 362(3)':
        'ಎರಡು ತಿಂಗಳು, ಸೆಕ್ಷನ್ 362(3)',
    'Days left once the rejection reaches you':
        'ತಿರಸ್ಕಾರ ತಲುಪಿದ ನಂತರ ಉಳಿಯುವ ದಿನಗಳು',
    'Last date':
        'ಕೊನೆಯ ದಿನಾಂಕ',
    'Days left':
        'ಉಳಿದ ದಿನಗಳು',
    'Days late':
        'ತಡವಾದ ದಿನಗಳು',
    'Waiver application days left out (section 358(4))':
        'ಮನ್ನಾ ಅರ್ಜಿಯಿಂದ ಹೊರಗಿಟ್ಟ ದಿನಗಳು (ಸೆಕ್ಷನ್ 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'ಮನ್ನಾ ಅರ್ಜಿಯ ಕೊನೆಯ ದಿನಾಂಕ (ಸೆಕ್ಷನ್ 440(2))',
    'Appeal fee':
        'ಮೇಲ್ಮನವಿ ಶುಲ್ಕ',
    'Pay before filing (section 358(6))':
        'ಮೇಲ್ಮನವಿಗೆ ಮುನ್ನ ಕಟ್ಟಿ (ಸೆಕ್ಷನ್ 358(6))',
    'Advance tax due':
        'ಬಾಕಿ ಮುಂಗಡ ತೆರಿಗೆ',
    'Rectification open until (section 287(8))':
        'ತಿದ್ದುಪಡಿ ಈ ದಿನಾಂಕದವರೆಗೆ (ಸೆಕ್ಷನ್ 287(8))',
    'Form 35 / 99':
        'ಫಾರ್ಮ್ 35 / 99',
    'Form 36 / 115':
        'ಫಾರ್ಮ್ 36 / 115',
    'As you entered':
        'ನೀವು ನಮೂದಿಸಿದಂತೆ',
    'Less tax already paid':
        'ಕಳೆಯಿರಿ: ಈಗಾಗಲೇ ಕಟ್ಟಿದ ತೆರಿಗೆ',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, ಮುಂಗಡ ಮತ್ತು ಸ್ವಯಂ ನಿರ್ಧರಣಾ ತೆರಿಗೆ',
    'Pay before filing':
        'ಮೇಲ್ಮನವಿಗೆ ಮುನ್ನ ಕಟ್ಟಿ',
    'Not less than zero':
        'ಸೊನ್ನೆಗಿಂತ ಕಡಿಮೆ ಅಲ್ಲ',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'ನೀವು ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿಲ್ಲ, ಹೀಗಾಗಿ ಮೇಲ್ಮನವಿಗೆ ಮುನ್ನ ಆ ವರ್ಷದ ಬಾಕಿ ಮುಂಗಡ ತೆರಿಗೆಗೆ ಸಮಾನ ಮೊತ್ತ ಕಟ್ಟಿ, ಅಥವಾ ಆಯುಕ್ತರು (ಮೇಲ್ಮನವಿ) ಬಳಿ ವಿನಾಯಿತಿ ಕೇಳಿ (ಸೆಕ್ಷನ್ 358(7)).',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'ತಿದ್ದುಪಡಿ ದಾಖಲೆಯಲ್ಲಿ ಸ್ಪಷ್ಟವಾಗಿ ಕಾಣುವ ತಪ್ಪಿಗೆ; ನಾಲ್ಕು ವರ್ಷಗಳನ್ನು ಆದೇಶ ಹೊರಡಿಸಿದ ಆರ್ಥಿಕ ವರ್ಷದ ಕೊನೆಯಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ: ಮೇಲಿನ ದಿನಾಂಕ ಅದನ್ನು ಆದೇಶ ತಲುಪಿದ ವರ್ಷವೆಂದು ತೆಗೆದುಕೊಂಡಿದೆ.',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'ಮೂವತ್ತು ದಿನ ಅಥವಾ ಎರಡು ತಿಂಗಳನ್ನು ಆದೇಶ ತಲುಪಿದ ಮರುದಿನದಿಂದ ಎಣಿಸಲಾಗಿದೆ. ಕೊನೆಯ ದಿನ ಭಾನುವಾರ ಅಥವಾ ರಜೆ ಆಗಿದ್ದರೆ, ಅದಕ್ಕೂ ಮೊದಲೇ ಸಲ್ಲಿಸಿ.',
    'Before you file':
        'ಸಲ್ಲಿಸುವ ಮುನ್ನ',
    'Keep the order, the notice of demand and the date each reached you.':
        'ಆದೇಶ, ಬೇಡಿಕೆ ನೋಟಿಸ್ ಮತ್ತು ಪ್ರತಿಯೊಂದೂ ತಲುಪಿದ ದಿನಾಂಕವನ್ನು ಇಟ್ಟುಕೊಳ್ಳಿ.',
    'Pay the tax on your own return first, and keep the challan.':
        'ಮೊದಲು ನಿಮ್ಮ ರಿಟರ್ನ್\u200cನ ತೆರಿಗೆ ಕಟ್ಟಿ, ಚಲನ್ ಇಟ್ಟುಕೊಳ್ಳಿ.',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'ಆಯುಕ್ತರು (ಮೇಲ್ಮನವಿ) ಆದೇಶ ಮತ್ತು ನಿಮ್ಮ Form 35 / 99 ಮೇಲ್ಮನವಿಯನ್ನು ಇಟ್ಟುಕೊಳ್ಳಿ.',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'ಮೇಲ್ಮನವಿಯ ಕಾರಣಗಳನ್ನು (grounds of appeal) ಬರೆಯಿರಿ: ನೀವು ಒಪ್ಪದ ಪ್ರತಿ ಅಂಶ ಪ್ರತ್ಯೇಕ ಸಾಲಿನಲ್ಲಿ.',
    'Value':
        'ಮೌಲ್ಯ',
    'Notice explainer':
        'ನೋಟಿಸ್ ವಿವರಣೆ',
    'Revised return checker':
        'ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್ ಪರಿಶೀಲನೆ',
    'Intimation checker':
        'ಸೂಚನೆ (intimation) ಪರಿಶೀಲನೆ',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ಮೇಲ್ಮನವಿಗೆ ಕೊನೆಯ ದಿನಾಂಕ: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ಮೇಲ್ಮನವಿಯ ಅವಧಿ $1$2$3 ರಂದು ಮುಗಿಯಿತು'),
    ('^(\\d+) days?$',
     '$1 ದಿನ'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'ಒಟ್ಟು ಆದಾಯ $1 ವರೆಗೆ'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'ಒಟ್ಟು ಆದಾಯ $1 ಮೀರಿ'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'ಒಟ್ಟು ಆದಾಯದ $1, ಗರಿಷ್ಠ $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'ಒಟ್ಟು ಆದಾಯದ $1, ಮುಂದಿನ ಪೂರ್ಣ ರೂಪಾಯಿಗೆ'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ನ್ಯಾಯಮಂಡಳಿಯಿಂದ ಬೇಡಿಕೆ ತಡೆ (stay of demand) ಕೇಳಲು ಹೆಚ್ಚುವರಿ $1 (ಸೆಕ್ಷನ್ 362(8)). ಸೆಕ್ಷನ್ 358(6) ಪ್ರಕಾರ ಮೇಲ್ಮನವಿಗೆ ಮುನ್ನ ನಿಮ್ಮ ರಿಟರ್ನ್\u200cನ ತೆರಿಗೆ ಕಟ್ಟಿರಬೇಕು: ಅದು ಮೊದಲ ಮೇಲ್ಮನವಿಯಲ್ಲೇ ಆಗಿದೆ.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 ಶುಲ್ಕ ಕಟ್ಟಿ, ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್\u200cನಲ್ಲಿ Form 35 / 99 ಸಲ್ಲಿಸಿ.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 ಶುಲ್ಕ ಕಟ್ಟಿ, ನ್ಯಾಯಮಂಡಳಿಗೆ Form 36 / 115 ಸಲ್ಲಿಸಿ.'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'ನೋಟಿಸ್ ಸಮಯಕ್ಕೆ ಬಂತೇ?'})
# ---- END round-64 tax-time-limits-checker
