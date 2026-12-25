"""Hindi page hi/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='कारोबार की सीमाओं का मीटर',
    title=f'कारोबार की सीमाओं का मीटर: ऑडिट, खाते-बही, GST, अनुमानित कर, हिन्दी में, {Y}' + f" | {C.SITE_NAME}",
    desc='अब तक की और अपेक्षित प्राप्तियाँ डालें: अनुमानित कर योजना, टैक्स ऑडिट, खाते-बही और GST पंजीकरण की सीमाओं से पहले कितनी गुंजाइश बची है।',
    blurb='इस साल आपके कारोबार ने कौन-सी सीमाएँ पार कीं, और कितनी गुंजाइश बची है।',
    h1='कारोबार की सीमाओं का मीटर',
    lede='इस साल अब तक की प्राप्तियाँ और बाक़ी साल में अपेक्षित प्राप्तियाँ डालें। देखें कि अनुमानित कर योजना, टैक्स ऑडिट, खाते-बही और GST पंजीकरण की सीमाओं से पहले कितनी गुंजाइश बची है, और कौन-सी सीमाएँ आप पार कर चुके हैं।',
    small=f'निवासी व्यक्ति या HUF के लिए, कर वर्ष {Y}, नई व्यवस्था की मूल छूट के साथ। आँकड़े सिर्फ़ कारोबार या पेशे के।' + " " + SHORT,
    secs=[('सीमाएँ', [
        'अनुमानित कर योजना (धारा 58): टर्नओवर ₹2 करोड़ तक, या ₹3 करोड़ अगर नक़द प्राप्तियों का 5% या कम हो; धारा 62(4) की सूची वाले पेशे के लिए ₹50 लाख या ₹75 लाख।',
        'टैक्स ऑडिट (धारा 63): टर्नओवर ₹1 करोड़ से ऊपर, या ₹10 करोड़ अगर नक़द प्राप्तियाँ और नक़द भुगतान दोनों 5% या कम हों; पेशे में ₹50 लाख से ऊपर। योजना की सीमा के अंदर अनुमानित मुनाफ़ा घोषित करें तो ऑडिट नहीं।',
        'खाते-बही (धारा 62): पिछले तीन में से किसी साल आय ₹2,50,000 से या टर्नओवर ₹25 लाख से ऊपर हो; धारा 62(4) की सूची वाले पेशे के लिए हमेशा।',
        'GST पंजीकरण: सामान के लिए ₹40 लाख से, सेवाओं के लिए ₹20 लाख से ऊपर का टर्नओवर, कुछ राज्यों में कम। पार होने के 30 दिन में पंजीकरण कराएँ।',
    ]), ('मीटर कैसे काम करता है', [
        'साल का आपका आँकड़ा = अब तक मिली रकम और 31 मार्च 2027 तक अपेक्षित रकम; बची गुंजाइश हर सीमा तक का फ़ासला है।',
        'मूल छूट से ऊपर आय के साथ अनुमानित मुनाफ़े से कम घोषित करने पर इसी साल खाते-बही और ऑडिट ज़रूरी हैं (धारा 58(3) और 62(2)(c))।',
        'यह जानकारी है, सलाह नहीं। नियम वही हैं जो टैक्स ऑडिट, खाते-बही और GST पंजीकरण चेकर में हैं।',
    ])])

W = {}

E = {
    'Your business':
        'आपका कारोबार',
    'Your work':
        'आपका काम',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'धारा 62(4) की सूची: क़ानूनी, चिकित्सा, इंजीनियरिंग, आर्किटेक्चर, अकाउंटेंसी, तकनीकी सलाह, इंटीरियर डेकोरेशन, सूचना प्रौद्योगिकी (IT), कंपनी सेक्रेटरी',
    'A business selling goods':
        'सामान बेचने वाला कारोबार',
    'A business selling services':
        'सेवाएँ देने वाला कारोबार',
    'A business selling goods and services':
        'सामान और सेवाएँ, दोनों वाला कारोबार',
    'A profession on the section 62(4) list':
        'धारा 62(4) की सूची वाला पेशा',
    'Another profession or freelancing':
        'कोई और पेशा या फ़्रीलांसिंग',
    'Pick your state':
        'अपना राज्य चुनें',
    'Your state or union territory':
        'आपका राज्य या केंद्र शासित प्रदेश',
    'For the GST limit, which is lower in some states':
        'GST की सीमा के लिए, जो कुछ राज्यों में कम है',
    'Receipts for 2026-27':
        '2026-27 की प्राप्तियाँ',
    'Receipts so far':
        'अब तक की प्राप्तियाँ',
    'Sales or fees since 1 April 2026':
        '1 अप्रैल 2026 से अब तक की बिक्री या फ़ीस',
    'Expected for the rest of the year':
        'बाक़ी साल में अपेक्षित',
    'Up to 31 March 2027':
        '31 मार्च 2027 तक',
    'Share received in cash (%)':
        'नक़द में मिला हिस्सा (%)',
    'Cash, and cheques or drafts that are not account payee':
        'नक़द, और ऐसे चेक या ड्राफ़्ट जो अकाउंट पेयी नहीं हैं',
    'More than 5% of my payments are in cash':
        'मेरे 5% से ज़्यादा भुगतान नक़द में होते हैं',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'तब ऑडिट की सीमा ₹10 करोड़ नहीं, ₹1 करोड़ है',
    'Profit and other income':
        'मुनाफ़ा और दूसरी आय',
    'Profit you will declare for the year':
        'साल का मुनाफ़ा जो आप घोषित करेंगे',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'खाली: अनुमानित मुनाफ़ा (6% या 8%, या 50%)',
    'Other income':
        'दूसरी आय',
    'Salary after the standard deduction, interest, rent and the rest':
        'मानक कटौती के बाद वेतन, ब्याज, किराया वग़ैरह',
    'I used the presumptive scheme in any of the last five years':
        'मैंने पिछले पाँच सालों में से किसी साल अनुमानित कर योजना ली थी',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'अब कम घोषित करने पर खाते-बही और ऑडिट ज़रूरी (धारा 58(7) और (8))',
    'Do you need a tax audit?':
        'क्या आपको टैक्स ऑडिट चाहिए?',
    'Do you need books of account?':
        'क्या आपको खाते-बही रखने हैं?',
    'Do you need GST registration?':
        'क्या आपको GST पंजीकरण चाहिए?',
    'Presumptive tax':
        'अनुमानित कर',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'मान लिया गया है कि आप निवासी व्यक्ति या HUF हैं, आँकड़े सिर्फ़ कारोबार या पेशे के हैं, और मूल छूट नई व्यवस्था की है।',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'इस साल अब तक की प्राप्तियाँ और बाक़ी साल में अपेक्षित प्राप्तियाँ डालें।',
    'Within':
        'सीमा के अंदर',
    'Close: within 10%':
        'क़रीब: 10% के अंदर',
    'Crossed already: out of the scheme':
        'पार हो चुकी: योजना से बाहर',
    'Expected to cross: out of the scheme':
        'पार होने की उम्मीद: योजना से बाहर',
    'Audit needed':
        'ऑडिट ज़रूरी',
    'Audit probably needed':
        'ऑडिट शायद ज़रूरी',
    'Over, but excused while you declare the presumptive profit':
        'पार, पर अनुमानित मुनाफ़ा घोषित करते रहने तक छूट',
    'Always needed for a profession on the section 62(4) list':
        'धारा 62(4) की सूची वाले पेशे के लिए हमेशा ज़रूरी',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'शायद ज़रूरी: अधिनियम अनुमानित कर योजना को साफ़ छूट नहीं देता',
    'Crossed: books from 2027-28':
        'पार: 2027-28 से खाते-बही',
    'Crossed: books probably needed from 2027-28':
        'पार: 2027-28 से खाते-बही शायद ज़रूरी',
    'Enter your profit to check':
        'जाँचने के लिए अपना मुनाफ़ा डालें',
    'Needed: you declare less than the presumptive profit':
        'ज़रूरी: आप अनुमानित मुनाफ़े से कम घोषित करते हैं',
    'Crossed already: register within 30 days':
        'पार हो चुकी: 30 दिन में पंजीकरण कराएँ',
    'Expected to cross: register within 30 days of crossing':
        'पार होने की उम्मीद: पार होने के 30 दिन में पंजीकरण कराएँ',
    'Not open to this work':
        'इस काम के लिए उपलब्ध नहीं',
    'Presumptive scheme (section 58)':
        'अनुमानित कर योजना (धारा 58)',
    'Tax audit (section 63)':
        'टैक्स ऑडिट (धारा 63)',
    'Books of account (section 62)':
        'खाते-बही (धारा 62)',
    'Books: turnover (section 62)':
        'खाते-बही: टर्नओवर (धारा 62)',
    'Books: income (section 62)':
        'खाते-बही: आय (धारा 62)',
    'Books this year (section 62(2)(c))':
        'इस साल खाते-बही (धारा 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST पंजीकरण (CGST अधिनियम धारा 22)',
    '<em>No</em> limit crossed':
        '<em>कोई</em> सीमा पार नहीं',
    'Receipts for the year':
        'साल की प्राप्तियाँ',
    'Next limit':
        'अगली सीमा',
    'Room left before it':
        'उससे पहले बची गुंजाइश',
    'Limit':
        'सीमा',
    'Limit amount':
        'सीमा की रकम',
    'Room left':
        'बची गुंजाइश',
    'Your figure':
        'आपका आँकड़ा',
    'Status':
        'स्थिति',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>दो तरह से पढ़ा जाता है।</b> मूल छूट से ऊपर आय के साथ अनुमानित मुनाफ़े से कम घोषित करने पर, सीधे पढ़ने से धारा 58(3) में खाते-बही और ऑडिट ज़रूरी हैं; कुछ लोग इसे सिर्फ़ उन पर लागू मानते हैं जिन्होंने पिछले पाँच सालों में योजना ली थी। किसी CA से पूछें।',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>आपके राज्य में GST की सीमा कम है।</b> यहाँ कम वाली रकम ली गई है; अपने राज्य के GST दफ़्तर से पुष्टि करें।',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>अपना राज्य चुनें।</b> कुछ राज्यों में GST की सीमा कम है; तब तक आम सीमा ली गई है।',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'बची गुंजाइश = सीमा घटा इस साल का आँकड़ा (अब तक की प्राप्तियाँ और अपेक्षित प्राप्तियाँ); माइनस आँकड़े का मतलब है आप सीमा पार कर चुके हैं।',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'इस साल खाते-बही की कोई सीमा पार हो तो अगले तीन साल खाते-बही रखने होंगे (धारा 62(2)(a)); अनुमानित मुनाफ़े से कम घोषित करने पर इसी साल (धारा 62(2)(c))।',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST के टर्नओवर में आपके PAN के तहत पूरे भारत की हर सप्लाई गिनी जाती है, छूट वाली और निर्यात भी; कुछ मामलों में पहले रुपये से पंजीकरण ज़रूरी है, जैसे दूसरे राज्य में सामान बेचना।',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'जो चेक या ड्राफ़्ट अकाउंट पेयी नहीं है, वह नक़द गिना जाता है (धारा 58(9) और 63(5)(b))।',
    'So far plus expected':
        'अब तक की और अपेक्षित',
    'Received in cash':
        'नक़द में मिला',
    'Presumptive profit':
        'अनुमानित मुनाफ़ा',
    '6% of receipts by bank or UPI, 8% of cash':
        'बैंक या UPI से मिली प्राप्तियों का 6%, नक़द का 8%',
    'Profit for the year':
        'साल का मुनाफ़ा',
    'As you entered':
        'जैसा आपने डाला',
    'Taken as the presumptive profit':
        'अनुमानित मुनाफ़ा माना गया',
    'Total income':
        'कुल आय',
    'Profit plus other income':
        'मुनाफ़ा और दूसरी आय',
    'Basic exemption':
        'मूल छूट',
    'New regime':
        'नई व्यवस्था',
    'Result':
        'नतीजा',
    'No limit crossed':
        'कोई सीमा पार नहीं',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 में से $1$2$4 सीमाएँ पार'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 की प्राप्तियाँ: $1 (अब तक $2 और अपेक्षित $3), $4 नक़द में।'),
    (r"^" + RATE + r" of receipts$",
     'प्राप्तियों का $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 में कारोबार की सीमाएँ: $2 में से $1 पार।'),
]
