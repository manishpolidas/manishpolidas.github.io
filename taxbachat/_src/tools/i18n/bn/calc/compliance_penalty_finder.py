"""bn page bn/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='কমপ্লায়েন্স জরিমানা খোঁজক',
    title='সময়মতো জমা না দিলে আয়কর ফি ও জরিমানা: অঙ্ক এবং সর্বোচ্চ সীমা' + " | " + C.SITE_NAME,
    desc='রিটার্ন, TDS স্টেটমেন্ট, ট্যাক্স অডিট, SFT বা নোটিস বাদ পড়েছে? আয়কর আইন, 2025 অনুযায়ী ফি বা জরিমানা, তার সর্বোচ্চ সীমা আর ধারা।',
    blurb='রিটার্ন, TDS স্টেটমেন্ট, ট্যাক্স অডিট বা নোটিস বাদ পড়েছে? ফি বা জরিমানা, আর সেটা সর্বোচ্চ কত হতে পারে।',
    h1='কমপ্লায়েন্স জরিমানা খোঁজক',
    lede='কী বাদ পড়েছে আর কত দিন দেরি হয়েছে বেছে নিন। দেখবেন এটা ফি না জরিমানা, অঙ্ক, সর্বোচ্চ সীমা আর ধারা। যেখানে অন্য ক্যালকুলেটর পুরো হিসাব করে, সেখানে তার লিংক পাবেন।',
    small='ট্যাক্স অডিট আর ধারা 172 রিপোর্টের ফি-তে 30 দিন পর্যন্ত দেরিকে “এক মাস পর্যন্ত” ধরা হয়েছে। এখানে আইনের অঙ্ক দেখানো হয়; কিছু জরিমানায় অফিসার কম ধরতে পারেন, বা যুক্তিসঙ্গত কারণ থাকলে কিছুই না। ' + SHORT,
    secs=[
        ('এক নজরে ফি ও জরিমানা', [
            'দেরিতে রিটার্ন: মোট আয় ₹5,00,000 পর্যন্ত হলে ফি ₹1,000, নইলে ₹5,000 (ধারা 428(a), পুরনো 234F); নয় মাস পরে সংশোধিত রিটার্নেও একই ফি (ধারা 428(b))। দেরিতে TDS বা TCS স্টেটমেন্ট: দিনে ₹200, স্টেটমেন্টের TDS পর্যন্ত (ধারা 427(1), পুরনো 234E); এক মাসের বেশি দেরিতে ₹10,000 থেকে ₹1,00,000 জরিমানাও (ধারা 461)।',
            'ট্যাক্স অডিট রিপোর্ট: এক মাস পর্যন্ত দেরিতে ₹75,000, তারপর ₹1,50,000 (ধারা 428(c), পুরনো 271B)। ধারা 172 রিপোর্ট: ₹50,000 ও ₹1,00,000 (ধারা 428(d))। SFT: দিনে ₹200, সর্বোচ্চ ₹1,00,000 (ধারা 427(3)); নোটিসের পরেও না দিলে দিনে ₹1,000, সর্বোচ্চ ₹1,00,000 (ধারা 454)।',
            'আধার-PAN দেরিতে যুক্ত করা: ₹1,000 (ধারা 430, নিয়ম 158(10))। হিসাবের খাতা না রাখা: ₹25,000 (ধারা 441)। ধারা 268(1)-এর নোটিসের উত্তর না দেওয়া: প্রতি বার ₹10,000 (ধারা 465(1)(d))। TDS না কাটা: সেই করের সমান (ধারা 448)। সীমার বেশি নগদ লেনদেন: সেই অঙ্কের সমান (ধারা 450, 451, 453)। কম আয় দেখানো: তার উপর করের 50%, ভুল তথ্যে 200% (ধারা 439)।',
        ]),
        ('ফি না জরিমানা?', [
            'ফি (ধারা 427 থেকে 430) দেরি হলেই আইন অনুযায়ী দিতে হয়, আর জমা দেওয়ার আগে দিতে হয়। ধারা 470-এর যুক্তিসঙ্গত কারণের ছাড় জরিমানার জন্য, ফি-র জন্য নয়, আইন পড়ে আমরা এমনটাই বুঝি। জরিমানা শুনানির পরে আদেশে ধরা হয় (ধারা 471)। অর্থ আইন, 2026 ট্যাক্স অডিট, ধারা 172 রিপোর্ট আর দেরিতে SFT-র পুরনো জরিমানাকে কর বছর 2026-27 থেকে নির্দিষ্ট ফি করেছে।',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'কী হয়েছে',
    'What did you miss?':
        'কী বাদ পড়েছে?',
    'Income tax return filed after the due date':
        'শেষ তারিখের পরে আয়কর রিটার্ন দাখিল',
    'Revised return filed more than nine months after the tax year':
        'কর বছরের নয় মাসের বেশি পরে সংশোধিত রিটার্ন',
    'TDS or TCS statement filed late':
        'TDS বা TCS স্টেটমেন্ট দেরিতে দাখিল',
    'TDS not deducted or not paid':
        'TDS কাটা হয়নি বা জমা হয়নি',
    'Tax audit report late or not filed':
        'ট্যাক্স অডিট রিপোর্ট দেরিতে বা দাখিল হয়নি',
    'Section 172 accountant’s report late (transfer pricing)':
        'ধারা 172-এর অ্যাকাউন্ট্যান্ট রিপোর্ট দেরিতে (ট্রান্সফার প্রাইসিং)',
    'Statement of financial transactions (SFT) filed late':
        'আর্থিক লেনদেনের স্টেটমেন্ট (SFT) দেরিতে দাখিল',
    'SFT still not filed after a notice':
        'নোটিসের পরেও SFT দাখিল হয়নি',
    'Aadhaar not linked to PAN in time':
        'সময়ে আধার PAN-এর সঙ্গে যুক্ত হয়নি',
    'Books of account not kept':
        'হিসাবের খাতা রাখা হয়নি',
    'Notice under section 268(1) not answered':
        'ধারা 268(1)-এর নোটিসের উত্তর দেওয়া হয়নি',
    'Cash loan, receipt or repayment over the limit':
        'সীমার বেশি নগদ ঋণ, প্রাপ্তি বা পরিশোধ',
    'Income under-reported in the return':
        'রিটার্নে আয় কম দেখানো',
    'Days late':
        'দেরির দিন',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ট্যাক্স অডিট রিপোর্ট, ধারা 172 রিপোর্ট আর SFT-র জন্য: শেষ তারিখ থেকে (বা নোটিসের সময় শেষ হওয়া থেকে) দাখিলের দিন পর্যন্ত দিন',
    'Amount involved':
        'সংশ্লিষ্ট অঙ্ক',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'দেরিতে সংশোধিত রিটার্নে মোট আয়; TDS-এ না কাটা বা জমা না দেওয়া কর; নগদ ঋণ, প্রাপ্তি বা পরিশোধে নগদ অঙ্ক',
    'Fee or penalty':
        'ফি বা জরিমানা',
    'Pick what you missed.':
        'কী বাদ পড়েছে বেছে নিন।',
    'Days and amounts can’t be below zero.':
        'দিন আর অঙ্ক শূন্যের কম হতে পারে না।',
    'Enter the number of days late.':
        'দেরির দিনের সংখ্যা দিন।',
    'Enter your total income for the year.':
        'বছরের মোট আয় দিন।',
    'Enter the tax not deducted or not paid.':
        'না কাটা বা জমা না দেওয়া কর দিন।',
    'Enter the cash amount.':
        'নগদ অঙ্ক দিন।',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'প্রায় এক মাস: এই পাতা 30 দিন পর্যন্ত এক মাস ধরে। 28 থেকে 31 দিনের দেরি মাস অনুযায়ী যে কোনো দিকে পড়তে পারে।',
    'Fixed amount':
        'নির্দিষ্ট অঙ্ক',
    'The TDS or TCS in the statement':
        'স্টেটমেন্টের TDS বা TCS',
    'The tax not deducted or not paid':
        'না কাটা বা জমা না দেওয়া কর',
    'Fixed amount for each default':
        'প্রতি বার নির্দিষ্ট অঙ্ক',
    'The amount in cash':
        'নগদ অঙ্ক',
    'Set by the tax on the under-reported income':
        'কম দেখানো আয়ের উপর কর অনুযায়ী',
    'Equal to the tax not deducted or not paid':
        'না কাটা বা জমা না দেওয়া করের সমান',
    'Equal to the amount taken, received or repaid in cash':
        'নগদে নেওয়া, পাওয়া বা ফেরত দেওয়া অঙ্কের সমান',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'রিটার্ন দাখিল করা আপনার জন্য বাধ্যতামূলক না হলে কোনো ফি নেই। বকেয়া করে মাসে 1% সুদ আলাদা (ধারা 423)।',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'কর বছর শেষ হওয়ার নয় মাসের বেশি পরে দাখিল করা সংশোধিত রিটার্নে লাগে। ধারা 263(5) বারো মাস পর্যন্ত সংশোধিত রিটার্ন দিতে দেয়।',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'না কাটা বা দেরিতে জমা TDS-এ সুদও লাগে (ধারা 398(3))।',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'অর্থ আইন, 2026 এই জরিমানাকে কর বছর 2026-27 থেকে নির্দিষ্ট ফি করেছে।',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'ধারা 508(7)-এর নোটিসের পরেও দাখিল না হলে ধারা 454-এর জরিমানাও লাগতে পারে: দেখতে সেই বিকল্পটি বেছে নিন।',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'আয়কর নিয়ম, 2026-এর নিয়ম 158(10) এই ফি ঠিক করে। ফি দিয়ে আধার যুক্ত না করা পর্যন্ত আপনার PAN নিষ্ক্রিয় থাকে (নিয়ম 162)।',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'দেরি হলেও নোটিসের উত্তর দিন, আর উত্তরের প্রমাণ রাখুন।',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'নগদ সীমা খাটে কি না তা অঙ্ক, ব্যক্তি আর টাকার ধরনের উপর নির্ভর করে: এগোনোর আগে দেখে নিন।',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'কর, সুদ আর অতিরিক্ত আয়কর দিয়ে আপিল না করলে মকুবের পথ খোলা (ধারা 440)।',
    'Fee':
        'ফি',
    'Penalty':
        'জরিমানা',
    'Penalty that can be imposed':
        'যে জরিমানা ধরা যেতে পারে',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'নিচে লিংক করা ক্যালকুলেটর পুরো হিসাব করে, যেখানে খাটে সেখানে সুদ সহ।',
    'A fee is due by law once you are late, and is paid before you file.':
        'দেরি হলেই আইন অনুযায়ী ফি দিতে হয়, আর দাখিলের আগে দিতে হয়।',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'জরিমানা শুনানির পরে আদেশে ধরা হয় (ধারা 471)। যুক্তিসঙ্গত কারণ দেখালে ধরা হয় না (ধারা 470)।',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'জরিমানা শুনানির পরে আদেশে ধরা হয় (ধারা 471)। ধারা 470-এর যুক্তিসঙ্গত কারণের ছাড় এখানে খাটে না।',
    'Section (Income-tax Act, 2025)':
        'ধারা (আয়কর আইন, 2025)',
    'Old section (1961 Act)':
        'পুরনো ধারা (1961 আইন)',
    'Rule':
        'নিয়ম',
    'Most it can be':
        'সর্বোচ্চ',
    'Total income':
        'মোট আয়',
    'Amount':
        'অঙ্ক',
    'Worked out on another calculator':
        'হিসাব অন্য ক্যালকুলেটরে',
    'Work out the full sum:':
        'পুরো হিসাব করুন:',
    'Late filing fee and interest calculator':
        'দেরিতে রিটার্নের ফি ও সুদ ক্যালকুলেটর',
    'Revised return checker':
        'সংশোধিত রিটার্ন যাচাই',
    'TDS late interest and fee calculator':
        'TDS দেরির সুদ ও ফি ক্যালকুলেটর',
    'Tax audit checker':
        'ট্যাক্স অডিট যাচাই',
    'Books of account checker':
        'হিসাবের খাতা যাচাই',
    'Cash rules checker':
        'নগদ নিয়ম যাচাই',
    'Penalty and waiver calculator':
        'জরিমানা ও মকুব ক্যালকুলেটর',
    'Item':
        'বিষয়',
    'Value':
        'মান',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'মোট আয় $2 পর্যন্ত হলে $1, নইলে $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'স্টেটমেন্ট দেরির প্রতি দিন $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'এক মাসের বেশি দেরি হলে বা দাখিলই না হলে $1 থেকে $2 পর্যন্ত জরিমানাও লাগতে পারে (ধারা 461)।'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'এক মাস পর্যন্ত দেরিতে $1, তারপর $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'নোটিসের সময় শেষ হওয়ার পরে দিনে $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'নির্দিষ্ট $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'প্রতি বার $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'কম দেখানো আয়ের উপর করের $1, ভুল তথ্য হলে $2'),
    ('^(\\d+) days?$',
     '$1 দিন'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
