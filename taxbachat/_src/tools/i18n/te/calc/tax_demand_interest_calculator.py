"""Telugu page te/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate, days and rounding step in RATES, read here too),
static/t/demand-interest.js. The month-counting words are the same as on this language's TDS late interest page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="పన్ను డిమాండ్ పై వడ్డీ",
    title="పన్ను డిమాండ్ వడ్డీ కాలిక్యులేటర్ (సెక్షన్ 411), తెలుగులో" + " | " + C.SITE_NAME,
    desc=f"డిమాండ్ నోటీసు వచ్చిందా? కట్టడానికి {_N} రోజుల చివరి తేదీ, ఆ తర్వాత నెలకు {_R} వడ్డీ, వాయిదాలు లేదా వడ్డీ మాఫీ ఎప్పుడు అడగాలో చూడండి.",
    blurb=f"డిమాండ్ నోటీసు చివరి తేదీ, ఆ తర్వాత నెలకు {_R} వడ్డీ, వాయిదాలు, మాఫీ దారులు.",
    h1="పన్ను డిమాండ్ వడ్డీ కాలిక్యులేటర్",
    lede="ఆదాయపు పన్ను శాఖ నుంచి డిమాండ్ నోటీసు (notice of demand) వస్తే. మొత్తం, నోటీసు అందిన తేదీ, మీరు కట్టినది చేర్చండి. కట్టడానికి చివరి తేదీ, ఆ తర్వాత ప్రతి నెల వడ్డీ, వాయిదాలు, ఎక్కువ సమయం లేదా వడ్డీ మాఫీ ఎప్పుడు అడగవచ్చో చూడండి.",
    small="1 ఏప్రిల్ 2026 నుంచి అందిన డిమాండ్ నోటీసులకు, ఆదాయపు పన్ను చట్టం, 2025 ప్రకారం. ప్రతి చెల్లింపు నోటీసు మొత్తం నుంచి తగ్గుతుంది, ముందుది ముందు. ఇది ఒక వర్క్\u200cషీట్ (worksheet): కట్టాల్సినది ఇ-ఫైలింగ్ పోర్టల్\u200cలో చూపిన డిమాండ్." + " " + SHORT,
    secs=[("చట్టం ఏం చెబుతుంది", [
        f"నోటీసు అందిన రోజు నుంచి {_N} రోజుల్లో కట్టండి, లేదా నోటీసులో రాసిన తక్కువ గడువులో (సెక్షన్ 411(1), పాత 220(1)).",
        f"ఆ తర్వాత చివరి తేదీ మరుసటి రోజు నుంచి కట్టిన రోజు వరకు, ప్రతి నెలకు లేదా నెలలో భాగానికి {_R} సాధారణ వడ్డీ (సెక్షన్ 411(3), పాత 220(2)). నెలలో భాగం పూర్తి నెలగా లెక్క (రూల్ 269(b)), మొత్తాన్ని {_RS} గుణిజానికి తగ్గిస్తారు (రూల్ 269(c)).",
        "ఏ నెల అనేది చట్టం పాఠం నిర్ణయించదు: ఈ పేజీ గడువు మొదలు నుంచి నెలలు లెక్కిస్తుంది, మీరు క్యాలెండర్ నెలలు ఎంచుకోకపోతే, ఇంకో విధానం ఫలితం కూడా చూపుతుంది. ప్రతి చెల్లింపు నోటీసు మొత్తం నుంచి తగ్గుతుంది, ముందుది ముందు; శాఖ చెల్లింపును పన్ను, వడ్డీలకు ఎలా పంచుతుందో ఇక్కడ ఖచ్చితం కాదు.",
    ]), ("వాయిదాలు, మాఫీ, అప్పీల్", [
        "ఎక్కువ సమయం లేదా వాయిదాలు: చివరి తేదీకి ముందే అసెస్సింగ్ ఆఫీసర్ (Assessing Officer) కు దరఖాస్తు చేయండి (సెక్షన్ 411(5)). తర్వాత ఏదైనా వాయిదా తప్పితే, మిగిలిన మొత్తం అంతా ఆ రోజు నుంచే డిఫాల్ట్ (సెక్షన్ 411(11)).",
        "వడ్డీ మాఫీ: మూడు షరతులూ ఉంటే దరఖాస్తుపై వడ్డీ తగ్గించవచ్చు లేదా మాఫీ చేయవచ్చు: కట్టడం నిజమైన కష్టం, ఆలస్యం మీ చేతుల్లో లేనిది, మీరు అసెస్\u200cమెంట్, వసూలులో సహకరించారు (సెక్షన్ 411(7)). దరఖాస్తు అందిన నెల చివరి నుంచి 12 నెలల్లో ఉత్తర్వు (సెక్షన్ 411(8)).",
        "అప్పీల్ చేస్తే: అప్పీల్ పెండింగ్\u200cలో ఉన్నప్పుడు వివాదంలోని మొత్తంపై అసెస్సింగ్ ఆఫీసర్ మిమ్మల్ని డిఫాల్ట్\u200cగా చూడకపోవచ్చు (సెక్షన్ 411(12)); దీంతో వసూలు ఆగుతుంది, వడ్డీ కాదు. అప్పీల్\u200cలో డిమాండ్ తగ్గితే వడ్డీ కూడా తగ్గుతుంది, ఎక్కువ కట్టినది తిరిగి వస్తుంది (సెక్షన్ 411(6)). సెక్షన్ 439 జరిమానా డిమాండ్\u200cపై అప్పీల్ ఉత్తర్వు తేదీ వరకు వడ్డీ లేదు (సెక్షన్ 411(3)(b), ఫైనాన్స్ యాక్ట్, 2026).",
        "1 ఏప్రిల్ 2026 ముందు అందిన నోటీసు 1961 చట్టం (సెక్షన్ 220) కిందకు వస్తుంది; దాని లెక్క ఇక్కడ లేదు.",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "తాకిన క్యాలెండర్ నెలలు",
    "months from the start date": "ప్రారంభ తేదీ నుంచి నెలలు",
    "calendar months": "క్యాలెండర్ నెలలు",
    "months counted from the start date": "ప్రారంభ తేదీ నుంచి లెక్కించిన నెలలు",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "నెలలో భాగాన్ని ఇలా లెక్కించండి",
    "Each calendar month touched":
        "తాకిన ప్రతి క్యాలెండర్ నెల",
    "Months from the start date":
        "ప్రారంభ తేదీ నుంచి నెలలు",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "చట్టం “every month or part of a month” అంటుంది కానీ ఏ రకమైన నెలో చెప్పదు. క్యాలెండర్ నెలలు అంతే లేదా ఎక్కువ ఇస్తాయి.",
    "The notice of demand":
        "డిమాండ్ నోటీసు",
    "Amount in the notice":
        "నోటీసులోని మొత్తం",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "డిమాండ్ నోటీసులో అడిగిన పన్ను, వడ్డీ లేదా జరిమానా",
    "Date the notice was served on you":
        "నోటీసు మీకు అందిన తేదీ",
    "The day you received it, not the date printed on it":
        "మీకు అందిన రోజు, దానిపై ముద్రించిన తేదీ కాదు",
    "Days allowed to pay":
        "కట్టడానికి ఇచ్చిన రోజులు",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"ఖాళీగా వదిలితే {_N}. నోటీసులో తక్కువ గడువు ఇస్తేనే చేర్చండి",
    "What you have paid":
        "మీరు కట్టినది",
    "Paid on":
        "కట్టిన తేదీ",
    "Blank if nothing is paid yet":
        "ఇంకా ఏమీ కట్టకపోతే ఖాళీగా వదలండి",
    "Blank if nothing more was paid":
        "ఇంకేమీ కట్టకపోతే ఖాళీగా వదలండి",
    "Work out interest up to":
        "ఈ తేదీ వరకు వడ్డీ లెక్కించండి",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "మిగిలిన మొత్తానికి: మీరు కట్టాలనుకుంటున్న రోజు. ఖాళీగా వదిలితే ఈరోజు",
    "Appeal, and counting months":
        "అప్పీల్, నెలల లెక్క",
    "Have you filed an appeal against this demand?":
        "ఈ డిమాండ్\u200cపై మీరు అప్పీల్ చేశారా?",
    "Interest on this demand":
        "ఈ డిమాండ్ పై వడ్డీ",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "వడ్డీ చూడటానికి నోటీసులోని మొత్తం, అది అందిన తేదీ చేర్చండి.",
    "Understand the notice":
        "నోటీసును అర్థం చేసుకోండి",
    "Check a 143(1) intimation":
        "143(1) ఇంటిమేషన్ తనిఖీ చేయండి",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "రేట్లు లోడ్ కాలేదు. పేజీని మళ్లీ లోడ్ చేయండి.",
    "Enter the amount in the notice and the date it was served on you.":
        "నోటీసులోని మొత్తం, అది మీకు అందిన తేదీ చేర్చండి.",
    "The amount can’t be below zero.":
        "మొత్తం సున్నా కంటే తక్కువ ఉండకూడదు.",
    "A payment can’t be below zero.":
        "చెల్లింపు సున్నా కంటే తక్కువ ఉండకూడదు.",
    "Each payment needs both an amount and the date it was paid.":
        "ప్రతి చెల్లింపుకు మొత్తం, కట్టిన తేదీ రెండూ కావాలి.",
    "A payment can’t be dated before the notice was served.":
        "చెల్లింపు తేదీ నోటీసు అందక ముందుది కాకూడదు.",
    "The payments add up to more than the amount in the notice.":
        "చెల్లింపుల మొత్తం నోటీసులోని మొత్తం కంటే ఎక్కువ.",
    "The date to work out interest up to can’t be before the notice was served.":
        "వడ్డీ లెక్కించే తేదీ నోటీసు అందక ముందుది కాకూడదు.",
    "As you entered":
        "మీరు చేర్చినట్లు",
    "Last date to pay, section 411(1)":
        "కట్టడానికి చివరి తేదీ, సెక్షన్ 411(1)",
    "Paid by the last date: no interest":
        "చివరి తేదీలోగా కట్టారు: వడ్డీ లేదు",
    "Interest in all, section 411(3)":
        "మొత్తం వడ్డీ, సెక్షన్ 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>అప్పీల్ చేశారు.</b> అప్పీల్ పెండింగ్\u200cలో ఉన్నప్పుడు వివాదంలోని మొత్తంపై అసెస్సింగ్ ఆఫీసర్ మిమ్మల్ని డిఫాల్ట్\u200cగా చూడకపోవచ్చు (సెక్షన్ 411(12)). దీంతో వసూలు ఆగుతుంది, కానీ వడ్డీ ఆగదు. అప్పీల్\u200cలో డిమాండ్ తగ్గితే వడ్డీ కూడా తగ్గుతుంది, ఎక్కువ కట్టినది తిరిగి ఇస్తారు (సెక్షన్ 411(6)).",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "ఈ డిమాండ్ సెక్షన్ 439 జరిమానాది అయితే, అప్పీల్ ఉత్తర్వు తేదీ వరకు వడ్డీ పడదు (సెక్షన్ 411(3)(b)).",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>మాఫీ.</b> ఈ వడ్డీ కట్టడం నిజమైన కష్టమైతే, ఆలస్యం మీ చేతుల్లో లేనిదైతే, మీరు అసెస్\u200cమెంట్, వసూలులో సహకరించి ఉంటే, దాన్ని తగ్గించమని లేదా మాఫీ చేయమని దరఖాస్తు చేయవచ్చు (సెక్షన్ 411(7)).",
    "No interest on these dates.":
        "ఈ తేదీలకు వడ్డీ లేదు.",
    "No interest <em>on these dates</em>":
        "<em>ఈ తేదీలకు</em> వడ్డీ లేదు",
    "No interest on these dates": "ఈ తేదీలకు వడ్డీ లేదు",
    "Last date to pay":
        "కట్టడానికి చివరి తేదీ",
    "Interest starts":
        "వడ్డీ మొదలు",
    "Paid":
        "కట్టినది",
    "Still unpaid":
        "ఇంకా బాకీ",
    "Interest":
        "వడ్డీ",
    "Total with the unpaid amount":
        "బాకీతో కలిపి మొత్తం",
    "Step":
        "దశ",
    "How":
        "ఎలా",
    "Amount":
        "మొత్తం",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "చెల్లింపు $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "వడ్డీ: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "కట్టడానికి చివరి తేదీ: $1. నెలల లెక్క విధానం: $2."),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "ఇది ఆదాయపు పన్ను చట్టం, 2025 ప్రకారం $1 నుంచి అందిన నోటీసులకు. అంతకు ముందు నోటీసుకు ఆ తేదీ ముందు కాలానికి 1961 చట్టం (సెక్షన్ 220) వర్తిస్తుంది."),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "కట్టడానికి ఇచ్చిన రోజులు $1 కంటే ఎక్కువ ఉండకూడదు (సెక్షన్ 411(1))."),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 నుంచి $1 రోజులు, నోటీసు అందిన రోజు"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 న $1 కట్టారు"),
    (r"^Still unpaid: " + A + r"$",
     "ఇంకా బాకీ: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 నాటికి చివరి తేదీ దాటలేదు: వడ్డీ లేదు"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 నుంచి $2 వరకు: $3 ($4). $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>లెక్కించే ఇంకో విధానం.</b> $1 తో వడ్డీ $3 బదులు $2 అవుతుంది. చట్టం ఏ నెల అని చెప్పదు."),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "వడ్డీ లెక్కించే ముందు ప్రతి మొత్తాన్ని $1 గుణిజానికి తగ్గించారు (రూల్ 269(c))."),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>ఎక్కువ సమయం లేదా వాయిదాలు కావాలా?</b> $1 ముందే అసెస్సింగ్ ఆఫీసర్ (Assessing Officer) కు దరఖాస్తు చేయండి (సెక్షన్ 411(5))."),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>చివరి తేదీ దాటింది.</b> బాకీపై నెలకు $1 వడ్డీ నడుస్తుంది, మిమ్మల్ని డిఫాల్ట్ (in default) గా చూస్తారు (సెక్షన్ 411(10))."),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "పన్ను డిమాండ్ పై వడ్డీ: $2 నోటీసుపై $1, కట్టడానికి చివరి తేదీ $3. TaxBachat లో లెక్కించినది; సలహా కాదు."),
]
