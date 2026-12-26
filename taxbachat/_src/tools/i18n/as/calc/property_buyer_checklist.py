"""as page as/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='সম্পত্তি ক্ৰেতাৰ কৰ চেকলিষ্ট',
    title='ঘৰ কিনোঁতে কৰৰ চেকলিষ্ট: TDS, ষ্টাম্প মাচুল মূল্য আৰু নগদ' + " | " + C.SITE_NAME,
    desc='ঘৰ, ফ্লেট বা প্লট কিনিছে? কাটিবলগীয়া TDS আৰু জমাৰ তাৰিখ, ষ্টাম্প মাচুল মূল্যৰ পাৰ্থক্য, নগদৰ সীমা আৰু NRI বিক্ৰেতাৰ নিয়ম চাওক।',
    blurb='ঘৰ বা প্লট কিনিছে: কাটিবলগীয়া TDS আৰু জমাৰ তাৰিখ, ষ্টাম্প মাচুল মূল্যৰ পাৰ্থক্য, নগদৰ সীমা আৰু NRI বিক্ৰেতাৰ নিয়ম।',
    h1='সম্পত্তি ক্ৰেতাৰ কৰ চেকলিষ্ট',
    lede='ঘৰ, ফ্লেট বা প্লট কিনিছে? দাম, ষ্টাম্প মাচুল মূল্য আৰু ধন দিয়াৰ তাৰিখ দিয়ক। কিমান TDS কাটিব লাগে আৰু কেতিয়ালৈ জমা দিব লাগে, ষ্টাম্প মাচুল মূল্যৰ পাৰ্থক্য আপোনাৰ আয় নেকি, নগদ চলিব নে নাই, আৰু বিক্ৰেতা অনাবাসী হ’লে কি সলনি হয়, দেখিব।',
    small='1 এপ্ৰিল 2026ৰ পৰা আন এজন ব্যক্তিৰ পৰা মাটি বা ঘৰ (কৃষিভূমি নহয়) কিনা ব্যক্তিৰ বাবে। TDS, পাৰ্থক্য আৰু নগদৰ নিয়ম এই চাইটৰ সম্পত্তি TDS, NRI সম্পত্তি TDS, ষ্টাম্প মাচুল মূল্যৰ পাৰ্থক্য আৰু নগদ নিয়ম কেলকুলেটৰেৰে হিচাপ কৰা হয়।' + ' ' + SHORT,
    secs=[
        ('চেকলিষ্ট কেনেকৈ তৈয়াৰ হয়', [
            'প্ৰথমে বিক্ৰেতাৰ PAN লওক। PAN নাথাকিলে TDS অন্ততঃ 20% (ধাৰা 397(2))। নিবাসী বিক্ৰেতা: দাম বা ষ্টাম্প মাচুল মূল্যৰ ভিতৰত যিটো বেছি তাৰ 1%, যেতিয়া কোনো এটা ₹50 লাখ বা তাতকৈ বেছি (ধাৰা 393(1), তালিকাৰ ক্ৰম 3(i), পুৰণি 194-IA; Note 3, বিত্ত আইন, 2026 অনুসৰি সলনি কৰা)।',
            'কটা মাহটো শেষ হোৱাৰ ত্ৰিশ দিনৰ ভিতৰত ই-ফাইলিং পৰ্টেলত Form 141 ৰে TDS জমা দিয়ক (নিয়ম 218(3)), আৰু তাৰ পিছত পোন্ধৰ দিনৰ ভিতৰত বিক্ৰেতাক Form 132 দিয়ক। TAN নালাগে। অনাবাসী বিক্ৰেতা: গোটেই দামৰ ওপৰত মূলধনী লাভৰ হাৰ, চাৰ্চাৰ্জ আৰু চেছ সহ, ₹50 লাখৰ কোনো সীমা নাই (ধাৰা 393(2), পুৰণি 195)।',
        ]),
        ('ষ্টাম্প মাচুল মূল্যৰ পাৰ্থক্য আৰু নগদ', [
            'ষ্টাম্প মাচুল মূল্য দামতকৈ, ₹50,000 আৰু দামৰ 10%ৰ ভিতৰত যিটো বেছি তাতকৈও বেছি হ’লে, গোটেই পাৰ্থক্যটো আপোনাৰ অন্য উৎসৰ পৰা আয় (ধাৰা 92(2)(m), পুৰণি 56(2)(x))। সম্বন্ধীয়ৰ পৰা কিনিলে এই নিয়ম নাখাটে।',
            'বিক্ৰেতাই সম্পত্তিৰ বাবে ₹20,000 বা তাতকৈ বেছি নগদ ল’ব নোৱাৰে, অগ্ৰিমো নহয় (ধাৰা 185; ধাৰা 189(c)ত “specified sum”), নহ’লে তেওঁৰ ওপৰত সমপৰিমাণৰ জৰিমনা হ’ব পাৰে (ধাৰা 450)। একাউণ্ট পেয়ী চেক, ড্ৰাফ্ট বা বেংক ট্ৰান্সফাৰেৰে দিয়ক।',
        ]),
        ('উদাহৰণ', [
            'আশাই এজন নিবাসীৰ পৰা ₹80,00,000ত ফ্লেট কিনে আৰু 20 আগষ্ট 2026ত পঞ্জীয়ন কৰে। ষ্টাম্প মাচুল মূল্য ₹92,00,000। TDS বেছি অংকটোৰ 1%: ₹92,000; বিক্ৰেতাই পায় ₹79,08,000। Form 141 ৰে 30 ছেপ্টেম্বৰ 2026ৰ ভিতৰত জমা, Form 132 15 অক্টোবৰ 2026ৰ ভিতৰত। পাৰ্থক্য ₹12,00,000, ₹8,00,000তকৈ বেছি: এইটো 2026-27ত তেওঁৰ আয়।',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'চুক্তি',
    'The seller is':
        'বিক্ৰেতা',
    'Resident in India':
        'ভাৰতৰ নিবাসী',
    'Non-resident (NRI)':
        'অনাবাসী (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'কৰৰ হিচাপত, নাগৰিকত্ব নহয়। বিক্ৰেতা অনাবাসী হ’লে TDS বেলেগ',
    'Price you pay':
        'আপুনি দিয়া দাম',
    'All of it: the token, the advances and the rest':
        'গোটেইখিনি: টোকেন, অগ্ৰিম আৰু বাকীখিনি',
    'Stamp duty value':
        'ষ্টাম্প মাচুল মূল্য',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'পঞ্জীয়কে ধৰা চৰকাৰী মূল্য। দামৰ সমান হ’লে খালী ৰাখক',
    'Date you pay':
        'ধন দিয়াৰ তাৰিখ',
    'The registration date, or the day you pay most of the price':
        'পঞ্জীয়নৰ তাৰিখ, বা যিদিনা দামৰ বেছিভাগ দিয়ে',
    'The seller has not given me a PAN':
        'বিক্ৰেতাই মোক PAN দিয়া নাই',
    'Paid in cash':
        'নগদকৈ দিয়া',
    'Any part of the price, the token or an advance, in cash':
        'দাম, টোকেন বা অগ্ৰিমৰ যিকোনো অংশ, নগদকৈ',
    'Agreement signed before registration':
        'পঞ্জীয়নৰ আগতে হোৱা চুক্তি',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'দাম ঠিক কৰা চুক্তিখন পঞ্জীয়নতকৈ আগৰ তাৰিখত চহী হৈছিল',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'দামৰ কিছু অংশ চুক্তিৰ তাৰিখত বা তাৰ আগতে একাউণ্ট পেয়ী চেক, ড্ৰাফ্ট বা বেংক ট্ৰান্সফাৰেৰে দিয়া হৈছিল',
    'Stamp duty value on the agreement date':
        'চুক্তিৰ তাৰিখত ষ্টাম্প মাচুল মূল্য',
    'Used instead of the value above when both boxes are ticked':
        'দুয়োটা বাকচত টিক থাকিলে ওপৰৰ মূল্যৰ সলনি এইটো লোৱা হয়',
    'You and the seller':
        'আপুনি আৰু বিক্ৰেতা',
    'I am buying from a relative':
        'মই এজন সম্বন্ধীয়ৰ পৰা কিনিছোঁ',
    'Your other taxable income this year':
        'এই বছৰ আপোনাৰ অন্য কৰযোগ্য আয়',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'কৰ্তনৰ পিছত। কেৱল ষ্টাম্প মাচুল মূল্যৰ পাৰ্থক্যৰ ওপৰত কৰৰ আনুমানিক হিচাপৰ বাবে',
    'A non-resident seller has owned it':
        'অনাবাসী বিক্ৰেতাৰ হাতত এইটো কিমান দিনৰ পৰা আছে',
    'More than 24 months':
        '24 মাহতকৈ বেছি',
    '24 months or less':
        '24 মাহ বা কম',
    'Your purchase':
        'আপোনাৰ ক্ৰয়',
    'Enter the price you pay to see your checklist.':
        'আপোনাৰ চেকলিষ্ট চাবলৈ আপুনি দিয়া দাম দিয়ক।',
    'TDS on each payment, with joint buyers or sellers':
        'প্ৰতিটো পৰিশোধত TDS, যৌথ ক্ৰেতা বা বিক্ৰেতা সহ',
    'Check the date you pay.':
        'ধন দিয়াৰ তাৰিখ পৰীক্ষা কৰক।',
    'Seller':
        'বিক্ৰেতা',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'বিক্ৰেতাই PAN দিয়া নাই: নিয়ম 217ৰ তথ্য নিদিলে বেছি হাৰ লাগিব পাৰে। লিখিতভাৱে বিচাৰক।',
    'Check the seller’s PAN before the first payment.':
        'প্ৰথম পৰিশোধৰ আগতে বিক্ৰেতাৰ PAN পৰীক্ষা কৰক।',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS ষ্টাম্প মাচুল মূল্যৰ ওপৰত, কিয়নো সেয়া দামতকৈ বেছি।',
    'TDS rate':
        'TDS-ৰ হাৰ',
    'TDS to deduct':
        'কাটিবলগীয়া TDS',
    'You pay the seller':
        'আপুনি বিক্ৰেতাক দিয়ে',
    'Deposit the TDS by':
        'TDS জমাৰ শেষ তাৰিখ',
    'Give the seller Form 132 by':
        'বিক্ৰেতাক Form 132 দিয়াৰ শেষ তাৰিখ',
    'File Form 144 by':
        'Form 144 দাখিলৰ শেষ তাৰিখ',
    'Give the seller Form 131 by':
        'বিক্ৰেতাক Form 131 দিয়াৰ শেষ তাৰিখ',
    'Enter the date you pay to see the deposit dates.':
        'জমাৰ তাৰিখ চাবলৈ ধন দিয়াৰ তাৰিখ দিয়ক।',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'সম্বন্ধীয়ৰ পৰা ক্ৰয়: ষ্টাম্প মাচুল মূল্যৰ পাৰ্থক্য আপোনাৰ আয় নহয় (ধাৰা 92(3))।',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'পঞ্জীয়কৰ পৰা ষ্টাম্প মাচুল মূল্য জানক: সেয়া দামতকৈ সীমাতকৈ বেছি হ’লে পাৰ্থক্যটো আপোনাৰ আয়।',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'চুক্তিৰ তাৰিখৰ ষ্টাম্প মাচুল মূল্য লোৱা হৈছে: চুক্তি আগতে হৈছিল আৰু কিছু অংশ বেংকৰ জৰিয়তে দিয়া হৈছিল।',
    'The stamp duty value is not above the price: no income to declare.':
        'ষ্টাম্প মাচুল মূল্য দামতকৈ বেছি নহয়: দেখুৱাবলগীয়া কোনো আয় নাই।',
    'Stamp duty value above the price':
        'দামতকৈ বেছি ষ্টাম্প মাচুল মূল্য',
    'Limit for the gap':
        'পাৰ্থক্যৰ সীমা',
    'Income to declare':
        'দেখুৱাবলগীয়া আয়',
    'Estimated extra tax, with cess':
        'আনুমানিক অতিৰিক্ত কৰ, চেছ সহ',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'অতিৰিক্ত কৰ আপুনি দিয়া অন্য আয়ৰ পৰা স্লেব হাৰত কৰা এটা অনুমান।',
    'Cash limit (section 185)':
        'নগদৰ সীমা (ধাৰা 185)',
    'The cash is more than the price: check the figures.':
        'নগদ দামতকৈ বেছি: অংকবোৰ পৰীক্ষা কৰক।',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'প্ৰতিটো পৰিশোধৰ পৰা TDS কটা হয়। ওপৰৰ তাৰিখবোৰ আপুনি দিয়া তাৰিখৰ পৰিশোধৰ; আন মাহত দিয়া টোকেন বা কিস্তিৰ নিজৰ তাৰিখ থাকে।',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'বিক্ৰেতাই বিক্ৰীৰ আগতে কম কৰ্তনৰ প্ৰমাণপত্ৰ (Form 128) ল’লে এই TDS কমিব পাৰে।',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'অংকবোৰ এই চাইটৰ TDS, ষ্টাম্প মাচুল মূল্য আৰু নগদ নিয়ম কেলকুলেটৰেৰে হিচাপ কৰা। এইটো তথ্য, পৰামৰ্শ নহয়।',
    'Your checklist':
        'আপোনাৰ চেকলিষ্ট',
    'Download calendar file (.ics)':
        'কেলেণ্ডাৰ ফাইল (.ics) ডাউনলোড কৰক',
    'No TDS to deduct':
        'কোনো TDS কাটিব নালাগে',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'কাটিবলগীয়া TDS: $1$2$3, $4ৰ ভিতৰত জমা দিয়ক'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'কাটিবলগীয়া TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'আপুনি বিক্ৰেতাক $1 দিয়ে।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'আপুনি বিক্ৰেতাক $1 দিয়ে। আৰু এটা কথাত পদক্ষেপ লাগে: চেকলিষ্ট চাওক।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'আপুনি বিক্ৰেতাক $1 দিয়ে। আৰু দুটা কথাত পদক্ষেপ লাগে: চেকলিষ্ট চাওক।'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'এই চেকলিষ্ট আয়কৰ আইন, 2025 অনুসৰি $1ৰ পৰা হোৱা পৰিশোধৰ বাবে।'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'বিক্ৰেতাই PAN দিয়া নাই, সেয়েহে TDS $1 (ধাৰা 397(2))। ধন দিয়াৰ আগতে PAN বিচাৰক।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'আপুনি দিয়া ধনৰ পৰা $1 TDS কাটক, টোকেন আৰু অগ্ৰিম সহ।'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'কোনো TDS নাই: দাম আৰু ষ্টাম্প মাচুল মূল্য দুয়োটা $1তকৈ কম।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS কাটক (গোটেই দামৰ $2): বিক্ৰেতা অনাবাসী, সেয়েহে $3 নহয়, মূলধনী লাভৰ হাৰ লাগে।'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ই-ফাইলিং পৰ্টেলত Form 141 (Schedule E) ৰে $1ৰ ভিতৰত TDS জমা দিয়ক।'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ই-ফাইলিং পৰ্টেলত Form 141 ৰে $1ৰ ভিতৰত TDS জমা দিয়ক। TAN নালাগে।'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1ৰ ভিতৰত বিক্ৰেতাক Form 132 দিয়ক।'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN লওক, $1ৰ ভিতৰত TDS জমা দিয়ক আৰু $2ৰ ভিতৰত Form 144 দাখিল কৰক।'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1ৰ ভিতৰত বিক্ৰেতাক Form 131 দিয়ক।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'ষ্টাম্প মাচুল মূল্য দামতকৈ $1 বেছি, $2ৰ সীমাতকৈ বেছি: $4ৰ ৰিটাৰ্ণত $3 অন্য উৎসৰ পৰা আয় হিচাপে দেখুৱাওক (ধাৰা 92(2)(m))।'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'বিক্ৰী কৰোঁতে আপোনাৰ খৰচ হ’ব ষ্টাম্প মাচুল মূল্য, $1।'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'ৰিটাৰ্ণৰ শেষ তাৰিখ $1: পাৰ্থক্যটো অন্য উৎসৰ পৰা আয় হিচাপে দেখুৱাওক।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'ষ্টাম্প মাচুল মূল্য দামতকৈ $1 বেছি, $2ৰ সীমাৰ ভিতৰত: দেখুৱাবলগীয়া কোনো আয় নাই।'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 নগদ, $2তকৈ কম (ধাৰা 185)। বাকীখিনি একাউণ্ট পেয়ী চেক, ড্ৰাফ্ট বা বেংক ট্ৰান্সফাৰেৰে দিয়ক।'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 নগদ নচলে: বিক্ৰেতাই সম্পত্তিৰ বাবে $2 বা তাতকৈ বেছি নগদ ল’ব নোৱাৰে, অগ্ৰিমো নহয় (ধাৰা 185)। একাউণ্ট পেয়ী চেক, ড্ৰাফ্ট বা বেংক ট্ৰান্সফাৰেৰে দিয়ক।'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'একাউণ্ট পেয়ী চেক, ড্ৰাফ্ট বা বেংক ট্ৰান্সফাৰেৰে দিয়ক: বিক্ৰেতাই সম্পত্তিৰ বাবে $1 বা তাতকৈ বেছি নগদ ল’ব নোৱাৰে (ধাৰা 185)।'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
