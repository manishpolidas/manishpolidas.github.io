"""Telugu page te/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.te.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "సాధారణంగా ఇలాగే జరుగుతుంది; మీ యజమాని పేరోల్ వేరుగా ఉండవచ్చు."

PAGE = dict(
    name="మిగిలిన సంవత్సరానికి TDS",
    title=f"మిగిలిన సంవత్సరానికి TDS: జనవరి నుంచి మార్చి పేస్లిప్‌లు, తెలుగులో | {C.SITE_NAME}",
    desc="సంవత్సర పన్ను, ఇప్పటి వరకు కట్ అయిన TDS నమోదు చేయండి: మార్చి వరకు మిగిలిన నెలల్లో ప్రతి నెలా జీతం నుంచి ఎంత TDS కట్ అవుతుంది, మీరు ఇప్పటికే ఎక్కువ కట్టారా.",
    blurb="మార్చి వరకు మిగిలిన నెలల్లో మీ పేస్లిప్ నుంచి ప్రతి నెలా ఎంత TDS కట్ అవుతుంది.",
    h1="మిగిలిన సంవత్సరానికి TDS",
    lede="మీ సంవత్సర పన్ను, ఇప్పటి వరకు యజమాని కట్ చేసిన TDS నమోదు చేయండి. జీతం నుంచి ఇంకా ఎంత పన్ను కట్ కావాలి, మార్చి వరకు ప్రతి నెలా "
         "అది ఎంత అవుతుంది, మీరు ఇప్పటికే అవసరానికి మించి కట్టారా చూడండి.",
    small=f"ఒకే యజమాని నుంచి జీతం పొందే నివాసికి, పన్ను సంవత్సరం {Y}. మిగిలిన పన్నును మిగిలిన నెలలకు సమానంగా పంచాం, దగ్గరి రూపాయికి, "
          "మిగిలిన ఒకటి రెండు రూపాయలు చివరి నెలలో. సాధారణంగా ఇలాగే జరుగుతుంది; మీ యజమాని పేరోల్ వేరుగా ఉండవచ్చు, "
          "ఉదాహరణకు బోనస్, ఆలస్య డిక్లరేషన్ లేదా అంగీకరించని రుజువుల తర్వాత. " + SHORT,
    secs=[("ఇది ఎలా పనిచేస్తుంది", [
        "యజమాని జీతం ఇచ్చేటప్పుడు TDS కట్ చేస్తారు (ఆదాయపు పన్ను చట్టం, 2025 లోని సెక్షన్ 392(1)), సంవత్సర అంచనా ఆదాయం, మినహాయింపులు, విధానం ఆధారంగా.",
        "ప్రతి నెలా పేరోల్ సంవత్సరం మొత్తం పన్ను లెక్కించి, ఇప్పటి వరకు కట్ అయిన TDS తీసేసి, మిగతాదాన్ని మిగిలిన నెలలతో భాగిస్తుంది. ఈ పేజీ మీ అంకెలతో అదే చేస్తుంది.",
        "ఈ నెల కూడా లెక్కలోకి వస్తుంది: జనవరిలో 3 నెలలు మిగులుతాయి (జనవరి, ఫిబ్రవరి, మార్చి), ఫిబ్రవరిలో 2, మార్చిలో 1. ఏప్రిల్ నుంచి డిసెంబర్ వరకు, "
        "మార్చి వరకు నెలలు, ఈ నెలతో కలిపి: ఏప్రిల్‌లో 12, డిసెంబర్‌లో 4. తేదీ భారతదేశానిదిగా తీసుకుంటాం.",
        "ఇప్పటి వరకు TDS సంవత్సర పన్ను కంటే ఎక్కువైతే పేరోల్ సాధారణంగా ఇంకేమీ కట్ చేయదు. ఎక్కువ కట్ అయిన డబ్బు రిటర్న్ ఫైల్ చేసినప్పుడు రీఫండ్‌గా తిరిగి వస్తుంది.",
        "ఏ నెలా మిగలకపోతే మిగిలిన పన్ను ఈ సంవత్సరం జీతం నుంచి కట్ కాదు: రిటర్న్ ఫైల్ చేసే ముందు మీరే కట్టండి."])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "ఈ అంకెలు ఒక లింక్ నుంచి వచ్చాయి, కాబట్టి సేవ్ కావు, మీరు సేవ్ చేసిన అంకెలు మారవు.",
    "Keep these": "వీటిని ఉంచండి",
    "March": "మార్చి", "Information, not advice.": "సమాచారం, సలహా కాదు.",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "మీ పన్ను, TDS",
    "Tax for the year, estimated": "సంవత్సర పన్ను, అంచనా",
    "TDS deducted so far": "ఇప్పటి వరకు కట్ అయిన TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "ఏప్రిల్ నుంచి మీ పేస్లిప్‌లపై TDS కలపండి, లేదా మీ చివరి పేస్లిప్ నుంచి చూడండి",
    "Months left, this month included": "మిగిలిన నెలలు, ఈ నెలతో కలిపి",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "ఖాళీగా వదిలితే భారతదేశంలో ఈనాటి తేదీ నుంచి లెక్కిస్తాం: జనవరి 3, ఫిబ్రవరి 2, మార్చి 1; ఏప్రిల్ నుంచి డిసెంబర్, మార్చి వరకు నెలలు ఈ నెలతో కలిపి",
    "Your TDS to March": "మార్చి వరకు మీ TDS",
    "Enter your tax for the year to see the months left.": "మిగిలిన నెలలు చూడటానికి మీ సంవత్సర పన్ను నమోదు చేయండి.",
    "Check your figures": "మీ అంకెలు సరిచూడండి",
    "The tax for the year and the TDS so far can’t be below zero.": "సంవత్సర పన్ను, ఇప్పటి వరకు TDS సున్నా కంటే తక్కువ ఉండకూడదు.",
    "Check the months left": "మిగిలిన నెలలు సరిచూడండి",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "మిగిలిన నెలలు 0 నుంచి 12 మధ్య పూర్ణ సంఖ్య. భారతదేశంలో ఈనాటి తేదీ నుంచి లెక్కించడానికి ఖాళీగా వదలండి.",
    "No months are left in this tax year": "ఈ పన్ను సంవత్సరంలో ఏ నెలా మిగల్లేదు",
    "The TDS so far matches the tax for the year.": "ఇప్పటి వరకు TDS సంవత్సర పన్నుతో సరిపోతుంది.",
    "No more TDS is needed": "ఇంకా TDS అవసరం లేదు", "Nothing to deduct": "కట్ చేయాల్సింది ఏమీ లేదు",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "సంవత్సరానికి మీ యజమాని సొంత అంకె ఎక్కువైతే వారు ఇంకా కట్ చేయవచ్చు. అది ఎక్కువ అనిపిస్తే పేరోల్‌ను వారి లెక్క అడగండి.",
    "Tax for the year": "సంవత్సర పన్ను", "Paid over the tax for the year": "సంవత్సర పన్ను కంటే ఎక్కువ కట్టినది",
    "Tax left": "మిగిలిన పన్ను", "Months left": "మిగిలిన నెలలు", "TDS each month from now": "ఇప్పటి నుంచి నెలకు TDS",
    "In March, with the rupees left over": "మార్చిలో, మిగిలిన రూపాయలతో", "Average a month so far": "ఇప్పటి వరకు నెల సగటు",
    "Refund when you file, on these figures": "ఈ అంకెల ప్రకారం ఫైల్ చేసినప్పుడు రీఫండ్",
    "As you entered": "మీరు నమోదు చేసినట్టే", "Less TDS so far": "తీసివేయండి: ఇప్పటి వరకు TDS", "Paid over": "ఎక్కువ కట్టినది",
    "TDS so far minus the tax for the year": "ఇప్పటి వరకు TDS మైనస్ సంవత్సర పన్ను",
    "Tax for the year minus TDS so far": "సంవత్సర పన్ను మైనస్ ఇప్పటి వరకు TDS",
    "Each month": "నెలకు", "Average so far": "ఇప్పటి వరకు సగటు", "Each month from now": "ఇప్పటి నుంచి నెలకు",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "సమాచారం, సలహా కాదు. సమానంగా పంచడం సాధారణ పేరోల్ పద్ధతి; మీ యజమాని తుది TDS ను తమ రికార్డులు, అంగీకరించిన రుజువులు, బోనస్ ఆధారంగా లెక్కిస్తారు.",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "మిగిలిన నెలలు, ఈ నెలతో కలిపి: జనవరి 3, ఫిబ్రవరి 2, మార్చి 1; ఏప్రిల్ నుంచి డిసెంబర్, మార్చి వరకు నెలలు. దగ్గరి రూపాయికి రౌండ్ చేశాం; మిగిలినది చివరి నెలలో.",
    "I worked out my TDS for the rest of the year.": "మిగిలిన సంవత్సరానికి నా TDS లెక్కించాను.",
    "Cut the tax before 31 March": "31 మార్చి లోపు పన్ను తగ్గించండి",
    "Check your declaration and proofs": "మీ డిక్లరేషన్, రుజువులు సరిచూడండి",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 నుంచి మార్చి"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "పన్ను సంవత్సరం $1 కి మీ మొత్తం పన్ను, సెస్ (cess) తో"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "సంవత్సర పన్ను తెలియదా? $1ఆదాయపు పన్ను కాలిక్యులేటర్$2 లో లెక్కించి ఇక్కడికి తిరిగి రండి."),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 పన్ను ఇంకా కట్టాలి. ఇది ఇక ఈ సంవత్సరం జీతం నుంచి కట్ కాదు: రిటర్న్ ఫైల్ చేసే ముందు మీరే కట్టండి."),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "మీరు సంవత్సర పన్ను కంటే $1 ఎక్కువ కట్టారు. రిటర్న్ ఫైల్ చేసినప్పుడు ఇది రీఫండ్‌గా తిరిగి వస్తుంది."),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "ఇంకా TDS లేదు: మీరు <em>$1</em> ఎక్కువ కట్టారు"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "ఇప్పటి వరకు TDS సంవత్సర పన్ను కంటే ఎక్కువ, కాబట్టి $1 లో పేరోల్ సాధారణంగా ఇంకేమీ కట్ చేయదు. ఎక్కువ కట్ అయిన $2 రిటర్న్ ఫైల్ చేసినప్పుడు రీఫండ్‌గా తిరిగి వస్తుంది. " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "ఇప్పటి వరకు TDS సంవత్సర పన్నును ఇప్పటికే కవర్ చేస్తుంది, కాబట్టి $1 లో పేరోల్ సాధారణంగా ఏమీ కట్ చేయదు. " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "సంవత్సరానికి పన్ను లేదు, కాబట్టి $1 లో కట్ చేయాల్సిన TDS లేదు."),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 లో నెలకు సుమారు <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "మార్చిలో సుమారు <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "మిగిలిన పన్ను $1, $2 కి సమానంగా పంచాం, మార్చిలో $3. " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "మిగిలిన పన్ను $1, $2 కి సమానంగా పంచాం. " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>ఇంతకు ముందు కంటే ఎక్కువ:</b> ఇప్పటి వరకు మీ నెల సగటు $2 కంటే నెలకు $1 ఎక్కువ ($4 లో $3)."),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>ఇంతకు ముందు కంటే తక్కువ:</b> ఇప్పటి వరకు మీ నెల సగటు $2 కంటే నెలకు $1 తక్కువ ($4 లో $3)."),
    (r"^The same as your average so far of " + A + r" a month\.$", "ఇప్పటి వరకు మీ నెల సగటు $1 తో సమానం."),
    (r"^" + _N + r" as you entered$", "$1, మీరు నమోదు చేసినట్టు"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "భారతదేశంలో ఈనాటి తేదీ ($2) నుంచి $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, దగ్గరి రూపాయికి రౌండ్ చేసి"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 కి నా TDS: నెలకు సుమారు $2."),
]
