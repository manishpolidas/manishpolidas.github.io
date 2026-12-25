"""Assamese page as/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name=f'জৰিমনা আৰু তাৰ ৰেহাই',
    title=f'কম বা ভুল আয় দেখুওৱাৰ জৰিমনা আৰু তাৰ ৰেহাই, দুয়োখন আইনত' + ' | ' + C.SITE_NAME,
    desc=f'কৰ নিৰ্ধাৰণ আদেশত আয় বাঢ়িছে? কম বা ভুল আয় দেখুওৱাৰ জৰিমনা কিমান, ৰেহাইৰ পথ খোলা নে নাই, তাৰ খৰচ আৰু আবেদনৰ শেষ তাৰিখ চাওক।',
    blurb=f'কম বা ভুল আয় দেখুওৱাৰ জৰিমনা, আৰু আপীলৰ সলনি কৰ দি তাৰ ৰেহাই, দুয়োখন আইনত।',
    h1=f'জৰিমনা আৰু তাৰ ৰেহাই',
    lede=f'কৰ নিৰ্ধাৰণ আদেশে আয় বঢ়াইছে আৰু জৰিমনাৰ জাননী আহিব পাৰে। আপোনাৰ ৰিটাৰ্ণ আৰু আদেশৰ অংক দিয়ক: কম বা ভুল আয় দেখুওৱাৰ জৰিমনা, ৰেহাইৰ পথ খোলা নে নাই, তাত কিমান লাগিব আৰু আবেদনৰ শেষ তাৰিখ।',
    small=f'জ্যেষ্ঠ নাগৰিক নোহোৱা এজন বাসিন্দা ব্যক্তিৰ বাবে, স্লেব হাৰৰ আয়ত (ধাৰা 195ৰ আয় নিজৰ হাৰত)। জৰিমনা গোটেই পাৰ্থক্যৰ ওপৰত ধৰা হৈছে; কিমান আয় কম দেখুওৱা হৈছে সেয়া আদেশে ঠিক কৰে। সুত ধৰা হোৱা নাই।' + ' ' + SHORT,
    secs=[
        (f'এইটো কেনেকৈ হিচাপ কৰা হয়', [
            f"কৰ নিৰ্ধাৰণত ৰিটাৰ্ণতকৈ বেছি আয় পোৱা গ'লে পাৰ্থক্যটোৱেই কম দেখুওৱা আয়। জৰিমনা তাৰ ওপৰৰ কৰৰ {p50}, আৰু ভুল তথ্য (misreporting) হ'লে {p200}: তথ্য লুকুওৱা, বিনিয়োগ বা প্ৰাপ্তি লিখি নৰখা, মিছা এণ্ট্ৰি, প্ৰমাণ নথকা খৰচ, আৰু কৰ বছৰ 2026-27ৰ পৰা ৰিটাৰ্ণত নথকা ধাৰা 195ৰ আয় (আয়কৰ আইন, 2025ৰ ধাৰা 439; আগতে 1961ৰ আইনৰ ধাৰা 270A)।",
            f'জৰিমনাৰ সলনি আপুনি কৰ নিৰ্ধাৰণ বিষয়াৰ ওচৰত আবেদন কৰিব পাৰে, যদি আদেশৰ কৰ আৰু সুত দাবীৰ জাননীৰ তাৰিখৰ ভিতৰত দিয়ে আৰু আপীল নকৰে। ভুল তথ্যৰ ক্ষেত্ৰত জৰিমনাৰ সলনি কম দেখুওৱা আয়ৰ কৰৰ {p100} অতিৰিক্ত আয়কৰো দিব লাগে (ধাৰা 195ৰ আয়ত {p120})। বিত্ত আইন, 2026এ এই পথ ভুল তথ্যৰ ক্ষেত্ৰতো খুলি দিলে: 2025ৰ আইনৰ ধাৰা 440, আৰু 1961ৰ আইনৰ ধাৰা 270AA।',
            f'যি মাহত আদেশ পাইছে সেই মাহ শেষ হোৱাৰ পিছত এমাহৰ ভিতৰত আবেদন কৰিব লাগে। আবেদন পোৱা মাহ শেষ হোৱাৰ পিছত তিনি মাহৰ ভিতৰত বিষয়াই সিদ্ধান্ত লয়।',
        ]),
        (f'সিদ্ধান্ত লোৱাৰ আগতে', [
            f"ৰেহাইৰ পথ মানে আপীল এৰি দিয়া। তথ্য বা আইনৰ ফালৰ পৰা আয় ভুলকৈ যোগ কৰা হৈছে যদি, ৰাহি কৰা জৰিমনাতকৈ আপীল বেছি কামৰ হ'ব পাৰে। এজন চাৰ্টাৰ্ড একাউণ্টেণ্ট বা কৰ উকীলৰ সৈতে আদেশখন পঢ়ক।",
            f"অধ্যায় XXIIৰ অধীনত অভিযোগৰ গোচৰ (prosecution) আৰম্ভ হৈ গ'লে ৰেহাই পোৱা নাযায় (ধাৰা 440(4); 1961ৰ আইনত ধাৰা 270AA(3A))।",
            f"আবেদন নাকচ হ'লে তাত লগা সময় আপীলৰ সময়সীমাত গণনা কৰা নহয় (ধাৰা 358(4))।",
        ]),
    ],
)

W = {}

E = {
    'The order':
        'আদেশ',
    'Tax year of the order':
        'আদেশৰ কৰ বছৰ',
    'What the order says':
        'আদেশত কি কোৱা হৈছে',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'ভুল তথ্য (misreporting) ধাৰা 439(11)ৰ এটা ক্ষেত্ৰ, যেনে তথ্য লুকুওৱা বা হিচাপ বহীত মিছা এণ্ট্ৰি।',
    'Under-reporting':
        'কম আয় দেখুওৱা',
    'Misreporting':
        'ভুল তথ্য দিয়া',
    'Unexplained income (section 195)':
        'উৎস নোহোৱা আয় (ধাৰা 195)',
    'Date you received the order':
        'আদেশ পোৱাৰ তাৰিখ',
    'The assessment or reassessment order with its demand notice':
        'কৰ নিৰ্ধাৰণ বা পুনৰ নিৰ্ধাৰণ আদেশ, দাবীৰ জাননীৰ সৈতে',
    'Tax and interest in the order':
        'আদেশৰ কৰ আৰু সুত',
    'Paid in time, or still in time':
        'সময়ত দিয়া হৈছে, বা এতিয়াও সময় আছে',
    'Not paid in time':
        'সময়ত দিয়া হোৱা নাই',
    'Appeal against the order':
        'আদেশৰ বিৰুদ্ধে আপীল',
    'No appeal':
        'আপীল কৰা হোৱা নাই',
    'Appeal filed':
        'আপীল কৰা হৈছে',
    'Income':
        'আয়',
    'Did you file a return?':
        'আপুনি ৰিটাৰ্ণ দাখিল কৰিছিল নে?',
    'Answer No also if you filed only after a reassessment notice.':
        'কেৱল পুনৰ নিৰ্ধাৰণৰ জাননীৰ পিছতহে ৰিটাৰ্ণ দিলেও নাই বাছক।',
    'Income in your return':
        'আপোনাৰ ৰিটাৰ্ণত আয়',
    'Total income as processed, in the intimation':
        'জাননীত (intimation) প্ৰচেছ কৰা মুঠ আয়',
    'Income in the order':
        'আদেশত আয়',
    'Total income assessed or reassessed':
        'নিৰ্ধাৰিত বা পুনৰ নিৰ্ধাৰিত মুঠ আয়',
    'Tax regime':
        'কৰ ব্যৱস্থা',
    'Penalty and waiver':
        'জৰিমনা আৰু ৰেহাই',
    'Enter the income in the order to see the penalty.':
        'জৰিমনা চাবলৈ আদেশৰ আয় দিয়ক।',
    'No under-reported income on these figures':
        'এই অংকত কোনো কম দেখুওৱা আয় নাই',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'আদেশৰ আয় আপোনাৰ ৰিটাৰ্ণৰ আয়তকৈ বেছি নহয় (ৰিটাৰ্ণ নাথাকিলে মূল ৰেহাই সীমাতকৈ)।',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'এয়া তথ্য, পৰামৰ্শ নহয়। কৰ দি আবেদন কৰিব নে আপীল কৰিব, সেয়া আদেশৰ গুণাগুণৰ ওপৰত নিৰ্ভৰ কৰে: এজন চাৰ্টাৰ্ড একাউণ্টেণ্ট বা কৰ উকীলে আপোনাৰ সৈতে সেয়া পঢ়িব পাৰে।',
    'An appeal has been filed; the waiver needs no appeal.':
        'আপীল কৰা হৈ গৈছে; ৰেহাইৰ বাবে আপীল নথকাটো প্ৰয়োজন।',
    'The tax and interest were not paid in time.':
        'কৰ আৰু সুত সময়ত দিয়া হোৱা নাই।',
    'Enter the date you received the order to see the last day to apply.':
        'আবেদনৰ শেষ তাৰিখ চাবলৈ আদেশ পোৱাৰ তাৰিখ দিয়ক।',
    'Under-reported income':
        'কম দেখুওৱা আয়',
    'Tax on under-reported income':
        'কম দেখুওৱা আয়ৰ ওপৰত কৰ',
    'Additional income-tax in lieu':
        'জৰিমনাৰ সলনি অতিৰিক্ত আয়কৰ',
    'Saved by the waiver route':
        'ৰেহাইৰ পথত সাঁচ',
    'Last day to apply':
        'আবেদনৰ শেষ তাৰিখ',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'এই অংকবোৰ আনুমানিক; প্ৰকৃত পৰিমাণ জৰিমনাৰ আদেশ আৰু দাবীৰ জাননীয়ে ঠিক কৰে।',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'ধাৰা 440, বিত্ত আইন, 2026এ সলনি কৰা: দাবীৰ জাননীৰ তাৰিখৰ ভিতৰত কৰ আৰু সুত দিয়ক, জৰিমনাৰ সলনি অতিৰিক্ত আয়কৰ থাকিলে সেয়াও একে সময়ত দিয়ক, আপীল নকৰিব, আৰু আদেশ পোৱা মাহ শেষ হোৱাৰ পিছত এমাহৰ ভিতৰত আবেদন কৰক।',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'এইটো ধাৰা 270(10)ৰ কৰ নিৰ্ধাৰণ বা ধাৰা 279ৰ পুনৰ নিৰ্ধাৰণত প্ৰযোজ্য। ধাৰা 271ৰ সৰ্বোত্তম বিচাৰ (best judgment) নিৰ্ধাৰণৰ নাম ইয়াত নাই।',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'এইটো ধাৰা 143(3)ৰ কৰ নিৰ্ধাৰণ বা ধাৰা 147ৰ পুনৰ নিৰ্ধাৰণত প্ৰযোজ্য। ধাৰা 144ৰ সৰ্বোত্তম বিচাৰ (best judgment) নিৰ্ধাৰণৰ নাম ইয়াত নাই।',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'দফা (g) কেৱল 2025ৰ আইনত আছে, সেয়ে 1961ৰ আইনৰ বছৰৰ বাবে ইয়াক ভুল তথ্যৰ ক্ষেত্ৰ বুলি ধৰি হিচাপ কৰা হৈছে।',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        "অধ্যায় XXIIৰ অধীনত অভিযোগৰ গোচৰ আৰম্ভ হৈ গ'লে ৰেহাই পোৱা নাযায় (ধাৰা 440(4); 1961ৰ আইনত ধাৰা 270AA(3A))।",
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'কম দেখুওৱা আয়ৰ কৰ ধাৰা 439(12) অনুসৰি: ৰিটাৰ্ণৰ আয় আৰু কম দেখুওৱা আয় একেলগে ধৰি কৰ, বাদ ৰিটাৰ্ণৰ আয়ৰ কৰ; ৰিটাৰ্ণ নাথাকিলে ৰিটাৰ্ণৰ আয়ৰ ঠাইত মূল ৰেহাই সীমা। বছৰৰ স্লেব হাৰ আৰু চেছৰ সৈতে, জ্যেষ্ঠ নাগৰিক নোহোৱা বাসিন্দা ব্যক্তিৰ বাবে।',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'যিবোৰ অংক বিষয়াই সৎ বিশ্বাসেৰে বুজাই দিয়া বুলি মানে, কিছু অনুমান আৰু কিছু ট্ৰান্সফাৰ প্ৰাইচিং সংযোজন ইয়াত ধৰা নহয় (ধাৰা 439(8))। এই পৃষ্ঠাই গোটেই পাৰ্থক্য লয়; প্ৰকৃত অংক আদেশে ঠিক কৰে।',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (আয়কৰ আইন, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'কৰ বছৰ $1ৰ পৰা আয়কৰ আইন, 2025 প্ৰযোজ্য; তাৰ আগৰ বছৰবোৰ আয়কৰ আইন, 1961ৰ অধীনতে থাকে।'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'জৰিমনা: $1$2$3। ৰেহাইৰ পথ: তাৰ সলনি $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'জৰিমনা: $1$2$3। ৰেহাইৰ পথ: কোনো অতিৰিক্ত কৰ নাই'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'জৰিমনা: $1$2$3। ৰেহাইৰ পথ বন্ধ'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1ৰ ভিতৰত কৰ নিৰ্ধাৰণ বিষয়াৰ ওচৰত আবেদন কৰক (আয়কৰ আইন, $3ৰ ধাৰা $2)।'),
    (r"^The last day to apply was " + D + r"\.$",
     'আবেদনৰ শেষ তাৰিখ আছিল $1।'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'জৰিমনা, সেই কৰৰ $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'জৰিমনাৰ সলনি অতিৰিক্ত আয়কৰ, সেই কৰৰ $1'),
    (r"^Last day to apply: " + D + r"$",
     'আবেদনৰ শেষ তাৰিখ: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     "আয়কৰ আইন, 2025ৰ ধাৰা 439: জৰিমনা কম দেখুওৱা আয়ৰ ওপৰত দিবলগীয়া কৰৰ $1 (উপধাৰা (9)), আৰু ভুল তথ্য হ'লে $2 (উপধাৰা (10) আৰু (11))।"),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'ধাৰা 195(1)(b)ৰ আয় ধাৰা 439(11)(g) অনুসৰি ভুল তথ্য, যিটো বিত্ত আইন, 2026এ যোগ কৰিলে: অতিৰিক্ত আয়কৰ $1। ইয়াত ইয়াৰ কৰ ধাৰা 195ৰ হাৰত, তাৰ চাৰ্চাৰ্জ আৰু চেছৰ সৈতে।'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'আয়কৰ আইন, 1961ৰ ধাৰা 270Aতো একে $1 আৰু $2 হাৰ। এই পৃষ্ঠাই সেই পাঠ পৰীক্ষা কৰিব নোৱাৰিলে; আপোনাৰ জৰিমনাৰ জাননীত হাৰ মিলাই লওক।'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'ধাৰা 270AA, বিত্ত আইন, 2026এ $1ৰ পৰা সলনি কৰা: একে চৰ্ত, আৰু ধাৰা 270A(9)ৰ ভুল তথ্যত $2 অতিৰিক্ত আয়কৰ।'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'নতুন ধাৰা 270AA $1ৰ পৰা প্ৰযোজ্য। তাৰ আগতে পোৱা আদেশত কোনটো পাঠ খাটিব, সেয়া এজন কৰ বিশেষজ্ঞক সোধক।'),
]
