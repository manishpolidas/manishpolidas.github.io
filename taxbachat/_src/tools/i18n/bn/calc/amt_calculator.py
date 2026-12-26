"""bn page bn/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='বিকল্প ন্যূনতম কর (AMT) ক্যালকুলেটর',
    title='বিকল্প ন্যূনতম কর (AMT) ক্যালকুলেটর: ফার্ম, LLP ও অন্যদের জন্য' + " | " + C.SITE_NAME,
    desc='ধারা 206(2) অনুযায়ী 2026-27-এর বিকল্প ন্যূনতম কর: সমন্বিত মোট আয়, সাধারণ করের সঙ্গে তুলনা, আর পরের বছরে নেওয়া ক্রেডিট।',
    blurb='লাভের উপর ছাড় নেওয়া ফার্ম, LLP, সমবায় সমিতি বা ব্যক্তির জন্য: বিকল্প ন্যূনতম কর, তা সাধারণ করের চেয়ে বেশি কি না, আর পরের বছরে যাওয়া ক্রেডিট।',
    h1='বিকল্প ন্যূনতম কর (AMT) ক্যালকুলেটর',
    lede='লাভের উপর ছাড় নেওয়া ফার্ম, LLP, সমবায় সমিতি বা ব্যক্তিকে সমন্বিত মোট আয়ের অন্তত {rate} কর দিতে হয়। বছরের হিসাব দিন, দেখুন AMT আপনার সাধারণ করের চেয়ে বেশি কি না, আর কত ক্রেডিট থাকে।'.format(**R),
    small='কর বছর 2026-27, ভারতের বাসিন্দা, সব আয় সাধারণ হারে (বিশেষ হারের মূলধনী লাভ নেই), আর কোনো বিদেশি কর ক্রেডিট নেই। সাধারণ কর আর AMT দুটোতেই সারচার্জ (প্রান্তিক ছাড় সহ) ও সেস ধরা হয়েছে, যেমন রিটার্ন ফর্মে হয়ে এসেছে; চার্টার্ড অ্যাকাউন্ট্যান্টের সঙ্গে মিলিয়ে নিন।' + ' ' + SHORT,
    secs=[
        ('কীভাবে কাজ করে', [
            'সমন্বিত মোট আয়: মোট আয়, তার সঙ্গে ধারা 138 থেকে 152 (149 নয়)-এর ছাড়, আর ধারা 46-এর ছাড় থেকে ওই সম্পদে যে অবচয় পাওয়া যেত তা বাদ দিয়ে (ধারা 206(2)(b)(i))।',
            'AMT: সমন্বিত মোট আয়ের {rate}; সমবায় সমিতির জন্য {coop}, আর শুধু রূপান্তরযোগ্য বিদেশি মুদ্রায় আয় করা IFSC ইউনিটের জন্য {ifsc}। সাধারণ করের মতোই সারচার্জ ও সেস যোগ হয়।'.format(**R),
            'কোনটা দেবেন: সাধারণ কর AMT-এর চেয়ে কম হলে আপনি AMT দেবেন (ধারা 206(2)(a))।',
            'ক্রেডিট: সাধারণ করের চেয়ে বেশি দেওয়া AMT ক্রেডিট হয়। পরের কোনো বছরে, যখন সাধারণ কর AMT-এর চেয়ে বেশি, সেই পার্থক্য পর্যন্ত তা সমন্বয় হয়, সর্বোচ্চ {yrs} কর বছর। এর উপর সুদ মেলে না।'.format(**R),
        ]),
        ('কার উপর প্রযোজ্য নয়', [
            'যিনি ধারা 138 থেকে 152 (149 ছাড়া) বা ধারা 46-এ কোনো ছাড় নেন না।',
            'নতুন কর ব্যবস্থা (ধারা 202), আর ধারা 203 বা 204-এর হার বেছে নেওয়া সমবায় সমিতি (এই ক্যালকুলেটর সমিতিকে সাধারণ হারে ধরে)।',
            'যে ব্যক্তি বা HUF-এর সমন্বিত মোট আয় {free} পর্যন্ত।'.format(**R),
            'কোম্পানি: তাদের এর বদলে বুক প্রফিটের উপর ন্যূনতম বিকল্প কর (MAT) লাগে (ধারা 206(1))।',
        ]),
        ('প্রশ্ন', [
            'LLP কেন AMT দেবে? স্টার্টআপ ছাড় (ধারা 140) নেওয়া LLP-র সাধারণ কর AMT-এর অনেক নিচে নেমে যেতে পারে। তখন সে AMT দেয়, আর বাড়তি টাকা পরে ক্রেডিট হিসেবে ফেরত কাজে লাগে।',
            'রিপোর্ট লাগে কি? হ্যাঁ: নির্ধারিত তারিখের আগে Form No. 67 (নিয়ম 138)-এ অ্যাকাউন্ট্যান্টের রিপোর্ট (ধারা 206(2)(j))।',
            'যে বছর AMT প্রযোজ্য নয়, সে বছর কি পুরনো ক্রেডিট কাজে লাগানো যায়? হ্যাঁ, সাধারণ কর থেকে AMT বাদ দিলে যা থাকে, ততটা পর্যন্ত (ধারা 206(2)(i))।',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'কে দেবেন',
    'You are':
        'আপনি',
    'An individual':
        'ব্যক্তি',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'ফার্ম বা LLP',
    'A co-operative society':
        'সমবায় সমিতি',
    'Tax regime':
        'কর ব্যবস্থা',
    'Old regime':
        'পুরনো ব্যবস্থা',
    'New regime':
        'নতুন ব্যবস্থা',
    'Individuals and HUFs only':
        'শুধু ব্যক্তি ও HUF',
    'Age on 31 March 2027':
        '31 মার্চ 2027-এ বয়স',
    'Individuals only':
        'শুধু ব্যক্তি',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'আপনি কি IFSC-তে এমন ইউনিট যা শুধু রূপান্তরযোগ্য বিদেশি মুদ্রায় আয় করে?',
    'Tax year 2026-27':
        'কর বছর 2026-27',
    'Total income':
        'মোট আয়',
    'After all deductions':
        'সব ছাড়ের পরে',
    'Deductions under sections 138 to 152':
        'ধারা 138 থেকে 152-এর ছাড়',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'স্টার্টআপ, পরিকাঠামো ও লাভের উপর অন্য ছাড় (পুরনো 80-IA থেকে 80RRB), ধারা 149 নয়',
    'Section 46 deduction':
        'ধারা 46-এর ছাড়',
    'Capital spending of a specified business (old 35AD)':
        'নির্দিষ্ট ব্যবসার মূলধনী খরচ (পুরনো 35AD)',
    'Depreciation those assets would have got':
        'ওই সম্পদে যে অবচয় পাওয়া যেত',
    'Under section 33':
        'ধারা 33 অনুযায়ী',
    'AMT credit from earlier years':
        'আগের বছরগুলোর AMT ক্রেডিট',
    'AMT credit brought forward':
        'আগের বছর থেকে আনা AMT ক্রেডিট',
    'Your alternate minimum tax':
        'আপনার বিকল্প ন্যূনতম কর',
    'Enter your total income and the deductions you claimed.':
        'আপনার মোট আয় আর নেওয়া ছাড়গুলো লিখুন।',
    'Firm, company or sole proprietor: tax compared':
        'ফার্ম, কোম্পানি না একক মালিকানা: করের তুলনা',
    'Tax saved by the section 46 write-off':
        'ধারা 46-এর পুরো ছাড়ে কর সাশ্রয়',
    'Work out your advance tax':
        'আপনার অগ্রিম কর হিসাব করুন',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'AMT তখনই প্রযোজ্য যখন আপনি ধারা 138 থেকে 152 (149 ছাড়া) বা ধারা 46-এ ছাড় নেন (ধারা 206(2)(c))।',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'নতুন কর ব্যবস্থায় AMT প্রযোজ্য নয় (ধারা 206(2)(d)(ii))।',
    'Adjusted total income':
        'সমন্বিত মোট আয়',
    'Regular tax':
        'সাধারণ কর',
    'Tax payable':
        'দেয় কর',
    'AMT credit made this year':
        'এ বছরে তৈরি AMT ক্রেডিট',
    'AMT credit set off this year':
        'এ বছরে সমন্বয় করা AMT ক্রেডিট',
    'AMT credit carried forward':
        'পরের বছরে নেওয়া AMT ক্রেডিট',
    'As you entered':
        'আপনি যেমন লিখেছেন',
    'Add: deductions under sections 138 to 152':
        'যোগ: ধারা 138 থেকে 152-এর ছাড়',
    'Section 206(2)(b)(i)(I)':
        'ধারা 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'যোগ: ধারা 46-এর ছাড়, অবচয় বাদে',
    'Section 206(2)(b)(i)':
        'ধারা 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'সাধারণ কর, সারচার্জ ও সেস সহ',
    'On total income':
        'মোট আয়ের উপর',
    'AMT, with surcharge and cess':
        'AMT, সারচার্জ ও সেস সহ',
    'Less: AMT credit set off':
        'বাদ: সমন্বয় করা AMT ক্রেডিট',
    'Up to regular tax less AMT, section 206(2)(g)':
        'সাধারণ কর থেকে AMT বাদ দিলে যা থাকে, ততটা পর্যন্ত, ধারা 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, ধারা 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'নির্ধারিত তারিখের আগে Form No. 67 (নিয়ম 138)-এ অ্যাকাউন্ট্যান্টের রিপোর্ট লাগবে (ধারা 206(2)(j))।',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'এ বছর কোনো ক্রেডিট সমন্বয় করা যাবে না: সাধারণ কর AMT-এর চেয়ে বেশি নয়।',
    'Regular tax is worked out in the old regime, at slab rates.':
        'সাধারণ কর পুরনো ব্যবস্থায়, স্ল্যাব হারে হিসাব করা হয়েছে।',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT ক্রেডিটের উপর কোনো সুদ মেলে না (ধারা 206(2)(f))।',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'আপনি বিকল্প ন্যূনতম কর দেবেন: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'আপনি সাধারণ কর দেবেন: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'এটা আপনার $2 সাধারণ করের চেয়ে $1 বেশি। এই $3 পরের বছরগুলোর জন্য ক্রেডিট, যখন সাধারণ কর AMT-এর চেয়ে বেশি হবে, সর্বোচ্চ $4 কর বছর।'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT প্রযোজ্য নয়: আপনার সমন্বিত মোট আয় $1-এর বেশি নয় (ধারা 206(2)(d)(iii))।'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 সাধারণ কর $2 AMT-এর চেয়ে কম নয়, তাই AMT দিতে হবে না।'),
    ('^AMT at ([\\d.]+%)$',
     '$1 হারে AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'সমন্বিত মোট আয়ের $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
