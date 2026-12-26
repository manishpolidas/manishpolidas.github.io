"""Tamil page ta/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='பத்திரம், கடன்பத்திரம் வரி கால்குலேட்டர்',
    title='பத்திரம், கடன்பத்திரம் வரி கால்குலேட்டர்: பட்டியலிடப்பட்ட, பட்டியலிடப்படாத, சந்தை இணைந்த, தமிழில்' + " | " + C.SITE_NAME,
    desc='பத்திரம், கடன்பத்திரம், சந்தை இணைந்த கடன்பத்திரம் அல்லது பூஜ்ஜிய கூப்பன் பத்திரத்தை விற்றீர்களா? ஆதாயம் குறுகிய காலமா நீண்ட காலமா, வரி எவ்வளவு?',
    blurb='பட்டியலிடப்பட்ட, பட்டியலிடப்படாத, சந்தை இணைந்த அல்லது பூஜ்ஜிய கூப்பன்: குறுகிய காலமா நீண்ட காலமா, ஆதாயம், வட்டி மீது வரி, TDS.',
    h1='பத்திரம், கடன்பத்திரம் வரி கால்குலேட்டர்',
    lede='உங்களிடம் இருந்ததைத் தேர்ந்தெடுங்கள், கொடுத்தது, கிடைத்தது, தேதிகள், ஆண்டின் வட்டியை உள்ளிடுங்கள். ஆதாயம் குறுகிய காலமா நீண்ட காலமா, ஒவ்வொரு முறையிலும் அதன் மீதும் வட்டி மீதும் வரி, வட்டியில் TDS பாருங்கள்.',
    small='முதலீடாகப் பத்திரம் வைத்திருக்கும் குடியிருப்பு தனிநபருக்கு, {CD} ஜூலை {CY} முதல் வரி ஆண்டு {TY} முடிவு வரையிலான விற்பனைக்கு. வரி என்பது ஆதாயத்துடனும் இல்லாமலும், பின் வட்டியையும் சேர்த்து, அந்த ஆண்டு உங்கள் வரியில் உள்ள வேறுபாடு, தள்ளுபடி (rebate), கூடுதல் கட்டணம், செஸ் உட்பட.'.format(**_F) + " " + SHORT,
    secs=[
        ('கணக்கு எப்படி', [
            'ஆதாயம் = கிடைத்த தொகையில் கொடுத்த விலையும் விற்பனைச் செலவும் கழித்தது, குறியீட்டு சரிசெய்தல் (indexation) இல்லாமல் (பிரிவு 72). பட்டியலிடப்பட்ட பத்திரம் அல்லது கடன்பத்திரம், அல்லது பூஜ்ஜிய கூப்பன் பத்திரம், {M} மாதங்களுக்கு மேல் வைத்திருந்தால் நீண்ட காலம் (பிரிவு 2(101)), அதற்கு {R} வரி (பிரிவு 197).'.format(**_F),
            'சந்தை இணைந்த கடன்பத்திரம், {CD} ஜூலை {CY} முதல் விற்ற, மீட்ட அல்லது முதிர்ந்த பட்டியலிடப்படாத பத்திரம் அல்லது கடன்பத்திரம், எப்போதும் குறுகிய காலம் (பிரிவு 76). குறுகிய கால ஆதாயம் உங்கள் வருமானத்தில் சேர்ந்து அடுக்கு விகிதங்களில் வரி.'.format(**_F),
            'வட்டிக்கு அது கிடைத்த ஆண்டிலேயே அடுக்கு விகிதங்களில் வரி. ஆண்டில் {X} தாண்டினால் செலுத்துபவர் {T} TDS பிடிப்பார் (பிரிவு 393(1)), PAN இல்லையெனில் {N}; இது உங்கள் வரியிலேயே கணக்கிடப்படும்.'.format(**_F),
        ]),
        ('கவனிக்க வேண்டியவை', [
            'இங்கு பூஜ்ஜிய கூப்பன் பத்திரம் என்பது மத்திய அரசு அறிவித்தது (பிரிவு 2(112)). இந்தப் பக்கம் பிரிவு 76 பட்டியலிடப்படாத பூஜ்ஜிய கூப்பன் பத்திரத்துக்கும் பொருந்தும் என்று படிக்கிறது; வரி நிபுணரிடம் கேளுங்கள்.',
            'வரியில்லா பத்திரங்களின் வட்டிக்கு விலக்கு உண்டு: வட்டியைக் காலியாக விடுங்கள். இரண்டு கூப்பன் தேதிகளுக்கு இடையில் விற்ற பட்டியலிடப்பட்ட பத்திரத்தின் விலையை ஒப்பந்தக் குறிப்பில் உள்ளபடி உள்ளிடுங்கள்; விலையில் உள்ள வட்டிக்கான வரி இங்கு கணக்கிடப்படவில்லை.',
            'நஷ்டத்தை மூலதன ஆதாயங்களிலிருந்து கழிக்கலாம் (நீண்ட கால நஷ்டம் நீண்ட கால ஆதாயங்களிலிருந்து மட்டும்), {Y} வரி ஆண்டுகள் வரை முன்கொண்டு செல்லலாம். வரி ஆண்டு {TY}-க்கு முந்தைய விற்பனைக்கு இதே விதிகள் வருமான வரிச் சட்டம், 1961-இல் இருந்தன.'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'பத்திரம் அல்லது கடன்பத்திரம்',
    'What you held':
        'உங்களிடம் இருந்தது',
    'Listed bond or debenture':
        'பட்டியலிடப்பட்ட பத்திரம் அல்லது கடன்பத்திரம்',
    'Unlisted bond or debenture':
        'பட்டியலிடப்படாத பத்திரம் அல்லது கடன்பத்திரம்',
    'Market-linked debenture':
        'சந்தை இணைந்த கடன்பத்திரம் (MLD)',
    'Zero-coupon bond, listed':
        'பூஜ்ஜிய கூப்பன் பத்திரம், பட்டியலிடப்பட்டது',
    'Zero-coupon bond, not listed':
        'பூஜ்ஜிய கூப்பன் பத்திரம், பட்டியலிடப்படாதது',
    'Date you bought it':
        'வாங்கிய நாள்',
    'The day it was allotted to you, or the day you bought it':
        'உங்களுக்கு ஒதுக்கப்பட்ட நாள், அல்லது நீங்கள் வாங்கிய நாள்',
    'What you paid':
        'நீங்கள் கொடுத்தது',
    'The price, plus brokerage when you bought':
        'விலை, வாங்கும்போது தரகுக் கட்டணம் சேர்த்து',
    'Date you sold it, or it was redeemed or matured':
        'விற்ற, மீட்கப்பட்ட அல்லது முதிர்ந்த நாள்',
    'What you got':
        'உங்களுக்குக் கிடைத்தது',
    'The sale price or the redemption amount, without the interest':
        'விற்பனை விலை அல்லது மீட்புத் தொகை, வட்டி இல்லாமல்',
    'Costs of selling':
        'விற்பனைச் செலவுகள்',
    'Brokerage and charges':
        'தரகு, கட்டணங்கள்',
    'Interest you got in that tax year':
        'அந்த வரி ஆண்டில் கிடைத்த வட்டி',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'ஆண்டில் இந்தப் பத்திரம் அல்லது கடன்பத்திரத்துக்குக் கிடைத்த கூப்பன்கள்; இல்லையெனில் காலியாக விடுங்கள்',
    'Tax on your bond':
        'உங்கள் பத்திரத்தின் மீது வரி',
    'Pick what you held and enter the dates and the amounts.':
        'உங்களிடம் இருந்ததைத் தேர்ந்தெடுத்து தேதிகளையும் தொகைகளையும் உள்ளிடுங்கள்.',
    'TDS rates on interest and more':
        'வட்டி மற்றும் பிற கொடுப்பனவுகளில் TDS விகிதங்கள்',
    'Short or long-term, any asset':
        'குறுகிய காலமா நீண்ட காலமா, எந்தச் சொத்துக்கும்',
    'Enter both dates, what you paid and what you got.':
        'இரண்டு தேதிகள், நீங்கள் கொடுத்தது, கிடைத்தது ஆகியவற்றை உள்ளிடுங்கள்.',
    'The sale date is before the purchase date. Check both dates.':
        'விற்ற தேதி வாங்கிய தேதிக்கு முன் உள்ளது. இரண்டு தேதிகளையும் சரிபாருங்கள்.',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'சந்தை இணைந்த கடன்பத்திரத்தின் ஆதாயம் எப்போதும் குறுகிய காலம் (பிரிவு 76).',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'குறுகிய கால ஆதாயம் உங்கள் வருமானத்தில் சேர்ந்து உங்கள் அடுக்கு விகிதங்களில் வரி விதிக்கப்படும்.',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'பூஜ்ஜிய கூப்பன் பத்திரத்துக்கு வட்டி இல்லை: முதிர்வில் கிடைக்கும் முழு வேறுபாடும் மூலதன ஆதாயம். மத்திய அரசு அறிவித்த பத்திரம் மட்டுமே கணக்கில் வரும் (பிரிவு 2(112)).',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'இந்தப் பக்கம் பிரிவு 76 பட்டியலிடப்படாத பூஜ்ஜிய கூப்பன் பத்திரத்துக்கும் பொருந்தும் என்று படிக்கிறது. வரி நிபுணரிடம் கேளுங்கள்.',
    'No gain and no loss':
        'ஆதாயமும் இல்லை, நஷ்டமும் இல்லை',
    'Long-term loss':
        'நீண்ட கால நஷ்டம்',
    'Short-term loss':
        'குறுகிய கால நஷ்டம்',
    'Gain':
        'ஆதாயம்',
    'Loss':
        'நஷ்டம்',
    'Tax on the gain, new regime':
        'ஆதாயத்தின் மீது வரி, புதிய முறை',
    'Tax on the gain, old regime':
        'ஆதாயத்தின் மீது வரி, பழைய முறை',
    'Tax on the interest, new regime':
        'வட்டியின் மீது வரி, புதிய முறை',
    'Tax on the interest, old regime':
        'வட்டியின் மீது வரி, பழைய முறை',
    'TDS on the interest':
        'வட்டியில் TDS',
    'On the gain':
        'ஆதாயத்தின் மீது',
    'On the interest':
        'வட்டியின் மீது',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'இந்தக் கால்குலேட்டர் $1 முதலான விற்பனைக்கானது, அப்போதுதான் தற்போதைய விதிகள் தொடங்கின.'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'இந்தக் கால்குலேட்டர் வரி ஆண்டு $1 முடிவு வரையிலான விற்பனைக்கானது.'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 முதல் விற்ற அல்லது மீட்ட பட்டியலிடப்படாத பத்திரம் அல்லது கடன்பத்திரம் எப்போதும் குறுகிய காலம் (பிரிவு 76).'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 மாதங்களுக்கு மேல் வைத்திருந்தீர்கள், எனவே நீண்ட காலம் (பிரிவு 2(101)).'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 மாதங்கள் அல்லது குறைவாக வைத்திருந்தீர்கள், எனவே குறுகிய காலம் (பிரிவு 2(101)).'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'பத்திரம் அல்லது கடன்பத்திரத்தின் நீண்ட கால ஆதாயத்துக்கு குறியீட்டு சரிசெய்தல் (indexation) இல்லை; அதற்கு $1 வரி (பிரிவு 197).'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'குறுகிய கால நஷ்டத்தை எந்த மூலதன ஆதாயத்திலிருந்தும் கழிக்கலாம், நீண்ட கால நஷ்டத்தை நீண்ட கால ஆதாயங்களிலிருந்து மட்டும். மீதி $1 வரி ஆண்டுகள் வரை முன்கொண்டு செல்லப்படும் (பிரிவுகள் 108, 111).'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'ஒரே செலுத்துபவரிடமிருந்து ஆண்டில் வட்டி $2 தாண்டினால் $1 TDS பிடிக்கப்படும் (பிரிவு 393(1)), PAN இல்லாமல் $3. இது உங்கள் வரியின் பகுதியே, கூடுதல் அல்ல: ரிட்டர்னில் கோருங்கள்.'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'நீண்ட கால ஆதாயம்: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'நீண்ட கால நஷ்டம்: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'குறுகிய கால ஆதாயம்: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'குறுகிய கால நஷ்டம்: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1-க்கு முந்தைய வரி ஆண்டுகளுக்கு இதே விதிகள் வருமான வரிச் சட்டம், $2-இல் இருந்தன.'),
]
