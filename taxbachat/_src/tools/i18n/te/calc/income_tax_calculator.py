"""Telugu page te/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.te.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ఆదాయపు పన్ను కాలిక్యులేటర్",
    title=f"ఆదాయపు పన్ను కాలిక్యులేటర్ తెలుగులో, {Y} | {C.SITE_NAME}",
    desc="జీతం, ఇతర ఆదాయం నమోదు చేయండి: పాత, కొత్త రెండు విధానాల్లో మీ పన్ను, ఏది చౌక, TDS తర్వాత ఇంకా ఎంత కట్టాలి.",
    blurb="అన్ని రకాల ఆదాయంపై రెండు విధానాల్లో మీ పన్ను, ఇంకా ఎంత కట్టాలి.",
    h1="ఆదాయపు పన్ను కాలిక్యులేటర్",
    lede="మీ జీతం, ఇతర ఆదాయం నమోదు చేసి, సంవత్సర పన్నును కొత్త, పాత విధానాల్లో పక్కపక్కనే చూడండి: ఏది చౌక, ఎందుకు, TDS తర్వాత ఇంకా ఎంత కట్టాలి. 2023-24 నుంచి 2026-27 వరకు.",
    small="ఒక వ్యక్తికి, సంవత్సరం మొత్తం అంకెలతో. మూలధన లాభాలు ఈ సంవత్సరం నష్టాలు తీసేశాకవి. ఆలస్య చెల్లింపు వడ్డీ, ముందుకు తెచ్చిన నష్టాలు, వ్యవసాయ ఆదాయం కలపలేదు. " + SHORT,
    secs=[("ఇది ఎలా పనిచేస్తుంది", [
        "మీరు నమోదు చేసిన అంకెలతో రెండు విధానాల్లో పన్నును విడివిడిగా లెక్కిస్తాం, ఏది తక్కువో అది పైన కనిపిస్తుంది.",
        "కొత్త విధానంలో ₹75,000 స్టాండర్డ్ డిడక్షన్, ₹12 లక్షల వరకు పన్ను విధించదగిన ఆదాయంపై రిబేట్ వస్తాయి; HRA, 80C లాంటి చాలా మినహాయింపులు రావు.",
        "పాత విధానంలో HRA, 80C, 80D, గృహ రుణం వడ్డీ లాంటి మినహాయింపులు వస్తాయి.",
        "కింద ఉన్న లెక్కలో ప్రతి దశ కనిపిస్తుంది, మీ Form 16 తో సరిపోల్చుకోవచ్చు."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "యజమాని దీన్ని 12 నెలలకు పంచితే, నెలకు సుమారు ఇంత TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "యజమాని దీన్ని 12 నెలలకు పంచితే, నెలకు సుమారు ఇంత TDS (పాత విధానం కావాలని మీరు వారికి చెప్పి ఉంటే)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "మీకు 60 లేదా అంతకంటే ఎక్కువ వయసు ఉన్నా, మీరు ప్రవాసి అయినా, లేదా వేరే సంవత్సరం కావాలన్నా తెరవండి",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "మీ షేర్ల అమ్మకాల నుంచి లెక్కించండి",
    "Use this in the income tax calculator":
        "దీన్ని ఆదాయపు పన్ను కాలిక్యులేటర్‌లో వాడండి",
    "Filled in from the other calculator.":
        "మరో కాలిక్యులేటర్ నుంచి నింపాం.",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "ఈ పెట్టెలో ముందే ఒక అంకె ఉంది, కాబట్టి దాన్ని అలాగే ఉంచాం. ఈ లాభాన్ని మీరే కలపండి:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 తిరిగి పొందడానికి $1 లోగా రిటర్న్ ఫైల్ చేయండి."),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "ఇంకేమీ కట్టనక్కర్లేదు. $1 లోగా రిటర్న్ ఫైల్ చేయండి."),
]
