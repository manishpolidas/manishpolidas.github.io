"""Bodo page brx/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate, days and rounding step in RATES, read here too),
static/t/demand-interest.js. The month-counting words are the same as on this language's TDS late interest page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="खाजना डिमान्डनि सायाव सुद",
    title="खाजना डिमान्ड सुद कैलकुलेटर (दफा 411), बड़ो रावआव" + " | " + C.SITE_NAME,
    desc=f"डिमान्ड न'टिस (demand notice) मोनदों? होनांगौ {_N} साननि जोबथा तारिख, उनाव दानफ्रोम {_R} सुद, आरो किस्ति एबा सुदनि रेहाइ माब्ला बिनो, नाय।",
    blurb=f"डिमान्ड न'टिसनि जोबथा तारिख, उनाव दानफ्रोम {_R} सुद, आरो किस्ति आरो रेहाइनि लामाफोर।",
    h1="खाजना डिमान्ड सुद कैलकुलेटर",
    lede="आय खाजना बिफाननिफ्राय डिमान्ड न'टिस (notice of demand) मोनब्ला। रां, न'टिस मोननाय तारिख आरो नोंथां होनाय रां लिर। होनांगौ जोबथा तारिख, उनाव दान फ्रोमबोनि सुद, आरो किस्ति, बांसिन सम एबा सुदनि रेहाइ माब्ला बिनो हायो, नाय।",
    small="1 एप्रिल 2026 निफ्राय मोननाय डिमान्ड न'टिसनि थाखाय, आय खाजना आइन, 2025 नि सिङाव। होनाय फ्रोमबो न'टिसनि रांनिफ्राय खमायो, सिगांनिखौ सिगां। बेयो मोनसे हाबानि बिलाइ (worksheet): होनांगौ रांआ ई-फाइलिं पर्टेलआव दिन्थिनाय डिमान्ड।" + " " + SHORT,
    secs=[("आइनआ मा बुङो", [
        f"न'टिस मोननाय साननिफ्राय {_N} सान सिङाव हो, एबा न'टिसआव लिरनाय खम समनि सिङाव (दफा 411(1), गोजाम 220(1))।",
        f"उनाव जोबथा तारिखनि उननि साननिफ्राय होनाय सान सिम, दानफ्रोम एबा दाननि बाहागोनि {_R} सोजा सुद (दफा 411(3), गोजाम 220(2))। दाननि बाहागोआ आबुं दान (नियम 269(b)), आरो रांखौ {_RS} नि गुणआव गाहायथिं खालामो (नियम 269(c))।",
        "माबे दान, बेखौ आइननि सोदोबआ थिक खालामा: बे बिलाइया समनि जागायनायनिफ्राय दान सान खालामो, नोंथां केलेन्डार दान सायखाखै सिम, आरो गुबुन राहानि फिथाइखौबो दिन्थियो। होनाय फ्रोमबो न'टिसनि रांनिफ्राय खमायो, सिगांनिखौ सिगां; बिफानआ होनायखौ खाजना आरो सुदआव माबोरै रानो, बेयो बेयाव थिक नङा।",
    ]), ("किस्ति, रेहाइ आरो आपिल", [
        "बांसिन सम एबा किस्ति: जोबथा तारिखनि सिगां एसेसिं अफिसार (Assessing Officer) आव आबेदन हो (दफा 411(5))। उनाव मोनसे किस्ति गोग्लैब्ला, थानाय गासै रांआ बे साननिफ्रायनो गोग्लैनाय (दफा 411(11))।",
        "सुदनि रेहाइ: थामनिबो सर्त थाब्ला आबेदनआव सुद खमायनो एबा रेहाइ होनो हायो: होनायाव सैथो दुखु, देरिआ नोंथांनि आखाइनि बायजोआव, आरो नोंथां एसेसमेन्ट आरो असुलिआव मदद होदों (दफा 411(7))। आबेदन मोननाय दान जोबनायनिफ्राय 12 दाननि सिङाव हुकुम (दफा 411(8))।",
        "आपिल खालामब्ला: आपिल थानाय समाव दाबनाय रांनि थाखाय एसेसिं अफिसारआ नोंथांखौ गोग्लैग्रा होनना गनायाखै थानो हायो (दफा 411(12)); बेनि असुलिआ थादो, सुदआ नङा। आपिलाव डिमान्ड खमब्ला सुदबो खमो, आरो बांसिन होनाया फिनइयो (दफा 411(6))। दफा 439 नि जरिमानानि डिमान्डआव आपिलनि हुकुमनि तारिख सिम सुद गैया (दफा 411(3)(b), बित्त आइन, 2026)।",
        "1 एप्रिल 2026 नि सिगां मोननाय न'टिसआ 1961 नि आइन (दफा 220) नि सिङाव गोनां; बेनि हिसाब बेयाव गैया।",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "सुनाय केलेन्डार दानफोर",
    "months from the start date": "जागायनाय तारिखनिफ्राय सान खालामनाय दान",
    "calendar months": "केलेन्डार दान",
    "months counted from the start date": "जागायनाय तारिखनिफ्राय सान खालामनाय दान",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "दाननि बाहागोखौ माबोरै सान खालामगोन",
    "Each calendar month touched":
        "सुनाय केलेन्डार दान फ्रोमबो",
    "Months from the start date":
        "जागायनाय तारिखनिफ्राय दान",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "आइनआ “every month or part of a month” बुङो, नाथाय माबे दान बुङा। केलेन्डार दानजों बेसेबांल' एबा बांसिन जायो।",
    "The notice of demand":
        "डिमान्ड न'टिस",
    "Amount in the notice":
        "न'टिसनि रां",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "डिमान्ड न'टिसआव बिनाय खाजना, सुद एबा जरिमाना",
    "Date the notice was served on you":
        "न'टिस नोंथां मोननाय तारिख",
    "The day you received it, not the date printed on it":
        "नोंथां मोननाय सान, बेयाव छापायनाय तारिख नङा",
    "Days allowed to pay":
        "होनो होनाय सान",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"लांदां दोनब्ला {_N}। न'टिसआव खम सम होब्लाल' लिर",
    "What you have paid":
        "नोंथां मा होदों",
    "Paid on":
        "होनाय तारिख",
    "Blank if nothing is paid yet":
        "दासिम जेबो होआखैब्ला लांदां दोन",
    "Blank if nothing more was paid":
        "आरो जेबो होआखैब्ला लांदां दोन",
    "Work out interest up to":
        "बे तारिख सिम सुद दिहुन",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "थानाय रांनि थाखाय: होनो सानाय सान। लांदां दोनब्ला दिनै",
    "Appeal, and counting months":
        "आपिल, आरो दान माबोरै सान खालामगोन",
    "Have you filed an appeal against this demand?":
        "नोंथां बे डिमान्डनि उल्था आपिल खालामदोंना?",
    "Interest on this demand":
        "बे डिमान्डनि सायाव सुद",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "सुद नायनो न'टिसनि रां आरो बेखौ मोननाय तारिख लिर।",
    "Understand the notice":
        "न'टिसखौ बुजि",
    "Check a 143(1) intimation":
        "143(1) नि फोरमायथिखौ नायसं",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "दरफोर ल'ड जाखिसै। बिलाइखौ फिन खेव।",
    "Enter the amount in the notice and the date it was served on you.":
        "न'टिसनि रां आरो बेखौ नोंथां मोननाय तारिख लिर।",
    "The amount can’t be below zero.":
        "रांआ लाथिनिख्रुइ खम जानो हाया।",
    "A payment can’t be below zero.":
        "होनाया लाथिनिख्रुइ खम जानो हाया।",
    "Each payment needs both an amount and the date it was paid.":
        "होनाय फ्रोमबोनि रां आरो होनाय तारिख, मोननैबो नांगौ।",
    "A payment can’t be dated before the notice was served.":
        "होनायनि तारिखआ न'टिस मोननायनि सिगांनि जानो हाया।",
    "The payments add up to more than the amount in the notice.":
        "होनायफोरनि गासैआ न'टिसनि रांनिख्रुइ बांसिन।",
    "The date to work out interest up to can’t be before the notice was served.":
        "जाय तारिख सिम सुद दिहुनगोन, बेयो न'टिस मोननायनि सिगांनि जानो हाया।",
    "As you entered":
        "नोंथां लिरनाय बादि",
    "Last date to pay, section 411(1)":
        "होनांगौ जोबथा तारिख, दफा 411(1)",
    "Paid by the last date: no interest":
        "जोबथा तारिखनि सिङाव होदों: सुद गैया",
    "Interest in all, section 411(3)":
        "गासै सुद, दफा 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>आपिल खालामदों।</b> आपिल थानाय समाव दाबनाय रांनि थाखाय एसेसिं अफिसारआ नोंथांखौ गोग्लैग्रा होनना गनायाखै थानो हायो (दफा 411(12))। बेनि असुलिआ थादो, नाथाय सुदआ थादा। आपिलाव डिमान्ड खमब्ला सुदबो खमगोन आरो बांसिन होनाया फिनगोन (दफा 411(6))।",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "बे डिमान्डआ दफा 439 नि जरिमानानि जायोब्ला, आपिलनि हुकुमनि तारिख सिम जेबो सुद लागा (दफा 411(3)(b))।",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>रेहाइ।</b> बे सुद होनायाव सैथो दुखु जायोब्ला, देरिआ नोंथांनि आखाइनि बायजोआव थाब्ला, आरो नोंथां एसेसमेन्ट आरो असुलिआव मदद होब्ला, बेखौ खमायनो एबा रेहाइ होनो आबेदन होनो हायो (दफा 411(7))।",
    "No interest on these dates.":
        "बे तारिखफोराव जेबो सुद गैया।",
    "No interest <em>on these dates</em>":
        "<em>बे तारिखफोराव</em> जेबो सुद गैया",
    "No interest on these dates": "बे तारिखफोराव जेबो सुद गैया",
    "Last date to pay":
        "होनांगौ जोबथा तारिख",
    "Interest starts":
        "सुद जागायो",
    "Paid":
        "होदों",
    "Still unpaid":
        "दासिमबो थानाय",
    "Interest":
        "सुद",
    "Total with the unpaid amount":
        "थानाय रां लोगो गासै",
    "Step":
        "खाम",
    "How":
        "माबोरै",
    "Amount":
        "रां",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "होनाय $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "सुद: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "होनांगौ जोबथा तारिख: $1। दान सान खालामनायनि राहा: $2।"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "बेयो आय खाजना आइन, 2025 नि सिङाव $1 निफ्राय मोननाय न'टिसनि थाखाय। सिगांनि न'टिसआव बे तारिखनि सिगांनि समनि थाखाय 1961 नि आइन (दफा 220) लागो।"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "होनो होनाय सानआ $1 निख्रुइ बांसिन जानो हाया (दफा 411(1))।"),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 निफ्राय $1 सान, न'टिस मोननाय सान"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 आव $1 होदों"),
    (r"^Still unpaid: " + A + r"$",
     "दासिमबो थानाय: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 आव जोबथा तारिख गलाया: सुद गैया"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 निफ्राय $2 सिम: $3 ($4)। $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>सान खालामनायनि गुबुन राहा।</b> $1 जों सुदआ $3 नि सलाव $2 जायो। आइनआ माबे दान बुङो बेखौ बुङा।"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "सुद दिहुननायनि सिगां रां फ्रोमबोखौ $1 नि गुणआव गाहायथिं खालामनाय (नियम 269(c))।"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>बांसिन सम एबा किस्ति नांगौ?</b> $1 नि सिगां एसेसिं अफिसार (Assessing Officer) आव आबेदन हो (दफा 411(5))।"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>जोबथा तारिख गलायदों।</b> थानाय रांआव दानफ्रोम $1 सुद थायो, आरो नोंथांखौ गोग्लैग्रा (in default) होनना गनायो (दफा 411(10))।"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "खाजना डिमान्डनि सायाव सुद: $2 नि न'टिसआव $1, होनांगौ जोबथा तारिख $3। TaxBachat आव दिहुननाय; बुद्धि नङा।"),
]
