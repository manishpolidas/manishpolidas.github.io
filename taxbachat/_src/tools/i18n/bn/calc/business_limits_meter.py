"""Bengali page bn/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='ব্যবসার সীমার মিটার',
    title=f'ব্যবসার সীমার মিটার: অডিট, হিসাবের খাতা, GST, আনুমানিক কর, বাংলায়, {Y}' + f" | {C.SITE_NAME}",
    desc='এ পর্যন্ত আর প্রত্যাশিত প্রাপ্তি লিখুন: আনুমানিক কর প্রকল্প, কর অডিট, হিসাবের খাতা আর GST নিবন্ধনের সীমার আগে কত জায়গা বাকি।',
    blurb='এ বছর আপনার ব্যবসা কোন সীমাগুলি পেরিয়েছে, আর কত জায়গা বাকি।',
    h1='ব্যবসার সীমার মিটার',
    lede='এ বছর এ পর্যন্ত প্রাপ্তি আর বছরের বাকি সময়ে প্রত্যাশিত প্রাপ্তি লিখুন। দেখুন আনুমানিক কর প্রকল্প, কর অডিট, হিসাবের খাতা আর GST নিবন্ধনের সীমার আগে কত জায়গা বাকি, আর কোন সীমাগুলি আপনি পেরিয়ে গেছেন।',
    small=f'নিবাসী ব্যক্তি বা HUF-এর জন্য, কর বছর {Y}, নতুন ব্যবস্থার মূল ছাড় ধরে। অঙ্ক শুধু ব্যবসা বা পেশার।' + " " + SHORT,
    secs=[('সীমাগুলি', [
        'আনুমানিক কর প্রকল্প (ধারা 58): টার্নওভার ₹2 কোটি পর্যন্ত, বা নগদ প্রাপ্তির 5% বা কম হলে ₹3 কোটি; ধারা 62(4)-এর তালিকার পেশার জন্য ₹50 লাখ বা ₹75 লাখ।',
        'কর অডিট (ধারা 63): টার্নওভার ₹1 কোটির বেশি, বা নগদ প্রাপ্তি আর নগদ পেমেন্ট দুটোই 5% বা কম হলে ₹10 কোটি; পেশায় ₹50 লাখের বেশি। প্রকল্পের সীমার মধ্যে ধরে নেওয়া মুনাফা ঘোষণা করলে অডিট নেই।',
        'হিসাবের খাতা (ধারা 62): আগের তিন বছরের কোনো বছরে আয় ₹2,50,000-এর বা টার্নওভার ₹25 লাখের বেশি হলে; ধারা 62(4)-এর তালিকার পেশার জন্য সবসময়।',
        'GST নিবন্ধন: পণ্যে ₹40 লাখের, পরিষেবায় ₹20 লাখের বেশি টার্নওভার, কিছু রাজ্যে কম। পেরোনোর 30 দিনের মধ্যে নিবন্ধন করুন।',
    ]), ('মিটার কীভাবে কাজ করে', [
        'বছরের আপনার অঙ্ক = এ পর্যন্ত পাওয়া টাকা আর 31 মার্চ 2027 পর্যন্ত প্রত্যাশিত টাকা; বাকি জায়গা হল প্রতিটি সীমা পর্যন্ত ফারাক।',
        'মূল ছাড়ের বেশি আয়ে ধরে নেওয়া মুনাফার চেয়ে কম ঘোষণা করলে এ বছরই হিসাবের খাতা আর অডিট লাগে (ধারা 58(3) ও 62(2)(c))।',
        'এটা তথ্য, পরামর্শ নয়। নিয়ম সেগুলিই যা কর অডিট, হিসাবের খাতা আর GST নিবন্ধন চেকারে আছে।',
    ])])

W = {}

E = {
    'Your business':
        'আপনার ব্যবসা',
    'Your work':
        'আপনার কাজ',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'ধারা 62(4)-এর তালিকা: আইন, চিকিৎসা, ইঞ্জিনিয়ারিং, স্থাপত্য, অ্যাকাউন্ট্যান্সি, কারিগরি পরামর্শ, ইন্টেরিয়র ডেকোরেশন, তথ্যপ্রযুক্তি (IT), কোম্পানি সেক্রেটারি',
    'A business selling goods':
        'পণ্য বিক্রির ব্যবসা',
    'A business selling services':
        'পরিষেবা দেওয়ার ব্যবসা',
    'A business selling goods and services':
        'পণ্য আর পরিষেবা, দুটোরই ব্যবসা',
    'A profession on the section 62(4) list':
        'ধারা 62(4)-এর তালিকার পেশা',
    'Another profession or freelancing':
        'অন্য পেশা বা ফ্রিল্যান্সিং',
    'Pick your state':
        'আপনার রাজ্য বেছে নিন',
    'Your state or union territory':
        'আপনার রাজ্য বা কেন্দ্রশাসিত অঞ্চল',
    'For the GST limit, which is lower in some states':
        'GST-এর সীমার জন্য, যা কিছু রাজ্যে কম',
    'Receipts for 2026-27':
        '2026-27-এর প্রাপ্তি',
    'Receipts so far':
        'এ পর্যন্ত প্রাপ্তি',
    'Sales or fees since 1 April 2026':
        '1 এপ্রিল 2026 থেকে বিক্রি বা ফি',
    'Expected for the rest of the year':
        'বছরের বাকি সময়ে প্রত্যাশিত',
    'Up to 31 March 2027':
        '31 মার্চ 2027 পর্যন্ত',
    'Share received in cash (%)':
        'নগদে পাওয়া অংশ (%)',
    'Cash, and cheques or drafts that are not account payee':
        'নগদ, আর এমন চেক বা ড্রাফট যা অ্যাকাউন্ট-পেয়ি নয়',
    'More than 5% of my payments are in cash':
        'আমার 5%-এর বেশি পেমেন্ট নগদে হয়',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'তখন অডিটের সীমা ₹10 কোটি নয়, ₹1 কোটি',
    'Profit and other income':
        'মুনাফা আর অন্য আয়',
    'Profit you will declare for the year':
        'বছরের যে মুনাফা আপনি ঘোষণা করবেন',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'ফাঁকা: ধরে নেওয়া মুনাফা (6% বা 8%, বা 50%)',
    'Other income':
        'অন্য আয়',
    'Salary after the standard deduction, interest, rent and the rest':
        'স্ট্যান্ডার্ড ডিডাকশনের পরে বেতন, সুদ, ভাড়া ইত্যাদি',
    'I used the presumptive scheme in any of the last five years':
        'গত পাঁচ বছরের কোনো বছরে আমি আনুমানিক কর প্রকল্প নিয়েছিলাম',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'এখন কম ঘোষণা করলে হিসাবের খাতা আর অডিট লাগবে (ধারা 58(7) ও (8))',
    'Do you need a tax audit?':
        'আপনার কি কর অডিট (tax audit) লাগবে?',
    'Do you need books of account?':
        'আপনাকে কি হিসাবের খাতা রাখতে হবে?',
    'Do you need GST registration?':
        'আপনার কি GST নিবন্ধন লাগবে?',
    'Presumptive tax':
        'আনুমানিক কর',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'ধরে নেওয়া হয়েছে আপনি নিবাসী ব্যক্তি বা HUF, অঙ্কগুলি শুধু ব্যবসা বা পেশার, আর মূল ছাড় নতুন ব্যবস্থার।',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'এ বছর এ পর্যন্ত প্রাপ্তি আর বছরের বাকি সময়ে প্রত্যাশিত প্রাপ্তি লিখুন।',
    'Within':
        'সীমার মধ্যে',
    'Close: within 10%':
        'কাছাকাছি: 10%-এর মধ্যে',
    'Crossed already: out of the scheme':
        'ইতিমধ্যে পেরিয়েছে: প্রকল্পের বাইরে',
    'Expected to cross: out of the scheme':
        'পেরোনোর সম্ভাবনা: প্রকল্পের বাইরে',
    'Audit needed':
        'অডিট দরকার',
    'Audit probably needed':
        'অডিট সম্ভবত দরকার',
    'Over, but excused while you declare the presumptive profit':
        'পেরিয়েছে, তবে ধরে নেওয়া মুনাফা ঘোষণা করলে ছাড়',
    'Always needed for a profession on the section 62(4) list':
        'ধারা 62(4)-এর তালিকার পেশার জন্য সবসময় দরকার',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'সম্ভবত দরকার: আইন আনুমানিক কর প্রকল্পকে স্পষ্ট ছাড় দেয় না',
    'Crossed: books from 2027-28':
        'পেরিয়েছে: 2027-28 থেকে হিসাবের খাতা',
    'Crossed: books probably needed from 2027-28':
        'পেরিয়েছে: 2027-28 থেকে হিসাবের খাতা সম্ভবত দরকার',
    'Enter your profit to check':
        'যাচাইয়ের জন্য আপনার মুনাফা লিখুন',
    'Needed: you declare less than the presumptive profit':
        'দরকার: আপনি ধরে নেওয়া মুনাফার চেয়ে কম ঘোষণা করছেন',
    'Crossed already: register within 30 days':
        'ইতিমধ্যে পেরিয়েছে: 30 দিনের মধ্যে নিবন্ধন করুন',
    'Expected to cross: register within 30 days of crossing':
        'পেরোনোর সম্ভাবনা: পেরোনোর 30 দিনের মধ্যে নিবন্ধন করুন',
    'Not open to this work':
        'এই কাজের জন্য প্রযোজ্য নয়',
    'Presumptive scheme (section 58)':
        'আনুমানিক কর প্রকল্প (ধারা 58)',
    'Tax audit (section 63)':
        'কর অডিট (ধারা 63)',
    'Books of account (section 62)':
        'হিসাবের খাতা (ধারা 62)',
    'Books: turnover (section 62)':
        'হিসাবের খাতা: টার্নওভার (ধারা 62)',
    'Books: income (section 62)':
        'হিসাবের খাতা: আয় (ধারা 62)',
    'Books this year (section 62(2)(c))':
        'এ বছর হিসাবের খাতা (ধারা 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST নিবন্ধন (CGST আইনের ধারা 22)',
    '<em>No</em> limit crossed':
        '<em>কোনো</em> সীমা পেরোয়নি',
    'Receipts for the year':
        'বছরের প্রাপ্তি',
    'Next limit':
        'পরের সীমা',
    'Room left before it':
        'তার আগে বাকি জায়গা',
    'Limit':
        'সীমা',
    'Limit amount':
        'সীমার অঙ্ক',
    'Room left':
        'বাকি জায়গা',
    'Your figure':
        'আপনার অঙ্ক',
    'Status':
        'অবস্থা',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>দুভাবে পড়া হয়।</b> মূল ছাড়ের বেশি আয়ে ধরে নেওয়া মুনাফার চেয়ে কম ঘোষণা করলে, সোজা পড়লে ধারা 58(3)-এ হিসাবের খাতা আর অডিট লাগে; কেউ কেউ মনে করেন এটা শুধু তাঁদের জন্য যাঁরা গত পাঁচ বছরে প্রকল্প নিয়েছিলেন। একজন CA-কে জিজ্ঞেস করুন।',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>আপনার রাজ্যে GST-এর সীমা কম।</b> এখানে কম অঙ্কটাই ধরা হয়েছে; আপনার রাজ্যের GST অফিস থেকে নিশ্চিত হয়ে নিন।',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>আপনার রাজ্য বেছে নিন।</b> কিছু রাজ্যে GST-এর সীমা কম; ততক্ষণ সাধারণ সীমা ধরা হয়েছে।',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'বাকি জায়গা = সীমা বাদ এ বছরের অঙ্ক (এ পর্যন্ত প্রাপ্তি আর প্রত্যাশিত প্রাপ্তি); বিয়োগ চিহ্নের অঙ্ক মানে আপনি সীমা পেরিয়ে গেছেন।',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'এ বছর হিসাবের খাতার কোনো সীমা পেরোলে পরের তিন বছর খাতা রাখতে হবে (ধারা 62(2)(a)); ধরে নেওয়া মুনাফার চেয়ে কম ঘোষণা করলে এ বছরই (ধারা 62(2)(c))।',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST-এর টার্নওভারে আপনার PAN-এর অধীনে সারা ভারতের সব সরবরাহ ধরা হয়, ছাড়প্রাপ্ত আর রপ্তানিও; কিছু ক্ষেত্রে প্রথম টাকা থেকেই নিবন্ধন লাগে, যেমন অন্য রাজ্যে পণ্য বিক্রি।',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'যে চেক বা ড্রাফট অ্যাকাউন্ট-পেয়ি নয়, তা নগদ ধরা হয় (ধারা 58(9) ও 63(5)(b))।',
    'So far plus expected':
        'এ পর্যন্ত আর প্রত্যাশিত',
    'Received in cash':
        'নগদে পাওয়া',
    'Presumptive profit':
        'ধরে নেওয়া মুনাফা',
    '6% of receipts by bank or UPI, 8% of cash':
        'ব্যাংক বা UPI-তে পাওয়া প্রাপ্তির 6%, নগদের 8%',
    'Profit for the year':
        'বছরের মুনাফা',
    'As you entered':
        'যেমন আপনি লিখেছেন',
    'Taken as the presumptive profit':
        'ধরে নেওয়া মুনাফা ধরা হয়েছে',
    'Total income':
        'মোট আয়',
    'Profit plus other income':
        'মুনাফা আর অন্য আয়',
    'Basic exemption':
        'মূল ছাড়',
    'New regime':
        'নতুন ব্যবস্থা',
    'Result':
        'ফল',
    'No limit crossed':
        'কোনো সীমা পেরোয়নি',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3টির মধ্যে $1$2টি$4 সীমা পেরিয়েছে'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27-এর প্রাপ্তি: $1 (এ পর্যন্ত $2 আর প্রত্যাশিত $3), $4 নগদে।'),
    (r"^" + RATE + r" of receipts$",
     'প্রাপ্তির $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27-এ ব্যবসার সীমা: $2টির মধ্যে $1টি পেরিয়েছে।'),
]
