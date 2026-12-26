"""hi page hi/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='संपत्ति ख़रीदार की कर चेकलिस्ट',
    title='घर ख़रीदते समय कर की चेकलिस्ट: TDS, स्टांप शुल्क मूल्य और नक़द' + " | " + C.SITE_NAME,
    desc='मकान, फ़्लैट या प्लॉट ख़रीद रहे हैं? काटने वाला TDS और जमा करने की तारीख़, स्टांप शुल्क मूल्य का अंतर, नक़द की सीमा और NRI विक्रेता का नियम देखें।',
    blurb='घर या प्लॉट ख़रीद रहे हैं: काटने वाला TDS और जमा करने की तारीख़, स्टांप शुल्क मूल्य का अंतर, नक़द की सीमा और NRI विक्रेता का नियम।',
    h1='संपत्ति ख़रीदार की कर चेकलिस्ट',
    lede='मकान, फ़्लैट या प्लॉट ख़रीद रहे हैं? क़ीमत, स्टांप शुल्क मूल्य और भुगतान की तारीख़ डालें। आपको काटने वाला TDS और उसे जमा करने की तारीख़ें, स्टांप शुल्क मूल्य का अंतर आपकी आय है या नहीं, नक़द चल सकता है या नहीं, और विक्रेता अनिवासी हो तो क्या बदलता है, दिखेगा।',
    small='व्यक्ति के लिए, जो 1 अप्रैल 2026 से किसी व्यक्ति से ज़मीन या इमारत (कृषि भूमि नहीं) ख़रीदता है। TDS, अंतर और नक़द का नियम इस साइट के संपत्ति TDS, NRI संपत्ति TDS, स्टांप शुल्क मूल्य अंतर और नक़द नियम कैलकुलेटर से निकाले जाते हैं।' + ' ' + SHORT,
    secs=[
        ('चेकलिस्ट कैसे बनती है', [
            'पहले विक्रेता का PAN लें। PAN न हो तो TDS कम से कम 20% (धारा 397(2))। निवासी विक्रेता: क़ीमत या स्टांप शुल्क मूल्य में से जो ज़्यादा हो उसका 1%, जब दोनों में से कोई ₹50 लाख या उससे ज़्यादा हो (धारा 393(1), तालिका क्रम 3(i), पुरानी 194-IA; Note 3, वित्त अधिनियम, 2026 से बदला हुआ)।',
            'TDS ई-फ़ाइलिंग पोर्टल पर Form 141 से, कटौती के महीने के अंत से तीस दिन के अंदर जमा करें (नियम 218(3)), और उसके पंद्रह दिन के अंदर विक्रेता को Form 132 दें। TAN की ज़रूरत नहीं। अनिवासी विक्रेता: पूरी क़ीमत पर पूंजीगत लाभ की दर, सरचार्ज और सेस के साथ, ₹50 लाख की कोई सीमा नहीं (धारा 393(2), पुरानी 195)।',
        ]),
        ('स्टांप शुल्क मूल्य का अंतर और नक़द', [
            'स्टांप शुल्क मूल्य क़ीमत से ₹50,000 और क़ीमत के 10% में से जो ज़्यादा हो, उससे ज़्यादा ऊपर हो, तो पूरा अंतर आपकी अन्य स्रोतों से आय है (धारा 92(2)(m), पुरानी 56(2)(x))। रिश्तेदार से ख़रीद पर यह नियम नहीं।',
            'विक्रेता किसी संपत्ति के लिए ₹20,000 या उससे ज़्यादा नक़द नहीं ले सकता, एडवांस भी (धारा 185; धारा 189(c) में “specified sum”), वरना उस पर उतना ही जुर्माना लग सकता है (धारा 450)। अकाउंट पेयी चेक, ड्राफ़्ट या बैंक ट्रांसफ़र से भुगतान करें।',
        ]),
        ('उदाहरण', [
            'आशा किसी निवासी से ₹80,00,000 में फ़्लैट ख़रीदती है और 20 अगस्त 2026 को रजिस्ट्री कराती है। स्टांप शुल्क मूल्य ₹92,00,000 है। TDS ज़्यादा आँकड़े का 1%: ₹92,000; विक्रेता को ₹79,08,000। Form 141 से 30 सितंबर 2026 तक जमा, Form 132 15 अक्टूबर 2026 तक। अंतर ₹12,00,000, ₹8,00,000 से ज़्यादा: यह 2026-27 में उसकी आय है।',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'सौदा',
    'The seller is':
        'विक्रेता है',
    'Resident in India':
        'भारत का निवासी',
    'Non-resident (NRI)':
        'अनिवासी (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'कर के हिसाब से, नागरिकता से नहीं। अनिवासी विक्रेता हो तो TDS अलग होता है',
    'Price you pay':
        'आप जो क़ीमत देते हैं',
    'All of it: the token, the advances and the rest':
        'पूरी रक़म: टोकन, एडवांस और बाक़ी',
    'Stamp duty value':
        'स्टांप शुल्क मूल्य',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'रजिस्ट्रार जो सर्किल रेट या रेडी रेकनर मूल्य लेता है। क़ीमत के बराबर हो तो खाली छोड़ें',
    'Date you pay':
        'भुगतान की तारीख़',
    'The registration date, or the day you pay most of the price':
        'रजिस्ट्री की तारीख़, या जिस दिन आप क़ीमत का ज़्यादातर हिस्सा देते हैं',
    'The seller has not given me a PAN':
        'विक्रेता ने मुझे PAN नहीं दिया है',
    'Paid in cash':
        'नक़द दिया',
    'Any part of the price, the token or an advance, in cash':
        'क़ीमत, टोकन या एडवांस का कोई भी हिस्सा, नक़द में',
    'Agreement signed before registration':
        'रजिस्ट्री से पहले हुआ एग्रीमेंट',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'क़ीमत तय करने वाला एग्रीमेंट रजिस्ट्री से पहले की तारीख़ को हुआ था',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'क़ीमत का कुछ हिस्सा एग्रीमेंट की तारीख़ पर या उससे पहले अकाउंट पेयी चेक, ड्राफ़्ट या बैंक ट्रांसफ़र से दिया गया था',
    'Stamp duty value on the agreement date':
        'एग्रीमेंट की तारीख़ पर स्टांप शुल्क मूल्य',
    'Used instead of the value above when both boxes are ticked':
        'दोनों बॉक्स पर टिक हो तो ऊपर वाले मूल्य की जगह यह लिया जाता है',
    'You and the seller':
        'आप और विक्रेता',
    'I am buying from a relative':
        'मैं किसी रिश्तेदार से ख़रीद रहा/रही हूँ',
    'Your other taxable income this year':
        'इस साल आपकी बाक़ी कर-योग्य आय',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'कटौतियों के बाद। सिर्फ़ स्टांप शुल्क मूल्य के अंतर पर कर का अंदाज़ा लगाने के लिए',
    'A non-resident seller has owned it':
        'अनिवासी विक्रेता के पास यह कितने समय से है',
    'More than 24 months':
        '24 महीने से ज़्यादा',
    '24 months or less':
        '24 महीने या कम',
    'Your purchase':
        'आपकी ख़रीद',
    'Enter the price you pay to see your checklist.':
        'अपनी चेकलिस्ट देखने के लिए आप जो क़ीमत देते हैं, वह डालें।',
    'TDS on each payment, with joint buyers or sellers':
        'हर भुगतान पर TDS, साझा ख़रीदारों या विक्रेताओं के साथ',
    'Check the date you pay.':
        'भुगतान की तारीख़ जाँचें।',
    'Seller':
        'विक्रेता',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'विक्रेता ने PAN नहीं दिया: जब तक वह नियम 217 वाली जानकारी नहीं देता, ज़्यादा दर लग सकती है। यह जानकारी लिखित में माँगें।',
    'Check the seller’s PAN before the first payment.':
        'पहले भुगतान से पहले विक्रेता का PAN जाँच लें।',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS स्टांप शुल्क मूल्य पर है, क्योंकि वह क़ीमत से ज़्यादा है।',
    'TDS rate':
        'TDS दर',
    'TDS to deduct':
        'काटने वाला TDS',
    'You pay the seller':
        'आप विक्रेता को देते हैं',
    'Deposit the TDS by':
        'TDS इस तारीख़ तक जमा करें',
    'Give the seller Form 132 by':
        'विक्रेता को Form 132 इस तारीख़ तक दें',
    'File Form 144 by':
        'Form 144 इस तारीख़ तक भरें',
    'Give the seller Form 131 by':
        'विक्रेता को Form 131 इस तारीख़ तक दें',
    'Enter the date you pay to see the deposit dates.':
        'जमा करने की तारीख़ें देखने के लिए भुगतान की तारीख़ डालें।',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'रिश्तेदार से ख़रीद: स्टांप शुल्क मूल्य का अंतर आपकी आय नहीं है (धारा 92(3))।',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'रजिस्ट्रार से स्टांप शुल्क मूल्य पूछें: अगर यह क़ीमत से सीमा से ज़्यादा ऊपर है, तो अंतर आपकी आय है।',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'एग्रीमेंट की तारीख़ वाला स्टांप शुल्क मूल्य लिया गया है: एग्रीमेंट पहले हुआ था और कुछ भुगतान बैंक से हुआ था।',
    'The stamp duty value is not above the price: no income to declare.':
        'स्टांप शुल्क मूल्य क़ीमत से ज़्यादा नहीं है: बताने लायक़ कोई आय नहीं।',
    'Stamp duty value above the price':
        'स्टांप शुल्क मूल्य क़ीमत से इतना ज़्यादा',
    'Limit for the gap':
        'अंतर की सीमा',
    'Income to declare':
        'बताने वाली आय',
    'Estimated extra tax, with cess':
        'अनुमानित अतिरिक्त कर, सेस के साथ',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'अतिरिक्त कर, आपकी डाली गई बाक़ी आय से, स्लैब दरों पर एक अनुमान है।',
    'Cash limit (section 185)':
        'नक़द की सीमा (धारा 185)',
    'The cash is more than the price: check the figures.':
        'नक़द क़ीमत से ज़्यादा है: आँकड़े जाँचें।',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'TDS हर भुगतान से कटता है। ऊपर की तारीख़ें आपकी डाली तारीख़ के भुगतान की हैं; किसी और महीने में दिए टोकन या किस्त की अपनी तारीख़ें होती हैं।',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'विक्रेता बिक्री से पहले कम कटौती का प्रमाणपत्र (Form 128) ले ले, तो यह TDS घट सकता है।',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'आँकड़े इस साइट के TDS, स्टांप शुल्क मूल्य और नक़द नियम कैलकुलेटर से निकाले गए हैं। यह जानकारी है, सलाह नहीं।',
    'Your checklist':
        'आपकी चेकलिस्ट',
    'Download calendar file (.ics)':
        'कैलेंडर फ़ाइल (.ics) डाउनलोड करें',
    'No TDS to deduct':
        'कोई TDS नहीं काटना',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'काटने वाला TDS: $1$2$3, $4 तक जमा करें'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'काटने वाला TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'आप विक्रेता को $1 देते हैं।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'आप विक्रेता को $1 देते हैं। एक और बात पर क़दम उठाना है: चेकलिस्ट देखें।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'आप विक्रेता को $1 देते हैं। दो और बातों पर क़दम उठाना है: चेकलिस्ट देखें।'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'यह चेकलिस्ट आयकर अधिनियम, 2025 के हिसाब से $1 से होने वाले भुगतानों के लिए है।'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'विक्रेता ने PAN नहीं दिया, इसलिए TDS $1 है (धारा 397(2))। भुगतान से पहले PAN माँगें।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'आप जो देते हैं उसमें से $1 TDS काटें, टोकन और एडवांस समेत।'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'कोई TDS नहीं: क़ीमत और स्टांप शुल्क मूल्य दोनों $1 से कम हैं।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS काटें (पूरी क़ीमत का $2): विक्रेता अनिवासी है, इसलिए $3 नहीं, पूंजीगत लाभ की दर लगती है।'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TDS ई-फ़ाइलिंग पोर्टल पर Form 141 (Schedule E) से $1 तक जमा करें।'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'TDS ई-फ़ाइलिंग पोर्टल पर Form 141 से $1 तक जमा करें। TAN की ज़रूरत नहीं।'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'विक्रेता को $1 तक Form 132 दें।'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN लें, TDS $1 तक जमा करें और Form 144 $2 तक भरें।'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'विक्रेता को $1 तक Form 131 दें।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'स्टांप शुल्क मूल्य क़ीमत से $1 ज़्यादा है, $2 की सीमा से ज़्यादा: $4 के अपने रिटर्न में $3 अन्य स्रोतों से आय के रूप में बताएँ (धारा 92(2)(m))।'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'बेचते समय आपकी लागत स्टांप शुल्क मूल्य होगी, $1।'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'रिटर्न की आख़िरी तारीख़ $1: अंतर को अन्य स्रोतों से आय के रूप में बताएँ।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'स्टांप शुल्क मूल्य क़ीमत से $1 ज़्यादा है, $2 की सीमा के अंदर: बताने लायक़ कोई आय नहीं।'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 नक़द, $2 से कम है (धारा 185)। बाक़ी अकाउंट पेयी चेक, ड्राफ़्ट या बैंक ट्रांसफ़र से दें।'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 नक़द की इजाज़त नहीं: विक्रेता किसी संपत्ति के लिए $2 या उससे ज़्यादा नक़द नहीं ले सकता, एडवांस भी (धारा 185)। अकाउंट पेयी चेक, ड्राफ़्ट या बैंक ट्रांसफ़र से दें।'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'अकाउंट पेयी चेक, ड्राफ़्ट या बैंक ट्रांसफ़र से दें: विक्रेता किसी संपत्ति के लिए $1 या उससे ज़्यादा नक़द नहीं ले सकता (धारा 185)।'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
