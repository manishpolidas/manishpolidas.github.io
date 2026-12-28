"""Telugu page te/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.te.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="చేతికి వచ్చే జీతం",
    title=f"ఇన్-హ్యాండ్ జీతం కాలిక్యులేటర్ తెలుగులో, {Y} | {C.SITE_NAME}",
    desc="వార్షిక CTC నమోదు చేసి, PF, వృత్తి పన్ను, ఆదాయపు పన్ను కట్ అయ్యాక ప్రతి నెలా బ్యాంక్ ఖాతాలోకి ఎంత వస్తుందో చూడండి, రెండు పన్ను విధానాల్లో.",
    blurb="వార్షిక CTC నుంచి ప్రతి నెలా చేతికి వచ్చే జీతం, రెండు పన్ను విధానాల్లో.",
    h1="ఇన్-హ్యాండ్ జీతం కాలిక్యులేటర్",
    lede="మీ వార్షిక CTC నమోదు చేసి, PF, వృత్తి పన్ను, ఆదాయపు పన్ను కట్ అయ్యాక ప్రతి నెలా మీ బ్యాంక్ ఖాతాలోకి ఎంత వస్తుందో చూడండి, కొత్త, పాత రెండు విధానాల్లో.",
    small="మీ పన్నును సంవత్సర పన్నును 12 నెలలకు సమానంగా పంచి లెక్కించాం, స్థిర జీతంపై మాత్రమే. మీరు నివాసి అని, 60 ఏళ్ల లోపు వారని, ఈ ఉద్యోగం తప్ప వేరే ఆదాయం లేదని అనుకున్నాం. " + SHORT,
    secs=[("ఇది ఎలా పనిచేస్తుంది", [
        "CTC అంటే కంపెనీ మీపై సంవత్సరంలో ఖర్చు చేసే మొత్తం. ఇందులో యజమాని PF, గ్రాట్యుటీ కూడా ఉండవచ్చు, అవి మీ చేతికి రావు.",
        "స్థిర జీతం నుంచి మీ సొంత PF, వృత్తి పన్ను, ఆదాయపు పన్ను (TDS) తీసేస్తారు, మిగిలినదే నెలవారీ ఇన్-హ్యాండ్ జీతం.",
        "వేరియబుల్ పే (బోనస్, ఇన్సెంటివ్) నెలవారీ అంకెలో లెక్కించం; అది వచ్చినప్పుడు అదనంగా వస్తుంది.",
        "చివరి మాట మీ పేస్లిప్‌దే: యజమానులు కొన్ని నెలల్లో ఎక్కువ TDS కట్ చేయవచ్చు."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "వేరియబుల్ జీతం, మూల వేతనం, PF, అద్దె లేదా పాత విధానం. వీటిలో ఏదైనా వర్తిస్తే తెరవండి",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "నా పేస్లిప్‌తో పోల్చండి",
})
