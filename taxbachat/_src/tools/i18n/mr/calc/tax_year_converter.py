"""Marathi page mr/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.mr.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="कोणते वर्ष? कर वर्ष आणि निर्धारण वर्ष",
    title=f"कोणते वर्ष? कर वर्ष, आर्थिक वर्ष आणि निर्धारण वर्ष (AY), मराठीत | {C.SITE_NAME}",
    desc="एखादी तारीख किंवा आर्थिक वर्ष भरा: ते उत्पन्न कोणत्या वर्षाचे आहे, त्याचे जुने निर्धारण वर्ष (AY) कोणते आहे, आणि कोणता आयकर कायदा लागू होतो.",
    blurb="तारखेवरून आर्थिक वर्ष, जुने निर्धारण वर्ष (AY) आणि लागू होणारा कायदा.",
    h1="कोणते वर्ष? कर वर्ष आणि निर्धारण वर्ष",
    lede="ज्या तारखेला उत्पन्न झाले ती भरा, किंवा एखादे आर्थिक वर्ष. तुम्हाला दिसेल की उत्पन्न कोणत्या वर्षाचे आहे, त्याचे जुने निर्धारण वर्ष (assessment year) "
         "असल्यास कोणते, आणि कोणता कायदा लागू होतो. 1 एप्रिल 2026 पासून आयकर कायदा, 2025 फक्त कर वर्षाबद्दल (tax year) बोलतो: "
         "त्यात निर्धारण वर्ष नाही.",
    small=f"आर्थिक वर्ष 1 एप्रिल ते 31 मार्च असते. हे पान 2000-01 पासून {Y} पर्यंतची वर्षे सांगते. वर्षाच्या मध्यात सुरू झालेल्या व्यवसायाचे पहिले "
          "कर वर्ष लहान असते, पण नाव तेच राहते. " + SHORT,
    secs=[("नियम", [
        "1 एप्रिल 2025 ते 31 मार्च 2026 पर्यंतचे उत्पन्न: आर्थिक वर्ष 2025-26 (मागील वर्ष, previous year), निर्धारण वर्ष 2026-27, आयकर कायदा, 1961.",
        "1 एप्रिल 2026 ते 31 मार्च 2027 पर्यंतचे उत्पन्न: कर वर्ष 2026-27, निर्धारण वर्ष नाही, आयकर कायदा, 2025.",
        "1961 च्या कायद्यात एका आर्थिक वर्षाच्या (मागील वर्ष) उत्पन्नावर पुढच्या वर्षी, म्हणजे निर्धारण वर्षात कर लागत असे: 2025-26 च्या उत्पन्नाचे निर्धारण वर्ष 2026-27 आहे.",
        "2025 चा कायदा या दोन्ही शब्दांऐवजी कर वर्ष वापरतो: तेच आर्थिक वर्ष ज्यात उत्पन्न झाले. आयकर विभागाच्या FAQ नुसार "
        "1 एप्रिल 2026 पूर्वी सुरू झालेल्या सर्व कर वर्षांना 1961 च्या कायद्याच्या तरतुदी लागू राहतील."]),
          ("लक्षात ठेवा", [
        "2026 मध्ये 2025-26 च्या उत्पन्नाचे रिटर्न भरत असाल तर 1961 चा कायदा लागू आहे: आर्थिक वर्ष 2025-26, निर्धारण वर्ष 2026-27.",
        "“कर वर्ष 2026-27” आणि “AY 2026-27” एक नाहीत. AY 2026-27 हे आर्थिक वर्ष 2025-26 च्या उत्पन्नाचे जुने नाव आहे; कर वर्ष 2026-27 म्हणजे "
        "1 एप्रिल 2026 ते 31 मार्च 2027 पर्यंतचे उत्पन्न.",
        "प्रत्येक वर्षाच्या रिटर्नची मुदत असते: आधी विलंबित (belated) आणि सुधारित (revised) रिटर्न, मग अद्ययावत रिटर्न (ITR-U). "
        "त्या उलटून गेल्या तर ते वर्ष फक्त नोटीस किंवा विलंब माफीने (condonation) उघडते."])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "उत्पन्न केव्हा झाले?",
    "Look up by": "कशावरून शोधायचे", "A date": "एक तारीख", "A financial year": "एक आर्थिक वर्ष",
    "Date the income was earned": "ज्या तारखेला उत्पन्न झाले",
    "A salary month, a sale date, the day interest was credited": "पगाराचा महिना, विक्रीची तारीख, किंवा ज्या दिवशी व्याज खात्यात जमा झाले",
    "Or a financial year": "किंवा एखादे आर्थिक वर्ष",
    "Like 2021-22; used when you pick “A financial year”": "उदा. 2021-22; तुम्ही “एक आर्थिक वर्ष” निवडल्यावर उपयोगी",
    "Your year": "तुमचे वर्ष",
    "Enter a date or a financial year.": "एखादी तारीख किंवा आर्थिक वर्ष भरा.",
    "Enter a financial year, like 2021-22.": "एखादे आर्थिक वर्ष भरा, उदा. 2021-22.",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "हे आर्थिक वर्ष नाही. ते 2021-22 सारखे लिहा: सलग दोन वर्षे.",
    "Enter the date the income was earned.": "ज्या तारखेला उत्पन्न झाले ती भरा.",
    "That isn’t a real date. Pick it from the calendar.": "ही खरी तारीख नाही. कॅलेंडरमधून निवडा.",
    "Date or year": "तारीख किंवा वर्ष", "Year": "वर्ष", "Law": "कायदा", "Assessment year": "निर्धारण वर्ष (assessment year)",
    "Financial year (previous year)": "आर्थिक वर्ष (मागील वर्ष, previous year)",
    "Income-tax Act, 2025": "आयकर कायदा, 2025", "Income-tax Act, 1961": "आयकर कायदा, 1961",
    "None: the 2025 Act dropped the term": "काहीही नाही: 2025 च्या कायद्याने हा शब्द काढून टाकला",
    "The belated and revised windows have closed; an updated return may still be open.":
        "विलंबित (belated) आणि सुधारित (revised) रिटर्नची मुदत संपली आहे; अद्ययावत रिटर्न (updated return) अजून खुले असू शकते.",
}

P = [
    # "Copy result": a row as "label: value", where the value is a year span or a note (TB.msg would translate the label only)
    (r"^(Date or year|Year|Financial year \(previous year\)|Assessment year|Law): (.+)$", "$1: $2"),
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "आर्थिक वर्ष $1"),
    (r"^Earned on " + D + r"$", "उत्पन्नाची तारीख: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "कर वर्ष $1: <em>अजून जोडलेले नाही</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "ही साइट कर वर्ष $1 ($2 पर्यंत) पर्यंतचे उत्पन्न सांगते. $3 चे दर आणि तारखा जाहीर झाल्यावर जोडल्या जातील."),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "आर्थिक वर्ष $1: <em>या पानाच्या मर्यादेपेक्षा जुने</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "हे पान $1 पर्यंत मागे जाते. 1961 च्या कायद्यात निर्धारण वर्ष पुढचे वर्ष असते: $2."),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "कर वर्ष <em>$1</em>, आयकर कायदा, 2025 अंतर्गत"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 च्या कायद्यात निर्धारण वर्ष नाही: $1 ते $2 पर्यंतचे उत्पन्न कर वर्ष $3 चे आहे, आणि त्याच्या रिटर्नवर हेच नाव असते."),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "कर वर्ष $1 ($2 ते $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 ते $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "बहुतेक लोकांसाठी $1 चे रिटर्न $2 पर्यंत भरायचे आहे."),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "कर काढा: $1आयकर कॅल्क्युलेटर$2, $3जुनी की नवीन करप्रणाली$4 आणि $5आगाऊ कर कॅल्क्युलेटर$6."),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "आर्थिक वर्ष $1: <em>निर्धारण वर्ष $2</em>, आयकर कायदा, 1961 अंतर्गत"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 पूर्वीच्या आर्थिक वर्षाच्या उत्पन्नावर 1961 च्या कायद्यानुसार पुढच्या वर्षी, म्हणजे निर्धारण वर्षात कर लागतो. त्याच्या रिटर्न आणि नोटिशीत AY $1 लिहिलेले असते, ती 1 एप्रिल 2026 नंतर भरली किंवा पाठवली असली तरी."),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 चे विलंबित (belated) रिटर्न $1 पर्यंत भरता येते; भरलेले रिटर्न $2 पर्यंत सुधारता (revise) येते."),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "विलंबित (belated) रिटर्नची मुदत $1 रोजी संपली; भरलेले रिटर्न $2 पर्यंत सुधारता (revise) येते."),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "पाहा: $1आज 2025-26 साठी तुमचे पर्याय$2."),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 च्या विलंबित (belated) आणि सुधारित (revised) रिटर्नची मुदत संपली आहे. अद्ययावत रिटर्न (ITR-U) $2 पर्यंत खुले आहे, जादा करासह."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 चे रिटर्न भरण्याच्या किंवा बदलण्याच्या सर्व मुदती संपल्या आहेत: विलंबित, सुधारित आणि अद्ययावत (ITR-U, जे $2 पर्यंत खुले होते)."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 चे रिटर्न भरण्याच्या किंवा बदलण्याच्या सर्व मुदती संपल्या आहेत: विलंबित, सुधारित आणि अद्ययावत रिटर्न."),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "पाहा: $1सुधारित रिटर्न तपासणी$2 आणि $3अद्ययावत रिटर्न कॅल्क्युलेटर$4."),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "या वर्षाच्या कोणत्याही नोटिशीसाठी $1नोटिशीचे स्पष्टीकरण$2 पाहा."),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 च्या स्थितीनुसार. ही माहिती आहे, सल्ला नाही."),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "आर्थिक वर्ष $1 चे निर्धारण वर्ष $2 आहे (आयकर कायदा, 1961)."),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 रोजीचे उत्पन्न कर वर्ष $2 चे आहे (आयकर कायदा, 2025, निर्धारण वर्ष नाही)."),
]
