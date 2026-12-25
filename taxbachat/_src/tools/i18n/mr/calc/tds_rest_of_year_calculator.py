"""Marathi page mr/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.mr.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "सहसा असे होते; तुमच्या नियोक्त्याचे पेरोल वेगळे असू शकते."

PAGE = dict(
    name="उरलेल्या वर्षाचा TDS",
    title=f"उरलेल्या वर्षाचा TDS: जानेवारी ते मार्चची पगार स्लिप, मराठीत | {C.SITE_NAME}",
    desc="वर्षाचा कर आणि आतापर्यंत कापलेला TDS भरा: मार्चपर्यंत उरलेल्या महिन्यांत दरमहा पगारातून किती TDS कापला जाईल, आणि तुम्ही आधीच जास्त भरले आहे का.",
    blurb="मार्चपर्यंत उरलेल्या महिन्यांत तुमच्या पगार स्लिपमधून दरमहा किती TDS कापला जाईल.",
    h1="उरलेल्या वर्षाचा TDS",
    lede="वर्षाचा तुमचा कर आणि नियोक्त्याने आतापर्यंत कापलेला TDS भरा. पाहा की पगारातून अजून किती कर कापायचा आहे, मार्चपर्यंत दरमहा "
         "तो किती होतो, आणि तुम्ही आधीच गरजेपेक्षा जास्त भरले आहे का.",
    small=f"एका नियोक्त्याकडून पगार घेणाऱ्या रहिवाशासाठी, कर वर्ष {Y}. उरलेला कर उरलेल्या महिन्यांत समान वाटला आहे, जवळच्या रुपयापर्यंत, "
          "आणि उरलेले एक-दोन रुपये शेवटच्या महिन्यात जातात. सहसा असेच होते; तुमच्या नियोक्त्याचे पेरोल वेगळे असू शकते, "
          "उदा. बोनस, उशिरा दिलेली घोषणा किंवा न स्वीकारलेल्या पुराव्यांनंतर. " + SHORT,
    secs=[("हे कसे चालते", [
        "नियोक्ता पगार देताना TDS कापतो (आयकर कायदा, 2025 चे कलम 392(1)), वर्षाचे अंदाजे उत्पन्न, वजावटी आणि करप्रणालीच्या आधारे.",
        "दर महिन्याला पेरोल पूर्ण वर्षाचा कर काढते, आतापर्यंत कापलेला TDS वजा करते आणि उरलेल्याला उरलेल्या महिन्यांनी भागते. हे पान तुमच्या आकड्यांवरून हेच करते.",
        "हा महिनाही मोजला जातो: जानेवारीत 3 महिने उरतात (जानेवारी, फेब्रुवारी, मार्च), फेब्रुवारीत 2 आणि मार्चमध्ये 1. एप्रिल ते डिसेंबरपर्यंत, "
        "मार्चपर्यंतचे महिने, हा महिना धरून: एप्रिलमध्ये 12, डिसेंबरमध्ये 4. तारीख भारताची धरली जाते.",
        "आतापर्यंतचा TDS वर्षाच्या करापेक्षा जास्त असेल तर पेरोल सहसा आणखी काही कापत नाही. जास्त कापलेले पैसे रिटर्न भरल्यावर परतावा म्हणून परत मिळतात.",
        "एकही महिना उरला नसेल तर उरलेला कर या वर्षीच्या पगारातून कापला जाऊ शकत नाही: रिटर्न भरण्यापूर्वी तो स्वतः भरा."])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "हे आकडे एका लिंकमधून आले आहेत, म्हणून जतन केलेले नाहीत आणि तुमचे स्वतःचे जतन केलेले आकडे जसेच्या तसे आहेत.",
    "Keep these": "हे ठेवा",
    "March": "मार्च", "Information, not advice.": "ही माहिती आहे, सल्ला नाही.",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "तुमचा कर आणि TDS",
    "Tax for the year, estimated": "वर्षाचा कर, अंदाजे",
    "TDS deducted so far": "आतापर्यंत कापलेला TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "एप्रिलपासूनच्या तुमच्या पगार स्लिपमधील (payslips) TDS ची बेरीज करा, किंवा तुमच्या मागच्या पगार स्लिपमधून वाचा",
    "Months left, this month included": "उरलेले महिने, हा महिना धरून",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "रिकामे ठेवल्यास मोजणी भारताच्या आजच्या तारखेवरून होते: जानेवारीत 3, फेब्रुवारीत 2, मार्चमध्ये 1; एप्रिल ते डिसेंबरपर्यंत, मार्चपर्यंतचे महिने, हा महिना धरून",
    "Your TDS to March": "मार्चपर्यंत तुमचा TDS",
    "Enter your tax for the year to see the months left.": "उरलेल्या महिन्यांचा हिशोब पाहण्यासाठी वर्षाचा तुमचा कर भरा.",
    "Check your figures": "तुमचे आकडे तपासा",
    "The tax for the year and the TDS so far can’t be below zero.": "वर्षाचा कर आणि आतापर्यंतचा TDS शून्यापेक्षा कमी असू शकत नाहीत.",
    "Check the months left": "उरलेले महिने तपासा",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "उरलेले महिने 0 ते 12 पर्यंतची पूर्ण संख्या असली पाहिजे. भारताच्या आजच्या तारखेवरून मोजण्यासाठी हे रिकामे ठेवा.",
    "No months are left in this tax year": "या कर वर्षात एकही महिना उरलेला नाही",
    "The TDS so far matches the tax for the year.": "आतापर्यंतचा TDS वर्षाच्या कराइतकाच आहे.",
    "No more TDS is needed": "आणखी TDS ची गरज नाही", "Nothing to deduct": "कापण्यासारखे काही नाही",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "नियोक्त्याच्या हिशोबाने वर्षाचा कर जास्त असेल तर तो तरीही TDS कापू शकतो. तुम्हाला हे जास्त वाटले तर पेरोलकडून त्याचा हिशोब मागा.",
    "Tax for the year": "वर्षाचा कर", "Paid over the tax for the year": "वर्षाच्या करापेक्षा जास्त भरले",
    "Tax left": "उरलेला कर", "Months left": "उरलेले महिने", "TDS each month from now": "आतापासून दरमहा TDS",
    "In March, with the rupees left over": "मार्चमध्ये, उरलेल्या रुपयांसह", "Average a month so far": "आतापर्यंतची मासिक सरासरी",
    "Refund when you file, on these figures": "रिटर्न भरल्यावर परतावा, या आकड्यांवर",
    "As you entered": "तुम्ही भरल्याप्रमाणे", "Less TDS so far": "वजा: आतापर्यंतचा TDS", "Paid over": "जास्त भरले",
    "TDS so far minus the tax for the year": "आतापर्यंतचा TDS वजा वर्षाचा कर",
    "Tax for the year minus TDS so far": "वर्षाचा कर वजा आतापर्यंतचा TDS",
    "Each month": "दरमहा", "Average so far": "आतापर्यंतची सरासरी", "Each month from now": "आतापासून दरमहा",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "ही माहिती आहे, सल्ला नाही. समान वाटणी ही पेरोलची नेहमीची पद्धत आहे; तुमचा नियोक्ता शेवटचा TDS त्याच्या नोंदी, स्वीकारलेले पुरावे आणि कोणत्याही बोनसच्या आधारे काढतो.",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "उरलेले महिने, हा महिना धरून: जानेवारीत 3, फेब्रुवारीत 2, मार्चमध्ये 1; एप्रिल ते डिसेंबरपर्यंत, मार्चपर्यंतचे महिने. जवळच्या रुपयापर्यंत पूर्णांकित; जे उरेल ते शेवटच्या महिन्यात जाते.",
    "I worked out my TDS for the rest of the year.": "मी उरलेल्या वर्षाचा माझा TDS काढला.",
    "Cut the tax before 31 March": "31 मार्चपूर्वी कर कमी करा",
    "Check your declaration and proofs": "तुमची घोषणा आणि पुरावे तपासा",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 ते मार्च"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "कर वर्ष $1 चा तुमचा संपूर्ण कर, उपकरासह (cess)"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "वर्षाचा तुमचा कर माहीत नाही? तो $1आयकर कॅल्क्युलेटर$2 वर काढा आणि मग इथे परत या."),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 कर अजून बाकी आहे. तो आता या वर्षीच्या पगारातून कापला जाऊ शकत नाही: रिटर्न भरण्यापूर्वी तो स्वतः भरा."),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "तुम्ही वर्षाच्या करापेक्षा $1 जास्त भरले आहेत. ते रिटर्न भरल्यावर परतावा म्हणून परत मिळतात."),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "आणखी TDS नाही: तुम्ही <em>$1</em> जास्त भरले आहेत"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "आतापर्यंतचा TDS वर्षाच्या करापेक्षा जास्त आहे, म्हणून पेरोल सहसा $1 पर्यंत आणखी काही कापत नाही. जास्त कापलेले $2 रिटर्न भरल्यावर परतावा म्हणून परत मिळतात. " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "आतापर्यंतचा TDS वर्षाचा कर आधीच पूर्ण करतो, म्हणून पेरोल सहसा $1 पर्यंत काहीही कापत नाही. " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "वर्षाचा कोणताही कर नाही, म्हणून $1 पर्यंत कापण्यासारखा कोणताही TDS नाही."),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 पर्यंत दरमहा सुमारे <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "मार्चमध्ये सुमारे <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "उरलेला कर $1, $2 मध्ये समान वाटलेला, मार्चमध्ये $3. " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "उरलेला कर $1, $2 मध्ये समान वाटलेला. " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>आधीपेक्षा जास्त:</b> आतापर्यंतच्या तुमच्या मासिक सरासरी $2 पेक्षा दरमहा $1 जास्त ($4 मध्ये $3)."),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>आधीपेक्षा कमी:</b> आतापर्यंतच्या तुमच्या मासिक सरासरी $2 पेक्षा दरमहा $1 कमी ($4 मध्ये $3)."),
    (r"^The same as your average so far of " + A + r" a month\.$", "आतापर्यंतच्या तुमच्या मासिक सरासरी $1 इतकेच."),
    (r"^" + _N + r" as you entered$", "$1, तुम्ही भरल्याप्रमाणे"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "भारताच्या आजच्या तारखेवरून ($2) $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, जवळच्या रुपयापर्यंत पूर्णांकित"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 पर्यंत माझा TDS: दरमहा सुमारे $2."),
]
