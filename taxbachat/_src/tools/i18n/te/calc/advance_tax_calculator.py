"""Telugu page te/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.te.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ముందస్తు పన్ను కాలిక్యులేటర్",
    title=f"ముందస్తు పన్ను కాలిక్యులేటర్ తెలుగులో, {Y} | {C.SITE_NAME}",
    desc="సంవత్సర పన్ను నమోదు చేసి, ముందస్తు పన్ను (advance tax) ప్రతి వాయిదా ఎప్పుడు, ఎంత కట్టాలో, ఆలస్యమైతే 234C వడ్డీ ఎంత అవుతుందో చూడండి.",
    blurb="ముందస్తు పన్ను ప్రతి వాయిదా, దాని తేదీ, ఆలస్యమైతే వడ్డీ.",
    h1="ముందస్తు పన్ను కాలిక్యులేటర్",
    lede="మీ సంవత్సర పన్ను నమోదు చేయండి, లేదా ఆదాయం నుంచి లెక్కించండి; ముందస్తు పన్ను ప్రతి వాయిదా ఎప్పుడు, ఎంత కట్టాలో, ఇప్పటి వరకు ఎంత కట్టారో, ఆలస్యమైతే వడ్డీ ఎంత అవుతుందో చూడండి.",
    small="సంవత్సర పన్నుపై మీ అంచనా సరైనదని అనుకున్నాం; ఆదాయం మారితే మళ్లీ లెక్కించి తర్వాతి వాయిదా మార్చుకోండి. " + SHORT,
    secs=[("వాయిదాలు, తేదీలు", [
        "TDS, TCS తర్వాత సంవత్సర పన్ను ₹10,000 లేదా అంతకు మించిన వారు ముందస్తు పన్ను కట్టాలి.",
        "వాయిదాలు 15 జూన్ (15%), 15 సెప్టెంబర్ (45%), 15 డిసెంబర్ (75%), 15 మార్చి (100%) లోగా.",
        "వ్యాపార ఆదాయం లేని 60 ఏళ్లు లేదా పైబడిన నివాసులు ముందస్తు పన్ను కట్టనక్కర్లేదు.",
        "అంచనా (presumptive) ఆదాయం ఉన్నవారు మొత్తం ముందస్తు పన్నును 15 మార్చి లోగా ఒకేసారి కట్టవచ్చు."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "ఆదాయపు పన్ను ఇ-ఫైలింగ్ పోర్టల్‌లో e-Pay Tax తెరవండి.",
    "Pay, then keep the challan: you enter it in your return.":
        "కట్టి, చలాన్ దాచుకోండి: దాన్ని మీ రిటర్న్‌లో నమోదు చేస్తారు.",
    "300, self-assessment tax":
        "300, సెల్ఫ్-అసెస్‌మెంట్ పన్ను (self-assessment tax)",
    "100, advance tax":
        "100, ముందస్తు పన్ను (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 ఎలా కట్టాలి"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "చలాన్ ITNS 280N, పన్ను సంవత్సరం $1, మైనర్ హెడ్ (minor head) $2 ఎంచుకోండి."),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "చలాన్ ITNS 280N, పన్ను సంవత్సరం $1, మైనర్ హెడ్ (minor head) $2 ఎంచుకోండి. వడ్డీ $3 కలపండి: మొత్తం $4."),
]
