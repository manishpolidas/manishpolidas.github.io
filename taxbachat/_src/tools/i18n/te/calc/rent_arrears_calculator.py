"""Telugu page te/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="అద్దె బకాయిలపై పన్ను".format(P=_P, K=_K),
    title="అద్దె బకాయిలపై పన్ను కాలిక్యులేటర్ (సెక్షన్ 23, పాత 25A), తెలుగులో".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="అద్దెదారు నుంచి పాత అద్దె బకాయి లేదా రాని అద్దె తిరిగి వచ్చిందా? {P} నేరుగా తగ్గించాక పన్ను పడే {K} భాగం, రెండు విధానాల్లో అదనపు పన్ను చూడండి.".format(P=_P, K=_K),
    blurb="పాత అద్దె బకాయి లేదా రాని అద్దె తిరిగి వచ్చిందా? {P} తగ్గించాక పన్ను పడే భాగం, ప్రతి విధానంలో అదనపు పన్ను చూడండి.".format(P=_P, K=_K),
    h1="అద్దె బకాయిలపై పన్ను కాలిక్యులేటర్".format(P=_P, K=_K),
    lede="పాత అద్దె ఆలస్యంగా అందుకునే ఇంటి యజమానుల కోసం: అద్దె పెంపు లేదా వివాదం తర్వాతి బకాయి, లేదా రాదని వదిలేసి తర్వాత వసూలైన అద్దె. మొత్తం, మీ ఇతర ఆదాయం నమోదు చేసి, ఎంతపై పన్ను పడుతుందో, ప్రతి విధానంలో ఎంత అదనపు పన్నో చూడండి.".format(P=_P, K=_K),
    small="డబ్బు అందిన పన్ను సంవత్సరంలోనే ఈ మొత్తంపై పన్ను పడుతుంది, ఇంటి ఆస్తి నుంచి ఆదాయంగా, {P} నేరుగా తగ్గించాక (సెక్షన్ 23). అదనపు పన్ను అంటే ఈ మొత్తంతో, లేకుండా మీ పన్నులో తేడా, రిబేట్, సర్‌చార్జ్, సెస్ కలిపి.".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("లెక్క ఎలా", [
            "అద్దె బకాయి, లేదా తర్వాత వసూలైన రాని అద్దె, డబ్బు అందిన పన్ను సంవత్సరం ఆదాయం, అద్దె ఏ సంవత్సరానిదో ఆ సంవత్సరానిది కాదు (ఆదాయపు పన్ను చట్టం, 2025 సెక్షన్ 23(1), పాత 25A).".format(P=_P, K=_K),
            "ఏ బిల్లులూ లేకుండా {P} తగ్గుతుంది (సెక్షన్ 23(3)); ఇంకేమీ తగ్గదు, రుణ వడ్డీ గానీ మున్సిపల్ పన్ను గానీ కాదు. మిగిలిన {K}పై మీ స్లాబ్ రేట్లలో పన్ను పడుతుంది.".format(P=_P, K=_K),
            "ఆస్తి ఇప్పుడు మీది కాకపోయినా పన్ను మీపైనే (సెక్షన్ 23(2)). {P} తగ్గింపు కొత్త విధానంలోనూ ఉంటుంది: సెక్షన్ 202(2) దాన్ని తీసివేయదు.".format(P=_P, K=_K),
        ]),
        ("ఇవి చూసుకోండి", [
            "రాని అద్దె ఆ సంవత్సరం ఆదాయం నుంచి మినహాయింపు పొందేది ఆదాయపు పన్ను నియమాలు, 2026లోని రూల్ 21 షరతులు నెరవేరితేనే: నిజమైన అద్దె ఒప్పందం, అద్దెదారు ఖాళీ చేశారు లేదా ఖాళీ చేయించే చర్యలు తీసుకున్నారు, వసూలుకు చట్టపరమైన చర్యలు తీసుకున్నారు లేదా అవి వ్యర్థం. అప్పుడే పన్ను పడిన అద్దెను మళ్లీ లెక్కించకండి.".format(P=_P, K=_K),
            "ఈ మొత్తాన్ని రిటర్న్‌లోని Schedule HPలో చూపండి, అద్దెదారు చెల్లింపు రికార్డులు, కోర్టు లేదా రాజీ పత్రాలు దగ్గర ఉంచుకోండి.".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "ఆలస్యంగా వచ్చిన అద్దె",
    "Arrears of rent received":
        "అందిన అద్దె బకాయి",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "అద్దెదారు ఆలస్యంగా చెల్లించిన గత కాలపు అద్దె, ఉదాహరణకు అద్దె పెంపు తర్వాతి బకాయి",
    "Unpaid rent recovered":
        "వసూలైన రాని అద్దె",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "గత సంవత్సరం ఆదాయం నుంచి రాదని వదిలేసి ఇప్పుడు తిరిగి వచ్చిన అద్దె",
    "Do you still own the property?":
        "ఆస్తి ఇంకా మీదేనా?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "అమ్మేశారా లేదా బహుమతిగా ఇచ్చారా? అయినా ఈ మొత్తంపై పన్ను మీదే.",
    "Tax on rent received late":
        "ఆలస్యంగా వచ్చిన అద్దెపై పన్ను",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "పన్ను చూడటానికి అందిన అద్దె బకాయి లేదా రాని అద్దె నమోదు చేయండి.",
    "Tax on this year’s rent":
        "ఈ సంవత్సరం అద్దెపై పన్ను",
    "With this rent, your tax for the year is the same in both regimes.":
        "ఈ అద్దెతో, సంవత్సరానికి మీ పన్ను రెండు విధానాల్లోనూ సమానం.",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "ఆస్తి ఇప్పుడు మీది కాదు, అయినా ఈ మొత్తం మీ ఆదాయమే (సెక్షన్ 23(2)).",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "ఈ మొత్తం నుంచి ఇంకేమీ తగ్గదు: రుణ వడ్డీ గానీ మున్సిపల్ పన్ను గానీ కాదు.",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "రాని అద్దెను ఇక్కడ లెక్కించండి, అది రూల్ 21 ప్రకారం గత సంవత్సరం ఆదాయం నుంచి మినహాయించబడి ఉంటేనే. అప్పుడే దానిపై పన్ను పడి ఉంటే, మళ్లీ లెక్కించకండి.",
    "Received":
        "అందింది",
    "Arrears and unpaid rent recovered":
        "బకాయి, వసూలైన రాని అద్దె",
    "Section 23(3), no bills needed":
        "సెక్షన్ 23(3), బిల్లులు అక్కర్లేదు",
    "Taxed as income from house property":
        "ఇంటి ఆస్తి నుంచి ఆదాయంగా పన్ను పడేది",
    "Extra tax, new regime":
        "అదనపు పన్ను, కొత్త విధానం",
    "Extra tax, old regime":
        "అదనపు పన్ను, పాత విధానం",
    "Without this rent":
        "ఈ అద్దె లేకుండా",
    "With this rent":
        "ఈ అద్దెతో",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 తగ్గింపు"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "ఇంటి ఆస్తి నుంచి ఆదాయంగా పన్ను పడేది: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "పన్ను సంవత్సరం $2లో $1 అందింది, $3 తగ్గించి (సెక్షన్ 23(3)). అదనపు పన్ను: కొత్త విధానంలో $4, పాత విధానంలో $5."),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "ఈ అద్దెతో, సంవత్సరానికి మీ పన్ను కొత్త విధానంలో $1 తక్కువ."),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "ఈ అద్దెతో, సంవత్సరానికి మీ పన్ను పాత విధానంలో $1 తక్కువ."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "ఆదాయపు పన్ను చట్టం, 2025 సెక్షన్ 23 ఈ మొత్తంపై అది అందిన పన్ను సంవత్సరంలో పన్ను వేస్తుంది, ఇంటి ఆస్తి నుంచి ఆదాయంగా, $1 నేరుగా తగ్గించాక."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "ఆదాయపు పన్ను చట్టం, 2025 సెక్షన్ 23 ఈ మొత్తంపై అది అందిన పన్ను సంవత్సరంలో పన్ను వేస్తుంది, ఇంటి ఆస్తి నుంచి ఆదాయంగా, $1 నేరుగా తగ్గించాక. 2026-27 కంటే ముందు పన్ను సంవత్సరానికి ఇదే నియమం ఆదాయపు పన్ను చట్టం, 1961 సెక్షన్ 25Aలో ఉంది."),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "పన్ను సంవత్సరం $1 మీ ఆదాయానికి కలిపింది"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "దీనితో పన్ను $1, లేకుండా $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "ఆలస్యంగా వచ్చిన అద్దె $1, పన్ను సంవత్సరం $2: $4 తగ్గించి $3పై పన్ను. అదనపు పన్ను $5 (కొత్త విధానం), $6 (పాత విధానం)."),
]
