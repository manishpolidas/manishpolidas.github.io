"""Kannada page kn/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reit_invit.py (the form and the page; the TDS rate of section 393(1), Table Sl. 4(ii),
in RULES, read here too), static/t/reit-invit.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.reit_invit import RULES

# The TDS rate, from the English page's data (section 393(1), Table Sl. 4(ii) of the Income-tax Act, 2025).
_F = dict(T=RULES["tds"])

PAGE = dict(
    name='REIT ಮತ್ತು InvIT ಪೇಔಟ್ ಮೇಲೆ ತೆರಿಗೆ',
    title='REIT ಮತ್ತು InvIT ಪೇಔಟ್ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್: ತೆರಿಗೆಗೆ ಒಳಪಡುವುದು, ವಿನಾಯಿತಿ ಮತ್ತು ಹೊಸ ವೆಚ್ಚ, ಕನ್ನಡದಲ್ಲಿ' + " | " + C.SITE_NAME,
    desc='REIT ಅಥವಾ InvIT ಪೇಔಟ್ ಅನ್ನು ಬಡ್ಡಿ, ಲಾಭಾಂಶ, ಬಾಡಿಗೆ, ಮರುಪಾವತಿಯಾಗಿ ವಿಂಗಡಿಸಿ: ಯಾವುದಕ್ಕೆ ತೆರಿಗೆ, ಯಾವುದಕ್ಕೆ ವಿನಾಯಿತಿ, TDS ಮತ್ತು ಹೊಸ ವೆಚ್ಚ ನೋಡಿ.',
    blurb='REIT ಅಥವಾ InvIT ಪೇಔಟ್ ವಿಂಗಡಿಸಿ: ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಭಾಗ, ವಿನಾಯಿತಿ ಭಾಗ, TDS ಮತ್ತು ಪ್ರತಿ ಯೂನಿಟ್\u200cನ ಹೊಸ ವೆಚ್ಚ.',
    h1='REIT ಮತ್ತು InvIT ಪೇಔಟ್: ಯಾವುದಕ್ಕೆ ತೆರಿಗೆ, ಯಾವುದಕ್ಕೆ ಇಲ್ಲ',
    lede='REIT ಅಥವಾ InvIT ನಿಮಗೆ ಭಾಗಗಳಾಗಿ ಹಣ ಕೊಡುತ್ತದೆ: ಬಡ್ಡಿ, ಲಾಭಾಂಶ, ಬಾಡಿಗೆ ಮತ್ತು ಸಾಲದ ಮರುಪಾವತಿ. ಪ್ರತಿ ಭಾಗವೂ ಟ್ರಸ್ಟ್\u200cನಲ್ಲಿದ್ದ ಸ್ವರೂಪವನ್ನೇ ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ, ಹಾಗಾಗಿ ಕೆಲವಕ್ಕೆ ತೆರಿಗೆ ಇದೆ, ಕೆಲವಕ್ಕೆ ಇಲ್ಲ. ಟ್ರಸ್ಟ್\u200cನ ಸ್ಟೇಟ್\u200cಮೆಂಟ್\u200cನಿಂದ ಭಾಗಗಳನ್ನು ನಮೂದಿಸಿ, ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಮತ್ತು ವಿನಾಯಿತಿ ಮೊತ್ತಗಳು, TDS, ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ ಮತ್ತು ಪ್ರತಿ ಯೂನಿಟ್\u200cನ ಹೊಸ ವೆಚ್ಚ ನೋಡಿ.',
    small='ಪ್ರತಿ ಭಾಗವೂ ಟ್ರಸ್ಟ್\u200cನಲ್ಲಿದ್ದ ಸ್ವರೂಪವನ್ನೇ ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ (ಆದಾಯ ತೆರಿಗೆ ಕಾಯಿದೆ, 2025ರ ಸೆಕ್ಷನ್ 223(1)). ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಭಾಗಗಳು ಇತರ ಮೂಲಗಳಿಂದ ಆದಾಯ, ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರದಲ್ಲಿ; ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ ಎಂದರೆ ಅವುಗಳೊಂದಿಗೆ ಮತ್ತು ಇಲ್ಲದೆ ವರ್ಷದ ತೆರಿಗೆಯ ವ್ಯತ್ಯಾಸ, ಸೆಸ್ ಸಹಿತ. ನಿವಾಸಿಗೆ, 2026-27ರ ದರಗಳಲ್ಲಿ.' + " " + SHORT,
    secs=[
        ('ಲೆಕ್ಕ ಹೇಗೆ ಮಾಡಲಾಗುತ್ತದೆ', [
            'ಪೇಔಟ್\u200cನ ಪ್ರತಿ ಭಾಗವೂ ಟ್ರಸ್ಟ್\u200cನಲ್ಲಿದ್ದ ಸ್ವರೂಪವನ್ನೇ ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ (ಆದಾಯ ತೆರಿಗೆ ಕಾಯಿದೆ, 2025ರ ಸೆಕ್ಷನ್ 223(1)). ಟ್ರಸ್ಟ್\u200cಗೆ ತನ್ನ ಯೋಜನಾ ಕಂಪನಿಗಳಿಂದ ಬಂದ ಬಡ್ಡಿ, REITಗೆ ನೇರವಾಗಿ ಸ್ವಂತ ಆಸ್ತಿಯಿಂದ ಬರುವ ಬಾಡಿಗೆ ಮತ್ತು ಸೆಕ್ಷನ್ 200ರ ಕಡಿಮೆ ದರ ಆರಿಸಿಕೊಂಡ ಕಂಪನಿಯ ಲಾಭಾಂಶ ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರದಲ್ಲಿ ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತವೆ. ಉಳಿದದ್ದಕ್ಕೆ ವಿನಾಯಿತಿ (Schedule V, Sl. 5).',
            'ಸಾಲ ಅಥವಾ ಬಂಡವಾಳದ ಮರುಪಾವತಿ ಮೊದಲಿಗೆ ಆದಾಯವಲ್ಲ: ಅದು ಪ್ರತಿ ಯೂನಿಟ್\u200cಗೆ ನಿಮ್ಮ ವೆಚ್ಚದಿಂದ ಕಳೆಯುತ್ತದೆ (ಸೆಕ್ಷನ್ 72(4)). ಬಿಡುಗಡೆಯಾದಾಗಿನಿಂದ ಒಂದು ಯೂನಿಟ್\u200cಗೆ ಮರುಪಾವತಿಗಳು ಅದರ ಇಶ್ಯೂ ಬೆಲೆಯನ್ನು ದಾಟಿದರೆ, ಮೇಲಿನ ಭಾಗಕ್ಕೆ ತೆರಿಗೆ: ಸೆಕ್ಷನ್ 92(2)(k)ಯ ನಿರ್ದಿಷ್ಟ ಮೊತ್ತ A − B − C.',
            'ಟ್ರಸ್ಟ್ ನಿವಾಸಿಯ ಬಡ್ಡಿ, ಬಾಡಿಗೆ ಮತ್ತು ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಲಾಭಾಂಶದ ಮೇಲೆ {T}% TDS ಕಡಿತ ಮಾಡುತ್ತದೆ (ಸೆಕ್ಷನ್ 393(1), Table Sl. 4(ii)). ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ ಎಂದರೆ ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಭಾಗಗಳೊಂದಿಗೆ ಮತ್ತು ಇಲ್ಲದೆ ವರ್ಷದ ನಿಮ್ಮ ತೆರಿಗೆಯ ವ್ಯತ್ಯಾಸ.'.format(**_F),
        ]),
        ('ಇವನ್ನು ಪರಿಶೀಲಿಸಿ', [
            'ಟ್ರಸ್ಟ್\u200cನ ಸ್ಟೇಟ್\u200cಮೆಂಟ್ (Form 77) ಅಥವಾ ನಿಮ್ಮ AIS\u200cನ ವಿಂಗಡಣೆಯನ್ನು ಬಳಸಿ; ಈ ಪುಟ ಅದಕ್ಕೆ ನಿಯಮಗಳನ್ನು ಮಾತ್ರ ಅನ್ವಯಿಸುತ್ತದೆ. ಬಿಡುಗಡೆಯಿಂದ ಪ್ರತಿ ಯೂನಿಟ್\u200cಗೆ ಮರುಪಾವತಿ ತಿಳಿಯದಿದ್ದರೆ ಟ್ರಸ್ಟ್ ಅನ್ನು ಕೇಳಿ.',
            'ತೆರಿಗೆ ಬೀಳದ ಮರುಪಾವತಿ ನಿಮ್ಮ ವೆಚ್ಚಕ್ಕಿಂತ ಹೆಚ್ಚಾದರೆ ಈ ಪುಟ ಸೊನ್ನೆ ತೋರಿಸುತ್ತದೆ; ಉಳಿದದ್ದು ಹೇಗೆ ಎಂಬುದು ಇಲ್ಲಿ ತೀರ್ಮಾನವಾಗಿಲ್ಲ. ಈ ಪುಟ ನಿವಾಸಿಗಳಿಗೆ; ಅನಿವಾಸಿಗಳಿಗೆ ಬೇರೆ ದರಗಳು.',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'ಈ ವರ್ಷದ ಪೇಔಟ್\u200cಗಳು, ನಿಮ್ಮ ಎಲ್ಲ ಯೂನಿಟ್\u200cಗಳಿಗೆ',
    'Interest':
        'ಬಡ್ಡಿ',
    'From the trust’s statement (Form 77) or your AIS':
        'ಟ್ರಸ್ಟ್\u200cನ ಸ್ಟೇಟ್\u200cಮೆಂಟ್ (Form 77) ಅಥವಾ ನಿಮ್ಮ AIS\u200cನಿಂದ',
    'Dividend':
        'ಲಾಭಾಂಶ (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'ಲಾಭಾಂಶ ನೀಡುವ ಕಂಪನಿ ಸೆಕ್ಷನ್ 200ರ ಕಡಿಮೆ ತೆರಿಗೆ ದರವನ್ನು ಆರಿಸಿಕೊಂಡಿದೆಯೇ?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'ಲಾಭಾಂಶ ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆಯೇ ಅಥವಾ ವಿನಾಯಿತಿ ಇದೆಯೇ ಎಂಬುದು ಟ್ರಸ್ಟ್\u200cನ ಸ್ಟೇಟ್\u200cಮೆಂಟ್\u200cನಲ್ಲಿರುತ್ತದೆ',
    'Rent':
        'ಬಾಡಿಗೆ',
    'REIT only: rent from property the trust owns directly':
        'REIT ಮಾತ್ರ: ಟ್ರಸ್ಟ್ ನೇರವಾಗಿ ಹೊಂದಿರುವ ಆಸ್ತಿಯ ಬಾಡಿಗೆ',
    'Other income, exempt':
        'ಇತರ ಆದಾಯ, ವಿನಾಯಿತಿ',
    'Income the trust has already paid tax on':
        'ಟ್ರಸ್ಟ್ ಈಗಾಗಲೇ ತೆರಿಗೆ ಕಟ್ಟಿರುವ ಆದಾಯ',
    'Repayment of debt or capital':
        'ಸಾಲ ಅಥವಾ ಬಂಡವಾಳದ ಮರುಪಾವತಿ',
    'Also called return of capital or capital reduction':
        'ಇದನ್ನು ಬಂಡವಾಳ ವಾಪಸ್ (return of capital) ಅಥವಾ ಬಂಡವಾಳ ಕಡಿತ ಎಂದೂ ಕರೆಯುತ್ತಾರೆ',
    'Your units':
        'ನಿಮ್ಮ ಯೂನಿಟ್\u200cಗಳು',
    'Number of units':
        'ಯೂನಿಟ್\u200cಗಳ ಸಂಖ್ಯೆ',
    'Issue price per unit':
        'ಪ್ರತಿ ಯೂನಿಟ್\u200cನ ಇಶ್ಯೂ ಬೆಲೆ',
    'The price at which the trust first issued the unit (in the offer document)':
        'ಟ್ರಸ್ಟ್ ಯೂನಿಟ್ ಅನ್ನು ಮೊದಲು ಬಿಡುಗಡೆ ಮಾಡಿದ ಬೆಲೆ (ಆಫರ್ ದಾಖಲೆಯಲ್ಲಿ)',
    'Repaid per unit in earlier years':
        'ಹಿಂದಿನ ವರ್ಷಗಳಲ್ಲಿ ಪ್ರತಿ ಯೂನಿಟ್\u200cಗೆ ಮರುಪಾವತಿ',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'ಯೂನಿಟ್ ಬಿಡುಗಡೆಯಾದಾಗಿನಿಂದ ಪ್ರತಿ ಯೂನಿಟ್\u200cಗೆ ಸಾಲ ಅಥವಾ ಬಂಡವಾಳದ ಮರುಪಾವತಿ, ನಿಮಗೆ ಅಥವಾ ಹಿಂದಿನ ಹೊಂದಿದವರಿಗೆ',
    'Taxed per unit in earlier years':
        'ಹಿಂದಿನ ವರ್ಷಗಳಲ್ಲಿ ಪ್ರತಿ ಯೂನಿಟ್\u200cಗೆ ತೆರಿಗೆ ಬಿದ್ದದ್ದು',
    'Specified sum on each unit already taxed in an earlier year':
        'ಪ್ರತಿ ಯೂನಿಟ್\u200cನ ನಿರ್ದಿಷ್ಟ ಮೊತ್ತ (specified sum) ಹಿಂದಿನ ವರ್ಷದಲ್ಲಿ ಈಗಾಗಲೇ ತೆರಿಗೆ ಬಿದ್ದದ್ದು',
    'Your cost per unit now':
        'ಈಗ ಪ್ರತಿ ಯೂನಿಟ್\u200cಗೆ ನಿಮ್ಮ ವೆಚ್ಚ',
    'What you paid, less repayments already taken off it':
        'ನೀವು ಕೊಟ್ಟದ್ದು, ಈಗಾಗಲೇ ಕಳೆದ ಮರುಪಾವತಿಗಳನ್ನು ಬಿಟ್ಟು',
    'Your other income':
        'ನಿಮ್ಮ ಇತರ ಆದಾಯ',
    'Other income for the year, after deductions':
        'ವರ್ಷದ ಇತರ ಆದಾಯ, ಕಡಿತಗಳ ನಂತರ',
    'Salary after the standard deduction, interest and the rest':
        'ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡಿಡಕ್ಷನ್ ನಂತರದ ಸಂಬಳ, ಬಡ್ಡಿ ಮತ್ತು ಉಳಿದವು',
    'Your payout, part by part':
        'ನಿಮ್ಮ ಪೇಔಟ್, ಭಾಗ ಭಾಗವಾಗಿ',
    'Enter the parts of your payout from the trust’s statement.':
        'ಟ್ರಸ್ಟ್\u200cನ ಸ್ಟೇಟ್\u200cಮೆಂಟ್\u200cನಿಂದ ನಿಮ್ಮ ಪೇಔಟ್\u200cನ ಭಾಗಗಳನ್ನು ನಮೂದಿಸಿ.',
    'Tax on dividends from companies':
        'ಕಂಪನಿಗಳ ಲಾಭಾಂಶದ ಮೇಲೆ ತೆರಿಗೆ',
    'Short-term or long-term gain when you sell':
        'ಮಾರಿದಾಗ ಲಾಭ ಅಲ್ಪಾವಧಿಯೋ ದೀರ್ಘಾವಧಿಯೋ',
    'The rules did not load. Reload the page.':
        'ನಿಯಮಗಳು ಲೋಡ್ ಆಗಲಿಲ್ಲ. ಪುಟವನ್ನು ಮತ್ತೆ ತೆರೆಯಿರಿ.',
    'The amount can’t be below zero.':
        'ಮೊತ್ತ ಸೊನ್ನೆಗಿಂತ ಕಡಿಮೆ ಇರಬಾರದು.',
    'Enter the number of units you hold.':
        'ನಿಮ್ಮ ಬಳಿ ಎಷ್ಟು ಯೂನಿಟ್\u200cಗಳಿವೆ ಎಂದು ನಮೂದಿಸಿ.',
    'Enter the issue price per unit.':
        'ಪ್ರತಿ ಯೂನಿಟ್\u200cನ ಇಶ್ಯೂ ಬೆಲೆಯನ್ನು ನಮೂದಿಸಿ.',
    'Dividend, taxable':
        'ಲಾಭಾಂಶ, ತೆರಿಗೆಗೆ ಒಳಪಡುವುದು',
    'Dividend, exempt':
        'ಲಾಭಾಂಶ, ವಿನಾಯಿತಿ',
    'Repayment taxed as specified sum':
        'ನಿರ್ದಿಷ್ಟ ಮೊತ್ತವಾಗಿ (specified sum) ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಮರುಪಾವತಿ',
    'Repayment that cuts your cost':
        'ನಿಮ್ಮ ವೆಚ್ಚ ಕಡಿಮೆ ಮಾಡುವ ಮರುಪಾವತಿ',
    'Taxable in your hands':
        'ನಿಮ್ಮ ಕೈಯಲ್ಲಿ ತೆರಿಗೆಗೆ ಒಳಪಡುವುದು',
    'Exempt':
        'ವಿನಾಯಿತಿ',
    'TDS by the trust':
        'ಟ್ರಸ್ಟ್ ಕಡಿತ ಮಾಡಿದ TDS',
    'Extra tax, new regime':
        'ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ, ಹೊಸ ಪದ್ಧತಿ',
    'Extra tax, old regime':
        'ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ, ಹಳೆಯ ಪದ್ಧತಿ',
    'Repaid per unit, earlier years and this year (A)':
        'ಪ್ರತಿ ಯೂನಿಟ್\u200cಗೆ ಮರುಪಾವತಿ, ಹಿಂದಿನ ವರ್ಷಗಳು ಮತ್ತು ಈ ವರ್ಷ (A)',
    'Issue price per unit (B)':
        'ಪ್ರತಿ ಯೂನಿಟ್\u200cನ ಇಶ್ಯೂ ಬೆಲೆ (B)',
    'Taxed per unit in earlier years (C)':
        'ಹಿಂದಿನ ವರ್ಷಗಳಲ್ಲಿ ಪ್ರತಿ ಯೂನಿಟ್\u200cಗೆ ತೆರಿಗೆ ಬಿದ್ದದ್ದು (C)',
    'Specified sum per unit (A − B − C)':
        'ಪ್ರತಿ ಯೂನಿಟ್\u200cನ ನಿರ್ದಿಷ್ಟ ಮೊತ್ತ (A − B − C)',
    'Cost per unit, before':
        'ಪ್ರತಿ ಯೂನಿಟ್\u200cನ ವೆಚ್ಚ, ಮೊದಲು',
    'Cost per unit, after':
        'ಪ್ರತಿ ಯೂನಿಟ್\u200cನ ವೆಚ್ಚ, ನಂತರ',
    'Tax for the year':
        'ವರ್ಷದ ತೆರಿಗೆ',
    'Without the payout':
        'ಪೇಔಟ್ ಇಲ್ಲದೆ',
    'With the payout':
        'ಪೇಔಟ್\u200cನೊಂದಿಗೆ',
    'Extra tax':
        'ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'ತೆರಿಗೆ ಬೀಳದ ಮರುಪಾವತಿ ನಿಮ್ಮ ವೆಚ್ಚಕ್ಕಿಂತ ಹೆಚ್ಚಿದೆ, ಹಾಗಾಗಿ ಹೊಸ ವೆಚ್ಚವನ್ನು ಸೊನ್ನೆ ಎಂದು ತೋರಿಸಲಾಗಿದೆ. ಉಳಿದದ್ದನ್ನು ಹೇಗೆ ಪರಿಗಣಿಸುತ್ತಾರೆ ಎಂಬುದು ಈ ಸೈಟ್\u200cನಲ್ಲಿ ತೀರ್ಮಾನವಾಗಿಲ್ಲ.',
    'Enter your cost per unit to see the new cost.':
        'ಹೊಸ ವೆಚ್ಚ ನೋಡಲು ಪ್ರತಿ ಯೂನಿಟ್\u200cಗೆ ನಿಮ್ಮ ವೆಚ್ಚವನ್ನು ನಮೂದಿಸಿ.',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'ಕಂಪನಿ ಸೆಕ್ಷನ್ 200 ಆರಿಸಿಕೊಂಡಿಲ್ಲವಾದ್ದರಿಂದ ಲಾಭಾಂಶಕ್ಕೆ ವಿನಾಯಿತಿ ಇದೆ. ಅದರ ಮೇಲೆ TDS ಕಡಿತ ಇಲ್ಲ.',
    'The dividend is taxed because the company chose section 200.':
        'ಕಂಪನಿ ಸೆಕ್ಷನ್ 200 ಆರಿಸಿಕೊಂಡಿರುವುದರಿಂದ ಲಾಭಾಂಶಕ್ಕೆ ತೆರಿಗೆ ಇದೆ.',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'ಪ್ರತಿ ಯೂನಿಟ್\u200cಗೆ ಮರುಪಾವತಿ ಇನ್ನೂ ಅದರ ಇಶ್ಯೂ ಬೆಲೆಯೊಳಗೆ ಇದೆ, ಹಾಗಾಗಿ ಈ ವರ್ಷದ ಮರುಪಾವತಿಗೆ ತೆರಿಗೆ ಇಲ್ಲ. ಬದಲಿಗೆ ಅದು ನಿಮ್ಮ ವೆಚ್ಚದಿಂದ ಕಳೆಯುತ್ತದೆ.',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'ಪ್ರತಿ ಯೂನಿಟ್\u200cಗೆ ಮರುಪಾವತಿ ಅದರ ಇಶ್ಯೂ ಬೆಲೆಯನ್ನು ದಾಟಿದೆ. ಅದರ ಮೇಲಿನ ಭಾಗ ಇತರ ಮೂಲಗಳಿಂದ ಆದಾಯವಾಗಿ ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ (ಸೆಕ್ಷನ್ 92(2)(k)); ಕಾಯಿದೆಯ TDS ಕೋಷ್ಟಕದಲ್ಲಿ ಇದಕ್ಕೆ ಸಾಲು ಇಲ್ಲ.',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'ನಿಮ್ಮ ಕೈಯಲ್ಲಿ ತೆರಿಗೆಗೆ ಒಳಪಡುವುದು: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'ವಿನಾಯಿತಿ: $1. ನಿಮ್ಮ ವೆಚ್ಚ ಕಡಿಮೆಯಾಗುವುದು: $2.'),
    (r"^Exempt: " + A + r"\.$",
     'ವಿನಾಯಿತಿ: $1.'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'ಬಡ್ಡಿ, ಬಾಡಿಗೆ ಮತ್ತು ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಲಾಭಾಂಶದ ಮೇಲೆ $1 TDS (ಸೆಕ್ಷನ್ 393(1), Table Sl. 4(ii)), ನಿವಾಸಿಗೆ. ಅದನ್ನು ನಿಮ್ಮ ರಿಟರ್ನ್\u200cನಲ್ಲಿ ಕ್ಲೈಮ್ ಮಾಡಿ.'),
]
