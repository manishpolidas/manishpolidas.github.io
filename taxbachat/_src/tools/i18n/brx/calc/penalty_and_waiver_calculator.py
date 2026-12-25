"""Bodo page brx/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/penalty_waiver.py (the form; the rates in RULE, read here too) and static/t/penalty-waiver.js.
Written in round 64 with the English page; every figure comes from RULE or through $n."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.penalty_waiver import RULE

_pc = lambda x: f"{round(x * 100)}%"
p50, p200, p100, p120 = _pc(RULE["under"]), _pc(RULE["mis"]), _pc(RULE["lieu"]), _pc(RULE["lieu_g"])
ty = C.TAX_YEAR

PAGE = dict(
    name=f'जरिमाना आरो बेनि निमाहा',
    title=f'आयखौ खमसि एबा गोरोन्थि गैयै दिन्थिनायनि जरिमाना आरो बेनि निमाहा, मोननैबो आइनाव' + ' | ' + C.SITE_NAME,
    desc=f'बिजिरनाय हुकुमाव आय बांदों? खमसि एबा गोरोन्थि गैयै आय दिन्थिनायनि जरिमाना बेसेबां, निमाहानि लामा खेवनाय दं नामा, बेनि खरच आरो आबेदननि जोबथा तारिख नाय।',
    blurb=f'आयखौ खमसि एबा गोरोन्थि गैयै दिन्थिनायनि जरिमाना, आरो आपिलनि सोलायाव खाजना होनानै बेनि निमाहा, मोननैबो आइनाव।',
    h1=f'जरिमाना आरो बेनि निमाहा',
    lede=f'बिजिरनाय हुकुमा नोंथांनि आयखौ बांहोदों आरो जरिमानानि नटिस फैनो हायो। नोंथांनि रिटार्न आरो हुकुमनि अनजिमाफोर लिर: खमसि एबा गोरोन्थि गैयि आयनि जरिमाना, निमाहानि लामा खेवनाय दं नामा, बेयाव बेसेबां लागोन आरो आबेदननि जोबथा तारिख।',
    small=f'गोजौ सिमांथाव गैयि थानाय मानसिनि थाखाय, स्लेब दाननि आयाव (दफा 195 नि आय गावनि दानाव)। जरिमानाखौ गासै फारागनि सायाव हिसाब खालामनाय जादों; बेसेबां आय खमसि दिन्थिनाय जादों, बेखौ हुकुमा थिरो। सुद हिसाब खालामनाय जायाखै।' + ' ' + SHORT,
    secs=[
        (f'बेखौ माबोरै हिसाब खालामो', [
            f'बिजिरनायाव रिटार्ननिख्रुइ बांसिन आय मोनब्ला बे फारागआनो खमसि दिन्थिनाय आय। जरिमाना बेनि सायाव खाजनानि {p50}, आरो गोरोन्थि गैयि फोरमायथि (misreporting) जाब्ला {p200}: थाथि दोबनाय, बिसान एबा मोननाय लिरथाखालिया, फटका लिरनाय, फोरमाण गैयि खरच, आरो खाजना बोसोर 2026-27 निफ्राय रिटार्नाव गैयि दफा 195 नि आय (आय खाजना आइन, 2025 नि दफा 439; सिगाङाव 1961 आइननि दफा 270A)।',
            f'जरिमानानि सोलायाव नोंथाङा बिजिरग्रा अफिसारआव आबेदन होनो हायो, जुदि हुकुमनि खाजना आरो सुदखौ नायगिरनाय नटिसनि तारिखसिम होयो आरो आपिल खालामा। गोरोन्थि गैयि फोरमायथिनि गोजाम-गोसोआव जरिमानानि सोलायाव खमसि दिन्थिनाय आयनि खाजनानि {p100} गोबां आय खाजनाबो होनांगौ (दफा 195 नि आयाव {p120})। धन आइन, 2026 आ बे लामाखौ गोरोन्थि गैयि फोरमायथिनि थाखायबो खेवदों: 2025 आइननि दफा 440, आरो 1961 आइननि दफा 270AA।',
            f'जाय दानाव हुकुम मोनदों बे दाना जोबनायनि उनाव मोनसे दाननि गेजेराव आबेदन होनांगौ। आबेदन मोननाय दाना जोबनायनि उनाव मोनथाम दाननि गेजेराव अफिसारा थिख्खो लायो।',
        ]),
        (f'थिख्खो लानायनि सिगां', [
            f'निमाहानि लामा लानाय मानेआ आपिलखौ नागारनाय। जुदि आयखौ थाथि एबा आइन बादि गोरोन्थि गैयै दाजाबनाय जादों, अब्ला रैखा खालामनाय जरिमानानिख्रुइ आपिला बांसिन मोजां जानो हायो। मोनसे चार्टार्ड एकाउन्टेन्ट एबा खाजना उकिलजों लोगोसे हुकुमखौ फरा।',
            f'बाहागो XXII नि सिङाव बिचार (prosecution) नि खामानि जागायजेनाय जाखांब्ला निमाहा मोनथाया (दफा 440(4); 1961 आइनाव दफा 270AA(3A))।',
            f'आबेदन नाराज जाब्ला बेयाव लागोनाय सम आपिलनि समसिमाआव साननाय जाया (दफा 358(4))।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'हुकुम',
    'Tax year of the order':
        'हुकुमनि खाजना बोसोर',
    'What the order says':
        'हुकुमाव मा बुंनाय जादों',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'गोरोन्थि गैयि फोरमायथि (misreporting) आ दफा 439(11) नि गोजाम-गोसोफोरनि मोनसे, बादिब्ला थाथि दोबनाय एबा लेखा बहियाव फटका लिरनाय।',
    'Under-reporting':
        'खमसि आय दिन्थिनाय',
    'Misreporting':
        'गोरोन्थि गैयि फोरमायथि होनाय',
    'Unexplained income (section 195)':
        'गुदि गैयि आय (दफा 195)',
    'Date you received the order':
        'हुकुम मोननाय तारिख',
    'The assessment or reassessment order with its demand notice':
        'बिजिरनाय एबा फिन बिजिरनाय हुकुम, नायगिरनाय नटिसजों',
    'Tax and interest in the order':
        'हुकुमनि खाजना आरो सुद',
    'Paid in time, or still in time':
        'समाव होदों, एबा दासिमबो सम दं',
    'Not paid in time':
        'समाव होआखै',
    'Appeal against the order':
        'हुकुमनि बिरुदाव आपिल',
    'No appeal':
        'आपिल खालामाखै',
    'Appeal filed':
        'आपिल खालामदों',
    'Income':
        'आय',
    'Did you file a return?':
        'नोंथाङा रिटार्न फाइल खालामदोंमोना?',
    'Answer No also if you filed only after a reassessment notice.':
        'जुदि रिटार्नखौ फिन बिजिरनाय नटिसनि उनावलासो फाइल खालामदों, अब्लाबो नङा सायख।',
    'Income in your return':
        'नोंथांनि रिटार्नाव आय',
    'Total income as processed, in the intimation':
        'फोरमायनायाव (intimation) प्रसेस खालामनाय गासै आय',
    'Income in the order':
        'हुकुमाव आय',
    'Total income assessed or reassessed':
        'बिजिरनाय एबा फिन बिजिरनाय गासै आय',
    'Tax regime':
        'खाजना राहा',
    'Penalty and waiver':
        'जरिमाना आरो निमाहा',
    'Enter the income in the order to see the penalty.':
        'जरिमाना नायनो हुकुमाव आयखौ लिर।',
    'No under-reported income on these figures':
        'बे अनजिमाफोराव खमसि दिन्थिनाय आय गैया',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'हुकुमनि आया नोंथांनि रिटार्ननि आयनिख्रुइ बांसिन नङा (रिटार्न गैयाब्ला गुबुन रेहाइ सिमानिख्रुइ)।',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'बेयो फोरमायथि, बुद्धि नङा। खाजना होनानै आबेदन होनो नामा आपिल खालामनो, बेयो हुकुमनि मोजां-गाज्रियाव नेथायो: मोनसे चार्टार्ड एकाउन्टेन्ट एबा खाजना उकिला नोंथांजों लोगोसे बेखौ फरानो हायो।',
    'An appeal has been filed; the waiver needs no appeal.':
        'आपिल खालामजाबाय; निमाहानि थाखाय आपिल गैयै थानांगौ।',
    'The tax and interest were not paid in time.':
        'खाजना आरो सुदखौ समाव होआखै।',
    'Enter the date you received the order to see the last day to apply.':
        'आबेदननि जोबथा तारिख नायनो हुकुम मोननाय तारिखखौ लिर।',
    'Under-reported income':
        'खमसि दिन्थिनाय आय',
    'Tax on under-reported income':
        'खमसि दिन्थिनाय आयनि खाजना',
    'Additional income-tax in lieu':
        'जरिमानानि सोलायाव गोबां आय खाजना',
    'Saved by the waiver route':
        'निमाहानि लामायाव रैखा',
    'Last day to apply':
        'आबेदननि जोबथा तारिख',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'बे अनजिमाफोरा अनजिमा; थार रांखौ जरिमाना हुकुम आरो नायगिरनाय नटिसआ थिरो।',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'दफा 440, धन आइन, 2026 आ सोलायनाय बादि: खाजना आरो सुदखौ नायगिरनाय नटिसनि तारिखसिम हो, जरिमानानि सोलायाव गोबां आय खाजना थायोब्ला बेखौबो बेनो समाव हो, आपिल खालामनो नाङा, आरो हुकुम मोननाय दाना जोबनायनि उनाव मोनसे दाननि गेजेराव आबेदन हो।',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'बेयो दफा 270(10) नि बिजिरनाय एबा दफा 279 नि फिन बिजिरनायाव खामानि मावो। दफा 271 नि गेजेर बिसारनाय (best judgment) बिजिरनायनि मुं बेयाव गैया।',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'बेयो दफा 143(3) नि बिजिरनाय एबा दफा 147 नि फिन बिजिरनायाव खामानि मावो। दफा 144 नि गेजेर बिसारनाय (best judgment) बिजिरनायनि मुं बेयाव गैया।',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'दफा-खन्थि (g) आ 2025 आइनावलासो दं, बेनिखायनो 1961 आइननि बोसोरनि थाखाय बेखौ गोरोन्थि गैयि फोरमायथिनि गोजाम-गोसो महरै हिसाब खालामनाय जादों।',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'बाहागो XXII नि सिङाव बिचारनि खामानि जागायजेनाय जाखांब्ला निमाहा मोनथाया (दफा 440(4); 1961 आइनाव दफा 270AA(3A))।',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'खमसि दिन्थिनाय आयनि खाजना दफा 439(12) बादि: रिटार्ननि आय आरो खमसि दिन्थिनाय आय गलायनानै खाजना, होखारना रिटार्ननि आयनि खाजना; रिटार्न गैयाब्ला रिटार्ननि आयनि जायगाआव गुबुन रेहाइ सिमा। बोसोरनि स्लेब दान आरो सेसजों, गोजौ सिमांथाव गैयि थानाय मानसिनि थाखाय।',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'अफिसारा गेबें गोसोजों बुंफोरनाय महरै मानिनाय रांफोर, खायसे अनजिमा आरो ट्रान्सफार प्राइसिंनि खायसे दाजाबनाय बेयाव साननाय जाया (दफा 439(8))। बे बिलाइआ गासै फारागखौ लायो; थार रांखौ हुकुमा थिरो।',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (आय खाजना आइन, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'खाजना बोसोर $1 निफ्राय आय खाजना आइन, 2025 खामानि मावो; बेनि सिगांनि बोसोरफोरा आय खाजना आइन, 1961 नि सिङावनो थायो।'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'जरिमाना: $1$2$3। निमाहानि लामा: बेनि सोलायाव $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'जरिमाना: $1$2$3। निमाहानि लामा: गोबां खाजना गैया'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'जरिमाना: $1$2$3। निमाहानि लामा बन्द'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 सिम बिजिरग्रा अफिसारआव आबेदन हो (आय खाजना आइन, $3 नि दफा $2)।'),
    (r"^The last day to apply was " + D + r"\.$",
     'आबेदननि जोबथा तारिखआ $1 दङ।'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'जरिमाना, बे खाजनानि $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'जरिमानानि सोलायाव गोबां आय खाजना, बे खाजनानि $1'),
    (r"^Last day to apply: " + D + r"$",
     'आबेदननि जोबथा तारिख: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'आय खाजना आइन, 2025 नि दफा 439: जरिमाना खमसि दिन्थिनाय आयाव होनांगौ खाजनानि $1 (दफा-लाइसि (9)), आरो गोरोन्थि गैयि फोरमायथि जाब्ला $2 (दफा-लाइसि (10) आरो (11))।'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'दफा 195(1)(b) नि आया दफा 439(11)(g) नि सिङाव गोरोन्थि गैयि फोरमायथि, जेखौ धन आइन, 2026 आ दाजाबदों: गोबां आय खाजना $1। बेयाव बेनि खाजना दफा 195 नि दानाव, बेनि सारचार्ज आरो सेसजों।'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     "आय खाजना आइन, 1961 नि दफा 270A आवबो बेनो $1 आरो $2 नि दान दं। बे बिलाइआ बे सुंद'खौ नायसंनो हायाखै; दानखौ नोंथांनि जरिमाना नटिसजों गोरोबहो।"),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'दफा 270AA, धन आइन, 2026 आ $1 निफ्राय सोलायनाय बादि: बेनो जाथाय, आरो दफा 270A(9) नि गोरोन्थि गैयि फोरमायथियाव $2 गोबां आय खाजना।'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     "गोदान दफा 270AA आ $1 निफ्राय खामानि मावो। बेनि सिगां मोननाय हुकुमाव बबे सुंद'आ खामानि मावगोन, बेखौ मोनसे खाजना रोखोमसेयाव सोंनाय।"),
]
