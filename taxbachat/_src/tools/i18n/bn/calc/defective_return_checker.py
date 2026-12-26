"""bn page bn/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ত্রুটিপূর্ণ রিটার্ন (defective return) যাচাই',
    title='ত্রুটিপূর্ণ রিটার্ন যাচাই: ধারা 263(7) ও নিয়ম 166, কীভাবে ঠিক করবেন' + " | " + C.SITE_NAME,
    desc='নিয়ম 166-এর চারটি ত্রুটির কোনটি আপনার রিটার্নে খাটে, কীভাবে ঠিক করবেন, নোটিসের উত্তরের 15 দিন আর অবৈধ রিটার্নের মানে।',
    blurb='ত্রুটিপূর্ণ রিটার্নের নোটিস পেয়েছেন? দেখুন চারটি শর্তের কোনটি খাটে, কীভাবে ঠিক করবেন আর কোন তারিখের মধ্যে।',
    h1='ত্রুটিপূর্ণ রিটার্ন (defective return) যাচাই',
    lede='নোটিস এসেছে যে আপনার আয়কর রিটার্ন ত্রুটিপূর্ণ, বা তা এড়াতে চান? কয়েকটি প্রশ্নের উত্তর দিন। দেখবেন নিয়ম 166-এর কোন শর্ত খাটে, কীভাবে ঠিক করবেন, নোটিসের উত্তরের শেষ তারিখ, আর ঠিক না করলে কী হয়।',
    small='পনেরো দিন নোটিসের তারিখের পরের দিন থেকে গোনা হয়, আর ছুটির দিনে পড়া শেষ দিন পেছানো হয় না। আপনার তারিখ ঠিক করে নোটিস নিজেই। এটি একটি নির্দেশিকা, আপনার রিটার্ন নিয়ে রায় নয়। ' + SHORT,
    secs=[
        ('নিয়ম 166-এর চারটি শর্ত', [
            'আয়কর নিয়ম, 2026-এর নিয়ম 166(1) অনুযায়ী রিটার্ন ত্রুটিপূর্ণ যখন: (a) আপনার ক্ষেত্রে প্রযোজ্য কোনো অংশ, তফসিল বা কলাম ফাঁকা, যার মধ্যে প্রতিটি খাতের আয়, মোট আয় (gross total income) ও করযোগ্য মোট আয় আছে; (b) হিসাবের ট্যাক্স অডিট দরকার (ধারা 63, পুরোনো 44AB) অথচ অডিট রিপোর্ট রিটার্নের আগে জমা পড়েনি; (c) আপডেটেড রিটার্নে (ধারা 263(6)) ধারা 267 অনুযায়ী দেওয়া করের বিবরণ নেই; (d) আগে থেকে আনা MAT বা AMT ক্রেডিট আপনার শেষ রিটার্নে এগিয়ে নেওয়া ও মঞ্জুর ক্রেডিটের সঙ্গে মেলে না।',
            'কেন্দ্রীয় প্রত্যক্ষ কর পর্ষদ কিছু মানুষের জন্য কোনো শর্ত তুলে দিতে বা বদলাতে পারে (নিয়ম 166(2))। এই পাতা এমন বিজ্ঞপ্তি যাচাই করে না।',
        ]),
        ('ধারা 263(7) কী বলে', [
            'অ্যাসেসিং অফিসার ত্রুটি জানিয়ে তা ঠিক করতে নোটিসের তারিখ থেকে পনেরো দিন দিতে পারেন, আর আবেদন করলে আরও সময় (ধারা 263(7)(a), পুরোনো 139(9))। সময়ে ঠিক না হলে রিটার্ন অবৈধ ধরা হয়, যেন জমাই দেননি (ধারা 263(7)(b))। আমাদের বোঝায় তখন দেরিতে বা না-দেওয়া রিটার্নের সুদ (ধারা 423, পুরোনো 234A) লাগতে পারে, আর সেই রিটার্নের লোকসান সামনে নেওয়া যায় না (ধারা 121, পুরোনো 80)।',
            'দেরিতে কিন্তু কর নির্ধারণের আগে ঠিক করলে অফিসার দেরি মাফ করে রিটার্ন বৈধ ধরতে পারেন (ধারা 263(7)(c))। পোর্টালের e-Proceedings FAQ-তে নোটিস পাওয়া থেকে 15 দিন লেখা আছে; নোটিসের তারিখ মেনে চলুন আর তাড়াতাড়ি উত্তর দিন।',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'আপনার রিটার্ন',
    'Which return is it?':
        'এটি কোন রিটার্ন?',
    'Original, late or revised':
        'মূল, দেরিতে দেওয়া বা সংশোধিত',
    'Updated return':
        'আপডেটেড রিটার্ন',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'আপডেটেড রিটার্ন হলো যেটি বাড়তি কর দিয়ে ধারা 263(6) (পুরোনো 139(8A)) অনুযায়ী জমা হয়',
    'Is any part of the return that applies to you left blank?':
        'রিটার্নের এমন কোনো অংশ কি ফাঁকা রয়ে গেছে যা আপনার ক্ষেত্রে প্রযোজ্য?',
    'Not sure':
        'নিশ্চিত নই',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'কোনো তফসিল, অংশ, বিবরণী বা কলাম, যার মধ্যে প্রতিটি খাতের আয়, মোট আয় ও করযোগ্য মোট আয় আছে',
    'Audit, tax paid and MAT credit':
        'অডিট, দেওয়া কর আর MAT ক্রেডিট',
    'Do your accounts need a tax audit under section 63?':
        'আপনার হিসাবের কি ধারা 63 অনুযায়ী ট্যাক্স অডিট দরকার?',
    'Old section 44AB':
        'পুরোনো ধারা 44AB',
    'Was the audit report filed before the return?':
        'অডিট রিপোর্ট কি রিটার্নের আগে জমা পড়েছিল?',
    'Only if your accounts are audited':
        'শুধু যদি আপনার হিসাবের অডিট হয়',
    'Are the details of the tax you paid filled in?':
        'আপনার দেওয়া করের বিবরণ কি রিটার্নে ভরা আছে?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'শুধু আপডেটেড রিটার্নের জন্য: ধারা 267 (পুরোনো 140B) অনুযায়ী দেওয়া কর, সুদ, ফি আর বাড়তি কর',
    'Do you claim MAT or AMT credit brought forward?':
        'আপনি কি আগের বছরের MAT বা AMT ক্রেডিট নিচ্ছেন?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'আগের বছরগুলোতে দেওয়া ন্যূনতম বিকল্প কর (MAT) বা বিকল্প ন্যূনতম কর (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'এটি কি আপনার শেষ রিটার্নে এগিয়ে নেওয়া ও মঞ্জুর ক্রেডিটের সঙ্গে মেলে?',
    'Only if you claim MAT or AMT credit':
        'শুধু যদি আপনি MAT বা AMT ক্রেডিট নেন',
    'The defect notice':
        'ত্রুটির নোটিস',
    'Date of the defect notice':
        'ত্রুটির নোটিসের তারিখ',
    'Blank if you have not had one':
        'নোটিস না পেলে ফাঁকা রাখুন',
    'Check as on':
        'এই তারিখে দেখুন',
    'Blank is today':
        'ফাঁকা রাখলে আজকের তারিখ',
    'Answer the questions to see the result.':
        'ফল দেখতে প্রশ্নগুলোর উত্তর দিন।',
    'Check the dates.':
        'তারিখগুলো দেখে নিন।',
    'Parts left blank (rule 166(1)(a))':
        'ফাঁকা অংশ (নিয়ম 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'অডিট রিপোর্ট রিটার্নের পরে (নিয়ম 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'আপডেটেড রিটার্নে দেওয়া করের বিবরণ নেই (নিয়ম 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT বা AMT ক্রেডিট মেলে না (নিয়ম 166(1)(d))',
    'Parts of the return left blank':
        'রিটার্নের ফাঁকা অংশ',
    'Audit report not filed before the return':
        'অডিট রিপোর্ট রিটার্নের আগে জমা পড়েনি',
    'Tax paid details missing in the updated return':
        'আপডেটেড রিটার্নে দেওয়া করের বিবরণ নেই',
    'MAT or AMT credit does not match':
        'MAT বা AMT ক্রেডিট মেলে না',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'ফর্মে আপনার আয়ের জন্য দেখানো প্রতিটি তফসিল, অংশ আর কলাম ভরুন, প্রতিটি খাতের আয়, মোট আয় ও করযোগ্য মোট আয় সহ। তারপর সংশোধিত রিটার্ন আপলোড করুন।',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'আগে আপনার চার্টার্ড অ্যাকাউন্ট্যান্টকে দিয়ে পোর্টালে ট্যাক্স অডিট রিপোর্ট জমা করান। তারপর সংশোধিত রিটার্ন আপলোড করুন, যাতে তা রিপোর্টের পরে আসে।',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'আপডেটেড রিটার্নে কর, সুদ, ফি আর বাড়তি করের প্রতিটি চালান লিখুন। এগুলো আপডেটেড রিটার্ন জমার আগেই দিতে হয় (ধারা 267(1))।',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'শুধু সেই ক্রেডিট নিন যা আপনার শেষ রিটার্নে এগিয়ে নেওয়া হয়েছে আর দপ্তরের কোনো বদলের পরে মঞ্জুর, আর অঙ্কটি ঠিক করুন।',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'নিশ্চিত নই: ফর্মে আপনার আয়ের জন্য দেখানো প্রতিটি তফসিল দেখুন, আর মিলিয়ে নিন মোট আয় ও করযোগ্য মোট আয় ভরা আছে কি না।',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'নিশ্চিত নই: যে ক্রেডিট নিচ্ছেন তা শেষ রিটার্নে এগিয়ে নেওয়া ক্রেডিটের সঙ্গে মেলান, দপ্তরের কোনো বদলের পরে।',
    'Applies':
        'খাটে',
    'Does not apply':
        'খাটে না',
    'Not relevant':
        'প্রযোজ্য নয়',
    'Last date to fix (15 days, section 263(7)(a))':
        'ঠিক করার শেষ তারিখ (15 দিন, ধারা 263(7)(a))',
    'Days left':
        'বাকি দিন',
    'Days late':
        'দেরির দিন',
    'If not fixed in time':
        'সময়ে ঠিক না হলে',
    'Invalid return':
        'অবৈধ রিটার্ন',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'সংশোধিত রিটার্নের সময় এখনও থাকলে এখনই তা দিয়ে ঠিক করুন, নয়তো ত্রুটির নোটিস পাওয়ার পনেরো দিনের মধ্যে (ধারা 263(7)(a))।',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'রিটার্ন ত্রুটিপূর্ণ হয় শুধু নিয়ম 166(1)-এর চারটি শর্তে। নিচে চিহ্নিতগুলো যাচাই করুন।',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'তবুও নোটিস এলে তাতে লেখা ত্রুটি পড়ুন আর রিটার্নের সেই অংশ দেখুন: নিয়ম 166(1)-এ শুধু এই চারটি শর্ত।',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'সময়ে ত্রুটি ঠিক না হলে রিটার্ন অবৈধ ধরা হয়, যেন আপনি জমাই দেননি (ধারা 263(7)(b))। আমাদের বোঝায় তখন দেরিতে বা না-দেওয়া রিটার্নের সুদ লাগতে পারে (ধারা 423), আর সেই রিটার্নের লোকসান সামনে নেওয়া যায় না (ধারা 121)।',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'পনেরো দিনের পরে কিন্তু কর নির্ধারণের আগে ঠিক করলে অ্যাসেসিং অফিসার দেরি মাফ করতে পারেন (ধারা 263(7)(c))।',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'পনেরো দিন নোটিসের তারিখের পরের দিন থেকে গোনা হয়েছে। পোর্টালের FAQ গোনে নোটিস পাওয়ার দিন থেকে: আপনার নোটিসের তারিখ মেনে চলুন, আর দরকারে সময় ফুরোনোর আগে আরও সময় চান।',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'পর্ষদ কিছু মানুষের জন্য কোনো শর্ত তুলে দিতে বা বদলাতে পারে (নিয়ম 166(2))। এই পাতা এমন বিজ্ঞপ্তি যাচাই করে না।',
    'How to answer the notice':
        'নোটিসের উত্তর কীভাবে দেবেন',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ই-ফাইলিং পোর্টালে: Pending Actions, তারপর e-Proceedings, তারপর View Notice।',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree বেছে সংশোধিত রিটার্ন আপলোড করুন, বা Disagree বেছে লিখুন কেন রিটার্ন ত্রুটিপূর্ণ নয়।',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID রেখে দিন, আর সংশোধিত রিটার্ন ই-ভেরিফাই করুন।',
    'Value':
        'মান',
    'Notice explainer':
        'নোটিস বোঝা',
    'Revised return checker':
        'সংশোধিত রিটার্ন যাচাই',
    'Tax audit checker':
        'ট্যাক্স অডিট যাচাই',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'আপনার রিটার্ন $1ত্রুটিপূর্ণ$2 মনে হচ্ছে'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'আপনার রিটার্ন $3টি কারণে $1ত্রুটিপূর্ণ$2 মনে হচ্ছে'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'যে অংশগুলো নিয়ে $1নিশ্চিত নন$2, সেগুলো যাচাই করুন'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'চারটি শর্তের কোনোটিই $1খাটে না$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1-এর মধ্যে ঠিক করুন: ই-ফাইলিং পোর্টালে সংশোধিত রিটার্ন দিয়ে নোটিসের উত্তর দিন।'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'পনেরো দিন $1-এ শেষ হয়েছে। তবুও ঠিক করুন: কর নির্ধারণের আগে অ্যাসেসিং অফিসার রিটার্ন বৈধ ধরতে পারেন (ধারা 263(7)(c))।'),
    ('^(\\d+) days?$',
     '$1 দিন'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
