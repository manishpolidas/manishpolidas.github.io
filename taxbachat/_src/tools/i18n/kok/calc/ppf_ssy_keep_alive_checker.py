"""Konkani page kok/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.kok.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " कांय दीस आदीं भरात: 31 मार्चा उपरांत केल्लें जमा फुडल्या कर वर्सांत मेजतात."

PAGE = dict(
    name="PPF आनी सुकन्या खातें चालू दवरात",
    title=f"PPF आनी सुकन्या समृद्धी: 31 मार्चा आदीं उण्यांत उणें जमा, कोंकणींत | {C.SITE_NAME}",
    desc="PPF वा सुकन्या समृद्धी खातें बंद जावचें न्हय म्हूण 31 मार्चा मेरेन उण्यांत उणें कितलें जमा करचें, आनी आडायल्लें खातें परत चालू करपाक कितलें लागतलें.",
    blurb="31 मार्चा मेरेन PPF आनी सुकन्यांत उण्यांत उणें जमा, आनी आडायल्लें खातें परत चालू करपाचो खर्च.",
    h1="31 मार्चा आदीं तुमचें PPF आनी सुकन्या समृद्धी खातें चालू दवरात",
    lede=f"PPF खात्यांत दर कर वर्सा उण्यांत उणे {_inr(_KP['min'])} आनी सुकन्या समृद्धी खात्यांत उण्यांत उणे {_inr(_KS['min'])} जमा जावंक जाय, "
         "ना जाल्यार खातें आडता. तुमचीं खातीं वेंचात आनी चुकिल्लीं वर्सां घालात: तुमकां ह्या वर्साचें उण्यांत उणें जमा, खातें परत चालू करपाचो खर्च, "
         "आनी 31 मार्चाचो कॅलेंडर रिमाइंडर दिसतलो.",
    small="जातूंत उण्यांत उण्या परस उणें जमा जालें अशीं पुराय कर वर्सां (एप्रील ते मार्च) मेजल्यांत. आंकडे येवजणांच्या प्रकाशीत नेमां वयल्यान; खरी रकम तुमचें पोस्ट ऑफिस वा बँक अर्ज करतना काडटा. 31 मार्चा मेरेनचे दीस भारताच्या आयच्या तारखे वयल्यान मेजतात." + SHORT,
    secs=[("ह्या पानाचे नेम", [
        f"उण्यांत उणें जमा, दर कर वर्सा: PPF {_inr(_KP['min'])}, सुकन्या समृद्धी {_inr(_KS['min'])}. एका कर वर्सांत चडांत चड: PPF {_inr(_KP['max'])}, सुकन्या {_inr(_KS['max'])}.",
        "उण्यांत उणें जमा चुकल्यार PPF खातें “बंद” (discontinued) जाता: परत चालू जायसर रीण ना, थोडे पयशे काडप ना. सुकन्या खातें “चुकींत” (under default) वता.",
        f"PPF मुदत पुराय जावचे आदीं परत चालू करात: दर एका चुकिल्ल्या वर्साचे {_inr(_KP['min'])}, आनी {_inr(_KP['fee'])} शुल्क.",
        f"सुकन्या खातें उगडिल्ल्या {_KS['payYears']} वर्सां भितर नियमीत (regularise) करात: दर एका चुकिल्ल्या वर्साचे {_inr(_KS['min'])} आनी दर एका चुकिल्ल्या वर्साचो "
        f"{_inr(_KS['penalty'])} दंड.",
        f"तशेंच सोडल्यार लेगीत जमा रकमेचेर व्याज मेळत रावता. पूण PPF ची मुदत पुराय जावन तें बंद जायसर तुमी दुसरें PPF खातें उगडूंक शकनात, आनी सुकन्या "
        f"{_KS['payYears']} वर्सां उपरांत नियमीत जावंक शकना."]),
          ("PPF चें ₹50 शुल्क एकदां वा दर वर्सा?", [
        "PPF येवजण, 2019 सांगता की बंद खातें मुदती भितर पन्नास रुपयांच्या शुल्का सयत आनी दर एका चुकिल्ल्या वर्साच्या पांचशें रुपयांच्या उण्यांत उण्या जमाच्या थकबाकी सयत परत चालू जावंक शकता.",
        f"दर एका चुकिल्ल्या वर्साचे {_inr(_KP['min'])} स्पश्ट आसात. उतरां वयल्यान {_inr(_KP['fee'])} चें शुल्क एकदां की दर वर्सा तें स्पश्ट ना, देखून हें पान चुकिल्लें जमा दाखयता "
        "पूण PPF चें एकूण न्हय: शुल्क तुमच्या पोस्ट ऑफिसाक वा बँकेक विचारात.",
        "सुकन्या समृद्धीचो मजकूर स्पश्ट आसा: दर एका चुकिल्ल्या वर्साचो पन्नास रुपयांचो दंड, देखून ताचें एकूण दाखयता.",
        "खातें आसा त्याच पोस्ट ऑफिसांत वा बँकेंत पयशे भरात, बरयल्ल्या अर्जा सयत. भरचे आदीं तांचे कडल्यान रकम पक्की करून घेयात."])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "परत चालू करपाक कांयच ना."}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "म्हजें PPF खातें आसा",
    "PPF: tax years with no deposit": "PPF: जमा नाशिल्लीं कर वर्सां",
    "Sukanya Samriddhi": "सुकन्या समृद्धी",
    "I have a Sukanya Samriddhi account": "म्हजें सुकन्या समृद्धी खातें आसा",
    "Sukanya: tax years with no deposit": "सुकन्या: जमा नाशिल्लीं कर वर्सां",
    "Full years since the account was opened": "खातें उगडल्या सावन पुराय वर्सां",
    "From the passbook. Needed if you missed a year": "पासबुकांत पळयात. एखादें वर्स चुकलां जाल्यार गरजेचें",
    "What to pay by 31 March": "31 मार्चा मेरेन कितें भरचें",
    "PPF calculator": "PPF कॅल्क्युलेटर", "Sukanya Samriddhi calculator": "सुकन्या समृद्धी कॅल्क्युलेटर",
    "Track when each account matures": "दर एक खातें केन्ना मुदत पुराय जाता तें पळयात",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "सुरू करपाक PPF वा सुकन्या समृद्धी वेंचात.",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "सुकन्या: चुकिल्लीं वर्सां खातें उगडल्या उपरांतच्या पुराय वर्सां परस चड आसूंक शकनात.",
    "PPF: revival fee": "PPF: परत चालू करपाचें शुल्क", "PPF: total to revive": "PPF: परत चालू करपाचें एकूण",
    "Ask your post office or bank": "तुमच्या पोस्ट ऑफिसाक वा बँकेक विचारात",
    "Sukanya: to regularise": "सुकन्या: नियमीत (regularise) करपाक",
    "Sukanya: deposits": "सुकन्या: जमा", "Sukanya: missed years": "सुकन्या: चुकिल्लीं वर्सां",
    "Can’t be regularised now": "आतां नियमीत जावंक शकनात",
    "PPF missed deposits": "PPF चें चुकिल्लें जमा", "Sukanya missed deposits": "सुकन्याचें चुकिल्लें जमा", "Sukanya penalty": "सुकन्या दंड",
    "To regularise": "नियमीत करपाक", "Missed deposits + penalty": "चुकिल्लें जमा + दंड",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "खरी रकम तुमचें पोस्ट ऑफिस वा बँक अर्ज करतना काडटा; भरचे आदीं तांकां विचारात.",
    "Add a 31 March reminder to my calendar": "31 मार्चाचो रिमाइंडर म्हज्या कॅलेंडरांत जोडात",
    "Nothing to revive.": "परत चालू करपाक कांयच ना.",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "आदलीं वर्सां (एप्रील ते मार्च) जातूंत $1 परस उणें जमा जालें. ना जाल्यार 0. हें वर्स मेजूं नाकात"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "आदलीं वर्सां जातूंत $1 परस उणें जमा जालें. ना जाल्यार 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 मेरेन: $2; $3."),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 मेरेन: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 मेरेन: $2."),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 मेरेन: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: उण्यांत उणे $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: ह्या वर्साचे $1$2$3, आनी खातें परत चालू करपाक $4 चें चुकिल्लें जमा आनी शुल्क"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "सुकन्या: उण्यांत उणे $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "सुकन्या: $1$2$3, जाका लागून चुकिल्लीं $4 नियमीत जातात"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "सुकन्या: चुकिल्लीं $1 $2आतां नियमीत जावंक शकनात$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "सुकन्या: $1कांयच देणें ना$2, जमाचो तेंप सोंपला"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ही तारीक $2 दिसांनी आसा." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ही तारीक फाल्यां आसा." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ही तारीक आयज आसा." + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 चें उण्यांत उणें जमा"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "सुकन्या: $1 चें उण्यांत उणें जमा"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: चुकिल्लें जमा, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "सुकन्या: चुकिल्लें जमा, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "सुकन्या: दंड, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "सुकन्या: $1 मेरेन एकूण"),
    (r"^Total by " + D + r"$", "$1 मेरेन एकूण"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "नियमीत करपाची रकम + $2 खातीर $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, एकदां वा दर एका चुकिल्ल्या वर्सा खातीर: तुमच्या पोस्ट ऑफिसाक वा बँकेक विचारात"),
    (r"^None: deposits stop (\d+) years after opening$", "कांयच ना: खातें उगडल्या उपरांत $1 वर्सांनी जमा बंद जाता"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: येवजण सांगता की खातें परत चालू करपाक “पन्नास रुपयांचें शुल्क, आनी दर एका चुकिल्ल्या वर्साच्या पांचशें रुपयांच्या उण्यांत उण्या जमाची थकबाकी” लागता. $1 एकदां की दर वर्सा तें हातूंत स्पश्ट सांगूंक ना, देखून हांगा PPF चें एकूण दाखोवंक ना. तुमच्या पोस्ट ऑफिसाक वा बँकेक विचारात, आनी खात्याची मुदत पुराय जावचे आदीं तें परत चालू करात."),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "सुकन्यांत खातें उगडल्या सावन $1 वर्सां मेरेन जमा घेतात; चुकिल्लें वर्स ह्याच $2 वर्सां भितर नियमीत जावंक शकता."),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "चुकींत पडिल्लें सुकन्या खातें उगडल्या उपरांत $1 वर्सां भितर नियमीत जावंक ना जाल्यार, मागीर नियमीत जावंक शकना. सगळ्या जमा रकमेचेर, चुकी आदल्या जमा सयत, खातें बंद जायसर येवजणेच्या दरान व्याज मेळत रावता."),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "दर एका कर वर्साचें एकूण जमा, चुकिल्ल्या वर्सांच्या जमा सयत, दर एका येवजणेंत $1 भितर उरता."),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: चुकिल्लीं कर वर्सां 0 ते $1 मेरेनच्या पुराय आंकड्यांत घालात."),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "सुकन्या: चुकिल्लीं कर वर्सां 0 ते $1 मेरेनच्या पुराय आंकड्यांत घालात."),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "सुकन्या: खातें उगडल्या उपरांतचीं पुराय वर्सां घालात, 0 ते $1 मेरेन."),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "सुकन्या: खातें उगडल्या उपरांतचीं पुराय वर्सां घालात. चुकिल्लें वर्स खातें उगडल्या उपरांत $1 वर्सां भितरूच बरें करूं येता."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: आतां मेरेन जमा",
    "PPF: still due":
        "PPF: अजून जमा करपाचें उरलां",
    "Sukanya: paid in so far":
        "सुकन्या: आतां मेरेन जमा",
    "Sukanya: still due":
        "सुकन्या: अजून जमा करपाचें उरलां",
})
