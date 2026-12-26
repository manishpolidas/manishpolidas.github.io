"""Kannada page kn/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='ಲಾಕ್-ಇನ್ ಮುರಿದರೆ ತೆರಿಗೆ',
    title='ಮುಂಚೆಯೇ ಮಾರಿದಿರಾ ಅಥವಾ ನಿಲ್ಲಿಸಿದಿರಾ? ಲಾಕ್-ಇನ್ ಮುರಿದರೆ ತೆರಿಗೆ (Schedule XV), ಕನ್ನಡದಲ್ಲಿ' + " | " + C.SITE_NAME,
    desc='ಮನೆಯನ್ನು {H} ವರ್ಷದೊಳಗೆ ಮಾರಿದಿರಾ, ಪಾಲಿಸಿ ನಿಲ್ಲಿಸಿದಿರಾ, SCSS ಅಥವಾ ಅಂಚೆ ಠೇವಣಿ ಮುಂಚೆ ಮುರಿದಿರಾ? ಮತ್ತೆ ಸೇರುವ ಕಡಿತ, ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ, ಸುರಕ್ಷಿತ ದಿನಾಂಕ ನೋಡಿ.'.format(**_F),
    blurb='ಮನೆ, ಪಾಲಿಸಿ ಅಥವಾ ಠೇವಣಿ ಮುಂಚೆ ಮುರಿದಿರಾ? ಎಷ್ಟು ಮತ್ತೆ ತೆರಿಗೆಗೆ ಬರುತ್ತದೆ, ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ, ಸುರಕ್ಷಿತ ದಿನಾಂಕ ನೋಡಿ.',
    h1='ಮುಂಚೆಯೇ ಮಾರಿದಿರಾ ಅಥವಾ ನಿಲ್ಲಿಸಿದಿರಾ? ಯಾವುದು ಮತ್ತೆ ತೆರಿಗೆಗೆ ಬರುತ್ತದೆ',
    lede='ಹಳೆಯ ಪದ್ಧತಿಯ ಕೆಲವು ತೆರಿಗೆ ಉಳಿತಾಯಗಳು ಷರತ್ತುಗಳೊಂದಿಗೆ ಬರುತ್ತವೆ: ಮನೆಯನ್ನು ಬೇಗ ಮಾರಿದರೆ, ಪಾಲಿಸಿ ನಿಲ್ಲಿಸಿದರೆ ಅಥವಾ ಠೇವಣಿ ಮುರಿದರೆ, ಪಡೆದ ಕಡಿತ ಆದಾಯವಾಗಿ ಮರಳುತ್ತದೆ. ನೀವು ಏನು ಮಾಡಿದಿರಿ ಎಂದು ಆರಿಸಿ, ದಿನಾಂಕ ಮತ್ತು ಮೊತ್ತ ನಮೂದಿಸಿ, ಎಷ್ಟು ಮತ್ತೆ ಸೇರುತ್ತದೆ, ಪ್ರತಿ ಪದ್ಧತಿಯಲ್ಲಿ ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ, ಯಾವ ದಿನಾಂಕದಿಂದ ಇದು ಸುರಕ್ಷಿತವಾಗುತ್ತಿತ್ತು ಎಂದು ನೋಡಿ.',
    small='ಕಡಿತ ಅಥವಾ ವಿನಾಯಿತಿ, ನೀವು ಮಾರಿದ, ನಿಲ್ಲಿಸಿದ ಅಥವಾ ಹಣ ತೆಗೆದ ತೆರಿಗೆ ವರ್ಷದ ಆದಾಯವಾಗಿ ಮರಳುತ್ತದೆ (Schedule XV, ಪ್ಯಾರಾ 4 ಮತ್ತು 5; ಸೆಕ್ಷನ್ 82 ಮತ್ತು 86). ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ ಎಂದರೆ ಆ ವರ್ಷ ಈ ಮೊತ್ತದೊಂದಿಗೆ ಮತ್ತು ಇಲ್ಲದೆ ನಿಮ್ಮ ತೆರಿಗೆಯ ವ್ಯತ್ಯಾಸ, ರಿಬೇಟ್, ಸರ್\u200cಚಾರ್ಜ್ ಮತ್ತು ಸೆಸ್ ಸೇರಿ.' + " " + SHORT,
    secs=[
        ('ಲೆಕ್ಕ ಹೇಗೆ', [
            'ಮರಳುವುದು, ನೀವು ಮಾರಿದ, ನಿಲ್ಲಿಸಿದ ಅಥವಾ ಹಣ ತೆಗೆದ ತೆರಿಗೆ ವರ್ಷದ ಆದಾಯ (ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025 ರ Schedule XV, ಪ್ಯಾರಾ 4 ಮತ್ತು 5). ಸ್ವಾಧೀನ ಸಿಕ್ಕ ತೆರಿಗೆ ವರ್ಷದ ಕೊನೆಯಿಂದ {H} ವರ್ಷ ಮುಗಿಯುವ ಮೊದಲು ಮನೆ ಮಾರಿದರೆ, ಅದರ ಮೇಲೆ ಪಡೆದ ಸೆಕ್ಷನ್ 123 (ಹಳೆಯ 80C) ನ ಪ್ರತಿ ಕಡಿತ ಮರಳುತ್ತದೆ.'.format(**_F),
            'ಜೀವ ವಿಮಾ ಪಾಲಿಸಿ: ಆರಂಭದಿಂದ {L} ವರ್ಷದೊಳಗೆ ನಿಲ್ಲಿಸಿದರೆ (ಏಕ ಪ್ರೀಮಿಯಂ) ಅಥವಾ {L} ವರ್ಷದ ಪ್ರೀಮಿಯಂ ಕಟ್ಟುವ ಮೊದಲು. UTI ಅಥವಾ LIC Mutual Fund ನ ULIP: {U} ವರ್ಷದ ಕೊಡುಗೆಗೆ ಮೊದಲು. ಅನುಮೋದಿತ eligible issue ಷೇರು: {S} ವರ್ಷದೊಳಗೆ ಮಾರಿದರೆ. SCSS ಅಥವಾ ಐದು ವರ್ಷದ ಅಂಚೆ ಠೇವಣಿ: {D} ವರ್ಷದ ಮೊದಲು ತೆಗೆದ ಹಣಕ್ಕೆ ತೆರಿಗೆ, ಮೊದಲೇ ತೆರಿಗೆ ಬಿದ್ದ ಬಡ್ಡಿ ಕಳೆದು. ವಿಮಾ ಕಂಪನಿಯ ಪಿಂಚಣಿ ಯೋಜನೆ (ಹಳೆಯ 80CCC): ಸಿಕ್ಕ ಎಲ್ಲದಕ್ಕೂ ತೆರಿಗೆ.'.format(**_F),
            'ಸೆಕ್ಷನ್ 82 ಅಥವಾ 86 ರ ವಿನಾಯಿತಿಯಿಂದ ಕೊಂಡ ಹೊಸ ಮನೆಯನ್ನು {G} ವರ್ಷದೊಳಗೆ ಮಾರಿದರೆ: ವಿನಾಯಿತಿ ಬಂಡವಾಳ ಲಾಭವಾಗಿ ಮರಳುತ್ತದೆ. ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ ಎಂದರೆ ಪ್ರತಿ ಪದ್ಧತಿಯಲ್ಲಿ ಈ ಮೊತ್ತದೊಂದಿಗೆ ಮತ್ತು ಇಲ್ಲದೆ ನಿಮ್ಮ ತೆರಿಗೆಯ ವ್ಯತ್ಯಾಸ.'.format(**_F),
        ]),
        ('ಗಮನಿಸಿ', [
            'ಈ ಕಡಿತಗಳು ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಮಾತ್ರ ಸಿಗುತ್ತವೆ (ಸೆಕ್ಷನ್ 202(2)). ನೀವು ಎಂದೂ ಕಡಿತ ಪಡೆಯದಿದ್ದರೆ ಏನೂ ಮರಳುವುದಿಲ್ಲ. ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ಈ ಮೊತ್ತ ಬಿಡಲಾಗುತ್ತದೆ ಎಂದು ಕಾಯ್ದೆ ಹೇಳುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ ಎರಡೂ ಪದ್ಧತಿಗಳನ್ನು ತೋರಿಸಲಾಗಿದೆ.',
            'ವಿಮಾ ಕಂಪನಿಯ ULIP, Schedule XV ನಲ್ಲಿ ಜೀವ ವಿಮಾ ಪಾಲಿಸಿ, ಆದ್ದರಿಂದ ಪಠ್ಯ {L} ವರ್ಷದ ನಿಯಮವನ್ನೇ ಸೂಚಿಸುತ್ತದೆ; ನಿಮ್ಮ ವಿಮಾ ಕಂಪನಿ ಅಥವಾ ತೆರಿಗೆ ತಜ್ಞರನ್ನು ಕೇಳಿ.'.format(**_F),
            'ಮನೆ ಮಾರಿದರೆ ಗೃಹ ಸಾಲದ ಬಡ್ಡಿ ಮರಳಿ ತೆಗೆದುಕೊಳ್ಳುವುದಿಲ್ಲ. 2026-27 ಕ್ಕಿಂತ ಮೊದಲಿನ ತೆರಿಗೆ ವರ್ಷಗಳಿಗೆ ಇದೇ ನಿಯಮಗಳು ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 1961 ರಲ್ಲಿ ಇದ್ದವು.',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'ನೀವು ಏನು ಮಾರಿದಿರಿ, ನಿಲ್ಲಿಸಿದಿರಿ ಅಥವಾ ತೆಗೆದಿರಿ',
    'What was it?':
        'ಅದು ಏನು?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'ಗೃಹ ಸಾಲದಿಂದ ಕೊಂಡ ಮನೆ (ಅಸಲು ಅಥವಾ ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಕಡಿತ ಪಡೆದಿದ್ದು)',
    'Life insurance policy, regular premiums':
        'ಜೀವ ವಿಮಾ ಪಾಲಿಸಿ, ನಿಯಮಿತ ಪ್ರೀಮಿಯಂ',
    'Life insurance policy, single premium':
        'ಜೀವ ವಿಮಾ ಪಾಲಿಸಿ, ಏಕ ಪ್ರೀಮಿಯಂ',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 ಯೋಜನೆ) ಅಥವಾ LIC Mutual Fund ನ ULIP',
    'Shares or debentures of an approved eligible issue':
        'ಅನುಮೋದಿತ eligible issue ಷೇರು ಅಥವಾ ಡಿಬೆಂಚರ್',
    'Senior Citizens’ Savings Scheme deposit':
        'ಹಿರಿಯ ನಾಗರಿಕರ ಉಳಿತಾಯ ಯೋಜನೆ (SCSS) ಠೇವಣಿ',
    'Five-year post office time deposit':
        'ಐದು ವರ್ಷದ ಅಂಚೆ ಅವಧಿ ಠೇವಣಿ',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC ಅಥವಾ ಬೇರೆ ವಿಮಾ ಕಂಪನಿಯ ಪಿಂಚಣಿ ಯೋಜನೆ (ಹಳೆಯ 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'ಮನೆ ಮಾರಾಟದ ತೆರಿಗೆ ಉಳಿಸಲು ಕೊಂಡ ಹೊಸ ಮನೆ (ಸೆಕ್ಷನ್ 82)',
    'New house bought to save tax on another sale (section 86)':
        'ಬೇರೆ ಮಾರಾಟದ ತೆರಿಗೆ ಉಳಿಸಲು ಕೊಂಡ ಹೊಸ ಮನೆ (ಸೆಕ್ಷನ್ 86)',
    'Start date':
        'ಆರಂಭದ ದಿನಾಂಕ',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'ಮನೆ: ಸ್ವಾಧೀನ ಸಿಕ್ಕ ದಿನ. ಪಾಲಿಸಿ, ಯೋಜನೆ ಅಥವಾ ಠೇವಣಿ: ಆರಂಭವಾದ ದಿನ. ಷೇರು: ರಿಜಿಸ್ಟರ್\u200cನಲ್ಲಿ ನಿಮ್ಮ ಹೆಸರು ದಾಖಲಾದ ದಿನ. ಹೊಸ ಮನೆ: ಕೊಂಡ ಅಥವಾ ಕಟ್ಟಿ ಮುಗಿದ ದಿನ.',
    'Date you sold, stopped or withdrew':
        'ಮಾರಿದ, ನಿಲ್ಲಿಸಿದ ಅಥವಾ ತೆಗೆದ ದಿನಾಂಕ',
    'Leave it blank to see what happens if you do it today.':
        'ಖಾಲಿ ಬಿಟ್ಟರೆ ಇಂದು ಮಾಡಿದರೆ ಏನಾಗುತ್ತದೆ ಎಂದು ತೋರಿಸುತ್ತದೆ.',
    'Years of premiums paid':
        'ಎಷ್ಟು ವರ್ಷದ ಪ್ರೀಮಿಯಂ ಕಟ್ಟಿದಿರಿ',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'ನಿಯಮಿತ ಪ್ರೀಮಿಯಂ ಜೀವ ವಿಮಾ ಪಾಲಿಸಿ ಅಥವಾ ULIP: ನೀವು ಎಷ್ಟು ವರ್ಷದ ಪ್ರೀಮಿಯಂ ಕಟ್ಟಿದ್ದೀರಿ',
    'The money':
        'ಮೊತ್ತಗಳು',
    'Deduction or exemption you claimed on it':
        'ಇದರ ಮೇಲೆ ಪಡೆದ ಕಡಿತ ಅಥವಾ ವಿನಾಯಿತಿ',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'ಮನೆ, ಪಾಲಿಸಿ, ULIP ಅಥವಾ ಷೇರು: ವರ್ಷಗಳಲ್ಲಿ ಸೆಕ್ಷನ್ 123 (ಹಳೆಯ 80C) ಅಡಿ ಪಡೆದ ಒಟ್ಟು ಕಡಿತ. ಹೊಸ ಮನೆ: ತೆರಿಗೆ ಕಟ್ಟದ ಬಂಡವಾಳ ಲಾಭ.',
    'Amount you received or withdrew':
        'ಸಿಕ್ಕ ಅಥವಾ ತೆಗೆದ ಮೊತ್ತ',
    'Deposit or pension plan: what you got, interest included':
        'ಠೇವಣಿ ಅಥವಾ ಪಿಂಚಣಿ ಯೋಜನೆ: ಸಿಕ್ಕಿದ್ದು, ಬಡ್ಡಿ ಸೇರಿ',
    'Interest already taxed in earlier years':
        'ಹಿಂದಿನ ವರ್ಷಗಳಲ್ಲಿ ತೆರಿಗೆ ಬಿದ್ದ ಬಡ್ಡಿ',
    'Deposit: interest you showed in earlier returns':
        'ಠೇವಣಿ: ಹಿಂದಿನ ರಿಟರ್ನ್\u200cಗಳಲ್ಲಿ ತೋರಿಸಿದ ಬಡ್ಡಿ',
    'Did you claim the deduction on what you put in?':
        'ಕಟ್ಟಿದ ಹಣದ ಮೇಲೆ ಕಡಿತ ಪಡೆದಿದ್ದಿರಾ?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'ಠೇವಣಿ ಅಥವಾ ಪಿಂಚಣಿ ಯೋಜನೆ: ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ ಸೆಕ್ಷನ್ 123 (ಹಳೆಯ 80C ಅಥವಾ 80CCC) ಕಡಿತ',
    'Your other income that year':
        'ಆ ವರ್ಷ ನಿಮ್ಮ ಇತರ ಆದಾಯ',
    'What is taxed back':
        'ಯಾವುದು ಮತ್ತೆ ತೆರಿಗೆಗೆ ಬರುತ್ತದೆ',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'ನೀವು ಏನು ಮಾರಿದಿರಿ, ನಿಲ್ಲಿಸಿದಿರಿ ಅಥವಾ ತೆಗೆದಿರಿ ಎಂದು ಆರಿಸಿ, ಅದರ ಆರಂಭದ ದಿನಾಂಕ ನಮೂದಿಸಿ.',
    'When each tax saver unlocks':
        'ಪ್ರತಿ ತೆರಿಗೆ ಉಳಿತಾಯ ಯಾವಾಗ ಬಿಡುಗಡೆ',
    'SCSS interest and tax':
        'SCSS ಬಡ್ಡಿ ಮತ್ತು ತೆರಿಗೆ',
    'The rules did not load. Reload the page.':
        'ನಿಯಮಗಳು ಲೋಡ್ ಆಗಲಿಲ್ಲ. ಪುಟವನ್ನು ಮತ್ತೆ ತೆರೆಯಿರಿ.',
    'Enter the start date.':
        'ಆರಂಭದ ದಿನಾಂಕ ನಮೂದಿಸಿ.',
    'The date you sold, stopped or withdrew is before the start date.':
        'ಮಾರಿದ, ನಿಲ್ಲಿಸಿದ ಅಥವಾ ತೆಗೆದ ದಿನಾಂಕ ಆರಂಭದ ದಿನಾಂಕಕ್ಕಿಂತ ಮೊದಲು ಇದೆ.',
    'Enter the deduction or exemption you claimed on it.':
        'ಇದರ ಮೇಲೆ ಪಡೆದ ಕಡಿತ ಅಥವಾ ವಿನಾಯಿತಿ ನಮೂದಿಸಿ.',
    'Enter the amount you received or withdrew.':
        'ಸಿಕ್ಕ ಅಥವಾ ತೆಗೆದ ಮೊತ್ತ ನಮೂದಿಸಿ.',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'ಮಾರಾಟ ಅಥವಾ ಹಿಂಪಡೆತದ ದಿನಾಂಕ ನಮೂದಿಸಿಲ್ಲ, ಆದ್ದರಿಂದ ಇಂದಿನ ದಿನಾಂಕ ತೆಗೆದುಕೊಳ್ಳಲಾಗಿದೆ.',
    'Amount you received':
        'ಸಿಕ್ಕ ಮೊತ್ತ',
    'Less interest already taxed':
        'ಕಳೆಯಿರಿ: ಮೊದಲೇ ತೆರಿಗೆ ಬಿದ್ದ ಬಡ್ಡಿ',
    'Deduction or exemption you claimed':
        'ಪಡೆದ ಕಡಿತ ಅಥವಾ ವಿನಾಯಿತಿ',
    'Safe date':
        'ಸುರಕ್ಷಿತ ದಿನಾಂಕ',
    'Safe after':
        'ಸುರಕ್ಷಿತ, ಇದರ ನಂತರ',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'ಈ ಯೋಜನೆಗೆ ಸುರಕ್ಷಿತ ದಿನಾಂಕ ಇಲ್ಲ: ಇದರಿಂದ ಸಿಗುವುದು, ಸರೆಂಡರ್\u200cನಲ್ಲಿ ಅಥವಾ ಪಿಂಚಣಿಯಾಗಿ, ಸಿಕ್ಕ ವರ್ಷದಲ್ಲೇ ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ.',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'ಏನೂ ಮತ್ತೆ ತೆರಿಗೆಗೆ ಬರುವುದಿಲ್ಲ: ಕಟ್ಟಿದ ಹಣದ ಮೇಲೆ ನೀವು ಕಡಿತ ಪಡೆದಿಲ್ಲ.',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'ಏನೂ ಮತ್ತೆ ತೆರಿಗೆಗೆ ಬರುವುದಿಲ್ಲ: ಮೊದಲೇ ತೆರಿಗೆ ಬಿದ್ದ ಬಡ್ಡಿ ಈ ಮೊತ್ತಕ್ಕೆ ಸಮ ಅಥವಾ ಹೆಚ್ಚು.',
    'Nothing is taxed back: you are past the safe date.':
        'ಏನೂ ಮತ್ತೆ ತೆರಿಗೆಗೆ ಬರುವುದಿಲ್ಲ: ನೀವು ಸುರಕ್ಷಿತ ದಿನಾಂಕ ದಾಟಿದ್ದೀರಿ.',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'ಬಡ್ಡಿಗೆ ಪ್ರತಿ ವರ್ಷದಂತೆ ತೆರಿಗೆ; ಅವಧಿಗೆ ಮುಂಚಿನ ಹಿಂಪಡೆತಕ್ಕೆ ಮಾತ್ರ ಈ ರೀತಿ ತೆರಿಗೆ.',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'ನೀವು ಸೆಕ್ಷನ್ 123 (ಹಳೆಯ 80C) ಅಡಿ ಕಡಿತ ಪಡೆದ ಅಸಲು, ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮತ್ತು ನೋಂದಣಿ ಮಾತ್ರ ಮರಳುತ್ತವೆ. ಗೃಹ ಸಾಲದ ಬಡ್ಡಿ ಮರಳುವುದಿಲ್ಲ.',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'ಈ ನಿಯಮ UTI ಮತ್ತು LIC Mutual Fund ಯೋಜನೆಗಳಿಗೆ ಬರೆದದ್ದು. ವಿಮಾ ಕಂಪನಿಯ ULIP ಕಾಯ್ದೆಯಲ್ಲಿ ಜೀವ ವಿಮಾ ಪಾಲಿಸಿ: ನಿಮ್ಮ ಯೋಜನೆಗೆ ಯಾವ ನಿಯಮ ಅನ್ವಯಿಸುತ್ತದೆ ಎಂದು ಪರಿಶೀಲಿಸಿ.',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'ಮೂರು ವರ್ಷಗಳನ್ನು ಸದಸ್ಯರ ಅಥವಾ ಡಿಬೆಂಚರ್\u200cದಾರರ ರಿಜಿಸ್ಟರ್\u200cನಲ್ಲಿ ನಿಮ್ಮ ಹೆಸರು ದಾಖಲಾದ ದಿನದಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ.',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'ಠೇವಣಿದಾರರ ಮರಣದ ನಂತರ ನಾಮಿನಿ ಅಥವಾ ಕಾನೂನು ವಾರಸುದಾರರಿಗೆ ಸಿಗುವ ಮೊತ್ತಕ್ಕೆ ಈ ರೀತಿ ತೆರಿಗೆ ಇಲ್ಲ, ಮೊದಲು ತೆರಿಗೆ ಬೀಳದ ಬಡ್ಡಿ ಬಿಟ್ಟು.',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'ಸೆಕ್ಷನ್ 82 ವಿನಾಯಿತಿ ಮೊತ್ತವನ್ನು ಹೊಸ ಮನೆಯ ವೆಚ್ಚದಿಂದ ಕಳೆಯುತ್ತದೆ, ಆದ್ದರಿಂದ ಅದರ ಮೇಲಿನ ನಿಮ್ಮ ಲಾಭ ಅಷ್ಟು ಹೆಚ್ಚುತ್ತದೆ. ನಷ್ಟದಲ್ಲಿ ಮಾರಿದರೆ ನಷ್ಟ ಅಷ್ಟು ಕಡಿಮೆಯಾಗುತ್ತದೆ.',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'ನೀವು ಮಾರಿದ, ನಿಲ್ಲಿಸಿದ ಅಥವಾ ತೆಗೆದ ವರ್ಷದ ಆದಾಯ ಎಂದು ಕಾಯ್ದೆ ಇದನ್ನು ಪರಿಗಣಿಸುತ್ತದೆ. ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ ಇದನ್ನು ಬಿಡಲಾಗುತ್ತದೆ ಎಂದು ಅದು ಹೇಳುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ ಎರಡೂ ಪದ್ಧತಿಗಳನ್ನು ತೋರಿಸಲಾಗಿದೆ.',
    'Added to your capital gains':
        'ನಿಮ್ಮ ಬಂಡವಾಳ ಲಾಭಕ್ಕೆ ಸೇರಿದ್ದು',
    'Added back to your income':
        'ನಿಮ್ಮ ಆದಾಯಕ್ಕೆ ಮತ್ತೆ ಸೇರಿದ್ದು',
    'Without it':
        'ಇದು ಇಲ್ಲದೆ',
    'With it':
        'ಇದರೊಂದಿಗೆ',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 ವರ್ಷದ ಪ್ರೀಮಿಯಂ'),
    (r"^Safe from " + D + r"\.$",
     '$1 ರಿಂದ ಸುರಕ್ಷಿತ.'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 ವರ್ಷದ ಪ್ರೀಮಿಯಂ ಕಟ್ಟಿದ ನಂತರ ಸುರಕ್ಷಿತ. ಇದುವರೆಗೆ ಕಟ್ಟಿದ ವರ್ಷಗಳು: $2.'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'ನಿಮ್ಮ ಬಂಡವಾಳ ಲಾಭಕ್ಕೆ ಸೇರಿದ್ದು: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'ನಿಮ್ಮ ಆದಾಯಕ್ಕೆ ಮತ್ತೆ ಸೇರಿದ್ದು: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'ತೆರಿಗೆ ವರ್ಷ $1. ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ: ಹೊಸ ಪದ್ಧತಿಯಲ್ಲಿ $2, ಹಳೆಯ ಪದ್ಧತಿಯಲ್ಲಿ $3.'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'ನೀವು ಹೊಸ ಮನೆಯನ್ನು $1 ತಿಂಗಳು ಅಥವಾ ಕಡಿಮೆ ಇಟ್ಟುಕೊಂಡಿರಿ, ಆದ್ದರಿಂದ ಲಾಭ ಅಲ್ಪಾವಧಿ, ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ತೆರಿಗೆ.'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'ನೀವು ಹೊಸ ಮನೆಯನ್ನು $1 ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ಇಟ್ಟುಕೊಂಡಿರಿ, ಆದ್ದರಿಂದ ಲಾಭ ದೀರ್ಘಾವಧಿ, $2 ದರದಲ್ಲಿ ತೆರಿಗೆ.'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'ಸೆಕ್ಷನ್ 86(7) ವಿನಾಯಿತಿ ಮೊತ್ತಕ್ಕೆ, ಹೊಸ ಮನೆ ಮಾರಿದ ವರ್ಷದ ದೀರ್ಘಾವಧಿ ಬಂಡವಾಳ ಲಾಭವಾಗಿ $1 ದರದಲ್ಲಿ ತೆರಿಗೆ ಹಾಕುತ್ತದೆ.'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'ತೆರಿಗೆಯನ್ನು $1 ರ ದರಗಳಲ್ಲಿ ಲೆಕ್ಕ ಹಾಕಲಾಗಿದೆ; ತೆರಿಗೆ ವರ್ಷ $2 ರ ದರಗಳು ಈ ಸೈಟ್\u200cನಲ್ಲಿ ಇಲ್ಲ.'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 ಕ್ಕಿಂತ ಮೊದಲಿನ ತೆರಿಗೆ ವರ್ಷಗಳಿಗೆ ಇದೇ ನಿಯಮಗಳು ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, $2 ರಲ್ಲಿ ಇದ್ದವು.'),
    (r"^Safe date: " + D + r"$",
     'ಸುರಕ್ಷಿತ ದಿನಾಂಕ: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'ಸುರಕ್ಷಿತ, ಇದರ ನಂತರ: $1 ವರ್ಷದ ಪ್ರೀಮಿಯಂ'),
]
