"""Tamil page ta/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name='வாடகை வருமான வரி கால்குலேட்டர்',
    title=f"வாடகை வருமான வரி கால்குலேட்டர்: 30% கழிவு, வட்டி, TDS, தமிழில், {Y} | {C.SITE_NAME}",
    desc='வாடகைக்கு விட்ட வீட்டின் வாடகையையும் செலவுகளையும் உள்ளிடுங்கள்: வீட்டிலிருந்து வருமானம் அல்லது நஷ்டம், 30% கழிவு, சொத்து வரி, கடன் வட்டி, குடியிருப்பவரின் TDS, இரண்டு முறைகளிலும் வரி.',
    blurb='வாடகைக்கு விட்ட வீட்டுக்கான வரி: 30% கழிவு, சொத்து வரி, கடன் வட்டி, நஷ்டம், இணை உரிமையாளர்கள், TDS, இரண்டு முறைகளிலும்.',
    h1='வாடகை வருமான வரி கால்குலேட்டர்',
    lede='வாடகைக்கு விட்ட வீட்டின் வாடகையையும் அதற்கான உங்கள் செலவுகளையும் உள்ளிடுங்கள். வீட்டுச் சொத்திலிருந்து வருமானம் அல்லது நஷ்டம், நஷ்டத்தில் எவ்வளவு இப்போது பயன்படும், உங்கள் குடியிருப்பவர் எவ்வளவு TDS பிடிக்கலாம், பழைய, புதிய முறைகளில் உங்கள் வரி ஆகியவை தெரியும்.',
    small='வாடகை வீட்டுச் சொத்து வருமானமாகக் கருதப்படுகிறது. வீடு குடியிருப்புக்கானது, நீங்கள் குறைவான மாதங்களை உள்ளிடாவிட்டால் முழு வரி ஆண்டும் வாடகைக்கு இருந்தது, வீடு உங்களுடையது, 2% அல்லது 10% TDS குடியிருப்பவரின் வகையைப் பொறுத்தது என்று எடுத்துக்கொள்ளப்படுகிறது. வெளிநாட்டில் கட்டிய வட்டி, வீட்டின் வணிகப் பயன்பாடு, பொருளாக வரும் வாடகை சேர்க்கப்படவில்லை. ' + SHORT,
    secs=[('இது எப்படி வேலை செய்கிறது', [
        'ஆண்டு மதிப்பு (annual value): வீட்டுக்குக் கிடைக்கக்கூடிய வாடகை, உங்களுக்குக் கிடைக்கும் வாடகை இரண்டில் அதிகமானது. ஆண்டின் ஒரு பகுதி வீடு காலியாக இருந்து, கிடைக்கக்கூடியதை விட வாடகை குறைவாக இருந்தால், கிடைத்த வாடகையே.',
        'சொத்து வரியைக் கழியுங்கள்: ஆண்டில் நீங்கள் கட்டிய நகராட்சி வரி கழிக்கப்படும். குடியிருப்பவர் கட்டிய வரி அல்ல.',
        '30% கழியுங்கள்: மீதமுள்ளதில் 30%, பழுதுபார்ப்பு, பராமரிப்புக்கு. பில்கள் தேவையில்லை.',
        'வட்டியைக் கழியுங்கள்: வீட்டுக் கடனின் முழு வட்டி, வரம்பு இல்லை. வீடு முடிவதற்கு முந்தைய வட்டி ஐந்து பகுதிகளாக வரும்.',
        'மீதிக்கு வரி: லாபம் உங்கள் பிற வருமானத்துடன் சேரும். நஷ்டம் பழைய முறையில் ₹2 லட்சம் வரை கழிக்கப்படும், புதிய முறையில் இல்லவே இல்லை.']),
          ('கவனிக்க', [
        '30%-இலேயே பழுதுபார்ப்பு, வாடகை வசூல், பராமரிப்பு ஆகிய எல்லாச் செலவும் அடங்கும்; பழுதுபார்ப்பைத் தனியாகக் கழிக்காதீர்கள்.',
        'TDS பிடிக்கப்பட்டிருந்தாலும் முழு வாடகையையும் காட்டுங்கள், பிறகு Form 26AS-இலிருந்து TDS வரவைப் பெறுங்கள்.',
        'தனிநபர் அல்லது HUF குடியிருப்பவர், வாடகை மாதம் ₹50,000-க்கு மேல் இருந்தால் 2% பிடிக்கிறார்; கம்பெனி அல்லது கூட்டாண்மை நிறுவனம் கட்டடத்துக்கு 10% (பிரிவு 393).',
        'புதிய முறையில் வாடகை வீட்டின் நஷ்டம் உங்கள் சம்பள வரியைக் குறைக்காது, நிரந்தரமாக இழக்கப்படும். நஷ்டம் பெரியதாக இருந்தால் இரண்டு முறைகளையும் ஒப்பிடுங்கள்.',
        'பத்திரத்தில் பங்குகள் குறிப்பிடப்பட்டு, ஒவ்வொருவரும் தன் சொந்தப் பணத்திலிருந்து கட்டியிருந்தால், இணை உரிமையாளர்கள் தங்கள் பங்கைத் தனித்தனியாகக் காட்டுகிறார்கள்.'])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": 'வாடகை', "Rent you get each month": 'ஒவ்வொரு மாதமும் உங்களுக்குக் கிடைக்கும் வாடகை', "From your tenant, before any TDS they cut": 'உங்கள் குடியிருப்பவரிடமிருந்து, அவர் பிடிக்கும் TDS-க்கு முன்',
    "Months the home was let out": 'வீடு வாடகைக்கு விடப்பட்ட மாதங்கள்',
    "Blank means all 12. Fewer means it stood empty for part of the year": 'காலியாக விட்டால் 12 மாதங்களும். குறைவு என்றால் ஆண்டின் ஒரு பகுதி காலியாக இருந்தது',
    "Rent it could fetch each month": 'ஒவ்வொரு மாதமும் கிடைக்கக்கூடிய வாடகை',
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        'உங்களுக்குக் கிடைக்கும் வாடகையை விட அதிகமாக இருந்தால் மட்டும், எ.கா. சந்தையை விடக் குறைவான வாடகை. காலியாக விட்டால்: உங்களுக்குக் கிடைக்கும் வாடகை',
    "Rent you could not recover this year": 'இந்த ஆண்டு வசூலிக்க முடியாத வாடகை',
    "Rent a tenant never paid, which you tried to recover. See the rules below": 'குடியிருப்பவர் கட்டவே இல்லாத, நீங்கள் வசூலிக்க முயன்ற வாடகை. கீழே உள்ள விதிகளைப் பாருங்கள்',
    "Your share of the home, %": 'வீட்டில் உங்கள் பங்கு, %',
    "Co-owners each report their own share. Blank means you own all of it": 'இணை உரிமையாளர்கள் ஒவ்வொருவரும் தங்கள் பங்கைத் தெரிவிக்கிறார்கள். காலியாக விட்டால் முழுவதும் உங்களுடையது',
    "What you pay": 'நீங்கள் கட்டுவது', "Property tax you paid this year": 'இந்த ஆண்டு நீங்கள் கட்டிய சொத்து வரி',
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": 'நகராட்சிக்கு, இந்த வரி ஆண்டில் நீங்கள் கட்டிய வரி, எந்த ஆண்டுக்கானதாக இருந்தாலும்',
    "Home-loan interest for the year": 'ஆண்டுக்கான வீட்டுக் கடன் வட்டி',
    "For the whole home; your share is worked out for you. No cap on a let-out home": 'முழு வீட்டுக்கும்; உங்கள் பங்கு கணக்கிடப்படும். வாடகைக்கு விட்ட வீட்டுக்கு வரம்பு இல்லை',
    "Interest paid before the home was finished": 'வீடு முடிவதற்கு முன் கட்டிய வட்டி',
    "Home finished this year: part 1 of 5": 'வீடு இந்த ஆண்டு முடிந்தது: 5-இல் பகுதி 1', "Finished last year: part 2 of 5": 'கடந்த ஆண்டு முடிந்தது: 5-இல் பகுதி 2',
    "Finished 2 years ago: part 3 of 5": '2 ஆண்டுகளுக்கு முன் முடிந்தது: 5-இல் பகுதி 3', "Finished 3 years ago: part 4 of 5": '3 ஆண்டுகளுக்கு முன் முடிந்தது: 5-இல் பகுதி 4',
    "Finished 4 years ago: part 5 of 5": '4 ஆண்டுகளுக்கு முன் முடிந்தது: 5-இல் பகுதி 5',
    "It is claimed in five equal parts from the year the home is finished": 'வீடு முடிந்த ஆண்டிலிருந்து ஐந்து சம பகுதிகளாகக் கோரப்படுகிறது',
    "Total interest paid before it was finished": 'வீடு முடிவதற்கு முன் கட்டிய மொத்த வட்டி', "All of it, from your lender’s certificates": 'முழுவதும், கடன் கொடுத்தவரின் சான்றிதழ்களிலிருந்து',
    "House property loss brought forward": 'முந்தைய ஆண்டுகளிலிருந்து கொண்டு வந்த வீட்டுச் சொத்து நஷ்டம்',
    "From earlier tax years, up to 8 years back; used against this year’s rent first": 'முந்தைய வரி ஆண்டுகளிலிருந்து, 8 ஆண்டுகள் வரை; முதலில் இந்த ஆண்டின் வாடகைக்கு எதிராகப் பயன்படும்',
    "Your tenant": 'உங்கள் குடியிருப்பவர்', "Who pays you rent": 'உங்களுக்கு வாடகை கொடுப்பவர் யார்', "An individual or HUF": 'தனிநபர் அல்லது HUF',
    "A company, firm or audited business": 'கம்பெனி, கூட்டாண்மை நிறுவனம் அல்லது தணிக்கை செய்யப்படும் வணிகம்', "Decides the TDS rate, if any": 'TDS விகிதத்தை, இருந்தால், இதுவே தீர்மானிக்கிறது',
    "Your other income, to work out the tax": 'வரியைக் கணக்கிட, உங்கள் பிற வருமானம்', "Other income a year": 'ஆண்டுக்குப் பிற வருமானம்',
    "Old-regime deductions": 'பழைய முறைக் கழிவுகள்',
    "80C, 80D, NPS and the rest, for the old regime only": '80C, 80D, NPS மற்றும் பிற, பழைய முறைக்கு மட்டும்',
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": '80C, 80D, NPS மற்றும் பிற (இப்போது பிரிவுகள் 123 முதல் 154), பழைய முறைக்கு மட்டும்',  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": 'ஒவ்வொரு மாதமும் உங்களுக்குக் கிடைக்கும் வாடகையை உள்ளிடுங்கள்.',
    "Your share should be more than 0% and at most 100%.": 'உங்கள் பங்கு 0%-க்கு மேலாகவும் அதிகபட்சம் 100% ஆகவும் இருக்க வேண்டும்.',
    "Months let out should be between 0 and 12.": 'வாடகைக்கு விட்ட மாதங்கள் 0 முதல் 12 வரை இருக்க வேண்டும்.',
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        'வீட்டிலிருந்து உங்கள் வருமானத்தைப் பார்க்க, உங்களுக்குக் கிடைக்கும் மாத வாடகையை, அல்லது நீங்கள் கட்டும் வட்டியையும் சொத்து வரியையும் உள்ளிடுங்கள்.',
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        'வசூலிக்க முடியாத வாடகை, வாடகைக்கு விட்ட மாதங்களின் வாடகையை விட அதிகம். இரண்டு தொகைகளையும் சரிபாருங்கள்.',
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        'புதிய முறையில் நஷ்டம் உங்கள் பிற வருமானத்தைக் குறைக்க முடியாது, எனவே அங்கே உங்கள் வரி மாறாது.',
    "Vacancy relief.": 'காலியிட நிவாரணம்.', "The annual value is the higher figure.": 'ஆண்டு மதிப்பு அதிகமான தொகையே.',
    "Your tenant should cut tax.": 'உங்கள் குடியிருப்பவர் வரி பிடிக்க வேண்டும்.',
    "Annual value": 'ஆண்டு மதிப்பு (annual value)', "Annual value, your share": 'ஆண்டு மதிப்பு, உங்கள் பங்கு',
    "Less property tax you paid": 'கழிக்க: நீங்கள் கட்டிய சொத்து வரி', "Less 30% standard deduction": 'கழிக்க: 30% நிலையான கழிவு',
    "Less home-loan interest": 'கழிக்க: வீட்டுக் கடன் வட்டி', "Less loss brought forward": 'கழிக்க: கொண்டு வந்த நஷ்டம்',
    "Loss from house property": 'வீட்டுச் சொத்திலிருந்து நஷ்டம்', "Income or loss from house property": 'வீட்டுச் சொத்திலிருந்து வருமானம் அல்லது நஷ்டம்',
    "Carried forward, old regime": 'அடுத்த ஆண்டுகளுக்குக் கொண்டு சென்றது, பழைய முறை',
    "Earlier loss still to carry forward": 'இன்னும் கொண்டு செல்ல வேண்டிய முந்தைய நஷ்டம்', "New regime tax": 'புதிய முறை வரி',
    "TDS your tenant may cut": 'உங்கள் குடியிருப்பவர் பிடிக்கக்கூடிய TDS',
    "Rent for the year": 'ஆண்டு வாடகை', "Less rent you couldn’t recover": 'கழிக்க: வசூலிக்க முடியாத வாடகை',
    "Left out if the tenant defaulted and you took the steps the rules ask": 'குடியிருப்பவர் கட்டத் தவறி, விதிகள் கேட்கும் நடவடிக்கைகளை நீங்கள் எடுத்திருந்தால் விடப்படும்',
    "Rent it could fetch": 'கிடைக்கக்கூடிய வாடகை',
    "Empty part of the year and the rent is lower, so the rent received": 'ஆண்டின் ஒரு பகுதி காலியாக இருந்தது, வாடகையும் குறைவு, எனவே பெற்ற வாடகை',
    "The higher of the rent it could fetch and the rent received": 'கிடைக்கக்கூடிய வாடகை, பெற்ற வாடகை இரண்டில் அதிகமானது',
    "Your share": 'உங்கள் பங்கு', "Less property tax paid": 'கழிக்க: கட்டிய சொத்து வரி',
    "Tax you paid to the local body in the year": 'ஆண்டில் உள்ளாட்சி அமைப்புக்கு நீங்கள் கட்டிய வரி',
    "Tax you paid to the local body in the year, your share": 'ஆண்டில் உள்ளாட்சி அமைப்புக்கு நீங்கள் கட்டிய வரி, உங்கள் பங்கு',
    "Net annual value": 'நிகர ஆண்டு மதிப்பு', "Less 30%": 'கழிக்க: 30%', "A flat allowance for repairs; no bills needed": 'பழுதுபார்ப்புக்கான நிலையான கழிவு; பில்கள் தேவையில்லை',
    "Less interest": 'கழிக்க: வட்டி', "In full for a let-out home": 'வாடகைக்கு விட்ட வீட்டுக்கு முழுவதும்', "In full for a let-out home, your share": 'வாடகைக்கு விட்ட வீட்டுக்கு முழுவதும், உங்கள் பங்கு',
    "Less pre-construction interest": 'கழிக்க: கட்டுமானத்துக்கு முந்தைய வட்டி',
    "Set off against house property income only": 'வீட்டுச் சொத்து வருமானத்துக்கு எதிராக மட்டும் சரிக்கட்டப்படும்', "A minus sign is a loss": 'கழித்தல் குறி என்றால் நஷ்டம்',
    "Set off this year, old regime": 'இந்த ஆண்டு சரிக்கட்டியது, பழைய முறை', "Up to ₹2 lakh against other income (section 109)": 'பிற வருமானத்துக்கு எதிராக ₹2 லட்சம் வரை (பிரிவு 109)',
    "Carried forward": 'அடுத்த ஆண்டுகளுக்குக் கொண்டு செல்லப்பட்டது', "Up to 8 years, against house property income (section 110)": '8 ஆண்டுகள் வரை, வீட்டுச் சொத்து வருமானத்துக்கு எதிராக (பிரிவு 110)',
    "Old regime tax without the house": 'வீடு இல்லாமல் பழைய முறை வரி', "New regime tax without the house": 'வீடு இல்லாமல் புதிய முறை வரி',
    "A loss can’t reduce other income": 'நஷ்டம் பிற வருமானத்தைக் குறைக்க முடியாது',
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        'நீங்கள் சொந்தமாக வைத்திருக்கும் கடை அல்லது அலுவலகத்தின் வாடகையும் வீட்டுச் சொத்து வருமானமே, நீங்களே அதில் வணிகம் நடத்தினால் தவிர.',
    "To use the old regime a salaried person must file by the due date.":
        'பழைய முறையைப் பயன்படுத்த சம்பளதாரர் கடைசி தேதிக்குள் தாக்கல் செய்ய வேண்டும்.',
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        'பத்திரத்தில் பங்குகள் குறிப்பிடப்பட்டு, ஒவ்வொருவரும் தன் சொந்தப் பணத்திலிருந்து கட்டியிருந்தால், இணை உரிமையாளர்கள் ஒவ்வொருவரும் தன் பங்கைத் தெரிவிக்கிறார்கள்.',
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        'TDS என்பது முன்கூட்டியே கட்டிய வரி: அது உங்கள் வரிக்கு எதிராக வரவு வைக்கப்பட்டு Form 26AS, உங்கள் AIS-இல் காட்டப்படும். அது முழு வாடகையிலும் பிடிக்கப்படுகிறது, எனவே இணை உரிமையாளர்கள் இருந்தால் உங்களிடையே பிரிக்கப்படும்.',
    "Old regime": 'பழைய முறை', "New regime": 'புதிய முறை', "House saves": 'வீட்டால் மிச்சம்', "House adds": 'வீட்டால் கூடுதல்',
    "Loss set off": 'சரிக்கட்டிய நஷ்டம்', "Loss used": 'பயன்படுத்திய நஷ்டம்',
    "Item": 'விவரம்', "Amount": 'தொகை', "Property tax": 'சொத்து வரி', "30% deduction": '30% கழிவு', "Annual value (your share)": 'ஆண்டு மதிப்பு (உங்கள் பங்கு)',
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", 'இந்த வீட்டிலிருந்து உங்கள் வருமானம்: <em>$1</em>'),
    (r"^Your loss from this house: <em>" + A + r"</em>$", 'இந்த வீட்டிலிருந்து உங்கள் நஷ்டம்: <em>$1</em>'),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", 'இந்த வீட்டுக்கு எந்த வரியும் இல்லை: <em>$1</em>'),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     'இது எவ்வளவு வரியைக் கூட்டுகிறது என்று பார்க்க உங்கள் சம்பளம் அல்லது பிற வருமானத்தைச் சேர்க்கவும். 30% கழிவு, வட்டிக்குப் பிறகு வீடு $1 காட்டுகிறது.'),
    (r"^a loss of " + A + r"$", '$1 நஷ்டம்'),
    (r"^income of " + A + r"$", '$1 வருமானம்'),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     'நஷ்டத்தில் ₹2 லட்சம் வரை உங்கள் பிற வருமானத்திலிருந்து கழிக்கப்படுவதால், பழைய முறையில் இது உங்கள் வரியை $1 குறைக்கிறது.'),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     'பழைய முறையில் இது உங்கள் வரியைக் குறைக்காது; நஷ்டத்துடனோ இல்லாமலோ அது $1.'),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", 'இது பழைய முறையில் உங்கள் வரியில் $1, புதிய முறையில் $2 கூட்டுகிறது.'),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", '$2 முறையில் மொத்தம் $1 கட்டுகிறீர்கள்$3.'),
    (r"^, " + A + r" less than in the other$", ', மற்றதை விட $1 குறைவு'),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     '<b>$1 நஷ்டம்.</b> பழைய முறை: இந்த ஆண்டு $2 உங்கள் பிற வருமானத்திலிருந்து கழிக்கப்படும்$3. புதிய முறை: அதில் எதுவும் உங்கள் பிற வருமானத்தைக் குறைக்காது, சட்டம் அதைப் பயன்படுத்தி முடிந்ததாகக் கருதுகிறது, எனவே எதையும் கொண்டு செல்ல முடியாது என்று திட்டமிடுங்கள்.'),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", ', மேலும் $1 வீட்டுச் சொத்து வருமானத்துக்கு எதிராக மட்டும் 8 ஆண்டுகளுக்குக் கொண்டு செல்லப்படும்'),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", 'மேலும் $1 வீட்டுச் சொத்து வருமானத்துக்கு எதிராக மட்டும் 8 ஆண்டுகளுக்குக் கொண்டு செல்லப்படும்'),
    (r"^A loss of " + A + r"\.$", '$1 நஷ்டம்.'),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     '<b>காலியிட நிவாரணம்.</b> வீடு $1 மாதங்கள் காலியாக இருந்தது, வாடகையும் கிடைக்கக்கூடியதை விடக் குறைந்தது, எனவே ஆண்டு மதிப்பு நீங்கள் பெற்ற $2, அது சம்பாதிக்கக்கூடிய $3 அல்ல.'),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     '<b>ஆண்டு மதிப்பு அதிகமான தொகையே.</b> வீட்டுக்கு $1 கிடைக்கலாம், இது நீங்கள் பெற்ற $2-ஐ விட அதிகம்; ஆண்டின் ஒரு பகுதி வீடு காலியாக இருந்தால் மட்டுமே காலியிட நிவாரணம் பொருந்தும்.'),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     '<b>உங்கள் குடியிருப்பவர் வரி பிடிக்க வேண்டும்.</b> மாதம் ₹50,000-க்கு மேல் வாடகை: $2 விகிதத்தில் சுமார் $1; இதை உங்கள் ரிட்டர்னில் வரவாக (credit) கோரலாம்.'),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     'மாதம் ₹50,000-க்கு மேல் வாடகை: $2 விகிதத்தில் சுமார் $1; இதை உங்கள் ரிட்டர்னில் வரவாக (credit) கோரலாம்.'),
    (r"^Less pre-construction interest, part (\d) of 5$", 'கழிக்க: கட்டுமானத்துக்கு முந்தைய வட்டி, 5-இல் பகுதி $1'),
    (r"^" + A + r" × ([\d.]+) months$", '$1 × $2 மாதங்கள்'),
    (r"^([\d.]+%) of the annual value$", 'ஆண்டு மதிப்பில் $1'),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", '$1 × $2; வாடகை மாதம் ₹50,000-க்கு மேல்'),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     '30% கழிவு, வட்டிக்குப் பிறகு, இந்த ஆண்டு வாடகைக்கு விட்ட வீட்டிலிருந்து என் வருமானம் $1.'),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "தாமதமாகத் தாக்கல் செய்வதால் மட்டும் வீட்டு நஷ்டம் ரத்தாகாது (பிரிவு 121 அதைக் குறிப்பிடவில்லை). ஆனால் தாமதமாகத் தாக்கல் செய்யும் சம்பளதாரருக்குப் புதிய முறையில் வரி விதிக்கப்படும்; அதில் நஷ்டத்தைக் கொண்டு செல்ல முடியாது என்று இந்தப் பக்கம் கொள்கிறது.",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>முந்தைய நஷ்டம் எங்கிருந்து வந்தது என்று பாருங்கள்.</b> நீங்கள் வசிக்கும் வீட்டின் கடன் வட்டியால் வந்த நஷ்டத்தைப் புதிய முறை அனுமதிக்காது (பிரிவு 202(2)(b)). உங்களுடையது அப்படியானால், புதிய முறை வரி இங்கே காட்டப்படுவதை விட அதிகமாக இருக்கும்.",
    "Empty months, co-owners or unpaid rent":
        "காலி மாதங்கள், இணை உரிமையாளர்கள் அல்லது வராத வாடகை",
    "Also a rent below the market":
        "சந்தையை விடக் குறைந்த வாடகையும்",
    "Earlier interest or loss":
        "முந்தைய வட்டி அல்லது நஷ்டம்",
    "Before it was finished":
        "வீடு முடிவதற்கு முந்தையது",
    "Matters above ₹50,000 a month":
        "மாதம் ₹50,000-க்கு மேல் இருந்தால் முக்கியம்",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "முந்தைய நஷ்டம் எங்கிருந்து வந்தது என்று பாருங்கள். நீங்கள் வசிக்கும் வீட்டின் கடன் வட்டியால் வந்த நஷ்டத்தைப் புதிய முறை அனுமதிக்காது (பிரிவு 202(2)(b)). உங்களுடையது அப்படியானால், புதிய முறை வரி இங்கே காட்டப்படுவதை விட அதிகமாக இருக்கும்.",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>இன்னொரு விளக்கம்.</b> வாடகை “அவ்வாறு காலியாக இருந்ததால்” குறைந்தால்தான் பிரிவு 21(2) இந்த நிவாரணத்தைத் தருகிறது. காலி மாதங்கள் இல்லாவிட்டாலும் உங்கள் வாடகை $1-க்குக் கீழேதான் இருந்திருக்கும், எனவே காலியாக இருந்தது காரணமல்ல என்று அதிகாரி சொல்லி $2-ஐ ஆண்டு மதிப்பாக எடுக்கலாம். இந்தப் பக்கம் நீங்கள் பெற்ற வாடகையைப் பயன்படுத்துகிறது; $3காலி வீடு, வராத வாடகை சரிபார்ப்பி</a> இரண்டையும் காட்டுகிறது."),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "இன்னொரு விளக்கம். வாடகை “அவ்வாறு காலியாக இருந்ததால்” குறைந்தால்தான் பிரிவு 21(2) இந்த நிவாரணத்தைத் தருகிறது. காலி மாதங்கள் இல்லாவிட்டாலும் உங்கள் வாடகை $1-க்குக் கீழேதான் இருந்திருக்கும், எனவே காலியாக இருந்தது காரணமல்ல என்று அதிகாரி சொல்லி $2-ஐ ஆண்டு மதிப்பாக எடுக்கலாம். இந்தப் பக்கம் நீங்கள் பெற்ற வாடகையைப் பயன்படுத்துகிறது; காலி வீடு, வராத வாடகை சரிபார்ப்பி இரண்டையும் காட்டுகிறது."),
]
