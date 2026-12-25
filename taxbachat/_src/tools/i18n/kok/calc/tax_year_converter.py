"""Konkani page kok/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.kok.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="खंयचें वर्स? कर वर्स आनी मूल्यांकन वर्स",
    title=f"खंयचें वर्स? कर वर्स, आर्थीक वर्स आनी मूल्यांकन वर्स (AY), कोंकणींत | {C.SITE_NAME}",
    desc="एखादी तारीक वा आर्थीक वर्स घालात: तें उत्पन्न खंयच्या वर्साचें, ताचें पोरनें मूल्यांकन वर्स (AY) खंयचें, आनी खंयचो आयकर कायदो लागू जाता.",
    blurb="तारखे वयल्यान आर्थीक वर्स, पोरनें मूल्यांकन वर्स (AY) आनी लागू जावपी कायदो.",
    h1="खंयचें वर्स? कर वर्स आनी मूल्यांकन वर्स",
    lede="उत्पन्न जाल्ली तारीक घालात, वा एखादें आर्थीक वर्स. उत्पन्न खंयच्या वर्साचें, ताचें पोरनें मूल्यांकन वर्स (assessment year) आसल्यार खंयचें, आनी खंयचो कायदो लागू जाता तें तुमकां दिसतलें. 1 एप्रील 2026 सावन आयकर कायदो, 2025 फकत कर वर्साची (tax year) उलोवप करता: तातूंत मूल्यांकन वर्स ना.",
    small=f"आर्थीक वर्स 1 एप्रील सावन 31 मार्च मेरेन चलता. हें पान 2000-01 सावन {Y} मेरेनचीं वर्सां सांगता. वर्साच्या मदीं सुरू जाल्ल्या धंद्याचें पयलें "
          "कर वर्स ल्हान आसता, पूण नांव तेंच उरता. " + SHORT,
    secs=[("नेम", [
        "1 एप्रील 2025 ते 31 मार्च 2026 मेरेनचें उत्पन्न: आर्थीक वर्स 2025-26 (फाटलें वर्स, previous year), मूल्यांकन वर्स 2026-27, आयकर कायदो, 1961.",
        "1 एप्रील 2026 ते 31 मार्च 2027 मेरेनचें उत्पन्न: कर वर्स 2026-27, मूल्यांकन वर्स ना, आयकर कायदो, 2025.",
        "1961 च्या कायद्यांत एका आर्थीक वर्साच्या (फाटल्या वर्साच्या) उत्पन्नाचेर फुडल्या वर्सा, म्हळ्यार मूल्यांकन वर्सा, कर लागतालो: 2025-26 च्या उत्पन्नाचें मूल्यांकन वर्स 2026-27.",
        "2025 चो कायदो ह्या दोनूय उतरांच्या सुवातेर कर वर्स दवरता: उत्पन्न जाल्लें तेंच आर्थीक वर्स. आयकर खात्याच्या FAQ प्रमाण 1 एप्रील 2026 आदीं सुरू जाल्ल्या सगळ्या कर वर्सांक 1961 च्या कायद्याच्यो तरतुदी लागू उरतल्यो."]),
          ("लक्षांत दवरात", [
        "2026 त 2025-26 च्या उत्पन्नाचो रिटर्न भरतात जाल्यार 1961 चो कायदो लागू: आर्थीक वर्स 2025-26, मूल्यांकन वर्स 2026-27.",
        "“कर वर्स 2026-27” आनी “AY 2026-27” एक न्हय. AY 2026-27 म्हळ्यार आर्थीक वर्स 2025-26 च्या उत्पन्नाचें पोरनें नांव; कर वर्स 2026-27 म्हळ्यार 1 एप्रील 2026 ते 31 मार्च 2027 मेरेनचें उत्पन्न.",
        "दर वर्साच्या रिटर्नाक तेंपाची मर्यादा आसता: पयलीं उशिराचो (belated) आनी सुदारिल्लो (revised) रिटर्न, मागीर अद्ययावत रिटर्न (ITR-U). हे सोंपल्यार तें वर्स फकत नोटीस वा उशीर माफी (condonation) वरवींच उगडटा."])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "उत्पन्न केन्ना जालें?",
    "Look up by": "कशें सोदचें", "A date": "एक तारीक", "A financial year": "एक आर्थीक वर्स",
    "Date the income was earned": "उत्पन्न जाल्ली तारीक",
    "A salary month, a sale date, the day interest was credited": "पगाराचो म्हयनो, विक्रीची तारीक, वा व्याज खात्यांत आयलो तो दीस",
    "Or a financial year": "वा एखादें आर्थीक वर्स",
    "Like 2021-22; used when you pick “A financial year”": "जशें 2021-22; तुमी “एक आर्थीक वर्स” वेंचल्यार उपयोगाक पडटा",
    "Your year": "तुमचें वर्स",
    "Enter a date or a financial year.": "एखादी तारीक वा आर्थीक वर्स घालात.",
    "Enter a financial year, like 2021-22.": "एखादें आर्थीक वर्स घालात, जशें 2021-22.",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "हें आर्थीक वर्स न्हय. तें 2021-22 भशेन बरयात: सलग दोन वर्सां.",
    "Enter the date the income was earned.": "उत्पन्न जाल्ली तारीक घालात.",
    "That isn’t a real date. Pick it from the calendar.": "ही खरी तारीक न्हय. कॅलेंडरांतल्यान वेंचात.",
    "Date or year": "तारीक वा वर्स", "Year": "वर्स", "Law": "कायदो", "Assessment year": "मूल्यांकन वर्स (assessment year)",
    "Financial year (previous year)": "आर्थीक वर्स (फाटलें वर्स, previous year)",
    "Income-tax Act, 2025": "आयकर कायदो, 2025", "Income-tax Act, 1961": "आयकर कायदो, 1961",
    "None: the 2025 Act dropped the term": "ना: 2025 च्या कायद्यान हें उतर काडून उडयलें",
    "The belated and revised windows have closed; an updated return may still be open.":
        "उशिराच्या (belated) आनी सुदारिल्ल्या (revised) रिटर्नाचो तेंप सोंपला; अद्ययावत रिटर्न (updated return) अजून उगडो आसूं येता.",
}

P = [
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "आर्थीक वर्स $1"),
    (r"^Earned on " + D + r"$", "उत्पन्नाची तारीक: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "कर वर्स $1: <em>अजून जोडूंक ना</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "ही साइट कर वर्स $1 ($2 मेरेन) मेरेनचें उत्पन्न सांगता. $3 चे दर आनी तारखो जाहीर जातकच जोडटले."),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "आर्थीक वर्स $1: <em>ह्या पानाच्या मर्यादे परस पोरनें</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "हें पान $1 मेरेन फाटीं वता. 1961 च्या कायद्यांत मूल्यांकन वर्स म्हळ्यार फुडलें वर्स: $2."),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "कर वर्स <em>$1</em>, आयकर कायदो, 2025 खाला"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 च्या कायद्यांत मूल्यांकन वर्स ना: $1 सावन $2 मेरेनचें उत्पन्न कर वर्स $3 चें, आनी ताच्या रिटर्नार हेंच नांव आसता."),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "कर वर्स $1 ($2 ते $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 ते $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "चडशा लोकां खातीर $1 चो रिटर्न $2 मेरेन भरपाचो."),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "कर काडात: $1आयकर कॅल्क्युलेटर$2, $3पोरणी वा नवी पद्दत$4 आनी $5आगाव कर कॅल्क्युलेटर$6."),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "आर्थीक वर्स $1: <em>मूल्यांकन वर्स $2</em>, आयकर कायदो, 1961 खाला"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 आदल्या आर्थीक वर्साच्या उत्पन्नाचेर 1961 च्या कायद्या खाला फुडल्या वर्सा, म्हळ्यार मूल्यांकन वर्सा, कर लागता. ताच्या रिटर्नार आनी नोटिसीर AY $1 बरयल्लें आसता, ते 1 एप्रील 2026 उपरांत भरले वा धाडले जाल्यार लेगीत."),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 चो उशिराचो (belated) रिटर्न $1 मेरेन भरूं येता; भरिल्लो रिटर्न $2 मेरेन सुदारूं (revise) येता."),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "उशिराच्या (belated) रिटर्नाचो तेंप $1 दिसा सोंपलो; भरिल्लो रिटर्न $2 मेरेन सुदारूं (revise) येता."),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "पळयात: $1आयज 2025-26 खातीर तुमचे पर्याय$2."),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 च्या उशिराच्या (belated) आनी सुदारिल्ल्या (revised) रिटर्नाचो तेंप सोंपला. अद्ययावत रिटर्न (ITR-U) $2 मेरेन उगडो आसा, चड करा सयत."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 चो रिटर्न भरपाचो वा बदलपाचो सगळो तेंप सोंपला: उशिराचो, सुदारिल्लो आनी अद्ययावत (ITR-U, जो $2 मेरेन उगडो आशिल्लो)."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 चो रिटर्न भरपाचो वा बदलपाचो सगळो तेंप सोंपला: उशिराचो, सुदारिल्लो आनी अद्ययावत रिटर्न."),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "पळयात: $1सुदारिल्लो रिटर्न तपासणी$2 आनी $3अद्ययावत रिटर्न कॅल्क्युलेटर$4."),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "ह्या वर्साच्या खंयच्याय नोटिसी खातीर $1नोटिसीचें स्पश्टीकरण$2 पळयात."),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 च्या स्थिती प्रमाण. ही म्हायती, सल्लो न्हय."),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "आर्थीक वर्स $1 चें मूल्यांकन वर्स $2 (आयकर कायदो, 1961)."),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 सावनचें उत्पन्न कर वर्स $2 चें (आयकर कायदो, 2025, मूल्यांकन वर्स ना)."),
]
