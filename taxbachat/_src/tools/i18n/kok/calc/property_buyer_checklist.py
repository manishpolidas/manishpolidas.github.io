"""kok page kok/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='मालमत्ता विकतें घेवपाची कर तपासणी वळेरी',
    title='घर विकतें घेतना कराची तपासणी वळेरी: TDS, मुद्रांक शुल्क मोल आनी रोख' + " | " + C.SITE_NAME,
    desc='घर, फ्लॅट वा प्लॉट विकतें घेता? कापपाचो TDS आनी भरपाची तारीख, मुद्रांक शुल्क मोलाचो फरक, रोखीची मर्यादा आनी NRI विकप्याचो नेम पळयात.',
    blurb='घर वा प्लॉट विकतें घेता: कापपाचो TDS आनी भरपाची तारीख, मुद्रांक शुल्क मोलाचो फरक, रोखीची मर्यादा आनी NRI विकप्याचो नेम.',
    h1='मालमत्ता विकतें घेवपाची कर तपासणी वळेरी',
    lede='घर, फ्लॅट वा प्लॉट विकतें घेता? मोल, मुद्रांक शुल्क मोल आनी पयशे दिवपाची तारीख घालात. कितलो TDS कापपाचो आनी केन्ना मेरेन भरपाचो, मुद्रांक शुल्क मोलाचो फरक तुमचें उत्पन्न आसा काय ना, रोख चलता काय ना, आनी विकपी अनिवासी जाल्यार कितें बदलता, तें दिसतलें.',
    small='1 एप्रील 2026 सावन दुसऱ्या व्यक्ती कडल्यान जमीन वा इमारत (शेतजमीन न्हय) विकतें घेवपी व्यक्ती खातीर. TDS, फरक आनी रोखीचो नेम ह्या सायटीच्या मालमत्ता TDS, NRI मालमत्ता TDS, मुद्रांक शुल्क मोल फरक आनी रोख नेम कॅल्क्युलेटरांनी काडटात.' + ' ' + SHORT,
    secs=[
        ('वळेरी कशी तयार जाता', [
            'पयलीं विकप्याचो PAN घेयात. PAN ना जाल्यार TDS उणाक उणो 20% (कलम 397(2)). निवासी विकपी: मोल वा मुद्रांक शुल्क मोल हातूंतलें जें चड आसा ताचो 1%, जेन्ना हातूंतलें एक ₹50 लाख वा चड आसता (कलम 393(1), कोष्टक क्रमांक 3(i), पोरनें 194-IA; Note 3, वित्त अधिनियम, 2026 प्रमाण बदल्लें).',
            'कापिल्लो म्हयनो सोंपल्या उपरांत तीस दिसांत ई-फायलिंग पोर्टलार Form 141 वरवीं TDS भरात (नेम 218(3)), आनी उपरांत पंदरा दिसांत विकप्याक Form 132 दियात. TAN जाय ना. अनिवासी विकपी: पुराय मोलाचेर भांडवली फायद्याचो दर, अधिभार आनी उपकरा सयत, ₹50 लाखांची मर्यादा ना (कलम 393(2), पोरनें 195).',
        ]),
        ('मुद्रांक शुल्क मोलाचो फरक आनी रोख', [
            'मुद्रांक शुल्क मोल मोला परस, ₹50,000 आनी मोलाचे 10% हातूंतल्या चड रकमे परसूय चड आसल्यार, पुराय फरक तुमचें हेर स्रोतांतल्यान उत्पन्न (कलम 92(2)(m), पोरनें 56(2)(x)). नातेवाइका कडल्यान विकतें घेतल्यार हो नेम लागू ना.',
            'विकपी मालमत्ते खातीर ₹20,000 वा चड रोख घेवंक शकना, आगाऊय (कलम 185; कलम 189(c) तलें “specified sum”), ना जाल्यार ताचेर तितलोच दंड बसूं येता (कलम 450). अकावंट पेयी चेक, ड्राफ्ट वा बँक ट्रान्सफरान दियात.',
        ]),
        ('उदाहरण', [
            'आशा एका निवासी कडल्यान ₹80,00,000 क फ्लॅट विकतें घेता आनी 20 ऑगस्ट 2026 दिसा नोंदणी करता. मुद्रांक शुल्क मोल ₹92,00,000. TDS चड रकमेचो 1%: ₹92,000; विकप्याक ₹79,08,000. Form 141 वरवीं 30 सप्टेंबर 2026 मेरेन भरणा, Form 132 15 ऑक्टोबर 2026 मेरेन. फरक ₹12,00,000, ₹8,00,000 परस चड: हें 2026-27 त तिचें उत्पन्न.',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'वेव्हार',
    'The seller is':
        'विकपी आसा',
    'Resident in India':
        'भारताचो निवासी',
    'Non-resident (NRI)':
        'अनिवासी (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'करा खातीर, नागरिकत्व न्हय. विकपी अनिवासी जाल्यार TDS वेगळो',
    'Price you pay':
        'तुमी दिवपाचें मोल',
    'All of it: the token, the advances and the rest':
        'पुराय: टोकन, आगाऊ आनी उरिल्लें',
    'Stamp duty value':
        'मुद्रांक शुल्क मोल',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'निबंधक धरता तें सरकारी मोल. मोला इतलेंच आसल्यार रितें दवरात',
    'Date you pay':
        'पयशे दिवपाची तारीख',
    'The registration date, or the day you pay most of the price':
        'नोंदणेची तारीख, वा जे दिसा मोलाचो चडसो भाग दितात',
    'The seller has not given me a PAN':
        'विकप्यान म्हाका PAN दिवंक ना',
    'Paid in cash':
        'रोख दिल्लें',
    'Any part of the price, the token or an advance, in cash':
        'मोल, टोकन वा आगाऊचो खंयचोय भाग, रोखीन',
    'Agreement signed before registration':
        'नोंदणे आदीं जाल्लो करार',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'मोल थारावपी करार नोंदणे परस आदल्या तारखेक जाल्लो',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'मोलाचो कांय भाग कराराच्या तारखेक वा आदीं अकावंट पेयी चेक, ड्राफ्ट वा बँक ट्रान्सफरान दिल्लो',
    'Stamp duty value on the agreement date':
        'कराराच्या तारखेचें मुद्रांक शुल्क मोल',
    'Used instead of the value above when both boxes are ticked':
        'दोनूय कोनशांचेर खूण आसल्यार वयल्या मोला बदला हें घेतात',
    'You and the seller':
        'तुमी आनी विकपी',
    'I am buying from a relative':
        'हांव एका नातेवाइका कडल्यान विकतें घेता',
    'Your other taxable income this year':
        'ह्या वर्सा तुमचें हेर करपात्र उत्पन्न',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'वजावटीं उपरांत. फकत मुद्रांक शुल्क मोलाच्या फरकाचेर कराचो अदमास काडपा खातीर',
    'A non-resident seller has owned it':
        'अनिवासी विकप्या कडेन ही मालमत्ता कितलो तेंप आसा',
    'More than 24 months':
        '24 म्हयन्यां परस चड',
    '24 months or less':
        '24 म्हयने वा उणे',
    'Your purchase':
        'तुमची खरेदी',
    'Enter the price you pay to see your checklist.':
        'तुमची वळेरी पळोवंक तुमी दिवपाचें मोल घालात.',
    'TDS on each payment, with joint buyers or sellers':
        'दर एका भरण्याचेर TDS, जोड विकतें घेवपी वा विकप्यां सयत',
    'Check the date you pay.':
        'पयशे दिवपाची तारीख तपासात.',
    'Seller':
        'विकपी',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'विकप्यान PAN दिवंक ना: नेम 217 तली म्हायती दिवंक ना जाल्यार चड दर लागूं येता. ती बरोवन मागात.',
    'Check the seller’s PAN before the first payment.':
        'पयल्या भरण्या आदीं विकप्याचो PAN तपासात.',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS मुद्रांक शुल्क मोलाचेर आसा, कित्याक तें मोला परस चड.',
    'TDS rate':
        'TDS दर',
    'TDS to deduct':
        'कापपाचो TDS',
    'You pay the seller':
        'तुमी विकप्याक दितात',
    'Deposit the TDS by':
        'TDS भरपाची निमाणी तारीख',
    'Give the seller Form 132 by':
        'विकप्याक Form 132 दिवपाची निमाणी तारीख',
    'File Form 144 by':
        'Form 144 भरपाची निमाणी तारीख',
    'Give the seller Form 131 by':
        'विकप्याक Form 131 दिवपाची निमाणी तारीख',
    'Enter the date you pay to see the deposit dates.':
        'भरपाच्यो तारखो पळोवंक पयशे दिवपाची तारीख घालात.',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'नातेवाइका कडल्यान खरेदी: मुद्रांक शुल्क मोलाचो फरक तुमचें उत्पन्न न्हय (कलम 92(3)).',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'निबंधका कडल्यान मुद्रांक शुल्क मोल विचारात: तें मोला परस मर्यादे परस चड आसल्यार फरक तुमचें उत्पन्न.',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'कराराच्या तारखेचें मुद्रांक शुल्क मोल घेतलां: करार आदीं जाल्लो आनी कांय रक्कम बँके वरवीं दिल्ली.',
    'The stamp duty value is not above the price: no income to declare.':
        'मुद्रांक शुल्क मोल मोला परस चड ना: दाखोवपाचें उत्पन्न ना.',
    'Stamp duty value above the price':
        'मोला परस चड मुद्रांक शुल्क मोल',
    'Limit for the gap':
        'फरकाची मर्यादा',
    'Income to declare':
        'दाखोवपाचें उत्पन्न',
    'Estimated extra tax, with cess':
        'अदमासी चड कर, उपकरा सयत',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'चड कर तुमी घाल्ल्या हेर उत्पन्नाचेर स्लॅब दरान काडिल्लो अदमास.',
    'Cash limit (section 185)':
        'रोखीची मर्यादा (कलम 185)',
    'The cash is more than the price: check the figures.':
        'रोख मोला परस चड: आंकडे तपासात.',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'TDS दर एका भरण्यांतल्यान कापतात. वयल्यो तारखो तुमी घाल्ल्या तारखेच्या भरण्या खातीर; दुसऱ्या म्हयन्यांत दिल्ल्या टोकनाक वा हप्त्याक वेगळ्यो तारखो आसतात.',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'विकप्यान विक्रे आदीं उण्या कपातीचें प्रमाणपत्र (Form 128) घेतल्यार हो TDS उणो जावंक शकता.',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'आंकडे ह्या सायटीच्या TDS, मुद्रांक शुल्क मोल आनी रोख नेम कॅल्क्युलेटरांनी काडल्यात. ही म्हायती, सल्लो न्हय.',
    'Your checklist':
        'तुमची वळेरी',
    'Download calendar file (.ics)':
        'कॅलेंडर फायल (.ics) डाउनलोड करात',
    'No TDS to deduct':
        'कापपाचो TDS ना',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'कापपाचो TDS: $1$2$3, $4 मेरेन भरात'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'कापपाचो TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'तुमी विकप्याक $1 दितात.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'तुमी विकप्याक $1 दितात. आनीक एका मुद्द्याचेर कृती जाय: वळेरी पळयात.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'तुमी विकप्याक $1 दितात. आनीक दोन मुद्द्यांचेर कृती जाय: वळेरी पळयात.'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ही वळेरी आयकर अधिनियम, 2025 प्रमाण $1 सावन जावपी भरण्यां खातीर.'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'विकप्यान PAN दिवंक ना, देखून TDS $1 (कलम 397(2)). पयशे दिवचे आदीं PAN मागात.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'तुमी दितात तातूंतल्यान $1 TDS कापात, टोकन आनी आगाऊ सयत.'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'TDS ना: मोल आनी मुद्रांक शुल्क मोल दोनूय $1 परस उणे.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS कापात (पुराय मोलाचो $2): विकपी अनिवासी, देखून $3 न्हय, भांडवली फायद्याचो दर लागता.'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ई-फायलिंग पोर्टलार Form 141 (Schedule E) वरवीं $1 मेरेन TDS भरात.'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ई-फायलिंग पोर्टलार Form 141 वरवीं $1 मेरेन TDS भरात. TAN जाय ना.'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 मेरेन विकप्याक Form 132 दियात.'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN घेयात, $1 मेरेन TDS भरात आनी $2 मेरेन Form 144 दाखल करात.'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 मेरेन विकप्याक Form 131 दियात.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'मुद्रांक शुल्क मोल मोला परस $1 चड, $2 च्या मर्यादे परस चड: $4 च्या रिटर्नांत $3 हेर स्रोतांतल्यान उत्पन्न म्हूण दाखयात (कलम 92(2)(m)).'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'विकतना तुमचो खर्च मुद्रांक शुल्क मोल जातलो, $1.'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'रिटर्नाची निमाणी तारीख $1: फरक हेर स्रोतांतल्यान उत्पन्न म्हूण दाखयात.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'मुद्रांक शुल्क मोल मोला परस $1 चड, $2 च्या मर्यादेंत: दाखोवपाचें उत्पन्न ना.'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 रोख, $2 परस उणी (कलम 185). उरिल्ली रक्कम अकावंट पेयी चेक, ड्राफ्ट वा बँक ट्रान्सफरान दियात.'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 रोखीक परवानगी ना: विकपी मालमत्ते खातीर $2 वा चड रोख घेवंक शकना, आगाऊय (कलम 185). अकावंट पेयी चेक, ड्राफ्ट वा बँक ट्रान्सफरान दियात.'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'अकावंट पेयी चेक, ड्राफ्ट वा बँक ट्रान्सफरान दियात: विकपी मालमत्ते खातीर $1 वा चड रोख घेवंक शकना (कलम 185).'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
