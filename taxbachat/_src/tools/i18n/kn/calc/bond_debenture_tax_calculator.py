"""Kannada page kn/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/bond_debenture.py (the form and the page; the holding period, the section 76 date,
the carry-forward years and the TDS row in RULES, read here too), static/t/bond-tax.js (the results). Generated
for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.bond_debenture import LTR, NPR, RULES, THR, TDSR

# The figures, from the English page's data: 12 months, the 12.5% rate, the TDS rate, limit and no-PAN rate,
# the 23 July 2024 date of section 76 (day and year; the month is a word) and the carry-forward years.
_F = dict(M=RULES["listed"], R=LTR, T=TDSR, X=THR, N=NPR, CD=int(RULES["cut"][8:]), CY=RULES["cut"][:4],
          Y=RULES["carry"], TY=C.TAX_YEAR)

PAGE = dict(
    name='ಬಾಂಡ್ ಮತ್ತು ಡಿಬೆಂಚರ್ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್',
    title='ಬಾಂಡ್ ಮತ್ತು ಡಿಬೆಂಚರ್ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್: ಪಟ್ಟಿ ಮಾಡಿದ, ಪಟ್ಟಿ ಮಾಡದ, ಮಾರುಕಟ್ಟೆ-ಸಂಬಂಧಿತ, ಕನ್ನಡದಲ್ಲಿ' + " | " + C.SITE_NAME,
    desc='ಬಾಂಡ್, ಡಿಬೆಂಚರ್, ಮಾರುಕಟ್ಟೆ-ಸಂಬಂಧಿತ ಡಿಬೆಂಚರ್ ಅಥವಾ ಶೂನ್ಯ-ಕೂಪನ್ ಬಾಂಡ್ ಮಾರಿದಿರಾ, ರಿಡೀಮ್ ಆಯಿತೇ? ಲಾಭ ಅಲ್ಪಾವಧಿಯೇ ದೀರ್ಘಾವಧಿಯೇ, ಅದರ ಮೇಲೆ ಮತ್ತು ಬಡ್ಡಿಯ ಮೇಲೆ ತೆರಿಗೆ ನೋಡಿ.',
    blurb='ಪಟ್ಟಿ ಮಾಡಿದ, ಪಟ್ಟಿ ಮಾಡದ, ಮಾರುಕಟ್ಟೆ-ಸಂಬಂಧಿತ ಅಥವಾ ಶೂನ್ಯ-ಕೂಪನ್: ಅಲ್ಪಾವಧಿಯೇ ದೀರ್ಘಾವಧಿಯೇ, ಲಾಭ ಮತ್ತು ಬಡ್ಡಿಯ ಮೇಲೆ ತೆರಿಗೆ, TDS.',
    h1='ಬಾಂಡ್ ಮತ್ತು ಡಿಬೆಂಚರ್ ತೆರಿಗೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್',
    lede='ನಿಮ್ಮ ಬಳಿ ಏನಿತ್ತು ಎಂದು ಆರಿಸಿ, ಎಷ್ಟು ಕೊಟ್ಟಿರಿ, ಎಷ್ಟು ಬಂತು, ದಿನಾಂಕಗಳು ಮತ್ತು ವರ್ಷದ ಬಡ್ಡಿ ನಮೂದಿಸಿ. ಲಾಭ ಅಲ್ಪಾವಧಿಯೇ ದೀರ್ಘಾವಧಿಯೇ, ಪ್ರತಿ ಪದ್ಧತಿಯಲ್ಲಿ ಅದರ ಮೇಲೆ ಮತ್ತು ಬಡ್ಡಿಯ ಮೇಲೆ ತೆರಿಗೆ, ಬಡ್ಡಿಯ ಮೇಲಿನ TDS ನೋಡಿ.',
    small='ಹೂಡಿಕೆಯಾಗಿ ಬಾಂಡ್ ಇಟ್ಟುಕೊಂಡ ನಿವಾಸಿ ವ್ಯಕ್ತಿಗೆ, {CD} ಜುಲೈ {CY} ರಿಂದ ತೆರಿಗೆ ವರ್ಷ {TY} ಅಂತ್ಯದವರೆಗಿನ ಮಾರಾಟಕ್ಕೆ. ತೆರಿಗೆ ಎಂದರೆ ಲಾಭ ಸಹಿತ ಮತ್ತು ರಹಿತ, ನಂತರ ಬಡ್ಡಿ ಸೇರಿಸಿ, ಆ ವರ್ಷ ನಿಮ್ಮ ತೆರಿಗೆಯಲ್ಲಿನ ವ್ಯತ್ಯಾಸ, ರಿಬೇಟ್, ಸರ್\u200cಚಾರ್ಜ್ ಮತ್ತು ಸೆಸ್ ಸೇರಿ.'.format(**_F) + " " + SHORT,
    secs=[
        ('ಲೆಕ್ಕ ಹೇಗೆ', [
            'ಲಾಭ = ಬಂದ ಮೊತ್ತದಿಂದ ಕೊಟ್ಟ ಬೆಲೆ ಮತ್ತು ಮಾರಾಟ ವೆಚ್ಚ ಕಳೆದು, ಇಂಡೆಕ್ಸೇಶನ್ ಇಲ್ಲದೆ (ಸೆಕ್ಷನ್ 72). ಪಟ್ಟಿ ಮಾಡಿದ ಬಾಂಡ್ ಅಥವಾ ಡಿಬೆಂಚರ್, ಅಥವಾ ಶೂನ್ಯ-ಕೂಪನ್ ಬಾಂಡ್, {M} ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ಇಟ್ಟರೆ ದೀರ್ಘಾವಧಿ (ಸೆಕ್ಷನ್ 2(101)), ಅದರ ಮೇಲೆ {R} ತೆರಿಗೆ (ಸೆಕ್ಷನ್ 197).'.format(**_F),
            'ಮಾರುಕಟ್ಟೆ-ಸಂಬಂಧಿತ ಡಿಬೆಂಚರ್, ಮತ್ತು {CD} ಜುಲೈ {CY} ರಿಂದ ಮಾರಿದ, ರಿಡೀಮ್ ಆದ ಅಥವಾ ಪಕ್ವವಾದ ಪಟ್ಟಿ ಮಾಡದ ಬಾಂಡ್ ಅಥವಾ ಡಿಬೆಂಚರ್, ಯಾವಾಗಲೂ ಅಲ್ಪಾವಧಿ (ಸೆಕ್ಷನ್ 76). ಅಲ್ಪಾವಧಿ ಲಾಭ ನಿಮ್ಮ ಆದಾಯಕ್ಕೆ ಸೇರಿ ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ತೆರಿಗೆ.'.format(**_F),
            'ಬಡ್ಡಿಗೆ ಅದು ಬಂದ ವರ್ಷದಲ್ಲೇ ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ತೆರಿಗೆ. ವರ್ಷದಲ್ಲಿ {X} ಮೀರಿದರೆ ಪಾವತಿಸುವವರು {T} TDS ಕಡಿತ ಮಾಡುತ್ತಾರೆ (ಸೆಕ್ಷನ್ 393(1)), PAN ಇಲ್ಲದಿದ್ದರೆ {N}; ಇದು ನಿಮ್ಮ ತೆರಿಗೆಯಲ್ಲೇ ಲೆಕ್ಕಕ್ಕೆ ಬರುತ್ತದೆ.'.format(**_F),
        ]),
        ('ಗಮನಿಸಿ', [
            'ಇಲ್ಲಿ ಶೂನ್ಯ-ಕೂಪನ್ ಬಾಂಡ್ ಎಂದರೆ ಕೇಂದ್ರ ಸರ್ಕಾರ ಅಧಿಸೂಚಿಸಿದ್ದು (ಸೆಕ್ಷನ್ 2(112)). ಈ ಪುಟ ಸೆಕ್ಷನ್ 76 ಅನ್ನು ಪಟ್ಟಿ ಮಾಡದ ಶೂನ್ಯ-ಕೂಪನ್ ಬಾಂಡ್\u200cಗೂ ಅನ್ವಯಿಸುತ್ತದೆ ಎಂದು ಓದುತ್ತದೆ; ತೆರಿಗೆ ತಜ್ಞರನ್ನು ಕೇಳಿ.',
            'ತೆರಿಗೆ-ಮುಕ್ತ ಬಾಂಡ್\u200cಗಳ ಬಡ್ಡಿಗೆ ವಿನಾಯಿತಿ ಇದೆ: ಬಡ್ಡಿ ಖಾಲಿ ಬಿಡಿ. ಎರಡು ಕೂಪನ್ ದಿನಾಂಕಗಳ ನಡುವೆ ಮಾರಿದ ಪಟ್ಟಿ ಮಾಡಿದ ಬಾಂಡ್\u200cನ ಬೆಲೆಯನ್ನು ಕಾಂಟ್ರಾಕ್ಟ್ ನೋಟ್\u200cನಲ್ಲಿರುವಂತೆ ನಮೂದಿಸಿ; ಬೆಲೆಯಲ್ಲಿರುವ ಬಡ್ಡಿಯ ತೆರಿಗೆ ಇಲ್ಲಿ ಲೆಕ್ಕ ಹಾಕಿಲ್ಲ.',
            'ನಷ್ಟವನ್ನು ಬಂಡವಾಳ ಲಾಭಗಳಿಂದ ಕಳೆಯಬಹುದು (ದೀರ್ಘಾವಧಿ ನಷ್ಟ ದೀರ್ಘಾವಧಿ ಲಾಭಗಳಿಂದ ಮಾತ್ರ) ಮತ್ತು {Y} ತೆರಿಗೆ ವರ್ಷಗಳವರೆಗೆ ಮುಂದೆ ಒಯ್ಯಬಹುದು. ತೆರಿಗೆ ವರ್ಷ {TY} ಕ್ಕಿಂತ ಮೊದಲಿನ ಮಾರಾಟಕ್ಕೆ ಇದೇ ನಿಯಮಗಳು ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 1961 ರಲ್ಲಿ ಇದ್ದವು.'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'ಬಾಂಡ್ ಅಥವಾ ಡಿಬೆಂಚರ್',
    'What you held':
        'ನಿಮ್ಮ ಬಳಿ ಏನಿತ್ತು',
    'Listed bond or debenture':
        'ಪಟ್ಟಿ ಮಾಡಿದ ಬಾಂಡ್ ಅಥವಾ ಡಿಬೆಂಚರ್',
    'Unlisted bond or debenture':
        'ಪಟ್ಟಿ ಮಾಡದ ಬಾಂಡ್ ಅಥವಾ ಡಿಬೆಂಚರ್',
    'Market-linked debenture':
        'ಮಾರುಕಟ್ಟೆ-ಸಂಬಂಧಿತ ಡಿಬೆಂಚರ್',
    'Zero-coupon bond, listed':
        'ಶೂನ್ಯ-ಕೂಪನ್ ಬಾಂಡ್, ಪಟ್ಟಿ ಮಾಡಿದ್ದು',
    'Zero-coupon bond, not listed':
        'ಶೂನ್ಯ-ಕೂಪನ್ ಬಾಂಡ್, ಪಟ್ಟಿ ಮಾಡದ್ದು',
    'Date you bought it':
        'ಖರೀದಿಸಿದ ದಿನಾಂಕ',
    'The day it was allotted to you, or the day you bought it':
        'ನಿಮಗೆ ಹಂಚಿಕೆಯಾದ ದಿನ, ಅಥವಾ ನೀವು ಖರೀದಿಸಿದ ದಿನ',
    'What you paid':
        'ನೀವು ಕೊಟ್ಟದ್ದು',
    'The price, plus brokerage when you bought':
        'ಬೆಲೆ, ಖರೀದಿಸುವಾಗಿನ ಬ್ರೋಕರೇಜ್ ಸೇರಿ',
    'Date you sold it, or it was redeemed or matured':
        'ಮಾರಿದ, ರಿಡೀಮ್ ಆದ ಅಥವಾ ಪಕ್ವವಾದ ದಿನಾಂಕ',
    'What you got':
        'ನಿಮಗೆ ಬಂದದ್ದು',
    'The sale price or the redemption amount, without the interest':
        'ಮಾರಾಟ ಬೆಲೆ ಅಥವಾ ರಿಡೆಂಪ್ಶನ್ ಮೊತ್ತ, ಬಡ್ಡಿ ಇಲ್ಲದೆ',
    'Costs of selling':
        'ಮಾರಾಟದ ವೆಚ್ಚಗಳು',
    'Brokerage and charges':
        'ಬ್ರೋಕರೇಜ್ ಮತ್ತು ಶುಲ್ಕಗಳು',
    'Interest you got in that tax year':
        'ಆ ತೆರಿಗೆ ವರ್ಷದಲ್ಲಿ ಬಂದ ಬಡ್ಡಿ',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'ವರ್ಷದಲ್ಲಿ ಈ ಬಾಂಡ್ ಅಥವಾ ಡಿಬೆಂಚರ್ ಮೇಲೆ ಬಂದ ಕೂಪನ್\u200cಗಳು; ಇಲ್ಲದಿದ್ದರೆ ಖಾಲಿ ಬಿಡಿ',
    'Tax on your bond':
        'ನಿಮ್ಮ ಬಾಂಡ್ ಮೇಲಿನ ತೆರಿಗೆ',
    'Pick what you held and enter the dates and the amounts.':
        'ನಿಮ್ಮ ಬಳಿ ಏನಿತ್ತು ಎಂದು ಆರಿಸಿ, ದಿನಾಂಕಗಳು ಮತ್ತು ಮೊತ್ತಗಳನ್ನು ನಮೂದಿಸಿ.',
    'TDS rates on interest and more':
        'ಬಡ್ಡಿ ಮತ್ತು ಇತರ ಪಾವತಿಗಳ ಮೇಲೆ TDS ದರಗಳು',
    'Short or long-term, any asset':
        'ಅಲ್ಪಾವಧಿಯೇ ದೀರ್ಘಾವಧಿಯೇ, ಯಾವುದೇ ಆಸ್ತಿಗೆ',
    'Enter both dates, what you paid and what you got.':
        'ಎರಡೂ ದಿನಾಂಕಗಳು, ನೀವು ಕೊಟ್ಟದ್ದು ಮತ್ತು ಬಂದದ್ದನ್ನು ನಮೂದಿಸಿ.',
    'The sale date is before the purchase date. Check both dates.':
        'ಮಾರಿದ ದಿನಾಂಕ ಖರೀದಿಸಿದ ದಿನಾಂಕಕ್ಕಿಂತ ಮೊದಲಿದೆ. ಎರಡೂ ದಿನಾಂಕಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'ಮಾರುಕಟ್ಟೆ-ಸಂಬಂಧಿತ ಡಿಬೆಂಚರ್\u200cನ ಲಾಭ ಯಾವಾಗಲೂ ಅಲ್ಪಾವಧಿ (ಸೆಕ್ಷನ್ 76).',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'ಅಲ್ಪಾವಧಿ ಲಾಭ ನಿಮ್ಮ ಆದಾಯಕ್ಕೆ ಸೇರುತ್ತದೆ ಮತ್ತು ನಿಮ್ಮ ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ತೆರಿಗೆ ಬೀಳುತ್ತದೆ.',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'ಶೂನ್ಯ-ಕೂಪನ್ ಬಾಂಡ್\u200cಗೆ ಬಡ್ಡಿ ಇಲ್ಲ: ಪಕ್ವತೆಯಲ್ಲಿ ಬರುವ ಇಡೀ ವ್ಯತ್ಯಾಸ ಬಂಡವಾಳ ಲಾಭ. ಕೇಂದ್ರ ಸರ್ಕಾರ ಅಧಿಸೂಚಿಸಿದ ಬಾಂಡ್ ಮಾತ್ರ ಲೆಕ್ಕಕ್ಕೆ ಬರುತ್ತದೆ (ಸೆಕ್ಷನ್ 2(112)).',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'ಈ ಪುಟ ಸೆಕ್ಷನ್ 76 ಅನ್ನು ಪಟ್ಟಿ ಮಾಡದ ಶೂನ್ಯ-ಕೂಪನ್ ಬಾಂಡ್\u200cಗೂ ಅನ್ವಯಿಸುತ್ತದೆ ಎಂದು ಓದುತ್ತದೆ. ತೆರಿಗೆ ತಜ್ಞರನ್ನು ಕೇಳಿ.',
    'No gain and no loss':
        'ಲಾಭವೂ ಇಲ್ಲ, ನಷ್ಟವೂ ಇಲ್ಲ',
    'Long-term loss':
        'ದೀರ್ಘಾವಧಿ ನಷ್ಟ',
    'Short-term loss':
        'ಅಲ್ಪಾವಧಿ ನಷ್ಟ',
    'Gain':
        'ಲಾಭ',
    'Loss':
        'ನಷ್ಟ',
    'Tax on the gain, new regime':
        'ಲಾಭದ ಮೇಲೆ ತೆರಿಗೆ, ಹೊಸ ಪದ್ಧತಿ',
    'Tax on the gain, old regime':
        'ಲಾಭದ ಮೇಲೆ ತೆರಿಗೆ, ಹಳೆಯ ಪದ್ಧತಿ',
    'Tax on the interest, new regime':
        'ಬಡ್ಡಿಯ ಮೇಲೆ ತೆರಿಗೆ, ಹೊಸ ಪದ್ಧತಿ',
    'Tax on the interest, old regime':
        'ಬಡ್ಡಿಯ ಮೇಲೆ ತೆರಿಗೆ, ಹಳೆಯ ಪದ್ಧತಿ',
    'TDS on the interest':
        'ಬಡ್ಡಿಯ ಮೇಲಿನ TDS',
    'On the gain':
        'ಲಾಭದ ಮೇಲೆ',
    'On the interest':
        'ಬಡ್ಡಿಯ ಮೇಲೆ',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್ $1 ರಿಂದಾದ ಮಾರಾಟಕ್ಕೆ, ಆಗ ಈಗಿನ ನಿಯಮಗಳು ಶುರುವಾದವು.'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ತೆರಿಗೆ ವರ್ಷ $1 ಅಂತ್ಯದವರೆಗಿನ ಮಾರಾಟಕ್ಕೆ.'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 ರಿಂದ ಮಾರಿದ ಅಥವಾ ರಿಡೀಮ್ ಆದ ಪಟ್ಟಿ ಮಾಡದ ಬಾಂಡ್ ಅಥವಾ ಡಿಬೆಂಚರ್ ಯಾವಾಗಲೂ ಅಲ್ಪಾವಧಿ (ಸೆಕ್ಷನ್ 76).'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ಇಟ್ಟಿರಿ, ಆದ್ದರಿಂದ ದೀರ್ಘಾವಧಿ (ಸೆಕ್ಷನ್ 2(101)).'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 ತಿಂಗಳು ಅಥವಾ ಕಡಿಮೆ ಇಟ್ಟಿರಿ, ಆದ್ದರಿಂದ ಅಲ್ಪಾವಧಿ (ಸೆಕ್ಷನ್ 2(101)).'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'ಬಾಂಡ್ ಅಥವಾ ಡಿಬೆಂಚರ್\u200cನ ದೀರ್ಘಾವಧಿ ಲಾಭಕ್ಕೆ ಇಂಡೆಕ್ಸೇಶನ್ ಇಲ್ಲ; ಅದರ ಮೇಲೆ $1 ತೆರಿಗೆ (ಸೆಕ್ಷನ್ 197).'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'ಅಲ್ಪಾವಧಿ ನಷ್ಟವನ್ನು ಯಾವುದೇ ಬಂಡವಾಳ ಲಾಭದಿಂದ ಕಳೆಯಬಹುದು, ದೀರ್ಘಾವಧಿ ನಷ್ಟವನ್ನು ದೀರ್ಘಾವಧಿ ಲಾಭಗಳಿಂದ ಮಾತ್ರ. ಉಳಿದದ್ದನ್ನು $1 ತೆರಿಗೆ ವರ್ಷಗಳವರೆಗೆ ಮುಂದೆ ಒಯ್ಯಬಹುದು (ಸೆಕ್ಷನ್ 108 ಮತ್ತು 111).'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'ಒಬ್ಬ ಪಾವತಿದಾರರಿಂದ ವರ್ಷದಲ್ಲಿ ಬಡ್ಡಿ $2 ಮೀರಿದರೆ $1 TDS ಕಡಿತವಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 393(1)), PAN ಇಲ್ಲದೆ $3. ಇದು ನಿಮ್ಮ ತೆರಿಗೆಯ ಭಾಗವೇ, ಹೆಚ್ಚುವರಿ ಅಲ್ಲ: ರಿಟರ್ನ್\u200cನಲ್ಲಿ ಕ್ಲೇಮ್ ಮಾಡಿ.'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'ದೀರ್ಘಾವಧಿ ಲಾಭ: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'ದೀರ್ಘಾವಧಿ ನಷ್ಟ: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'ಅಲ್ಪಾವಧಿ ಲಾಭ: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'ಅಲ್ಪಾವಧಿ ನಷ್ಟ: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 ಕ್ಕಿಂತ ಮೊದಲಿನ ತೆರಿಗೆ ವರ್ಷಗಳಿಗೆ ಇದೇ ನಿಯಮಗಳು ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, $2 ರಲ್ಲಿ ಇದ್ದವು.'),
]
