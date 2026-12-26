"""kn page kn/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ಆಸ್ತಿ ಖರೀದಿದಾರರ ತೆರಿಗೆ ಪರಿಶೀಲನಾ ಪಟ್ಟಿ',
    title='ಮನೆ ಖರೀದಿಸುವಾಗ ತೆರಿಗೆ ಪರಿಶೀಲನಾ ಪಟ್ಟಿ: TDS, ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ, ನಗದು' + " | " + C.SITE_NAME,
    desc='ಮನೆ, ಫ್ಲ್ಯಾಟ್ ಅಥವಾ ನಿವೇಶನ ಖರೀದಿಸುತ್ತಿದ್ದೀರಾ? ಕಡಿತ ಮಾಡಬೇಕಾದ TDS, ಜಮೆ ದಿನಾಂಕ, ಮೌಲ್ಯದ ವ್ಯತ್ಯಾಸ, ನಗದು ಮಿತಿ, NRI ಮಾರಾಟಗಾರರ ನಿಯಮ.',
    blurb='ಮನೆ ಅಥವಾ ನಿವೇಶನ ಖರೀದಿ: ಕಡಿತ ಮಾಡಬೇಕಾದ TDS, ಜಮೆ ದಿನಾಂಕ, ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯದ ವ್ಯತ್ಯಾಸ, ನಗದು ಮಿತಿ, NRI ಮಾರಾಟಗಾರರ ನಿಯಮ.',
    h1='ಆಸ್ತಿ ಖರೀದಿದಾರರ ತೆರಿಗೆ ಪರಿಶೀಲನಾ ಪಟ್ಟಿ',
    lede='ಮನೆ, ಫ್ಲ್ಯಾಟ್ ಅಥವಾ ನಿವೇಶನ ಖರೀದಿಸುತ್ತಿದ್ದೀರಾ? ಬೆಲೆ, ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ ಮತ್ತು ಪಾವತಿ ದಿನಾಂಕ ನಮೂದಿಸಿ. ಎಷ್ಟು TDS ಕಡಿತ ಮಾಡಬೇಕು, ಯಾವಾಗಿನೊಳಗೆ ಜಮೆ ಮಾಡಬೇಕು, ಮೌಲ್ಯದ ವ್ಯತ್ಯಾಸ ನಿಮ್ಮ ಆದಾಯವೇ, ನಗದು ಸಲ್ಲುತ್ತದೆಯೇ, ಮಾರಾಟಗಾರ ಅನಿವಾಸಿಯಾಗಿದ್ದರೆ ಏನು ಬದಲಾಗುತ್ತದೆ ಎಂಬುದು ಕಾಣುತ್ತದೆ.',
    small='1 ಏಪ್ರಿಲ್ 2026 ರಿಂದ ಇನ್ನೊಬ್ಬ ವ್ಯಕ್ತಿಯಿಂದ ಜಮೀನು ಅಥವಾ ಕಟ್ಟಡ (ಕೃಷಿ ಭೂಮಿ ಅಲ್ಲ) ಖರೀದಿಸುವ ವ್ಯಕ್ತಿಗೆ. TDS, ವ್ಯತ್ಯಾಸ ಮತ್ತು ನಗದು ನಿಯಮವನ್ನು ಈ ಸೈಟ್\u200cನ ಆಸ್ತಿ TDS, NRI ಆಸ್ತಿ TDS, ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ ವ್ಯತ್ಯಾಸ ಮತ್ತು ನಗದು ನಿಯಮ ಕ್ಯಾಲ್ಕುಲೇಟರ್\u200cಗಳಿಂದ ಲೆಕ್ಕ ಹಾಕಲಾಗುತ್ತದೆ.' + ' ' + SHORT,
    secs=[
        ('ಪಟ್ಟಿ ಹೇಗೆ ತಯಾರಾಗುತ್ತದೆ', [
            'ಮೊದಲು ಮಾರಾಟಗಾರರ PAN ಪಡೆಯಿರಿ. PAN ಇಲ್ಲದಿದ್ದರೆ TDS ಕನಿಷ್ಠ 20% (ಸೆಕ್ಷನ್ 397(2)). ನಿವಾಸಿ ಮಾರಾಟಗಾರ: ಬೆಲೆ ಅಥವಾ ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯದಲ್ಲಿ ಯಾವುದು ಹೆಚ್ಚೋ ಅದರ 1%, ಇವುಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ₹50 ಲಕ್ಷ ಅಥವಾ ಹೆಚ್ಚು ಇದ್ದರೆ (ಸೆಕ್ಷನ್ 393(1), ಕೋಷ್ಟಕ ಕ್ರಮ 3(i), ಹಳೆಯ 194-IA; Note 3, ಹಣಕಾಸು ಕಾಯ್ದೆ, 2026 ಪ್ರಕಾರ ಬದಲಾದದ್ದು).',
            'ಕಡಿತ ಮಾಡಿದ ತಿಂಗಳು ಮುಗಿದ ಮೂವತ್ತು ದಿನಗಳೊಳಗೆ ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್\u200cನಲ್ಲಿ Form 141 ಮೂಲಕ TDS ಜಮೆ ಮಾಡಿ (ನಿಯಮ 218(3)), ನಂತರ ಹದಿನೈದು ದಿನಗಳೊಳಗೆ ಮಾರಾಟಗಾರರಿಗೆ Form 132 ಕೊಡಿ. TAN ಬೇಕಿಲ್ಲ. ಅನಿವಾಸಿ ಮಾರಾಟಗಾರ: ಪೂರ್ಣ ಬೆಲೆಯ ಮೇಲೆ ಬಂಡವಾಳ ಲಾಭದ ದರ, ಸರ್\u200cಚಾರ್ಜ್ ಮತ್ತು ಸೆಸ್ ಸಹಿತ, ₹50 ಲಕ್ಷದ ಮಿತಿ ಇಲ್ಲ (ಸೆಕ್ಷನ್ 393(2), ಹಳೆಯ 195).',
        ]),
        ('ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯದ ವ್ಯತ್ಯಾಸ ಮತ್ತು ನಗದು', [
            'ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯವು ಬೆಲೆಗಿಂತ, ₹50,000 ಮತ್ತು ಬೆಲೆಯ 10% ಇವುಗಳಲ್ಲಿ ಹೆಚ್ಚಿನದಕ್ಕಿಂತಲೂ ಹೆಚ್ಚು ಇದ್ದರೆ, ಇಡೀ ವ್ಯತ್ಯಾಸ ನಿಮ್ಮ ಇತರ ಮೂಲಗಳಿಂದ ಆದಾಯ (ಸೆಕ್ಷನ್ 92(2)(m), ಹಳೆಯ 56(2)(x)). ಸಂಬಂಧಿಕರಿಂದ ಖರೀದಿಗೆ ಈ ನಿಯಮ ಅನ್ವಯಿಸದು.',
            'ಮಾರಾಟಗಾರರು ಆಸ್ತಿಗಾಗಿ ₹20,000 ಅಥವಾ ಹೆಚ್ಚು ನಗದು ತೆಗೆದುಕೊಳ್ಳುವಂತಿಲ್ಲ, ಮುಂಗಡವೂ ಸೇರಿ (ಸೆಕ್ಷನ್ 185; ಸೆಕ್ಷನ್ 189(c) ನಲ್ಲಿ “specified sum”); ಇಲ್ಲದಿದ್ದರೆ ಅಷ್ಟೇ ದಂಡ ಬೀಳಬಹುದು (ಸೆಕ್ಷನ್ 450). ಅಕೌಂಟ್ ಪೇಯೀ ಚೆಕ್, ಡ್ರಾಫ್ಟ್ ಅಥವಾ ಬ್ಯಾಂಕ್ ವರ್ಗಾವಣೆಯಿಂದ ಪಾವತಿಸಿ.',
        ]),
        ('ಉದಾಹರಣೆ', [
            'ಆಶಾ ಒಬ್ಬ ನಿವಾಸಿಯಿಂದ ₹80,00,000 ಕ್ಕೆ ಫ್ಲ್ಯಾಟ್ ಖರೀದಿಸಿ 20 ಆಗಸ್ಟ್ 2026 ರಂದು ನೋಂದಣಿ ಮಾಡಿಸುತ್ತಾರೆ. ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ ₹92,00,000. TDS ಹೆಚ್ಚಿನ ಮೊತ್ತದ 1%: ₹92,000; ಮಾರಾಟಗಾರರಿಗೆ ₹79,08,000. Form 141 ಮೂಲಕ 30 ಸೆಪ್ಟೆಂಬರ್ 2026 ರೊಳಗೆ ಜಮೆ, Form 132 15 ಅಕ್ಟೋಬರ್ 2026 ರೊಳಗೆ. ವ್ಯತ್ಯಾಸ ₹12,00,000, ₹8,00,000 ಕ್ಕಿಂತ ಹೆಚ್ಚು: ಇದು 2026-27 ರಲ್ಲಿ ಅವರ ಆದಾಯ.',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'ವ್ಯವಹಾರ',
    'The seller is':
        'ಮಾರಾಟಗಾರರು',
    'Resident in India':
        'ಭಾರತದ ನಿವಾಸಿ',
    'Non-resident (NRI)':
        'ಅನಿವಾಸಿ (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'ತೆರಿಗೆಯ ದೃಷ್ಟಿಯಿಂದ, ಪೌರತ್ವವಲ್ಲ. ಮಾರಾಟಗಾರ ಅನಿವಾಸಿಯಾದರೆ TDS ಬೇರೆ',
    'Price you pay':
        'ನೀವು ಕೊಡುವ ಬೆಲೆ',
    'All of it: the token, the advances and the rest':
        'ಪೂರ್ತಿ: ಟೋಕನ್, ಮುಂಗಡಗಳು ಮತ್ತು ಉಳಿದದ್ದು',
    'Stamp duty value':
        'ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'ನೋಂದಣಾಧಿಕಾರಿ ತೆಗೆದುಕೊಳ್ಳುವ ಮಾರ್ಗಸೂಚಿ ಮೌಲ್ಯ. ಬೆಲೆಗೆ ಸಮವಾದರೆ ಖಾಲಿ ಬಿಡಿ',
    'Date you pay':
        'ಪಾವತಿ ದಿನಾಂಕ',
    'The registration date, or the day you pay most of the price':
        'ನೋಂದಣಿ ದಿನಾಂಕ, ಅಥವಾ ಬೆಲೆಯ ಹೆಚ್ಚಿನ ಭಾಗ ಪಾವತಿಸುವ ದಿನ',
    'The seller has not given me a PAN':
        'ಮಾರಾಟಗಾರರು ನನಗೆ PAN ಕೊಟ್ಟಿಲ್ಲ',
    'Paid in cash':
        'ನಗದಾಗಿ ಕೊಟ್ಟದ್ದು',
    'Any part of the price, the token or an advance, in cash':
        'ಬೆಲೆ, ಟೋಕನ್ ಅಥವಾ ಮುಂಗಡದ ಯಾವುದೇ ಭಾಗ, ನಗದಾಗಿ',
    'Agreement signed before registration':
        'ನೋಂದಣಿಗೆ ಮುನ್ನ ಆದ ಒಪ್ಪಂದ',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'ಬೆಲೆ ನಿಗದಿ ಮಾಡಿದ ಒಪ್ಪಂದ ನೋಂದಣಿಗಿಂತ ಹಿಂದಿನ ದಿನಾಂಕದಂದು ಸಹಿಯಾಗಿತ್ತು',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'ಬೆಲೆಯ ಒಂದು ಭಾಗವನ್ನು ಒಪ್ಪಂದದ ದಿನಾಂಕದಂದು ಅಥವಾ ಮುನ್ನ ಅಕೌಂಟ್ ಪೇಯೀ ಚೆಕ್, ಡ್ರಾಫ್ಟ್ ಅಥವಾ ಬ್ಯಾಂಕ್ ವರ್ಗಾವಣೆಯಿಂದ ಪಾವತಿಸಲಾಗಿತ್ತು',
    'Stamp duty value on the agreement date':
        'ಒಪ್ಪಂದದ ದಿನಾಂಕದ ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ',
    'Used instead of the value above when both boxes are ticked':
        'ಎರಡೂ ಚೌಕಗಳಿಗೆ ಟಿಕ್ ಇದ್ದರೆ ಮೇಲಿನ ಮೌಲ್ಯದ ಬದಲು ಇದನ್ನು ತೆಗೆದುಕೊಳ್ಳಲಾಗುತ್ತದೆ',
    'You and the seller':
        'ನೀವು ಮತ್ತು ಮಾರಾಟಗಾರರು',
    'I am buying from a relative':
        'ನಾನು ಸಂಬಂಧಿಕರಿಂದ ಖರೀದಿಸುತ್ತಿದ್ದೇನೆ',
    'Your other taxable income this year':
        'ಈ ವರ್ಷ ನಿಮ್ಮ ಇತರ ತೆರಿಗೆಗೆ ಒಳಪಡುವ ಆದಾಯ',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'ಕಡಿತಗಳ ನಂತರ. ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯದ ವ್ಯತ್ಯಾಸದ ಮೇಲಿನ ತೆರಿಗೆಯ ಅಂದಾಜಿಗೆ ಮಾತ್ರ',
    'A non-resident seller has owned it':
        'ಅನಿವಾಸಿ ಮಾರಾಟಗಾರರ ಬಳಿ ಇದು ಎಷ್ಟು ಕಾಲದಿಂದ ಇದೆ',
    'More than 24 months':
        '24 ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು',
    '24 months or less':
        '24 ತಿಂಗಳು ಅಥವಾ ಕಡಿಮೆ',
    'Your purchase':
        'ನಿಮ್ಮ ಖರೀದಿ',
    'Enter the price you pay to see your checklist.':
        'ನಿಮ್ಮ ಪಟ್ಟಿ ನೋಡಲು ನೀವು ಕೊಡುವ ಬೆಲೆಯನ್ನು ನಮೂದಿಸಿ.',
    'TDS on each payment, with joint buyers or sellers':
        'ಪ್ರತಿ ಪಾವತಿಯ ಮೇಲೆ TDS, ಜಂಟಿ ಖರೀದಿದಾರರು ಅಥವಾ ಮಾರಾಟಗಾರರೊಂದಿಗೆ',
    'Check the date you pay.':
        'ಪಾವತಿ ದಿನಾಂಕ ಪರಿಶೀಲಿಸಿ.',
    'Seller':
        'ಮಾರಾಟಗಾರರು',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'ಮಾರಾಟಗಾರರು PAN ಕೊಟ್ಟಿಲ್ಲ: ನಿಯಮ 217 ರ ವಿವರಗಳನ್ನು ಕೊಡದಿದ್ದರೆ ಹೆಚ್ಚಿನ ದರ ಅನ್ವಯಿಸಬಹುದು. ಅವನ್ನು ಲಿಖಿತವಾಗಿ ಕೇಳಿ.',
    'Check the seller’s PAN before the first payment.':
        'ಮೊದಲ ಪಾವತಿಗೆ ಮುನ್ನ ಮಾರಾಟಗಾರರ PAN ಪರಿಶೀಲಿಸಿ.',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯದ ಮೇಲೆ, ಏಕೆಂದರೆ ಅದು ಬೆಲೆಗಿಂತ ಹೆಚ್ಚು.',
    'TDS rate':
        'TDS ದರ',
    'TDS to deduct':
        'ಕಡಿತ ಮಾಡಬೇಕಾದ TDS',
    'You pay the seller':
        'ನೀವು ಮಾರಾಟಗಾರರಿಗೆ ಕೊಡುವುದು',
    'Deposit the TDS by':
        'TDS ಜಮೆಯ ಕೊನೆಯ ದಿನಾಂಕ',
    'Give the seller Form 132 by':
        'ಮಾರಾಟಗಾರರಿಗೆ Form 132 ಕೊಡುವ ಕೊನೆಯ ದಿನಾಂಕ',
    'File Form 144 by':
        'Form 144 ಸಲ್ಲಿಕೆಯ ಕೊನೆಯ ದಿನಾಂಕ',
    'Give the seller Form 131 by':
        'ಮಾರಾಟಗಾರರಿಗೆ Form 131 ಕೊಡುವ ಕೊನೆಯ ದಿನಾಂಕ',
    'Enter the date you pay to see the deposit dates.':
        'ಜಮೆ ದಿನಾಂಕಗಳನ್ನು ನೋಡಲು ಪಾವತಿ ದಿನಾಂಕ ನಮೂದಿಸಿ.',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'ಸಂಬಂಧಿಕರಿಂದ ಖರೀದಿ: ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯದ ವ್ಯತ್ಯಾಸ ನಿಮ್ಮ ಆದಾಯವಲ್ಲ (ಸೆಕ್ಷನ್ 92(3)).',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'ನೋಂದಣಾಧಿಕಾರಿಯಿಂದ ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ ತಿಳಿಯಿರಿ: ಅದು ಬೆಲೆಗಿಂತ ಮಿತಿಗಿಂತ ಹೆಚ್ಚು ಇದ್ದರೆ, ವ್ಯತ್ಯಾಸ ನಿಮ್ಮ ಆದಾಯ.',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'ಒಪ್ಪಂದದ ದಿನಾಂಕದ ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ ತೆಗೆದುಕೊಳ್ಳಲಾಗಿದೆ: ಒಪ್ಪಂದ ಮೊದಲೇ ಆಗಿತ್ತು ಮತ್ತು ಒಂದು ಭಾಗ ಬ್ಯಾಂಕ್ ಮೂಲಕ ಪಾವತಿಯಾಗಿತ್ತು.',
    'The stamp duty value is not above the price: no income to declare.':
        'ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ ಬೆಲೆಗಿಂತ ಹೆಚ್ಚಿಲ್ಲ: ತೋರಿಸಬೇಕಾದ ಆದಾಯ ಇಲ್ಲ.',
    'Stamp duty value above the price':
        'ಬೆಲೆಗಿಂತ ಹೆಚ್ಚಿರುವ ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ',
    'Limit for the gap':
        'ವ್ಯತ್ಯಾಸದ ಮಿತಿ',
    'Income to declare':
        'ತೋರಿಸಬೇಕಾದ ಆದಾಯ',
    'Estimated extra tax, with cess':
        'ಅಂದಾಜು ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ, ಸೆಸ್ ಸಹಿತ',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'ಹೆಚ್ಚುವರಿ ತೆರಿಗೆ ನೀವು ನಮೂದಿಸಿದ ಇತರ ಆದಾಯದಿಂದ ಸ್ಲ್ಯಾಬ್ ದರಗಳಲ್ಲಿ ಮಾಡಿದ ಅಂದಾಜು.',
    'Cash limit (section 185)':
        'ನಗದು ಮಿತಿ (ಸೆಕ್ಷನ್ 185)',
    'The cash is more than the price: check the figures.':
        'ನಗದು ಬೆಲೆಗಿಂತ ಹೆಚ್ಚಿದೆ: ಅಂಕಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'ಪ್ರತಿ ಪಾವತಿಯಿಂದ TDS ಕಡಿತವಾಗುತ್ತದೆ. ಮೇಲಿನ ದಿನಾಂಕಗಳು ನೀವು ನಮೂದಿಸಿದ ದಿನಾಂಕದ ಪಾವತಿಗೆ; ಬೇರೆ ತಿಂಗಳಲ್ಲಿ ಕೊಟ್ಟ ಟೋಕನ್ ಅಥವಾ ಕಂತಿಗೆ ತನ್ನದೇ ದಿನಾಂಕಗಳಿವೆ.',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'ಮಾರಾಟಗಾರರು ಮಾರಾಟಕ್ಕೆ ಮುನ್ನ ಕಡಿಮೆ ಕಡಿತದ ಪ್ರಮಾಣಪತ್ರ (Form 128) ಪಡೆದರೆ ಈ TDS ಕಡಿಮೆಯಾಗಬಹುದು.',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'ಅಂಕಿಗಳನ್ನು ಈ ಸೈಟ್\u200cನ TDS, ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ ಮತ್ತು ನಗದು ನಿಯಮ ಕ್ಯಾಲ್ಕುಲೇಟರ್\u200cಗಳಿಂದ ಲೆಕ್ಕ ಹಾಕಲಾಗಿದೆ. ಇದು ಮಾಹಿತಿ, ಸಲಹೆ ಅಲ್ಲ.',
    'Your checklist':
        'ನಿಮ್ಮ ಪಟ್ಟಿ',
    'Download calendar file (.ics)':
        'ಕ್ಯಾಲೆಂಡರ್ ಫೈಲ್ (.ics) ಡೌನ್\u200cಲೋಡ್ ಮಾಡಿ',
    'No TDS to deduct':
        'ಕಡಿತ ಮಾಡಬೇಕಾದ TDS ಇಲ್ಲ',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'ಕಡಿತ ಮಾಡಬೇಕಾದ TDS: $1$2$3, $4 ರೊಳಗೆ ಜಮೆ ಮಾಡಿ'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ಕಡಿತ ಮಾಡಬೇಕಾದ TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'ನೀವು ಮಾರಾಟಗಾರರಿಗೆ $1 ಕೊಡುತ್ತೀರಿ.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'ನೀವು ಮಾರಾಟಗಾರರಿಗೆ $1 ಕೊಡುತ್ತೀರಿ. ಇನ್ನೊಂದು ವಿಷಯದಲ್ಲಿ ಕ್ರಮ ಬೇಕು: ಪಟ್ಟಿ ನೋಡಿ.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'ನೀವು ಮಾರಾಟಗಾರರಿಗೆ $1 ಕೊಡುತ್ತೀರಿ. ಇನ್ನೆರಡು ವಿಷಯಗಳಲ್ಲಿ ಕ್ರಮ ಬೇಕು: ಪಟ್ಟಿ ನೋಡಿ.'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ಈ ಪಟ್ಟಿ ಆದಾಯ ತೆರಿಗೆ ಕಾಯ್ದೆ, 2025 ರ ಪ್ರಕಾರ $1 ರಿಂದ ಆಗುವ ಪಾವತಿಗಳಿಗೆ.'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'ಮಾರಾಟಗಾರರು PAN ಕೊಟ್ಟಿಲ್ಲ, ಆದ್ದರಿಂದ TDS $1 (ಸೆಕ್ಷನ್ 397(2)). ಪಾವತಿಸುವ ಮುನ್ನ PAN ಕೇಳಿ.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'ನೀವು ಕೊಡುವುದರಿಂದ $1 TDS ಕಡಿತ ಮಾಡಿ, ಟೋಕನ್ ಮತ್ತು ಮುಂಗಡಗಳೂ ಸೇರಿ.'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'TDS ಇಲ್ಲ: ಬೆಲೆ ಮತ್ತು ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ ಎರಡೂ $1 ಕ್ಕಿಂತ ಕಡಿಮೆ.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS ಕಡಿತ ಮಾಡಿ (ಪೂರ್ಣ ಬೆಲೆಯ $2): ಮಾರಾಟಗಾರರು ಅನಿವಾಸಿ, ಆದ್ದರಿಂದ $3 ಅಲ್ಲ, ಬಂಡವಾಳ ಲಾಭದ ದರ ಅನ್ವಯಿಸುತ್ತದೆ.'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್\u200cನಲ್ಲಿ Form 141 (Schedule E) ಮೂಲಕ $1 ರೊಳಗೆ TDS ಜಮೆ ಮಾಡಿ.'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ಇ-ಫೈಲಿಂಗ್ ಪೋರ್ಟಲ್\u200cನಲ್ಲಿ Form 141 ಮೂಲಕ $1 ರೊಳಗೆ TDS ಜಮೆ ಮಾಡಿ. TAN ಬೇಕಿಲ್ಲ.'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ರೊಳಗೆ ಮಾರಾಟಗಾರರಿಗೆ Form 132 ಕೊಡಿ.'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN ಪಡೆದು, $1 ರೊಳಗೆ TDS ಜಮೆ ಮಾಡಿ, $2 ರೊಳಗೆ Form 144 ಸಲ್ಲಿಸಿ.'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ರೊಳಗೆ ಮಾರಾಟಗಾರರಿಗೆ Form 131 ಕೊಡಿ.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ ಬೆಲೆಗಿಂತ $1 ಹೆಚ್ಚು, $2 ಮಿತಿಗಿಂತ ಹೆಚ್ಚು: $4 ರ ರಿಟರ್ನ್\u200cನಲ್ಲಿ $3 ಅನ್ನು ಇತರ ಮೂಲಗಳಿಂದ ಆದಾಯವಾಗಿ ತೋರಿಸಿ (ಸೆಕ್ಷನ್ 92(2)(m)).'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'ಮಾರುವಾಗ ನಿಮ್ಮ ವೆಚ್ಚ ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ, $1.'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'ರಿಟರ್ನ್ ಕೊನೆಯ ದಿನಾಂಕ $1: ವ್ಯತ್ಯಾಸವನ್ನು ಇತರ ಮೂಲಗಳಿಂದ ಆದಾಯವಾಗಿ ತೋರಿಸಿ.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'ಸ್ಟ್ಯಾಂಪ್ ಡ್ಯೂಟಿ ಮೌಲ್ಯ ಬೆಲೆಗಿಂತ $1 ಹೆಚ್ಚು, $2 ಮಿತಿಯೊಳಗೆ: ತೋರಿಸಬೇಕಾದ ಆದಾಯ ಇಲ್ಲ.'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 ನಗದು, $2 ಕ್ಕಿಂತ ಕಡಿಮೆ (ಸೆಕ್ಷನ್ 185). ಉಳಿದದ್ದನ್ನು ಅಕೌಂಟ್ ಪೇಯೀ ಚೆಕ್, ಡ್ರಾಫ್ಟ್ ಅಥವಾ ಬ್ಯಾಂಕ್ ವರ್ಗಾವಣೆಯಿಂದ ಕೊಡಿ.'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 ನಗದಿಗೆ ಅನುಮತಿ ಇಲ್ಲ: ಮಾರಾಟಗಾರರು ಆಸ್ತಿಗಾಗಿ $2 ಅಥವಾ ಹೆಚ್ಚು ನಗದು ತೆಗೆದುಕೊಳ್ಳುವಂತಿಲ್ಲ, ಮುಂಗಡವೂ ಸೇರಿ (ಸೆಕ್ಷನ್ 185). ಅಕೌಂಟ್ ಪೇಯೀ ಚೆಕ್, ಡ್ರಾಫ್ಟ್ ಅಥವಾ ಬ್ಯಾಂಕ್ ವರ್ಗಾವಣೆಯಿಂದ ಕೊಡಿ.'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'ಅಕೌಂಟ್ ಪೇಯೀ ಚೆಕ್, ಡ್ರಾಫ್ಟ್ ಅಥವಾ ಬ್ಯಾಂಕ್ ವರ್ಗಾವಣೆಯಿಂದ ಕೊಡಿ: ಮಾರಾಟಗಾರರು ಆಸ್ತಿಗಾಗಿ $1 ಅಥವಾ ಹೆಚ್ಚು ನಗದು ತೆಗೆದುಕೊಳ್ಳುವಂತಿಲ್ಲ (ಸೆಕ್ಷನ್ 185).'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
