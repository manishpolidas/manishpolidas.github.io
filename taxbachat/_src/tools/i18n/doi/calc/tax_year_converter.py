"""Dogri page doi/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="केह्ड़ा साल? टैक्स साल ते निर्धारण साल",
    title=f"केह्ड़ा साल? टैक्स साल, वित्त साल ते निर्धारण साल (AY), डोगरी च | {C.SITE_NAME}",
    desc="कोई तरीक जां वित्त साल पाओ: ओह् आमदनी केह्ड़े साल कीती ऐ, उसदा पराना निर्धारण साल (AY) केह् ऐ, ते केह्ड़ा इन्कम टैक्स अधिनियम लागू होंदा ऐ।",
    blurb="तरीक थमां वित्त साल, पराना निर्धारण साल (AY) ते लागू होने आह्ला अधिनियम।",
    h1="केह्ड़ा साल? टैक्स साल ते निर्धारण साल",
    lede="जिस तरीक गी आमदनी होई ओह् पाओ, जां कोई वित्त साल। तुसें गी लब्भग जे आमदनी केह्ड़े साल कीती ऐ, उसदा पराना निर्धारण साल (assessment year) "
         "केह् ऐ जेकर होऐ, ते केह्ड़ा अधिनियम लागू होंदा ऐ। 1 अप्रैल 2026 थमां इन्कम टैक्स अधिनियम, 2025 सिर्फ टैक्स साल (tax year) दी गल्ल करदा ऐ: "
         "उस च निर्धारण साल नेईं ऐ।",
    small=f"वित्त साल 1 अप्रैल थमां 31 मार्च तगर चलदा ऐ। एह् सफा 2000-01 थमां {Y} तगर दे साल दसदा ऐ। साल दे बश्कार शुरू होए कारोबार दा पैह्ला "
          "टैक्स साल निक्का होंदा ऐ, पर नाम उऐ रौंह्दा ऐ। " + SHORT,
    secs=[("नियम", [
        "1 अप्रैल 2025 थमां 31 मार्च 2026 तगर दी आमदनी: वित्त साल 2025-26 (पिछला साल, previous year), निर्धारण साल 2026-27, इन्कम टैक्स अधिनियम, 1961।",
        "1 अप्रैल 2026 थमां 31 मार्च 2027 तगर दी आमदनी: टैक्स साल 2026-27, कोई निर्धारण साल नेईं, इन्कम टैक्स अधिनियम, 2025।",
        "1961 दे अधिनियम च इक वित्त साल (पिछला साल) दी आमदनी पर अगले साल, यानी निर्धारण साल च टैक्स लगदा हा: 2025-26 दी आमदनी दा निर्धारण साल 2026-27 ऐ।",
        "2025 दा अधिनियम इनें दौनें शब्दें दी थाह्र टैक्स साल रखदा ऐ: उऐ वित्त साल जिस च आमदनी होई। इन्कम टैक्स विभाग दे FAQ मताबक "
        "1 अप्रैल 2026 शा पैह्लें शुरू होए सारे टैक्स सालें पर 1961 दे अधिनियम दे प्रावधान लागू रौह्ङन।"]),
          ("ध्यान रक्खो", [
        "2026 च 2025-26 दी आमदनी दा रिटर्न भरदे न तां 1961 दा अधिनियम लागू ऐ: वित्त साल 2025-26, निर्धारण साल 2026-27।",
        "“टैक्स साल 2026-27” ते “AY 2026-27” इक नेईं न। AY 2026-27 वित्त साल 2025-26 दी आमदनी दा पराना नाम ऐ; टैक्स साल 2026-27 "
        "1 अप्रैल 2026 थमां 31 मार्च 2027 तगर दी आमदनी ऐ।",
        "हर साल दे रिटर्न दी समां-सीमा होंदी ऐ: पैह्लें विलंबित (belated) ते संशोधित (revised) रिटर्न, फ्ही अद्यतन रिटर्न (ITR-U)। "
        "एह् बीती जाओ तां ओह् साल सिर्फ नोटिस जां चिर माफी (condonation) थमां खुल्लदा ऐ।"])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "आमदनी कदूं होई?",
    "Look up by": "कुस थमां तुप्पो", "A date": "इक तरीक", "A financial year": "इक वित्त साल",
    "Date the income was earned": "जिस तरीक गी आमदनी होई",
    "A salary month, a sale date, the day interest was credited": "तनखाह दा म्हीना, बिक्री दी तरीक, जां जिस दिन ब्याज खाते च आया",
    "Or a financial year": "जां कोई वित्त साल",
    "Like 2021-22; used when you pick “A financial year”": "जियां 2021-22; तां कम्म औंदा ऐ जदूं तुस “इक वित्त साल” चुनो",
    "Your year": "तुंदा साल",
    "Enter a date or a financial year.": "कोई तरीक जां वित्त साल पाओ।",
    "Enter a financial year, like 2021-22.": "कोई वित्त साल पाओ, जियां 2021-22।",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "एह् वित्त साल नेईं ऐ। इसगी 2021-22 आंह्गर लिक्खो: लगातार दो साल।",
    "Enter the date the income was earned.": "जिस तरीक गी आमदनी होई ओह् पाओ।",
    "That isn’t a real date. Pick it from the calendar.": "एह् असली तरीक नेईं ऐ। कैलेंडर थमां चुनो।",
    "Date or year": "तरीक जां साल", "Year": "साल", "Law": "कानून", "Assessment year": "निर्धारण साल (assessment year)",
    "Financial year (previous year)": "वित्त साल (पिछला साल, previous year)",
    "Income-tax Act, 2025": "इन्कम टैक्स अधिनियम, 2025", "Income-tax Act, 1961": "इन्कम टैक्स अधिनियम, 1961",
    "None: the 2025 Act dropped the term": "कोई नेईं: 2025 दे अधिनियम नै एह् शब्द हटाई दित्ता",
    "The belated and revised windows have closed; an updated return may still be open.":
        "विलंबित (belated) ते संशोधित (revised) रिटर्न दी समां-सीमा बीती चुकी ऐ; अद्यतन रिटर्न (updated return) अजें खुला होई सकदा ऐ।",
}

P = [
    # "Copy result" lines "label: value" (TB.msg translates a whole line, else only the label before ": ")
    (r"^(Date or year|Year|Assessment year|Law|Financial year \(previous year\)): (.+)$", "$1: $2"),
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "वित्त साल $1"),
    (r"^Earned on " + D + r"$", "आमदनी दी तरीक: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "टैक्स साल $1: <em>अजें जोड़ेआ नेईं गेआ</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "एह् साइट टैक्स साल $1 ($2 तगर) तगर दी आमदनी दसदी ऐ। $3 दी दरां ते तरीकां घोषणा होने पर जोड़ी जाङन।"),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "वित्त साल $1: <em>इस सफे दी सीमा थमां पराना</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "एह् सफा $1 तगर पिच्छें जंदा ऐ। 1961 दे अधिनियम च निर्धारण साल अगला साल होंदा ऐ: $2।"),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "टैक्स साल <em>$1</em>, इन्कम टैक्स अधिनियम, 2025 दे तहत"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 दे अधिनियम च निर्धारण साल नेईं ऐ: $1 थमां $2 तगर दी आमदनी टैक्स साल $3 कीती ऐ, ते उसदे रिटर्न पर इयै नाम होंदा ऐ।"),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "टैक्स साल $1 ($2 थमां $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 थमां $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "मते सारे लोकें आस्तै $1 दा रिटर्न $2 तगर भरना ऐ।"),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "टैक्स कड्ढो: $1इन्कम टैक्स कैलकुलेटर$2, $3परानी जां नमीं व्यवस्था$4 ते $5अग्रिम टैक्स कैलकुलेटर$6।"),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "वित्त साल $1: <em>निर्धारण साल $2</em>, इन्कम टैक्स अधिनियम, 1961 दे तहत"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 शा पैह्लें दे वित्त साल दी आमदनी पर 1961 दे अधिनियम दे तहत अगले साल, यानी निर्धारण साल च टैक्स लगदा ऐ। उसदे रिटर्न ते नोटिस च AY $1 लिखेआ होंदा ऐ, चाहे ओह् 1 अप्रैल 2026 दे बाद भरे जां भेजे जाओ।"),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 दा विलंबित (belated) रिटर्न $1 तगर भरेआ जाई सकदा ऐ; भरे होए रिटर्न गी $2 तगर संशोधित (revise) कीता जाई सकदा ऐ।"),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "विलंबित (belated) रिटर्न दी समां-सीमा $1 गी बीती गेई; भरे होए रिटर्न गी $2 तगर संशोधित (revise) कीता जाई सकदा ऐ।"),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "दिक्खो: $1अज्ज 2025-26 दे तुंदे विकल्प$2।"),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 दे विलंबित (belated) ते संशोधित (revised) रिटर्न दी समां-सीमा बीती चुकी ऐ। अद्यतन रिटर्न (ITR-U) $2 तगर खुला ऐ, अतिरिक्त टैक्स कन्नै।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 दा रिटर्न भरने जां बदलने दी सारी समां-सीमां बीती चुकी न: विलंबित, संशोधित ते अद्यतन (ITR-U, जेह्ड़ा $2 तगर खुला हा)।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 दा रिटर्न भरने जां बदलने दी सारी समां-सीमां बीती चुकी न: विलंबित, संशोधित ते अद्यतन रिटर्न।"),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "दिक्खो: $1संशोधित रिटर्न जांच$2 ते $3अद्यतन रिटर्न कैलकुलेटर$4।"),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "इस साल दे कुसै नोटिस आस्तै $1नोटिस दी व्याख्या$2 दिक्खो।"),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 दी स्थिति मताबक। एह् जानकारी ऐ, सलाह् नेईं।"),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "वित्त साल $1 दा निर्धारण साल $2 ऐ (इन्कम टैक्स अधिनियम, 1961)।"),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 थमां दी आमदनी टैक्स साल $2 कीती ऐ (इन्कम टैक्स अधिनियम, 2025, कोई निर्धारण साल नेईं)।"),
]
