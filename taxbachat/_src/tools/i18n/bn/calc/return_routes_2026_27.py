"""bn page bn/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27-এর রিটার্ন: পথ, ফি আর সুদ',
    title='2026-27-এর রিটার্ন বাদ পড়েছে বা ভুল? পথ, ফি আর সুদ' + " | " + C.SITE_NAME,
    desc='2026-27-এর রিটার্ন বাদ পড়েছে বা ভুল? কোনো তারিখে দেখুন: শেষ তারিখ, বিলম্বিত, সংশোধিত আর আপডেটেড রিটার্নের সময়, লেট ফি আর সুদ।',
    blurb='2026-27-এর রিটার্ন বাদ পড়েছে বা ভুল পেয়েছেন? এপ্রিল 2027 থেকে কোনো তারিখে খোলা পথ: বিলম্বিত, সংশোধিত বা আপডেটেড রিটার্ন, ফি আর সুদ।',
    h1='2026-27-এর রিটার্ন বাদ পড়েছে বা ভুল? আপনার পথ, ফি আর সুদ',
    lede='কর বছর 2026-27 আয়কর আইন, 2025-এর অধীনে প্রথম বছর, আর এর রিটার্ন এপ্রিল 2027 থেকে জমা দেওয়া যাবে। বলুন আপনার আয় কী ধরনের, রিটার্ন জমা দিয়েছেন কি না, আর তাতে বদল লাগবে কি না। সেই তারিখে খোলা পথ, তার শেষ তারিখ, ফি আর না-মেটানো করের ওপর সুদ দেখতে পাবেন।',
    small='শুধু কর বছর 2026-27 আর সাধারণ ক্ষেত্রের জন্য: এমন বছর নয় যার মূল্যায়ন (assessment), তল্লাশি বা সার্ভে চলছে, আর ট্রান্সফার প্রাইসিং রিপোর্টের ক্ষেত্র নয়। ' + SHORT,
    secs=[
        ('2026-27-এর পথ আর তারিখ', [
            'মূল রিটার্ন (ধারা 263(1)): 31 জুলাই 2027-এর মধ্যে; অডিট ছাড়া ব্যবসার আয় থাকলে 31 আগস্ট 2027, অডিট হলে 31 অক্টোবর 2027। কোনো ফি নেই।',
            'বিলম্বিত রিটার্ন (ধারা 263(4)): 31 ডিসেম্বর 2027 পর্যন্ত, অর্থাৎ কর বছর শেষ হওয়ার নয় মাসের মধ্যে। লেট ফি: মোট আয় ₹5 লাখ পর্যন্ত হলে ₹1,000, তার বেশি হলে ₹5,000 (ধারা 428(a)), সঙ্গে না-মেটানো করের ওপর মাসে 1% সুদ (ধারা 423)।',
            'সংশোধিত রিটার্ন (ধারা 263(5), অর্থ আইন, 2026 দিয়ে বদলানো): 31 মার্চ 2028 পর্যন্ত, অর্থাৎ কর বছর শেষ হওয়ার বারো মাসের মধ্যে। 31 ডিসেম্বর 2027-এর পরে একই ফি লাগে (ধারা 428(b))।',
            'আপডেটেড রিটার্ন (ধারা 263(6)): 31 মার্চ 2032 পর্যন্ত, পরের আর্থিক বছর শেষের 48 মাস, কর আর সুদের 25% থেকে 70% বাড়তি করসহ।',
        ]),
        ('কীভাবে ব্যবহার করবেন', [
            'আপনার আয়ের ধরন বাছুন, বলুন রিটার্ন জমা দিয়েছেন কি না, আর তাতে বদল লাগবে কি না।',
            'চাইলে মোট আয় আর না-মেটানো কর দিন: আয় থেকে ফি ঠিক হয়, বাকি কর থেকে সুদ।',
            'তারিখ ফাঁকা রাখলে ভারতের আজকের তারিখ ধরা হয়; 31 মার্চ 2027-এর পরের কোনো তারিখ বেছে দেখুন তখন কী খোলা থাকবে।',
        ]),
        ('মনে রাখুন', [
            '2026-27-এর রিটার্ন কর বছর শেষ হওয়ার (31 মার্চ 2027) পরেই জমা দেওয়া যায়। 25 ডিসেম্বর 2026 পর্যন্ত পোর্টালে 2026-27-এর ফর্ম আসেনি: জমার আগে তারিখ আর ফি সেখানে মিলিয়ে নিন।',
            'এই তারিখ আর অঙ্ক আইনটি আমাদের বোঝা অনুযায়ী পড়ে দেওয়া। যেকোনো রিটার্ন 30 দিনের মধ্যে ই-ভেরিফাই হলে তবেই গণ্য হয়।',
            'এই পাতা কিছু জমা দেয় না, দেরি মাফের সিদ্ধান্ত নেয় না, আর 30 নভেম্বরের ট্রান্সফার প্রাইসিং ক্ষেত্র দেখে না।',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'আপনার 2026-27-এর রিটার্ন',
    'Your income':
        'আপনার আয়',
    'Salary, pension or other income':
        'বেতন, পেনশন বা অন্য আয়',
    'Business, no audit':
        'ব্যবসা, অডিট ছাড়া',
    'Accounts audited':
        'হিসাবের অডিট হয়',
    'Filed your 2026-27 return?':
        '2026-27-এর রিটার্ন জমা দিয়েছেন?',
    'Not yet':
        'এখনও না',
    'If filed: need to change something?':
        'জমা দিয়ে থাকলে: কিছু বদলাতে হবে?',
    'Correct a mistake or add income':
        'ভুল শোধরাতে বা আয় যোগ করতে হবে',
    'Fee and interest':
        'ফি আর সুদ',
    'Total income for 2026-27':
        '2026-27-এর মোট আয়',
    'Tax unpaid at the due date':
        'শেষ তারিখে না-মেটানো কর',
    'Your tax less TDS and advance tax':
        'আপনার কর থেকে TDS আর অগ্রিম কর বাদে',
    'Check another date':
        'অন্য তারিখ দেখুন',
    'Blank is today; pick a date to plan ahead':
        'ফাঁকা রাখলে আজকের তারিখ; আগাম পরিকল্পনার জন্য তারিখ বাছুন',
    'Your routes':
        'আপনার পথ',
    'Choose whether you filed your 2026-27 return.':
        'বাছুন আপনি 2026-27-এর রিটার্ন জমা দিয়েছেন কি না।',
    'Work out the late fee and interest':
        'লেট ফি আর সুদ হিসাব করুন',
    'Work out the tax on an updated return':
        'আপডেটেড রিটার্নের কর হিসাব করুন',
    '1 day left':
        '1 দিন বাকি',
    'today is the last day':
        'আজই শেষ দিন',
    'Every window for 2026-27 has closed.':
        '2026-27-এর সব পথ বন্ধ হয়ে গেছে।',
    'Enter the tax unpaid at the due date to see the interest.':
        'সুদ দেখতে শেষ তারিখে না-মেটানো কর দিন।',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'আপডেটেড রিটার্ন শুধু আয় বা কর যোগ করতে পারে। যে ভুলে আপনার কর কমত, তা এভাবে শোধরানো যায় না।',
    'Route':
        'পথ',
    'On this date':
        'এই তারিখে',
    'Cost':
        'খরচ',
    'Original return':
        'মূল রিটার্ন',
    'Belated return (not filed)':
        'বিলম্বিত রিটার্ন (জমা হয়নি)',
    'Revised return (filed)':
        'সংশোধিত রিটার্ন (জমা হয়েছে)',
    'Updated return':
        'আপডেটেড রিটার্ন',
    'No fee':
        'কোনো ফি নেই',
    'Fee by income':
        'ফি আয় অনুযায়ী',
    'Fee by income, plus interest':
        'ফি আয় অনুযায়ী, সঙ্গে সুদ',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'এতে ঠিক হয় ফি $1 হবে না $2'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 পর্যন্ত আয়ে $1 আর তার বেশি হলে $3 (রিটার্ন জমা বাধ্যতামূলক না হলে কোনো ফি নেই)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 পর্যন্ত আয়ে $1 আর তার বেশি হলে $3'),
    ('^(\\d+) days left$',
     '$1 দিন বাকি'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'কিছু জমা দেওয়ার নেই: $1আপনার রিটার্ন ঠিক থাকছে$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27-এর সব পথ বন্ধ হয়ে গেছে: $1চার্টার্ড অ্যাকাউন্ট্যান্টের সঙ্গে কথা বলুন$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'কর বছর 2026-27 শেষ হয় $1-এ: $2আপনার রিটার্ন $3-এর মধ্যে জমা দিতে হবে$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'আপনার রিটার্ন $1-এর মধ্যে জমা দিতে হবে: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'বিলম্বিত রিটার্ন $1 পর্যন্ত খোলা: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'বিলম্বিত রিটার্নের সময় $1-এ শেষ হয়েছে: $2আপডেটেড রিটার্ন বা দেরি মাফ$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'আপনার রিটার্ন সংশোধন করুন: $1$2 পর্যন্ত খোলা$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'সংশোধনের সময় $1-এ শেষ: $2আপডেটেড রিটার্ন$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27-এর রিটার্ন কর বছর শেষ হওয়ার পরেই জমা দেওয়া যায়, যখন ই-ফাইলিং পোর্টালে তার ফর্ম আসে। $1-এর মধ্যে জমা দিলে লেট ফি লাগবে না, দেরির সুদও না।'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1-এর মধ্যে জমা দিলে লেট ফি লাগবে না, দেরির সুদও না।'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'শেষ তারিখ ছিল $1। এখন জমা দেওয়া রিটার্নে $2 লেট ফি (ধারা 428(a)) লাগে, আর শেষ তারিখে না-মেটানো করের ওপর প্রতি মাস বা মাসের অংশে $3 সুদ (ধারা 423)। $4লেট ফাইলিং ফি ক্যালকুলেটর$5 দেখুন।'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27-এর আপডেটেড রিটার্ন (ধারা 263(6)) $1 পর্যন্ত খোলা। এতে কর যোগ হতে হবে: এটা আপনার কর কমাতে বা রিফান্ড বাড়াতে পারে না, আর বছরে একটাই হয়। $2-এর মধ্যে জমা দিলে কর আর সুদের $3 বাড়তি কর লাগে (ধারা 267(5))। $4আপডেটেড রিটার্ন ক্যালকুলেটর$5 দেখুন।'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'দেরি মাফের পরে রিটার্ন: রিফান্ড নেওয়ার বা ক্ষতি পরের বছরে নেওয়ার থাকলে, আর সত্যিকারের অসুবিধা থাকলে, আপনি দেরি মাফ (condonation) চাইতে পারেন আর অনুমোদনের পরেই রিটার্ন জমা দিতে পারেন। রিটার্ন ফাইলিং গাইডে $1দেরি মাফের পরে ফাইলিং$2 দেখুন।'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1-এর মধ্যে সংশোধন করলে কোনো ফি নেই; এটা কর বছর শেষের নয় মাস পরের তারিখ। তারপর ফি $2 (ধারা 428(b))।'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1-এর পরে, অর্থাৎ কর বছর শেষের নয় মাস পরে, সংশোধিত রিটার্নে $2 ফি লাগে (ধারা 428(b))।'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'সংশোধিত রিটার্ন আপনার জমা দেওয়া রিটার্নের জায়গা নেয়: আয়, ছাড়, TDS ক্রেডিট বা বিবরণ। $1সংশোধিত রিটার্ন যাচাই$2 দেখুন।'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'কোনো ভুল পেলে সংশোধিত রিটার্ন $1 পর্যন্ত খোলা। $2সংশোধিত রিটার্ন যাচাই$3 দেখুন।'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'সংশোধনের সময় $1-এ শেষ। বাদ পড়া আয় পেলে আপডেটেড রিটার্ন $2 পর্যন্ত খোলা।'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'আপডেটেড রিটার্নের সময় ছিল $1 পর্যন্ত। তারপরেও বিভাগ আবার মূল্যায়ন করতে পারে।'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'তারিখ পেরোলে বিলম্বিত রিটার্ন $1 পর্যন্ত খোলা, $2 লেট ফি (ধারা 428(a)) আর না-মেটানো করের ওপর মাসে $3 সুদসহ (ধারা 423)।'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 বাকি করের ওপর সুদ: $4 পর্যন্ত $3 মাসে $2, আর $6-এ জমা দিলে $5।'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 পর্যন্ত খোলা (জমা দেওয়া রিটার্নের পরে হয়তো $2-এর পরের দিন থেকেই: পোর্টালে দেখুন)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 পর্যন্ত খোলা'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 থেকে বন্ধ'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1-এর পরের দিন থেকে'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 ফি, সঙ্গে সুদ'),
    ('^(₹[\\d,]+) fee$',
     '$1 ফি'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 পর্যন্ত কোনো ফি নেই'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 থেকে $2 বাড়তি কর'),
    ('^(\\d+%) more tax$',
     '$1 বাড়তি কর'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 তারিখে দেখা। যেকোনো রিটার্ন $2 দিনের মধ্যে ই-ভেরিফাই করুন, নইলে তা জমা হয়নি বলে ধরা হয়। এটি তথ্য, পরামর্শ নয়: যে বছরের মূল্যায়ন চলছে, তার জন্য চার্টার্ড অ্যাকাউন্ট্যান্টকে জিজ্ঞেস করুন।'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27-এর রিটার্নে আমার পথ: $1'),
]
