"""Tamil page ta/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = 'பொதுவாக இப்படித்தான் நடக்கும்; உங்கள் முதலாளியின் சம்பளக் கணக்கு (payroll) வேறுபடலாம்.'

PAGE = dict(
    name='ஆண்டின் மீதிக்கான TDS',
    title=f"ஆண்டின் மீதிக்கான TDS: ஜனவரி முதல் மார்ச் சம்பளச் சீட்டு, தமிழில் | {C.SITE_NAME}",
    desc='ஆண்டுக்கான வரியையும் இதுவரை பிடித்த TDS-ஐயும் உள்ளிடுங்கள்: மார்ச் வரை மீதமுள்ள மாதங்களில் ஒவ்வொரு மாதமும் சம்பளத்திலிருந்து எவ்வளவு TDS பிடிக்கப்படும், நீங்கள் ஏற்கனவே அதிகமாகக் கட்டிவிட்டீர்களா.',
    blurb='மார்ச் வரை மீதமுள்ள மாதங்களில் உங்கள் சம்பளச் சீட்டிலிருந்து ஒவ்வொரு மாதமும் எவ்வளவு TDS பிடிக்கப்படும்.',
    h1='ஆண்டின் மீதிக்கான TDS',
    lede='ஆண்டுக்கான உங்கள் வரியையும், முதலாளி இதுவரை பிடித்த TDS-ஐயும் உள்ளிடுங்கள். சம்பளத்திலிருந்து இன்னும் எவ்வளவு வரி பிடிக்கப்பட வேண்டும், மார்ச் வரை மாதத்துக்கு அது எவ்வளவு, நீங்கள் ஏற்கனவே தேவைக்கு மேல் கட்டிவிட்டீர்களா என்று பாருங்கள்.',
    small=f"ஒரு முதலாளியிடமிருந்து சம்பளம் பெறும் குடியிருப்பாளருக்கு (resident), வரி ஆண்டு {Y}. மீதமுள்ள வரி மீதமுள்ள மாதங்களுக்குச் சமமாக, அருகிலுள்ள ரூபாய் வரை பிரிக்கப்பட்டுள்ளது; மீதமுள்ள ஓரிரு ரூபாய் கடைசி மாதத்துக்குப் போகும். பொதுவாக இப்படித்தான் நடக்கும்; உங்கள் முதலாளியின் சம்பளக் கணக்கு (payroll) வேறுபடலாம், எ.கா. போனஸ், தாமதமாகக் கொடுத்த அறிவிப்பு அல்லது ஏற்கப்படாத ஆதாரங்களுக்குப் பிறகு. " + SHORT,
    secs=[('இது எப்படி வேலை செய்கிறது', [
        'முதலாளி சம்பளம் கொடுக்கும்போது, ஆண்டின் மதிப்பிட்ட வருமானம், கழிவுகள், வரி முறை அடிப்படையில் TDS பிடிக்கிறார் (வருமான வரிச் சட்டம், 2025-இன் பிரிவு 392(1)).',
        'ஒவ்வொரு மாதமும் சம்பளப் பிரிவு முழு ஆண்டின் வரியைக் கணக்கிட்டு, இதுவரை பிடித்த TDS-ஐக் கழித்து, மீதியை மீதமுள்ள மாதங்களால் வகுக்கிறது. இந்தப் பக்கம் உங்கள் தொகைகளைக் கொண்டு இதையே செய்கிறது.',
        'இந்த மாதமும் கணக்கில் வரும்: ஜனவரியில் 3 மாதங்கள் மீதம் (ஜனவரி, பிப்ரவரி, மார்ச்), பிப்ரவரியில் 2, மார்ச்சில் 1. ஏப்ரல் முதல் டிசம்பர் வரை, இந்த மாதம் உட்பட மார்ச் வரையிலான மாதங்கள்: ஏப்ரலில் 12, டிசம்பரில் 4. தேதி இந்திய நேரப்படி.',
        'இதுவரையிலான TDS ஆண்டுக்கான வரியை விட அதிகமாக இருந்தால், சம்பளப் பிரிவு பொதுவாக இனி எதுவும் பிடிக்காது. அதிகமாகப் பிடித்த பணம் ரிட்டர்ன் தாக்கல் செய்யும்போது ரீஃபண்டாகத் திரும்ப வரும்.',
        'மாதங்கள் எதுவும் மீதமில்லை என்றால், மீதமுள்ள வரியை இந்த ஆண்டின் சம்பளத்திலிருந்து பிடிக்க முடியாது: ரிட்டர்ன் தாக்கல் செய்வதற்கு முன் நீங்களே கட்டுங்கள்.'])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        'இந்தத் தொகைகள் ஒரு இணைப்பிலிருந்து வந்தவை, எனவே சேமிக்கப்படவில்லை; நீங்கள் சேமித்த தொகைகள் மாற்றப்படவில்லை.',
    "Keep these": 'இவற்றை வைத்துக்கொள்',
    "March": 'மார்ச்', "Information, not advice.": 'இது தகவல், ஆலோசனை அல்ல.',
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": 'உங்கள் வரியும் TDS-உம்',
    "Tax for the year, estimated": 'ஆண்டுக்கான வரி, மதிப்பீடு',
    "TDS deducted so far": 'இதுவரை பிடித்த TDS',
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        'ஏப்ரல் முதல் உங்கள் சம்பளச் சீட்டுகளில் உள்ள TDS-ஐக் கூட்டுங்கள், அல்லது கடைசிச் சம்பளச் சீட்டிலிருந்து பாருங்கள்',
    "Months left, this month included": 'மீதமுள்ள மாதங்கள், இந்த மாதம் உட்பட',
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        'காலியாக விட்டால் இந்தியாவின் இன்றைய தேதியிலிருந்து கணக்கிடப்படும்: ஜனவரி 3, பிப்ரவரி 2, மார்ச் 1; ஏப்ரல் முதல் டிசம்பர் வரை, இந்த மாதம் உட்பட மார்ச் வரையிலான மாதங்கள்',
    "Your TDS to March": 'மார்ச் வரை உங்கள் TDS',
    "Enter your tax for the year to see the months left.": 'மீதமுள்ள மாதங்களைப் பார்க்க ஆண்டுக்கான உங்கள் வரியை உள்ளிடுங்கள்.',
    "Check your figures": 'உங்கள் தொகைகளைச் சரிபாருங்கள்',
    "The tax for the year and the TDS so far can’t be below zero.": 'ஆண்டுக்கான வரியும் இதுவரையிலான TDS-உம் பூஜ்ஜியத்துக்குக் கீழ் இருக்க முடியாது.',
    "Check the months left": 'மீதமுள்ள மாதங்களைச் சரிபாருங்கள்',
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        'மீதமுள்ள மாதங்கள் 0 முதல் 12 வரையிலான முழு எண். இந்தியாவின் இன்றைய தேதியிலிருந்து கணக்கிட காலியாக விடுங்கள்.',
    "No months are left in this tax year": 'இந்த வரி ஆண்டில் மாதங்கள் எதுவும் மீதமில்லை',
    "The TDS so far matches the tax for the year.": 'இதுவரையிலான TDS ஆண்டுக்கான வரிக்குச் சமம்.',
    "No more TDS is needed": 'இனி TDS தேவையில்லை', "Nothing to deduct": 'பிடிக்க எதுவும் இல்லை',
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        'ஆண்டுக்கான அதன் சொந்தக் கணக்கு அதிகமாக இருந்தால் உங்கள் முதலாளி இன்னும் பிடிக்கலாம். அது அதிகம் என்று நினைத்தால், சம்பளப் பிரிவிடம் (payroll) அவர்களின் கணக்கைக் கேளுங்கள்.',
    "Tax for the year": 'ஆண்டுக்கான வரி', "Paid over the tax for the year": 'ஆண்டுக்கான வரியை விட அதிகமாகக் கட்டியது',
    "Tax left": 'மீதமுள்ள வரி', "Months left": 'மீதமுள்ள மாதங்கள்', "TDS each month from now": 'இனி ஒவ்வொரு மாதமும் TDS',
    "In March, with the rupees left over": 'மார்ச்சில், மீதமுள்ள ரூபாய்களுடன்', "Average a month so far": 'இதுவரை மாதச் சராசரி',
    "Refund when you file, on these figures": 'இந்தத் தொகைகளின்படி, தாக்கல் செய்யும்போது ரீஃபண்ட்',
    "As you entered": 'நீங்கள் உள்ளிட்டபடி', "Less TDS so far": 'கழிக்க: இதுவரையிலான TDS', "Paid over": 'அதிகமாகக் கட்டியது',
    "TDS so far minus the tax for the year": 'இதுவரையிலான TDS கழித்தல் ஆண்டுக்கான வரி',
    "Tax for the year minus TDS so far": 'ஆண்டுக்கான வரி கழித்தல் இதுவரையிலான TDS',
    "Each month": 'ஒவ்வொரு மாதமும்', "Average so far": 'இதுவரை சராசரி', "Each month from now": 'இனி ஒவ்வொரு மாதமும்',
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        'இது தகவல், ஆலோசனை அல்ல. சமமாகப் பிரிப்பது வழக்கமான சம்பளக் கணக்கு முறை; உங்கள் முதலாளி இறுதி TDS-ஐத் தன் சொந்தப் பதிவுகள், ஏற்றுக்கொண்ட ஆதாரங்கள், போனஸ் ஏதும் இருந்தால் அதை வைத்துக் கணக்கிடுகிறார்.',
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        'மீதமுள்ள மாதங்கள், இந்த மாதம் உட்பட: ஜனவரி 3, பிப்ரவரி 2, மார்ச் 1; ஏப்ரல் முதல் டிசம்பர் வரை, மார்ச் வரையிலான மாதங்கள். அருகிலுள்ள ரூபாய்க்கு முழுமையாக்கப்பட்டது; கடைசி மாதம் மீதமுள்ளதை எடுத்துக்கொள்கிறது.',
    "I worked out my TDS for the rest of the year.": 'ஆண்டின் மீதிக்கான என் TDS-ஐக் கணக்கிட்டேன்.',
    "Cut the tax before 31 March": 'மார்ச் 31-க்கு முன் வரியைக் குறையுங்கள்',
    "Check your declaration and proofs": 'உங்கள் அறிவிப்பையும் ஆதாரங்களையும் சரிபாருங்கள்',
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", '$1 முதல் மார்ச் வரை'),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", 'வரி ஆண்டு $1-க்கான உங்கள் முழு வரி, செஸ் உட்பட'),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     'ஆண்டுக்கான உங்கள் வரி தெரியாதா? $1வருமான வரி கால்குலேட்டரில்$2 கணக்கிட்டுத் திரும்ப வாருங்கள்.'),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     'இன்னும் $1 வரி கட்ட வேண்டும். இனி அது இந்த ஆண்டின் சம்பளத்திலிருந்து பிடிக்கப்பட முடியாது: ரிட்டர்ன் தாக்கல் செய்வதற்கு முன் நீங்களே கட்டுங்கள்.'),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     'ஆண்டுக்கான வரியை விட $1 அதிகமாகக் கட்டியுள்ளீர்கள். ரிட்டர்ன் தாக்கல் செய்யும்போது அது ரீஃபண்டாகத் திரும்ப வரும்.'),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", 'இனி TDS இல்லை: நீங்கள் <em>$1</em> அதிகமாகக் கட்டியுள்ளீர்கள்'),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     'இதுவரையிலான TDS ஆண்டுக்கான வரியை விட அதிகம், எனவே சம்பளப் பிரிவு பொதுவாக $1 இனி எதுவும் பிடிக்காது. கூடுதலான $2 ரிட்டர்ன் தாக்கல் செய்யும்போது ரீஃபண்டாகத் திரும்ப வரும். பொதுவாக இப்படித்தான் நடக்கும்; உங்கள் முதலாளியின் சம்பளக் கணக்கு (payroll) வேறுபடலாம்.' + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     'இதுவரையிலான TDS ஏற்கனவே ஆண்டுக்கான வரியை ஈடுசெய்கிறது, எனவே சம்பளப் பிரிவு பொதுவாக $1 எதுவும் பிடிக்காது. ' + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", 'ஆண்டுக்கு வரி இல்லாததால், $1 பிடிக்க TDS இல்லை.'),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", '$2, மாதம் சுமார் <em>$1</em> TDS'),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", 'மார்ச்சில் மாதம் சுமார் <em>$1</em> TDS'),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     'மீதமுள்ள வரி $1, $2-க்குச் சமமாகப் பிரிக்கப்பட்டு, மார்ச்சில் $3. ' + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", 'மீதமுள்ள வரி $1, $2-க்குச் சமமாகப் பிரிக்கப்பட்டது. ' + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     '<b>முன்பை விட அதிகம்:</b> இதுவரையிலான உங்கள் சராசரியான $2-ஐ ($4-இல் $3) விட மாதம் $1 அதிகம்.'),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     '<b>முன்பை விடக் குறைவு:</b> இதுவரையிலான உங்கள் சராசரியான $2-ஐ ($4-இல் $3) விட மாதம் $1 குறைவு.'),
    (r"^The same as your average so far of " + A + r" a month\.$", 'இதுவரையிலான உங்கள் சராசரியான மாதம் $1-க்குச் சமம்.'),
    (r"^" + _N + r" as you entered$", '$1, நீங்கள் உள்ளிட்டபடி'),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", '$1, இந்தியாவின் இன்றைய தேதியிலிருந்து ($2)'),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", '$1 ÷ $2, அருகிலுள்ள ரூபாய்க்கு முழுமையாக்கப்பட்டது'),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", '$1 என் TDS: மாதம் சுமார் $2.'),
]
