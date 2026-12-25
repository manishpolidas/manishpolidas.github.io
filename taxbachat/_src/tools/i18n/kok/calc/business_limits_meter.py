"""Konkani page kok/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='धंद्याच्या मर्यादांचो मीटर',
    title=f'धंद्याच्या मर्यादांचो मीटर: ऑडिट, बुकां, GST, अनुमानीत कर, कोंकणींत, {Y}' + f" | {C.SITE_NAME}",
    desc='आतामेरेनचें आनी अपेक्षीत येणें बरयात: अनुमानीत कर येवजण, कर ऑडिट, हिशोबाचीं बुकां आनी GST नोंदणेच्या मर्यादां आदीं कितली सुवात उरल्या.',
    blurb='हें वर्स तुमच्या धंद्यान खंयच्यो मर्यादा पार केल्यो, आनी कितली सुवात उरल्या.',
    h1='धंद्याच्या मर्यादांचो मीटर',
    lede='हें वर्स आतामेरेनचें येणें आनी उरिल्ल्या वर्सांत अपेक्षीत येणें बरयात. अनुमानीत कर येवजण, कर ऑडिट, हिशोबाचीं बुकां आनी GST नोंदणेच्या मर्यादां आदीं कितली सुवात उरल्या, आनी खंयच्यो मर्यादा तुमी आदींच पार केल्यात तें पळयात.',
    small=f'निवासी व्यक्ती वा HUF खातीर, कर वर्स {Y}, नव्या पद्दतीच्या मूळ सुटी वांगडा. आंकडे फकत धंद्याचे वा वेवसायाचे.' + " " + SHORT,
    secs=[('मर्यादा', [
        'अनुमानीत कर येवजण (कलम 58): टर्नओव्हर ₹2 कोटी मेरेन, वा रोख येण्याच्या 5% वा उणें आसल्यार ₹3 कोटी; कलम 62(4) च्या वळेरींतल्या वेवसाया खातीर ₹50 लाख वा ₹75 लाख.',
        'कर ऑडिट (कलम 63): टर्नओव्हर ₹1 कोटी परस चड, वा रोख येणें आनी रोख पेमेंट दोनूय 5% वा उणें आसल्यार ₹10 कोटी; वेवसायांत ₹50 लाख परस चड. येवजणेच्या मर्यादे भितर मानिल्लो नफो जाहीर केल्यार ऑडिट ना.',
        'हिशोबाचीं बुकां (कलम 62): फाटल्या तीन वर्सां मदल्या खंयच्याय वर्सा उत्पन्न ₹2,50,000 परस वा टर्नओव्हर ₹25 लाख परस चड जाल्यार; कलम 62(4) च्या वळेरींतल्या वेवसाया खातीर सदांच.',
        'GST नोंदणी: मालाक ₹40 लाख, सेवेक ₹20 लाख परस चड टर्नओव्हर, कांय राज्यांनी उणी. पार जाल्या उपरांत 30 दिसांनी नोंदणी करात.',
    ]), ('मीटर कशें काम करता', [
        'वर्साचो तुमचो आंकडो = आतामेरेन मेळिल्ली रकम आनी 31 मार्च 2027 मेरेन अपेक्षीत रकम; उरिल्ली सुवात म्हळ्यार दर एका मर्यादे मेरेनचें अंतर.',
        'मूळ सुटी परस चड उत्पन्ना वांगडा मानिल्ल्या नफ्या परस उणो जाहीर केल्यार हेंच वर्स बुकां आनी ऑडिट जाय (कलम 58(3) आनी 62(2)(c)).',
        'ही माहिती, सल्लो न्हय. नेम तेच जे कर ऑडिट, हिशोबाचीं बुकां आनी GST नोंदणी तपासणेंत आसात.',
    ])])

W = {}

E = {
    'Your business':
        'तुमचो धंदो',
    'Your work':
        'तुमचें काम',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'कलम 62(4) ची वळेरी: कायदो, वैजकी, इंजिनियरिंग, वास्तुकला, अकाउंटन्सी, तांत्रिक सल्लो, इंटिरियर डेकोरेशन, माहिती तंत्रगिन्यान (IT), कंपनी सेक्रेटरी',
    'A business selling goods':
        'माल विकपी धंदो',
    'A business selling services':
        'सेवा दिवपी धंदो',
    'A business selling goods and services':
        'माल आनी सेवा, दोनूय आशिल्लो धंदो',
    'A profession on the section 62(4) list':
        'कलम 62(4) च्या वळेरींतलो वेवसाय',
    'Another profession or freelancing':
        'हेर वेवसाय वा फ्रीलान्सिंग',
    'Pick your state':
        'तुमचें राज्य वेंचात',
    'Your state or union territory':
        'तुमचें राज्य वा केंद्रशासीत प्रदेश',
    'For the GST limit, which is lower in some states':
        'GST मर्यादे खातीर, जी कांय राज्यांनी उणी आसा',
    'Receipts for 2026-27':
        '2026-27 चें येणें',
    'Receipts so far':
        'आतामेरेन येणें',
    'Sales or fees since 1 April 2026':
        '1 एप्रिल 2026 सावन विक्री वा फी',
    'Expected for the rest of the year':
        'उरिल्ल्या वर्सांत अपेक्षीत',
    'Up to 31 March 2027':
        '31 मार्च 2027 मेरेन',
    'Share received in cash (%)':
        'रोख मेळिल्लो वांटो (%)',
    'Cash, and cheques or drafts that are not account payee':
        'रोख, आनी अकाउंट-पेयी नाशिल्ले चेक वा ड्राफ्ट',
    'More than 5% of my payments are in cash':
        'म्हजीं 5% परस चड पेमेंटां रोखीन जातात',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'तेन्ना ऑडिटाची मर्यादा ₹10 कोटी न्हय, ₹1 कोटी',
    'Profit and other income':
        'नफो आनी हेर उत्पन्न',
    'Profit you will declare for the year':
        'वर्साचो नफो जो तुमी जाहीर करतले',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'रितें: मानिल्लो नफो (6% वा 8%, वा 50%)',
    'Other income':
        'हेर उत्पन्न',
    'Salary after the standard deduction, interest, rent and the rest':
        'प्रमाणित वजावटी उपरांत पगार, व्याज, भाडें आदी',
    'I used the presumptive scheme in any of the last five years':
        'फाटल्या पांच वर्सां मदल्या खंयच्याय वर्सा हांवें अनुमानीत कर येवजण घेतिल्ली',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'आतां उणो जाहीर केल्यार हिशोबाचीं बुकां आनी ऑडिट जाय (कलम 58(7) आनी (8))',
    'Do you need a tax audit?':
        'तुमकां कर ऑडिट (tax audit) जाय काय?',
    'Do you need books of account?':
        'तुमकां हिशोबाचीं बुकां दवरचीं पडटलीं काय?',
    'Do you need GST registration?':
        'तुमकां GST नोंदणी जाय काय?',
    'Presumptive tax':
        'अनुमानीत कर',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'तुमी निवासी व्यक्ती वा HUF, आंकडे फकत धंद्याचे वा वेवसायाचे, आनी मूळ सूट नव्या पद्दतीची अशें मानलां.',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'हें वर्स आतामेरेनचें येणें आनी उरिल्ल्या वर्सांत अपेक्षीत येणें बरयात.',
    'Within':
        'मर्यादे भितर',
    'Close: within 10%':
        'लागीं: 10% भितर',
    'Crossed already: out of the scheme':
        'आदींच पार जाली: येवजणे भायर',
    'Expected to cross: out of the scheme':
        'पार जावपाची शक्यताय: येवजणे भायर',
    'Audit needed':
        'ऑडिट गरजेचें',
    'Audit probably needed':
        'ऑडिट बहुतेक गरजेचें',
    'Over, but excused while you declare the presumptive profit':
        'पार, पूण मानिल्लो नफो जाहीर करीत रावल्यार सूट',
    'Always needed for a profession on the section 62(4) list':
        'कलम 62(4) च्या वळेरींतल्या वेवसाया खातीर सदांच गरजेचें',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'बहुतेक गरजेचें: कायदो अनुमानीत कर येवजणेक स्पश्ट सूट दिना',
    'Crossed: books from 2027-28':
        'पार: 2027-28 सावन हिशोबाचीं बुकां',
    'Crossed: books probably needed from 2027-28':
        'पार: 2027-28 सावन हिशोबाचीं बुकां बहुतेक गरजेचीं',
    'Enter your profit to check':
        'तपासपाक तुमचो नफो बरयात',
    'Needed: you declare less than the presumptive profit':
        'गरजेचें: तुमी मानिल्ल्या नफ्या परस उणो जाहीर करतात',
    'Crossed already: register within 30 days':
        'आदींच पार जाली: 30 दिसांनी नोंदणी करात',
    'Expected to cross: register within 30 days of crossing':
        'पार जावपाची शक्यताय: पार जाल्या उपरांत 30 दिसांनी नोंदणी करात',
    'Not open to this work':
        'ह्या कामा खातीर मेळना',
    'Presumptive scheme (section 58)':
        'अनुमानीत कर येवजण (कलम 58)',
    'Tax audit (section 63)':
        'कर ऑडिट (कलम 63)',
    'Books of account (section 62)':
        'हिशोबाचीं बुकां (कलम 62)',
    'Books: turnover (section 62)':
        'बुकां: टर्नओव्हर (कलम 62)',
    'Books: income (section 62)':
        'बुकां: उत्पन्न (कलम 62)',
    'Books this year (section 62(2)(c))':
        'हें वर्स बुकां (कलम 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST नोंदणी (CGST कायद्याचें कलम 22)',
    '<em>No</em> limit crossed':
        '<em>खंयचीच</em> मर्यादा पार ना',
    'Receipts for the year':
        'वर्साचें येणें',
    'Next limit':
        'फुडली मर्यादा',
    'Room left before it':
        'ताचे आदीं उरिल्ली सुवात',
    'Limit':
        'मर्यादा',
    'Limit amount':
        'मर्यादेची रकम',
    'Room left':
        'उरिल्ली सुवात',
    'Your figure':
        'तुमचो आंकडो',
    'Status':
        'स्थिती',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>दोन तरांनी वाचतात.</b> मूळ सुटी परस चड उत्पन्ना वांगडा मानिल्ल्या नफ्या परस उणो जाहीर केल्यार, सरळ वाचल्यार कलम 58(3) प्रमाण बुकां आनी ऑडिट जाय; कांय जाण हें फकत फाटल्या पांच वर्सांनी येवजण घेतिल्ल्यां खातीर मानतात. CA क विचारात.',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>तुमच्या राज्यांत GST मर्यादा उणी आसा.</b> हांगा उणी रकम घेतल्या; तुमच्या राज्याच्या GST कार्यालयांतल्यान खात्री करात.',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>तुमचें राज्य वेंचात.</b> कांय राज्यांनी GST मर्यादा उणी आसा; तोमेरेन सादी मर्यादा घेतल्या.',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'उरिल्ली सुवात = मर्यादा वजा ह्या वर्साचो आंकडो (आतामेरेनचें आनी अपेक्षीत येणें); वजा आंकडो म्हळ्यार तुमी मर्यादा पार केल्या.',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'हें वर्स बुकांची खंयचीय मर्यादा पार जाल्यार फुडलीं तीन वर्सां बुकां दवरचीं पडटात (कलम 62(2)(a)); मानिल्ल्या नफ्या परस उणो जाहीर केल्यार हेंच वर्स (कलम 62(2)(c)).',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST टर्नओव्हरांत तुमच्या PAN खाला अख्ख्या भारतांतलो दर एक पुरवण मेजतात, सूट आशिल्लो आनी निर्यात लेगीत; कांय प्रकरणांनी पयल्या रुपया सावन नोंदणी जाय, देखीक दुसऱ्या राज्यांत माल विकप.',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'अकाउंट-पेयी नाशिल्लो चेक वा ड्राफ्ट रोख म्हूण मेजतात (कलम 58(9) आनी 63(5)(b)).',
    'So far plus expected':
        'आतामेरेन आनी अपेक्षीत',
    'Received in cash':
        'रोख मेळिल्लें',
    'Presumptive profit':
        'मानिल्लो नफो',
    '6% of receipts by bank or UPI, 8% of cash':
        'बँक वा UPI वरवीं मेळिल्ल्या येण्याचे 6%, रोखीचे 8%',
    'Profit for the year':
        'वर्साचो नफो',
    'As you entered':
        'तुमी बरयल्ले प्रमाण',
    'Taken as the presumptive profit':
        'मानिल्लो नफो घेतला',
    'Total income':
        'एकूण उत्पन्न',
    'Profit plus other income':
        'नफो आनी हेर उत्पन्न',
    'Basic exemption':
        'मूळ सूट',
    'New regime':
        'नवी पद्दत',
    'Result':
        'निकाल',
    'No limit crossed':
        'खंयचीच मर्यादा पार ना',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 मदल्यो $1$2$4 मर्यादा पार'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 चें येणें: $1 (आतामेरेन $2 आनी अपेक्षीत $3), $4 रोख.'),
    (r"^" + RATE + r" of receipts$",
     'येण्याचे $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 त धंद्याच्यो मर्यादा: $2 मदल्यो $1 पार.'),
]
