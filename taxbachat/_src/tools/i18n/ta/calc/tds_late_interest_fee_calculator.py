"""Tamil page ta/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name='TDS தாமத வட்டியும் தாமதக் கட்டணமும்',
    title=f"TDS தாமத வட்டி, தாமதக் கட்டண கால்குலேட்டர், தமிழில் | {C.SITE_NAME}",
    desc=f"TDS-ஐத் தாமதமாகப் பிடித்தீர்களா, பிடிக்கவே இல்லையா, அல்லது தாமதமாக டெபாசிட் செய்தீர்களா? மாதம் {_R1}, {_R15} வட்டி, தாமத அறிக்கைக்கு நாளொன்றுக்கு {_FEE} கட்டணம், ஒவ்வொரு படியுடனும் பாருங்கள்.",
    blurb=f"TDS-ஐத் தாமதமாகப் பிடித்தால் அல்லது டெபாசிட் செய்தால் மாதம் {_R1}, {_R15} வட்டி, தாமத அறிக்கைக்கு நாளொன்றுக்கு {_FEE} கட்டணம்.",
    h1='TDS தாமத வட்டி, தாமதக் கட்டண கால்குலேட்டர்',
    lede='முதலாளி, வணிகம், வாடகையில் TDS பிடிக்கும் குடியிருப்பவர் அல்லது சொத்து வாங்குபவருக்கு. TDS தொகை, அதைப் பிடிக்க வேண்டிய தேதி, நீங்கள் எப்போது பிடித்தீர்கள், எப்போது டெபாசிட் செய்தீர்கள், அறிக்கையை எப்போது தாக்கல் செய்தீர்கள் ஆகியவற்றை உள்ளிடுங்கள். தாமதத்தின் ஒவ்வொரு மாதத்துக்குமான வட்டியையும் தாமதக் கட்டணத்தையும், கணக்கின் ஒவ்வொரு படியுடனும் பாருங்கள்.',
    small='1 ஏப்ரல் 2026 முதல் செலுத்த வேண்டிய TDS-க்கு, வருமான வரிச் சட்டம், 2025-இன் கீழ், அரசு அலுவலகம் அல்லாத பணம் செலுத்துபவருக்கு. ஒரு TDS தொகை, ஒரே தவணையில் டெபாசிட். வட்டி உள்ளிட்ட TDS தொகையின் மீது, அருகிலுள்ள ரூபாய் வரை. இது ஒரு கணக்குத்தாள் (worksheet): கேட்கப்படும் தொகையை TRACES-இல் TDS செயலாக்கம் தீர்மானிக்கும். ' + SHORT,
    secs=[('என்ன விதிக்கப்படும், எப்போதிலிருந்து', [
        f"TDS பிடிக்கவில்லை, அல்லது தாமதமாகப் பிடித்தது: பிடிக்க வேண்டிய தேதியிலிருந்து பிடித்த தேதி வரை, ஒவ்வொரு மாதம் அல்லது மாதத்தின் பகுதிக்கும் {_R1} வட்டி (பிரிவு 398(3)(a)(i), பழைய 201(1A)(i)).",
        f"பிடித்தது, ஆனால் தாமதமாக டெபாசிட் செய்தது: பிடித்த தேதியிலிருந்து (டெபாசிட் கடைசி தேதியிலிருந்து அல்ல) டெபாசிட் செய்த தேதி வரை, ஒவ்வொரு மாதம் அல்லது மாதத்தின் பகுதிக்கும் {_R15} வட்டி (பிரிவு 398(3)(a)(ii), பழைய 201(1A)(ii)).",
        f"அறிக்கை தாமதமாகத் தாக்கல்: கடைசி தேதிக்கு அடுத்த நாளிலிருந்து தாக்கல் செய்யும் நாள் வரை நாளொன்றுக்கு {_FEE}, அறிக்கையின் TDS வரை வரம்பு (பிரிவு 427, பழைய 234E).",
        'வட்டி தனி வட்டி (simple interest). ஒரே TDS-க்கு இரண்டு பகுதிகளும் விதிக்கப்படலாம். வட்டியை அறிக்கை தாக்கலுக்கு முன் கட்ட வேண்டும் (பிரிவு 398(3)(b)), கட்டணத்தையும் (பிரிவு 427(2)(b)).']),
          ('பயன்படுத்திய கடைசி தேதிகள்', [
        'டெபாசிட், Form 138, 140, 144: அடுத்த மாதம் 7-ஆம் தேதிக்குள்; மார்ச்சில் பிடித்த TDS ஏப்ரல் 30-க்குள் (வருமான வரி விதிகள், 2026-இன் விதி 218(2)).',
        'டெபாசிட்டும் அறிக்கையும், Form 141: பிடித்த மாதம் முடிந்து 30 நாட்களுக்குள் (விதிகள் 218(3), 219(5)).',
        'காலாண்டு அறிக்கை, Form 138, 140, 144: ஜூலை 31 (ஏப்ரல் முதல் ஜூன்), அக்டோபர் 31 (ஜூலை முதல் செப்டம்பர்), ஜனவரி 31 (அக்டோபர் முதல் டிசம்பர்), மே 31 (ஜனவரி முதல் மார்ச்) (விதி 219(4)).',
        'தாமதமாகப் பிடித்திருந்தால், டெபாசிட், அறிக்கைத் தேதிகள் நீங்கள் உண்மையில் பிடித்த மாதத்திலிருந்து; ஒருபோதும் பிடிக்காவிட்டால் TDS செலுத்த வேண்டியதான மாதத்திலிருந்து. உங்கள் அறிக்கையின் கடைசி தேதி வேறாக இருந்தால், எ.கா. நீட்டிக்கப்பட்டிருந்தால், அதை உள்ளிடுங்கள்.']),
          ('மாதங்கள் எப்படிக் கணக்கிடப்படுகின்றன', [
        'மாதத்தின் பகுதி முழு மாதமே: பிரிவு 398(3)(a)-இல் “every month or part of a month” என்றும், விதி 269(b)-இல் “any fraction of a month shall be deemed to be a full month” என்றும் உள்ளது.',
        'எந்த மாதம் என்பதை உரை தீர்மானிக்கவில்லை. ஒரு விளக்கத்தில் காலம் தொடும் எல்லாக் காலண்டர் மாதங்களும் கணக்கிடப்படும்: மே 31 அன்று செலுத்த வேண்டியது, ஜூன் 1 அன்று பிடித்தால் 2 மாதங்கள். மற்றொன்றில் தொடக்கத் தேதியிலிருந்து மாதங்கள் கணக்கிடப்படும்: மே 31 முதல் ஜூன் 1 வரை 1 மாதம். நீங்கள் வேறொன்றைத் தேர்ந்தெடுக்காவிட்டால் இந்தப் பக்கம் காலண்டர் மாதங்களை எடுக்கிறது, மற்ற விளக்கத்தின் முடிவையும் காட்டுகிறது. உங்கள் கணக்காளரிடம் அல்லது TRACES-இன் இயல்புநிலைச் சுருக்கத்தில் சரிபாருங்கள்.',
        'முழுமையாக்கல்: விதி 269(c) “payable by the assessee” வட்டிக்குத் தொகையை ₹100-இன் மடங்குக்குக் கீழ்நோக்கி முழுமையாக்குகிறது. TDS செயலாக்கம் இதைப் பணம் செலுத்துபவருக்குப் பொருத்துகிறதா என்பது உறுதியில்லை, எனவே பக்கம் முழுத் தொகையில் கணக்கிட்டு, வேறுபட்டால் முழுமையாக்கிய தொகையைக் குறிப்பில் காட்டுகிறது.',
        'அறிக்கையைத் தாமதமாகத் தாக்கல் செய்தால் மதிப்பீட்டு அதிகாரி (Assessing Officer) ₹10,000 முதல் ₹1,00,000 வரை அபராதமும் விதிக்கலாம் (பிரிவு 461, பழைய 271H); TDS, கட்டணம், வட்டி கட்டி, கடைசி தேதியிலிருந்து ஒரு மாதத்துக்குள் அறிக்கையைத் தாக்கல் செய்தால் தாமதத்துக்கு அபராதம் இல்லை.',
        '1 ஏப்ரல் 2026-க்கு முன் செலுத்த வேண்டிய TDS-க்கு (கொடுப்பனவு அல்லது வரவு, எது முதலோ அது, 31 மார்ச் 2026 அன்று அல்லது அதற்கு முன்) 1961 சட்டம் பொருந்தும் (பிரிவுகள் 201(1A), 234E).'])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": 'தொட்ட காலண்டர் மாதங்கள்', "months from the start date": 'தொடக்கத் தேதியிலிருந்து மாதங்கள்',
    "calendar months": 'காலண்டர் மாதங்கள்', "months counted from the start date": 'தொடக்கத் தேதியிலிருந்து கணக்கிட்ட மாதங்கள்',
    "for deducting late": 'தாமதமாகப் பிடித்ததற்கு', "for not deducting": 'பிடிக்காததற்கு', "for depositing late": 'தாமதமாக டெபாசிட் செய்ததற்கு',
    "late fee": 'தாமதக் கட்டணம்',
    ", the date you deducted it": ', நீங்கள் பிடித்த தேதி', ", the date you deposited it": ', நீங்கள் டெபாசிட் செய்த தேதி',
    ", the date of the payee’s return (398(3)(c))": ', பெறுநரின் ரிட்டர்ன் தேதி (398(3)(c))',
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": 'TDS தொகை',
    "The tax that should have been deducted on this payment": 'இந்தக் கொடுப்பனவில் பிடித்திருக்க வேண்டிய வரி',
    "Date it should have been deducted": 'பிடித்திருக்க வேண்டிய தேதி',
    "The date you paid or credited the amount, whichever came first": 'தொகையைக் கொடுத்த அல்லது வரவு வைத்த தேதி, எது முதலில் வந்ததோ அது',
    "Did you deduct it?": 'நீங்கள் அதைப் பிடித்தீர்களா?', "Yes, late": 'ஆம், தாமதமாக', "Yes, on time": 'ஆம், உரிய நேரத்தில்', "No, not deducted": 'இல்லை, பிடிக்கவில்லை',
    "Date you actually deducted it": 'உண்மையில் பிடித்த தேதி', "Only if you deducted it late": 'தாமதமாகப் பிடித்திருந்தால் மட்டும்',
    "Date you deposited it": 'டெபாசிட் செய்த தேதி', "Or the day you plan to deposit it": 'அல்லது டெபாசிட் செய்யத் திட்டமிடும் நாள்',
    "The statement": 'அறிக்கை', "Statement or return": 'அறிக்கை அல்லது ரிட்டர்ன்',
    "This also sets the deposit due date": 'இது டெபாசிட் கடைசி தேதியையும் தீர்மானிக்கிறது',
    "Form 140: quarterly statement, payments to residents (old 26Q)": 'Form 140: காலாண்டு அறிக்கை, குடியிருப்பாளர்களுக்கான கொடுப்பனவுகள் (பழைய 26Q)',
    "Form 138: quarterly statement, salary (old 24Q)": 'Form 138: காலாண்டு அறிக்கை, சம்பளம் (பழைய 24Q)',
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": 'Form 144: காலாண்டு அறிக்கை, குடியிருப்பாளர் அல்லாதவர்களுக்கான கொடுப்பனவுகள் (பழைய 27Q)',
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        'Form 141: செலான்-கம்-அறிக்கை, தனிநபர் கட்டும் வாடகை அல்லது வாங்கும் சொத்து, 194M கொடுப்பனவுகள், கிரிப்டோ',
    "Due date of the statement": 'அறிக்கையின் கடைசி தேதி',
    "Blank: worked out from the Rules for the quarter or month of deduction": 'காலியாக விட்டால்: பிடித்த காலாண்டு அல்லது மாதத்துக்கான விதிகளிலிருந்து கணக்கிடப்படும்',
    "Date you filed it": 'தாக்கல் செய்த தேதி',
    "Or the day you plan to file it. Blank: no late fee is worked out": 'அல்லது தாக்கல் செய்யத் திட்டமிடும் நாள். காலியாக விட்டால்: தாமதக் கட்டணம் கணக்கிடப்படாது',
    "TDS in the whole statement": 'முழு அறிக்கையிலும் TDS',
    "The fee can’t be more than this. Blank: the TDS amount above": 'கட்டணம் இதற்கு மேல் இருக்க முடியாது. காலியாக விட்டால்: மேலே உள்ள TDS தொகை',
    "Counting months, and the payee’s own return": 'மாதங்களைக் கணக்கிடுதல், பெறுநரின் சொந்த ரிட்டர்ன்',
    "Count part of a month as": 'மாதத்தின் ஒரு பகுதியை இப்படிக் கணக்கிடுக',
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        'சட்டம் “ஒவ்வொரு மாதம் அல்லது மாதத்தின் பகுதி” என்கிறது, ஆனால் எந்த வகை மாதம் என்று சொல்லவில்லை. காலண்டர் மாதங்கள் அதே அல்லது அதிகம் தரும்.',
    "Each calendar month touched": 'தொட்ட ஒவ்வொரு காலண்டர் மாதமும்', "Months from the start date": 'தொடக்கத் தேதியிலிருந்து மாதங்கள்',
    "Payee filed their return on": 'பெறுநர் தன் ரிட்டர்னைத் தாக்கல் செய்த தேதி',
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        'நீங்கள் பிடிக்காமல், பெறுநர் தாக்கல் செய்து, இந்த வருமானத்தைக் கணக்கிட்டு வரி கட்டி, ஒரு கணக்காளர் Form 149-இல் சான்றளித்தால் மட்டும்',
    "Interest and fee on this TDS": 'இந்த TDS-க்கு வட்டியும் கட்டணமும்',
    "Keep a TDS ledger for the year": 'ஆண்டுக்கான TDS பேரேட்டை (ledger) வையுங்கள்', "Check the TDS rate and limit": 'TDS விகிதத்தையும் வரம்பையும் சரிபாருங்கள்',
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": 'விகிதங்கள் ஏற்றப்படவில்லை. பக்கத்தை மீண்டும் ஏற்றுங்கள்.',
    "Enter the TDS amount and the date it should have been deducted.": 'TDS தொகையையும் அது பிடிக்கப்பட்டிருக்க வேண்டிய தேதியையும் உள்ளிடுங்கள்.',
    "The TDS amount can’t be below zero.": 'TDS தொகை பூஜ்ஜியத்துக்குக் கீழ் இருக்க முடியாது.',
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        'TDS பிடிக்கப்பட்டிருக்க வேண்டிய தேதியை உள்ளிடுங்கள்: தொகையைக் கொடுத்த அல்லது வரவு வைத்த தேதி, எது முதலில் வந்ததோ அது.',
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        'TDS-ஐ உண்மையில் பிடித்த தேதியை உள்ளிடுங்கள், அல்லது “ஆம், உரிய நேரத்தில்” அல்லது “இல்லை, பிடிக்கவில்லை” என்பதைத் தேர்ந்தெடுங்கள்.',
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        'பிடித்த தேதி, பிடித்திருக்க வேண்டிய தேதிக்கு முன் இருக்க முடியாது. முன்னதாகப் பிடித்திருந்தால் “ஆம், உரிய நேரத்தில்” என்பதைத் தேர்ந்தெடுங்கள்.',
    "Enter the date you deposited the TDS, or the day you plan to.": 'TDS-ஐ டெபாசிட் செய்த தேதியை, அல்லது செய்யத் திட்டமிடும் நாளை உள்ளிடுங்கள்.',
    "The deposit date can’t be before the date you deducted the TDS.": 'டெபாசிட் தேதி, TDS பிடித்த தேதிக்கு முன் இருக்க முடியாது.',
    "The deposit date can’t be before the date the TDS should have been deducted.": 'டெபாசிட் தேதி, TDS பிடிக்கப்பட்டிருக்க வேண்டிய தேதிக்கு முன் இருக்க முடியாது.',
    "No interest or fee <em>on these dates</em>": '<em>இந்தத் தேதிகளில்</em> வட்டியோ கட்டணமோ இல்லை',
    "No interest or fee on these dates": 'இந்தத் தேதிகளில் வட்டியோ கட்டணமோ இல்லை',
    "No interest or fee on these dates.": 'இந்தத் தேதிகளில் வட்டியோ கட்டணமோ இல்லை.',
    "TDS deducted and deposited on time and the statement filed by its due date.": 'TDS உரிய நேரத்தில் பிடிக்கப்பட்டு டெபாசிட் செய்யப்பட்டது, அறிக்கையும் கடைசி தேதிக்குள் தாக்கல் செய்யப்பட்டது.',
    "TDS deducted and deposited on time.": 'TDS உரிய நேரத்தில் பிடிக்கப்பட்டு டெபாசிட் செய்யப்பட்டது.',
    "Late statement fee": 'தாமத அறிக்கைக் கட்டணம்', "Days late": 'தாமத நாட்கள்', "Not entered": 'உள்ளிடப்படவில்லை',
    "Deposit was due by": 'டெபாசிட் கடைசி தேதி', "Statement was due by": 'அறிக்கை கடைசி தேதி',
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        'அறிக்கையைத் தாக்கல் செய்வதற்கு முன் வட்டியைக் கட்டுங்கள் (பிரிவு 398(3)(b)). தாமதக் கட்டணத்தைப் பார்க்க தாக்கல் தேதியைச் சேர்க்கவும்.',
    "Should have been deducted on": 'பிடித்திருக்க வேண்டிய தேதி', "The date of payment or credit, whichever came first": 'கொடுத்த அல்லது வரவு வைத்த தேதி, எது முதலில் வந்ததோ அது',
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": 'தாமதமாகப் பிடித்ததற்கு வட்டி, 398(3)(a)(i), பழைய 201(1A)',
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": 'பிடிக்காததற்கு வட்டி, 398(3)(a)(i), பழைய 201(1A)',
    "Deducted on time, so nothing is charged": 'உரிய நேரத்தில் பிடிக்கப்பட்டது, எனவே எதுவும் விதிக்கப்படவில்லை',
    "Deposit due date": 'டெபாசிட் கடைசி தேதி',
    "The 7th of the next month after you deducted it (rule 218)": 'நீங்கள் பிடித்ததற்கு அடுத்த மாதத்தின் 7-ஆம் தேதி (விதி 218)',
    "The 7th of the next month after the TDS fell due (rule 218)": 'TDS செலுத்த வேண்டியதானதற்கு அடுத்த மாதத்தின் 7-ஆம் தேதி (விதி 218)',
    "30 April, for March after you deducted it (rule 218)": 'ஏப்ரல் 30, நீங்கள் மார்ச்சில் பிடித்ததற்கு (விதி 218)',
    "30 April, for March after the TDS fell due (rule 218)": 'ஏப்ரல் 30, மார்ச்சில் TDS செலுத்த வேண்டியதானதற்கு (விதி 218)',
    "30 days from the end of the month after you deducted it (rule 218)": 'நீங்கள் பிடித்த மாதத்தின் இறுதியிலிருந்து 30 நாட்கள் (விதி 218)',
    "30 days from the end of the month after the TDS fell due (rule 218)": 'TDS செலுத்த வேண்டியதான மாதத்தின் இறுதியிலிருந்து 30 நாட்கள் (விதி 218)',
    "Interest for depositing late, 398(3)(a)(ii)": 'தாமதமாக டெபாசிட் செய்ததற்கு வட்டி, 398(3)(a)(ii)',
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": 'தாமதமாக டெபாசிட் செய்ததற்கு வட்டி, 398(3)(a)(ii), பழைய 201(1A)',
    "Nothing was deducted, so this part does not apply": 'எதுவும் பிடிக்கப்படவில்லை, எனவே இந்தப் பகுதி பொருந்தாது',
    "Statement due date": 'அறிக்கையின் கடைசி தேதி',
    "Form 141: 30 days from the end of the month (rule 219(5))": 'Form 141: மாத இறுதியிலிருந்து 30 நாட்கள் (விதி 219(5))',
    "Late fee, section 427, old 234E": 'தாமதக் கட்டணம், பிரிவு 427, பழைய 234E',
    "Enter the date you filed or plan to file to work it out": 'அதைக் கணக்கிட, தாக்கல் செய்த அல்லது செய்யத் திட்டமிடும் தேதியை உள்ளிடுங்கள்',
    "Interest and fee in all": 'வட்டியும் கட்டணமும் மொத்தம்',
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        'நீங்கள் தவறியவராகக் (in default) கருதப்படாவிட்டால் மட்டுமே 1% பெறுநரின் ரிட்டர்ன் வரை ஓடும்: பெறுநர் வருமானத்தைச் சேர்த்து, வரியைக் கட்டி, ஒரு கணக்காளர் Form 149-இல் சான்றளிக்க வேண்டும் (பிரிவு 398(2)).',
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        'சட்டம் 1%-ஐ வரி “பிடிக்கப்படும்” தேதி வரை ஓட்டுகிறது. ஒருபோதும் பிடிக்கப்படாத இடத்தில், நீங்கள் டெபாசிட் செய்யும் தேதி வரை கணக்கிடுகிறோம். இந்த விளக்கம் உறுதி செய்யப்படவில்லை; பெறுநர் தாக்கல் செய்து கட்டியிருந்தால், பெறுநரின் ரிட்டர்னுக்கான விருப்பப் பெட்டியைப் பாருங்கள்.',
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        'அறிக்கைத் தேதி TDS செலுத்த வேண்டியதான மாதத்தைப் பின்பற்றுகிறது. அதற்கான உங்கள் அறிக்கை வேறு தேதியில் உரியதாக இருந்தால், அதை உள்ளிடுங்கள்.',
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", 'வட்டியும் கட்டணமும்: $1$2$3'),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", '$1. மாதங்கள் $2 என்று கணக்கிடப்பட்டன.'),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", '$2 $1, மேலும் $3'),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", 'தாமதமாகப் பிடித்தல், மாதம் $1'),
    (r"^Depositing late, " + RATE + r" a month$", 'தாமதமாக டெபாசிட், மாதம் $1'),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     '<b>அபராத அபாயம்.</b> $1-க்குப் பிறகு ஒரு மாதத்துக்கு மேல் கழித்துத் தாக்கல் செய்யப்பட்டது, எனவே மதிப்பீட்டு அதிகாரி (Assessing Officer) $2 முதல் $3 வரை அபராதமும் விதிக்கலாம் (பிரிவு 461, பழைய 271H).'),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     'TDS, கட்டணம், வட்டி ஆகியவற்றைத் தாக்கல் செய்வதற்கு முன் கட்டி, $1-க்குள் தாக்கல் செய்தால் <b>தாமதத்துக்கு அபராதம் இல்லை</b> (பிரிவு 461(2)).'),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", '$1 முதல் $2 வரை$3: $4 ($5). $6 × $7 × $8'),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", '$1 அன்று, கடைசி தேதிக்குள் டெபாசிட் செய்யப்பட்டது, எனவே எதுவும் விதிக்கப்படவில்லை'),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     '$1 அன்று, கடைசி தேதிக்குப் பிறகு டெபாசிட் செய்யப்பட்டது, எனவே பிடித்த தேதியான $2 முதல் வட்டி: $3 ($4). $5 × $6 × $7'),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", 'Form $1: காலாண்டின் கடைசி தேதி (விதி 219(4))'),
    (r"^Filed on " + D + r", by the due date, so no fee$", '$1 அன்று, கடைசி தேதிக்குள் தாக்கல் செய்யப்பட்டது, எனவே கட்டணம் இல்லை'),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     '$1 முதல் $2 வரை: $3 × $4 = $5, பிடிக்க வேண்டிய வரியான $6 வரை வரம்பிடப்பட்டது'),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     '$1 முதல் $2 வரை: $3 × $4 = $5, $6 வரம்புக்குள்'),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     '<b>கணக்கிடும் மற்றொரு முறை.</b> $1 என்று கணக்கிட்டால், வட்டி $3-க்குப் பதிலாக $2 ($4), மொத்தம் $5. சட்டம் எந்த மாதத்தைக் குறிக்கிறது என்று சொல்லவில்லை.'),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", '$2 விகிதத்தில் $1, $4 விகிதத்தில் $3'),
    (r"^" + _NM + r" at " + RATE + r"$", '$2 விகிதத்தில் $1'),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     'TDS முதலில் $1 ஆக (கீழ்நோக்கி) முழுமையாக்கப்பட்டால் (விதி 269(c), TDS வட்டிக்கு உறுதி செய்யப்படவில்லை), வட்டி $2.'),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     'டெபாசிட், அறிக்கைத் தேதிகள் நீங்கள் பிடித்த மாதமான $1-ஐப் பின்பற்றுகின்றன. அந்தக் கொடுப்பனவுக்கான உங்கள் அறிக்கை வேறு தேதியில் உரியதாக இருந்தால், அதை உள்ளிடுங்கள்.'),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     'முழு அறிக்கையின் TDS இந்த TDS-ஐ விடக் குறைவாக இருக்க முடியாது, எனவே வரம்பு $1.'),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     'இது வருமான வரிச் சட்டம், 2025-இன் கீழ், $1 முதல் செலுத்த வேண்டிய TDS-க்குக் கணக்கிடுகிறது. கொடுப்பனவு அல்லது வரவு 31 மார்ச் 2026 அன்று அல்லது அதற்கு முன் இருந்தால், 1961 சட்டம் பொருந்தும் (பிரிவுகள் 201(1A), 234E).'),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     'TDS தாமத வட்டியும் கட்டணமும்: $1 (தாமதமாகப் பிடித்ததற்கு $2, தாமதமாக டெபாசிட் செய்ததற்கு $3, தாமதக் கட்டணம் $4). TaxBachat-இல் கணக்கிடப்பட்டது; ஆலோசனை அல்ல.'),
]
