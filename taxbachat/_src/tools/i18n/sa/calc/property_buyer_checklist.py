"""sa page sa/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='सम्पत्तिक्रेतुः करपरीक्षणसूची',
    title='गृहक्रये करपरीक्षणसूची: TDS, मुद्राङ्कमूल्यं नगदधनं च' + " | " + C.SITE_NAME,
    desc='गृहं, फ्लैट् वा भूखण्डं क्रीणाति? कर्तनीयः TDS, जमाकरणतिथिः, मुद्राङ्कमूल्यस्य अन्तरम्, नगदसीमा, NRI-विक्रेतुः नियमः च पश्यतु।',
    blurb='गृहं वा भूखण्डं क्रीणाति: कर्तनीयः TDS, जमाकरणतिथिः, मुद्राङ्कमूल्यस्य अन्तरम्, नगदसीमा, NRI-विक्रेतुः नियमः च।',
    h1='सम्पत्तिक्रेतुः करपरीक्षणसूची',
    lede='गृहं, फ्लैट् वा भूखण्डं क्रीणाति? मूल्यं, मुद्राङ्कमूल्यं, भुगतानतिथिं च लिखतु। कियान् TDS कर्तनीयः कदा पर्यन्तं जमाकर्तव्यः, मुद्राङ्कमूल्यस्य अन्तरं भवतः आयः वा न वा, नगदधनं चलति वा न वा, विक्रेता अनिवासी चेत् किं परिवर्तते इति द्रक्ष्यति।',
    small='यः व्यक्तिः 1 एप्रिल 2026 तः अन्यस्मात् व्यक्तेः भूमिं भवनं वा (कृषिभूमिं न) क्रीणाति, तस्मै। TDS, अन्तरं, नगदनियमः च अस्य जालस्थानस्य सम्पत्ति-TDS, NRI-सम्पत्ति-TDS, मुद्राङ्कमूल्यान्तरं, नगदनियमः इति गणकैः गण्यन्ते।' + ' ' + SHORT,
    secs=[
        ('सूची कथं निर्मीयते', [
            'प्रथमं विक्रेतुः PAN स्वीकरोतु। PAN नास्ति चेत् TDS न्यूनातिन्यूनं 20% (धारा 397(2))। निवासी विक्रेता: मूल्यस्य मुद्राङ्कमूल्यस्य च यत् अधिकं तस्य 1%, यदा तयोः एकम् ₹50 लक्षं वा अधिकं वा (धारा 393(1), सारणीक्रमः 3(i), पुरातनः 194-IA; Note 3, वित्त-अधिनियमः, 2026 अनुसारं परिवर्तितः)।',
            'कर्तनमासस्य समाप्तेः त्रिंशत् दिनेषु ई-फाइलिंग-पोर्टले Form 141 द्वारा TDS जमाकरोतु (नियमः 218(3)), ततः पञ्चदश दिनेषु विक्रेत्रे Form 132 ददातु। TAN न आवश्यकम्। अनिवासी विक्रेता: सम्पूर्णमूल्ये पूँजीलाभदरः, अधिभारेण उपकरेण च सह, ₹50 लक्षस्य सीमा नास्ति (धारा 393(2), पुरातनः 195)।',
        ]),
        ('मुद्राङ्कमूल्यस्य अन्तरं नगदधनं च', [
            'मुद्राङ्कमूल्यं मूल्यात्, ₹50,000 मूल्यस्य 10% च इत्यनयोः यत् अधिकं ततः अपि अधिकं चेत्, सम्पूर्णम् अन्तरं भवतः अन्यस्रोतेभ्यः आयः (धारा 92(2)(m), पुरातनः 56(2)(x))। सम्बन्धिनः क्रये अयं नियमः न प्रवर्तते।',
            'विक्रेता सम्पत्त्यर्थं ₹20,000 वा अधिकं नगदधनं स्वीकर्तुं न शक्नोति, अग्रिमम् अपि (धारा 185; धारा 189(c) मध्ये “specified sum”), अन्यथा तस्मिन् तावान् एव दण्डः भवितुम् अर्हति (धारा 450)। अकाउण्ट्-पेयी-चेक्, ड्राफ्ट्, बैंक-स्थानान्तरणेन वा ददातु।',
        ]),
        ('उदाहरणम्', [
            'आशा एकस्मात् निवासिनः ₹80,00,000 मूल्येन फ्लैट् क्रीणाति, 20 अगस्त 2026 दिनाङ्के पञ्जीकरणं करोति। मुद्राङ्कमूल्यं ₹92,00,000। TDS अधिकराशेः 1%: ₹92,000; विक्रेत्रे ₹79,08,000। Form 141 द्वारा 30 सितम्बर 2026 पर्यन्तं जमा, Form 132 15 अक्टूबर 2026 पर्यन्तम्। अन्तरं ₹12,00,000, ₹8,00,000 तः अधिकम्: एषः 2026-27 वर्षे तस्याः आयः।',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'व्यवहारः',
    'The seller is':
        'विक्रेता अस्ति',
    'Resident in India':
        'भारतस्य निवासी',
    'Non-resident (NRI)':
        'अनिवासी (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'करदृष्ट्या, नागरिकत्वं न। विक्रेता अनिवासी चेत् TDS भिन्नः',
    'Price you pay':
        'भवान् यत् मूल्यं ददाति',
    'All of it: the token, the advances and the rest':
        'सम्पूर्णम्: टोकन्, अग्रिमाणि, शेषं च',
    'Stamp duty value':
        'मुद्राङ्कमूल्यम्',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'पञ्जीयकः यत् शासकीयमूल्यं स्वीकरोति। मूल्येन समानं चेत् रिक्तं त्यजतु',
    'Date you pay':
        'भुगतानतिथिः',
    'The registration date, or the day you pay most of the price':
        'पञ्जीकरणतिथिः, यस्मिन् दिने मूल्यस्य अधिकांशं ददाति सः वा',
    'The seller has not given me a PAN':
        'विक्रेता मह्यं PAN न दत्तवान्',
    'Paid in cash':
        'नगदेन दत्तम्',
    'Any part of the price, the token or an advance, in cash':
        'मूल्यस्य, टोकन्-धनस्य, अग्रिमस्य वा कोऽपि भागः, नगदेन',
    'Agreement signed before registration':
        'पञ्जीकरणात् पूर्वं कृतः अनुबन्धः',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'मूल्यनिर्धारकः अनुबन्धः पञ्जीकरणात् पूर्वतने दिनाङ्के हस्ताक्षरितः',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'मूल्यस्य कश्चन भागः अनुबन्धतिथौ ततः पूर्वं वा अकाउण्ट्-पेयी-चेक्, ड्राफ्ट्, बैंक-स्थानान्तरणेन वा दत्तः',
    'Stamp duty value on the agreement date':
        'अनुबन्धतिथौ मुद्राङ्कमूल्यम्',
    'Used instead of the value above when both boxes are ticked':
        'उभयोः कोष्ठयोः चिह्नं चेत् उपरितनमूल्यस्य स्थाने एतत् गृह्यते',
    'You and the seller':
        'भवान् विक्रेता च',
    'I am buying from a relative':
        'अहं सम्बन्धिनः क्रीणामि',
    'Your other taxable income this year':
        'अस्मिन् वर्षे भवतः अन्यः करयोग्यः आयः',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'कर्तनानन्तरम्। केवलं मुद्राङ्कमूल्यान्तरे करस्य अनुमानाय',
    'A non-resident seller has owned it':
        'अनिवासिनः विक्रेतुः समीपे एतत् कियत्कालात्',
    'More than 24 months':
        '24 मासेभ्यः अधिकम्',
    '24 months or less':
        '24 मासाः न्यूनं वा',
    'Your purchase':
        'भवतः क्रयः',
    'Enter the price you pay to see your checklist.':
        'स्वसूचीं द्रष्टुं भवान् यत् मूल्यं ददाति तत् लिखतु।',
    'TDS on each payment, with joint buyers or sellers':
        'प्रत्येकस्मिन् भुगताने TDS, संयुक्तक्रेतृभिः विक्रेतृभिः वा सह',
    'Check the date you pay.':
        'भुगतानतिथिं परीक्षताम्।',
    'Seller':
        'विक्रेता',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'विक्रेता PAN न दत्तवान्: नियम 217 विवरणं न ददाति चेत् अधिकः दरः भवितुम् अर्हति। लिखितरूपेण याचताम्।',
    'Check the seller’s PAN before the first payment.':
        'प्रथमभुगतानात् पूर्वं विक्रेतुः PAN परीक्षताम्।',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS मुद्राङ्कमूल्ये अस्ति, यतः तत् मूल्यात् अधिकम्।',
    'TDS rate':
        'TDS दरः',
    'TDS to deduct':
        'कर्तनीयः TDS',
    'You pay the seller':
        'भवान् विक्रेत्रे ददाति',
    'Deposit the TDS by':
        'TDS जमाकरणस्य अन्तिमतिथिः',
    'Give the seller Form 132 by':
        'विक्रेत्रे Form 132 दानस्य अन्तिमतिथिः',
    'File Form 144 by':
        'Form 144 प्रस्तुतेः अन्तिमतिथिः',
    'Give the seller Form 131 by':
        'विक्रेत्रे Form 131 दानस्य अन्तिमतिथिः',
    'Enter the date you pay to see the deposit dates.':
        'जमाकरणतिथीः द्रष्टुं भुगतानतिथिं लिखतु।',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'सम्बन्धिनः क्रयः: मुद्राङ्कमूल्यस्य अन्तरं भवतः आयः न (धारा 92(3))।',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'पञ्जीयकात् मुद्राङ्कमूल्यं पृच्छतु: तत् मूल्यात् सीमातः अधिकम् उपरि चेत्, अन्तरं भवतः आयः।',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'अनुबन्धतिथेः मुद्राङ्कमूल्यं गृहीतम्: अनुबन्धः पूर्वं कृतः, कश्चन भागः बैंकद्वारा दत्तः च।',
    'The stamp duty value is not above the price: no income to declare.':
        'मुद्राङ्कमूल्यं मूल्यात् अधिकं नास्ति: प्रदर्शनीयः आयः नास्ति।',
    'Stamp duty value above the price':
        'मूल्यात् अधिकं मुद्राङ्कमूल्यम्',
    'Limit for the gap':
        'अन्तरस्य सीमा',
    'Income to declare':
        'प्रदर्शनीयः आयः',
    'Estimated extra tax, with cess':
        'अनुमानितः अतिरिक्तकरः, उपकरेण सह',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'अतिरिक्तकरः भवता लिखितात् अन्यायात् स्लैब्-दरैः कृतम् अनुमानम्।',
    'Cash limit (section 185)':
        'नगदसीमा (धारा 185)',
    'The cash is more than the price: check the figures.':
        'नगदधनं मूल्यात् अधिकम्: अङ्कान् परीक्षताम्।',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'प्रत्येकस्मात् भुगतानात् TDS कर्त्यते। उपरितनाः तिथयः भवता लिखितायाः तिथेः भुगतानाय; अन्यस्मिन् मासे दत्तस्य टोकन्-धनस्य किस्तस्य वा स्वकीयाः तिथयः भवन्ति।',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'विक्रेता विक्रयात् पूर्वं न्यूनकर्तनप्रमाणपत्रं (Form 128) गृह्णाति चेत् अयं TDS न्यूनः भवितुम् अर्हति।',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'अङ्काः अस्य जालस्थानस्य TDS, मुद्राङ्कमूल्यं, नगदनियमः इति गणकैः गणिताः। सूचना, परामर्शः न।',
    'Your checklist':
        'भवतः सूची',
    'Download calendar file (.ics)':
        'दिनदर्शिकासञ्चिकां (.ics) अवतारयतु',
    'No TDS to deduct':
        'कर्तनीयः TDS नास्ति',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'कर्तनीयः TDS: $1$2$3, $4 पर्यन्तं जमाकरोतु'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'कर्तनीयः TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'भवान् विक्रेत्रे $1 ददाति।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'भवान् विक्रेत्रे $1 ददाति। अन्यस्मिन् एकस्मिन् विषये कार्यम् आवश्यकम्: सूचीं पश्यतु।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'भवान् विक्रेत्रे $1 ददाति। अन्ययोः द्वयोः विषययोः कार्यम् आवश्यकम्: सूचीं पश्यतु।'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'इयं सूची आयकर-अधिनियमः, 2025 अनुसारं $1 तः भुगतानेभ्यः अस्ति।'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'विक्रेता PAN न दत्तवान्, अतः TDS $1 (धारा 397(2))। भुगतानात् पूर्वं PAN याचताम्।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'भवान् यत् ददाति तस्मात् $1 TDS कर्तयतु, टोकन्-अग्रिमसहितम्।'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'TDS नास्ति: मूल्यं मुद्राङ्कमूल्यं च उभे $1 तः न्यूने।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS कर्तयतु (सम्पूर्णमूल्यस्य $2): विक्रेता अनिवासी, अतः $3 न, पूँजीलाभदरः प्रवर्तते।'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ई-फाइलिंग-पोर्टले Form 141 (Schedule E) द्वारा $1 पर्यन्तं TDS जमाकरोतु।'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ई-फाइलिंग-पोर्टले Form 141 द्वारा $1 पर्यन्तं TDS जमाकरोतु। TAN न आवश्यकम्।'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 पर्यन्तं विक्रेत्रे Form 132 ददातु।'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN स्वीकृत्य $1 पर्यन्तं TDS जमाकरोतु, $2 पर्यन्तं Form 144 प्रस्तौतु।'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 पर्यन्तं विक्रेत्रे Form 131 ददातु।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'मुद्राङ्कमूल्यं मूल्यात् $1 अधिकम्, $2 सीमातः अधिकम्: $4 विवरण्यां $3 अन्यस्रोतेभ्यः आयरूपेण दर्शयतु (धारा 92(2)(m))।'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'विक्रयसमये भवतः लागतं मुद्राङ्कमूल्यं भविष्यति, $1।'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'विवरण्याः अन्तिमतिथिः $1: अन्तरम् अन्यस्रोतेभ्यः आयरूपेण दर्शयतु।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'मुद्राङ्कमूल्यं मूल्यात् $1 अधिकम्, $2 सीमायाः अन्तः: प्रदर्शनीयः आयः नास्ति।'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 नगदधनं $2 तः न्यूनम् (धारा 185)। शेषम् अकाउण्ट्-पेयी-चेक्, ड्राफ्ट्, बैंक-स्थानान्तरणेन वा ददातु।'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 नगदधनं न अनुमतम्: विक्रेता सम्पत्त्यर्थं $2 वा अधिकं नगदधनं स्वीकर्तुं न शक्नोति, अग्रिमम् अपि (धारा 185)। अकाउण्ट्-पेयी-चेक्, ड्राफ्ट्, बैंक-स्थानान्तरणेन वा ददातु।'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'अकाउण्ट्-पेयी-चेक्, ड्राफ्ट्, बैंक-स्थानान्तरणेन वा ददातु: विक्रेता सम्पत्त्यर्थं $1 वा अधिकं नगदधनं स्वीकर्तुं न शक्नोति (धारा 185)।'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
