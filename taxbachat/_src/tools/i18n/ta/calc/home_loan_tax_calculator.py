"""Tamil page ta/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = 'பழைய முறையில் '

PAGE = dict(
    name='வீட்டுக் கடன் (home loan) வரி கால்குலேட்டர்',
    title=f"வீட்டுக் கடன் வரி கால்குலேட்டர்: வட்டி, அசல், 80EE, 80EEA, தமிழில், {Y} | {C.SITE_NAME}",
    desc='கடன் கொடுத்தவரின் சான்றிதழிலிருந்து வட்டியையும் அசலையும் உள்ளிடுங்கள்: வீட்டுக் கடனால் இரண்டு முறைகளிலும் எவ்வளவு வரி மிச்சமாகிறது, சொந்த வீடு அல்லது வாடகை வீடு, தனியாக அல்லது இணை உரிமையாளருடன்.',
    blurb='வீட்டுக் கடனால் இரண்டு முறைகளிலும் எவ்வளவு வரி மிச்சம்: வட்டி, அசல், வாடகை வீடு, கூட்டுக் கடன்.',
    h1='வீட்டுக் கடன் (home loan) வரி கால்குலேட்டர்',
    lede='கடன் கொடுத்தவரின் சான்றிதழிலிருந்து இந்த ஆண்டின் வட்டியையும் அசலையும் உள்ளிட்டு, உங்கள் வீட்டுக் கடன் ஒவ்வொரு முறையிலும் எவ்வளவு வரியை மிச்சப்படுத்துகிறது என்று பாருங்கள்: நீங்கள் வசிக்கும் வீட்டுக்கோ வாடகைக்கு விட்ட வீட்டுக்கோ, தனியாகவோ இணை உரிமையாளருடனோ.',
    small='ஒரு வீடு, ஒரு கடன் என்றும், நீங்கள் வயதை உள்ளிடாவிட்டால் 60 வயதுக்குக் குறைவான குடியிருப்பாளர் (resident) என்றும், வீட்டிலிருந்து வேறு வருமானம் இல்லை என்றும் எடுத்துக்கொள்ளப்படுகிறது. ' + SHORT,
    secs=[('இது எப்படி வேலை செய்கிறது', [
        'நீங்கள் வசிக்கும் வீடு: பழைய முறையில் ஆண்டுக்கு ₹2 லட்சம் வரையிலான வட்டி வீட்டுச் சொத்து நஷ்டமாக உங்கள் வருமானத்திலிருந்து கழிக்கப்படும். கடன் பழுதுபார்ப்புக்கானதாக இருந்தால், அல்லது கடன் வாங்கிய ஆண்டின் முடிவிலிருந்து ஐந்து ஆண்டுகளுக்குப் பிறகு வீடு முடிந்தால், வரம்பு ₹30,000. புதிய முறையில் எதுவும் கிடைக்காது.',
        'வாடகைக்கு விட்ட வீடு: வாடகை கழித்தல் சொத்து வரி, கழித்தல் 30%, கழித்தல் முழு வட்டி. இரண்டு முறைகளிலும் வட்டி வாடகையிலிருந்து முழுவதும் கழிக்கப்படும். நஷ்டம் மீதமிருந்தால் பழைய முறை அதில் ₹2 லட்சம் வரை சம்பளத்திலிருந்து கழித்து, மீதியை 8 ஆண்டுகள் வரை கொண்டு செல்கிறது; புதிய முறை அதைக் கணக்கில் கொள்ளாது.',
        'அசலும் முத்திரைக் கட்டணமும்: பழைய முறையில் 80C-இல், உங்கள் EPF, PPF, காப்பீட்டுடன் அதே ₹1.5 லட்சத்துக்குள். இந்தக் கால்குலேட்டர் வீடு முடிந்த ஆண்டிலிருந்து அசலைக் கணக்கிடுகிறது.',
        'வீடு கைக்கு வருவதற்கு முந்தைய வட்டி: வீடு முடிந்த ஆண்டிலிருந்து ஐந்து சம பகுதிகளாகக் கழிக்கப்படும். நீங்கள் வசிக்கும் வீட்டுக்கு இது அதே ₹2 லட்சம் வரம்புக்குள்.',
        'கூட்டுக் கடன்: கடன் வாங்கியவராகவும் இருக்கும் ஒவ்வொரு இணை உரிமையாளரும் வட்டி, அசலில் தன் பங்கைக் கோருகிறார், தன் சொந்த ₹2 லட்சம், ₹1.5 லட்சம் வரம்புகளுடன்.']),
          ('சட்டம் இப்போது எங்கே இருக்கிறது', [
        'வட்டி: 1961 சட்டத்தின் பிரிவு 24(b) இப்போது வருமான வரிச் சட்டம், 2025-இன் பிரிவு 22. நஷ்டச் சரிக்கட்டலும் அடுத்த ஆண்டுகளுக்குக் கொண்டு செல்லலும்: பிரிவுகள் 109, 110.',
        'புதிய முறை: பிரிவு 202 (பழைய 115BAC) நீங்கள் வசிக்கும் வீட்டின் வட்டியையும் வீட்டுச் சொத்து நஷ்டத்தையும் கணக்கில் கொள்ளாது.',
        'அசலும் முத்திரைக் கட்டணமும்: 80C இப்போது பிரிவு 123. 80EE, 80EEA இப்போது பிரிவுகள் 130, 131, முந்தைய தேதிகள், வரம்புகளுடன்.'])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ' ஏனெனில் கடன் பழுதுபார்ப்புக்கானது, அல்லது கடன் வாங்கிய ஆண்டிலிருந்து ஐந்து ஆண்டுகளுக்குப் பிறகு வீடு கட்டி முடிக்கப்பட்டது',
    ", after 80EE or 80EEA": ', 80EE அல்லது 80EEA-க்குப் பிறகு', ", inside the same cap": ', அதே வரம்புக்குள்',
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": 'உங்கள் வீட்டுக் கடன்', "The home": 'வீடு',
    "I live in it, or it’s empty": 'நான் அதில் வசிக்கிறேன், அல்லது அது காலியாக உள்ளது', "It’s let out": 'அது வாடகைக்கு விடப்பட்டுள்ளது',
    "Interest this year": 'இந்த ஆண்டு வட்டி',
    "From your lender’s certificate, for the whole loan": 'முழுக் கடனுக்கும், கடன் கொடுத்தவரின் சான்றிதழிலிருந்து',
    "Principal repaid this year": 'இந்த ஆண்டு திருப்பிச் செலுத்திய அசல்',
    "Your share of the loan and home, %": 'கடனிலும் வீட்டிலும் உங்கள் பங்கு, %',
    "For a joint loan with a co-owner; blank for 100%": 'இணை உரிமையாளருடன் கூட்டுக் கடனுக்கு; 100% என்றால் காலியாக விடுங்கள்',
    "Rent you receive a year": 'ஆண்டுக்கு உங்களுக்குக் கிடைக்கும் வாடகை', "Your whole home’s rent": 'முழு வீட்டின் வாடகை',
    "Property tax you pay a year": 'ஆண்டுக்கு நீங்கள் கட்டும் சொத்து வரி',
    "The loan was to": 'கடன் எதற்கு', "Buy or build": 'வாங்க அல்லது கட்ட', "Repair or renovate": 'பழுதுபார்க்க அல்லது புதுப்பிக்க',
    "Bought under construction, first-home deductions, stamp duty": 'கட்டுமான நிலையில் வாங்கியது, முதல் வீடு, முத்திரைக் கட்டணம்',
    "When you got possession": 'வீடு உங்கள் கைக்கு வந்தபோது', "Or when building was completed": 'அல்லது கட்டுமானம் முடிந்தபோது',
    "Before April 2022, or none": 'ஏப்ரல் 2022-க்கு முன், அல்லது இல்லை', "2026-27, this year": '2026-27, இந்த ஆண்டு',
    "Not finished yet": 'இன்னும் முடியவில்லை',
    "Interest paid before that year, in total": 'அந்த ஆண்டுக்கு முன் கட்டிய வட்டி, மொத்தம்',
    "Before possession; it comes off in five parts": 'வீடு கைக்கு வருவதற்கு முன்; அது ஐந்து பகுதிகளாகக் கழிக்கப்படும்',
    "Finished more than five years after the year you borrowed": 'கடன் வாங்கிய ஆண்டிலிருந்து ஐந்து ஆண்டுகளுக்கு மேல் கழித்து முடிக்கப்பட்டது',
    "The limit for a home you live in drops to ₹30,000": 'நீங்கள் வசிக்கும் வீட்டுக்கான வரம்பு ₹30,000 ஆகக் குறைகிறது',
    "Extra deduction for a first home": 'முதல் வீட்டுக்குக் கூடுதல் கழிவு',
    "Only if the loan and home meet its conditions": 'கடனும் வீடும் அதன் நிபந்தனைகளைப் பூர்த்தி செய்தால் மட்டும்',
    "No, or not sure": 'இல்லை, அல்லது உறுதியாகத் தெரியாது',
    "80EE: loan sanctioned in 2016-17": '80EE: 2016-17-இல் அனுமதிக்கப்பட்ட கடன்',
    "80EEA: loan sanctioned April 2019 to March 2022": '80EEA: ஏப்ரல் 2019 முதல் மார்ச் 2022 வரை அனுமதிக்கப்பட்ட கடன்',
    "Stamp duty and registration paid this year": 'இந்த ஆண்டு கட்டிய முத்திரைக் கட்டணமும் பதிவுக் கட்டணமும்',
    "For 80C, in the year you bought": '80C-க்கு, வாங்கிய ஆண்டில்',
    "Tax-free HRA you claim": 'நீங்கள் கோரும் வரி இல்லாத HRA',
    "Old regime only; work it out with the HRA calculator": 'பழைய முறையில் மட்டும்; HRA கால்குலேட்டரில் கணக்கிடுங்கள்',
    "Interest and the like": 'வட்டி போன்றவை', "Your other old-regime deductions": 'பழைய முறையில் உங்கள் பிற கழிவுகள்',
    "Your own EPF a year": 'ஆண்டுக்கு உங்கள் சொந்த EPF',
    "It shares the ₹1.5 lakh 80C limit with the principal": 'இது ₹1.5 லட்சம் 80C வரம்பை அசலுடன் பகிர்கிறது',
    "Other 80C: PPF, ELSS, insurance, school fees": 'பிற 80C: PPF, ELSS, காப்பீடு, பள்ளிக் கட்டணம்',
    "Other deductions: 80D, NPS and the like": 'பிற கழிவுகள்: 80D, NPS போன்றவை',
    "Prepay the loan or not?": 'கடனை முன்கூட்டியே அடைக்கலாமா வேண்டாமா?',
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": 'உங்கள் பங்கு 0%-க்கு மேலாகவும் அதிகபட்சம் 100% ஆகவும் இருக்க வேண்டும்.',
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        'கடன் கொடுத்தவரின் சான்றிதழிலிருந்து, இந்த ஆண்டு நீங்கள் கட்டும் வட்டியையும் அசலையும் உள்ளிடுங்கள்.',
    "The property tax is more than the rent. Check the two figures.": 'சொத்து வரி வாடகையை விட அதிகம். இரண்டு தொகைகளையும் சரிபாருங்கள்.',
    "Nothing to deduct until the home is finished: <em>₹0</em>": 'வீடு முடியும் வரை கழிக்க எதுவும் இல்லை: <em>₹0</em>',
    "Nothing to deduct until the home is finished: ₹0": 'வீடு முடியும் வரை கழிக்க எதுவும் இல்லை: ₹0',
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        'வீடு கைக்கு வருவதற்கு முன் கட்டும் வட்டி, வீடு முடிந்த ஆண்டிலிருந்து ஐந்து சம பகுதிகளாகக் கழிக்கப்படும்; இந்தக் கால்குலேட்டர் அப்போதிலிருந்து மட்டுமே அசலை 80C-க்குக் கணக்கிடுகிறது.',
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        'இதனால் எவ்வளவு வரி மிச்சமாகிறது, எந்த முறை குறைவு என்று பார்க்க உங்கள் சம்பளம் அல்லது பிற வருமானத்தைச் சேர்க்கவும்.',
    "Keep every interest certificate.": 'ஒவ்வொரு வட்டிச் சான்றிதழையும் பத்திரமாக வையுங்கள்.',
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        'வீடு முடிந்த ஆண்டுக்கு முந்தைய மார்ச் 31 வரை கட்டிய வட்டியைக் கூட்டுங்கள்; அப்போதிலிருந்து ஐந்து ஆண்டுகள் ஒவ்வொரு ஆண்டும் அதில் ஐந்தில் ஒரு பங்கு கழிக்கப்படும்.',
    "The new regime can’t use the loss.": 'புதிய முறையில் அந்த நஷ்டத்தைப் பயன்படுத்த முடியாது.',
    "The new regime is still cheaper.": 'புதிய முறை இன்னும் குறைவு.',
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        'நீங்கள் HRA-வும் கோருகிறீர்கள்: நீங்கள் வாடகை வீட்டில் வசித்தால் மட்டுமே அது பொருந்தும், எ.கா. உங்கள் சொந்த வீடு வேறு நகரில் இருந்தால் அல்லது இன்னும் கட்டப்பட்டுக்கொண்டிருந்தால்.',
    "Your share of the interest": 'வட்டியில் உங்கள் பங்கு', "Rent after property tax": 'சொத்து வரிக்குப் பிறகு வாடகை',
    "Less 30% for repairs": 'கழிக்க: பழுதுபார்ப்புக்கு 30%', "Interest deducted, old regime": 'கழிக்கப்பட்ட வட்டி, பழைய முறை',
    "Interest above the limit": 'வரம்புக்கு மேலான வட்டி', "Principal and stamp duty in 80C": '80C-இல் அசலும் முத்திரைக் கட்டணமும்',
    "Income or loss from the house": 'வீட்டிலிருந்து வருமானம் அல்லது நஷ்டம்', "Loss carried forward, old regime": 'அடுத்த ஆண்டுகளுக்குக் கொண்டு சென்ற நஷ்டம், பழைய முறை',
    "Loss lost in the new regime": 'புதிய முறையில் இழந்த நஷ்டம்', "Old regime tax": 'பழைய முறை வரி',
    "Your co-owner’s share: interest": 'உங்கள் இணை உரிமையாளரின் பங்கு: வட்டி', "Your co-owner’s share: principal": 'உங்கள் இணை உரிமையாளரின் பங்கு: அசல்',
    "Your share": 'உங்கள் பங்கு', "Rent less property tax": 'வாடகையிலிருந்து சொத்து வரியைக் கழித்தது',
    "Less 30% standard deduction": 'கழிக்க: 30% நிலையான கழிவு', "Whatever you spend on repairs": 'பழுதுபார்ப்புக்கு நீங்கள் எவ்வளவு செலவழித்தாலும்',
    "Less interest": 'கழிக்க: வட்டி', "In full, in both regimes": 'முழுவதும், இரண்டு முறைகளிலும்', "Interest": 'வட்டி',
    "Pre-construction interest": 'கட்டுமானத்துக்கு முந்தைய வட்டி', "Income from the house": 'வீட்டிலிருந்து வருமானம்',
    "Loss from the house, old regime": 'வீட்டிலிருந்து நஷ்டம், பழைய முறை', "Negative is a loss": 'எதிர்மறை என்றால் நஷ்டம்',
    "Set off against other income, old regime": 'பிற வருமானத்துக்கு எதிராகச் சரிக்கட்டியது, பழைய முறை',
    "Carried forward, old regime": 'அடுத்த ஆண்டுகளுக்குக் கொண்டு சென்றது, பழைய முறை',
    "Against house income for up to 8 years": '8 ஆண்டுகள் வரை வீட்டு வருமானத்துக்கு எதிராக',
    "80C room left": '80C-இல் மீதமுள்ள இடம்', "Principal and stamp duty used": 'பயன்படுத்திய அசலும் முத்திரைக் கட்டணமும்',
    "Old regime tax without the loan": 'கடன் இல்லாமல் பழைய முறை வரி',
    "New regime tax without the loan": 'கடன் இல்லாமல் புதிய முறை வரி', "New regime tax with it": 'கடனுடன் புதிய முறை வரி',
    "Interest comes off the rent; a loss isn’t set off": 'வட்டி வாடகையிலிருந்து கழிக்கப்படும்; நஷ்டம் சரிக்கட்டப்படாது',
    "Nothing for a home you live in": 'நீங்கள் வசிக்கும் வீட்டுக்கு எதுவும் இல்லை', "Saved": 'மிச்சம்',
    "Cheaper regime without the loan minus cheaper regime with it": 'கடன் இல்லாமல் குறைந்த வரி முறை கழித்தல் கடனுடன் குறைந்த வரி முறை',
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        'பழைய முறை, நீங்கள் வசிக்கும் வீட்டின் வட்டி, அசல், முத்திரைக் கட்டணம், 80EE அல்லது 80EEA ஆகியவற்றைக் கணக்கிடுகிறது; புதிய முறை வாடகைக்கு விட்ட வீட்டின் வட்டியை மட்டும், அதன் வாடகைக்கு எதிராகக் கணக்கிடுகிறது.',
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        'பழைய முறையைப் பயன்படுத்த, கடைசி தேதிக்குள் ரிட்டர்ன் தாக்கல் செய்ய வேண்டும்; பெரும்பாலான சம்பளதாரர்களுக்கு ஜூலை 31.',
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        '80EE-க்கு 1 ஏப்ரல் 2016 முதல் 31 மார்ச் 2017 வரை அனுமதிக்கப்பட்ட, ₹35 லட்சம் வரையிலான கடன், ₹50 லட்சம் வரை மதிப்புள்ள வீடு, அப்போது வேறு வீடு சொந்தமாக இல்லாதது தேவை.',
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        '80EEA-க்கு 1 ஏப்ரல் 2019 முதல் 31 மார்ச் 2022 வரை அனுமதிக்கப்பட்ட கடன், ₹45 லட்சம் வரை முத்திரைக் கட்டண மதிப்புள்ள வீடு, அப்போது வேறு வீடு சொந்தமாக இல்லாதது, 80EE-இன் கீழ் கோரிக்கை இல்லாதது தேவை.',
    "Interest deducted": 'கழிக்கப்பட்ட வட்டி', "Principal in 80C": '80C-இல் அசல்', "80EE or 80EEA": '80EE அல்லது 80EEA',
    "Saved by the loan": 'கடனால் மிச்சம்', "Loss not used": 'பயன்படுத்தப்படாத நஷ்டம்', "Principal": 'அசல்',
    "Tax without the loan": 'கடன் இல்லாமல் வரி', "Tax with the loan": 'கடனுடன் வரி',
    "My home isn’t finished yet, so nothing is deductible this year.": 'என் வீடு இன்னும் முடியவில்லை, எனவே இந்த ஆண்டு கழிக்க எதுவும் இல்லை.',
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + 'நீங்கள் <em>$1</em> கழிக்கலாம்'),
    (r"^You can deduct " + A + r" in the old regime$", _HL + 'நீங்கள் $1 கழிக்கலாம்'),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", 'உங்கள் வீட்டுக் கடன் இந்த ஆண்டு <em>$1</em> வரியை மிச்சப்படுத்துகிறது'),
    (r"^Your home loan saves " + A + r" in tax this year$", 'உங்கள் வீட்டுக் கடன் இந்த ஆண்டு $1 வரியை மிச்சப்படுத்துகிறது'),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     'பழைய முறை: $1 (கடன் இல்லாததை விட $2 குறைவு). புதிய முறை: $3 ($4 குறைவு). $5 முறை $6 குறைவு.'),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     'பழைய முறை: $1 (கடன் இல்லாததை விட $2 குறைவு). புதிய முறை: $3 ($4 குறைவு). $5 முறை குறைவு.'),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     'பழைய முறை: $1 (கடன் இல்லாததை விட $2 குறைவு). புதிய முறை: $3, இதில் நீங்கள் வசிக்கும் வீட்டுக்கு எதுவும் கிடைக்காது. $4 முறை $5 குறைவு.'),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     'பழைய முறை: $1 (கடன் இல்லாததை விட $2 குறைவு). புதிய முறை: $3, இதில் நீங்கள் வசிக்கும் வீட்டுக்கு எதுவும் கிடைக்காது. $4 முறை குறைவு.'),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", '$1 வட்டிக்குக் கழிவு இல்லை.'),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + 'நீங்கள் வசிக்கும் வீட்டுக்கு ஆண்டுக்கு $1 வரம்பு$2$3. வீட்டை வாடகைக்கு விட்டால் முழு வட்டியும் வாடகைக்கு எதிராகக் கணக்கில் வரும்.'),
    (r"^" + A + r" of the loss carries forward\.$", 'நஷ்டத்தில் $1 அடுத்த ஆண்டுகளுக்குச் செல்கிறது.'),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + 'வீட்டுச் சொத்து நஷ்டத்தில் ₹2 லட்சம் மட்டுமே இந்த ஆண்டு உங்கள் பிற வருமானத்திலிருந்து கழிக்கப்படும்; மீதியை அடுத்த 8 ஆண்டுகளில் வீட்டுச் சொத்து வருமானத்துக்கு எதிராகச் சரிக்கட்டலாம். புதிய முறையில் முழு $1 நஷ்டமும் இழக்கப்படும்.'),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     'வீட்டிலிருந்து வரும் உங்கள் $1 நஷ்டம் புதிய முறையில் உங்கள் சம்பளத்தையோ பிற வருமானத்தையோ குறைக்க முடியாது, அடுத்த ஆண்டுகளுக்கும் கொண்டு செல்ல முடியாது. பழைய முறையில் அது முழுவதும் இந்த ஆண்டே கழிக்கப்படும்.'),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     'புதிய முறையில் நீங்கள் வசிக்கும் வீட்டுக்கு எதுவும் கிடைக்காது, இருந்தும் கடனுடனும் பழைய முறை உங்களுக்கு $1 அதிகம் ஆகிறது. உங்கள் பழைய முறைக் கழிவுகள் இன்னும் அதிகமாக இருந்தால் மட்டுமே வட்டியும் அசலும் உதவும்.'),
    (r"^Pre-construction interest, part (\d) of 5$", 'கட்டுமானத்துக்கு முந்தைய வட்டி, 5-இல் பகுதி $1'),
    (r"^(80EEA?) on interest above the limit$", 'வரம்புக்கு மேலான வட்டிக்கு $1'),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", 'வட்டி $2, அசல் $3 ஆகியவற்றில் $1'),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", 'நீங்கள் வசிக்கும் வீட்டுக்கு $1 வரம்பு, பழைய முறையில் மட்டும்'),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", '$1 ÷ 5, 5-இல் பகுதி $2$3'),
    (r"^Up to " + _RS + r" a year$", 'ஆண்டுக்கு $1 வரை'),
    (r"^Interest above the limit, up to " + A + r"$", 'வரம்புக்கு மேலான வட்டி, $1 வரை'),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", '$1, EPF $2, பிற 80C $3 கழித்து'),
    (r"^" + A + r" paid$", '$1 கட்டியது'),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     'கடன் வாங்கியவராகவும் இருந்து தன் சொந்தப் பணத்திலிருந்து கட்டும் ஒவ்வொரு இணை உரிமையாளரும், தன் சொந்த ரிட்டர்னில் தன் பங்கைக் கோருகிறார், தன் சொந்த $1, $2 வரம்புகளுடன்.'),
    (r"^My home loan saves me " + A + r" in tax this year\.$", 'என் வீட்டுக் கடன் இந்த ஆண்டு எனக்கு $1 வரியை மிச்சப்படுத்துகிறது.'),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; பிற வருமானமும் வயதும்",
    "Joint loan, or a loan for repairs":
        "கூட்டுக் கடன், அல்லது பழுதுபார்ப்புக்கான கடன்",
    "Can lower what you can claim":
        "நீங்கள் கோரக்கூடியதை இது குறைக்கலாம்",
})
