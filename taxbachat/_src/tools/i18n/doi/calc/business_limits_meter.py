"""Dogri page doi/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='कारोबार दी सीमें दा मीटर',
    title=f'कारोबार दी सीमें दा मीटर: ऑडिट, खाते-बही, GST, अनुमानित टैक्स, डोगरी च, {Y}' + f" | {C.SITE_NAME}",
    desc='हुन तगर दी ते उमीद आह्लियां प्राप्तियां लिखो: अनुमानित टैक्स योजना, टैक्स ऑडिट, खाते-बही ते GST पंजीकरण दी सीमें शा पैह्लें किन्नी गुंजाइश बची ऐ।',
    blurb='इस साल तुंदे कारोबार नै केह्ड़ियां सीमां पार कीतियां, ते किन्नी गुंजाइश बची ऐ।',
    h1='कारोबार दी सीमें दा मीटर',
    lede='इस साल हुन तगर दी प्राप्तियां ते बाकी साल च उमीद आह्लियां प्राप्तियां लिखो। दिक्खो जे अनुमानित टैक्स योजना, टैक्स ऑडिट, खाते-बही ते GST पंजीकरण दी सीमें शा पैह्लें किन्नी गुंजाइश बची ऐ, ते केह्ड़ियां सीमां तुस पार करी चुके ओ।',
    small=f'निवासी व्यक्ति जां HUF आस्तै, टैक्स साल {Y}, नमीं व्यवस्था दी मूल छूट कन्नै। आंकड़े सिर्फ कारोबार जां पेशे दे।' + " " + SHORT,
    secs=[('सीमां', [
        'अनुमानित टैक्स योजना (धारा 58): टर्नओवर ₹2 करोड़ तगर, जां ₹3 करोड़ जेकर नकद प्राप्तियें दा 5% जां घट्ट होऐ; धारा 62(4) दी सूची आह्ले पेशे आस्तै ₹50 लाख जां ₹75 लाख।',
        'टैक्स ऑडिट (धारा 63): टर्नओवर ₹1 करोड़ शा मता, जां ₹10 करोड़ जेकर नकद प्राप्तियां ते नकद भुगतान दोऐ 5% जां घट्ट होन; पेशे च ₹50 लाख शा मता। योजना दी सीमा दे अंदर मन्नेआ गेआ मुनाफा घोषित करो तां ऑडिट नेईं।',
        'खाते-बही (धारा 62): पिछले त्रै सालें चा कुसै साल आमदनी ₹2,50,000 शा जां टर्नओवर ₹25 लाख शा मता होऐ; धारा 62(4) दी सूची आह्ले पेशे आस्तै हमेशां।',
        'GST पंजीकरण: सामान आस्तै ₹40 लाख, सेवाएं आस्तै ₹20 लाख शा मता टर्नओवर, किश राज्यें च घट्ट। पार होने दे 30 दिनें च पंजीकरण करोआओ।',
    ]), ("मीटर कि'यां कम्म करदा ऐ", [
        'साल दा तुंदा आंकड़ा = हुन तगर मिली रकम ते 31 मार्च 2027 तगर उमीद आह्ली रकम; बची गुंजाइश हर सीमा तगर दा फासला ऐ।',
        'मूल छूट शा मती आमदनी कन्नै मन्नेआ गेदे मुनाफे शा घट्ट घोषित करने पर इसै साल खाते-बही ते ऑडिट जरूरी न (धारा 58(3) ते 62(2)(c))।',
        'एह् जानकारी ऐ, सलाह नेईं। नियम ओह्ऐ न जेह्ड़े टैक्स ऑडिट, खाते-बही ते GST पंजीकरण चेकर च न।',
    ])])

W = {}

E = {
    'Your business':
        'तुंदा कारोबार',
    'Your work':
        'तुंदा कम्म',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'धारा 62(4) दी सूची: कानूनी, चिकित्सा, इंजीनियरिंग, वास्तुकला, अकाउंटेंसी, तकनीकी सलाह, इंटीरियर डेकोरेशन, सूचना प्रौद्योगिकी (IT), कंपनी सेक्रेटरी',
    'A business selling goods':
        'सामान बेचने आह्ला कारोबार',
    'A business selling services':
        'सेवाएं देने आह्ला कारोबार',
    'A business selling goods and services':
        'सामान ते सेवाएं, दोनें आह्ला कारोबार',
    'A profession on the section 62(4) list':
        'धारा 62(4) दी सूची आह्ला पेशा',
    'Another profession or freelancing':
        'कोई होर पेशा जां फ्रीलांसिंग',
    'Pick your state':
        'अपना राज्य चुनो',
    'Your state or union territory':
        'तुंदा राज्य जां केंद्र शासित प्रदेश',
    'For the GST limit, which is lower in some states':
        'GST दी सीमा आस्तै, जेह्ड़ी किश राज्यें च घट्ट ऐ',
    'Receipts for 2026-27':
        '2026-27 दी प्राप्तियां',
    'Receipts so far':
        'हुन तगर दी प्राप्तियां',
    'Sales or fees since 1 April 2026':
        '1 अप्रैल 2026 थमां बिक्री जां फीस',
    'Expected for the rest of the year':
        'बाकी साल च उमीद',
    'Up to 31 March 2027':
        '31 मार्च 2027 तगर',
    'Share received in cash (%)':
        'नकद मिलेआ हिस्सा (%)',
    'Cash, and cheques or drafts that are not account payee':
        'नकद, ते ऐसे चेक जां ड्राफ्ट जेह्ड़े अकाउंट-पेयी नेईं न',
    'More than 5% of my payments are in cash':
        'मेरे 5% शा मते भुगतान नकद होंदे न',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'तां ऑडिट दी सीमा ₹10 करोड़ नेईं, ₹1 करोड़ ऐ',
    'Profit and other income':
        'मुनाफा ते होर आमदनी',
    'Profit you will declare for the year':
        'साल दा मुनाफा जेह्ड़ा तुस घोषित करगे ओ',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'खाली: मन्नेआ गेआ मुनाफा (6% जां 8%, जां 50%)',
    'Other income':
        'होर आमदनी',
    'Salary after the standard deduction, interest, rent and the rest':
        'मानक कटौती दे बाद तनखाह, ब्याज, किराया बगैरा',
    'I used the presumptive scheme in any of the last five years':
        'पिछले पंज सालें चा कुसै साल में अनुमानित टैक्स योजना लेई ही',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'हुन घट्ट घोषित करने पर खाते-बही ते ऑडिट जरूरी (धारा 58(7) ते (8))',
    'Do you need a tax audit?':
        'केह् तुसें गी टैक्स ऑडिट (tax audit) चाहिदा?',
    'Do you need books of account?':
        'केह् तुसें गी खाते-बही रक्खने पौंगे?',
    'Do you need GST registration?':
        'केह् तुसें गी GST पंजीकरण चाहिदा?',
    'Presumptive tax':
        'अनुमानित टैक्स',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'मन्नेआ गेदा ऐ जे तुस निवासी व्यक्ति जां HUF ओ, आंकड़े सिर्फ कारोबार जां पेशे दे न, ते मूल छूट नमीं व्यवस्था दी ऐ।',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'इस साल हुन तगर दी प्राप्तियां ते बाकी साल च उमीद आह्लियां प्राप्तियां लिखो।',
    'Within':
        'सीमा दे अंदर',
    'Close: within 10%':
        'नेड़ै: 10% दे अंदर',
    'Crossed already: out of the scheme':
        'पार होई चुकी: योजना थमां बाह्र',
    'Expected to cross: out of the scheme':
        'पार होने दी उमीद: योजना थमां बाह्र',
    'Audit needed':
        'ऑडिट जरूरी',
    'Audit probably needed':
        'ऑडिट शायद जरूरी',
    'Over, but excused while you declare the presumptive profit':
        'पार, पर मन्नेआ गेआ मुनाफा घोषित करदे रौह्ने तगर छूट',
    'Always needed for a profession on the section 62(4) list':
        'धारा 62(4) दी सूची आह्ले पेशे आस्तै हमेशां जरूरी',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'शायद जरूरी: अधिनियम अनुमानित टैक्स योजना गी साफ छूट नेईं दिंदा',
    'Crossed: books from 2027-28':
        'पार: 2027-28 थमां खाते-बही',
    'Crossed: books probably needed from 2027-28':
        'पार: 2027-28 थमां खाते-बही शायद जरूरी',
    'Enter your profit to check':
        'जांचने आस्तै अपना मुनाफा लिखो',
    'Needed: you declare less than the presumptive profit':
        'जरूरी: तुस मन्नेआ गेदे मुनाफे शा घट्ट घोषित करदे ओ',
    'Crossed already: register within 30 days':
        'पार होई चुकी: 30 दिनें च पंजीकरण करोआओ',
    'Expected to cross: register within 30 days of crossing':
        'पार होने दी उमीद: पार होने दे 30 दिनें च पंजीकरण करोआओ',
    'Not open to this work':
        'इस कम्मै आस्तै उपलब्ध नेईं',
    'Presumptive scheme (section 58)':
        'अनुमानित टैक्स योजना (धारा 58)',
    'Tax audit (section 63)':
        'टैक्स ऑडिट (धारा 63)',
    'Books of account (section 62)':
        'खाते-बही (धारा 62)',
    'Books: turnover (section 62)':
        'खाते-बही: टर्नओवर (धारा 62)',
    'Books: income (section 62)':
        'खाते-बही: आमदनी (धारा 62)',
    'Books this year (section 62(2)(c))':
        'इस साल खाते-बही (धारा 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST पंजीकरण (CGST अधिनियम दी धारा 22)',
    '<em>No</em> limit crossed':
        '<em>कोई</em> सीमा पार नेईं',
    'Receipts for the year':
        'साल दी प्राप्तियां',
    'Next limit':
        'अगली सीमा',
    'Room left before it':
        'उस शा पैह्लें बची गुंजाइश',
    'Limit':
        'सीमा',
    'Limit amount':
        'सीमा दी रकम',
    'Room left':
        'बची गुंजाइश',
    'Your figure':
        'तुंदा आंकड़ा',
    'Status':
        'स्थिति',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>दो तरीकें कन्नै पढ़ेआ जंदा ऐ।</b> मूल छूट शा मती आमदनी कन्नै मन्नेआ गेदे मुनाफे शा घट्ट घोषित करने पर, सिद्धा पढ़ने कन्नै धारा 58(3) च खाते-बही ते ऑडिट जरूरी न; किश लोक इसगी सिर्फ उनें आस्तै मनदे न जिनें पिछले पंज सालें च योजना लेई ही। कुसै CA कोला पुच्छो।',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>तुंदे राज्य च GST दी सीमा घट्ट ऐ।</b> इत्थें घट्ट रकम लेई गेदी ऐ; अपने राज्य दे GST दफ्तर कोला पुष्टि करो।',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>अपना राज्य चुनो।</b> किश राज्यें च GST दी सीमा घट्ट ऐ; उसले तगर आम सीमा लेई गेदी ऐ।',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'बची गुंजाइश = सीमा घटाओ इस साल दा आंकड़ा (हुन तगर दी ते उमीद आह्ली प्राप्तियां); माइनस आंकड़े दा मतलब ऐ तुस सीमा पार करी चुके ओ।',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'इस साल खाते-बही दी कोई सीमा पार होऐ तां अगले त्रै साल खाते-बही रक्खने पौंगे (धारा 62(2)(a)); मन्नेआ गेदे मुनाफे शा घट्ट घोषित करने पर इसै साल (धारा 62(2)(c))।',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        "GST टर्नओवर च तुंदे PAN हेठ पूरे भारत दी हर सप्लाई गिनी जंदी ऐ, छूट आह्ली ते निर्यात बी; किश मामलें च पैह्ले रपेऐ थमां पंजीकरण जरूरी ऐ, जि'यां दूए राज्य च सामान बेचना।",
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'जेह्ड़ा चेक जां ड्राफ्ट अकाउंट-पेयी नेईं, ओह् नकद गिनेआ जंदा ऐ (धारा 58(9) ते 63(5)(b))।',
    'So far plus expected':
        'हुन तगर ते उमीद',
    'Received in cash':
        'नकद मिलेआ',
    'Presumptive profit':
        'मन्नेआ गेआ मुनाफा',
    '6% of receipts by bank or UPI, 8% of cash':
        'बैंक जां UPI कन्नै मिली प्राप्तियें दा 6%, नकद दा 8%',
    'Profit for the year':
        'साल दा मुनाफा',
    'As you entered':
        "जि'यां तुसें लिखेआ",
    'Taken as the presumptive profit':
        'मन्नेआ गेआ मुनाफा लेआ गेआ',
    'Total income':
        'कुल आमदनी',
    'Profit plus other income':
        'मुनाफा ते होर आमदनी',
    'Basic exemption':
        'मूल छूट',
    'New regime':
        'नमीं व्यवस्था',
    'Result':
        'नतीजा',
    'No limit crossed':
        'कोई सीमा पार नेईं',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 चों $1$2$4 सीमां पार'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 दी प्राप्तियां: $1 (हुन तगर $2 ते उमीद $3), $4 नकद।'),
    (r"^" + RATE + r" of receipts$",
     'प्राप्तियें दा $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 च कारोबार दियां सीमां: $2 चों $1 पार।'),
]
