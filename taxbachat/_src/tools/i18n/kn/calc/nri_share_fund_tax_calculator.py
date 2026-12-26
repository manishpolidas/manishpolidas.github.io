"""kn page kn/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' ಲಕ್ಷ')

PAGE = dict(
    name='ಷೇರು, ಮ್ಯೂಚುವಲ್ ಫಂಡ್\u200cಗಳ ಮೇಲೆ NRI ತೆರಿಗೆ',
    title='ಭಾರತೀಯ ಷೇರು, ಮ್ಯೂಚುವಲ್ ಫಂಡ್\u200cಗಳ ಮೇಲೆ NRI ತೆರಿಗೆ: ತೆರಿಗೆ, TDS ಮತ್ತು ರಿಫಂಡ್' + " | " + C.SITE_NAME,
    desc='NRI ಆಗಿ ಭಾರತೀಯ ಷೇರು ಅಥವಾ ಮ್ಯೂಚುವಲ್ ಫಂಡ್ ಮಾರಿದ್ದೀರಾ? ಅನಿವಾಸಿಯಾಗಿ ತೆರಿಗೆ, ಮೂಲ ವಿನಾಯಿತಿ ಅಥವಾ ರಿಬೇಟ್ ಏಕಿಲ್ಲ, ಮತ್ತು TDS ರಿಫಂಡ್ ಅಥವಾ ಬಾಕಿ ತೆರಿಗೆ ನೋಡಿ.',
    blurb='ಭಾರತೀಯ ಷೇರು, ಮ್ಯೂಚುವಲ್ ಫಂಡ್ ಲಾಭಗಳ ಮೇಲೆ ಅನಿವಾಸಿಯ ತೆರಿಗೆ, ಲಾಭಗಳ ಮೇಲೆ ಮೂಲ ವಿನಾಯಿತಿ ಮತ್ತು ರಿಬೇಟ್ ಇಲ್ಲದೆ, TDS ಜೊತೆ ಹೋಲಿಸಿ: ನಿಮ್ಮ ರಿಫಂಡ್ ಅಥವಾ ಬಾಕಿ ತೆರಿಗೆ.',
    h1='ಭಾರತೀಯ ಷೇರು, ಮ್ಯೂಚುವಲ್ ಫಂಡ್\u200cಗಳ ಮೇಲೆ NRI ತೆರಿಗೆ: ತೆರಿಗೆ, TDS ಮತ್ತು ರಿಫಂಡ್',
    lede='ವರ್ಷವಿಡೀ ನೀವು ಅನಿವಾಸಿ (non-resident) ಆಗಿದ್ದು ಭಾರತೀಯ ಷೇರು ಅಥವಾ ಮ್ಯೂಚುವಲ್ ಫಂಡ್ ಯೂನಿಟ್\u200cಗಳನ್ನು ಮಾರಿದ್ದರೆ, ಬಗೆಯ ಪ್ರಕಾರ ನಿಮ್ಮ ಲಾಭಗಳು, ಇತರ ಭಾರತೀಯ ಆದಾಯ ಮತ್ತು TDS ನಮೂದಿಸಿ. ಅನಿವಾಸಿಯಾಗಿ ತೆರಿಗೆ, ಅಷ್ಟೇ ಆದಾಯದ ನಿವಾಸಿಯ ತೆರಿಗೆ, ಮತ್ತು ರಿಫಂಡ್ ಬರುತ್ತದೆಯೇ ಅಥವಾ ತೆರಿಗೆ ಬಾಕಿಯೇ ಎಂಬುದು ಕಾಣುತ್ತದೆ.',
    small=('ತೆರಿಗೆ ವರ್ಷ {ty}, ವರ್ಷವಿಡೀ ಅನಿವಾಸಿಯಾಗಿದ್ದ ವ್ಯಕ್ತಿ, ಲಾಭಗಳು ಈಗಾಗಲೇ ರೂಪಾಯಿಗಳಲ್ಲಿ ಲೆಕ್ಕ ಹಾಕಿದವು, ತೆರಿಗೆ ಒಪ್ಪಂದದ (treaty) ಪರಿಹಾರ ಇಲ್ಲ. ಸರ್\u200cಚಾರ್ಜ್ (surcharge) ಮತ್ತು 4% ಸೆಸ್ (cess) ಸೇರಿವೆ. ನಿವಾಸಿಯ ಅಂಕಿ 60 ವರ್ಷದೊಳಗಿನ ನಿವಾಸಿಯದು.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('ಅನಿವಾಸಿಗೆ ತೆರಿಗೆ ಹೇಗೆ ಲೆಕ್ಕವಾಗುತ್ತದೆ', [
            ('ದರಗಳು ನಿವಾಸಿಯವೇ: ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರು, ಈಕ್ವಿಟಿ ಫಂಡ್\u200cಗಳ ಅಲ್ಪಾವಧಿ ಲಾಭ {st} (ಸೆಕ್ಷನ್ 196); ದೀರ್ಘಾವಧಿ ಲಾಭದಲ್ಲಿ ವರ್ಷಕ್ಕೆ {ex} ಮೀರಿದ ಭಾಗಕ್ಕೆ {lt} (ಸೆಕ್ಷನ್ 198); ಇತರ ದೀರ್ಘಾವಧಿ ಲಾಭಗಳು {lt} (ಸೆಕ್ಷನ್ 197); ಉಳಿದ ಅಲ್ಪಾವಧಿ ಲಾಭಗಳು ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ಲಾಭಗಳ ಮೇಲೆ ಮೂಲ ವಿನಾಯಿತಿ ಇಲ್ಲ: ಸೆಕ್ಷನ್ 196(2), 197(2) ಮತ್ತು 198(3) ಬಳಸದ ಮೂಲ ವಿನಾಯಿತಿ ಮಿತಿಯಿಂದ ಈ ಲಾಭಗಳನ್ನು ಕಡಿಮೆ ಮಾಡುವ ಅವಕಾಶವನ್ನು “ನಿವಾಸಿ ವ್ಯಕ್ತಿ ಅಥವಾ ಹಿಂದೂ ಅವಿಭಕ್ತ ಕುಟುಂಬ”ಕ್ಕೆ ಮಾತ್ರ ಕೊಡುತ್ತವೆ.',
            'ರಿಬೇಟ್ ಇಲ್ಲ: ಸೆಕ್ಷನ್ 156 “ಭಾರತದಲ್ಲಿ ನಿವಾಸಿಯಾದ ವ್ಯಕ್ತಿ”ಗೆ, ಹಾಗಾಗಿ ಅನಿವಾಸಿಗೆ ಯಾವ ಪದ್ಧತಿಯಲ್ಲೂ ಇದು ಸಿಗುವುದಿಲ್ಲ.',
            'ದೊಡ್ಡ ಆದಾಯಗಳ ಮೇಲೆ ಸರ್\u200cಚಾರ್ಜ್ (surcharge), ಈ ಲಾಭಗಳ ಮೇಲೆ ಎಂದಿಗೂ 15% ಮೀರುವುದಿಲ್ಲ, ನಂತರ 4% ಆರೋಗ್ಯ ಮತ್ತು ಶಿಕ್ಷಣ ಸೆಸ್ (cess).',
            'TDS ಅನ್ನು ತೆರಿಗೆಯಿಂದ ಕಳೆಯಲಾಗುತ್ತದೆ. ನಿಮ್ಮ ತೆರಿಗೆಗಿಂತ ಹೆಚ್ಚು TDS ಕಡಿತವಾದರೆ, ಹೆಚ್ಚುವರಿ ಮೊತ್ತ ರಿಟರ್ನ್ (ITR-2) ಸಲ್ಲಿಸಿದಾಗ ಮಾತ್ರ ಮರಳಿ ಬರುತ್ತದೆ.',
        ]),
        ('ಅನಿವಾಸಿಯ ಮೇಲೆ TDS', [
            ('ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026, ಮೊದಲ ಅನುಸೂಚಿ, ಭಾಗ II: ಸೆಕ್ಷನ್ 196 ಅಲ್ಪಾವಧಿ ಲಾಭಗಳಿಗೆ {st}, ದೀರ್ಘಾವಧಿ ಲಾಭಗಳಿಗೆ {lt} (ಸೆಕ್ಷನ್ 198 ಲಾಭಗಳಿಗೆ {ex} ಮೀರಿದ ಭಾಗಕ್ಕೆ ಮಾತ್ರ), NRO ಬಡ್ಡಿಯಂತಹ ಇತರ ಆದಾಯಕ್ಕೆ {top}, ಜೊತೆಗೆ ಸರ್\u200cಚಾರ್ಜ್ ಮತ್ತು ಸೆಸ್.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ಪ್ರತಿ ಪಾವತಿದಾರರು ತಮ್ಮ ಪಾವತಿಗಳ ಮೇಲಷ್ಟೇ TDS ಲೆಕ್ಕ ಹಾಕುತ್ತಾರೆ, ಹಾಗಾಗಿ Form 168 (ಹಳೆಯ Form 26AS) ನಲ್ಲಿನ ಒಟ್ಟು ನಿಮ್ಮ ವರ್ಷದ ತೆರಿಗೆಗಿಂತ ಬೇರೆಯಾಗಿರಬಹುದು.',
        ]),
        ('ಈ ಪುಟ ಏನು ಮಾಡುವುದಿಲ್ಲ', [
            'ಇದು ಪ್ರತಿ ಲಾಭವನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಲೆಕ್ಕ ಹಾಕುವುದಿಲ್ಲ: ಷೇರು ಅಥವಾ ಮ್ಯೂಚುವಲ್ ಫಂಡ್ ಕ್ಯಾಲ್ಕುಲೇಟರ್, ಅಥವಾ ನಿಮ್ಮ ಬ್ರೋಕರ್ ಸ್ಟೇಟ್\u200cಮೆಂಟ್ ಬಳಸಿ, ಇಲ್ಲಿ ಒಟ್ಟು ಮೊತ್ತಗಳನ್ನು ನಮೂದಿಸಿ.',
            'ಇದು ಲಾಭಗಳನ್ನು ವಿದೇಶಿ ಕರೆನ್ಸಿಗೆ ಬದಲಾಯಿಸುವುದಿಲ್ಲ. ಅನಿವಾಸಿಗೆ ಭಾರತೀಯ ಕಂಪನಿ ಷೇರುಗಳ ಲಾಭ, ಪಟ್ಟಿ ಮಾಡಿದ ಈಕ್ವಿಟಿ ಷೇರುಗಳನ್ನು ಬಿಟ್ಟು, ಖರೀದಿಗೆ ಬಳಸಿದ ವಿದೇಶಿ ಕರೆನ್ಸಿಯಲ್ಲೇ ಲೆಕ್ಕವಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 72(6)). ಅದಕ್ಕಾಗಿ ಒಂದು ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಬರಲಿದೆ.',
            'ಇದು ತೆರಿಗೆ ಒಪ್ಪಂದವನ್ನು (treaty) ಅನ್ವಯಿಸುವುದಿಲ್ಲ; ನಿಮ್ಮ ದೇಶದೊಂದಿಗಿನ ಒಪ್ಪಂದ ಕೆಲವು ಲಾಭಗಳ ಮೇಲಿನ ತೆರಿಗೆಯನ್ನು ಕಡಿಮೆ ಮಾಡಬಹುದು.',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'ಈ ವರ್ಷಕ್ಕೆ ನಿಮ್ಮ ತೆರಿಗೆ ಪದ್ಧತಿ',
    'Non-residents can choose either. The new regime is the default':
        'ಅನಿವಾಸಿಗಳು ಯಾವುದನ್ನಾದರೂ ಆಯ್ಕೆ ಮಾಡಬಹುದು. ಹೊಸ ಪದ್ಧತಿ ಡೀಫಾಲ್ಟ್',
    'Your gains in the year, after costs':
        'ವರ್ಷದಲ್ಲಿ ನಿಮ್ಮ ಲಾಭಗಳು, ವೆಚ್ಚ ಕಳೆದು',
    'Short-term gains: listed shares and equity funds':
        'ಅಲ್ಪಾವಧಿ ಲಾಭಗಳು: ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು ಮತ್ತು ಈಕ್ವಿಟಿ ಫಂಡ್\u200cಗಳು',
    'Long-term gains: listed shares and equity funds':
        'ದೀರ್ಘಾವಧಿ ಲಾಭಗಳು: ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು ಮತ್ತು ಈಕ್ವಿಟಿ ಫಂಡ್\u200cಗಳು',
    'Short-term gains taxed at slab rates':
        'ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ತೆರಿಗೆ ಬೀಳುವ ಅಲ್ಪಾವಧಿ ಲಾಭಗಳು',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'ನಷ್ಟವನ್ನು ಮೈನಸ್ ಚಿಹ್ನೆಯೊಂದಿಗೆ ನಮೂದಿಸಿ. ಲಾಭಗಳನ್ನು ನಿಮ್ಮ ಬ್ರೋಕರ್ ಅಥವಾ ಫಂಡ್ ಹೌಸ್\u200cನ ಬಂಡವಾಳ ಲಾಭ ಸ್ಟೇಟ್\u200cಮೆಂಟ್\u200cನಿಂದ ತೆಗೆದುಕೊಳ್ಳಿ.',
    'Your other Indian income and TDS':
        'ನಿಮ್ಮ ಇತರ ಭಾರತೀಯ ಆದಾಯ ಮತ್ತು TDS',
    'Other Indian income':
        'ಇತರ ಭಾರತೀಯ ಆದಾಯ',
    'TDS deducted in the year':
        'ವರ್ಷದಲ್ಲಿ ಕಡಿತವಾದ TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'ಎಲ್ಲವೂ, Form 168 (ಹಳೆಯ Form 26AS) ಅಥವಾ ನಿಮ್ಮ AIS ನಿಂದ',
    'Advance or self-assessment tax paid':
        'ಕಟ್ಟಿದ ಮುಂಗಡ ತೆರಿಗೆ ಅಥವಾ ಸ್ವಯಂ-ಮೌಲ್ಯಮಾಪನ ತೆರಿಗೆ',
    'Losses from earlier years':
        'ಹಿಂದಿನ ವರ್ಷಗಳ ನಷ್ಟಗಳು',
    'Short-term loss brought forward':
        'ಮುಂದಕ್ಕೆ ತಂದ ಅಲ್ಪಾವಧಿ ನಷ್ಟ',
    'Long-term loss brought forward':
        'ಮುಂದಕ್ಕೆ ತಂದ ದೀರ್ಘಾವಧಿ ನಷ್ಟ',
    'Enter your gains to see the tax and the refund.':
        'ತೆರಿಗೆ ಮತ್ತು ರಿಫಂಡ್ ನೋಡಲು ನಿಮ್ಮ ಲಾಭಗಳನ್ನು ನಮೂದಿಸಿ.',
    'Your tax and TDS':
        'ನಿಮ್ಮ ತೆರಿಗೆ ಮತ್ತು TDS',
    'Work out the gain on each share sale':
        'ಪ್ರತಿ ಷೇರು ಮಾರಾಟದ ಲಾಭ ಲೆಕ್ಕ ಹಾಕಿ',
    'Work out the gain on each fund redemption':
        'ಪ್ರತಿ ಫಂಡ್ ರಿಡೆಂಪ್ಶನ್\u200cನ ಲಾಭ ಲೆಕ್ಕ ಹಾಕಿ',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'ರಿಫಂಡ್ ಅಥವಾ ಬಾಕಿ ತೆರಿಗೆ ನೋಡಲು Form 168 (ಹಳೆಯ Form 26AS) ಅಥವಾ AIS ನಿಂದ TDS ನಮೂದಿಸಿ.',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>ನಿಮ್ಮ TDS ನಿಮ್ಮ ತೆರಿಗೆಗೆ ಸರಿಯಾಗಿ ಸಮ</em>',
    'Your TDS covers your tax exactly':
        'ನಿಮ್ಮ TDS ನಿಮ್ಮ ತೆರಿಗೆಗೆ ಸರಿಯಾಗಿ ಸಮ',
    'Short-term gains, listed shares and equity funds':
        'ಅಲ್ಪಾವಧಿ ಲಾಭಗಳು, ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು ಮತ್ತು ಈಕ್ವಿಟಿ ಫಂಡ್\u200cಗಳು',
    'Short-term gains at slab rates':
        'ಸ್ಲ್ಯಾಬ್ ದರದ ಅಲ್ಪಾವಧಿ ಲಾಭಗಳು',
    'Long-term gains, listed shares and equity funds':
        'ದೀರ್ಘಾವಧಿ ಲಾಭಗಳು, ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು ಮತ್ತು ಈಕ್ವಿಟಿ ಫಂಡ್\u200cಗಳು',
    'Of which tax-free':
        'ಅದರಲ್ಲಿ ತೆರಿಗೆ-ಮುಕ್ತ',
    'Tax as a non-resident':
        'ಅನಿವಾಸಿಯಾಗಿ ತೆರಿಗೆ',
    'TDS and tax paid':
        'TDS ಮತ್ತು ಕಟ್ಟಿದ ತೆರಿಗೆ',
    'Balance to pay':
        'ಕಟ್ಟಲು ಬಾಕಿ',
    'A resident with the same income would pay':
        'ಅಷ್ಟೇ ಆದಾಯದ ನಿವಾಸಿ ಕಟ್ಟುವ ತೆರಿಗೆ',
    'TDS on these gains at the Part II rates (estimate)':
        'ಭಾಗ II ದರಗಳಲ್ಲಿ ಈ ಲಾಭಗಳ ಮೇಲೆ TDS (ಅಂದಾಜು)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'ರಿಫಂಡ್ ರಿಟರ್ನ್ ಮೂಲಕ ಮಾತ್ರ ಬರುತ್ತದೆ: ಆ ವರ್ಷದ ITR-2 ಸಲ್ಲಿಸಿ, ಎಲ್ಲ TDS Form 168 (ಹಳೆಯ Form 26AS) ನಲ್ಲಿ ಕಾಣುತ್ತಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'ಬಾಕಿ ತೆರಿಗೆಯನ್ನು ರಿಟರ್ನ್ ಸಲ್ಲಿಸುವ ಮೊದಲು ಸ್ವಯಂ-ಮೌಲ್ಯಮಾಪನ ತೆರಿಗೆಯಾಗಿ, ಅಥವಾ ವರ್ಷದಲ್ಲಿ ಮುಂಗಡ ತೆರಿಗೆಯಾಗಿ ಕಟ್ಟಿ: ತಡವಾಗಿ ಕಟ್ಟಿದ ತೆರಿಗೆಗೆ ಬಡ್ಡಿ ಬೀಳಬಹುದು.',
    'Losses set off':
        'ನಷ್ಟಗಳ ಹೊಂದಾಣಿಕೆ',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'ಅಲ್ಪಾವಧಿ ನಷ್ಟ ಯಾವುದೇ ಲಾಭದಿಂದ ಕಳೆಯುತ್ತದೆ, ದೀರ್ಘಾವಧಿ ನಷ್ಟ ದೀರ್ಘಾವಧಿ ಲಾಭಗಳಿಂದ ಮಾತ್ರ',
    'Other Indian income and short-term gains at slab rates':
        'ಇತರ ಭಾರತೀಯ ಆದಾಯ ಮತ್ತು ಸ್ಲ್ಯಾಬ್ ದರದ ಅಲ್ಪಾವಧಿ ಲಾಭಗಳು',
    'No rebate for a non-resident':
        'ಅನಿವಾಸಿಗೆ ರಿಬೇಟ್ ಇಲ್ಲ',
    'Tax-free long-term gains':
        'ತೆರಿಗೆ-ಮುಕ್ತ ದೀರ್ಘಾವಧಿ ಲಾಭಗಳು',
    'Tax at special rates':
        'ವಿಶೇಷ ದರಗಳಲ್ಲಿ ತೆರಿಗೆ',
    'On a larger income, capped on these gains':
        'ದೊಡ್ಡ ಆದಾಯದ ಮೇಲೆ, ಈ ಲಾಭಗಳ ಮೇಲೆ ಮಿತಿಯೊಂದಿಗೆ',
    'Health and education cess':
        'ಆರೋಗ್ಯ ಮತ್ತು ಶಿಕ್ಷಣ ಸೆಸ್ (cess)',
    'On the tax and surcharge':
        'ತೆರಿಗೆ ಮತ್ತು ಸರ್\u200cಚಾರ್ಜ್ ಮೇಲೆ',
    'Less TDS and tax paid':
        'ಕಳೆಯಿರಿ: TDS ಮತ್ತು ಕಟ್ಟಿದ ತೆರಿಗೆ',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'ಲಾಭಗಳನ್ನು ನೀವು ನಮೂದಿಸಿದಂತೆಯೇ ರೂಪಾಯಿಗಳಲ್ಲಿ ತೆಗೆದುಕೊಳ್ಳಲಾಗುತ್ತದೆ. ಭಾರತೀಯ ಕಂಪನಿ ಷೇರುಗಳ ಮೇಲಿನ ಅನಿವಾಸಿಯ ಲಾಭ, ಪಟ್ಟಿ ಮಾಡಿದ ಈಕ್ವಿಟಿ ಷೇರುಗಳನ್ನು ಬಿಟ್ಟು, ಮೊದಲು ಖರೀದಿಗೆ ಬಳಸಿದ ವಿದೇಶಿ ಕರೆನ್ಸಿಯಲ್ಲಿ ಲೆಕ್ಕವಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 72(6)); ಅದಕ್ಕಾಗಿ ಒಂದು ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಬರಲಿದೆ.',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 ತಿಂಗಳು ಅಥವಾ ಕಡಿಮೆ ಇಟ್ಟುಕೊಂಡವು, ಮಾರಾಟದಲ್ಲಿ STT ಕಟ್ಟಿದವು. ತೆರಿಗೆ $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ಇಟ್ಟುಕೊಂಡವು, STT ಕಟ್ಟಿದವು. $3 ಮೀರಿದ ಭಾಗಕ್ಕೆ $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'ಪಟ್ಟಿ ಮಾಡದ ಷೇರುಗಳು, ಮತ್ತು ಈಕ್ವಿಟಿ ಫಂಡ್ ಅಲ್ಲದ ಇತರ ಫಂಡ್\u200cಗಳು, $1 ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ಇಟ್ಟುಕೊಂಡವು. ತೆರಿಗೆ $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ತಿಂಗಳು ಅಥವಾ ಕಡಿಮೆ ಇಟ್ಟುಕೊಂಡ ಪಟ್ಟಿ ಮಾಡದ ಷೇರುಗಳು, ಮತ್ತು $2 ರಿಂದ ಖರೀದಿಸಿದ ಡೆಟ್ ಫಂಡ್\u200cಗಳು'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO ಬಡ್ಡಿ, $1 ಕಡಿತದ ನಂತರದ ಬಾಡಿಗೆ, ಡಿವಿಡೆಂಡ್'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ಅನಿವಾಸಿಯಾಗಿ ನಿಮ್ಮ ತೆರಿಗೆ: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ಬರಬೇಕಾದ TDS ರಿಫಂಡ್: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ಇನ್ನೂ ಕಟ್ಟಬೇಕಾದ ತೆರಿಗೆ: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'ಅನಿವಾಸಿಯಾಗಿ ತೆರಿಗೆ: $1. TDS ಮತ್ತು ಕಟ್ಟಿದ ತೆರಿಗೆ: $2.'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'ಲಾಭಗಳ ಮೇಲೆ ಮೂಲ ವಿನಾಯಿತಿ ಇಲ್ಲ: ಅಷ್ಟೇ ಆದಾಯದ ನಿವಾಸಿಗೆ ಈ ಲಾಭಗಳಿಂದ $1 ಬಳಸದ ಮೂಲ ವಿನಾಯಿತಿ ಕಳೆಯುತ್ತಿತ್ತು (ಸೆಕ್ಷನ್ 196(2), 197(2) ಮತ್ತು 198(3) “ನಿವಾಸಿ ವ್ಯಕ್ತಿ ಅಥವಾ ಹಿಂದೂ ಅವಿಭಕ್ತ ಕುಟುಂಬ”ಕ್ಕೆ ಮಾತ್ರ).'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'ರಿಬೇಟ್ ಇಲ್ಲ: ನಿವಾಸಿಗೆ ಸೆಕ್ಷನ್ 156 ಅಡಿ $1 ಕಡಿಮೆಯಾಗುತ್ತಿತ್ತು, ಇದು “ಭಾರತದಲ್ಲಿ ನಿವಾಸಿಯಾದ ವ್ಯಕ್ತಿ”ಗೆ ಮಾತ್ರ.'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'ಭಾಗ II ದರಗಳಲ್ಲಿ ಬ್ರೋಕರ್ ಅಥವಾ ಫಂಡ್ ಹೌಸ್ ಈ ಲಾಭಗಳ ಮೇಲೆ ಸಾಮಾನ್ಯವಾಗಿ ಸುಮಾರು $1 TDS ಕಡಿತ ಮಾಡುತ್ತದೆ. ನಿಜವಾಗಿ ಎಷ್ಟು ಕಡಿತವಾಯಿತು ಎಂಬುದು Form 168 (ಹಳೆಯ Form 26AS) ನಲ್ಲಿ ಕಾಣುತ್ತದೆ.'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'ಉಳಿದ ನಷ್ಟ: $1, ಗಡುವಿನೊಳಗೆ ರಿಟರ್ನ್ ಸಲ್ಲಿಸಿದರೆ ಮುಂದಕ್ಕೆ ಒಯ್ಯಬಹುದು.'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರು, ಈಕ್ವಿಟಿ ಫಂಡ್\u200cಗಳ ದೀರ್ಘಾವಧಿ ಲಾಭಗಳಲ್ಲಿ ಮೊದಲ $1 (ಸೆಕ್ಷನ್ 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'ಅಲ್ಪಾವಧಿ ಲಾಭಗಳು $1, ದೀರ್ಘಾವಧಿ $2, ಅವುಗಳ ಮೇಲೆ ಮೂಲ ವಿನಾಯಿತಿ ಕಳೆಯದೆ'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 ಕ್ಕೆ ಭಾರತೀಯ ಷೇರು, ಫಂಡ್\u200cಗಳ ಮೇಲೆ ಅನಿವಾಸಿಯಾಗಿ ನನ್ನ ತೆರಿಗೆ: $2. TDS ಮತ್ತು ಕಟ್ಟಿದ ತೆರಿಗೆ: $3.'),
]
