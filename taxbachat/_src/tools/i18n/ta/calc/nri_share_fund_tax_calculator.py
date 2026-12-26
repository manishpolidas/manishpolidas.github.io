"""ta page ta/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' லட்சம்')

PAGE = dict(
    name='பங்குகள், மியூச்சுவல் ஃபண்டுகளுக்கு NRI வரி',
    title='இந்தியப் பங்குகள், மியூச்சுவல் ஃபண்டுகளுக்கு NRI வரி: வரி, TDS, ரீஃபண்ட்' + " | " + C.SITE_NAME,
    desc='NRI-ஆக இந்தியப் பங்குகள் அல்லது மியூச்சுவல் ஃபண்டுகளை விற்றீர்களா? உங்கள் வரி, அடிப்படை விலக்கும் தள்ளுபடியும் ஏன் இல்லை, TDS ரீஃபண்ட் அல்லது மீதி வரி.',
    blurb='இந்தியப் பங்குகள், மியூச்சுவல் ஃபண்டு ஆதாயங்களுக்கு வெளிநாடுவாழ் நபரின் வரி, ஆதாயங்களில் அடிப்படை விலக்கும் தள்ளுபடியும் இல்லாமல், TDS-உடன் ஒப்பிட்டு: உங்கள் ரீஃபண்ட் அல்லது மீதி வரி.',
    h1='இந்தியப் பங்குகள், மியூச்சுவல் ஃபண்டுகளுக்கு NRI வரி: வரி, TDS, ரீஃபண்ட்',
    lede='ஆண்டு முழுவதும் நீங்கள் வெளிநாடுவாழ் (non-resident) நபராக இருந்து இந்தியப் பங்குகள் அல்லது மியூச்சுவல் ஃபண்டு யூனிட்களை விற்றிருந்தால், வகை வாரியாக உங்கள் ஆதாயங்கள், பிற இந்திய வருமானம், TDS-ஐ உள்ளிடுங்கள். வெளிநாடுவாழ் நபராக வரி, அதே வருமானமுள்ள இந்தியவாசியின் வரி, ரீஃபண்ட் வருமா அல்லது வரி மீதியா என்பதைப் பார்ப்பீர்கள்.',
    small=('வரி ஆண்டு {ty}, ஆண்டு முழுவதும் வெளிநாடுவாழ் நபர், ஆதாயங்கள் ஏற்கெனவே ரூபாயில் கணக்கிடப்பட்டவை, வரி ஒப்பந்த (treaty) நிவாரணம் இல்லை. கூடுதல் கட்டணம் (surcharge), 4% செஸ் (cess) சேர்க்கப்பட்டுள்ளன. இந்தியவாசி எண்ணிக்கை 60 வயதுக்குக் குறைவானவருக்கு.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('வெளிநாடுவாழ் நபருக்கு வரி எப்படிக் கணக்கிடப்படுகிறது', [
            ('விகிதங்கள் இந்தியவாசிக்கு உள்ளவையே: பட்டியலிடப்பட்ட பங்குகள், பங்கு நிதிகளின் குறுகிய கால ஆதாயம் {st} (பிரிவு 196); நீண்ட கால ஆதாயத்தில் ஆண்டுக்கு {ex}-க்கு மேல் உள்ள பகுதிக்கு {lt} (பிரிவு 198); பிற நீண்ட கால ஆதாயங்கள் {lt} (பிரிவு 197); மற்ற குறுகிய கால ஆதாயங்கள் அடுக்கு விகிதங்களில்.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ஆதாயங்களில் அடிப்படை விலக்கு இல்லை: பிரிவுகள் 196(2), 197(2), 198(3) பயன்படுத்தாத அடிப்படை விலக்கு வரம்பைக் கொண்டு இந்த ஆதாயங்களைக் குறைக்கும் வசதியை “இந்தியவாசியான தனிநபர் அல்லது இந்து கூட்டுக் குடும்பம்” மட்டுமே பெறுகிறது.',
            'தள்ளுபடி இல்லை: பிரிவு 156 “இந்தியாவில் வசிக்கும் தனிநபருக்கு” உரியது, எனவே வெளிநாடுவாழ் நபருக்கு எந்த முறையிலும் கிடைக்காது.',
            'பெரிய வருமானத்தில் கூடுதல் கட்டணம் (surcharge), இந்த ஆதாயங்களில் 15%-க்கு மேல் ஒருபோதும் இல்லை, பின்னர் 4% சுகாதார, கல்வி செஸ் (cess).',
            'TDS வரியிலிருந்து கழிக்கப்படும். உங்கள் வரியைவிட அதிக TDS பிடிக்கப்பட்டால், கூடுதல் தொகை ரிட்டர்ன் (ITR-2) தாக்கல் செய்தால் மட்டுமே திரும்ப வரும்.',
        ]),
        ('வெளிநாடுவாழ் நபருக்கு TDS', [
            ('நிதிச் சட்டம், 2026, முதல் அட்டவணை, பகுதி II: பிரிவு 196 குறுகிய கால ஆதாயங்களுக்கு {st}, நீண்ட கால ஆதாயங்களுக்கு {lt} (பிரிவு 198 ஆதாயங்களில் {ex}-க்கு மேல் மட்டும்), NRO வட்டி போன்ற பிற வருமானத்துக்கு {top}, அதனுடன் கூடுதல் கட்டணமும் செஸும்.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ஒவ்வொரு செலுத்துநரும் தன் செலுத்தல்களுக்கு மட்டும் TDS கணக்கிடுவார், எனவே Form 168 (பழைய Form 26AS)-இல் உள்ள மொத்தம் உங்கள் ஆண்டு வரியிலிருந்து வேறுபடலாம்.',
        ]),
        ('இந்தப் பக்கம் செய்யாதவை', [
            'இது ஒவ்வொரு ஆதாயத்தையும் தனியாகக் கணக்கிடாது: பங்கு அல்லது மியூச்சுவல் ஃபண்டு கால்குலேட்டர், அல்லது உங்கள் தரகரின் அறிக்கையைப் பயன்படுத்தி, இங்கே மொத்தங்களை உள்ளிடுங்கள்.',
            'இது ஆதாயங்களை வெளிநாட்டு நாணயத்துக்கு மாற்றாது. வெளிநாடுவாழ் நபருக்கு இந்திய நிறுவனப் பங்குகளின் ஆதாயம், பட்டியலிடப்பட்ட ஈக்விட்டி பங்குகள் தவிர, வாங்கப் பயன்படுத்திய வெளிநாட்டு நாணயத்தில் கணக்கிடப்படும் (பிரிவு 72(6)). அதற்கான கால்குலேட்டர் வர உள்ளது.',
            'இது வரி ஒப்பந்தத்தை (treaty) பயன்படுத்தாது; உங்கள் நாட்டுடனான ஒப்பந்தம் சில ஆதாயங்களுக்கான வரியைக் குறைக்கலாம்.',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'இந்த ஆண்டுக்கான உங்கள் வரி முறை',
    'Non-residents can choose either. The new regime is the default':
        'வெளிநாடுவாழ் நபர்கள் எதையும் தேர்வு செய்யலாம். புதிய முறையே இயல்பானது',
    'Your gains in the year, after costs':
        'ஆண்டில் உங்கள் ஆதாயங்கள், செலவுகளைக் கழித்து',
    'Short-term gains: listed shares and equity funds':
        'குறுகிய கால ஆதாயங்கள்: பட்டியலிடப்பட்ட பங்குகள், பங்கு நிதிகள்',
    'Long-term gains: listed shares and equity funds':
        'நீண்ட கால ஆதாயங்கள்: பட்டியலிடப்பட்ட பங்குகள், பங்கு நிதிகள்',
    'Short-term gains taxed at slab rates':
        'அடுக்கு விகிதங்களில் வரி விதிக்கப்படும் குறுகிய கால ஆதாயங்கள்',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'நஷ்டத்தைக் கழித்தல் குறியுடன் உள்ளிடுங்கள். ஆதாயங்களை உங்கள் தரகர் அல்லது ஃபண்டு நிறுவனத்தின் மூலதன ஆதாய அறிக்கையிலிருந்து எடுங்கள்.',
    'Your other Indian income and TDS':
        'உங்கள் பிற இந்திய வருமானம், TDS',
    'Other Indian income':
        'பிற இந்திய வருமானம்',
    'TDS deducted in the year':
        'ஆண்டில் பிடிக்கப்பட்ட TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'முழுவதும், Form 168 (பழைய Form 26AS) அல்லது உங்கள் AIS-இலிருந்து',
    'Advance or self-assessment tax paid':
        'செலுத்திய முன்கூட்டிய வரி அல்லது சுய மதிப்பீட்டு வரி',
    'Losses from earlier years':
        'முந்தைய ஆண்டுகளின் நஷ்டங்கள்',
    'Short-term loss brought forward':
        'கொண்டு வந்த குறுகிய கால நஷ்டம்',
    'Long-term loss brought forward':
        'கொண்டு வந்த நீண்ட கால நஷ்டம்',
    'Enter your gains to see the tax and the refund.':
        'வரியையும் ரீஃபண்டையும் பார்க்க உங்கள் ஆதாயங்களை உள்ளிடுங்கள்.',
    'Your tax and TDS':
        'உங்கள் வரி, TDS',
    'Work out the gain on each share sale':
        'ஒவ்வொரு பங்கு விற்பனையின் ஆதாயத்தைக் கணக்கிடுங்கள்',
    'Work out the gain on each fund redemption':
        'ஒவ்வொரு ஃபண்டு மீட்பின் ஆதாயத்தைக் கணக்கிடுங்கள்',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'ரீஃபண்ட் அல்லது மீதி வரியைப் பார்க்க Form 168 (பழைய Form 26AS) அல்லது AIS-இலிருந்து TDS-ஐ உள்ளிடுங்கள்.',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>உங்கள் TDS உங்கள் வரிக்குச் சரியாகச் சமம்</em>',
    'Your TDS covers your tax exactly':
        'உங்கள் TDS உங்கள் வரிக்குச் சரியாகச் சமம்',
    'Short-term gains, listed shares and equity funds':
        'குறுகிய கால ஆதாயங்கள், பட்டியலிடப்பட்ட பங்குகள், பங்கு நிதிகள்',
    'Short-term gains at slab rates':
        'அடுக்கு விகிதக் குறுகிய கால ஆதாயங்கள்',
    'Long-term gains, listed shares and equity funds':
        'நீண்ட கால ஆதாயங்கள், பட்டியலிடப்பட்ட பங்குகள், பங்கு நிதிகள்',
    'Of which tax-free':
        'அதில் வரி இல்லாதது',
    'Tax as a non-resident':
        'வெளிநாடுவாழ் நபராக வரி',
    'TDS and tax paid':
        'TDS, செலுத்திய வரி',
    'Balance to pay':
        'செலுத்த வேண்டிய மீதி',
    'A resident with the same income would pay':
        'அதே வருமானமுள்ள இந்தியவாசி செலுத்தும் வரி',
    'TDS on these gains at the Part II rates (estimate)':
        'பகுதி II விகிதங்களில் இந்த ஆதாயங்களுக்கு TDS (மதிப்பீடு)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'ரீஃபண்ட் ரிட்டர்ன் மூலமே வரும்: அந்த ஆண்டுக்கான ITR-2 தாக்கல் செய்து, எல்லா TDS-உம் Form 168 (பழைய Form 26AS)-இல் தெரிகிறதா எனச் சரிபாருங்கள்.',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'மீதி வரியை ரிட்டர்ன் தாக்கலுக்கு முன் சுய மதிப்பீட்டு வரியாகவோ, ஆண்டின்போது முன்கூட்டிய வரியாகவோ செலுத்துங்கள்: தாமதமாகச் செலுத்தும் வரிக்கு வட்டி வரலாம்.',
    'Losses set off':
        'நஷ்டச் சரிக்கட்டல்',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'குறுகிய கால நஷ்டம் எந்த ஆதாயத்திலிருந்தும் கழியும், நீண்ட கால நஷ்டம் நீண்ட கால ஆதாயங்களிலிருந்து மட்டும்',
    'Other Indian income and short-term gains at slab rates':
        'பிற இந்திய வருமானம், அடுக்கு விகிதக் குறுகிய கால ஆதாயங்கள்',
    'No rebate for a non-resident':
        'வெளிநாடுவாழ் நபருக்குத் தள்ளுபடி இல்லை',
    'Tax-free long-term gains':
        'வரி இல்லாத நீண்ட கால ஆதாயங்கள்',
    'Tax at special rates':
        'சிறப்பு விகிதங்களில் வரி',
    'On a larger income, capped on these gains':
        'பெரிய வருமானத்தில், இந்த ஆதாயங்களில் வரம்புடன்',
    'Health and education cess':
        'சுகாதார, கல்வி செஸ் (cess)',
    'On the tax and surcharge':
        'வரி, கூடுதல் கட்டணத்தின் மீது',
    'Less TDS and tax paid':
        'கழித்தல்: TDS, செலுத்திய வரி',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'ஆதாயங்கள் நீங்கள் உள்ளிடுவது போலவே ரூபாயில் எடுக்கப்படும். இந்திய நிறுவனப் பங்குகளில் வெளிநாடுவாழ் நபரின் ஆதாயம், பட்டியலிடப்பட்ட ஈக்விட்டி பங்குகள் தவிர, முதலில் வாங்கப் பயன்படுத்திய வெளிநாட்டு நாணயத்தில் கணக்கிடப்படும் (பிரிவு 72(6)); அதற்கான கால்குலேட்டர் வர உள்ளது.',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 மாதங்கள் அல்லது குறைவாக வைத்திருந்தவை, விற்பனையில் STT செலுத்தியவை. வரி $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 மாதங்களுக்கு மேல் வைத்திருந்தவை, STT செலுத்தியவை. $3-க்கு மேல் உள்ள பகுதிக்கு $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'பட்டியலிடப்படாத பங்குகள், பங்கு நிதி அல்லாத பிற நிதிகள், $1 மாதங்களுக்கு மேல் வைத்திருந்தவை. வரி $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 மாதங்கள் அல்லது குறைவாக வைத்திருந்த பட்டியலிடப்படாத பங்குகள், $2 முதல் வாங்கிய கடன் நிதிகள்'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO வட்டி, $1 கழிவுக்குப் பின் வாடகை, ஈவுத்தொகை'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'வெளிநாடுவாழ் நபராக உங்கள் வரி: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'கிடைக்க வேண்டிய TDS ரீஃபண்ட்: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'இன்னும் செலுத்த வேண்டிய வரி: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'வெளிநாடுவாழ் நபராக வரி: $1. TDS, செலுத்திய வரி: $2.'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'ஆதாயங்களில் அடிப்படை விலக்கு இல்லை: அதே வருமானமுள்ள இந்தியவாசிக்கு இந்த ஆதாயங்களிலிருந்து $1 பயன்படுத்தாத அடிப்படை விலக்கு கழிந்திருக்கும் (பிரிவுகள் 196(2), 197(2), 198(3) “இந்தியவாசியான தனிநபர் அல்லது இந்து கூட்டுக் குடும்பத்துக்கு” மட்டும்).'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'தள்ளுபடி இல்லை: இந்தியவாசிக்குப் பிரிவு 156-இன் கீழ் $1 குறைந்திருக்கும், இது “இந்தியாவில் வசிக்கும் தனிநபருக்கு” மட்டும்.'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'பகுதி II விகிதங்களில் தரகர் அல்லது ஃபண்டு நிறுவனம் இந்த ஆதாயங்களுக்குப் பொதுவாக சுமார் $1 TDS பிடிக்கும். உண்மையில் பிடித்தது Form 168 (பழைய Form 26AS)-இல் தெரியும்.'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'மீதமுள்ள நஷ்டம்: $1, கெடு தேதிக்குள் ரிட்டர்ன் தாக்கல் செய்தால் முன்னெடுத்துச் செல்லலாம்.'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'பட்டியலிடப்பட்ட பங்குகள், பங்கு நிதிகளின் நீண்ட கால ஆதாயங்களில் முதல் $1 (பிரிவு 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'குறுகிய கால ஆதாயங்கள் $1, நீண்ட கால $2, அவற்றில் அடிப்படை விலக்கைக் கழிக்காமல்'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1-க்கு இந்தியப் பங்குகள், ஃபண்டுகளில் வெளிநாடுவாழ் நபராக என் வரி: $2. TDS, செலுத்திய வரி: $3.'),
]
