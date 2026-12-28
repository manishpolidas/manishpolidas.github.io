"""Telugu page te/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.te.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="అంచనా పన్ను (presumptive tax) కాలిక్యులేటర్",
    title=f"అంచనా పన్ను కాలిక్యులేటర్: 44AD, 44ADA, 44AE, తెలుగులో, {Y} | {C.SITE_NAME}",
    desc="చిన్న వ్యాపారం, వృత్తి లేదా సరుకు వాహనాల రసీదులు నమోదు చేయండి: 44AD, 44ADA లేదా 44AE కింద అంచనా లాభం, రెండు విధానాల్లో పన్ను, నిజమైన లాభంతో పోలిక.",
    blurb="44AD, 44ADA లేదా 44AE కింద అంచనా లాభం, రెండు విధానాల్లో పన్ను.",
    h1="అంచనా పన్ను (presumptive tax) కాలిక్యులేటర్",
    lede="చిన్న వ్యాపారులు, జాబితాలోని వృత్తి నిపుణులు, 10 వరకు సరుకు వాహనాల యజమానులు ఖాతా పుస్తకాలు నిర్వహించకుండా తమ రసీదుల్లో నిర్ణీత భాగంపై పన్ను "
         "కట్టవచ్చు. మీ రసీదులు నమోదు చేసి, చట్టం ఎంత లాభం అనుకుంటుందో, రెండు విధానాల్లో మీ పన్ను ఎంతో, "
         "నిజమైన లాభం ప్రకటిస్తే పన్ను తక్కువవుతుందో లేదో చూడండి.",
    small=f"ఒక వ్యక్తికి (individual), పన్ను సంవత్సరం {Y} రసీదులతో. వ్యాపార నష్టాన్ని జీతం నుంచి తీసివేయలేదు. " + SHORT,
    secs=[("అంచనా పన్ను ఎలా పనిచేస్తుంది", [
        "ఖాతా పుస్తకాల నుంచి లాభం లెక్కించకుండా, రసీదుల్లో నిర్ణీత భాగాన్ని లాభంగా ప్రకటిస్తారు: వ్యాపారంలో 6% లేదా 8%, వృత్తిలో 50%, "
        "లేదా ప్రతి సరుకు వాహనానికి నెలకు నిర్ణీత మొత్తం. ఖర్చులు, తరుగుదల (depreciation) ముందే లెక్కలో ఉన్నాయి.",
        "వ్యాపారం: బ్యాంక్, UPI లేదా కార్డ్ ద్వారా వచ్చిన మొత్తంలో 6%, మిగతా (నగదు) లో 8%. పరిమితి ₹2 కోట్లు, నగదు 5% లేదా తక్కువైతే ₹3 కోట్లు.",
        "వృత్తి (డాక్టర్లు, లాయర్లు, ఇంజనీర్లు, ఆర్కిటెక్ట్‌లు, అకౌంటెంట్లు మొదలైనవారు): రసీదుల్లో 50%. పరిమితి ₹50 లక్షలు, నగదు 5% లేదా తక్కువైతే ₹75 లక్షలు.",
        "సరుకు వాహనాలు: 12,000 కిలోలకు మించిన వాహనానికి ప్రతి టన్నుకు నెలకు ₹1,000, మిగతా ప్రతి వాహనానికి నెలకు ₹7,500. సంవత్సరంలో ఎప్పుడూ 10 కి మించకూడదు.",
        "ఈ లాభం మీ జీతం, ఇతర ఆదాయంలో కలిసి స్లాబ్ రేట్లపై పన్ను పడుతుంది. ఆదాయపు పన్ను చట్టం, 2025 లో మూడు పథకాలూ ఇప్పుడు సెక్షన్ 58 లో ఉన్నాయి."]),
          ("గుర్తుంచుకోండి", [
        "వ్యాపారం లేదా వృత్తిపై అంచనా పన్ను ఉన్నవారు మొత్తం ముందస్తు పన్నును 15 మార్చి 2027 లోగా ఒకేసారి కట్టవచ్చు; సరుకు వాహనాలు ఉన్నవారు నాలుగు వాయిదాల్లో కడతారు.",
        "అంచనా లాభం కంటే తక్కువ ప్రకటించి, మొత్తం ఆదాయం ప్రాథమిక మినహాయింపు దాటితే, ఖాతా పుస్తకాలు, పన్ను ఆడిట్ (tax audit) తప్పనిసరి (సెక్షన్ 58(3)).",
        "వ్యాపార ఆదాయం ఉంటే, సమయానికి ఫైల్ చేసిన రిటర్న్‌లో పాతది ఎంచుకోకపోతే మీరు కొత్త విధానంలోనే ఉంటారు; కొత్తదానికి తిరిగి రావడం ఒక్కసారే కుదురుతుంది.",
        "ప్రవాసులు (non-resident) వ్యాపార, వృత్తి పథకాలు వాడలేరు; LLP లు, కంపెనీలు కూడా వాడలేవు."])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "అంచనా లాభం", "your actual profit": "మీ నిజమైన లాభం",
    "not change your tax": "మీ పన్ను మారదు", "5% or less": "5% లేదా తక్కువ", "more than 5%": "5% కంటే ఎక్కువ",
    "business": "వ్యాపారం", "profession": "వృత్తి", "goods vehicles": "సరుకు వాహనాలు", ", salary": ", జీతం", ", other income": ", ఇతర ఆదాయం",
}

E = {
    # shared by the three pages
    "Tax with cess": "సెస్‌తో పన్ను", "new regime": "కొత్త విధానం", "old regime": "పాత విధానం",
    "Step": "దశ", "How": "ఎలా", "Share": "వాటా", "All of it": "మొత్తం", "Advance tax": "ముందస్తు పన్ను",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "మీ పని", "What you do": "మీరు ఏం చేస్తారు",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "వృత్తి: డాక్టర్లు, లాయర్లు, ఇంజనీర్లు, ఆర్కిటెక్ట్‌లు, అకౌంటెంట్లు, టెక్నికల్ కన్సల్టెంట్‌లు, ఇంటీరియర్ డెకరేటర్లు, IT నిపుణులు, సినీ కళాకారులు, కంపెనీ సెక్రటరీలు",
    "Business": "వ్యాపారం", "Profession": "వృత్తి", "Vehicles": "వాహనాలు",
    "Receipts for tax year 2026-27": "పన్ను సంవత్సరం 2026-27 రసీదులు",
    "Received by bank, UPI or card": "బ్యాంక్, UPI లేదా కార్డ్ ద్వారా వచ్చినవి",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "బ్యాంక్ బదిలీలు, UPI, కార్డులు, అకౌంట్-పేయీ చెక్కులు, సంవత్సరంలో లేదా రిటర్న్ గడువు తేదీలోగా వచ్చినవి",
    "Received in cash": "నగదుగా వచ్చినవి",
    "Cash, and cheques or drafts that aren’t account payee": "నగదు, అకౌంట్-పేయీ కాని చెక్కులు లేదా డ్రాఫ్ట్‌లు",
    "Your goods vehicles": "మీ సరుకు వాహనాలు",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "మీకు సొంతమైన, అద్దెకిచ్చే లేదా లీజుకిచ్చే ట్రక్కులు, టెంపోలు, ఇతర సరుకు వాహనాలు. టాక్సీలు, బస్సులు కాదు.",
    "Vehicle": "వాహనం", "Type": "రకం", "Weight": "బరువు", "Profit taken": "తీసుకున్న లాభం",
    "Gross vehicle weight on the registration certificate": "రిజిస్ట్రేషన్ సర్టిఫికెట్‌లోని స్థూల వాహన బరువు",
    "Over 12,000 kg": "12,000 కిలోలకు పైన", "12,000 kg or less": "12,000 కిలోలు లేదా తక్కువ",
    "Gross vehicle weight in tonnes": "టన్నుల్లో స్థూల వాహన బరువు",
    "Heavy vehicles only, for example 16.2": "భారీ వాహనాలకు మాత్రమే, ఉదాహరణకు 16.2",
    "Months you owned it in 2026-27": "2026-27 లో అది మీ దగ్గర ఉన్న నెలలు",
    "A part of a month counts as a whole month": "నెలలో కొంత భాగం కూడా పూర్తి నెలగా లెక్క",
    "Add a vehicle": "వాహనం చేర్చండి",
    "Your actual profit": "మీ నిజమైన లాభం",
    "Profit from your books, if you keep them": "మీ పుస్తకాల నుంచి లాభం, మీరు నిర్వహిస్తుంటే",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "రసీదులు మైనస్ నిజమైన వ్యాపార ఖర్చులు. నష్టం అయితే మైనస్ సంఖ్య. తెలియకపోతే ఖాళీగా వదలండి",
    "Your other income, deductions and tax paid": "మీ ఇతర ఆదాయం, మినహాయింపులు, కట్టిన పన్ను",
    "Salary for the year": "సంవత్సర జీతం",
    "Gross salary, before the standard deduction": "స్థూల జీతం, స్టాండర్డ్ డిడక్షన్‌కు ముందు",
    "Interest, rent after its 30% deduction, and the rest": "వడ్డీ, 30% మినహాయింపు తర్వాత అద్దె మొదలైనవి",
    "Deductions, old regime only": "మినహాయింపులు, పాత విధానంలో మాత్రమే",
    "80C, 80D and the rest": "80C, 80D మొదలైనవి",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D మొదలైనవి (ఇప్పుడు సెక్షన్లు 123 నుంచి 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "ఇప్పటికే కట్టిన TDS, ముందస్తు పన్ను",
    "From your AIS or Form 26AS": "మీ AIS లేదా Form 26AS నుంచి",
    "Do you need a tax audit?": "మీకు పన్ను ఆడిట్ అవసరమా?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "ప్రతి సరుకు వాహనాన్ని చేర్చండి: దాని రకం, బరువు, 2026-27 లో అది మీ దగ్గర ఉన్న నెలలు.",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 మీ టర్నోవర్ నమోదు చేయండి: బ్యాంక్, UPI లేదా కార్డ్ ద్వారా, నగదుగా వచ్చినవి.",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 మీ ఫీజులు నమోదు చేయండి: బ్యాంక్, UPI లేదా కార్డ్ ద్వారా, నగదుగా వచ్చినవి.",
    "Limit for presumptive tax": "అంచనా పన్ను: పరిమితి", "Presumptive profit": "తీసుకున్న లాభం", "No turnover limit for goods vehicles": "సరుకు వాహనాలకు టర్నోవర్ పరిమితి లేదు",
    "Up to 12 tonnes": "12 టన్నుల వరకు", "Up to 10 vehicles at any time.": "ఎప్పుడైనా 10 వాహనాల వరకు.",
    "Not a heavy vehicle.": "భారీ వాహనం కాదు.",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 టన్నులు లేదా తక్కువ స్థూల బరువున్న వాహనాన్ని నెలకు ₹7,500 గా తీసుకుంటారు, కాబట్టి అదే వాడాం.",
    "A year has 12 months, so months above 12 are left out.": "సంవత్సరంలో 12 నెలలే, కాబట్టి 12 దాటిన నెలలను వదిలేశాం.",
    "Turnover": "టర్నోవర్", "Gross receipts": "స్థూల రసీదులు",
    "6% of what came in by bank, UPI or card": "బ్యాంక్, UPI లేదా కార్డ్ ద్వారా వచ్చినదానిలో 6%",
    "8% of what came in cash": "నగదుగా వచ్చినదానిలో 8%", "The two added together": "రెండూ కలిపి",
    "Presumptive tax isn’t open to you": "అంచనా పన్ను మీకు వర్తించదు",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "వ్యాపారం లేదా వృత్తి పథకాలు నివాసులకు మాత్రమే; ప్రవాసులు పుస్తకాల ప్రకారం నిజమైన లాభంపై పన్ను కడతారు.",
    "Keep books instead.": "బదులుగా పుస్తకాలు నిర్వహించండి.",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "మీ లాభం మీ ఖాతాలు చూపించేదే. మీకు పన్ను ఆడిట్ కూడా అవసరమా అని CA తో సరిచూసుకోండి.",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "మీ లాభం మీ ఖాతాలు చూపించేదే. మీ టర్నోవర్ ₹1 కోటి దాటితే, లేదా నగదు రసీదులు, నగదు చెల్లింపులు ఒక్కొక్కటి 5% లేదా తక్కువైతే ₹10 కోట్లు దాటితే, పన్ను ఆడిట్ అవసరం: పన్ను ఆడిట్ చెకర్‌తో చూడండి."
        "",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "మీ లాభం మీ ఖాతాలు చూపించేదే, ₹50 లక్షలకు మించిన రసీదులతో మీకు పన్ను ఆడిట్ అవసరం.",
    "Enter your actual profit to see the tax on it.": "నిజమైన లాభంపై పన్ను చూడటానికి దాన్ని నమోదు చేయండి.",
    "TDS and advance tax paid": "కట్టిన TDS, ముందస్తు పన్ను", "Advance tax still to pay": "ఇంకా కట్టాల్సిన ముందస్తు పన్ను",
    "Tax still to pay, no advance tax needed": "ఇంకా కట్టాల్సిన పన్ను, ముందస్తు పన్ను అవసరం లేదు",
    "Less TDS and advance tax paid": "తీసివేయండి: కట్టిన TDS, ముందస్తు పన్ను",
    "Advance tax to pay": "కట్టాల్సిన ముందస్తు పన్ను", "Left to pay with your return": "రిటర్న్‌తో కట్టాల్సిన మిగతాది",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "అంచనా పన్నుపై 15 మార్చి 2027 లోగా కట్టాల్సి ఉంది; తక్కువ కడితే వడ్డీ పడవచ్చు",
    "All by 15 March 2027 on presumptive tax": "అంచనా పన్నుపై మొత్తం 15 మార్చి 2027 లోగా",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 జూన్, సెప్టెంబర్, డిసెంబర్, మార్చి లోగా 15%, 45%, 75%, 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 లోపు, కాబట్టి ముందస్తు పన్ను లేదు",
    "TDS is more than the tax": "TDS పన్ను కంటే ఎక్కువ",
    "The old regime costs less.": "పాత విధానంలో ఖర్చు తక్కువ.",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "వ్యాపార ఆదాయం ఉంటే, గడువు తేదీలోగా ఫైల్ చేసిన రిటర్న్‌లో పాత విధానం ఎంచుకోకపోతే మీరు కొత్త విధానంలోనే ఉంటారు (పాత నియమాల్లో Form 10-IEA; ఇప్పుడు ఎంపిక రిటర్న్‌లోనే చేస్తారు), కొత్త విధానానికి ఒక్కసారే తిరిగి రాగలరు."
        "",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "ఆలస్యంగా కట్టిన ముందస్తు పన్నుకు 1% వడ్డీ పడుతుంది; 31 మార్చి తర్వాత మీరు కట్టే వరకు నెలకు 1% పడుతుంది.",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "వాహనం $1"),
    (r"^Vehicle (\d+), heavy$", "వాహనం $1, భారీ"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "వాహనం $1, భారీ, $2 టన్నులు"),
    (r"^Vehicle (\d+), not heavy$", "వాహనం $1, భారీ కాదు"),
    (r"^([\d.]+) tonnes$", "$1 టన్నులు"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 టన్నులు × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "వాహనం $1 $2 లో ఎన్ని నెలలు మీ దగ్గర ఉందో నమోదు చేయండి."),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "వాహనం $1 స్థూల బరువు టన్నుల్లో నమోదు చేయండి."),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "సంవత్సరంలో ప్రతి సమయంలోనూ 10 లేదా తక్కువ వాహనాలు ఉన్నవారికే ఈ పథకం. ఎప్పుడూ ఒకేసారి 10 కి మించి లేకపోతే ఈ $1 వాహనాలు సరే."),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "మీరు $1 సరుకు వాహనాలు నమోదు చేశారు. సంవత్సరంలో ఎప్పుడైనా 10 లేదా తక్కువ వాహనాలు ఉన్నవారికే ఈ పథకం, కాబట్టి ఒకేసారి 10 కి మించి ఉంటే ఇది వర్తించదు."),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "ఇందులో నగదు $1, $2, కాబట్టి పరిమితి $3"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 లో 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "మీ టర్నోవర్ $1, ఇది $2 పరిమితి కంటే ఎక్కువ."),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "మీ టర్నోవర్ $1, ఇది $2 పరిమితి కంటే ఎక్కువ; 5% కంటే ఎక్కువ నగదుగా వచ్చినందున ఈ పరిమితి వర్తిస్తుంది."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "మీ రసీదులు $1, ఇవి $2 పరిమితి కంటే ఎక్కువ."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "మీ రసీదులు $1, ఇవి $2 పరిమితి కంటే ఎక్కువ; 5% కంటే ఎక్కువ నగదుగా వచ్చినందున ఈ పరిమితి వర్తిస్తుంది."),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 కి అంచనా పన్ను (presumptive tax) నాకు వర్తించదు."),
    (r"^Your tax: <em>" + A + r"</em>$", "మీ పన్ను: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "మీ పన్ను: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2 పై, $3 విధానంలో, ఇది $5 విధానం కంటే $4 తక్కువ."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2 పై, రెండు విధానాల్లోనూ సమానం."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2 పై. ఏ విధానంలోనూ పన్ను లేదు."),
    (r"^Tax, (new|old) regime$", "పన్ను, $1 విధానం"),
    (r"^Tax in the (new|old) regime$", "$1 విధానంలో పన్ను"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "మీ $1 లాభం$2$3, స్లాబ్ రేట్లపై"),
    (r"^Your books show less: " + A + r"\.$", "మీ ఖాతాలు తక్కువ చూపిస్తున్నాయి: $1."),
    (r"^cut your tax by " + A + r"$", "మీ పన్ను $1 తగ్గుతుంది"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "మీరు ఖాతా పుస్తకాలు నిర్వహించి పన్ను ఆడిట్ (tax audit) చేయించాల్సి ఉంటుంది, ఎందుకంటే మీ మొత్తం ఆదాయం $1, ఇది $2 ప్రాథమిక మినహాయింపు కంటే ఎక్కువ (సెక్షన్ 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "మీరు ఖాతా పుస్తకాలు నిర్వహించాల్సి ఉంటుంది; ఆడిట్ అవసరం లేదు, ఎందుకంటే మీ మొత్తం ఆదాయం $1 ప్రాథమిక మినహాయింపు లోపే ఉంది"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 కి బదులు దీన్ని ప్రకటిస్తే $2, కానీ $3. గత ఐదేళ్లలో ఏ సంవత్సరమైనా ఈ పథకం వాడి ఉంటే, తర్వాతి ఐదేళ్లు కూడా దీన్ని వాడలేరు."),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 కి బదులు దీన్ని ప్రకటిస్తే $2, కానీ $3."),
    (r"^Your books show more: " + A + r"\.$", "మీ ఖాతాలు ఎక్కువ చూపిస్తున్నాయి: $1."),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "మీరు నిజంగా ఎంత సంపాదించినా పథకం $1 ను మీ లాభంగా తీసుకుంటుంది; మీరు కావాలంటే ఎక్కువ ప్రకటించవచ్చు."),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 లోగా: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 లోగా"),
    (r"^(\d+%) in all$", "మొత్తం $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 లోగా"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "ఆలస్యం: గడువు తేదీ దాటిపోయింది, ఆలస్య రిటర్న్ $1 వరకు వేయవచ్చు, ₹1,000 ఫీజుతో, లేదా ఆదాయం ₹5 లక్షలు దాటితే ₹5,000 తో"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "ఖాతా పుస్తకాలు, ఆడిట్ అవసరం లేదు, మీరు కనీసం $1 ప్రకటిస్తే చాలు. $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "ఖాతా పుస్తకాలు, ఆడిట్ అవసరం లేదు. $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "మీ మొత్తం ఆదాయం $1 వరకు ఉండి, స్వల్పకాలిక మూలధన లాభాలు లేకుండా, రెండు కంటే ఎక్కువ ఇళ్లు లేకుండా, వ్యవసాయ ఆదాయం $2 మించకుండా ఉంటే ITR-4 (సుగం) ఫైల్ చేయండి (మిగతా షరతులను $3ITR ఫారం ఫైండర్$4 సరిచూస్తుంది); లేకపోతే ITR-3, $5."
     ""),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 లక్షలకు మించిన టర్నోవర్: మీకు GST రిజిస్ట్రేషన్ అవసరమా అని $1GST రిజిస్ట్రేషన్ చెకర్$2 తో చూడండి."),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 లక్షలకు మించిన టర్నోవర్: మణిపూర్, మిజోరం, నాగాలాండ్, త్రిపురలో సేవలు అందించే వ్యాపారానికి ₹10 లక్షల నుంచే GST రిజిస్ట్రేషన్ అవసరం; $1GST రిజిస్ట్రేషన్ చెకర్$2 తో చూడండి."),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 కి నా అంచనా లాభం $2. నా ఆదాయపు పన్ను: $4 విధానంలో $3."),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "నా ఆదాయపు పన్ను: $2 విధానంలో $1."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "దుకాణం, వర్తకం, వర్క్‌షాప్, తినుబండారాల బండి లేదా కాంట్రాక్ట్ పని: వ్యాపారం ఎంచుకోండి. మీ సొంత ట్రక్కులు లేదా టెంపోలు: వాహనాలు ఎంచుకోండి.",
})
