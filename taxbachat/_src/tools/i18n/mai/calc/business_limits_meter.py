"""Maithili page mai/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='कारोबारक सीमाक मीटर',
    title=f'कारोबारक सीमाक मीटर: ऑडिट, खाता-बही, GST, अनुमानित कर, मैथिलीमे, {Y}' + f" | {C.SITE_NAME}",
    desc='एखन धरिक आ अपेक्षित प्राप्ति लिखू: अनुमानित कर योजना, कर ऑडिट, खाता-बही आ GST पंजीकरणक सीमासँ पहिने कतेक गुंजाइश बाँचल अछि।',
    blurb='एहि साल अहाँक कारोबार कोन-कोन सीमा पार केलक, आ कतेक गुंजाइश बाँचल अछि।',
    h1='कारोबारक सीमाक मीटर',
    lede="एहि साल एखन धरिक प्राप्ति आ बाँकी सालमे अपेक्षित प्राप्ति लिखू। देखू जे अनुमानित कर योजना, कर ऑडिट, खाता-बही आ GST पंजीकरणक सीमासँ पहिने कतेक गुंजाइश बाँचल अछि, आ कोन सीमा अहाँ पार क' चुकल छी।",
    small=f'निवासी व्यक्ति वा HUF लेल, कर वर्ष {Y}, नव व्यवस्थाक मूल छूटक संग। आँकड़ा मात्र कारोबार वा पेशाक।' + " " + SHORT,
    secs=[('सीमा सभ', [
        'अनुमानित कर योजना (धारा 58): टर्नओवर ₹2 करोड़ धरि, वा ₹3 करोड़ जँ नगद प्राप्तिक 5% वा कम हो; धारा 62(4) क सूचीक पेशा लेल ₹50 लाख वा ₹75 लाख।',
        'कर ऑडिट (धारा 63): टर्नओवर ₹1 करोड़सँ बेसी, वा ₹10 करोड़ जँ नगद प्राप्ति आ नगद भुगतान दुनू 5% वा कम हो; पेशामे ₹50 लाखसँ बेसी। योजनाक सीमाक भीतर मानल गेल मुनाफा घोषित करी तँ ऑडिट नहि।',
        'खाता-बही (धारा 62): पछिला तीनमे सँ कोनो साल आय ₹2,50,000 सँ वा टर्नओवर ₹25 लाखसँ बेसी हो; धारा 62(4) क सूचीक पेशा लेल सदिखन।',
        'GST पंजीकरण: सामान लेल ₹40 लाखसँ, सेवा लेल ₹20 लाखसँ बेसी टर्नओवर, किछु राज्यमे कम। पार भेलाक 30 दिनमे पंजीकरण कराउ।',
    ]), ('मीटर कोना काज करैत अछि', [
        'सालक अहाँक आँकड़ा = एखन धरि भेटल रकम आ 31 मार्च 2027 धरि अपेक्षित रकम; बाँचल गुंजाइश प्रत्येक सीमा धरिक अंतर अछि।',
        'मूल छूटसँ बेसी आयक संग मानल गेल मुनाफासँ कम घोषित केला पर एही साल खाता-बही आ ऑडिट जरूरी अछि (धारा 58(3) आ 62(2)(c))।',
        'ई जानकारी अछि, सलाह नहि। नियम वैह अछि जे कर ऑडिट, खाता-बही आ GST पंजीकरण चेकरमे अछि।',
    ])])

W = {}

E = {
    'Your business':
        'अहाँक कारोबार',
    'Your work':
        'अहाँक काज',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'धारा 62(4) क सूची: कानूनी, चिकित्सा, इंजीनियरिंग, वास्तुकला, अकाउंटेंसी, तकनीकी सलाह, इंटीरियर डेकोरेशन, सूचना प्रौद्योगिकी (IT), कंपनी सेक्रेटरी',
    'A business selling goods':
        'सामान बेचयवला कारोबार',
    'A business selling services':
        'सेवा देबयवला कारोबार',
    'A business selling goods and services':
        'सामान आ सेवा, दुनूक कारोबार',
    'A profession on the section 62(4) list':
        'धारा 62(4) क सूचीक पेशा',
    'Another profession or freelancing':
        'आन पेशा वा फ्रीलांसिंग',
    'Pick your state':
        'अपन राज्य चुनू',
    'Your state or union territory':
        'अहाँक राज्य वा केंद्र शासित प्रदेश',
    'For the GST limit, which is lower in some states':
        'GST क सीमा लेल, जे किछु राज्यमे कम अछि',
    'Receipts for 2026-27':
        '2026-27 क प्राप्ति',
    'Receipts so far':
        'एखन धरिक प्राप्ति',
    'Sales or fees since 1 April 2026':
        '1 अप्रैल 2026 सँ बिक्री वा फीस',
    'Expected for the rest of the year':
        'बाँकी सालमे अपेक्षित',
    'Up to 31 March 2027':
        '31 मार्च 2027 धरि',
    'Share received in cash (%)':
        'नगदमे भेटल हिस्सा (%)',
    'Cash, and cheques or drafts that are not account payee':
        'नगद, आ एहन चेक वा ड्राफ्ट जे अकाउंट-पेयी नहि अछि',
    'More than 5% of my payments are in cash':
        'हमर 5% सँ बेसी भुगतान नगदमे होइत अछि',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'तखन ऑडिटक सीमा ₹10 करोड़ नहि, ₹1 करोड़',
    'Profit and other income':
        'मुनाफा आ आन आय',
    'Profit you will declare for the year':
        'सालक मुनाफा जे अहाँ घोषित करब',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'खाली: मानल गेल मुनाफा (6% वा 8%, वा 50%)',
    'Other income':
        'आन आय',
    'Salary after the standard deduction, interest, rent and the rest':
        'मानक कटौतीक बाद दरमाहा, सूद, भाड़ा आदि',
    'I used the presumptive scheme in any of the last five years':
        'पछिला पाँच सालमे सँ कोनो साल हम अनुमानित कर योजना लेने रही',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'आब कम घोषित केला पर खाता-बही आ ऑडिट जरूरी (धारा 58(7) आ (8))',
    'Do you need a tax audit?':
        'की अहाँकेँ कर ऑडिट (tax audit) चाही?',
    'Do you need books of account?':
        'की अहाँकेँ खाता-बही राखय पड़त?',
    'Do you need GST registration?':
        'की अहाँकेँ GST पंजीकरण चाही?',
    'Presumptive tax':
        'अनुमानित कर',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'मानल गेल अछि जे अहाँ निवासी व्यक्ति वा HUF छी, आँकड़ा मात्र कारोबार वा पेशाक अछि, आ मूल छूट नव व्यवस्थाक अछि।',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'एहि साल एखन धरिक प्राप्ति आ बाँकी सालमे अपेक्षित प्राप्ति लिखू।',
    'Within':
        'सीमाक भीतर',
    'Close: within 10%':
        'लग: 10% क भीतर',
    'Crossed already: out of the scheme':
        "पार भ' गेल: योजनासँ बाहर",
    'Expected to cross: out of the scheme':
        'पार होयबाक संभावना: योजनासँ बाहर',
    'Audit needed':
        'ऑडिट जरूरी',
    'Audit probably needed':
        'ऑडिट शायद जरूरी',
    'Over, but excused while you declare the presumptive profit':
        'पार, मुदा मानल गेल मुनाफा घोषित करैत रहब तक छूट',
    'Always needed for a profession on the section 62(4) list':
        'धारा 62(4) क सूचीक पेशा लेल सदिखन जरूरी',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'शायद जरूरी: अधिनियम अनुमानित कर योजनाकेँ स्पष्ट छूट नहि दैत अछि',
    'Crossed: books from 2027-28':
        'पार: 2027-28 सँ खाता-बही',
    'Crossed: books probably needed from 2027-28':
        'पार: 2027-28 सँ खाता-बही शायद जरूरी',
    'Enter your profit to check':
        'जाँच लेल अपन मुनाफा लिखू',
    'Needed: you declare less than the presumptive profit':
        'जरूरी: अहाँ मानल गेल मुनाफासँ कम घोषित करैत छी',
    'Crossed already: register within 30 days':
        "पार भ' गेल: 30 दिनमे पंजीकरण कराउ",
    'Expected to cross: register within 30 days of crossing':
        'पार होयबाक संभावना: पार भेलाक 30 दिनमे पंजीकरण कराउ',
    'Not open to this work':
        'एहि काज लेल उपलब्ध नहि',
    'Presumptive scheme (section 58)':
        'अनुमानित कर योजना (धारा 58)',
    'Tax audit (section 63)':
        'कर ऑडिट (धारा 63)',
    'Books of account (section 62)':
        'खाता-बही (धारा 62)',
    'Books: turnover (section 62)':
        'खाता-बही: टर्नओवर (धारा 62)',
    'Books: income (section 62)':
        'खाता-बही: आय (धारा 62)',
    'Books this year (section 62(2)(c))':
        'एहि साल खाता-बही (धारा 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST पंजीकरण (CGST अधिनियमक धारा 22)',
    '<em>No</em> limit crossed':
        '<em>कोनो</em> सीमा पार नहि',
    'Receipts for the year':
        'सालक प्राप्ति',
    'Next limit':
        'अगिला सीमा',
    'Room left before it':
        'ओहिसँ पहिने बाँचल गुंजाइश',
    'Limit':
        'सीमा',
    'Limit amount':
        'सीमाक रकम',
    'Room left':
        'बाँचल गुंजाइश',
    'Your figure':
        'अहाँक आँकड़ा',
    'Status':
        'स्थिति',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>दू तरहेँ पढ़ल जाइत अछि।</b> मूल छूटसँ बेसी आयक संग मानल गेल मुनाफासँ कम घोषित केला पर, सोझ पढ़लासँ धारा 58(3) मे खाता-बही आ ऑडिट जरूरी अछि; किछु लोक एकरा मात्र ओहि लोकक लेल मानैत छथि जे पछिला पाँच सालमे योजना लेने छलाह। कोनो CA सँ पुछू।',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>अहाँक राज्यमे GST क सीमा कम अछि।</b> एतय कम रकम लेल गेल अछि; अपन राज्यक GST कार्यालयसँ पुष्टि करू।',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>अपन राज्य चुनू।</b> किछु राज्यमे GST क सीमा कम अछि; ताधरि सामान्य सीमा लेल गेल अछि।',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        "बाँचल गुंजाइश = सीमा घटाउ एहि सालक आँकड़ा (एखन धरिक आ अपेक्षित प्राप्ति); माइनस आँकड़ाक मतलब अहाँ सीमा पार क' चुकल छी।",
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'एहि साल खाता-बहीक कोनो सीमा पार भेला पर अगिला तीन साल खाता-बही राखय पड़त (धारा 62(2)(a)); मानल गेल मुनाफासँ कम घोषित केला पर एही साल (धारा 62(2)(c))।',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST टर्नओवरमे अहाँक PAN क अंतर्गत पूरा भारतक सभ सप्लाई गनल जाइत अछि, छूटवला आ निर्यात सेहो; किछु मामलामे पहिल टाकासँ पंजीकरण जरूरी अछि, जेना दोसर राज्यमे सामान बेचब।',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'जे चेक वा ड्राफ्ट अकाउंट-पेयी नहि अछि, ओ नगद गनल जाइत अछि (धारा 58(9) आ 63(5)(b))।',
    'So far plus expected':
        'एखन धरि आ अपेक्षित',
    'Received in cash':
        'नगद भेटल',
    'Presumptive profit':
        'मानल गेल मुनाफा',
    '6% of receipts by bank or UPI, 8% of cash':
        'बैंक वा UPI सँ भेटल प्राप्तिक 6%, नगदक 8%',
    'Profit for the year':
        'सालक मुनाफा',
    'As you entered':
        'जेना अहाँ लिखलहुँ',
    'Taken as the presumptive profit':
        'मानल गेल मुनाफा लेल गेल',
    'Total income':
        'कुल आय',
    'Profit plus other income':
        'मुनाफा आ आन आय',
    'Basic exemption':
        'मूल छूट',
    'New regime':
        'नव व्यवस्था',
    'Result':
        'परिणाम',
    'No limit crossed':
        'कोनो सीमा पार नहि',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 मे सँ $1$2$4 सीमा पार'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 क प्राप्ति: $1 (एखन धरि $2 आ अपेक्षित $3), $4 नगदमे।'),
    (r"^" + RATE + r" of receipts$",
     'प्राप्तिक $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 मे कारोबारक सीमा: $2 मे सँ $1 पार।'),
]
