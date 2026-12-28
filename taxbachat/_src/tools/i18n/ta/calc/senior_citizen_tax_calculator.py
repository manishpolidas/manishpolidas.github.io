"""Tamil page ta/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name='மூத்த குடிமக்கள் வரி கால்குலேட்டர்',
    title=f"மூத்த குடிமக்கள் வரி கால்குலேட்டர் தமிழில், {Y} | {C.SITE_NAME}",
    desc='60 வயது அல்லது அதற்கு மேற்பட்டோருக்கு: ஓய்வூதியம், வட்டி, SCSS, வாடகை மீது இரண்டு முறைகளிலும் வரி, 80TTB, TDS, முன்கூட்டிய வரி, 75 வயதில் ரிட்டர்ன் தேவையில்லை என்ற விதி.',
    blurb='60 வயது மற்றும் அதற்கு மேல்: ஓய்வூதியம், வட்டி, வாடகை மீது இரண்டு முறைகளிலும் வரி, 80TTB உடன்.',
    h1='மூத்த குடிமக்கள் வரி கால்குலேட்டர்',
    lede='உங்கள் ஓய்வூதியம், வட்டி, SCSS, வாடகையை உள்ளிடுங்கள். இரண்டு முறைகளிலும் உங்கள் வரி, பழைய முறையில் 80TTB-யால் என்ன மிச்சம், TDS எப்போது பிடிக்கப்படும், 75 வயதில் ரிட்டர்ன் தாக்கல் தேவையில்லையா என்று பாருங்கள்.',
    small=f"{Y}-இல் எந்த நேரத்திலாவது உங்கள் வயது 60 அல்லது அதற்கு மேல் என்று எடுத்துக்கொள்ளப்படுகிறது. வாடகை 30% கழிவுக்குப் பிறகு, நகராட்சி வரி இல்லாமல் காட்டப்படுகிறது. SCSS வட்டி வரிக்குட்பட்டது; 80TTB-இல் உங்கள் பிற டெபாசிட் வட்டியுடன் அதே ₹50,000 ஒரே வரம்பில் கணக்கிடப்படும். " + SHORT,
    secs=[('இது எப்படி வேலை செய்கிறது', [
        'முன்னாள் முதலாளியிடமிருந்து வரும் ஓய்வூதியம் சம்பளம் போல வரிக்குட்பட்டது, எனவே அதற்கு நிலையான கழிவு கிடைக்கும்: புதிய முறையில் ₹75,000, பழைய முறையில் ₹50,000, ஓய்வூதியத்துக்கு மேல் இல்லை. ஆண்டுத்தொகையும் (annuity) குடும்ப ஓய்வூதியமும் சம்பளம் அல்ல.',
        'டெபாசிட் வட்டி, SCSS வட்டி, வாடகை (30% கழித்து) ஆகியவை அடுக்கு விகிதங்களில் சேர்கின்றன.',
        'புதிய முறை: எந்த வயதிலும் ₹4 லட்சம் வரை பூஜ்ஜியம், தள்ளுபடி (rebate) ₹12 லட்சம் வரையிலான வருமானத்தை வரியற்றதாக்குகிறது. பழைய முறை: குடியிருப்பாளர்களுக்கு 60 வயதிலிருந்து ₹3 லட்சம், 80 வயதிலிருந்து ₹5 லட்சம் வரை பூஜ்ஜியம், டெபாசிட் வட்டியில் ₹50,000 வரை 80TTB, உங்கள் பிற கழிவுகள்.',
        'வணிக வருமானம் இல்லையென்றால் ஒவ்வொரு ஆண்டும் ரிட்டர்ன் தாக்கல் செய்யும்போது முறையைத் தேர்ந்தெடுக்கிறீர்கள்.']),
          ('TDS, முன்கூட்டிய வரி, ரிட்டர்ன்', [
        'வங்கி, கூட்டுறவு வங்கி அல்லது அஞ்சலகம் மூத்த குடிமகனின் வட்டியில் TDS பிடிப்பது அந்த வங்கியில் ஆண்டு வட்டி ₹1 லட்சத்தைத் தாண்டினால் மட்டுமே. ஆண்டு வரி பூஜ்ஜியம் என்றால் ஒவ்வொரு வங்கியிடமும் Form 121 கொடுங்கள் (இது Form 15G, 15H-க்குப் பதிலாக வந்தது).',
        'வணிகம் அல்லது தொழில் வருமானம் இல்லாத 60 வயது அல்லது அதற்கு மேற்பட்ட குடியிருப்பாளர்கள் முன்கூட்டிய வரி கட்டுவதில்லை. மீதி வரியை ரிட்டர்ன் தாக்கல் செய்வதற்கு முன் சுய மதிப்பீட்டு வரியாக (self-assessment tax) கட்டுங்கள்.',
        '75 வயது அல்லது அதற்கு மேற்பட்ட குடியிருப்பாளர்கள், அவர்களின் வருமானம் ஓய்வூதியமும் ஓய்வூதியம் தரும் அதே வங்கியின் வட்டியும் மட்டுமே என்றால், அந்த வங்கியிடம் Form 125 (பழைய Form 12BBA) கொடுக்கிறார்கள், வங்கி வரியைப் பிடித்துக்கொள்கிறது. அப்போது ரிட்டர்ன் தாக்கல் கட்டாயமில்லை; ரீஃபண்டுக்கோ பிற வருமானம் இருந்தாலோ தாக்கல் செய்யுங்கள்.'])])

W = {
    # senior citizens
    ", SCSS interest included": ', SCSS வட்டி உட்பட', "60 to 79": '60 முதல் 79', "80 or older": '80 அல்லது அதற்கு மேல்',
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": 'உங்களைப் பற்றி', "60 to 79, or 80 and over": '60 முதல் 79, அல்லது 80 மற்றும் அதற்கு மேல்',
    "Only residents get the higher old-regime limit and 80TTB": 'குடியிருப்பாளர்களுக்கு (resident) மட்டுமே பழைய முறையின் உயர் வரம்பும் 80TTB-யும் கிடைக்கும்',
    "Your income for the year": 'ஆண்டுக்கான உங்கள் வருமானம்',
    "Pension from a former employer": 'முன்னாள் முதலாளியிடமிருந்து ஓய்வூதியம்',
    "Taxed as salary; the standard deduction comes off": 'சம்பளமாக வரி; நிலையான கழிவு கழிக்கப்படும்',
    "Interest on bank, co-operative bank and post office deposits": 'வங்கி, கூட்டுறவு வங்கி, அஞ்சலக டெபாசிட்களின் வட்டி',
    "Savings, fixed and recurring deposits": 'சேமிப்பு, நிலை வைப்பு (FD), தொடர் வைப்பு (RD)',
    "Senior Citizens Savings Scheme interest": 'மூத்த குடிமக்கள் சேமிப்புத் திட்ட (SCSS) வட்டி',
    "Taxable; counts for 80TTB with your deposit interest": 'வரிக்குட்பட்டது; உங்கள் டெபாசிட் வட்டியுடன் 80TTB-இல் கணக்கிடப்படும்',
    "Annuity and other income": 'ஆண்டுத்தொகை (annuity), பிற வருமானம்',
    "Annuity from an insurer, dividends and the like": 'காப்பீட்டு நிறுவனத்தின் ஆண்டுத்தொகை, ஈவுத்தொகை போன்றவை',
    "Rent received a year": 'ஆண்டுக்குக் கிடைக்கும் வாடகை', "30% comes off automatically": '30% தானாகக் கழிக்கப்படும்',
    "Deductions and other facts": 'கழிவுகளும் பிற விவரங்களும்', "80C, 80D, 80DDB and the like": '80C, 80D, 80DDB போன்றவை',
    "I have business or professional income": 'எனக்கு வணிக அல்லது தொழில் வருமானம் உள்ளது',
    "No advance tax exemption then": 'அப்படியானால் முன்கூட்டிய வரி விலக்கு இல்லை',
    "My pension and interest are all with the one bank that pays my pension": 'என் ஓய்வூதியமும் வட்டியும் முழுவதும் எனக்கு ஓய்வூதியம் தரும் ஒரே வங்கியில் உள்ளன',
    "For the 75-and-over no-return rule": '75 வயது மற்றும் அதற்கு மேற்பட்டோருக்கான ரிட்டர்ன் தேவையில்லை என்ற விதிக்கு',
    "Can you file Form 15H?": 'நீங்கள் Form 15H கொடுக்கலாமா?',
    "Senior Citizens Savings Scheme": 'மூத்த குடிமக்கள் சேமிப்புத் திட்டம் (SCSS)',
    "Health insurance deduction (80D)": 'மருத்துவக் காப்பீட்டுக் கழிவு (80D)',
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": 'ஆண்டுக்கான உங்கள் ஓய்வூதியம், வட்டி அல்லது வாடகையை உள்ளிடுங்கள்.',
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        '31 மார்ச் 2027 அன்று உங்கள் வயதை உள்ளிடுங்கள். பழைய முறையின் உயர் வரி இல்லாத வரம்பு 60 வயதிலும், மீண்டும் 80 வயதிலும் தொடங்குகிறது.',
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        'ஆண்டின் எந்த நேரத்திலாவது 60 வயது அல்லது அதற்கு மேற்பட்டவர்களுக்கானது இந்தக் கால்குலேட்டர். இளையவர்கள் வருமான வரி கால்குலேட்டரைப் பயன்படுத்துங்கள்.',
    "Check the age: it should be your age in years.": 'வயதைச் சரிபாருங்கள்: அது ஆண்டுகளில் உங்கள் வயதாக இருக்க வேண்டும்.',
    "Both regimes give the same tax.": 'இரண்டு முறைகளிலும் வரி ஒன்றே.',
    "Non-resident.": 'குடியிருப்பாளர் அல்லாதவர் (non-resident).',
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        'குடியிருப்பாளர் அல்லாதவருக்கு உயர் வரி இல்லாத வரம்பு, 80TTB, தள்ளுபடி எதுவும் இல்லை, எனவே பழைய முறை ₹2.5 லட்சத்திலிருந்து தொடங்குகிறது.',
    "80TTB.": '80TTB.', "TDS.": 'TDS.', "Form 121.": 'Form 121.',
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        'ஆண்டுக்கான உங்கள் வரி பூஜ்ஜியம், எனவே உங்கள் வட்டியில் TDS நிறுத்த ஒவ்வொரு வங்கியிடமும் Form 121 அறிவிப்பைக் (பழைய Form 15H) கொடுக்கலாம்.',
    "No advance tax.": 'முன்கூட்டிய வரி இல்லை.',
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        'நீங்கள் வணிக வருமானம் இல்லாத 60 வயது அல்லது அதற்கு மேற்பட்ட குடியிருப்பாளர், எனவே கட்ட வேண்டியதைத் தாக்கல் செய்வதற்கு முன் ஒரே தவணையில் கட்டலாம்.',
    "Advance tax applies.": 'முன்கூட்டிய வரி பொருந்தும்.',
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        'வணிக அல்லது தொழில் வருமானம் இருந்தால் மூத்த குடிமக்கள் விலக்கு போய்விடும், எனவே TDS-க்குப் பிறகு மீதமுள்ள வரி ₹10,000 அல்லது அதற்கு மேல் இருந்தால் தவணைகளில் கட்டுங்கள்.',
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        'குடியிருப்பாளர் அல்லாதவராக, TDS-க்குப் பிறகு மீதமுள்ள வரி ₹10,000 அல்லது அதற்கு மேல் இருந்தால் தவணைகளில் கட்டுங்கள்.',
    "You may not need to file a return.": 'நீங்கள் ரிட்டர்ன் தாக்கல் செய்ய வேண்டியிருக்காது.',
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        '75 வயது அல்லது அதற்கு மேல், ஓய்வூதியமும் வட்டியும் மட்டும், அதுவும் முழுவதும் உங்களுக்கு ஓய்வூதியம் தரும் ஒரே வங்கியில் இருந்தால், அந்த வங்கியிடம் Form 125 (இது Form 12BBA-க்குப் பதிலாக வந்தது) கொடுக்கலாம்; வங்கி உங்கள் வரியைப் பிடித்துக்கொள்ளும். அதிகப்படியான வரியின் ரீஃபண்ட் வேண்டுமென்றாலோ பிற வருமானம் இருந்தாலோ இன்னும் தாக்கல் செய்ய வேண்டும்.',
    "The no-return rule for age 75 and over does not apply yet.": '75 வயது மற்றும் அதற்கு மேற்பட்டோருக்கான ரிட்டர்ன் தேவையில்லை என்ற விதி இன்னும் பொருந்தவில்லை.',
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        'அதற்கு ஓய்வூதியமும் வட்டியும் மட்டுமே இருக்க வேண்டும், வட்டி ஓய்வூதியம் தரும் அதே வங்கியிலிருந்து, வாடகை, SCSS, ஆண்டுத்தொகை போன்ற வேறு வருமானம் இல்லாமல்.',
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        'அதற்கு ஓய்வூதியமும் வட்டியும் மட்டுமே இருக்க வேண்டும், வட்டி ஓய்வூதியம் தரும் அதே வங்கியிலிருந்து, வாடகை, SCSS, ஆண்டுத்தொகை போன்ற வேறு வருமானம் இல்லாமல். உங்கள் ஓய்வூதியமும் வட்டியும் ஒரே வங்கியில் இருந்தால் பெட்டியில் டிக் செய்யுங்கள்.',
    "Taxed as salary": 'சம்பளமாக வரி', "Standard deduction on it": 'அதன் மீது நிலையான கழிவு',
    "Bank, co-operative and post office deposit interest": 'வங்கி, கூட்டுறவு, அஞ்சலக டெபாசிட் வட்டி',
    "SCSS interest": 'SCSS வட்டி', "No standard deduction": 'நிலையான கழிவு இல்லை',
    "Rent after the 30% deduction": '30% கழிவுக்குப் பிறகு வாடகை',
    "New regime: income taxed at slab rates": 'புதிய முறை: அடுக்கு விகிதங்களில் வரிக்குட்படும் வருமானம்',
    "New regime: tax with cess": 'புதிய முறை: செஸ் உடன் வரி',
    "Old regime: income before deductions": 'பழைய முறை: கழிவுகளுக்கு முன் வருமானம்',
    "Less 80TTB": 'கழிக்க: 80TTB', "Less other old-regime deductions": 'கழிக்க: பழைய முறையின் பிற கழிவுகள்',
    "80C, 80D and the like": '80C, 80D போன்றவை',
    "Old regime: income taxed at slab rates": 'பழைய முறை: அடுக்கு விகிதங்களில் வரிக்குட்படும் வருமானம்',
    "Old regime: tax with cess": 'பழைய முறை: செஸ் உடன் வரி', "The cheaper regime": 'குறைந்த வரி முறை',
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        'TDS பிடிக்கப்பட்டாலும் இல்லாவிட்டாலும் வட்டி வரிக்குட்பட்டது; உங்கள் Form 26AS, AIS-ஐச் சரிபாருங்கள். வாடகை 30% கழிவுக்குப் பிறகு, நகராட்சி வரி இல்லாமல் காட்டப்படுகிறது; வீட்டுக் கடன் வட்டிக்கான கழிவைப் பழைய முறைக் கழிவுகளில் சேர்க்கவும்.',
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", 'உங்கள் வரி: $2 முறையில் <em>$1</em>'),
    (r"^Your tax: " + A + r" in the (new|old) regime$", 'உங்கள் வரி: $2 முறையில் $1'),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", 'வரி இல்லை: $1 முறையில் <em>₹0</em>'),
    (r"^No tax: ₹0 in the (new|old) regime$", 'வரி இல்லை: $1 முறையில் ₹0'),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", '$1 முறையில் $2 குறைவு.'),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     'உங்கள் வங்கி, கூட்டுறவு வங்கி, அஞ்சலக டெபாசிட் வட்டியில் $1 பழைய முறையில் கழிக்கத்தக்கது$2. ஆண்டுத்தொகையும் பிற வருமானமும் கணக்கில் கொள்ளப்படாது.'),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     'உங்கள் டெபாசிட் வட்டி $1 முழுவதும் ஒரே வங்கியில் இருந்தால், அது ₹1 லட்சத்துக்கு மேல் இருப்பதால் அந்த வங்கி அதில் 10% TDS ($2) பிடிக்கும், நீங்கள் Form 121 கொடுக்காவிட்டால். பல வங்கிகளில் உள்ள வட்டி வங்கி வாரியாகக் கணக்கிடப்படும்.'),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     'ஒவ்வொரு வங்கி, அஞ்சலகம் அல்லது கூட்டுறவு வங்கியிலும் ஆண்டுக்கு ₹1 லட்சம் அல்லது அதற்குக் குறைவாக இருக்கும் வரை, உங்கள் டெபாசிட் வட்டி $1-க்கு TDS இல்லை.'),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", 'புதிய முறையில் $1, பழைய முறையில் $2, அதிகபட்சம் ஓய்வூதியம் வரை'),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", '$1 வரை பூஜ்ஜியம்; தள்ளுபடியால் $2 வரையிலான வருமானத்துக்கு வரி இல்லை'),
    (r"^Up to " + A + r" of deposit and SCSS interest$", 'டெபாசிட், SCSS வட்டியில் $1 வரை'),
    (r"^Nil up to " + A + r" for your age$", 'உங்கள் வயதுக்கு $1 வரை பூஜ்ஜியம்'),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     '$1 வயது உங்களை $2 பிரிவில் வைக்கிறது: பழைய முறையில் வருமானத்தின் முதல் $3-க்கு வரி இல்லை.'),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     '$1 வயது உங்களை $2 பிரிவில் வைக்கிறது: பழைய முறையில் வருமானத்தின் முதல் $3-க்கு வரி இல்லை என்பது குடியிருப்பாளர்களுக்கு மட்டுமே, எனவே குடியிருப்பாளர் அல்லாதவர்களுக்கு ₹2.5 லட்சத்திலிருந்து.'),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", '$1-க்கான மூத்த குடிமகனாக என் வரி: $3 முறையில் $2.'),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, ஆன்யுட்டி அல்லது வாடகை",
    "Open if you have any other income":
        "வேறு வருமானம் இருந்தால் திறக்கவும்",
})
