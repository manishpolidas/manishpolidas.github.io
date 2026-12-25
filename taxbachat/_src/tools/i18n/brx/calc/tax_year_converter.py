"""Bodo page brx/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.brx.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="माबे बोसोर? खाजना बोसोर आरो एसेसमेन्ट बोसोर",
    title=f"माबे बोसोर? खाजना बोसोर, बित्त बोसोर आरो एसेसमेन्ट बोसोर (AY), बड़ो रावआव | {C.SITE_NAME}",
    desc="मोनसे तारिख एबा बित्त बोसोर लिर: बै आया माबे बोसोरनि, बेनि गोजाम एसेसमेन्ट बोसोर (AY) मा, आरो माबे आय खाजना आइन लागो।",
    blurb="तारिखनिफ्राय बित्त बोसोर, गोजाम एसेसमेन्ट बोसोर (AY) आरो लागोनाय आइन।",
    h1="माबे बोसोर? खाजना बोसोर आरो एसेसमेन्ट बोसोर",
    lede="आय जानाय तारिख लिर, एबा मोनसे बित्त बोसोर। नोंथां नायनो हागोन आया माबे बोसोरनि, बेनि गोजाम एसेसमेन्ट बोसोर (assessment year) "
         "मा दंब्ला, आरो माबे आइन लागो। 1 एप्रिल 2026 निफ्राय आय खाजना आइन, 2025 आ खाजना बोसोर (tax year) नि बागायल' बुङो: "
         "बेयाव एसेसमेन्ट बोसोर गैया।",
    small=f"बित्त बोसोरआ 1 एप्रिलनिफ्राय 31 मार्स सिम थायो। बे बिलाइया 2000-01 निफ्राय {Y} सिमनि बोसोरफोर बुङो। बोसोरनि गेजेराव जागायनाय बेपारनि गिबि "
          "खाजना बोसोरआ गुसु जायो, नाथाय मुंआ बेखौल' थायो। " + SHORT,
    secs=[("आइन", [
        "1 एप्रिल 2025 निफ्राय 31 मार्स 2026 सिमनि आय: बित्त बोसोर 2025-26 (सिगांनि बोसोर, previous year), एसेसमेन्ट बोसोर 2026-27, आय खाजना आइन, 1961।",
        "1 एप्रिल 2026 निफ्राय 31 मार्स 2027 सिमनि आय: खाजना बोसोर 2026-27, एसेसमेन्ट बोसोर गैया, आय खाजना आइन, 2025।",
        "1961 नि आइनआव मोनसे बित्त बोसोरनि (सिगांनि बोसोर) आयआव उननि बोसोराव, बेनि ओंथि एसेसमेन्ट बोसोराव खाजना लागोमोन: 2025-26 नि आयनि एसेसमेन्ट बोसोरआ 2026-27।",
        "2025 नि आइनआ बे मोननै सोदोबनि सलाव खाजना बोसोर दोनो: आय जानाय बित्त बोसोरखौल'। आय खाजना बिभागनि FAQ नि हिसाबै "
        "1 एप्रिल 2026 नि सिगां जागायनाय गासै खाजना बोसोराव 1961 नि आइननि आयदाफोर लागोगोन।"]),
          ("गोसो होनानै नाय", [
        "2026 आव 2025-26 नि आयनि रिटार्न फाइल खालामदोंब्ला 1961 नि आइन लागो: बित्त बोसोर 2025-26, एसेसमेन्ट बोसोर 2026-27।",
        "“खाजना बोसोर 2026-27” आरो “AY 2026-27” मोनफान नङा। AY 2026-27 आ बित्त बोसोर 2025-26 नि आयनि गोजाम मुं; खाजना बोसोर 2026-27 आ "
        "1 एप्रिल 2026 निफ्राय 31 मार्स 2027 सिमनि आय।",
        "बोसोरफ्रोमनि रिटार्ननि सम-सिमा दं: गिबियाव देरि (belated) आरो सुदेरनाय (revised) रिटार्न, बेनि उनाव गोदान खालामनाय रिटार्न (ITR-U)। "
        "बेफोर गोजोबब्ला बै बोसोरखौ न'टिस एबा देरि माफ (condonation) जोंल' खेवनो हायो।"])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "आया माब्ला जादों?",
    "Look up by": "मायाव नागिरगोन", "A date": "मोनसे तारिख", "A financial year": "मोनसे बित्त बोसोर",
    "Date the income was earned": "आय जानाय तारिख",
    "A salary month, a sale date, the day interest was credited": "दरमाहानि दान, फाननाय तारिख, एबा सुदआ एकाउन्टआव फैनाय सान",
    "Or a financial year": "एबा मोनसे बित्त बोसोर",
    "Like 2021-22; used when you pick “A financial year”": "जेरै 2021-22; “मोनसे बित्त बोसोर” सायखब्ला हाबायाव लागो",
    "Your year": "नोंथांनि बोसोर",
    "Enter a date or a financial year.": "मोनसे तारिख एबा बित्त बोसोर लिर।",
    "Enter a financial year, like 2021-22.": "मोनसे बित्त बोसोर लिर, जेरै 2021-22।",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "बेयो बित्त बोसोर नङा। बेखौ 2021-22 बादि लिर: सारि सारि मोननै बोसोर।",
    "Enter the date the income was earned.": "आय जानाय तारिख लिर।",
    "That isn’t a real date. Pick it from the calendar.": "बेयो सैथो तारिख नङा। केलेन्डारनिफ्राय सायख।",
    "Date or year": "तारिख एबा बोसोर", "Year": "बोसोर", "Law": "आइन", "Assessment year": "एसेसमेन्ट बोसोर (assessment year)",
    "Financial year (previous year)": "बित्त बोसोर (सिगांनि बोसोर, previous year)",
    "Income-tax Act, 2025": "आय खाजना आइन, 2025", "Income-tax Act, 1961": "आय खाजना आइन, 1961",
    "None: the 2025 Act dropped the term": "जेबो गैया: 2025 नि आइनआ बे सोदोबखौ होखारबाय",
    "The belated and revised windows have closed; an updated return may still be open.":
        "देरि (belated) आरो सुदेरनाय (revised) रिटार्ननि सम-सिमा गोजोबबाय; गोदान खालामनाय रिटार्न (updated return) दासिमबो खेवनाय थानो हायो।",
}

P = [
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "बित्त बोसोर $1"),
    (r"^Earned on " + D + r"$", "आयनि तारिख: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "खाजना बोसोर $1: <em>दासिम दाजाबखाङा</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "बे साइटआ खाजना बोसोर $1 ($2 सिम) सिमनि आय बुङो। $3 नि दर आरो तारिखफोरखौ घोसना जायोब्ला दाजाबगोन।"),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "बित्त बोसोर $1: <em>बे बिलाइनि सिमानिख्रुइ गोजाम</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "बे बिलाइया $1 सिम उनथिं थांगोन। 1961 नि आइनआव एसेसमेन्ट बोसोरआ उननि बोसोर: $2।"),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "खाजना बोसोर <em>$1</em>, आय खाजना आइन, 2025 नि सिङाव"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 नि आइनआव एसेसमेन्ट बोसोर गैया: $1 निफ्राय $2 सिमनि आया खाजना बोसोर $3 नि, आरो बेनि रिटार्नआव बे मुंल' थायो।"),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "खाजना बोसोर $1 ($2 निफ्राय $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 निफ्राय $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "गोबां मानसिनि थाखाय $1 नि रिटार्न $2 सिम फाइल खालामनांगौ।"),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "खाजना दिहुन: $1आय खाजना कैलकुलेटर$2, $3गोजाम एबा गोदान बेबस्था$4 आरो $5एडभान्स खाजना कैलकुलेटर$6।"),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "बित्त बोसोर $1: <em>एसेसमेन्ट बोसोर $2</em>, आय खाजना आइन, 1961 नि सिङाव"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 नि सिगांनि बित्त बोसोरनि आयआव 1961 नि आइननि सिङाव उननि बोसोर, बेनि ओंथि एसेसमेन्ट बोसोराव खाजना लागो। बेनि रिटार्न आरो न'टिसआव AY $1 लिरनाय थायो, बेफोरखौ 1 एप्रिल 2026 नि उनाव फाइल एबा हरबोब्लाबो।"),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 नि देरि (belated) रिटार्नखौ $1 सिम फाइल खालामनो हायो; फाइल खालामनाय रिटार्नखौ $2 सिम सुदेरनो (revise) हायो।"),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "देरि (belated) रिटार्ननि सम-सिमाया $1 आव गोजोबबाय; फाइल खालामनाय रिटार्नखौ $2 सिम सुदेरनो (revise) हायो।"),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "नाय: $1दिनै 2025-26 नि नोंथांनि राहाफोर$2।"),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 नि देरि (belated) आरो सुदेरनाय (revised) रिटार्ननि सम-सिमा गोजोबबाय। गोदान खालामनाय रिटार्न (ITR-U) $2 सिम खेवनाय दं, गुबुन खाजनाजों।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 नि रिटार्न फाइल एबा सोलायनायनि गासै सम-सिमा गोजोबबाय: देरि, सुदेरनाय आरो गोदान खालामनाय (ITR-U, जाय $2 सिम खेवनाय दंमोन)।"),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 नि रिटार्न फाइल एबा सोलायनायनि गासै सम-सिमा गोजोबबाय: देरि, सुदेरनाय आरो गोदान खालामनाय रिटार्न।"),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "नाय: $1सुदेरनाय रिटार्न नायसंनाय$2 आरो $3गोदान खालामनाय रिटार्न कैलकुलेटर$4।"),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "बे बोसोरनि जायखिजाया न'टिसनि थाखाय $1न'टिसनि बेखेवनाय$2 नाय।"),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 नि थाखोनि हिसाबै। बेयो फोरमायथि, बुद्धि नङा।"),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "बित्त बोसोर $1 नि एसेसमेन्ट बोसोरआ $2 (आय खाजना आइन, 1961)।"),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 निफ्राय आया खाजना बोसोर $2 नि (आय खाजना आइन, 2025, एसेसमेन्ट बोसोर गैया)।"),
]

# ---- Copy result: "label: value" lines (TB.msg translates a whole line, else only the label before ": ")
E.update({"Date or year": "तारिख एबा बोसोर", "Year": "बोसोर", "Law": "आइन", "Assessment year": "एसेसमेन्ट बोसोर (assessment year)",
          "Financial year (previous year)": "बित्त बोसोर (सिगांनि बोसोर, previous year)"})
P[:0] = [
    (r"^(Date or year|Year|Assessment year|Law|Financial year \(previous year\)): (.+)$", "$1: $2"),
    (r"^Earned on " + D + r"$", "आय जानाय तारिख: $1"),
]
