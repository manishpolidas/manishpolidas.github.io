"""kn page kn/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='ಪರ್ಯಾಯ ಕನಿಷ್ಠ ತೆರಿಗೆ (AMT) ಕ್ಯಾಲ್ಕುಲೇಟರ್',
    title='ಪರ್ಯಾಯ ಕನಿಷ್ಠ ತೆರಿಗೆ (AMT) ಕ್ಯಾಲ್ಕುಲೇಟರ್: ಫರ್ಮ್, LLP ಮತ್ತು ಇತರರಿಗೆ' + " | " + C.SITE_NAME,
    desc='ಸೆಕ್ಷನ್ 206(2) ಪ್ರಕಾರ 2026-27ರ ಪರ್ಯಾಯ ಕನಿಷ್ಠ ತೆರಿಗೆ: ಹೊಂದಿಸಿದ ಒಟ್ಟು ಆದಾಯ, ಸಾಮಾನ್ಯ ತೆರಿಗೆಯೊಂದಿಗೆ ಹೋಲಿಕೆ, ಮುಂದಕ್ಕೆ ಒಯ್ಯುವ ಕ್ರೆಡಿಟ್.',
    blurb='ಲಾಭದ ಮೇಲೆ ಕಡಿತ ಪಡೆಯುವ ಫರ್ಮ್, LLP, ಸಹಕಾರ ಸಂಘ ಅಥವಾ ವ್ಯಕ್ತಿಗೆ: ಪರ್ಯಾಯ ಕನಿಷ್ಠ ತೆರಿಗೆ, ಅದು ಸಾಮಾನ್ಯ ತೆರಿಗೆಗಿಂತ ಹೆಚ್ಚೇ, ಮುಂದಕ್ಕೆ ಹೋಗುವ ಕ್ರೆಡಿಟ್.',
    h1='ಪರ್ಯಾಯ ಕನಿಷ್ಠ ತೆರಿಗೆ (AMT) ಕ್ಯಾಲ್ಕುಲೇಟರ್',
    lede='ಲಾಭದ ಮೇಲೆ ಕಡಿತ ಪಡೆಯುವ ಫರ್ಮ್, LLP, ಸಹಕಾರ ಸಂಘ ಅಥವಾ ವ್ಯಕ್ತಿ ಹೊಂದಿಸಿದ ಒಟ್ಟು ಆದಾಯದ ಕನಿಷ್ಠ {rate} ತೆರಿಗೆ ಕಟ್ಟಬೇಕು. ವರ್ಷದ ಅಂಕಿಗಳನ್ನು ನಮೂದಿಸಿ, AMT ನಿಮ್ಮ ಸಾಮಾನ್ಯ ತೆರಿಗೆಗಿಂತ ಹೆಚ್ಚೇ ಮತ್ತು ಎಷ್ಟು ಕ್ರೆಡಿಟ್ ಉಳಿಯುತ್ತದೆ ಎಂದು ನೋಡಿ.'.format(**R),
    small='ತೆರಿಗೆ ವರ್ಷ 2026-27, ನಿವಾಸಿ, ಎಲ್ಲ ಆದಾಯ ಸಾಮಾನ್ಯ ದರಗಳಲ್ಲಿ (ವಿಶೇಷ ದರದ ಬಂಡವಾಳ ಲಾಭ ಇಲ್ಲ), ವಿದೇಶಿ ತೆರಿಗೆ ಕ್ರೆಡಿಟ್ ಇಲ್ಲ. ಸಾಮಾನ್ಯ ತೆರಿಗೆ ಮತ್ತು AMT ಎರಡರಲ್ಲೂ ಸರ್\u200cಚಾರ್ಜ್ (ಮಾರ್ಜಿನಲ್ ರಿಲೀಫ್ ಸಹಿತ) ಮತ್ತು ಸೆಸ್ ಸೇರಿಸಲಾಗಿದೆ, ರಿಟರ್ನ್ ಫಾರ್ಮ್\u200cಗಳಲ್ಲಿ ಇರುವಂತೆ; ಚಾರ್ಟರ್ಡ್ ಅಕೌಂಟೆಂಟ್ ಬಳಿ ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.' + ' ' + SHORT,
    secs=[
        ('ಇದು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ', [
            'ಹೊಂದಿಸಿದ ಒಟ್ಟು ಆದಾಯ: ಒಟ್ಟು ಆದಾಯ, ಅದಕ್ಕೆ ಸೆಕ್ಷನ್ 138ರಿಂದ 152 (149 ಅಲ್ಲ) ಕಡಿತಗಳನ್ನು ಸೇರಿಸಿ, ಮತ್ತು ಸೆಕ್ಷನ್ 46 ಕಡಿತದಿಂದ ಆ ಆಸ್ತಿಗಳಿಗೆ ಸಿಗುತ್ತಿದ್ದ ಸವಕಳಿಯನ್ನು ಕಳೆದು (ಸೆಕ್ಷನ್ 206(2)(b)(i)).',
            'AMT: ಹೊಂದಿಸಿದ ಒಟ್ಟು ಆದಾಯದ {rate}; ಸಹಕಾರ ಸಂಘಕ್ಕೆ {coop}, ಪರಿವರ್ತನೀಯ ವಿದೇಶಿ ವಿನಿಮಯದಲ್ಲಿ ಮಾತ್ರ ಗಳಿಸುವ IFSC ಘಟಕಕ್ಕೆ {ifsc}. ಸಾಮಾನ್ಯ ತೆರಿಗೆಯಂತೆಯೇ ಸರ್\u200cಚಾರ್ಜ್ ಮತ್ತು ಸೆಸ್ ಸೇರುತ್ತವೆ.'.format(**R),
            'ಯಾವುದನ್ನು ಕಟ್ಟುತ್ತೀರಿ: ಸಾಮಾನ್ಯ ತೆರಿಗೆ AMTಗಿಂತ ಕಡಿಮೆ ಇದ್ದರೆ ನೀವು AMT ಕಟ್ಟುತ್ತೀರಿ (ಸೆಕ್ಷನ್ 206(2)(a)).',
            'ಕ್ರೆಡಿಟ್: ಸಾಮಾನ್ಯ ತೆರಿಗೆಗಿಂತ ಹೆಚ್ಚು ಕಟ್ಟಿದ AMT ಕ್ರೆಡಿಟ್ ಆಗುತ್ತದೆ. ಮುಂದಿನ ಯಾವುದೇ ವರ್ಷದಲ್ಲಿ ಸಾಮಾನ್ಯ ತೆರಿಗೆ AMTಗಿಂತ ಹೆಚ್ಚಾದಾಗ, ಆ ವ್ಯತ್ಯಾಸದವರೆಗೆ ಹೊಂದಾಣಿಕೆ ಆಗುತ್ತದೆ, ಗರಿಷ್ಠ {yrs} ತೆರಿಗೆ ವರ್ಷಗಳು. ಇದಕ್ಕೆ ಬಡ್ಡಿ ಸಿಗುವುದಿಲ್ಲ.'.format(**R),
        ]),
        ('ಇದು ಯಾರಿಗೆ ಅನ್ವಯಿಸುವುದಿಲ್ಲ', [
            'ಸೆಕ್ಷನ್ 138ರಿಂದ 152 (149 ಹೊರತು) ಅಥವಾ ಸೆಕ್ಷನ್ 46ರ ಅಡಿ ಯಾವುದೇ ಕಡಿತ ಪಡೆಯದವರು.',
            'ಹೊಸ ತೆರಿಗೆ ಪದ್ಧತಿ (ಸೆಕ್ಷನ್ 202), ಮತ್ತು ಸೆಕ್ಷನ್ 203 ಅಥವಾ 204ರ ದರ ಆಯ್ದ ಸಹಕಾರ ಸಂಘ (ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸಂಘವನ್ನು ಸಾಮಾನ್ಯ ದರಗಳಲ್ಲಿ ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ).',
            'ಹೊಂದಿಸಿದ ಒಟ್ಟು ಆದಾಯ {free}ವರೆಗೆ ಇರುವ ವ್ಯಕ್ತಿ ಅಥವಾ HUF.'.format(**R),
            'ಕಂಪನಿಗಳು: ಅವುಗಳಿಗೆ ಇದರ ಬದಲು ಬುಕ್ ಪ್ರಾಫಿಟ್ ಮೇಲೆ ಕನಿಷ್ಠ ಪರ್ಯಾಯ ತೆರಿಗೆ (MAT) ಇದೆ (ಸೆಕ್ಷನ್ 206(1)).',
        ]),
        ('ಪ್ರಶ್ನೆಗಳು', [
            'LLP ಏಕೆ AMT ಕಟ್ಟುತ್ತದೆ? ಸ್ಟಾರ್ಟಪ್ ಕಡಿತ (ಸೆಕ್ಷನ್ 140) ಪಡೆಯುವ LLPಯ ಸಾಮಾನ್ಯ ತೆರಿಗೆ AMTಗಿಂತ ತುಂಬ ಕೆಳಗೆ ಇಳಿಯಬಹುದು. ಆಗ ಅದು AMT ಕಟ್ಟುತ್ತದೆ, ಹೆಚ್ಚುವರಿ ಮೊತ್ತ ನಂತರ ಕ್ರೆಡಿಟ್ ಆಗಿ ಮರಳಿ ಉಪಯೋಗಕ್ಕೆ ಬರುತ್ತದೆ.',
            'ವರದಿ ಬೇಕೇ? ಹೌದು: ಗಡುವು ದಿನಾಂಕಕ್ಕೆ ಮೊದಲು Form No. 67 (ನಿಯಮ 138)ರಲ್ಲಿ ಅಕೌಂಟೆಂಟ್ ವರದಿ (ಸೆಕ್ಷನ್ 206(2)(j)).',
            'AMT ಅನ್ವಯಿಸದ ವರ್ಷದಲ್ಲಿ ಹಳೆಯ ಕ್ರೆಡಿಟ್ ಬಳಸಬಹುದೇ? ಹೌದು, ಸಾಮಾನ್ಯ ತೆರಿಗೆಯಿಂದ AMT ಕಳೆದಷ್ಟು ಮಟ್ಟಿಗೆ (ಸೆಕ್ಷನ್ 206(2)(i)).',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'ಯಾರು ಕಟ್ಟುತ್ತಾರೆ',
    'You are':
        'ನೀವು',
    'An individual':
        'ವ್ಯಕ್ತಿ',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'ಫರ್ಮ್ ಅಥವಾ LLP',
    'A co-operative society':
        'ಸಹಕಾರ ಸಂಘ',
    'Tax regime':
        'ತೆರಿಗೆ ಪದ್ಧತಿ',
    'Old regime':
        'ಹಳೆಯ ಪದ್ಧತಿ',
    'New regime':
        'ಹೊಸ ಪದ್ಧತಿ',
    'Individuals and HUFs only':
        'ವ್ಯಕ್ತಿಗಳು ಮತ್ತು HUF ಮಾತ್ರ',
    'Age on 31 March 2027':
        '31 ಮಾರ್ಚ್ 2027ರಂದು ವಯಸ್ಸು',
    'Individuals only':
        'ವ್ಯಕ್ತಿಗಳು ಮಾತ್ರ',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'ನೀವು ಪರಿವರ್ತನೀಯ ವಿದೇಶಿ ವಿನಿಮಯದಲ್ಲಿ ಮಾತ್ರ ಗಳಿಸುವ IFSC ಘಟಕವೇ?',
    'Tax year 2026-27':
        'ತೆರಿಗೆ ವರ್ಷ 2026-27',
    'Total income':
        'ಒಟ್ಟು ಆದಾಯ',
    'After all deductions':
        'ಎಲ್ಲ ಕಡಿತಗಳ ನಂತರ',
    'Deductions under sections 138 to 152':
        'ಸೆಕ್ಷನ್ 138ರಿಂದ 152ರ ಅಡಿ ಕಡಿತಗಳು',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'ಸ್ಟಾರ್ಟಪ್, ಮೂಲಸೌಕರ್ಯ ಮತ್ತು ಲಾಭದ ಮೇಲಿನ ಇತರ ಕಡಿತಗಳು (ಹಳೆಯ 80-IAರಿಂದ 80RRB), ಸೆಕ್ಷನ್ 149 ಅಲ್ಲ',
    'Section 46 deduction':
        'ಸೆಕ್ಷನ್ 46 ಕಡಿತ',
    'Capital spending of a specified business (old 35AD)':
        'ನಿರ್ದಿಷ್ಟ ವ್ಯವಹಾರದ ಬಂಡವಾಳ ವೆಚ್ಚ (ಹಳೆಯ 35AD)',
    'Depreciation those assets would have got':
        'ಆ ಆಸ್ತಿಗಳಿಗೆ ಸಿಗುತ್ತಿದ್ದ ಸವಕಳಿ',
    'Under section 33':
        'ಸೆಕ್ಷನ್ 33ರ ಅಡಿ',
    'AMT credit from earlier years':
        'ಹಿಂದಿನ ವರ್ಷಗಳ AMT ಕ್ರೆಡಿಟ್',
    'AMT credit brought forward':
        'ಮುಂದಕ್ಕೆ ತಂದ AMT ಕ್ರೆಡಿಟ್',
    'Your alternate minimum tax':
        'ನಿಮ್ಮ ಪರ್ಯಾಯ ಕನಿಷ್ಠ ತೆರಿಗೆ',
    'Enter your total income and the deductions you claimed.':
        'ನಿಮ್ಮ ಒಟ್ಟು ಆದಾಯ ಮತ್ತು ಪಡೆದ ಕಡಿತಗಳನ್ನು ನಮೂದಿಸಿ.',
    'Firm, company or sole proprietor: tax compared':
        'ಫರ್ಮ್, ಕಂಪನಿ ಅಥವಾ ಏಕಮಾಲೀಕ: ತೆರಿಗೆ ಹೋಲಿಕೆ',
    'Tax saved by the section 46 write-off':
        'ಸೆಕ್ಷನ್ 46ರ ಪೂರ್ಣ ಕಡಿತದಿಂದ ತೆರಿಗೆ ಉಳಿತಾಯ',
    'Work out your advance tax':
        'ನಿಮ್ಮ ಮುಂಗಡ ತೆರಿಗೆ ಲೆಕ್ಕ ಹಾಕಿ',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'ನೀವು ಸೆಕ್ಷನ್ 138ರಿಂದ 152 (149 ಹೊರತು) ಅಥವಾ ಸೆಕ್ಷನ್ 46ರ ಅಡಿ ಕಡಿತ ಪಡೆದರೆ ಮಾತ್ರ AMT ಅನ್ವಯಿಸುತ್ತದೆ (ಸೆಕ್ಷನ್ 206(2)(c)).',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'ಹೊಸ ತೆರಿಗೆ ಪದ್ಧತಿಯಲ್ಲಿ AMT ಅನ್ವಯಿಸುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 206(2)(d)(ii)).',
    'Adjusted total income':
        'ಹೊಂದಿಸಿದ ಒಟ್ಟು ಆದಾಯ',
    'Regular tax':
        'ಸಾಮಾನ್ಯ ತೆರಿಗೆ',
    'Tax payable':
        'ಕಟ್ಟಬೇಕಾದ ತೆರಿಗೆ',
    'AMT credit made this year':
        'ಈ ವರ್ಷ ಆದ AMT ಕ್ರೆಡಿಟ್',
    'AMT credit set off this year':
        'ಈ ವರ್ಷ ಹೊಂದಾಣಿಕೆ ಮಾಡಿದ AMT ಕ್ರೆಡಿಟ್',
    'AMT credit carried forward':
        'ಮುಂದಕ್ಕೆ ಒಯ್ಯುವ AMT ಕ್ರೆಡಿಟ್',
    'As you entered':
        'ನೀವು ನಮೂದಿಸಿದಂತೆ',
    'Add: deductions under sections 138 to 152':
        'ಸೇರಿಸಿ: ಸೆಕ್ಷನ್ 138ರಿಂದ 152ರ ಕಡಿತಗಳು',
    'Section 206(2)(b)(i)(I)':
        'ಸೆಕ್ಷನ್ 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'ಸೇರಿಸಿ: ಸೆಕ್ಷನ್ 46 ಕಡಿತ, ಸವಕಳಿ ಕಳೆದು',
    'Section 206(2)(b)(i)':
        'ಸೆಕ್ಷನ್ 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'ಸಾಮಾನ್ಯ ತೆರಿಗೆ, ಸರ್\u200cಚಾರ್ಜ್ ಮತ್ತು ಸೆಸ್ ಸಹಿತ',
    'On total income':
        'ಒಟ್ಟು ಆದಾಯದ ಮೇಲೆ',
    'AMT, with surcharge and cess':
        'AMT, ಸರ್\u200cಚಾರ್ಜ್ ಮತ್ತು ಸೆಸ್ ಸಹಿತ',
    'Less: AMT credit set off':
        'ಕಳೆಯಿರಿ: ಹೊಂದಾಣಿಕೆ ಮಾಡಿದ AMT ಕ್ರೆಡಿಟ್',
    'Up to regular tax less AMT, section 206(2)(g)':
        'ಸಾಮಾನ್ಯ ತೆರಿಗೆಯಿಂದ AMT ಕಳೆದಷ್ಟು ಮಟ್ಟಿಗೆ, ಸೆಕ್ಷನ್ 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, ಸೆಕ್ಷನ್ 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'ಗಡುವು ದಿನಾಂಕಕ್ಕೆ ಮೊದಲು Form No. 67 (ನಿಯಮ 138)ರಲ್ಲಿ ಅಕೌಂಟೆಂಟ್ ವರದಿ ಬೇಕು (ಸೆಕ್ಷನ್ 206(2)(j)).',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'ಈ ವರ್ಷ ಯಾವುದೇ ಕ್ರೆಡಿಟ್ ಹೊಂದಾಣಿಕೆ ಮಾಡಲಾಗದು: ಸಾಮಾನ್ಯ ತೆರಿಗೆ AMTಗಿಂತ ಹೆಚ್ಚಿಲ್ಲ.',
    'Regular tax is worked out in the old regime, at slab rates.':
        'ಸಾಮಾನ್ಯ ತೆರಿಗೆಯನ್ನು ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ, ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ಲೆಕ್ಕಹಾಕಲಾಗಿದೆ.',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT ಕ್ರೆಡಿಟ್\u200cಗೆ ಬಡ್ಡಿ ಸಿಗುವುದಿಲ್ಲ (ಸೆಕ್ಷನ್ 206(2)(f)).',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ನೀವು ಪರ್ಯಾಯ ಕನಿಷ್ಠ ತೆರಿಗೆ ಕಟ್ಟುತ್ತೀರಿ: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ನೀವು ಸಾಮಾನ್ಯ ತೆರಿಗೆ ಕಟ್ಟುತ್ತೀರಿ: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'ಇದು ನಿಮ್ಮ $2 ಸಾಮಾನ್ಯ ತೆರಿಗೆಗಿಂತ $1 ಹೆಚ್ಚು. ಈ $3 ಮುಂದಿನ ವರ್ಷಗಳಿಗೆ ಕ್ರೆಡಿಟ್, ಸಾಮಾನ್ಯ ತೆರಿಗೆ AMTಗಿಂತ ಹೆಚ್ಚಾದಾಗ, ಗರಿಷ್ಠ $4 ತೆರಿಗೆ ವರ್ಷಗಳು.'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT ಅನ್ವಯಿಸುವುದಿಲ್ಲ: ನಿಮ್ಮ ಹೊಂದಿಸಿದ ಒಟ್ಟು ಆದಾಯ $1ಕ್ಕಿಂತ ಹೆಚ್ಚಿಲ್ಲ (ಸೆಕ್ಷನ್ 206(2)(d)(iii)).'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 ಸಾಮಾನ್ಯ ತೆರಿಗೆ $2 AMTಗಿಂತ ಕಡಿಮೆ ಇಲ್ಲ, ಆದ್ದರಿಂದ AMT ಕಟ್ಟಬೇಕಿಲ್ಲ.'),
    ('^AMT at ([\\d.]+%)$',
     '$1 ದರದಲ್ಲಿ AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'ಹೊಂದಿಸಿದ ಒಟ್ಟು ಆದಾಯದ $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
