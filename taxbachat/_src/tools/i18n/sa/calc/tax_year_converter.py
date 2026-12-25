"""Sanskrit page sa/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.sa.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="कतमं वर्षम्? करवर्षं निर्धारणवर्षं च",
    title=f"कतमं वर्षम्? करवर्षं, वित्तवर्षं, निर्धारणवर्षं (AY) च, संस्कृते | {C.SITE_NAME}",
    desc="काञ्चित् तिथिं वित्तवर्षं वा लिखतु: सः आयः कस्य वर्षस्य, तस्य पुरातनं निर्धारणवर्षं (AY) किम्, कतमः आयकर-अधिनियमः प्रवर्तते च।",
    blurb="तिथेः वित्तवर्षं, पुरातनं निर्धारणवर्षं (AY), प्रवर्तमानः अधिनियमः च।",
    h1="कतमं वर्षम्? करवर्षं निर्धारणवर्षं च",
    lede="यस्यां तिथौ आयः जातः तां लिखतु, अथवा किञ्चित् वित्तवर्षम्। भवान् द्रक्ष्यति यत् आयः कस्य वर्षस्य, तस्य पुरातनं निर्धारणवर्षं (assessment year) "
         "किम् अस्ति चेत्, कतमः अधिनियमः प्रवर्तते च। 1 अप्रैल 2026 तः आयकर-अधिनियमः, 2025 केवलं करवर्षस्य (tax year) वार्तां करोति: "
         "तस्मिन् निर्धारणवर्षं नास्ति।",
    small=f"वित्तवर्षं 1 अप्रैलतः 31 मार्चपर्यन्तं चलति। इदं पृष्ठं 2000-01 तः {Y} पर्यन्तं वर्षाणि दर्शयति। वर्षमध्ये आरब्धस्य व्यापारस्य प्रथमं "
          "करवर्षं लघु भवति, किन्तु नाम तत् एव तिष्ठति। " + SHORT,
    secs=[("नियमाः", [
        "1 अप्रैल 2025 तः 31 मार्च 2026 पर्यन्तं आयः: वित्तवर्षं 2025-26 (पूर्ववर्षम्, previous year), निर्धारणवर्षं 2026-27, आयकर-अधिनियमः, 1961।",
        "1 अप्रैल 2026 तः 31 मार्च 2027 पर्यन्तं आयः: करवर्षं 2026-27, निर्धारणवर्षं नास्ति, आयकर-अधिनियमः, 2025।",
        "1961 अधिनियमे एकस्य वित्तवर्षस्य (पूर्ववर्षस्य) आये अग्रिमवर्षे, अर्थात् निर्धारणवर्षे, करः भवति स्म: 2025-26 आयस्य निर्धारणवर्षं 2026-27।",
        "2025 अधिनियमः एतयोः शब्दयोः स्थाने करवर्षं स्थापयति: तत् एव वित्तवर्षं यस्मिन् आयः जातः। आयकरविभागस्य FAQ अनुसारं "
        "1 अप्रैल 2026 तः पूर्वम् आरब्धेषु सर्वेषु करवर्षेषु 1961 अधिनियमस्य प्रावधानानि प्रवर्तिष्यन्ते।"]),
          ("अवधेयम्", [
        "2026 वर्षे 2025-26 आयस्य विवरणपत्रं पूरयति चेत् 1961 अधिनियमः प्रवर्तते: वित्तवर्षं 2025-26, निर्धारणवर्षं 2026-27।",
        "“करवर्षं 2026-27” “AY 2026-27” च न एकम्। AY 2026-27 वित्तवर्षस्य 2025-26 आयस्य पुरातनं नाम; करवर्षं 2026-27 "
        "1 अप्रैल 2026 तः 31 मार्च 2027 पर्यन्तं आयः।",
        "प्रत्येकवर्षस्य विवरणपत्रस्य कालसीमा भवति: प्रथमं विलम्बितं (belated) संशोधितं (revised) च विवरणपत्रम्, ततः अद्यतनविवरणपत्रम् (ITR-U)। "
        "एतासु अतीतासु तत् वर्षं केवलं सूचनया (notice) विलम्बक्षमया (condonation) वा उद्घाट्यते।"])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "आयः कदा जातः?",
    "Look up by": "केन अन्विष्यतु", "A date": "एका तिथिः", "A financial year": "एकं वित्तवर्षम्",
    "Date the income was earned": "यस्यां तिथौ आयः जातः",
    "A salary month, a sale date, the day interest was credited": "वेतनमासः, विक्रयतिथिः, अथवा यस्मिन् दिने व्याजः खाते आगतः",
    "Or a financial year": "अथवा किञ्चित् वित्तवर्षम्",
    "Like 2021-22; used when you pick “A financial year”": "यथा 2021-22; तदा उपयुज्यते यदा भवान् “एकं वित्तवर्षम्” चिनोति",
    "Your year": "भवतः वर्षम्",
    "Enter a date or a financial year.": "काञ्चित् तिथिं वित्तवर्षं वा लिखतु।",
    "Enter a financial year, like 2021-22.": "किञ्चित् वित्तवर्षं लिखतु, यथा 2021-22।",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "इदं वित्तवर्षं नास्ति। 2021-22 इव लिखतु: क्रमशः द्वे वर्षे।",
    "Enter the date the income was earned.": "यस्यां तिथौ आयः जातः तां लिखतु।",
    "That isn’t a real date. Pick it from the calendar.": "इयं वास्तविकी तिथिः नास्ति। पञ्चाङ्गात् चिनोतु।",
    "Date or year": "तिथिः वर्षं वा", "Year": "वर्षम्", "Law": "विधिः", "Assessment year": "निर्धारणवर्षम् (assessment year)",
    "Financial year (previous year)": "वित्तवर्षम् (पूर्ववर्षम्, previous year)",
    "Income-tax Act, 2025": "आयकर-अधिनियमः, 2025", "Income-tax Act, 1961": "आयकर-अधिनियमः, 1961",
    "None: the 2025 Act dropped the term": "नास्ति: 2025 अधिनियमेन अयं शब्दः अपनीतः",
    "The belated and revised windows have closed; an updated return may still be open.":
        "विलम्बितस्य (belated) संशोधितस्य (revised) च विवरणपत्रस्य कालसीमा अतीता; अद्यतनविवरणपत्रम् (updated return) अधुना अपि उद्घाटितं भवितुम् अर्हति।",
}

P = [
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "वित्तवर्षम् $1"),
    (r"^Earned on " + D + r"$", "आयस्य तिथिः: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "करवर्षम् $1: <em>अद्यापि न योजितम्</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "इदं जालस्थानं करवर्षं $1 ($2 पर्यन्तम्) यावत् आयं दर्शयति। $3 दराः तिथयः च घोषणानन्तरं योजयिष्यन्ते।"),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "वित्तवर्षम् $1: <em>अस्य पृष्ठस्य सीमायाः पुरातनम्</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "इदं पृष्ठं $1 पर्यन्तं पृष्ठतः गच्छति। 1961 अधिनियमे निर्धारणवर्षम् अग्रिमं वर्षं भवति: $2।"),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "करवर्षम् <em>$1</em>, आयकर-अधिनियम, 2025 अनुसारम्"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 अधिनियमे निर्धारणवर्षं नास्ति: $1 तः $2 पर्यन्तं आयः करवर्षस्य $3, तस्य विवरणपत्रे च इदम् एव नाम भवति।"),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "करवर्षम् $1 ($2 तः $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 तः $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "अधिकजनानां कृते $1 विवरणपत्रं $2 पर्यन्तं पूरणीयम्।"),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "करं गणयतु: $1आयकरगणकम्$2, $3पुरातनी उत नूतनी व्यवस्था$4, $5अग्रिमकरगणकम्$6 च।"),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "वित्तवर्षम् $1: <em>निर्धारणवर्षम् $2</em>, आयकर-अधिनियम, 1961 अनुसारम्"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 तः पूर्वतनवित्तवर्षस्य आये 1961 अधिनियमानुसारम् अग्रिमवर्षे, अर्थात् निर्धारणवर्षे, करः भवति। तस्य विवरणपत्रे सूचनासु च AY $1 लिखितं भवति, तानि 1 अप्रैल 2026 अनन्तरं पूरितानि प्रेषितानि वा भवन्तु।"),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 विलम्बितं (belated) विवरणपत्रं $1 पर्यन्तं पूरयितुं शक्यते; पूरितं विवरणपत्रं $2 पर्यन्तं संशोधयितुं (revise) शक्यते।"),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "विलम्बितस्य (belated) विवरणपत्रस्य कालसीमा $1 दिनाङ्के अतीता; पूरितं विवरणपत्रं $2 पर्यन्तं संशोधयितुं (revise) शक्यते।"),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "पश्यतु: $1अद्य 2025-26 कृते भवतः विकल्पाः$2।"),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 विलम्बितस्य (belated) संशोधितस्य (revised) च विवरणपत्रस्य कालसीमा अतीता। अद्यतनविवरणपत्रम् (ITR-U) $2 पर्यन्तम् उद्घाटितम्, अतिरिक्तकरेण सह।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 विवरणपत्रस्य पूरणस्य परिवर्तनस्य वा सर्वाः कालसीमाः अतीताः: विलम्बितं, संशोधितम्, अद्यतनं च (ITR-U, यत् $2 पर्यन्तम् उद्घाटितम् आसीत्)।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 विवरणपत्रस्य पूरणस्य परिवर्तनस्य वा सर्वाः कालसीमाः अतीताः: विलम्बितं, संशोधितम्, अद्यतनं च विवरणपत्रम्।"),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "पश्यतु: $1संशोधितविवरणपत्र-परीक्षा$2 $3अद्यतनविवरणपत्रगणकम्$4 च।"),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "अस्य वर्षस्य कस्याश्चित् सूचनायाः कृते $1सूचनाव्याख्या$2 पश्यतु।"),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 स्थित्यनुसारम्। इयं सूचना अस्ति, परामर्शः न।"),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "वित्तवर्षस्य $1 निर्धारणवर्षम् $2 (आयकर-अधिनियमः, 1961)।"),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 तः आयः करवर्षस्य $2 (आयकर-अधिनियमः, 2025, निर्धारणवर्षं नास्ति)।"),
]
