"""te page te/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='బోనస్, రైట్స్, డీమర్జర్ ఖర్చు కాలిక్యులేటర్',
    title='బోనస్ షేర్లు, రైట్స్ ఇష్యూ, డీమర్జర్: ఖర్చు, కలిగి ఉన్న తేదీ' + " | " + C.SITE_NAME,
    desc='బోనస్ ఇష్యూ, రైట్స్ ఇష్యూ లేదా డీమర్జర్ తర్వాత ప్రతి లాట్ ఖర్చు, కలిగి ఉన్న తేదీ, 2025 చట్టంలోని సెక్షన్ 90(6), 73, 2(101) ప్రకారం.',
    blurb='బోనస్ షేర్లు, రైట్స్ షేర్లు లేదా డీమర్జర్ నుంచి షేర్లు వచ్చాయా? ప్రతి లాట్ ఖర్చు, కలిగి ఉన్న తేదీ చూడండి.',
    h1='బోనస్, రైట్స్, డీమర్జర్ ఖర్చు కాలిక్యులేటర్',
    lede='బోనస్ ఇష్యూ, రైట్స్ ఇష్యూ లేదా డీమర్జర్ మీ షేర్లను వేర్వేరు లాట్\u200cలుగా విడదీస్తుంది, ఒక్కోదానికి సొంత ఖర్చు, తేదీ. మీ దగ్గర ఉన్న షేర్లు, కంపెనీ షరతులు నమోదు చేయండి. ప్రతి లాట్ ఖర్చు, ఒక్కో షేర్ ఖర్చు, ఏ తేదీ నుంచి లెక్కిస్తారు, ఎప్పుడు దీర్ఘకాలికం అవుతుంది అనేది కనిపిస్తుంది.',
    small='షేర్ భిన్నాలను వదిలేస్తారు. చూపిన తేదీ నుంచి 12 నెలలు (లిస్టెడ్) లేదా 24 నెలలు నిండిన మరుసటి రోజు నుంచి లాట్ దీర్ఘకాలికం అవుతుంది, కాబట్టి సరిగ్గా వార్షికోత్సవం రోజు అమ్మితే ఇంకా స్వల్పకాలికమే. అసలు అంకెలను మీ కాంట్రాక్ట్ నోట్\u200cలు, కంపెనీ నోటీసు నిర్ణయిస్తాయి. ' + SHORT,
    secs=[
        ('ప్రతి కార్పొరేట్ యాక్షన్ నియమాలు', [
            'బోనస్ షేర్ల ఖర్చు సున్నా, అవి కేటాయింపు (allotment) తేదీ నుంచి లెక్కిస్తారు (సెక్షన్ 90(6)(d), పాత 55(2)(aa); సెక్షన్ 2(101)). అసలు షేర్లు తమ ఖర్చు, తేదీని ఉంచుకుంటాయి. తీసుకున్న రైట్స్ షేర్ల ఖర్చు మీరు చెల్లించినదే (సెక్షన్ 90(6)(c)), అవి కేటాయింపు తేదీ నుంచి లెక్కిస్తారు. అమ్మిన లేదా వదులుకున్న రైట్స్ హక్కు ఖర్చు సున్నా, ఆఫర్ తేదీ నుంచి లెక్కిస్తారు (సెక్షన్ 90(6)(b)).',
            'డీమర్జర్\u200cలో కొత్త కంపెనీ షేర్ల ఖర్చు మీ అసలు ఖర్చులో A × B ÷ C, మిగిలినది అసలు షేర్లకు ఉంటుంది (సెక్షన్ 73, పట్టిక: క్రమ సంఖ్య 14, 15, పాత 49(2C), (2D)). B అంటే డీమర్జర్\u200cలో బదిలీ అయిన ఆస్తుల నికర పుస్తక విలువ, C అంటే డీమర్జర్\u200cకు ముందు కంపెనీ నెట్\u200cవర్త్: చెల్లించిన షేర్ మూలధనం, సాధారణ రిజర్వులు (సెక్షన్ 73(2)(c)). కొత్త కంపెనీ భారతీయ కంపెనీ అయితే దాని షేర్లు అసలు షేర్లు కొన్న తేదీ నుంచి లెక్కిస్తారు (సెక్షన్ 2(101)).',
        ]),
        ('స్వల్పకాలికమా, దీర్ఘకాలికమా', [
            'భారతదేశంలోని స్టాక్ ఎక్స్ఛేంజీలో లిస్ట్ అయిన షేర్లు 12 నెలలకు మించి ఉంచితే దీర్ఘకాలికం; లిస్ట్ కాని లేదా విదేశీ షేర్లు 24 నెలలకు మించి ఉంచితే (సెక్షన్ 2(101), పాత 2(42A)). బోనస్, రైట్స్ షేర్ల లెక్క కేటాయింపు తేదీ నుంచి వేరుగా మొదలవుతుంది, కాబట్టి అసలు షేర్లు దీర్ఘకాలికమైనా ఇవి స్వల్పకాలికం కావచ్చు.',
            'షేర్లు రావడం అమ్మకం కాదు. మా అవగాహన ప్రకారం పన్ను అమ్మినప్పుడే వస్తుంది, అప్పుడు ఈ ఖర్చు, తేదీ ఉపయోగపడతాయి.',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'కార్పొరేట్ యాక్షన్',
    'What did the company do?':
        'కంపెనీ ఏం చేసింది?',
    'Bonus issue':
        'బోనస్ ఇష్యూ',
    'Rights issue':
        'రైట్స్ ఇష్యూ',
    'Demerger':
        'డీమర్జర్',
    'Are the shares listed on a stock exchange in India?':
        'షేర్లు భారతదేశంలోని ఏదైనా స్టాక్ ఎక్స్ఛేంజీలో లిస్ట్ అయ్యాయా?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'లిస్టెడ్: 12 నెలల తర్వాత దీర్ఘకాలికం. లేకపోతే 24 నెలల తర్వాత (సెక్షన్ 2(101))',
    'Your shares before it':
        'దానికి ముందు మీ షేర్లు',
    'Number of shares you held':
        'మీ దగ్గర ఎన్ని షేర్లు ఉన్నాయి',
    'Before the bonus, rights or demerger':
        'బోనస్, రైట్స్ లేదా డీమర్జర్\u200cకు ముందు',
    'What you paid for them, in all':
        'వాటికి మొత్తం ఎంత చెల్లించారు',
    '₹, with the charges of buying':
        '₹, కొనుగోలు ఖర్చులతో కలిపి',
    'Date you bought them':
        'మీరు వాటిని ఎప్పుడు కొన్నారు',
    'Shares bought on different days: one purchase at a time':
        'వేర్వేరు రోజుల్లో కొన్న షేర్లు: ఒకసారి ఒక కొనుగోలు',
    'The company’s terms':
        'కంపెనీ షరతులు',
    'New shares in the ratio':
        'నిష్పత్తిలో కొత్త షేర్లు',
    'The first number: 1 in a 1:2 ratio':
        'మొదటి సంఖ్య: 1:2 నిష్పత్తిలో 1',
    'For every this many shares held':
        'ప్రతి ఇన్ని షేర్లకు',
    'The second number: 2 in a 1:2 ratio':
        'రెండో సంఖ్య: 1:2 నిష్పత్తిలో 2',
    'Date of allotment':
        'కేటాయింపు (allotment) తేదీ',
    'For rights you sold, the date of the offer':
        'అమ్మిన రైట్స్ కోసం ఆఫర్ తేదీ',
    'Did you take the rights shares?':
        'మీరు రైట్స్ షేర్లు తీసుకున్నారా?',
    'Yes, I paid for them':
        'అవును, వాటికి డబ్బు చెల్లించాను',
    'No, I sold or gave up the right':
        'లేదు, హక్కును అమ్మేశాను లేదా వదులుకున్నాను',
    'Price paid per rights share':
        'ఒక్కో రైట్స్ షేర్\u200cకు చెల్లించిన ధర',
    '₹, as in the offer':
        '₹, ఆఫర్\u200cలో ఉన్నట్లు',
    'What did the company publish?':
        'కంపెనీ ఏం ప్రచురించింది?',
    'Net book value and net worth':
        'నికర పుస్తక విలువ, నెట్\u200cవర్త్',
    'A cost split percentage':
        'ఖర్చు విభజన శాతం',
    'Net book value of the assets transferred':
        'డీమర్జర్\u200cలో బదిలీ అయిన ఆస్తుల నికర పుస్తక విలువ (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'కంపెనీ ప్రచురించినట్లు, ఏ యూనిట్\u200cలోనైనా, ఉదా. ₹ కోట్లు',
    'Net worth of the company before the demerger':
        'డీమర్జర్\u200cకు ముందు కంపెనీ నెట్\u200cవర్త్',
    'Paid-up capital plus general reserves, in the same unit':
        'చెల్లించిన మూలధనం, సాధారణ రిజర్వులు కలిపి, అదే యూనిట్\u200cలో',
    'Share of the cost for the new company, in %':
        'కొత్త కంపెనీ వాటా ఖర్చు, %లో',
    'From the company’s note to shareholders':
        'వాటాదారులకు కంపెనీ ఇచ్చిన నోట్ నుంచి',
    'Enter your shares and the company’s terms to see each lot.':
        'ప్రతి లాట్ చూడటానికి మీ షేర్లు, కంపెనీ షరతులు నమోదు చేయండి.',
    'Your lots':
        'మీ లాట్\u200cలు',
    'Short-term or long-term on the sale date':
        'అమ్మిన తేదీన స్వల్పకాలికమా దీర్ఘకాలికమా',
    'Tax on the shares you sell':
        'అమ్మిన షేర్లపై పన్ను',
    'Check the dates.':
        'తేదీలను సరిచూడండి.',
    'Enter the number of shares you held and the date you bought them.':
        'మీ దగ్గర ఎన్ని షేర్లు ఉన్నాయో, వాటిని ఎప్పుడు కొన్నారో నమోదు చేయండి.',
    'Enter what you paid for the shares.':
        'షేర్లకు మీరు చెల్లించినది నమోదు చేయండి.',
    'Enter the ratio: new shares for every so many shares held.':
        'నిష్పత్తి నమోదు చేయండి: ప్రతి ఇన్ని షేర్లకు ఎన్ని కొత్త షేర్లు.',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'ఈ నిష్పత్తిలో మీకు ఒక్క కొత్త షేర్ కూడా రాదు. నిష్పత్తి, షేర్ల సంఖ్య సరిచూడండి.',
    'Enter the date of the offer.':
        'ఆఫర్ తేదీ నమోదు చేయండి.',
    'Enter the date of allotment.':
        'కేటాయింపు తేదీ నమోదు చేయండి.',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'కేటాయింపు తేదీ షేర్లు కొన్న తేదీ కంటే ముందు ఉంది. రెండు తేదీలనూ సరిచూడండి.',
    'Enter the price you paid per rights share.':
        'ఒక్కో రైట్స్ షేర్\u200cకు చెల్లించిన ధర నమోదు చేయండి.',
    'Enter the net book value and the net worth the company published.':
        'కంపెనీ ప్రచురించిన నికర పుస్తక విలువ, నెట్\u200cవర్త్ నమోదు చేయండి.',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'నికర పుస్తక విలువ నెట్\u200cవర్త్ కంటే ఎక్కువ ఉంది: దీనివల్ల కొత్త షేర్లపై మీ మొత్తం ఖర్చు కంటే ఎక్కువ పడుతుంది. కంపెనీ అంకెలను సరిచూడండి.',
    'Lot':
        'లాట్',
    'Shares':
        'షేర్లు',
    'Cost per share':
        'ఒక్కో షేర్ ఖర్చు',
    'Held from':
        'ఏ తేదీ నుంచి',
    'Long-term if sold from':
        'ఈ తేదీ నుంచి అమ్మితే దీర్ఘకాలికం',
    'Original shares':
        'అసలు షేర్లు',
    'Original shares, after the demerger':
        'అసలు షేర్లు, డీమర్జర్ తర్వాత',
    'Bonus shares':
        'బోనస్ షేర్లు',
    'Rights shares':
        'రైట్స్ షేర్లు',
    'Rights entitlement sold':
        'అమ్మిన రైట్స్ హక్కు',
    'New company’s shares':
        'కొత్త కంపెనీ షేర్లు',
    'New shares':
        'కొత్త షేర్లు',
    'Cost of the bonus shares':
        'బోనస్ షేర్ల ఖర్చు',
    'Nil (section 90(6)(d))':
        'సున్నా (సెక్షన్ 90(6)(d))',
    'Cost of the rights shares':
        'రైట్స్ షేర్ల ఖర్చు',
    'Cost of the rights entitlement':
        'రైట్స్ హక్కు ఖర్చు',
    'Nil (section 90(6)(b))':
        'సున్నా (సెక్షన్ 90(6)(b))',
    'New company’s share of the cost':
        'కొత్త కంపెనీ వాటా ఖర్చు',
    'Left with the original shares':
        'అసలు షేర్లకు మిగిలిన ఖర్చు',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'రైట్స్ హక్కును 12 నెలల నియమానికి లిస్టెడ్\u200cగా పరిగణిస్తారా అనేది ఇక్కడ తేల్చలేదు. చాలా హక్కులు ఆఫర్ తర్వాత కొన్ని వారాల్లోనే అమ్ముడవుతాయి, అది రెండు విధాలా స్వల్పకాలికమే.',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'మా అవగాహన ప్రకారం కొత్త కంపెనీ భారతీయ కంపెనీ అయితేనే దాని షేర్లు మీ కొనుగోలు తేదీని ఉంచుకుంటాయి (సెక్షన్ 2(101)). నెట్\u200cవర్త్ అంటే డీమర్జర్\u200cకు ముందు కంపెనీ పుస్తకాల్లోని చెల్లించిన షేర్ మూలధనం, సాధారణ రిజర్వులు (సెక్షన్ 73(2)(c)). కంపెనీ ప్రచురించిన అంకెలనే వాడండి.',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'షేర్ భిన్నాలను వదిలేశాం; కంపెనీలు సాధారణంగా వాటికి నగదు ఇస్తాయి. మీ డీమ్యాట్ ఖాతాలో షేర్ల సంఖ్య సరిచూడండి.',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 ఫిబ్రవరి 2018 కంటే ముందు కొన్న లిస్టెడ్ షేర్లు, లేదా అంతకు ముందు కేటాయించిన బోనస్ షేర్లు, ఎక్కువ ఖర్చు తీసుకోవచ్చు: 31 జనవరి 2018 నాటి ధర (సెక్షన్ 90(7)). షేర్ క్యాపిటల్ గెయిన్స్ కాలిక్యులేటర్ దాన్ని లెక్కిస్తుంది.',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 ఏప్రిల్ 2001 కంటే ముందు నుంచి ఉన్న షేర్లకు ఖర్చుకు బదులు 1 ఏప్రిల్ 2001 నాటి విలువ తీసుకోవచ్చు (సెక్షన్ 90(9)(a)).',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'సమాచారం, సలహా కాదు. అసలు ఖర్చు, తేదీలను కంపెనీ నోటీసు, మీ కాంట్రాక్ట్ నోట్\u200cలు నిర్ణయిస్తాయి. షేర్లు రావడం అమ్మకం కాదు: ఖర్చు, తేదీ అమ్మినప్పుడు ఉపయోగపడతాయి.',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 బోనస్ షేర్లు, $4సున్నా$5 ఖర్చుతో'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 రైట్స్ షేర్లు, ఖర్చు $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'అమ్మిన రైట్స్ హక్కు: ఖర్చు $1సున్నా$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'మీ ఖర్చులో $1$2$3 కొత్త కంపెనీ షేర్లకు వెళ్తుంది'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'మీ బోనస్ షేర్లు $1 నుంచి లెక్కిస్తారు, అది కేటాయింపు తేదీ (సెక్షన్ 2(101)). అసలు షేర్లు తమ ఖర్చు, తేదీని ఉంచుకుంటాయి.'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'మీ రైట్స్ షేర్లు $1 నుంచి లెక్కిస్తారు, అది కేటాయింపు తేదీ (సెక్షన్ 2(101)). అసలు షేర్లు తమ ఖర్చు, తేదీని ఉంచుకుంటాయి.'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'హక్కుకు వచ్చిన మొత్తం ధర, అమ్మకం ఖర్చులు తీసేసి, లాభం. ఇది $1 నుంచి లెక్కిస్తారు, అది ఆఫర్ తేదీ (సెక్షన్ 2(101)).'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'రెండు లాట్\u200cలూ $1 నుంచి లెక్కిస్తారు, మీరు అసలు షేర్లు కొన్న తేదీ (సెక్షన్ 2(101)). రెండింటి ఖర్చు కలిపి మీరు చెల్లించిన $2.'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, పూర్తి షేర్లు మాత్రమే'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (సెక్షన్ 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (సెక్షన్ 73, పట్టిక: క్రమ సంఖ్య 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (సెక్షన్ 73, పట్టిక: క్రమ సంఖ్య 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (క్రమ సంఖ్య 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'కంపెనీ ఇచ్చిన శాతం నమోదు చేయండి, $1 కంటే ఎక్కువ, $2 వరకు.'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 షేర్లు, ఖర్చు $2, $3 నుంచి'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
