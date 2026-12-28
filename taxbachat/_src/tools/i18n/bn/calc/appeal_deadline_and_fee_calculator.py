"""bn page bn/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='আপিলের শেষ তারিখ ও ফি',
    title='আয়কর আপিলের শেষ তারিখ ও ফি: কমিশনার (আপিল) ও ট্রাইব্যুনাল' + " | " + C.SITE_NAME,
    desc='আয়কর আদেশের বিরুদ্ধে আপিলের শেষ তারিখ, ফি, ফর্ম (Form 35 / 99 বা Form 36 / 115) আর আগে দেওয়ার কর, ধারা 358 ও 362 অনুযায়ী।',
    blurb='আয়কর আদেশের বিরুদ্ধে আপিলের শেষ তারিখ, ফি, ফর্ম, আর আপিলের আগে দেওয়ার কর।',
    h1='আপিলের শেষ তারিখ ও ফি',
    lede='কর নির্ধারণ, জরিমানা বা অন্য কোনো আদেশ ভুল মনে হচ্ছে? সেটা যেদিন পেয়েছেন সেই তারিখ দিন। দেখবেন আপিলের শেষ তারিখ, ফি, ফর্ম, প্রথম আপিলের আগে দেওয়ার কর, আর সংশোধন (rectification) সহজ হবে কি না।',
    small='তিরিশ দিন গোনা হয় আদেশ পাওয়ার পরের দিন থেকে, যেমন সাধারণত হয়; ছুটির দিনে পড়া শেষ দিন সরানো হয় না। এটা সময়সীমার গাইড, আপনার মামলার রায় নয়। ' + SHORT,
    secs=[
        ('সময়সীমা, ফি ও ফর্ম', [
            'প্রথম আপিল: কমিশনার (আপিল) বা জয়েন্ট কমিশনার (আপিল)-এর কাছে Form 35 / 99-এ (নিয়ম 167), ই-ফাইলিং পোর্টালে, দাবির নোটিস বা আদেশ পাওয়ার 30 দিনের মধ্যে (আয়কর আইন, 2025-এর ধারা 358(3); আগে 249)। ফি (ধারা 358(2)): মোট আয় ₹1,00,000 পর্যন্ত ₹250, ₹2,00,000 পর্যন্ত ₹500, তার বেশি ₹1,000; মোট আয় নিয়ে না হলে ₹250।',
            'আপিল ট্রাইব্যুনাল: Form 36 / 115 (নিয়ম 193), আদেশ পাওয়ার মাসের শেষ থেকে দুই মাসের মধ্যে (ধারা 362(3); আগে 253)। ফি (ধারা 362(6)): ₹500, ₹1,500, বা নির্ধারিত আয়ের 1%, সর্বোচ্চ ₹10,000; অন্য ক্ষেত্রে ₹500। দেরিতে আপিল শুধু যথেষ্ট কারণে গ্রহণ হয় (ধারা 358(5), 362(5))।',
        ]),
        ('আগে কর দিন, আর মকুবের আবেদন', [
            'প্রথম আপিল তখনই গ্রহণ হয় যখন নিজের রিটার্নের আয়ের কর দেওয়া হয়ে গেছে (ধারা 358(6)(a)); রিটার্ন না থাকলে বকেয়া অগ্রিম করের সমান অঙ্ক, যার ছাড় কমিশনার (আপিল) দিতে পারেন (ধারা 358(7))।',
            'ধারা 440-এ আপিলের বদলে জরিমানা মকুবের আবেদন করা যায় (অর্থ আইন, 2026 ধারা 440 বদলেছে)। আবেদন প্রত্যাখ্যাত হলে আবেদন থেকে প্রত্যাখ্যান পর্যন্ত দিন তিরিশ দিনে ধরা হয় না (ধারা 358(4)); মঞ্জুর হলে আপিল করা যায় না। এই সিদ্ধান্ত চার্টার্ড অ্যাকাউন্ট্যান্টের সঙ্গে নিন।',
        ]),
        ('সংশোধন না আপিল?', [
            'সংশোধন (rectification) (ধারা 287, আগে 154) রেকর্ডে স্পষ্ট ভুল ঠিক করে, যেমন বাদ পড়া TDS ক্রেডিট। কোনো ফি নেই, আর আদেশ পাসের আর্থিক বছরের শেষ থেকে চার বছর পর্যন্ত চাওয়া যায় (ধারা 287(8))।',
            'আপিল মতভেদের জন্য। আমাদের বোঝায় সংশোধন চাইলে আপিলের সময় থামে না, তাই দরকার হলে সময়মতো আপিলও করুন।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'আদেশ',
    'Where does the appeal go?':
        'আপিল কোথায় যাবে?',
    'Commissioner (Appeals)':
        'কমিশনার (আপিল)',
    'Appellate Tribunal':
        'আপিল ট্রাইব্যুনাল',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'অ্যাসেসিং অফিসারের আদেশের বিরুদ্ধে প্রথম আপিল যায় কমিশনার (আপিল) বা জয়েন্ট কমিশনার (আপিল)-এর কাছে। তাঁদের আদেশের বিরুদ্ধে আপিল যায় আপিল ট্রাইব্যুনালে।',
    'What is the order?':
        'আদেশটি কী ধরনের?',
    'Assessment or reassessment':
        'কর নির্ধারণ বা পুনর্নির্ধারণ',
    'Penalty order':
        'জরিমানার আদেশ',
    'Intimation that changed your return':
        'যে সূচনা আপনার রিটার্ন বদলেছে',
    'Rectification order':
        'সংশোধনের (rectification) আদেশ',
    'TDS or TCS order':
        'TDS বা TCS-এর আদেশ',
    'Other order':
        'অন্য কোনো আদেশ',
    'Used for an appeal to the Commissioner (Appeals)':
        'কমিশনার (আপিল)-এর কাছে আপিলের জন্য লাগে',
    'Date you received it':
        'আপনি যেদিন পেয়েছেন',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'কর নির্ধারণ বা জরিমানার ক্ষেত্রে, দাবির নোটিস (notice of demand) পাওয়ার তারিখ; অন্য আদেশে, আদেশ পাওয়ার তারিখ',
    'Check as on':
        'এই তারিখে দেখুন',
    'Blank is today':
        'ফাঁকা রাখলে আজকের তারিখ',
    'Fee':
        'ফি',
    'Total income in the order':
        'আদেশে মোট আয়',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'অ্যাসেসিং অফিসার যেমন হিসাব করেছেন। আপিল মোট আয় নিয়ে না হলে ফাঁকা রাখুন',
    'Tax to pay before a first appeal':
        'প্রথম আপিলের আগে যে কর দিতে হবে',
    'Did you file a return for that year?':
        'সেই বছরের রিটার্ন কি দাখিল করেছিলেন?',
    'Tax due on the income in your return':
        'আপনার রিটার্নের আয়ের উপর দেয় কর',
    'Tax on the income you returned, before TDS and other payments':
        'আপনার দেখানো আয়ের উপর কর, TDS ও অন্য জমার আগে',
    'Tax already paid for that year':
        'সেই বছরের জন্য আগেই দেওয়া কর',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, অগ্রিম কর ও স্ব-নির্ধারণ কর',
    'Waiver application (section 440)':
        'মকুবের আবেদন (ধারা 440)',
    'Date you applied for the waiver':
        'মকুবের আবেদনের তারিখ',
    'Date the rejection reached you':
        'প্রত্যাখ্যান পাওয়ার তারিখ',
    'Blank if there is no decision yet':
        'এখনও সিদ্ধান্ত না হলে ফাঁকা রাখুন',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'শুধু যদি অ্যাসেসিং অফিসারের কাছে জরিমানা মকুবের আবেদন করে থাকেন',
    'Your appeal':
        'আপনার আপিল',
    'Enter the date you received the order.':
        'আদেশ পাওয়ার তারিখ দিন।',
    'Check the dates.':
        'তারিখগুলো দেখে নিন।',
    'Enter the date you applied for the waiver as well.':
        'মকুবের আবেদনের তারিখও দিন।',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'তারিখগুলো দেখে নিন: মকুবের আবেদন আদেশের পরে, আর প্রত্যাখ্যান আবেদনের পরে আসে।',
    'Amounts can’t be below zero.':
        'অঙ্ক শূন্যের কম হতে পারে না।',
    'Appeal not about total income':
        'আপিল মোট আয় নিয়ে নয়',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'আপনার মকুবের আবেদন তিরিশ দিন শেষ হওয়ার পরে করা হয়েছে, তাই কোনো সময় বাদ যায় না।',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'ধারা 440-এর মকুবের আবেদন শুধু কর নির্ধারণ বা জরিমানার আদেশে সময় থামায়, তাই তার দেওয়া তারিখগুলো এখানে ধরা হয়নি।',
    'Time paused while your waiver application is pending':
        'মকুবের আবেদন বিবেচনাধীন থাকা পর্যন্ত সময় থেমে আছে',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'আবেদন প্রত্যাখ্যাত হলে, প্রত্যাখ্যান পাওয়ার পরের দিন থেকে বাকি দিন আবার গোনা শুরু হবে (ধারা 358(4))।',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ই-ফাইলিং পোর্টালে কমিশনার (আপিল)-এর কাছে Form 35 / 99 জমা দিন।',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'আপিল ট্রাইব্যুনালে Form 36 / 115 জমা দিন।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'দেরি মাফের অনুরোধ সহ এখনও আপিল করা যায়। যথেষ্ট কারণ দেখালে তবেই তা গ্রহণ হয় (ধারা 358(5))।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'দেরি মাফের অনুরোধ সহ এখনও আপিল করা যায়। যথেষ্ট কারণ দেখালে তবেই তা গ্রহণ হয় (ধারা 362(5))।',
    'Appeal to':
        'আপিল কার কাছে',
    'Form':
        'ফর্ম',
    'Time limit':
        'সময়সীমা',
    '30 days, section 358(3)':
        '30 দিন, ধারা 358(3)',
    'Two months, section 362(3)':
        'দুই মাস, ধারা 362(3)',
    'Days left once the rejection reaches you':
        'প্রত্যাখ্যান পাওয়ার পরে বাকি দিন',
    'Last date':
        'শেষ তারিখ',
    'Days left':
        'বাকি দিন',
    'Days late':
        'দেরির দিন',
    'Waiver application days left out (section 358(4))':
        'মকুবের আবেদনের যে দিন বাদ গেল (ধারা 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'মকুবের আবেদনের শেষ তারিখ (ধারা 440(2))',
    'Appeal fee':
        'আপিলের ফি',
    'Pay before filing (section 358(6))':
        'আপিলের আগে দিন (ধারা 358(6))',
    'Advance tax due':
        'বকেয়া অগ্রিম কর',
    'Rectification open until (section 287(8))':
        'সংশোধন এই তারিখ পর্যন্ত খোলা (ধারা 287(8))',
    'Form 35 / 99':
        'ফর্ম 35 / 99',
    'Form 36 / 115':
        'ফর্ম 36 / 115',
    'As you entered':
        'যেমন আপনি দিয়েছেন',
    'Less tax already paid':
        'বাদ: আগেই দেওয়া কর',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, অগ্রিম ও স্ব-নির্ধারণ কর',
    'Pay before filing':
        'আপিলের আগে দিন',
    'Not less than zero':
        'শূন্যের কম নয়',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'আপনি রিটার্ন দাখিল করেননি, তাই আপিলের আগে সেই বছরের বকেয়া অগ্রিম করের সমান অঙ্ক দিন, অথবা কমিশনার (আপিল)-এর কাছে ছাড় চান (ধারা 358(7))।',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'সংশোধন রেকর্ডে স্পষ্ট ভুলের জন্য, আর চার বছর গোনা হয় যে আর্থিক বছরে আদেশ পাস হয়েছে তার শেষ থেকে: উপরের তারিখ সেটাকে আদেশ পাওয়ার বছর ধরে নিয়েছে।',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'তিরিশ দিন বা দুই মাস গোনা হয়েছে আদেশ পাওয়ার পরের দিন থেকে। শেষ দিন রবিবার বা ছুটি হলে, তার আগেই আপিল করুন।',
    'Before you file':
        'আপিলের আগে',
    'Keep the order, the notice of demand and the date each reached you.':
        'আদেশ, দাবির নোটিস আর প্রতিটি পাওয়ার তারিখ রেখে দিন।',
    'Pay the tax on your own return first, and keep the challan.':
        'আগে নিজের রিটার্নের কর দিন, আর চালান রাখুন।',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'কমিশনার (আপিল)-এর আদেশ আর Form 35 / 99-এর আপিল রেখে দিন।',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'আপিলের কারণ (grounds of appeal) লিখুন: যে বিষয়ে আপত্তি, প্রতিটি আলাদা লাইনে।',
    'Value':
        'মান',
    'Notice explainer':
        'নোটিস বোঝা',
    'Revised return checker':
        'সংশোধিত রিটার্ন যাচাই',
    'Intimation checker':
        'সূচনা (intimation) যাচাই',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'আপিলের শেষ তারিখ: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'আপিলের সময় শেষ হয়েছে $1$2$3'),
    ('^(\\d+) days?$',
     '$1 দিন'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'মোট আয় $1 পর্যন্ত'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'মোট আয় $1-এর বেশি'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'মোট আয়ের $1, সর্বোচ্চ $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'মোট আয়ের $1, পরের পুরো টাকায় তোলা'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ট্রাইব্যুনালে দাবি স্থগিতের (stay of demand) আবেদনে আরও $1 লাগে (ধারা 362(8))। ধারা 358(6) অনুযায়ী আপিলের আগে নিজের রিটার্নের কর দিতে হয়: সেটা প্রথম আপিলেই হয়ে গেছে।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 ফি দিন আর ই-ফাইলিং পোর্টালে Form 35 / 99 জমা দিন।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 ফি দিন আর ট্রাইব্যুনালে Form 36 / 115 জমা দিন।'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'নোটিস কি সময়ে এসেছে?'})
# ---- END round-64 tax-time-limits-checker
