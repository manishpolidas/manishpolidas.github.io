"""Telugu page te/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.te.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA కాలిక్యులేటర్",
    title=f"HRA కాలిక్యులేటర్ తెలుగులో, {Y} | {C.SITE_NAME}",
    desc="ఇంటి అద్దె భత్యం (HRA) లో పన్ను లేని భాగాన్ని లెక్కించండి: మూడు పరిమితుల్లో తక్కువది, పాత, కొత్త విధానాల్లో దాని ప్రభావం.",
    blurb="ఇంటి అద్దె భత్యం (HRA) లో పన్ను లేని భాగం, దాంతో ఎంత పన్ను ఆదా.",
    h1="HRA కాలిక్యులేటర్",
    lede="బేసిక్ జీతం, HRA, అద్దె నమోదు చేసి, మీ ఇంటి అద్దె భత్యంలో ఎంత భాగం పన్ను లేనిదో, పాత విధానంలో దాంతో ఎంత పన్ను ఆదా అవుతుందో చూడండి.",
    small="జీతం, HRA, అద్దె మీరు ఇచ్చిన నెలల్లో సమానంగా పంచుకున్నాయని, మీరు నివాసి అని అనుకున్నాం. " + SHORT,
    secs=[("మూడు పరిమితులు", [
        "పన్ను లేని HRA ఈ మూడింటిలో తక్కువది: మీకు వచ్చిన HRA; అద్దె మైనస్ బేసిక్ జీతం, DA లో 10%; బేసిక్ జీతం, DA లో 50% (ముంబై, ఢిల్లీ, కోల్‌కతా, చెన్నై, బెంగళూరు, హైదరాబాద్, పుణె, అహ్మదాబాద్‌లో) లేదా 40% (మిగతా చోట్ల).",
        "ఈ HRA మినహాయింపు పాత విధానంలో మాత్రమే వస్తుంది.",
        "అద్దె సంవత్సరానికి ₹1 లక్ష దాటితే ఇంటి యజమాని PAN మీ యజమానికి ఇవ్వాలి.",
        "అద్దె ఒప్పందం (rent agreement), అద్దె రసీదులు లేదా బ్యాంక్ రికార్డులు జాగ్రత్తగా ఉంచుకోండి."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "పాత, కొత్త విధానాలను పోల్చండి",
    "Needs your gross salary":
        "మీ మొత్తం స్థూల జీతం కావాలి",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, మారిన లేదా సంవత్సరంలో కొంత భాగానికి అద్దె, ఇంటి యజమాని ఎవరు అనేది, రుజువుల జాబితా కోసం",
})
