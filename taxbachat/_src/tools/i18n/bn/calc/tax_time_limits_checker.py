"""bn page bn/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='কর নোটিসের সময়সীমা যাচাই',
    title='আয়কর নোটিস কি সময়ে এসেছে? 2025 সালের আইনের সময়সীমা' + " | " + C.SITE_NAME,
    desc='দেখে নিন সূচনা, যাচাইয়ের (scrutiny) নোটিস, পুনর্নির্ধারণের নোটিস বা সংশোধন সময়ে এসেছে কিনা: আয়কর আইন, 2025-এর ধারা 270, 282 ও 287।',
    blurb='নোটিস কি সময়ে এসেছে? সূচনা, যাচাইয়ের নোটিস, পুনর্নির্ধারণের নোটিস ও সংশোধনের শেষ তারিখ।',
    h1='কর নোটিসের সময়সীমা যাচাই',
    lede='সূচনা (intimation), যাচাইয়ের (scrutiny) নোটিস, বাদ পড়া আয়ের (escaped income) নোটিস বা সংশোধনের আদেশ পেয়েছেন? কর বছর, রিটার্ন জমার তারিখ আর নোটিসের তারিখ দিন। প্রতিটি ধাপে আইন যে শেষ তারিখ দেয় তা দেখবেন, আর আপনার নোটিস তার মধ্যে এসেছে কিনা।',
    small='কর বছর 2026-27 থেকে আয়কর আইন, 2025-এর সময়সীমা হিসাব করে। কোনো বছরের শেষ থেকে চার বছর 31 মার্চে, আর চার বছর তিন মাস 30 জুনে শেষ ধরা হয়েছে। এটি আইনের আমাদের পাঠ, আপনার মামলার রায় নয়। ' + SHORT,
    secs=[
        ('সময়সীমা', [
            'প্রক্রিয়াকরণের পর সূচনা: যে আর্থিক বছরে রিটার্ন জমা দিয়েছেন তার শেষ থেকে নয় মাস (ধারা 270(4); পুরনো 143(1))। যাচাইয়ের (scrutiny) নোটিস: সেই আর্থিক বছরের শেষ থেকে তিন মাস (ধারা 270(9); পুরনো 143(2))।',
            'কারণ দর্শানোর নোটিস: কর বছরের শেষ থেকে চার বছর; বাদ পড়া আয় ₹50 লাখ বা তার বেশি হলে ছয় বছর (ধারা 282(2); পুরনো 148A)। বাদ পড়া আয়ের নোটিস: চার বছর তিন মাস, বা ₹50 লাখ বা বেশি হলে ছয় বছর তিন মাস (ধারা 282(1); পুরনো 148)। কর বছরের শেষ থেকে এক বছরের মধ্যে এর কোনোটিই নয় (ধারা 282(3))।',
            'সংশোধন (rectification): যে আর্থিক বছরে আদেশ বা সূচনা পাস হয়েছে তার শেষ থেকে চার বছর (ধারা 287(8); পুরনো 154)।',
        ]),
        ('ভরসা করার আগে', [
            'এই পাতা কর বছর 2026-27 থেকে। আগের বছরের জন্য আয়কর আইন, 1961 আর 2025-এর আইনের রূপান্তরের নিয়ম (ধারা 536) ঠিক করে: চার্টার্ড অ্যাকাউন্ট্যান্টকে দিয়ে যাচাই করান।',
            'আপিল বা আদালতের আদেশ, বা অনুমোদন প্যানেলের (Approving Panel) নির্দেশ কার্যকর করতে নোটিস যেকোনো সময় আসতে পারে (ধারা 283, অর্থ আইন, 2026 দ্বারা বদলানো)।',
            'শেষ দিন কীভাবে গোনা হবে, নোটিসের কোন তারিখ ধরা হবে, আর দেরিতে আসা নোটিস অবৈধ কিনা, তা আদালত ঠিক করে। তারিখ কাছাকাছি হলে চার্টার্ড অ্যাকাউন্ট্যান্টের সঙ্গে কথা বলুন, আর উত্তর তবু সময়ে দিন।',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'কর বছর ও আপনার রিটার্ন',
    'Before 2026-27':
        '2026-27-এর আগে',
    'The year the income was earned':
        'যে বছরে আয় হয়েছে',
    'Date you filed the return':
        'রিটার্ন জমার তারিখ',
    'Blank if you have not filed':
        'জমা না দিলে ফাঁকা রাখুন',
    'The notice or order':
        'নোটিস বা আদেশ',
    'What did you get?':
        'আপনি কী পেয়েছেন?',
    'Nothing yet: show the dates':
        'এখনও কিছু না: তারিখগুলো দেখান',
    'Intimation after processing (section 270(1))':
        'প্রক্রিয়াকরণের পর সূচনা (ধারা 270(1))',
    'Scrutiny notice (section 270(8))':
        'যাচাইয়ের (scrutiny) নোটিস (ধারা 270(8))',
    'Notice to show cause (section 281)':
        'কারণ দর্শানোর নোটিস (ধারা 281)',
    'Notice about escaped income (section 280)':
        'বাদ পড়া আয়ের নোটিস (ধারা 280)',
    'Rectification order (section 287)':
        'সংশোধনের (rectification) আদেশ (ধারা 287)',
    'Date on the notice or order':
        'নোটিস বা আদেশের তারিখ',
    'For a scrutiny notice, the date it was served on you':
        'যাচাইয়ের নোটিসের ক্ষেত্রে, যেদিন এটি আপনার হাতে পৌঁছেছে',
    'Escaped income named in the notice':
        'নোটিসে লেখা বাদ পড়া আয়',
    'Blank if the notice does not say':
        'নোটিসে না লেখা থাকলে ফাঁকা রাখুন',
    'Rectification':
        'সংশোধন (rectification)',
    'Date of the order or intimation being corrected':
        'যে আদেশ বা সূচনা সংশোধন হচ্ছে তার তারিখ',
    'Only for a rectification order':
        'শুধু সংশোধনের আদেশের জন্য',
    'Time limits':
        'সময়সীমা',
    'Pick the tax year to see the time limits.':
        'সময়সীমা দেখতে কর বছর বেছে নিন।',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'এই পাতা কর বছর 2026-27 থেকে আয়কর আইন, 2025-এর সময়সীমা হিসাব করে। আগের বছরের জন্য পুরনো আইনের সময়সীমা আর 2025-এর আইনের রূপান্তরের নিয়ম (ধারা 536) ঠিক করে: চার্টার্ড অ্যাকাউন্ট্যান্টকে দিয়ে যাচাই করান।',
    'Pick the tax year.':
        'কর বছর বেছে নিন।',
    'Check the dates.':
        'তারিখগুলো দেখে নিন।',
    'Amounts can’t be below zero.':
        'অঙ্ক শূন্যের কম হতে পারে না।',
    'Check the filing date: a return is filed after its tax year ends.':
        'রিটার্ন জমার তারিখ দেখে নিন: কর বছর শেষ হওয়ার পরে রিটার্ন জমা হয়।',
    'Enter the date on the notice or order.':
        'নোটিস বা আদেশের তারিখ দিন।',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'রিটার্ন জমার তারিখ দিন: সূচনা আর যাচাইয়ের নোটিসের সময়সীমা সেখান থেকেই গোনা হয়।',
    'Enter the date of the order or intimation being corrected.':
        'যে আদেশ বা সূচনা সংশোধন হচ্ছে তার তারিখ দিন।',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'তারিখগুলো দেখে নিন: নোটিস আসে রিটার্নের পরে, আর সংশোধন আসে যে আদেশ সংশোধন করছে তার পরে।',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'ধারা 270(4): যে আর্থিক বছরে রিটার্ন জমা হয়েছে তার শেষ থেকে নয় মাস পরে আর কোনো সূচনা নয়।',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'ধারা 270(9): যে আর্থিক বছরে রিটার্ন জমা হয়েছে তার শেষ থেকে তিন মাস পরে আর কোনো যাচাইয়ের নোটিস নয়।',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'ধারা 287(8): যে আদেশ বা সূচনা সংশোধন হচ্ছে তার আর্থিক বছরের শেষ থেকে চার বছর পরে আর কোনো সংশোধন নয়।',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'প্রতিটি ধাপের শেষ তারিখ, আয়কর আইন, 2025 যেমন ঠিক করেছে।',
    'Days to spare':
        'হাতে থাকা দিন',
    'Days after the last date':
        'শেষ তারিখের পরের দিন',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'নোটিস আপনার রিটার্নের জন্য সবচেয়ে আগে যে তারিখ দিতে পারে (ধারা 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'নোটিস আপনার রিটার্নের জন্য সবচেয়ে পরে যে তারিখ দিতে পারে (ধারা 280(1)(c))',
    'Needs the filing date':
        'রিটার্ন জমার তারিখ লাগবে',
    'Intimation after processing, last date (section 270(4))':
        'প্রক্রিয়াকরণের পর সূচনা, শেষ তারিখ (ধারা 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'যাচাইয়ের নোটিস, শেষ তারিখ (ধারা 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'কারণ দর্শানোর বা বাদ পড়া আয়ের নোটিস, এর আগে নয় (ধারা 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'কারণ দর্শানোর নোটিস, শেষ তারিখ (ধারা 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'কারণ দর্শানোর নোটিস, বড় অঙ্কের বাদ পড়া আয় (ধারা 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'বাদ পড়া আয়ের নোটিস, শেষ তারিখ (ধারা 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'বাদ পড়া আয়ের নোটিস, বড় অঙ্কের বাদ পড়া আয় (ধারা 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'সংশোধন, শেষ তারিখ (ধারা 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'রিটার্ন জমার তারিখ ছাড়া সূচনা আর যাচাইয়ের নোটিসের সময়সীমা হিসাব করা যায় না।',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'আপিল বা আদালতের আদেশ, বা অনুমোদন প্যানেলের (Approving Panel) নির্দেশ কার্যকর করতে নোটিস পরেও আসতে পারে (ধারা 283, অর্থ আইন, 2026 দ্বারা বদলানো)।',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'নোটিস বা আদেশ সময়সীমার বাইরে এলে উত্তরে সেটা লিখুন, আর চার্টার্ড অ্যাকাউন্ট্যান্টকে দেখান: এই পাতা আইনের পাঠ, আপনার মামলার রায় নয়।',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'আইনের আমাদের পাঠ অনুযায়ী গোনা: কর বছরের শেষ থেকে চার বছর 31 মার্চে, চার বছর তিন মাস 30 জুনে শেষ হয়। যাচাইয়ের নোটিসে আইন সেই দিন গোনে যেদিন নোটিস আপনার হাতে পৌঁছেছে; বাকিগুলোতে যেদিন জারি বা পাস হয়েছে।',
    'Value':
        'মান',
    'Notice explainer':
        'নোটিস বোঝা',
    'Appeal deadline and fee calculator':
        'আপিলের শেষ তারিখ ও ফি',
    'Intimation checker':
        'সূচনা (intimation) যাচাই',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'কর বছর $1$2$3-এর সময়সীমা'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'সময়সীমার মধ্যে, যা $1$2$3 পর্যন্ত'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'সময়সীমার পরে, যা $1$2$3-এ শেষ হয়েছে'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'সময়ে, শুধু যদি বাদ পড়া আয় $1$2$3 বা তার বেশি হয়'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'আইন যা অনুমতি দেয় তার আগে: $1$2$3-এর আগে নয়'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'ধারা 282(2): কর বছরের শেষ থেকে চার বছর, বা বাদ পড়া আয় $1 বা বেশি হলে ছয় বছর।'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'ধারা 282(1): কর বছরের শেষ থেকে চার বছর তিন মাস, বা বাদ পড়া আয় $1 বা বেশি হলে ছয় বছর তিন মাস।'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'বড় অঙ্কের বাদ পড়া আয় মানে $1 বা বেশি (ধারা 282(1)(b) ও (2)(b))। ধারা 280-এর নোটিসের জন্য অফিসারের কাছে তা দেখানোর মতো খাতা, নথি বা প্রমাণও থাকতে হবে।'),
    ('^(\\d+) days?$',
     '$1 দিন'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
