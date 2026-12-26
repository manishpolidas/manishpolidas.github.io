"""as page as/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='অনুপালন জৰিমনা বিচাৰক',
    title='সময়ত দাখিল নকৰিলে আয়কৰ মাচুল আৰু জৰিমনা: পৰিমাণ আৰু সৰ্বোচ্চ সীমা' + " | " + C.SITE_NAME,
    desc='ৰিটাৰ্ণ, TDS ষ্টেটমেণ্ট, টেক্স অডিট, SFT বা জাননী বাদ পৰিল? আয়কৰ আইন, 2025 অনুসৰি মাচুল বা জৰিমনা, তাৰ সৰ্বোচ্চ সীমা আৰু ধাৰা।',
    blurb='ৰিটাৰ্ণ, TDS ষ্টেটমেণ্ট, টেক্স অডিট বা জাননী বাদ পৰিল? মাচুল বা জৰিমনা, আৰু সেয়া সৰ্বোচ্চ কিমান হ’ব পাৰে।',
    h1='অনুপালন জৰিমনা বিচাৰক',
    lede='কি বাদ পৰিল আৰু কিমান পলম হ’ল বাছক। ই মাচুল নে জৰিমনা, পৰিমাণ, সৰ্বোচ্চ সীমা আৰু ধাৰা দেখিব। য’ত আন কেলকুলেটৰে সম্পূৰ্ণ হিচাপ কৰে, তাত তাৰ লিংক পাব।',
    small='টেক্স অডিট আৰু ধাৰা 172 প্ৰতিবেদনৰ মাচুলত 30 দিনলৈকে পলমক “এমাহলৈকে” বুলি ধৰা হৈছে। ই আইনৰ পৰিমাণ দেখুৱায়; কিছুমান জৰিমনাত বিষয়াই কম লগাব পাৰে, বা যুক্তিসংগত কাৰণ থাকিলে একো নালাগে। ' + SHORT,
    secs=[
        ('এক নজৰত মাচুল আৰু জৰিমনা', [
            'পলমকৈ ৰিটাৰ্ণ: মুঠ আয় ₹5,00,000 লৈকে হ’লে মাচুল ₹1,000, নহ’লে ₹5,000 (ধাৰা 428(a), পুৰণি 234F); ন মাহৰ পিছত সংশোধিত ৰিটাৰ্ণতো একে মাচুল (ধাৰা 428(b))। পলমকৈ TDS বা TCS ষ্টেটমেণ্ট: দিনে ₹200, ষ্টেটমেণ্টৰ TDS লৈকে (ধাৰা 427(1), পুৰণি 234E); এমাহতকৈ বেছি পলম হ’লে ₹10,000 ৰ পৰা ₹1,00,000 জৰিমনাও (ধাৰা 461)।',
            'টেক্স অডিট প্ৰতিবেদন: এমাহলৈকে পলমত ₹75,000, তাৰ পিছত ₹1,50,000 (ধাৰা 428(c), পুৰণি 271B)। ধাৰা 172 প্ৰতিবেদন: ₹50,000 আৰু ₹1,00,000 (ধাৰা 428(d))। SFT: দিনে ₹200, সৰ্বোচ্চ ₹1,00,000 (ধাৰা 427(3)); জাননীৰ পিছতো দাখিল নকৰিলে দিনে ₹1,000, সৰ্বোচ্চ ₹1,00,000 (ধাৰা 454)।',
            'আধাৰ-PAN পলমকৈ সংযোগ: ₹1,000 (ধাৰা 430, নিয়ম 158(10))। হিচাপৰ বহী নাৰাখিলে: ₹25,000 (ধাৰা 441)। ধাৰা 268(1) ৰ জাননীৰ উত্তৰ নিদিলে: প্ৰতিটো ত্ৰুটিত ₹10,000 (ধাৰা 465(1)(d))। TDS নাকাটিলে: সেই কৰৰ সমান (ধাৰা 448)। সীমাতকৈ বেছি নগদ লেনদেন: সেই পৰিমাণৰ সমান (ধাৰা 450, 451, 453)। কম আয় দেখুওৱা: তাৰ ওপৰৰ কৰৰ 50%, ভুল তথ্যত 200% (ধাৰা 439)।',
        ]),
        ('মাচুল নে জৰিমনা?', [
            'মাচুল (ধাৰা 427 ৰ পৰা 430) পলম হোৱাৰ লগে লগে আইন অনুসৰি লাগে, আৰু দাখিলৰ আগতে দিব লাগে। ধাৰা 470 ৰ যুক্তিসংগত কাৰণৰ ৰেহাই জৰিমনাৰ বাবে, মাচুলৰ বাবে নহয়, আইন পঢ়ি আমি এনেদৰে বুজিছোঁ। জৰিমনা শুনানিৰ পিছত আদেশেৰে লগোৱা হয় (ধাৰা 471)। বিত্ত আইন, 2026 এ টেক্স অডিট, ধাৰা 172 প্ৰতিবেদন আৰু পলমকৈ SFT ৰ পুৰণি জৰিমনাক কৰ বৰ্ষ 2026-27 ৰ পৰা নিৰ্দিষ্ট মাচুল কৰিলে।',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'কি হ’ল',
    'What did you miss?':
        'কি বাদ পৰিল?',
    'Income tax return filed after the due date':
        'শেষ তাৰিখৰ পিছত আয়কৰ ৰিটাৰ্ণ দাখিল',
    'Revised return filed more than nine months after the tax year':
        'কৰ বৰ্ষৰ ন মাহতকৈ বেছি পিছত সংশোধিত ৰিটাৰ্ণ',
    'TDS or TCS statement filed late':
        'TDS বা TCS ষ্টেটমেণ্ট পলমকৈ দাখিল',
    'TDS not deducted or not paid':
        'TDS কটা হোৱা নাই বা জমা হোৱা নাই',
    'Tax audit report late or not filed':
        'টেক্স অডিট প্ৰতিবেদন পলম বা দাখিল হোৱা নাই',
    'Section 172 accountant’s report late (transfer pricing)':
        'ধাৰা 172 ৰ একাউণ্টেণ্ট প্ৰতিবেদন পলম (ট্ৰেন্সফাৰ প্ৰাইচিং)',
    'Statement of financial transactions (SFT) filed late':
        'বিত্তীয় লেনদেনৰ ষ্টেটমেণ্ট (SFT) পলমকৈ দাখিল',
    'SFT still not filed after a notice':
        'জাননীৰ পিছতো SFT দাখিল হোৱা নাই',
    'Aadhaar not linked to PAN in time':
        'আধাৰ সময়ত PAN ৰ সৈতে সংযোগ হোৱা নাই',
    'Books of account not kept':
        'হিচাপৰ বহী ৰখা হোৱা নাই',
    'Notice under section 268(1) not answered':
        'ধাৰা 268(1) ৰ জাননীৰ উত্তৰ দিয়া হোৱা নাই',
    'Cash loan, receipt or repayment over the limit':
        'সীমাতকৈ বেছি নগদ ঋণ, প্ৰাপ্তি বা পৰিশোধ',
    'Income under-reported in the return':
        'ৰিটাৰ্ণত কম আয় দেখুওৱা হৈছে',
    'Days late':
        'পলমৰ দিন',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'টেক্স অডিট প্ৰতিবেদন, ধাৰা 172 প্ৰতিবেদন আৰু SFT ৰ বাবে: শেষ তাৰিখৰ পৰা (বা জাননীৰ সময় শেষ হোৱাৰ পৰা) দাখিলৰ দিনলৈকে দিন',
    'Amount involved':
        'সংশ্লিষ্ট পৰিমাণ',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'পলমকৈ সংশোধিত ৰিটাৰ্ণৰ বাবে মুঠ আয়; TDS ৰ বাবে নকটা বা জমা নকৰা কৰ; নগদ ঋণ, প্ৰাপ্তি বা পৰিশোধৰ বাবে নগদ পৰিমাণ',
    'Fee or penalty':
        'মাচুল বা জৰিমনা',
    'Pick what you missed.':
        'কি বাদ পৰিল বাছক।',
    'Days and amounts can’t be below zero.':
        'দিন আৰু পৰিমাণ শূন্যতকৈ কম হ’ব নোৱাৰে।',
    'Enter the number of days late.':
        'পলমৰ দিনৰ সংখ্যা দিয়ক।',
    'Enter your total income for the year.':
        'বছৰৰ মুঠ আয় দিয়ক।',
    'Enter the tax not deducted or not paid.':
        'নকটা বা জমা নকৰা কৰ দিয়ক।',
    'Enter the cash amount.':
        'নগদ পৰিমাণ দিয়ক।',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'প্ৰায় এমাহ: এই পৃষ্ঠাই 30 দিনলৈকে এমাহ বুলি ধৰে। 28 ৰ পৰা 31 দিনৰ পলম মাহ অনুসৰি যিকোনো ফালে পৰিব পাৰে।',
    'Fixed amount':
        'নিৰ্দিষ্ট পৰিমাণ',
    'The TDS or TCS in the statement':
        'ষ্টেটমেণ্টৰ TDS বা TCS',
    'The tax not deducted or not paid':
        'নকটা বা জমা নকৰা কৰ',
    'Fixed amount for each default':
        'প্ৰতিটো ত্ৰুটিত নিৰ্দিষ্ট পৰিমাণ',
    'The amount in cash':
        'নগদ পৰিমাণ',
    'Set by the tax on the under-reported income':
        'কম দেখুওৱা আয়ৰ ওপৰৰ কৰ অনুসৰি',
    'Equal to the tax not deducted or not paid':
        'নকটা বা জমা নকৰা কৰৰ সমান',
    'Equal to the amount taken, received or repaid in cash':
        'নগদত লোৱা, পোৱা বা ঘূৰাই দিয়া পৰিমাণৰ সমান',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'আপোনাৰ বাবে ৰিটাৰ্ণ দাখিল বাধ্যতামূলক নহ’লে কোনো মাচুল নাই। বাকী কৰত মাহে 1% সুত বেলেগে (ধাৰা 423)।',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'কৰ বৰ্ষ শেষ হোৱাৰ ন মাহতকৈ বেছি পিছত দাখিল কৰা সংশোধিত ৰিটাৰ্ণত লাগে। ধাৰা 263(5) এ বাৰ মাহলৈকে সংশোধিত ৰিটাৰ্ণৰ অনুমতি দিয়ে।',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'নকটা বা পলমকৈ জমা TDS ত সুতো লাগে (ধাৰা 398(3))।',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'বিত্ত আইন, 2026 এ এই জৰিমনাক কৰ বৰ্ষ 2026-27 ৰ পৰা নিৰ্দিষ্ট মাচুল কৰিলে।',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'ধাৰা 508(7) ৰ জাননীৰ পিছতো দাখিল নহ’লে ধাৰা 454 ৰ জৰিমনাও লাগিব পাৰে: চাবলৈ সেই বিকল্পটো বাছক।',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'আয়কৰ নিয়মাৱলী, 2026 ৰ নিয়ম 158(10) এ এই মাচুল নিৰ্ধাৰণ কৰে। মাচুল দি আধাৰ সংযোগ নকৰালৈকে আপোনাৰ PAN নিষ্ক্ৰিয় থাকে (নিয়ম 162)।',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'পলম হ’লেও জাননীৰ উত্তৰ দিয়ক, আৰু উত্তৰৰ প্ৰমাণ ৰাখক।',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'নগদ সীমা খাটে নে নাই সেয়া পৰিমাণ, ব্যক্তি আৰু ধনৰ প্ৰকাৰৰ ওপৰত নিৰ্ভৰ কৰে: আগবঢ়াৰ আগতে পৰীক্ষা কৰক।',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'কৰ, সুত আৰু অতিৰিক্ত আয়কৰ দি আপীল নকৰিলে ৰেহাইৰ পথ মুকলি (ধাৰা 440)।',
    'Fee':
        'মাচুল',
    'Penalty':
        'জৰিমনা',
    'Penalty that can be imposed':
        'লগাব পৰা জৰিমনা',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'তলত লিংক কৰা কেলকুলেটৰে সম্পূৰ্ণ হিচাপ কৰে, য’ত খাটে তাত সুতসহ।',
    'A fee is due by law once you are late, and is paid before you file.':
        'পলম হোৱাৰ লগে লগে মাচুল আইন অনুসৰি লাগে, আৰু দাখিলৰ আগতে দিব লাগে।',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'জৰিমনা শুনানিৰ পিছত আদেশেৰে লগোৱা হয় (ধাৰা 471)। যুক্তিসংগত কাৰণ দেখুৱালে নালাগে (ধাৰা 470)।',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'জৰিমনা শুনানিৰ পিছত আদেশেৰে লগোৱা হয় (ধাৰা 471)। ধাৰা 470 ৰ যুক্তিসংগত কাৰণৰ ৰেহাই ইয়াত নাখাটে।',
    'Section (Income-tax Act, 2025)':
        'ধাৰা (আয়কৰ আইন, 2025)',
    'Old section (1961 Act)':
        'পুৰণি ধাৰা (1961 আইন)',
    'Rule':
        'নিয়ম',
    'Most it can be':
        'সৰ্বোচ্চ',
    'Total income':
        'মুঠ আয়',
    'Amount':
        'পৰিমাণ',
    'Worked out on another calculator':
        'হিচাপ আন কেলকুলেটৰত',
    'Work out the full sum:':
        'সম্পূৰ্ণ হিচাপ কৰক:',
    'Late filing fee and interest calculator':
        'পলমকৈ ৰিটাৰ্ণৰ মাচুল আৰু সুত কেলকুলেটৰ',
    'Revised return checker':
        'সংশোধিত ৰিটাৰ্ণ পৰীক্ষা',
    'TDS late interest and fee calculator':
        'TDS পলমৰ সুত আৰু মাচুল কেলকুলেটৰ',
    'Tax audit checker':
        'টেক্স অডিট পৰীক্ষা',
    'Books of account checker':
        'হিচাপৰ বহী পৰীক্ষা',
    'Cash rules checker':
        'নগদ নিয়ম পৰীক্ষা',
    'Penalty and waiver calculator':
        'জৰিমনা আৰু ৰেহাই কেলকুলেটৰ',
    'Item':
        'বিষয়',
    'Value':
        'মূল্য',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'মুঠ আয় $2 লৈকে হ’লে $1, নহ’লে $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'ষ্টেটমেণ্ট পলমৰ প্ৰতিদিনে $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'এমাহতকৈ বেছি পলম হ’লে বা দাখিলেই নহ’লে $1 ৰ পৰা $2 লৈকে জৰিমনাও লাগিব পাৰে (ধাৰা 461)।'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'এমাহলৈকে পলমত $1, তাৰ পিছত $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'জাননীৰ সময় শেষ হোৱাৰ পিছত দিনে $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'নিৰ্দিষ্ট $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'প্ৰতিটো ত্ৰুটিত $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'কম দেখুওৱা আয়ৰ ওপৰৰ কৰৰ $1, ভুল তথ্য হ’লে $2'),
    ('^(\\d+) days?$',
     '$1 দিন'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
