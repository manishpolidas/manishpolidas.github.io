"""kn page kn/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27ರ ರಿಟರ್ನ್: ದಾರಿಗಳು, ಶುಲ್ಕ, ಬಡ್ಡಿ',
    title='2026-27ರ ರಿಟರ್ನ್ ತಪ್ಪಿತೇ ಅಥವಾ ತಪ್ಪಾಗಿದೆಯೇ? ದಾರಿಗಳು, ಶುಲ್ಕ, ಬಡ್ಡಿ' + " | " + C.SITE_NAME,
    desc='2026-27ರ ರಿಟರ್ನ್ ತಪ್ಪಿತೇ ಅಥವಾ ತಪ್ಪಾಗಿದೆಯೇ? ಯಾವುದೇ ದಿನಾಂಕಕ್ಕೆ ನೋಡಿ: ಕೊನೆಯ ದಿನಾಂಕ, ತಡವಾದ, ಪರಿಷ್ಕೃತ, ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ ಅವಧಿ, ತಡ ಶುಲ್ಕ, ಬಡ್ಡಿ.',
    blurb='2026-27ರ ರಿಟರ್ನ್ ಸಲ್ಲಿಸಲಿಲ್ಲವೇ ಅಥವಾ ತಪ್ಪು ಸಿಕ್ಕಿದೆಯೇ? ಏಪ್ರಿಲ್ 2027ರಿಂದ ಯಾವುದೇ ದಿನಾಂಕದಂದು ತೆರೆದಿರುವ ದಾರಿಗಳು: ತಡವಾದ, ಪರಿಷ್ಕೃತ ಅಥವಾ ನವೀಕರಿಸಿದ ರಿಟರ್ನ್, ಶುಲ್ಕ, ಬಡ್ಡಿ.',
    h1='2026-27ರ ರಿಟರ್ನ್ ತಪ್ಪಿತೇ ಅಥವಾ ತಪ್ಪಾಗಿದೆಯೇ? ನಿಮ್ಮ ದಾರಿಗಳು, ಶುಲ್ಕ, ಬಡ್ಡಿ',
    lede='ತೆರಿಗೆ ವರ್ಷ 2026-27 ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಅಡಿಯ ಮೊದಲ ವರ್ಷ; ಅದರ ರಿಟರ್ನ್ ಅನ್ನು ಏಪ್ರಿಲ್ 2027ರಿಂದ ಸಲ್ಲಿಸಬಹುದು. ನಿಮ್ಮ ಆದಾಯ ಯಾವ ಬಗೆಯದು, ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ್ದೀರಾ, ಅದರಲ್ಲಿ ಬದಲಾವಣೆ ಬೇಕೇ ಎಂದು ತಿಳಿಸಿ. ಆ ದಿನಾಂಕದಂದು ತೆರೆದಿರುವ ದಾರಿ, ಅದರ ಕೊನೆಯ ದಿನ, ಶುಲ್ಕ ಮತ್ತು ಪಾವತಿಸದ ತೆರಿಗೆಯ ಮೇಲಿನ ಬಡ್ಡಿ ಕಾಣುತ್ತದೆ.',
    small='ತೆರಿಗೆ ವರ್ಷ 2026-27 ಮತ್ತು ಸಾಮಾನ್ಯ ಪ್ರಕರಣಗಳಿಗೆ ಮಾತ್ರ: ಮೌಲ್ಯಮಾಪನ (assessment), ಶೋಧ ಅಥವಾ ಸಮೀಕ್ಷೆ ನಡೆಯುತ್ತಿರುವ ವರ್ಷವಲ್ಲ, ಟ್ರಾನ್ಸ್\u200cಫರ್ ಪ್ರೈಸಿಂಗ್ ವರದಿಯ ಪ್ರಕರಣವೂ ಅಲ್ಲ. ' + SHORT,
    secs=[
        ('2026-27ರ ದಾರಿಗಳು ಮತ್ತು ದಿನಾಂಕಗಳು', [
            'ಮೂಲ ರಿಟರ್ನ್ (ಸೆಕ್ಷನ್ 263(1)): 31 ಜುಲೈ 2027ರೊಳಗೆ; ಆಡಿಟ್ ಇಲ್ಲದ ವ್ಯವಹಾರ ಆದಾಯ ಇದ್ದರೆ 31 ಆಗಸ್ಟ್ 2027, ಆಡಿಟ್ ಇದ್ದರೆ 31 ಅಕ್ಟೋಬರ್ 2027. ಶುಲ್ಕವಿಲ್ಲ.',
            'ತಡವಾದ ರಿಟರ್ನ್ (ಸೆಕ್ಷನ್ 263(4)): 31 ಡಿಸೆಂಬರ್ 2027ರವರೆಗೆ, ಅಂದರೆ ತೆರಿಗೆ ವರ್ಷ ಮುಗಿದ ಒಂಬತ್ತು ತಿಂಗಳೊಳಗೆ. ತಡ ಶುಲ್ಕ: ಒಟ್ಟು ಆದಾಯ ₹5 ಲಕ್ಷವರೆಗೆ ಇದ್ದರೆ ₹1,000, ಅದಕ್ಕಿಂತ ಹೆಚ್ಚಿದ್ದರೆ ₹5,000 (ಸೆಕ್ಷನ್ 428(a)), ಜೊತೆಗೆ ಪಾವತಿಸದ ತೆರಿಗೆಗೆ ತಿಂಗಳಿಗೆ 1% ಬಡ್ಡಿ (ಸೆಕ್ಷನ್ 423).',
            'ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್ (ಸೆಕ್ಷನ್ 263(5), ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026 ಬದಲಿಸಿದಂತೆ): 31 ಮಾರ್ಚ್ 2028ರವರೆಗೆ, ಅಂದರೆ ತೆರಿಗೆ ವರ್ಷ ಮುಗಿದ ಹನ್ನೆರಡು ತಿಂಗಳೊಳಗೆ. 31 ಡಿಸೆಂಬರ್ 2027ರ ನಂತರ ಅದೇ ಶುಲ್ಕ (ಸೆಕ್ಷನ್ 428(b)).',
            'ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ (ಸೆಕ್ಷನ್ 263(6)): 31 ಮಾರ್ಚ್ 2032ರವರೆಗೆ, ಮುಂದಿನ ಹಣಕಾಸು ವರ್ಷದ ಕೊನೆಯಿಂದ 48 ತಿಂಗಳು, ತೆರಿಗೆ ಮತ್ತು ಬಡ್ಡಿಯ 25%ರಿಂದ 70% ಹೆಚ್ಚುವರಿ ತೆರಿಗೆಯೊಂದಿಗೆ.',
        ]),
        ('ಹೇಗೆ ಬಳಸುವುದು', [
            'ನಿಮ್ಮ ಆದಾಯದ ಬಗೆಯನ್ನು ಆರಿಸಿ, ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ್ದೀರಾ ಮತ್ತು ಅದರಲ್ಲಿ ಬದಲಾವಣೆ ಬೇಕೇ ಎಂದು ತಿಳಿಸಿ.',
            'ಬೇಕಿದ್ದರೆ ಒಟ್ಟು ಆದಾಯ ಮತ್ತು ಪಾವತಿಸದ ತೆರಿಗೆ ನಮೂದಿಸಿ: ಆದಾಯ ಶುಲ್ಕವನ್ನು, ಬಾಕಿ ತೆರಿಗೆ ಬಡ್ಡಿಯನ್ನು ನಿರ್ಧರಿಸುತ್ತವೆ.',
            'ದಿನಾಂಕ ಖಾಲಿ ಬಿಟ್ಟರೆ ಭಾರತದ ಇಂದಿನ ದಿನಾಂಕ; 31 ಮಾರ್ಚ್ 2027ರ ನಂತರದ ದಿನಾಂಕ ಆರಿಸಿ ಆಗ ಏನು ತೆರೆದಿರುತ್ತದೆ ಎಂದು ನೋಡಿ.',
        ]),
        ('ನೆನಪಿಡಿ', [
            '2026-27ರ ರಿಟರ್ನ್ ಅನ್ನು ತೆರಿಗೆ ವರ್ಷ ಮುಗಿದ (31 ಮಾರ್ಚ್ 2027) ನಂತರವೇ ಸಲ್ಲಿಸಬಹುದು. 25 ಡಿಸೆಂಬರ್ 2026ರವರೆಗೆ ಪೋರ್ಟಲ್\u200cನಲ್ಲಿ 2026-27ರ ನಮೂನೆಗಳು ಬಂದಿರಲಿಲ್ಲ: ಸಲ್ಲಿಸುವ ಮೊದಲು ದಿನಾಂಕ ಮತ್ತು ಶುಲ್ಕವನ್ನು ಅಲ್ಲಿ ಪರಿಶೀಲಿಸಿ.',
            'ಈ ದಿನಾಂಕಗಳು ಮತ್ತು ಮೊತ್ತಗಳು ಕಾಯ್ದೆಯನ್ನು ನಮ್ಮ ತಿಳುವಳಿಕೆಯಂತೆ ಓದಿ ನೀಡಿದವು. ಯಾವುದೇ ರಿಟರ್ನ್ 30 ದಿನಗಳೊಳಗೆ ಇ-ಪರಿಶೀಲನೆ ಆದರೆ ಮಾತ್ರ ಲೆಕ್ಕಕ್ಕೆ ಬರುತ್ತದೆ.',
            'ಈ ಪುಟ ಏನನ್ನೂ ಸಲ್ಲಿಸುವುದಿಲ್ಲ, ವಿಳಂಬ ಮನ್ನಾದ ಬಗ್ಗೆ ನಿರ್ಧರಿಸುವುದಿಲ್ಲ, ನವೆಂಬರ್ 30ರ ಟ್ರಾನ್ಸ್\u200cಫರ್ ಪ್ರೈಸಿಂಗ್ ಪ್ರಕರಣಗಳನ್ನು ನೋಡುವುದಿಲ್ಲ.',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'ನಿಮ್ಮ 2026-27ರ ರಿಟರ್ನ್',
    'Your income':
        'ನಿಮ್ಮ ಆದಾಯ',
    'Salary, pension or other income':
        'ಸಂಬಳ, ಪಿಂಚಣಿ ಅಥವಾ ಇತರ ಆದಾಯ',
    'Business, no audit':
        'ವ್ಯವಹಾರ, ಆಡಿಟ್ ಇಲ್ಲ',
    'Accounts audited':
        'ಖಾತೆಗಳಿಗೆ ಆಡಿಟ್ ಇದೆ',
    'Filed your 2026-27 return?':
        '2026-27ರ ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ್ದೀರಾ?',
    'Not yet':
        'ಇನ್ನೂ ಇಲ್ಲ',
    'If filed: need to change something?':
        'ಸಲ್ಲಿಸಿದ್ದರೆ: ಏನಾದರೂ ಬದಲಿಸಬೇಕೇ?',
    'Correct a mistake or add income':
        'ತಪ್ಪು ಸರಿಪಡಿಸಬೇಕು ಅಥವಾ ಆದಾಯ ಸೇರಿಸಬೇಕು',
    'Fee and interest':
        'ಶುಲ್ಕ ಮತ್ತು ಬಡ್ಡಿ',
    'Total income for 2026-27':
        '2026-27ರ ಒಟ್ಟು ಆದಾಯ',
    'Tax unpaid at the due date':
        'ಕೊನೆಯ ದಿನಾಂಕದಂದು ಪಾವತಿಸದ ತೆರಿಗೆ',
    'Your tax less TDS and advance tax':
        'ನಿಮ್ಮ ತೆರಿಗೆಯಿಂದ TDS ಮತ್ತು ಮುಂಗಡ ತೆರಿಗೆ ಕಳೆದು',
    'Check another date':
        'ಬೇರೆ ದಿನಾಂಕ ನೋಡಿ',
    'Blank is today; pick a date to plan ahead':
        'ಖಾಲಿ ಇದ್ದರೆ ಇಂದು; ಮುಂಚಿತವಾಗಿ ಯೋಜಿಸಲು ದಿನಾಂಕ ಆರಿಸಿ',
    'Your routes':
        'ನಿಮ್ಮ ದಾರಿಗಳು',
    'Choose whether you filed your 2026-27 return.':
        'ನೀವು 2026-27ರ ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದ್ದೀರಾ ಎಂದು ಆರಿಸಿ.',
    'Work out the late fee and interest':
        'ತಡ ಶುಲ್ಕ ಮತ್ತು ಬಡ್ಡಿ ಲೆಕ್ಕ ಹಾಕಿ',
    'Work out the tax on an updated return':
        'ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ ಮೇಲಿನ ತೆರಿಗೆ ಲೆಕ್ಕ ಹಾಕಿ',
    '1 day left':
        '1 ದಿನ ಉಳಿದಿದೆ',
    'today is the last day':
        'ಇಂದೇ ಕೊನೆಯ ದಿನ',
    'Every window for 2026-27 has closed.':
        '2026-27ರ ಎಲ್ಲ ದಾರಿಗಳೂ ಮುಚ್ಚಿವೆ.',
    'Enter the tax unpaid at the due date to see the interest.':
        'ಬಡ್ಡಿ ನೋಡಲು ಕೊನೆಯ ದಿನಾಂಕದಂದು ಪಾವತಿಸದ ತೆರಿಗೆ ನಮೂದಿಸಿ.',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ ಆದಾಯ ಅಥವಾ ತೆರಿಗೆಯನ್ನು ಮಾತ್ರ ಸೇರಿಸಬಲ್ಲದು. ನಿಮ್ಮ ತೆರಿಗೆ ಕಡಿಮೆ ಮಾಡುವ ತಪ್ಪನ್ನು ಹೀಗೆ ಸರಿಪಡಿಸಲಾಗದು.',
    'Route':
        'ದಾರಿ',
    'On this date':
        'ಈ ದಿನಾಂಕದಂದು',
    'Cost':
        'ವೆಚ್ಚ',
    'Original return':
        'ಮೂಲ ರಿಟರ್ನ್',
    'Belated return (not filed)':
        'ತಡವಾದ ರಿಟರ್ನ್ (ಸಲ್ಲಿಸಿಲ್ಲ)',
    'Revised return (filed)':
        'ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್ (ಸಲ್ಲಿಸಿದೆ)',
    'Updated return':
        'ನವೀಕರಿಸಿದ ರಿಟರ್ನ್',
    'No fee':
        'ಶುಲ್ಕವಿಲ್ಲ',
    'Fee by income':
        'ಆದಾಯಕ್ಕೆ ತಕ್ಕ ಶುಲ್ಕ',
    'Fee by income, plus interest':
        'ಆದಾಯಕ್ಕೆ ತಕ್ಕ ಶುಲ್ಕ, ಜೊತೆಗೆ ಬಡ್ಡಿ',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'ಶುಲ್ಕ $1 ಆಗುತ್ತದೆಯೇ $2 ಆಗುತ್ತದೆಯೇ ಎಂದು ಇದು ನಿರ್ಧರಿಸುತ್ತದೆ'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2ವರೆಗಿನ ಆದಾಯಕ್ಕೆ $1, ಅದಕ್ಕಿಂತ ಹೆಚ್ಚಿದ್ದರೆ $3 (ರಿಟರ್ನ್ ಕಡ್ಡಾಯವಲ್ಲದಿದ್ದರೆ ಶುಲ್ಕವಿಲ್ಲ)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2ವರೆಗಿನ ಆದಾಯಕ್ಕೆ $1, ಅದಕ್ಕಿಂತ ಹೆಚ್ಚಿದ್ದರೆ $3'),
    ('^(\\d+) days left$',
     '$1 ದಿನಗಳು ಉಳಿದಿವೆ'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'ಸಲ್ಲಿಸಬೇಕಾದುದು ಏನೂ ಇಲ್ಲ: $1ನಿಮ್ಮ ರಿಟರ್ನ್ ಹಾಗೆಯೇ ಉಳಿಯುತ್ತದೆ$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27ರ ಎಲ್ಲ ದಾರಿಗಳೂ ಮುಚ್ಚಿವೆ: $1ಚಾರ್ಟರ್ಡ್ ಅಕೌಂಟೆಂಟ್ ಜೊತೆ ಮಾತನಾಡಿ$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ತೆರಿಗೆ ವರ್ಷ 2026-27 $1ರಂದು ಮುಗಿಯುತ್ತದೆ: $2ನಿಮ್ಮ ರಿಟರ್ನ್ ಅನ್ನು $3ರೊಳಗೆ ಸಲ್ಲಿಸಬೇಕು$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'ನಿಮ್ಮ ರಿಟರ್ನ್ ಅನ್ನು $1ರೊಳಗೆ ಸಲ್ಲಿಸಬೇಕು: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'ತಡವಾದ ರಿಟರ್ನ್ $1ರವರೆಗೆ ತೆರೆದಿದೆ: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'ತಡವಾದ ರಿಟರ್ನ್ ಅವಧಿ $1ರಂದು ಮುಗಿಯಿತು: $2ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ ಅಥವಾ ವಿಳಂಬ ಮನ್ನಾ$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ನಿಮ್ಮ ರಿಟರ್ನ್ ಪರಿಷ್ಕರಿಸಿ: $1$2ರವರೆಗೆ ತೆರೆದಿದೆ$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'ಪರಿಷ್ಕರಣೆ ಅವಧಿ $1ರಂದು ಮುಗಿಯಿತು: $2ನವೀಕರಿಸಿದ ರಿಟರ್ನ್$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27ರ ರಿಟರ್ನ್ ಅನ್ನು ತೆರಿಗೆ ವರ್ಷ ಮುಗಿದ ನಂತರವೇ, ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್\u200cನಲ್ಲಿ ಅದರ ನಮೂನೆಗಳು ಬಂದಾಗ ಸಲ್ಲಿಸಬಹುದು. $1ರೊಳಗೆ ಸಲ್ಲಿಸಿದರೆ ತಡ ಶುಲ್ಕವೂ ಇಲ್ಲ, ತಡದ ಬಡ್ಡಿಯೂ ಇಲ್ಲ.'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1ರೊಳಗೆ ಸಲ್ಲಿಸಿದರೆ ತಡ ಶುಲ್ಕವೂ ಇಲ್ಲ, ತಡದ ಬಡ್ಡಿಯೂ ಇಲ್ಲ.'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'ಕೊನೆಯ ದಿನಾಂಕ $1 ಆಗಿತ್ತು. ಈಗ ಸಲ್ಲಿಸುವ ರಿಟರ್ನ್\u200cಗೆ $2 ತಡ ಶುಲ್ಕ (ಸೆಕ್ಷನ್ 428(a)), ಮತ್ತು ಕೊನೆಯ ದಿನಾಂಕದಂದು ಪಾವತಿಸದ ತೆರಿಗೆಗೆ ಪ್ರತಿ ತಿಂಗಳು ಅಥವಾ ಅದರ ಭಾಗಕ್ಕೆ $3 ಬಡ್ಡಿ (ಸೆಕ್ಷನ್ 423). $4ತಡ ಸಲ್ಲಿಕೆ ಶುಲ್ಕ ಕ್ಯಾಲ್ಕುಲೇಟರ್$5 ನೋಡಿ.'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27ರ ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ (ಸೆಕ್ಷನ್ 263(6)) $1ರವರೆಗೆ ತೆರೆದಿದೆ. ಅದರಲ್ಲಿ ತೆರಿಗೆ ಹೆಚ್ಚಬೇಕು: ಅದು ನಿಮ್ಮ ತೆರಿಗೆ ಕಡಿಮೆ ಮಾಡಲು ಅಥವಾ ರೀಫಂಡ್ ಹೆಚ್ಚಿಸಲು ಆಗದು, ವರ್ಷಕ್ಕೆ ಒಂದೇ. $2ರೊಳಗೆ ಸಲ್ಲಿಸಿದರೆ ತೆರಿಗೆ ಮತ್ತು ಬಡ್ಡಿಯ $3 ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ (ಸೆಕ್ಷನ್ 267(5)). $4ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ ಕ್ಯಾಲ್ಕುಲೇಟರ್$5 ನೋಡಿ.'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'ವಿಳಂಬ ಮನ್ನಾದ ನಂತರ ರಿಟರ್ನ್: ರೀಫಂಡ್ ಪಡೆಯಬೇಕಿದ್ದರೆ ಅಥವಾ ನಷ್ಟವನ್ನು ಮುಂದಕ್ಕೆ ಒಯ್ಯಬೇಕಿದ್ದರೆ, ನಿಜವಾದ ತೊಂದರೆ ಇದ್ದರೆ, ವಿಳಂಬ ಮನ್ನಾ (condonation) ಕೇಳಬಹುದು ಮತ್ತು ಅನುಮೋದನೆ ಸಿಕ್ಕ ನಂತರವೇ ಸಲ್ಲಿಸಬಹುದು. ರಿಟರ್ನ್ ಸಲ್ಲಿಕೆ ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿ $1ವಿಳಂಬ ಮನ್ನಾದ ನಂತರ ಸಲ್ಲಿಕೆ$2 ನೋಡಿ.'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1ರೊಳಗೆ ಪರಿಷ್ಕರಿಸಿದರೆ ಶುಲ್ಕವಿಲ್ಲ; ಇದು ತೆರಿಗೆ ವರ್ಷ ಮುಗಿದ ಒಂಬತ್ತು ತಿಂಗಳ ದಿನಾಂಕ. ನಂತರ ಶುಲ್ಕ $2 (ಸೆಕ್ಷನ್ 428(b)).'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1ರ ನಂತರ, ಅಂದರೆ ತೆರಿಗೆ ವರ್ಷ ಮುಗಿದ ಒಂಬತ್ತು ತಿಂಗಳ ನಂತರ, ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್\u200cಗೆ $2 ಶುಲ್ಕವಿದೆ (ಸೆಕ್ಷನ್ 428(b)).'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್ ನೀವು ಸಲ್ಲಿಸಿದ ರಿಟರ್ನ್\u200cನ ಸ್ಥಾನ ಪಡೆಯುತ್ತದೆ: ಆದಾಯ, ಕಡಿತಗಳು, TDS ಕ್ರೆಡಿಟ್ ಅಥವಾ ವಿವರಗಳು. $1ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್ ಪರಿಶೀಲನೆ$2 ನೋಡಿ.'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'ಏನಾದರೂ ತಪ್ಪು ಸಿಕ್ಕರೆ ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್ $1ರವರೆಗೆ ತೆರೆದಿದೆ. $2ಪರಿಷ್ಕೃತ ರಿಟರ್ನ್ ಪರಿಶೀಲನೆ$3 ನೋಡಿ.'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ಪರಿಷ್ಕರಣೆ ಅವಧಿ $1ರಂದು ಮುಗಿಯಿತು. ಬಿಟ್ಟುಹೋದ ಆದಾಯ ಸಿಕ್ಕರೆ ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ $2ರವರೆಗೆ ತೆರೆದಿದೆ.'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'ನವೀಕರಿಸಿದ ರಿಟರ್ನ್ ಅವಧಿ $1ರವರೆಗೆ ಇತ್ತು. ನಂತರವೂ ಇಲಾಖೆ ಮರು ಮೌಲ್ಯಮಾಪನ ಮಾಡಬಹುದು.'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'ದಿನಾಂಕ ತಪ್ಪಿದರೆ ತಡವಾದ ರಿಟರ್ನ್ $1ರವರೆಗೆ ತೆರೆದಿರುತ್ತದೆ, $2 ತಡ ಶುಲ್ಕ (ಸೆಕ್ಷನ್ 428(a)) ಮತ್ತು ಪಾವತಿಸದ ತೆರಿಗೆಗೆ ತಿಂಗಳಿಗೆ $3 ಬಡ್ಡಿಯೊಂದಿಗೆ (ಸೆಕ್ಷನ್ 423).'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ಬಾಕಿ ತೆರಿಗೆಗೆ ಬಡ್ಡಿ: $4ರವರೆಗೆ $3 ತಿಂಗಳಿಗೆ $2, ಮತ್ತು $6ರಂದು ಸಲ್ಲಿಸಿದರೆ $5.'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1ರವರೆಗೆ ತೆರೆದಿದೆ (ಸಲ್ಲಿಸಿದ ರಿಟರ್ನ್ ನಂತರ ಬಹುಶಃ $2ರ ಮರುದಿನದಿಂದ ಮಾತ್ರ: ಪೋರ್ಟಲ್\u200cನಲ್ಲಿ ನೋಡಿ)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1ರವರೆಗೆ ತೆರೆದಿದೆ'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1ರಿಂದ ಮುಚ್ಚಿದೆ'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1ರ ಮರುದಿನದಿಂದ'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 ಶುಲ್ಕ, ಜೊತೆಗೆ ಬಡ್ಡಿ'),
    ('^(₹[\\d,]+) fee$',
     '$1 ಶುಲ್ಕ'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1ರವರೆಗೆ ಶುಲ್ಕವಿಲ್ಲ'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1ರಿಂದ $2 ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ'),
    ('^(\\d+%) more tax$',
     '$1 ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1ರಂತೆ ನೋಡಲಾಗಿದೆ. ಯಾವುದೇ ರಿಟರ್ನ್ ಅನ್ನು $2 ದಿನಗಳೊಳಗೆ ಇ-ಪರಿಶೀಲನೆ ಮಾಡಿ, ಇಲ್ಲದಿದ್ದರೆ ಅದು ಸಲ್ಲಿಸದಂತೆ ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ. ಇದು ಮಾಹಿತಿ, ಸಲಹೆಯಲ್ಲ: ಮೌಲ್ಯಮಾಪನ ನಡೆಯುತ್ತಿರುವ ವರ್ಷಕ್ಕೆ ಚಾರ್ಟರ್ಡ್ ಅಕೌಂಟೆಂಟ್ ಅವರನ್ನು ಕೇಳಿ.'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27ರ ರಿಟರ್ನ್\u200cಗೆ ನನ್ನ ದಾರಿಗಳು: $1'),
]
