"""Maithili page mai/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.mai.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="कोन साल? कर वर्ष आ निर्धारण वर्ष",
    title=f"कोन साल? कर वर्ष, वित्त वर्ष आ निर्धारण वर्ष (AY), मैथिलीमे | {C.SITE_NAME}",
    desc="कोनो तारीख वा वित्त वर्ष भरू: ओ आय कोन सालक अछि, ओकर पुरान निर्धारण वर्ष (AY) की अछि, आ कोन आयकर अधिनियम लागू होइत अछि।",
    blurb="तारीखसँ वित्त वर्ष, पुरान निर्धारण वर्ष (AY) आ लागू होबय बला अधिनियम।",
    h1="कोन साल? कर वर्ष आ निर्धारण वर्ष",
    lede="जाहि तारीख केँ आय भेल से भरू, वा कोनो वित्त वर्ष। अहाँकेँ देखाइत जे आय कोन सालक अछि, ओकर पुरान निर्धारण वर्ष (assessment year) की अछि जँ हो, आ कोन अधिनियम लागू होइत अछि। 1 अप्रैल 2026 सँ आयकर अधिनियम, 2025 मात्र कर वर्ष (tax year) क बात करैत अछि: ओहिमे निर्धारण वर्ष नहि अछि।",
    small=f"वित्त वर्ष 1 अप्रैलसँ 31 मार्च धरि चलैत अछि। ई पन्ना 2000-01 सँ {Y} धरिक साल बतबैत अछि। सालक बीचमे शुरू भेल कारोबारक पहिल कर वर्ष छोट होइत अछि, मुदा नाम वैह रहैत अछि। " + SHORT,
    secs=[("नियम", [
        "1 अप्रैल 2025 सँ 31 मार्च 2026 धरिक आय: वित्त वर्ष 2025-26 (पछिला वर्ष, previous year), निर्धारण वर्ष 2026-27, आयकर अधिनियम, 1961।",
        "1 अप्रैल 2026 सँ 31 मार्च 2027 धरिक आय: कर वर्ष 2026-27, कोनो निर्धारण वर्ष नहि, आयकर अधिनियम, 2025।",
        "1961 क अधिनियममे एक वित्त वर्ष (पछिला वर्ष) क आय पर अगिला साल, माने निर्धारण वर्षमे कर लगैत छल: 2025-26 क आयक निर्धारण वर्ष 2026-27 अछि।",
        "2025 क अधिनियम एहि दुनू शब्दक जगह कर वर्ष राखैत अछि: वैह वित्त वर्ष जाहिमे आय भेल। आयकर विभागक FAQ क अनुसार 1 अप्रैल 2026 सँ पहिने शुरू भेल सभ कर वर्ष पर 1961 क अधिनियमक प्रावधान लागू रहत।"]),
          ("ध्यान राखू", [
        "2026 मे 2025-26 क आयक रिटर्न भरि रहल छी तँ 1961 क अधिनियम लागू अछि: वित्त वर्ष 2025-26, निर्धारण वर्ष 2026-27।",
        "“कर वर्ष 2026-27” आ “AY 2026-27” एक नहि अछि। AY 2026-27 वित्त वर्ष 2025-26 क आयक पुरान नाम अछि; कर वर्ष 2026-27 1 अप्रैल 2026 सँ 31 मार्च 2027 धरिक आय अछि।",
        "प्रत्येक सालक रिटर्नक समय-सीमा होइत अछि: पहिने विलंबित (belated) आ संशोधित (revised) रिटर्न, फेर अद्यतन रिटर्न (ITR-U)। ई बीति जाय तँ ओ साल मात्र नोटिस वा देरी माफी (condonation) सँ खुजैत अछि।"])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "आय कहिया भेल?",
    "Look up by": "कथीसँ खोजू", "A date": "एक तारीख", "A financial year": "एक वित्त वर्ष",
    "Date the income was earned": "जाहि तारीख केँ आय भेल",
    "A salary month, a sale date, the day interest was credited": "दरमाहाक मास, बिक्रीक तारीख, वा जाहि दिन सूद खातामे आयल",
    "Or a financial year": "वा कोनो वित्त वर्ष",
    "Like 2021-22; used when you pick “A financial year”": "जेना 2021-22; तखन काज अबैत अछि जखन अहाँ “एक वित्त वर्ष” चुनी",
    "Your year": "अहाँक साल",
    "Enter a date or a financial year.": "कोनो तारीख वा वित्त वर्ष भरू।",
    "Enter a financial year, like 2021-22.": "कोनो वित्त वर्ष भरू, जेना 2021-22।",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "ई वित्त वर्ष नहि अछि। एकरा 2021-22 जकाँ लिखू: लगातार दू साल।",
    "Enter the date the income was earned.": "जाहि तारीख केँ आय भेल से भरू।",
    "That isn’t a real date. Pick it from the calendar.": "ई असल तारीख नहि अछि। कैलेंडरसँ चुनू।",
    "Date or year": "तारीख वा साल", "Year": "साल", "Law": "कानून", "Assessment year": "निर्धारण वर्ष (assessment year)",
    "Financial year (previous year)": "वित्त वर्ष (पछिला वर्ष, previous year)",
    "Income-tax Act, 2025": "आयकर अधिनियम, 2025", "Income-tax Act, 1961": "आयकर अधिनियम, 1961",
    "None: the 2025 Act dropped the term": "कोनो नहि: 2025 क अधिनियम ई शब्द हटा देलक",
    "The belated and revised windows have closed; an updated return may still be open.":
        "विलंबित (belated) आ संशोधित (revised) रिटर्नक समय-सीमा बीति गेल अछि; अद्यतन रिटर्न (updated return) एखनो खुजल भ' सकैत अछि।",
}

P = [
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "वित्त वर्ष $1"),
    (r"^Earned on " + D + r"$", "आयक तारीख: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "कर वर्ष $1: <em>एखन जोड़ल नहि गेल</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "ई साइट कर वर्ष $1 ($2 धरि) धरिक आय बतबैत अछि। $3 क दर आ तारीख घोषणा भेला पर जोड़ल जायत।"),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "वित्त वर्ष $1: <em>एहि पन्नाक सीमासँ पुरान</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "ई पन्ना $1 धरि पाछाँ जाइत अछि। 1961 क अधिनियममे निर्धारण वर्ष अगिला साल होइत अछि: $2।"),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "कर वर्ष <em>$1</em>, आयकर अधिनियम, 2025 क अंतर्गत"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 क अधिनियममे निर्धारण वर्ष नहि अछि: $1 सँ $2 धरिक आय कर वर्ष $3 क अछि, आ ओकर रिटर्न पर यैह नाम होइत अछि।"),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "कर वर्ष $1 ($2 सँ $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 सँ $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "बेसीतर लोकक लेल $1 क रिटर्न $2 धरि भरबाक अछि।"),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "कर निकालू: $1आयकर कैलकुलेटर$2, $3पुरान वा नव व्यवस्था$4 आ $5अग्रिम कर कैलकुलेटर$6।"),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "वित्त वर्ष $1: <em>निर्धारण वर्ष $2</em>, आयकर अधिनियम, 1961 क अंतर्गत"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 सँ पहिनेक वित्त वर्षक आय पर 1961 क अधिनियमक अंतर्गत अगिला साल, माने निर्धारण वर्षमे कर लगैत अछि। ओकर रिटर्न आ नोटिसमे AY $1 लिखल होइत अछि, चाहे ओ 1 अप्रैल 2026 क बाद भरल वा पठाओल जाय।"),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 क विलंबित (belated) रिटर्न $1 धरि भरल जा सकैत अछि; भरल रिटर्न केँ $2 धरि संशोधित (revise) कयल जा सकैत अछि।"),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "विलंबित (belated) रिटर्नक समय-सीमा $1 केँ बीति गेल; भरल रिटर्न केँ $2 धरि संशोधित (revise) कयल जा सकैत अछि।"),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "देखू: $1आइ 2025-26 क अहाँक विकल्प$2।"),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 क विलंबित (belated) आ संशोधित (revised) रिटर्नक समय-सीमा बीति गेल अछि। अद्यतन रिटर्न (ITR-U) $2 धरि खुजल अछि, अतिरिक्त करक संग।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 क रिटर्न भरबा वा बदलबाक सभटा समय-सीमा बीति गेल अछि: विलंबित, संशोधित आ अद्यतन (ITR-U, जे $2 धरि खुजल छल)।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 क रिटर्न भरबा वा बदलबाक सभटा समय-सीमा बीति गेल अछि: विलंबित, संशोधित आ अद्यतन रिटर्न।"),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "देखू: $1संशोधित रिटर्न जाँच$2 आ $3अद्यतन रिटर्न कैलकुलेटर$4।"),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "एहि सालक कोनो नोटिस लेल $1नोटिसक व्याख्या$2 देखू।"),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 क स्थितिक अनुसार। ई जानकारी अछि, सलाह नहि।"),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "वित्त वर्ष $1 क निर्धारण वर्ष $2 अछि (आयकर अधिनियम, 1961)।"),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 सँ भेल आय कर वर्ष $2 क अछि (आयकर अधिनियम, 2025, कोनो निर्धारण वर्ष नहि)।"),
]
