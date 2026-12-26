"""kn page kn/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ದೋಷಪೂರಿತ ರಿಟರ್ನ್ (defective return) ಪರಿಶೀಲನೆ',
    title='ದೋಷಪೂರಿತ ರಿಟರ್ನ್ ಪರಿಶೀಲನೆ: ಸೆಕ್ಷನ್ 263(7), ನಿಯಮ 166, ಹೇಗೆ ಸರಿಪಡಿಸುವುದು' + " | " + C.SITE_NAME,
    desc='ನಿಯಮ 166ರ ನಾಲ್ಕು ದೋಷಗಳಲ್ಲಿ ಯಾವುದು ನಿಮ್ಮ ರಿಟರ್ನ್\u200cಗೆ ಅನ್ವಯಿಸುತ್ತದೆ, ಹೇಗೆ ಸರಿಪಡಿಸುವುದು, ನೋಟಿಸ್\u200cಗೆ ಉತ್ತರಿಸಲು 15 ದಿನ, ಅಮಾನ್ಯ ರಿಟರ್ನ್\u200cನ ಅರ್ಥ.',
    blurb='ದೋಷಪೂರಿತ ರಿಟರ್ನ್ ನೋಟಿಸ್ ಬಂತೇ? ನಾಲ್ಕು ಷರತ್ತುಗಳಲ್ಲಿ ಯಾವುದು ಅನ್ವಯಿಸುತ್ತದೆ, ಹೇಗೆ ಸರಿಪಡಿಸುವುದು, ಯಾವ ದಿನಾಂಕದೊಳಗೆ ಎಂದು ನೋಡಿ.',
    h1='ದೋಷಪೂರಿತ ರಿಟರ್ನ್ (defective return) ಪರಿಶೀಲನೆ',
    lede='ನಿಮ್ಮ ಆದಾಯ ತೆರಿಗೆ ರಿಟರ್ನ್ ದೋಷಪೂರಿತ ಎಂದು ನೋಟಿಸ್ ಬಂದಿದೆಯೇ, ಅಥವಾ ಅದನ್ನು ತಪ್ಪಿಸಬೇಕೇ? ಕೆಲವು ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸಿ. ನಿಯಮ 166ರ ಯಾವ ಷರತ್ತು ಅನ್ವಯಿಸುತ್ತದೆ, ಹೇಗೆ ಸರಿಪಡಿಸುವುದು, ನೋಟಿಸ್\u200cಗೆ ಉತ್ತರಿಸುವ ಕೊನೆಯ ದಿನಾಂಕ ಮತ್ತು ಸರಿಪಡಿಸದಿದ್ದರೆ ಏನಾಗುತ್ತದೆ ಎಂಬುದು ಕಾಣುತ್ತದೆ.',
    small='ಹದಿನೈದು ದಿನಗಳನ್ನು ನೋಟಿಸ್ ದಿನಾಂಕದ ಮರುದಿನದಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ; ರಜೆಯ ದಿನ ಬರುವ ಕೊನೆಯ ದಿನವನ್ನು ಮುಂದೂಡುವುದಿಲ್ಲ. ನಿಮ್ಮ ದಿನಾಂಕವನ್ನು ನೋಟಿಸೇ ನಿರ್ಧರಿಸುತ್ತದೆ. ಇದು ಮಾರ್ಗದರ್ಶಿ, ನಿಮ್ಮ ರಿಟರ್ನ್ ಕುರಿತ ತೀರ್ಪಲ್ಲ. ' + SHORT,
    secs=[
        ('ನಿಯಮ 166ರ ನಾಲ್ಕು ಷರತ್ತುಗಳು', [
            'ಆದಾಯ ತೆರಿಗೆ ನಿಯಮಗಳು, 2026ರ ನಿಯಮ 166(1)ರ ಪ್ರಕಾರ ರಿಟರ್ನ್ ದೋಷಪೂರಿತವಾಗುವುದು: (a) ನಿಮಗೆ ಅನ್ವಯಿಸುವ ಯಾವುದೇ ಭಾಗ, ಅನುಸೂಚಿ ಅಥವಾ ಕಾಲಂ ಖಾಲಿ ಇದ್ದಾಗ, ಪ್ರತಿ ಶೀರ್ಷಿಕೆಯಡಿಯ ಆದಾಯ, ಒಟ್ಟು ಸ್ಥೂಲ ಆದಾಯ ಮತ್ತು ಒಟ್ಟು ಆದಾಯ ಸೇರಿ; (b) ಖಾತೆಗಳಿಗೆ ತೆರಿಗೆ ಆಡಿಟ್ ಬೇಕಿದ್ದು (ಸೆಕ್ಷನ್ 63, ಹಳೆಯ 44AB) ಆಡಿಟ್ ವರದಿ ರಿಟರ್ನ್\u200cಗಿಂತ ಮೊದಲು ಸಲ್ಲಿಕೆಯಾಗದಿದ್ದಾಗ; (c) ಅಪ್\u200cಡೇಟೆಡ್ ರಿಟರ್ನ್\u200cನಲ್ಲಿ (ಸೆಕ್ಷನ್ 263(6)) ಸೆಕ್ಷನ್ 267ರಡಿ ಪಾವತಿಸಿದ ತೆರಿಗೆಯ ವಿವರ ಇಲ್ಲದಿದ್ದಾಗ; (d) ಮುಂದೆ ತಂದ MAT ಅಥವಾ AMT ಕ್ರೆಡಿಟ್ ನಿಮ್ಮ ಇತ್ತೀಚಿನ ರಿಟರ್ನ್\u200cನಲ್ಲಿ ಮುಂದೊಯ್ದ, ಅನುಮತಿಸಿದ ಕ್ರೆಡಿಟ್\u200cಗೆ ಹೊಂದದಿದ್ದಾಗ.',
            'ಕೇಂದ್ರ ನೇರ ತೆರಿಗೆಗಳ ಮಂಡಳಿ ಕೆಲವರಿಗೆ ಯಾವುದೇ ಷರತ್ತನ್ನು ತೆಗೆಯಬಹುದು ಅಥವಾ ಬದಲಿಸಬಹುದು (ನಿಯಮ 166(2)). ಈ ಪುಟ ಅಂತಹ ಅಧಿಸೂಚನೆಗಳನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ.',
        ]),
        ('ಸೆಕ್ಷನ್ 263(7) ಏನು ಹೇಳುತ್ತದೆ', [
            'ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿ ದೋಷವನ್ನು ತಿಳಿಸಿ, ಸರಿಪಡಿಸಲು ನೋಟಿಸ್ ದಿನಾಂಕದಿಂದ ಹದಿನೈದು ದಿನ ನೀಡಬಹುದು, ಅರ್ಜಿ ಸಲ್ಲಿಸಿದರೆ ಹೆಚ್ಚು ಸಮಯ (ಸೆಕ್ಷನ್ 263(7)(a), ಹಳೆಯ 139(9)). ಸಮಯಕ್ಕೆ ಸರಿಪಡಿಸದಿದ್ದರೆ ರಿಟರ್ನ್ ಅಮಾನ್ಯ, ಸಲ್ಲಿಸಿಯೇ ಇಲ್ಲದಂತೆ ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 263(7)(b)). ನಮ್ಮ ತಿಳಿವಳಿಕೆಯಲ್ಲಿ ಆಗ ತಡವಾದ ಅಥವಾ ಸಲ್ಲಿಸದ ರಿಟರ್ನ್\u200cನ ಬಡ್ಡಿ (ಸೆಕ್ಷನ್ 423, ಹಳೆಯ 234A) ಬೀಳಬಹುದು, ಆ ರಿಟರ್ನ್\u200cನ ನಷ್ಟವನ್ನು ಮುಂದೊಯ್ಯಲಾಗದು (ಸೆಕ್ಷನ್ 121, ಹಳೆಯ 80).',
            'ತಡವಾಗಿ ಆದರೆ ನಿರ್ಧರಣೆಗೆ ಮೊದಲು ಸರಿಪಡಿಸಿದರೆ, ಅಧಿಕಾರಿ ವಿಳಂಬ ಮನ್ನಿಸಿ ರಿಟರ್ನ್ ಅನ್ನು ಮಾನ್ಯವೆಂದು ಪರಿಗಣಿಸಬಹುದು (ಸೆಕ್ಷನ್ 263(7)(c)). ಪೋರ್ಟಲ್\u200cನ e-Proceedings FAQ ನೋಟಿಸ್ ಸಿಕ್ಕಂದಿನಿಂದ 15 ದಿನ ಎನ್ನುತ್ತದೆ; ನೋಟಿಸ್\u200cನಲ್ಲಿರುವ ದಿನಾಂಕ ಪಾಲಿಸಿ, ಬೇಗ ಉತ್ತರಿಸಿ.',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'ನಿಮ್ಮ ರಿಟರ್ನ್',
    'Which return is it?':
        'ಇದು ಯಾವ ರಿಟರ್ನ್?',
    'Original, late or revised':
        'ಮೂಲ, ತಡವಾಗಿ ಸಲ್ಲಿಸಿದ ಅಥವಾ ಪರಿಷ್ಕೃತ',
    'Updated return':
        'ಅಪ್\u200cಡೇಟೆಡ್ ರಿಟರ್ನ್',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'ಹೆಚ್ಚುವರಿ ತೆರಿಗೆಯೊಂದಿಗೆ ಸೆಕ್ಷನ್ 263(6) (ಹಳೆಯ 139(8A)) ಅಡಿ ಸಲ್ಲಿಸುವುದೇ ಅಪ್\u200cಡೇಟೆಡ್ ರಿಟರ್ನ್',
    'Is any part of the return that applies to you left blank?':
        'ನಿಮಗೆ ಅನ್ವಯಿಸುವ ರಿಟರ್ನ್\u200cನ ಯಾವುದೇ ಭಾಗ ಖಾಲಿ ಉಳಿದಿದೆಯೇ?',
    'Not sure':
        'ಖಚಿತವಿಲ್ಲ',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'ಯಾವುದೇ ಅನುಸೂಚಿ, ಭಾಗ, ವಿವರಣೆ ಅಥವಾ ಕಾಲಂ, ಪ್ರತಿ ಶೀರ್ಷಿಕೆಯಡಿಯ ಆದಾಯ, ಒಟ್ಟು ಸ್ಥೂಲ ಆದಾಯ ಮತ್ತು ಒಟ್ಟು ಆದಾಯ ಸೇರಿ',
    'Audit, tax paid and MAT credit':
        'ಆಡಿಟ್, ಪಾವತಿಸಿದ ತೆರಿಗೆ ಮತ್ತು MAT ಕ್ರೆಡಿಟ್',
    'Do your accounts need a tax audit under section 63?':
        'ನಿಮ್ಮ ಖಾತೆಗಳಿಗೆ ಸೆಕ್ಷನ್ 63ರಡಿ ತೆರಿಗೆ ಆಡಿಟ್ ಬೇಕೇ?',
    'Old section 44AB':
        'ಹಳೆಯ ಸೆಕ್ಷನ್ 44AB',
    'Was the audit report filed before the return?':
        'ಆಡಿಟ್ ವರದಿ ರಿಟರ್ನ್\u200cಗಿಂತ ಮೊದಲು ಸಲ್ಲಿಕೆಯಾಗಿತ್ತೇ?',
    'Only if your accounts are audited':
        'ನಿಮ್ಮ ಖಾತೆಗಳ ಆಡಿಟ್ ಆಗುತ್ತಿದ್ದರೆ ಮಾತ್ರ',
    'Are the details of the tax you paid filled in?':
        'ನೀವು ಪಾವತಿಸಿದ ತೆರಿಗೆಯ ವಿವರಗಳನ್ನು ರಿಟರ್ನ್\u200cನಲ್ಲಿ ತುಂಬಿದ್ದೀರಾ?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'ಅಪ್\u200cಡೇಟೆಡ್ ರಿಟರ್ನ್\u200cಗೆ ಮಾತ್ರ: ಸೆಕ್ಷನ್ 267 (ಹಳೆಯ 140B) ಅಡಿ ಪಾವತಿಸಿದ ತೆರಿಗೆ, ಬಡ್ಡಿ, ಶುಲ್ಕ ಮತ್ತು ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ',
    'Do you claim MAT or AMT credit brought forward?':
        'ಹಿಂದಿನ ವರ್ಷಗಳ MAT ಅಥವಾ AMT ಕ್ರೆಡಿಟ್ ಕ್ಲೇಮ್ ಮಾಡುತ್ತಿದ್ದೀರಾ?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'ಹಿಂದಿನ ವರ್ಷಗಳಲ್ಲಿ ಪಾವತಿಸಿದ ಕನಿಷ್ಠ ಪರ್ಯಾಯ ತೆರಿಗೆ (MAT) ಅಥವಾ ಪರ್ಯಾಯ ಕನಿಷ್ಠ ತೆರಿಗೆ (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'ಅದು ನಿಮ್ಮ ಇತ್ತೀಚಿನ ರಿಟರ್ನ್\u200cನಲ್ಲಿ ಮುಂದೊಯ್ದ, ಅನುಮತಿಸಿದ ಕ್ರೆಡಿಟ್\u200cಗೆ ಹೊಂದುತ್ತದೆಯೇ?',
    'Only if you claim MAT or AMT credit':
        'MAT ಅಥವಾ AMT ಕ್ರೆಡಿಟ್ ಕ್ಲೇಮ್ ಮಾಡಿದರೆ ಮಾತ್ರ',
    'The defect notice':
        'ದೋಷದ ನೋಟಿಸ್',
    'Date of the defect notice':
        'ದೋಷದ ನೋಟಿಸ್ ದಿನಾಂಕ',
    'Blank if you have not had one':
        'ನೋಟಿಸ್ ಬಂದಿಲ್ಲದಿದ್ದರೆ ಖಾಲಿ ಬಿಡಿ',
    'Check as on':
        'ಈ ದಿನಾಂಕಕ್ಕೆ ಪರಿಶೀಲಿಸಿ',
    'Blank is today':
        'ಖಾಲಿ ಬಿಟ್ಟರೆ ಇಂದು',
    'Answer the questions to see the result.':
        'ಫಲಿತಾಂಶ ನೋಡಲು ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸಿ.',
    'Check the dates.':
        'ದಿನಾಂಕಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.',
    'Parts left blank (rule 166(1)(a))':
        'ಖಾಲಿ ಭಾಗಗಳು (ನಿಯಮ 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'ರಿಟರ್ನ್ ನಂತರ ಆಡಿಟ್ ವರದಿ (ನಿಯಮ 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'ಪಾವತಿಸಿದ ತೆರಿಗೆ ವಿವರವಿಲ್ಲದ ಅಪ್\u200cಡೇಟೆಡ್ ರಿಟರ್ನ್ (ನಿಯಮ 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT ಅಥವಾ AMT ಕ್ರೆಡಿಟ್ ಹೊಂದುತ್ತಿಲ್ಲ (ನಿಯಮ 166(1)(d))',
    'Parts of the return left blank':
        'ರಿಟರ್ನ್\u200cನಲ್ಲಿ ಖಾಲಿ ಉಳಿದ ಭಾಗಗಳು',
    'Audit report not filed before the return':
        'ಆಡಿಟ್ ವರದಿ ರಿಟರ್ನ್\u200cಗಿಂತ ಮೊದಲು ಸಲ್ಲಿಕೆಯಾಗಿಲ್ಲ',
    'Tax paid details missing in the updated return':
        'ಅಪ್\u200cಡೇಟೆಡ್ ರಿಟರ್ನ್\u200cನಲ್ಲಿ ಪಾವತಿಸಿದ ತೆರಿಗೆ ವಿವರವಿಲ್ಲ',
    'MAT or AMT credit does not match':
        'MAT ಅಥವಾ AMT ಕ್ರೆಡಿಟ್ ಹೊಂದುತ್ತಿಲ್ಲ',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'ಫಾರ್ಮ್\u200cನಲ್ಲಿ ನಿಮ್ಮ ಆದಾಯಕ್ಕೆ ಕಾಣುವ ಪ್ರತಿ ಅನುಸೂಚಿ, ಭಾಗ ಮತ್ತು ಕಾಲಂ ತುಂಬಿ, ಪ್ರತಿ ಶೀರ್ಷಿಕೆಯಡಿಯ ಆದಾಯ, ಒಟ್ಟು ಸ್ಥೂಲ ಆದಾಯ ಮತ್ತು ಒಟ್ಟು ಆದಾಯ ಸೇರಿ. ನಂತರ ಸರಿಪಡಿಸಿದ ರಿಟರ್ನ್ ಅಪ್\u200cಲೋಡ್ ಮಾಡಿ.',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'ಮೊದಲು ನಿಮ್ಮ ಚಾರ್ಟರ್ಡ್ ಅಕೌಂಟೆಂಟ್ ಮೂಲಕ ಪೋರ್ಟಲ್\u200cನಲ್ಲಿ ತೆರಿಗೆ ಆಡಿಟ್ ವರದಿ ಸಲ್ಲಿಸಿ. ನಂತರ ಸರಿಪಡಿಸಿದ ರಿಟರ್ನ್ ಅಪ್\u200cಲೋಡ್ ಮಾಡಿ, ಅದು ವರದಿಯ ನಂತರ ಬರುವಂತೆ.',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'ಅಪ್\u200cಡೇಟೆಡ್ ರಿಟರ್ನ್\u200cನಲ್ಲಿ ತೆರಿಗೆ, ಬಡ್ಡಿ, ಶುಲ್ಕ ಮತ್ತು ಹೆಚ್ಚುವರಿ ತೆರಿಗೆಯ ಪ್ರತಿ ಚಲನ್ ನಮೂದಿಸಿ. ಇವನ್ನು ಅಪ್\u200cಡೇಟೆಡ್ ರಿಟರ್ನ್ ಸಲ್ಲಿಸುವ ಮೊದಲೇ ಪಾವತಿಸಬೇಕು (ಸೆಕ್ಷನ್ 267(1)).',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'ನಿಮ್ಮ ಇತ್ತೀಚಿನ ರಿಟರ್ನ್\u200cನಲ್ಲಿ ಮುಂದೊಯ್ದು, ಇಲಾಖೆ ಮಾಡಿದ ಯಾವುದೇ ಬದಲಾವಣೆಯ ನಂತರ ಅನುಮತಿಸಿದ ಕ್ರೆಡಿಟ್ ಮಾತ್ರ ಕ್ಲೇಮ್ ಮಾಡಿ, ಮೊತ್ತವನ್ನು ಸರಿಪಡಿಸಿ.',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'ಖಚಿತವಿಲ್ಲ: ಫಾರ್ಮ್\u200cನಲ್ಲಿ ನಿಮ್ಮ ಆದಾಯಕ್ಕೆ ಕಾಣುವ ಪ್ರತಿ ಅನುಸೂಚಿ ನೋಡಿ, ಒಟ್ಟು ಸ್ಥೂಲ ಆದಾಯ ಮತ್ತು ಒಟ್ಟು ಆದಾಯ ತುಂಬಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'ಖಚಿತವಿಲ್ಲ: ನೀವು ಕ್ಲೇಮ್ ಮಾಡುವ ಕ್ರೆಡಿಟ್ ಅನ್ನು ಇತ್ತೀಚಿನ ರಿಟರ್ನ್\u200cನಲ್ಲಿ ಮುಂದೊಯ್ದ ಕ್ರೆಡಿಟ್\u200cನೊಂದಿಗೆ ಹೋಲಿಸಿ, ಇಲಾಖೆ ಮಾಡಿದ ಯಾವುದೇ ಬದಲಾವಣೆಯ ನಂತರ.',
    'Applies':
        'ಅನ್ವಯಿಸುತ್ತದೆ',
    'Does not apply':
        'ಅನ್ವಯಿಸುವುದಿಲ್ಲ',
    'Not relevant':
        'ಸಂಬಂಧವಿಲ್ಲ',
    'Last date to fix (15 days, section 263(7)(a))':
        'ಸರಿಪಡಿಸಲು ಕೊನೆಯ ದಿನಾಂಕ (15 ದಿನ, ಸೆಕ್ಷನ್ 263(7)(a))',
    'Days left':
        'ಉಳಿದ ದಿನಗಳು',
    'Days late':
        'ತಡವಾದ ದಿನಗಳು',
    'If not fixed in time':
        'ಸಮಯಕ್ಕೆ ಸರಿಪಡಿಸದಿದ್ದರೆ',
    'Invalid return':
        'ಅಮಾನ್ಯ ರಿಟರ್ನ್',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್\u200cನ ಸಮಯ ಇನ್ನೂ ಇದ್ದರೆ ಈಗಲೇ ಅದರಿಂದ ಸರಿಪಡಿಸಿ, ಇಲ್ಲದಿದ್ದರೆ ದೋಷದ ನೋಟಿಸ್ ಬಂದ ಹದಿನೈದು ದಿನಗಳೊಳಗೆ (ಸೆಕ್ಷನ್ 263(7)(a)).',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'ನಿಯಮ 166(1)ರ ನಾಲ್ಕು ಷರತ್ತುಗಳಿಂದ ಮಾತ್ರ ರಿಟರ್ನ್ ದೋಷಪೂರಿತವಾಗುತ್ತದೆ. ಕೆಳಗೆ ಗುರುತಿಸಿದವನ್ನು ಪರಿಶೀಲಿಸಿ.',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'ಆದರೂ ನೋಟಿಸ್ ಬಂದರೆ, ಅದರಲ್ಲಿರುವ ದೋಷವನ್ನು ಓದಿ ರಿಟರ್ನ್\u200cನ ಆ ಭಾಗವನ್ನು ಪರಿಶೀಲಿಸಿ: ನಿಯಮ 166(1)ರಲ್ಲಿ ಈ ನಾಲ್ಕು ಷರತ್ತುಗಳು ಮಾತ್ರ ಇವೆ.',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'ಸಮಯಕ್ಕೆ ದೋಷ ಸರಿಪಡಿಸದಿದ್ದರೆ ರಿಟರ್ನ್ ಅಮಾನ್ಯ, ನೀವು ಸಲ್ಲಿಸಿಯೇ ಇಲ್ಲದಂತೆ ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 263(7)(b)). ನಮ್ಮ ತಿಳಿವಳಿಕೆಯಲ್ಲಿ ಆಗ ತಡವಾದ ಅಥವಾ ಸಲ್ಲಿಸದ ರಿಟರ್ನ್\u200cನ ಬಡ್ಡಿ ಬೀಳಬಹುದು (ಸೆಕ್ಷನ್ 423), ಆ ರಿಟರ್ನ್\u200cನ ನಷ್ಟವನ್ನು ಮುಂದೊಯ್ಯಲಾಗದು (ಸೆಕ್ಷನ್ 121).',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'ಹದಿನೈದು ದಿನಗಳ ನಂತರ ಆದರೆ ನಿರ್ಧರಣೆಗೆ ಮೊದಲು ಸರಿಪಡಿಸಿದರೆ, ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿ ವಿಳಂಬ ಮನ್ನಿಸಬಹುದು (ಸೆಕ್ಷನ್ 263(7)(c)).',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'ಹದಿನೈದು ದಿನಗಳನ್ನು ನೋಟಿಸ್ ದಿನಾಂಕದ ಮರುದಿನದಿಂದ ಎಣಿಸಲಾಗಿದೆ. ಪೋರ್ಟಲ್\u200cನ FAQ ಅವನ್ನು ನೋಟಿಸ್ ಸಿಕ್ಕ ದಿನದಿಂದ ಎಣಿಸುತ್ತದೆ: ನಿಮ್ಮ ನೋಟಿಸ್\u200cನಲ್ಲಿರುವ ದಿನಾಂಕ ಪಾಲಿಸಿ, ಬೇಕಾದರೆ ಅವಧಿ ಮುಗಿಯುವ ಮೊದಲು ಹೆಚ್ಚು ಸಮಯ ಕೇಳಿ.',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'ಮಂಡಳಿ ಕೆಲವರಿಗೆ ಯಾವುದೇ ಷರತ್ತನ್ನು ತೆಗೆಯಬಹುದು ಅಥವಾ ಬದಲಿಸಬಹುದು (ನಿಯಮ 166(2)). ಈ ಪುಟ ಅಂತಹ ಅಧಿಸೂಚನೆಗಳನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ.',
    'How to answer the notice':
        'ನೋಟಿಸ್\u200cಗೆ ಹೇಗೆ ಉತ್ತರಿಸುವುದು',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್\u200cನಲ್ಲಿ: Pending Actions, ನಂತರ e-Proceedings, ನಂತರ View Notice.',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree ಆಯ್ದು ಸರಿಪಡಿಸಿದ ರಿಟರ್ನ್ ಅಪ್\u200cಲೋಡ್ ಮಾಡಿ, ಅಥವಾ Disagree ಆಯ್ದು ರಿಟರ್ನ್ ಏಕೆ ದೋಷಪೂರಿತವಲ್ಲ ಎಂದು ಬರೆಯಿರಿ.',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID ಇಟ್ಟುಕೊಳ್ಳಿ, ಸರಿಪಡಿಸಿದ ರಿಟರ್ನ್ ಅನ್ನು ಇ-ವೆರಿಫೈ ಮಾಡಿ.',
    'Value':
        'ಮೌಲ್ಯ',
    'Notice explainer':
        'ನೋಟಿಸ್ ವಿವರಣೆ',
    'Revised return checker':
        'ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್ ಪರಿಶೀಲನೆ',
    'Tax audit checker':
        'ತೆರಿಗೆ ಆಡಿಟ್ ಪರಿಶೀಲನೆ',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'ನಿಮ್ಮ ರಿಟರ್ನ್ $1ದೋಷಪೂರಿತ$2ವಾಗಿ ಕಾಣುತ್ತದೆ'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'ನಿಮ್ಮ ರಿಟರ್ನ್ $3 ಕಾರಣಗಳಿಂದ $1ದೋಷಪೂರಿತ$2ವಾಗಿ ಕಾಣುತ್ತದೆ'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     '$1ಖಚಿತವಿಲ್ಲದ$2 ಭಾಗಗಳನ್ನು ಪರಿಶೀಲಿಸಿ'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'ನಾಲ್ಕು ಷರತ್ತುಗಳಲ್ಲಿ ಯಾವುದೂ $1ಅನ್ವಯಿಸುವುದಿಲ್ಲ$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1ರೊಳಗೆ ಸರಿಪಡಿಸಿ: ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್\u200cನಲ್ಲಿ ಸರಿಪಡಿಸಿದ ರಿಟರ್ನ್\u200cನೊಂದಿಗೆ ನೋಟಿಸ್\u200cಗೆ ಉತ್ತರಿಸಿ.'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'ಹದಿನೈದು ದಿನಗಳು $1ರಂದು ಮುಗಿದಿವೆ. ಆದರೂ ಸರಿಪಡಿಸಿ: ನಿರ್ಧರಣೆಗೆ ಮೊದಲು ನಿರ್ಧರಣಾ ಅಧಿಕಾರಿ ರಿಟರ್ನ್ ಅನ್ನು ಮಾನ್ಯವೆಂದು ಪರಿಗಣಿಸಬಹುದು (ಸೆಕ್ಷನ್ 263(7)(c)).'),
    ('^(\\d+) days?$',
     '$1 ದಿನ'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
