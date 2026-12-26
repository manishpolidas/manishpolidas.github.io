"""kn page kn/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ಅನುಸರಣೆ ದಂಡ ಹುಡುಕಿ',
    title='ತಪ್ಪಿದ ಫೈಲಿಂಗ್\u200cಗೆ ಆದಾಯ ತೆರಿಗೆ ಶುಲ್ಕ ಮತ್ತು ದಂಡ: ಮೊತ್ತ ಮತ್ತು ಗರಿಷ್ಠ ಮಿತಿ' + " | " + C.SITE_NAME,
    desc='ರಿಟರ್ನ್, TDS ಸ್ಟೇಟ್\u200cಮೆಂಟ್, ಟ್ಯಾಕ್ಸ್ ಆಡಿಟ್, SFT ಅಥವಾ ನೋಟಿಸ್ ತಪ್ಪಿತೇ? ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025 ರ ಪ್ರಕಾರ ಶುಲ್ಕ ಅಥವಾ ದಂಡ, ಗರಿಷ್ಠ ಮಿತಿ ಮತ್ತು ಸೆಕ್ಷನ್.',
    blurb='ರಿಟರ್ನ್, TDS ಸ್ಟೇಟ್\u200cಮೆಂಟ್, ಟ್ಯಾಕ್ಸ್ ಆಡಿಟ್ ಅಥವಾ ನೋಟಿಸ್ ತಪ್ಪಿತೇ? ಶುಲ್ಕ ಅಥವಾ ದಂಡ, ಮತ್ತು ಅದು ಗರಿಷ್ಠ ಎಷ್ಟಾಗಬಹುದು.',
    h1='ಅನುಸರಣೆ ದಂಡ ಹುಡುಕಿ',
    lede='ಏನು ತಪ್ಪಿತು, ಎಷ್ಟು ತಡವಾಯಿತು ಎಂದು ಆರಿಸಿ. ಅದು ಶುಲ್ಕವೋ ದಂಡವೋ, ಮೊತ್ತ, ಗರಿಷ್ಠ ಮಿತಿ ಮತ್ತು ಸೆಕ್ಷನ್ ಕಾಣುತ್ತದೆ. ಪೂರ್ಣ ಲೆಕ್ಕವನ್ನು ಬೇರೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಮಾಡಿದರೆ, ಅದರ ಲಿಂಕ್ ಸಿಗುತ್ತದೆ.',
    small='ಟ್ಯಾಕ್ಸ್ ಆಡಿಟ್ ಮತ್ತು ಸೆಕ್ಷನ್ 172 ವರದಿಯ ಶುಲ್ಕದಲ್ಲಿ 30 ದಿನಗಳವರೆಗಿನ ತಡವನ್ನು “ಒಂದು ತಿಂಗಳವರೆಗೆ” ಎಂದು ತೆಗೆದುಕೊಳ್ಳಲಾಗಿದೆ. ಇದು ಕಾನೂನಿನ ಮೊತ್ತಗಳನ್ನು ತೋರಿಸುತ್ತದೆ; ಕೆಲವು ದಂಡಗಳಲ್ಲಿ ಅಧಿಕಾರಿ ಕಡಿಮೆ ವಿಧಿಸಬಹುದು, ಅಥವಾ ಸಮಂಜಸ ಕಾರಣವಿದ್ದರೆ ವಿಧಿಸದೇ ಇರಬಹುದು. ' + SHORT,
    secs=[
        ('ಶುಲ್ಕ ಮತ್ತು ದಂಡ ಒಂದೇ ನೋಟದಲ್ಲಿ', [
            'ತಡವಾದ ರಿಟರ್ನ್: ಒಟ್ಟು ಆದಾಯ ₹5,00,000 ವರೆಗೆ ಇದ್ದರೆ ಶುಲ್ಕ ₹1,000, ಇಲ್ಲದಿದ್ದರೆ ₹5,000 (ಸೆಕ್ಷನ್ 428(a), ಹಳೆಯ 234F); ಒಂಬತ್ತು ತಿಂಗಳ ನಂತರದ ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್\u200cಗೂ ಇದೇ ಶುಲ್ಕ (ಸೆಕ್ಷನ್ 428(b)). ತಡವಾದ TDS ಅಥವಾ TCS ಸ್ಟೇಟ್\u200cಮೆಂಟ್: ದಿನಕ್ಕೆ ₹200, ಸ್ಟೇಟ್\u200cಮೆಂಟ್\u200cನ TDS ವರೆಗೆ (ಸೆಕ್ಷನ್ 427(1), ಹಳೆಯ 234E); ಒಂದು ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ತಡವಾದರೆ ₹10,000 ರಿಂದ ₹1,00,000 ದಂಡವೂ (ಸೆಕ್ಷನ್ 461).',
            'ಟ್ಯಾಕ್ಸ್ ಆಡಿಟ್ ವರದಿ: ಒಂದು ತಿಂಗಳವರೆಗೆ ತಡ ₹75,000, ನಂತರ ₹1,50,000 (ಸೆಕ್ಷನ್ 428(c), ಹಳೆಯ 271B). ಸೆಕ್ಷನ್ 172 ವರದಿ: ₹50,000 ಮತ್ತು ₹1,00,000 (ಸೆಕ್ಷನ್ 428(d)). SFT: ದಿನಕ್ಕೆ ₹200, ಗರಿಷ್ಠ ₹1,00,000 (ಸೆಕ್ಷನ್ 427(3)); ನೋಟಿಸ್ ನಂತರವೂ ಸಲ್ಲಿಸದಿದ್ದರೆ ದಿನಕ್ಕೆ ₹1,000, ಗರಿಷ್ಠ ₹1,00,000 (ಸೆಕ್ಷನ್ 454).',
            'ಆಧಾರ್-PAN ತಡವಾಗಿ ಜೋಡಣೆ: ₹1,000 (ಸೆಕ್ಷನ್ 430, ನಿಯಮ 158(10)). ಲೆಕ್ಕಪುಸ್ತಕ ಇಡದಿರುವುದು: ₹25,000 (ಸೆಕ್ಷನ್ 441). ಸೆಕ್ಷನ್ 268(1) ನೋಟಿಸ್\u200cಗೆ ಉತ್ತರಿಸದಿರುವುದು: ಪ್ರತಿ ತಪ್ಪಿಗೆ ₹10,000 (ಸೆಕ್ಷನ್ 465(1)(d)). TDS ಕಡಿತ ಮಾಡದಿರುವುದು: ಆ ತೆರಿಗೆಗೆ ಸಮ (ಸೆಕ್ಷನ್ 448). ಮಿತಿ ಮೀರಿದ ನಗದು ವಹಿವಾಟು: ಆ ಮೊತ್ತಕ್ಕೆ ಸಮ (ಸೆಕ್ಷನ್ 450, 451, 453). ಕಡಿಮೆ ಆದಾಯ ತೋರಿಸುವುದು: ಅದರ ತೆರಿಗೆಯ 50%, ತಪ್ಪು ಮಾಹಿತಿಗೆ 200% (ಸೆಕ್ಷನ್ 439).',
        ]),
        ('ಶುಲ್ಕವೋ ದಂಡವೋ?', [
            'ಶುಲ್ಕ (ಸೆಕ್ಷನ್ 427 ರಿಂದ 430) ತಡವಾದ ಕೂಡಲೇ ಕಾನೂನಿನಿಂದ ಬರುತ್ತದೆ, ಸಲ್ಲಿಸುವ ಮುನ್ನವೇ ಕಟ್ಟಬೇಕು. ಸೆಕ್ಷನ್ 470 ರ ಸಮಂಜಸ ಕಾರಣದ ರಿಯಾಯಿತಿ ದಂಡಗಳಿಗೆ ಮಾತ್ರ, ಶುಲ್ಕಗಳಿಗೆ ಅಲ್ಲ ಎಂದು ಕಾಯ್ದೆ ಓದಿ ನಾವು ತಿಳಿದಿದ್ದೇವೆ. ದಂಡವನ್ನು ವಿಚಾರಣೆಯ ನಂತರ ಆದೇಶದಿಂದ ವಿಧಿಸಲಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 471). ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026 ಟ್ಯಾಕ್ಸ್ ಆಡಿಟ್, ಸೆಕ್ಷನ್ 172 ವರದಿ ಮತ್ತು ತಡವಾದ SFT ಯ ಹಳೆಯ ದಂಡಗಳನ್ನು ತೆರಿಗೆ ವರ್ಷ 2026-27 ರಿಂದ ನಿಗದಿತ ಶುಲ್ಕಗಳಾಗಿ ಮಾಡಿದೆ.',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'ಏನಾಯಿತು',
    'What did you miss?':
        'ಏನು ತಪ್ಪಿತು?',
    'Income tax return filed after the due date':
        'ಕೊನೆಯ ದಿನಾಂಕದ ನಂತರ ಆದಾಯ ತೆರಿಗೆ ರಿಟರ್ನ್ ಸಲ್ಲಿಕೆ',
    'Revised return filed more than nine months after the tax year':
        'ತೆರಿಗೆ ವರ್ಷದ ನಂತರ ಒಂಬತ್ತು ತಿಂಗಳು ಕಳೆದು ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್',
    'TDS or TCS statement filed late':
        'TDS ಅಥವಾ TCS ಸ್ಟೇಟ್\u200cಮೆಂಟ್ ತಡವಾಗಿ ಸಲ್ಲಿಕೆ',
    'TDS not deducted or not paid':
        'TDS ಕಡಿತ ಮಾಡಿಲ್ಲ ಅಥವಾ ಕಟ್ಟಿಲ್ಲ',
    'Tax audit report late or not filed':
        'ಟ್ಯಾಕ್ಸ್ ಆಡಿಟ್ ವರದಿ ತಡ ಅಥವಾ ಸಲ್ಲಿಸಿಲ್ಲ',
    'Section 172 accountant’s report late (transfer pricing)':
        'ಸೆಕ್ಷನ್ 172 ಲೆಕ್ಕಿಗರ ವರದಿ ತಡ (ಟ್ರಾನ್ಸ್\u200cಫರ್ ಪ್ರೈಸಿಂಗ್)',
    'Statement of financial transactions (SFT) filed late':
        'ಹಣಕಾಸು ವಹಿವಾಟುಗಳ ಸ್ಟೇಟ್\u200cಮೆಂಟ್ (SFT) ತಡವಾಗಿ ಸಲ್ಲಿಕೆ',
    'SFT still not filed after a notice':
        'ನೋಟಿಸ್ ನಂತರವೂ SFT ಸಲ್ಲಿಸಿಲ್ಲ',
    'Aadhaar not linked to PAN in time':
        'ಆಧಾರ್ ಅನ್ನು ಸಮಯಕ್ಕೆ PAN ಜೊತೆ ಜೋಡಿಸಿಲ್ಲ',
    'Books of account not kept':
        'ಲೆಕ್ಕಪುಸ್ತಕಗಳನ್ನು ಇಟ್ಟಿಲ್ಲ',
    'Notice under section 268(1) not answered':
        'ಸೆಕ್ಷನ್ 268(1) ನೋಟಿಸ್\u200cಗೆ ಉತ್ತರಿಸಿಲ್ಲ',
    'Cash loan, receipt or repayment over the limit':
        'ಮಿತಿ ಮೀರಿದ ನಗದು ಸಾಲ, ಸ್ವೀಕೃತಿ ಅಥವಾ ಮರುಪಾವತಿ',
    'Income under-reported in the return':
        'ರಿಟರ್ನ್\u200cನಲ್ಲಿ ಕಡಿಮೆ ಆದಾಯ ತೋರಿಸಲಾಗಿದೆ',
    'Days late':
        'ತಡವಾದ ದಿನಗಳು',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ಟ್ಯಾಕ್ಸ್ ಆಡಿಟ್ ವರದಿ, ಸೆಕ್ಷನ್ 172 ವರದಿ ಮತ್ತು SFT ಗೆ: ಕೊನೆಯ ದಿನಾಂಕದಿಂದ (ಅಥವಾ ನೋಟಿಸ್ ಅವಧಿ ಮುಗಿದಾಗಿನಿಂದ) ಸಲ್ಲಿಸಿದ ದಿನದವರೆಗಿನ ದಿನಗಳು',
    'Amount involved':
        'ಸಂಬಂಧಿತ ಮೊತ್ತ',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'ತಡವಾದ ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್\u200cಗೆ ಒಟ್ಟು ಆದಾಯ; TDS ಗೆ ಕಡಿತ ಮಾಡದ ಅಥವಾ ಕಟ್ಟದ ತೆರಿಗೆ; ನಗದು ಸಾಲ, ಸ್ವೀಕೃತಿ ಅಥವಾ ಮರುಪಾವತಿಗೆ ನಗದು ಮೊತ್ತ',
    'Fee or penalty':
        'ಶುಲ್ಕ ಅಥವಾ ದಂಡ',
    'Pick what you missed.':
        'ಏನು ತಪ್ಪಿತು ಎಂದು ಆರಿಸಿ.',
    'Days and amounts can’t be below zero.':
        'ದಿನಗಳು ಮತ್ತು ಮೊತ್ತಗಳು ಸೊನ್ನೆಗಿಂತ ಕಡಿಮೆ ಇರಬಾರದು.',
    'Enter the number of days late.':
        'ತಡವಾದ ದಿನಗಳ ಸಂಖ್ಯೆ ನಮೂದಿಸಿ.',
    'Enter your total income for the year.':
        'ವರ್ಷದ ಒಟ್ಟು ಆದಾಯ ನಮೂದಿಸಿ.',
    'Enter the tax not deducted or not paid.':
        'ಕಡಿತ ಮಾಡದ ಅಥವಾ ಕಟ್ಟದ ತೆರಿಗೆ ನಮೂದಿಸಿ.',
    'Enter the cash amount.':
        'ನಗದು ಮೊತ್ತ ನಮೂದಿಸಿ.',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'ಸುಮಾರು ಒಂದು ತಿಂಗಳು: ಈ ಪುಟ 30 ದಿನಗಳವರೆಗೆ ಒಂದು ತಿಂಗಳು ಎಂದು ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ. 28 ರಿಂದ 31 ದಿನಗಳ ತಡ ತಿಂಗಳನ್ನು ಅವಲಂಬಿಸಿ ಯಾವ ಕಡೆಗೂ ಬೀಳಬಹುದು.',
    'Fixed amount':
        'ನಿಗದಿತ ಮೊತ್ತ',
    'The TDS or TCS in the statement':
        'ಸ್ಟೇಟ್\u200cಮೆಂಟ್\u200cನ TDS ಅಥವಾ TCS',
    'The tax not deducted or not paid':
        'ಕಡಿತ ಮಾಡದ ಅಥವಾ ಕಟ್ಟದ ತೆರಿಗೆ',
    'Fixed amount for each default':
        'ಪ್ರತಿ ತಪ್ಪಿಗೆ ನಿಗದಿತ ಮೊತ್ತ',
    'The amount in cash':
        'ನಗದು ಮೊತ್ತ',
    'Set by the tax on the under-reported income':
        'ಕಡಿಮೆ ತೋರಿಸಿದ ಆದಾಯದ ತೆರಿಗೆಯನ್ನು ಅವಲಂಬಿಸಿದೆ',
    'Equal to the tax not deducted or not paid':
        'ಕಡಿತ ಮಾಡದ ಅಥವಾ ಕಟ್ಟದ ತೆರಿಗೆಗೆ ಸಮ',
    'Equal to the amount taken, received or repaid in cash':
        'ನಗದಾಗಿ ಪಡೆದ, ಸ್ವೀಕರಿಸಿದ ಅಥವಾ ಮರುಪಾವತಿಸಿದ ಮೊತ್ತಕ್ಕೆ ಸಮ',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'ನೀವು ರಿಟರ್ನ್ ಸಲ್ಲಿಸುವುದು ಕಡ್ಡಾಯವೇ ಅಲ್ಲದಿದ್ದರೆ ಶುಲ್ಕವಿಲ್ಲ. ಬಾಕಿ ತೆರಿಗೆಗೆ ತಿಂಗಳಿಗೆ 1% ಬಡ್ಡಿ ಪ್ರತ್ಯೇಕ (ಸೆಕ್ಷನ್ 423).',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'ತೆರಿಗೆ ವರ್ಷ ಮುಗಿದು ಒಂಬತ್ತು ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ಕಾಲದ ನಂತರ ಸಲ್ಲಿಸಿದ ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್\u200cಗೆ ಅನ್ವಯಿಸುತ್ತದೆ. ಸೆಕ್ಷನ್ 263(5) ಹನ್ನೆರಡು ತಿಂಗಳವರೆಗೆ ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್\u200cಗೆ ಅವಕಾಶ ನೀಡುತ್ತದೆ.',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'ಕಡಿತ ಮಾಡದ ಅಥವಾ ತಡವಾಗಿ ಕಟ್ಟಿದ TDS ಗೆ ಬಡ್ಡಿಯೂ ಬರುತ್ತದೆ (ಸೆಕ್ಷನ್ 398(3)).',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026 ಈ ದಂಡವನ್ನು ತೆರಿಗೆ ವರ್ಷ 2026-27 ರಿಂದ ನಿಗದಿತ ಶುಲ್ಕವಾಗಿ ಮಾಡಿದೆ.',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'ಸೆಕ್ಷನ್ 508(7) ನೋಟಿಸ್ ನಂತರವೂ ಸಲ್ಲಿಸದಿದ್ದರೆ ಸೆಕ್ಷನ್ 454 ದಂಡವೂ ಬರಬಹುದು: ಅದನ್ನು ನೋಡಲು ಆ ಆಯ್ಕೆ ಆರಿಸಿ.',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'ಆದಾಯ ತೆರಿಗೆ ನಿಯಮಗಳು, 2026 ರ ನಿಯಮ 158(10) ಈ ಶುಲ್ಕ ನಿಗದಿಪಡಿಸುತ್ತದೆ. ಶುಲ್ಕ ಕಟ್ಟಿ ಆಧಾರ್ ಜೋಡಿಸುವವರೆಗೆ ನಿಮ್ಮ PAN ನಿಷ್ಕ್ರಿಯವಾಗಿರುತ್ತದೆ (ನಿಯಮ 162).',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'ತಡವಾದರೂ ನೋಟಿಸ್\u200cಗೆ ಉತ್ತರಿಸಿ, ಮತ್ತು ಉತ್ತರದ ಪುರಾವೆ ಇಟ್ಟುಕೊಳ್ಳಿ.',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'ನಗದು ಮಿತಿ ಅನ್ವಯಿಸುತ್ತದೆಯೇ ಎಂಬುದು ಮೊತ್ತ, ವ್ಯಕ್ತಿ ಮತ್ತು ಹಣದ ಬಗೆಯನ್ನು ಅವಲಂಬಿಸಿದೆ: ಮುಂದುವರಿಯುವ ಮುನ್ನ ಪರಿಶೀಲಿಸಿ.',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'ತೆರಿಗೆ, ಬಡ್ಡಿ ಮತ್ತು ಹೆಚ್ಚುವರಿ ಆದಾಯ ತೆರಿಗೆ ಕಟ್ಟಿ ಮೇಲ್ಮನವಿ ಸಲ್ಲಿಸದಿದ್ದರೆ ಮನ್ನಾ ಮಾರ್ಗ ತೆರೆದಿದೆ (ಸೆಕ್ಷನ್ 440).',
    'Fee':
        'ಶುಲ್ಕ',
    'Penalty':
        'ದಂಡ',
    'Penalty that can be imposed':
        'ವಿಧಿಸಬಹುದಾದ ದಂಡ',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'ಕೆಳಗೆ ಲಿಂಕ್ ಮಾಡಿದ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಪೂರ್ಣ ಲೆಕ್ಕ ಮಾಡುತ್ತದೆ, ಅನ್ವಯಿಸುವಲ್ಲಿ ಬಡ್ಡಿ ಸೇರಿ.',
    'A fee is due by law once you are late, and is paid before you file.':
        'ತಡವಾದ ಕೂಡಲೇ ಶುಲ್ಕ ಕಾನೂನಿನಿಂದ ಬರುತ್ತದೆ, ಸಲ್ಲಿಸುವ ಮುನ್ನವೇ ಕಟ್ಟಬೇಕು.',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'ದಂಡವನ್ನು ವಿಚಾರಣೆಯ ನಂತರ ಆದೇಶದಿಂದ ವಿಧಿಸಲಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 471). ಸಮಂಜಸ ಕಾರಣ ತೋರಿಸಿದರೆ ವಿಧಿಸುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 470).',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'ದಂಡವನ್ನು ವಿಚಾರಣೆಯ ನಂತರ ಆದೇಶದಿಂದ ವಿಧಿಸಲಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 471). ಸೆಕ್ಷನ್ 470 ರ ಸಮಂಜಸ ಕಾರಣದ ರಿಯಾಯಿತಿ ಇದಕ್ಕೆ ಅನ್ವಯಿಸುವುದಿಲ್ಲ.',
    'Section (Income-tax Act, 2025)':
        'ಸೆಕ್ಷನ್ (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025)',
    'Old section (1961 Act)':
        'ಹಳೆಯ ಸೆಕ್ಷನ್ (1961 ಕಾಯ್ದೆ)',
    'Rule':
        'ನಿಯಮ',
    'Most it can be':
        'ಗರಿಷ್ಠ',
    'Total income':
        'ಒಟ್ಟು ಆದಾಯ',
    'Amount':
        'ಮೊತ್ತ',
    'Worked out on another calculator':
        'ಲೆಕ್ಕ ಬೇರೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್\u200cನಲ್ಲಿ',
    'Work out the full sum:':
        'ಪೂರ್ಣ ಲೆಕ್ಕ ಮಾಡಿ:',
    'Late filing fee and interest calculator':
        'ತಡ ರಿಟರ್ನ್ ಶುಲ್ಕ ಮತ್ತು ಬಡ್ಡಿ ಕ್ಯಾಲ್ಕುಲೇಟರ್',
    'Revised return checker':
        'ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್ ಪರಿಶೀಲನೆ',
    'TDS late interest and fee calculator':
        'TDS ತಡದ ಬಡ್ಡಿ ಮತ್ತು ಶುಲ್ಕ ಕ್ಯಾಲ್ಕುಲೇಟರ್',
    'Tax audit checker':
        'ಟ್ಯಾಕ್ಸ್ ಆಡಿಟ್ ಪರಿಶೀಲನೆ',
    'Books of account checker':
        'ಲೆಕ್ಕಪುಸ್ತಕ ಪರಿಶೀಲನೆ',
    'Cash rules checker':
        'ನಗದು ನಿಯಮ ಪರಿಶೀಲನೆ',
    'Penalty and waiver calculator':
        'ದಂಡ ಮತ್ತು ಮನ್ನಾ ಕ್ಯಾಲ್ಕುಲೇಟರ್',
    'Item':
        'ವಿವರ',
    'Value':
        'ಮೌಲ್ಯ',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'ಒಟ್ಟು ಆದಾಯ $2 ವರೆಗೆ ಇದ್ದರೆ $1, ಇಲ್ಲದಿದ್ದರೆ $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'ಸ್ಟೇಟ್\u200cಮೆಂಟ್ ತಡವಾದ ಪ್ರತಿ ದಿನಕ್ಕೆ $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'ಒಂದು ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ತಡವಾದರೆ ಅಥವಾ ಸಲ್ಲಿಸದೇ ಇದ್ದರೆ $1 ರಿಂದ $2 ವರೆಗೆ ದಂಡವೂ ಬರಬಹುದು (ಸೆಕ್ಷನ್ 461).'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'ಒಂದು ತಿಂಗಳವರೆಗೆ ತಡಕ್ಕೆ $1, ನಂತರ $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'ನೋಟಿಸ್ ಅವಧಿ ಮುಗಿದ ನಂತರ ದಿನಕ್ಕೆ $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'ನಿಗದಿತ $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'ಪ್ರತಿ ತಪ್ಪಿಗೆ $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'ಕಡಿಮೆ ತೋರಿಸಿದ ಆದಾಯದ ತೆರಿಗೆಯ $1, ತಪ್ಪು ಮಾಹಿತಿಯಾದರೆ $2'),
    ('^(\\d+) days?$',
     '$1 ದಿನಗಳು'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
