"""Assamese page as/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='ব্যৱসায়ৰ সীমাৰ মিটাৰ',
    title=f'ব্যৱসায়ৰ সীমাৰ মিটাৰ: অডিট, হিচাপ-বহী, GST, আনুমানিক কৰ, অসমীয়াত, {Y}' + f" | {C.SITE_NAME}",
    desc='এতিয়ালৈকে আৰু আশা কৰা প্ৰাপ্তি লিখক: আনুমানিক কৰ আঁচনি, কৰ অডিট, হিচাপ-বহী আৰু GST পঞ্জীয়নৰ সীমাৰ আগতে কিমান সুবিধা বাকী আছে।',
    blurb='এই বছৰ আপোনাৰ ব্যৱসায়ে কোনবোৰ সীমা পাৰ হ’ল, আৰু কিমান সুবিধা বাকী আছে।',
    h1='ব্যৱসায়ৰ সীমাৰ মিটাৰ',
    lede='এই বছৰ এতিয়ালৈকে প্ৰাপ্তি আৰু বছৰৰ বাকী সময়ত আশা কৰা প্ৰাপ্তি লিখক। চাওক আনুমানিক কৰ আঁচনি, কৰ অডিট, হিচাপ-বহী আৰু GST পঞ্জীয়নৰ সীমাৰ আগতে কিমান সুবিধা বাকী আছে, আৰু কোনবোৰ সীমা আপুনি পাৰ হৈছে।',
    small=f'নিবাসী ব্যক্তি বা HUF ৰ বাবে, কৰ বৰ্ষ {Y}, নতুন ব্যৱস্থাৰ মূল ৰেহাইৰ সৈতে। অংক কেৱল ব্যৱসায় বা বৃত্তিৰ।' + " " + SHORT,
    secs=[('সীমাবোৰ', [
        'আনুমানিক কৰ আঁচনি (ধাৰা 58): টাৰ্নঅভাৰ ₹2 কোটিলৈ, বা নগদ ধন প্ৰাপ্তিৰ 5% বা কম হ’লে ₹3 কোটি; ধাৰা 62(4) ৰ তালিকাৰ বৃত্তিৰ বাবে ₹50 লাখ বা ₹75 লাখ।',
        'কৰ অডিট (ধাৰা 63): টাৰ্নঅভাৰ ₹1 কোটিতকৈ বেছি, বা নগদ প্ৰাপ্তি আৰু নগদ পৰিশোধ দুয়োটা 5% বা কম হ’লে ₹10 কোটি; বৃত্তিত ₹50 লাখতকৈ বেছি। আঁচনিৰ সীমাৰ ভিতৰত ধৰি লোৱা লাভ ঘোষণা কৰিলে অডিট নালাগে।',
        'হিচাপ-বহী (ধাৰা 62): আগৰ তিনি বছৰৰ কোনো বছৰত আয় ₹2,50,000 তকৈ বা টাৰ্নঅভাৰ ₹25 লাখতকৈ বেছি হ’লে; ধাৰা 62(4) ৰ তালিকাৰ বৃত্তিৰ বাবে সদায়।',
        'GST পঞ্জীয়ন: সামগ্ৰীত ₹40 লাখতকৈ, সেৱাত ₹20 লাখতকৈ বেছি টাৰ্নঅভাৰ, কিছুমান ৰাজ্যত কম। পাৰ হোৱাৰ 30 দিনৰ ভিতৰত পঞ্জীয়ন কৰক।',
    ]), ('মিটাৰে কেনেকৈ কাম কৰে', [
        'বছৰটোৰ আপোনাৰ অংক = এতিয়ালৈকে পোৱা ধন আৰু 31 মাৰ্চ 2027 লৈ আশা কৰা ধন; বাকী থকা সুবিধা হৈছে প্ৰতিটো সীমালৈ ব্যৱধান।',
        'মূল ৰেহাইতকৈ বেছি আয়ত ধৰি লোৱা লাভতকৈ কম ঘোষণা কৰিলে এই বছৰতেই হিচাপ-বহী আৰু অডিট লাগে (ধাৰা 58(3) আৰু 62(2)(c))।',
        'এয়া তথ্য, পৰামৰ্শ নহয়। নিয়মবোৰ কৰ অডিট, হিচাপ-বহী আৰু GST পঞ্জীয়ন চেকাৰৰ দৰেই।',
    ])])

W = {}

E = {
    'Your business':
        'আপোনাৰ ব্যৱসায়',
    'Your work':
        'আপোনাৰ কাম',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'ধাৰা 62(4) ৰ তালিকা: আইন, চিকিৎসা, অভিযান্ত্ৰিকী, স্থাপত্য, একাউণ্টেন্সি, কাৰিকৰী পৰামৰ্শ, ইণ্টেৰিয়ৰ ডেকোৰেচন, তথ্য প্ৰযুক্তি (IT), কোম্পানী চেক্ৰেটাৰী',
    'A business selling goods':
        'সামগ্ৰী বিক্ৰী কৰা ব্যৱসায়',
    'A business selling services':
        'সেৱা দিয়া ব্যৱসায়',
    'A business selling goods and services':
        'সামগ্ৰী আৰু সেৱা, দুয়োটাৰে ব্যৱসায়',
    'A profession on the section 62(4) list':
        'ধাৰা 62(4) ৰ তালিকাৰ বৃত্তি',
    'Another profession or freelancing':
        'আন বৃত্তি বা ফ্ৰিলান্সিং',
    'Pick your state':
        'আপোনাৰ ৰাজ্য বাছক',
    'Your state or union territory':
        'আপোনাৰ ৰাজ্য বা কেন্দ্ৰীয় শাসিত অঞ্চল',
    'For the GST limit, which is lower in some states':
        'GST ৰ সীমাৰ বাবে, যিটো কিছুমান ৰাজ্যত কম',
    'Receipts for 2026-27':
        '2026-27 ৰ প্ৰাপ্তি',
    'Receipts so far':
        'এতিয়ালৈকে প্ৰাপ্তি',
    'Sales or fees since 1 April 2026':
        '1 এপ্ৰিল 2026 ৰ পৰা বিক্ৰী বা মাচুল',
    'Expected for the rest of the year':
        'বছৰৰ বাকী সময়ত আশা কৰা',
    'Up to 31 March 2027':
        '31 মাৰ্চ 2027 লৈ',
    'Share received in cash (%)':
        'নগদ ধনত পোৱা অংশ (%)',
    'Cash, and cheques or drafts that are not account payee':
        'নগদ ধন, আৰু একাউণ্ট-পেয়ী নোহোৱা চেক বা ড্ৰাফ্ট',
    'More than 5% of my payments are in cash':
        'মোৰ 5% তকৈ বেছি পৰিশোধ নগদ ধনত হয়',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'তেতিয়া অডিটৰ সীমা ₹10 কোটি নহয়, ₹1 কোটি',
    'Profit and other income':
        'লাভ আৰু আন আয়',
    'Profit you will declare for the year':
        'বছৰটোৰ যি লাভ আপুনি ঘোষণা কৰিব',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'খালী: ধৰি লোৱা লাভ (6% বা 8%, বা 50%)',
    'Other income':
        'আন আয়',
    'Salary after the standard deduction, interest, rent and the rest':
        'ষ্টেণ্ডাৰ্ড ডিডাকচনৰ পিছৰ দৰমহা, সুত, ভাড়া আদি',
    'I used the presumptive scheme in any of the last five years':
        'যোৱা পাঁচ বছৰৰ কোনো বছৰত মই আনুমানিক কৰ আঁচনি লৈছিলোঁ',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'এতিয়া কম ঘোষণা কৰিলে হিচাপ-বহী আৰু অডিট লাগিব (ধাৰা 58(7) আৰু (8))',
    'Do you need a tax audit?':
        'আপোনাক কৰ অডিট (tax audit) লাগিবনে?',
    'Do you need books of account?':
        'আপুনি হিচাপ-বহী ৰাখিব লাগিবনে?',
    'Do you need GST registration?':
        'আপোনাক GST পঞ্জীয়ন লাগিবনে?',
    'Presumptive tax':
        'আনুমানিক কৰ',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'ধৰি লোৱা হৈছে যে আপুনি নিবাসী ব্যক্তি বা HUF, অংকবোৰ কেৱল ব্যৱসায় বা বৃত্তিৰ, আৰু মূল ৰেহাই নতুন ব্যৱস্থাৰ।',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'এই বছৰ এতিয়ালৈকে প্ৰাপ্তি আৰু বছৰৰ বাকী সময়ত আশা কৰা প্ৰাপ্তি লিখক।',
    'Within':
        'সীমাৰ ভিতৰত',
    'Close: within 10%':
        'ওচৰত: 10% ৰ ভিতৰত',
    'Crossed already: out of the scheme':
        'ইতিমধ্যে পাৰ হ’ল: আঁচনিৰ বাহিৰত',
    'Expected to cross: out of the scheme':
        'পাৰ হোৱাৰ সম্ভাৱনা: আঁচনিৰ বাহিৰত',
    'Audit needed':
        'অডিট লাগিব',
    'Audit probably needed':
        'অডিট সম্ভৱতঃ লাগিব',
    'Over, but excused while you declare the presumptive profit':
        'পাৰ হ’ল, কিন্তু ধৰি লোৱা লাভ ঘোষণা কৰি থাকিলে ৰেহাই',
    'Always needed for a profession on the section 62(4) list':
        'ধাৰা 62(4) ৰ তালিকাৰ বৃত্তিৰ বাবে সদায় লাগিব',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'সম্ভৱতঃ লাগিব: আইনে আনুমানিক কৰ আঁচনিক স্পষ্ট ৰেহাই নিদিয়ে',
    'Crossed: books from 2027-28':
        'পাৰ হ’ল: 2027-28 ৰ পৰা হিচাপ-বহী',
    'Crossed: books probably needed from 2027-28':
        'পাৰ হ’ল: 2027-28 ৰ পৰা হিচাপ-বহী সম্ভৱতঃ লাগিব',
    'Enter your profit to check':
        'পৰীক্ষা কৰিবলৈ আপোনাৰ লাভ লিখক',
    'Needed: you declare less than the presumptive profit':
        'লাগিব: আপুনি ধৰি লোৱা লাভতকৈ কম ঘোষণা কৰিছে',
    'Crossed already: register within 30 days':
        'ইতিমধ্যে পাৰ হ’ল: 30 দিনৰ ভিতৰত পঞ্জীয়ন কৰক',
    'Expected to cross: register within 30 days of crossing':
        'পাৰ হোৱাৰ সম্ভাৱনা: পাৰ হোৱাৰ 30 দিনৰ ভিতৰত পঞ্জীয়ন কৰক',
    'Not open to this work':
        'এই কামৰ বাবে উপলব্ধ নহয়',
    'Presumptive scheme (section 58)':
        'আনুমানিক কৰ আঁচনি (ধাৰা 58)',
    'Tax audit (section 63)':
        'কৰ অডিট (ধাৰা 63)',
    'Books of account (section 62)':
        'হিচাপ-বহী (ধাৰা 62)',
    'Books: turnover (section 62)':
        'হিচাপ-বহী: টাৰ্নঅভাৰ (ধাৰা 62)',
    'Books: income (section 62)':
        'হিচাপ-বহী: আয় (ধাৰা 62)',
    'Books this year (section 62(2)(c))':
        'এই বছৰ হিচাপ-বহী (ধাৰা 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST পঞ্জীয়ন (CGST আইনৰ ধাৰা 22)',
    '<em>No</em> limit crossed':
        '<em>কোনো</em> সীমা পাৰ হোৱা নাই',
    'Receipts for the year':
        'বছৰটোৰ প্ৰাপ্তি',
    'Next limit':
        'পিছৰ সীমা',
    'Room left before it':
        'তাৰ আগতে বাকী থকা সুবিধা',
    'Limit':
        'সীমা',
    'Limit amount':
        'সীমাৰ পৰিমাণ',
    'Room left':
        'বাকী থকা সুবিধা',
    'Your figure':
        'আপোনাৰ অংক',
    'Status':
        'স্থিতি',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>দুই ধৰণে পঢ়া হয়।</b> মূল ৰেহাইতকৈ বেছি আয়ত ধৰি লোৱা লাভতকৈ কম ঘোষণা কৰিলে, পোনপটীয়াকৈ পঢ়িলে ধাৰা 58(3) ত হিচাপ-বহী আৰু অডিট লাগে; কিছুমানে ভাবে এয়া কেৱল যোৱা পাঁচ বছৰত আঁচনি লোৱাসকলৰ বাবে। এজন CA ক সোধক।',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>আপোনাৰ ৰাজ্যত GST ৰ সীমা কম।</b> ইয়াত কম পৰিমাণটোকে লোৱা হৈছে; আপোনাৰ ৰাজ্যৰ GST কাৰ্যালয়ৰ পৰা নিশ্চিত হওক।',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>আপোনাৰ ৰাজ্য বাছক।</b> কিছুমান ৰাজ্যত GST ৰ সীমা কম; তেতিয়ালৈকে সাধাৰণ সীমা লোৱা হৈছে।',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'বাকী থকা সুবিধা = সীমা বিয়োগ এই বছৰৰ অংক (এতিয়ালৈকে প্ৰাপ্তি আৰু আশা কৰা প্ৰাপ্তি); বিয়োগ চিনৰ অংক মানে আপুনি সীমা পাৰ হৈছে।',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'এই বছৰ হিচাপ-বহীৰ কোনো সীমা পাৰ হ’লে পিছৰ তিনি বছৰ হিচাপ-বহী ৰাখিব লাগিব (ধাৰা 62(2)(a)); ধৰি লোৱা লাভতকৈ কম ঘোষণা কৰিলে এই বছৰতেই (ধাৰা 62(2)(c))।',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST ৰ টাৰ্নঅভাৰত আপোনাৰ PAN ৰ অধীনত সমগ্ৰ ভাৰতৰ সকলো যোগান ধৰা হয়, ৰেহাই পোৱা আৰু ৰপ্তানিও; কিছুমান ক্ষেত্ৰত প্ৰথম টকাৰ পৰাই পঞ্জীয়ন লাগে, যেনে আন ৰাজ্যলৈ সামগ্ৰী বিক্ৰী।',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'একাউণ্ট-পেয়ী নোহোৱা চেক বা ড্ৰাফ্ট নগদ ধন বুলি ধৰা হয় (ধাৰা 58(9) আৰু 63(5)(b))।',
    'So far plus expected':
        'এতিয়ালৈকে আৰু আশা কৰা',
    'Received in cash':
        'নগদ ধনত পোৱা',
    'Presumptive profit':
        'ধৰি লোৱা লাভ',
    '6% of receipts by bank or UPI, 8% of cash':
        'বেংক বা UPI ৰে পোৱা প্ৰাপ্তিৰ 6%, নগদৰ 8%',
    'Profit for the year':
        'বছৰটোৰ লাভ',
    'As you entered':
        'আপুনি যেনেকৈ লিখিলে',
    'Taken as the presumptive profit':
        'ধৰি লোৱা লাভ লোৱা হৈছে',
    'Total income':
        'মুঠ আয়',
    'Profit plus other income':
        'লাভ আৰু আন আয়',
    'Basic exemption':
        'মূল ৰেহাই',
    'New regime':
        'নতুন ব্যৱস্থা',
    'Result':
        'ফলাফল',
    'No limit crossed':
        'কোনো সীমা পাৰ হোৱা নাই',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 টাৰ ভিতৰত $1$2 টা$4 সীমা পাৰ হ’ল'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 ৰ প্ৰাপ্তি: $1 (এতিয়ালৈকে $2 আৰু আশা কৰা $3), $4 নগদ ধনত।'),
    (r"^" + RATE + r" of receipts$",
     'প্ৰাপ্তিৰ $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 ত ব্যৱসায়ৰ সীমা: $2 টাৰ ভিতৰত $1 টা পাৰ হ’ল।'),
]
