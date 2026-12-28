"""Hindi page hi/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " कुछ दिन पहले भरें: 31 मार्च के बाद किया जमा अगले कर वर्ष में गिना जाता है।"

PAGE = dict(
    name="PPF और सुकन्या खाता चालू रखें",
    title=f"PPF और सुकन्या समृद्धि: 31 मार्च से पहले न्यूनतम जमा, हिन्दी में | {C.SITE_NAME}",
    desc="PPF या सुकन्या समृद्धि खाता बंद न हो, इसके लिए 31 मार्च तक कम से कम कितना जमा करना है, और रुके हुए खाते को फिर चालू करने में कितना लगेगा।",
    blurb="31 मार्च तक PPF और सुकन्या में न्यूनतम जमा, और रुके खाते को फिर चालू करने का ख़र्च।",
    h1="31 मार्च से पहले अपना PPF और सुकन्या समृद्धि खाता चालू रखें",
    lede=f"PPF खाते में हर कर वर्ष कम से कम {_inr(_KP['min'])} और सुकन्या समृद्धि खाते में कम से कम {_inr(_KS['min'])} जमा होना चाहिए, "
         "वरना खाता रुक जाता है। अपने खाते चुनें और छूटे हुए साल डालें: आपको इस साल का न्यूनतम जमा, खाता फिर चालू करने का ख़र्च, "
         "और 31 मार्च का कैलेंडर रिमाइंडर दिखेगा।",
    small="पूरे कर वर्ष (अप्रैल से मार्च) गिने गए हैं जिनमें न्यूनतम से कम जमा हुआ। आँकड़े योजनाओं के प्रकाशित नियमों से हैं; सही रकम "
          "आपका डाकघर या बैंक आवेदन करते समय निकालता है। 31 मार्च तक के दिन भारत की आज की तारीख़ से गिने जाते हैं। " + SHORT,
    secs=[("इस पन्ने के नियम", [
        f"न्यूनतम जमा, हर कर वर्ष: PPF {_inr(_KP['min'])}, सुकन्या समृद्धि {_inr(_KS['min'])}। एक कर वर्ष में अधिकतम: PPF {_inr(_KP['max'])}, सुकन्या {_inr(_KS['max'])}।",
        "न्यूनतम छूट जाए तो PPF खाता “बंद” (discontinued) हो जाता है: फिर से चालू होने तक न ऋण, न आंशिक निकासी। सुकन्या खाता “चूक में” (under default) चला जाता है।",
        f"PPF को परिपक्वता से पहले फिर चालू करें: हर छूटे साल के {_inr(_KP['min'])}, और {_inr(_KP['fee'])} का शुल्क।",
        f"सुकन्या को खाता खुलने के {_KS['payYears']} साल के भीतर नियमित (regularise) करें: हर छूटे साल के {_inr(_KS['min'])} और हर छूटे साल का "
        f"{_inr(_KS['penalty'])} जुर्माना।",
        f"यूँ ही छोड़ दें तो भी जमा रकम पर ब्याज मिलता रहता है। पर PPF परिपक्व होकर बंद होने तक आप दूसरा PPF खाता नहीं खोल सकते, और सुकन्या "
        f"{_KS['payYears']} साल बाद नियमित नहीं हो सकता।"]),
          ("PPF का ₹50 शुल्क एक बार या हर साल?", [
        "PPF योजना, 2019 कहती है कि बंद खाता परिपक्वता अवधि में पचास रुपये के शुल्क और हर चूक वाले साल के पाँच सौ रुपये के न्यूनतम जमा के बकाये के साथ फिर चालू हो सकता है।",
        f"हर छूटे साल के {_inr(_KP['min'])} साफ़ हैं। शब्दों से साफ़ नहीं कि {_inr(_KP['fee'])} का शुल्क एक बार है या हर साल, इसलिए यह पन्ना छूटे जमा दिखाता है "
        "पर PPF का कुल नहीं: शुल्क अपने डाकघर या बैंक से पूछें।",
        "सुकन्या समृद्धि का पाठ साफ़ है: हर चूक वाले साल का पचास रुपये जुर्माना, इसलिए उसका कुल दिखाया जाता है।",
        "पैसे उसी डाकघर या बैंक में भरें जहाँ खाता है, लिखित आवेदन के साथ। भरने से पहले उनसे रकम पक्की कर लें।"])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "फिर चालू करने को कुछ नहीं। "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "मेरा PPF खाता है",
    "PPF: tax years with no deposit": "PPF: बिना जमा वाले कर वर्ष",
    "Sukanya Samriddhi": "सुकन्या समृद्धि",
    "I have a Sukanya Samriddhi account": "मेरा सुकन्या समृद्धि खाता है",
    "Sukanya: tax years with no deposit": "सुकन्या: बिना जमा वाले कर वर्ष",
    "Full years since the account was opened": "खाता खुलने के बाद से पूरे साल",
    "From the passbook. Needed if you missed a year": "पासबुक से देखें। कोई साल छूटा हो तो ज़रूरी",
    "What to pay by 31 March": "31 मार्च तक क्या भरना है",
    "PPF calculator": "PPF कैलकुलेटर", "Sukanya Samriddhi calculator": "सुकन्या समृद्धि कैलकुलेटर",
    "Track when each account matures": "देखें कि हर खाता कब परिपक्व होता है",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "शुरू करने के लिए PPF या सुकन्या समृद्धि चुनें।",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "सुकन्या: छूटे साल खाता खुलने के बाद के पूरे सालों से ज़्यादा नहीं हो सकते।",
    "PPF: revival fee": "PPF: फिर चालू करने का शुल्क", "PPF: total to revive": "PPF: फिर चालू करने का कुल",
    "Ask your post office or bank": "अपने डाकघर या बैंक से पूछें",
    "Sukanya: to regularise": "सुकन्या: नियमित (regularise) करने के लिए",
    "Sukanya: deposits": "सुकन्या: जमा", "Sukanya: missed years": "सुकन्या: छूटे साल",
    "Can’t be regularised now": "अब नियमित नहीं हो सकते",
    "PPF missed deposits": "PPF के छूटे जमा", "Sukanya missed deposits": "सुकन्या के छूटे जमा", "Sukanya penalty": "सुकन्या जुर्माना",
    "To regularise": "नियमित करने के लिए", "Missed deposits + penalty": "छूटे जमा + जुर्माना",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "सही रकम आपका डाकघर या बैंक आवेदन के समय निकालता है; भरने से पहले उनसे पूछ लें।",
    "Add a 31 March reminder to my calendar": "31 मार्च का रिमाइंडर मेरे कैलेंडर में जोड़ें",
    "Nothing to revive.": "फिर चालू करने को कुछ नहीं।",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "पिछले साल (अप्रैल से मार्च) जिनमें $1 से कम जमा हुआ। कोई नहीं तो 0। इस साल को न गिनें"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "पिछले साल जिनमें $1 से कम जमा हुआ। कोई नहीं तो 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 तक: $2; $3।"),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 तक: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 तक: $2।"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 तक: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: कम से कम $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: इस साल के $1$2$3, और खाता फिर चालू करने के लिए $4 के छूटे जमा और शुल्क"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "सुकन्या: कम से कम $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "सुकन्या: $1$2$3, जिससे छूटे $4 नियमित हो जाते हैं"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "सुकन्या: छूटे $1 $2अब नियमित नहीं हो सकते$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "सुकन्या: $1कुछ देय नहीं$2, जमा का समय ख़त्म हो चुका है"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1यह तारीख़ $2 दिन दूर है।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1यह तारीख़ कल है।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1यह तारीख़ आज है।" + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 का न्यूनतम जमा"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "सुकन्या: $1 का न्यूनतम जमा"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: छूटे जमा, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "सुकन्या: छूटे जमा, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "सुकन्या: जुर्माना, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "सुकन्या: $1 तक कुल"),
    (r"^Total by " + D + r"$", "$1 तक कुल"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "नियमित करने की रकम + $2 के लिए $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, एक बार या हर छूटे साल के लिए: अपने डाकघर या बैंक से पूछें"),
    (r"^None: deposits stop (\d+) years after opening$", "कोई नहीं: खाता खुलने के $1 साल बाद जमा बंद हो जाते हैं"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: योजना कहती है कि खाता फिर चालू करने के लिए “पचास रुपये का शुल्क, और हर चूक वाले साल के पाँच सौ रुपये के न्यूनतम जमा का बकाया” लगता है। "
     "इसमें साफ़ नहीं कहा गया कि $1 एक बार है या हर साल, इसलिए यहाँ PPF का कुल नहीं दिखाया गया। अपने डाकघर या बैंक से पूछें, और खाता परिपक्व होने से पहले उसे फिर चालू करें।"),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "सुकन्या में खाता खुलने से $1 साल तक जमा लिए जाते हैं; छूटा साल इन्हीं $2 साल के भीतर नियमित हो सकता है।"),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "चूक में पड़ा सुकन्या खाता अगर खुलने के $1 साल के भीतर नियमित न हो, तो बाद में नियमित नहीं हो सकता। पूरी जमा रकम पर, चूक से पहले के जमा समेत, खाता बंद होने तक योजना की दर से ब्याज मिलता रहता है।"),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "हर कर वर्ष का कुल जमा, छूटे सालों के जमा समेत, हर योजना में $1 के भीतर रहता है।"),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: छूटे कर वर्ष 0 से $1 तक की पूरी संख्या में डालें।"),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "सुकन्या: छूटे कर वर्ष 0 से $1 तक की पूरी संख्या में डालें।"),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "सुकन्या: खाता खुलने के बाद के पूरे साल डालें, 0 से $1 तक।"),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "सुकन्या: खाता खुलने के बाद के पूरे साल डालें। छूटा साल खाता खुलने के $1 साल के भीतर ही ठीक हो सकता है।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: अब तक जमा",
    "PPF: still due":
        "PPF: अभी जमा करना बाक़ी",
    "Sukanya: paid in so far":
        "सुकन्या: अब तक जमा",
    "Sukanya: still due":
        "सुकन्या: अभी जमा करना बाक़ी",
})
