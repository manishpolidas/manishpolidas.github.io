"""Telugu page te/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.te.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="అద్దె ఆదాయంపై పన్ను కాలిక్యులేటర్",
    title=f"అద్దె ఆదాయంపై పన్ను కాలిక్యులేటర్: 30% మినహాయింపు, వడ్డీ, TDS, తెలుగులో, {Y} | {C.SITE_NAME}",
    desc="అద్దెకిచ్చిన ఇంటి అద్దె, ఖర్చులు నమోదు చేయండి: ఇంటి నుంచి ఆదాయం లేదా నష్టం, 30% మినహాయింపు, ఆస్తి పన్ను, రుణం వడ్డీ, అద్దెదారు TDS, రెండు విధానాల్లో పన్ను.",
    blurb="అద్దెకిచ్చిన ఇంటిపై పన్ను: 30% మినహాయింపు, ఆస్తి పన్ను, రుణం వడ్డీ, నష్టం, సహ-యజమానులు, TDS, రెండు విధానాల్లో.",
    h1="అద్దె ఆదాయంపై పన్ను కాలిక్యులేటర్",
    lede="అద్దెకిచ్చిన ఇంటి అద్దె, దానిపై మీ ఖర్చులు నమోదు చేయండి. ఇంటి ఆస్తి నుంచి ఆదాయం లేదా నష్టం, నష్టంలో ఎంత ఇప్పుడు ఉపయోగపడుతుంది, "
         "మీ అద్దెదారు ఎంత TDS కట్ చేయవచ్చు, పాత, కొత్త విధానాల్లో మీ పన్ను కనిపిస్తాయి.",
    small="అద్దెను ఇంటి ఆస్తి ఆదాయంగా తీసుకున్నాం. ఇల్లు నివాసానికి అని, మీరు తక్కువ నెలలు నమోదు చేయకపోతే పన్ను సంవత్సరమంతా అద్దెకు ఉందని, ఇల్లు మీదే అని, "
          "2% లేదా 10% TDS అద్దెదారు రకంపై ఆధారపడుతుందని అనుకున్నాం. విదేశాల్లో కట్టిన వడ్డీ, ఇంటి వ్యాపార వాడకం, వస్తురూపంలో అద్దె కలపలేదు. " + SHORT,
    secs=[("ఇది ఎలా పనిచేస్తుంది", [
        "వార్షిక విలువ (annual value): ఇంటికి వచ్చే అవకాశం ఉన్న అద్దె, మీకు వచ్చే అద్దెలో ఏది ఎక్కువైతే అది. సంవత్సరంలో కొంత కాలం ఇల్లు ఖాళీగా ఉండి "
        "అద్దె రావాల్సినదానికంటే తక్కువ వస్తే, వచ్చిన అద్దెనే.",
        "ఆస్తి పన్ను తీసివేయండి: సంవత్సరంలో మీరు కట్టిన మున్సిపల్ పన్ను తీసివేస్తారు. అద్దెదారు కట్టిన పన్ను కాదు.",
        "30% తీసివేయండి: మిగిలినదానిలో 30%, మరమ్మతులు, నిర్వహణ కోసం. బిల్లులు అవసరం లేదు.",
        "వడ్డీ తీసివేయండి: ఇంటి రుణం వడ్డీ మొత్తం, పరిమితి లేదు. ఇల్లు పూర్తవక ముందటి వడ్డీ ఐదు భాగాలుగా వస్తుంది.",
        "మిగిలినదానిపై పన్ను: లాభం మీ ఇతర ఆదాయంలో కలుస్తుంది. నష్టం పాత విధానంలో ₹2 లక్షల వరకు తీసివేస్తారు, కొత్త విధానంలో అసలు కాదు."]),
          ("గుర్తుంచుకోండి", [
        "మరమ్మతులు, అద్దె వసూలు, నిర్వహణ ఖర్చులన్నీ 30% లోనే ఉన్నాయి; మరమ్మతులను విడిగా తీసివేయకండి.",
        "TDS కట్ అయినా అద్దె మొత్తం చూపించండి, తర్వాత Form 26AS నుంచి TDS క్రెడిట్ తీసుకోండి.",
        "వ్యక్తి లేదా HUF అద్దెదారు, అద్దె నెలకు ₹50,000 దాటితే 2% కట్ చేస్తారు; కంపెనీ లేదా ఫర్మ్ భవనానికి 10% (సెక్షన్ 393).",
        "కొత్త విధానంలో అద్దె ఇంటి నష్టం మీ జీతంపై పన్నును తగ్గించదు, శాశ్వతంగా పోతుంది. నష్టం పెద్దదైతే రెండు విధానాలను పోల్చండి.",
        "డీడ్‌లో వాటాలు రాసి ఉండి, ప్రతి ఒక్కరూ తమ సొంత డబ్బుతో కట్టి ఉంటే, సహ-యజమానులు ఎవరి వాటా వారు చూపిస్తారు."])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "అద్దె", "Rent you get each month": "ప్రతి నెలా మీకు వచ్చే అద్దె", "From your tenant, before any TDS they cut": "మీ అద్దెదారు నుంచి, వారు TDS కట్ చేయక ముందు",
    "Months the home was let out": "ఇల్లు అద్దెకు ఉన్న నెలలు",
    "Blank means all 12. Fewer means it stood empty for part of the year": "ఖాళీగా వదిలితే 12 నెలలూ. తక్కువైతే సంవత్సరంలో కొంత కాలం ఖాళీగా ఉంది",
    "Rent it could fetch each month": "ప్రతి నెలా వచ్చే అవకాశం ఉన్న అద్దె",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "మీకు వచ్చే అద్దె కంటే ఎక్కువైతేనే, ఉదాహరణకు మార్కెట్ కంటే తక్కువ అద్దె. ఖాళీగా వదిలితే: మీకు వచ్చే అద్దె",
    "Rent you could not recover this year": "ఈ సంవత్సరం వసూలు కాని అద్దె",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "అద్దెదారు ఎప్పటికీ కట్టని, మీరు వసూలు చేయడానికి ప్రయత్నించిన అద్దె. కింద నియమాలు చూడండి",
    "Your share of the home, %": "ఇంటిలో మీ వాటా, %",
    "Co-owners each report their own share. Blank means you own all of it": "సహ-యజమానులు ఎవరి వాటా వారు చూపిస్తారు. ఖాళీగా వదిలితే మొత్తం మీదే",
    "What you pay": "మీరు కట్టేది", "Property tax you paid this year": "ఈ సంవత్సరం మీరు కట్టిన ఆస్తి పన్ను",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "మున్సిపాలిటీకి పన్ను, ఈ పన్ను సంవత్సరంలో మీరు కట్టినది, ఏ సంవత్సరానిదైనా",
    "Home-loan interest for the year": "సంవత్సరానికి గృహ రుణం వడ్డీ",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "ఇల్లు మొత్తానికి; మీ వాటా మేమే లెక్కిస్తాం. అద్దెకిచ్చిన ఇంటికి పరిమితి లేదు",
    "Interest paid before the home was finished": "ఇల్లు పూర్తవక ముందు కట్టిన వడ్డీ",
    "Home finished this year: part 1 of 5": "ఈ సంవత్సరం ఇల్లు పూర్తయింది: 5 లో భాగం 1", "Finished last year: part 2 of 5": "గత సంవత్సరం పూర్తయింది: 5 లో భాగం 2",
    "Finished 2 years ago: part 3 of 5": "2 ఏళ్ల క్రితం పూర్తయింది: 5 లో భాగం 3", "Finished 3 years ago: part 4 of 5": "3 ఏళ్ల క్రితం పూర్తయింది: 5 లో భాగం 4",
    "Finished 4 years ago: part 5 of 5": "4 ఏళ్ల క్రితం పూర్తయింది: 5 లో భాగం 5",
    "It is claimed in five equal parts from the year the home is finished": "ఇల్లు పూర్తయిన సంవత్సరం నుంచి ఐదు సమాన భాగాలుగా క్లెయిమ్ చేస్తారు",
    "Total interest paid before it was finished": "పూర్తవక ముందు కట్టిన మొత్తం వడ్డీ", "All of it, from your lender’s certificates": "మొత్తం, మీ రుణదాత సర్టిఫికెట్ల నుంచి",
    "House property loss brought forward": "ముందుకు తెచ్చిన ఇంటి ఆస్తి నష్టం",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "గత పన్ను సంవత్సరాల నుంచి, 8 ఏళ్ల వరకు; ముందుగా ఈ సంవత్సరం అద్దెతో సర్దుబాటు",
    "Your tenant": "మీ అద్దెదారు", "Who pays you rent": "మీకు అద్దె ఎవరు కడతారు", "An individual or HUF": "వ్యక్తి లేదా HUF",
    "A company, firm or audited business": "కంపెనీ, ఫర్మ్ లేదా ఆడిట్ అయ్యే వ్యాపారం", "Decides the TDS rate, if any": "TDS రేటును (ఉంటే) నిర్ణయిస్తుంది",
    "Your other income, to work out the tax": "పన్ను లెక్కించడానికి మీ ఇతర ఆదాయం", "Other income a year": "సంవత్సరానికి ఇతర ఆదాయం",
    "Old-regime deductions": "పాత-విధానం మినహాయింపులు",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS మొదలైనవి, పాత విధానానికి మాత్రమే",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS మొదలైనవి (ఇప్పుడు సెక్షన్లు 123 నుంచి 154), పాత విధానానికి మాత్రమే",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "ప్రతి నెలా మీకు వచ్చే అద్దె నమోదు చేయండి.",
    "Your share should be more than 0% and at most 100%.": "మీ వాటా 0% కంటే ఎక్కువ, గరిష్ఠంగా 100% ఉండాలి.",
    "Months let out should be between 0 and 12.": "అద్దెకు ఉన్న నెలలు 0 నుంచి 12 మధ్య ఉండాలి.",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "ఇంటి నుంచి మీ ఆదాయం చూడటానికి మీకు వచ్చే నెల అద్దె, లేదా మీరు కట్టే వడ్డీ, ఆస్తి పన్ను నమోదు చేయండి.",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "వసూలు కాని అద్దె, అద్దెకు ఉన్న నెలల అద్దె కంటే ఎక్కువగా ఉంది. రెండు అంకెలు సరిచూడండి.",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "కొత్త విధానంలో నష్టం మీ ఇతర ఆదాయాన్ని తగ్గించలేదు, కాబట్టి అక్కడ మీ పన్ను మారదు.",
    "Vacancy relief.": "ఖాళీ ఉపశమనం.", "The annual value is the higher figure.": "వార్షిక విలువ ఎక్కువ అంకె.",
    "Your tenant should cut tax.": "మీ అద్దెదారు పన్ను కట్ చేయాలి.",
    "Annual value": "వార్షిక విలువ", "Annual value, your share": "వార్షిక విలువ, మీ వాటా",
    "Less property tax you paid": "తీసివేయండి: మీరు కట్టిన ఆస్తి పన్ను", "Less 30% standard deduction": "30% స్టాండర్డ్ డిడక్షన్ తీసివేయండి",
    "Less home-loan interest": "తీసివేయండి: గృహ రుణం వడ్డీ", "Less loss brought forward": "తీసివేయండి: ముందుకు తెచ్చిన నష్టం",
    "Loss from house property": "ఇంటి ఆస్తి నుంచి నష్టం", "Income or loss from house property": "ఇంటి ఆస్తి నుంచి ఆదాయం లేదా నష్టం",
    "Carried forward, old regime": "ముందుకు తీసుకెళ్లినది, పాత విధానం",
    "Earlier loss still to carry forward": "ఇంకా ముందుకు తీసుకెళ్లాల్సిన పాత నష్టం", "New regime tax": "కొత్త విధానంలో పన్ను",
    "TDS your tenant may cut": "మీ అద్దెదారు కట్ చేయగల TDS",
    "Rent for the year": "సంవత్సర అద్దె", "Less rent you couldn’t recover": "తీసివేయండి: వసూలు కాని అద్దె",
    "Left out if the tenant defaulted and you took the steps the rules ask": "అద్దెదారు కట్టకపోయి, నియమాలు చెప్పిన చర్యలు మీరు తీసుకుంటే లెక్కలోకి తీసుకోరు",
    "Rent it could fetch": "వచ్చే అవకాశం ఉన్న అద్దె",
    "Empty part of the year and the rent is lower, so the rent received": "సంవత్సరంలో కొంత కాలం ఖాళీ, అద్దె తక్కువ, కాబట్టి వచ్చిన అద్దె",
    "The higher of the rent it could fetch and the rent received": "వచ్చే అవకాశం ఉన్న అద్దె, వచ్చిన అద్దెలో ఎక్కువది",
    "Your share": "మీ వాటా", "Less property tax paid": "తీసివేయండి: కట్టిన ఆస్తి పన్ను",
    "Tax you paid to the local body in the year": "సంవత్సరంలో స్థానిక సంస్థకు మీరు కట్టిన పన్ను",
    "Tax you paid to the local body in the year, your share": "సంవత్సరంలో స్థానిక సంస్థకు మీరు కట్టిన పన్ను, మీ వాటా",
    "Net annual value": "నికర వార్షిక విలువ", "Less 30%": "30% తీసివేయండి", "A flat allowance for repairs; no bills needed": "మరమ్మతులకు స్థిర మినహాయింపు; బిల్లులు అవసరం లేదు",
    "Less interest": "వడ్డీ తీసివేయండి", "In full for a let-out home": "అద్దెకిచ్చిన ఇంటికి పూర్తిగా", "In full for a let-out home, your share": "అద్దెకిచ్చిన ఇంటికి పూర్తిగా, మీ వాటా",
    "Less pre-construction interest": "తీసివేయండి: నిర్మాణానికి ముందు వడ్డీ",
    "Set off against house property income only": "ఇంటి ఆస్తి ఆదాయంతో మాత్రమే సర్దుబాటు", "A minus sign is a loss": "మైనస్ అంటే నష్టం",
    "Set off this year, old regime": "ఈ సంవత్సరం సర్దుబాటు, పాత విధానం", "Up to ₹2 lakh against other income (section 109)": "ఇతర ఆదాయంతో ₹2 లక్షల వరకు (సెక్షన్ 109)",
    "Carried forward": "ముందుకు తీసుకెళ్లినది", "Up to 8 years, against house property income (section 110)": "8 ఏళ్ల వరకు, ఇంటి ఆస్తి ఆదాయంతో (సెక్షన్ 110)",
    "Old regime tax without the house": "ఇల్లు లేకుండా పాత విధానంలో పన్ను", "New regime tax without the house": "ఇల్లు లేకుండా కొత్త విధానంలో పన్ను",
    "A loss can’t reduce other income": "నష్టం ఇతర ఆదాయాన్ని తగ్గించలేదు",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "మీ సొంత షాపు లేదా ఆఫీసు నుంచి అద్దె కూడా ఇంటి ఆస్తి ఆదాయమే, మీరే అక్కడ వ్యాపారం నడపకపోతే.",
    "To use the old regime a salaried person must file by the due date.":
        "పాత విధానం వాడాలంటే జీతగాళ్లు గడువు తేదీలోగా ఫైల్ చేయాలి.",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "డీడ్‌లో వాటాలు ఉండి, ప్రతి ఒక్కరూ సొంత డబ్బుతో కట్టి ఉంటే, సహ-యజమానులు ఎవరి వాటా వారు చూపిస్తారు.",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS ముందుగా కట్టిన పన్ను: ఇది మీ పన్నులో జమ అవుతుంది, Form 26AS, మీ AIS లో కనిపిస్తుంది. అద్దె మొత్తంపై కట్ అవుతుంది, కాబట్టి సహ-యజమానులు ఉంటే మీ మధ్య పంచుకుంటారు.",
    "Old regime": "పాత విధానం", "New regime": "కొత్త విధానం", "House saves": "ఇంటి వల్ల ఆదా", "House adds": "ఇంటి వల్ల అదనం",
    "Loss set off": "సర్దుబాటు చేసిన నష్టం", "Loss used": "వాడిన నష్టం",
    "Item": "అంశం", "Amount": "మొత్తం", "Property tax": "ఆస్తి పన్ను", "30% deduction": "30% మినహాయింపు", "Annual value (your share)": "వార్షిక విలువ (మీ వాటా)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "ఈ ఇంటి నుంచి మీ ఆదాయం: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "ఈ ఇంటి నుంచి మీ నష్టం: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "ఈ ఇంటిపై పన్ను పడేది ఏమీ లేదు: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "ఇది ఎంత పన్ను కలుపుతుందో చూడటానికి మీ జీతం లేదా ఇతర ఆదాయం చేర్చండి. 30% మినహాయింపు, వడ్డీ తర్వాత ఇంటి నుంచి $1."),
    (r"^a loss of " + A + r"$", "$1 నష్టం"),
    (r"^income of " + A + r"$", "$1 ఆదాయం"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "పాత విధానంలో ఇది మీ పన్నును $1 తగ్గిస్తుంది, ఎందుకంటే నష్టంలో ₹2 లక్షల వరకు మీ ఇతర ఆదాయం నుంచి తీసివేస్తారు."),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "పాత విధానంలో ఇది మీ పన్నును తగ్గించదు, నష్టంతో గానీ లేకుండా గానీ అది $1."),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "ఇది మీ పన్నులో పాత విధానంలో $1, కొత్త విధానంలో $2 కలుపుతుంది."),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 విధానంలో మీరు మొత్తం $1 కడతారు$3."),
    (r"^, " + A + r" less than in the other$", ", మరో విధానం కంటే $1 తక్కువ"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 నష్టం.</b> పాత విధానం: ఈ సంవత్సరం $2 మీ ఇతర ఆదాయం నుంచి తీసివేస్తారు$3. కొత్త విధానం: ఇందులో ఏదీ మీ ఇతర ఆదాయాన్ని తగ్గించలేదు, చట్టం దీన్ని ముగిసినట్టుగా చూస్తుంది, "
     "కాబట్టి ఏదీ ముందుకు వస్తుందని అనుకోకండి."),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", ", $1 ఇంటి ఆస్తి ఆదాయం నుంచి మాత్రమే తీసివేయడానికి 8 ఏళ్లు ముందుకు వెళ్తుంది"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", ", $1 ఇంటి ఆస్తి ఆదాయం నుంచి మాత్రమే తీసివేయడానికి 8 ఏళ్లు ముందుకు వెళ్తుంది"),
    (r"^A loss of " + A + r"\.$", "$1 నష్టం."),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>ఖాళీ ఉపశమనం.</b> ఇల్లు $1 నెలలు ఖాళీగా ఉంది, అద్దె రావాల్సినదానికంటే తక్కువ వచ్చింది, కాబట్టి వార్షిక విలువ మీకు వచ్చిన $2, అది సంపాదించగలిగిన $3 కాదు."),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>వార్షిక విలువ ఎక్కువ అంకె.</b> ఇంటికి $1 రావచ్చు, మీకు వచ్చిన $2 కంటే ఎక్కువ, ఖాళీ ఉపశమనం ఇల్లు సంవత్సరంలో కొంత కాలం ఖాళీగా ఉంటేనే వస్తుంది."),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>మీ అద్దెదారు పన్ను కట్ చేయాలి.</b> నెలకు ₹50,000 మించిన అద్దె: $2 వద్ద సుమారు $1, దీన్ని మీ రిటర్న్‌లో క్రెడిట్‌గా క్లెయిమ్ చేస్తారు."),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "నెలకు ₹50,000 మించిన అద్దె: $2 వద్ద సుమారు $1, దీన్ని మీ రిటర్న్‌లో క్రెడిట్‌గా క్లెయిమ్ చేస్తారు."),
    (r"^Less pre-construction interest, part (\d) of 5$", "తీసివేయండి: నిర్మాణానికి ముందు వడ్డీ, 5 లో భాగం $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 నెలలు"),
    (r"^([\d.]+%) of the annual value$", "వార్షిక విలువలో $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; అద్దె నెలకు ₹50,000 కంటే ఎక్కువ"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% మినహాయింపు, వడ్డీ తర్వాత ఈ సంవత్సరం అద్దె ఇంటి నుంచి నా ఆదాయం $1."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "ఆలస్యంగా ఫైల్ చేసినంత మాత్రాన ఇంటి నష్టం రద్దు కాదు (సెక్షన్ 121 దాన్ని పేర్కొనలేదు). కానీ ఆలస్యంగా ఫైల్ చేసే జీతగాళ్లకు కొత్త విధానంలో పన్ను వేస్తారు; అక్కడ నష్టం ముందుకు వెళ్లదని ఈ పేజీ భావిస్తుంది.",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>మునుపటి నష్టం ఎక్కడి నుంచి వచ్చిందో చూడండి.</b> మీరు ఉంటున్న ఇంటి రుణ వడ్డీ వల్ల వచ్చిన నష్టాన్ని కొత్త విధానం అనుమతించదు (సెక్షన్ 202(2)(b)). మీది అలాంటిదైతే, కొత్త విధానం పన్ను ఇక్కడ చూపిన దానికంటే ఎక్కువ ఉంటుంది.",
    "Empty months, co-owners or unpaid rent":
        "ఖాళీ నెలలు, సహ యజమానులు లేదా రాని అద్దె",
    "Also a rent below the market":
        "మార్కెట్ కంటే తక్కువ అద్దె కూడా",
    "Earlier interest or loss":
        "మునుపటి వడ్డీ లేదా నష్టం",
    "Before it was finished":
        "ఇల్లు పూర్తవక ముందుది",
    "Matters above ₹50,000 a month":
        "నెలకు ₹50,000 దాటితే ముఖ్యం",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "మునుపటి నష్టం ఎక్కడి నుంచి వచ్చిందో చూడండి. మీరు ఉంటున్న ఇంటి రుణ వడ్డీ వల్ల వచ్చిన నష్టాన్ని కొత్త విధానం అనుమతించదు (సెక్షన్ 202(2)(b)). మీది అలాంటిదైతే, కొత్త విధానం పన్ను ఇక్కడ చూపిన దానికంటే ఎక్కువ ఉంటుంది.",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>మరో వివరణ.</b> అద్దె “అలా ఖాళీగా ఉండటం వల్ల” తగ్గినప్పుడు సెక్షన్ 21(2) ఈ ఉపశమనం ఇస్తుంది. ఖాళీ నెలలు లేకపోయినా మీ అద్దె $1 కంటే తక్కువే ఉండేది, కాబట్టి ఖాళీగా ఉండటం కారణం కాదని అధికారి చెప్పి $2 ను వార్షిక విలువగా తీసుకోవచ్చు. ఈ పేజీ మీకు వచ్చిన అద్దెను వాడుతుంది; $3ఖాళీ ఇల్లు, రాని అద్దె చెకర్</a> రెండూ చూపిస్తుంది."),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "మరో వివరణ. అద్దె “అలా ఖాళీగా ఉండటం వల్ల” తగ్గినప్పుడు సెక్షన్ 21(2) ఈ ఉపశమనం ఇస్తుంది. ఖాళీ నెలలు లేకపోయినా మీ అద్దె $1 కంటే తక్కువే ఉండేది, కాబట్టి ఖాళీగా ఉండటం కారణం కాదని అధికారి చెప్పి $2 ను వార్షిక విలువగా తీసుకోవచ్చు. ఈ పేజీ మీకు వచ్చిన అద్దెను వాడుతుంది; ఖాళీ ఇల్లు, రాని అద్దె చెకర్ రెండూ చూపిస్తుంది."),
]
