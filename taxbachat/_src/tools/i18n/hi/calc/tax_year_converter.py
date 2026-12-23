"""Hindi page hi/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="कौन सा साल? कर वर्ष और निर्धारण वर्ष",
    title=f"कौन सा साल? कर वर्ष, वित्त वर्ष और निर्धारण वर्ष (AY), हिन्दी में | {C.SITE_NAME}",
    desc="कोई तारीख़ या वित्त वर्ष डालें: वह आय किस साल की है, उसका पुराना निर्धारण वर्ष (AY) क्या है, और कौन सा आयकर अधिनियम लागू होता है।",
    blurb="तारीख़ से वित्त वर्ष, पुराना निर्धारण वर्ष (AY) और लागू होने वाला अधिनियम।",
    h1="कौन सा साल? कर वर्ष और निर्धारण वर्ष",
    lede="जिस तारीख़ को आय हुई वह डालें, या कोई वित्त वर्ष। आपको दिखेगा कि आय किस साल की है, उसका पुराना निर्धारण वर्ष (assessment year) "
         "क्या है अगर हो, और कौन सा अधिनियम लागू होता है। 1 अप्रैल 2026 से आयकर अधिनियम, 2025 सिर्फ़ कर वर्ष (tax year) की बात करता है: "
         "उसमें निर्धारण वर्ष नहीं है।",
    small=f"वित्त वर्ष 1 अप्रैल से 31 मार्च तक चलता है। यह पन्ना 2000-01 से {Y} तक के साल बताता है। साल के बीच शुरू हुए कारोबार का पहला "
          "कर वर्ष छोटा होता है, पर नाम वही रहता है। " + SHORT,
    secs=[("नियम", [
        "1 अप्रैल 2025 से 31 मार्च 2026 तक की आय: वित्त वर्ष 2025-26 (पिछला वर्ष, previous year), निर्धारण वर्ष 2026-27, आयकर अधिनियम, 1961।",
        "1 अप्रैल 2026 से 31 मार्च 2027 तक की आय: कर वर्ष 2026-27, कोई निर्धारण वर्ष नहीं, आयकर अधिनियम, 2025।",
        "1961 के अधिनियम में एक वित्त वर्ष (पिछला वर्ष) की आय पर अगले साल, यानी निर्धारण वर्ष में कर लगता था: 2025-26 की आय का निर्धारण वर्ष 2026-27 है।",
        "2025 का अधिनियम इन दोनों शब्दों की जगह कर वर्ष रखता है: वही वित्त वर्ष जिसमें आय हुई। आयकर विभाग के FAQ के अनुसार "
        "1 अप्रैल 2026 से पहले शुरू हुए सभी कर वर्षों पर 1961 के अधिनियम के प्रावधान लागू रहेंगे।"]),
          ("ध्यान रखें", [
        "2026 में 2025-26 की आय का रिटर्न भर रहे हैं तो 1961 का अधिनियम लागू है: वित्त वर्ष 2025-26, निर्धारण वर्ष 2026-27।",
        "“कर वर्ष 2026-27” और “AY 2026-27” एक नहीं हैं। AY 2026-27 वित्त वर्ष 2025-26 की आय का पुराना नाम है; कर वर्ष 2026-27 "
        "1 अप्रैल 2026 से 31 मार्च 2027 तक की आय है।",
        "हर साल के रिटर्न की समय-सीमा होती है: पहले विलंबित (belated) और संशोधित (revised) रिटर्न, फिर अद्यतन रिटर्न (ITR-U)। "
        "ये बीत जाएँ तो वह साल सिर्फ़ नोटिस या देरी माफ़ी (condonation) से खुलता है।"])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "आय कब हुई?",
    "Look up by": "किससे खोजें", "A date": "एक तारीख़", "A financial year": "एक वित्त वर्ष",
    "Date the income was earned": "जिस तारीख़ को आय हुई",
    "A salary month, a sale date, the day interest was credited": "वेतन का महीना, बिक्री की तारीख़, या जिस दिन ब्याज खाते में आया",
    "Or a financial year": "या कोई वित्त वर्ष",
    "Like 2021-22; used when you pick “A financial year”": "जैसे 2021-22; तब काम आता है जब आप “एक वित्त वर्ष” चुनें",
    "Your year": "आपका साल",
    "Enter a date or a financial year.": "कोई तारीख़ या वित्त वर्ष डालें।",
    "Enter a financial year, like 2021-22.": "कोई वित्त वर्ष डालें, जैसे 2021-22।",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "यह वित्त वर्ष नहीं है। इसे 2021-22 की तरह लिखें: लगातार दो साल।",
    "Enter the date the income was earned.": "जिस तारीख़ को आय हुई वह डालें।",
    "That isn’t a real date. Pick it from the calendar.": "यह असली तारीख़ नहीं है। कैलेंडर से चुनें।",
    "Date or year": "तारीख़ या साल", "Year": "साल", "Law": "क़ानून", "Assessment year": "निर्धारण वर्ष (assessment year)",
    "Financial year (previous year)": "वित्त वर्ष (पिछला वर्ष, previous year)",
    "Income-tax Act, 2025": "आयकर अधिनियम, 2025", "Income-tax Act, 1961": "आयकर अधिनियम, 1961",
    "None: the 2025 Act dropped the term": "कोई नहीं: 2025 के अधिनियम ने यह शब्द हटा दिया",
    "The belated and revised windows have closed; an updated return may still be open.":
        "विलंबित (belated) और संशोधित (revised) रिटर्न की समय-सीमा बीत चुकी है; अद्यतन रिटर्न (updated return) अभी खुला हो सकता है।",
}

P = [
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "वित्त वर्ष $1"),
    (r"^Earned on " + D + r"$", "आय की तारीख़: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "कर वर्ष $1: <em>अभी जोड़ा नहीं गया</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "यह साइट कर वर्ष $1 ($2 तक) तक की आय बताती है। $3 की दरें और तारीख़ें घोषणा होने पर जोड़ी जाएँगी।"),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "वित्त वर्ष $1: <em>इस पन्ने की सीमा से पुराना</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "यह पन्ना $1 तक पीछे जाता है। 1961 के अधिनियम में निर्धारण वर्ष अगला साल होता है: $2।"),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "कर वर्ष <em>$1</em>, आयकर अधिनियम, 2025 के तहत"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 के अधिनियम में निर्धारण वर्ष नहीं है: $1 से $2 तक की आय कर वर्ष $3 की है, और उसके रिटर्न पर यही नाम होता है।"),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "कर वर्ष $1 ($2 से $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 से $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "ज़्यादातर लोगों के लिए $1 का रिटर्न $2 तक भरना है।"),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "कर निकालें: $1आयकर कैलकुलेटर$2, $3पुरानी या नई व्यवस्था$4 और $5अग्रिम कर कैलकुलेटर$6।"),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "वित्त वर्ष $1: <em>निर्धारण वर्ष $2</em>, आयकर अधिनियम, 1961 के तहत"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 से पहले के वित्त वर्ष की आय पर 1961 के अधिनियम के तहत अगले साल, यानी निर्धारण वर्ष में कर लगता है। उसके रिटर्न और नोटिस में AY $1 लिखा होता है, चाहे वे 1 अप्रैल 2026 के बाद भरे या भेजे जाएँ।"),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 का विलंबित (belated) रिटर्न $1 तक भरा जा सकता है; भरे हुए रिटर्न को $2 तक संशोधित (revise) किया जा सकता है।"),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "विलंबित (belated) रिटर्न की समय-सीमा $1 को बीत गई; भरे हुए रिटर्न को $2 तक संशोधित (revise) किया जा सकता है।"),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "देखें: $1आज 2025-26 के आपके विकल्प$2।"),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 के विलंबित (belated) और संशोधित (revised) रिटर्न की समय-सीमा बीत चुकी है। अद्यतन रिटर्न (ITR-U) $2 तक खुला है, अतिरिक्त कर के साथ।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 का रिटर्न भरने या बदलने की सारी समय-सीमाएँ बीत चुकी हैं: विलंबित, संशोधित और अद्यतन (ITR-U, जो $2 तक खुला था)।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 का रिटर्न भरने या बदलने की सारी समय-सीमाएँ बीत चुकी हैं: विलंबित, संशोधित और अद्यतन रिटर्न।"),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "देखें: $1संशोधित रिटर्न जाँच$2 और $3अद्यतन रिटर्न कैलकुलेटर$4।"),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "इस साल के किसी नोटिस के लिए $1नोटिस की व्याख्या$2 देखें।"),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 की स्थिति के अनुसार। यह जानकारी है, सलाह नहीं।"),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "वित्त वर्ष $1 का निर्धारण वर्ष $2 है (आयकर अधिनियम, 1961)।"),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 से की आय कर वर्ष $2 की है (आयकर अधिनियम, 2025, कोई निर्धारण वर्ष नहीं)।"),
]
