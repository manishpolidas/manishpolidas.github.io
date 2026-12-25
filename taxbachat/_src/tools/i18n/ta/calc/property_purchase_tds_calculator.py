"""Tamil page ta/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = 'முத்திரைக் கட்டண மதிப்பு'   # stamp duty value

PAGE = dict(
    name='சொத்து வாங்குதலில் TDS',
    title=f"சொத்து வாங்குதலில் TDS கால்குலேட்டர் (வாங்குபவருக்கு), தமிழில் | {C.SITE_NAME}",
    desc='குடியிருப்பாளரிடமிருந்து வீடு, ஃப்ளாட் அல்லது மனை வாங்குகிறீர்களா? ஒவ்வொரு தவணையிலும் 1% TDS, ஒவ்வொரு வாங்குபவரின் பங்கு, விற்பவருக்குக் கிடைக்கும் தொகை, Form 141 கடைசி தேதி ஆகியவற்றைப் பாருங்கள்.',
    blurb='குடியிருப்பாளரிடமிருந்து சொத்து வாங்குகிறீர்களா? ஒவ்வொரு தவணையிலும் 1% TDS, ஒவ்வொரு வாங்குபவரின் பங்கு, விற்பவருக்குக் கிடைக்கும் தொகை, Form 141 கடைசி தேதிகள்.',
    h1='சொத்து வாங்குதலில் TDS கால்குலேட்டர்: வாங்குபவருக்கான 1% TDS',
    lede=f"குடியிருப்பாளரிடமிருந்து வீடு, ஃப்ளாட் அல்லது மனை வாங்கி, விலை அல்லது {_SDV} ₹50 லட்சம் அல்லது அதற்கு மேல் இருந்தால், விற்பவருக்குப் பணம் கொடுப்பதற்கு முன் இரண்டில் அதிகமானதில் 1% பிடிக்கிறீர்கள். விலை, வாங்குபவர்கள், விற்பவர்கள், ஒவ்வொரு கொடுப்பனவையும் உள்ளிட்டு, TDS, விற்பவருக்குக் கிடைக்கும் தொகை, டெபாசிட் கடைசி தேதி ஆகியவற்றைப் பாருங்கள்.",
    small=f"வரி ஆண்டு {Y}, குடியிருப்பாளர் விற்பவரிடமிருந்து வீடு, ஃப்ளாட் அல்லது விவசாயம் அல்லாத நிலம் வாங்குதல். தாமதமாகப் பிடித்தல் அல்லது டெபாசிட் செய்வதற்கான வட்டியும் கட்டணமும் இங்கே கணக்கிடப்படவில்லை. " + SHORT,
    secs=[('கணக்கு எப்படிப் போடப்படுகிறது', [
        f"<b>விலையையும் முத்திரைக் கட்டண மதிப்பையும் சரிபாருங்கள்.</b> விலை அல்லது {_SDV} ₹50 லட்சம் அல்லது அதற்கு மேல் இருந்தால் TDS பொருந்தும்; அது இரண்டில் அதிகமானதில் 1%, முழுத் தொகையின் மீது, ₹50 லட்சத்துக்கு மேலான பகுதியில் மட்டும் அல்ல. வருமான வரிச் சட்டம், 2025-இன் பிரிவு 393(1), அட்டவணை (Table) item 3(i) (பழைய பிரிவு 194IA), அதன் Note 3; Finance Act, 2026-இன் பிரிவு 84(a) இந்த Note-ஐ 1 ஏப்ரல் 2026 முதல் item 3(i)-க்குப் பொருத்துகிறது. கிராமப்புற விவசாய நிலத்துக்குப் பொருந்தாது; விற்பவர் குடியிருப்பாளர் அல்லாதவர் என்றாலும் பொருந்தாது.",
        f"<b>ஒவ்வொரு கொடுப்பனவுக்கும் விகிதத்தைப் பொருத்துங்கள்.</b> ஒவ்வொரு தவணையிலும் 1%, டோக்கன், அட்வான்ஸ் உட்பட. {_SDV} அதிகமாக இருக்கும் இடத்தில், ஒவ்வொரு கொடுப்பனவின் TDS-உம் அதற்கேற்ப உயரும்: முத்திரைக் கட்டண மதிப்பில் அந்தக் கொடுப்பனவின் பங்கு. விற்பவருக்கு PAN இல்லை அல்லது அது செயலற்றது (inoperative) என்றால், அந்த விற்பவரின் பங்கில் 20% (பிரிவு 397).",
        '<b>பிரித்துக்கொள்ளுங்கள்.</b> ஒவ்வொரு வாங்குபவரும் தன் பங்கில் TDS பிடிக்கிறார்; ஒவ்வொரு விற்பவரின் பங்கிலும் PAN தனியாகப் பார்க்கப்படும்.',
        '<b>டெபாசிட் செய்யுங்கள்.</b> பிடித்த மாதம் முடிந்து 30 நாட்களுக்குள், e-filing போர்ட்டலில் Form 141 செலான்-கம்-அறிக்கை மூலம். TAN தேவையில்லை. விற்பவர் TDS சான்றிதழை TRACES போர்ட்டலிலிருந்து பதிவிறக்கலாம் (Form 141 FAQs 11, 22).']),
          ('எடுத்துக்காட்டு', [
        '₹75 லட்சம், ₹25 லட்சம் வீதம் மூன்று தவணைகளில். விலை ₹50 லட்சத்துக்கு மேல், எனவே ஒவ்வொரு தவணையிலும் 1%: ₹25,000 பிடித்து, விற்பவருக்கு ₹24,75,000 கொடுக்கப்படும், மொத்தம் ₹75,000 TDS. இரண்டு சம பங்கு வாங்குபவர்கள் இருந்தால் ஒவ்வொரு தவணையிலும் ஒவ்வொருவரும் ₹12,500 பிடிக்கிறார்கள்.']),
          ('சிறப்பு நிலைகள்', [
        f"<b>விலை ₹49 லட்சம், {_SDV} ₹52 லட்சம்.</b> {_SDV} ₹50 லட்சம் அல்லது அதற்கு மேல், எனவே TDS பொருந்தும்: ₹52 லட்சத்தில் 1%, ₹52,000, நீங்கள் விற்பவருக்கு ₹49 லட்சத்திலிருந்து ₹52,000 கழித்துக் கொடுத்தாலும்.",
        f"<b>விலை ₹60 லட்சம், {_SDV} ₹55 லட்சம்.</b> விலை அதிகம், எனவே TDS ₹60 லட்சத்தில் 1%, ₹60,000.",
        '<b>ஒவ்வொரு வாங்குபவரின் பங்கும் ₹50 லட்சத்துக்குக் குறைவு, ஆனால் மொத்தம் அதற்கு மேல்.</b> எல்லா வாங்குபவர்களும் எல்லா விற்பவர்களுக்கும் கொடுக்கும் மொத்தத் தொகையில் வரம்பு பார்க்கப்படும் (Note 1), எனவே ஒவ்வொரு வாங்குபவரும் தன் பங்கில் TDS பிடிக்கிறார்.',
        '<b>குடியிருப்பாளர் அல்லாத (NRI) விற்பவர்.</b> வேறு விதி, மூலதன ஆதாய விகிதத்தில்: <a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI சொத்து TDS கால்குலேட்டர்</a> (ஆங்கிலத்தில்) பாருங்கள்.',
        '<b>கிராமப்புற விவசாய நிலத்துக்கு</b> இந்த TDS பொருந்தாது.',
        'தாமதமாகப் பிடித்தல் அல்லது டெபாசிட் செய்வதற்கான வட்டியும் தாமதக் கட்டணமும் இங்கே கணக்கிடப்படவில்லை; பழைய விகிதங்கள் மாதம் 1%, 1.5%; தற்போதைய விதிகளைப் பாருங்கள்.']),
          ('கேள்விகள்', [
        '<b>TAN தேவையா?</b> இல்லை. தனிநபர்கள் e-filing போர்ட்டலில் Form 141 செலான்-கம்-அறிக்கையைத் தாக்கல் செய்கிறார்கள்.',
        '<b>TDS சுமை யாருடையது?</b> விற்பவருடையது. நீங்கள் விலையிலிருந்து TDS கழித்து அவருக்குக் கொடுக்கிறீர்கள், அவர் தன் ரிட்டர்னில் TDS-ஐக் கோருகிறார்.',
        "<b>TDS முத்திரைக் கட்டண மதிப்பின் மீதா விலையின் மீதா?</b> எது அதிகமோ அதன் மீது (பிரிவு 393(1) Table item 3(i), Note 3). முத்திரைக் கட்டண மதிப்பை உள்ளிடுங்கள், இந்தக் கால்குலேட்டர் அதிகமான தொகையை எடுத்துக்கொள்கிறது."])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": 'ஒவ்வொரு கொடுப்பனவிலும் 1%',
    "20% on a seller with no PAN, 1% on the rest": 'PAN இல்லாத விற்பவருக்கு 20%, மற்றவர்களுக்கு 1%',
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": 'சொத்து',
    "Price you pay, in all": 'நீங்கள் கொடுக்கும் மொத்த விலை', "As in the agreement": 'ஒப்பந்தத்தில் உள்ளபடி',
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        'பதிவு ஆவணங்களிலிருந்து மாநில அரசின் மதிப்பு. இது விலையை விட அதிகமாக இருந்தால் TDS இதன் மீது. காலியாக விட்டால்: விலையே',
    "What is it?": 'அது என்ன?', "House, flat, shop or plot": 'வீடு, ஃப்ளாட், கடை அல்லது மனை',
    "Agricultural land in a rural area": 'கிராமப்புற விவசாய நிலம்',
    "Is the seller a resident?": 'விற்பவர் குடியிருப்பாளரா?', "Resident in India": 'இந்தியாவில் குடியிருப்பாளர்', "Non-resident (NRI)": 'குடியிருப்பாளர் அல்லாதவர் (NRI)',
    "Sellers": 'விற்பவர்கள்', "Seller": 'விற்பவர்', "Add a seller": 'விற்பவரைச் சேர்',
    "Share of the price (%)": 'விலையில் பங்கு (%)', "Blank: shared equally": 'காலியாக விட்டால்: சமமாகப் பிரிக்கப்படும்',
    "Valid PAN": 'செல்லுபடியான PAN', "No PAN or inoperative": 'PAN இல்லை அல்லது செயலற்றது',
    "Buyers (you and co-buyers)": 'வாங்குபவர்கள் (நீங்களும் இணை வாங்குபவர்களும்)', "Buyer": 'வாங்குபவர்', "Add a buyer": 'வாங்குபவரைச் சேர்',
    "Payments (instalments)": 'கொடுப்பனவுகள் (தவணைகள்)', "Payment": 'கொடுப்பனவு', "Add a payment": 'கொடுப்பனவைச் சேர்',
    "Date": 'தேதி', "Amount": 'தொகை',
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        'டோக்கன், அட்வான்ஸ், ஒவ்வொரு தவணையும். காலியாக விட்டால்: முழு விலையும் ஒரே முறையில், தேதி இல்லாமல் கொடுக்கப்படும்.',
    f"Property TDS, tax year {Y}": f"சொத்து TDS, வரி ஆண்டு {Y}",
    "Enter the price to see the TDS.": 'TDS-ஐப் பார்க்க விலையை உள்ளிடுங்கள்.',
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": 'நீங்கள் கொடுக்கும் விலையை உள்ளிடுங்கள்.',
    "No TDS on agricultural land in a rural area": 'கிராமப்புற விவசாய நிலத்துக்கு TDS இல்லை',
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        'இந்த TDS வீடுகள், ஃப்ளாட்கள், கடைகள், பிற நிலங்களுக்கானது. சட்டத்தின் வரையறைப்படி நிலம் கிராமப்புற விவசாய நிலமா என்று சரிபாருங்கள்.',
    "An NRI seller is a different rule": 'NRI விற்பவருக்கு வேறு விதி',
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        '1% அல்ல, மூலதன ஆதாய விகிதத்தில் பிடியுங்கள். NRI சொத்து TDS கால்குலேட்டரைப் பாருங்கள்.',
    "No TDS: the price and the stamp duty value are under ₹50 lakh": 'TDS இல்லை: விலையும் முத்திரைக் கட்டண மதிப்பும் ₹50 லட்சத்துக்குக் குறைவு',
    "No TDS: the price is under ₹50 lakh": 'TDS இல்லை: விலை ₹50 லட்சத்துக்குக் குறைவு',
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        'விலை அல்லது முத்திரைக் கட்டண மதிப்பு ₹50 லட்சம் அல்லது அதற்கு மேல் இருந்தால், இரண்டில் அதிகமானதில் 1% TDS பொருந்தும்.',
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        'வருமான வரிச் சட்டம், 2025-இன் பிரிவு 393(1) Table item 3(i), அதன் Note 3 (பழைய 194IA). இது தகவல், ஆலோசனை அல்ல.',
    "Information, not advice.": 'இது தகவல், ஆலோசனை அல்ல.',
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        'ஒவ்வொரு வாங்குபவரின் பங்கும் ₹50 லட்சத்துக்குக் குறைவு, ஆனால் முழு விலை அப்படியல்ல. எல்லா வாங்குபவர்களும் எல்லா விற்பவர்களுக்கும் சேர்த்துக் கொடுப்பதில் வரம்பு பார்க்கப்படும் (Table item 3-க்கான Note 1), எனவே ஒவ்வொரு வாங்குபவரும் பிடிக்க வேண்டும்.',
    # the payments table
    "Paid to seller": 'விற்பவருக்குக் கொடுத்தது', "Form 141 due": 'Form 141 கடைசி தேதி', "Add the date": 'தேதியைச் சேர்க்கவும்',
    "Total": 'மொத்தம்',
    # result rows and working
    "Price": 'விலை', "Stamp duty value (TDS worked on this)": 'முத்திரைக் கட்டண மதிப்பு (TDS இதன் மீது கணக்கிடப்பட்டது)',
    "TDS rate": 'TDS விகிதம்', "1% (20% for a seller with no PAN)": '1% (PAN இல்லாத விற்பவருக்கு 20%)',
    "Total TDS": 'மொத்த TDS', "Net paid to seller": 'விற்பவருக்குக் கொடுத்த நிகரத் தொகை',
    "Test": 'சோதனை',
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        'விலை அல்லது முத்திரைக் கட்டண மதிப்பு ₹50 லட்சம் அல்லது அதற்கு மேல்; அதிகமானதான முத்திரைக் கட்டண மதிப்பில் TDS',
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        'விலை அல்லது முத்திரைக் கட்டண மதிப்பு ₹50 லட்சம் அல்லது அதற்கு மேல்; அதிகமானதான விலையில் TDS',
    "Rate": 'விகிதம்', "1%, 20% where the seller gave no PAN (section 397)": '1%, விற்பவர் PAN தராத இடத்தில் 20% (பிரிவு 397)',
    "Section 393(1) item 3(i)": 'பிரிவு 393(1) item 3(i)',
    "Each payment, each seller’s share": 'ஒவ்வொரு கொடுப்பனவு, ஒவ்வொரு விற்பவரின் பங்கு',
    # what to do (hint)
    "What to do.": 'என்ன செய்ய வேண்டும்.',
    "Get each seller’s PAN before the first payment.": 'முதல் கொடுப்பனவுக்கு முன் ஒவ்வொரு விற்பவரின் PAN-ஐயும் பெறுங்கள்.',
    "Deduct from every payment, the token and advances too.": 'ஒவ்வொரு கொடுப்பனவிலும், டோக்கன், அட்வான்ஸ் உட்பட, பிடியுங்கள்.',
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        'பிடித்த மாதம் முடிந்து 30 நாட்களுக்குள் e-filing போர்ட்டலில் Form 141 செலான்-கம்-அறிக்கை மூலம் TDS-ஐக் கட்டுங்கள். TAN தேவையில்லை.',
    "Give the seller the certificate from the portal.": 'போர்ட்டலிலிருந்து சான்றிதழை விற்பவருக்குக் கொடுங்கள்.',
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        '<b>என்ன செய்ய வேண்டும்.</b><ol><li>முதல் கொடுப்பனவுக்கு முன் ஒவ்வொரு விற்பவரின் PAN-ஐயும் பெறுங்கள்.</li><li>ஒவ்வொரு கொடுப்பனவிலும், டோக்கன், அட்வான்ஸ் உட்பட, பிடியுங்கள்.</li><li>பிடித்த மாதம் முடிந்து 30 நாட்களுக்குள் e-filing போர்ட்டலில் Form 141 செலான்-கம்-அறிக்கை மூலம் TDS-ஐக் கட்டுங்கள். TAN தேவையில்லை.</li><li>போர்ட்டலிலிருந்து சான்றிதழை விற்பவருக்குக் கொடுங்கள்.</li></ol>',
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": 'பங்குகளின் கூட்டல் 100% ஆகவில்லை: அவை 100%-க்கு அளவிடப்படுகின்றன.',
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        'முத்திரைக் கட்டண மதிப்பில் கணக்கிட்ட TDS ஒரு கொடுப்பனவை விட அதிகம், எனவே அது முழுக் கொடுப்பனவாகக் காட்டப்படுகிறது: நீங்கள் உள்ளிட்ட முத்திரைக் கட்டண மதிப்பைச் சரிபாருங்கள்.',
    "Add the date of each payment to see the Form 141 due dates.": 'Form 141 கடைசி தேதிகளைப் பார்க்க ஒவ்வொரு கொடுப்பனவின் தேதியையும் சேர்க்கவும்.',
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        'தாமதமாகப் பிடித்தல் அல்லது டெபாசிட் செய்வதற்கான வட்டியும் கட்டணமும் இங்கே கணக்கிடப்படவில்லை. இது தகவல், ஆலோசனை அல்ல.',
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     '1% அல்ல, மூலதன ஆதாய விகிதத்தில் பிடியுங்கள். <a href="../nri-property-tds-calculator/">NRI சொத்து TDS கால்குலேட்டரைப்</a> பாருங்கள்.'),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", 'வாங்குபவர் $1 TDS'),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", 'வாங்குபவர் $1 TDS ($2)'),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", 'விற்பவர் $1 பெறுவது ($2)'),
    (r"^TDS in all: " + EM + A + EM2 + r"$", 'மொத்த TDS: $1$2$3'),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     '$1 கொடுப்பனவு(கள்), மொத்தம் $2: விற்பவருக்கு $3 கிடைக்கும். $4, முத்திரைக் கட்டண மதிப்புக்கு ஏற்ப உயர்த்தப்பட்டது.'),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     '$1 கொடுப்பனவு(கள்), மொத்தம் $2: விற்பவருக்கு $3 கிடைக்கும். $4.'),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     'முத்திரைக் கட்டண மதிப்பு $1 விலையை விட அதிகம், எனவே TDS முத்திரைக் கட்டண மதிப்பில் 1%: ஒவ்வொரு கொடுப்பனவிலும், $2-இல் அதன் பங்கு. விற்பவருக்கு இன்னும் விலை கழித்தல் இந்த TDS-ஏ கிடைக்கும்.'),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", 'கொடுப்பனவுகளின் கூட்டல் $1, விலை $2 அல்ல: சரிபாருங்கள்.'),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     'சொத்து TDS: $2 விலையில் $1 (முத்திரைக் கட்டண மதிப்பு $3). விற்பவருக்கு $4 கிடைக்கும்.'),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     'சொத்து TDS: $2 விலையில் $1. விற்பவருக்கு $3 கிடைக்கும்.'),
]
