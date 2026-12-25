"""Bodo page brx/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.brx.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "सरासनस्रै बेबादि जायो; नोंथांनि हाबा होग्रानि पेरल गुबुन जानो हायो।"

PAGE = dict(
    name="बोसोरनि बाकि बाहागोनि TDS",
    title=f"बोसोरनि बाकि बाहागोनि TDS: जानुवारी निफ्राय मार्स सिमनि दरमाहा सिलिप, बड़ो रावआव | {C.SITE_NAME}",
    desc="बोसोरनि खाजना आरो दासिम सिम खावनाय TDS लिर: मार्स सिम थानाय दानफोराव दानफ्रोम दरमाहानिफ्राय बेसेबां TDS खावगोन, आरो नोंथां सिगाङावनो बांसिन होखांबाय नामा।",
    blurb="मार्स सिम थानाय दानफोराव नोंथांनि दरमाहा सिलिपनिफ्राय दानफ्रोम बेसेबां TDS खावगोन।",
    h1="बोसोरनि बाकि बाहागोनि TDS",
    lede="बोसोरनि नोंथांनि खाजना आरो हाबा होग्राया दासिम सिम खावनाय TDS लिर। नाय दरमाहानिफ्राय दासिमबो बेसेबां खाजना खावनो बाकि, मार्स सिम दानफ्रोम "
         "बेयो बेसेबां जायो, आरो नोंथां सिगाङावनो नांगौनिख्रुइ बांसिन होखांबाय नामा।",
    small=f"मोनसे हाबा होग्रानिफ्राय दरमाहा मोनग्रा थाग्रानि थाखाय, खाजना बोसोर {Y}। बाकि खाजनाखौ बाकि दानफोराव समानै राननाय जादों, खाथि रांसिम, "
          "आरो बाकि थानाय मोनसे-मोननै रां जोबथा दानाव थांगोन। सरासनस्रै बेबादिल' जायो; नोंथांनि हाबा होग्रानि पेरल गुबुन जानो हायो, "
          "जेरै बनास, देरिआव होनाय घोसना एबा मानि लायै सबुदनि उनाव। " + SHORT,
    secs=[("बेयो माबोरै हाबा मावो", [
        "हाबा होग्राया दरमाहा होनाय समाव TDS खावो (आय खाजना आइन, 2025 नि दफा 392(1)), बोसोरनि अनुमान खालामनाय आय, डिडाकसन आरो बेबस्थानि सायाव आथिं गाखोनानै।",
        "दानफ्रोम पेरलआ गोटै बोसोरनि खाजना दिहुनो, दासिम सिम खावनाय TDS खमायो आरो बाकिखौ थानाय दाननि सोनारजों राननो। बे बिलाइया नोंथांनि अनजिमाफोरजों बेखौल' खालामो।",
        "बे दानखौबो सान खालामो: जानुवारियाव 3 दान थायो (जानुवारी, फेब्रुवारी, मार्स), फेब्रुवारियाव 2 आरो मार्साव 1। एप्रिलनिफ्राय डिसेम्बर सिम, "
        "मार्स सिमनि दानफोर, बे दानखौ लोगो: एप्रिलआव 12, डिसेम्बराव 4। तारिखखौ भारतनि होनना गनायो।",
        "दासिम सिमनि TDS आ बोसोरनि खाजनानिख्रुइ बांसिन जायोब्ला पेरलआ सरासनस्रै गुबुन जेबो खावा। बांसिन खावनाय रांआ रिटार्न फाइल खालामब्ला रिफान्ड बादि फिन फैयो।",
        "जेबो दान थायाब्ला बाकि खाजनाखौ बे बोसोरनि दरमाहानिफ्राय खावनो हाया: रिटार्न फाइल खालामनायनि सिगां बेखौ गावनो हो।"])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "बे अनजिमाफोरा मोनसे लिंकनिफ्राय फैदों, बेनिखायनो सेभ खालामाखै आरो नोंथांनि गावनि सेभ खालामनाय अनजिमाफोरा बेबादिल' दं।",
    "Keep these": "बेफोरखौ दोन",
    "March": "मार्स", "Information, not advice.": "बेयो फोरमायथि, बुद्धि नङा।",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "नोंथांनि खाजना आरो TDS",
    "Tax for the year, estimated": "बोसोरनि खाजना, अनुमान",
    "TDS deducted so far": "दासिम सिम खावनाय TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "एप्रिलनिफ्राय नोंथांनि दरमाहा सिलिपफोरनि (payslips) TDS दाजाब, एबा नोंथांनि जोबथा दरमाहा सिलिपनिफ्राय फराय",
    "Months left, this month included": "बाकि दान, बे दानखौ लोगो",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "लांदां दोनब्ला भारतनि दिनैनि तारिखनिफ्राय सान खालामो: जानुवारियाव 3, फेब्रुवारियाव 2, मार्साव 1; एप्रिलनिफ्राय डिसेम्बर सिम, मार्स सिमनि दानफोर, बे दानखौ लोगो",
    "Your TDS to March": "मार्स सिम नोंथांनि TDS",
    "Enter your tax for the year to see the months left.": "बाकि दाननि हिसाब नायनो बोसोरनि नोंथांनि खाजना लिर।",
    "Check your figures": "नोंथांनि अनजिमाफोर नायसं",
    "The tax for the year and the TDS so far can’t be below zero.": "बोसोरनि खाजना आरो दासिम सिमनि TDS लाथिनिख्रुइ खम जानो हाया।",
    "Check the months left": "बाकि दान नायसं",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "बाकि दानआ 0 निफ्राय 12 सिमनि आबुं अनजिमा जानांगौ। भारतनि दिनैनि तारिखनिफ्राय सान खालामनो बेखौ लांदां दोन।",
    "No months are left in this tax year": "बे खाजना बोसोराव जेबो दान थाया",
    "The TDS so far matches the tax for the year.": "दासिम सिमनि TDS आ बोसोरनि खाजनानि थिक थिकै समान।",
    "No more TDS is needed": "गुबुन TDS नांगौ नङा", "Nothing to deduct": "खावनो जेबो गैया",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "हाबा होग्रानि हिसाबै बोसोरनि खाजना बांसिन जायोब्ला बियो TDS खावनो हायो। नोंथांहा बेयो बांसिन मोनब्ला पेरलनिफ्राय बेनि हिसाब बिनाय।",
    "Tax for the year": "बोसोरनि खाजना", "Paid over the tax for the year": "बोसोरनि खाजनानिख्रुइ बांसिन होनाय",
    "Tax left": "बाकि खाजना", "Months left": "बाकि दान", "TDS each month from now": "दिनैनिफ्राय दानफ्रोम TDS",
    "In March, with the rupees left over": "मार्साव, बाकि रां लोगो", "Average a month so far": "दासिम सिमनि दाननि गड'",
    "Refund when you file, on these figures": "रिटार्न फाइल खालामब्ला रिफान्ड, बे अनजिमाफोराव",
    "As you entered": "नोंथांनि लिरनाय बादि", "Less TDS so far": "खमाय: दासिम सिमनि TDS", "Paid over": "बांसिन होनाय",
    "TDS so far minus the tax for the year": "दासिम सिमनि TDS बिखावनानै बोसोरनि खाजना",
    "Tax for the year minus TDS so far": "बोसोरनि खाजना बिखावनानै दासिम सिमनि TDS",
    "Each month": "दानफ्रोम", "Average so far": "दासिम सिमनि गड'", "Each month from now": "दिनैनिफ्राय दानफ्रोम",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "बेयो फोरमायथि, बुद्धि नङा। समानै राननाया पेरलनि सरासनस्रै राहा; नोंथांनि हाबा होग्राया जोबथा TDS खौ गावनि रेकर्ड, मानि लानाय सबुद आरो जायखिजाया बनासनि सायाव आथिं गाखोनानै दिहुनो।",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "बाकि दान, बे दानखौ लोगो: जानुवारियाव 3, फेब्रुवारियाव 2, मार्साव 1; एप्रिलनिफ्राय डिसेम्बर सिम, मार्स सिमनि दानफोर। खाथि रांसिम पूर्णांक खालामनाय; जायखौ थायो बेयो जोबथा दानाव थांगोन।",
    "I worked out my TDS for the rest of the year.": "आं बोसोरनि बाकि बाहागोनि आंनि TDS दिहुनबाय।",
    "Cut the tax before 31 March": "31 मार्सनि सिगां खाजना खमाय",
    "Check your declaration and proofs": "नोंथांनि घोसना आरो सबुद नायसं",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 निफ्राय मार्स"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "खाजना बोसोर $1 नि नोंथांनि गासै खाजना, सेस (cess) लोगो"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "बोसोरनि नोंथांनि खाजना मिथिया? बेखौ $1आय खाजना कैलकुलेटर$2 आव दिहुन आरो बेनि उनाव बेयाव फिन फै।"),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 नि खाजना दासिमबो बाकि। बेयो दासिम बे बोसोरनि दरमाहानिफ्राय खावनो हाया: रिटार्न फाइल खालामनायनि सिगां बेखौ गावनो हो।"),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "नोंथां बोसोरनि खाजनानिख्रुइ $1 बांसिन होदों। बेयो रिटार्न फाइल खालामब्ला रिफान्ड बादि फिन फैयो।"),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "गुबुन TDS गैया: नोंथां <em>$1</em> बांसिन होखांबाय"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "दासिम सिमनि TDS आ बोसोरनि खाजनानिख्रुइ बांसिन, बेनिखायनो पेरलआ सरासनस्रै $1 सिम गुबुन जेबो खावा। बांसिन खावनाय $2 रिटार्न फाइल खालामब्ला रिफान्ड बादि फिन फैयो। " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "दासिम सिमनि TDS आ बोसोरनि खाजनाखौ सिगाङावनो आबुंखांबाय, बेनिखायनो पेरलआ सरासनस्रै $1 सिम जेबो खावा। " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "बोसोरनि जेबो खाजना गैया, बेनिखायनो $1 सिम खावनो जेबो TDS गैया।"),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 सिम दानफ्रोम मोटामुटि <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "मार्साव मोटामुटि <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "बाकि खाजना $1, $2 आव समानै राननाय, मार्साव $3। " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "बाकि खाजना $1, $2 आव समानै राननाय। " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>सिगांनिख्रुइ बांसिन:</b> दासिम सिम नोंथांनि दाननि गड' $2 निख्रुइ दानफ्रोम $1 बांसिन ($4 आव $3)।"),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>सिगांनिख्रुइ खम:</b> दासिम सिम नोंथांनि दाननि गड' $2 निख्रुइ दानफ्रोम $1 खम ($4 आव $3)।"),
    (r"^The same as your average so far of " + A + r" a month\.$", "दासिम सिम नोंथांनि दाननि गड' $1 नि समान।"),
    (r"^" + _N + r" as you entered$", "$1, नोंथांनि लिरनाय बादि"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "भारतनि दिनैनि तारिख ($2) निफ्राय $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, खाथि रांसिम पूर्णांक खालामनाय"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 सिम आंनि TDS: दानफ्रोम मोटामुटि $2।"),
]
