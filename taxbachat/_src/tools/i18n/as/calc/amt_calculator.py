"""as page as/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='বিকল্প ন্যূনতম কৰ (AMT) কেলকুলেটৰ',
    title='বিকল্প ন্যূনতম কৰ (AMT) কেলকুলেটৰ: ফাৰ্ম, LLP আৰু আনৰ বাবে' + " | " + C.SITE_NAME,
    desc='ধাৰা 206(2) অনুসৰি 2026-27ৰ বিকল্প ন্যূনতম কৰ: সমন্বিত মুঠ আয়, সাধাৰণ কৰৰ সৈতে তুলনা, আৰু আগলৈ নিয়া ক্ৰেডিট।',
    blurb='লাভৰ ওপৰত কৰ্তন লোৱা ফাৰ্ম, LLP, সমবায় সমিতি বা ব্যক্তিৰ বাবে: বিকল্প ন্যূনতম কৰ, ই সাধাৰণ কৰতকৈ বেছি নেকি, আৰু আগলৈ যোৱা ক্ৰেডিট।',
    h1='বিকল্প ন্যূনতম কৰ (AMT) কেলকুলেটৰ',
    lede='লাভৰ ওপৰত কৰ্তন লোৱা ফাৰ্ম, LLP, সমবায় সমিতি বা ব্যক্তিয়ে সমন্বিত মুঠ আয়ৰ অন্ততঃ {rate} কৰ দিব লাগে। বছৰৰ হিচাপ দিয়ক আৰু চাওক AMT আপোনাৰ সাধাৰণ কৰতকৈ বেছি নেকি, আৰু কিমান ক্ৰেডিট বাকী থাকে।'.format(**R),
    small='কৰ বছৰ 2026-27, বাসিন্দা, সকলো আয় সাধাৰণ হাৰত (বিশেষ হাৰৰ মূলধনী লাভ নাই), আৰু কোনো বিদেশী কৰ ক্ৰেডিট নাই। সাধাৰণ কৰ আৰু AMT দুয়োটাতে চাৰ্চাৰ্জ (প্ৰান্তিক ৰেহাইসহ) আৰু চেছ ধৰা হৈছে, ৰিটাৰ্ণ ফৰ্মত ধৰাৰ দৰে; চাৰ্টাৰ্ড একাউণ্টেণ্টৰ পৰা নিশ্চিত কৰক।' + ' ' + SHORT,
    secs=[
        ('ই কেনেকৈ কাম কৰে', [
            'সমন্বিত মুঠ আয়: মুঠ আয়, তাত ধাৰা 138ৰ পৰা 152 (149 নহয়)ৰ কৰ্তন যোগ কৰি, আৰু ধাৰা 46ৰ কৰ্তনৰ পৰা সেই সম্পত্তিয়ে পাব পৰা অৱক্ষয় বাদ দি (ধাৰা 206(2)(b)(i))।',
            'AMT: সমন্বিত মুঠ আয়ৰ {rate}; সমবায় সমিতিৰ বাবে {coop}, আৰু কেৱল ৰূপান্তৰযোগ্য বিদেশী মুদ্ৰাত উপাৰ্জন কৰা IFSC গোটৰ বাবে {ifsc}। সাধাৰণ কৰৰ দৰে চাৰ্চাৰ্জ আৰু চেছ যোগ হয়।'.format(**R),
            "কোনটো দিব: সাধাৰণ কৰ AMTতকৈ কম হ'লে আপুনি AMT দিয়ে (ধাৰা 206(2)(a))।",
            "ক্ৰেডিট: সাধাৰণ কৰতকৈ বেছি দিয়া AMT ক্ৰেডিট হয়। পিছৰ কোনো বছৰত সাধাৰণ কৰ AMTতকৈ বেছি হ'লে, সেই পাৰ্থক্যলৈকে ই সমন্বয় হয়, সৰ্বাধিক {yrs} কৰ বছৰ। ইয়াত সুত পোৱা নাযায়।".format(**R),
        ]),
        ('ই কাৰ ওপৰত প্ৰযোজ্য নহয়', [
            'যিয়ে ধাৰা 138ৰ পৰা 152 (149 বাদে) বা ধাৰা 46ৰ অধীনত কোনো কৰ্তন নলয়।',
            'নতুন কৰ ব্যৱস্থা (ধাৰা 202), আৰু ধাৰা 203 বা 204ৰ হাৰ বাছি লোৱা সমবায় সমিতি (এই কেলকুলেটৰে সমিতিক সাধাৰণ হাৰত ধৰে)।',
            'যি ব্যক্তি বা HUFৰ সমন্বিত মুঠ আয় {free}লৈকে।'.format(**R),
            'কোম্পানী: সিহঁতৰ বাবে ইয়াৰ সলনি বুক প্ৰফিটৰ ওপৰত ন্যূনতম বিকল্প কৰ (MAT) আছে (ধাৰা 206(1))।',
        ]),
        ('প্ৰশ্ন', [
            'LLPয়ে কিয় AMT দিব? ষ্টাৰ্টআপ কৰ্তন (ধাৰা 140) লোৱা LLPৰ সাধাৰণ কৰ AMTতকৈ বহুত তললৈ নামিব পাৰে। তেতিয়া ই AMT দিয়ে, আৰু অতিৰিক্ত ধন পিছত ক্ৰেডিট হিচাপে উভতি কামত আহে।',
            'প্ৰতিবেদন লাগে নেকি? হয়: নিৰ্ধাৰিত তাৰিখৰ আগতে Form No. 67 (নিয়ম 138)ত একাউণ্টেণ্টৰ প্ৰতিবেদন (ধাৰা 206(2)(j))।',
            'যি বছৰত AMT প্ৰযোজ্য নহয়, সেই বছৰত পুৰণি ক্ৰেডিট ব্যৱহাৰ কৰিব পাৰি নেকি? পাৰি, সাধাৰণ কৰৰ পৰা AMT বাদ দিলে যিমান থাকে সিমানলৈকে (ধাৰা 206(2)(i))।',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'কোনে দিয়ে',
    'You are':
        'আপুনি',
    'An individual':
        'ব্যক্তি',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'ফাৰ্ম বা LLP',
    'A co-operative society':
        'সমবায় সমিতি',
    'Tax regime':
        'কৰ ব্যৱস্থা',
    'Old regime':
        'পুৰণি ব্যৱস্থা',
    'New regime':
        'নতুন ব্যৱস্থা',
    'Individuals and HUFs only':
        'কেৱল ব্যক্তি আৰু HUF',
    'Age on 31 March 2027':
        '31 মাৰ্চ 2027ত বয়স',
    'Individuals only':
        'কেৱল ব্যক্তি',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'আপুনি IFSCত এনে গোট নেকি যিয়ে কেৱল ৰূপান্তৰযোগ্য বিদেশী মুদ্ৰাত উপাৰ্জন কৰে?',
    'Tax year 2026-27':
        'কৰ বছৰ 2026-27',
    'Total income':
        'মুঠ আয়',
    'After all deductions':
        'সকলো কৰ্তনৰ পিছত',
    'Deductions under sections 138 to 152':
        'ধাৰা 138ৰ পৰা 152ৰ অধীনত কৰ্তন',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'ষ্টাৰ্টআপ, আন্তঃগাঁথনি আৰু লাভৰ ওপৰত আন কৰ্তন (পুৰণি 80-IAৰ পৰা 80RRB), ধাৰা 149 নহয়',
    'Section 46 deduction':
        'ধাৰা 46ৰ কৰ্তন',
    'Capital spending of a specified business (old 35AD)':
        'নিৰ্দিষ্ট ব্যৱসায়ৰ মূলধনী খৰচ (পুৰণি 35AD)',
    'Depreciation those assets would have got':
        'সেই সম্পত্তিয়ে পাব পৰা অৱক্ষয়',
    'Under section 33':
        'ধাৰা 33 অনুসৰি',
    'AMT credit from earlier years':
        'আগৰ বছৰবোৰৰ AMT ক্ৰেডিট',
    'AMT credit brought forward':
        'আগলৈ অনা AMT ক্ৰেডিট',
    'Your alternate minimum tax':
        'আপোনাৰ বিকল্প ন্যূনতম কৰ',
    'Enter your total income and the deductions you claimed.':
        'আপোনাৰ মুঠ আয় আৰু লোৱা কৰ্তনবোৰ দিয়ক।',
    'Firm, company or sole proprietor: tax compared':
        'ফাৰ্ম, কোম্পানী নে একক মালিকী: কৰৰ তুলনা',
    'Tax saved by the section 46 write-off':
        'ধাৰা 46ৰ সম্পূৰ্ণ কৰ্তনত কৰ সাঁচ',
    'Work out your advance tax':
        'আপোনাৰ অগ্ৰিম কৰ হিচাপ কৰক',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        "আপুনি ধাৰা 138ৰ পৰা 152 (149 বাদে) বা ধাৰা 46ৰ অধীনত কৰ্তন ল'লেহে AMT প্ৰযোজ্য হয় (ধাৰা 206(2)(c))।",
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'নতুন কৰ ব্যৱস্থাত AMT প্ৰযোজ্য নহয় (ধাৰা 206(2)(d)(ii))।',
    'Adjusted total income':
        'সমন্বিত মুঠ আয়',
    'Regular tax':
        'সাধাৰণ কৰ',
    'Tax payable':
        'দিবলগীয়া কৰ',
    'AMT credit made this year':
        'এই বছৰ হোৱা AMT ক্ৰেডিট',
    'AMT credit set off this year':
        'এই বছৰ সমন্বয় কৰা AMT ক্ৰেডিট',
    'AMT credit carried forward':
        'আগলৈ নিয়া AMT ক্ৰেডিট',
    'As you entered':
        'আপুনি দিয়াৰ দৰে',
    'Add: deductions under sections 138 to 152':
        'যোগ: ধাৰা 138ৰ পৰা 152ৰ কৰ্তন',
    'Section 206(2)(b)(i)(I)':
        'ধাৰা 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'যোগ: ধাৰা 46ৰ কৰ্তন, অৱক্ষয় বাদ দি',
    'Section 206(2)(b)(i)':
        'ধাৰা 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'সাধাৰণ কৰ, চাৰ্চাৰ্জ আৰু চেছসহ',
    'On total income':
        'মুঠ আয়ৰ ওপৰত',
    'AMT, with surcharge and cess':
        'AMT, চাৰ্চাৰ্জ আৰু চেছসহ',
    'Less: AMT credit set off':
        'বাদ: সমন্বয় কৰা AMT ক্ৰেডিট',
    'Up to regular tax less AMT, section 206(2)(g)':
        'সাধাৰণ কৰৰ পৰা AMT বাদ দিলে যিমান থাকে সিমানলৈকে, ধাৰা 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, ধাৰা 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'নিৰ্ধাৰিত তাৰিখৰ আগতে Form No. 67 (নিয়ম 138)ত একাউণ্টেণ্টৰ প্ৰতিবেদন লাগিব (ধাৰা 206(2)(j))।',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'এই বছৰ কোনো ক্ৰেডিট সমন্বয় কৰিব নোৱাৰি: সাধাৰণ কৰ AMTতকৈ বেছি নহয়।',
    'Regular tax is worked out in the old regime, at slab rates.':
        'সাধাৰণ কৰ পুৰণি ব্যৱস্থাত, স্লেব হাৰত হিচাপ কৰা হৈছে।',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT ক্ৰেডিটত কোনো সুত পোৱা নাযায় (ধাৰা 206(2)(f))।',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'আপুনি বিকল্প ন্যূনতম কৰ দিব: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'আপুনি সাধাৰণ কৰ দিব: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     "ই আপোনাৰ $2 সাধাৰণ কৰতকৈ $1 বেছি। এই $3 পিছৰ বছৰবোৰৰ বাবে ক্ৰেডিট, যেতিয়া সাধাৰণ কৰ AMTতকৈ বেছি হ'ব, সৰ্বাধিক $4 কৰ বছৰ।"),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT প্ৰযোজ্য নহয়: আপোনাৰ সমন্বিত মুঠ আয় $1তকৈ বেছি নহয় (ধাৰা 206(2)(d)(iii))।'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 সাধাৰণ কৰ $2 AMTতকৈ কম নহয়, সেয়েহে AMT দিব নালাগে।'),
    ('^AMT at ([\\d.]+%)$',
     '$1 হাৰত AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'সমন্বিত মুঠ আয়ৰ $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
