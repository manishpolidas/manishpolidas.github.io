"""Telugu page te/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.te.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "మీ యజమాని TDS ను వేరే విధంగా కట్ చేయవచ్చు."

PAGE = dict(
    name="గ్రాట్యుటీ కాలిక్యులేటర్",
    title=f"గ్రాట్యుటీ కాలిక్యులేటర్ తెలుగులో, {Y} | {C.SITE_NAME}",
    desc="ఉద్యోగంలో చేరిన తేదీ, చివరి పని దినం, జీతం నమోదు చేయండి: మీ గ్రాట్యుటీ ఎంత వస్తుంది, అందులో ఎంత పన్ను లేనిది, మిగతాదానిపై ఎంత పన్ను పడుతుంది.",
    blurb="ఉద్యోగం వదిలినప్పుడు వచ్చే గ్రాట్యుటీ, దాని పన్ను లేని భాగం, మిగతాదానిపై పన్ను.",
    h1="గ్రాట్యుటీ కాలిక్యులేటర్",
    lede="ఉద్యోగంలో చేరిన తేదీ, చివరి పని దినం, జీతం నమోదు చేసి, మీ గ్రాట్యుటీ ఎంత ఉండాలో, మీకు దానికి అర్హత వచ్చిందో "
         "లేదో, అందులో ఎంత పన్ను లేనిదో, మిగతాదానిపై ఎంత పన్ను పడుతుందో చూడండి.",
    small=f"పన్ను {Y} ది, గ్రాట్యుటీలో పన్ను పడే భాగాన్ని మీరు నమోదు చేసిన జీతానికి పైన జీతంగా కలిపాం. పన్ను లేని పరిమితి బేసిక్ జీతం, "
          "కరువు భత్యం (DA) నుంచి వస్తుంది. చట్టపరమైన మొత్తం లేబర్ కోడ్‌ల (labour codes) వేతనం నుంచి వస్తుంది, అది ఎక్కువ కావచ్చు. " + SHORT,
    secs=[("గ్రాట్యుటీ ఎలా లెక్కిస్తారు", [
        "ఉద్యోగంలో చేరిన తేదీ నుంచి చివరి పని దినం వరకు సర్వీసు లెక్కించండి. ఆరు నెలలు మించిన అసంపూర్ణ సంవత్సరం పూర్తి సంవత్సరంగా లెక్క; ఆరు నెలలు లేదా తక్కువైతే వదిలేస్తారు.",
        "చివరి నెల వేతనం: బేసిక్ జీతం, కరువు భత్యం (DA). లేబర్ కోడ్‌లలో, ఇతర భత్యాలు (HRA, స్పెషల్ అలవెన్స్ మొదలైనవి) మొత్తం జీతంలో సగం కంటే "
        "ఎక్కువ ఉంటే, ఎక్కువైన భాగాన్ని తిరిగి వేతనంలో కలుపుతారు, వేతనం మొత్తం జీతంలో 50% కంటే తక్కువ కాకుండా ఉండేలా.",
        "సూత్రం: ప్రతి సంవత్సరానికి 15 రోజుల వేతనం, అంటే నెల వేతనం × 15 ÷ 26 × సర్వీసు సంవత్సరాలు. 26 అంటే నెలలో పని దినాలు.",
        "చట్టపరమైన గరిష్ఠ పరిమితి ₹20 లక్షలు. యజమాని ఇష్టపూర్వకంగా ఎక్కువ ఇవ్వవచ్చు, కానీ మొత్తం కెరీర్‌లో ₹20 లక్షలకు మించి పన్ను మినహాయింపు లేదు."]),
          ("ఎవరికి అర్హత ఉంది", [
        "చాలా మందికి వరుసగా ఐదేళ్ల సర్వీసు, మీరు రాజీనామా చేసినా, రిటైర్ అయినా, ఉద్యోగం నుంచి తొలగించినా.",
        "నిర్ణీత కాల (fixed-term) ఉద్యోగులకు ఒక సంవత్సరం తర్వాత అర్హత: సామాజిక భద్రతా కోడ్, 2020 (21 నవంబర్ 2025 నుంచి అమలు) చేసిన సర్వీసుకు అనుపాతంలో గ్రాట్యుటీ ఇస్తుంది.",
        "మరణం లేదా వైకల్యం అయితే కనీస సర్వీసు అవసరం లేదు: గ్రాట్యుటీ మీకు లేదా మీ నామినీ (nominee) కి వస్తుంది.",
        "తీవ్రమైన దుష్ప్రవర్తనకు తొలగిస్తే గ్రాట్యుటీ తగ్గించవచ్చు లేదా నిలిపివేయవచ్చు. ఇది చట్టపరమైన ప్రశ్న; లాయర్‌ను అడగండి."]),
          ("పన్ను ఎలా పడుతుంది", [
        "ప్రభుత్వ ఉద్యోగులు: గ్రాట్యుటీ మొత్తం పన్ను లేనిది.",
        "గ్రాట్యుటీ చట్టం పరిధిలోని ప్రైవేట్ యజమాని: ఈ మూడింటిలో తక్కువది పన్ను లేనిది: ₹20 లక్షలు (మొత్తం కెరీర్‌లో), 15 ÷ 26 × చివరి నెల బేసిక్ జీతం, DA × సంవత్సరాలు, మీకు వచ్చినది.",
        "పరిధి బయటి ప్రైవేట్ యజమాని: ₹20 లక్షలు, గత 10 నెలల సగటు బేసిక్ జీతం, DA లో సగం × పూర్తి చేసిన సంవత్సరాలు, వచ్చినది, వీటిలో తక్కువది.",
        "పన్ను లేని భాగాన్ని ఆదాయపు పన్ను చట్టం, 2025 లోని సెక్షన్ 19 (పాత సెక్షన్ 10(10)) కింద రెండు విధానాల్లోనూ జీతం నుంచి తీసివేస్తారు. మిగతాదానిపై మీ స్లాబ్ రేట్లపై జీతంలాగే పన్ను. "
        "ఉద్యోగంలో ఉండగా వచ్చిన గ్రాట్యుటీ మొత్తంపై పన్ను పడుతుంది."])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "మీ ఉద్యోగం",
    "Who is your employer": "మీ యజమాని ఎవరు",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "దుకాణాలు, ఫ్యాక్టరీలు, గనులు, తోటలు, ఓడరేవులు, రైల్వేలు, 10 లేదా ఎక్కువ సిబ్బంది ఉన్న చాలా సంస్థలు పరిధిలో ఉన్నాయి. ఖచ్చితంగా తెలియకపోతే మొదటిది ఎంచుకోండి.",
    "A private employer covered by the gratuity law": "గ్రాట్యుటీ చట్టం పరిధిలోని ప్రైవేట్ యజమాని",
    "A private employer not covered by it": "దాని పరిధిలో లేని ప్రైవేట్ యజమాని",
    "Government (central, state or local body)": "ప్రభుత్వం (కేంద్ర, రాష్ట్ర లేదా స్థానిక సంస్థ)",
    "How your service ends": "మీ సర్వీసు ఎలా ముగుస్తుంది",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "మీరు ఇంకా ఉద్యోగంలో ఉంటే, “మీకు నిజంగా వచ్చినది” కింద చెల్లించిన గ్రాట్యుటీ మాత్రమే కావాలి.",
    "Resignation, retirement or termination": "రాజీనామా, రిటైర్మెంట్ లేదా తొలగింపు",
    "A fixed-term contract ends": "నిర్ణీత కాల (fixed-term) కాంట్రాక్ట్ ముగియడం",
    "Death or disablement": "మరణం లేదా వైకల్యం",
    "Still working (paid during the job)": "ఇంకా ఉద్యోగంలో (ఉద్యోగంలో ఉండగా చెల్లించినది)",
    "Date you joined": "మీరు చేరిన తేదీ",
    "Your last working day": "మీ చివరి పని దినం",
    "The gratuity runs to the end of this day": "గ్రాట్యుటీ ఈ రోజు చివరి వరకు లెక్కిస్తారు",
    "Your pay each month": "నెలకు మీ జీతం",
    "Per month, in the last month you were paid": "నెలకు, మీకు జీతం వచ్చిన చివరి నెలలో",
    "Dearness allowance": "కరువు భత్యం",
    "Per month, if your pay has it": "నెలకు, మీ జీతంలో ఉంటే",
    "Total monthly pay, all allowances included": "నెల మొత్తం జీతం, అన్ని భత్యాలతో",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "బేసిక్, DA, HRA, స్పెషల్ అలవెన్స్, యజమాని PF మొదలైనవి, ఏ కోతలకైనా ముందు. కింద ఉన్న 50% నియమం కోసం.",
    "Apply the 50% rule of the labour codes": "లేబర్ కోడ్‌ల 50% నియమం వర్తింపజేయండి",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "కోడ్‌ల ప్రకారం, గ్రాట్యుటీ లెక్కించేటప్పుడు బేసిక్, DA మీ మొత్తం జీతంలో కనీసం సగం ఉండాలి. బేసిక్, DA మాత్రమే వాడటానికి టిక్ తీసేయండి.",
    "Average monthly basic and DA of the last 10 months": "గత 10 నెలల సగటు నెలవారీ బేసిక్, DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "చట్టం పరిధిలో లేని యజమానులకు మాత్రమే. ఈ నెల బేసిక్, DA వాడటానికి ఖాళీగా వదలండి.",
    "What you actually received, and earlier gratuity": "మీకు నిజంగా వచ్చినది, ఇంతకు ముందటి గ్రాట్యుటీ",
    "Gratuity your employer paid or offered": "మీ యజమాని చెల్లించిన లేదా ఇస్తానన్న గ్రాట్యుటీ",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "ఇక్కడ లెక్కించిన మొత్తం వాడటానికి ఖాళీగా వదలండి. ప్రభుత్వ ఉద్యోగులు తప్పక నమోదు చేయాలి.",
    "Gratuity already treated as tax-free earlier in your career": "మీ కెరీర్‌లో ఇంతకు ముందే పన్ను లేనిదిగా తీసుకున్న గ్రాట్యుటీ",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "ఇంతకు ముందటి యజమానుల నుంచి. ₹20 లక్షల పరిమితి మీ మొత్తం కెరీర్‌కు.",
    "Your tax this year": "ఈ సంవత్సరం మీ పన్ను",
    "Your other salary this year": "ఈ సంవత్సరం మీ ఇతర జీతం",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "ఈ పన్ను సంవత్సరంలో అన్ని యజమానుల నుంచి స్థూల జీతం, స్టాండర్డ్ డిడక్షన్‌కు ముందు, గ్రాట్యుటీ కాకుండా. ఇప్పటికే పనిచేసిన నెలల జీతం కలపండి.",
    "Over 60 or 80 changes the old regime only": "60 లేదా 80 దాటితే పాత విధానం మాత్రమే మారుతుంది",
    "Other income and deductions": "ఇతర ఆదాయం, మినహాయింపులు",
    "Interest, rent after 30%, and so on": "వడ్డీ, 30% తర్వాత అద్దె మొదలైనవి",
    "Deductions in the old regime": "పాత విధానంలో మినహాయింపులు",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D మొదలైనవి; కొత్త విధానంలో పట్టించుకోం",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D మొదలైనవి (ఇప్పుడు సెక్షన్లు 123 నుంచి 154); కొత్త విధానంలో పట్టించుకోం",  # R62 section numbers: add-only
    "Work out your full and final settlement": "మీ ఫుల్ అండ్ ఫైనల్ సెటిల్‌మెంట్ లెక్కించండి",
    "Leave encashment calculator": "లీవ్ ఎన్‌క్యాష్‌మెంట్ కాలిక్యులేటర్",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "మీ గ్రాట్యుటీ చూడటానికి చేరిన తేదీ, చివరి రోజు నమోదు చేయండి.",
    "Enter the date you joined and your last working day.": "మీరు చేరిన తేదీ, మీ చివరి పని దినం నమోదు చేయండి.",
    "Now enter your last working day to see your gratuity.": "ఇప్పుడు మీ గ్రాట్యుటీ చూడటానికి చివరి పని దినం నమోదు చేయండి.",
    "Your last working day must be on or after the day you joined.": "మీ చివరి పని దినం మీరు చేరిన రోజు లేదా ఆ తర్వాత ఉండాలి.",
    "Enter your monthly basic pay.": "మీ నెలవారీ బేసిక్ జీతం నమోదు చేయండి.",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "ఉద్యోగంలో ఉండగా మీకు చెల్లించిన గ్రాట్యుటీని “మీకు నిజంగా వచ్చినది” కింద నమోదు చేయండి.",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "మీకు చెల్లించిన గ్రాట్యుటీ నమోదు చేయండి. ప్రభుత్వ గ్రాట్యుటీ మీ సర్వీసు నియమాల ప్రకారం ఉంటుంది, కాబట్టి ఈ పేజీ దాన్ని లెక్కించలేదు.",
    "Gratuity paid": "చెల్లించిన గ్రాట్యుటీ", "Gratuity received": "చెల్లించిన గ్రాట్యుటీ",
    "Tax-free": "పన్ను లేనిది", "Taxable": "పన్ను పడేది", "Extra tax this year": "ఈ సంవత్సరం అదనపు పన్ను", "You keep": "మీకు మిగిలేది",
    "Your service": "మీ సర్వీసు", "Years counted": "లెక్కించిన సంవత్సరాలు",
    "A part year over six months counts as a full year": "ఆరు నెలలు మించిన అసంపూర్ణ సంవత్సరం పూర్తి సంవత్సరంగా లెక్క",
    "Completed years only": "పూర్తి చేసిన సంవత్సరాలు మాత్రమే",
    "Monthly wages": "నెలవారీ వేతనం", "Average monthly salary": "సగటు నెలవారీ జీతం",
    "Last 10 months’ basic and DA": "గత 10 నెలల బేసిక్, DA",
    "Gratuity by the formula": "సూత్రం ప్రకారం గ్రాట్యుటీ",
    "Ceiling": "గరిష్ఠ పరిమితి", "The legal ceiling is ₹20 lakh": "చట్టపరమైన గరిష్ఠ పరిమితి ₹20 లక్షలు",
    "You have not qualified yet": "మీకు ఇంకా అర్హత రాలేదు",
    "As above": "పైన ఉన్నట్టే", "The amount you entered": "మీరు నమోదు చేసిన మొత్తం", "As you entered it": "మీరు నమోదు చేసినట్టే",
    "Limit for tax-free": "పన్ను లేని పరిమితి", "₹20 lakh over your career": "మీ కెరీర్ మొత్తంలో ₹20 లక్షలు",
    "Tax-free formula amount": "సూత్రం ప్రకారం పన్ను లేని మొత్తం",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × బేసిక్, DA × సంవత్సరాలు",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × సగటు జీతం × పూర్తి చేసిన సంవత్సరాలు",
    "Tax-free part": "పన్ను లేని భాగం",
    "The least of the limit, the formula amount and the amount paid": "పరిమితి, సూత్రం మొత్తం, చెల్లించిన మొత్తంలో తక్కువది",
    "Taxable part": "పన్ను పడే భాగం", "Added to your salary": "మీ జీతంలో కలిపాం",
    "Extra tax": "అదనపు పన్ను",
    "Tax with the gratuity less tax without it, cess included": "గ్రాట్యుటీతో పన్ను మైనస్ అది లేకుండా పన్ను, సెస్ కలిపి",
    "Your gratuity": "మీ గ్రాట్యుటీ", "Tax-free part plus taxable part": "పన్ను లేని భాగం + పన్ను పడే భాగం",
    "No gratuity is due yet": "ఇంకా గ్రాట్యుటీ రావాల్సి లేదు",
    "Government employees pay no tax on gratuity, under both regimes.": "ప్రభుత్వ ఉద్యోగులు రెండు విధానాల్లోనూ గ్రాట్యుటీపై పన్ను కట్టరు.",
    "Tax on it": "దానిపై పన్ను", "All of it for government staff": "ప్రభుత్వ ఉద్యోగులకు మొత్తం",
    "None while you are still in the job": "ఉద్యోగంలో ఉండగా ఏదీ లేదు", "All of it, added to your salary": "మొత్తం, మీ జీతంలో కలిపి",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“ఉద్యోగంలో ఉండగా చెల్లించిన గ్రాట్యుటీపై పన్ను పడుతుంది.” కాబట్టి మొత్తంపై జీతంగా పన్ను పడుతుంది.",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>ఇంకా ఉద్యోగంలో.</b> ఐదేళ్ల అర్హత సర్వీసు, 15 రోజుల సూత్రం, ₹20 లక్షల పరిమితి ఉద్యోగం వదిలినప్పుడు వచ్చే గ్రాట్యుటీకి వర్తిస్తాయి, కాబట్టి ఇక్కడ వాడలేదు.",
    "Still in the job.": "ఇంకా ఉద్యోగంలో.",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "ఐదేళ్ల అర్హత సర్వీసు, 15 రోజుల సూత్రం, ₹20 లక్షల పరిమితి ఉద్యోగం వదిలినప్పుడు వచ్చే గ్రాట్యుటీకి వర్తిస్తాయి, కాబట్టి ఇక్కడ వాడలేదు.",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>నిర్ణీత కాల కాంట్రాక్ట్.</b> సామాజిక భద్రతా కోడ్ ప్రకారం ఒక సంవత్సరం తర్వాత, మీ సర్వీసుకు అనుపాతంలో గ్రాట్యుటీ వస్తుంది.",
    "Fixed-term contract.": "నిర్ణీత కాల కాంట్రాక్ట్.",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "సామాజిక భద్రతా కోడ్ ప్రకారం ఒక సంవత్సరం తర్వాత, మీ సర్వీసుకు అనుపాతంలో గ్రాట్యుటీ వస్తుంది.",
    "The 50% rule.": "50% నియమం.", "Ceiling.": "గరిష్ఠ పరిమితి.",
    "less than a day": "ఒక రోజు కంటే తక్కువ",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 సంవత్సరాలు"),
    (r"^(\d+) days?$", "$1 రోజులు"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 నుంచి $2 వరకు, చివరి రోజుతో కలిపి"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "నెల వేతనం × 15 ÷ 26 × $1 సంవత్సరాలు"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "సగటు నెలవారీ జీతం × 15 ÷ 30 × $1 పూర్తి చేసిన సంవత్సరాలు"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "బేసిక్, DA $1 మీ మొత్తం జీతంలో సగం కంటే తక్కువ, కాబట్టి వేతనం $2 లో 50%"),
    (r"^You need (\d+) years of service for this kind of exit$", "ఈ రకమైన నిష్క్రమణకు $1 సంవత్సరాల సర్వీసు కావాలి"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "కెరీర్ మొత్తంలో ₹20 లక్షలు, మైనస్ ఇంతకు ముందు వాడిన $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "మీ గ్రాట్యుటీ: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "ఈ గ్రాట్యుటీ మొత్తం $1$2$3 పై పన్ను పడుతుంది"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "మీ $1$2$3 గ్రాట్యుటీ పూర్తిగా పన్ను లేనిది"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "ఉద్యోగంలో ఉండగా వచ్చిన గ్రాట్యుటీలో పన్ను లేని భాగం ఉండదు. ఇది మీ జీతంలో కలుస్తుంది, దీనిపై సుమారు $1 పన్ను పడుతుంది."),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 పన్ను లేనిది, $2 పై పన్ను పడుతుంది, సుమారు $3. లెక్కించిన సర్వీసు: $4."),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "పూర్తిగా పన్ను లేనిది. లెక్కించిన సర్వీసు: $1."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "మీ సర్వీసు $1, ఈ రకమైన నిష్క్రమణకు $2 సంవత్సరాలు కావాలి. చివరి రోజుకు సూత్రం ప్రకారం $3 వచ్చేది. మీరు దగ్గరలో ఉన్నారు; మీ సర్వీసును ఐదేళ్లుగా లెక్కిస్తారేమో HR ని అడగండి."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "మీ సర్వీసు $1, ఈ రకమైన నిష్క్రమణకు $2 సంవత్సరాలు కావాలి. చివరి రోజుకు సూత్రం ప్రకారం $3 వచ్చేది."),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "పన్ను అంటే పన్ను పడే భాగంతో, అది లేకుండా మీ $1 పన్నులో తేడా, $2 విధానం రేట్లపై. " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "పన్ను అంటే దానితో, అది లేకుండా మీ $1 పన్నులో తేడా, $2 విధానం రేట్లపై. " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% నియమం.</b> మీ బేసిక్, DA మొత్తం జీతంలో సగం కంటే తక్కువ, కాబట్టి లేబర్ కోడ్‌లు మీ వేతనాన్ని $1 కి పెంచుతాయి. "
     "పన్ను లేని భాగం మాత్రం బేసిక్, DA ($2) నుంచే లెక్కిస్తారు, కాబట్టి గ్రాట్యుటీలో $3 పై పన్ను పడుతుంది."),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "మీ బేసిక్, DA మొత్తం జీతంలో సగం కంటే తక్కువ, కాబట్టి లేబర్ కోడ్‌లు మీ వేతనాన్ని $1 కి పెంచుతాయి. "
     "పన్ను లేని భాగం మాత్రం బేసిక్, DA ($2) నుంచే లెక్కిస్తారు, కాబట్టి గ్రాట్యుటీలో $3 పై పన్ను పడుతుంది."),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>గరిష్ఠ పరిమితి.</b> సూత్రం ప్రకారం $1 వస్తుంది, కానీ చట్టం ప్రకారం గ్రాట్యుటీ ₹20 లక్షలకు పరిమితం. యజమాని దానికి మించి ఇచ్చేది వారి ఇష్టం, దానిపై పన్ను పడుతుంది."),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "సూత్రం ప్రకారం $1 వస్తుంది, కానీ చట్టం ప్రకారం గ్రాట్యుటీ ₹20 లక్షలకు పరిమితం. యజమాని దానికి మించి ఇచ్చేది వారి ఇష్టం, దానిపై పన్ను పడుతుంది."),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "నా గ్రాట్యుటీ $1 అవుతుంది, అందులో $2 పన్ను లేనిది."),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "ఉద్యోగంలో ఉండగా వచ్చిన నా గ్రాట్యుటీ $1, మొత్తంపై పన్ను."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>ఏడాది కంటే తక్కువ విషయం తేలలేదు.</b> నిర్ణీత కాలం ముగిసినప్పుడు సెక్షన్ 53 ఐదేళ్ల షరతును తీసేస్తుంది, ఏడాది కనీస కాలాన్ని చెప్పదు. కానీ గ్రాట్యుటీ “ఏడాది నిరంతర సర్వీసు తర్వాత” మొదలవుతుందని ప్రభుత్వ ప్రెస్ నోట్లు చెబుతున్నాయి. యజమాని నిరాకరించవచ్చు; కారణాన్ని రాతపూర్వకంగా అడగండి.",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "ఇది చివరి తేదీ వరకు సాగిన రాతపూర్వక కాంట్రాక్ట్‌కు. మీరు ముందే రాజీనామా చేసి ఉంటే, ఐదేళ్ల షరతు ఇంకా వర్తించవచ్చు.",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "సంవత్సరంలో కొంత భాగాన్ని ఎలా లెక్కించాలో కోడ్ స్పష్టంగా చెప్పదు, కాబట్టి దీన్ని అంచనాగా తీసుకోండి. ఈ పేజీలో చూపిన పన్ను ప్రధాన ఫలితంపై, ఈ మొత్తంపై కాదు.",
    "Contract ended, death, still working, government job":
        "కాంట్రాక్ట్ ముగిసింది, మరణం, ఇంకా ఉద్యోగంలో, ప్రభుత్వ ఉద్యోగం",
    "DA and total pay. Can raise your gratuity":
        "DA, మొత్తం జీతం. దీనివల్ల గ్రాట్యుటీ పెరగవచ్చు",
    "Salary, regime and age":
        "జీతం, విధానం, వయసు",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "ఏడాది కంటే తక్కువ విషయం తేలలేదు. నిర్ణీత కాలం ముగిసినప్పుడు సెక్షన్ 53 ఐదేళ్ల షరతును తీసేస్తుంది, ఏడాది కనీస కాలాన్ని చెప్పదు. కానీ గ్రాట్యుటీ “ఏడాది నిరంతర సర్వీసు తర్వాత” మొదలవుతుందని ప్రభుత్వ ప్రెస్ నోట్లు చెబుతున్నాయి. యజమాని నిరాకరించవచ్చు; కారణాన్ని రాతపూర్వకంగా అడగండి.",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "సర్వీసు కచ్చితమైన సమయం ప్రకారం: సుమారు $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "నిర్ణీత కాల కాంట్రాక్ట్ గ్రాట్యుటీని “అనుపాత ప్రాతిపదికన” చెల్లించాలని సామాజిక భద్రతా కోడ్, 2020 చెబుతుంది: మీరు పనిచేసిన సమయానికి తగ్గట్టు. కచ్చితంగా $1 లెక్కిస్తే: $2 × 15 ÷ 26 × $3 సంవత్సరాలు = $4$5."),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "ఉద్యోగి మరణిస్తే, గ్రాట్యుటీని “అనుపాత ప్రాతిపదికన” చెల్లించాలని సామాజిక భద్రతా కోడ్, 2020 చెబుతుంది: పనిచేసిన సమయానికి తగ్గట్టు. వైకల్యం విషయంలో అది ఇలా చెప్పదు. కచ్చితంగా $1 లెక్కిస్తే: $2 × 15 ÷ 26 × $3 సంవత్సరాలు = $4$5."),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", $1 గరిష్ఠ పరిమితికి కుదించినది"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "ఈ పేజీ ప్రధాన ఫలితం $1 చూపిస్తుంది, ఎందుకంటే అది పూర్తి సంవత్సరాలనే లెక్కిస్తుంది."),
]
