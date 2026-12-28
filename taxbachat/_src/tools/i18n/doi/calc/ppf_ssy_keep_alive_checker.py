"""Dogri page doi/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " किश दिन पैह्लें भरो: 31 मार्च दे बाद कीता जमा अगले टैक्स साल च गिनेआ जंदा ऐ।"

PAGE = dict(
    name="PPF ते सुकन्या खाता चालू रक्खो",
    title=f"PPF ते सुकन्या समृद्धि: 31 मार्च शा पैह्लें न्यूनतम जमा, डोगरी च | {C.SITE_NAME}",
    desc="PPF जां सुकन्या समृद्धि खाता बंद नेईं होऐ, इसदे आस्तै 31 मार्च तगर घट्टोघट्ट किन्ना जमा करना ऐ, ते रुके होए खाते गी फ्ही चालू करने च किन्ना लग्गग।",
    blurb="31 मार्च तगर PPF ते सुकन्या च न्यूनतम जमा, ते रुके खाते गी फ्ही चालू करने दा खर्च।",
    h1="31 मार्च शा पैह्लें अपना PPF ते सुकन्या समृद्धि खाता चालू रक्खो",
    lede=f"PPF खाते च हर टैक्स साल घट्टोघट्ट {_inr(_KP['min'])} ते सुकन्या समृद्धि खाते च घट्टोघट्ट {_inr(_KS['min'])} जमा होना चाहिदा, "
         "नेईं तां खाता रुकी जंदा ऐ। अपने खाते चुनो ते छूटे होए साल पाओ: तुसें गी इस साल दा न्यूनतम जमा, खाता फ्ही चालू करने दा खर्च, "
         "ते 31 मार्च दा कैलेंडर रिमाइंडर लब्भग।",
    small="पूरे टैक्स साल (अप्रैल थमां मार्च) गिने गे न जिंदे च न्यूनतम शा घट्ट जमा होआ। आंकड़े योजनाएं दे प्रकाशित नियमें थमां न; ठीक रकम "
          "तुंदा डाकघर जां बैंक आवेदन करदे समां कड्ढदा ऐ। 31 मार्च तगर दे दिन भारत दी अज्ज दी तरीक थमां गिने जंदे न। " + SHORT,
    secs=[("इस सफे दे नियम", [
        f"न्यूनतम जमा, हर टैक्स साल: PPF {_inr(_KP['min'])}, सुकन्या समृद्धि {_inr(_KS['min'])}। इक टैक्स साल च अधिकतम: PPF {_inr(_KP['max'])}, सुकन्या {_inr(_KS['max'])}।",
        "न्यूनतम छुट्टी जा तां PPF खाता “बंद” (discontinued) होई जंदा ऐ: परतियै चालू होने तगर नेईं कर्ज, नेईं आंशिक निकासी। सुकन्या खाता “चूक च” (under default) चलेआ जंदा ऐ।",
        f"PPF गी परिपक्वता शा पैह्लें फ्ही चालू करो: हर छूटे साल दे {_inr(_KP['min'])}, ते {_inr(_KP['fee'])} दा शुल्क।",
        f"सुकन्या गी खाता खुल्लने दे {_KS['payYears']} साल दे अंदर नियमित (regularise) करो: हर छूटे साल दे {_inr(_KS['min'])} ते हर छूटे साल दा "
        f"{_inr(_KS['penalty'])} जुर्माना।",
        f"इयां गै छोड़ी देओ तां बी जमा रकम पर ब्याज मिलदा रौंह्दा ऐ। पर PPF परिपक्व होइयै बंद होने तगर तुस दूआ PPF खाता नेईं खोली सकदे, ते सुकन्या "
        f"{_KS['payYears']} साल बाद नियमित नेईं होई सकदा।"]),
          ("PPF दा ₹50 शुल्क इक बारी जां हर साल?", [
        "PPF योजना, 2019 आखदी ऐ जे बंद खाता परिपक्वता अवधि च पंजाह् रुपये दे शुल्क ते हर चूक आह्ले साल दे पंज सौ रुपये दे न्यूनतम जमा दे बकाये कन्नै फ्ही चालू होई सकदा ऐ।",
        f"हर छूटे साल दे {_inr(_KP['min'])} साफ न। शब्दें थमां साफ नेईं जे {_inr(_KP['fee'])} दा शुल्क इक बारी ऐ जां हर साल, इस करी एह् सफा छूटे जमा दसदा ऐ "
        "पर PPF दा कुल नेईं: शुल्क अपने डाकघर जां बैंक थमां पुच्छो।",
        "सुकन्या समृद्धि दा पाठ साफ ऐ: हर चूक आह्ले साल दा पंजाह् रुपये जुर्माना, इस करी उसदा कुल दस्सेआ जंदा ऐ।",
        "पैसे उस्सै डाकघर जां बैंक च भरो जित्थें खाता ऐ, लिखित आवेदन कन्नै। भरने शा पैह्लें उंदे थमां रकम पक्की करी लैओ।"])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "फ्ही चालू करने गी किश नेईं। "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "मेरा PPF खाता ऐ",
    "PPF: tax years with no deposit": "PPF: बिना जमा आह्ले टैक्स साल",
    "Sukanya Samriddhi": "सुकन्या समृद्धि",
    "I have a Sukanya Samriddhi account": "मेरा सुकन्या समृद्धि खाता ऐ",
    "Sukanya: tax years with no deposit": "सुकन्या: बिना जमा आह्ले टैक्स साल",
    "Full years since the account was opened": "खाता खुल्लने दे बाद थमां पूरे साल",
    "From the passbook. Needed if you missed a year": "पासबुक थमां दिक्खो। कोई साल छूटा होऐ तां जरूरी",
    "What to pay by 31 March": "31 मार्च तगर केह् भरना ऐ",
    "PPF calculator": "PPF कैलकुलेटर", "Sukanya Samriddhi calculator": "सुकन्या समृद्धि कैलकुलेटर",
    "Track when each account matures": "दिक्खो जे हर खाता कदूं परिपक्व होंदा ऐ",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "शुरू करने आस्तै PPF जां सुकन्या समृद्धि चुनो।",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "सुकन्या: छूटे साल खाता खुल्लने दे बाद दे पूरे सालें शा मता नेईं होई सकदे।",
    "PPF: revival fee": "PPF: फ्ही चालू करने दा शुल्क", "PPF: total to revive": "PPF: फ्ही चालू करने दा कुल",
    "Ask your post office or bank": "अपने डाकघर जां बैंक थमां पुच्छो",
    "Sukanya: to regularise": "सुकन्या: नियमित (regularise) करने आस्तै",
    "Sukanya: deposits": "सुकन्या: जमा", "Sukanya: missed years": "सुकन्या: छूटे साल",
    "Can’t be regularised now": "हून नियमित नेईं होई सकदे",
    "PPF missed deposits": "PPF दे छूटे जमा", "Sukanya missed deposits": "सुकन्या दे छूटे जमा", "Sukanya penalty": "सुकन्या जुर्माना",
    "To regularise": "नियमित करने आस्तै", "Missed deposits + penalty": "छूटे जमा + जुर्माना",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "ठीक रकम तुंदा डाकघर जां बैंक आवेदन दे समां कड्ढदा ऐ; भरने शा पैह्लें उंदे थमां पुच्छी लैओ।",
    "Add a 31 March reminder to my calendar": "31 मार्च दा रिमाइंडर मेरे कैलेंडर च जोड़ो",
    "Nothing to revive.": "फ्ही चालू करने गी किश नेईं।",
}

P = [
    # Copy result: a row whose label has its own ": " (e.g. "Sukanya: minimum for 2026-27: ₹250")
    (r"^((?:PPF|Sukanya): [^:]+): (.+)$", "$1: $2"),
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "पिछले साल (अप्रैल थमां मार्च) जिंदे च $1 शा घट्ट जमा होआ। कोई नेईं तां 0। इस साल गी नेईं गिनो"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "पिछले साल जिंदे च $1 शा घट्ट जमा होआ। कोई नेईं तां 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 तगर: $2; $3।"),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 तगर: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 तगर: $2।"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 तगर: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: घट्टोघट्ट $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: इस साल दे $1$2$3, ते खाता फ्ही चालू करने आस्तै $4 दे छूटे जमा ते शुल्क"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "सुकन्या: घट्टोघट्ट $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "सुकन्या: $1$2$3, जिस कन्नै छूटे $4 नियमित होई जंदे न"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "सुकन्या: छूटे $1 $2हून नियमित नेईं होई सकदे$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "सुकन्या: $1किश देय नेईं$2, जमा दा समां खत्म होई चुका ऐ"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1एह् तरीक $2 दिन दूर ऐ।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1एह् तरीक कल ऐ।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1एह् तरीक अज्ज ऐ।" + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 दा न्यूनतम जमा"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "सुकन्या: $1 दा न्यूनतम जमा"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: छूटे जमा, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "सुकन्या: छूटे जमा, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "सुकन्या: जुर्माना, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "सुकन्या: $1 तगर कुल"),
    (r"^Total by " + D + r"$", "$1 तगर कुल"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "नियमित करने दी रकम + $2 आस्तै $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, इक बारी जां हर छूटे साल आस्तै: अपने डाकघर जां बैंक थमां पुच्छो"),
    (r"^None: deposits stop (\d+) years after opening$", "कोई नेईं: खाता खुल्लने दे $1 साल बाद जमा बंद होई जंदे न"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: योजना आखदी ऐ जे खाता फ्ही चालू करने आस्तै “पंजाह् रुपये दा शुल्क, ते हर चूक आह्ले साल दे पंज सौ रुपये दे न्यूनतम जमा दा बकाया” लगदा ऐ। "
     "इस च साफ नेईं आखेआ गेआ जे $1 इक बारी ऐ जां हर साल, इस करी इत्थें PPF दा कुल नेईं दस्सेआ गेआ। अपने डाकघर जां बैंक थमां पुच्छो, ते खाता परिपक्व होने शा पैह्लें उसगी फ्ही चालू करो।"),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "सुकन्या च खाता खुल्लने थमां $1 साल तगर जमा आस्तै जंदे न; छूटा साल इनें गै $2 साल दे अंदर नियमित होई सकदा ऐ।"),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "चूक च पड़ा सुकन्या खाता जेकर खुल्लने दे $1 साल दे अंदर नियमित नेईं होऐ, तां बाद च नियमित नेईं होई सकदा। पूरी जमा रकम पर, चूक शा पैह्लें दे जमा समेत, खाता बंद होने तगर योजना दी दर थमां ब्याज मिलदा रौंह्दा ऐ।"),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "हर टैक्स साल दा कुल जमा, छूटे सालें दे जमा समेत, हर योजना च $1 दे अंदर रौंह्दा ऐ।"),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: छूटे टैक्स साल 0 थमां $1 तगर दी पूरी संख्या च पाओ।"),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "सुकन्या: छूटे टैक्स साल 0 थमां $1 तगर दी पूरी संख्या च पाओ।"),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "सुकन्या: खाता खुल्लने दे बाद दे पूरे साल पाओ, 0 थमां $1 तगर।"),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "सुकन्या: खाता खुल्लने दे बाद दे पूरे साल पाओ। छूटा साल खाता खुल्लने दे $1 साल दे अंदर गै ठीक होई सकदा ऐ।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: हून तगर जमा",
    "PPF: still due":
        "PPF: अजें जमा करना बाकी",
    "Sukanya: paid in so far":
        "सुकन्या: हून तगर जमा",
    "Sukanya: still due":
        "सुकन्या: अजें जमा करना बाकी",
})
