"""Tamil page ta/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = 'உங்கள் முதலாளி TDS-ஐ வேறு விதமாகப் பிடிக்கலாம்.'

PAGE = dict(
    name='பணிக்கொடை (gratuity) கால்குலேட்டர்',
    title=f"பணிக்கொடை (gratuity) கால்குலேட்டர் தமிழில், {Y} | {C.SITE_NAME}",
    desc='வேலையில் சேர்ந்த தேதி, கடைசி வேலை நாள், சம்பளம் ஆகியவற்றை உள்ளிடுங்கள்: உங்கள் பணிக்கொடை எவ்வளவு, அதில் எவ்வளவு வரி இல்லாதது, மீதிக்கு எவ்வளவு வரி.',
    blurb='வேலையை விடும்போது கிடைக்கும் பணிக்கொடை, அதன் வரி இல்லாத பகுதி, மீதிக்கு வரி.',
    h1='பணிக்கொடை (gratuity) கால்குலேட்டர்',
    lede='வேலையில் சேர்ந்த தேதி, கடைசி வேலை நாள், சம்பளம் ஆகியவற்றை உள்ளிட்டு, உங்கள் பணிக்கொடை எவ்வளவு இருக்க வேண்டும், நீங்கள் அதற்குத் தகுதி பெற்றீர்களா, அதில் எவ்வளவு வரி இல்லாதது, மீதிக்கு எவ்வளவு வரி என்று பாருங்கள்.',
    small=f"வரி {Y}-க்கானது; பணிக்கொடையின் வரிக்குட்பட்ட பகுதி நீங்கள் உள்ளிட்ட சம்பளத்துக்கு மேல் சம்பளமாகச் சேர்க்கப்படுகிறது. வரி இல்லாத வரம்பு அடிப்படைச் சம்பளம், அகவிலைப்படி (DA) ஆகியவற்றிலிருந்து வருகிறது. சட்டப்படியான தொகை தொழிலாளர் சட்டத் தொகுப்புகளின் (labour codes) ஊதியத்திலிருந்து வருகிறது, அது அதிகமாக இருக்கலாம். " + SHORT,
    secs=[('பணிக்கொடை எப்படிக் கணக்கிடப்படுகிறது', [
        'வேலையில் சேர்ந்த தேதியிலிருந்து கடைசி வேலை நாள் வரை பணிக்காலத்தைக் கணக்கிடுங்கள். ஆறு மாதத்துக்கு மேலான பகுதி ஆண்டு முழு ஆண்டாகக் கணக்கிடப்படும்; ஆறு மாதம் அல்லது குறைவு விடப்படும்.',
        'கடைசி மாத ஊதியம்: அடிப்படைச் சம்பளமும் அகவிலைப்படியும் (DA). தொழிலாளர் சட்டத் தொகுப்புகளில், மற்ற படிகள் (HRA, சிறப்புப் படி போன்றவை) மொத்தச் சம்பளத்தில் பாதிக்கு மேல் இருந்தால், அதிகப்படியானது ஊதியத்தில் மீண்டும் சேர்க்கப்படும், ஊதியம் மொத்தச் சம்பளத்தில் 50%-க்குக் குறையாமல் இருக்க.',
        'சூத்திரம்: ஒவ்வொரு ஆண்டுக்கும் 15 நாள் ஊதியம், அதாவது மாத ஊதியம் × 15 ÷ 26 × பணி ஆண்டுகள். 26 என்பது மாதத்தின் வேலை நாட்கள்.',
        'சட்டப்படியான அதிகபட்ச வரம்பு ₹20 லட்சம். முதலாளி தன் விருப்பத்தில் அதிகம் தரலாம், ஆனால் பணிக்காலம் முழுவதும் ₹20 லட்சத்துக்கு மேல் வரி விலக்கு இல்லை.']),
          ('யாருக்குத் தகுதி', [
        'பெரும்பாலானவர்களுக்கு, நீங்கள் ராஜினாமா செய்யும்போது, ஓய்வு பெறும்போது அல்லது பணி நீக்கம் செய்யப்படும்போது தொடர்ந்து ஐந்து ஆண்டு பணி.',
        'நிலையான கால (fixed-term) ஊழியர்கள் ஓர் ஆண்டுக்குப் பிறகு தகுதி பெறுகிறார்கள்: சமூகப் பாதுகாப்புச் சட்டத் தொகுப்பு, 2020 (21 நவம்பர் 2025 முதல் அமலில்) அவர்களுக்குச் செய்த பணிக்கு ஏற்ற விகிதத்தில் பணிக்கொடை தருகிறது.',
        'மரணம் அல்லது இயலாமையில் குறைந்தபட்சப் பணிக்காலம் இல்லை: பணிக்கொடை உங்களுக்கோ உங்கள் நியமனதாரருக்கோ (nominee) கிடைக்கும்.',
        'கடும் தவறான நடத்தைக்காகப் பணி நீக்கம் செய்யப்பட்டால் பணிக்கொடை குறைக்கப்படலாம் அல்லது நிறுத்தப்படலாம். இது சட்டக் கேள்வி; வழக்கறிஞரிடம் கேளுங்கள்.']),
          ('வரி எப்படி விதிக்கப்படுகிறது', [
        'அரசு ஊழியர்கள்: முழுப் பணிக்கொடைக்கும் வரி இல்லை.',
        'பணிக்கொடைச் சட்டத்தின் கீழ் வரும் தனியார் முதலாளி: இந்த மூன்றில் மிகக் குறைவானது வரி இல்லாதது: ₹20 லட்சம் (பணிக்காலம் முழுவதற்கும்), 15 ÷ 26 × கடைசி மாத அடிப்படைச் சம்பளம், DA × ஆண்டுகள், உங்களுக்குக் கிடைத்தது.',
        'சட்டத்தின் கீழ் வராத தனியார் முதலாளி: ₹20 லட்சம், கடைசி 10 மாதங்களின் சராசரி அடிப்படைச் சம்பளம், DA-வில் பாதி × முடிந்த ஆண்டுகள், கிடைத்தது, இவற்றில் மிகக் குறைவானது.',
        'வரி இல்லாத பகுதி வருமான வரிச் சட்டம், 2025-இன் பிரிவு 19-இன் கீழ் (பழைய பிரிவு 10(10)) இரண்டு முறைகளிலும் சம்பளத்திலிருந்து கழிக்கப்படும். மீதி உங்கள் அடுக்கு விகிதங்களில் சம்பளம் போல வரிக்குட்பட்டது. வேலையில் இருக்கும்போது கிடைக்கும் பணிக்கொடை முழுவதும் வரிக்குட்பட்டது.'])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": 'உங்கள் வேலை',
    "Who is your employer": 'உங்கள் முதலாளி யார்',
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        'கடைகள், தொழிற்சாலைகள், சுரங்கங்கள், தோட்டங்கள், துறைமுகங்கள், ரயில்வே, 10 அல்லது அதற்கு மேற்பட்ட ஊழியர்கள் உள்ள பெரும்பாலான நிறுவனங்கள் இதில் அடங்கும். உறுதியாகத் தெரியாவிட்டால், முதலாவதைத் தேர்ந்தெடுங்கள்.',
    "A private employer covered by the gratuity law": 'பணிக்கொடைச் சட்டத்தின் கீழ் வரும் தனியார் முதலாளி',
    "A private employer not covered by it": 'அந்தச் சட்டத்தின் கீழ் வராத தனியார் முதலாளி',
    "Government (central, state or local body)": 'அரசு (மத்திய, மாநில அல்லது உள்ளாட்சி அமைப்பு)',
    "How your service ends": 'உங்கள் பணி எப்படி முடிகிறது',
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        'நீங்கள் இன்னும் வேலையில் இருந்தால், கொடுக்கப்பட்ட பணிக்கொடை மட்டும் போதும், உண்மையில் பெற்றது என்பதன் கீழ்.',
    "Resignation, retirement or termination": 'ராஜினாமா, ஓய்வு அல்லது பணி நீக்கம்',
    "A fixed-term contract ends": 'நிலையான கால ஒப்பந்தம் முடிகிறது',
    "Death or disablement": 'மரணம் அல்லது இயலாமை',
    "Still working (paid during the job)": 'இன்னும் வேலையில் (பணியின்போது கொடுக்கப்பட்டது)',
    "Date you joined": 'வேலையில் சேர்ந்த தேதி',
    "Your last working day": 'உங்கள் கடைசி வேலை நாள்',
    "The gratuity runs to the end of this day": 'பணிக்கொடை இந்த நாளின் இறுதி வரை கணக்கிடப்படும்',
    "Your pay each month": 'உங்கள் மாதச் சம்பளம்',
    "Per month, in the last month you were paid": 'மாதத்துக்கு, சம்பளம் பெற்ற கடைசி மாதத்தில்',
    "Dearness allowance": 'அகவிலைப்படி (DA)',
    "Per month, if your pay has it": 'மாதத்துக்கு, உங்கள் சம்பளத்தில் இருந்தால்',
    "Total monthly pay, all allowances included": 'மொத்த மாதச் சம்பளம், எல்லாப் படிகளும் சேர்த்து',
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        'அடிப்படை, DA, HRA, சிறப்புப் படி, முதலாளியின் PF மற்றும் பிற, எந்தப் பிடித்தத்துக்கும் முன். கீழே உள்ள 50% விதிக்குப் பயன்படும்.',
    "Apply the 50% rule of the labour codes": 'தொழிலாளர் சட்டத் தொகுப்புகளின் (labour codes) 50% விதியைப் பயன்படுத்தவும்',
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        'தொகுப்புகளின்படி, பணிக்கொடை கணக்கிடும்போது அடிப்படையும் DA-வும் மொத்தச் சம்பளத்தில் குறைந்தது பாதியாக இருக்க வேண்டும். அடிப்படை, DA மட்டும் பயன்படுத்த டிக்கை எடுங்கள்.',
    "Average monthly basic and DA of the last 10 months": 'கடைசி 10 மாதங்களின் சராசரி மாத அடிப்படைச் சம்பளமும் DA-வும்',
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        'சட்டத்தின் கீழ் வராத முதலாளிகளுக்கு மட்டும். இந்த மாதத்தின் அடிப்படை, DA பயன்படுத்த காலியாக விடுங்கள்.',
    "What you actually received, and earlier gratuity": 'உண்மையில் பெற்றது, முன்பு பெற்ற பணிக்கொடை',
    "Gratuity your employer paid or offered": 'உங்கள் முதலாளி கொடுத்த அல்லது வழங்க முன்வந்த பணிக்கொடை',
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        'இங்கே கணக்கிட்ட தொகையைப் பயன்படுத்த காலியாக விடுங்கள். அரசு ஊழியர்கள் இதை உள்ளிட வேண்டும்.',
    "Gratuity already treated as tax-free earlier in your career": 'உங்கள் பணிக்காலத்தில் முன்பு வரி இல்லாததாகக் கருதப்பட்ட பணிக்கொடை',
    "From earlier employers. The ₹20 lakh limit is for your whole career.": 'முந்தைய முதலாளிகளிடமிருந்து. ₹20 லட்சம் வரம்பு உங்கள் முழுப் பணிக்காலத்துக்கும் ஒன்றே.',
    "Your tax this year": 'இந்த ஆண்டு உங்கள் வரி',
    "Your other salary this year": 'இந்த ஆண்டு உங்கள் பிற சம்பளம்',
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        'இந்த வரி ஆண்டில் எல்லா முதலாளிகளிடமிருந்தும் மொத்த சம்பளம், நிலையான கழிவுக்கு முன், பணிக்கொடை சேர்க்காமல். ஏற்கனவே வேலை செய்த மாதங்களின் சம்பளத்தையும் சேர்க்கவும்.',
    "Over 60 or 80 changes the old regime only": '60 அல்லது 80 வயதைத் தாண்டுவது பழைய முறையை மட்டுமே மாற்றும்',
    "Other income and deductions": 'பிற வருமானமும் கழிவுகளும்',
    "Interest, rent after 30%, and so on": 'வட்டி, 30% கழிவுக்குப் பிறகான வாடகை போன்றவை',
    "Deductions in the old regime": 'பழைய முறையில் கழிவுகள்',
    "80C, 80D and the rest; ignored in the new regime": '80C, 80D மற்றும் பிற; புதிய முறையில் கணக்கில் கொள்ளப்படாது',
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": '80C, 80D மற்றும் பிற (இப்போது பிரிவுகள் 123 முதல் 154); புதிய முறையில் கணக்கில் கொள்ளப்படாது',  # R62 section numbers: add-only
    "Work out your full and final settlement": 'உங்கள் முழு மற்றும் இறுதித் தீர்வை (full and final) கணக்கிடுங்கள்',
    "Leave encashment calculator": 'விடுப்புப் பணமாக்கல் (leave encashment) கால்குலேட்டர்',
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": 'பணிக்கொடையைப் பார்க்க சேர்ந்த தேதியையும் கடைசி நாளையும் உள்ளிடுங்கள்.',
    "Enter the date you joined and your last working day.": 'சேர்ந்த தேதியையும் கடைசி வேலை நாளையும் உள்ளிடுங்கள்.',
    "Now enter your last working day to see your gratuity.": 'இப்போது பணிக்கொடையைப் பார்க்க உங்கள் கடைசி வேலை நாளை உள்ளிடுங்கள்.',
    "Your last working day must be on or after the day you joined.": 'கடைசி வேலை நாள் சேர்ந்த நாளிலோ அதற்குப் பிறகோ இருக்க வேண்டும்.',
    "Enter your monthly basic pay.": 'உங்கள் மாத அடிப்படைச் சம்பளத்தை உள்ளிடுங்கள்.',
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        'வேலையில் இருக்கும்போதே உங்களுக்குக் கொடுக்கப்பட்ட பணிக்கொடையை, உண்மையில் பெற்றது என்பதன் கீழ் உள்ளிடுங்கள்.',
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        'உங்களுக்குக் கொடுக்கப்பட்ட பணிக்கொடையை உள்ளிடுங்கள். அரசுப் பணிக்கொடை உங்கள் பணி விதிகளைப் பின்பற்றுகிறது, எனவே இந்தப் பக்கத்தால் அதைக் கணக்கிட முடியாது.',
    "Gratuity paid": 'கொடுக்கப்பட்ட பணிக்கொடை', "Gratuity received": 'பெற்ற பணிக்கொடை',
    "Tax-free": 'வரி இல்லாதது', "Taxable": 'வரிக்குட்பட்டது', "Extra tax this year": 'இந்த ஆண்டு கூடுதல் வரி', "You keep": 'உங்களுக்கு மீதம்',
    "Your service": 'உங்கள் பணிக்காலம்', "Years counted": 'கணக்கிடப்பட்ட ஆண்டுகள்',
    "A part year over six months counts as a full year": 'ஆறு மாதத்துக்கு மேலான பகுதி ஆண்டு முழு ஆண்டாகக் கணக்கிடப்படும்',
    "Completed years only": 'முடிந்த ஆண்டுகள் மட்டும்',
    "Monthly wages": 'மாத ஊதியம்', "Average monthly salary": 'சராசரி மாதச் சம்பளம்',
    "Last 10 months’ basic and DA": 'கடைசி 10 மாதங்களின் அடிப்படை, DA',
    "Gratuity by the formula": 'சூத்திரப்படி பணிக்கொடை',
    "Ceiling": 'உச்சவரம்பு', "The legal ceiling is ₹20 lakh": 'சட்டப்படியான உச்சவரம்பு ₹20 லட்சம்',
    "You have not qualified yet": 'நீங்கள் இன்னும் தகுதி பெறவில்லை',
    "As above": 'மேலே உள்ளபடி', "The amount you entered": 'நீங்கள் உள்ளிட்ட தொகை', "As you entered it": 'நீங்கள் உள்ளிட்டபடி',
    "Limit for tax-free": 'வரி இல்லாத வரம்பு', "₹20 lakh over your career": 'பணிக்காலம் முழுவதற்கும் ₹20 லட்சம்',
    "Tax-free formula amount": 'வரி இல்லாத சூத்திரத் தொகை',
    "15 ÷ 26 × basic and DA × years": '15 ÷ 26 × அடிப்படை, DA × ஆண்டுகள்',
    "15 ÷ 30 × average salary × completed years": '15 ÷ 30 × சராசரிச் சம்பளம் × முடிந்த ஆண்டுகள்',
    "Tax-free part": 'வரி இல்லாத பகுதி',
    "The least of the limit, the formula amount and the amount paid": 'வரம்பு, சூத்திரத் தொகை, கொடுக்கப்பட்ட தொகை ஆகியவற்றில் மிகக் குறைவானது',
    "Taxable part": 'வரிக்குட்பட்ட பகுதி', "Added to your salary": 'உங்கள் சம்பளத்துடன் சேர்க்கப்படும்',
    "Extra tax": 'கூடுதல் வரி',
    "Tax with the gratuity less tax without it, cess included": 'பணிக்கொடையுடன் வரும் வரியிலிருந்து, அது இல்லாமல் வரும் வரியைக் கழித்தது, செஸ் உட்பட',
    "Your gratuity": 'உங்கள் பணிக்கொடை', "Tax-free part plus taxable part": 'வரி இல்லாத பகுதியும் வரிக்குட்பட்ட பகுதியும்',
    "No gratuity is due yet": 'இன்னும் பணிக்கொடை வர வேண்டியதில்லை',
    "Government employees pay no tax on gratuity, under both regimes.": 'அரசு ஊழியர்கள் இரண்டு முறைகளிலும் பணிக்கொடைக்கு வரி கட்டுவதில்லை.',
    "Tax on it": 'அதன் மீது வரி', "All of it for government staff": 'அரசு ஊழியர்களுக்கு முழுவதும்',
    "None while you are still in the job": 'வேலையில் இருக்கும் வரை எதுவும் இல்லை', "All of it, added to your salary": 'முழுவதும், உங்கள் சம்பளத்துடன் சேர்க்கப்படும்',
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        '“வேலையில் இருக்கும்போதே கொடுக்கப்படும் பணிக்கொடைக்கு வரி உண்டு.” எனவே முழுத் தொகைக்கும் சம்பளமாக வரி.',
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        '<b>இன்னும் வேலையில்.</b> ஐந்து ஆண்டு தகுதிப் பணிக்காலம், 15 நாள் சூத்திரம், ₹20 லட்சம் வரம்பு ஆகியவை வேலையை விடும்போது கிடைக்கும் பணிக்கொடைக்குப் பொருந்தும், எனவே இங்கே பயன்படுத்தப்படவில்லை.',
    "Still in the job.": 'இன்னும் வேலையில்.',
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        'ஐந்து ஆண்டு தகுதிப் பணிக்காலம், 15 நாள் சூத்திரம், ₹20 லட்சம் வரம்பு ஆகியவை வேலையை விடும்போது கிடைக்கும் பணிக்கொடைக்குப் பொருந்தும், எனவே இங்கே பயன்படுத்தப்படவில்லை.',
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        '<b>நிலையான கால ஒப்பந்தம்.</b> சமூகப் பாதுகாப்புச் சட்டத் தொகுப்பின்படி (Code on Social Security), ஓர் ஆண்டுக்குப் பிறகு உங்கள் பணிக்காலத்துக்கு ஏற்ற விகிதத்தில் பணிக்கொடை கிடைக்கும்.',
    "Fixed-term contract.": 'நிலையான கால ஒப்பந்தம்.',
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        'சமூகப் பாதுகாப்புச் சட்டத் தொகுப்பின்படி (Code on Social Security), ஓர் ஆண்டுக்குப் பிறகு உங்கள் பணிக்காலத்துக்கு ஏற்ற விகிதத்தில் பணிக்கொடை கிடைக்கும்.',
    "The 50% rule.": '50% விதி.', "Ceiling.": 'உச்சவரம்பு.',
    "less than a day": 'ஒரு நாளுக்கும் குறைவு',
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", '$1 ஆண்டு'),
    (r"^(\d+) days?$", '$1 நாள்'),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", '$1 முதல் $2 வரை, கடைசி நாள் உட்பட'),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", 'மாத ஊதியம் × 15 ÷ 26 × $1 ஆண்டுகள்'),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", 'சராசரி மாதச் சம்பளம் × 15 ÷ 30 × $1 முடிந்த ஆண்டுகள்'),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     'அடிப்படை, DA $1 உங்கள் மொத்தச் சம்பளத்தில் பாதிக்கும் குறைவு, எனவே ஊதியம் $2-இல் 50%'),
    (r"^You need (\d+) years of service for this kind of exit$", 'இந்த வகை வெளியேற்றத்துக்கு $1 ஆண்டு பணிக்காலம் தேவை'),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", 'பணிக்காலம் முழுவதற்கும் ₹20 லட்சம், முன்பு பயன்படுத்திய $1 கழித்து'),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", 'உங்கள் பணிக்கொடை: $1$2$3'),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", 'இந்தப் பணிக்கொடையின் முழு $1$2$3-க்கும் வரி உண்டு'),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", 'உங்கள் பணிக்கொடை $1$2$3 முழுவதும் வரி இல்லாதது'),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     'வேலையில் இருக்கும்போதே கொடுக்கப்படும் பணிக்கொடைக்கு வரி இல்லாத பகுதி கிடையாது. அது உங்கள் சம்பளத்துடன் சேர்க்கப்படும், சுமார் $1 வரி ஆகும்.'),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     '$1 வரி இல்லாதது, $2-க்கு வரி, சுமார் $3 வரி ஆகும். கணக்கிடப்பட்ட பணிக்காலம்: $4.'),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", 'முழுவதும் வரி இல்லாதது. கணக்கிடப்பட்ட பணிக்காலம்: $1.'),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     'உங்கள் பணிக்காலம் $1; இந்த வகை வெளியேற்றத்துக்கு $2 ஆண்டு தேவை. உங்கள் கடைசி நாளில் சூத்திரப்படி $3 வந்திருக்கும். நீங்கள் நெருங்கிவிட்டீர்கள்; உங்கள் பணிக்காலத்தை ஐந்து ஆண்டுகளாகக் கணக்கிடுவார்களா என்று HR-இடம் கேளுங்கள்.'),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     'உங்கள் பணிக்காலம் $1; இந்த வகை வெளியேற்றத்துக்கு $2 ஆண்டு தேவை. உங்கள் கடைசி நாளில் சூத்திரப்படி $3 வந்திருக்கும்.'),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     'வரி என்பது, வரிக்குட்பட்ட பகுதியுடனும் அது இல்லாமலும் உங்கள் $1 வரியில் உள்ள வேறுபாடு, $2 முறை விகிதங்களில். ' + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     'வரி என்பது, அதனுடனும் அது இல்லாமலும் உங்கள் $1 வரியில் உள்ள வேறுபாடு, $2 முறை விகிதங்களில். ' + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     '<b>50% விதி.</b> உங்கள் அடிப்படை, DA மொத்தச் சம்பளத்தில் பாதிக்கும் குறைவு, எனவே தொழிலாளர் சட்டத் தொகுப்புகள் உங்கள் ஊதியத்தை $1 ஆக உயர்த்துகின்றன. வரி இல்லாத பகுதி இன்னும் அடிப்படை, DA-வை மட்டுமே ($2) கணக்கிடுகிறது, எனவே பணிக்கொடையில் $3-க்கு வரி உண்டு.'),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     'உங்கள் அடிப்படை, DA மொத்தச் சம்பளத்தில் பாதிக்கும் குறைவு, எனவே தொழிலாளர் சட்டத் தொகுப்புகள் உங்கள் ஊதியத்தை $1 ஆக உயர்த்துகின்றன. வரி இல்லாத பகுதி இன்னும் அடிப்படை, DA-வை மட்டுமே ($2) கணக்கிடுகிறது, எனவே பணிக்கொடையில் $3-க்கு வரி உண்டு.'),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     '<b>உச்சவரம்பு.</b> சூத்திரப்படி $1 வருகிறது, ஆனால் சட்டப்படி பணிக்கொடை ₹20 லட்சம் வரை மட்டுமே. அதற்கு மேல் உங்கள் முதலாளி கொடுப்பது அவர் விருப்பம், அதற்கு வரி உண்டு.'),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     'சூத்திரப்படி $1 வருகிறது, ஆனால் சட்டப்படி பணிக்கொடை ₹20 லட்சம் வரை மட்டுமே. அதற்கு மேல் உங்கள் முதலாளி கொடுப்பது அவர் விருப்பம், அதற்கு வரி உண்டு.'),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", 'என் பணிக்கொடை $1, அதில் $2 வரி இல்லாதது.'),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", 'வேலையில் இருக்கும்போதே எனக்குக் கொடுக்கப்பட்ட பணிக்கொடை $1, முழுவதும் வரிக்குட்பட்டது.'),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>ஓர் ஆண்டுக்குக் குறைவானது முடிவாகவில்லை.</b> நிலையான காலம் முடியும்போது பிரிவு 53 ஐந்து ஆண்டு நிபந்தனையை நீக்குகிறது, ஓர் ஆண்டு குறைந்தபட்சம் எதையும் சொல்லவில்லை. ஆனால் பணிக்கொடை “ஓர் ஆண்டு தொடர் பணிக்குப் பிறகு” தொடங்கும் என்று அரசின் செய்திக்குறிப்புகள் சொல்கின்றன. முதலாளி மறுக்கலாம்; காரணத்தை எழுத்தில் கேளுங்கள்.",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "இது கடைசி தேதி வரை நடந்த எழுத்து ஒப்பந்தத்துக்கானது. நீங்கள் முன்பே ராஜினாமா செய்திருந்தால், ஐந்து ஆண்டு நிபந்தனை இன்னும் பொருந்தலாம்.",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "ஆண்டின் ஒரு பகுதியை எப்படி எண்ணுவது என்று சட்டத் தொகுப்பு தெளிவாகச் சொல்லவில்லை, எனவே இதை மதிப்பீடாகக் கொள்ளுங்கள். இந்தப் பக்கத்தில் காட்டும் வரி முக்கிய முடிவுக்கானது, இந்தத் தொகைக்கானது அல்ல.",
    "Contract ended, death, still working, government job":
        "ஒப்பந்தம் முடிந்தது, இறப்பு, இன்னும் வேலையில், அரசு வேலை",
    "DA and total pay. Can raise your gratuity":
        "DA, மொத்தச் சம்பளம். இது பணிக்கொடையை அதிகரிக்கலாம்",
    "Salary, regime and age":
        "சம்பளம், முறை, வயது",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "ஓர் ஆண்டுக்குக் குறைவானது முடிவாகவில்லை. நிலையான காலம் முடியும்போது பிரிவு 53 ஐந்து ஆண்டு நிபந்தனையை நீக்குகிறது, ஓர் ஆண்டு குறைந்தபட்சம் எதையும் சொல்லவில்லை. ஆனால் பணிக்கொடை “ஓர் ஆண்டு தொடர் பணிக்குப் பிறகு” தொடங்கும் என்று அரசின் செய்திக்குறிப்புகள் சொல்கின்றன. முதலாளி மறுக்கலாம்; காரணத்தை எழுத்தில் கேளுங்கள்.",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "பணிபுரிந்த சரியான காலத்தின்படி: சுமார் $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "நிலையான கால ஒப்பந்தத்துக்கான பணிக்கொடை “விகிதாசார அடிப்படையில்” கொடுக்கப்படும் என்று சமூகப் பாதுகாப்புச் சட்டத் தொகுப்பு, 2020 சொல்கிறது: நீங்கள் வேலை செய்த காலத்துக்கு ஏற்ப. சரியாக $1 எனக் கணக்கிட்டால்: $2 × 15 ÷ 26 × $3 ஆண்டுகள் = $4$5."),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "ஊழியர் இறந்திருந்தால், பணிக்கொடை “விகிதாசார அடிப்படையில்” கொடுக்கப்படும் என்று சமூகப் பாதுகாப்புச் சட்டத் தொகுப்பு, 2020 சொல்கிறது: வேலை செய்த காலத்துக்கு ஏற்ப. ஊனத்துக்கு அது இப்படிச் சொல்லவில்லை. சரியாக $1 எனக் கணக்கிட்டால்: $2 × 15 ÷ 26 × $3 ஆண்டுகள் = $4$5."),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", $1 உச்சவரம்புக்குள் வைக்கப்பட்டது"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "இந்தப் பக்கத்தின் முக்கிய முடிவு $1 காட்டுகிறது, ஏனெனில் அது முழு ஆண்டுகளை மட்டும் எண்ணுகிறது."),
]
