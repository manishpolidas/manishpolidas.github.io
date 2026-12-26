"""doi page doi/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='संपत्ति खरीदने आले दी कर चेकलिस्ट',
    title='घर खरीदने बेल्लै कर दी चेकलिस्ट: TDS, स्टांप शुल्क मूल्य ते नकदी' + " | " + C.SITE_NAME,
    desc='घर, फ्लैट जां प्लाट खरीदा दे ओ? कट्टने आला TDS ते जमा करने दी तरीक, स्टांप शुल्क मूल्य दा फर्क, नकदी दी हद ते NRI बेचने आले दा नियम दिक्खो।',
    blurb='घर जां प्लाट खरीदा दे ओ: कट्टने आला TDS ते जमा करने दी तरीक, स्टांप शुल्क मूल्य दा फर्क, नकदी दी हद ते NRI बेचने आले दा नियम।',
    h1='संपत्ति खरीदने आले दी कर चेकलिस्ट',
    lede='घर, फ्लैट जां प्लाट खरीदा दे ओ? कीमत, स्टांप शुल्क मूल्य ते भुगतान दी तरीक पाओ। किन्ना TDS कट्टना ऐ ते कदूं तगर जमा करना ऐ, स्टांप शुल्क मूल्य दा फर्क तुंदी आमदन ऐ जां नेईं, नकदी चली सकदी ऐ जां नेईं, ते बेचने आला अनिवासी होऐ तां केह् बदलदा ऐ, एह् दिक्खगे।',
    small='उस माह्नू आस्तै जेह्ड़ा 1 अप्रैल 2026 थमां कुसै होर माह्नू थमां जमीन जां इमारत (खेतीबाड़ी आली जमीन नेईं) खरीददा ऐ। TDS, फर्क ते नकदी दा नियम इस साइट दे संपत्ति TDS, NRI संपत्ति TDS, स्टांप शुल्क मूल्य फर्क ते नकदी नियम कैलकुलेटरें कन्नै कड्ढे जंदे न।' + ' ' + SHORT,
    secs=[
        ('चेकलिस्ट किस चाल्ली बनदी ऐ', [
            'पैह्लें बेचने आले दा PAN लैओ। PAN नेईं होऐ तां TDS घट्ट शा घट्ट 20% (धारा 397(2))। निवासी बेचने आला: कीमत जां स्टांप शुल्क मूल्य च जेह्ड़ा बद्ध होऐ उसदा 1%, जिसलै इंदे चा कोई ₹50 लक्ख जां बद्ध होऐ (धारा 393(1), तालिका क्रम 3(i), पराना 194-IA; Note 3, वित्त अधिनियम, 2026 मताबक बदलेआ)।',
            'कटौती आला म्हीना मुक्कने थमां त्रीह् दिनें च ई-फाइलिंग पोर्टल पर Form 141 कन्नै TDS जमा करो (नियम 218(3)), ते उसदे पंद्रां दिनें च बेचने आले गी Form 132 देओ। TAN दी लोड़ नेईं। अनिवासी बेचने आला: पूरी कीमत पर पूंजीगत लाह् दी दर, सरचार्ज ते सेस समेत, ₹50 लक्ख दी कोई हद नेईं (धारा 393(2), पराना 195)।',
        ]),
        ('स्टांप शुल्क मूल्य दा फर्क ते नकदी', [
            'स्टांप शुल्क मूल्य कीमत शा, ₹50,000 ते कीमत दे 10% च जेह्ड़ा बद्ध होऐ उस शा बी बद्ध होऐ, तां सारा फर्क तुंदी होर स्रोतें थमां आमदन ऐ (धारा 92(2)(m), पराना 56(2)(x))। रिश्तेदार थमां खरीद पर एह् नियम लागू नेईं।',
            'बेचने आला कुसै संपत्ति आस्तै ₹20,000 जां बद्ध नकद नेईं लेई सकदा, पेशगी बी (धारा 185; धारा 189(c) च “specified sum”), नेईं तां उसी उन्ना गै जुर्माना लग्गी सकदा ऐ (धारा 450)। अकाउंट पेयी चैक, ड्राफ्ट जां बैंक ट्रांसफर कन्नै देओ।',
        ]),
        ('मिसाल', [
            'आशा इक निवासी थमां ₹80,00,000 च फ्लैट खरीददी ऐ ते 20 अगस्त 2026 गी रजिस्ट्री करांदी ऐ। स्टांप शुल्क मूल्य ₹92,00,000 ऐ। TDS बद्ध रकम दा 1%: ₹92,000; बेचने आले गी ₹79,08,000। Form 141 कन्नै 30 सितंबर 2026 तगर जमा, Form 132 15 अक्तूबर 2026 तगर। फर्क ₹12,00,000, ₹8,00,000 शा बद्ध: एह् 2026-27 च उसदी आमदन ऐ।',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'सौदा',
    'The seller is':
        'बेचने आला ऐ',
    'Resident in India':
        'भारत दा निवासी',
    'Non-resident (NRI)':
        'अनिवासी (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'कर दे हिसाबै कन्नै, नागरिकता नेईं। बेचने आला अनिवासी होऐ तां TDS बक्खरा',
    'Price you pay':
        'तुस जेह्ड़ी कीमत दिंदे ओ',
    'All of it: the token, the advances and the rest':
        'पूरी: टोकन, पेशगी ते बाकी',
    'Stamp duty value':
        'स्टांप शुल्क मूल्य',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'रजिस्ट्रार जेह्ड़ा सरकारी रेट लैंदा ऐ। कीमत दे बराबर होऐ तां खाल्ली छोड़ो',
    'Date you pay':
        'भुगतान दी तरीक',
    'The registration date, or the day you pay most of the price':
        'रजिस्ट्री दी तरीक, जां जिस दिन कीमत दा मता हिस्सा दिंदे ओ',
    'The seller has not given me a PAN':
        'बेचने आले मिगी PAN नेईं दित्ता',
    'Paid in cash':
        'नकद दित्ता',
    'Any part of the price, the token or an advance, in cash':
        'कीमत, टोकन जां पेशगी दा कोई बी हिस्सा, नकद',
    'Agreement signed before registration':
        'रजिस्ट्री शा पैह्लें होए दा इकरारनामा',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'कीमत तैऽ करने आला इकरारनामा रजिस्ट्री शा पैह्ले दी तरीक गी होआ हा',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'कीमत दा किश हिस्सा इकरार दी तरीक गी जां पैह्लें अकाउंट पेयी चैक, ड्राफ्ट जां बैंक ट्रांसफर कन्नै दित्ता गेआ हा',
    'Stamp duty value on the agreement date':
        'इकरार दी तरीक पर स्टांप शुल्क मूल्य',
    'Used instead of the value above when both boxes are ticked':
        'दोनें खान्नें पर टिक होऐ तां उप्परले मूल्य दी थाह्र एह् लैता जंदा ऐ',
    'You and the seller':
        'तुस ते बेचने आला',
    'I am buying from a relative':
        'मैं कुसै रिश्तेदार थमां खरीदा दा/दी आं',
    'Your other taxable income this year':
        'इस ब’रे तुंदी होर करजोग आमदन',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'कटौतियें दे बाद। सिर्फ स्टांप शुल्क मूल्य दे फर्क पर कर दे अंदाजे आस्तै',
    'A non-resident seller has owned it':
        'अनिवासी बेचने आले कोल एह् किन्ने चिरै थमां ऐ',
    'More than 24 months':
        '24 म्हीनें शा मते',
    '24 months or less':
        '24 म्हीने जां घट्ट',
    'Your purchase':
        'तुंदी खरीद',
    'Enter the price you pay to see your checklist.':
        'अपनी चेकलिस्ट दिक्खने आस्तै तुस जेह्ड़ी कीमत दिंदे ओ, ओह् पाओ।',
    'TDS on each payment, with joint buyers or sellers':
        'हर भुगतान पर TDS, सांझे खरीदने आलें जां बेचने आलें समेत',
    'Check the date you pay.':
        'भुगतान दी तरीक जांचो।',
    'Seller':
        'बेचने आला',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'बेचने आले PAN नेईं दित्ता: नियम 217 आली जानकारी नेईं देऐ तां बद्ध दर लग्गी सकदी ऐ। लिखत च मंगो।',
    'Check the seller’s PAN before the first payment.':
        'पैह्ले भुगतान शा पैह्लें बेचने आले दा PAN जांची लैओ।',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS स्टांप शुल्क मूल्य पर ऐ, कीजे ओह् कीमत शा बद्ध ऐ।',
    'TDS rate':
        'TDS दर',
    'TDS to deduct':
        'कट्टने आला TDS',
    'You pay the seller':
        'तुस बेचने आले गी दिंदे ओ',
    'Deposit the TDS by':
        'TDS जमा करने दी आखरी तरीक',
    'Give the seller Form 132 by':
        'बेचने आले गी Form 132 देने दी आखरी तरीक',
    'File Form 144 by':
        'Form 144 भरने दी आखरी तरीक',
    'Give the seller Form 131 by':
        'बेचने आले गी Form 131 देने दी आखरी तरीक',
    'Enter the date you pay to see the deposit dates.':
        'जमा करने दियां तरीकां दिक्खने आस्तै भुगतान दी तरीक पाओ।',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'रिश्तेदार थमां खरीद: स्टांप शुल्क मूल्य दा फर्क तुंदी आमदन नेईं (धारा 92(3))।',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'रजिस्ट्रार थमां स्टांप शुल्क मूल्य पुच्छो: जेकर एह् कीमत शा हद शा बद्ध उप्पर ऐ, तां फर्क तुंदी आमदन ऐ।',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'इकरार दी तरीक आला स्टांप शुल्क मूल्य लैता गेआ ऐ: इकरार पैह्लें होआ हा ते किश भुगतान बैंक राहें होआ हा।',
    'The stamp duty value is not above the price: no income to declare.':
        'स्टांप शुल्क मूल्य कीमत शा बद्ध नेईं: दस्सने आली कोई आमदन नेईं।',
    'Stamp duty value above the price':
        'कीमत शा बद्ध स्टांप शुल्क मूल्य',
    'Limit for the gap':
        'फर्क दी हद',
    'Income to declare':
        'दस्सने आली आमदन',
    'Estimated extra tax, with cess':
        'अंदाजन बाद्दू कर, सेस समेत',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'बाद्दू कर तुंदी पाई दी होर आमदन थमां स्लैब दरें पर इक अंदाजा ऐ।',
    'Cash limit (section 185)':
        'नकदी दी हद (धारा 185)',
    'The cash is more than the price: check the figures.':
        'नकदी कीमत शा बद्ध ऐ: अंकड़े जांचो।',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'TDS हर भुगतान चा कटोंदा ऐ। उप्परलियां तरीकां तुंदी पाई दी तरीक दे भुगतान आस्तै न; कुसै होर म्हीने च दित्ते टोकन जां किस्त दियां अपनियां तरीकां होंदियां न।',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'बेचने आला बिक्री शा पैह्लें घट्ट कटौती दा सर्टिफिकेट (Form 128) लेई लै तां एह् TDS घट्ट होई सकदा ऐ।',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'अंकड़े इस साइट दे TDS, स्टांप शुल्क मूल्य ते नकदी नियम कैलकुलेटरें कन्नै कड्ढे गेदे न। एह् जानकारी ऐ, सलाह नेईं।',
    'Your checklist':
        'तुंदी चेकलिस्ट',
    'Download calendar file (.ics)':
        'कैलेंडर फाइल (.ics) डाउनलोड करो',
    'No TDS to deduct':
        'कोई TDS नेईं कट्टना',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'कट्टने आला TDS: $1$2$3, $4 तगर जमा करो'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'कट्टने आला TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'तुस बेचने आले गी $1 दिंदे ओ।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'तुस बेचने आले गी $1 दिंदे ओ। इक होर गल्ल पर कदम चुक्कना ऐ: चेकलिस्ट दिक्खो।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'तुस बेचने आले गी $1 दिंदे ओ। दो होर गल्लें पर कदम चुक्कना ऐ: चेकलिस्ट दिक्खो।'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'एह् चेकलिस्ट आमदन कर अधिनियम, 2025 मताबक $1 थमां होने आले भुगतानें आस्तै ऐ।'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'बेचने आले PAN नेईं दित्ता, इस आस्तै TDS $1 ऐ (धारा 397(2))। भुगतान शा पैह्लें PAN मंगो।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'जेह्ड़ा तुस दिंदे ओ उस चा $1 TDS कट्टो, टोकन ते पेशगी समेत।'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'कोई TDS नेईं: कीमत ते स्टांप शुल्क मूल्य दोऐ $1 शा घट्ट न।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS कट्टो (पूरी कीमत दा $2): बेचने आला अनिवासी ऐ, इस आस्तै $3 नेईं, पूंजीगत लाह् दी दर लगदी ऐ।'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ई-फाइलिंग पोर्टल पर Form 141 (Schedule E) कन्नै $1 तगर TDS जमा करो।'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ई-फाइलिंग पोर्टल पर Form 141 कन्नै $1 तगर TDS जमा करो। TAN दी लोड़ नेईं।'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 तगर बेचने आले गी Form 132 देओ।'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN लैओ, $1 तगर TDS जमा करो ते $2 तगर Form 144 भरो।'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 तगर बेचने आले गी Form 131 देओ।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'स्टांप शुल्क मूल्य कीमत शा $1 बद्ध ऐ, $2 दी हद शा बद्ध: $4 दी रिटर्न च $3 होर स्रोतें थमां आमदन दे तौर पर दस्सो (धारा 92(2)(m))।'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'बेचने बेल्लै तुंदी लागत स्टांप शुल्क मूल्य होग, $1।'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'रिटर्न दी आखरी तरीक $1: फर्क गी होर स्रोतें थमां आमदन दे तौर पर दस्सो।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'स्टांप शुल्क मूल्य कीमत शा $1 बद्ध ऐ, $2 दी हद दे अंदर: दस्सने आली कोई आमदन नेईं।'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 नकद, $2 शा घट्ट ऐ (धारा 185)। बाकी अकाउंट पेयी चैक, ड्राफ्ट जां बैंक ट्रांसफर कन्नै देओ।'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 नकद दी इजाजत नेईं: बेचने आला कुसै संपत्ति आस्तै $2 जां बद्ध नकद नेईं लेई सकदा, पेशगी बी (धारा 185)। अकाउंट पेयी चैक, ड्राफ्ट जां बैंक ट्रांसफर कन्नै देओ।'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'अकाउंट पेयी चैक, ड्राफ्ट जां बैंक ट्रांसफर कन्नै देओ: बेचने आला कुसै संपत्ति आस्तै $1 जां बद्ध नकद नेईं लेई सकदा (धारा 185)।'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
