"""ne page ne/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='सम्पत्ति क्रेताको कर चेकलिस्ट',
    title='घर किन्दा करको चेकलिस्ट: TDS, स्टाम्प शुल्क मूल्य र नगद' + " | " + C.SITE_NAME,
    desc='घर, फ्ल्याट वा प्लट किन्दै हुनुहुन्छ? काट्नुपर्ने TDS र जम्मा गर्ने मिति, स्टाम्प शुल्क मूल्यको फरक, नगदको सीमा र NRI बिक्रेताको नियम हेर्नुहोस्।',
    blurb='घर वा प्लट किन्दै हुनुहुन्छ: काट्नुपर्ने TDS र जम्मा गर्ने मिति, स्टाम्प शुल्क मूल्यको फरक, नगदको सीमा र NRI बिक्रेताको नियम।',
    h1='सम्पत्ति क्रेताको कर चेकलिस्ट',
    lede='घर, फ्ल्याट वा प्लट किन्दै हुनुहुन्छ? मूल्य, स्टाम्प शुल्क मूल्य र भुक्तानी मिति हाल्नुहोस्। कति TDS काट्ने र कहिलेसम्म जम्मा गर्ने, स्टाम्प शुल्क मूल्यको फरक तपाईंको आय हो कि होइन, नगद चल्छ कि चल्दैन, र बिक्रेता अनिवासी भए के बदलिन्छ, देख्नुहुनेछ।',
    small='1 अप्रिल 2026 देखि अर्को व्यक्तिबाट जग्गा वा भवन (कृषि जग्गा होइन) किन्ने व्यक्तिका लागि। TDS, फरक र नगदको नियम यस साइटका सम्पत्ति TDS, NRI सम्पत्ति TDS, स्टाम्प शुल्क मूल्य फरक र नगद नियम क्याल्कुलेटरबाट निकालिन्छ।' + ' ' + SHORT,
    secs=[
        ('चेकलिस्ट कसरी बन्छ', [
            'पहिले बिक्रेताको PAN लिनुहोस्। PAN नभए TDS कम्तीमा 20% (धारा 397(2))। निवासी बिक्रेता: मूल्य वा स्टाम्प शुल्क मूल्यमध्ये जुन बढी छ त्यसको 1%, जब यीमध्ये कुनै ₹50 लाख वा बढी हुन्छ (धारा 393(1), तालिका क्रम 3(i), पुरानो 194-IA; Note 3, वित्त ऐन, 2026 अनुसार बदलिएको)।',
            'कट्टी गरेको महिना सकिएको तीस दिनभित्र ई-फाइलिङ पोर्टलमा Form 141 बाट TDS जम्मा गर्नुहोस् (नियम 218(3)), र त्यसपछि पन्ध्र दिनभित्र बिक्रेतालाई Form 132 दिनुहोस्। TAN चाहिँदैन। अनिवासी बिक्रेता: पूरै मूल्यमा पुँजीगत लाभको दर, सरचार्ज र सेससहित, ₹50 लाखको कुनै सीमा छैन (धारा 393(2), पुरानो 195)।',
        ]),
        ('स्टाम्प शुल्क मूल्यको फरक र नगद', [
            'स्टाम्प शुल्क मूल्य मूल्यभन्दा, ₹50,000 र मूल्यको 10% मध्ये जुन बढी छ त्योभन्दा पनि बढी भए, पूरै फरक तपाईंको अन्य स्रोतबाट आय हो (धारा 92(2)(m), पुरानो 56(2)(x))। नातेदारबाट किन्दा यो नियम लाग्दैन।',
            'बिक्रेताले सम्पत्तिका लागि ₹20,000 वा बढी नगद लिन सक्दैन, पेस्की पनि (धारा 185; धारा 189(c) मा “specified sum”), नत्र उसलाई त्यति नै जरिवाना लाग्न सक्छ (धारा 450)। एकाउन्ट पेयी चेक, ड्राफ्ट वा बैंक ट्रान्सफरबाट तिर्नुहोस्।',
        ]),
        ('उदाहरण', [
            'आशाले एक निवासीबाट ₹80,00,000 मा फ्ल्याट किन्छिन् र 20 अगस्ट 2026 मा रजिस्ट्री गराउँछिन्। स्टाम्प शुल्क मूल्य ₹92,00,000 छ। TDS बढी रकमको 1%: ₹92,000; बिक्रेतालाई ₹79,08,000। Form 141 बाट 30 सेप्टेम्बर 2026 सम्म जम्मा, Form 132 15 अक्टोबर 2026 सम्म। फरक ₹12,00,000, ₹8,00,000 भन्दा बढी: यो 2026-27 मा उनको आय हो।',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'सौदा',
    'The seller is':
        'बिक्रेता',
    'Resident in India':
        'भारतको निवासी',
    'Non-resident (NRI)':
        'अनिवासी (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'करको हिसाबले, नागरिकता होइन। बिक्रेता अनिवासी भए TDS फरक हुन्छ',
    'Price you pay':
        'तपाईंले तिर्ने मूल्य',
    'All of it: the token, the advances and the rest':
        'पूरै: टोकन, पेस्की र बाँकी',
    'Stamp duty value':
        'स्टाम्प शुल्क मूल्य',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'रजिस्ट्रारले लिने सरकारी मूल्य। मूल्य बराबर भए खाली छोड्नुहोस्',
    'Date you pay':
        'भुक्तानी मिति',
    'The registration date, or the day you pay most of the price':
        'रजिस्ट्री मिति, वा जुन दिन मूल्यको धेरै भाग तिर्नुहुन्छ',
    'The seller has not given me a PAN':
        'बिक्रेताले मलाई PAN दिएको छैन',
    'Paid in cash':
        'नगदमा दिएको',
    'Any part of the price, the token or an advance, in cash':
        'मूल्य, टोकन वा पेस्कीको कुनै पनि भाग, नगदमा',
    'Agreement signed before registration':
        'रजिस्ट्रीअघि भएको सम्झौता',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'मूल्य तय गर्ने सम्झौता रजिस्ट्रीभन्दा अघिल्लो मितिमा भएको थियो',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'मूल्यको केही भाग सम्झौता मितिमा वा अघि एकाउन्ट पेयी चेक, ड्राफ्ट वा बैंक ट्रान्सफरबाट तिरिएको थियो',
    'Stamp duty value on the agreement date':
        'सम्झौता मितिको स्टाम्प शुल्क मूल्य',
    'Used instead of the value above when both boxes are ticked':
        'दुवै बाकसमा टिक भए माथिको मूल्यको सट्टा यो लिइन्छ',
    'You and the seller':
        'तपाईं र बिक्रेता',
    'I am buying from a relative':
        'म नातेदारबाट किन्दै छु',
    'Your other taxable income this year':
        'यो वर्ष तपाईंको अन्य करयोग्य आय',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'कट्टीपछि। स्टाम्प शुल्क मूल्यको फरकमा करको अनुमानका लागि मात्र',
    'A non-resident seller has owned it':
        'अनिवासी बिक्रेतासँग यो कति समयदेखि छ',
    'More than 24 months':
        '24 महिनाभन्दा बढी',
    '24 months or less':
        '24 महिना वा कम',
    'Your purchase':
        'तपाईंको खरिद',
    'Enter the price you pay to see your checklist.':
        'आफ्नो चेकलिस्ट हेर्न तपाईंले तिर्ने मूल्य हाल्नुहोस्।',
    'TDS on each payment, with joint buyers or sellers':
        'हरेक भुक्तानीमा TDS, संयुक्त क्रेता वा बिक्रेतासहित',
    'Check the date you pay.':
        'भुक्तानी मिति जाँच्नुहोस्।',
    'Seller':
        'बिक्रेता',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'बिक्रेताले PAN दिएको छैन: नियम 217 को विवरण नदिए बढी दर लाग्न सक्छ। लिखित रूपमा माग्नुहोस्।',
    'Check the seller’s PAN before the first payment.':
        'पहिलो भुक्तानीअघि बिक्रेताको PAN जाँच्नुहोस्।',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS स्टाम्प शुल्क मूल्यमा छ, किनकि त्यो मूल्यभन्दा बढी छ।',
    'TDS rate':
        'TDS दर',
    'TDS to deduct':
        'काट्नुपर्ने TDS',
    'You pay the seller':
        'तपाईंले बिक्रेतालाई दिने',
    'Deposit the TDS by':
        'TDS जम्मा गर्ने अन्तिम मिति',
    'Give the seller Form 132 by':
        'बिक्रेतालाई Form 132 दिने अन्तिम मिति',
    'File Form 144 by':
        'Form 144 भर्ने अन्तिम मिति',
    'Give the seller Form 131 by':
        'बिक्रेतालाई Form 131 दिने अन्तिम मिति',
    'Enter the date you pay to see the deposit dates.':
        'जम्मा गर्ने मिति हेर्न भुक्तानी मिति हाल्नुहोस्।',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'नातेदारबाट खरिद: स्टाम्प शुल्क मूल्यको फरक तपाईंको आय होइन (धारा 92(3))।',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'रजिस्ट्रारसँग स्टाम्प शुल्क मूल्य सोध्नुहोस्: यो मूल्यभन्दा सीमाभन्दा बढी माथि भए फरक तपाईंको आय हो।',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'सम्झौता मितिको स्टाम्प शुल्क मूल्य लिइएको छ: सम्झौता पहिले भएको थियो र केही भुक्तानी बैंकबाट भएको थियो।',
    'The stamp duty value is not above the price: no income to declare.':
        'स्टाम्प शुल्क मूल्य मूल्यभन्दा बढी छैन: देखाउनुपर्ने आय छैन।',
    'Stamp duty value above the price':
        'मूल्यभन्दा बढी स्टाम्प शुल्क मूल्य',
    'Limit for the gap':
        'फरकको सीमा',
    'Income to declare':
        'देखाउनुपर्ने आय',
    'Estimated extra tax, with cess':
        'अनुमानित थप कर, सेससहित',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'थप कर तपाईंले हालेको अन्य आयबाट स्ल्याब दरमा गरिएको अनुमान हो।',
    'Cash limit (section 185)':
        'नगदको सीमा (धारा 185)',
    'The cash is more than the price: check the figures.':
        'नगद मूल्यभन्दा बढी छ: अङ्कहरू जाँच्नुहोस्।',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'TDS हरेक भुक्तानीबाट काटिन्छ। माथिका मितिहरू तपाईंले हालेको मितिको भुक्तानीका हुन्; अर्को महिनामा दिइएको टोकन वा किस्ताका आफ्नै मिति हुन्छन्।',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'बिक्रेताले बिक्रीअघि कम कट्टीको प्रमाणपत्र (Form 128) लिए यो TDS घट्न सक्छ।',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'अङ्कहरू यस साइटका TDS, स्टाम्प शुल्क मूल्य र नगद नियम क्याल्कुलेटरबाट निकालिएका हुन्। यो जानकारी हो, सल्लाह होइन।',
    'Your checklist':
        'तपाईंको चेकलिस्ट',
    'Download calendar file (.ics)':
        'क्यालेन्डर फाइल (.ics) डाउनलोड गर्नुहोस्',
    'No TDS to deduct':
        'कुनै TDS काट्नु पर्दैन',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'काट्नुपर्ने TDS: $1$2$3, $4 सम्म जम्मा गर्नुहोस्'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'काट्नुपर्ने TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'तपाईं बिक्रेतालाई $1 दिनुहुन्छ।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'तपाईं बिक्रेतालाई $1 दिनुहुन्छ। अर्को एउटा कुरामा कदम चाहिन्छ: चेकलिस्ट हेर्नुहोस्।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'तपाईं बिक्रेतालाई $1 दिनुहुन्छ। अरू दुई कुरामा कदम चाहिन्छ: चेकलिस्ट हेर्नुहोस्।'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'यो चेकलिस्ट आयकर ऐन, 2025 अनुसार $1 देखिका भुक्तानीका लागि हो।'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'बिक्रेताले PAN दिएको छैन, त्यसैले TDS $1 छ (धारा 397(2))। तिर्नुअघि PAN माग्नुहोस्।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'तपाईंले तिर्ने रकमबाट $1 TDS काट्नुहोस्, टोकन र पेस्कीसहित।'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'TDS छैन: मूल्य र स्टाम्प शुल्क मूल्य दुवै $1 भन्दा कम छन्।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS काट्नुहोस् (पूरै मूल्यको $2): बिक्रेता अनिवासी हुन्, त्यसैले $3 होइन, पुँजीगत लाभको दर लाग्छ।'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ई-फाइलिङ पोर्टलमा Form 141 (Schedule E) बाट $1 सम्म TDS जम्मा गर्नुहोस्।'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ई-फाइलिङ पोर्टलमा Form 141 बाट $1 सम्म TDS जम्मा गर्नुहोस्। TAN चाहिँदैन।'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 सम्म बिक्रेतालाई Form 132 दिनुहोस्।'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN लिनुहोस्, $1 सम्म TDS जम्मा गर्नुहोस् र $2 सम्म Form 144 भर्नुहोस्।'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 सम्म बिक्रेतालाई Form 131 दिनुहोस्।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'स्टाम्प शुल्क मूल्य मूल्यभन्दा $1 बढी छ, $2 को सीमाभन्दा बढी: $4 को रिटर्नमा $3 अन्य स्रोतबाट आयको रूपमा देखाउनुहोस् (धारा 92(2)(m))।'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'बेच्दा तपाईंको लागत स्टाम्प शुल्क मूल्य हुनेछ, $1।'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'रिटर्नको अन्तिम मिति $1: फरकलाई अन्य स्रोतबाट आयको रूपमा देखाउनुहोस्।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'स्टाम्प शुल्क मूल्य मूल्यभन्दा $1 बढी छ, $2 को सीमाभित्र: देखाउनुपर्ने आय छैन।'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 नगद, $2 भन्दा कम छ (धारा 185)। बाँकी एकाउन्ट पेयी चेक, ड्राफ्ट वा बैंक ट्रान्सफरबाट तिर्नुहोस्।'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 नगदको अनुमति छैन: बिक्रेताले सम्पत्तिका लागि $2 वा बढी नगद लिन सक्दैन, पेस्की पनि (धारा 185)। एकाउन्ट पेयी चेक, ड्राफ्ट वा बैंक ट्रान्सफरबाट तिर्नुहोस्।'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'एकाउन्ट पेयी चेक, ड्राफ्ट वा बैंक ट्रान्सफरबाट तिर्नुहोस्: बिक्रेताले सम्पत्तिका लागि $1 वा बढी नगद लिन सक्दैन (धारा 185)।'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
