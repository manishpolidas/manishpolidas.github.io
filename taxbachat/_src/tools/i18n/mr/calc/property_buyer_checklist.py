"""mr page mr/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='मालमत्ता खरेदीदाराची कर तपासणी यादी',
    title='घर खरेदी करताना कराची तपासणी यादी: TDS, मुद्रांक शुल्क मूल्य आणि रोख' + " | " + C.SITE_NAME,
    desc='घर, फ्लॅट किंवा प्लॉट घेताय? कापायचा TDS आणि भरण्याची तारीख, मुद्रांक शुल्क मूल्याचा फरक, रोखीची मर्यादा आणि NRI विक्रेत्याचा नियम पाहा.',
    blurb='घर किंवा प्लॉट घेताय: कापायचा TDS आणि भरण्याची तारीख, मुद्रांक शुल्क मूल्याचा फरक, रोखीची मर्यादा आणि NRI विक्रेत्याचा नियम.',
    h1='मालमत्ता खरेदीदाराची कर तपासणी यादी',
    lede='घर, फ्लॅट किंवा प्लॉट घेताय? किंमत, मुद्रांक शुल्क मूल्य आणि पैसे देण्याची तारीख टाका. किती TDS कापायचा आणि तो कधीपर्यंत भरायचा, मुद्रांक शुल्क मूल्याचा फरक तुमचे उत्पन्न आहे का, रोख चालेल का, आणि विक्रेता अनिवासी असेल तर काय बदलते, हे दिसेल.',
    small='1 एप्रिल 2026 पासून दुसऱ्या व्यक्तीकडून जमीन किंवा इमारत (शेतजमीन नव्हे) घेणाऱ्या व्यक्तीसाठी. TDS, फरक आणि रोखीचा नियम या साइटच्या मालमत्ता TDS, NRI मालमत्ता TDS, मुद्रांक शुल्क मूल्य फरक आणि रोख नियम कॅल्क्युलेटरने काढले जातात.' + ' ' + SHORT,
    secs=[
        ('यादी कशी तयार होते', [
            'आधी विक्रेत्याचा PAN घ्या. PAN नसेल तर TDS किमान 20% (कलम 397(2)). निवासी विक्रेता: किंमत किंवा मुद्रांक शुल्क मूल्य यांपैकी जास्त असेल त्याचा 1%, जेव्हा यांपैकी एक ₹50 लाख किंवा जास्त असेल (कलम 393(1), तक्ता अनुक्रमांक 3(i), जुने 194-IA; Note 3, वित्त अधिनियम, 2026 नुसार बदललेली).',
            'कापल्याचा महिना संपल्यापासून तीस दिवसांत ई-फाइलिंग पोर्टलवर Form 141 ने TDS भरा (नियम 218(3)), आणि त्यानंतर पंधरा दिवसांत विक्रेत्याला Form 132 द्या. TAN लागत नाही. अनिवासी विक्रेता: संपूर्ण किमतीवर भांडवली नफ्याचा दर, अधिभार आणि उपकरासह, ₹50 लाखांची मर्यादा नाही (कलम 393(2), जुने 195).',
        ]),
        ('मुद्रांक शुल्क मूल्याचा फरक आणि रोख', [
            'मुद्रांक शुल्क मूल्य किमतीपेक्षा ₹50,000 आणि किमतीचे 10% यांपैकी जास्त रकमेपेक्षाही जास्त असेल, तर संपूर्ण फरक तुमचे इतर स्रोतांतून उत्पन्न आहे (कलम 92(2)(m), जुने 56(2)(x)). नातेवाइकाकडून खरेदीवर हा नियम लागू नाही.',
            'विक्रेता मालमत्तेसाठी ₹20,000 किंवा जास्त रोख घेऊ शकत नाही, आगाऊ रक्कमसुद्धा (कलम 185; कलम 189(c) मधील “specified sum”), नाहीतर त्याच्यावर तेवढाच दंड होऊ शकतो (कलम 450). अकाउंट पेयी चेक, ड्राफ्ट किंवा बँक ट्रान्सफरने पैसे द्या.',
        ]),
        ('उदाहरण', [
            'आशा एका निवासी व्यक्तीकडून ₹80,00,000 ला फ्लॅट घेते आणि 20 ऑगस्ट 2026 रोजी नोंदणी करते. मुद्रांक शुल्क मूल्य ₹92,00,000 आहे. TDS जास्त रकमेचा 1%: ₹92,000; विक्रेत्याला ₹79,08,000. Form 141 ने 30 सप्टेंबर 2026 पर्यंत भरणा, Form 132 15 ऑक्टोबर 2026 पर्यंत. फरक ₹12,00,000, ₹8,00,000 पेक्षा जास्त: हे 2026-27 मध्ये तिचे उत्पन्न आहे.',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'व्यवहार',
    'The seller is':
        'विक्रेता आहे',
    'Resident in India':
        'भारताचा निवासी',
    'Non-resident (NRI)':
        'अनिवासी (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'करासाठी, नागरिकत्वानुसार नाही. विक्रेता अनिवासी असेल तर TDS वेगळा',
    'Price you pay':
        'तुम्ही देत असलेली किंमत',
    'All of it: the token, the advances and the rest':
        'संपूर्ण: टोकन, आगाऊ रक्कम आणि उरलेली',
    'Stamp duty value':
        'मुद्रांक शुल्क मूल्य',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'निबंधक धरतात तो रेडी रेकनर दर किंवा मूल्य. किमतीइतकेच असेल तर रिकामे ठेवा',
    'Date you pay':
        'पैसे देण्याची तारीख',
    'The registration date, or the day you pay most of the price':
        'नोंदणीची तारीख, किंवा ज्या दिवशी किमतीचा बहुतांश भाग देता',
    'The seller has not given me a PAN':
        'विक्रेत्याने मला PAN दिलेला नाही',
    'Paid in cash':
        'रोख दिलेले',
    'Any part of the price, the token or an advance, in cash':
        'किंमत, टोकन किंवा आगाऊ रकमेचा कोणताही भाग, रोखीने',
    'Agreement signed before registration':
        'नोंदणीपूर्वी केलेला करार',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'किंमत ठरवणारा करार नोंदणीपेक्षा आधीच्या तारखेला झाला होता',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'किमतीचा काही भाग कराराच्या तारखेला किंवा आधी अकाउंट पेयी चेक, ड्राफ्ट किंवा बँक ट्रान्सफरने दिला होता',
    'Stamp duty value on the agreement date':
        'कराराच्या तारखेचे मुद्रांक शुल्क मूल्य',
    'Used instead of the value above when both boxes are ticked':
        'दोन्ही चौकटींवर खूण असेल तर वरच्या मूल्याऐवजी हे घेतले जाते',
    'You and the seller':
        'तुम्ही आणि विक्रेता',
    'I am buying from a relative':
        'मी नातेवाइकाकडून घेत आहे',
    'Your other taxable income this year':
        'या वर्षीचे तुमचे इतर करपात्र उत्पन्न',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'वजावटींनंतर. फक्त मुद्रांक शुल्क मूल्याच्या फरकावरील कराचा अंदाज बांधण्यासाठी',
    'A non-resident seller has owned it':
        'अनिवासी विक्रेत्याकडे ही मालमत्ता किती काळ आहे',
    'More than 24 months':
        '24 महिन्यांपेक्षा जास्त',
    '24 months or less':
        '24 महिने किंवा कमी',
    'Your purchase':
        'तुमची खरेदी',
    'Enter the price you pay to see your checklist.':
        'तुमची यादी पाहण्यासाठी तुम्ही देत असलेली किंमत टाका.',
    'TDS on each payment, with joint buyers or sellers':
        'प्रत्येक हप्त्यावर TDS, संयुक्त खरेदीदार किंवा विक्रेत्यांसह',
    'Check the date you pay.':
        'पैसे देण्याची तारीख तपासा.',
    'Seller':
        'विक्रेता',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'विक्रेत्याने PAN दिलेला नाही: नियम 217 मधील माहिती दिली नाही तर जास्त दर लागू शकतो. ती लेखी मागा.',
    'Check the seller’s PAN before the first payment.':
        'पहिल्या हप्त्यापूर्वी विक्रेत्याचा PAN तपासा.',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS मुद्रांक शुल्क मूल्यावर आहे, कारण ते किमतीपेक्षा जास्त आहे.',
    'TDS rate':
        'TDS दर',
    'TDS to deduct':
        'कापायचा TDS',
    'You pay the seller':
        'तुम्ही विक्रेत्याला देता',
    'Deposit the TDS by':
        'TDS भरण्याची शेवटची तारीख',
    'Give the seller Form 132 by':
        'विक्रेत्याला Form 132 देण्याची शेवटची तारीख',
    'File Form 144 by':
        'Form 144 भरण्याची शेवटची तारीख',
    'Give the seller Form 131 by':
        'विक्रेत्याला Form 131 देण्याची शेवटची तारीख',
    'Enter the date you pay to see the deposit dates.':
        'भरण्याच्या तारखा पाहण्यासाठी पैसे देण्याची तारीख टाका.',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'नातेवाइकाकडून खरेदी: मुद्रांक शुल्क मूल्याचा फरक तुमचे उत्पन्न नाही (कलम 92(3)).',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'निबंधकांकडून मुद्रांक शुल्क मूल्य विचारा: ते किमतीपेक्षा मर्यादेपेक्षा जास्त असेल तर फरक तुमचे उत्पन्न आहे.',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'कराराच्या तारखेचे मुद्रांक शुल्क मूल्य घेतले आहे: करार आधी झाला आणि काही रक्कम बँकेमार्फत दिली.',
    'The stamp duty value is not above the price: no income to declare.':
        'मुद्रांक शुल्क मूल्य किमतीपेक्षा जास्त नाही: दाखवायचे उत्पन्न नाही.',
    'Stamp duty value above the price':
        'किमतीपेक्षा जास्त मुद्रांक शुल्क मूल्य',
    'Limit for the gap':
        'फरकाची मर्यादा',
    'Income to declare':
        'दाखवायचे उत्पन्न',
    'Estimated extra tax, with cess':
        'अंदाजे जादा कर, उपकरासह',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'जादा कर हा तुम्ही टाकलेल्या इतर उत्पन्नावरून स्लॅब दराने काढलेला अंदाज आहे.',
    'Cash limit (section 185)':
        'रोखीची मर्यादा (कलम 185)',
    'The cash is more than the price: check the figures.':
        'रोख रक्कम किमतीपेक्षा जास्त आहे: आकडे तपासा.',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'TDS प्रत्येक हप्त्यातून कापला जातो. वरच्या तारखा तुम्ही टाकलेल्या तारखेच्या हप्त्यासाठी आहेत; दुसऱ्या महिन्यात दिलेल्या टोकन किंवा हप्त्याच्या तारखा वेगळ्या असतात.',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'विक्रेत्याने विक्रीपूर्वी कमी कपातीचे प्रमाणपत्र (Form 128) घेतले तर हा TDS कमी होऊ शकतो.',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'आकडे या साइटच्या TDS, मुद्रांक शुल्क मूल्य आणि रोख नियम कॅल्क्युलेटरने काढले आहेत. ही माहिती आहे, सल्ला नाही.',
    'Your checklist':
        'तुमची यादी',
    'Download calendar file (.ics)':
        'कॅलेंडर फाइल (.ics) डाउनलोड करा',
    'No TDS to deduct':
        'TDS कापायचा नाही',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'कापायचा TDS: $1$2$3, $4 पर्यंत भरा'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'कापायचा TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'तुम्ही विक्रेत्याला $1 देता.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'तुम्ही विक्रेत्याला $1 देता. आणखी एका मुद्द्यावर कृती हवी: यादी पाहा.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'तुम्ही विक्रेत्याला $1 देता. आणखी दोन मुद्द्यांवर कृती हवी: यादी पाहा.'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ही यादी आयकर अधिनियम, 2025 नुसार $1 पासूनच्या पैसे देण्यांसाठी आहे.'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'विक्रेत्याने PAN दिलेला नाही, म्हणून TDS $1 आहे (कलम 397(2)). पैसे देण्यापूर्वी PAN मागा.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'तुम्ही देता त्यातून $1 TDS कापा, टोकन आणि आगाऊ रकमेसह.'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'TDS नाही: किंमत आणि मुद्रांक शुल्क मूल्य दोन्ही $1 पेक्षा कमी आहेत.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS कापा (संपूर्ण किमतीचा $2): विक्रेता अनिवासी आहे, म्हणून $3 नव्हे, भांडवली नफ्याचा दर लागतो.'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ई-फाइलिंग पोर्टलवर Form 141 (Schedule E) ने $1 पर्यंत TDS भरा.'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ई-फाइलिंग पोर्टलवर Form 141 ने $1 पर्यंत TDS भरा. TAN लागत नाही.'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 पर्यंत विक्रेत्याला Form 132 द्या.'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN घ्या, $1 पर्यंत TDS भरा आणि $2 पर्यंत Form 144 दाखल करा.'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 पर्यंत विक्रेत्याला Form 131 द्या.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'मुद्रांक शुल्क मूल्य किमतीपेक्षा $1 जास्त आहे, $2 च्या मर्यादेपेक्षा जास्त: $4 च्या रिटर्नमध्ये $3 इतर स्रोतांतून उत्पन्न म्हणून दाखवा (कलम 92(2)(m)).'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'विकताना तुमचा खर्च मुद्रांक शुल्क मूल्य असेल, $1.'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'रिटर्नची शेवटची तारीख $1: फरक इतर स्रोतांतून उत्पन्न म्हणून दाखवा.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'मुद्रांक शुल्क मूल्य किमतीपेक्षा $1 जास्त आहे, $2 च्या मर्यादेत: दाखवायचे उत्पन्न नाही.'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 रोख, $2 पेक्षा कमी आहे (कलम 185). उरलेली रक्कम अकाउंट पेयी चेक, ड्राफ्ट किंवा बँक ट्रान्सफरने द्या.'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 रोख चालणार नाही: विक्रेता मालमत्तेसाठी $2 किंवा जास्त रोख घेऊ शकत नाही, आगाऊ रक्कमसुद्धा (कलम 185). अकाउंट पेयी चेक, ड्राफ्ट किंवा बँक ट्रान्सफरने द्या.'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'अकाउंट पेयी चेक, ड्राफ्ट किंवा बँक ट्रान्सफरने द्या: विक्रेता मालमत्तेसाठी $1 किंवा जास्त रोख घेऊ शकत नाही (कलम 185).'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
