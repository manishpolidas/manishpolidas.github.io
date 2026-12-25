"""Telugu page te/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.te.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="ఏ సంవత్సరం? పన్ను సంవత్సరం, అసెస్‌మెంట్ సంవత్సరం",
    title=f"ఏ సంవత్సరం? పన్ను సంవత్సరం, ఆర్థిక సంవత్సరం, అసెస్‌మెంట్ సంవత్సరం (AY), తెలుగులో | {C.SITE_NAME}",
    desc="ఏదైనా తేదీ లేదా ఆర్థిక సంవత్సరం నమోదు చేయండి: ఆ ఆదాయం ఏ సంవత్సరానిది, దాని పాత అసెస్‌మెంట్ సంవత్సరం (AY) ఏది, ఏ ఆదాయపు పన్ను చట్టం వర్తిస్తుంది.",
    blurb="తేదీ నుంచి ఆర్థిక సంవత్సరం, పాత అసెస్‌మెంట్ సంవత్సరం (AY), వర్తించే చట్టం.",
    h1="ఏ సంవత్సరం? పన్ను సంవత్సరం, అసెస్‌మెంట్ సంవత్సరం",
    lede="ఆదాయం వచ్చిన తేదీ, లేదా ఒక ఆర్థిక సంవత్సరం నమోదు చేయండి. ఆదాయం ఏ సంవత్సరానిదో, దాని పాత అసెస్‌మెంట్ సంవత్సరం (assessment year) "
         "ఉంటే ఏదో, ఏ చట్టం వర్తిస్తుందో కనిపిస్తుంది. 1 ఏప్రిల్ 2026 నుంచి ఆదాయపు పన్ను చట్టం, 2025 పన్ను సంవత్సరం (tax year) గురించి మాత్రమే మాట్లాడుతుంది: "
         "అందులో అసెస్‌మెంట్ సంవత్సరం లేదు.",
    small=f"ఆర్థిక సంవత్సరం 1 ఏప్రిల్ నుంచి 31 మార్చి వరకు. ఈ పేజీ 2000-01 నుంచి {Y} వరకు సంవత్సరాలు చెబుతుంది. సంవత్సరం మధ్యలో మొదలైన వ్యాపారానికి మొదటి "
          "పన్ను సంవత్సరం చిన్నది, కానీ పేరు అదే. " + SHORT,
    secs=[("నియమాలు", [
        "1 ఏప్రిల్ 2025 నుంచి 31 మార్చి 2026 వరకు ఆదాయం: ఆర్థిక సంవత్సరం 2025-26 (గత సంవత్సరం, previous year), అసెస్‌మెంట్ సంవత్సరం 2026-27, ఆదాయపు పన్ను చట్టం, 1961.",
        "1 ఏప్రిల్ 2026 నుంచి 31 మార్చి 2027 వరకు ఆదాయం: పన్ను సంవత్సరం 2026-27, అసెస్‌మెంట్ సంవత్సరం లేదు, ఆదాయపు పన్ను చట్టం, 2025.",
        "1961 చట్టంలో ఒక ఆర్థిక సంవత్సరం (గత సంవత్సరం) ఆదాయంపై తర్వాతి సంవత్సరంలో, అంటే అసెస్‌మెంట్ సంవత్సరంలో పన్ను వేసేవారు: 2025-26 ఆదాయానికి అసెస్‌మెంట్ సంవత్సరం 2026-27.",
        "2025 చట్టం ఈ రెండు పదాల బదులు పన్ను సంవత్సరం పెట్టింది: ఆదాయం వచ్చిన అదే ఆర్థిక సంవత్సరం. ఆదాయపు పన్ను శాఖ FAQ ప్రకారం "
        "1 ఏప్రిల్ 2026 కి ముందు మొదలైన అన్ని పన్ను సంవత్సరాలకు 1961 చట్టం నిబంధనలే వర్తిస్తాయి."]),
          ("గుర్తుంచుకోండి", [
        "2026 లో 2025-26 ఆదాయానికి రిటర్న్ ఫైల్ చేస్తుంటే 1961 చట్టం వర్తిస్తుంది: ఆర్థిక సంవత్సరం 2025-26, అసెస్‌మెంట్ సంవత్సరం 2026-27.",
        "“పన్ను సంవత్సరం 2026-27”, “AY 2026-27” ఒకటి కాదు. AY 2026-27 అనేది ఆర్థిక సంవత్సరం 2025-26 ఆదాయానికి పాత పేరు; పన్ను సంవత్సరం 2026-27 అంటే "
        "1 ఏప్రిల్ 2026 నుంచి 31 మార్చి 2027 వరకు ఆదాయం.",
        "ప్రతి సంవత్సరం రిటర్న్‌కు గడువులు ఉంటాయి: ముందు ఆలస్య (belated), సవరించిన (revised) రిటర్న్, తర్వాత అప్‌డేటెడ్ రిటర్న్ (ITR-U). "
        "అవి దాటిపోతే ఆ సంవత్సరం నోటీసు ద్వారా లేదా ఆలస్య మాఫీ (condonation) ద్వారా మాత్రమే తెరుచుకుంటుంది."])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "ఆదాయం ఎప్పుడు వచ్చింది?",
    "Look up by": "దేని ద్వారా చూడాలి", "A date": "ఒక తేదీ", "A financial year": "ఒక ఆర్థిక సంవత్సరం",
    "Date the income was earned": "ఆదాయం వచ్చిన తేదీ",
    "A salary month, a sale date, the day interest was credited": "జీతం నెల, అమ్మకం తేదీ, వడ్డీ జమ అయిన రోజు",
    "Or a financial year": "లేదా ఒక ఆర్థిక సంవత్సరం",
    "Like 2021-22; used when you pick “A financial year”": "2021-22 లాగా; “ఒక ఆర్థిక సంవత్సరం” ఎంచుకుంటే వాడతాం",
    "Your year": "మీ సంవత్సరం",
    "Enter a date or a financial year.": "ఒక తేదీ లేదా ఆర్థిక సంవత్సరం నమోదు చేయండి.",
    "Enter a financial year, like 2021-22.": "2021-22 లాగా ఒక ఆర్థిక సంవత్సరం నమోదు చేయండి.",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "అది ఆర్థిక సంవత్సరం కాదు. 2021-22 లాగా టైప్ చేయండి: వరుసగా రెండు సంవత్సరాలు.",
    "Enter the date the income was earned.": "ఆదాయం వచ్చిన తేదీ నమోదు చేయండి.",
    "That isn’t a real date. Pick it from the calendar.": "అది నిజమైన తేదీ కాదు. క్యాలెండర్ నుంచి ఎంచుకోండి.",
    "Date or year": "తేదీ లేదా సంవత్సరం", "Year": "సంవత్సరం", "Law": "చట్టం", "Assessment year": "అసెస్‌మెంట్ సంవత్సరం",
    "Financial year (previous year)": "ఆర్థిక సంవత్సరం (గత సంవత్సరం)",
    "Income-tax Act, 2025": "ఆదాయపు పన్ను చట్టం, 2025", "Income-tax Act, 1961": "ఆదాయపు పన్ను చట్టం, 1961",
    "None: the 2025 Act dropped the term": "లేదు: 2025 చట్టం ఈ పదాన్ని తీసేసింది",
    "The belated and revised windows have closed; an updated return may still be open.":
        "ఆలస్య, సవరించిన రిటర్న్ గడువులు ముగిశాయి; అప్‌డేటెడ్ రిటర్న్ ఇంకా తెరిచి ఉండవచ్చు.",
}

P = [
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "ఆర్థిక సంవత్సరం $1"),
    (r"^Earned on " + D + r"$", "ఆదాయం తేదీ: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "పన్ను సంవత్సరం $1: <em>ఇంకా చేర్చలేదు</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "ఈ సైట్ పన్ను సంవత్సరం $1 ($2 వరకు) వరకు ఆదాయం గురించి చెబుతుంది. $3 రేట్లు, తేదీలు ప్రకటించాక చేరుస్తాం."),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "ఆర్థిక సంవత్సరం $1: <em>ఈ పేజీ పరిధి కంటే పాతది</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "ఈ పేజీ $1 వరకు వెనక్కి వెళ్తుంది. 1961 చట్టంలో అసెస్‌మెంట్ సంవత్సరం తర్వాతి సంవత్సరం: $2."),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "ఆదాయపు పన్ను చట్టం, 2025 కింద పన్ను సంవత్సరం <em>$1</em>"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 చట్టంలో అసెస్‌మెంట్ సంవత్సరం లేదు: $1 నుంచి $2 వరకు ఆదాయం పన్ను సంవత్సరం $3 ది, దాని రిటర్న్‌పై ఇదే పేరు ఉంటుంది."),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "పన్ను సంవత్సరం $1 ($2 నుంచి $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 నుంచి $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "చాలా మందికి $1 రిటర్న్ $2 లోగా ఫైల్ చేయాలి."),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "పన్ను లెక్కించండి: $1ఆదాయపు పన్ను కాలిక్యులేటర్$2, $3పాత లేదా కొత్త విధానం$4, $5ముందస్తు పన్ను కాలిక్యులేటర్$6."),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "ఆర్థిక సంవత్సరం $1: ఆదాయపు పన్ను చట్టం, 1961 కింద <em>అసెస్‌మెంట్ సంవత్సరం $2</em>"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 కి ముందటి ఆర్థిక సంవత్సరం ఆదాయంపై 1961 చట్టం కింద తర్వాతి సంవత్సరంలో, అంటే అసెస్‌మెంట్ సంవత్సరంలో పన్ను వేస్తారు. దాని రిటర్న్‌లు, నోటీసులపై AY $1 అని ఉంటుంది, అవి 1 ఏప్రిల్ 2026 తర్వాత ఫైల్ చేసినా, పంపినా."),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 ఆలస్య (belated) రిటర్న్ $1 వరకు ఫైల్ చేయవచ్చు; ఫైల్ చేసిన రిటర్న్‌ను $2 వరకు సవరించవచ్చు (revise)."),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "ఆలస్య (belated) రిటర్న్ గడువు $1 న ముగిసింది; ఫైల్ చేసిన రిటర్న్‌ను $2 వరకు సవరించవచ్చు (revise)."),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "చూడండి: $1ఈ రోజు 2025-26 కి మీ ఆప్షన్లు$2."),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 ఆలస్య (belated), సవరించిన (revised) రిటర్న్ గడువులు ముగిశాయి. అప్‌డేటెడ్ రిటర్న్ (ITR-U) $2 వరకు తెరిచి ఉంది, అదనపు పన్నుతో."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 రిటర్న్ ఫైల్ చేయడానికి లేదా మార్చడానికి అన్ని గడువులు ముగిశాయి: ఆలస్య, సవరించిన, అప్‌డేటెడ్ (ITR-U, ఇది $2 వరకు తెరిచి ఉంది)."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 రిటర్న్ ఫైల్ చేయడానికి లేదా మార్చడానికి అన్ని గడువులు ముగిశాయి: ఆలస్య, సవరించిన, అప్‌డేటెడ్ రిటర్న్."),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "చూడండి: $1సవరించిన రిటర్న్ చెకర్$2, $3అప్‌డేటెడ్ రిటర్న్ కాలిక్యులేటర్$4."),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "ఈ సంవత్సరానికి ఏదైనా నోటీసు వస్తే $1నోటీసు వివరణ$2 చూడండి."),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 నాటి పరిస్థితి ప్రకారం. ఇది సమాచారం, సలహా కాదు."),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "ఆర్థిక సంవత్సరం $1 కి అసెస్‌మెంట్ సంవత్సరం $2 (ఆదాయపు పన్ను చట్టం, 1961)."),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 నుంచి ఆదాయం పన్ను సంవత్సరం $2 ది (ఆదాయపు పన్ను చట్టం, 2025, అసెస్‌మెంట్ సంవత్సరం లేదు)."),
]
