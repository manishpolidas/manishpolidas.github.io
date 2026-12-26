"""Kannada page kn/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/bonus_dividend_stripping.py (the form and the page; the months of
section 175(8) and (9) in RULES, read here too), static/t/bonus-strip.js (the results). Generated for round 64 from
one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2
from tools.bonus_dividend_stripping import RULES

# The months, from the English page's data: bought 3 months before; sold 3 (securities) or 9 (units) after; bonus 9.
_F = dict(P=RULES["pre"], S=RULES["sec"], U=RULES["unit"], B=RULES["bonus"])

PAGE = dict(
    name='ಬೋನಸ್ ಮತ್ತು ಲಾಭಾಂಶ ಸ್ಟ್ರಿಪ್ಪಿಂಗ್ ಪರಿಶೀಲನೆ',
    title='ಬೋನಸ್ ಮತ್ತು ಲಾಭಾಂಶ ಸ್ಟ್ರಿಪ್ಪಿಂಗ್: ನಿಮ್ಮ ನಷ್ಟ ಲೆಕ್ಕಕ್ಕೆ ಬರುವುದಿಲ್ಲವೇ? (ಸೆಕ್ಷನ್ 175), ಕನ್ನಡದಲ್ಲಿ' + " | " + C.SITE_NAME,
    desc='ರೆಕಾರ್ಡ್ ದಿನಾಂಕದ ಸ್ವಲ್ಪ ಮುಂಚೆ ಷೇರು ಅಥವಾ ಯೂನಿಟ್ ಖರೀದಿಸಿ ನಷ್ಟಕ್ಕೆ ಮಾರಿದಿರಾ? ಸೆಕ್ಷನ್ 175 ನಷ್ಟವನ್ನು ಬಿಡುತ್ತದೆಯೇ, ಬೋನಸ್ ಯೂನಿಟ್\u200cಗೆ ಎಷ್ಟು ವೆಚ್ಚ ಎಂದು ನೋಡಿ.',
    blurb='ರೆಕಾರ್ಡ್ ದಿನಾಂಕಕ್ಕೆ ಮುಂಚೆ ಖರೀದಿಸಿ ನಷ್ಟಕ್ಕೆ ಮಾರಿದಿರಾ? ನಷ್ಟ ಲೆಕ್ಕಕ್ಕೆ ಬರುತ್ತದೆಯೇ, ಬೋನಸ್ ಯೂನಿಟ್ ವೆಚ್ಚ ನೋಡಿ.',
    h1='ಬೋನಸ್ ಮತ್ತು ಲಾಭಾಂಶ ಸ್ಟ್ರಿಪ್ಪಿಂಗ್ ಪರಿಶೀಲನೆ',
    lede='ವರ್ಷ ಮುಗಿಯುವ ಮೊದಲು ನಷ್ಟ ಬುಕ್ ಮಾಡುತ್ತಿದ್ದೀರಾ? ರೆಕಾರ್ಡ್ ದಿನಾಂಕದ ಸ್ವಲ್ಪ ಮುಂಚೆ ಖರೀದಿಸಿ, ಅದಾದ ಕೂಡಲೇ ಮಾರಿದ ಷೇರು ಅಥವಾ ಯೂನಿಟ್\u200cಗಳ ನಷ್ಟ ಲೆಕ್ಕಕ್ಕೆ ಬಾರದೇ ಇರಬಹುದು. ದಿನಾಂಕಗಳು ಮತ್ತು ಮೊತ್ತಗಳನ್ನು ನಮೂದಿಸಿ; ಸೆಕ್ಷನ್ 175 ಅನ್ವಯಿಸುತ್ತದೆಯೇ, ನಷ್ಟದಲ್ಲಿ ಎಷ್ಟು ಬಿಡಲಾಗುತ್ತದೆ, ಎಷ್ಟು ಲೆಕ್ಕಕ್ಕೆ ಬರುತ್ತದೆ, ಬೋನಸ್ ಷೇರು ಅಥವಾ ಯೂನಿಟ್\u200cಗಳಿಗೆ ಎಷ್ಟು ವೆಚ್ಚ ಸಿಗುತ್ತದೆ ಎಂದು ನೋಡಿ.',
    small='ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 175(8) ರಿಂದ (10) ಪ್ರಕಾರ, ತೆರಿಗೆ ವರ್ಷ 2026-27 ಅಥವಾ ನಂತರದ ಮಾರಾಟಕ್ಕೆ. ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯ ನಿಮಗೆ ತೆರಿಗೆ ವಿನಾಯಿತಿ ಪಡೆದಿತ್ತೇ ಎಂಬುದು ನಿಮ್ಮ ಉತ್ತರ; ಈ ಪುಟ ಅದನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ.' + " " + SHORT,
    secs=[
        ('ಲೆಕ್ಕ ಹೇಗೆ', [
            'ಖರೀದಿ ಅವಧಿ: ರೆಕಾರ್ಡ್ ದಿನಾಂಕಕ್ಕೆ {P} ತಿಂಗಳು ಮುಂಚಿನಿಂದ ರೆಕಾರ್ಡ್ ದಿನಾಂಕದವರೆಗೆ. ಮಾರಾಟ ಅವಧಿ: ರೆಕಾರ್ಡ್ ದಿನಾಂಕದಿಂದ, ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯದಲ್ಲಿ ಷೇರು ಮತ್ತು ಇತರ ಸೆಕ್ಯುರಿಟಿಗಳಿಗೆ {S} ತಿಂಗಳು, ಯೂನಿಟ್\u200cಗಳಿಗೆ {U} ತಿಂಗಳು, ಬೋನಸ್\u200cನಲ್ಲಿ {B} ತಿಂಗಳವರೆಗೆ. ಯಾವುದೇ ಅವಧಿಯ ಹೊರಗಿದ್ದರೆ ನಿಯಮ ಅನ್ವಯಿಸುವುದಿಲ್ಲ, ನಿಮ್ಮ ನಷ್ಟ ಲೆಕ್ಕಕ್ಕೆ ಬರುತ್ತದೆ.'.format(**_F),
            'ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯ: ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025ರ ಸೆಕ್ಷನ್ 175(8) ಆ ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯ ನಿಮಗೆ ತೆರಿಗೆ ರಹಿತವಾಗಿದ್ದರೆ ಮಾತ್ರ, ಆ ಮೊತ್ತದವರೆಗೆ ಮಾತ್ರ ನಷ್ಟವನ್ನು ಬಿಡುತ್ತದೆ. ಉಳಿದ ನಷ್ಟ ಲೆಕ್ಕಕ್ಕೆ ಬರುತ್ತದೆ.',
            'ಬೋನಸ್: ಮಾರಿದ ದಿನ ನಿಮ್ಮ ಬಳಿ ಕೆಲವು ಬೋನಸ್ ಷೇರು ಅಥವಾ ಯೂನಿಟ್\u200cಗಳಿದ್ದರೆ ಸೆಕ್ಷನ್ 175(9) ಸಂಪೂರ್ಣ ನಷ್ಟವನ್ನು ಬಿಡುತ್ತದೆ. ಸೆಕ್ಷನ್ 175(10) ಈ ನಷ್ಟವನ್ನು ಆ ಬೋನಸ್ ಷೇರು ಅಥವಾ ಯೂನಿಟ್\u200cಗಳ ವೆಚ್ಚವನ್ನಾಗಿ ಮಾಡುತ್ತದೆ; ಅವುಗಳನ್ನು ಮಾರಿದಾಗ ಇದು ಮರಳಿ ಬರುತ್ತದೆ.',
        ]),
        ('ಗಮನಿಸಿ', [
            'ರೆಕಾರ್ಡ್ ದಿನಾಂಕದಂದು ಅಥವಾ ಅವಧಿಯ ಕೊನೆಯ ದಿನ ಖರೀದಿ ಅಥವಾ ಮಾರಾಟವನ್ನು ಇಲ್ಲಿ ಅವಧಿಯೊಳಗೆ ಎಣಿಸಲಾಗಿದೆ; ದಿನಗಳನ್ನು ಹೇಗೆ ಎಣಿಸಬೇಕು ಎಂದು ಕಾಯ್ದೆ ಹೇಳುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ ಒಂದು ದಿನದ ಅಂತರ ಸಂಶಯ ನಿವಾರಿಸುತ್ತದೆ. ವೆಚ್ಚವನ್ನು ಎಲ್ಲ ಬೋನಸ್ ಷೇರು ಅಥವಾ ಯೂನಿಟ್\u200cಗಳಿಗೆ ಸಮವಾಗಿ ಹಂಚಲಾಗಿದೆ.',
            'ಲಾಭಾಂಶ ಮತ್ತು ಮ್ಯೂಚುವಲ್ ಫಂಡ್ ಆದಾಯಕ್ಕೆ ಸಾಮಾನ್ಯವಾಗಿ ನಿಮ್ಮ ಕೈಯಲ್ಲಿ ತೆರಿಗೆ ಬೀಳುತ್ತದೆ; ಆಗ ಸೆಕ್ಷನ್ 175(8) ಅನ್ವಯಿಸುವುದಿಲ್ಲ. 1 ಏಪ್ರಿಲ್ 2026ಕ್ಕೆ ಮೊದಲಿನ ಮಾರಾಟಕ್ಕೆ ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 1961ರ ಸೆಕ್ಷನ್ 94(7) ಮತ್ತು (8)ರಲ್ಲಿ ಇದೇ ರೀತಿಯ ನಿಯಮಗಳಿದ್ದವು.',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'ನೀವು ಏನು ಖರೀದಿಸಿ ಮಾರಿದಿರಿ',
    'What came on the record date?':
        'ರೆಕಾರ್ಡ್ ದಿನಾಂಕದಂದು ಏನು ಬಂತು?',
    'A dividend or income':
        'ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯ',
    'Bonus shares or units':
        'ಬೋನಸ್ ಷೇರು ಅಥವಾ ಯೂನಿಟ್',
    'What did you buy?':
        'ನೀವು ಏನು ಖರೀದಿಸಿದಿರಿ?',
    'Shares or other securities':
        'ಷೇರು ಅಥವಾ ಇತರ ಸೆಕ್ಯುರಿಟಿಗಳು',
    'Units':
        'ಯೂನಿಟ್\u200cಗಳು',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'ಯೂನಿಟ್\u200cಗಳು: ಮ್ಯೂಚುವಲ್ ಫಂಡ್, REIT ಅಥವಾ InvIT, ಅಥವಾ AIF ನವು',
    'Date you bought':
        'ಖರೀದಿಸಿದ ದಿನಾಂಕ',
    'Record date':
        'ರೆಕಾರ್ಡ್ ದಿನಾಂಕ',
    'The date the company or fund fixed for the dividend, income or bonus':
        'ಲಾಭಾಂಶ, ಆದಾಯ ಅಥವಾ ಬೋನಸ್\u200cಗಾಗಿ ಕಂಪನಿ ಅಥವಾ ಫಂಡ್ ನಿಗದಿಪಡಿಸಿದ ದಿನಾಂಕ',
    'Date you sold':
        'ಮಾರಿದ ದಿನಾಂಕ',
    'Leave it blank to see what happens if you sell today.':
        'ಖಾಲಿ ಬಿಟ್ಟರೆ ಇಂದು ಮಾರಿದರೆ ಏನಾಗುತ್ತದೆ ಎಂದು ಕಾಣುತ್ತದೆ.',
    'The amounts':
        'ಮೊತ್ತಗಳು',
    'Loss on the sale':
        'ಮಾರಾಟದಲ್ಲಿ ನಷ್ಟ',
    'What you paid for the shares or units you sold, minus what you got for them':
        'ಮಾರಿದ ಷೇರು ಅಥವಾ ಯೂನಿಟ್\u200cಗಳಿಗೆ ನೀವು ಕೊಟ್ಟದ್ದರಿಂದ ಮಾರಾಟದಲ್ಲಿ ಸಿಕ್ಕಿದ್ದನ್ನು ಕಳೆದು',
    'Dividend or income received on them':
        'ಅವುಗಳ ಮೇಲೆ ಸಿಕ್ಕ ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯ',
    'Dividend: what was paid on the shares or units you sold':
        'ಲಾಭಾಂಶ: ಮಾರಿದ ಷೇರು ಅಥವಾ ಯೂನಿಟ್\u200cಗಳ ಮೇಲೆ ಪಾವತಿಸಿದ್ದು',
    'Was that dividend or income exempt from tax for you?':
        'ಆ ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯ ನಿಮಗೆ ತೆರಿಗೆ ರಹಿತವಾಗಿತ್ತೇ?',
    'No, it is taxed':
        'ಇಲ್ಲ, ಅದಕ್ಕೆ ತೆರಿಗೆ ಇದೆ',
    'Yes, it is exempt':
        'ಹೌದು, ತೆರಿಗೆ ರಹಿತ',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'ಲಾಭಾಂಶ ಮತ್ತು ಮ್ಯೂಚುವಲ್ ಫಂಡ್ ಆದಾಯ ಸಾಮಾನ್ಯವಾಗಿ ನಿಮ್ಮ ಆದಾಯಕ್ಕೆ ಸೇರಿ ತೆರಿಗೆಗೆ ಒಳಪಡುತ್ತದೆ',
    'Bonus shares or units you still hold on the sale day':
        'ಮಾರಿದ ದಿನ ನಿಮ್ಮ ಬಳಿ ಉಳಿದ ಬೋನಸ್ ಷೇರು ಅಥವಾ ಯೂನಿಟ್\u200cಗಳು',
    'Bonus: how many of the free ones you kept':
        'ಬೋನಸ್: ಉಚಿತವಾಗಿ ಬಂದವುಗಳಲ್ಲಿ ಎಷ್ಟು ಇಟ್ಟುಕೊಂಡಿದ್ದೀರಿ',
    'Enter the date you bought, the record date and the date you sold.':
        'ಖರೀದಿಸಿದ ದಿನಾಂಕ, ರೆಕಾರ್ಡ್ ದಿನಾಂಕ ಮತ್ತು ಮಾರಿದ ದಿನಾಂಕ ನಮೂದಿಸಿ.',
    'Is the loss ignored?':
        'ನಷ್ಟ ಲೆಕ್ಕಕ್ಕೆ ಬರುವುದಿಲ್ಲವೇ?',
    'Plan your tax-loss harvesting':
        'ಟ್ಯಾಕ್ಸ್-ಲಾಸ್ ಹಾರ್ವೆಸ್ಟಿಂಗ್ ಯೋಜಿಸಿ',
    'Tax on your dividends':
        'ನಿಮ್ಮ ಲಾಭಾಂಶದ ಮೇಲೆ ತೆರಿಗೆ',
    'The rules did not load. Reload the page.':
        'ನಿಯಮಗಳು ಲೋಡ್ ಆಗಲಿಲ್ಲ. ಪುಟವನ್ನು ಮತ್ತೆ ತೆರೆಯಿರಿ.',
    'The sale date is before the date you bought.':
        'ಮಾರಿದ ದಿನಾಂಕ ಖರೀದಿಸಿದ ದಿನಾಂಕಕ್ಕಿಂತ ಮುಂಚಿನದು.',
    'The amount can’t be below zero.':
        'ಮೊತ್ತ ಸೊನ್ನೆಗಿಂತ ಕಡಿಮೆ ಇರಲು ಸಾಧ್ಯವಿಲ್ಲ.',
    'Enter your loss on the sale.':
        'ಮಾರಾಟದಲ್ಲಿನ ನಿಮ್ಮ ನಷ್ಟವನ್ನು ನಮೂದಿಸಿ.',
    'No sale date entered, so today’s date is used.':
        'ಮಾರಿದ ದಿನಾಂಕ ನಮೂದಿಸಿಲ್ಲ, ಆದ್ದರಿಂದ ಇಂದಿನ ದಿನಾಂಕ ತೆಗೆದುಕೊಳ್ಳಲಾಗಿದೆ.',
    'You bought after the record date, so this record date does not touch the sale.':
        'ನೀವು ರೆಕಾರ್ಡ್ ದಿನಾಂಕದ ನಂತರ ಖರೀದಿಸಿದಿರಿ, ಆದ್ದರಿಂದ ಈ ರೆಕಾರ್ಡ್ ದಿನಾಂಕ ಈ ಮಾರಾಟಕ್ಕೆ ಸಂಬಂಧಿಸುವುದಿಲ್ಲ.',
    'You sold before the record date.':
        'ನೀವು ರೆಕಾರ್ಡ್ ದಿನಾಂಕಕ್ಕೆ ಮುಂಚೆಯೇ ಮಾರಿದಿರಿ.',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯಕ್ಕೆ ನಿಮ್ಮ ಕೈಯಲ್ಲಿ ತೆರಿಗೆ ಇದೆ, ಆದ್ದರಿಂದ ಸೆಕ್ಷನ್ 175(8) ಅನ್ವಯಿಸುವುದಿಲ್ಲ.',
    'No dividend or income was received on these, so nothing is ignored.':
        'ಇವುಗಳ ಮೇಲೆ ಯಾವುದೇ ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯ ಸಿಗಲಿಲ್ಲ, ಆದ್ದರಿಂದ ಏನನ್ನೂ ಬಿಡಲಾಗುವುದಿಲ್ಲ.',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'ನಿಮ್ಮ ಬಳಿ ಈಗ ಯಾವುದೇ ಬೋನಸ್ ಷೇರು ಅಥವಾ ಯೂನಿಟ್ ಇಲ್ಲ, ಆದ್ದರಿಂದ ಸೆಕ್ಷನ್ 175(9) ಅನ್ವಯಿಸುವುದಿಲ್ಲ.',
    'Exempt dividend or income':
        'ತೆರಿಗೆ ರಹಿತ ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯ',
    'Dividend or income (taxed)':
        'ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯ (ತೆರಿಗೆಗೆ ಒಳಪಟ್ಟದ್ದು)',
    'Loss ignored':
        'ಲೆಕ್ಕಕ್ಕೆ ಬಾರದ ನಷ್ಟ',
    'Loss you can still set off':
        'ನೀವು ಇನ್ನೂ ಹೊಂದಿಸಬಹುದಾದ (set off) ನಷ್ಟ',
    'Cost of the bonus shares or units you hold':
        'ನಿಮ್ಮ ಬಳಿಯಿರುವ ಬೋನಸ್ ಷೇರು ಅಥವಾ ಯೂನಿಟ್\u200cಗಳ ವೆಚ್ಚ',
    'Cost per bonus share or unit':
        'ಪ್ರತಿ ಬೋನಸ್ ಷೇರು ಅಥವಾ ಯೂನಿಟ್\u200cನ ವೆಚ್ಚ',
    'Buying window':
        'ಖರೀದಿ ಅವಧಿ',
    'Selling window':
        'ಮಾರಾಟ ಅವಧಿ',
    'Safe to sell from':
        'ಈ ದಿನಾಂಕದಿಂದ ಮಾರುವುದು ಸುರಕ್ಷಿತ',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'ಸೆಕ್ಷನ್ 175(9) ಅನ್ವಯಿಸುತ್ತದೆ: ಸಂಪೂರ್ಣ ನಷ್ಟ ಲೆಕ್ಕಕ್ಕೆ ಬರುವುದಿಲ್ಲ, ಅದು ನಿಮ್ಮ ಬೋನಸ್ ಷೇರು ಅಥವಾ ಯೂನಿಟ್\u200cಗಳ ವೆಚ್ಚವಾಗುತ್ತದೆ.',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'ಸೆಕ್ಷನ್ 175(8) ಅನ್ವಯಿಸುತ್ತದೆ: ತೆರಿಗೆ ರಹಿತ ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯದ ಮೊತ್ತದವರೆಗೆ ನಷ್ಟ ಲೆಕ್ಕಕ್ಕೆ ಬರುವುದಿಲ್ಲ.',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'ತೆರಿಗೆ ರಹಿತ ಲಾಭಾಂಶ ಅಥವಾ ಆದಾಯದವರೆಗಿನ ನಷ್ಟದ ಭಾಗ ಮಾತ್ರ ಲೆಕ್ಕಕ್ಕೆ ಬರುವುದಿಲ್ಲ; ಉಳಿದದ್ದು ಬಂಡವಾಳ ನಷ್ಟವಾಗಿ ಲೆಕ್ಕಕ್ಕೆ ಬರುತ್ತದೆ.',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'ಬೋನಸ್ ಷೇರು ಅಥವಾ ಯೂನಿಟ್\u200cಗಳನ್ನು ಮಾರಿದಾಗ ಈ ವೆಚ್ಚವನ್ನು ಮಾರಾಟ ಬೆಲೆಯಿಂದ ಕಳೆಯಲಾಗುತ್ತದೆ; ಆದ್ದರಿಂದ ಬಿಟ್ಟ ನಷ್ಟ ಆಗ ಮರಳಿ ಬರುತ್ತದೆ.',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'ವೆಚ್ಚವನ್ನು ಬೋನಸ್ ಷೇರು ಅಥವಾ ಯೂನಿಟ್\u200cಗಳಿಗೆ ಹೇಗೆ ಹಂಚಬೇಕು ಎಂದು ಕಾಯ್ದೆ ಹೇಳುವುದಿಲ್ಲ; ಇಲ್ಲಿ ಸಮವಾಗಿ ಹಂಚಲಾಗಿದೆ.',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'ರೆಕಾರ್ಡ್ ದಿನಾಂಕದಂದು, ಅಥವಾ ಅವಧಿಯ ಕೊನೆಯ ದಿನ ಖರೀದಿ ಅಥವಾ ಮಾರಾಟವನ್ನು ಇಲ್ಲಿ ಅವಧಿಯೊಳಗೆ ಎಣಿಸಲಾಗಿದೆ; ದಿನಗಳನ್ನು ಹೇಗೆ ಎಣಿಸಬೇಕು ಎಂದು ಕಾಯ್ದೆ ಹೇಳುವುದಿಲ್ಲ.',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 ರಂದು ಖರೀದಿಸಿದ್ದು, $2 ರಂದು ಆರಂಭವಾಗುವ ಖರೀದಿ ಅವಧಿಗೆ ಮುಂಚೆ.'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 ರಂದು ಮಾರಿದ್ದು, $2 ರಂದು ಮುಗಿಯುವ ಮಾರಾಟ ಅವಧಿಯ ನಂತರ.'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'ನಿಮ್ಮ ನಷ್ಟ ಲೆಕ್ಕಕ್ಕೆ ಬರುತ್ತದೆ: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'ಲೆಕ್ಕಕ್ಕೆ ಬಾರದ ನಷ್ಟ: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'ತೆರಿಗೆ ವರ್ಷ $1 ರಲ್ಲಿ ಈ ನಷ್ಟ ಬುಕ್ ಮಾಡಿದರೆ ಪ್ರಯೋಜನವಿಲ್ಲ: ಅದು ಲೆಕ್ಕಕ್ಕೆ ಬರುವುದಿಲ್ಲ. $2 ರಿಂದ ಮಾರಾಟ ನಿಯಮದ ಹೊರಗೆ, ತೆರಿಗೆ ವರ್ಷ $3 ರಲ್ಲಿ.'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 ರಿಂದ ಮಾರಾಟ ನಿಯಮದ ಹೊರಗೆ, ಆದರೂ ತೆರಿಗೆ ವರ್ಷ $2 ರಲ್ಲೇ ಬರುತ್ತದೆ.'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 ಕ್ಕೆ ಮೊದಲಿನ ಮಾರಾಟಕ್ಕೆ ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, $2 ರ ಸೆಕ್ಷನ್ 94(7) ಮತ್ತು (8)ರಲ್ಲಿ ಇದೇ ರೀತಿಯ ನಿಯಮಗಳಿದ್ದವು.'),
    (r"^" + D + r" to " + D + r"$",
     '$1 ರಿಂದ $2 ರವರೆಗೆ'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'ಖರೀದಿ ಅವಧಿ: $1 ರಿಂದ $2 ರವರೆಗೆ'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'ಮಾರಾಟ ಅವಧಿ: $1 ರಿಂದ $2 ರವರೆಗೆ'),
    (r"^Safe to sell from: " + D + r"$",
     'ಈ ದಿನಾಂಕದಿಂದ ಮಾರುವುದು ಸುರಕ್ಷಿತ: $1'),
]
