"""Nepali page hi/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.ne.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " केही दिनअघि नै तिर्नुहोस्: 31 मार्चपछि गरेको जम्मा अर्को कर वर्षमा गनिन्छ।"

PAGE = dict(
    name="PPF र सुकन्या खाता चालु राख्नुहोस्",
    title=f"PPF र सुकन्या समृद्धि: 31 मार्चअघि न्यूनतम जम्मा, नेपालीमा | {C.SITE_NAME}",
    desc="PPF वा सुकन्या समृद्धि खाता बन्द नहोस् भनेर 31 मार्चसम्म कम्तीमा कति जम्मा गर्नुपर्छ, र रोकिएको खाता फेरि चालु गर्न कति लाग्छ।",
    blurb="31 मार्चसम्म PPF र सुकन्यामा न्यूनतम जम्मा, र रोकिएको खाता फेरि चालु गर्ने खर्च।",
    h1="31 मार्चअघि आफ्नो PPF र सुकन्या समृद्धि खाता चालु राख्नुहोस्",
    lede=f"PPF खातामा हरेक कर वर्ष कम्तीमा {_inr(_KP['min'])} र सुकन्या समृद्धि खातामा कम्तीमा {_inr(_KS['min'])} जम्मा हुनुपर्छ, "
         "नत्र खाता रोकिन्छ। आफ्ना खाता छान्नुहोस् र छुटेका वर्ष हाल्नुहोस्: तपाईंले यस वर्षको न्यूनतम जम्मा, खाता फेरि चालु गर्ने खर्च, "
         "र 31 मार्चको क्यालेन्डर रिमाइन्डर देख्नुहुनेछ।",
    small="न्यूनतमभन्दा कम जम्मा भएका पूरा कर वर्ष (अप्रिलदेखि मार्च) गनिएका छन्। अङ्कहरू योजनाका प्रकाशित नियमबाट हुन्; ठ्याक्कै रकम "
          "तपाईंको हुलाक वा बैंकले निवेदन दिँदा निकाल्छ। 31 मार्चसम्मका दिन भारतको आजको मितिबाट गनिन्छन्। " + SHORT,
    secs=[("यो पेजका नियम", [
        f"न्यूनतम जम्मा, हरेक कर वर्ष: PPF {_inr(_KP['min'])}, सुकन्या समृद्धि {_inr(_KS['min'])}। एक कर वर्षमा अधिकतम: PPF {_inr(_KP['max'])}, सुकन्या {_inr(_KS['max'])}।",
        "न्यूनतम छुटेमा PPF खाता “बन्द” (discontinued) हुन्छ: फेरि चालु नभएसम्म न ऋण, न आंशिक निकासी। सुकन्या खाता “चुकमा” (under default) जान्छ।",
        f"PPF लाई परिपक्वताअघि फेरि चालु गर्नुहोस्: हरेक छुटेको वर्षको {_inr(_KP['min'])}, र {_inr(_KP['fee'])} को शुल्क।",
        f"सुकन्यालाई खाता खोलेको {_KS['payYears']} वर्षभित्र नियमित (regularise) गर्नुहोस्: हरेक छुटेको वर्षको {_inr(_KS['min'])} र हरेक छुटेको वर्षको "
        f"{_inr(_KS['penalty'])} जरिवाना।",
        f"त्यसै छोडे पनि जम्मा रकममा ब्याज पाइरहन्छ। तर PPF परिपक्व भएर बन्द नभएसम्म तपाईं अर्को PPF खाता खोल्न सक्नुहुन्न, र सुकन्या "
        f"{_KS['payYears']} वर्षपछि नियमित हुन सक्दैन।"]),
          ("PPF को ₹50 शुल्क एक पटक कि हरेक वर्ष?", [
        "PPF योजना, 2019 भन्छ कि बन्द खाता परिपक्वता अवधिभित्र पचास रुपैयाँको शुल्क र हरेक चुकेको वर्षको पाँच सय रुपैयाँको न्यूनतम जम्माको बक्यौतासहित फेरि चालु हुन सक्छ।",
        f"हरेक छुटेको वर्षको {_inr(_KP['min'])} स्पष्ट छ। शब्दबाट स्पष्ट छैन कि {_inr(_KP['fee'])} को शुल्क एक पटक हो कि हरेक वर्ष, त्यसैले यो पेजले छुटेका जम्मा देखाउँछ "
        "तर PPF को कुल रकम होइन: शुल्क आफ्नो हुलाक वा बैंकलाई सोध्नुहोस्।",
        "सुकन्या समृद्धिको पाठ स्पष्ट छ: हरेक चुकेको वर्षको पचास रुपैयाँ जरिवाना, त्यसैले त्यसको कुल रकम देखाइन्छ।",
        "पैसा खाता भएकै हुलाक वा बैंकमा, लिखित निवेदनसहित तिर्नुहोस्। तिर्नुअघि उनीहरूसँग रकम पक्का गर्नुहोस्।"])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "फेरि चालु गर्नुपर्ने केही छैन। "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "मेरो PPF खाता छ",
    "PPF: tax years with no deposit": "PPF: जम्मा नभएका कर वर्ष",
    "Sukanya Samriddhi": "सुकन्या समृद्धि",
    "I have a Sukanya Samriddhi account": "मेरो सुकन्या समृद्धि खाता छ",
    "Sukanya: tax years with no deposit": "सुकन्या: जम्मा नभएका कर वर्ष",
    "Full years since the account was opened": "खाता खोलेदेखिका पूरा वर्ष",
    "From the passbook. Needed if you missed a year": "पासबुकबाट हेर्नुहोस्। कुनै वर्ष छुटेको भए आवश्यक",
    "What to pay by 31 March": "31 मार्चसम्म के तिर्ने",
    "PPF calculator": "PPF क्याल्कुलेटर", "Sukanya Samriddhi calculator": "सुकन्या समृद्धि क्याल्कुलेटर",
    "Track when each account matures": "हरेक खाता कहिले परिपक्व हुन्छ हेर्नुहोस्",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "सुरु गर्न PPF वा सुकन्या समृद्धि छान्नुहोस्।",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "सुकन्या: छुटेका वर्ष खाता खोलेदेखिका पूरा वर्षभन्दा बढी हुन सक्दैनन्।",
    "PPF: revival fee": "PPF: फेरि चालु गर्ने शुल्क", "PPF: total to revive": "PPF: फेरि चालु गर्ने कुल रकम",
    "Ask your post office or bank": "आफ्नो हुलाक वा बैंकलाई सोध्नुहोस्",
    "Sukanya: to regularise": "सुकन्या: नियमित (regularise) गर्न",
    "Sukanya: deposits": "सुकन्या: जम्मा", "Sukanya: missed years": "सुकन्या: छुटेका वर्ष",
    "Can’t be regularised now": "अब नियमित हुन सक्दैन",
    "PPF missed deposits": "PPF का छुटेका जम्मा", "Sukanya missed deposits": "सुकन्याका छुटेका जम्मा", "Sukanya penalty": "सुकन्या जरिवाना",
    "To regularise": "नियमित गर्न", "Missed deposits + penalty": "छुटेका जम्मा + जरिवाना",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "ठ्याक्कै रकम तपाईंको हुलाक वा बैंकले निवेदनका बेला निकाल्छ; तिर्नुअघि उनीहरूलाई सोध्नुहोस्।",
    "Add a 31 March reminder to my calendar": "31 मार्चको रिमाइन्डर मेरो क्यालेन्डरमा थप्नुहोस्",
    "Nothing to revive.": "फेरि चालु गर्नुपर्ने केही छैन।",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "$1 भन्दा कम जम्मा भएका अघिल्ला वर्ष (अप्रिलदेखि मार्च)। कुनै छैन भने 0। यो वर्ष नगन्नुहोस्"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "$1 भन्दा कम जम्मा भएका अघिल्ला वर्ष। कुनै छैन भने 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 सम्म: $2; $3।"),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 सम्म: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 सम्म: $2।"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 सम्म: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: कम्तीमा $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: यस वर्षको $1$2$3, र खाता फेरि चालु गर्न $4 का छुटेका जम्मा र शुल्क"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "सुकन्या: कम्तीमा $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "सुकन्या: $1$2$3, जसले छुटेका $4 नियमित गर्छ"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "सुकन्या: छुटेका $1 $2अब नियमित हुन सक्दैनन्$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "सुकन्या: $1केही तिर्नुपर्ने छैन$2, जम्मा गर्ने समय सकिइसकेको छ"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1यो मिति $2 दिन टाढा छ।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1यो मिति भोलि हो।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1यो मिति आज हो।" + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 को न्यूनतम जम्मा"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "सुकन्या: $1 को न्यूनतम जम्मा"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: छुटेका जम्मा, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "सुकन्या: छुटेका जम्मा, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "सुकन्या: जरिवाना, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "सुकन्या: $1 सम्म कुल"),
    (r"^Total by " + D + r"$", "$1 सम्म कुल"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "नियमित गर्ने रकम + $2 का लागि $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, एक पटक वा हरेक छुटेको वर्षका लागि: आफ्नो हुलाक वा बैंकलाई सोध्नुहोस्"),
    (r"^None: deposits stop (\d+) years after opening$", "कुनै होइन: खाता खोलेको $1 वर्षपछि जम्मा बन्द हुन्छ"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: योजना भन्छ कि खाता फेरि चालु गर्न “पचास रुपैयाँको शुल्क, र हरेक चुकेको वर्षको पाँच सय रुपैयाँको न्यूनतम जम्माको बक्यौता” लाग्छ। "
     "यसमा स्पष्ट भनिएको छैन कि $1 एक पटक हो कि हरेक वर्ष, त्यसैले यहाँ PPF को कुल रकम देखाइएको छैन। आफ्नो हुलाक वा बैंकलाई सोध्नुहोस्, र खाता परिपक्व हुनुअघि नै फेरि चालु गर्नुहोस्।"),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "सुकन्यामा खाता खोलेदेखि $1 वर्षसम्म जम्मा लिइन्छ; छुटेको वर्ष यिनै $2 वर्षभित्र नियमित हुन सक्छ।"),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "चुकमा परेको सुकन्या खाता खोलेको $1 वर्षभित्र नियमित भएन भने पछि नियमित हुन सक्दैन। पूरै जम्मा रकममा, चुकअघिका जम्मासमेत, खाता बन्द नभएसम्म योजनाको दरमा ब्याज पाइरहन्छ।"),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "हरेक कर वर्षको कुल जम्मा, छुटेका वर्षका जम्मासमेत, हरेक योजनामा $1 भित्र रहन्छ।"),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: छुटेका कर वर्ष 0 देखि $1 सम्मको पूर्ण सङ्ख्यामा हाल्नुहोस्।"),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "सुकन्या: छुटेका कर वर्ष 0 देखि $1 सम्मको पूर्ण सङ्ख्यामा हाल्नुहोस्।"),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "सुकन्या: खाता खोलेदेखिका पूरा वर्ष हाल्नुहोस्, 0 देखि $1 सम्म।"),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "सुकन्या: खाता खोलेदेखिका पूरा वर्ष हाल्नुहोस्। छुटेको वर्ष खाता खोलेको $1 वर्षभित्र मात्र मिलाउन सकिन्छ।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: अहिलेसम्म जम्मा",
    "PPF: still due":
        "PPF: अझै जम्मा गर्न बाँकी",
    "Sukanya: paid in so far":
        "सुकन्या: अहिलेसम्म जम्मा",
    "Sukanya: still due":
        "सुकन्या: अझै जम्मा गर्न बाँकी",
})
