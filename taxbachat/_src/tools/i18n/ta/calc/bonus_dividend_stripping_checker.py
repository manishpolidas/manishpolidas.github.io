"""Tamil page ta/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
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
    name='போனஸ், ஈவுத்தொகை ஸ்ட்ரிப்பிங் சரிபார்ப்பு',
    title='போனஸ், ஈவுத்தொகை ஸ்ட்ரிப்பிங்: உங்கள் இழப்பு கணக்கில் வராதா? (பிரிவு 175), தமிழில்' + " | " + C.SITE_NAME,
    desc='பதிவுத் தேதிக்குச் சற்று முன் பங்குகள் அல்லது யூனிட்டுகள் வாங்கி இழப்பில் விற்றீர்களா? பிரிவு 175 இழப்பை விடுகிறதா, போனஸ் யூனிட் செலவு என்ன என்று பாருங்கள்.',
    blurb='பதிவுத் தேதிக்கு முன் வாங்கி இழப்பில் விற்றீர்களா? இழப்பு கணக்கில் வருமா, போனஸ் யூனிட்டின் செலவு என்ன என்று பாருங்கள்.',
    h1='போனஸ், ஈவுத்தொகை ஸ்ட்ரிப்பிங் சரிபார்ப்பு',
    lede='ஆண்டு முடியும் முன் இழப்புகளைப் பதிவு செய்கிறீர்களா? பதிவுத் தேதிக்குச் சற்று முன் வாங்கி, அதன் பின் விரைவில் விற்ற பங்குகள் அல்லது யூனிட்டுகளின் இழப்பு கணக்கில் வராமல் போகலாம். தேதிகளையும் தொகைகளையும் உள்ளிட்டு, பிரிவு 175 பொருந்துமா, இழப்பில் எவ்வளவு விடப்படுகிறது, எவ்வளவு கணக்கில் வருகிறது, போனஸ் பங்குகள் அல்லது யூனிட்டுகளுக்கு என்ன செலவு வருகிறது என்று பாருங்கள்.',
    small='வருமான வரிச் சட்டம், 2025 பிரிவு 175(8) முதல் (10) வரை, வரி ஆண்டு 2026-27 அல்லது அதற்குப் பிந்தைய விற்பனைக்கு. ஈவுத்தொகை அல்லது வருமானம் உங்களுக்கு வரி விலக்கு பெற்றதா என்பது உங்கள் பதில்; இந்தப் பக்கம் அதைச் சரிபார்ப்பதில்லை.' + " " + SHORT,
    secs=[
        ('கணக்கு எப்படி', [
            'வாங்கும் காலம்: பதிவுத் தேதிக்கு {P} மாதங்கள் முன்பிலிருந்து பதிவுத் தேதி வரை. விற்கும் காலம்: பதிவுத் தேதியிலிருந்து, ஈவுத்தொகை அல்லது வருமானத்தில் பங்குகள், பிற பத்திரங்களுக்கு {S} மாதங்கள், யூனிட்டுகளுக்கு {U} மாதங்கள், போனஸில் {B} மாதங்கள் வரை. எந்தக் காலத்துக்கும் வெளியே இருந்தால் விதி பொருந்தாது, உங்கள் இழப்பு கணக்கில் வரும்.'.format(**_F),
            'ஈவுத்தொகை அல்லது வருமானம்: வருமான வரிச் சட்டம், 2025 பிரிவு 175(8), அந்த ஈவுத்தொகை அல்லது வருமானம் உங்களுக்கு வரி இல்லாததாக இருந்தால் மட்டுமே, அந்தத் தொகை வரை மட்டுமே இழப்பை விடுகிறது. மீதி இழப்பு கணக்கில் வரும்.',
            'போனஸ்: விற்ற நாளில் உங்களிடம் சில போனஸ் பங்குகள் அல்லது யூனிட்டுகள் இருந்தால், பிரிவு 175(9) முழு இழப்பையும் விடுகிறது. பிரிவு 175(10) இந்த இழப்பை அந்த போனஸ் பங்குகள் அல்லது யூனிட்டுகளின் செலவாக்குகிறது; அவற்றை விற்கும்போது அது திரும்ப வரும்.',
        ]),
        ('கவனிக்க வேண்டியவை', [
            'பதிவுத் தேதியில் அல்லது ஒரு காலத்தின் கடைசி நாளில் வாங்குவது அல்லது விற்பது இங்கே காலத்துக்குள் கணக்கிடப்படுகிறது; நாட்களை எப்படி எண்ணுவது என்று சட்டம் சொல்லவில்லை, எனவே ஒரு நாள் இடைவெளி சந்தேகத்தை நீக்கும். செலவு எல்லா போனஸ் பங்குகள் அல்லது யூனிட்டுகளுக்கும் சமமாகப் பிரிக்கப்படுகிறது.',
            'ஈவுத்தொகைக்கும் மியூச்சுவல் ஃபண்ட் வருமானத்துக்கும் பொதுவாக உங்கள் கையில் வரி உண்டு; அப்போது பிரிவு 175(8) பொருந்தாது. 1 ஏப்ரல் 2026க்கு முந்தைய விற்பனைக்கு வருமான வரிச் சட்டம், 1961 பிரிவு 94(7), (8)-இல் இதே போன்ற விதிகள் இருந்தன.',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'நீங்கள் வாங்கியதும் விற்றதும்',
    'What came on the record date?':
        'பதிவுத் தேதியில் என்ன வந்தது?',
    'A dividend or income':
        'ஈவுத்தொகை அல்லது வருமானம்',
    'Bonus shares or units':
        'போனஸ் பங்குகள் அல்லது யூனிட்டுகள்',
    'What did you buy?':
        'நீங்கள் என்ன வாங்கினீர்கள்?',
    'Shares or other securities':
        'பங்குகள் அல்லது பிற பத்திரங்கள்',
    'Units':
        'யூனிட்டுகள்',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'யூனிட்டுகள்: மியூச்சுவல் ஃபண்ட், REIT அல்லது InvIT, அல்லது AIF உடையவை',
    'Date you bought':
        'வாங்கிய தேதி',
    'Record date':
        'பதிவுத் தேதி',
    'The date the company or fund fixed for the dividend, income or bonus':
        'ஈவுத்தொகை, வருமானம் அல்லது போனஸுக்காக நிறுவனம் அல்லது ஃபண்ட் நிர்ணயித்த தேதி',
    'Date you sold':
        'விற்ற தேதி',
    'Leave it blank to see what happens if you sell today.':
        'காலியாக விட்டால் இன்று விற்றால் என்ன ஆகும் என்று தெரியும்.',
    'The amounts':
        'தொகைகள்',
    'Loss on the sale':
        'விற்பனையில் இழப்பு',
    'What you paid for the shares or units you sold, minus what you got for them':
        'விற்ற பங்குகள் அல்லது யூனிட்டுகளுக்கு நீங்கள் கொடுத்ததிலிருந்து விற்பனையில் கிடைத்ததைக் கழித்து',
    'Dividend or income received on them':
        'அவற்றின் மீது கிடைத்த ஈவுத்தொகை அல்லது வருமானம்',
    'Dividend: what was paid on the shares or units you sold':
        'ஈவுத்தொகை: விற்ற பங்குகள் அல்லது யூனிட்டுகளுக்குக் கொடுக்கப்பட்டது',
    'Was that dividend or income exempt from tax for you?':
        'அந்த ஈவுத்தொகை அல்லது வருமானம் உங்களுக்கு வரி இல்லாததா?',
    'No, it is taxed':
        'இல்லை, அதற்கு வரி உண்டு',
    'Yes, it is exempt':
        'ஆம், வரி இல்லை',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'ஈவுத்தொகையும் மியூச்சுவல் ஃபண்ட் வருமானமும் பொதுவாக உங்கள் வருமானத்தில் சேர்ந்து வரி விதிக்கப்படும்',
    'Bonus shares or units you still hold on the sale day':
        'விற்ற நாளில் உங்களிடம் மீதமுள்ள போனஸ் பங்குகள் அல்லது யூனிட்டுகள்',
    'Bonus: how many of the free ones you kept':
        'போனஸ்: இலவசமாக வந்தவற்றில் எத்தனை வைத்திருக்கிறீர்கள்',
    'Enter the date you bought, the record date and the date you sold.':
        'வாங்கிய தேதி, பதிவுத் தேதி, விற்ற தேதி ஆகியவற்றை உள்ளிடுங்கள்.',
    'Is the loss ignored?':
        'இழப்பு கணக்கில் வராதா?',
    'Plan your tax-loss harvesting':
        'வரி இழப்பு அறுவடையைத் (tax-loss harvesting) திட்டமிடுங்கள்',
    'Tax on your dividends':
        'உங்கள் ஈவுத்தொகைக்கு வரி',
    'The rules did not load. Reload the page.':
        'விதிகள் ஏற்றப்படவில்லை. பக்கத்தை மீண்டும் திறக்கவும்.',
    'The sale date is before the date you bought.':
        'விற்ற தேதி வாங்கிய தேதிக்கு முன்னால் உள்ளது.',
    'The amount can’t be below zero.':
        'தொகை பூஜ்ஜியத்துக்குக் கீழே இருக்க முடியாது.',
    'Enter your loss on the sale.':
        'விற்பனையில் உங்கள் இழப்பை உள்ளிடுங்கள்.',
    'No sale date entered, so today’s date is used.':
        'விற்ற தேதி தரப்படவில்லை, எனவே இன்றைய தேதி எடுக்கப்பட்டது.',
    'You bought after the record date, so this record date does not touch the sale.':
        'பதிவுத் தேதிக்குப் பிறகு வாங்கினீர்கள், எனவே இந்தப் பதிவுத் தேதி இந்த விற்பனையைத் தொடாது.',
    'You sold before the record date.':
        'பதிவுத் தேதிக்கு முன்பே விற்றீர்கள்.',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'ஈவுத்தொகை அல்லது வருமானத்துக்கு உங்கள் கையில் வரி உண்டு, எனவே பிரிவு 175(8) பொருந்தாது.',
    'No dividend or income was received on these, so nothing is ignored.':
        'இவற்றின் மீது ஈவுத்தொகையோ வருமானமோ கிடைக்கவில்லை, எனவே எதுவும் விடப்படவில்லை.',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'உங்களிடம் இனி போனஸ் பங்குகளோ யூனிட்டுகளோ இல்லை, எனவே பிரிவு 175(9) பொருந்தாது.',
    'Exempt dividend or income':
        'வரி இல்லாத ஈவுத்தொகை அல்லது வருமானம்',
    'Dividend or income (taxed)':
        'ஈவுத்தொகை அல்லது வருமானம் (வரிக்கு உட்பட்டது)',
    'Loss ignored':
        'கணக்கில் வராத இழப்பு',
    'Loss you can still set off':
        'நீங்கள் இன்னும் ஈடுசெய்யக்கூடிய (set off) இழப்பு',
    'Cost of the bonus shares or units you hold':
        'உங்களிடம் உள்ள போனஸ் பங்குகள் அல்லது யூனிட்டுகளின் செலவு',
    'Cost per bonus share or unit':
        'ஒவ்வொரு போனஸ் பங்கு அல்லது யூனிட்டின் செலவு',
    'Buying window':
        'வாங்கும் காலம்',
    'Selling window':
        'விற்கும் காலம்',
    'Safe to sell from':
        'இந்தத் தேதியிலிருந்து விற்பது பாதுகாப்பானது',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'பிரிவு 175(9) பொருந்தும்: முழு இழப்பும் கணக்கில் வராது, அது உங்கள் போனஸ் பங்குகள் அல்லது யூனிட்டுகளின் செலவாகிறது.',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'பிரிவு 175(8) பொருந்தும்: வரி இல்லாத ஈவுத்தொகை அல்லது வருமானத் தொகை வரை இழப்பு கணக்கில் வராது.',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'வரி இல்லாத ஈவுத்தொகை அல்லது வருமானம் வரையிலான இழப்புப் பகுதி மட்டுமே கணக்கில் வராது; மீதி மூலதன இழப்பாகக் கணக்கில் வரும்.',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'போனஸ் பங்குகள் அல்லது யூனிட்டுகளை விற்கும்போது இந்தச் செலவு விற்பனை விலையிலிருந்து கழிக்கப்படும்; எனவே விடப்பட்ட இழப்பு அப்போது திரும்ப வரும்.',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'செலவை போனஸ் பங்குகள் அல்லது யூனிட்டுகளுக்கு எப்படிப் பிரிப்பது என்று சட்டம் சொல்லவில்லை; இங்கே சமமாகப் பிரிக்கப்படுகிறது.',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'பதிவுத் தேதியில், அல்லது ஒரு காலத்தின் கடைசி நாளில் வாங்குவது அல்லது விற்பது இங்கே காலத்துக்குள் கணக்கிடப்படுகிறது; நாட்களை எப்படி எண்ணுவது என்று சட்டம் சொல்லவில்லை.',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 அன்று வாங்கியது, $2 அன்று தொடங்கும் வாங்கும் காலத்துக்கு முன்.'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 அன்று விற்றது, $2 அன்று முடியும் விற்கும் காலத்துக்குப் பின்.'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'உங்கள் இழப்பு கணக்கில் வரும்: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'கணக்கில் வராத இழப்பு: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'வரி ஆண்டு $1-இல் இந்த இழப்பைப் பதிவு செய்வது பலன் தராது: அது கணக்கில் வராது. $2 முதல் விற்பது விதிக்கு வெளியே, வரி ஆண்டு $3-இல்.'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 முதல் விற்பது விதிக்கு வெளியே, இருந்தும் வரி ஆண்டு $2-க்குள்ளேயே வரும்.'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1-க்கு முந்தைய விற்பனைக்கு வருமான வரிச் சட்டம், $2 பிரிவு 94(7), (8)-இல் இதே போன்ற விதிகள் இருந்தன.'),
    (r"^" + D + r" to " + D + r"$",
     '$1 முதல் $2 வரை'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'வாங்கும் காலம்: $1 முதல் $2 வரை'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'விற்கும் காலம்: $1 முதல் $2 வரை'),
    (r"^Safe to sell from: " + D + r"$",
     'இந்தத் தேதியிலிருந்து விற்பது பாதுகாப்பானது: $1'),
]
