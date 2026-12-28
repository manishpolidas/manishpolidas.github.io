"""Telugu page te/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.te.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 మార్చి లోపు పన్ను ఆదా",
    title=f"31 మార్చి లోపు 80C, పన్ను ఆదా, తెలుగులో | {C.SITE_NAME}",
    desc="80C, 80D, NPS లో ఇంకా ఎంత అవకాశం మిగిలి ఉందో, నింపకపోతే ఎంత పన్ను పోతుందో, పాత విధానంలో నింపడం లాభమో కాదో చూడండి.",
    blurb="80C, 80D, NPS లో మిగిలిన అవకాశం, నింపకపోతే పన్ను నష్టం.",
    h1="31 మార్చి లోపు పన్ను ఆదా (80C తో సహా)",
    lede=f"పన్ను సంవత్సరం {Y} కోసం మీరు ఇప్పటికే పెట్టినది నమోదు చేయండి. ఈ పేజీ ప్రతి పరిమితిలో మిగిలిన అవకాశం, ప్రతి ఖాళీ వల్ల పన్ను నష్టం, వాటిని నింపితే పాత విధానం నిజంగా లాభమో కాదో చూపిస్తుంది.",
    small=f"జీతం ఆదాయం ఉన్న నివాసి వ్యక్తికి, పన్ను సంవత్సరం {Y}. రోజుల లెక్క మీ పరికరం తేదీ నుంచి. " + SHORT,
    secs=[("గుర్తుంచుకోండి", [
        "80C పరిమితి ₹1.5 లక్షలు, అందులో EPF, PPF, ELSS, జీవిత బీమా, పిల్లల ట్యూషన్ ఫీజు, గృహ రుణం అసలు లెక్కకు వస్తాయి. 80D, NPS అవకాశం వేరుగా ఉంటుంది.",
        "ఈ మినహాయింపులన్నీ పాత విధానంలో మాత్రమే వస్తాయి. కొత్త విధానం చౌక అయితే కేవలం పన్ను ఆదా కోసం పెట్టుబడి పెట్టడం వల్ల లాభం లేదు.",
        "కేవలం పన్ను కోసం, మీరు భరించలేని లాక్-ఇన్ ఉన్న పెట్టుబడి పెట్టకండి."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, గృహ రుణం, ఆరోగ్య ప్రీమియం, NPS, వయసు. వీటిలో ఏదైనా ఫలితాన్ని మార్చవచ్చు",
})
