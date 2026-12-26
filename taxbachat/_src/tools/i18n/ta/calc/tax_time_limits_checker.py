"""ta page ta/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='வரி அறிவிப்புக் கால வரம்புச் சரிபார்ப்பு',
    title='வருமான வரி அறிவிப்பு காலத்தில் வந்ததா? 2025 சட்டத்தின் கால வரம்புகள்' + " | " + C.SITE_NAME,
    desc='அறிவிப்பு, ஆய்வு (scrutiny) நோட்டீஸ், மறுமதிப்பீட்டு நோட்டீஸ் அல்லது திருத்தம் காலத்தில் வந்ததா என்று பாருங்கள்: வருமான வரிச் சட்டம், 2025 பிரிவுகள் 270, 282, 287.',
    blurb='நோட்டீஸ் காலத்தில் உள்ளதா? அறிவிப்பு, ஆய்வு நோட்டீஸ், மறுமதிப்பீட்டு நோட்டீஸ், திருத்தத்துக்கான கடைசி தேதி.',
    h1='வரி அறிவிப்புக் கால வரம்புச் சரிபார்ப்பு',
    lede='அறிவிப்பு (intimation), ஆய்வு (scrutiny) நோட்டீஸ், விடுபட்ட வருமான (escaped income) நோட்டீஸ் அல்லது திருத்த உத்தரவு வந்ததா? வரி ஆண்டு, ரிட்டர்ன் தாக்கல் தேதி, நோட்டீஸில் உள்ள தேதி ஆகியவற்றை உள்ளிடுங்கள். ஒவ்வொரு படிக்கும் சட்டம் தரும் கடைசி தேதியும், உங்கள் நோட்டீஸ் அதற்குள் வந்ததா என்பதும் தெரியும்.',
    small='வரி ஆண்டு 2026-27 முதல் வருமான வரிச் சட்டம், 2025-இன் கால வரம்புகளைக் கணக்கிடுகிறது. ஒரு ஆண்டின் முடிவிலிருந்து நான்கு ஆண்டுகள் 31 மார்ச்சிலும், நான்கு ஆண்டு மூன்று மாதங்கள் 30 ஜூனிலும் முடிவதாகக் கொள்ளப்பட்டுள்ளது. இது சட்டம் பற்றிய எங்கள் புரிதல், உங்கள் வழக்கின் தீர்ப்பு அல்ல. ' + SHORT,
    secs=[
        ('கால வரம்புகள்', [
            'செயலாக்கத்துக்குப் பின் அறிவிப்பு: ரிட்டர்ன் தாக்கல் செய்த நிதியாண்டின் முடிவிலிருந்து ஒன்பது மாதங்கள் (பிரிவு 270(4); பழைய 143(1)). ஆய்வு (scrutiny) நோட்டீஸ்: அதே நிதியாண்டின் முடிவிலிருந்து மூன்று மாதங்கள் (பிரிவு 270(9); பழைய 143(2)).',
            'காரணம் காட்டும் நோட்டீஸ்: வரி ஆண்டின் முடிவிலிருந்து நான்கு ஆண்டுகள்; விடுபட்ட வருமானம் ₹50 லட்சம் அல்லது அதிகமெனில் ஆறு ஆண்டுகள் (பிரிவு 282(2); பழைய 148A). விடுபட்ட வருமான நோட்டீஸ்: நான்கு ஆண்டு மூன்று மாதங்கள், அல்லது ₹50 லட்சம் அல்லது அதிகமெனில் ஆறு ஆண்டு மூன்று மாதங்கள் (பிரிவு 282(1); பழைய 148). வரி ஆண்டின் முடிவிலிருந்து ஓராண்டுக்குள் இவற்றில் எந்த நோட்டீஸும் இல்லை (பிரிவு 282(3)).',
            'திருத்தம் (rectification): உத்தரவு அல்லது அறிவிப்பு பிறப்பிக்கப்பட்ட நிதியாண்டின் முடிவிலிருந்து நான்கு ஆண்டுகள் (பிரிவு 287(8); பழைய 154).',
        ]),
        ('நம்புவதற்கு முன்', [
            'இந்தப் பக்கம் வரி ஆண்டு 2026-27 முதலானவற்றுக்கு. முந்தைய ஆண்டுகளுக்கு வருமான வரிச் சட்டம், 1961-உம் 2025 சட்டத்தின் மாற்ற விதிகளும் (பிரிவு 536) தீர்மானிக்கின்றன: பட்டயக் கணக்காளரிடம் சரிபாருங்கள்.',
            'மேல்முறையீடு அல்லது நீதிமன்ற உத்தரவு, அல்லது ஒப்புதல் குழுவின் (Approving Panel) வழிகாட்டுதலைச் செயல்படுத்த நோட்டீஸ் எப்போது வேண்டுமானாலும் வரலாம் (பிரிவு 283, நிதிச் சட்டம், 2026 மாற்றியது).',
            'கடைசி நாளை எப்படி எண்ணுவது, நோட்டீஸில் எந்தத் தேதி கணக்கு, தாமதமான நோட்டீஸ் செல்லுமா என்பதை நீதிமன்றங்கள் முடிவு செய்கின்றன. தேதி நெருக்கமாக இருந்தால் பட்டயக் கணக்காளரைச் சந்தியுங்கள், பதிலை மட்டும் காலத்தில் கொடுங்கள்.',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'வரி ஆண்டும் உங்கள் ரிட்டர்னும்',
    'Before 2026-27':
        '2026-27-க்கு முன்',
    'The year the income was earned':
        'வருமானம் ஈட்டிய ஆண்டு',
    'Date you filed the return':
        'ரிட்டர்ன் தாக்கல் செய்த தேதி',
    'Blank if you have not filed':
        'தாக்கல் செய்யவில்லை என்றால் காலியாக விடுங்கள்',
    'The notice or order':
        'நோட்டீஸ் அல்லது உத்தரவு',
    'What did you get?':
        'உங்களுக்கு என்ன வந்தது?',
    'Nothing yet: show the dates':
        'இன்னும் எதுவும் இல்லை: தேதிகளைக் காட்டு',
    'Intimation after processing (section 270(1))':
        'செயலாக்கத்துக்குப் பின் அறிவிப்பு (பிரிவு 270(1))',
    'Scrutiny notice (section 270(8))':
        'ஆய்வு (scrutiny) நோட்டீஸ் (பிரிவு 270(8))',
    'Notice to show cause (section 281)':
        'காரணம் காட்டும் நோட்டீஸ் (பிரிவு 281)',
    'Notice about escaped income (section 280)':
        'விடுபட்ட வருமான நோட்டீஸ் (பிரிவு 280)',
    'Rectification order (section 287)':
        'திருத்த (rectification) உத்தரவு (பிரிவு 287)',
    'Date on the notice or order':
        'நோட்டீஸ் அல்லது உத்தரவில் உள்ள தேதி',
    'For a scrutiny notice, the date it was served on you':
        'ஆய்வு நோட்டீஸுக்கு, அது உங்களுக்குக் கிடைத்த தேதி',
    'Escaped income named in the notice':
        'நோட்டீஸில் குறிப்பிட்ட விடுபட்ட வருமானம்',
    'Blank if the notice does not say':
        'நோட்டீஸில் இல்லையெனில் காலியாக விடுங்கள்',
    'Rectification':
        'திருத்தம் (rectification)',
    'Date of the order or intimation being corrected':
        'திருத்தப்படும் உத்தரவு அல்லது அறிவிப்பின் தேதி',
    'Only for a rectification order':
        'திருத்த உத்தரவுக்கு மட்டும்',
    'Time limits':
        'கால வரம்புகள்',
    'Pick the tax year to see the time limits.':
        'கால வரம்புகளைப் பார்க்க வரி ஆண்டைத் தேர்ந்தெடுங்கள்.',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'இந்தப் பக்கம் வரி ஆண்டு 2026-27 முதல் வருமான வரிச் சட்டம், 2025-இன் கால வரம்புகளைக் கணக்கிடுகிறது. முந்தைய ஆண்டுக்குப் பழைய சட்டத்தின் வரம்புகளும் 2025 சட்டத்தின் மாற்ற விதிகளும் (பிரிவு 536) தீர்மானிக்கின்றன: பட்டயக் கணக்காளரிடம் சரிபாருங்கள்.',
    'Pick the tax year.':
        'வரி ஆண்டைத் தேர்ந்தெடுங்கள்.',
    'Check the dates.':
        'தேதிகளைச் சரிபாருங்கள்.',
    'Amounts can’t be below zero.':
        'தொகைகள் பூஜ்யத்துக்குக் குறைவாக இருக்க முடியாது.',
    'Check the filing date: a return is filed after its tax year ends.':
        'ரிட்டர்ன் தாக்கல் தேதியைச் சரிபாருங்கள்: வரி ஆண்டு முடிந்த பிறகுதான் ரிட்டர்ன் தாக்கல் ஆகும்.',
    'Enter the date on the notice or order.':
        'நோட்டீஸ் அல்லது உத்தரவில் உள்ள தேதியை உள்ளிடுங்கள்.',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'ரிட்டர்ன் தாக்கல் தேதியை உள்ளிடுங்கள்: அறிவிப்பு, ஆய்வு நோட்டீஸ் கால வரம்புகள் அதிலிருந்தே எண்ணப்படுகின்றன.',
    'Enter the date of the order or intimation being corrected.':
        'திருத்தப்படும் உத்தரவு அல்லது அறிவிப்பின் தேதியை உள்ளிடுங்கள்.',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'தேதிகளைச் சரிபாருங்கள்: நோட்டீஸ் ரிட்டர்னுக்குப் பின் வரும், திருத்தம் அது திருத்தும் உத்தரவுக்குப் பின் வரும்.',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'பிரிவு 270(4): ரிட்டர்ன் தாக்கல் செய்த நிதியாண்டின் முடிவிலிருந்து ஒன்பது மாதங்களுக்குப் பின் எந்த அறிவிப்பும் இல்லை.',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'பிரிவு 270(9): ரிட்டர்ன் தாக்கல் செய்த நிதியாண்டின் முடிவிலிருந்து மூன்று மாதங்களுக்குப் பின் எந்த ஆய்வு நோட்டீஸும் இல்லை.',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'பிரிவு 287(8): திருத்தப்படும் உத்தரவு அல்லது அறிவிப்பின் நிதியாண்டு முடிவிலிருந்து நான்கு ஆண்டுகளுக்குப் பின் எந்தத் திருத்தமும் இல்லை.',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'ஒவ்வொரு படியின் கடைசி தேதி, வருமான வரிச் சட்டம், 2025 நிர்ணயித்தபடி.',
    'Days to spare':
        'மீதி நாட்கள்',
    'Days after the last date':
        'கடைசி தேதிக்குப் பின் நாட்கள்',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'உங்கள் ரிட்டர்னுக்கு நோட்டீஸ் தரக்கூடிய மிக முந்தைய தேதி (பிரிவு 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'உங்கள் ரிட்டர்னுக்கு நோட்டீஸ் தரக்கூடிய மிகப் பிந்தைய தேதி (பிரிவு 280(1)(c))',
    'Needs the filing date':
        'ரிட்டர்ன் தாக்கல் தேதி தேவை',
    'Intimation after processing, last date (section 270(4))':
        'செயலாக்கத்துக்குப் பின் அறிவிப்பு, கடைசி தேதி (பிரிவு 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'ஆய்வு நோட்டீஸ், கடைசி தேதி (பிரிவு 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'காரணம் காட்டும் அல்லது விடுபட்ட வருமான நோட்டீஸ், இதற்கு முன் இல்லை (பிரிவு 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'காரணம் காட்டும் நோட்டீஸ், கடைசி தேதி (பிரிவு 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'காரணம் காட்டும் நோட்டீஸ், பெரிய விடுபட்ட வருமானம் (பிரிவு 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'விடுபட்ட வருமான நோட்டீஸ், கடைசி தேதி (பிரிவு 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'விடுபட்ட வருமான நோட்டீஸ், பெரிய விடுபட்ட வருமானம் (பிரிவு 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'திருத்தம், கடைசி தேதி (பிரிவு 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'ரிட்டர்ன் தாக்கல் தேதி இல்லாமல் அறிவிப்பு, ஆய்வு நோட்டீஸ் கால வரம்புகளைக் கணக்கிட முடியாது.',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'மேல்முறையீடு அல்லது நீதிமன்ற உத்தரவு, அல்லது ஒப்புதல் குழுவின் (Approving Panel) வழிகாட்டுதலைச் செயல்படுத்த நோட்டீஸ் பின்னரும் வரலாம் (பிரிவு 283, நிதிச் சட்டம், 2026 மாற்றியது).',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'நோட்டீஸ் அல்லது உத்தரவு கால வரம்புக்கு வெளியே வந்திருந்தால், பதிலில் அதைக் குறிப்பிடுங்கள், பட்டயக் கணக்காளரிடம் காட்டுங்கள்: இந்தப் பக்கம் சட்டம் பற்றிய புரிதல், உங்கள் வழக்கின் தீர்ப்பு அல்ல.',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'சட்டம் பற்றிய எங்கள் புரிதலின்படி எண்ணப்பட்டது: வரி ஆண்டின் முடிவிலிருந்து நான்கு ஆண்டுகள் 31 மார்ச்சிலும், நான்கு ஆண்டு மூன்று மாதங்கள் 30 ஜூனிலும் முடிகின்றன. ஆய்வு நோட்டீஸுக்குச் சட்டம் அது உங்களுக்குக் கிடைத்த நாளை எண்ணுகிறது; மற்றவற்றுக்கு அது பிறப்பிக்கப்பட்ட நாளை.',
    'Value':
        'மதிப்பு',
    'Notice explainer':
        'அறிவிப்பு விளக்கம்',
    'Appeal deadline and fee calculator':
        'மேல்முறையீட்டுக் கடைசி தேதி, கட்டணம்',
    'Intimation checker':
        'அறிவிப்பு (intimation) சரிபார்ப்பு',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'வரி ஆண்டு $1$2$3-இன் கால வரம்புகள்'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'கால வரம்புக்குள், அது $1$2$3 வரை'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'கால வரம்புக்குப் பின், அது $1$2$3 அன்று முடிந்தது'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'விடுபட்ட வருமானம் $1$2$3 அல்லது அதிகமெனில் மட்டுமே காலத்தில்'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'சட்டம் அனுமதிப்பதற்கு முன்: $1$2$3-க்கு முன் இல்லை'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'பிரிவு 282(2): வரி ஆண்டின் முடிவிலிருந்து நான்கு ஆண்டுகள், அல்லது விடுபட்ட வருமானம் $1 அல்லது அதிகமெனில் ஆறு ஆண்டுகள்.'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'பிரிவு 282(1): வரி ஆண்டின் முடிவிலிருந்து நான்கு ஆண்டு மூன்று மாதங்கள், அல்லது விடுபட்ட வருமானம் $1 அல்லது அதிகமெனில் ஆறு ஆண்டு மூன்று மாதங்கள்.'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'பெரிய விடுபட்ட வருமானம் என்றால் $1 அல்லது அதிகம் (பிரிவு 282(1)(b), (2)(b)). பிரிவு 280 நோட்டீஸுக்கு அதிகாரியிடம் அதைக் காட்டும் கணக்குகள், ஆவணங்கள் அல்லது சான்றுகளும் இருக்க வேண்டும்.'),
    ('^(\\d+) days?$',
     '$1 நாட்கள்'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
