"""Bodo page brx/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.brx.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " खायसे सान सिगां हो: 31 मार्सनि उनाव खालामनाय जमाया उननि खाजना बोसोराव सान जायो।"

PAGE = dict(
    name="PPF आरो सुकन्या एकाउन्ट चालु दोन",
    title=f"PPF आरो सुकन्या समृद्धि: 31 मार्सनि सिगां खमैबो जमा, बड़ो रावआव | {C.SITE_NAME}",
    desc="PPF एबा सुकन्या समृद्धि एकाउन्ट बन्द जानो नाङा, बेनि थाखाय 31 मार्स सिम खमैबो बेसेबां जमा खालामनांगौ, आरो हाबथानाय एकाउन्टखौ फिन चालु खालामनो बेसेबां लागोन।",
    blurb="31 मार्स सिम PPF आरो सुकन्याव खमैबो जमा, आरो हाबथानाय एकाउन्टखौ फिन चालु खालामनायनि खरच।",
    h1="31 मार्सनि सिगां नोंथांनि PPF आरो सुकन्या समृद्धि एकाउन्ट चालु दोन",
    lede=f"PPF एकाउन्टआव खाजना बोसोरफ्रोम खमैबो {_inr(_KP['min'])} आरो सुकन्या समृद्धि एकाउन्टआव खमैबो {_inr(_KS['min'])} जमा जानांगौ, "
         "नाङाब्ला एकाउन्टआ हाबथायो। नोंथांनि एकाउन्ट सायख आरो गोग्लैनाय बोसोर लिर: नोंथां बे बोसोरनि खमैबो जमा, एकाउन्ट फिन चालु खालामनायनि खरच, "
         "आरो 31 मार्सनि केलेन्डार रिमाइन्डार नायनो हागोन।",
    small="खमैबोनिख्रुइ खम जमा जानाय आबुं खाजना बोसोर (एप्रिलनिफ्राय मार्स) सान खालामनाय जादों। अनजिमाफोरा आसारनि फोरमायनाय आइननिफ्राय; थार रांखौ "
          "नोंथांनि पस्ट अफिस एबा बेंकआ आबेदन खालामनाय समाव दिहुनो। 31 मार्स सिमनि सानखौ भारतनि दिनैनि तारिखनिफ्राय सान खालामो। " + SHORT,
    secs=[("बे बिलाइनि आइन", [
        f"खमैबो जमा, खाजना बोसोरफ्रोम: PPF {_inr(_KP['min'])}, सुकन्या समृद्धि {_inr(_KS['min'])}। मोनसे खाजना बोसोराव गासैनिख्रुइ बांसिन: PPF {_inr(_KP['max'])}, सुकन्या {_inr(_KS['max'])}।",
        "खमैबो गोग्लैयोब्ला PPF एकाउन्टआ “बन्द” (discontinued) जायो: फिन चालु जायाखै सिम धार गैया, बाहागो बोखावनायबो गैया। सुकन्या एकाउन्टआ “गोग्लैनाय” (under default) जायो।",
        f"PPF खौ मेच्युरिटिनि सिगां फिन चालु खालाम: गोग्लैनाय बोसोरफ्रोमनि {_inr(_KP['min'])}, आरो {_inr(_KP['fee'])} नि फि।",
        f"सुकन्याखौ एकाउन्ट खेवनायनि {_KS['payYears']} बोसोरनि सिङाव थिक (regularise) खालाम: गोग्लैनाय बोसोरफ्रोमनि {_inr(_KS['min'])} आरो गोग्लैनाय बोसोरफ्रोमनि "
        f"{_inr(_KS['penalty'])} जरिमाना।",
        f"बेबादिल' नागारब्लाबो जमा रांआव सुद मोननो थायो। नाथाय PPF मेच्युर जानानै बन्द जायाखै सिम नोंथां गुबुन PPF एकाउन्ट खेवनो हाया, आरो सुकन्याखौ "
        f"{_KS['payYears']} बोसोरनि उनाव थिक खालामनो हाया।"]),
          ("PPF नि ₹50 फि खेबसे एबा बोसोरफ्रोम?", [
        "PPF आसार, 2019 आ बुङो बन्द एकाउन्टखौ मेच्युरिटिनि समाव पचास रांनि फि आरो गोग्लैनाय बोसोरफ्रोमनि पांच श' रांनि खमैबो जमानि बाकि लोगो फिन चालु खालामनो हायो।",
        f"गोग्लैनाय बोसोरफ्रोमनि {_inr(_KP['min'])} गोजौ। सोदोबफोरनिफ्राय गोजौ नङा {_inr(_KP['fee'])} नि फिया खेबसे एबा बोसोरफ्रोम, बेनिखायनो बे बिलाइया गोग्लैनाय जमा दिन्थियो "
        "नाथाय PPF नि गासै नङा: फिखौ नोंथांनि पस्ट अफिस एबा बेंकनिफ्राय सों।",
        "सुकन्या समृद्धिनि आइनआ गोजौ: गोग्लैनाय बोसोरफ्रोमनि पचास रांनि जरिमाना, बेनिखायनो बेनि गासैखौ दिन्थियो।",
        "रांखौ एकाउन्ट दंनाय पस्ट अफिस एबा बेंकआवल' हो, लिरनाय आबेदन लोगो। होनायनि सिगां बिसोरनिफ्राय रांखौ थिक खालाम।"])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "फिन चालु खालामनो जेबो गैया। "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "आंनि PPF एकाउन्ट दं",
    "PPF: tax years with no deposit": "PPF: जमा गैयि खाजना बोसोर",
    "Sukanya Samriddhi": "सुकन्या समृद्धि",
    "I have a Sukanya Samriddhi account": "आंनि सुकन्या समृद्धि एकाउन्ट दं",
    "Sukanya: tax years with no deposit": "सुकन्या: जमा गैयि खाजना बोसोर",
    "Full years since the account was opened": "एकाउन्ट खेवनायनिफ्राय आबुं बोसोर",
    "From the passbook. Needed if you missed a year": "पासबुकनिफ्राय नाय। जेबो बोसोर गोग्लैयोब्ला नांगौ",
    "What to pay by 31 March": "31 मार्स सिम मा होनांगौ",
    "PPF calculator": "PPF कैलकुलेटर", "Sukanya Samriddhi calculator": "सुकन्या समृद्धि कैलकुलेटर",
    "Track when each account matures": "एकाउन्ट फ्रोमबो माब्ला मेच्युर जायो नाय",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "जागायनो PPF एबा सुकन्या समृद्धि सायख।",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "सुकन्या: गोग्लैनाय बोसोरआ एकाउन्ट खेवनायनि उनावनि आबुं बोसोरनिख्रुइ बांसिन जानो हाया।",
    "PPF: revival fee": "PPF: फिन चालु खालामनायनि फि", "PPF: total to revive": "PPF: फिन चालु खालामनायनि गासै",
    "Ask your post office or bank": "नोंथांनि पस्ट अफिस एबा बेंकनिफ्राय सों",
    "Sukanya: to regularise": "सुकन्या: थिक (regularise) खालामनो",
    "Sukanya: deposits": "सुकन्या: जमा", "Sukanya: missed years": "सुकन्या: गोग्लैनाय बोसोर",
    "Can’t be regularised now": "दासिम थिक खालामनो हाया",
    "PPF missed deposits": "PPF नि गोग्लैनाय जमा", "Sukanya missed deposits": "सुकन्यानि गोग्लैनाय जमा", "Sukanya penalty": "सुकन्या जरिमाना",
    "To regularise": "थिक खालामनो", "Missed deposits + penalty": "गोग्लैनाय जमा + जरिमाना",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "थार रांखौ नोंथांनि पस्ट अफिस एबा बेंकआ आबेदननि समाव दिहुनो; होनायनि सिगां बिसोरनिफ्राय सों।",
    "Add a 31 March reminder to my calendar": "31 मार्सनि रिमाइन्डारखौ आंनि केलेन्डाराव दाजाब",
    "Nothing to revive.": "फिन चालु खालामनो जेबो गैया।",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "$1 निख्रुइ खम जमा जानाय सिगांनि बोसोर (एप्रिलनिफ्राय मार्स)। जेबो गैयाब्ला 0। बे बोसोरखौ सान खालामनो नाङा"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "$1 निख्रुइ खम जमा जानाय सिगांनि बोसोर। जेबो गैयाब्ला 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 सिम: $2; $3।"),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 सिम: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 सिम: $2।"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 सिम: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: खमैबो $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: बे बोसोरनि $1$2$3, आरो एकाउन्ट फिन चालु खालामनो $4 नि गोग्लैनाय जमा आरो फि"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "सुकन्या: खमैबो $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "सुकन्या: $1$2$3, जायनिफ्राय गोग्लैनाय $4 थिक जायो"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "सुकन्या: गोग्लैनाय $1 $2दासिम थिक खालामनो हाया$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "सुकन्या: $1जेबो होनांगौ नङा$2, जमानि समआ जोबबाय"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1बे तारिखआ $2 सान गोजानाव दं।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1बे तारिखआ गाबोन।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1बे तारिखआ दिनै।" + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 नि खमैबो जमा"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "सुकन्या: $1 नि खमैबो जमा"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: गोग्लैनाय जमा, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "सुकन्या: गोग्लैनाय जमा, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "सुकन्या: जरिमाना, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "सुकन्या: $1 सिम गासै"),
    (r"^Total by " + D + r"$", "$1 सिम गासै"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "थिक खालामनायनि रां + $2 नि थाखाय $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, खेबसे एबा गोग्लैनाय बोसोरफ्रोमनि थाखाय: नोंथांनि पस्ट अफिस एबा बेंकनिफ्राय सों"),
    (r"^None: deposits stop (\d+) years after opening$", "जेबो गैया: एकाउन्ट खेवनायनि $1 बोसोरनि उनाव जमा बन्द जायो"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: आसारआ बुङो एकाउन्ट फिन चालु खालामनो “पचास रांनि फि, आरो गोग्लैनाय बोसोरफ्रोमनि पांच श' रांनि खमैबो जमानि बाकि” लागो। "
     "बेयाव गोजौ बुङा $1 खेबसे एबा बोसोरफ्रोम, बेनिखायनो बेयाव PPF नि गासै दिन्थियाखै। नोंथांनि पस्ट अफिस एबा बेंकनिफ्राय सों, आरो एकाउन्ट मेच्युर जानायनि सिगां बेखौ फिन चालु खालाम।"),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "सुकन्याव एकाउन्ट खेवनायनिफ्राय $1 बोसोर सिम जमा लायो; गोग्लैनाय बोसोरखौ बे $2 बोसोरनि सिङाव थिक खालामनो हायो।"),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "गोग्लैनाय सुकन्या एकाउन्टखौ खेवनायनि $1 बोसोरनि सिङाव थिक खालामाब्ला, उनाव थिक खालामनो हाया। गासै जमा रांआव, गोग्लैनायनि सिगांनि जमा लोगो, एकाउन्ट बन्द जायाखै सिम आसारनि दरजों सुद मोननो थायो।"),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "खाजना बोसोरफ्रोमनि गासै जमा, गोग्लैनाय बोसोरनि जमा लोगो, आसार फ्रोमबोआव $1 नि सिङाव थायो।"),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: गोग्लैनाय खाजना बोसोरखौ 0 निफ्राय $1 सिमनि आबुं अनजिमायाव लिर।"),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "सुकन्या: गोग्लैनाय खाजना बोसोरखौ 0 निफ्राय $1 सिमनि आबुं अनजिमायाव लिर।"),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "सुकन्या: एकाउन्ट खेवनायनि उनावनि आबुं बोसोर लिर, 0 निफ्राय $1 सिम।"),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "सुकन्या: एकाउन्ट खेवनायनि उनावनि आबुं बोसोर लिर। गोग्लैनाय बोसोरखौ एकाउन्ट खेवनायनि $1 बोसोरनि सिङावल' थिक खालामनो हायो।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: दासिम जमा",
    "PPF: still due":
        "PPF: दासिमबो जमा खालामनांगौ",
    "Sukanya: paid in so far":
        "सुकन्या: दासिम जमा",
    "Sukanya: still due":
        "सुकन्या: दासिमबो जमा खालामनांगौ",
})
