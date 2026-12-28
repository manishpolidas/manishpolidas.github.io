"""Maithili page mai/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.mai.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " किछु दिन पहिने भरू: 31 मार्चक बाद कयल जमा अगिला कर वर्षमे गनल जाइत अछि।"

PAGE = dict(
    name="PPF आ सुकन्या खाता चालू राखू",
    title=f"PPF आ सुकन्या समृद्धि: 31 मार्चसँ पहिने न्यूनतम जमा, मैथिलीमे | {C.SITE_NAME}",
    desc="PPF वा सुकन्या समृद्धि खाता बन्न नहि हो, एहि लेल 31 मार्च धरि कमसँ कम कतेक जमा करबाक अछि, आ रुकल खाता केँ फेरसँ चालू करबामे कतेक लागत।",
    blurb="31 मार्च धरि PPF आ सुकन्यामे न्यूनतम जमा, आ रुकल खाता केँ फेरसँ चालू करबाक खर्च।",
    h1="31 मार्चसँ पहिने अपन PPF आ सुकन्या समृद्धि खाता चालू राखू",
    lede=f"PPF खातामे प्रत्येक कर वर्ष कमसँ कम {_inr(_KP['min'])} आ सुकन्या समृद्धि खातामे कमसँ कम {_inr(_KS['min'])} जमा होबाक चाही, नहि तँ खाता रुकि जाइत अछि। अपन खाता चुनू आ छुटल साल भरू: अहाँकेँ एहि सालक न्यूनतम जमा, खाता फेरसँ चालू करबाक खर्च, आ 31 मार्चक कैलेंडर रिमाइंडर देखाइत।",
    small="पूरा कर वर्ष (अप्रैलसँ मार्च) गनल गेल अछि जाहिमे न्यूनतमसँ कम जमा भेल। आँकड़ा योजना सभक प्रकाशित नियमसँ अछि; सही रकम अहाँक डाकघर वा बैंक आवेदन करैत काल निकालैत अछि। 31 मार्च धरिक दिन भारतक आजुक तारीखसँ गनल जाइत अछि। " + SHORT,
    secs=[("एहि पन्नाक नियम", [
        f"न्यूनतम जमा, प्रत्येक कर वर्ष: PPF {_inr(_KP['min'])}, सुकन्या समृद्धि {_inr(_KS['min'])}। एक कर वर्षमे अधिकतम: PPF {_inr(_KP['max'])}, सुकन्या {_inr(_KS['max'])}।",
        "न्यूनतम छुटि जाय तँ PPF खाता “बन्न” (discontinued) भ' जाइत अछि: फेरसँ चालू होबा धरि ने ऋण, ने आंशिक निकासी। सुकन्या खाता “चूकमे” (under default) चलि जाइत अछि।",
        f"PPF केँ परिपक्वतासँ पहिने फेरसँ चालू करू: प्रत्येक छुटल सालक {_inr(_KP['min'])}, आ {_inr(_KP['fee'])} क शुल्क।",
        f"सुकन्या केँ खाता खुजलाक {_KS['payYears']} सालक भीतर नियमित (regularise) करू: प्रत्येक छुटल सालक {_inr(_KS['min'])} आ प्रत्येक छुटल सालक {_inr(_KS['penalty'])} जुर्माना।",
        f"ओहिना छोड़ि दी तैयो जमा रकम पर सूद भेटैत रहैत अछि। मुदा PPF परिपक्व भ' क' बन्न होबा धरि अहाँ दोसर PPF खाता नहि खोलि सकैत छी, आ सुकन्या {_KS['payYears']} सालक बाद नियमित नहि भ' सकैत अछि।"]),
          ("PPF क ₹50 शुल्क एक बेर वा सभ साल?", [
        "PPF योजना, 2019 कहैत अछि जे बन्न खाता परिपक्वता अवधिमे पचास रुपयाक शुल्क आ प्रत्येक चूक बला सालक पाँच सय रुपयाक न्यूनतम जमाक बकायाक संग फेरसँ चालू भ' सकैत अछि।",
        f"प्रत्येक छुटल सालक {_inr(_KP['min'])} साफ अछि। शब्दसँ साफ नहि जे {_inr(_KP['fee'])} क शुल्क एक बेर अछि वा सभ साल, तेँ ई पन्ना छुटल जमा देखबैत अछि मुदा PPF क कुल नहि: शुल्क अपन डाकघर वा बैंकसँ पूछू।",
        "सुकन्या समृद्धिक पाठ साफ अछि: प्रत्येक चूक बला सालक पचास रुपया जुर्माना, तेँ ओकर कुल देखाओल जाइत अछि।",
        "पाइ ओही डाकघर वा बैंकमे भरू जतय खाता अछि, लिखित आवेदनक संग। भरबासँ पहिने हुनकासँ रकम पक्का क' लिअ।"])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "फेरसँ चालू करबाक लेल किछु नहि। "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "हमर PPF खाता अछि",
    "PPF: tax years with no deposit": "PPF: बिना जमा बला कर वर्ष",
    "Sukanya Samriddhi": "सुकन्या समृद्धि",
    "I have a Sukanya Samriddhi account": "हमर सुकन्या समृद्धि खाता अछि",
    "Sukanya: tax years with no deposit": "सुकन्या: बिना जमा बला कर वर्ष",
    "Full years since the account was opened": "खाता खुजलाक बादसँ पूरा साल",
    "From the passbook. Needed if you missed a year": "पासबुकसँ देखू। कोनो साल छुटल हो तँ जरूरी",
    "What to pay by 31 March": "31 मार्च धरि की भरबाक अछि",
    "PPF calculator": "PPF कैलकुलेटर", "Sukanya Samriddhi calculator": "सुकन्या समृद्धि कैलकुलेटर",
    "Track when each account matures": "देखू जे प्रत्येक खाता कहिया परिपक्व होइत अछि",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "शुरू करबाक लेल PPF वा सुकन्या समृद्धि चुनू।",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "सुकन्या: छुटल साल खाता खुजलाक बादक पूरा सालसँ बेसी नहि भ' सकैत अछि।",
    "PPF: revival fee": "PPF: फेरसँ चालू करबाक शुल्क", "PPF: total to revive": "PPF: फेरसँ चालू करबाक कुल",
    "Ask your post office or bank": "अपन डाकघर वा बैंकसँ पूछू",
    "Sukanya: to regularise": "सुकन्या: नियमित (regularise) करबाक लेल",
    "Sukanya: deposits": "सुकन्या: जमा", "Sukanya: missed years": "सुकन्या: छुटल साल",
    "Can’t be regularised now": "आब नियमित नहि भ' सकैत अछि",
    "PPF missed deposits": "PPF क छुटल जमा", "Sukanya missed deposits": "सुकन्याक छुटल जमा", "Sukanya penalty": "सुकन्या जुर्माना",
    "To regularise": "नियमित करबाक लेल", "Missed deposits + penalty": "छुटल जमा + जुर्माना",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "सही रकम अहाँक डाकघर वा बैंक आवेदनक समय निकालैत अछि; भरबासँ पहिने हुनकासँ पूछि लिअ।",
    "Add a 31 March reminder to my calendar": "31 मार्चक रिमाइंडर हमर कैलेंडरमे जोड़ू",
    "Nothing to revive.": "फेरसँ चालू करबाक लेल किछु नहि।",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "पछिला साल (अप्रैलसँ मार्च) जाहिमे $1 सँ कम जमा भेल। कोनो नहि तँ 0। एहि साल केँ नहि गनू"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "पछिला साल जाहिमे $1 सँ कम जमा भेल। कोनो नहि तँ 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 धरि: $2; $3।"),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 धरि: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 धरि: $2।"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 धरि: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: कमसँ कम $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: एहि सालक $1$2$3, आ खाता फेरसँ चालू करबाक लेल $4 क छुटल जमा आ शुल्क"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "सुकन्या: कमसँ कम $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "सुकन्या: $1$2$3, जाहिसँ छुटल $4 नियमित भ' जाइत अछि"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "सुकन्या: छुटल $1 $2आब नियमित नहि भ' सकैत अछि$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "सुकन्या: $1किछु देय नहि$2, जमाक समय समाप्त भ' गेल अछि"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ई तारीख $2 दिन दूर अछि।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ई तारीख काल्हि अछि।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ई तारीख आइ अछि।" + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 क न्यूनतम जमा"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "सुकन्या: $1 क न्यूनतम जमा"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: छुटल जमा, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "सुकन्या: छुटल जमा, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "सुकन्या: जुर्माना, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "सुकन्या: $1 धरि कुल"),
    (r"^Total by " + D + r"$", "$1 धरि कुल"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "नियमित करबाक रकम + $2 लेल $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, एक बेर वा प्रत्येक छुटल साल लेल: अपन डाकघर वा बैंकसँ पूछू"),
    (r"^None: deposits stop (\d+) years after opening$", "कोनो नहि: खाता खुजलाक $1 सालक बाद जमा बन्न भ' जाइत अछि"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: योजना कहैत अछि जे खाता फेरसँ चालू करबाक लेल “पचास रुपयाक शुल्क, आ प्रत्येक चूक बला सालक पाँच सय रुपयाक न्यूनतम जमाक बकाया” लगैत अछि। एहिमे साफ नहि कहल गेल अछि जे $1 एक बेर अछि वा सभ साल, तेँ एतय PPF क कुल नहि देखाओल गेल अछि। अपन डाकघर वा बैंकसँ पूछू, आ खाता परिपक्व होबासँ पहिने ओकरा फेरसँ चालू करू।"),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "सुकन्यामे खाता खुजलासँ $1 साल धरि जमा लेल जाइत अछि; छुटल साल एही $2 सालक भीतर नियमित भ' सकैत अछि।"),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "चूकमे पड़ल सुकन्या खाता जँ खुजलाक $1 सालक भीतर नियमित नहि हो, तँ बादमे नियमित नहि भ' सकैत अछि। पूरा जमा रकम पर, चूकसँ पहिनेक जमा सहित, खाता बन्न होबा धरि योजनाक दरसँ सूद भेटैत रहैत अछि।"),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "प्रत्येक कर वर्षक कुल जमा, छुटल सालक जमा सहित, प्रत्येक योजनामे $1 क भीतर रहैत अछि।"),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: छुटल कर वर्ष 0 सँ $1 धरिक पूर्ण संख्यामे भरू।"),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "सुकन्या: छुटल कर वर्ष 0 सँ $1 धरिक पूर्ण संख्यामे भरू।"),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "सुकन्या: खाता खुजलाक बादक पूरा साल भरू, 0 सँ $1 धरि।"),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "सुकन्या: खाता खुजलाक बादक पूरा साल भरू। छुटल साल खाता खुजलाक $1 सालक भीतरे ठीक भ' सकैत अछि।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: एखन धरि जमा",
    "PPF: still due":
        "PPF: एखन जमा करब बाकी",
    "Sukanya: paid in so far":
        "सुकन्या: एखन धरि जमा",
    "Sukanya: still due":
        "सुकन्या: एखन जमा करब बाकी",
})
