"""kn page kn/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ಬೋನಸ್, ರೈಟ್ಸ್ ಮತ್ತು ಡಿಮರ್ಜರ್ ವೆಚ್ಚ ಕ್ಯಾಲ್ಕುಲೇಟರ್',
    title='ಬೋನಸ್ ಷೇರು, ರೈಟ್ಸ್ ಇಶ್ಯೂ ಮತ್ತು ಡಿಮರ್ಜರ್: ವೆಚ್ಚ ಮತ್ತು ಹಿಡುವಳಿ ದಿನಾಂಕ' + " | " + C.SITE_NAME,
    desc='ಬೋನಸ್ ಇಶ್ಯೂ, ರೈಟ್ಸ್ ಇಶ್ಯೂ ಅಥವಾ ಡಿಮರ್ಜರ್ ನಂತರ ಪ್ರತಿ ಲಾಟ್\u200cನ ವೆಚ್ಚ ಮತ್ತು ಹಿಡುವಳಿ ದಿನಾಂಕ, 2025ರ ಕಾಯ್ದೆಯ ಸೆಕ್ಷನ್ 90(6), 73 ಮತ್ತು 2(101) ಪ್ರಕಾರ.',
    blurb='ಬೋನಸ್ ಷೇರು, ರೈಟ್ಸ್ ಷೇರು ಅಥವಾ ಡಿಮರ್ಜರ್\u200cನಿಂದ ಷೇರು ಸಿಕ್ಕಿತೇ? ಪ್ರತಿ ಲಾಟ್\u200cನ ವೆಚ್ಚ ಮತ್ತು ಹಿಡುವಳಿ ದಿನಾಂಕ ನೋಡಿ.',
    h1='ಬೋನಸ್, ರೈಟ್ಸ್ ಮತ್ತು ಡಿಮರ್ಜರ್ ವೆಚ್ಚ ಕ್ಯಾಲ್ಕುಲೇಟರ್',
    lede='ಬೋನಸ್ ಇಶ್ಯೂ, ರೈಟ್ಸ್ ಇಶ್ಯೂ ಅಥವಾ ಡಿಮರ್ಜರ್ ನಿಮ್ಮ ಷೇರುಗಳನ್ನು ಬೇರೆ ಬೇರೆ ಲಾಟ್\u200cಗಳಾಗಿ ವಿಭಜಿಸುತ್ತದೆ, ಪ್ರತಿಯೊಂದಕ್ಕೂ ತನ್ನದೇ ವೆಚ್ಚ ಮತ್ತು ದಿನಾಂಕ. ನಿಮ್ಮ ಬಳಿ ಇದ್ದ ಷೇರುಗಳು ಮತ್ತು ಕಂಪನಿಯ ಷರತ್ತುಗಳನ್ನು ನಮೂದಿಸಿ. ಪ್ರತಿ ಲಾಟ್\u200cನ ವೆಚ್ಚ, ಪ್ರತಿ ಷೇರಿನ ವೆಚ್ಚ, ಯಾವ ದಿನಾಂಕದಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ಯಾವಾಗ ದೀರ್ಘಾವಧಿ ಆಗುತ್ತದೆ ಎಂಬುದು ಕಾಣುತ್ತದೆ.',
    small='ಷೇರಿನ ಭಿನ್ನಾಂಶಗಳನ್ನು ಬಿಡಲಾಗುತ್ತದೆ. ತೋರಿಸಿದ ದಿನಾಂಕದಿಂದ 12 ತಿಂಗಳು (ಪಟ್ಟಿ ಮಾಡಿದ) ಅಥವಾ 24 ತಿಂಗಳು ಪೂರ್ಣಗೊಂಡ ಮರುದಿನದಿಂದ ಲಾಟ್ ದೀರ್ಘಾವಧಿ ಆಗುತ್ತದೆ; ಹಾಗಾಗಿ ಸರಿಯಾಗಿ ವಾರ್ಷಿಕ ದಿನದಂದು ಮಾರಿದರೆ ಇನ್ನೂ ಅಲ್ಪಾವಧಿ. ನಿಜವಾದ ಅಂಕಿಗಳನ್ನು ನಿಮ್ಮ ಕಾಂಟ್ರಾಕ್ಟ್ ನೋಟ್ ಮತ್ತು ಕಂಪನಿಯ ಸೂಚನೆ ನಿರ್ಧರಿಸುತ್ತವೆ. ' + SHORT,
    secs=[
        ('ಪ್ರತಿ ಕಾರ್ಪೊರೇಟ್ ಆಕ್ಷನ್\u200cನ ನಿಯಮಗಳು', [
            'ಬೋನಸ್ ಷೇರುಗಳ ವೆಚ್ಚ ಶೂನ್ಯ, ಅವನ್ನು ಹಂಚಿಕೆ (allotment) ದಿನಾಂಕದಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 90(6)(d), ಹಳೆಯ 55(2)(aa); ಸೆಕ್ಷನ್ 2(101)). ಮೂಲ ಷೇರುಗಳು ತಮ್ಮ ವೆಚ್ಚ ಮತ್ತು ದಿನಾಂಕ ಉಳಿಸಿಕೊಳ್ಳುತ್ತವೆ. ತೆಗೆದುಕೊಂಡ ರೈಟ್ಸ್ ಷೇರುಗಳ ವೆಚ್ಚ ನೀವು ಪಾವತಿಸಿದ್ದೇ (ಸೆಕ್ಷನ್ 90(6)(c)), ಅವನ್ನು ಹಂಚಿಕೆ ದಿನಾಂಕದಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ. ಮಾರಿದ ಅಥವಾ ಬಿಟ್ಟುಕೊಟ್ಟ ರೈಟ್ಸ್ ಹಕ್ಕಿನ ವೆಚ್ಚ ಶೂನ್ಯ, ಅದನ್ನು ಆಫರ್ ದಿನಾಂಕದಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 90(6)(b)).',
            'ಡಿಮರ್ಜರ್\u200cನಲ್ಲಿ ಹೊಸ ಕಂಪನಿಯ ಷೇರುಗಳ ವೆಚ್ಚ ನಿಮ್ಮ ಮೂಲ ವೆಚ್ಚದ A × B ÷ C, ಉಳಿದದ್ದು ಮೂಲ ಷೇರುಗಳಿಗೆ ಉಳಿಯುತ್ತದೆ (ಸೆಕ್ಷನ್ 73, ಕೋಷ್ಟಕ: ಕ್ರಮ ಸಂಖ್ಯೆ 14 ಮತ್ತು 15, ಹಳೆಯ 49(2C) ಮತ್ತು (2D)). B ಎಂದರೆ ಡಿಮರ್ಜರ್\u200cನಲ್ಲಿ ವರ್ಗಾಯಿಸಿದ ಆಸ್ತಿಗಳ ನಿವ್ವಳ ಪುಸ್ತಕ ಮೌಲ್ಯ, C ಎಂದರೆ ಡಿಮರ್ಜರ್\u200cಗೆ ಸ್ವಲ್ಪ ಮೊದಲು ಕಂಪನಿಯ ನೆಟ್\u200cವರ್ತ್: ಪಾವತಿಸಿದ ಷೇರು ಬಂಡವಾಳ ಮತ್ತು ಸಾಮಾನ್ಯ ಮೀಸಲು (ಸೆಕ್ಷನ್ 73(2)(c)). ಹೊಸ ಕಂಪನಿ ಭಾರತೀಯವಾಗಿದ್ದರೆ ಅದರ ಷೇರುಗಳನ್ನು ಮೂಲ ಷೇರು ಖರೀದಿಸಿದ ದಿನಾಂಕದಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ (ಸೆಕ್ಷನ್ 2(101)).',
        ]),
        ('ಅಲ್ಪಾವಧಿಯೇ, ದೀರ್ಘಾವಧಿಯೇ', [
            'ಭಾರತದ ಸ್ಟಾಕ್ ಎಕ್ಸ್\u200cಚೇಂಜ್\u200cನಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು 12 ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ಇಟ್ಟರೆ ದೀರ್ಘಾವಧಿ; ಪಟ್ಟಿ ಮಾಡದ ಅಥವಾ ವಿದೇಶಿ ಷೇರುಗಳು 24 ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ಇಟ್ಟರೆ (ಸೆಕ್ಷನ್ 2(101), ಹಳೆಯ 2(42A)). ಬೋನಸ್ ಮತ್ತು ರೈಟ್ಸ್ ಷೇರುಗಳ ಎಣಿಕೆ ಹಂಚಿಕೆ ದಿನಾಂಕದಿಂದ ಬೇರೆಯಾಗಿ ಶುರುವಾಗುತ್ತದೆ; ಮೂಲ ಷೇರುಗಳು ದೀರ್ಘಾವಧಿಯಾಗಿದ್ದರೂ ಇವು ಅಲ್ಪಾವಧಿ ಆಗಿರಬಹುದು.',
            'ಷೇರು ಸಿಗುವುದು ಮಾರಾಟವಲ್ಲ. ನಮ್ಮ ತಿಳುವಳಿಕೆಯಲ್ಲಿ ತೆರಿಗೆ ಮಾರಿದಾಗ ಮಾತ್ರ ಬರುತ್ತದೆ, ಆಗ ಈ ವೆಚ್ಚ ಮತ್ತು ದಿನಾಂಕ ಬಳಕೆಯಾಗುತ್ತವೆ.',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'ಕಾರ್ಪೊರೇಟ್ ಆಕ್ಷನ್',
    'What did the company do?':
        'ಕಂಪನಿ ಏನು ಮಾಡಿತು?',
    'Bonus issue':
        'ಬೋನಸ್ ಇಶ್ಯೂ',
    'Rights issue':
        'ರೈಟ್ಸ್ ಇಶ್ಯೂ',
    'Demerger':
        'ಡಿಮರ್ಜರ್',
    'Are the shares listed on a stock exchange in India?':
        'ಷೇರುಗಳು ಭಾರತದ ಯಾವುದಾದರೂ ಸ್ಟಾಕ್ ಎಕ್ಸ್\u200cಚೇಂಜ್\u200cನಲ್ಲಿ ಪಟ್ಟಿಯಾಗಿವೆಯೇ?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'ಪಟ್ಟಿ ಮಾಡಿದ: 12 ತಿಂಗಳ ನಂತರ ದೀರ್ಘಾವಧಿ. ಇಲ್ಲದಿದ್ದರೆ 24 ತಿಂಗಳ ನಂತರ (ಸೆಕ್ಷನ್ 2(101))',
    'Your shares before it':
        'ಅದಕ್ಕೂ ಮೊದಲು ನಿಮ್ಮ ಷೇರುಗಳು',
    'Number of shares you held':
        'ನಿಮ್ಮ ಬಳಿ ಇದ್ದ ಷೇರುಗಳ ಸಂಖ್ಯೆ',
    'Before the bonus, rights or demerger':
        'ಬೋನಸ್, ರೈಟ್ಸ್ ಅಥವಾ ಡಿಮರ್ಜರ್\u200cಗೆ ಮೊದಲು',
    'What you paid for them, in all':
        'ಅವುಗಳಿಗೆ ಒಟ್ಟು ಪಾವತಿಸಿದ್ದು',
    '₹, with the charges of buying':
        '₹, ಖರೀದಿ ವೆಚ್ಚಗಳು ಸೇರಿ',
    'Date you bought them':
        'ನೀವು ಅವನ್ನು ಖರೀದಿಸಿದ ದಿನ',
    'Shares bought on different days: one purchase at a time':
        'ಬೇರೆ ಬೇರೆ ದಿನ ಖರೀದಿಸಿದ ಷೇರುಗಳು: ಒಮ್ಮೆಗೆ ಒಂದು ಖರೀದಿ',
    'The company’s terms':
        'ಕಂಪನಿಯ ಷರತ್ತುಗಳು',
    'New shares in the ratio':
        'ಅನುಪಾತದಲ್ಲಿ ಹೊಸ ಷೇರುಗಳು',
    'The first number: 1 in a 1:2 ratio':
        'ಮೊದಲ ಸಂಖ್ಯೆ: 1:2 ಅನುಪಾತದಲ್ಲಿ 1',
    'For every this many shares held':
        'ಪ್ರತಿ ಇಷ್ಟು ಷೇರುಗಳಿಗೆ',
    'The second number: 2 in a 1:2 ratio':
        'ಎರಡನೇ ಸಂಖ್ಯೆ: 1:2 ಅನುಪಾತದಲ್ಲಿ 2',
    'Date of allotment':
        'ಹಂಚಿಕೆ (allotment) ದಿನಾಂಕ',
    'For rights you sold, the date of the offer':
        'ಮಾರಿದ ರೈಟ್ಸ್\u200cಗೆ ಆಫರ್ ದಿನಾಂಕ',
    'Did you take the rights shares?':
        'ನೀವು ರೈಟ್ಸ್ ಷೇರುಗಳನ್ನು ತೆಗೆದುಕೊಂಡಿರಾ?',
    'Yes, I paid for them':
        'ಹೌದು, ಅವುಗಳಿಗೆ ಹಣ ಪಾವತಿಸಿದೆ',
    'No, I sold or gave up the right':
        'ಇಲ್ಲ, ಹಕ್ಕನ್ನು ಮಾರಿದೆ ಅಥವಾ ಬಿಟ್ಟುಕೊಟ್ಟೆ',
    'Price paid per rights share':
        'ಪ್ರತಿ ರೈಟ್ಸ್ ಷೇರಿಗೆ ಪಾವತಿಸಿದ ಬೆಲೆ',
    '₹, as in the offer':
        '₹, ಆಫರ್\u200cನಲ್ಲಿ ಇದ್ದಂತೆ',
    'What did the company publish?':
        'ಕಂಪನಿ ಏನು ಪ್ರಕಟಿಸಿತು?',
    'Net book value and net worth':
        'ನಿವ್ವಳ ಪುಸ್ತಕ ಮೌಲ್ಯ ಮತ್ತು ನೆಟ್\u200cವರ್ತ್',
    'A cost split percentage':
        'ವೆಚ್ಚ ಹಂಚಿಕೆಯ ಶೇಕಡಾ',
    'Net book value of the assets transferred':
        'ಡಿಮರ್ಜರ್\u200cನಲ್ಲಿ ವರ್ಗಾಯಿಸಿದ ಆಸ್ತಿಗಳ ನಿವ್ವಳ ಪುಸ್ತಕ ಮೌಲ್ಯ (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'ಕಂಪನಿ ಪ್ರಕಟಿಸಿದಂತೆ, ಯಾವುದೇ ಘಟಕದಲ್ಲಿ, ಉದಾ. ₹ ಕೋಟಿ',
    'Net worth of the company before the demerger':
        'ಡಿಮರ್ಜರ್\u200cಗೆ ಮೊದಲು ಕಂಪನಿಯ ನೆಟ್\u200cವರ್ತ್',
    'Paid-up capital plus general reserves, in the same unit':
        'ಪಾವತಿಸಿದ ಬಂಡವಾಳ ಮತ್ತು ಸಾಮಾನ್ಯ ಮೀಸಲು, ಅದೇ ಘಟಕದಲ್ಲಿ',
    'Share of the cost for the new company, in %':
        'ಹೊಸ ಕಂಪನಿಯ ಪಾಲಿನ ವೆಚ್ಚ, %ನಲ್ಲಿ',
    'From the company’s note to shareholders':
        'ಷೇರುದಾರರಿಗೆ ಕಂಪನಿಯ ಟಿಪ್ಪಣಿಯಿಂದ',
    'Enter your shares and the company’s terms to see each lot.':
        'ಪ್ರತಿ ಲಾಟ್ ನೋಡಲು ನಿಮ್ಮ ಷೇರುಗಳು ಮತ್ತು ಕಂಪನಿಯ ಷರತ್ತುಗಳನ್ನು ನಮೂದಿಸಿ.',
    'Your lots':
        'ನಿಮ್ಮ ಲಾಟ್\u200cಗಳು',
    'Short-term or long-term on the sale date':
        'ಮಾರಾಟದ ದಿನ ಅಲ್ಪಾವಧಿಯೇ ದೀರ್ಘಾವಧಿಯೇ',
    'Tax on the shares you sell':
        'ಮಾರಿದ ಷೇರುಗಳ ಮೇಲಿನ ತೆರಿಗೆ',
    'Check the dates.':
        'ದಿನಾಂಕಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.',
    'Enter the number of shares you held and the date you bought them.':
        'ನಿಮ್ಮ ಬಳಿ ಇದ್ದ ಷೇರುಗಳ ಸಂಖ್ಯೆ ಮತ್ತು ಖರೀದಿಸಿದ ದಿನಾಂಕ ನಮೂದಿಸಿ.',
    'Enter what you paid for the shares.':
        'ಷೇರುಗಳಿಗೆ ನೀವು ಪಾವತಿಸಿದ್ದನ್ನು ನಮೂದಿಸಿ.',
    'Enter the ratio: new shares for every so many shares held.':
        'ಅನುಪಾತ ನಮೂದಿಸಿ: ಪ್ರತಿ ಇಷ್ಟು ಷೇರುಗಳಿಗೆ ಎಷ್ಟು ಹೊಸ ಷೇರುಗಳು.',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'ಈ ಅನುಪಾತದಲ್ಲಿ ನಿಮಗೆ ಒಂದೂ ಹೊಸ ಷೇರು ಸಿಗುವುದಿಲ್ಲ. ಅನುಪಾತ ಮತ್ತು ಷೇರುಗಳ ಸಂಖ್ಯೆ ಪರಿಶೀಲಿಸಿ.',
    'Enter the date of the offer.':
        'ಆಫರ್ ದಿನಾಂಕ ನಮೂದಿಸಿ.',
    'Enter the date of allotment.':
        'ಹಂಚಿಕೆ ದಿನಾಂಕ ನಮೂದಿಸಿ.',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'ಹಂಚಿಕೆ ದಿನಾಂಕ ಷೇರು ಖರೀದಿಸಿದ ದಿನಾಂಕಕ್ಕಿಂತ ಮೊದಲಿದೆ. ಎರಡೂ ದಿನಾಂಕಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.',
    'Enter the price you paid per rights share.':
        'ಪ್ರತಿ ರೈಟ್ಸ್ ಷೇರಿಗೆ ಪಾವತಿಸಿದ ಬೆಲೆ ನಮೂದಿಸಿ.',
    'Enter the net book value and the net worth the company published.':
        'ಕಂಪನಿ ಪ್ರಕಟಿಸಿದ ನಿವ್ವಳ ಪುಸ್ತಕ ಮೌಲ್ಯ ಮತ್ತು ನೆಟ್\u200cವರ್ತ್ ನಮೂದಿಸಿ.',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'ನಿವ್ವಳ ಪುಸ್ತಕ ಮೌಲ್ಯ ನೆಟ್\u200cವರ್ತ್\u200cಗಿಂತ ಹೆಚ್ಚಿದೆ: ಇದರಿಂದ ಹೊಸ ಷೇರುಗಳಿಗೆ ನಿಮ್ಮ ಒಟ್ಟು ವೆಚ್ಚಕ್ಕಿಂತಲೂ ಹೆಚ್ಚು ಹೋಗುತ್ತದೆ. ಕಂಪನಿಯ ಅಂಕಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.',
    'Lot':
        'ಲಾಟ್',
    'Shares':
        'ಷೇರುಗಳು',
    'Cost per share':
        'ಪ್ರತಿ ಷೇರಿನ ವೆಚ್ಚ',
    'Held from':
        'ಯಾವ ದಿನಾಂಕದಿಂದ',
    'Long-term if sold from':
        'ಈ ದಿನಾಂಕದಿಂದ ಮಾರಿದರೆ ದೀರ್ಘಾವಧಿ',
    'Original shares':
        'ಮೂಲ ಷೇರುಗಳು',
    'Original shares, after the demerger':
        'ಮೂಲ ಷೇರುಗಳು, ಡಿಮರ್ಜರ್ ನಂತರ',
    'Bonus shares':
        'ಬೋನಸ್ ಷೇರುಗಳು',
    'Rights shares':
        'ರೈಟ್ಸ್ ಷೇರುಗಳು',
    'Rights entitlement sold':
        'ಮಾರಿದ ರೈಟ್ಸ್ ಹಕ್ಕು',
    'New company’s shares':
        'ಹೊಸ ಕಂಪನಿಯ ಷೇರುಗಳು',
    'New shares':
        'ಹೊಸ ಷೇರುಗಳು',
    'Cost of the bonus shares':
        'ಬೋನಸ್ ಷೇರುಗಳ ವೆಚ್ಚ',
    'Nil (section 90(6)(d))':
        'ಶೂನ್ಯ (ಸೆಕ್ಷನ್ 90(6)(d))',
    'Cost of the rights shares':
        'ರೈಟ್ಸ್ ಷೇರುಗಳ ವೆಚ್ಚ',
    'Cost of the rights entitlement':
        'ರೈಟ್ಸ್ ಹಕ್ಕಿನ ವೆಚ್ಚ',
    'Nil (section 90(6)(b))':
        'ಶೂನ್ಯ (ಸೆಕ್ಷನ್ 90(6)(b))',
    'New company’s share of the cost':
        'ಹೊಸ ಕಂಪನಿಯ ಪಾಲಿನ ವೆಚ್ಚ',
    'Left with the original shares':
        'ಮೂಲ ಷೇರುಗಳಿಗೆ ಉಳಿದ ವೆಚ್ಚ',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'ರೈಟ್ಸ್ ಹಕ್ಕನ್ನು 12 ತಿಂಗಳ ನಿಯಮಕ್ಕೆ ಪಟ್ಟಿ ಮಾಡಿದ್ದು ಎಂದು ಪರಿಗಣಿಸುತ್ತಾರೆಯೇ ಎಂಬುದು ಇಲ್ಲಿ ತೀರ್ಮಾನವಾಗಿಲ್ಲ. ಹೆಚ್ಚಿನವು ಆಫರ್ ನಂತರ ಕೆಲವು ವಾರಗಳಲ್ಲಿ ಮಾರಾಟವಾಗುತ್ತವೆ; ಅದು ಹೇಗಿದ್ದರೂ ಅಲ್ಪಾವಧಿ.',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'ನಮ್ಮ ತಿಳುವಳಿಕೆಯಲ್ಲಿ ಹೊಸ ಕಂಪನಿ ಭಾರತೀಯ ಕಂಪನಿಯಾಗಿದ್ದರೆ ಮಾತ್ರ ಅದರ ಷೇರುಗಳು ನಿಮ್ಮ ಖರೀದಿ ದಿನಾಂಕ ಉಳಿಸಿಕೊಳ್ಳುತ್ತವೆ (ಸೆಕ್ಷನ್ 2(101)). ನೆಟ್\u200cವರ್ತ್ ಎಂದರೆ ಡಿಮರ್ಜರ್\u200cಗೆ ಸ್ವಲ್ಪ ಮೊದಲು ಕಂಪನಿಯ ಪುಸ್ತಕಗಳಲ್ಲಿನ ಪಾವತಿಸಿದ ಷೇರು ಬಂಡವಾಳ ಮತ್ತು ಸಾಮಾನ್ಯ ಮೀಸಲು (ಸೆಕ್ಷನ್ 73(2)(c)). ಕಂಪನಿ ಪ್ರಕಟಿಸಿದ ಅಂಕಿಗಳನ್ನೇ ಬಳಸಿ.',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'ಷೇರಿನ ಭಿನ್ನಾಂಶಗಳನ್ನು ಬಿಡಲಾಗಿದೆ; ಕಂಪನಿಗಳು ಸಾಮಾನ್ಯವಾಗಿ ಅವುಗಳಿಗೆ ನಗದು ನೀಡುತ್ತವೆ. ನಿಮ್ಮ ಡಿಮ್ಯಾಟ್ ಖಾತೆಯಲ್ಲಿ ಷೇರುಗಳ ಸಂಖ್ಯೆ ಪರಿಶೀಲಿಸಿ.',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 ಫೆಬ್ರವರಿ 2018ಕ್ಕೂ ಮೊದಲು ಖರೀದಿಸಿದ ಪಟ್ಟಿ ಮಾಡಿದ ಷೇರುಗಳು, ಅಥವಾ ಅದಕ್ಕೂ ಮೊದಲು ಹಂಚಿಕೆಯಾದ ಬೋನಸ್ ಷೇರುಗಳು, ಹೆಚ್ಚಿನ ವೆಚ್ಚ ತೆಗೆದುಕೊಳ್ಳಬಹುದು: 31 ಜನವರಿ 2018ರ ಬೆಲೆ (ಸೆಕ್ಷನ್ 90(7)). ಷೇರು ಬಂಡವಾಳ ಲಾಭ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಅದನ್ನು ಲೆಕ್ಕ ಹಾಕುತ್ತದೆ.',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 ಏಪ್ರಿಲ್ 2001ಕ್ಕೂ ಮೊದಲಿನಿಂದ ಇರುವ ಷೇರುಗಳಿಗೆ ವೆಚ್ಚದ ಬದಲು 1 ಏಪ್ರಿಲ್ 2001ರ ಮೌಲ್ಯ ತೆಗೆದುಕೊಳ್ಳಬಹುದು (ಸೆಕ್ಷನ್ 90(9)(a)).',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'ಮಾಹಿತಿ, ಸಲಹೆ ಅಲ್ಲ. ನಿಜವಾದ ವೆಚ್ಚ ಮತ್ತು ದಿನಾಂಕಗಳನ್ನು ಕಂಪನಿಯ ಸೂಚನೆ ಮತ್ತು ನಿಮ್ಮ ಕಾಂಟ್ರಾಕ್ಟ್ ನೋಟ್ ನಿರ್ಧರಿಸುತ್ತವೆ. ಷೇರು ಸಿಗುವುದು ಮಾರಾಟವಲ್ಲ: ವೆಚ್ಚ ಮತ್ತು ದಿನಾಂಕ ಮಾರಿದಾಗ ಬಳಕೆಯಾಗುತ್ತವೆ.',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 ಬೋನಸ್ ಷೇರುಗಳು, $4ಶೂನ್ಯ$5 ವೆಚ್ಚದಲ್ಲಿ'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 ರೈಟ್ಸ್ ಷೇರುಗಳು, ವೆಚ್ಚ $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'ಮಾರಿದ ರೈಟ್ಸ್ ಹಕ್ಕು: ವೆಚ್ಚ $1ಶೂನ್ಯ$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'ನಿಮ್ಮ ವೆಚ್ಚದಲ್ಲಿ $1$2$3 ಹೊಸ ಕಂಪನಿಯ ಷೇರುಗಳಿಗೆ ಹೋಗುತ್ತದೆ'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'ನಿಮ್ಮ ಬೋನಸ್ ಷೇರುಗಳನ್ನು $1ರಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ, ಅದು ಹಂಚಿಕೆ ದಿನಾಂಕ (ಸೆಕ್ಷನ್ 2(101)). ಮೂಲ ಷೇರುಗಳು ತಮ್ಮ ವೆಚ್ಚ ಮತ್ತು ದಿನಾಂಕ ಉಳಿಸಿಕೊಳ್ಳುತ್ತವೆ.'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'ನಿಮ್ಮ ರೈಟ್ಸ್ ಷೇರುಗಳನ್ನು $1ರಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ, ಅದು ಹಂಚಿಕೆ ದಿನಾಂಕ (ಸೆಕ್ಷನ್ 2(101)). ಮೂಲ ಷೇರುಗಳು ತಮ್ಮ ವೆಚ್ಚ ಮತ್ತು ದಿನಾಂಕ ಉಳಿಸಿಕೊಳ್ಳುತ್ತವೆ.'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'ಹಕ್ಕಿಗೆ ಸಿಕ್ಕ ಪೂರ್ತಿ ಬೆಲೆ, ಮಾರಾಟದ ವೆಚ್ಚ ಕಳೆದು, ಲಾಭ. ಇದನ್ನು $1ರಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ, ಅದು ಆಫರ್ ದಿನಾಂಕ (ಸೆಕ್ಷನ್ 2(101)).'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'ಎರಡೂ ಲಾಟ್\u200cಗಳನ್ನು $1ರಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ, ನೀವು ಮೂಲ ಷೇರು ಖರೀದಿಸಿದ ದಿನ (ಸೆಕ್ಷನ್ 2(101)). ಎರಡರ ವೆಚ್ಚ ಸೇರಿ ನೀವು ಪಾವತಿಸಿದ $2.'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, ಪೂರ್ಣ ಷೇರುಗಳು ಮಾತ್ರ'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (ಸೆಕ್ಷನ್ 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (ಸೆಕ್ಷನ್ 73, ಕೋಷ್ಟಕ: ಕ್ರಮ ಸಂಖ್ಯೆ 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (ಸೆಕ್ಷನ್ 73, ಕೋಷ್ಟಕ: ಕ್ರಮ ಸಂಖ್ಯೆ 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (ಕ್ರಮ ಸಂಖ್ಯೆ 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'ಕಂಪನಿ ನೀಡಿದ ಶೇಕಡಾ ನಮೂದಿಸಿ, $1ಕ್ಕಿಂತ ಹೆಚ್ಚು ಮತ್ತು $2ರವರೆಗೆ.'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ಷೇರುಗಳು, ವೆಚ್ಚ $2, $3ರಿಂದ'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
