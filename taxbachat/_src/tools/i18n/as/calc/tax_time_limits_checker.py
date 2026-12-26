"""as page as/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='কৰ জাননীৰ সময়সীমা পৰীক্ষা',
    title='আয়কৰ জাননী সময়মতে আহিলনে? 2025ৰ আইনৰ সময়সীমা' + " | " + C.SITE_NAME,
    desc='জাননী, পৰীক্ষণৰ (scrutiny) নোটিচ, পুনৰ্নিৰ্ধাৰণৰ নোটিচ বা সংশোধন সময়মতে আহিলনে চাওক: আয়কৰ আইন, 2025ৰ ধাৰা 270, 282 আৰু 287।',
    blurb='নোটিচ সময়মতে আহিছেনে? জাননী, পৰীক্ষণৰ নোটিচ, পুনৰ্নিৰ্ধাৰণৰ নোটিচ আৰু সংশোধনৰ শেষ তাৰিখ।',
    h1='কৰ জাননীৰ সময়সীমা পৰীক্ষা',
    lede='জাননী (intimation), পৰীক্ষণৰ (scrutiny) নোটিচ, বাদ পৰা আয়ৰ (escaped income) নোটিচ বা সংশোধনৰ আদেশ পাইছে নেকি? কৰ বৰ্ষ, ৰিটাৰ্ণ দাখিলৰ তাৰিখ আৰু নোটিচত থকা তাৰিখ দিয়ক। প্ৰতিটো পদক্ষেপৰ বাবে আইনে দিয়া শেষ তাৰিখ, আৰু আপোনাৰ নোটিচ তাৰ ভিতৰত আহিলনে নাই দেখিব।',
    small='কৰ বৰ্ষ 2026-27ৰ পৰা আয়কৰ আইন, 2025ৰ সময়সীমা হিচাপ কৰে। কোনো বছৰৰ শেষৰ পৰা চাৰি বছৰ 31 মাৰ্চত, আৰু চাৰি বছৰ তিনি মাহ 30 জুনত শেষ হয় বুলি ধৰা হৈছে। এয়া আইনৰ আমাৰ বুজাবুজি, আপোনাৰ গোচৰৰ ৰায় নহয়। ' + SHORT,
    secs=[
        ('সময়সীমা', [
            'প্ৰক্ৰিয়াকৰণৰ পিছৰ জাননী: যি বিত্তীয় বছৰত ৰিটাৰ্ণ দাখিল কৰিছিল তাৰ শেষৰ পৰা ন মাহ (ধাৰা 270(4); পুৰণি 143(1))। পৰীক্ষণৰ (scrutiny) নোটিচ: সেই বিত্তীয় বছৰৰ শেষৰ পৰা তিনি মাহ (ধাৰা 270(9); পুৰণি 143(2))।',
            'কাৰণ দৰ্শোৱাৰ নোটিচ: কৰ বৰ্ষৰ শেষৰ পৰা চাৰি বছৰ; বাদ পৰা আয় ₹50 লাখ বা অধিক হ’লে ছয় বছৰ (ধাৰা 282(2); পুৰণি 148A)। বাদ পৰা আয়ৰ নোটিচ: চাৰি বছৰ তিনি মাহ, বা ₹50 লাখ বা অধিকত ছয় বছৰ তিনি মাহ (ধাৰা 282(1); পুৰণি 148)। কৰ বৰ্ষৰ শেষৰ পৰা এবছৰৰ ভিতৰত ইয়াৰ কোনো নোটিচ নাই (ধাৰা 282(3))।',
            'সংশোধন (rectification): যি বিত্তীয় বছৰত আদেশ বা জাননী জাৰি হৈছিল তাৰ শেষৰ পৰা চাৰি বছৰ (ধাৰা 287(8); পুৰণি 154)।',
        ]),
        ('ভৰসা কৰাৰ আগতে', [
            'এই পৃষ্ঠা কৰ বৰ্ষ 2026-27ৰ পৰা আগলৈ। আগৰ বছৰবোৰৰ বাবে আয়কৰ আইন, 1961 আৰু 2025ৰ আইনৰ পৰিৱৰ্তনৰ নিয়ম (ধাৰা 536)এ ঠিক কৰে: চাৰ্টাৰ্ড একাউণ্টেণ্টৰ দ্বাৰা পৰীক্ষা কৰাওক।',
            'আপীল বা আদালতৰ আদেশ, বা অনুমোদন পেনেলৰ (Approving Panel) নিৰ্দেশ কাৰ্যকৰী কৰিবলৈ নোটিচ যিকোনো সময়তে আহিব পাৰে (ধাৰা 283, বিত্ত আইন, 2026এ সলনি কৰা)।',
            'শেষ দিন কেনেকৈ গণা হ’ব, নোটিচৰ কোনটো তাৰিখ ধৰা হ’ব, আৰু পলমকৈ অহা নোটিচ অবৈধ নেকি, সেয়া আদালতে ঠিক কৰে। তাৰিখ ওচৰত হ’লে চাৰ্টাৰ্ড একাউণ্টেণ্টক লগ কৰক, আৰু উত্তৰ তথাপি সময়মতে দিয়ক।',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'কৰ বৰ্ষ আৰু আপোনাৰ ৰিটাৰ্ণ',
    'Before 2026-27':
        '2026-27ৰ আগৰ',
    'The year the income was earned':
        'যি বছৰত আয় হৈছিল',
    'Date you filed the return':
        'ৰিটাৰ্ণ দাখিলৰ তাৰিখ',
    'Blank if you have not filed':
        'দাখিল কৰা নাই যদি খালী ৰাখক',
    'The notice or order':
        'নোটিচ বা আদেশ',
    'What did you get?':
        'আপুনি কি পালে?',
    'Nothing yet: show the dates':
        'এতিয়াও একো নাই: তাৰিখবোৰ দেখুৱাওক',
    'Intimation after processing (section 270(1))':
        'প্ৰক্ৰিয়াকৰণৰ পিছৰ জাননী (ধাৰা 270(1))',
    'Scrutiny notice (section 270(8))':
        'পৰীক্ষণৰ (scrutiny) নোটিচ (ধাৰা 270(8))',
    'Notice to show cause (section 281)':
        'কাৰণ দৰ্শোৱাৰ নোটিচ (ধাৰা 281)',
    'Notice about escaped income (section 280)':
        'বাদ পৰা আয়ৰ নোটিচ (ধাৰা 280)',
    'Rectification order (section 287)':
        'সংশোধনৰ (rectification) আদেশ (ধাৰা 287)',
    'Date on the notice or order':
        'নোটিচ বা আদেশৰ তাৰিখ',
    'For a scrutiny notice, the date it was served on you':
        'পৰীক্ষণৰ নোটিচৰ বাবে, আপোনাৰ হাতত পোৱাৰ তাৰিখ',
    'Escaped income named in the notice':
        'নোটিচত উল্লেখ কৰা বাদ পৰা আয়',
    'Blank if the notice does not say':
        'নোটিচত নাথাকিলে খালী ৰাখক',
    'Rectification':
        'সংশোধন (rectification)',
    'Date of the order or intimation being corrected':
        'সংশোধন হৈ থকা আদেশ বা জাননীৰ তাৰিখ',
    'Only for a rectification order':
        'কেৱল সংশোধনৰ আদেশৰ বাবে',
    'Time limits':
        'সময়সীমা',
    'Pick the tax year to see the time limits.':
        'সময়সীমা চাবলৈ কৰ বৰ্ষ বাছক।',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'এই পৃষ্ঠাই কৰ বৰ্ষ 2026-27ৰ পৰা আয়কৰ আইন, 2025ৰ সময়সীমা হিচাপ কৰে। আগৰ বছৰৰ বাবে পুৰণি আইনৰ সময়সীমা আৰু 2025ৰ আইনৰ পৰিৱৰ্তনৰ নিয়ম (ধাৰা 536)এ ঠিক কৰে: চাৰ্টাৰ্ড একাউণ্টেণ্টৰ দ্বাৰা পৰীক্ষা কৰাওক।',
    'Pick the tax year.':
        'কৰ বৰ্ষ বাছক।',
    'Check the dates.':
        'তাৰিখবোৰ পৰীক্ষা কৰক।',
    'Amounts can’t be below zero.':
        'অংক শূন্যতকৈ কম হ’ব নোৱাৰে।',
    'Check the filing date: a return is filed after its tax year ends.':
        'ৰিটাৰ্ণ দাখিলৰ তাৰিখ পৰীক্ষা কৰক: কৰ বৰ্ষ শেষ হোৱাৰ পিছতহে ৰিটাৰ্ণ দাখিল হয়।',
    'Enter the date on the notice or order.':
        'নোটিচ বা আদেশৰ তাৰিখ দিয়ক।',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'ৰিটাৰ্ণ দাখিলৰ তাৰিখ দিয়ক: জাননী আৰু পৰীক্ষণৰ নোটিচৰ সময়সীমা তাৰ পৰাই গণা হয়।',
    'Enter the date of the order or intimation being corrected.':
        'সংশোধন হৈ থকা আদেশ বা জাননীৰ তাৰিখ দিয়ক।',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'তাৰিখবোৰ পৰীক্ষা কৰক: নোটিচ ৰিটাৰ্ণৰ পিছত আহে, আৰু সংশোধন যি আদেশ সংশোধন কৰে তাৰ পিছত।',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'ধাৰা 270(4): যি বিত্তীয় বছৰত ৰিটাৰ্ণ দাখিল হৈছিল তাৰ শেষৰ পৰা ন মাহৰ পিছত কোনো জাননী নাই।',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'ধাৰা 270(9): যি বিত্তীয় বছৰত ৰিটাৰ্ণ দাখিল হৈছিল তাৰ শেষৰ পৰা তিনি মাহৰ পিছত কোনো পৰীক্ষণৰ নোটিচ নাই।',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'ধাৰা 287(8): সংশোধন হৈ থকা আদেশ বা জাননীৰ বিত্তীয় বছৰৰ শেষৰ পৰা চাৰি বছৰৰ পিছত কোনো সংশোধন নাই।',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'প্ৰতিটো পদক্ষেপৰ শেষ তাৰিখ, আয়কৰ আইন, 2025এ যেনেকৈ ঠিক কৰে।',
    'Days to spare':
        'হাতত থকা দিন',
    'Days after the last date':
        'শেষ তাৰিখৰ পিছৰ দিন',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'নোটিচে আপোনাৰ ৰিটাৰ্ণৰ বাবে দিব পৰা আটাইতকৈ আগৰ তাৰিখ (ধাৰা 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'নোটিচে আপোনাৰ ৰিটাৰ্ণৰ বাবে দিব পৰা আটাইতকৈ পিছৰ তাৰিখ (ধাৰা 280(1)(c))',
    'Needs the filing date':
        'ৰিটাৰ্ণ দাখিলৰ তাৰিখ লাগিব',
    'Intimation after processing, last date (section 270(4))':
        'প্ৰক্ৰিয়াকৰণৰ পিছৰ জাননী, শেষ তাৰিখ (ধাৰা 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'পৰীক্ষণৰ নোটিচ, শেষ তাৰিখ (ধাৰা 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'কাৰণ দৰ্শোৱাৰ বা বাদ পৰা আয়ৰ নোটিচ, ইয়াৰ আগত নহয় (ধাৰা 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'কাৰণ দৰ্শোৱাৰ নোটিচ, শেষ তাৰিখ (ধাৰা 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'কাৰণ দৰ্শোৱাৰ নোটিচ, ডাঙৰ বাদ পৰা আয় (ধাৰা 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'বাদ পৰা আয়ৰ নোটিচ, শেষ তাৰিখ (ধাৰা 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'বাদ পৰা আয়ৰ নোটিচ, ডাঙৰ বাদ পৰা আয় (ধাৰা 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'সংশোধন, শেষ তাৰিখ (ধাৰা 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'ৰিটাৰ্ণ দাখিলৰ তাৰিখ নহ’লে জাননী আৰু পৰীক্ষণৰ নোটিচৰ সময়সীমা হিচাপ কৰিব নোৱাৰি।',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'আপীল বা আদালতৰ আদেশ, বা অনুমোদন পেনেলৰ (Approving Panel) নিৰ্দেশ কাৰ্যকৰী কৰিবলৈ নোটিচ পিছতো আহিব পাৰে (ধাৰা 283, বিত্ত আইন, 2026এ সলনি কৰা)।',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'নোটিচ বা আদেশ সময়সীমাৰ বাহিৰত আহিলে, উত্তৰত সেয়া লিখক, আৰু চাৰ্টাৰ্ড একাউণ্টেণ্টক দেখুৱাওক: এই পৃষ্ঠা আইনৰ বুজাবুজি, আপোনাৰ গোচৰৰ ৰায় নহয়।',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'আইনৰ আমাৰ বুজাবুজি অনুসৰি গণা হৈছে: কৰ বৰ্ষৰ শেষৰ পৰা চাৰি বছৰ 31 মাৰ্চত, চাৰি বছৰ তিনি মাহ 30 জুনত শেষ হয়। পৰীক্ষণৰ নোটিচত আইনে নোটিচ আপোনাৰ হাতত পোৱাৰ দিনটো গণে; আনবোৰত জাৰি হোৱাৰ দিনটো।',
    'Value':
        'মূল্য',
    'Notice explainer':
        'জাননী বুজক',
    'Appeal deadline and fee calculator':
        'আপীলৰ শেষ তাৰিখ আৰু মাচুল',
    'Intimation checker':
        'জাননী (intimation) পৰীক্ষা',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'কৰ বৰ্ষ $1$2$3ৰ সময়সীমা'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'সময়সীমাৰ ভিতৰত, যি $1$2$3 লৈকে'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'সময়সীমাৰ পিছত, যি $1$2$3ত শেষ হ’ল'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'সময়মতে, কেৱল যদি বাদ পৰা আয় $1$2$3 বা অধিক হয়'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'আইনে অনুমতি দিয়াৰ আগতে: $1$2$3ৰ আগত নহয়'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'ধাৰা 282(2): কৰ বৰ্ষৰ শেষৰ পৰা চাৰি বছৰ, বা বাদ পৰা আয় $1 বা অধিক হ’লে ছয় বছৰ।'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'ধাৰা 282(1): কৰ বৰ্ষৰ শেষৰ পৰা চাৰি বছৰ তিনি মাহ, বা বাদ পৰা আয় $1 বা অধিক হ’লে ছয় বছৰ তিনি মাহ।'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'ডাঙৰ বাদ পৰা আয় মানে $1 বা অধিক (ধাৰা 282(1)(b) আৰু (2)(b))। ধাৰা 280ৰ নোটিচৰ বাবে বিষয়াৰ ওচৰত সেয়া দেখুওৱা হিচাপ বহী, নথি বা প্ৰমাণো থাকিব লাগিব।'),
    ('^(\\d+) days?$',
     '$1 দিন'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
