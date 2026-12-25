"""Bodo page brx/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.brx.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS देरिनि सुद आरो लेट फि",
    title=f"TDS देरिनि सुद आरो लेट फि कैलकुलेटर, बड़ो रावआव | {C.SITE_NAME}",
    desc=f"TDS देरिआव खावदोंमा, खावखालिया एबा देरिआव जमा खालामदोंमा? {_R1} आरो {_R15} दाननि सुद आरो देरिआव फाइल खालामनाय स्टेटमेन्टनि "
         f"{_FEE} सानफ्रोमनि फि, आगान फ्रोमबो लोगो नाय।",
    blurb=f"TDS देरिआव खावनाय एबा जमा खालामनायाव {_R1} आरो {_R15} दाननि सुद, आरो देरिआव फाइल खालामनाय स्टेटमेन्टनि {_FEE} सानफ्रोमनि फि।",
    h1="TDS देरिनि सुद आरो लेट फि कैलकुलेटर",
    lede="हाबा होग्रा, बेपार, भारायाव TDS खावग्रा भाराथाग्रा एबा सम्पत्ति बायग्रानि थाखाय। TDS नि रां, बेखौ खावनांगौ तारिख, "
         "नोंथां माब्ला खावदों आरो माब्ला जमा खालामदों, आरो स्टेटमेन्ट माब्ला फाइल खालामदों, बेफोर लिर। देरिनि दान फ्रोमबोनि सुद आरो लेट फि नाय, हिसाबनि "
         "आगान फ्रोमबो लोगो।",
    small="1 एप्रिल 2026 निफ्राय होनांगौ TDS नि थाखाय, आय खाजना आइन, 2025 नि सिङाव, सरकारि अफिस नङै होग्रानि थाखाय। TDS नि मोनसे "
          "रां, खेबसेयाव जमा। सुदआ लिरनाय TDS रांआव, खाथि रांसिम। बेयो मोनसे हाबानि बिलाइ (worksheet): बिनाय "
          "रांखौ TRACES आव TDS नि प्रसेसिंआ थिक खालामो। " + SHORT,
    secs=[("मा लागो, आरो माब्लानिफ्राय", [
        f"TDS खावखालिया, एबा देरिआव खावदों: खावनांगौ तारिखनिफ्राय खावनाय तारिख सिम, दानफ्रोम एबा दाननि बाहागोनि {_R1} सुद "
        "(दफा 398(3)(a)(i), गोजाम 201(1A)(i))।",
        f"खावदों, नाथाय देरिआव जमा खालामदों: खावनाय तारिखनिफ्राय (जमानि जोबथा तारिखनिफ्राय नङा) जमा खालामनाय तारिख सिम, दानफ्रोम एबा दाननि "
        f"बाहागोनि {_R15} सुद (दफा 398(3)(a)(ii), गोजाम 201(1A)(ii))।",
        f"स्टेटमेन्ट देरिआव फाइल खालामदों: जोबथा तारिखनि उननि सान निफ्राय फाइल खालामनाय सान सिम सानफ्रोम {_FEE}, स्टेटमेन्टनि TDS सिम सिमा थानाय (दफा 427, गोजाम 234E)।",
        "सुदआ सादारन सुद। मोनसे TDS आव मोननै बाहागोबो लागोनो हायो। सुदखौ स्टेटमेन्ट फाइल खालामनायनि सिगां होनांगौ (दफा 398(3)(b)), "
        "आरो फिखौबो (दफा 427(2)(b))।"]),
          ("बाहायनाय जोबथा तारिखफोर", [
        "जमा, Form 138, 140, 144: उननि दाननि 7 तारिख सिम; मार्साव खावनाय TDS 30 एप्रिल सिम (आय खाजना नियम, 2026 नि नियम 218(2))।",
        "जमा आरो स्टेटमेन्ट, Form 141: खावनाय दान जोबनायनिफ्राय 30 सान सिङाव (नियम 218(3) आरो 219(5))।",
        "थाम दाननि स्टेटमेन्ट, Form 138, 140, 144: 31 जुलाइ (एप्रिलनिफ्राय जुन), 31 अक्टोबर (जुलाइनिफ्राय सेप्टेम्बर), 31 जानुवारी (अक्टोबरनिफ्राय "
        "डिसेम्बर), 31 मे (जानुवारीनिफ्राय मार्स) (नियम 219(4))।",
        "देरिआव खावब्ला जमा आरो स्टेटमेन्टनि तारिखफोरा नोंथां सैथोनाथाय खावनाय दाननिफ्राय थांगोन; जेब्लाबो खावाब्ला बै दाननिफ्राय "
        "जेराव TDS होनांगौमोन। नोंथांनि स्टेटमेन्टनि जोबथा तारिख गुबुन जादोंब्ला, जेरै बांहोनाय, बेखौ लिर।"]),
          ("दान माबोरै सान खालामो", [
        "दाननि बाहागोआ आबुं दान: दफा 398(3)(a) आव “every month or part of a month” लिरनाय दं, आरो नियम 269(b) आव “any "
        "fraction of a month shall be deemed to be a full month”।",
        "माबे दान, बेखौ आइननि सोदोबआ थिक खालामा। मोनसे बुजिनायाव समआ सुनाय गासै केलेन्डार दानखौ सान खालामो: 31 मेआव होनांगौ, "
        "1 जुनआव खावब्ला 2 दान। गुबुनआव जागायनाय तारिखनिफ्राय दान सान खालामो: 31 मेनिफ्राय 1 जुन 1 दान। बे बिलाइया केलेन्डार दान "
        "लायो, नोंथां गुबुनखौ सायखाखै सिम, आरो गुबुन बुजिनायनि फिथाइखौबो दिन्थियो। नोंथांनि एकाउन्टेन्ट एबा TRACES नि डिफल्ट सारांशजों "
        "नायसं।",
        "पूर्णांक: नियम 269(c) “payable by the assessee” सुदनि थाखाय रांखौ ₹100 नि गुणआव गाहायथिं खालामो। TDS नि प्रसेसिंआ "
        "होग्रानि सायाव बेखौ लागायो नामा, बेयो थिक नङा, बेनिखायनो बिलाइया गासै रांआव हिसाब खालामो आरो गुबुन जायोब्ला पूर्णांक खालामनाय "
        "अनजिमाखौ न'टआव दिन्थियो।",
        "स्टेटमेन्ट देरिआव फाइल खालामब्ला एसेसिं अफिसार (Assessing Officer) आ ₹10,000 निफ्राय ₹1,00,000 सिम जरिमानाबो लागायनो हायो "
        "(दफा 461, गोजाम 271H); TDS, फि आरो सुद होनानै जोबथा तारिखनि मोनसे दाननि सिङाव स्टेटमेन्ट फाइल खालामब्ला देरिनि जरिमाना "
        "गैया।",
        "1 एप्रिल 2026 नि सिगां होनांगौ TDS (होनाय एबा क्रेडिट, जेबे सिगां, 31 मार्स 2026 एबा बेनि सिगां) आव 1961 नि आइन लागो "
        "(दफा 201(1A) आरो 234E)।"])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "सुनाय केलेन्डार दानफोर", "months from the start date": "जागायनाय तारिखनिफ्राय सान खालामनाय दान",
    "calendar months": "केलेन्डार दान", "months counted from the start date": "जागायनाय तारिखनिफ्राय सान खालामनाय दान",
    "for deducting late": "देरिआव खावनायनि", "for not deducting": "खावाखैनायनि", "for depositing late": "देरिआव जमा खालामनायनि",
    "late fee": "लेट फि",
    ", the date you deducted it": " (नोंथां खावनाय सान)", ", the date you deposited it": " (नोंथां जमा खालामनाय सान)",
    ", the date of the payee’s return (398(3)(c))": " (मोनग्रानि रिटार्ननि तारिख, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS नि रां",
    "The tax that should have been deducted on this payment": "बे होनायाव जेसेबां खाजना खावनांगौमोन",
    "Date it should have been deducted": "खावनांगौ तारिख",
    "The date you paid or credited the amount, whichever came first": "नोंथां रां होनाय एबा एकाउन्टआव हरनाय सान, जेबे सिगां जादों",
    "Did you deduct it?": "नोंथां खावदोंमा?", "Yes, late": "नंगौ, देरिआव", "Yes, on time": "नंगौ, समाव", "No, not deducted": "नङा, खावखालिया",
    "Date you actually deducted it": "नोंथां सैथोनाथाय खावनाय सान", "Only if you deducted it late": "नोंथां देरिआव खावब्लाल'",
    "Date you deposited it": "नोंथां जमा खालामनाय सान", "Or the day you plan to deposit it": "एबा जमा खालामनो सानाय सान",
    "The statement": "स्टेटमेन्ट", "Statement or return": "स्टेटमेन्ट एबा रिटार्न",
    "This also sets the deposit due date": "बेनिफ्रायनो जमानि जोबथा तारिखबो थिक जायो",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: थाम दाननि स्टेटमेन्ट, थाग्राफोरनो होनाय (गोजाम 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: थाम दाननि स्टेटमेन्ट, दरमाहा (गोजाम 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: थाम दाननि स्टेटमेन्ट, थाग्रा नङै मानसिनो होनाय (गोजाम 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: चालान-आरो-स्टेटमेन्ट, मानसिनि भारा एबा सम्पत्ति बायनाय, 194M होनाय, क्रिप्टो",
    "Due date of the statement": "स्टेटमेन्टनि जोबथा तारिख",
    "Blank: worked out from the Rules for the quarter or month of deduction": "लांदां दोनब्ला खावनायनि थाम दान एबा दाननिफ्राय, नियमनि हिसाबै दिहुनो",
    "Date you filed it": "नोंथां फाइल खालामनाय सान",
    "Or the day you plan to file it. Blank: no late fee is worked out": "एबा फाइल खालामनो सानाय सान। लांदां दोनब्ला लेट फि दिहुना",
    "TDS in the whole statement": "गासै स्टेटमेन्टनि TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "फिया बेनिख्रुइ बांसिन जानो हाया। लांदां दोनब्ला सायावनि TDS रां",
    "Counting months, and the payee’s own return": "दान माबोरै सान खालामगोन, आरो मोनग्रानि गावनि रिटार्न",
    "Count part of a month as": "दाननि बाहागोखौ माबोरै सान खालामगोन",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "आइनआ “every month or part of a month” बुङो, नाथाय माबे दान बुङा। केलेन्डार दानजों बेसेबांल' एबा बांसिन जायो।",
    "Each calendar month touched": "सुनाय केलेन्डार दान फ्रोमबो", "Months from the start date": "जागायनाय तारिखनिफ्राय दान",
    "Payee filed their return on": "मोनग्राया बे सानाव रिटार्न फाइल खालामदों",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "नोंथां खावाखैब्लाल', आरो मोनग्राया रिटार्न फाइल खालामनानै बे आयखौ सान खालामदों आरो खाजना होदों, आरो एकाउन्टेन्टआ Form 149 आव बेनि सार्टिफिकेट होयो",
    "Interest and fee on this TDS": "बे TDS आव सुद आरो फि",
    "Keep a TDS ledger for the year": "गोटै बोसोरनि TDS हिसाब दोन", "Check the TDS rate and limit": "TDS नि दर आरो सिमा नाय",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "दरफोर ल'ड जाखिसै। बिलाइखौ फिन खेव।",
    "Enter the TDS amount and the date it should have been deducted.": "TDS नि रां आरो बेखौ खावनांगौ तारिख लिर।",
    "The TDS amount can’t be below zero.": "TDS नि रांआ लाथिनिख्रुइ खम जानो हाया।",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS खावनांगौ तारिख लिर: नोंथां रां होनाय एबा एकाउन्टआव हरनाय सान, जेबे सिगां जादों।",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "नोंथां सैथोनाथाय TDS खावनाय तारिख लिर, एबा “नंगौ, समाव” एबा “नङा, खावखालिया” सायख।",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "खावनाय तारिखआ खावनांगौ तारिखनि सिगां जानो हाया। सिगाङाव खावखांब्ला “नंगौ, समाव” सायख।",
    "Enter the date you deposited the TDS, or the day you plan to.": "नोंथां TDS जमा खालामनाय सान, एबा जमा खालामनो सानाय सान, लिर।",
    "The deposit date can’t be before the date you deducted the TDS.": "जमानि तारिखआ TDS खावनाय तारिखनि सिगां जानो हाया।",
    "The deposit date can’t be before the date the TDS should have been deducted.": "जमानि तारिखआ TDS खावनांगौ तारिखनि सिगां जानो हाया।",
    "No interest or fee <em>on these dates</em>": "<em>बे तारिखफोराव</em> जेबो सुद एबा फि गैया",
    "No interest or fee on these dates": "बे तारिखफोराव जेबो सुद एबा फि गैया",
    "No interest or fee on these dates.": "बे तारिखफोराव जेबो सुद एबा फि गैया।",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS खौ समाव खावदों आरो जमा खालामदों, आरो स्टेटमेन्टखौ जोबथा तारिख सिम फाइल खालामदों।",
    "TDS deducted and deposited on time.": "TDS खौ समाव खावदों आरो जमा खालामदों।",
    "Late statement fee": "देरिआव फाइल खालामनाय स्टेटमेन्टनि फि", "Days late": "बेसेबां सान देरि", "Not entered": "लिराखै",
    "Deposit was due by": "जमानि जोबथा तारिख", "Statement was due by": "स्टेटमेन्टनि जोबथा तारिख",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "स्टेटमेन्ट फाइल खालामनायनि सिगां सुद हो (दफा 398(3)(b))। लेट फि नायनो फाइल खालामनाय तारिख लिर।",
    "Should have been deducted on": "बे सानाव खावनांगौमोन", "The date of payment or credit, whichever came first": "होनाय एबा क्रेडिटनि तारिख, जेबे सिगां",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "देरिआव खावनायनि सुद, 398(3)(a)(i), गोजाम 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "खावाखैनायनि सुद, 398(3)(a)(i), गोजाम 201(1A)",
    "Deducted on time, so nothing is charged": "समाव खावदों, बेनिखायनो जेबो लागा",
    "Deposit due date": "जमानि जोबथा तारिख",
    "The 7th of the next month after you deducted it (rule 218)": "नोंथां खावनाय दाननि उननि दाननि 7 तारिख (नियम 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "TDS होनांगौ दाननि उननि दाननि 7 तारिख (नियम 218)",
    "30 April, for March after you deducted it (rule 218)": "मार्साव खावनाय TDS नि थाखाय 30 एप्रिल (नियम 218)",
    "30 April, for March after the TDS fell due (rule 218)": "मार्साव होनांगौ TDS नि थाखाय 30 एप्रिल (नियम 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "नोंथां खावनाय दान जोबनायनिफ्राय 30 सान (नियम 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "TDS होनांगौ दान जोबनायनिफ्राय 30 सान (नियम 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "देरिआव जमा खालामनायनि सुद, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "देरिआव जमा खालामनायनि सुद, 398(3)(a)(ii), गोजाम 201(1A)",
    "Nothing was deducted, so this part does not apply": "जेबो खावखालिया, बेनिखायनो बे बाहागोआ लागा",
    "Statement due date": "स्टेटमेन्टनि जोबथा तारिख",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: दान जोबनायनिफ्राय 30 सान (नियम 219(5))",
    "Late fee, section 427, old 234E": "लेट फि, दफा 427, गोजाम 234E",
    "Enter the date you filed or plan to file to work it out": "बेखौ दिहुननो फाइल खालामनाय तारिख, एबा फाइल खालामनो सानाय सान, लिर",
    "Interest and fee in all": "गासै सुद आरो फि",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "नोंथांखौ गोग्लैग्रा (in default) होनना गनायाब्लाल' 1% आ मोनग्रानि रिटार्न सिम थायो: मोनग्राया आय सान खालामदों, खाजना होदों, आरो एकाउन्टेन्टआ "
        "Form 149 आव बेनि सार्टिफिकेट होयो (दफा 398(2))।",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "आइनआ 1% खौ खाजना “is deducted” जानाय तारिख सिम लाबोयो। जेराव जेब्लाबो खावखालिया, जों जमा खालामनाय तारिख सिम सान खालामो। बे बुजिनाया "
        "थिक नङा; मोनग्राया रिटार्न फाइल खालामनानै खाजना होखांब्ला, मोनग्रानि रिटार्ननि गुबुन खोथा नाय।",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "स्टेटमेन्टनि तारिखआ TDS होनांगौ दाननिफ्राय थांगोन। नोंथांनि स्टेटमेन्ट गुबुन तारिख सिम होनांगौमोनब्ला, बेखौ लिर।",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "सुद आरो फि: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1। दान सान खालामनायनि राहा: $2।"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 आरो $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "देरिआव खावनाय, $1 दान"),
    (r"^Depositing late, " + RATE + r" a month$", "देरिआव जमा खालामनाय, $1 दान"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>जरिमानानि खावसे।</b> $1 नि मोनसे दाननिख्रुइ बांसिन उनाव फाइल खालामदों, बेनिखायनो एसेसिं अफिसार (Assessing Officer) आ $2 निफ्राय $3 सिम जरिमानाबो "
     "लागायनो हायो (दफा 461, गोजाम 271H)।"),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>देरिनि जरिमाना गैया</b>, TDS, फि आरो सुदखौ फाइल खालामनायनि सिगां होब्ला आरो नोंथां $1 सिम फाइल खालामब्ला (दफा 461(2))।"),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 निफ्राय $2$3 सिम: $4 ($5)। $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 आव जमा खालामदों, जोबथा तारिख सिम, बेनिखायनो जेबो लागा"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 आव जमा खालामदों, जोबथा तारिखनि उनाव, बेनिखायनो सुदआ खावनाय तारिख $2 निफ्राय थांगोन: $3 ($4)। $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: थाम दाननि जोबथा तारिख (नियम 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 आव फाइल खालामदों, जोबथा तारिख सिम, बेनिखायनो फि गैया"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 निफ्राय $2 सिम: $3 × $4 = $5, खावनो हानाय खाजना $6 सिम सिमा थानाय"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 निफ्राय $2 सिम: $3 × $4 = $5, $6 नि सिमानि सिङाव"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>सान खालामनायनि गुबुन राहा।</b> $1 जों सुदआ $3 नि सलाव $2 जायो ($4), गासै $5। आइनआ माबे दान बुङो बेखौ बुङा।"),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 आव $1, $4 आव $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 आव $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "TDS खौ गिबियाव $1 सिम गाहायथिं पूर्णांक खालामब्ला (नियम 269(c); TDS नि सुदनि थाखाय थिक नङा), सुदआ $2 जायो।"),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "जमा आरो स्टेटमेन्टनि तारिखफोरा $1 निफ्राय थांगोन, नोंथां खावनाय दान। बै होनायनि स्टेटमेन्ट गुबुन तारिख सिम होनांगौमोनब्ला, बेखौ लिर।"),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "गासै स्टेटमेन्टनि TDS आ बे TDS निख्रुइ खम जानो हाया, बेनिखायनो सिमाया $1।"),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "बेयो आय खाजना आइन, 2025 नि सिङाव $1 निफ्राय होनांगौ TDS नि थाखाय। जेराव होनाय एबा क्रेडिट 31 मार्स 2026 एबा बेनि सिगां जादों, बेयाव 1961 नि आइन लागो (दफा 201(1A) आरो 234E)।"),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS देरिनि सुद आरो फि: $1 (देरिआव खावनायनि $2, देरिआव जमा खालामनायनि $3, लेट फि $4)। TaxBachat आव दिहुननाय; बुद्धि नङा।"),
]
