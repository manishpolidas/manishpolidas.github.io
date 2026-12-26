"""ta page ta/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='மாற்று குறைந்தபட்ச வரி (AMT) கால்குலேட்டர்',
    title='மாற்று குறைந்தபட்ச வரி (AMT) கால்குலேட்டர்: நிறுவனங்கள், LLP மற்றும் பிறருக்கு' + " | " + C.SITE_NAME,
    desc='பிரிவு 206(2) படி 2026-27 மாற்று குறைந்தபட்ச வரி: சரிசெய்த மொத்த வருமானம், வழக்கமான வரியுடன் ஒப்பீடு, முன்னெடுத்துச் செல்லும் வரவு.',
    blurb='லாபத்தில் கழிவு கோரும் கூட்டு நிறுவனம், LLP, கூட்டுறவுச் சங்கம் அல்லது தனிநபருக்கு: மாற்று குறைந்தபட்ச வரி, அது வழக்கமான வரியை விட அதிகமா, முன்னெடுக்கும் வரவு.',
    h1='மாற்று குறைந்தபட்ச வரி (AMT) கால்குலேட்டர்',
    lede='லாபத்தில் கழிவு கோரும் கூட்டு நிறுவனம், LLP, கூட்டுறவுச் சங்கம் அல்லது தனிநபர் சரிசெய்த மொத்த வருமானத்தில் குறைந்தது {rate} வரி செலுத்த வேண்டும். ஆண்டின் எண்களை உள்ளிட்டு, AMT உங்கள் வழக்கமான வரியை விட அதிகமா, எவ்வளவு வரவு மிஞ்சும் என்று பாருங்கள்.'.format(**R),
    small='வரி ஆண்டு 2026-27, குடியிருப்பாளர், எல்லா வருமானமும் சாதாரண விகிதத்தில் (சிறப்பு விகித மூலதன ஆதாயம் இல்லை), வெளிநாட்டு வரி வரவு இல்லை. வழக்கமான வரி, AMT இரண்டிலும் கூடுதல் வரி (விளிம்பு நிவாரணத்துடன்) மற்றும் செஸ் சேர்க்கப்பட்டுள்ளது, ரிட்டர்ன் படிவங்களில் உள்ளது போல; பட்டயக் கணக்காளரிடம் உறுதி செய்யுங்கள்.' + ' ' + SHORT,
    secs=[
        ('இது எப்படி வேலை செய்கிறது', [
            'சரிசெய்த மொத்த வருமானம்: மொத்த வருமானம், அதனுடன் பிரிவுகள் 138 முதல் 152 (149 அல்ல) கழிவுகள், மற்றும் பிரிவு 46 கழிவிலிருந்து அந்தச் சொத்துகளுக்குக் கிடைத்திருக்கும் தேய்மானத்தைக் கழித்தது (பிரிவு 206(2)(b)(i)).',
            'AMT: சரிசெய்த மொத்த வருமானத்தில் {rate}; கூட்டுறவுச் சங்கத்துக்கு {coop}, மாற்றத்தக்க அந்நியச் செலாவணியில் மட்டும் சம்பாதிக்கும் IFSC அலகுக்கு {ifsc}. வழக்கமான வரி போலவே கூடுதல் வரியும் செஸ்ஸும் சேரும்.'.format(**R),
            'எதைச் செலுத்துவீர்கள்: வழக்கமான வரி AMT-ஐ விடக் குறைவாக இருந்தால் AMT செலுத்துவீர்கள் (பிரிவு 206(2)(a)).',
            'வரவு: வழக்கமான வரியை விட அதிகமாகச் செலுத்திய AMT வரவாகிறது. பின்னர் ஓர் ஆண்டில் வழக்கமான வரி AMT-ஐ விட அதிகமாகும்போது, அந்த வித்தியாசம் வரை அது சரிக்கட்டப்படும், அதிகபட்சம் {yrs} வரி ஆண்டுகள். இதற்கு வட்டி கிடையாது.'.format(**R),
        ]),
        ('இது யாருக்குப் பொருந்தாது', [
            'பிரிவுகள் 138 முதல் 152 (149 தவிர) அல்லது பிரிவு 46-இன் கீழ் எந்தக் கழிவும் கோராதவர்.',
            'புதிய வரி முறை (பிரிவு 202), மற்றும் பிரிவு 203 அல்லது 204 விகிதத்தைத் தேர்ந்த கூட்டுறவுச் சங்கம் (இந்தக் கால்குலேட்டர் சங்கத்தைச் சாதாரண விகிதத்தில் கொள்கிறது).',
            'சரிசெய்த மொத்த வருமானம் {free} வரை உள்ள தனிநபர் அல்லது HUF.'.format(**R),
            'நிறுவனங்கள் (கம்பெனிகள்): அவற்றுக்குப் பதிலாகப் புத்தக லாபத்தில் குறைந்தபட்ச மாற்று வரி (MAT) உண்டு (பிரிவு 206(1)).',
        ]),
        ('கேள்விகள்', [
            'LLP ஏன் AMT செலுத்தும்? ஸ்டார்ட்அப் கழிவு (பிரிவு 140) கோரும் LLP-யின் வழக்கமான வரி AMT-ஐ விட மிகவும் குறையலாம். அப்போது அது AMT செலுத்தும், கூடுதல் தொகை பின்னர் வரவாகத் திரும்பப் பயன்படும்.',
            'அறிக்கை தேவையா? ஆம்: கெடு தேதிக்கு முன் Form No. 67 (விதி 138)-இல் கணக்காளர் அறிக்கை (பிரிவு 206(2)(j)).',
            'AMT பொருந்தாத ஆண்டில் பழைய வரவைப் பயன்படுத்தலாமா? ஆம், வழக்கமான வரியிலிருந்து AMT-ஐக் கழித்தது வரை (பிரிவு 206(2)(i)).',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'யார் செலுத்துகிறார்',
    'You are':
        'நீங்கள்',
    'An individual':
        'தனிநபர்',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'கூட்டு நிறுவனம் அல்லது LLP',
    'A co-operative society':
        'கூட்டுறவுச் சங்கம்',
    'Tax regime':
        'வரி முறை',
    'Old regime':
        'பழைய முறை',
    'New regime':
        'புதிய முறை',
    'Individuals and HUFs only':
        'தனிநபர், HUF மட்டும்',
    'Age on 31 March 2027':
        '31 மார்ச் 2027 அன்று வயது',
    'Individuals only':
        'தனிநபர் மட்டும்',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'நீங்கள் மாற்றத்தக்க அந்நியச் செலாவணியில் மட்டும் சம்பாதிக்கும் IFSC அலகா?',
    'Tax year 2026-27':
        'வரி ஆண்டு 2026-27',
    'Total income':
        'மொத்த வருமானம்',
    'After all deductions':
        'எல்லாக் கழிவுகளுக்கும் பின்',
    'Deductions under sections 138 to 152':
        'பிரிவுகள் 138 முதல் 152 கழிவுகள்',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'ஸ்டார்ட்அப், உள்கட்டமைப்பு மற்றும் லாபத்தின் மீதான பிற கழிவுகள் (பழைய 80-IA முதல் 80RRB), பிரிவு 149 அல்ல',
    'Section 46 deduction':
        'பிரிவு 46 கழிவு',
    'Capital spending of a specified business (old 35AD)':
        'குறிப்பிட்ட வணிகத்தின் மூலதனச் செலவு (பழைய 35AD)',
    'Depreciation those assets would have got':
        'அந்தச் சொத்துகளுக்குக் கிடைத்திருக்கும் தேய்மானம்',
    'Under section 33':
        'பிரிவு 33 படி',
    'AMT credit from earlier years':
        'முந்தைய ஆண்டுகளின் AMT வரவு',
    'AMT credit brought forward':
        'முன்னெடுத்து வந்த AMT வரவு',
    'Your alternate minimum tax':
        'உங்கள் மாற்று குறைந்தபட்ச வரி',
    'Enter your total income and the deductions you claimed.':
        'உங்கள் மொத்த வருமானத்தையும் கோரிய கழிவுகளையும் உள்ளிடுங்கள்.',
    'Firm, company or sole proprietor: tax compared':
        'கூட்டு நிறுவனம், கம்பெனி அல்லது தனி உரிமையாளர்: வரி ஒப்பீடு',
    'Tax saved by the section 46 write-off':
        'பிரிவு 46 முழுக் கழிவால் வரிச் சேமிப்பு',
    'Work out your advance tax':
        'உங்கள் முன்கூட்டிய வரியைக் கணக்கிடுங்கள்',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'பிரிவுகள் 138 முதல் 152 (149 தவிர) அல்லது பிரிவு 46-இன் கீழ் கழிவு கோரினால் மட்டுமே AMT பொருந்தும் (பிரிவு 206(2)(c)).',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'புதிய வரி முறையில் AMT பொருந்தாது (பிரிவு 206(2)(d)(ii)).',
    'Adjusted total income':
        'சரிசெய்த மொத்த வருமானம்',
    'Regular tax':
        'வழக்கமான வரி',
    'Tax payable':
        'செலுத்த வேண்டிய வரி',
    'AMT credit made this year':
        'இந்த ஆண்டு உருவான AMT வரவு',
    'AMT credit set off this year':
        'இந்த ஆண்டு சரிக்கட்டிய AMT வரவு',
    'AMT credit carried forward':
        'முன்னெடுத்துச் செல்லும் AMT வரவு',
    'As you entered':
        'நீங்கள் உள்ளிட்டபடி',
    'Add: deductions under sections 138 to 152':
        'கூட்டு: பிரிவுகள் 138 முதல் 152 கழிவுகள்',
    'Section 206(2)(b)(i)(I)':
        'பிரிவு 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'கூட்டு: பிரிவு 46 கழிவு, தேய்மானம் கழித்து',
    'Section 206(2)(b)(i)':
        'பிரிவு 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'வழக்கமான வரி, கூடுதல் வரி மற்றும் செஸ்ஸுடன்',
    'On total income':
        'மொத்த வருமானத்தின் மீது',
    'AMT, with surcharge and cess':
        'AMT, கூடுதல் வரி மற்றும் செஸ்ஸுடன்',
    'Less: AMT credit set off':
        'கழி: சரிக்கட்டிய AMT வரவு',
    'Up to regular tax less AMT, section 206(2)(g)':
        'வழக்கமான வரியிலிருந்து AMT கழித்தது வரை, பிரிவு 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, பிரிவு 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'கெடு தேதிக்கு முன் Form No. 67 (விதி 138)-இல் கணக்காளர் அறிக்கை தேவை (பிரிவு 206(2)(j)).',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'இந்த ஆண்டு எந்த வரவையும் சரிக்கட்ட முடியாது: வழக்கமான வரி AMT-ஐ விட அதிகமில்லை.',
    'Regular tax is worked out in the old regime, at slab rates.':
        'வழக்கமான வரி பழைய முறையில், அடுக்கு விகிதங்களில் கணக்கிடப்பட்டது.',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT வரவுக்கு வட்டி கிடையாது (பிரிவு 206(2)(f)).',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'நீங்கள் மாற்று குறைந்தபட்ச வரி செலுத்துவீர்கள்: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'நீங்கள் வழக்கமான வரி செலுத்துவீர்கள்: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'இது உங்கள் $2 வழக்கமான வரியை விட $1 அதிகம். இந்த $3 பிந்தைய ஆண்டுகளுக்கான வரவு, வழக்கமான வரி AMT-ஐ விட அதிகமாகும்போது, அதிகபட்சம் $4 வரி ஆண்டுகள்.'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT பொருந்தாது: உங்கள் சரிசெய்த மொத்த வருமானம் $1-ஐ விட அதிகமில்லை (பிரிவு 206(2)(d)(iii)).'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 வழக்கமான வரி $2 AMT-ஐ விடக் குறைவில்லை, எனவே AMT செலுத்தத் தேவையில்லை.'),
    ('^AMT at ([\\d.]+%)$',
     '$1 விகிதத்தில் AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'சரிசெய்த மொத்த வருமானத்தில் $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
