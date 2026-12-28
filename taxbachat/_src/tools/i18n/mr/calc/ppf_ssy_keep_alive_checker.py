"""Marathi page mr/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.mr.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " काही दिवस आधी भरा: 31 मार्चनंतर केलेली जमा पुढच्या कर वर्षात धरली जाते."

PAGE = dict(
    name="PPF आणि सुकन्या खाते चालू ठेवा",
    title=f"PPF आणि सुकन्या समृद्धी: 31 मार्चपूर्वी किमान जमा, मराठीत | {C.SITE_NAME}",
    desc="PPF किंवा सुकन्या समृद्धी खाते बंद पडू नये म्हणून 31 मार्चपर्यंत किमान किती जमा करायचे आहे, आणि थांबलेले खाते पुन्हा चालू करायला किती लागेल.",
    blurb="31 मार्चपर्यंत PPF आणि सुकन्यामध्ये किमान जमा, आणि थांबलेले खाते पुन्हा चालू करण्याचा खर्च.",
    h1="31 मार्चपूर्वी तुमचे PPF आणि सुकन्या समृद्धी खाते चालू ठेवा",
    lede=f"PPF खात्यात प्रत्येक कर वर्षात किमान {_inr(_KP['min'])} आणि सुकन्या समृद्धी खात्यात किमान {_inr(_KS['min'])} जमा व्हायला हवेत, "
         "नाहीतर खाते थांबते. तुमची खाती निवडा आणि चुकलेली वर्षे भरा: तुम्हाला या वर्षीची किमान जमा, खाते पुन्हा चालू करण्याचा खर्च, "
         "आणि 31 मार्चचा कॅलेंडर रिमाइंडर दिसेल.",
    small="ज्या संपूर्ण कर वर्षांत (एप्रिल ते मार्च) किमानपेक्षा कमी जमा झाले ती धरली आहेत. आकडे योजनांच्या प्रकाशित नियमांतून आहेत; अचूक रक्कम "
          "तुमचे पोस्ट ऑफिस किंवा बँक अर्ज करताना काढते. 31 मार्चपर्यंतचे दिवस भारताच्या आजच्या तारखेपासून मोजले जातात. " + SHORT,
    secs=[("या पानाचे नियम", [
        f"किमान जमा, प्रत्येक कर वर्षात: PPF {_inr(_KP['min'])}, सुकन्या समृद्धी {_inr(_KS['min'])}. एका कर वर्षात कमाल: PPF {_inr(_KP['max'])}, सुकन्या {_inr(_KS['max'])}.",
        "किमान रक्कम चुकली तर PPF खाते “बंद” (discontinued) होते: पुन्हा चालू होईपर्यंत ना कर्ज, ना अंशतः पैसे काढणे. सुकन्या खाते “थकबाकीत” (under default) जाते.",
        f"PPF मुदतपूर्तीपूर्वी पुन्हा चालू करा: प्रत्येक चुकलेल्या वर्षाचे {_inr(_KP['min'])}, आणि {_inr(_KP['fee'])} शुल्क.",
        f"सुकन्या खाते उघडल्यापासून {_KS['payYears']} वर्षांच्या आत नियमित (regularise) करा: प्रत्येक चुकलेल्या वर्षाचे {_inr(_KS['min'])} आणि प्रत्येक चुकलेल्या वर्षाचा "
        f"{_inr(_KS['penalty'])} दंड.",
        f"तसेच सोडून दिले तरी जमा रकमेवर व्याज मिळत राहते. पण PPF मुदतपूर्ती होऊन बंद होईपर्यंत तुम्ही दुसरे PPF खाते उघडू शकत नाही, आणि सुकन्या "
        f"{_KS['payYears']} वर्षांनंतर नियमित होऊ शकत नाही."]),
          ("PPF चे ₹50 शुल्क एकदाच की दरवर्षी?", [
        "PPF योजना, 2019 सांगते की बंद खाते मुदतीच्या काळात पन्नास रुपये शुल्क आणि प्रत्येक चुकलेल्या वर्षाच्या पाचशे रुपये किमान जमेची थकबाकी भरून पुन्हा चालू होऊ शकते.",
        f"प्रत्येक चुकलेल्या वर्षाचे {_inr(_KP['min'])} स्पष्ट आहेत. शब्दांवरून स्पष्ट नाही की {_inr(_KP['fee'])} शुल्क एकदाच आहे की दरवर्षी, म्हणून हे पान चुकलेल्या जमा दाखवते "
        "पण PPF ची एकूण रक्कम नाही: शुल्क तुमच्या पोस्ट ऑफिस किंवा बँकेला विचारा.",
        "सुकन्या समृद्धीचा मजकूर स्पष्ट आहे: प्रत्येक चुकलेल्या वर्षासाठी पन्नास रुपये दंड, म्हणून तिची एकूण रक्कम दाखवली जाते.",
        "पैसे खाते असलेल्या त्याच पोस्ट ऑफिस किंवा बँकेत भरा, लेखी अर्जासह. भरण्यापूर्वी त्यांच्याकडून रक्कम नक्की करून घ्या."])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "पुन्हा चालू करण्यासारखे काही नाही. "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "माझे PPF खाते आहे",
    "PPF: tax years with no deposit": "PPF: जमा नसलेली कर वर्षे",
    "Sukanya Samriddhi": "सुकन्या समृद्धी",
    "I have a Sukanya Samriddhi account": "माझे सुकन्या समृद्धी खाते आहे",
    "Sukanya: tax years with no deposit": "सुकन्या: जमा नसलेली कर वर्षे",
    "Full years since the account was opened": "खाते उघडल्यापासूनची पूर्ण वर्षे",
    "From the passbook. Needed if you missed a year": "पासबुकमध्ये पाहा. एखादे वर्ष चुकले असेल तर आवश्यक",
    "What to pay by 31 March": "31 मार्चपर्यंत काय भरायचे आहे",
    "PPF calculator": "PPF कॅल्क्युलेटर", "Sukanya Samriddhi calculator": "सुकन्या समृद्धी कॅल्क्युलेटर",
    "Track when each account matures": "प्रत्येक खाते केव्हा मुदतपूर्ण होते ते पाहा",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "सुरू करण्यासाठी PPF किंवा सुकन्या समृद्धी निवडा.",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "सुकन्या: चुकलेली वर्षे खाते उघडल्यापासूनच्या पूर्ण वर्षांपेक्षा जास्त असू शकत नाहीत.",
    "PPF: revival fee": "PPF: पुन्हा चालू करण्याचे शुल्क", "PPF: total to revive": "PPF: पुन्हा चालू करण्याची एकूण रक्कम",
    "Ask your post office or bank": "तुमच्या पोस्ट ऑफिस किंवा बँकेला विचारा",
    "Sukanya: to regularise": "सुकन्या: नियमित (regularise) करण्यासाठी",
    "Sukanya: deposits": "सुकन्या: जमा", "Sukanya: missed years": "सुकन्या: चुकलेली वर्षे",
    "Can’t be regularised now": "आता नियमित होऊ शकत नाहीत",
    "PPF missed deposits": "PPF च्या चुकलेल्या जमा", "Sukanya missed deposits": "सुकन्याच्या चुकलेल्या जमा", "Sukanya penalty": "सुकन्या दंड",
    "To regularise": "नियमित करण्यासाठी", "Missed deposits + penalty": "चुकलेल्या जमा + दंड",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "अचूक रक्कम तुमचे पोस्ट ऑफिस किंवा बँक अर्जाच्या वेळी काढते; भरण्यापूर्वी त्यांना विचारून घ्या.",
    "Add a 31 March reminder to my calendar": "31 मार्चचा रिमाइंडर माझ्या कॅलेंडरमध्ये जोडा",
    "Nothing to revive.": "पुन्हा चालू करण्यासारखे काही नाही.",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "मागील वर्षे (एप्रिल ते मार्च) ज्यांत $1 पेक्षा कमी जमा झाले. एकही नसेल तर 0. हे वर्ष धरू नका"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "मागील वर्षे ज्यांत $1 पेक्षा कमी जमा झाले. एकही नसेल तर 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 पर्यंत: $2; $3."),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 पर्यंत: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 पर्यंत: $2."),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 पर्यंत: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: किमान $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: या वर्षीचे $1$2$3, आणि खाते पुन्हा चालू करण्यासाठी $4 च्या चुकलेल्या जमा आणि शुल्क"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "सुकन्या: किमान $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "सुकन्या: $1$2$3, ज्यामुळे चुकलेली $4 नियमित होतात"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "सुकन्या: चुकलेली $1 $2आता नियमित होऊ शकत नाहीत$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "सुकन्या: $1काहीही देय नाही$2, जमा करण्याची मुदत संपली आहे"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ही तारीख $2 दिवसांवर आहे." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ही तारीख उद्या आहे." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ही तारीख आज आहे." + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 ची किमान जमा"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "सुकन्या: $1 ची किमान जमा"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: चुकलेल्या जमा, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "सुकन्या: चुकलेल्या जमा, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "सुकन्या: दंड, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "सुकन्या: $1 पर्यंत एकूण"),
    (r"^Total by " + D + r"$", "$1 पर्यंत एकूण"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "नियमित करण्याची रक्कम + $2 साठी $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, एकदाच की प्रत्येक चुकलेल्या वर्षासाठी: तुमच्या पोस्ट ऑफिस किंवा बँकेला विचारा"),
    (r"^None: deposits stop (\d+) years after opening$", "काहीही नाही: खाते उघडल्यापासून $1 वर्षांनंतर जमा बंद होतात"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: योजना सांगते की खाते पुन्हा चालू करण्यासाठी “पन्नास रुपये शुल्क, आणि प्रत्येक चुकलेल्या वर्षाच्या पाचशे रुपये किमान जमेची थकबाकी” लागते. "
     "यात स्पष्ट सांगितलेले नाही की $1 एकदाच आहे की दरवर्षी, म्हणून इथे PPF ची एकूण रक्कम दाखवलेली नाही. तुमच्या पोस्ट ऑफिस किंवा बँकेला विचारा, आणि खाते मुदतपूर्ण होण्यापूर्वी ते पुन्हा चालू करा."),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "सुकन्यामध्ये खाते उघडल्यापासून $1 वर्षांपर्यंत जमा घेतल्या जातात; चुकलेले वर्ष याच $2 वर्षांच्या आत नियमित होऊ शकते."),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "थकबाकीत गेलेले सुकन्या खाते उघडल्यापासून $1 वर्षांच्या आत नियमित झाले नाही, तर नंतर नियमित होऊ शकत नाही. संपूर्ण जमा रकमेवर, थकबाकीपूर्वीच्या जमांसह, खाते बंद होईपर्यंत योजनेच्या दराने व्याज मिळत राहते."),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "प्रत्येक कर वर्षातील एकूण जमा, चुकलेल्या वर्षांच्या जमांसह, प्रत्येक योजनेत $1 च्या आत राहते."),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: चुकलेली कर वर्षे 0 ते $1 पर्यंतच्या पूर्ण संख्येत भरा."),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "सुकन्या: चुकलेली कर वर्षे 0 ते $1 पर्यंतच्या पूर्ण संख्येत भरा."),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "सुकन्या: खाते उघडल्यापासूनची पूर्ण वर्षे भरा, 0 ते $1 पर्यंत."),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "सुकन्या: खाते उघडल्यापासूनची पूर्ण वर्षे भरा. चुकलेले वर्ष खाते उघडल्यापासून $1 वर्षांच्या आतच दुरुस्त होऊ शकते."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: आतापर्यंत जमा",
    "PPF: still due":
        "PPF: अजून जमा करायचे बाकी",
    "Sukanya: paid in so far":
        "सुकन्या: आतापर्यंत जमा",
    "Sukanya: still due":
        "सुकन्या: अजून जमा करायचे बाकी",
})
