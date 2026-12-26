"""mai page mai/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='संपत्ति किननिहारक कर चेकलिस्ट',
    title='घर किनैत काल करक चेकलिस्ट: TDS, स्टांप शुल्क मूल्य आ नगद' + " | " + C.SITE_NAME,
    desc='घर, फ्लैट वा प्लॉट किनि रहल छी? काटबाक TDS आ जमा करबाक तारीख, स्टांप शुल्क मूल्यक अंतर, नगदक सीमा आ NRI बेचनिहारक नियम देखू।',
    blurb='घर वा प्लॉट किनि रहल छी: काटबाक TDS आ जमा करबाक तारीख, स्टांप शुल्क मूल्यक अंतर, नगदक सीमा आ NRI बेचनिहारक नियम।',
    h1='संपत्ति किननिहारक कर चेकलिस्ट',
    lede='घर, फ्लैट वा प्लॉट किनि रहल छी? दाम, स्टांप शुल्क मूल्य आ भुगतानक तारीख भरू। कतेक TDS काटबाक अछि आ कहिया धरि जमा करबाक अछि, स्टांप शुल्क मूल्यक अंतर अहाँक आय अछि कि नहि, नगद चलत कि नहि, आ बेचनिहार अनिवासी होथि तँ की बदलैत अछि, से देखब।',
    small='ओहि व्यक्तिक लेल जे 1 अप्रैल 2026 सँ कोनो आन व्यक्ति सँ जमीन वा भवन (खेतीक जमीन नहि) किनैत छथि। TDS, अंतर आ नगदक नियम एहि साइटक संपत्ति TDS, NRI संपत्ति TDS, स्टांप शुल्क मूल्य अंतर आ नगद नियम कैलकुलेटर सँ निकालल जाइत अछि।' + ' ' + SHORT,
    secs=[
        ('चेकलिस्ट कोना बनैत अछि', [
            'पहिने बेचनिहारक PAN लिअ। PAN नहि होइ तँ TDS कम सँ कम 20% (धारा 397(2))। निवासी बेचनिहार: दाम वा स्टांप शुल्क मूल्य मे जे बेसी हो तकर 1%, जखन एहि मे सँ कोनो ₹50 लाख वा बेसी हो (धारा 393(1), तालिका क्रम 3(i), पुरान 194-IA; Note 3, वित्त अधिनियम, 2026 सँ बदलल)।',
            'कटौतीक मास खतम भेलाक तीस दिनक भीतर ई-फाइलिंग पोर्टल पर Form 141 सँ TDS जमा करू (नियम 218(3)), आ ओकर पन्द्रह दिनक भीतर बेचनिहार केँ Form 132 दिअ। TAN क जरूरत नहि। अनिवासी बेचनिहार: पूरा दाम पर पूंजीगत लाभक दर, सरचार्ज आ सेसक संग, ₹50 लाखक कोनो सीमा नहि (धारा 393(2), पुरान 195)।',
        ]),
        ('स्टांप शुल्क मूल्यक अंतर आ नगद', [
            'स्टांप शुल्क मूल्य दाम सँ, ₹50,000 आ दामक 10% मे जे बेसी हो ताहू सँ बेसी हो, तँ पूरा अंतर अहाँक आन स्रोत सँ आय अछि (धारा 92(2)(m), पुरान 56(2)(x))। संबंधी सँ किनला पर ई नियम नहि लागैत अछि।',
            'बेचनिहार कोनो संपत्तिक लेल ₹20,000 वा बेसी नगद नहि लऽ सकैत छथि, अग्रिमो नहि (धारा 185; धारा 189(c) मे “specified sum”), नहि तँ हुनका पर ओतबे जुर्माना लागि सकैत अछि (धारा 450)। अकाउंट पेयी चेक, ड्राफ्ट वा बैंक ट्रांसफर सँ दिअ।',
        ]),
        ('उदाहरण', [
            'आशा एक निवासी सँ ₹80,00,000 मे फ्लैट किनैत छथि आ 20 अगस्त 2026 केँ रजिस्ट्री करबैत छथि। स्टांप शुल्क मूल्य ₹92,00,000 अछि। TDS बेसी रकमक 1%: ₹92,000; बेचनिहार केँ ₹79,08,000। Form 141 सँ 30 सितंबर 2026 धरि जमा, Form 132 15 अक्टूबर 2026 धरि। अंतर ₹12,00,000, ₹8,00,000 सँ बेसी: ई 2026-27 मे हुनक आय अछि।',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'सौदा',
    'The seller is':
        'बेचनिहार छथि',
    'Resident in India':
        'भारतक निवासी',
    'Non-resident (NRI)':
        'अनिवासी (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'करक हिसाब सँ, नागरिकता नहि। बेचनिहार अनिवासी होथि तँ TDS अलग',
    'Price you pay':
        'अहाँ जे दाम दैत छी',
    'All of it: the token, the advances and the rest':
        'पूरा: टोकन, अग्रिम आ बाँकी',
    'Stamp duty value':
        'स्टांप शुल्क मूल्य',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'रजिस्ट्रार जे सर्किल रेट वा सरकारी मूल्य लैत छथि। दामक बराबर हो तँ खाली छोड़ू',
    'Date you pay':
        'भुगतानक तारीख',
    'The registration date, or the day you pay most of the price':
        'रजिस्ट्रीक तारीख, वा जाहि दिन दामक बेसी भाग दैत छी',
    'The seller has not given me a PAN':
        'बेचनिहार हमरा PAN नहि देलनि अछि',
    'Paid in cash':
        'नगद देल',
    'Any part of the price, the token or an advance, in cash':
        'दाम, टोकन वा अग्रिमक कोनो भाग, नगद मे',
    'Agreement signed before registration':
        'रजिस्ट्री सँ पहिने भेल इकरारनामा',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'दाम तय करयवला इकरारनामा रजिस्ट्री सँ पहिलुक तारीख केँ भेल छल',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'दामक किछु भाग इकरारक तारीख केँ वा पहिने अकाउंट पेयी चेक, ड्राफ्ट वा बैंक ट्रांसफर सँ देल गेल छल',
    'Stamp duty value on the agreement date':
        'इकरारक तारीख पर स्टांप शुल्क मूल्य',
    'Used instead of the value above when both boxes are ticked':
        'दुनू खाना पर टिक हो तँ ऊपरका मूल्यक बदला ई लेल जाइत अछि',
    'You and the seller':
        'अहाँ आ बेचनिहार',
    'I am buying from a relative':
        'हम कोनो संबंधी सँ किनि रहल छी',
    'Your other taxable income this year':
        'एहि साल अहाँक आन कर-योग्य आय',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'कटौतीक बाद। मात्र स्टांप शुल्क मूल्यक अंतर पर करक अंदाज लेल',
    'A non-resident seller has owned it':
        'अनिवासी बेचनिहार लग ई कतेक समय सँ अछि',
    'More than 24 months':
        '24 मास सँ बेसी',
    '24 months or less':
        '24 मास वा कम',
    'Your purchase':
        'अहाँक खरीद',
    'Enter the price you pay to see your checklist.':
        'अपन चेकलिस्ट देखबाक लेल अहाँ जे दाम दैत छी से भरू।',
    'TDS on each payment, with joint buyers or sellers':
        'प्रत्येक भुगतान पर TDS, साझा किननिहार वा बेचनिहारक संग',
    'Check the date you pay.':
        'भुगतानक तारीख जाँचू।',
    'Seller':
        'बेचनिहार',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'बेचनिहार PAN नहि देलनि: नियम 217 वला विवरण नहि देथि तँ बेसी दर लागि सकैत अछि। लिखित मे माँगू।',
    'Check the seller’s PAN before the first payment.':
        'पहिल भुगतान सँ पहिने बेचनिहारक PAN जाँचि लिअ।',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS स्टांप शुल्क मूल्य पर अछि, किएक तँ ओ दाम सँ बेसी अछि।',
    'TDS rate':
        'TDS दर',
    'TDS to deduct':
        'काटबाक TDS',
    'You pay the seller':
        'अहाँ बेचनिहार केँ दैत छी',
    'Deposit the TDS by':
        'TDS जमा करबाक अंतिम तारीख',
    'Give the seller Form 132 by':
        'बेचनिहार केँ Form 132 देबाक अंतिम तारीख',
    'File Form 144 by':
        'Form 144 भरबाक अंतिम तारीख',
    'Give the seller Form 131 by':
        'बेचनिहार केँ Form 131 देबाक अंतिम तारीख',
    'Enter the date you pay to see the deposit dates.':
        'जमा करबाक तारीख देखबाक लेल भुगतानक तारीख भरू।',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'संबंधी सँ खरीद: स्टांप शुल्क मूल्यक अंतर अहाँक आय नहि अछि (धारा 92(3))।',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'रजिस्ट्रार सँ स्टांप शुल्क मूल्य पूछू: जँ ई दाम सँ सीमा सँ बेसी ऊपर अछि, तँ अंतर अहाँक आय अछि।',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'इकरारक तारीख वला स्टांप शुल्क मूल्य लेल गेल अछि: इकरार पहिने भेल छल आ किछु भुगतान बैंक सँ भेल छल।',
    'The stamp duty value is not above the price: no income to declare.':
        'स्टांप शुल्क मूल्य दाम सँ बेसी नहि अछि: बतयबाक कोनो आय नहि।',
    'Stamp duty value above the price':
        'दाम सँ बेसी स्टांप शुल्क मूल्य',
    'Limit for the gap':
        'अंतरक सीमा',
    'Income to declare':
        'बतयबाक आय',
    'Estimated extra tax, with cess':
        'अनुमानित अतिरिक्त कर, सेसक संग',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'अतिरिक्त कर अहाँक भरल आन आय सँ स्लैब दर पर एकटा अनुमान अछि।',
    'Cash limit (section 185)':
        'नगदक सीमा (धारा 185)',
    'The cash is more than the price: check the figures.':
        'नगद दाम सँ बेसी अछि: आँकड़ा जाँचू।',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'TDS प्रत्येक भुगतान सँ कटैत अछि। ऊपरका तारीख अहाँक भरल तारीखक भुगतानक लेल अछि; आन मास मे देल टोकन वा किस्तक अपन तारीख होइत अछि।',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'बेचनिहार बिक्री सँ पहिने कम कटौतीक प्रमाणपत्र (Form 128) लऽ लेथि तँ ई TDS घटि सकैत अछि।',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'आँकड़ा एहि साइटक TDS, स्टांप शुल्क मूल्य आ नगद नियम कैलकुलेटर सँ निकालल गेल अछि। ई जानकारी अछि, सलाह नहि।',
    'Your checklist':
        'अहाँक चेकलिस्ट',
    'Download calendar file (.ics)':
        'कैलेंडर फाइल (.ics) डाउनलोड करू',
    'No TDS to deduct':
        'कोनो TDS नहि काटबाक अछि',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'काटबाक TDS: $1$2$3, $4 धरि जमा करू'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'काटबाक TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'अहाँ बेचनिहार केँ $1 दैत छी।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'अहाँ बेचनिहार केँ $1 दैत छी। एकटा आर बात पर डेग उठेबाक अछि: चेकलिस्ट देखू।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'अहाँ बेचनिहार केँ $1 दैत छी। दूटा आर बात पर डेग उठेबाक अछि: चेकलिस्ट देखू।'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ई चेकलिस्ट आयकर अधिनियम, 2025 क अनुसार $1 सँ होमयवला भुगतानक लेल अछि।'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'बेचनिहार PAN नहि देलनि, तेँ TDS $1 अछि (धारा 397(2))। भुगतान सँ पहिने PAN माँगू।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'अहाँ जे दैत छी ओहि मे सँ $1 TDS काटू, टोकन आ अग्रिम सहित।'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'कोनो TDS नहि: दाम आ स्टांप शुल्क मूल्य दुनू $1 सँ कम अछि।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS काटू (पूरा दामक $2): बेचनिहार अनिवासी छथि, तेँ $3 नहि, पूंजीगत लाभक दर लागैत अछि।'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ई-फाइलिंग पोर्टल पर Form 141 (Schedule E) सँ $1 धरि TDS जमा करू।'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ई-फाइलिंग पोर्टल पर Form 141 सँ $1 धरि TDS जमा करू। TAN क जरूरत नहि।'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 धरि बेचनिहार केँ Form 132 दिअ।'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN लिअ, $1 धरि TDS जमा करू आ $2 धरि Form 144 भरू।'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 धरि बेचनिहार केँ Form 131 दिअ।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'स्टांप शुल्क मूल्य दाम सँ $1 बेसी अछि, $2 क सीमा सँ बेसी: $4 क रिटर्न मे $3 आन स्रोत सँ आयक रूप मे बताउ (धारा 92(2)(m))।'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'बेचैत काल अहाँक लागत स्टांप शुल्क मूल्य होएत, $1।'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'रिटर्नक अंतिम तारीख $1: अंतर केँ आन स्रोत सँ आयक रूप मे बताउ।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'स्टांप शुल्क मूल्य दाम सँ $1 बेसी अछि, $2 क सीमाक भीतर: बतयबाक कोनो आय नहि।'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 नगद, $2 सँ कम अछि (धारा 185)। बाँकी अकाउंट पेयी चेक, ड्राफ्ट वा बैंक ट्रांसफर सँ दिअ।'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 नगदक अनुमति नहि: बेचनिहार कोनो संपत्तिक लेल $2 वा बेसी नगद नहि लऽ सकैत छथि, अग्रिमो नहि (धारा 185)। अकाउंट पेयी चेक, ड्राफ्ट वा बैंक ट्रांसफर सँ दिअ।'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'अकाउंट पेयी चेक, ड्राफ्ट वा बैंक ट्रांसफर सँ दिअ: बेचनिहार कोनो संपत्तिक लेल $1 वा बेसी नगद नहि लऽ सकैत छथि (धारा 185)।'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
