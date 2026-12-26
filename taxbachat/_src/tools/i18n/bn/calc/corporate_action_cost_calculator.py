"""bn page bn/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='বোনাস, রাইটস ও ডিমার্জার খরচ ক্যালকুলেটর',
    title='বোনাস শেয়ার, রাইটস ইস্যু ও ডিমার্জার: খরচ আর ধরে রাখার তারিখ' + " | " + C.SITE_NAME,
    desc='বোনাস ইস্যু, রাইটস ইস্যু বা ডিমার্জারের পর প্রতিটি লটের খরচ আর ধরে রাখার তারিখ, 2025 সালের আইনের ধারা 90(6), 73 ও 2(101) অনুযায়ী।',
    blurb='বোনাস শেয়ার, রাইটস শেয়ার বা ডিমার্জার থেকে শেয়ার পেয়েছেন? প্রতিটি লটের খরচ আর ধরে রাখার তারিখ দেখুন।',
    h1='বোনাস, রাইটস ও ডিমার্জার খরচ ক্যালকুলেটর',
    lede='বোনাস ইস্যু, রাইটস ইস্যু বা ডিমার্জার আপনার শেয়ারকে আলাদা আলাদা লটে ভাগ করে, প্রতিটির নিজের খরচ আর তারিখ। আপনার কাছে যে শেয়ার ছিল আর কোম্পানির শর্ত দিন। প্রতিটি লটের খরচ, শেয়ার-পিছু খরচ, কোন তারিখ থেকে ধরা হবে আর কবে দীর্ঘমেয়াদি হবে, দেখতে পাবেন।',
    small='শেয়ারের ভগ্নাংশ বাদ দেওয়া হয়। দেখানো তারিখ থেকে 12 মাস (তালিকাভুক্ত) বা 24 মাস পূর্ণ হওয়ার পরের দিন থেকে লট দীর্ঘমেয়াদি হয়, তাই ঠিক বর্ষপূর্তির দিনে বিক্রি এখনও স্বল্পমেয়াদি। আসল হিসাব আপনার কন্ট্র্যাক্ট নোট আর কোম্পানির নোটিস ঠিক করে। ' + SHORT,
    secs=[
        ('প্রতিটি কর্পোরেট অ্যাকশনের নিয়ম', [
            'বোনাস শেয়ারের খরচ শূন্য, আর সেগুলো বরাদ্দের (allotment) তারিখ থেকে ধরা হয় (ধারা 90(6)(d), পুরোনো 55(2)(aa); ধারা 2(101))। মূল শেয়ার নিজের খরচ আর তারিখ রাখে। নেওয়া রাইটস শেয়ারের খরচ আপনি যা দিয়েছেন তা-ই (ধারা 90(6)(c)), আর সেগুলো বরাদ্দের তারিখ থেকে ধরা হয়। বিক্রি করা বা ছেড়ে দেওয়া রাইটসের অধিকারের খরচ শূন্য, আর তা অফারের তারিখ থেকে ধরা হয় (ধারা 90(6)(b))।',
            'ডিমার্জারে নতুন কোম্পানির শেয়ারের খরচ আপনার মূল খরচের A × B ÷ C, বাকিটা মূল শেয়ারের থাকে (ধারা 73, সারণি: ক্রম 14 ও 15, পুরোনো 49(2C) ও (2D))। B হল ডিমার্জারে সরানো সম্পদের নিট বুক ভ্যালু, C হল ডিমার্জারের ঠিক আগে কোম্পানির নিট ওয়ার্থ: পরিশোধিত শেয়ার মূলধন আর সাধারণ রিজার্ভ (ধারা 73(2)(c))। নতুন কোম্পানি ভারতীয় হলে তার শেয়ার মূল শেয়ার কেনার তারিখ থেকে ধরা হয় (ধারা 2(101))।',
        ]),
        ('স্বল্পমেয়াদি না দীর্ঘমেয়াদি', [
            'ভারতের স্টক এক্সচেঞ্জে তালিকাভুক্ত শেয়ার 12 মাসের বেশি রাখলে দীর্ঘমেয়াদি; অতালিকাভুক্ত বা বিদেশি শেয়ার 24 মাসের বেশি রাখলে (ধারা 2(101), পুরোনো 2(42A))। বোনাস আর রাইটস শেয়ারের হিসাব বরাদ্দের তারিখ থেকে আলাদা শুরু হয়, তাই মূল শেয়ার দীর্ঘমেয়াদি হলেও এগুলো স্বল্পমেয়াদি হতে পারে।',
            'শেয়ার পাওয়া মানে বিক্রি নয়। আমাদের বোঝা অনুযায়ী কর হয় শুধু বিক্রির সময়, আর তখন এই খরচ আর তারিখ কাজে লাগে।',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'কর্পোরেট অ্যাকশন',
    'What did the company do?':
        'কোম্পানি কী করেছে?',
    'Bonus issue':
        'বোনাস ইস্যু',
    'Rights issue':
        'রাইটস ইস্যু',
    'Demerger':
        'ডিমার্জার',
    'Are the shares listed on a stock exchange in India?':
        'শেয়ারগুলো কি ভারতের কোনো স্টক এক্সচেঞ্জে তালিকাভুক্ত?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'তালিকাভুক্ত: 12 মাস পরে দীর্ঘমেয়াদি। নইলে 24 মাস পরে (ধারা 2(101))',
    'Your shares before it':
        'তার আগে আপনার শেয়ার',
    'Number of shares you held':
        'আপনার কাছে কতগুলো শেয়ার ছিল',
    'Before the bonus, rights or demerger':
        'বোনাস, রাইটস বা ডিমার্জারের আগে',
    'What you paid for them, in all':
        'সেগুলোর জন্য মোট কত দিয়েছেন',
    '₹, with the charges of buying':
        '₹, কেনার খরচ সমেত',
    'Date you bought them':
        'কবে কিনেছিলেন',
    'Shares bought on different days: one purchase at a time':
        'আলাদা দিনে কেনা শেয়ার: একবারে একটি কেনা',
    'The company’s terms':
        'কোম্পানির শর্ত',
    'New shares in the ratio':
        'অনুপাতে নতুন শেয়ার',
    'The first number: 1 in a 1:2 ratio':
        'প্রথম সংখ্যা: 1:2 অনুপাতে 1',
    'For every this many shares held':
        'প্রতি এতগুলো শেয়ারে',
    'The second number: 2 in a 1:2 ratio':
        'দ্বিতীয় সংখ্যা: 1:2 অনুপাতে 2',
    'Date of allotment':
        'বরাদ্দের (allotment) তারিখ',
    'For rights you sold, the date of the offer':
        'বিক্রি করা রাইটসের জন্য অফারের তারিখ',
    'Did you take the rights shares?':
        'আপনি কি রাইটস শেয়ার নিয়েছেন?',
    'Yes, I paid for them':
        'হ্যাঁ, আমি টাকা দিয়েছি',
    'No, I sold or gave up the right':
        'না, অধিকার বিক্রি করেছি বা ছেড়ে দিয়েছি',
    'Price paid per rights share':
        'প্রতিটি রাইটস শেয়ারে দেওয়া দাম',
    '₹, as in the offer':
        '₹, অফারে যেমন ছিল',
    'What did the company publish?':
        'কোম্পানি কী প্রকাশ করেছে?',
    'Net book value and net worth':
        'নিট বুক ভ্যালু আর নিট ওয়ার্থ',
    'A cost split percentage':
        'খরচ ভাগের শতাংশ',
    'Net book value of the assets transferred':
        'ডিমার্জারে সরানো সম্পদের নিট বুক ভ্যালু (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'কোম্পানি যেমন প্রকাশ করেছে, যেকোনো এককে, যেমন ₹ কোটি',
    'Net worth of the company before the demerger':
        'ডিমার্জারের আগে কোম্পানির নিট ওয়ার্থ',
    'Paid-up capital plus general reserves, in the same unit':
        'পরিশোধিত মূলধন আর সাধারণ রিজার্ভ, একই এককে',
    'Share of the cost for the new company, in %':
        'নতুন কোম্পানির ভাগের খরচ, %-এ',
    'From the company’s note to shareholders':
        'শেয়ারহোল্ডারদের জন্য কোম্পানির নোট থেকে',
    'Enter your shares and the company’s terms to see each lot.':
        'প্রতিটি লট দেখতে আপনার শেয়ার আর কোম্পানির শর্ত দিন।',
    'Your lots':
        'আপনার লট',
    'Short-term or long-term on the sale date':
        'বিক্রির তারিখে স্বল্পমেয়াদি না দীর্ঘমেয়াদি',
    'Tax on the shares you sell':
        'বিক্রি করা শেয়ারের কর',
    'Check the dates.':
        'তারিখগুলো দেখে নিন।',
    'Enter the number of shares you held and the date you bought them.':
        'আপনার কাছে কতগুলো শেয়ার ছিল আর কবে কিনেছিলেন, দিন।',
    'Enter what you paid for the shares.':
        'শেয়ারের জন্য যা দিয়েছেন, দিন।',
    'Enter the ratio: new shares for every so many shares held.':
        'অনুপাত দিন: প্রতি এতগুলো শেয়ারে কতগুলো নতুন শেয়ার।',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'এই অনুপাতে আপনি একটিও নতুন শেয়ার পান না। অনুপাত আর শেয়ারের সংখ্যা দেখে নিন।',
    'Enter the date of the offer.':
        'অফারের তারিখ দিন।',
    'Enter the date of allotment.':
        'বরাদ্দের তারিখ দিন।',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'বরাদ্দের তারিখ শেয়ার কেনার তারিখের আগে। দুটো তারিখই দেখে নিন।',
    'Enter the price you paid per rights share.':
        'প্রতিটি রাইটস শেয়ারে দেওয়া দাম দিন।',
    'Enter the net book value and the net worth the company published.':
        'কোম্পানির প্রকাশ করা নিট বুক ভ্যালু আর নিট ওয়ার্থ দিন।',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'নিট বুক ভ্যালু নিট ওয়ার্থের চেয়ে বেশি: তাতে নতুন শেয়ারে আপনার পুরো খরচের চেয়েও বেশি চলে যাবে। কোম্পানির সংখ্যাগুলো দেখে নিন।',
    'Lot':
        'লট',
    'Shares':
        'শেয়ার',
    'Cost per share':
        'শেয়ার-পিছু খরচ',
    'Held from':
        'কোন তারিখ থেকে',
    'Long-term if sold from':
        'এই তারিখ থেকে বিক্রি করলে দীর্ঘমেয়াদি',
    'Original shares':
        'মূল শেয়ার',
    'Original shares, after the demerger':
        'মূল শেয়ার, ডিমার্জারের পরে',
    'Bonus shares':
        'বোনাস শেয়ার',
    'Rights shares':
        'রাইটস শেয়ার',
    'Rights entitlement sold':
        'বিক্রি করা রাইটসের অধিকার',
    'New company’s shares':
        'নতুন কোম্পানির শেয়ার',
    'New shares':
        'নতুন শেয়ার',
    'Cost of the bonus shares':
        'বোনাস শেয়ারের খরচ',
    'Nil (section 90(6)(d))':
        'শূন্য (ধারা 90(6)(d))',
    'Cost of the rights shares':
        'রাইটস শেয়ারের খরচ',
    'Cost of the rights entitlement':
        'রাইটসের অধিকারের খরচ',
    'Nil (section 90(6)(b))':
        'শূন্য (ধারা 90(6)(b))',
    'New company’s share of the cost':
        'নতুন কোম্পানির ভাগের খরচ',
    'Left with the original shares':
        'মূল শেয়ারের কাছে থাকা খরচ',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'রাইটসের অধিকার 12 মাসের নিয়মে তালিকাভুক্ত ধরা হয় কি না, তা এখানে ঠিক করা নেই। বেশিরভাগ অধিকার অফারের কয়েক সপ্তাহের মধ্যে বিক্রি হয়, যা দুই ক্ষেত্রেই স্বল্পমেয়াদি।',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'আমাদের বোঝা অনুযায়ী নতুন কোম্পানির শেয়ার আপনার কেনার তারিখ রাখে শুধু যদি সেটি ভারতীয় কোম্পানি হয় (ধারা 2(101))। নিট ওয়ার্থ মানে ডিমার্জারের ঠিক আগে কোম্পানির খাতায় পরিশোধিত শেয়ার মূলধন আর সাধারণ রিজার্ভ (ধারা 73(2)(c))। কোম্পানির প্রকাশ করা সংখ্যাই নিন।',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'শেয়ারের ভগ্নাংশ বাদ দেওয়া হয়েছে; কোম্পানি সাধারণত তার বদলে নগদ দেয়। আপনার ডিম্যাট অ্যাকাউন্টে শেয়ারের সংখ্যা দেখে নিন।',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 ফেব্রুয়ারি 2018-এর আগে কেনা তালিকাভুক্ত শেয়ার, বা তার আগে বরাদ্দ হওয়া বোনাস শেয়ার, বেশি খরচ ধরতে পারে: 31 জানুয়ারি 2018-এর দাম (ধারা 90(7))। শেয়ার ক্যাপিটাল গেইনস ক্যালকুলেটর সেটা হিসাব করে।',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 এপ্রিল 2001-এর আগে থেকে রাখা শেয়ারের জন্য খরচের বদলে 1 এপ্রিল 2001-এর মূল্য নিতে পারেন (ধারা 90(9)(a))।',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'তথ্য, পরামর্শ নয়। আসল খরচ আর তারিখ ঠিক করে কোম্পানির নোটিস আর আপনার কন্ট্র্যাক্ট নোট। শেয়ার পাওয়া বিক্রি নয়: খরচ আর তারিখ বিক্রির সময় কাজে লাগে।',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3টি বোনাস শেয়ার, $4শূন্য$5 খরচে'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3টি রাইটস শেয়ার, খরচ $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'বিক্রি করা রাইটসের অধিকার: খরচ $1শূন্য$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'আপনার খরচের $1$2$3 নতুন কোম্পানির শেয়ারে যায়'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'আপনার বোনাস শেয়ার $1 থেকে ধরা হয়, যা বরাদ্দের তারিখ (ধারা 2(101))। মূল শেয়ার নিজের খরচ আর তারিখ রাখে।'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'আপনার রাইটস শেয়ার $1 থেকে ধরা হয়, যা বরাদ্দের তারিখ (ধারা 2(101))। মূল শেয়ার নিজের খরচ আর তারিখ রাখে।'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'অধিকারের জন্য পাওয়া পুরো দাম, বিক্রির খরচ বাদ দিয়ে, লাভ। এটি $1 থেকে ধরা হয়, যা অফারের তারিখ (ধারা 2(101))।'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'দুটো লটই $1 থেকে ধরা হয়, যেদিন আপনি মূল শেয়ার কিনেছিলেন (ধারা 2(101))। দুটোর খরচ মিলে আপনার দেওয়া $2।'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, শুধু পুরো শেয়ার'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (ধারা 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (ধারা 73, সারণি: ক্রম 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (ধারা 73, সারণি: ক্রম 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (ক্রম 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'কোম্পানির দেওয়া শতাংশ দিন, $1-এর বেশি আর $2 পর্যন্ত।'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1টি শেয়ার, খরচ $2, $3 থেকে'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
