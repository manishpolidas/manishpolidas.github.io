"""Sanskrit page sa/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.sa.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " कतिपयदिनानि पूर्वं ददातु: 31 मार्च अनन्तरं कृतः निक्षेपः अग्रिमकरवर्षे गण्यते।"

PAGE = dict(
    name="PPF सुकन्याखातं च सक्रियं रक्षतु",
    title=f"PPF सुकन्या-समृद्धिः च: 31 मार्च तः पूर्वं न्यूनतमनिक्षेपः, संस्कृते | {C.SITE_NAME}",
    desc="PPF सुकन्या-समृद्धि-खातं वा न निरुद्ध्येत, तदर्थं 31 मार्च पर्यन्तं न्यूनातिन्यूनं कियत् निक्षेप्तव्यम्, निरुद्धं खातं पुनः सक्रियं कर्तुं कियत् व्ययः भविष्यति च।",
    blurb="31 मार्च पर्यन्तं PPF सुकन्यायां च न्यूनतमनिक्षेपः, निरुद्धखातस्य पुनःसक्रियीकरणव्ययः च।",
    h1="31 मार्च तः पूर्वं स्वस्य PPF सुकन्या-समृद्धि-खातं च सक्रियं रक्षतु",
    lede=f"PPF खाते प्रतिकरवर्षं न्यूनातिन्यूनं {_inr(_KP['min'])} सुकन्या-समृद्धि-खाते च न्यूनातिन्यूनं {_inr(_KS['min'])} निक्षेप्तव्यम्, "
         "अन्यथा खातं निरुद्ध्यते। स्वखातानि चिनोतु त्यक्तवर्षाणि च लिखतु: भवान् अस्य वर्षस्य न्यूनतमनिक्षेपं, खातस्य पुनःसक्रियीकरणव्ययं, "
         "31 मार्च पञ्चाङ्गस्मारकं च द्रक्ष्यति।",
    small="सम्पूर्णकरवर्षाणि (अप्रैलतः मार्चपर्यन्तम्) गणितानि येषु न्यूनतमात् न्यूनः निक्षेपः जातः। अङ्काः योजनानां प्रकाशितनियमेभ्यः; यथार्थं धनं "
          "भवतः डाकघरः वित्तकोषः वा आवेदनसमये गणयति। 31 मार्च पर्यन्तं दिनानि भारतस्य अद्यतनतिथ्या गण्यन्ते। " + SHORT,
    secs=[("अस्य पृष्ठस्य नियमाः", [
        f"न्यूनतमनिक्षेपः, प्रतिकरवर्षम्: PPF {_inr(_KP['min'])}, सुकन्या-समृद्धिः {_inr(_KS['min'])}। एकस्मिन् करवर्षे अधिकतमम्: PPF {_inr(_KP['max'])}, सुकन्या {_inr(_KS['max'])}।",
        "न्यूनतमः त्यक्तः चेत् PPF खातं “निरुद्धम्” (discontinued) भवति: पुनःसक्रियीकरणपर्यन्तं न ऋणं, न आंशिकनिष्कासनम्। सुकन्याखातं “प्रमादे” (under default) गच्छति।",
        f"PPF परिपाकात् पूर्वं पुनः सक्रियं करोतु: प्रत्येकत्यक्तवर्षस्य {_inr(_KP['min'])}, {_inr(_KP['fee'])} शुल्कं च।",
        f"सुकन्यां खातोद्घाटनस्य {_KS['payYears']} वर्षाणाम् अन्तः नियमितं (regularise) करोतु: प्रत्येकत्यक्तवर्षस्य {_inr(_KS['min'])} प्रत्येकत्यक्तवर्षस्य "
        f"{_inr(_KS['penalty'])} दण्डः च।",
        f"एवम् एव त्यजति चेत् अपि निक्षिप्ते धने व्याजः प्राप्यते एव। किन्तु PPF परिपाकेन पिधानपर्यन्तं भवान् अन्यत् PPF खातं न उद्घाटयितुं शक्नोति, सुकन्या च "
        f"{_KS['payYears']} वर्षानन्तरं नियमितं न भवितुं शक्नोति।"]),
          ("PPF ₹50 शुल्कम् एकवारम् उत प्रतिवर्षम्?", [
        "PPF योजना, 2019 वदति यत् निरुद्धं खातं परिपाकावधौ पञ्चाशत्-रूप्यक-शुल्केन प्रत्येकप्रमादवर्षस्य पञ्चशत-रूप्यक-न्यूनतमनिक्षेपस्य बकायेन च सह पुनः सक्रियं भवितुम् अर्हति।",
        f"प्रत्येकत्यक्तवर्षस्य {_inr(_KP['min'])} स्पष्टाः। शब्दैः न स्पष्टं यत् {_inr(_KP['fee'])} शुल्कम् एकवारम् उत प्रतिवर्षम्, अतः इदं पृष्ठं त्यक्तनिक्षेपान् दर्शयति "
        "किन्तु PPF सकलं न: शुल्कं स्वडाकघरं वित्तकोषं वा पृच्छतु।",
        "सुकन्या-समृद्धेः पाठः स्पष्टः: प्रत्येकप्रमादवर्षस्य पञ्चाशत्-रूप्यक-दण्डः, अतः तस्य सकलं दर्श्यते।",
        "धनं तस्मिन् एव डाकघरे वित्तकोषे वा ददातु यत्र खातम् अस्ति, लिखितावेदनेन सह। दानात् पूर्वं तैः सह धनं निश्चिनोतु।"])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "पुनःसक्रियीकरणाय किमपि नास्ति। "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "मम PPF खातम् अस्ति",
    "PPF: tax years with no deposit": "PPF: निक्षेपरहितानि करवर्षाणि",
    "Sukanya Samriddhi": "सुकन्या-समृद्धिः",
    "I have a Sukanya Samriddhi account": "मम सुकन्या-समृद्धि-खातम् अस्ति",
    "Sukanya: tax years with no deposit": "सुकन्या: निक्षेपरहितानि करवर्षाणि",
    "Full years since the account was opened": "खातोद्घाटनात् परं सम्पूर्णवर्षाणि",
    "From the passbook. Needed if you missed a year": "पासबुक-तः पश्यतु। किञ्चित् वर्षं त्यक्तं चेत् आवश्यकम्",
    "What to pay by 31 March": "31 मार्च पर्यन्तं किं देयम्",
    "PPF calculator": "PPF गणकम्", "Sukanya Samriddhi calculator": "सुकन्या-समृद्धि-गणकम्",
    "Track when each account matures": "प्रत्येकं खातं कदा परिपच्यते इति पश्यतु",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "आरब्धुं PPF सुकन्या-समृद्धिं वा चिनोतु।",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "सुकन्या: त्यक्तवर्षाणि खातोद्घाटनात् परं सम्पूर्णवर्षेभ्यः अधिकानि भवितुं न अर्हन्ति।",
    "PPF: revival fee": "PPF: पुनःसक्रियीकरणशुल्कम्", "PPF: total to revive": "PPF: पुनःसक्रियीकरणाय सकलम्",
    "Ask your post office or bank": "स्वडाकघरं वित्तकोषं वा पृच्छतु",
    "Sukanya: to regularise": "सुकन्या: नियमितीकरणाय (regularise)",
    "Sukanya: deposits": "सुकन्या: निक्षेपाः", "Sukanya: missed years": "सुकन्या: त्यक्तवर्षाणि",
    "Can’t be regularised now": "अधुना नियमितानि भवितुं न अर्हन्ति",
    "PPF missed deposits": "PPF त्यक्तनिक्षेपाः", "Sukanya missed deposits": "सुकन्यायाः त्यक्तनिक्षेपाः", "Sukanya penalty": "सुकन्या-दण्डः",
    "To regularise": "नियमितीकरणाय", "Missed deposits + penalty": "त्यक्तनिक्षेपाः + दण्डः",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "यथार्थं धनं भवतः डाकघरः वित्तकोषः वा आवेदनसमये गणयति; दानात् पूर्वं तान् पृच्छतु।",
    "Add a 31 March reminder to my calendar": "31 मार्च स्मारकं मम पञ्चाङ्गे योजयतु",
    "Nothing to revive.": "पुनःसक्रियीकरणाय किमपि नास्ति।",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "पूर्ववर्षाणि (अप्रैलतः मार्चपर्यन्तम्) येषु $1 तः न्यूनः निक्षेपः जातः। न किमपि चेत् 0। इदं वर्षं न गणयतु"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "पूर्ववर्षाणि येषु $1 तः न्यूनः निक्षेपः जातः। न किमपि चेत् 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 पर्यन्तम्: $2; $3।"),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 पर्यन्तम्: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 पर्यन्तम्: $2।"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 पर्यन्तम्: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: न्यूनातिन्यूनं $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: अस्य वर्षस्य $1$2$3, खातस्य पुनःसक्रियीकरणाय च $4 त्यक्तनिक्षेपाः शुल्कं च"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "सुकन्या: न्यूनातिन्यूनं $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "सुकन्या: $1$2$3, येन त्यक्ताः $4 नियमिताः भवन्ति"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "सुकन्या: त्यक्ताः $1 $2अधुना नियमिताः भवितुं न अर्हन्ति$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "सुकन्या: $1किमपि देयं नास्ति$2, निक्षेपसमयः समाप्तः"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1इयं तिथिः $2 दिनानि दूरे।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1इयं तिथिः श्वः।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1इयं तिथिः अद्य।" + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 न्यूनतमनिक्षेपः"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "सुकन्या: $1 न्यूनतमनिक्षेपः"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: त्यक्तनिक्षेपाः, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "सुकन्या: त्यक्तनिक्षेपाः, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "सुकन्या: दण्डः, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "सुकन्या: $1 पर्यन्तं सकलम्"),
    (r"^Total by " + D + r"$", "$1 पर्यन्तं सकलम्"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "नियमितीकरणधनम् + $2 कृते $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, एकवारं प्रत्येकत्यक्तवर्षाय वा: स्वडाकघरं वित्तकोषं वा पृच्छतु"),
    (r"^None: deposits stop (\d+) years after opening$", "न किमपि: खातोद्घाटनस्य $1 वर्षानन्तरं निक्षेपाः स्थगिताः भवन्ति"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: योजना वदति यत् खातस्य पुनःसक्रियीकरणाय “पञ्चाशत्-रूप्यक-शुल्कं, प्रत्येकप्रमादवर्षस्य पञ्चशत-रूप्यक-न्यूनतमनिक्षेपस्य बकायः च” लगति। "
     "अत्र स्पष्टं न उक्तं यत् $1 एकवारम् उत प्रतिवर्षम्, अतः अत्र PPF सकलं न दर्शितम्। स्वडाकघरं वित्तकोषं वा पृच्छतु, खातपरिपाकात् पूर्वं च तत् पुनः सक्रियं करोतु।"),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "सुकन्यायां खातोद्घाटनात् $1 वर्षपर्यन्तं निक्षेपाः गृह्यन्ते; त्यक्तं वर्षम् एतेषाम् एव $2 वर्षाणाम् अन्तः नियमितं भवितुम् अर्हति।"),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "प्रमादे पतितं सुकन्याखातं यदि उद्घाटनस्य $1 वर्षाणाम् अन्तः नियमितं न भवति, तर्हि पश्चात् नियमितं न भवितुम् अर्हति। सम्पूर्णे निक्षिप्तधने, प्रमादात् पूर्वतननिक्षेपसहिते, खातपिधानपर्यन्तं योजनादरेण व्याजः प्राप्यते एव।"),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "प्रत्येककरवर्षस्य सकलनिक्षेपः, त्यक्तवर्षनिक्षेपसहितः, प्रत्येकयोजनायां $1 अन्तः तिष्ठति।"),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: त्यक्तकरवर्षाणि 0 तः $1 पर्यन्तं पूर्णसङ्ख्यया लिखतु।"),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "सुकन्या: त्यक्तकरवर्षाणि 0 तः $1 पर्यन्तं पूर्णसङ्ख्यया लिखतु।"),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "सुकन्या: खातोद्घाटनात् परं सम्पूर्णवर्षाणि लिखतु, 0 तः $1 पर्यन्तम्।"),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "सुकन्या: खातोद्घाटनात् परं सम्पूर्णवर्षाणि लिखतु। त्यक्तं वर्षं खातोद्घाटनस्य $1 वर्षाणाम् अन्तः एव संशोधयितुं शक्यते।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: अद्यावधि निक्षिप्तम्",
    "PPF: still due":
        "PPF: इदानीमपि निक्षेप्तव्यम्",
    "Sukanya: paid in so far":
        "सुकन्या: अद्यावधि निक्षिप्तम्",
    "Sukanya: still due":
        "सुकन्या: इदानीमपि निक्षेप्तव्यम्",
})
