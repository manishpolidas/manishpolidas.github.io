"""Nepali page hi/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.ne.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="कुन वर्ष? कर वर्ष र निर्धारण वर्ष",
    title=f"कुन वर्ष? कर वर्ष, आर्थिक वर्ष र निर्धारण वर्ष (AY), नेपालीमा | {C.SITE_NAME}",
    desc="कुनै मिति वा आर्थिक वर्ष हाल्नुहोस्: त्यो आय कुन वर्षको हो, त्यसको पुरानो निर्धारण वर्ष (AY) के हो, र कुन आयकर ऐन लागू हुन्छ।",
    blurb="मितिबाट आर्थिक वर्ष, पुरानो निर्धारण वर्ष (AY) र लागू हुने ऐन।",
    h1="कुन वर्ष? कर वर्ष र निर्धारण वर्ष",
    lede="आय भएको मिति हाल्नुहोस्, वा कुनै आर्थिक वर्ष। तपाईंले देख्नुहुनेछ कि आय कुन वर्षको हो, त्यसको पुरानो निर्धारण वर्ष (assessment year) "
         "के हो (छ भने), र कुन ऐन लागू हुन्छ। 1 अप्रिल 2026 देखि आयकर ऐन, 2025 ले कर वर्ष (tax year) को मात्र कुरा गर्छ: "
         "यसमा निर्धारण वर्ष छैन।",
    small=f"आर्थिक वर्ष 1 अप्रिलदेखि 31 मार्चसम्म चल्छ। यो पेजले 2000-01 देखि {Y} सम्मका वर्ष बताउँछ। वर्षको बीचमा सुरु भएको व्यवसायको पहिलो "
          "कर वर्ष छोटो हुन्छ, तर नाम उही रहन्छ। " + SHORT,
    secs=[("नियम", [
        "1 अप्रिल 2025 देखि 31 मार्च 2026 सम्मको आय: आर्थिक वर्ष 2025-26 (अघिल्लो वर्ष, previous year), निर्धारण वर्ष 2026-27, आयकर ऐन, 1961।",
        "1 अप्रिल 2026 देखि 31 मार्च 2027 सम्मको आय: कर वर्ष 2026-27, कुनै निर्धारण वर्ष छैन, आयकर ऐन, 2025।",
        "1961 को ऐनमा एक आर्थिक वर्ष (अघिल्लो वर्ष) को आयमा अर्को वर्ष, अर्थात् निर्धारण वर्षमा कर लाग्थ्यो: 2025-26 को आयको निर्धारण वर्ष 2026-27 हो।",
        "2025 को ऐनले यी दुवै शब्दको ठाउँमा कर वर्ष राख्छ: आय भएकै आर्थिक वर्ष। आयकर विभागको FAQ अनुसार "
        "1 अप्रिल 2026 अघि सुरु भएका सबै कर वर्षमा 1961 को ऐनका प्रावधान लागू रहनेछन्।"]),
          ("ध्यान दिनुहोस्", [
        "2026 मा 2025-26 को आयको रिटर्न भर्दै हुनुहुन्छ भने 1961 को ऐन लागू हुन्छ: आर्थिक वर्ष 2025-26, निर्धारण वर्ष 2026-27।",
        "“कर वर्ष 2026-27” र “AY 2026-27” एउटै होइनन्। AY 2026-27 आर्थिक वर्ष 2025-26 को आयको पुरानो नाम हो; कर वर्ष 2026-27 "
        "1 अप्रिल 2026 देखि 31 मार्च 2027 सम्मको आय हो।",
        "हरेक वर्षको रिटर्नको समयसीमा हुन्छ: पहिले विलम्बित (belated) र संशोधित (revised) रिटर्न, अनि अद्यावधिक रिटर्न (ITR-U)। "
        "यी बितेपछि त्यो वर्ष नोटिस वा ढिलाइ माफी (condonation) बाट मात्र खुल्छ।"])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "आय कहिले भयो?",
    "Look up by": "केबाट खोज्ने", "A date": "एउटा मिति", "A financial year": "एउटा आर्थिक वर्ष",
    "Date the income was earned": "आय भएको मिति",
    "A salary month, a sale date, the day interest was credited": "तलबको महिना, बिक्रीको मिति, वा ब्याज खातामा आएको दिन",
    "Or a financial year": "वा कुनै आर्थिक वर्ष",
    "Like 2021-22; used when you pick “A financial year”": "जस्तै 2021-22; तपाईंले “एउटा आर्थिक वर्ष” छान्दा काम लाग्छ",
    "Your year": "तपाईंको वर्ष",
    "Enter a date or a financial year.": "कुनै मिति वा आर्थिक वर्ष हाल्नुहोस्।",
    "Enter a financial year, like 2021-22.": "कुनै आर्थिक वर्ष हाल्नुहोस्, जस्तै 2021-22।",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "यो आर्थिक वर्ष होइन। यसलाई 2021-22 जस्तो लेख्नुहोस्: लगातार दुई वर्ष।",
    "Enter the date the income was earned.": "आय भएको मिति हाल्नुहोस्।",
    "That isn’t a real date. Pick it from the calendar.": "यो वास्तविक मिति होइन। क्यालेन्डरबाट छान्नुहोस्।",
    "Date or year": "मिति वा वर्ष", "Year": "वर्ष", "Law": "कानुन", "Assessment year": "निर्धारण वर्ष (assessment year)",
    "Financial year (previous year)": "आर्थिक वर्ष (अघिल्लो वर्ष, previous year)",
    "Income-tax Act, 2025": "आयकर ऐन, 2025", "Income-tax Act, 1961": "आयकर ऐन, 1961",
    "None: the 2025 Act dropped the term": "कुनै होइन: 2025 को ऐनले यो शब्द हटायो",
    "The belated and revised windows have closed; an updated return may still be open.":
        "विलम्बित (belated) र संशोधित (revised) रिटर्नको समयसीमा बितिसकेको छ; अद्यावधिक रिटर्न (updated return) अझै खुला हुन सक्छ।",
}

P = [
    # "Copy result": a row as "label: value", where the value is a year span or a note (TB.msg would translate the label only)
    (r"^(Date or year|Year|Financial year \(previous year\)|Assessment year|Law): (.+)$", "$1: $2"),
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "आर्थिक वर्ष $1"),
    (r"^Earned on " + D + r"$", "आयको मिति: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "कर वर्ष $1: <em>अझै थपिएको छैन</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "यो साइटले कर वर्ष $1 ($2 सम्म) सम्मको आय बताउँछ। $3 का दर र मिति घोषणा भएपछि थपिनेछन्।"),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "आर्थिक वर्ष $1: <em>यो पेजको सीमाभन्दा पुरानो</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "यो पेज $1 सम्म पछाडि जान्छ। 1961 को ऐनमा निर्धारण वर्ष अर्को वर्ष हुन्छ: $2।"),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "कर वर्ष <em>$1</em>, आयकर ऐन, 2025 अन्तर्गत"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 को ऐनमा निर्धारण वर्ष छैन: $1 देखि $2 सम्मको आय कर वर्ष $3 को हो, र त्यसको रिटर्नमा यही नाम हुन्छ।"),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "कर वर्ष $1 ($2 देखि $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 देखि $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "धेरैजसो मानिसले $1 को रिटर्न $2 सम्म भर्नुपर्छ।"),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "कर निकाल्नुहोस्: $1आयकर क्याल्कुलेटर$2, $3पुरानो वा नयाँ व्यवस्था$4 र $5अग्रिम कर क्याल्कुलेटर$6।"),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "आर्थिक वर्ष $1: <em>निर्धारण वर्ष $2</em>, आयकर ऐन, 1961 अन्तर्गत"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 अघिको आर्थिक वर्षको आयमा 1961 को ऐनअन्तर्गत अर्को वर्ष, अर्थात् निर्धारण वर्षमा कर लाग्छ। त्यसको रिटर्न र नोटिसमा AY $1 लेखिएको हुन्छ, ती 1 अप्रिल 2026 पछि भरिए वा पठाइए पनि।"),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 को विलम्बित (belated) रिटर्न $1 सम्म भर्न सकिन्छ; भरिसकेको रिटर्न $2 सम्म संशोधन (revise) गर्न सकिन्छ।"),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "विलम्बित (belated) रिटर्नको समयसीमा $1 मा बित्यो; भरिसकेको रिटर्न $2 सम्म संशोधन (revise) गर्न सकिन्छ।"),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "हेर्नुहोस्: $1आज 2025-26 का तपाईंका विकल्प$2।"),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 को विलम्बित (belated) र संशोधित (revised) रिटर्नको समयसीमा बितिसकेको छ। अद्यावधिक रिटर्न (ITR-U) $2 सम्म खुला छ, थप करसहित।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 को रिटर्न भर्ने वा बदल्ने सबै समयसीमा बितिसकेका छन्: विलम्बित, संशोधित र अद्यावधिक (ITR-U, जुन $2 सम्म खुला थियो)।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 को रिटर्न भर्ने वा बदल्ने सबै समयसीमा बितिसकेका छन्: विलम्बित, संशोधित र अद्यावधिक रिटर्न।"),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "हेर्नुहोस्: $1संशोधित रिटर्न जाँच$2 र $3अद्यावधिक रिटर्न क्याल्कुलेटर$4।"),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "यस वर्षको कुनै नोटिसका लागि $1नोटिसको व्याख्या$2 हेर्नुहोस्।"),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 को अवस्थाअनुसार। यो जानकारी हो, सल्लाह होइन।"),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "आर्थिक वर्ष $1 को निर्धारण वर्ष $2 हो (आयकर ऐन, 1961)।"),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 देखिको आय कर वर्ष $2 को हो (आयकर ऐन, 2025, कुनै निर्धारण वर्ष छैन)।"),
]
