"""Tamil page ta/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='வணிக வரம்புகள் மீட்டர்',
    title=f'வணிக வரம்புகள் மீட்டர்: தணிக்கை, புத்தகங்கள், GST, அனுமான வரி, தமிழில், {Y}' + f" | {C.SITE_NAME}",
    desc='இதுவரையிலான, எதிர்பார்க்கும் வரவுகளை உள்ளிடுங்கள்: அனுமான வரித் திட்டம், வரித் தணிக்கை, கணக்குப் புத்தகங்கள், GST பதிவு வரம்புகளுக்கு முன் எவ்வளவு இடம் மீதம்.',
    blurb='இந்த ஆண்டு உங்கள் வணிகம் எந்த வரம்புகளைத் தாண்டியது, எவ்வளவு இடம் மீதம்.',
    h1='வணிக வரம்புகள் மீட்டர்',
    lede='இந்த ஆண்டு இதுவரையிலான வரவுகளையும் ஆண்டின் மீதியில் எதிர்பார்க்கும் வரவுகளையும் உள்ளிடுங்கள். அனுமான வரித் திட்டம், வரித் தணிக்கை, கணக்குப் புத்தகங்கள், GST பதிவு வரம்புகளுக்கு முன் எவ்வளவு இடம் மீதம், எந்த வரம்புகளை ஏற்கனவே தாண்டிவிட்டீர்கள் என்று பாருங்கள்.',
    small=f'குடியுரிமை உள்ள தனிநபர் அல்லது HUF-க்கு, வரி ஆண்டு {Y}, புதிய முறையின் அடிப்படை விலக்குடன். எண்கள் வணிகம் அல்லது தொழிலுக்கு மட்டும்.' + " " + SHORT,
    secs=[('வரம்புகள்', [
        'அனுமான வரித் திட்டம் (பிரிவு 58): விற்றுமுதல் ₹2 கோடி வரை, அல்லது ரொக்கம் வரவுகளில் 5% அல்லது குறைவாக இருந்தால் ₹3 கோடி; பிரிவு 62(4) பட்டியல் தொழிலுக்கு ₹50 லட்சம் அல்லது ₹75 லட்சம்.',
        'வரித் தணிக்கை (பிரிவு 63): விற்றுமுதல் ₹1 கோடிக்கு மேல், அல்லது ரொக்க வரவுகளும் ரொக்கச் செலுத்துதல்களும் தலா 5% அல்லது குறைவாக இருந்தால் ₹10 கோடி; தொழிலில் ₹50 லட்சத்துக்கு மேல். திட்ட வரம்புக்குள் அனுமான லாபத்தை அறிவித்தால் தணிக்கை இல்லை.',
        'கணக்குப் புத்தகங்கள் (பிரிவு 62): முந்தைய மூன்று ஆண்டுகளில் ஏதேனும் ஒன்றில் வருமானம் ₹2,50,000 அல்லது விற்றுமுதல் ₹25 லட்சத்துக்கு மேல் இருந்தால்; பிரிவு 62(4) பட்டியல் தொழிலுக்கு எப்போதும்.',
        'GST பதிவு: பொருட்களுக்கு ₹40 லட்சம், சேவைகளுக்கு ₹20 லட்சத்துக்கு மேல் விற்றுமுதல், சில மாநிலங்களில் குறைவு. தாண்டிய 30 நாட்களுக்குள் பதிவு செய்யுங்கள்.',
    ]), ('மீட்டர் எப்படி வேலை செய்கிறது', [
        'ஆண்டுக்கான உங்கள் எண் = இதுவரை பெற்றது மற்றும் 31 மார்ச் 2027 வரை எதிர்பார்ப்பது; மீதமுள்ள இடம் என்பது ஒவ்வொரு வரம்பு வரையிலான இடைவெளி.',
        'அடிப்படை விலக்குக்கு மேல் வருமானத்துடன் அனுமான லாபத்தைவிடக் குறைவாக அறிவித்தால் இந்த ஆண்டே புத்தகங்களும் தணிக்கையும் தேவை (பிரிவு 58(3), 62(2)(c)).',
        'இது தகவல், ஆலோசனை அல்ல. விதிகள் வரித் தணிக்கை, கணக்குப் புத்தகங்கள், GST பதிவு சரிபார்ப்பிகளில் உள்ளவையே.',
    ])])

W = {}

E = {
    'Your business':
        'உங்கள் வணிகம்',
    'Your work':
        'உங்கள் வேலை',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'பிரிவு 62(4) பட்டியல்: சட்டம், மருத்துவம், பொறியியல், கட்டடக்கலை, கணக்கியல், தொழில்நுட்ப ஆலோசனை, உள் அலங்காரம், தகவல் தொழில்நுட்பம் (IT), நிறுவனச் செயலர்',
    'A business selling goods':
        'பொருட்கள் விற்கும் வணிகம்',
    'A business selling services':
        'சேவைகள் வழங்கும் வணிகம்',
    'A business selling goods and services':
        'பொருட்களும் சேவைகளும் உள்ள வணிகம்',
    'A profession on the section 62(4) list':
        'பிரிவு 62(4) பட்டியலில் உள்ள தொழில்',
    'Another profession or freelancing':
        'வேறு தொழில் அல்லது ஃப்ரீலான்சிங்',
    'Pick your state':
        'உங்கள் மாநிலத்தைத் தேர்ந்தெடுங்கள்',
    'Your state or union territory':
        'உங்கள் மாநிலம் அல்லது யூனியன் பிரதேசம்',
    'For the GST limit, which is lower in some states':
        'GST வரம்புக்காக; சில மாநிலங்களில் இது குறைவு',
    'Receipts for 2026-27':
        '2026-27 வரவுகள்',
    'Receipts so far':
        'இதுவரையிலான வரவுகள்',
    'Sales or fees since 1 April 2026':
        '1 ஏப்ரல் 2026 முதல் விற்பனை அல்லது கட்டணம்',
    'Expected for the rest of the year':
        'ஆண்டின் மீதியில் எதிர்பார்ப்பது',
    'Up to 31 March 2027':
        '31 மார்ச் 2027 வரை',
    'Share received in cash (%)':
        'ரொக்கமாகப் பெற்ற பங்கு (%)',
    'Cash, and cheques or drafts that are not account payee':
        'ரொக்கம், கணக்கில் மட்டும் செலுத்தும் வகை அல்லாத காசோலைகள் அல்லது டிராஃப்ட்கள்',
    'More than 5% of my payments are in cash':
        'என் செலுத்துதல்களில் 5%-க்கு மேல் ரொக்கமாக நடக்கின்றன',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'அப்போது தணிக்கை வரம்பு ₹10 கோடி அல்ல, ₹1 கோடி',
    'Profit and other income':
        'லாபமும் பிற வருமானமும்',
    'Profit you will declare for the year':
        'ஆண்டுக்கு நீங்கள் அறிவிக்கும் லாபம்',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'காலி: அனுமான லாபம் (6% அல்லது 8%, அல்லது 50%)',
    'Other income':
        'பிற வருமானம்',
    'Salary after the standard deduction, interest, rent and the rest':
        'நிலையான கழிவுக்குப் பின் சம்பளம், வட்டி, வாடகை போன்றவை',
    'I used the presumptive scheme in any of the last five years':
        'கடந்த ஐந்து ஆண்டுகளில் ஏதேனும் ஓர் ஆண்டில் அனுமான வரித் திட்டத்தைப் பயன்படுத்தினேன்',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'இப்போது குறைவாக அறிவித்தால் கணக்குப் புத்தகங்களும் தணிக்கையும் தேவை (பிரிவு 58(7), (8))',
    'Do you need a tax audit?':
        'உங்களுக்கு வரித் தணிக்கை (tax audit) தேவையா?',
    'Do you need books of account?':
        'நீங்கள் கணக்குப் புத்தகங்கள் வைக்க வேண்டுமா?',
    'Do you need GST registration?':
        'உங்களுக்கு GST பதிவு தேவையா?',
    'Presumptive tax':
        'அனுமான வரி',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'நீங்கள் குடியுரிமை உள்ள தனிநபர் அல்லது HUF, எண்கள் வணிகம் அல்லது தொழிலுக்கு மட்டும், அடிப்படை விலக்கு புதிய முறையினுடையது என்று எடுத்துக்கொள்ளப்பட்டது.',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'இந்த ஆண்டு இதுவரையிலான வரவுகளையும் ஆண்டின் மீதியில் எதிர்பார்க்கும் வரவுகளையும் உள்ளிடுங்கள்.',
    'Within':
        'வரம்புக்குள்',
    'Close: within 10%':
        'நெருக்கம்: 10%-க்குள்',
    'Crossed already: out of the scheme':
        'ஏற்கனவே தாண்டியது: திட்டத்துக்கு வெளியே',
    'Expected to cross: out of the scheme':
        'தாண்ட வாய்ப்பு: திட்டத்துக்கு வெளியே',
    'Audit needed':
        'தணிக்கை தேவை',
    'Audit probably needed':
        'தணிக்கை பெரும்பாலும் தேவை',
    'Over, but excused while you declare the presumptive profit':
        'தாண்டியது, ஆனால் அனுமான லாபத்தை அறிவிக்கும் வரை விலக்கு',
    'Always needed for a profession on the section 62(4) list':
        'பிரிவு 62(4) பட்டியலில் உள்ள தொழிலுக்கு எப்போதும் தேவை',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'பெரும்பாலும் தேவை: சட்டம் அனுமான வரித் திட்டத்துக்குத் தெளிவான விலக்கு தரவில்லை',
    'Crossed: books from 2027-28':
        'தாண்டியது: 2027-28 முதல் கணக்குப் புத்தகங்கள்',
    'Crossed: books probably needed from 2027-28':
        'தாண்டியது: 2027-28 முதல் கணக்குப் புத்தகங்கள் பெரும்பாலும் தேவை',
    'Enter your profit to check':
        'சரிபார்க்க உங்கள் லாபத்தை உள்ளிடுங்கள்',
    'Needed: you declare less than the presumptive profit':
        'தேவை: அனுமான லாபத்தைவிடக் குறைவாக அறிவிக்கிறீர்கள்',
    'Crossed already: register within 30 days':
        'ஏற்கனவே தாண்டியது: 30 நாட்களுக்குள் பதிவு செய்யுங்கள்',
    'Expected to cross: register within 30 days of crossing':
        'தாண்ட வாய்ப்பு: தாண்டிய 30 நாட்களுக்குள் பதிவு செய்யுங்கள்',
    'Not open to this work':
        'இந்த வேலைக்குப் பொருந்தாது',
    'Presumptive scheme (section 58)':
        'அனுமான வரித் திட்டம் (பிரிவு 58)',
    'Tax audit (section 63)':
        'வரித் தணிக்கை (பிரிவு 63)',
    'Books of account (section 62)':
        'கணக்குப் புத்தகங்கள் (பிரிவு 62)',
    'Books: turnover (section 62)':
        'புத்தகங்கள்: விற்றுமுதல் (பிரிவு 62)',
    'Books: income (section 62)':
        'புத்தகங்கள்: வருமானம் (பிரிவு 62)',
    'Books this year (section 62(2)(c))':
        'இந்த ஆண்டு புத்தகங்கள் (பிரிவு 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST பதிவு (CGST சட்டம் பிரிவு 22)',
    '<em>No</em> limit crossed':
        '<em>எந்த</em> வரம்பும் தாண்டப்படவில்லை',
    'Receipts for the year':
        'ஆண்டின் வரவுகள்',
    'Next limit':
        'அடுத்த வரம்பு',
    'Room left before it':
        'அதற்கு முன் மீதமுள்ள இடம்',
    'Limit':
        'வரம்பு',
    'Limit amount':
        'வரம்புத் தொகை',
    'Room left':
        'மீதமுள்ள இடம்',
    'Your figure':
        'உங்கள் எண்',
    'Status':
        'நிலை',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>இரண்டு விதமாகப் படிக்கப்படுகிறது.</b> அடிப்படை விலக்குக்கு மேல் வருமானத்துடன் அனுமான லாபத்தைவிடக் குறைவாக அறிவித்தால், நேரடியாகப் படித்தால் பிரிவு 58(3)-இன்படி புத்தகங்களும் தணிக்கையும் தேவை; கடந்த ஐந்து ஆண்டுகளில் திட்டத்தைப் பயன்படுத்தியவர்களுக்கு மட்டும் என்று சிலர் கருதுகின்றனர். ஒரு CA-விடம் கேளுங்கள்.',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>உங்கள் மாநிலத்தில் GST வரம்பு குறைவு.</b> இங்கே குறைந்த தொகை எடுக்கப்பட்டது; உங்கள் மாநில GST அலுவலகத்தில் உறுதி செய்யுங்கள்.',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>உங்கள் மாநிலத்தைத் தேர்ந்தெடுங்கள்.</b> சில மாநிலங்களில் GST வரம்பு குறைவு; அதுவரை பொது வரம்பு எடுக்கப்பட்டது.',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'மீதமுள்ள இடம் = வரம்பு கழித்தல் இந்த ஆண்டின் எண் (இதுவரையிலான, எதிர்பார்க்கும் வரவுகள்); கழித்தல் குறியுள்ள எண் என்றால் வரம்பைத் தாண்டிவிட்டீர்கள்.',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'இந்த ஆண்டு புத்தக வரம்பு ஏதேனும் தாண்டினால் அடுத்த மூன்று ஆண்டுகள் புத்தகங்கள் வைக்க வேண்டும் (பிரிவு 62(2)(a)); அனுமான லாபத்தைவிடக் குறைவாக அறிவித்தால் இந்த ஆண்டே (பிரிவு 62(2)(c)).',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST விற்றுமுதலில் உங்கள் PAN கீழ் இந்தியா முழுவதும் உள்ள ஒவ்வொரு விநியோகமும் கணக்கிடப்படும், விலக்கு பெற்றவையும் ஏற்றுமதியும் கூட; சில நிலைகளில் முதல் ரூபாயிலிருந்தே பதிவு தேவை, உதாரணமாக வேறு மாநிலத்துக்குப் பொருட்கள் விற்பது.',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'கணக்கில் மட்டும் செலுத்தும் வகை அல்லாத காசோலை அல்லது டிராஃப்ட் ரொக்கமாகக் கணக்கிடப்படும் (பிரிவு 58(9), 63(5)(b)).',
    'So far plus expected':
        'இதுவரை மற்றும் எதிர்பார்ப்பது',
    'Received in cash':
        'ரொக்கமாகப் பெற்றது',
    'Presumptive profit':
        'அனுமான லாபம்',
    '6% of receipts by bank or UPI, 8% of cash':
        'வங்கி அல்லது UPI மூலம் பெற்ற வரவுகளில் 6%, ரொக்கத்தில் 8%',
    'Profit for the year':
        'ஆண்டின் லாபம்',
    'As you entered':
        'நீங்கள் உள்ளிட்டபடி',
    'Taken as the presumptive profit':
        'அனுமான லாபம் எடுக்கப்பட்டது',
    'Total income':
        'மொத்த வருமானம்',
    'Profit plus other income':
        'லாபமும் பிற வருமானமும்',
    'Basic exemption':
        'அடிப்படை விலக்கு',
    'New regime':
        'புதிய முறை',
    'Result':
        'முடிவு',
    'No limit crossed':
        'எந்த வரம்பும் தாண்டப்படவில்லை',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3-இல் $1$2$4 வரம்புகள் தாண்டப்பட்டன'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 வரவுகள்: $1 (இதுவரை $2, எதிர்பார்ப்பது $3), $4 ரொக்கமாக.'),
    (r"^" + RATE + r" of receipts$",
     'வரவுகளில் $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27-இல் வணிக வரம்புகள்: $2-இல் $1 தாண்டப்பட்டன.'),
]
