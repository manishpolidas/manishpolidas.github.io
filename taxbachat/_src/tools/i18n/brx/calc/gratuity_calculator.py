"""Bodo page brx/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.brx.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "नोंथांनि हाबा होग्राया TDS गुबुन रोखोमै खावनो हायो।"

PAGE = dict(
    name="ग्रेच्युइटि कैलकुलेटर",
    title=f"ग्रेच्युइटि कैलकुलेटर बड़ो रावआव, {Y} | {C.SITE_NAME}",
    desc="हाबा जागायनाय तारिख, जोबथा हाबानि सान आरो दरमाहा लिर: नोंथांनि ग्रेच्युइटि बेसेबां जायो, बेनिफ्राय बेसेबां खाजना-गैयि आरो बाकियाव बेसेबां खाजना लागोन।",
    blurb="हाबा नागारब्ला मोननाय ग्रेच्युइटि, बेनि खाजना-गैयि बाहागो आरो बाकियाव खाजना।",
    h1="ग्रेच्युइटि कैलकुलेटर",
    lede="हाबा जागायनाय तारिख, जोबथा हाबानि सान आरो दरमाहा लिर, आरो नाय नोंथांनि ग्रेच्युइटि बेसेबां जानांगौ, नोंथां बेनि हकदार जादों "
         "नामा, बेनिफ्राय बेसेबां खाजना-गैयि आरो बाकियाव बेसेबां खाजना लागोन।",
    small=f"खाजनाया {Y} नि, आरो ग्रेच्युइटिनि खाजना गोनां बाहागोखौ नोंथांनि लिरनाय दरमाहानि सायाव दरमाहा होनना दाजाबनाय जादों। खाजना-गैयि सिमाया बेसिक दरमाहा आरो "
          "महार्घ भाता (DA) निफ्राय जायो। आइनि रांआ लेबार क'ड (labour codes) नि बानिनिफ्राय जायो, जाय बांसिन जानो हायो। " + SHORT,
    secs=[("ग्रेच्युइटि माबोरै दिहुनो", [
        "हाबा जागायनाय तारिखनिफ्राय जोबथा हाबानि सान सिमनि हाबा सान खालाम। मोनद' दाननिख्रुइ बांसिन आबुं नङै बोसोरखौ आबुं बोसोर होनना गनायो; मोनद' दान एबा खमखौ नागारो।",
        "जोबथा दाननि बानि: बेसिक दरमाहा आरो महार्घ भाता (DA)। लेबार क'डआव, बाकि भाताफोरा (HRA, स्पेसियेल भाता बादि) गासै दरमाहानि खावसेनिख्रुइ "
        "बांसिन जायोब्ला, बांसिन बाहागोखौ बानियाव फिन दाजाबो, जाहाते बानिया गासै दरमाहानि 50% निख्रुइ खम जाया।",
        "फर्मुला: बोसोरफ्रोमनि थाखाय 15 साननि बानि, बेनि ओंथि दाननि बानि × 15 ÷ 26 × हाबानि बोसोर। 26 आ दाननि हाबानि सान।",
        "आइनि गासैनिख्रुइ बांसिन सिमा ₹20 लाख। हाबा होग्राया गावनि गोसोजों बांसिन होनो हायो, नाथाय गोटै करियाराव ₹20 लाखनिख्रुइ बांसिनआव खाजना रेहाइ गैया।"]),
          ("सोर हकदार", [
        "गोबां मानसिनि थाखाय सारि सारि मोनबा बोसोरनि हाबा, नोंथां इस्तफा होब्ला, रिटायार जाब्ला एबा हाबानिफ्राय होखारब्ला।",
        "थिक खालामनाय समनि (fixed-term) हाबाग्राफोरा मोनसे बोसोरनि उनाव हकदार: सोसियेल सिकुरिटि क'ड, 2020 (21 नभेम्बर 2025 निफ्राय लागोनाय) बिसोरनो मावनाय हाबानि अनुपातआव ग्रेच्युइटि होयो।",
        "थैनाय एबा दिभ्याङ्ग जानायाव गासैनिख्रुइ खम हाबानि सम नांगौ नङा: ग्रेच्युइटि नोंथां एबा नोंथांनि नमिनि (nominee) आ मोनो।",
        "गोख्रों गाज्रि हाबानि थाखाय होखारब्ला ग्रेच्युइटि खमनो एबा हाबथानो हायो। बेयो आइनि सोंथि; मोनसे उकिलनिफ्राय सों।"]),
          ("खाजना माबोरै लागो", [
        "सरकारि हाबाग्रा: गासै ग्रेच्युइटि खाजना-गैयि।",
        "ग्रेच्युइटि आइननि सिङाव फैनाय प्राइभेट हाबा होग्रा: बे थामनि गेजेराव गासैनिख्रुइ खमआ खाजना-गैयि: ₹20 लाख (गोटै करियाराव), 15 ÷ 26 × जोबथा दाननि बेसिक दरमाहा आरो DA × बोसोर, आरो नोंथांनि मोननाय।",
        "आइननि बायजोनि प्राइभेट हाबा होग्रा: ₹20 लाख, जोबथा 10 दाननि गड' बेसिक दरमाहा आरो DA नि खावसे × आबुं खालामनाय बोसोर, आरो मोननाय, बेफोरनि गेजेराव गासैनिख्रुइ खम।",
        "खाजना-गैयि बाहागोआ आय खाजना आइन, 2025 नि दफा 19 (गोजाम दफा 10(10)) आव मोननै बेबस्थायावबो दरमाहानिफ्राय खमो। बाकिया नोंथांनि स्लेबनि दरजों दरमाहा बादि खाजना गोनां। "
        "हाबायाव थानाय समाव मोननाय ग्रेच्युइटि गासैबो खाजना गोनां।"])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "नोंथांनि हाबा",
    "Who is your employer": "नोंथांनि हाबा होग्रा सोर",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "दकान, कारखाना, खनि, बागान, जाहाजघाट, रेलवे आरो 10 एबा बांसिन हाबाग्रा दंनाय गोबां अनस्था बेनि सिङाव दं। थिक मिथियाब्ला गिबि राहाखौ सायख।",
    "A private employer covered by the gratuity law": "ग्रेच्युइटि आइननि सिङाव फैनाय प्राइभेट हाबा होग्रा",
    "A private employer not covered by it": "बे आइननि बायजोनि प्राइभेट हाबा होग्रा",
    "Government (central, state or local body)": "सरकारि (केन्द्र, राइज' एबा लक'ल अनस्था)",
    "How your service ends": "नोंथांनि हाबा माबोरै जोबो",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "नोंथां दासिमबो हाबायाव थाब्ला, “नोंथां सैथोनाथाय बेसेबां मोनदों” नि गाहायाव मोननाय ग्रेच्युइटिल' लिरनांगौ।",
    "Resignation, retirement or termination": "इस्तफा, रिटायारमेन्ट एबा हाबानिफ्राय होखारनाय",
    "A fixed-term contract ends": "थिक खालामनाय समनि (fixed-term) गावजानाय जोबनाय",
    "Death or disablement": "थैनाय एबा दिभ्याङ्ग जानाय",
    "Still working (paid during the job)": "दासिमबो हाबायाव (हाबानि समाव मोननाय)",
    "Date you joined": "हाबा जागायनाय तारिख",
    "Your last working day": "नोंथांनि जोबथा हाबानि सान",
    "The gratuity runs to the end of this day": "ग्रेच्युइटिखौ बे साननि जोबनाय सिम सान खालामो",
    "Your pay each month": "नोंथांनि दाननि दरमाहा",
    "Per month, in the last month you were paid": "दाननि, जोबथा दरमाहा मोननाय दाननि",
    "Dearness allowance": "महार्घ भाता (DA)",
    "Per month, if your pay has it": "दाननि, नोंथांनि दरमाहायाव दंब्ला",
    "Total monthly pay, all allowances included": "दाननि गासै दरमाहा, गासै भाता लोगो",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "बेसिक दरमाहा, DA, HRA, स्पेसियेल भाता, हाबा होग्रानि PF आरो बाकि गासैबो, जायखिजाया डिडाकसननि सिगां। गाहायनि 50% आइननि थाखाय।",
    "Apply the 50% rule of the labour codes": "लेबार क'ड (labour codes) नि 50% आइन लागाय",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "क'डफोराव ग्रेच्युइटि दिहुननाय समाव बेसिक दरमाहा आरो DA आ नोंथांनि गासै दरमाहानि खमैबो खावसे जानांगौ। बेसिक दरमाहा आरो DA ल' लानो चिनखौ होखार।",
    "Average monthly basic and DA of the last 10 months": "जोबथा 10 दाननि गड' दाननि बेसिक दरमाहा आरो DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "आइननि बायजोनि हाबा होग्राफोरनि थाखायल'। बे दाननि बेसिक दरमाहा आरो DA लानो लांदां दोन।",
    "What you actually received, and earlier gratuity": "नोंथां सैथोनाथाय बेसेबां मोनदों, आरो सिगांनि ग्रेच्युइटि",
    "Gratuity your employer paid or offered": "हाबा होग्राया होनाय एबा होनो सानाय ग्रेच्युइटि",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "बेयाव दिहुननाय रां लानो लांदां दोन। सरकारि हाबाग्राफोरा बेखौ लिरनांगौल'।",
    "Gratuity already treated as tax-free earlier in your career": "करियाराव सिगाङाव खाजना-गैयि होनना गनायखांनाय ग्रेच्युइटि",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "सिगांनि हाबा होग्राफोरनिफ्राय। ₹20 लाखनि सिमाया गोटै करियारनि थाखाय।",
    "Your tax this year": "बे बोसोराव नोंथांनि खाजना",
    "Your other salary this year": "बे बोसोराव नोंथांनि बाकि दरमाहा",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "बे खाजना बोसोराव गासै हाबा होग्रानिफ्राय गासै दरमाहा, स्टेन्डार्ड डिडाकसननि सिगां, ग्रेच्युइटिखौ बादे। नोंथां हाबा मावखांनाय दाननि दरमाहाबो दाजाब।",
    "Over 60 or 80 changes the old regime only": "60 एबा 80 निख्रुइ बांसिन बैसोआ गोजाम बेबस्थानि खाजनाखौल' सोलायो",
    "Other income and deductions": "गुबुन आय आरो डिडाकसनफोर",
    "Interest, rent after 30%, and so on": "सुद, 30% खमनायनि उनाव भारा, बादि",
    "Deductions in the old regime": "गोजाम बेबस्थायाव डिडाकसनफोर",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D आरो गुबुनफोर; गोदान बेबस्थायाव बेफोरखौ सान खालामाखै",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D आरो गुबुनफोर (दासिम दफा 123 निफ्राय 154); गोदान बेबस्थायाव बेफोरखौ सान खालामाखै",  # R62 section numbers: add-only
    "Work out your full and final settlement": "नोंथांनि फुल एन्ड फाइनेल सेटलमेन्ट (हाबा नागारब्ला जोबथा हिसाब) दिहुन",
    "Leave encashment calculator": "छुटि नगद खालामनाय (leave encashment) कैलकुलेटर",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "ग्रेच्युइटि नायनो हाबा जागायनाय तारिख आरो जोबथा सान लिर।",
    "Enter the date you joined and your last working day.": "हाबा जागायनाय तारिख आरो जोबथा हाबानि सान लिर।",
    "Now enter your last working day to see your gratuity.": "दासिम ग्रेच्युइटि नायनो नोंथांनि जोबथा हाबानि सान लिर।",
    "Your last working day must be on or after the day you joined.": "जोबथा हाबानि साना हाबा जागायनाय सान एबा बेनि उनावनि जानांगौ।",
    "Enter your monthly basic pay.": "नोंथांनि दाननि बेसिक दरमाहा लिर।",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "हाबानि समाव मोननाय ग्रेच्युइटिखौ “नोंथां सैथोनाथाय बेसेबां मोनदों” नि गाहायाव लिर।",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "नोंथांनि मोननाय ग्रेच्युइटि लिर। सरकारि ग्रेच्युइटिखौ नोंथांनि सार्भिस आइनआ थिक खालामो, बेनिखायनो बे बिलाइया बेखौ दिहुनो हाया।",
    "Gratuity paid": "मोननाय ग्रेच्युइटि", "Gratuity received": "मोननाय ग्रेच्युइटि",
    "Tax-free": "खाजना-गैयि", "Taxable": "खाजना गोनां", "Extra tax this year": "बे बोसोरनि गुबुन खाजना", "You keep": "नोंथांनि आखायाव",
    "Your service": "नोंथांनि हाबानि सम", "Years counted": "सान खालामनाय बोसोर",
    "A part year over six months counts as a full year": "मोनद' दाननिख्रुइ बांसिन आबुं नङै बोसोरखौ आबुं बोसोर होनना गनायो",
    "Completed years only": "आबुं खालामनाय बोसोरल'",
    "Monthly wages": "दाननि बानि (wages)", "Average monthly salary": "गड' दाननि दरमाहा",
    "Last 10 months’ basic and DA": "जोबथा 10 दाननि बेसिक दरमाहा आरो DA",
    "Gratuity by the formula": "फर्मुलानिफ्राय ग्रेच्युइटि",
    "Ceiling": "गासैनिख्रुइ बांसिन सिमा", "The legal ceiling is ₹20 lakh": "आइनि गासैनिख्रुइ बांसिन सिमा ₹20 लाख",
    "You have not qualified yet": "नोंथां दासिम हकदार जाखाङा",
    "As above": "सायावनि बादि", "The amount you entered": "नोंथांनि लिरनाय रां", "As you entered it": "नोंथांनि लिरनाय बादि",
    "Limit for tax-free": "खाजना-गैयिनि सिमा", "₹20 lakh over your career": "गोटै करियाराव ₹20 लाख",
    "Tax-free formula amount": "खाजना-गैयि फर्मुलानि रां",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × बेसिक दरमाहा आरो DA × बोसोर",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × गड' दरमाहा × आबुं खालामनाय बोसोर",
    "Tax-free part": "खाजना-गैयि बाहागो",
    "The least of the limit, the formula amount and the amount paid": "सिमा, फर्मुलानि रां आरो मोननाय रांनि गेजेराव गासैनिख्रुइ खम",
    "Taxable part": "खाजना गोनां बाहागो", "Added to your salary": "नोंथांनि दरमाहायाव दाजाबो",
    "Extra tax": "गुबुन खाजना",
    "Tax with the gratuity less tax without it, cess included": "ग्रेच्युइटि लोगो खाजना बिखावनानै बेनि गैयि खाजना, सेस (cess) लोगो",
    "Your gratuity": "नोंथांनि ग्रेच्युइटि", "Tax-free part plus taxable part": "खाजना-गैयि बाहागो दाजाब खाजना गोनां बाहागो",
    "No gratuity is due yet": "दासिम जेबो ग्रेच्युइटि होनांगौ नङा",
    "Government employees pay no tax on gratuity, under both regimes.": "सरकारि हाबाग्राफोरा ग्रेच्युइटियाव जेबो बेबस्थायाव खाजना होआ।",
    "Tax on it": "बेयाव खाजना", "All of it for government staff": "सरकारि हाबाग्राफोरनि थाखाय गासैबो",
    "None while you are still in the job": "हाबानि समाव जेबो नङा", "All of it, added to your salary": "गासैबो, नोंथांनि दरमाहायाव दाजाबो",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“हाबानि समाव मोननाय ग्रेच्युइटियाव खाजना लागो।” बेनिखायनो गासै रांआव दरमाहा बादि खाजना लागो।",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>दासिमबो हाबायाव।</b> मोनबा बोसोरनि हाबानि सर्त, 15 साननि फर्मुला आरो ₹20 लाखनि सिमाया हाबा नागारब्ला मोननाय ग्रेच्युइटियाव लागो, बेनिखायनो बेयाव बेफोरखौ बाहायाखै।",
    "Still in the job.": "दासिमबो हाबायाव।",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "मोनबा बोसोरनि हाबानि सर्त, 15 साननि फर्मुला आरो ₹20 लाखनि सिमाया हाबा नागारब्ला मोननाय ग्रेच्युइटियाव लागो, बेनिखायनो बेयाव बेफोरखौ बाहायाखै।",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>थिक खालामनाय समनि गावजानाय।</b> सोसियेल सिकुरिटि क'डआव ग्रेच्युइटि मोनसे बोसोरनि उनाव होनांगौ, नोंथांनि हाबानि अनुपातआव।",
    "Fixed-term contract.": "थिक खालामनाय समनि गावजानाय।",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "सोसियेल सिकुरिटि क'डआव ग्रेच्युइटि मोनसे बोसोरनि उनाव होनांगौ, नोंथांनि हाबानि अनुपातआव।",
    "The 50% rule.": "50% आइन।", "Ceiling.": "गासैनिख्रुइ बांसिन सिमा।",
    "less than a day": "मोनसे साननिख्रुइ खम",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 बोसोर"),
    (r"^(\d+) days?$", "$1 सान"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 निफ्राय $2 सिम, जोबथा सान लोगो"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "दाननि बानि × 15 ÷ 26 × $1 बोसोर"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "गड' दाननि दरमाहा × 15 ÷ 30 × $1 आबुं खालामनाय बोसोर"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "बेसिक दरमाहा आरो DA $1 नोंथांनि गासै दरमाहानि खावसेनिख्रुइ खम, बेनिखायनो बानिया $2 नि 50%"),
    (r"^You need (\d+) years of service for this kind of exit$", "बेबादि हाबा जोबब्ला $1 बोसोरनि हाबा नांगौ"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "गोटै करियाराव ₹20 लाख, बिखावनानै सिगाङाव बाहायनाय $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "नोंथांनि ग्रेच्युइटि: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "बे ग्रेच्युइटिनि गासै $1$2$3 आव खाजना लागोन"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "नोंथांनि $1$2$3 नि ग्रेच्युइटि गासैबो खाजना-गैयि"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "हाबानि समाव मोननाय ग्रेच्युइटिनि जेबो बाहागो खाजना-गैयि नङा। बेयो नोंथांनि दरमाहायाव दाजाबो, आरो बेयाव मोटामुटि $1 खाजना लागो।"),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 खाजना-गैयि आरो $2 आव खाजना लागोन, मोटामुटि $3। सान खालामनाय हाबानि सम: $4।"),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "गासैबो खाजना-गैयि। सान खालामनाय हाबानि सम: $1।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "नोंथांनि हाबानि समआ $1, आरो बेबादि हाबा जोबब्ला $2 बोसोर नांगौ। जोबथा सान सिम फर्मुलाजों $3 जागोमोन। नोंथां खाथियाव दं; HR निफ्राय सों बिसोरा नोंथांनि हाबाखौ मोनबा बोसोर होनना गनायो नामा।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "नोंथांनि हाबानि समआ $1, आरो बेबादि हाबा जोबब्ला $2 बोसोर नांगौ। जोबथा सान सिम फर्मुलाजों $3 जागोमोन।"),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "खाजनाया खाजना गोनां बाहागो लोगो आरो बेनि गैयि नोंथांनि $1 नि खाजनानि फारागो, $2 बेबस्थानि दरजों। " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "खाजनाया बेनि लोगो आरो बेनि गैयि नोंथांनि $1 नि खाजनानि फारागो, $2 बेबस्थानि दरजों। " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% आइन।</b> नोंथांनि बेसिक दरमाहा आरो DA गासै दरमाहानि खावसेनिख्रुइ खम, बेनिखायनो लेबार क'डफोरा नोंथांनि बानिखौ बांहोनानै $1 खालामो। "
     "खाजना-गैयि बाहागोखौ जेरैबादिबो बेसिक दरमाहा आरो DA ($2) निफ्राय ल' सान खालामो, बेनिखायनो ग्रेच्युइटिनि $3 खाजना गोनां।"),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "नोंथांनि बेसिक दरमाहा आरो DA गासै दरमाहानि खावसेनिख्रुइ खम, बेनिखायनो लेबार क'डफोरा नोंथांनि बानिखौ बांहोनानै $1 खालामो। "
     "खाजना-गैयि बाहागोखौ जेरैबादिबो बेसिक दरमाहा आरो DA ($2) निफ्राय ल' सान खालामो, बेनिखायनो ग्रेच्युइटिनि $3 खाजना गोनां।"),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>गासैनिख्रुइ बांसिन सिमा।</b> फर्मुलाजों $1 जायो, नाथाय आइनआव ग्रेच्युइटि ₹20 लाख सिम सिमा थानाय। हाबा होग्राया बेनिख्रुइ बांसिन होनायआ बिनि गोसो, आरो बेयाव खाजना लागो।"),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "फर्मुलाजों $1 जायो, नाथाय आइनआव ग्रेच्युइटि ₹20 लाख सिम सिमा थानाय। हाबा होग्राया बेनिख्रुइ बांसिन होनायआ बिनि गोसो, आरो बेयाव खाजना लागो।"),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "आंनि ग्रेच्युइटि $1 जायो, बेनिफ्राय $2 खाजना-गैयि।"),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "हाबानि समाव मोननाय आंनि ग्रेच्युइटि $1, गासैबो खाजना गोनां।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>मोनसे बोसोरनिख्रुइ खमनि खोथाया थि जायाखै।</b> थिक खालामनाय समा जोबोब्ला धारा 53 आ बा बोसोरनि सर्तखौ बोखारो आरो मोनसे बोसोरनि खमैबो सीमा बुङा। नाथाय सरकारि प्रेस नटफोरा बुङो दि ग्रेच्युइटिया “मोनसे बोसोरनि लगातार हाबानि उनाव” जागायो। हाबा होग्राया नङा बुंनो हायो; जाहोनखौ लिरनानै हो होन।",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "बेयो जोबथा तारिखसिम सोलिनाय लिरनाय गावजानायनि थाखाय। नोंथाङा सिगाङाव इस्तफा होबाय जाब्ला, बा बोसोरनि सर्ता तेवबो गोनांनो हायो।",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "आबुं नङै बोसोरखौ माबोरै साननो नांगौ, बेखौ क'डआ रोखायै बुङा, बेनिखायनो बेखौ आन्दाज होनना हमदो। बे बिलाइआव दिन्थिनाय खाजनाया गाहाइ फिथायनि सायाव, बे अनजिमानि सायाव नङा।",
    "Contract ended, death, still working, government job":
        "गावजानाय जोबबाय, थैनाय, दासिमबो हाबायाव, सरकारि हाबा",
    "DA and total pay. Can raise your gratuity":
        "DA आरो गासै दरमाहा। बेनिफ्राय नोंथांनि ग्रेच्युइटि बांनो हायो",
    "Salary, regime and age":
        "दरमाहा, बेबस्था आरो बैसो",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "मोनसे बोसोरनिख्रुइ खमनि खोथाया थि जायाखै। थिक खालामनाय समा जोबोब्ला धारा 53 आ बा बोसोरनि सर्तखौ बोखारो आरो मोनसे बोसोरनि खमैबो सीमा बुङा। नाथाय सरकारि प्रेस नटफोरा बुङो दि ग्रेच्युइटिया “मोनसे बोसोरनि लगातार हाबानि उनाव” जागायो। हाबा होग्राया नङा बुंनो हायो; जाहोनखौ लिरनानै हो होन।",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "हाबानि थि सम बादियै: एसेबां $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "सोसियेल सिकुरिटि क'ड, 2020 आ बुङो दि थिक खालामनाय समनि गावजानायनि ग्रेच्युइटिखौ “अनुपातनि बिथायै” होनाय जायो: नोंथाङा जेसेबां सम हाबा मावदों, बेनि अनुपातआव। थि $1 सानोब्ला: $2 × 15 ÷ 26 × $3 बोसोर = $4$5।"),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "हाबाग्राया थैबाय जाब्ला, सोसियेल सिकुरिटि क'ड, 2020 आ बुङो दि ग्रेच्युइटिखौ “अनुपातनि बिथायै” होनाय जायो: जेसेबां सम हाबा मावदों, बेनि अनुपातआव। देहा हायै जानायनि थाखाय बेयो बेबादि बुङा। थि $1 सानोब्ला: $2 × 15 ÷ 26 × $3 बोसोर = $4$5।"),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", जाय $1 नि बांसिनथार सीमानि सिङाव लाखिबाय"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "बे बिलाइनि गाहाइ फिथाया $1 दिन्थियो, मानोना बेयो आबुं बोसोरखौल' सानो।"),
]
