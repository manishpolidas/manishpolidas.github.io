"""te page te/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ఆస్తి కొనుగోలుదారు పన్ను చెక్\u200cలిస్ట్',
    title='ఇల్లు కొనేటప్పుడు పన్ను చెక్\u200cలిస్ట్: TDS, స్టాంప్ డ్యూటీ విలువ, నగదు' + " | " + C.SITE_NAME,
    desc='ఇల్లు, ఫ్లాట్ లేదా ప్లాట్ కొంటున్నారా? కోయాల్సిన TDS, జమ తేదీ, స్టాంప్ డ్యూటీ విలువ తేడా, నగదు పరిమితి, NRI అమ్మకందారు నియమం చూడండి.',
    blurb='ఇల్లు లేదా ప్లాట్ కొంటున్నారా: కోయాల్సిన TDS, జమ తేదీ, స్టాంప్ డ్యూటీ విలువ తేడా, నగదు పరిమితి, NRI అమ్మకందారు నియమం.',
    h1='ఆస్తి కొనుగోలుదారు పన్ను చెక్\u200cలిస్ట్',
    lede='ఇల్లు, ఫ్లాట్ లేదా ప్లాట్ కొంటున్నారా? ధర, స్టాంప్ డ్యూటీ విలువ, చెల్లించే తేదీ నమోదు చేయండి. ఎంత TDS కోయాలి, ఎప్పటిలోగా జమ చేయాలి, స్టాంప్ డ్యూటీ విలువ తేడా మీ ఆదాయమా కాదా, నగదు చెల్లవచ్చా, అమ్మకందారు ప్రవాసి అయితే ఏం మారుతుంది అనేవి కనిపిస్తాయి.',
    small='1 ఏప్రిల్ 2026 నుండి మరో వ్యక్తి నుండి భూమి లేదా భవనం (వ్యవసాయ భూమి కాదు) కొనే వ్యక్తి కోసం. TDS, తేడా, నగదు నియమం ఈ సైట్\u200cలోని ఆస్తి TDS, NRI ఆస్తి TDS, స్టాంప్ డ్యూటీ విలువ తేడా, నగదు నియమాల కాలిక్యులేటర్లతో లెక్కిస్తారు.' + ' ' + SHORT,
    secs=[
        ('చెక్\u200cలిస్ట్ ఎలా తయారవుతుంది', [
            'ముందు అమ్మకందారు PAN తీసుకోండి. PAN లేకపోతే TDS కనీసం 20% (సెక్షన్ 397(2)). నివాసి అమ్మకందారు: ధర, స్టాంప్ డ్యూటీ విలువలో ఏది ఎక్కువో దానిపై 1%, వాటిలో ఏదైనా ₹50 లక్షలు లేదా ఎక్కువ అయితే (సెక్షన్ 393(1), పట్టిక క్రమ సంఖ్య 3(i), పాత 194-IA; Note 3, ఆర్థిక చట్టం, 2026 ప్రకారం మారినది).',
            'కోసిన నెల ముగిసినప్పటి నుండి ముప్పై రోజుల్లో ఈ-ఫైలింగ్ పోర్టల్\u200cలో Form 141 ద్వారా TDS జమ చేయండి (నియమం 218(3)), ఆ తర్వాత పదిహేను రోజుల్లో అమ్మకందారుకు Form 132 ఇవ్వండి. TAN అవసరం లేదు. ప్రవాసి అమ్మకందారు: మొత్తం ధరపై మూలధన లాభ రేటు, సర్\u200cచార్జ్, సెస్\u200cతో, ₹50 లక్షల పరిమితి లేదు (సెక్షన్ 393(2), పాత 195).',
        ]),
        ('స్టాంప్ డ్యూటీ విలువ తేడా, నగదు', [
            'స్టాంప్ డ్యూటీ విలువ ధర కంటే ₹50,000, ధరలో 10% లలో ఏది ఎక్కువో దానికంటే ఎక్కువగా ఉంటే, మొత్తం తేడా మీ ఇతర వనరుల నుండి ఆదాయం (సెక్షన్ 92(2)(m), పాత 56(2)(x)). బంధువు నుండి కొంటే ఈ నియమం వర్తించదు.',
            'అమ్మకందారు ఆస్తి కోసం ₹20,000 లేదా ఎక్కువ నగదు తీసుకోకూడదు, అడ్వాన్స్ కూడా (సెక్షన్ 185; సెక్షన్ 189(c)లో “specified sum”), లేకపోతే అంతే మొత్తం జరిమానా పడవచ్చు (సెక్షన్ 450). అకౌంట్ పేయీ చెక్, డ్రాఫ్ట్ లేదా బ్యాంక్ బదిలీతో చెల్లించండి.',
        ]),
        ('ఉదాహరణ', [
            'ఆశా ఒక నివాసి నుండి ₹80,00,000కు ఫ్లాట్ కొని 20 ఆగస్టు 2026న రిజిస్టర్ చేయిస్తుంది. స్టాంప్ డ్యూటీ విలువ ₹92,00,000. TDS ఎక్కువ మొత్తంపై 1%: ₹92,000; అమ్మకందారుకు ₹79,08,000. Form 141తో 30 సెప్టెంబర్ 2026లోగా జమ, Form 132 15 అక్టోబర్ 2026లోగా. తేడా ₹12,00,000, ₹8,00,000 కంటే ఎక్కువ: ఇది 2026-27లో ఆమె ఆదాయం.',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'ఒప్పందం',
    'The seller is':
        'అమ్మకందారు',
    'Resident in India':
        'భారత నివాసి',
    'Non-resident (NRI)':
        'ప్రవాసి (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'పన్ను దృష్టిలో, పౌరసత్వం కాదు. అమ్మకందారు ప్రవాసి అయితే TDS వేరు',
    'Price you pay':
        'మీరు చెల్లించే ధర',
    'All of it: the token, the advances and the rest':
        'మొత్తం: టోకెన్, అడ్వాన్సులు, మిగతాది',
    'Stamp duty value':
        'స్టాంప్ డ్యూటీ విలువ',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'రిజిస్ట్రార్ తీసుకునే సర్కిల్ రేటు లేదా మార్కెట్ విలువ. ధరకు సమానమైతే ఖాళీగా వదలండి',
    'Date you pay':
        'చెల్లించే తేదీ',
    'The registration date, or the day you pay most of the price':
        'రిజిస్ట్రేషన్ తేదీ, లేదా ధరలో ఎక్కువ భాగం చెల్లించే రోజు',
    'The seller has not given me a PAN':
        'అమ్మకందారు నాకు PAN ఇవ్వలేదు',
    'Paid in cash':
        'నగదుగా చెల్లించింది',
    'Any part of the price, the token or an advance, in cash':
        'ధర, టోకెన్ లేదా అడ్వాన్స్\u200cలో ఏ భాగమైనా, నగదుగా',
    'Agreement signed before registration':
        'రిజిస్ట్రేషన్\u200cకు ముందు జరిగిన ఒప్పందం',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'ధర నిర్ణయించిన ఒప్పందం రిజిస్ట్రేషన్ కంటే ముందు తేదీన సంతకమైంది',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'ధరలో కొంత భాగం ఒప్పందం తేదీన లేదా ముందు అకౌంట్ పేయీ చెక్, డ్రాఫ్ట్ లేదా బ్యాంక్ బదిలీతో చెల్లించారు',
    'Stamp duty value on the agreement date':
        'ఒప్పందం తేదీన స్టాంప్ డ్యూటీ విలువ',
    'Used instead of the value above when both boxes are ticked':
        'రెండు పెట్టెలూ టిక్ చేస్తే పైన ఉన్న విలువకు బదులు ఇది తీసుకుంటారు',
    'You and the seller':
        'మీరు, అమ్మకందారు',
    'I am buying from a relative':
        'నేను బంధువు నుండి కొంటున్నాను',
    'Your other taxable income this year':
        'ఈ సంవత్సరం మీ ఇతర పన్ను విధించదగిన ఆదాయం',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'మినహాయింపుల తర్వాత. స్టాంప్ డ్యూటీ విలువ తేడాపై పన్ను అంచనా కోసం మాత్రమే',
    'A non-resident seller has owned it':
        'ప్రవాసి అమ్మకందారు దగ్గర ఇది ఎంత కాలంగా ఉంది',
    'More than 24 months':
        '24 నెలలకు మించి',
    '24 months or less':
        '24 నెలలు లేదా తక్కువ',
    'Your purchase':
        'మీ కొనుగోలు',
    'Enter the price you pay to see your checklist.':
        'మీ చెక్\u200cలిస్ట్ చూడడానికి మీరు చెల్లించే ధర నమోదు చేయండి.',
    'TDS on each payment, with joint buyers or sellers':
        'ప్రతి చెల్లింపుపై TDS, ఉమ్మడి కొనుగోలుదారులు లేదా అమ్మకందారులతో',
    'Check the date you pay.':
        'చెల్లించే తేదీ సరిచూడండి.',
    'Seller':
        'అమ్మకందారు',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'అమ్మకందారు PAN ఇవ్వలేదు: నియమం 217లోని వివరాలు ఇవ్వకపోతే ఎక్కువ రేటు పడవచ్చు. వాటిని రాతపూర్వకంగా అడగండి.',
    'Check the seller’s PAN before the first payment.':
        'మొదటి చెల్లింపుకు ముందే అమ్మకందారు PAN సరిచూడండి.',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS స్టాంప్ డ్యూటీ విలువపై ఉంది, ఎందుకంటే అది ధర కంటే ఎక్కువ.',
    'TDS rate':
        'TDS రేటు',
    'TDS to deduct':
        'కోయాల్సిన TDS',
    'You pay the seller':
        'మీరు అమ్మకందారుకు చెల్లించేది',
    'Deposit the TDS by':
        'TDS జమ చేయాల్సిన చివరి తేదీ',
    'Give the seller Form 132 by':
        'అమ్మకందారుకు Form 132 ఇవ్వాల్సిన చివరి తేదీ',
    'File Form 144 by':
        'Form 144 దాఖలు చివరి తేదీ',
    'Give the seller Form 131 by':
        'అమ్మకందారుకు Form 131 ఇవ్వాల్సిన చివరి తేదీ',
    'Enter the date you pay to see the deposit dates.':
        'జమ తేదీలు చూడడానికి చెల్లించే తేదీ నమోదు చేయండి.',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'బంధువు నుండి కొనుగోలు: స్టాంప్ డ్యూటీ విలువ తేడా మీ ఆదాయం కాదు (సెక్షన్ 92(3)).',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'రిజిస్ట్రార్\u200cను స్టాంప్ డ్యూటీ విలువ అడగండి: అది ధర కంటే పరిమితికి మించి ఎక్కువ అయితే, తేడా మీ ఆదాయం.',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'ఒప్పందం తేదీ నాటి స్టాంప్ డ్యూటీ విలువ తీసుకున్నాం: ఒప్పందం ముందే జరిగింది, కొంత మొత్తం బ్యాంక్ ద్వారా చెల్లించారు.',
    'The stamp duty value is not above the price: no income to declare.':
        'స్టాంప్ డ్యూటీ విలువ ధర కంటే ఎక్కువ కాదు: చూపాల్సిన ఆదాయం లేదు.',
    'Stamp duty value above the price':
        'ధర కంటే ఎక్కువగా ఉన్న స్టాంప్ డ్యూటీ విలువ',
    'Limit for the gap':
        'తేడా పరిమితి',
    'Income to declare':
        'చూపాల్సిన ఆదాయం',
    'Estimated extra tax, with cess':
        'అంచనా అదనపు పన్ను, సెస్\u200cతో',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'అదనపు పన్ను మీరు నమోదు చేసిన ఇతర ఆదాయం ఆధారంగా స్లాబ్ రేట్లతో వేసిన అంచనా.',
    'Cash limit (section 185)':
        'నగదు పరిమితి (సెక్షన్ 185)',
    'The cash is more than the price: check the figures.':
        'నగదు ధర కంటే ఎక్కువగా ఉంది: అంకెలు సరిచూడండి.',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'ప్రతి చెల్లింపు నుండి TDS కోస్తారు. పై తేదీలు మీరు నమోదు చేసిన తేదీ చెల్లింపువి; వేరే నెలలో చెల్లించిన టోకెన్ లేదా వాయిదాకు తేదీలు వేరు.',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'అమ్మకందారు అమ్మకానికి ముందే తక్కువ కోత సర్టిఫికెట్ (Form 128) తీసుకుంటే ఈ TDS తగ్గవచ్చు.',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'అంకెలు ఈ సైట్\u200cలోని TDS, స్టాంప్ డ్యూటీ విలువ, నగదు నియమాల కాలిక్యులేటర్లతో లెక్కించినవి. ఇది సమాచారం, సలహా కాదు.',
    'Your checklist':
        'మీ చెక్\u200cలిస్ట్',
    'Download calendar file (.ics)':
        'క్యాలెండర్ ఫైల్ (.ics) డౌన్\u200cలోడ్ చేయండి',
    'No TDS to deduct':
        'కోయాల్సిన TDS లేదు',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'కోయాల్సిన TDS: $1$2$3, $4లోగా జమ చేయండి'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'కోయాల్సిన TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'మీరు అమ్మకందారుకు $1 చెల్లిస్తారు.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'మీరు అమ్మకందారుకు $1 చెల్లిస్తారు. ఇంకో అంశంపై చర్య అవసరం: చెక్\u200cలిస్ట్ చూడండి.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'మీరు అమ్మకందారుకు $1 చెల్లిస్తారు. ఇంకో రెండు అంశాలపై చర్య అవసరం: చెక్\u200cలిస్ట్ చూడండి.'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ఈ చెక్\u200cలిస్ట్ ఆదాయపు పన్ను చట్టం, 2025 ప్రకారం $1 నుండి జరిగే చెల్లింపుల కోసం.'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'అమ్మకందారు PAN ఇవ్వలేదు, కాబట్టి TDS $1 (సెక్షన్ 397(2)). చెల్లించే ముందు PAN అడగండి.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'మీరు చెల్లించే దాని నుండి $1 TDSగా కోయండి, టోకెన్, అడ్వాన్సులతో సహా.'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'TDS లేదు: ధర, స్టాంప్ డ్యూటీ విలువ రెండూ $1 కంటే తక్కువ.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDSగా కోయండి (మొత్తం ధరలో $2): అమ్మకందారు ప్రవాసి, కాబట్టి $3 కాదు, మూలధన లాభ రేటు వర్తిస్తుంది.'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ఈ-ఫైలింగ్ పోర్టల్\u200cలో Form 141 (Schedule E)తో $1లోగా TDS జమ చేయండి.'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ఈ-ఫైలింగ్ పోర్టల్\u200cలో Form 141తో $1లోగా TDS జమ చేయండి. TAN అవసరం లేదు.'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1లోగా అమ్మకందారుకు Form 132 ఇవ్వండి.'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN తీసుకుని, $1లోగా TDS జమ చేసి, $2లోగా Form 144 దాఖలు చేయండి.'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1లోగా అమ్మకందారుకు Form 131 ఇవ్వండి.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'స్టాంప్ డ్యూటీ విలువ ధర కంటే $1 ఎక్కువ, $2 పరిమితి కంటే ఎక్కువ: $4 రిటర్న్\u200cలో $3ని ఇతర వనరుల నుండి ఆదాయంగా చూపండి (సెక్షన్ 92(2)(m)).'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'అమ్మేటప్పుడు మీ ఖర్చు స్టాంప్ డ్యూటీ విలువ, $1.'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'రిటర్న్ చివరి తేదీ $1: తేడాను ఇతర వనరుల నుండి ఆదాయంగా చూపండి.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'స్టాంప్ డ్యూటీ విలువ ధర కంటే $1 ఎక్కువ, $2 పరిమితిలోనే: చూపాల్సిన ఆదాయం లేదు.'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 నగదు $2 కంటే తక్కువ (సెక్షన్ 185). మిగతాది అకౌంట్ పేయీ చెక్, డ్రాఫ్ట్ లేదా బ్యాంక్ బదిలీతో చెల్లించండి.'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 నగదు అనుమతి లేదు: అమ్మకందారు ఆస్తి కోసం $2 లేదా ఎక్కువ నగదు తీసుకోకూడదు, అడ్వాన్స్ కూడా (సెక్షన్ 185). అకౌంట్ పేయీ చెక్, డ్రాఫ్ట్ లేదా బ్యాంక్ బదిలీతో చెల్లించండి.'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'అకౌంట్ పేయీ చెక్, డ్రాఫ్ట్ లేదా బ్యాంక్ బదిలీతో చెల్లించండి: అమ్మకందారు ఆస్తి కోసం $1 లేదా ఎక్కువ నగదు తీసుకోకూడదు (సెక్షన్ 185).'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
