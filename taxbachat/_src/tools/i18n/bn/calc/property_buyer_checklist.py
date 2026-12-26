"""bn page bn/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='সম্পত্তি ক্রেতার কর চেকলিস্ট',
    title='বাড়ি কেনার সময় করের চেকলিস্ট: TDS, স্ট্যাম্প ডিউটি মূল্য ও নগদ' + " | " + C.SITE_NAME,
    desc='বাড়ি, ফ্ল্যাট বা প্লট কিনছেন? কাটার TDS ও জমার তারিখ, স্ট্যাম্প ডিউটি মূল্যের ফারাক, নগদের সীমা আর NRI বিক্রেতার নিয়ম দেখুন।',
    blurb='বাড়ি বা প্লট কিনছেন: কাটার TDS ও জমার তারিখ, স্ট্যাম্প ডিউটি মূল্যের ফারাক, নগদের সীমা আর NRI বিক্রেতার নিয়ম।',
    h1='সম্পত্তি ক্রেতার কর চেকলিস্ট',
    lede='বাড়ি, ফ্ল্যাট বা প্লট কিনছেন? দাম, স্ট্যাম্প ডিউটি মূল্য আর টাকা দেওয়ার তারিখ লিখুন। কত TDS কাটতে হবে ও কবে জমা দিতে হবে, স্ট্যাম্প ডিউটি মূল্যের ফারাক আপনার আয় কি না, নগদ চলবে কি না, আর বিক্রেতা অনাবাসী হলে কী বদলায়, দেখতে পাবেন।',
    small='একজন ব্যক্তির জন্য, যিনি 1 এপ্রিল 2026 থেকে আরেকজন ব্যক্তির কাছ থেকে জমি বা বাড়ি (কৃষিজমি নয়) কেনেন। TDS, ফারাক আর নগদের নিয়ম এই সাইটের সম্পত্তি TDS, NRI সম্পত্তি TDS, স্ট্যাম্প ডিউটি মূল্যের ফারাক ও নগদ নিয়ম ক্যালকুলেটর দিয়ে হিসাব করা।' + ' ' + SHORT,
    secs=[
        ('চেকলিস্ট কীভাবে তৈরি হয়', [
            'আগে বিক্রেতার PAN নিন। PAN না থাকলে TDS অন্তত 20% (ধারা 397(2))। আবাসী বিক্রেতা: দাম বা স্ট্যাম্প ডিউটি মূল্যের মধ্যে যেটা বেশি তার 1%, যদি কোনো একটি ₹50 লাখ বা তার বেশি হয় (ধারা 393(1), সারণির ক্রম 3(i), পুরোনো 194-IA; Note 3, অর্থ আইন, 2026 অনুযায়ী বদলানো)।',
            'কাটার মাস শেষ হওয়ার তিরিশ দিনের মধ্যে ই-ফাইলিং পোর্টালে Form 141 দিয়ে TDS জমা দিন (নিয়ম 218(3)), আর তার পনেরো দিনের মধ্যে বিক্রেতাকে Form 132 দিন। TAN লাগে না। অনাবাসী বিক্রেতা: পুরো দামের উপর মূলধনী লাভের হার, সারচার্জ ও সেস সহ, ₹50 লাখের কোনো সীমা নেই (ধারা 393(2), পুরোনো 195)।',
        ]),
        ('স্ট্যাম্প ডিউটি মূল্যের ফারাক আর নগদ', [
            'স্ট্যাম্প ডিউটি মূল্য দামের চেয়ে ₹50,000 আর দামের 10%-এর মধ্যে যেটা বেশি তার চেয়েও বেশি হলে, পুরো ফারাকটাই আপনার অন্যান্য উৎস থেকে আয় (ধারা 92(2)(m), পুরোনো 56(2)(x))। আত্মীয়ের কাছ থেকে কিনলে এই নিয়ম খাটে না।',
            'বিক্রেতা কোনো সম্পত্তির জন্য ₹20,000 বা তার বেশি নগদ নিতে পারেন না, অগ্রিমও নয় (ধারা 185; ধারা 189(c)-তে “specified sum”), নইলে তাঁর উপর সমপরিমাণ জরিমানা হতে পারে (ধারা 450)। অ্যাকাউন্ট পেয়ি চেক, ড্রাফট বা ব্যাংক ট্রান্সফারে দিন।',
        ]),
        ('উদাহরণ', [
            'আশা একজন আবাসীর কাছ থেকে ₹80,00,000-এ ফ্ল্যাট কেনেন এবং 20 আগস্ট 2026-এ রেজিস্ট্রি করান। স্ট্যাম্প ডিউটি মূল্য ₹92,00,000। TDS বেশি অঙ্কটির 1%: ₹92,000; বিক্রেতা পান ₹79,08,000। Form 141-এ জমা 30 সেপ্টেম্বর 2026-এর মধ্যে, Form 132 15 অক্টোবর 2026-এর মধ্যে। ফারাক ₹12,00,000, ₹8,00,000-এর বেশি: এটি 2026-27-এ তাঁর আয়।',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'চুক্তি',
    'The seller is':
        'বিক্রেতা',
    'Resident in India':
        'ভারতের আবাসী',
    'Non-resident (NRI)':
        'অনাবাসী (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'করের হিসাবে, নাগরিকত্ব নয়। বিক্রেতা অনাবাসী হলে TDS আলাদা',
    'Price you pay':
        'আপনি যে দাম দিচ্ছেন',
    'All of it: the token, the advances and the rest':
        'পুরোটা: টোকেন, অগ্রিম আর বাকিটা',
    'Stamp duty value':
        'স্ট্যাম্প ডিউটি মূল্য',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'রেজিস্ট্রার যে সার্কেল রেট বা রেডি রেকনার মূল্য ধরেন। দামের সমান হলে ফাঁকা রাখুন',
    'Date you pay':
        'টাকা দেওয়ার তারিখ',
    'The registration date, or the day you pay most of the price':
        'রেজিস্ট্রির তারিখ, বা যেদিন দামের বেশিরভাগ দেন',
    'The seller has not given me a PAN':
        'বিক্রেতা আমাকে PAN দেননি',
    'Paid in cash':
        'নগদে দেওয়া',
    'Any part of the price, the token or an advance, in cash':
        'দাম, টোকেন বা অগ্রিমের যেকোনো অংশ, নগদে',
    'Agreement signed before registration':
        'রেজিস্ট্রির আগে হওয়া চুক্তিপত্র',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'দাম ঠিক করা চুক্তিপত্র রেজিস্ট্রির আগের কোনো তারিখে সই হয়েছিল',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'দামের কিছু অংশ চুক্তির তারিখে বা তার আগে অ্যাকাউন্ট পেয়ি চেক, ড্রাফট বা ব্যাংক ট্রান্সফারে দেওয়া হয়েছিল',
    'Stamp duty value on the agreement date':
        'চুক্তির তারিখে স্ট্যাম্প ডিউটি মূল্য',
    'Used instead of the value above when both boxes are ticked':
        'দুটো বাক্সেই টিক থাকলে উপরের মূল্যের বদলে এটি নেওয়া হয়',
    'You and the seller':
        'আপনি ও বিক্রেতা',
    'I am buying from a relative':
        'আমি একজন আত্মীয়ের কাছ থেকে কিনছি',
    'Your other taxable income this year':
        'এই বছরে আপনার অন্য করযোগ্য আয়',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'ছাড়ের পরে। শুধু স্ট্যাম্প ডিউটি মূল্যের ফারাকের উপর করের আন্দাজের জন্য',
    'A non-resident seller has owned it':
        'অনাবাসী বিক্রেতার মালিকানা কতদিনের',
    'More than 24 months':
        '24 মাসের বেশি',
    '24 months or less':
        '24 মাস বা কম',
    'Your purchase':
        'আপনার কেনা',
    'Enter the price you pay to see your checklist.':
        'আপনার চেকলিস্ট দেখতে আপনি যে দাম দিচ্ছেন তা লিখুন।',
    'TDS on each payment, with joint buyers or sellers':
        'প্রতিটি কিস্তিতে TDS, যৌথ ক্রেতা বা বিক্রেতা সহ',
    'Check the date you pay.':
        'টাকা দেওয়ার তারিখ দেখে নিন।',
    'Seller':
        'বিক্রেতা',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'বিক্রেতা PAN দেননি: নিয়ম 217-এর তথ্য না দিলে বেশি হার লাগতে পারে। লিখিতভাবে চেয়ে নিন।',
    'Check the seller’s PAN before the first payment.':
        'প্রথম কিস্তির আগে বিক্রেতার PAN যাচাই করে নিন।',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS স্ট্যাম্প ডিউটি মূল্যের উপর, কারণ তা দামের চেয়ে বেশি।',
    'TDS rate':
        'TDS-এর হার',
    'TDS to deduct':
        'কাটার TDS',
    'You pay the seller':
        'আপনি বিক্রেতাকে দেন',
    'Deposit the TDS by':
        'TDS জমার শেষ তারিখ',
    'Give the seller Form 132 by':
        'বিক্রেতাকে Form 132 দেওয়ার শেষ তারিখ',
    'File Form 144 by':
        'Form 144 জমার শেষ তারিখ',
    'Give the seller Form 131 by':
        'বিক্রেতাকে Form 131 দেওয়ার শেষ তারিখ',
    'Enter the date you pay to see the deposit dates.':
        'জমার তারিখ দেখতে টাকা দেওয়ার তারিখ লিখুন।',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'আত্মীয়ের কাছ থেকে কেনা: স্ট্যাম্প ডিউটি মূল্যের ফারাক আপনার আয় নয় (ধারা 92(3))।',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'রেজিস্ট্রারের কাছে স্ট্যাম্প ডিউটি মূল্য জেনে নিন: তা দামের চেয়ে সীমার বেশি হলে ফারাকটা আপনার আয়।',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'চুক্তির তারিখের স্ট্যাম্প ডিউটি মূল্য নেওয়া হয়েছে: চুক্তি আগে হয়েছিল আর কিছু টাকা ব্যাংকের মাধ্যমে দেওয়া হয়েছিল।',
    'The stamp duty value is not above the price: no income to declare.':
        'স্ট্যাম্প ডিউটি মূল্য দামের চেয়ে বেশি নয়: জানানোর মতো কোনো আয় নেই।',
    'Stamp duty value above the price':
        'দামের চেয়ে স্ট্যাম্প ডিউটি মূল্য যত বেশি',
    'Limit for the gap':
        'ফারাকের সীমা',
    'Income to declare':
        'জানানোর আয়',
    'Estimated extra tax, with cess':
        'আন্দাজি বাড়তি কর, সেস সহ',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'বাড়তি কর আপনার লেখা অন্য আয় থেকে স্ল্যাব হারে একটি আন্দাজ।',
    'Cash limit (section 185)':
        'নগদের সীমা (ধারা 185)',
    'The cash is more than the price: check the figures.':
        'নগদ দামের চেয়ে বেশি: অঙ্কগুলো দেখে নিন।',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'প্রতিটি কিস্তি থেকে TDS কাটা হয়। উপরের তারিখগুলো আপনার লেখা তারিখের কিস্তির; অন্য মাসে দেওয়া টোকেন বা কিস্তির নিজস্ব তারিখ আছে।',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'বিক্রেতা বিক্রির আগে কম কাটার শংসাপত্র (Form 128) নিলে এই TDS কমতে পারে।',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'অঙ্কগুলো এই সাইটের TDS, স্ট্যাম্প ডিউটি মূল্য ও নগদ নিয়ম ক্যালকুলেটর দিয়ে হিসাব করা। এটি তথ্য, পরামর্শ নয়।',
    'Your checklist':
        'আপনার চেকলিস্ট',
    'Download calendar file (.ics)':
        'ক্যালেন্ডার ফাইল (.ics) ডাউনলোড করুন',
    'No TDS to deduct':
        'কোনো TDS কাটতে হবে না',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'কাটার TDS: $1$2$3, জমা $4-এর মধ্যে'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'কাটার TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'আপনি বিক্রেতাকে $1 দেন।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'আপনি বিক্রেতাকে $1 দেন। আরও একটি বিষয়ে পদক্ষেপ দরকার: চেকলিস্ট দেখুন।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'আপনি বিক্রেতাকে $1 দেন। আরও দুটি বিষয়ে পদক্ষেপ দরকার: চেকলিস্ট দেখুন।'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'এই চেকলিস্ট আয়কর আইন, 2025 অনুযায়ী $1 থেকে দেওয়া টাকার জন্য।'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'বিক্রেতা PAN দেননি, তাই TDS $1 (ধারা 397(2))। টাকা দেওয়ার আগে PAN চেয়ে নিন।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'আপনি যা দেন তা থেকে $1 TDS কাটুন, টোকেন ও অগ্রিম সহ।'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'কোনো TDS নেই: দাম আর স্ট্যাম্প ডিউটি মূল্য দুটোই $1-এর কম।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS কাটুন (পুরো দামের $2): বিক্রেতা অনাবাসী, তাই $3 নয়, মূলধনী লাভের হার লাগে।'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ই-ফাইলিং পোর্টালে Form 141 (Schedule E) দিয়ে $1-এর মধ্যে TDS জমা দিন।'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ই-ফাইলিং পোর্টালে Form 141 দিয়ে $1-এর মধ্যে TDS জমা দিন। TAN লাগে না।'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1-এর মধ্যে বিক্রেতাকে Form 132 দিন।'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN নিন, $1-এর মধ্যে TDS জমা দিন আর $2-এর মধ্যে Form 144 দাখিল করুন।'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1-এর মধ্যে বিক্রেতাকে Form 131 দিন।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'স্ট্যাম্প ডিউটি মূল্য দামের চেয়ে $1 বেশি, $2-এর সীমার বেশি: $4-এর রিটার্নে $3 অন্যান্য উৎস থেকে আয় হিসাবে দেখান (ধারা 92(2)(m))।'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'বিক্রির সময় আপনার খরচ হবে স্ট্যাম্প ডিউটি মূল্য, $1।'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'রিটার্নের শেষ তারিখ $1: ফারাকটি অন্যান্য উৎস থেকে আয় হিসাবে দেখান।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'স্ট্যাম্প ডিউটি মূল্য দামের চেয়ে $1 বেশি, $2-এর সীমার মধ্যে: জানানোর মতো কোনো আয় নেই।'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 নগদ, $2-এর কম (ধারা 185)। বাকিটা অ্যাকাউন্ট পেয়ি চেক, ড্রাফট বা ব্যাংক ট্রান্সফারে দিন।'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 নগদ চলবে না: বিক্রেতা কোনো সম্পত্তির জন্য $2 বা তার বেশি নগদ নিতে পারেন না, অগ্রিমও নয় (ধারা 185)। অ্যাকাউন্ট পেয়ি চেক, ড্রাফট বা ব্যাংক ট্রান্সফারে দিন।'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'অ্যাকাউন্ট পেয়ি চেক, ড্রাফট বা ব্যাংক ট্রান্সফারে দিন: বিক্রেতা কোনো সম্পত্তির জন্য $1 বা তার বেশি নগদ নিতে পারেন না (ধারা 185)।'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
