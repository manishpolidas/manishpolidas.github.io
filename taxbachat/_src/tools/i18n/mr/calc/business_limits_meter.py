"""Marathi page mr/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='व्यवसाय मर्यादा मीटर',
    title=f'व्यवसाय मर्यादा मीटर: ऑडिट, हिशोबाच्या वह्या, GST, अनुमानित कर, मराठीत, {Y}' + f" | {C.SITE_NAME}",
    desc='आतापर्यंतची आणि अपेक्षित मिळकत भरा: अनुमानित कर योजना, कर ऑडिट, हिशोबाच्या वह्या आणि GST नोंदणीच्या मर्यादांपूर्वी किती जागा उरली आहे.',
    blurb='या वर्षी तुमच्या व्यवसायाने कोणत्या मर्यादा ओलांडल्या, आणि किती जागा उरली आहे.',
    h1='व्यवसाय मर्यादा मीटर',
    lede='या वर्षी आतापर्यंतची मिळकत आणि उरलेल्या वर्षात अपेक्षित मिळकत भरा. अनुमानित कर योजना, कर ऑडिट, हिशोबाच्या वह्या आणि GST नोंदणीच्या मर्यादांपूर्वी किती जागा उरली आहे, आणि कोणत्या मर्यादा तुम्ही आधीच ओलांडल्या आहेत ते पाहा.',
    small=f'निवासी व्यक्ती किंवा HUF साठी, कर वर्ष {Y}, नवीन करप्रणालीच्या मूळ सुटीसह. आकडे फक्त व्यवसाय किंवा पेशाचे.' + " " + SHORT,
    secs=[('मर्यादा', [
        'अनुमानित कर योजना (कलम 58): उलाढाल ₹2 कोटीपर्यंत, किंवा रोख मिळकतीच्या 5% किंवा कमी असल्यास ₹3 कोटी; कलम 62(4) च्या यादीतील पेशासाठी ₹50 लाख किंवा ₹75 लाख.',
        'कर ऑडिट (कलम 63): उलाढाल ₹1 कोटीपेक्षा जास्त, किंवा रोख मिळकत आणि रोख देणी दोन्ही 5% किंवा कमी असल्यास ₹10 कोटी; पेशात ₹50 लाखांपेक्षा जास्त. योजनेच्या मर्यादेत मानलेला नफा जाहीर केल्यास ऑडिट नाही.',
        'हिशोबाच्या वह्या (कलम 62): मागील तीनपैकी एखाद्या वर्षी उत्पन्न ₹2,50,000 पेक्षा किंवा उलाढाल ₹25 लाखांपेक्षा जास्त असल्यास; कलम 62(4) च्या यादीतील पेशासाठी नेहमी.',
        'GST नोंदणी: मालासाठी ₹40 लाख, सेवांसाठी ₹20 लाखांपेक्षा जास्त उलाढाल, काही राज्यांत कमी. ओलांडल्यापासून 30 दिवसांत नोंदणी करा.',
    ]), ('मीटर कसे काम करते', [
        'वर्षाचा तुमचा आकडा = आतापर्यंत मिळालेली रक्कम आणि 31 मार्च 2027 पर्यंत अपेक्षित रक्कम; उरलेली जागा म्हणजे प्रत्येक मर्यादेपर्यंतचे अंतर.',
        'मूळ सूटपेक्षा जास्त उत्पन्नासह मानलेल्या नफ्यापेक्षा कमी जाहीर केल्यास याच वर्षी हिशोबाच्या वह्या आणि ऑडिट लागते (कलम 58(3) आणि 62(2)(c)).',
        'ही माहिती आहे, सल्ला नाही. नियम तेच आहेत जे कर ऑडिट, हिशोबाच्या वह्या आणि GST नोंदणी तपासणीत आहेत.',
    ])])

W = {}

E = {
    'Your business':
        'तुमचा व्यवसाय',
    'Your work':
        'तुमचे काम',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'कलम 62(4) ची यादी: कायदा, वैद्यकीय, अभियांत्रिकी, वास्तुकला, अकाउंटन्सी, तांत्रिक सल्ला, इंटिरियर डेकोरेशन, माहिती तंत्रज्ञान (IT), कंपनी सेक्रेटरी',
    'A business selling goods':
        'माल विकणारा व्यवसाय',
    'A business selling services':
        'सेवा देणारा व्यवसाय',
    'A business selling goods and services':
        'माल आणि सेवा, दोन्हींचा व्यवसाय',
    'A profession on the section 62(4) list':
        'कलम 62(4) च्या यादीतील पेशा',
    'Another profession or freelancing':
        'इतर पेशा किंवा फ्रीलान्सिंग',
    'Pick your state':
        'तुमचे राज्य निवडा',
    'Your state or union territory':
        'तुमचे राज्य किंवा केंद्रशासित प्रदेश',
    'For the GST limit, which is lower in some states':
        'GST मर्यादेसाठी, जी काही राज्यांत कमी आहे',
    'Receipts for 2026-27':
        '2026-27 ची मिळकत',
    'Receipts so far':
        'आतापर्यंतची मिळकत',
    'Sales or fees since 1 April 2026':
        '1 एप्रिल 2026 पासूनची विक्री किंवा फी',
    'Expected for the rest of the year':
        'उरलेल्या वर्षात अपेक्षित',
    'Up to 31 March 2027':
        '31 मार्च 2027 पर्यंत',
    'Share received in cash (%)':
        'रोख मिळालेला हिस्सा (%)',
    'Cash, and cheques or drafts that are not account payee':
        'रोख, आणि अकाउंट-पेयी नसलेले चेक किंवा ड्राफ्ट',
    'More than 5% of my payments are in cash':
        'माझी 5% पेक्षा जास्त देणी रोखीने होतात',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'मग ऑडिटची मर्यादा ₹10 कोटी नाही, ₹1 कोटी',
    'Profit and other income':
        'नफा आणि इतर उत्पन्न',
    'Profit you will declare for the year':
        'वर्षाचा तुम्ही जाहीर कराल तो नफा',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'रिकामे: मानलेला नफा (6% किंवा 8%, किंवा 50%)',
    'Other income':
        'इतर उत्पन्न',
    'Salary after the standard deduction, interest, rent and the rest':
        'प्रमाणित वजावटीनंतरचा पगार, व्याज, भाडे वगैरे',
    'I used the presumptive scheme in any of the last five years':
        'मागील पाच वर्षांपैकी एखाद्या वर्षी मी अनुमानित कर योजना घेतली होती',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'आता कमी जाहीर केल्यास हिशोबाच्या वह्या आणि ऑडिट लागेल (कलम 58(7) आणि (8))',
    'Do you need a tax audit?':
        'तुम्हाला कर ऑडिटची (tax audit) गरज आहे का?',
    'Do you need books of account?':
        'तुम्हाला हिशोबाच्या वह्या ठेवाव्या लागतील का?',
    'Do you need GST registration?':
        'तुम्हाला GST नोंदणी लागेल का?',
    'Presumptive tax':
        'अनुमानित कर',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'तुम्ही निवासी व्यक्ती किंवा HUF आहात, आकडे फक्त व्यवसाय किंवा पेशाचे आहेत, आणि मूळ सूट नवीन करप्रणालीची आहे, असे मानले आहे.',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'या वर्षी आतापर्यंतची मिळकत आणि उरलेल्या वर्षात अपेक्षित मिळकत भरा.',
    'Within':
        'मर्यादेच्या आत',
    'Close: within 10%':
        'जवळ: 10% च्या आत',
    'Crossed already: out of the scheme':
        'आधीच ओलांडली: योजनेबाहेर',
    'Expected to cross: out of the scheme':
        'ओलांडण्याची शक्यता: योजनेबाहेर',
    'Audit needed':
        'ऑडिट आवश्यक',
    'Audit probably needed':
        'ऑडिट बहुधा आवश्यक',
    'Over, but excused while you declare the presumptive profit':
        'ओलांडली, पण मानलेला नफा जाहीर करत राहिल्यास सूट',
    'Always needed for a profession on the section 62(4) list':
        'कलम 62(4) च्या यादीतील पेशासाठी नेहमी आवश्यक',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'बहुधा आवश्यक: कायदा अनुमानित कर योजनेला स्पष्ट सूट देत नाही',
    'Crossed: books from 2027-28':
        'ओलांडली: 2027-28 पासून हिशोबाच्या वह्या',
    'Crossed: books probably needed from 2027-28':
        'ओलांडली: 2027-28 पासून हिशोबाच्या वह्या बहुधा आवश्यक',
    'Enter your profit to check':
        'तपासण्यासाठी तुमचा नफा भरा',
    'Needed: you declare less than the presumptive profit':
        'आवश्यक: तुम्ही मानलेल्या नफ्यापेक्षा कमी जाहीर करता',
    'Crossed already: register within 30 days':
        'आधीच ओलांडली: 30 दिवसांत नोंदणी करा',
    'Expected to cross: register within 30 days of crossing':
        'ओलांडण्याची शक्यता: ओलांडल्यापासून 30 दिवसांत नोंदणी करा',
    'Not open to this work':
        'या कामासाठी उपलब्ध नाही',
    'Presumptive scheme (section 58)':
        'अनुमानित कर योजना (कलम 58)',
    'Tax audit (section 63)':
        'कर ऑडिट (कलम 63)',
    'Books of account (section 62)':
        'हिशोबाच्या वह्या (कलम 62)',
    'Books: turnover (section 62)':
        'हिशोबाच्या वह्या: उलाढाल (कलम 62)',
    'Books: income (section 62)':
        'हिशोबाच्या वह्या: उत्पन्न (कलम 62)',
    'Books this year (section 62(2)(c))':
        'या वर्षी हिशोबाच्या वह्या (कलम 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST नोंदणी (CGST कायद्याचे कलम 22)',
    '<em>No</em> limit crossed':
        '<em>एकही</em> मर्यादा ओलांडली नाही',
    'Receipts for the year':
        'वर्षाची मिळकत',
    'Next limit':
        'पुढची मर्यादा',
    'Room left before it':
        'त्याआधी उरलेली जागा',
    'Limit':
        'मर्यादा',
    'Limit amount':
        'मर्यादेची रक्कम',
    'Room left':
        'उरलेली जागा',
    'Your figure':
        'तुमचा आकडा',
    'Status':
        'स्थिती',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>दोन प्रकारे वाचले जाते.</b> मूळ सूटपेक्षा जास्त उत्पन्नासह मानलेल्या नफ्यापेक्षा कमी जाहीर केल्यास, सरळ वाचल्यास कलम 58(3) नुसार हिशोबाच्या वह्या आणि ऑडिट लागते; काहीजण ते फक्त मागील पाच वर्षांत योजना घेतलेल्यांसाठी मानतात. CA ला विचारा.',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>तुमच्या राज्यात GST मर्यादा कमी आहे.</b> इथे कमी रक्कम घेतली आहे; तुमच्या राज्याच्या GST कार्यालयाकडून खात्री करा.',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>तुमचे राज्य निवडा.</b> काही राज्यांत GST मर्यादा कमी आहे; तोपर्यंत सर्वसाधारण मर्यादा घेतली आहे.',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'उरलेली जागा = मर्यादा वजा या वर्षाचा आकडा (आतापर्यंतची आणि अपेक्षित मिळकत); वजा आकडा म्हणजे तुम्ही मर्यादा ओलांडली आहे.',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'या वर्षी हिशोबाच्या वह्यांची एखादी मर्यादा ओलांडल्यास पुढील तीन वर्षे वह्या ठेवाव्या लागतात (कलम 62(2)(a)); मानलेल्या नफ्यापेक्षा कमी जाहीर केल्यास याच वर्षी (कलम 62(2)(c)).',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST उलाढालीत तुमच्या PAN खाली संपूर्ण भारतातील प्रत्येक पुरवठा मोजला जातो, सूट असलेला आणि निर्यातही; काही प्रकरणांत पहिल्या रुपयापासून नोंदणी लागते, उदा. दुसऱ्या राज्यात माल विकणे.',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'अकाउंट-पेयी नसलेला चेक किंवा ड्राफ्ट रोख मानला जातो (कलम 58(9) आणि 63(5)(b)).',
    'So far plus expected':
        'आतापर्यंतची आणि अपेक्षित',
    'Received in cash':
        'रोख मिळालेली',
    'Presumptive profit':
        'मानलेला नफा',
    '6% of receipts by bank or UPI, 8% of cash':
        'बँक किंवा UPI ने मिळालेल्या मिळकतीच्या 6%, रोखीच्या 8%',
    'Profit for the year':
        'वर्षाचा नफा',
    'As you entered':
        'तुम्ही भरल्याप्रमाणे',
    'Taken as the presumptive profit':
        'मानलेला नफा घेतला',
    'Total income':
        'एकूण उत्पन्न',
    'Profit plus other income':
        'नफा आणि इतर उत्पन्न',
    'Basic exemption':
        'मूळ सूट',
    'New regime':
        'नवीन करप्रणाली',
    'Result':
        'निकाल',
    'No limit crossed':
        'एकही मर्यादा ओलांडली नाही',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 पैकी $1$2$4 मर्यादा ओलांडल्या'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 ची मिळकत: $1 (आतापर्यंत $2 आणि अपेक्षित $3), $4 रोख.'),
    (r"^" + RATE + r" of receipts$",
     'मिळकतीच्या $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 मध्ये व्यवसायाच्या मर्यादा: $2 पैकी $1 ओलांडल्या.'),
]
