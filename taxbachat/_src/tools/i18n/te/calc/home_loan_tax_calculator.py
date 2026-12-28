"""Telugu page te/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.te.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "పాత విధానంలో "

PAGE = dict(
    name="గృహ రుణం (home loan) పన్ను కాలిక్యులేటర్",
    title=f"గృహ రుణం పన్ను కాలిక్యులేటర్: వడ్డీ, అసలు, 80EE, 80EEA, తెలుగులో, {Y} | {C.SITE_NAME}",
    desc="రుణదాత సర్టిఫికెట్ నుంచి వడ్డీ, అసలు నమోదు చేయండి: గృహ రుణంతో రెండు విధానాల్లో ఎంత పన్ను ఆదా, సొంత ఇల్లు లేదా అద్దెకిచ్చిన ఇల్లు, ఒంటరిగా లేదా సహ-యజమానితో.",
    blurb="గృహ రుణంతో రెండు విధానాల్లో ఎంత పన్ను ఆదా: వడ్డీ, అసలు, అద్దెకిచ్చిన ఇల్లు, ఉమ్మడి రుణం.",
    h1="గృహ రుణం (home loan) పన్ను కాలిక్యులేటర్",
    lede="మీ రుణదాత సర్టిఫికెట్ నుంచి ఈ సంవత్సరం వడ్డీ, అసలు నమోదు చేసి, మీ గృహ రుణం ప్రతి విధానంలో ఎంత పన్ను ఆదా చేస్తుందో చూడండి, "
         "మీరు నివసించే ఇంటికైనా, అద్దెకిచ్చిన ఇంటికైనా, ఒంటరిగా లేదా సహ-యజమానితో.",
    small="ఒక ఇల్లు, ఒక రుణం ఉన్నాయని, మీరు వయసు నమోదు చేయకపోతే 60 ఏళ్ల లోపు నివాసి అని, ఇంటి నుంచి వేరే ఆదాయం లేదని అనుకున్నాం. " + SHORT,
    secs=[("ఇది ఎలా పనిచేస్తుంది", [
        "మీరు నివసించే ఇల్లు: పాత విధానంలో సంవత్సరానికి ₹2 లక్షల వరకు వడ్డీని ఇంటి ఆస్తి నష్టంగా మీ ఆదాయం నుంచి తీసివేస్తారు. రుణం మరమ్మతుల కోసం అయితే, "
        "లేదా రుణం తీసుకున్న సంవత్సరం చివరి నుంచి ఐదేళ్ల తర్వాత ఇల్లు పూర్తయితే, పరిమితి ₹30,000. కొత్త విధానంలో ఏమీ రాదు.",
        "అద్దెకిచ్చిన ఇల్లు: అద్దె మైనస్ ఆస్తి పన్ను, మైనస్ 30%, మైనస్ వడ్డీ మొత్తం. రెండు విధానాల్లోనూ వడ్డీ అద్దె నుంచి పూర్తిగా తీసివేస్తారు. నష్టం మిగిలితే పాత "
        "విధానం అందులో ₹2 లక్షల వరకు జీతం నుంచి తీసివేసి, మిగతాది 8 ఏళ్లు ముందుకు తీసుకెళ్తుంది; కొత్త విధానం దాన్ని లెక్కించదు.",
        "అసలు, స్టాంప్ డ్యూటీ: పాత విధానంలో 80C కింద, మీ EPF, PPF, బీమాతో పాటు అదే ₹1.5 లక్షల్లో. ఈ కాలిక్యులేటర్ ఇల్లు పూర్తయిన సంవత్సరం నుంచి అసలును లెక్కిస్తుంది.",
        "స్వాధీనానికి ముందు వడ్డీ: ఇల్లు పూర్తయిన సంవత్సరం నుంచి ఐదు సమాన భాగాలుగా తీసివేస్తారు. మీరు నివసించే ఇంటికి ఇది అదే ₹2 లక్షల పరిమితిలో ఉంటుంది.",
        "ఉమ్మడి రుణం: సహ-రుణగ్రహీత కూడా అయిన ప్రతి సహ-యజమాని వడ్డీ, అసలులో తన వాటాను క్లెయిమ్ చేస్తారు, తమ సొంత ₹2 లక్షలు, ₹1.5 లక్షల పరిమితులతో."]),
          ("చట్టం ఇప్పుడు ఎక్కడ ఉంది", [
        "వడ్డీ: 1961 చట్టంలోని సెక్షన్ 24(b) ఇప్పుడు ఆదాయపు పన్ను చట్టం, 2025 లోని సెక్షన్ 22. నష్టం సర్దుబాటు, ముందుకు తీసుకెళ్లడం: సెక్షన్లు 109, 110.",
        "కొత్త విధానం: సెక్షన్ 202 (పాత 115BAC) మీరు నివసించే ఇంటి వడ్డీని, ఇంటి ఆస్తి నష్టాన్ని లెక్కించదు.",
        "అసలు, స్టాంప్ డ్యూటీ: 80C ఇప్పుడు సెక్షన్ 123. 80EE, 80EEA ఇప్పుడు సెక్షన్లు 130, 131, పాత తేదీలు, పరిమితులతోనే."])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        " (రుణం మరమ్మతుల కోసం, లేదా రుణం తీసుకున్న సంవత్సరం నుంచి ఐదేళ్ల తర్వాత ఇల్లు పూర్తయింది కాబట్టి)",
    ", after 80EE or 80EEA": ", 80EE లేదా 80EEA తర్వాత", ", inside the same cap": ", అదే పరిమితిలో",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "మీ గృహ రుణం", "The home": "ఇల్లు",
    "I live in it, or it’s empty": "నేను అందులో ఉంటాను, లేదా ఖాళీగా ఉంది", "It’s let out": "అద్దెకు ఇచ్చాను",
    "Interest this year": "ఈ సంవత్సరం వడ్డీ",
    "From your lender’s certificate, for the whole loan": "మీ రుణదాత సర్టిఫికెట్ నుంచి, మొత్తం రుణానికి",
    "Principal repaid this year": "ఈ సంవత్సరం తిరిగి కట్టిన అసలు",
    "Your share of the loan and home, %": "రుణం, ఇంటిలో మీ వాటా, %",
    "For a joint loan with a co-owner; blank for 100%": "సహ-యజమానితో ఉమ్మడి రుణం అయితే; 100% అయితే ఖాళీగా వదలండి",
    "Rent you receive a year": "సంవత్సరానికి మీకు వచ్చే అద్దె", "Your whole home’s rent": "మీ ఇల్లు మొత్తం అద్దె",
    "Property tax you pay a year": "సంవత్సరానికి మీరు కట్టే ఆస్తి పన్ను",
    "The loan was to": "రుణం దేనికి", "Buy or build": "కొనడానికి లేదా కట్టడానికి", "Repair or renovate": "మరమ్మతు లేదా పునరుద్ధరణకు",
    "Bought under construction, first-home deductions, stamp duty": "నిర్మాణంలో ఉండగా కొన్నది, మొదటి ఇంటి మినహాయింపులు, స్టాంప్ డ్యూటీ",
    "When you got possession": "మీకు స్వాధీనం ఎప్పుడు వచ్చింది", "Or when building was completed": "లేదా నిర్మాణం ఎప్పుడు పూర్తయింది",
    "Before April 2022, or none": "ఏప్రిల్ 2022 కి ముందు, లేదా లేదు", "2026-27, this year": "2026-27, ఈ సంవత్సరం",
    "Not finished yet": "ఇంకా పూర్తి కాలేదు",
    "Interest paid before that year, in total": "ఆ సంవత్సరానికి ముందు కట్టిన వడ్డీ, మొత్తం",
    "Before possession; it comes off in five parts": "స్వాధీనానికి ముందు; ఇది ఐదు భాగాలుగా తీసివేస్తారు",
    "Finished more than five years after the year you borrowed": "రుణం తీసుకున్న సంవత్సరం నుంచి ఐదేళ్ల తర్వాత పూర్తయింది",
    "The limit for a home you live in drops to ₹30,000": "మీరు నివసించే ఇంటి పరిమితి ₹30,000 కి తగ్గుతుంది",
    "Extra deduction for a first home": "మొదటి ఇంటికి అదనపు మినహాయింపు",
    "Only if the loan and home meet its conditions": "రుణం, ఇల్లు దాని షరతులకు సరిపోతేనే",
    "No, or not sure": "లేదు, లేదా ఖచ్చితంగా తెలియదు",
    "80EE: loan sanctioned in 2016-17": "80EE: 2016-17 లో మంజూరైన రుణం",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: ఏప్రిల్ 2019 నుంచి మార్చి 2022 మధ్య మంజూరైన రుణం",
    "Stamp duty and registration paid this year": "ఈ సంవత్సరం కట్టిన స్టాంప్ డ్యూటీ, రిజిస్ట్రేషన్",
    "For 80C, in the year you bought": "80C కోసం, మీరు కొన్న సంవత్సరంలో",
    "Tax-free HRA you claim": "మీరు క్లెయిమ్ చేసే పన్ను లేని HRA",
    "Old regime only; work it out with the HRA calculator": "పాత విధానంలో మాత్రమే; HRA కాలిక్యులేటర్‌తో లెక్కించండి",
    "Interest and the like": "వడ్డీ లాంటివి", "Your other old-regime deductions": "మీ ఇతర పాత-విధానం మినహాయింపులు",
    "Your own EPF a year": "సంవత్సరానికి మీ సొంత EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "ఇది ₹1.5 లక్షల 80C పరిమితిని అసలుతో పంచుకుంటుంది",
    "Other 80C: PPF, ELSS, insurance, school fees": "ఇతర 80C: PPF, ELSS, బీమా, స్కూల్ ఫీజు",
    "Other deductions: 80D, NPS and the like": "ఇతర మినహాయింపులు: 80D, NPS లాంటివి",
    "Prepay the loan or not?": "రుణం ముందుగా తీర్చాలా వద్దా?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "మీ వాటా 0% కంటే ఎక్కువ, గరిష్ఠంగా 100% ఉండాలి.",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "మీ రుణదాత సర్టిఫికెట్ నుంచి ఈ సంవత్సరం మీరు కట్టే వడ్డీ, అసలు నమోదు చేయండి.",
    "The property tax is more than the rent. Check the two figures.": "ఆస్తి పన్ను అద్దె కంటే ఎక్కువ. రెండు అంకెలు సరిచూడండి.",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "ఇల్లు పూర్తయ్యే వరకు తీసివేయడానికి ఏమీ లేదు: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "ఇల్లు పూర్తయ్యే వరకు తీసివేయడానికి ఏమీ లేదు: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "స్వాధీనానికి ముందు కట్టే వడ్డీని ఇల్లు పూర్తయిన సంవత్సరం నుంచి ఐదు సమాన భాగాలుగా తీసివేస్తారు, ఈ కాలిక్యులేటర్ 80C కోసం అసలును కూడా అప్పటి నుంచే లెక్కిస్తుంది.",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "దాంతో ఎంత పన్ను ఆదా అవుతుందో, ఏ విధానం చౌకో చూడటానికి మీ జీతం లేదా ఇతర ఆదాయం చేర్చండి.",
    "Keep every interest certificate.": "ప్రతి వడ్డీ సర్టిఫికెట్ జాగ్రత్తగా ఉంచుకోండి.",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "పూర్తయిన సంవత్సరానికి ముందు 31 మార్చి వరకు కట్టిన వడ్డీ కలపండి; అప్పటి నుంచి ఐదేళ్ల పాటు ప్రతి సంవత్సరం అందులో ఐదో వంతు తీసివేస్తారు.",
    "The new regime can’t use the loss.": "కొత్త విధానం ఈ నష్టాన్ని వాడుకోలేదు.",
    "The new regime is still cheaper.": "అయినా కొత్త విధానమే చౌక.",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "మీరు HRA కూడా క్లెయిమ్ చేస్తున్నారు: మీరు అద్దె ఇంట్లో ఉంటేనే అది కుదురుతుంది, ఉదాహరణకు మీ సొంత ఇల్లు వేరే నగరంలో ఉంటే లేదా ఇంకా నిర్మాణంలో ఉంటే.",
    "Your share of the interest": "వడ్డీలో మీ వాటా", "Rent after property tax": "ఆస్తి పన్ను తర్వాత అద్దె",
    "Less 30% for repairs": "మరమ్మతులకు 30% తీసివేయండి", "Interest deducted, old regime": "తీసివేసిన వడ్డీ, పాత విధానం",
    "Interest above the limit": "పరిమితికి మించిన వడ్డీ", "Principal and stamp duty in 80C": "80C లో అసలు, స్టాంప్ డ్యూటీ",
    "Income or loss from the house": "ఇంటి నుంచి ఆదాయం లేదా నష్టం", "Loss carried forward, old regime": "ముందుకు తీసుకెళ్లిన నష్టం, పాత విధానం",
    "Loss lost in the new regime": "కొత్త విధానంలో కోల్పోయిన నష్టం", "Old regime tax": "పాత విధానంలో పన్ను",
    "Your co-owner’s share: interest": "మీ సహ-యజమాని వాటా: వడ్డీ", "Your co-owner’s share: principal": "మీ సహ-యజమాని వాటా: అసలు",
    "Your share": "మీ వాటా", "Rent less property tax": "అద్దె మైనస్ ఆస్తి పన్ను",
    "Less 30% standard deduction": "30% స్టాండర్డ్ డిడక్షన్ తీసివేయండి", "Whatever you spend on repairs": "మరమ్మతులకు మీరు ఎంత ఖర్చు చేసినా",
    "Less interest": "వడ్డీ తీసివేయండి", "In full, in both regimes": "పూర్తిగా, రెండు విధానాల్లోనూ", "Interest": "వడ్డీ",
    "Pre-construction interest": "నిర్మాణానికి ముందు వడ్డీ", "Income from the house": "ఇంటి నుంచి ఆదాయం",
    "Loss from the house, old regime": "ఇంటి నుంచి నష్టం, పాత విధానం", "Negative is a loss": "మైనస్ అంటే నష్టం",
    "Set off against other income, old regime": "ఇతర ఆదాయంతో సర్దుబాటు, పాత విధానం",
    "Carried forward, old regime": "ముందుకు తీసుకెళ్లినది, పాత విధానం",
    "Against house income for up to 8 years": "8 ఏళ్ల వరకు ఇంటి ఆదాయంతో సర్దుబాటు",
    "80C room left": "80C లో మిగిలిన అవకాశం", "Principal and stamp duty used": "వాడిన అసలు, స్టాంప్ డ్యూటీ",
    "Old regime tax without the loan": "రుణం లేకుండా పాత విధానంలో పన్ను",
    "New regime tax without the loan": "రుణం లేకుండా కొత్త విధానంలో పన్ను", "New regime tax with it": "దానితో కొత్త విధానంలో పన్ను",
    "Interest comes off the rent; a loss isn’t set off": "వడ్డీ అద్దె నుంచి తీసివేస్తారు; నష్టం సర్దుబాటు చేయరు",
    "Nothing for a home you live in": "మీరు నివసించే ఇంటికి ఏమీ రాదు", "Saved": "ఆదా",
    "Cheaper regime without the loan minus cheaper regime with it": "రుణం లేకుండా చౌకైన విధానం మైనస్ రుణంతో చౌకైన విధానం",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "పాత విధానం మీరు నివసించే ఇంటిపై వడ్డీ, అసలు, స్టాంప్ డ్యూటీ, 80EE లేదా 80EEA లెక్కిస్తుంది; కొత్త విధానం అద్దెకిచ్చిన ఇంటి వడ్డీని మాత్రమే, దాని అద్దెకు ఎదురుగా లెక్కిస్తుంది.",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "పాత విధానం వాడాలంటే గడువు తేదీలోగా రిటర్న్ ఫైల్ చేయాలి, చాలా మంది జీతగాళ్లకు 31 జూలై.",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE కి 1 ఏప్రిల్ 2016 నుంచి 31 మార్చి 2017 మధ్య మంజూరైన ₹35 లక్షల వరకు రుణం, ₹50 లక్షల వరకు విలువైన ఇల్లు, అప్పుడు వేరే సొంత ఇల్లు లేకపోవడం అవసరం.",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA కి 1 ఏప్రిల్ 2019 నుంచి 31 మార్చి 2022 మధ్య మంజూరైన రుణం, స్టాంప్ డ్యూటీ విలువ ₹45 లక్షల వరకు ఉన్న ఇల్లు, అప్పుడు వేరే సొంత ఇల్లు లేకపోవడం, 80EE కింద క్లెయిమ్ చేయకపోవడం అవసరం.",
    "Interest deducted": "తీసివేసిన వడ్డీ", "Principal in 80C": "80C లో అసలు", "80EE or 80EEA": "80EE లేదా 80EEA",
    "Saved by the loan": "రుణం వల్ల ఆదా", "Loss not used": "వాడని నష్టం", "Principal": "అసలు",
    "Tax without the loan": "రుణం లేకుండా పన్ను", "Tax with the loan": "రుణంతో పన్ను",
    "My home isn’t finished yet, so nothing is deductible this year.": "నా ఇల్లు ఇంకా పూర్తి కాలేదు, కాబట్టి ఈ సంవత్సరం తీసివేయడానికి ఏమీ లేదు.",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "మీరు <em>$1</em> తీసివేయవచ్చు"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "మీరు $1 తీసివేయవచ్చు"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "మీ గృహ రుణం ఈ సంవత్సరం <em>$1</em> పన్ను ఆదా చేస్తుంది"),
    (r"^Your home loan saves " + A + r" in tax this year$", "మీ గృహ రుణం ఈ సంవత్సరం $1 పన్ను ఆదా చేస్తుంది"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "పాత విధానం: $1 (రుణం లేకుండా కంటే $2 తక్కువ). కొత్త విధానం: $3 ($4 తక్కువ). $5 విధానం $6 చౌక."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "పాత విధానం: $1 (రుణం లేకుండా కంటే $2 తక్కువ). కొత్త విధానం: $3 ($4 తక్కువ). $5 విధానం చౌక."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "పాత విధానం: $1 (రుణం లేకుండా కంటే $2 తక్కువ). కొత్త విధానం: $3, ఇందులో మీరు నివసించే ఇంటికి ఏమీ రాదు. $4 విధానం $5 చౌక."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "పాత విధానం: $1 (రుణం లేకుండా కంటే $2 తక్కువ). కొత్త విధానం: $3, ఇందులో మీరు నివసించే ఇంటికి ఏమీ రాదు. $4 విధానం చౌక."),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 వడ్డీకి మినహాయింపు రాదు."),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "పాత విధానంలో మీరు నివసించే ఇంటికి సంవత్సరానికి $1 పరిమితి$2$3. ఇల్లు అద్దెకిస్తే వడ్డీ మొత్తం అద్దెకు ఎదురుగా లెక్కకు వస్తుంది."),
    (r"^" + A + r" of the loss carries forward\.$", "$1 నష్టం ముందుకు వెళ్తుంది."),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "పాత విధానంలో ఇంటి ఆస్తి నష్టంలో ₹2 లక్షలు మాత్రమే ఈ సంవత్సరం మీ ఇతర ఆదాయం నుంచి తీసివేస్తారు; మిగతాది వచ్చే 8 ఏళ్లలో ఇంటి ఆస్తి ఆదాయంతో సర్దుబాటు చేయవచ్చు. "
     "కొత్త విధానంలో $1 నష్టం మొత్తం వృథా అవుతుంది."),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "ఇంటి నుంచి మీ $1 నష్టం కొత్త విధానంలో మీ జీతాన్ని లేదా ఇతర ఆదాయాన్ని తగ్గించలేదు, ముందుకు తీసుకెళ్లలేరు. పాత విధానంలో మొత్తం ఈ సంవత్సరమే తీసివేస్తారు."),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "కొత్త విధానంలో మీరు నివసించే ఇంటికి ఏమీ రాదు, అయినా రుణంతో కూడా పాత విధానంలో $1 ఎక్కువ పన్ను పడుతుంది. "
     "మీ పాత-విధానం మినహాయింపులు దీనికంటే ఎక్కువైతేనే వడ్డీ, అసలు ఉపయోగపడతాయి."),
    (r"^Pre-construction interest, part (\d) of 5$", "నిర్మాణానికి ముందు వడ్డీ, 5 లో భాగం $1"),
    (r"^(80EEA?) on interest above the limit$", "పరిమితికి మించిన వడ్డీపై $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "వడ్డీ $2, అసలు $3 లో $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "మీరు నివసించే ఇంటికి $1 వరకు పరిమితం, పాత విధానంలో మాత్రమే"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5 లో భాగం $2$3"),
    (r"^Up to " + _RS + r" a year$", "సంవత్సరానికి $1 వరకు"),
    (r"^Interest above the limit, up to " + A + r"$", "పరిమితికి మించిన వడ్డీ, $1 వరకు"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 మైనస్ EPF $2, ఇతర 80C $3"),
    (r"^" + A + r" paid$", "$1 కట్టారు"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "రుణగ్రహీత కూడా అయి తమ సొంత డబ్బుతో కట్టే ప్రతి సహ-యజమాని తమ రిటర్న్‌లో తమ వాటా క్లెయిమ్ చేస్తారు, తమ సొంత $1, $2 పరిమితులతో."),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "నా గృహ రుణం ఈ సంవత్సరం నాకు $1 పన్ను ఆదా చేస్తుంది."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; ఇతర ఆదాయం, వయసు కూడా",
    "Joint loan, or a loan for repairs":
        "ఉమ్మడి రుణం, లేదా మరమ్మతుల కోసం రుణం",
    "Can lower what you can claim":
        "మీరు క్లెయిమ్ చేయగలిగేది దీనివల్ల తగ్గవచ్చు",
})
