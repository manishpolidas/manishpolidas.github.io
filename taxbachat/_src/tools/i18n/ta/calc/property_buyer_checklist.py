"""ta page ta/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='சொத்து வாங்குபவரின் வரி சரிபார்ப்புப் பட்டியல்',
    title='வீடு வாங்கும்போது வரி சரிபார்ப்புப் பட்டியல்: TDS, முத்திரைக் கட்டண மதிப்பு, ரொக்கம்' + " | " + C.SITE_NAME,
    desc='வீடு, ஃப்ளாட் அல்லது மனை வாங்குகிறீர்களா? பிடிக்க வேண்டிய TDS, செலுத்தும் தேதி, மதிப்பு வேறுபாடு, ரொக்க வரம்பு, NRI விற்பவர் விதி.',
    blurb='வீடு அல்லது மனை வாங்குகிறீர்களா: பிடிக்க வேண்டிய TDS, செலுத்தும் தேதி, முத்திரைக் கட்டண மதிப்பு வேறுபாடு, ரொக்க வரம்பு, NRI விற்பவர் விதி.',
    h1='சொத்து வாங்குபவரின் வரி சரிபார்ப்புப் பட்டியல்',
    lede='வீடு, ஃப்ளாட் அல்லது மனை வாங்குகிறீர்களா? விலை, முத்திரைக் கட்டண மதிப்பு, பணம் செலுத்தும் தேதி ஆகியவற்றை உள்ளிடுங்கள். எவ்வளவு TDS பிடிக்க வேண்டும், எப்போதுக்குள் செலுத்த வேண்டும், மதிப்பு வேறுபாடு உங்கள் வருமானமா, ரொக்கம் அனுமதிக்கப்படுமா, விற்பவர் வெளிநாட்டவர் என்றால் என்ன மாறும் என்பதைப் பார்க்கலாம்.',
    small='1 ஏப்ரல் 2026 முதல் மற்றொரு நபரிடமிருந்து நிலம் அல்லது கட்டடம் (விவசாய நிலம் அல்ல) வாங்கும் தனிநபருக்கு. TDS, வேறுபாடு, ரொக்க விதி இந்தத் தளத்தின் சொத்து TDS, NRI சொத்து TDS, முத்திரைக் கட்டண மதிப்பு வேறுபாடு, ரொக்க விதி கணிப்பான்களால் கணக்கிடப்படுகின்றன.' + ' ' + SHORT,
    secs=[
        ('பட்டியல் எப்படி உருவாகிறது', [
            'முதலில் விற்பவரின் PAN-ஐ வாங்குங்கள். PAN இல்லையென்றால் TDS குறைந்தது 20% (பிரிவு 397(2)). இந்தியவாசி விற்பவர்: விலை அல்லது முத்திரைக் கட்டண மதிப்பில் எது அதிகமோ அதில் 1%, இவற்றில் ஏதாவது ₹50 லட்சம் அல்லது அதற்கு மேல் இருந்தால் (பிரிவு 393(1), அட்டவணை வரிசை 3(i), பழைய 194-IA; Note 3, நிதிச் சட்டம், 2026 மாற்றியபடி).',
            'பிடித்த மாதம் முடிந்ததிலிருந்து முப்பது நாட்களுக்குள் இ-ஃபைலிங் போர்ட்டலில் Form 141 மூலம் TDS செலுத்துங்கள் (விதி 218(3)); அதன் பின் பதினைந்து நாட்களுக்குள் விற்பவருக்கு Form 132 கொடுங்கள். TAN தேவையில்லை. வெளிநாட்டவர் விற்பவர்: முழு விலையின் மீது மூலதன ஆதாய விகிதம், கூடுதல் வரி, செஸ் சேர்த்து, ₹50 லட்ச வரம்பு இல்லை (பிரிவு 393(2), பழைய 195).',
        ]),
        ('முத்திரைக் கட்டண மதிப்பு வேறுபாடும் ரொக்கமும்', [
            'முத்திரைக் கட்டண மதிப்பு விலையை விட, ₹50,000 அல்லது விலையின் 10% இவற்றில் எது அதிகமோ அதைவிட அதிகமாக இருந்தால், முழு வேறுபாடும் உங்கள் பிற மூலங்களிலிருந்து வருமானம் (பிரிவு 92(2)(m), பழைய 56(2)(x)). உறவினரிடமிருந்து வாங்கினால் இந்த விதி பொருந்தாது.',
            'விற்பவர் ஒரு சொத்துக்காக ₹20,000 அல்லது அதற்கு மேல் ரொக்கமாக வாங்கக்கூடாது, முன்பணமும் சேர்த்து (பிரிவு 185; பிரிவு 189(c)-இல் “specified sum”); இல்லையெனில் அதே அளவு அபராதம் விதிக்கப்படலாம் (பிரிவு 450). அக்கவுண்ட் பேயீ காசோலை, வரைவோலை அல்லது வங்கிப் பரிமாற்றம் மூலம் செலுத்துங்கள்.',
        ]),
        ('உதாரணம்', [
            'ஆஷா ஒரு இந்தியவாசியிடமிருந்து ₹80,00,000-க்கு ஃப்ளாட் வாங்கி 20 ஆகஸ்ட் 2026 அன்று பதிவு செய்கிறார். முத்திரைக் கட்டண மதிப்பு ₹92,00,000. TDS அதிகத் தொகையின் 1%: ₹92,000; விற்பவருக்கு ₹79,08,000. Form 141 மூலம் 30 செப்டம்பர் 2026-க்குள் செலுத்துதல், Form 132 15 அக்டோபர் 2026-க்குள். வேறுபாடு ₹12,00,000, ₹8,00,000-ஐ விட அதிகம்: இது 2026-27-இல் அவரது வருமானம்.',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'ஒப்பந்தம்',
    'The seller is':
        'விற்பவர்',
    'Resident in India':
        'இந்தியவாசி',
    'Non-resident (NRI)':
        'வெளிநாட்டவர் (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'வரிக்காக, குடியுரிமைக்காக அல்ல. விற்பவர் வெளிநாட்டவர் என்றால் TDS வேறு',
    'Price you pay':
        'நீங்கள் செலுத்தும் விலை',
    'All of it: the token, the advances and the rest':
        'முழுவதும்: டோக்கன், முன்பணங்கள், மீதி',
    'Stamp duty value':
        'முத்திரைக் கட்டண மதிப்பு',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'பதிவாளர் எடுத்துக்கொள்ளும் வழிகாட்டி மதிப்பு. விலைக்குச் சமம் என்றால் காலியாக விடுங்கள்',
    'Date you pay':
        'பணம் செலுத்தும் தேதி',
    'The registration date, or the day you pay most of the price':
        'பதிவுத் தேதி, அல்லது விலையின் பெரும்பகுதியைச் செலுத்தும் நாள்',
    'The seller has not given me a PAN':
        'விற்பவர் எனக்கு PAN தரவில்லை',
    'Paid in cash':
        'ரொக்கமாகச் செலுத்தியது',
    'Any part of the price, the token or an advance, in cash':
        'விலை, டோக்கன் அல்லது முன்பணத்தின் எந்தப் பகுதியும், ரொக்கமாக',
    'Agreement signed before registration':
        'பதிவுக்கு முன் செய்த ஒப்பந்தம்',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'விலையை நிர்ணயித்த ஒப்பந்தம் பதிவுக்கு முந்தைய தேதியில் கையெழுத்தானது',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'விலையின் ஒரு பகுதி ஒப்பந்தத் தேதியன்று அல்லது அதற்கு முன் அக்கவுண்ட் பேயீ காசோலை, வரைவோலை அல்லது வங்கிப் பரிமாற்றம் மூலம் செலுத்தப்பட்டது',
    'Stamp duty value on the agreement date':
        'ஒப்பந்தத் தேதியில் முத்திரைக் கட்டண மதிப்பு',
    'Used instead of the value above when both boxes are ticked':
        'இரண்டு பெட்டிகளும் டிக் செய்யப்பட்டால் மேலே உள்ள மதிப்புக்குப் பதில் இது எடுக்கப்படும்',
    'You and the seller':
        'நீங்களும் விற்பவரும்',
    'I am buying from a relative':
        'நான் ஒரு உறவினரிடமிருந்து வாங்குகிறேன்',
    'Your other taxable income this year':
        'இந்த ஆண்டு உங்கள் பிற வரிக்குட்பட்ட வருமானம்',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'கழிவுகளுக்குப் பின். முத்திரைக் கட்டண மதிப்பு வேறுபாட்டின் மீதான வரியை மதிப்பிட மட்டும்',
    'A non-resident seller has owned it':
        'வெளிநாட்டவர் விற்பவர் இதை வைத்திருந்த காலம்',
    'More than 24 months':
        '24 மாதங்களுக்கு மேல்',
    '24 months or less':
        '24 மாதங்கள் அல்லது குறைவு',
    'Your purchase':
        'உங்கள் வாங்குதல்',
    'Enter the price you pay to see your checklist.':
        'உங்கள் பட்டியலைப் பார்க்க நீங்கள் செலுத்தும் விலையை உள்ளிடுங்கள்.',
    'TDS on each payment, with joint buyers or sellers':
        'ஒவ்வொரு செலுத்துதலிலும் TDS, கூட்டு வாங்குபவர்கள் அல்லது விற்பவர்களுடன்',
    'Check the date you pay.':
        'பணம் செலுத்தும் தேதியைச் சரிபாருங்கள்.',
    'Seller':
        'விற்பவர்',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'விற்பவர் PAN தரவில்லை: விதி 217-இல் உள்ள விவரங்களைத் தராவிட்டால் அதிக விகிதம் பொருந்தலாம். அவற்றை எழுத்து மூலம் கேளுங்கள்.',
    'Check the seller’s PAN before the first payment.':
        'முதல் செலுத்துதலுக்கு முன் விற்பவரின் PAN-ஐச் சரிபாருங்கள்.',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS முத்திரைக் கட்டண மதிப்பின் மீது, ஏனெனில் அது விலையை விட அதிகம்.',
    'TDS rate':
        'TDS விகிதம்',
    'TDS to deduct':
        'பிடிக்க வேண்டிய TDS',
    'You pay the seller':
        'நீங்கள் விற்பவருக்குச் செலுத்துவது',
    'Deposit the TDS by':
        'TDS செலுத்த கடைசி தேதி',
    'Give the seller Form 132 by':
        'விற்பவருக்கு Form 132 தர கடைசி தேதி',
    'File Form 144 by':
        'Form 144 தாக்கல் கடைசி தேதி',
    'Give the seller Form 131 by':
        'விற்பவருக்கு Form 131 தர கடைசி தேதி',
    'Enter the date you pay to see the deposit dates.':
        'செலுத்தும் தேதிகளைப் பார்க்க பணம் செலுத்தும் தேதியை உள்ளிடுங்கள்.',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'உறவினரிடமிருந்து வாங்குதல்: முத்திரைக் கட்டண மதிப்பு வேறுபாடு உங்கள் வருமானம் அல்ல (பிரிவு 92(3)).',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'பதிவாளரிடம் முத்திரைக் கட்டண மதிப்பைக் கேளுங்கள்: அது விலையை விட வரம்புக்கு மேல் அதிகமாக இருந்தால், வேறுபாடு உங்கள் வருமானம்.',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'ஒப்பந்தத் தேதியின் முத்திரைக் கட்டண மதிப்பு எடுக்கப்பட்டது: ஒப்பந்தம் முன்பே செய்யப்பட்டு, ஒரு பகுதி வங்கி மூலம் செலுத்தப்பட்டது.',
    'The stamp duty value is not above the price: no income to declare.':
        'முத்திரைக் கட்டண மதிப்பு விலையை விட அதிகம் இல்லை: காட்ட வேண்டிய வருமானம் இல்லை.',
    'Stamp duty value above the price':
        'விலையை விட அதிகமான முத்திரைக் கட்டண மதிப்பு',
    'Limit for the gap':
        'வேறுபாட்டின் வரம்பு',
    'Income to declare':
        'காட்ட வேண்டிய வருமானம்',
    'Estimated extra tax, with cess':
        'மதிப்பிட்ட கூடுதல் வரி, செஸ் சேர்த்து',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'கூடுதல் வரி, நீங்கள் உள்ளிட்ட பிற வருமானத்திலிருந்து அடுக்கு விகிதங்களில் போட்ட மதிப்பீடு.',
    'Cash limit (section 185)':
        'ரொக்க வரம்பு (பிரிவு 185)',
    'The cash is more than the price: check the figures.':
        'ரொக்கம் விலையை விட அதிகம்: தொகைகளைச் சரிபாருங்கள்.',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'ஒவ்வொரு செலுத்துதலிலிருந்தும் TDS பிடிக்கப்படும். மேலே உள்ள தேதிகள் நீங்கள் உள்ளிட்ட தேதியின் செலுத்துதலுக்கானவை; வேறு மாதத்தில் செலுத்திய டோக்கன் அல்லது தவணைக்குத் தனித் தேதிகள் உண்டு.',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'விற்பவர் விற்பனைக்கு முன் குறைந்த பிடித்தச் சான்றிதழ் (Form 128) பெற்றால் இந்த TDS குறையலாம்.',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'தொகைகள் இந்தத் தளத்தின் TDS, முத்திரைக் கட்டண மதிப்பு, ரொக்க விதி கணிப்பான்களால் கணக்கிடப்பட்டவை. இது தகவல், ஆலோசனை அல்ல.',
    'Your checklist':
        'உங்கள் பட்டியல்',
    'Download calendar file (.ics)':
        'நாள்காட்டி கோப்பை (.ics) பதிவிறக்குங்கள்',
    'No TDS to deduct':
        'பிடிக்க வேண்டிய TDS இல்லை',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'பிடிக்க வேண்டிய TDS: $1$2$3, $4-க்குள் செலுத்துங்கள்'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'பிடிக்க வேண்டிய TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'நீங்கள் விற்பவருக்கு $1 செலுத்துகிறீர்கள்.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'நீங்கள் விற்பவருக்கு $1 செலுத்துகிறீர்கள். இன்னும் ஒரு விஷயத்தில் நடவடிக்கை தேவை: பட்டியலைப் பாருங்கள்.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'நீங்கள் விற்பவருக்கு $1 செலுத்துகிறீர்கள். இன்னும் இரண்டு விஷயங்களில் நடவடிக்கை தேவை: பட்டியலைப் பாருங்கள்.'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'இந்தப் பட்டியல் வருமான வரிச் சட்டம், 2025-இன்படி $1 முதல் செய்யப்படும் செலுத்துதல்களுக்கானது.'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'விற்பவர் PAN தரவில்லை, எனவே TDS $1 (பிரிவு 397(2)). செலுத்தும் முன் PAN கேளுங்கள்.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'நீங்கள் செலுத்துவதிலிருந்து $1 TDS பிடியுங்கள், டோக்கனும் முன்பணங்களும் சேர்த்து.'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'TDS இல்லை: விலையும் முத்திரைக் கட்டண மதிப்பும் $1-க்குக் குறைவு.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS பிடியுங்கள் (முழு விலையின் $2): விற்பவர் வெளிநாட்டவர், எனவே $3 அல்ல, மூலதன ஆதாய விகிதம் பொருந்தும்.'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'இ-ஃபைலிங் போர்ட்டலில் Form 141 (Schedule E) மூலம் $1-க்குள் TDS செலுத்துங்கள்.'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'இ-ஃபைலிங் போர்ட்டலில் Form 141 மூலம் $1-க்குள் TDS செலுத்துங்கள். TAN தேவையில்லை.'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1-க்குள் விற்பவருக்கு Form 132 கொடுங்கள்.'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN பெற்று, $1-க்குள் TDS செலுத்தி, $2-க்குள் Form 144 தாக்கல் செய்யுங்கள்.'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1-க்குள் விற்பவருக்கு Form 131 கொடுங்கள்.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'முத்திரைக் கட்டண மதிப்பு விலையை விட $1 அதிகம், $2 வரம்பை விட அதிகம்: $4 ரிட்டர்னில் $3-ஐப் பிற மூலங்களிலிருந்து வருமானமாகக் காட்டுங்கள் (பிரிவு 92(2)(m)).'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'விற்கும்போது உங்கள் செலவு முத்திரைக் கட்டண மதிப்பு, $1.'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'ரிட்டர்ன் கடைசி தேதி $1: வேறுபாட்டைப் பிற மூலங்களிலிருந்து வருமானமாகக் காட்டுங்கள்.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'முத்திரைக் கட்டண மதிப்பு விலையை விட $1 அதிகம், $2 வரம்புக்குள்: காட்ட வேண்டிய வருமானம் இல்லை.'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 ரொக்கம், $2-க்குக் குறைவு (பிரிவு 185). மீதியை அக்கவுண்ட் பேயீ காசோலை, வரைவோலை அல்லது வங்கிப் பரிமாற்றம் மூலம் செலுத்துங்கள்.'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 ரொக்கம் அனுமதியில்லை: விற்பவர் ஒரு சொத்துக்காக $2 அல்லது அதற்கு மேல் ரொக்கமாக வாங்கக்கூடாது, முன்பணமும் சேர்த்து (பிரிவு 185). அக்கவுண்ட் பேயீ காசோலை, வரைவோலை அல்லது வங்கிப் பரிமாற்றம் மூலம் செலுத்துங்கள்.'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'அக்கவுண்ட் பேயீ காசோலை, வரைவோலை அல்லது வங்கிப் பரிமாற்றம் மூலம் செலுத்துங்கள்: விற்பவர் ஒரு சொத்துக்காக $1 அல்லது அதற்கு மேல் ரொக்கமாக வாங்கக்கூடாது (பிரிவு 185).'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
