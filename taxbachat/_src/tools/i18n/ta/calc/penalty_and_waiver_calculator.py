"""Tamil page ta/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/penalty_waiver.py (the form; the rates in RULE, read here too) and static/t/penalty-waiver.js.
Written in round 64 with the English page; every figure comes from RULE or through $n."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.penalty_waiver import RULE

_pc = lambda x: f"{round(x * 100)}%"
p50, p200, p100, p120 = _pc(RULE["under"]), _pc(RULE["mis"]), _pc(RULE["lieu"]), _pc(RULE["lieu_g"])
ty = C.TAX_YEAR

PAGE = dict(
    name=f'அபராதமும் அதன் தள்ளுபடியும்',
    title=f'வருமானத்தைக் குறைவாக அல்லது தவறாகக் காட்டியதற்கான அபராதமும் தள்ளுபடியும், இரு சட்டங்களிலும்' + ' | ' + C.SITE_NAME,
    desc=f'மதிப்பீட்டு ஆணையில் வருமானம் கூடியதா? குறைவாக அல்லது தவறாகக் காட்டியதற்கான அபராதம், தள்ளுபடி வழி திறந்துள்ளதா, அதன் செலவு, விண்ணப்பக் கடைசி நாள் பாருங்கள்.',
    blurb=f'வருமானத்தைக் குறைவாக அல்லது தவறாகக் காட்டியதற்கான அபராதம், மேல்முறையீட்டுக்குப் பதில் வரி கட்டி அதன் தள்ளுபடி, இரு சட்டங்களிலும்.',
    h1=f'அபராதமும் அதன் தள்ளுபடியும்',
    lede=f'மதிப்பீட்டு ஆணை உங்கள் வருமானத்தைக் கூட்டியுள்ளது; அபராத அறிவிப்பு வரலாம். உங்கள் ரிட்டர்ன், ஆணையின் எண்களை உள்ளிடுங்கள்: குறைவான அல்லது தவறான வருமானத்துக்கான அபராதம், தள்ளுபடி வழி திறந்துள்ளதா, அதற்கு எவ்வளவு ஆகும், விண்ணப்பக் கடைசி நாள்.',
    small=f'மூத்த குடிமகன் அல்லாத வசிக்கும் தனிநபருக்கு, ஸ்லாப் விகித வருமானத்தில் (பிரிவு 195 வருமானம் அதன் சொந்த விகிதத்தில்). அபராதம் முழு வேறுபாட்டின் மீது கணக்கிடப்பட்டது; எவ்வளவு வருமானம் குறைவாகக் காட்டப்பட்டது என்பதை ஆணை முடிவு செய்யும். வட்டி கணக்கிடப்படவில்லை.' + ' ' + SHORT,
    secs=[
        (f'இது எப்படிக் கணக்கிடப்படுகிறது', [
            f'மதிப்பீட்டில் ரிட்டர்னை விட அதிக வருமானம் கண்டறியப்பட்டால், அந்த வேறுபாடே குறைவாகக் காட்டிய வருமானம். அபராதம் அதன் மீதான வரியில் {p50}; தவறான தகவல் (misreporting) என்றால் {p200}: உண்மைகளை மறைத்தல், முதலீடு அல்லது வரவைப் பதியாமை, பொய்யான பதிவுகள், ஆதாரமில்லாச் செலவு, வரி ஆண்டு 2026-27 முதல் ரிட்டர்னில் இல்லாத பிரிவு 195 வருமானம் (வருமான வரிச் சட்டம், 2025 பிரிவு 439; முன்பு 1961 சட்டத்தின் பிரிவு 270A).',
            f'அபராதத்துக்குப் பதில் மதிப்பீட்டு அலுவலரிடம் விண்ணப்பிக்கலாம், ஆணையின் வரியும் வட்டியும் கோரிக்கை அறிவிப்பின் தேதிக்குள் கட்டி, மேல்முறையீடு செய்யாவிட்டால். தவறான தகவல் வழக்கில் அபராதத்துக்குப் பதில் குறைவாகக் காட்டிய வருமானத்தின் வரியில் {p100} கூடுதல் வருமான வரியும் கட்ட வேண்டும் (பிரிவு 195 வருமானத்துக்கு {p120}). நிதிச் சட்டம், 2026 இந்த வழியைத் தவறான தகவல் வழக்குகளுக்கும் திறந்தது: 2025 சட்டத்தின் பிரிவு 440, 1961 சட்டத்தின் பிரிவு 270AA.',
            f'ஆணை கிடைத்த மாதம் முடிந்து ஒரு மாதத்துக்குள் விண்ணப்பிக்க வேண்டும். விண்ணப்பம் கிடைத்த மாதம் முடிந்து மூன்று மாதங்களுக்குள் அலுவலர் முடிவு செய்வார்.',
        ]),
        (f'முடிவு செய்வதற்கு முன்', [
            f'தள்ளுபடி வழி என்றால் மேல்முறையீட்டைக் கைவிடுவது. உண்மைகள் அல்லது சட்டப்படி வருமானம் தவறாகச் சேர்க்கப்பட்டிருந்தால், மிச்சமாகும் அபராதத்தை விட மேல்முறையீடு அதிகப் பயன் தரலாம். ஒரு பட்டயக் கணக்காளர் அல்லது வரி வழக்கறிஞருடன் ஆணையைப் படியுங்கள்.',
            f'அத்தியாயம் XXII-இன் கீழ் குற்ற வழக்கு (prosecution) நடவடிக்கை தொடங்கிவிட்டால் தள்ளுபடி கிடையாது (பிரிவு 440(4); 1961 சட்டத்தில் பிரிவு 270AA(3A)).',
            f'விண்ணப்பம் நிராகரிக்கப்பட்டால், அதற்கு ஆன நேரம் மேல்முறையீட்டுக் காலக்கெடுவில் கணக்கிடப்படாது (பிரிவு 358(4)).',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ஆணை',
    'Tax year of the order':
        'ஆணையின் வரி ஆண்டு',
    'What the order says':
        'ஆணை என்ன சொல்கிறது',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'தவறான தகவல் (misreporting) என்பது பிரிவு 439(11)-இல் உள்ள வழக்குகளில் ஒன்று, உதாரணமாக உண்மைகளை மறைத்தல் அல்லது கணக்குகளில் பொய்யான பதிவுகள்.',
    'Under-reporting':
        'குறைவாகக் காட்டுதல்',
    'Misreporting':
        'தவறான தகவல் தருதல்',
    'Unexplained income (section 195)':
        'மூலம் விளக்கப்படாத வருமானம் (பிரிவு 195)',
    'Date you received the order':
        'ஆணை கிடைத்த தேதி',
    'The assessment or reassessment order with its demand notice':
        'மதிப்பீட்டு அல்லது மறுமதிப்பீட்டு ஆணை, கோரிக்கை அறிவிப்புடன்',
    'Tax and interest in the order':
        'ஆணையின் வரியும் வட்டியும்',
    'Paid in time, or still in time':
        'நேரத்தில் கட்டப்பட்டது, அல்லது இன்னும் நேரம் உள்ளது',
    'Not paid in time':
        'நேரத்தில் கட்டப்படவில்லை',
    'Appeal against the order':
        'ஆணைக்கு எதிரான மேல்முறையீடு',
    'No appeal':
        'மேல்முறையீடு இல்லை',
    'Appeal filed':
        'மேல்முறையீடு செய்யப்பட்டது',
    'Income':
        'வருமானம்',
    'Did you file a return?':
        'நீங்கள் ரிட்டர்ன் தாக்கல் செய்தீர்களா?',
    'Answer No also if you filed only after a reassessment notice.':
        'மறுமதிப்பீட்டு அறிவிப்புக்குப் பிறகுதான் தாக்கல் செய்திருந்தாலும் இல்லை என்பதைத் தேர்ந்தெடுங்கள்.',
    'Income in your return':
        'உங்கள் ரிட்டர்னில் உள்ள வருமானம்',
    'Total income as processed, in the intimation':
        'அறிவிப்பில் (intimation) செயலாக்கப்பட்ட மொத்த வருமானம்',
    'Income in the order':
        'ஆணையில் உள்ள வருமானம்',
    'Total income assessed or reassessed':
        'மதிப்பிடப்பட்ட அல்லது மறுமதிப்பிடப்பட்ட மொத்த வருமானம்',
    'Tax regime':
        'வரி முறை',
    'Penalty and waiver':
        'அபராதமும் தள்ளுபடியும்',
    'Enter the income in the order to see the penalty.':
        'அபராதத்தைப் பார்க்க ஆணையில் உள்ள வருமானத்தை உள்ளிடுங்கள்.',
    'No under-reported income on these figures':
        'இந்த எண்களில் குறைவாகக் காட்டிய வருமானம் இல்லை',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'ஆணையின் வருமானம் உங்கள் ரிட்டர்ன் வருமானத்தை விட அதிகமில்லை (ரிட்டர்ன் இல்லையென்றால் அடிப்படை விலக்கு வரம்பை விட).',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'இது தகவல், ஆலோசனை அல்ல. வரி கட்டி விண்ணப்பிப்பதா, மேல்முறையீடு செய்வதா என்பது ஆணையின் தகுதியைப் பொறுத்தது: ஒரு பட்டயக் கணக்காளர் அல்லது வரி வழக்கறிஞர் உங்களுடன் அதைப் படிக்கலாம்.',
    'An appeal has been filed; the waiver needs no appeal.':
        'மேல்முறையீடு செய்யப்பட்டுவிட்டது; தள்ளுபடிக்கு மேல்முறையீடு இருக்கக்கூடாது.',
    'The tax and interest were not paid in time.':
        'வரியும் வட்டியும் நேரத்தில் கட்டப்படவில்லை.',
    'Enter the date you received the order to see the last day to apply.':
        'விண்ணப்பக் கடைசி நாளைப் பார்க்க ஆணை கிடைத்த தேதியை உள்ளிடுங்கள்.',
    'Under-reported income':
        'குறைவாகக் காட்டிய வருமானம்',
    'Tax on under-reported income':
        'குறைவாகக் காட்டிய வருமானத்தின் மீதான வரி',
    'Additional income-tax in lieu':
        'அபராதத்துக்குப் பதில் கூடுதல் வருமான வரி',
    'Saved by the waiver route':
        'தள்ளுபடி வழியில் சேமிப்பு',
    'Last day to apply':
        'விண்ணப்பக் கடைசி நாள்',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'இந்த எண்கள் மதிப்பீடு மட்டுமே; உண்மையான தொகைகளை அபராத ஆணையும் கோரிக்கை அறிவிப்பும் முடிவு செய்யும்.',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'பிரிவு 440, நிதிச் சட்டம், 2026 மாற்றியபடி: வரியும் வட்டியும் கோரிக்கை அறிவிப்பின் தேதிக்குள் கட்டுங்கள், அபராதத்துக்குப் பதில் கூடுதல் வருமான வரி இருந்தால் அதையும் அதே காலத்தில் கட்டுங்கள், மேல்முறையீடு செய்யாதீர்கள், ஆணை கிடைத்த மாதம் முடிந்து ஒரு மாதத்துக்குள் விண்ணப்பியுங்கள்.',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'இது பிரிவு 270(10) மதிப்பீட்டுக்கோ பிரிவு 279 மறுமதிப்பீட்டுக்கோ பொருந்தும். பிரிவு 271 சிறந்த தீர்ப்பு (best judgment) மதிப்பீடு இதில் குறிப்பிடப்படவில்லை.',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'இது பிரிவு 143(3) மதிப்பீட்டுக்கோ பிரிவு 147 மறுமதிப்பீட்டுக்கோ பொருந்தும். பிரிவு 144 சிறந்த தீர்ப்பு (best judgment) மதிப்பீடு இதில் குறிப்பிடப்படவில்லை.',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'உட்பிரிவு (g) 2025 சட்டத்தில் மட்டுமே உள்ளது, எனவே 1961 சட்ட ஆண்டுக்கு இது தவறான தகவல் வழக்காகக் கணக்கிடப்பட்டது.',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'அத்தியாயம் XXII-இன் கீழ் குற்ற வழக்கு நடவடிக்கை தொடங்கிவிட்டால் தள்ளுபடி கிடையாது (பிரிவு 440(4); 1961 சட்டத்தில் பிரிவு 270AA(3A)).',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'குறைவாகக் காட்டிய வருமானத்தின் வரி பிரிவு 439(12)-இன்படி: ரிட்டர்ன் வருமானமும் குறைவாகக் காட்டிய வருமானமும் சேர்ந்த வரி, கழித்தல் ரிட்டர்ன் வருமானத்தின் வரி; ரிட்டர்ன் இல்லையென்றால் ரிட்டர்ன் வருமானத்தின் இடத்தில் அடிப்படை விலக்கு வரம்பு. அந்த ஆண்டின் ஸ்லாப் விகிதங்கள், செஸ் உடன், மூத்த குடிமகன் அல்லாத வசிக்கும் தனிநபருக்கு.',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'அலுவலர் நல்லெண்ணத்துடன் விளக்கப்பட்டதாக ஏற்கும் தொகைகள், சில மதிப்பீடுகள், சில பரிமாற்ற விலை (transfer pricing) சேர்ப்புகள் இதில் சேராது (பிரிவு 439(8)). இந்தப் பக்கம் முழு வேறுபாட்டையும் எடுக்கிறது; உண்மையான தொகையை ஆணை முடிவு செய்யும்.',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (வருமான வரிச் சட்டம், $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'வரி ஆண்டு $1 முதல் வருமான வரிச் சட்டம், 2025 பொருந்தும்; அதற்கு முந்தைய ஆண்டுகள் வருமான வரிச் சட்டம், 1961-இன் கீழேயே இருக்கும்.'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'அபராதம்: $1$2$3. தள்ளுபடி வழி: அதற்குப் பதில் $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'அபராதம்: $1$2$3. தள்ளுபடி வழி: கூடுதல் வரி இல்லை'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'அபராதம்: $1$2$3. தள்ளுபடி வழி மூடப்பட்டது'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1-க்குள் மதிப்பீட்டு அலுவலரிடம் விண்ணப்பியுங்கள் (வருமான வரிச் சட்டம், $3 பிரிவு $2).'),
    (r"^The last day to apply was " + D + r"\.$",
     'விண்ணப்பக் கடைசி நாள் $1 ஆக இருந்தது.'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'அபராதம், அந்த வரியில் $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'அபராதத்துக்குப் பதில் கூடுதல் வருமான வரி, அந்த வரியில் $1'),
    (r"^Last day to apply: " + D + r"$",
     'விண்ணப்பக் கடைசி நாள்: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'வருமான வரிச் சட்டம், 2025 பிரிவு 439: அபராதம் குறைவாகக் காட்டிய வருமானத்தின் மீது செலுத்த வேண்டிய வரியில் $1 (உட்பிரிவு (9)), தவறான தகவல் என்றால் $2 (உட்பிரிவுகள் (10), (11)).'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'பிரிவு 195(1)(b) வருமானம் பிரிவு 439(11)(g)-இன்படி தவறான தகவல்; இதை நிதிச் சட்டம், 2026 சேர்த்தது: கூடுதல் வருமான வரி $1. இங்கு அதன் வரி பிரிவு 195 விகிதத்தில், அதன் கூடுதல் கட்டணம் (surcharge), செஸ் உடன்.'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'வருமான வரிச் சட்டம், 1961 பிரிவு 270A-யிலும் இதே $1, $2 விகிதங்கள். இந்தப் பக்கத்தால் அந்த உரையைச் சரிபார்க்க முடியவில்லை; உங்கள் அபராத அறிவிப்புடன் விகிதத்தை ஒப்பிடுங்கள்.'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'பிரிவு 270AA, நிதிச் சட்டம், 2026 $1 முதல் மாற்றியபடி: அதே நிபந்தனைகள், பிரிவு 270A(9) தவறான தகவலுக்கு $2 கூடுதல் வருமான வரி.'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'புதிய பிரிவு 270AA $1 முதல் பொருந்தும். அதற்கு முன் கிடைத்த ஆணைக்கு எந்த உரை பொருந்தும் என்பதை ஒரு வரி நிபுணரிடம் கேளுங்கள்.'),
]
