"""Tamil page ta/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name='எந்த ஆண்டு? வரி ஆண்டும் மதிப்பீட்டு ஆண்டும்',
    title=f"எந்த ஆண்டு? வரி ஆண்டு, நிதியாண்டு, மதிப்பீட்டு ஆண்டு (AY), தமிழில் | {C.SITE_NAME}",
    desc='ஒரு தேதியையோ நிதியாண்டையோ உள்ளிடுங்கள்: அந்த வருமானம் எந்த ஆண்டுக்குரியது, அதன் பழைய மதிப்பீட்டு ஆண்டு (AY) என்ன, எந்த வருமான வரிச் சட்டம் பொருந்தும்.',
    blurb='தேதியிலிருந்து நிதியாண்டு, பழைய மதிப்பீட்டு ஆண்டு (AY), பொருந்தும் சட்டம்.',
    h1='எந்த ஆண்டு? வரி ஆண்டும் மதிப்பீட்டு ஆண்டும்',
    lede='வருமானம் வந்த தேதியையோ ஒரு நிதியாண்டையோ உள்ளிடுங்கள். வருமானம் எந்த ஆண்டுக்குரியது, அதன் பழைய மதிப்பீட்டு ஆண்டு (assessment year) இருந்தால் என்ன, எந்தச் சட்டம் பொருந்தும் என்று தெரியும். 1 ஏப்ரல் 2026 முதல் வருமான வரிச் சட்டம், 2025 வரி ஆண்டு (tax year) பற்றி மட்டுமே பேசுகிறது: அதில் மதிப்பீட்டு ஆண்டு இல்லை.',
    small=f"நிதியாண்டு ஏப்ரல் 1 முதல் மார்ச் 31 வரை. இந்தப் பக்கம் 2000-01 முதல் {Y} வரையிலான ஆண்டுகளைக் காட்டுகிறது. ஆண்டின் நடுவில் தொடங்கிய வணிகத்தின் முதல் வரி ஆண்டு குறுகியது, ஆனால் பெயர் அதுவே. " + SHORT,
    secs=[('விதிகள்', [
        '1 ஏப்ரல் 2025 முதல் 31 மார்ச் 2026 வரையிலான வருமானம்: நிதியாண்டு 2025-26 (முந்தைய ஆண்டு, previous year), மதிப்பீட்டு ஆண்டு 2026-27, வருமான வரிச் சட்டம், 1961.',
        '1 ஏப்ரல் 2026 முதல் 31 மார்ச் 2027 வரையிலான வருமானம்: வரி ஆண்டு 2026-27, மதிப்பீட்டு ஆண்டு இல்லை, வருமான வரிச் சட்டம், 2025.',
        '1961 சட்டத்தில் ஒரு நிதியாண்டின் (முந்தைய ஆண்டு) வருமானத்துக்கு அடுத்த ஆண்டில், அதாவது மதிப்பீட்டு ஆண்டில் வரி விதிக்கப்பட்டது: 2025-26 வருமானத்தின் மதிப்பீட்டு ஆண்டு 2026-27.',
        '2025 சட்டம் இந்த இரண்டு சொற்களுக்கும் பதிலாக வரி ஆண்டு என்பதை வைக்கிறது: வருமானம் வந்த அதே நிதியாண்டு. வருமான வரித் துறையின் FAQ-இன்படி, 1 ஏப்ரல் 2026-க்கு முன் தொடங்கிய எல்லா வரி ஆண்டுகளுக்கும் 1961 சட்டத்தின் விதிகள் தொடர்ந்து பொருந்தும்.']),
          ('கவனிக்க', [
        '2026-இல் 2025-26 வருமானத்துக்கு ரிட்டர்ன் தாக்கல் செய்கிறீர்கள் என்றால் 1961 சட்டம் பொருந்தும்: நிதியாண்டு 2025-26, மதிப்பீட்டு ஆண்டு 2026-27.',
        '“வரி ஆண்டு 2026-27”-உம் “AY 2026-27”-உம் ஒன்றல்ல. AY 2026-27 என்பது நிதியாண்டு 2025-26 வருமானத்தின் பழைய பெயர்; வரி ஆண்டு 2026-27 என்பது 1 ஏப்ரல் 2026 முதல் 31 மார்ச் 2027 வரையிலான வருமானம்.',
        'ஒவ்வொரு ஆண்டின் ரிட்டர்னுக்கும் காலக்கெடு உண்டு: முதலில் தாமத (belated), திருத்திய (revised) ரிட்டர்ன், பிறகு புதுப்பித்த ரிட்டர்ன் (ITR-U). இவை கடந்துவிட்டால் அந்த ஆண்டு நோட்டீஸ் அல்லது தாமத மன்னிப்பு (condonation) மூலம் மட்டுமே திறக்கும்.'])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": 'வருமானம் எப்போது ஈட்டப்பட்டது?',
    "Look up by": 'எதைக் கொண்டு தேடுவது', "A date": 'ஒரு தேதி', "A financial year": 'ஒரு நிதியாண்டு',
    "Date the income was earned": 'வருமானம் ஈட்டப்பட்ட தேதி',
    "A salary month, a sale date, the day interest was credited": 'சம்பள மாதம், விற்பனைத் தேதி, வட்டி வரவு வைக்கப்பட்ட நாள்',
    "Or a financial year": 'அல்லது ஒரு நிதியாண்டு',
    "Like 2021-22; used when you pick “A financial year”": '2021-22 போல; “ஒரு நிதியாண்டு” தேர்ந்தெடுக்கும்போது பயன்படும்',
    "Your year": 'உங்கள் ஆண்டு',
    "Enter a date or a financial year.": 'ஒரு தேதியையோ நிதியாண்டையோ உள்ளிடுங்கள்.',
    "Enter a financial year, like 2021-22.": '2021-22 போல ஒரு நிதியாண்டை உள்ளிடுங்கள்.',
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": 'அது நிதியாண்டு அல்ல. 2021-22 போல அடுத்தடுத்த இரண்டு ஆண்டுகளாக எழுதுங்கள்.',
    "Enter the date the income was earned.": 'வருமானம் ஈட்டப்பட்ட தேதியை உள்ளிடுங்கள்.',
    "That isn’t a real date. Pick it from the calendar.": 'அது சரியான தேதி அல்ல. காலண்டரிலிருந்து தேர்ந்தெடுங்கள்.',
    "Date or year": 'தேதி அல்லது ஆண்டு', "Year": 'ஆண்டு', "Law": 'சட்டம்', "Assessment year": 'மதிப்பீட்டு ஆண்டு (AY)',
    "Financial year (previous year)": 'நிதியாண்டு (முந்தைய ஆண்டு)',
    "Income-tax Act, 2025": 'வருமான வரிச் சட்டம், 2025', "Income-tax Act, 1961": 'வருமான வரிச் சட்டம், 1961',
    "None: the 2025 Act dropped the term": 'இல்லை: 2025 சட்டம் இந்தச் சொல்லை நீக்கிவிட்டது',
    "The belated and revised windows have closed; an updated return may still be open.":
        'தாமத, திருத்திய ரிட்டர்ன் காலங்கள் முடிந்துவிட்டன; புதுப்பித்த ரிட்டர்ன் (updated return) இன்னும் திறந்திருக்கலாம்.',
}

P = [
    # "Copy result" lines "label: value" (TB.msg translates a whole line, else only the label before ": ")
    (r"^(Date or year|Year|Assessment year|Law|Financial year \(previous year\)): (.+)$", "$1: $2"),
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", 'நிதியாண்டு $1'),
    (r"^Earned on " + D + r"$", '$1 அன்று ஈட்டியது'),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", 'வரி ஆண்டு $1: <em>இன்னும் சேர்க்கப்படவில்லை</em>'),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     'இந்தத் தளம் வரி ஆண்டு $1 வரையிலான ($2 வரை) வருமானத்தை உள்ளடக்குகிறது. $3-க்கான விகிதங்களும் தேதிகளும் அறிவிக்கப்பட்டதும் சேர்க்கப்படும்.'),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", 'நிதியாண்டு $1: <em>இந்தப் பக்கம் உள்ளடக்குவதை விடப் பழையது</em>'),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     'இந்தப் பக்கம் $1 வரை பின்னோக்கிச் செல்கிறது. 1961 சட்டத்தில் மதிப்பீட்டு ஆண்டு அடுத்த ஆண்டு: $2.'),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", 'வரி ஆண்டு <em>$1</em>, வருமான வரிச் சட்டம், 2025-இன் கீழ்'),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     '2025 சட்டத்தில் மதிப்பீட்டு ஆண்டு இல்லை: $1 முதல் $2 வரை ஈட்டிய வருமானம் வரி ஆண்டு $3, அதன் ரிட்டர்னிலும் அதே பெயர்.'),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", 'வரி ஆண்டு $1 ($2 முதல் $3 வரை)'),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", '$1 ($2 முதல் $3 வரை)'),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", 'பெரும்பாலானோருக்கு $1-க்கான ரிட்டர்ன் கடைசி தேதி $2.'),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     'வரியைக் கணக்கிடுங்கள்: $1வருமான வரி கால்குலேட்டர்$2, $3பழைய அல்லது புதிய முறை$4, $5முன்கூட்டிய வரி கால்குலேட்டர்$6.'),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     'நிதியாண்டு $1: <em>மதிப்பீட்டு ஆண்டு $2</em>, வருமான வரிச் சட்டம், 1961-இன் கீழ்'),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     '2026-27-க்கு முந்தைய நிதியாண்டின் வருமானத்துக்கு 1961 சட்டத்தின் கீழ், அடுத்த ஆண்டான மதிப்பீட்டு ஆண்டில் வரி விதிக்கப்படும். அதற்கான ரிட்டர்ன்களும் நோட்டீஸ்களும் 1 ஏப்ரல் 2026-க்குப் பிறகு தாக்கல் செய்யப்பட்டாலும் அனுப்பப்பட்டாலும் AY $1 என்றே குறிப்பிடும்.'),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     '2025-26-க்கான தாமத ரிட்டர்ன் $1 வரை திறந்திருக்கும்; தாக்கல் செய்ததை $2 வரை திருத்தலாம்.'),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     'தாமத ரிட்டர்ன் காலம் $1 அன்று முடிந்தது; தாக்கல் செய்த ரிட்டர்னை $2 வரை திருத்தலாம்.'),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", '$1இன்று உங்கள் 2025-26 வாய்ப்புகளை$2 பாருங்கள்.'),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     '$1-க்கான தாமத, திருத்திய ரிட்டர்ன்கள் முடிந்துவிட்டன. புதுப்பித்த ரிட்டர்ன் (ITR-U) $2 வரை, கூடுதல் வரியுடன் திறந்திருக்கும்.'),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     '$1 ரிட்டர்னைத் தாக்கல் செய்யவோ மாற்றவோ உள்ள காலங்கள் முடிந்துவிட்டன: தாமத, திருத்திய, புதுப்பித்த (ITR-U, இது $2 வரை இருந்தது).'),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     '$1 ரிட்டர்னைத் தாக்கல் செய்யவோ மாற்றவோ உள்ள காலங்கள் முடிந்துவிட்டன: தாமத, திருத்திய, புதுப்பித்த ரிட்டர்ன்.'),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     '$1திருத்திய ரிட்டர்ன் சரிபார்ப்பு$2, $3புதுப்பித்த ரிட்டர்ன் கால்குலேட்டர்$4 ஆகியவற்றைப் பாருங்கள்.'),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", 'இந்த ஆண்டு பற்றிய நோட்டீஸுக்கு $1நோட்டீஸ் விளக்கியை$2 பாருங்கள்.'),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", '$1 நிலவரப்படி சரிபார்க்கப்பட்டது. இது தகவல், ஆலோசனை அல்ல.'),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", 'நிதியாண்டு $1 என்பது மதிப்பீட்டு ஆண்டு $2 (வருமான வரிச் சட்டம், 1961).'),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     '$1 அன்றைய வருமானம் வரி ஆண்டு $2 (வருமான வரிச் சட்டம், 2025, மதிப்பீட்டு ஆண்டு இல்லை).'),
]
