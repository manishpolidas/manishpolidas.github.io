"""Telugu page te/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.te.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " కొన్ని రోజులు ముందే కట్టండి: 31 మార్చి తర్వాత చేసిన జమ తర్వాతి పన్ను సంవత్సరంలో లెక్కకు వస్తుంది."

PAGE = dict(
    name="PPF, సుకన్య ఖాతాలను యాక్టివ్‌గా ఉంచండి",
    title=f"PPF, సుకన్య సమృద్ధి: 31 మార్చి లోపు కనీస జమ, తెలుగులో | {C.SITE_NAME}",
    desc="PPF లేదా సుకన్య సమృద్ధి ఖాతా నిలిచిపోకుండా 31 మార్చి లోగా కనీసం ఎంత జమ చేయాలి, నిలిచిన ఖాతాను మళ్లీ ప్రారంభించడానికి ఎంత అవుతుంది.",
    blurb="31 మార్చి లోగా PPF, సుకన్యలో కనీస జమ, నిలిచిన ఖాతాను మళ్లీ ప్రారంభించే ఖర్చు.",
    h1="31 మార్చి లోపు మీ PPF, సుకన్య సమృద్ధి ఖాతాలను యాక్టివ్‌గా ఉంచండి",
    lede=f"PPF ఖాతాలో ప్రతి పన్ను సంవత్సరం కనీసం {_inr(_KP['min'])}, సుకన్య సమృద్ధి ఖాతాలో కనీసం {_inr(_KS['min'])} జమ కావాలి, "
         "లేకపోతే ఖాతా నిలిచిపోతుంది. మీ ఖాతాలు ఎంచుకుని, జమ చేయని సంవత్సరాలు నమోదు చేయండి: ఈ సంవత్సరం కనీస జమ, ఖాతాను మళ్లీ ప్రారంభించే ఖర్చు, "
         "31 మార్చి క్యాలెండర్ రిమైండర్ కనిపిస్తాయి.",
    small="కనీసం కంటే తక్కువ జమ అయిన పూర్తి పన్ను సంవత్సరాలను (ఏప్రిల్ నుంచి మార్చి) లెక్కించాం. అంకెలు పథకాల ప్రచురించిన నియమాల నుంచి; ఖచ్చితమైన మొత్తాన్ని "
          "మీరు దరఖాస్తు చేసినప్పుడు మీ పోస్టాఫీసు లేదా బ్యాంక్ లెక్కిస్తుంది. 31 మార్చి వరకు రోజులు భారతదేశంలో ఈనాటి తేదీ నుంచి లెక్కిస్తాం. " + SHORT,
    secs=[("ఈ పేజీ నియమాలు", [
        f"ప్రతి పన్ను సంవత్సరం కనీస జమ: PPF {_inr(_KP['min'])}, సుకన్య సమృద్ధి {_inr(_KS['min'])}. ఒక పన్ను సంవత్సరంలో గరిష్ఠం: PPF {_inr(_KP['max'])}, సుకన్య {_inr(_KS['max'])}.",
        "కనీస జమ తప్పితే PPF ఖాతా “నిలిపివేయబడుతుంది” (discontinued): మళ్లీ ప్రారంభించే వరకు రుణం గానీ, పాక్షిక విత్‌డ్రా గానీ ఉండదు. సుకన్య ఖాతా “డిఫాల్ట్‌లో” (under default) పడుతుంది.",
        f"మెచ్యూరిటీకి ముందు PPF ను మళ్లీ ప్రారంభించండి: జమ చేయని ప్రతి సంవత్సరానికి {_inr(_KP['min'])}, {_inr(_KP['fee'])} ఫీజు.",
        f"ఖాతా తెరిచిన {_KS['payYears']} సంవత్సరాల్లోగా సుకన్యను క్రమబద్ధీకరించండి (regularise): జమ చేయని ప్రతి సంవత్సరానికి {_inr(_KS['min'])}, ప్రతి సంవత్సరానికి "
        f"{_inr(_KS['penalty'])} జరిమానా.",
        f"అలాగే వదిలేసినా జమ అయిన మొత్తంపై వడ్డీ వస్తూనే ఉంటుంది. కానీ PPF మెచ్యూర్ అయి మూసే వరకు మీరు మరో PPF ఖాతా తెరవలేరు, సుకన్య "
        f"{_KS['payYears']} సంవత్సరాల తర్వాత క్రమబద్ధీకరించలేరు."]),
          ("PPF ₹50 ఫీజు ఒకసారా, ప్రతి సంవత్సరమా?", [
        "నిలిపివేసిన ఖాతాను మెచ్యూరిటీ కాలంలో యాభై రూపాయల ఫీజు, డిఫాల్ట్ అయిన ప్రతి సంవత్సరానికి ఐదు వందల రూపాయల కనీస జమ బకాయిలతో మళ్లీ ప్రారంభించవచ్చని PPF పథకం, 2019 చెబుతుంది.",
        f"జమ చేయని ప్రతి సంవత్సరానికి {_inr(_KP['min'])} స్పష్టం. {_inr(_KP['fee'])} ఫీజు ఒకసారా ప్రతి సంవత్సరమా అనేది పదాల నుంచి స్పష్టంగా లేదు, కాబట్టి ఈ పేజీ జమ చేయని మొత్తాలు చూపిస్తుంది "
        "కానీ PPF మొత్తం కాదు: ఫీజు గురించి మీ పోస్టాఫీసు లేదా బ్యాంకును అడగండి.",
        "సుకన్య సమృద్ధి పాఠం స్పష్టం: డిఫాల్ట్ అయిన ప్రతి సంవత్సరానికి యాభై రూపాయల జరిమానా, కాబట్టి దాని మొత్తం చూపిస్తాం.",
        "ఖాతా ఉన్న పోస్టాఫీసు లేదా బ్యాంకులోనే, రాతపూర్వక దరఖాస్తుతో డబ్బు కట్టండి. కట్టే ముందు వారితో మొత్తం నిర్ధారించుకోండి."])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "మళ్లీ ప్రారంభించాల్సింది ఏమీ లేదు. "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "నాకు PPF ఖాతా ఉంది",
    "PPF: tax years with no deposit": "PPF: జమ చేయని పన్ను సంవత్సరాలు",
    "Sukanya Samriddhi": "సుకన్య సమృద్ధి",
    "I have a Sukanya Samriddhi account": "నాకు సుకన్య సమృద్ధి ఖాతా ఉంది",
    "Sukanya: tax years with no deposit": "సుకన్య: జమ చేయని పన్ను సంవత్సరాలు",
    "Full years since the account was opened": "ఖాతా తెరిచినప్పటి నుంచి పూర్తి సంవత్సరాలు",
    "From the passbook. Needed if you missed a year": "పాస్‌బుక్ నుంచి. ఒక సంవత్సరం జమ తప్పితే అవసరం",
    "What to pay by 31 March": "31 మార్చి లోగా ఏం కట్టాలి",
    "PPF calculator": "PPF కాలిక్యులేటర్", "Sukanya Samriddhi calculator": "సుకన్య సమృద్ధి కాలిక్యులేటర్",
    "Track when each account matures": "ప్రతి ఖాతా ఎప్పుడు మెచ్యూర్ అవుతుందో ట్రాక్ చేయండి",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "మొదలుపెట్టడానికి PPF లేదా సుకన్య సమృద్ధి ఎంచుకోండి.",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "సుకన్య: జమ తప్పిన సంవత్సరాలు ఖాతా తెరిచినప్పటి నుంచి పూర్తి సంవత్సరాల కంటే ఎక్కువ ఉండకూడదు.",
    "PPF: revival fee": "PPF: పునరుద్ధరణ ఫీజు", "PPF: total to revive": "PPF: మళ్లీ ప్రారంభించడానికి మొత్తం",
    "Ask your post office or bank": "మీ పోస్టాఫీసు లేదా బ్యాంకును అడగండి",
    "Sukanya: to regularise": "సుకన్య: క్రమబద్ధీకరించడానికి",
    "Sukanya: deposits": "సుకన్య: జమలు", "Sukanya: missed years": "సుకన్య: తప్పిన సంవత్సరాలు",
    "Can’t be regularised now": "ఇప్పుడు క్రమబద్ధీకరించలేరు",
    "PPF missed deposits": "PPF తప్పిన జమలు", "Sukanya missed deposits": "సుకన్య తప్పిన జమలు", "Sukanya penalty": "సుకన్య జరిమానా",
    "To regularise": "క్రమబద్ధీకరించడానికి", "Missed deposits + penalty": "తప్పిన జమలు + జరిమానా",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "మీరు దరఖాస్తు చేసినప్పుడు మీ పోస్టాఫీసు లేదా బ్యాంక్ ఖచ్చితమైన మొత్తం లెక్కిస్తుంది; కట్టే ముందు వారిని అడగండి.",
    "Add a 31 March reminder to my calendar": "31 మార్చి రిమైండర్‌ను నా క్యాలెండర్‌లో చేర్చండి",
    "Nothing to revive.": "మళ్లీ ప్రారంభించాల్సింది ఏమీ లేదు.",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "$1 కంటే తక్కువ జమ అయిన గత సంవత్సరాలు (ఏప్రిల్ నుంచి మార్చి). లేకపోతే 0. ఈ సంవత్సరాన్ని లెక్కించకండి"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "$1 కంటే తక్కువ జమ అయిన గత సంవత్సరాలు. లేకపోతే 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 లోగా: $2; $3."),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 లోగా: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 లోగా: $2."),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 లోగా: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: కనీసం $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: ఈ సంవత్సరానికి $1$2$3, ఖాతాను మళ్లీ ప్రారంభించడానికి $4 తప్పిన జమలు, ఫీజు"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "సుకన్య: కనీసం $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "సుకన్య: $1$2$3, దీంతో తప్పిన $4 క్రమబద్ధం అవుతాయి"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "సుకన్య: తప్పిన $1 $2ఇక సరిచేయలేరు$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "సుకన్య: $1ఏమీ కట్టనక్కర్లేదు$2, జమ కాలం ముగిసింది"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ఈ తేదీకి ఇంకా $2 రోజులు ఉన్నాయి." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ఈ తేదీ రేపు." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ఈ తేదీ ఈ రోజే." + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 కనీస జమ"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "సుకన్య: $1 కనీస జమ"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: తప్పిన జమలు, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "సుకన్య: తప్పిన జమలు, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "సుకన్య: జరిమానా, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "సుకన్య: $1 లోగా మొత్తం"),
    (r"^Total by " + D + r"$", "$1 లోగా మొత్తం"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "క్రమబద్ధీకరణ మొత్తం + $2 కి $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, ఒకసారి లేదా తప్పిన ప్రతి సంవత్సరానికి: మీ పోస్టాఫీసు లేదా బ్యాంకును అడగండి"),
    (r"^None: deposits stop (\d+) years after opening$", "ఏమీ లేదు: ఖాతా తెరిచిన $1 సంవత్సరాల తర్వాత జమలు ఆగిపోతాయి"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: పునరుద్ధరణకు “యాభై రూపాయల ఫీజు, డిఫాల్ట్ అయిన ప్రతి సంవత్సరానికి ఐదు వందల రూపాయల కనీస జమ బకాయిలు” అని పథకం చెబుతుంది. "
     "$1 ఒకసారా ప్రతి సంవత్సరమా అని స్పష్టంగా చెప్పలేదు, కాబట్టి ఇక్కడ PPF మొత్తం చూపించలేదు. మీ పోస్టాఫీసు లేదా బ్యాంకును అడగండి, ఖాతా మెచ్యూర్ అయ్యే ముందే మళ్లీ ప్రారంభించండి."),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "సుకన్యలో ఖాతా తెరిచినప్పటి నుంచి $1 సంవత్సరాల వరకు జమలు తీసుకుంటారు; తప్పిన సంవత్సరాన్ని ఆ $2 సంవత్సరాల్లోనే క్రమబద్ధీకరించవచ్చు."),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "డిఫాల్ట్‌లో ఉన్న సుకన్య ఖాతాను తెరిచిన $1 సంవత్సరాల్లోగా క్రమబద్ధీకరించకపోతే, తర్వాత చేయలేరు. డిఫాల్ట్‌కు ముందటి జమలతో సహా మొత్తం బ్యాలెన్స్‌పై ఖాతా మూసే వరకు పథకం రేటుతో వడ్డీ వస్తూనే ఉంటుంది."),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "ప్రతి పన్ను సంవత్సరం మొత్తం జమ, తప్పిన సంవత్సరాల జమలతో కలిపి, ప్రతి పథకంలో $1 లోపే ఉంటుంది."),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: తప్పిన పన్ను సంవత్సరాలను 0 నుంచి $1 వరకు పూర్ణ సంఖ్యగా నమోదు చేయండి."),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "సుకన్య: తప్పిన పన్ను సంవత్సరాలను 0 నుంచి $1 వరకు పూర్ణ సంఖ్యగా నమోదు చేయండి."),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "సుకన్య: ఖాతా తెరిచినప్పటి నుంచి పూర్తి సంవత్సరాలు నమోదు చేయండి, 0 నుంచి $1 వరకు."),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "సుకన్య: ఖాతా తెరిచినప్పటి నుంచి పూర్తి సంవత్సరాలు నమోదు చేయండి. తప్పిన సంవత్సరాన్ని ఖాతా తెరిచిన $1 సంవత్సరాల్లోనే సరిచేయవచ్చు."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: ఇప్పటివరకు జమ",
    "PPF: still due":
        "PPF: ఇంకా జమ చేయాల్సింది",
    "Sukanya: paid in so far":
        "సుకన్య: ఇప్పటివరకు జమ",
    "Sukanya: still due":
        "సుకన్య: ఇంకా జమ చేయాల్సింది",
})
