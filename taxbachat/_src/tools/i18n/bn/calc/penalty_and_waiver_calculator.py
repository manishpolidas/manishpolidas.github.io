"""Bengali page bn/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name=f'জরিমানা ও তার মকুব',
    title=f'কম বা ভুল আয় দেখানোর জরিমানা ও তার মকুব, দুই আইনেই' + ' | ' + C.SITE_NAME,
    desc=f'কর নির্ধারণ আদেশে আয় বেড়েছে? কম বা ভুল আয় দেখানোর জরিমানা কত, মকুবের পথ খোলা কি না, তার খরচ এবং আবেদনের শেষ তারিখ দেখুন।',
    blurb=f'কম বা ভুল আয় দেখানোর জরিমানা, এবং আপিলের বদলে কর দিয়ে তার মকুব, দুই আইনেই।',
    h1=f'জরিমানা ও তার মকুব',
    lede=f'কর নির্ধারণ আদেশে আয় বাড়ানো হয়েছে এবং জরিমানার নোটিস আসতে পারে। আপনার রিটার্ন ও আদেশের অঙ্ক দিন: কম বা ভুল আয় দেখানোর জরিমানা, মকুবের পথ খোলা কি না, তাতে কত লাগবে এবং আবেদনের শেষ তারিখ।',
    small=f'প্রবীণ নাগরিক নন এমন একজন বাসিন্দা ব্যক্তির জন্য, স্ল্যাব হারের আয়ে (ধারা 195-এর আয় তার নিজের হারে)। জরিমানা পুরো পার্থক্যের উপর ধরা হয়েছে; কতটা আয় কম দেখানো হয়েছে তা আদেশ ঠিক করে। সুদ ধরা হয়নি।' + ' ' + SHORT,
    secs=[
        (f'এটি কীভাবে হিসাব হয়', [
            f'কর নির্ধারণে রিটার্নের চেয়ে বেশি আয় পাওয়া গেলে পার্থক্যটাই কম দেখানো আয়। জরিমানা তার উপর করের {p50}, আর ভুল তথ্য (misreporting) হলে {p200}: তথ্য লুকানো, বিনিয়োগ বা প্রাপ্তি লিখে না রাখা, মিথ্যা এন্ট্রি, প্রমাণ ছাড়া খরচ, এবং কর বছর 2026-27 থেকে রিটার্নে না থাকা ধারা 195-এর আয় (আয়কর আইন, 2025-এর ধারা 439; আগে 1961 আইনের ধারা 270A)।',
            f'জরিমানার বদলে আপনি কর নির্ধারণ আধিকারিকের কাছে আবেদন করতে পারেন, যদি আদেশের কর ও সুদ দাবির নোটিসের তারিখের মধ্যে দেন এবং আপিল না করেন। ভুল তথ্যের ক্ষেত্রে জরিমানার বদলে কম দেখানো আয়ের উপর করের {p100} অতিরিক্ত আয়করও দিতে হয় (ধারা 195-এর আয়ে {p120})। অর্থ আইন, 2026 এই পথ ভুল তথ্যের ক্ষেত্রেও খুলে দিয়েছে: 2025 আইনের ধারা 440, এবং 1961 আইনের ধারা 270AA।',
            f'যে মাসে আদেশ পেয়েছেন সেই মাস শেষ হওয়ার পর এক মাসের মধ্যে আবেদন করতে হয়। আবেদন পাওয়ার মাস শেষ হওয়ার পর তিন মাসের মধ্যে আধিকারিক সিদ্ধান্ত নেন।',
        ]),
        (f'সিদ্ধান্ত নেওয়ার আগে', [
            f'মকুবের পথ মানে আপিল ছেড়ে দেওয়া। তথ্য বা আইনের দিক থেকে আয় ভুলভাবে যোগ হয়ে থাকলে, বাঁচানো জরিমানার চেয়ে আপিল বেশি কাজের হতে পারে। একজন চার্টার্ড অ্যাকাউন্ট্যান্ট বা কর আইনজীবীর সঙ্গে আদেশটি পড়ুন।',
            f'অধ্যায় XXII-এর অধীনে ফৌজদারি মামলা (prosecution) শুরু হয়ে গেলে মকুব মেলে না (ধারা 440(4); 1961 আইনে ধারা 270AA(3A))।',
            f'আবেদন খারিজ হলে তাতে লাগা সময় আপিলের সময়সীমায় গোনা হয় না (ধারা 358(4))।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'আদেশ',
    'Tax year of the order':
        'আদেশের কর বছর',
    'What the order says':
        'আদেশে কী বলা হয়েছে',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'ভুল তথ্য (misreporting) ধারা 439(11)-এর একটি ক্ষেত্র, যেমন তথ্য লুকানো বা খাতায় মিথ্যা এন্ট্রি।',
    'Under-reporting':
        'কম আয় দেখানো',
    'Misreporting':
        'ভুল তথ্য দেওয়া',
    'Unexplained income (section 195)':
        'উৎসহীন আয় (ধারা 195)',
    'Date you received the order':
        'আদেশ পাওয়ার তারিখ',
    'The assessment or reassessment order with its demand notice':
        'কর নির্ধারণ বা পুনর্নির্ধারণ আদেশ, দাবির নোটিস সহ',
    'Tax and interest in the order':
        'আদেশের কর ও সুদ',
    'Paid in time, or still in time':
        'সময়ে দেওয়া হয়েছে, বা এখনও সময় আছে',
    'Not paid in time':
        'সময়ে দেওয়া হয়নি',
    'Appeal against the order':
        'আদেশের বিরুদ্ধে আপিল',
    'No appeal':
        'আপিল করা হয়নি',
    'Appeal filed':
        'আপিল করা হয়েছে',
    'Income':
        'আয়',
    'Did you file a return?':
        'আপনি কি রিটার্ন জমা দিয়েছিলেন?',
    'Answer No also if you filed only after a reassessment notice.':
        'শুধু পুনর্নির্ধারণের নোটিসের পরে রিটার্ন দিলেও না বেছে নিন।',
    'Income in your return':
        'আপনার রিটার্নে আয়',
    'Total income as processed, in the intimation':
        'সূচনায় (intimation) প্রসেস করা মোট আয়',
    'Income in the order':
        'আদেশে আয়',
    'Total income assessed or reassessed':
        'নির্ধারিত বা পুনর্নির্ধারিত মোট আয়',
    'Tax regime':
        'কর ব্যবস্থা',
    'Penalty and waiver':
        'জরিমানা ও মকুব',
    'Enter the income in the order to see the penalty.':
        'জরিমানা দেখতে আদেশের আয় দিন।',
    'No under-reported income on these figures':
        'এই অঙ্কে কোনো কম দেখানো আয় নেই',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'আদেশের আয় আপনার রিটার্নের আয়ের চেয়ে বেশি নয় (রিটার্ন না থাকলে মূল ছাড়ের সীমার চেয়ে)।',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'এটি তথ্য, পরামর্শ নয়। কর দিয়ে আবেদন করবেন না আপিল করবেন, তা আদেশের গুণাগুণের উপর নির্ভর করে: একজন চার্টার্ড অ্যাকাউন্ট্যান্ট বা কর আইনজীবী আপনার সঙ্গে তা পড়তে পারেন।',
    'An appeal has been filed; the waiver needs no appeal.':
        'আপিল করা হয়ে গেছে; মকুবের জন্য আপিল না থাকা দরকার।',
    'The tax and interest were not paid in time.':
        'কর ও সুদ সময়ে দেওয়া হয়নি।',
    'Enter the date you received the order to see the last day to apply.':
        'আবেদনের শেষ তারিখ দেখতে আদেশ পাওয়ার তারিখ দিন।',
    'Under-reported income':
        'কম দেখানো আয়',
    'Tax on under-reported income':
        'কম দেখানো আয়ের উপর কর',
    'Additional income-tax in lieu':
        'জরিমানার বদলে অতিরিক্ত আয়কর',
    'Saved by the waiver route':
        'মকুবের পথে সাশ্রয়',
    'Last day to apply':
        'আবেদনের শেষ তারিখ',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'এই অঙ্কগুলি আনুমানিক; আসল পরিমাণ জরিমানার আদেশ ও দাবির নোটিস ঠিক করে।',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'ধারা 440, অর্থ আইন, 2026 দ্বারা বদলানো: দাবির নোটিসের তারিখের মধ্যে কর ও সুদ দিন, জরিমানার বদলে অতিরিক্ত আয়কর থাকলে তা-ও একই সময়ে দিন, আপিল করবেন না, এবং আদেশ পাওয়ার মাস শেষ হওয়ার পর এক মাসের মধ্যে আবেদন করুন।',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'এটি ধারা 270(10)-এর কর নির্ধারণ বা ধারা 279-এর পুনর্নির্ধারণে প্রযোজ্য। ধারা 271-এর সর্বোত্তম বিচার (best judgment) নির্ধারণের নাম এতে নেই।',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'এটি ধারা 143(3)-এর কর নির্ধারণ বা ধারা 147-এর পুনর্নির্ধারণে প্রযোজ্য। ধারা 144-এর সর্বোত্তম বিচার (best judgment) নির্ধারণের নাম এতে নেই।',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'দফা (g) শুধু 2025 আইনে আছে, তাই 1961 আইনের বছরের জন্য এটি ভুল তথ্যের ক্ষেত্র ধরে হিসাব করা হয়েছে।',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'অধ্যায় XXII-এর অধীনে ফৌজদারি মামলা শুরু হয়ে গেলে মকুব মেলে না (ধারা 440(4); 1961 আইনে ধারা 270AA(3A))।',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'কম দেখানো আয়ের উপর কর ধারা 439(12) অনুযায়ী: রিটার্নের আয় ও কম দেখানো আয় মিলিয়ে কর, বাদ রিটার্নের আয়ের উপর কর; রিটার্ন না থাকলে রিটার্নের আয়ের জায়গায় মূল ছাড়ের সীমা। বছরের স্ল্যাব হার ও সেস সহ, প্রবীণ নাগরিক নন এমন বাসিন্দা ব্যক্তির জন্য।',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'যে অঙ্ক আধিকারিক সরল বিশ্বাসে ব্যাখ্যা করা বলে মানেন, কিছু অনুমান এবং কিছু ট্রান্সফার প্রাইসিং সংযোজন এতে ধরা হয় না (ধারা 439(8))। এই পাতা পুরো পার্থক্য নেয়; আসল অঙ্ক আদেশ ঠিক করে।',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (আয়কর আইন, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'কর বছর $1 থেকে আয়কর আইন, 2025 প্রযোজ্য; তার আগের বছরগুলি আয়কর আইন, 1961-এর অধীনেই থাকে।'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'জরিমানা: $1$2$3। মকুবের পথ: তার বদলে $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'জরিমানা: $1$2$3। মকুবের পথ: কোনো অতিরিক্ত কর নেই'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'জরিমানা: $1$2$3। মকুবের পথ বন্ধ'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1-এর মধ্যে কর নির্ধারণ আধিকারিকের কাছে আবেদন করুন (আয়কর আইন, $3-এর ধারা $2)।'),
    (r"^The last day to apply was " + D + r"\.$",
     'আবেদনের শেষ তারিখ ছিল $1।'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'জরিমানা, সেই করের $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'জরিমানার বদলে অতিরিক্ত আয়কর, সেই করের $1'),
    (r"^Last day to apply: " + D + r"$",
     'আবেদনের শেষ তারিখ: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'আয়কর আইন, 2025-এর ধারা 439: জরিমানা কম দেখানো আয়ের উপর দেয় করের $1 (উপধারা (9)), আর ভুল তথ্য হলে $2 (উপধারা (10) ও (11))।'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'ধারা 195(1)(b)-এর আয় ধারা 439(11)(g) অনুযায়ী ভুল তথ্য, যা অর্থ আইন, 2026 যোগ করেছে: অতিরিক্ত আয়কর $1। এখানে এর কর ধারা 195-এর হারে, তার সারচার্জ ও সেস সহ।'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'আয়কর আইন, 1961-এর ধারা 270A-তেও একই $1 ও $2 হার। এই পাতা সেই পাঠ যাচাই করতে পারেনি; আপনার জরিমানার নোটিসে হার মিলিয়ে নিন।'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'ধারা 270AA, অর্থ আইন, 2026 দ্বারা $1 থেকে বদলানো: একই শর্ত, এবং ধারা 270A(9)-এর ভুল তথ্যে $2 অতিরিক্ত আয়কর।'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'নতুন ধারা 270AA $1 থেকে প্রযোজ্য। তার আগে পাওয়া আদেশে কোন পাঠ খাটবে, তা একজন কর বিশেষজ্ঞকে জিজ্ঞাসা করুন।'),
]
