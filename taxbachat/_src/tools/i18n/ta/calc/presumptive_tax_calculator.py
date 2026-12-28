"""Tamil page ta/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name='அனுமான வரி (presumptive tax) கால்குலேட்டர்',
    title=f"அனுமான வரி கால்குலேட்டர்: 44AD, 44ADA, 44AE, தமிழில், {Y} | {C.SITE_NAME}",
    desc='சிறு வணிகம், தொழில் அல்லது சரக்கு வாகனங்களின் வரவுகளை உள்ளிடுங்கள்: 44AD, 44ADA அல்லது 44AE-இல் எடுத்துக்கொள்ளப்படும் லாபம், இரண்டு முறைகளிலும் வரி, உண்மையான லாபத்துடன் ஒப்பீடு.',
    blurb='44AD, 44ADA அல்லது 44AE-இல் எடுத்துக்கொள்ளப்படும் லாபம், இரண்டு முறைகளிலும் வரி.',
    h1='அனுமான வரி (presumptive tax) கால்குலேட்டர்',
    lede='சிறு வணிகர்கள், பட்டியலில் உள்ள தொழில் நிபுணர்கள், 10 வரை சரக்கு வாகனங்களின் உரிமையாளர்கள் கணக்குப் புத்தகங்கள் வைப்பதற்குப் பதிலாக, தங்கள் வரவுகளின் ஒரு நிலையான பங்கின் மீது வரி கட்டலாம். உங்கள் வரவுகளை உள்ளிட்டு, சட்டம் எவ்வளவு லாபம் என்று எடுத்துக்கொள்கிறது, இரண்டு முறைகளிலும் உங்கள் வரி எவ்வளவு, உண்மையான லாபத்தை அறிவித்தால் வரி குறையுமா என்று பாருங்கள்.',
    small=f"ஒரு தனிநபருக்கு (individual), வரி ஆண்டு {Y}-இன் வரவுகளுடன். வணிக நஷ்டம் சம்பளத்திலிருந்து கழிக்கப்படவில்லை. " + SHORT,
    secs=[('அனுமான வரி எப்படி வேலை செய்கிறது', [
        'கணக்குப் புத்தகங்களிலிருந்து லாபம் கணக்கிடுவதற்குப் பதிலாக, வரவுகளின் ஒரு நிலையான பங்கை லாபமாக அறிவிக்கிறீர்கள்: வணிகத்தில் 6% அல்லது 8%, தொழிலில் 50%, அல்லது ஒவ்வொரு சரக்கு வாகனத்துக்கும் மாதம் ஒரு நிலையான தொகை. செலவுகளும் தேய்மானமும் (depreciation) ஏற்கனவே கணக்கில் எடுக்கப்பட்டவை.',
        'வணிகம்: வங்கி, UPI அல்லது கார்டு மூலம் வந்த தொகையில் 6%, மீதியில் (ரொக்கம்) 8%. வரம்பு ₹2 கோடி, அல்லது ரொக்கம் 5% அல்லது குறைவாக இருந்தால் ₹3 கோடி.',
        'தொழில் (மருத்துவர், வழக்கறிஞர், பொறியாளர், கட்டடக் கலைஞர், கணக்காளர் போன்றோர்): வரவுகளில் 50%. வரம்பு ₹50 லட்சம், அல்லது ரொக்கம் 5% அல்லது குறைவாக இருந்தால் ₹75 லட்சம்.',
        'சரக்கு வாகனங்கள்: 12,000 கிலோவுக்கு மேல் எடையுள்ள வாகனத்துக்கு ஒவ்வொரு டன்னுக்கும் மாதம் ₹1,000, மற்ற ஒவ்வொரு வாகனத்துக்கும் மாதம் ₹7,500. ஆண்டில் எப்போதும் 10-க்கு மேல் இருக்கக்கூடாது.',
        'இந்த லாபம் உங்கள் சம்பளம், பிற வருமானத்துடன் சேர்ந்து அடுக்கு விகிதங்களில் வரிக்குட்பட்டது. வருமான வரிச் சட்டம், 2025-இல் மூன்று திட்டங்களும் இப்போது பிரிவு 58-இல் உள்ளன.']),
          ('கவனிக்க', [
        'வணிகம் அல்லது தொழிலுக்கு அனுமான வரி உள்ளவர்கள் முழு முன்கூட்டிய வரியையும் 15 மார்ச் 2027-க்குள் ஒரே தவணையில் கட்டலாம்; சரக்கு வாகனங்கள் உள்ளவர்கள் நான்கு தவணைகளில் கட்டுகிறார்கள்.',
        'எடுத்துக்கொள்ளப்பட்ட லாபத்தை விடக் குறைவாக அறிவித்து, மொத்த வருமானம் அடிப்படை விலக்குக்கு மேல் இருந்தால், கணக்குப் புத்தகங்களும் வரித் தணிக்கையும் (tax audit) தேவை (பிரிவு 58(3)).',
        'வணிக வருமானம் இருந்தால், உரிய நேரத்தில் தாக்கல் செய்த ரிட்டர்னில் பழைய முறையைத் தேர்ந்தெடுக்காவிட்டால் புதிய முறையில் இருப்பீர்கள்; புதிய முறைக்குத் திரும்புவது ஒருமுறை மட்டுமே முடியும்.',
        'குடியிருப்பாளர் அல்லாதவர்கள் (non-resident) வணிகம், தொழிலுக்கான திட்டத்தைப் பயன்படுத்த முடியாது; LLP-களும் கம்பெனிகளும் கூட முடியாது.'])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": 'அனுமான லாபம்', "your actual profit": 'உங்கள் உண்மையான லாபம்',
    "not change your tax": 'உங்கள் வரி மாறாது', "5% or less": '5% அல்லது குறைவு', "more than 5%": '5%-க்கு மேல்',
    "business": 'வணிகம்', "profession": 'தொழில்', "goods vehicles": 'சரக்கு வாகனங்கள்', ", salary": ', சம்பளம்', ", other income": ', பிற வருமானம்',
}

E = {
    # shared by the three pages
    "Tax with cess": 'செஸ் உடன் வரி', "new regime": 'புதிய முறை', "old regime": 'பழைய முறை',
    "Step": 'படி', "How": 'எப்படி', "Share": 'பங்கு', "All of it": 'முழுவதும்', "Advance tax": 'முன்கூட்டிய வரி',
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": 'உங்கள் வேலை', "What you do": 'நீங்கள் என்ன செய்கிறீர்கள்',
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        'தொழில் (profession): மருத்துவர்கள், வழக்கறிஞர்கள், பொறியாளர்கள், கட்டடக் கலைஞர்கள், கணக்காளர்கள், தொழில்நுட்ப ஆலோசகர்கள், உள் அலங்கார வடிவமைப்பாளர்கள், IT நிபுணர்கள், திரைப்படக் கலைஞர்கள், கம்பெனி செயலாளர்கள்',
    "Business": 'வணிகம்', "Profession": 'தொழில்', "Vehicles": 'வாகனங்கள்',
    "Receipts for tax year 2026-27": 'வரி ஆண்டு 2026-27-க்கான வரவுகள்',
    "Received by bank, UPI or card": 'வங்கி, UPI அல்லது கார்டு மூலம் பெற்றது',
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        'வங்கிப் பரிமாற்றம், UPI, கார்டுகள், கணக்கில் மட்டும் செலுத்தும் (account-payee) காசோலைகள், ஆண்டுக்குள் அல்லது ரிட்டர்ன் கடைசி தேதிக்குள் பெற்றவை',
    "Received in cash": 'ரொக்கமாகப் பெற்றது',
    "Cash, and cheques or drafts that aren’t account payee": 'ரொக்கம், கணக்கில் மட்டும் செலுத்தும் வகை அல்லாத காசோலைகள் அல்லது டிராஃப்ட்கள்',
    "Your goods vehicles": 'உங்கள் சரக்கு வாகனங்கள்',
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        'நீங்கள் சொந்தமாக வைத்திருக்கும், வாடகைக்கு அல்லது குத்தகைக்கு விடும் லாரிகள், டெம்போக்கள், பிற சரக்கு வாகனங்கள். டாக்சிகள், பேருந்துகள் அல்ல.',
    "Vehicle": 'வாகனம்', "Type": 'வகை', "Weight": 'எடை', "Profit taken": 'எடுத்துக்கொள்ளப்பட்ட லாபம்',
    "Gross vehicle weight on the registration certificate": 'பதிவுச் சான்றிதழில் உள்ள மொத்த வாகன எடை',
    "Over 12,000 kg": '12,000 கிலோவுக்கு மேல்', "12,000 kg or less": '12,000 கிலோ அல்லது குறைவு',
    "Gross vehicle weight in tonnes": 'மொத்த வாகன எடை, டன்களில்',
    "Heavy vehicles only, for example 16.2": 'கனரக வாகனங்கள் மட்டும், எ.கா. 16.2',
    "Months you owned it in 2026-27": '2026-27-இல் நீங்கள் வைத்திருந்த மாதங்கள்',
    "A part of a month counts as a whole month": 'மாதத்தின் ஒரு பகுதியும் முழு மாதமாகக் கணக்கிடப்படும்',
    "Add a vehicle": 'ஒரு வாகனத்தைச் சேர்க்கவும்',
    "Your actual profit": 'உங்கள் உண்மையான லாபம்',
    "Profit from your books, if you keep them": 'நீங்கள் கணக்குப் புத்தகங்கள் வைத்திருந்தால், அவற்றின்படி லாபம்',
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        'வரவுகளிலிருந்து உண்மையான வணிகச் செலவுகளைக் கழித்தது. நஷ்டம் என்றால் எதிர்மறை எண். தெரியாவிட்டால் காலியாக விடுங்கள்',
    "Your other income, deductions and tax paid": 'உங்கள் பிற வருமானம், கழிவுகள், கட்டிய வரி',
    "Salary for the year": 'ஆண்டுச் சம்பளம்',
    "Gross salary, before the standard deduction": 'மொத்த சம்பளம், நிலையான கழிவுக்கு முன்',
    "Interest, rent after its 30% deduction, and the rest": 'வட்டி, 30% கழிவுக்குப் பிறகான வாடகை, மற்றவை',
    "Deductions, old regime only": 'கழிவுகள், பழைய முறையில் மட்டும்',
    "80C, 80D and the rest": '80C, 80D மற்றும் பிற',
    "80C, 80D and the rest (now sections 123 to 154)": '80C, 80D மற்றும் பிற (இப்போது பிரிவுகள் 123 முதல் 154)',  # R62 section numbers: add-only
    "TDS and advance tax already paid": 'ஏற்கனவே கட்டிய TDS, முன்கூட்டிய வரி',
    "From your AIS or Form 26AS": 'உங்கள் AIS அல்லது Form 26AS-இலிருந்து',
    "Do you need a tax audit?": 'உங்களுக்கு வரித் தணிக்கை (tax audit) தேவையா?',
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        'ஒவ்வொரு சரக்கு வாகனத்தையும் சேர்க்கவும்: அதன் வகை, எடை, 2026-27-இல் நீங்கள் வைத்திருந்த மாதங்கள்.',
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        '2026-27-க்கான உங்கள் விற்றுமுதலை உள்ளிடுங்கள்: வங்கி, UPI அல்லது கார்டு மூலமும், ரொக்கமாகவும் வந்தது.',
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        '2026-27-க்கான உங்கள் கட்டணங்களை உள்ளிடுங்கள்: வங்கி, UPI அல்லது கார்டு மூலமும், ரொக்கமாகவும் வந்தது.',
    "Limit for presumptive tax": "வரம்பு (presumptive tax)", "Presumptive profit": 'அனுமான லாபம்', "No turnover limit for goods vehicles": 'சரக்கு வாகனங்களுக்கு விற்றுமுதல் வரம்பு இல்லை',
    "Up to 12 tonnes": '12 டன் வரை', "Up to 10 vehicles at any time.": 'எந்த நேரத்திலும் 10 வாகனங்கள் வரை.',
    "Not a heavy vehicle.": 'கனரக வாகனம் அல்ல.',
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        '12 டன் அல்லது குறைவான மொத்த எடையுள்ள வாகனம் மாதம் ₹7,500 என எடுத்துக்கொள்ளப்படும், எனவே அதுவே பயன்படுத்தப்படுகிறது.',
    "A year has 12 months, so months above 12 are left out.": 'ஓர் ஆண்டுக்கு 12 மாதங்கள், எனவே 12-க்கு மேலான மாதங்கள் விடப்படுகின்றன.',
    "Turnover": 'விற்றுமுதல்', "Gross receipts": 'மொத்த வரவுகள்',
    "6% of what came in by bank, UPI or card": 'வங்கி, UPI அல்லது கார்டு மூலம் வந்ததில் 6%',
    "8% of what came in cash": 'ரொக்கமாக வந்ததில் 8%', "The two added together": 'இரண்டும் சேர்த்து',
    "Presumptive tax isn’t open to you": 'அனுமான வரி உங்களுக்குப் பொருந்தாது',
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        'வணிகம் அல்லது தொழிலுக்கான திட்டங்கள் குடியிருப்பாளர்களுக்கு (resident) மட்டுமே; குடியிருப்பாளர் அல்லாதவர்கள் கணக்குப் புத்தகங்களின் உண்மையான லாபத்துக்கு வரி கட்டுகிறார்கள்.',
    "Keep books instead.": 'அதற்குப் பதிலாகக் கணக்குப் புத்தகங்களை வையுங்கள்.',
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        'உங்கள் லாபம் உங்கள் கணக்குகள் காட்டுவது. வரித் தணிக்கையும் தேவையா என்று CA-விடம் கேளுங்கள்.',
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        'உங்கள் லாபம் உங்கள் கணக்குகள் காட்டுவது. விற்றுமுதல் ₹1 கோடிக்கு மேல் இருந்தால், அல்லது ரொக்க வரவுகளும் செலவுகளும் தனித்தனியாக 5% அல்லது குறைவாக இருக்கும்போது ₹10 கோடிக்கு மேல் இருந்தால், வரித் தணிக்கை தேவை: வரித் தணிக்கைச் சரிபார்ப்பில் பாருங்கள்.',
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        'உங்கள் லாபம் உங்கள் கணக்குகள் காட்டுவது; ₹50 லட்சத்துக்கு மேல் வரவுகள் இருந்தால் வரித் தணிக்கை தேவை.',
    "Enter your actual profit to see the tax on it.": 'அதற்கான வரியைப் பார்க்க உங்கள் உண்மையான லாபத்தை உள்ளிடுங்கள்.',
    "TDS and advance tax paid": 'கட்டிய TDS, முன்கூட்டிய வரி', "Advance tax still to pay": 'இன்னும் கட்ட வேண்டிய முன்கூட்டிய வரி',
    "Tax still to pay, no advance tax needed": 'இன்னும் கட்ட வேண்டிய வரி, முன்கூட்டிய வரி தேவையில்லை',
    "Less TDS and advance tax paid": 'கழிக்க: கட்டிய TDS, முன்கூட்டிய வரி',
    "Advance tax to pay": 'கட்ட வேண்டிய முன்கூட்டிய வரி', "Left to pay with your return": 'ரிட்டர்னுடன் கட்ட மீதமிருப்பது',
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": 'அனுமான வரிக்கு 15 மார்ச் 2027-க்குள் கட்டியிருக்க வேண்டும்; குறைவாகக் கட்டினால் வட்டி வரலாம்',
    "All by 15 March 2027 on presumptive tax": 'அனுமான வரிக்கு முழுவதும் 15 மார்ச் 2027-க்குள்',
    "15%, 45%, 75% and 100% by 15 June, September, December and March": 'ஜூன், செப்டம்பர், டிசம்பர், மார்ச் 15-க்குள் முறையே 15%, 45%, 75%, 100%',
    "Under ₹10,000, so no advance tax": '₹10,000-க்குக் கீழ், எனவே முன்கூட்டிய வரி இல்லை',
    "TDS is more than the tax": 'TDS வரியை விட அதிகம்',
    "The old regime costs less.": 'பழைய முறையில் வரி குறைவு.',
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        'வணிக வருமானம் இருந்தால், கடைசி தேதிக்குள் தாக்கல் செய்த ரிட்டர்னில் பழைய முறையைத் தேர்ந்தெடுக்காவிட்டால் நீங்கள் புதிய முறையில் இருப்பீர்கள் (பழைய விதிகளில் Form 10-IEA; இப்போது தேர்வு ரிட்டர்னிலேயே); புதிய முறைக்கு ஒருமுறை மட்டுமே திரும்ப வர முடியும்.',
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        'தாமதமாகக் கட்டிய முன்கூட்டிய வரிக்கு 1% வட்டி; மார்ச் 31-க்குப் பிறகு நீங்கள் கட்டும் வரை மாதம் 1% வட்டி.',
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", 'வாகனம் $1'),
    (r"^Vehicle (\d+), heavy$", 'வாகனம் $1, கனரகம்'),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", 'வாகனம் $1, கனரகம், $2 டன்'),
    (r"^Vehicle (\d+), not heavy$", 'வாகனம் $1, கனரகம் அல்ல'),
    (r"^([\d.]+) tonnes$", '$1 டன்'),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", '₹1,000 × $1 டன் × $2 $3'),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", '$2-இல் வாகனம் $1-ஐ நீங்கள் வைத்திருந்த மாதங்களை உள்ளிடுங்கள்.'),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", 'வாகனம் $1-இன் மொத்த வாகன எடையை டன்களில் உள்ளிடுங்கள்.'),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     'ஆண்டின் எந்த நேரத்திலும் 10 அல்லது குறைவான வாகனங்கள் வைத்திருப்பவர்களுக்கு மட்டுமே இந்தத் திட்டம். ஒரே நேரத்தில் 10-க்கு மேல் இல்லாதிருந்தால் இந்த $1 வாகனங்கள் சரி.'),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     'நீங்கள் $1 சரக்கு வாகனங்களைப் பட்டியலிட்டீர்கள். ஆண்டின் எந்த நேரத்திலும் 10 அல்லது குறைவாக வைத்திருப்பவர்களுக்கு மட்டுமே இந்தத் திட்டம், எனவே ஒரே நேரத்தில் 10-க்கு மேல் இருந்திருந்தால் அது பொருந்தாது.'),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", 'அதில் ரொக்கம் $1, $2, எனவே வரம்பு $3'),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", '$1-இல் 50%'),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", 'உங்கள் விற்றுமுதல் $1, $2 வரம்பை விட அதிகம்.'),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     'உங்கள் விற்றுமுதல் $1, $2 வரம்பை விட அதிகம்; 5%-க்கு மேல் ரொக்கமாக வந்ததால் இந்த வரம்பு பொருந்தும்.'),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", 'உங்கள் வரவுகள் $1, $2 வரம்பை விட அதிகம்.'),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     'உங்கள் வரவுகள் $1, $2 வரம்பை விட அதிகம்; 5%-க்கு மேல் ரொக்கமாக வந்ததால் இந்த வரம்பு பொருந்தும்.'),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", '$1-க்கு அனுமான வரி எனக்குப் பொருந்தாது.'),
    (r"^Your tax: <em>" + A + r"</em>$", 'உங்கள் வரி: <em>$1</em>'),
    (r"^Your tax: " + A + r"$", 'உங்கள் வரி: $1'),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     '$1 $2 மீது, $3 முறையில்; இது $5 முறையை விட $4 குறைவு.'),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", '$1 $2 மீது, இரண்டு முறைகளிலும் ஒன்றே.'),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", '$1 $2 மீது. எந்த முறையிலும் வரி இல்லை.'),
    (r"^Tax, (new|old) regime$", 'வரி, $1 முறை'),
    (r"^Tax in the (new|old) regime$", '$1 முறையில் வரி'),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", 'உங்கள் $1 லாபம்$2$3, அடுக்கு விகிதங்களில்'),
    (r"^Your books show less: " + A + r"\.$", 'உங்கள் கணக்குப் புத்தகங்கள் குறைவாகக் காட்டுகின்றன: $1.'),
    (r"^cut your tax by " + A + r"$", 'உங்கள் வரி $1 குறையும்'),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     'உங்கள் மொத்த வருமானம் $1, $2 அடிப்படை விலக்கு வரம்புக்கு மேல் இருப்பதால், கணக்குப் புத்தகங்கள் வைத்து வரித் தணிக்கையும் செய்ய வேண்டியிருக்கும் (பிரிவு 58(3))'),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     'கணக்குப் புத்தகங்கள் வைக்க வேண்டியிருக்கும்; உங்கள் மொத்த வருமானம் $1 அடிப்படை விலக்குக்குள் இருப்பதால் தணிக்கை தேவையில்லை'),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     '$1-க்குப் பதிலாக அதை அறிவித்தால் $2, ஆனால் $3. கடந்த ஐந்து ஆண்டுகளில் ஏதாவது ஓர் ஆண்டில் திட்டத்தைப் பயன்படுத்தியிருந்தால், அடுத்த ஐந்து ஆண்டுகளுக்கும் அதைப் பயன்படுத்த முடியாது.'),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", '$1-க்குப் பதிலாக அதை அறிவித்தால் $2, ஆனால் $3.'),
    (r"^Your books show more: " + A + r"\.$", 'உங்கள் கணக்குப் புத்தகங்கள் அதிகமாகக் காட்டுகின்றன: $1.'),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     'நீங்கள் உண்மையில் எவ்வளவு சம்பாதித்தாலும் திட்டம் $1-ஐ உங்கள் லாபமாக எடுக்கிறது; விரும்பினால் அதிகமாக அறிவிக்கலாம்.'),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", '$1-க்குள்: $2, $3'),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", '$1-க்குள்'),
    (r"^(\d+%) in all$", 'மொத்தம் $1'),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", '$1-க்குள்'),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     'தாமதம்: கடைசி தேதி கடந்துவிட்டது; $1 வரை தாமத ரிட்டர்ன் தாக்கல் செய்யலாம், ₹1,000 கட்டணத்துடன், அல்லது வருமானம் ₹5 லட்சத்துக்கு மேல் இருந்தால் ₹5,000'),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     'குறைந்தது $1 அறிவிக்கும் வரை கணக்குப் புத்தகங்களோ தணிக்கையோ தேவையில்லை. $2'),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", 'கணக்குப் புத்தகங்களோ தணிக்கையோ தேவையில்லை. $1'),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     'உங்கள் மொத்த வருமானம் $1 வரை இருந்து, குறுகிய கால மூலதன ஆதாயங்கள் இல்லாமல், இரண்டுக்கு மேல் வீட்டுச் சொத்துகள் இல்லாமல், $2-க்கு மேல் விவசாய வருமானம் இல்லாமல் இருந்தால் ITR-4 (Sugam) தாக்கல் செய்யுங்கள் (மற்ற தடைகளை $3ITR படிவத் தேடல்$4 சரிபார்க்கும்); இல்லையெனில் ITR-3, $5.'),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     'விற்றுமுதல் ₹20 லட்சத்துக்கு மேல்: GST பதிவு தேவையா என்று $1GST பதிவுச் சரிபார்ப்பில்$2 பாருங்கள்.'),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     'விற்றுமுதல் ₹10 லட்சத்துக்கு மேல்: மணிப்பூர், மிசோரம், நாகாலாந்து, திரிபுராவில் சேவை வழங்கும் வணிகத்துக்கு ₹10 லட்சத்திலிருந்தே GST பதிவு தேவை; $1GST பதிவுச் சரிபார்ப்பில்$2 பாருங்கள்.'),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     '$1-க்கான என் அனுமான லாபம் $2. என் வருமான வரி: $4 முறையில் $3.'),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", 'என் வருமான வரி: $2 முறையில் $1.'),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "கடை, வியாபாரம், பட்டறை, உணவுக் கடை அல்லது ஒப்பந்த வேலை: வணிகம் என்பதைத் தேர்ந்தெடுக்கவும். உங்கள் சொந்த லாரி அல்லது டெம்போ: வாகனங்கள் என்பதைத் தேர்ந்தெடுக்கவும்.",
})
