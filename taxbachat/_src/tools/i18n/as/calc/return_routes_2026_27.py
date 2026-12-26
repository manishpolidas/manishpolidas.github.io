"""as page as/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 ৰ ৰিটাৰ্ণ: পথ, মাচুল আৰু সুত',
    title='2026-27 ৰ ৰিটাৰ্ণ বাদ পৰিল নে ভুল? পথ, মাচুল আৰু সুত' + " | " + C.SITE_NAME,
    desc='2026-27 ৰ ৰিটাৰ্ণ বাদ পৰিল নে ভুল হ’ল? কোনো তাৰিখত চাওক: শেষ তাৰিখ, পলমকৈ, সংশোধিত আৰু আপডেট কৰা ৰিটাৰ্ণৰ সময়, পলম মাচুল আৰু সুত।',
    blurb='2026-27 ৰ ৰিটাৰ্ণ দাখিল কৰা নাই নে ভুল পালে? এপ্ৰিল 2027 ৰ পৰা কোনো তাৰিখত খোলা পথ: পলমকৈ, সংশোধিত বা আপডেট কৰা ৰিটাৰ্ণ, মাচুল আৰু সুত।',
    h1='2026-27 ৰ ৰিটাৰ্ণ বাদ পৰিল নে ভুল? আপোনাৰ পথ, মাচুল আৰু সুত',
    lede='কৰ বছৰ 2026-27 আয়কৰ আইন, 2025 ৰ অধীনত প্ৰথম বছৰ, আৰু ইয়াৰ ৰিটাৰ্ণ এপ্ৰিল 2027 ৰ পৰা দাখিল কৰিব পাৰি। আপোনাৰ আয় কি ধৰণৰ, ৰিটাৰ্ণ দাখিল কৰিছে নে নাই, আৰু তাত সলনি লাগে নে নালাগে কওক। সেই তাৰিখত খোলা পথ, তাৰ শেষ দিন, মাচুল আৰু নিদিয়া কৰৰ ওপৰত সুত দেখিব।',
    small='কেৱল কৰ বছৰ 2026-27 আৰু সাধাৰণ ক্ষেত্ৰৰ বাবে: যি বছৰৰ মূল্যায়ন (assessment), তালাচী বা জৰীপ চলি আছে সেয়া নহয়, আৰু ট্ৰেন্সফাৰ প্ৰাইচিং প্ৰতিবেদনৰ ক্ষেত্ৰ নহয়। ' + SHORT,
    secs=[
        ('2026-27 ৰ পথ আৰু তাৰিখ', [
            'মূল ৰিটাৰ্ণ (ধাৰা 263(1)): 31 জুলাই 2027 লৈকে; অডিট নোহোৱা ব্যৱসায়ৰ আয় থাকিলে 31 আগষ্ট 2027, অডিট থাকিলে 31 অক্টোবৰ 2027। কোনো মাচুল নাই।',
            'পলমকৈ ৰিটাৰ্ণ (ধাৰা 263(4)): 31 ডিচেম্বৰ 2027 লৈকে, অৰ্থাৎ কৰ বছৰ শেষ হোৱাৰ ন মাহৰ ভিতৰত। পলম মাচুল: মুঠ আয় ₹5 লাখ লৈকে হ’লে ₹1,000, তাতকৈ বেছি হ’লে ₹5,000 (ধাৰা 428(a)), লগতে নিদিয়া কৰৰ ওপৰত মাহে 1% সুত (ধাৰা 423)।',
            'সংশোধিত ৰিটাৰ্ণ (ধাৰা 263(5), বিত্ত আইন, 2026 এ সলনি কৰা): 31 মাৰ্চ 2028 লৈকে, অৰ্থাৎ কৰ বছৰ শেষ হোৱাৰ বাৰ মাহৰ ভিতৰত। 31 ডিচেম্বৰ 2027 ৰ পিছত একেই মাচুল লাগে (ধাৰা 428(b))।',
            'আপডেট কৰা ৰিটাৰ্ণ (ধাৰা 263(6)): 31 মাৰ্চ 2032 লৈকে, পিছৰ বিত্তীয় বছৰৰ শেষৰ পৰা 48 মাহ, কৰ আৰু সুতৰ 25% ৰ পৰা 70% অতিৰিক্ত কৰসহ।',
        ]),
        ('কেনেকৈ ব্যৱহাৰ কৰিব', [
            'আপোনাৰ আয়ৰ ধৰণ বাছক, ৰিটাৰ্ণ দাখিল কৰিছে নে নাই আৰু তাত সলনি লাগে নে নালাগে কওক।',
            'বিচাৰিলে মুঠ আয় আৰু নিদিয়া কৰ দিয়ক: আয়ে মাচুল ঠিক কৰে, বাকী কৰে সুত।',
            'তাৰিখ খালী ৰাখিলে ভাৰতৰ আজিৰ তাৰিখ লোৱা হয়; 31 মাৰ্চ 2027 ৰ পিছৰ কোনো তাৰিখ বাছি চাওক তেতিয়া কি খোলা থাকিব।',
        ]),
        ('মনত ৰাখক', [
            '2026-27 ৰ ৰিটাৰ্ণ কৰ বছৰ শেষ হোৱাৰ (31 মাৰ্চ 2027) পিছতহে দাখিল কৰিব পাৰি। 25 ডিচেম্বৰ 2026 লৈকে প’ৰ্টেলত 2026-27 ৰ প্ৰপত্ৰ অহা নাছিল: দাখিলৰ আগতে তাৰিখ আৰু মাচুল তাত পৰীক্ষা কৰক।',
            'এই তাৰিখ আৰু ধনৰাশি আইনখন আমাৰ বুজাবুজি অনুসৰি পঢ়ি দিয়া হৈছে। যিকোনো ৰিটাৰ্ণ 30 দিনৰ ভিতৰত ই-ভেৰিফাই হ’লেহে গণ্য হয়।',
            'এই পৃষ্ঠাই একো দাখিল নকৰে, পলম ক্ষমাৰ বিষয়ে সিদ্ধান্ত নলয়, আৰু 30 নৱেম্বৰৰ ট্ৰেন্সফাৰ প্ৰাইচিং ক্ষেত্ৰ নাচায়।',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'আপোনাৰ 2026-27 ৰ ৰিটাৰ্ণ',
    'Your income':
        'আপোনাৰ আয়',
    'Salary, pension or other income':
        'দৰমহা, পেঞ্চন বা আন আয়',
    'Business, no audit':
        'ব্যৱসায়, অডিট নাই',
    'Accounts audited':
        'হিচাপৰ অডিট হয়',
    'Filed your 2026-27 return?':
        '2026-27 ৰ ৰিটাৰ্ণ দাখিল কৰিছে নে?',
    'Not yet':
        'এতিয়াও নাই',
    'If filed: need to change something?':
        'দাখিল কৰিছে যদি: কিবা সলনি কৰিব লাগে নে?',
    'Correct a mistake or add income':
        'ভুল শুধৰাব লাগে বা আয় যোগ কৰিব লাগে',
    'Fee and interest':
        'মাচুল আৰু সুত',
    'Total income for 2026-27':
        '2026-27 ৰ মুঠ আয়',
    'Tax unpaid at the due date':
        'শেষ তাৰিখত নিদিয়া কৰ',
    'Your tax less TDS and advance tax':
        'আপোনাৰ কৰৰ পৰা TDS আৰু অগ্ৰিম কৰ বাদ দি',
    'Check another date':
        'আন তাৰিখ পৰীক্ষা কৰক',
    'Blank is today; pick a date to plan ahead':
        'খালী ৰাখিলে আজি; আগতীয়া পৰিকল্পনাৰ বাবে তাৰিখ বাছক',
    'Your routes':
        'আপোনাৰ পথ',
    'Choose whether you filed your 2026-27 return.':
        'আপুনি 2026-27 ৰ ৰিটাৰ্ণ দাখিল কৰিছে নে নাই বাছক।',
    'Work out the late fee and interest':
        'পলম মাচুল আৰু সুত হিচাপ কৰক',
    'Work out the tax on an updated return':
        'আপডেট কৰা ৰিটাৰ্ণৰ কৰ হিচাপ কৰক',
    '1 day left':
        '1 দিন বাকী',
    'today is the last day':
        'আজিয়েই শেষ দিন',
    'Every window for 2026-27 has closed.':
        '2026-27 ৰ সকলো পথ বন্ধ হৈ গৈছে।',
    'Enter the tax unpaid at the due date to see the interest.':
        'সুত চাবলৈ শেষ তাৰিখত নিদিয়া কৰ দিয়ক।',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'আপডেট কৰা ৰিটাৰ্ণে কেৱল আয় বা কৰ যোগ কৰিব পাৰে। যি ভুলে আপোনাৰ কৰ কমালেহেঁতেন, সেয়া এনেকৈ শুধৰাব নোৱাৰি।',
    'Route':
        'পথ',
    'On this date':
        'এই তাৰিখত',
    'Cost':
        'খৰচ',
    'Original return':
        'মূল ৰিটাৰ্ণ',
    'Belated return (not filed)':
        'পলমকৈ ৰিটাৰ্ণ (দাখিল কৰা নাই)',
    'Revised return (filed)':
        'সংশোধিত ৰিটাৰ্ণ (দাখিল কৰা)',
    'Updated return':
        'আপডেট কৰা ৰিটাৰ্ণ',
    'No fee':
        'কোনো মাচুল নাই',
    'Fee by income':
        'আয় অনুসৰি মাচুল',
    'Fee by income, plus interest':
        'আয় অনুসৰি মাচুল, লগতে সুত',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'ইয়াৰ পৰা ঠিক হয় মাচুল $1 হ’ব নে $2'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 লৈকে আয়ত $1 আৰু তাতকৈ বেছি হ’লে $3 (ৰিটাৰ্ণ বাধ্যতামূলক নহ’লে কোনো মাচুল নাই)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 লৈকে আয়ত $1 আৰু তাতকৈ বেছি হ’লে $3'),
    ('^(\\d+) days left$',
     '$1 দিন বাকী'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'একো দাখিল কৰিব নালাগে: $1আপোনাৰ ৰিটাৰ্ণ যেনে আছে তেনেকৈ থাকিব$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27 ৰ সকলো পথ বন্ধ হৈ গৈছে: $1চাৰ্টাৰ্ড একাউণ্টেণ্টৰ সৈতে কথা পাতক$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'কৰ বছৰ 2026-27 $1 ত শেষ হয়: $2আপোনাৰ ৰিটাৰ্ণ $3 ৰ ভিতৰত দাখিল কৰিব লাগিব$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'আপোনাৰ ৰিটাৰ্ণ $1 ৰ ভিতৰত দাখিল কৰিব লাগিব: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'পলমকৈ ৰিটাৰ্ণ $1 লৈকে খোলা: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'পলমকৈ ৰিটাৰ্ণৰ সময় $1 ত শেষ হ’ল: $2আপডেট কৰা ৰিটাৰ্ণ বা পলম ক্ষমা$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'আপোনাৰ ৰিটাৰ্ণ সংশোধন কৰক: $1$2 লৈকে খোলা$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'সংশোধনৰ সময় $1 ত শেষ হ’ল: $2আপডেট কৰা ৰিটাৰ্ণ$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 ৰ ৰিটাৰ্ণ কৰ বছৰ শেষ হোৱাৰ পিছত, ই-ফাইলিং প’ৰ্টেলত তাৰ প্ৰপত্ৰ আহিলেহে দাখিল কৰিব পাৰি। $1 ৰ ভিতৰত দাখিল কৰিলে পলম মাচুল নালাগে, পলমৰ সুতো নালাগে।'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 ৰ ভিতৰত দাখিল কৰিলে পলম মাচুল নালাগে, পলমৰ সুতো নালাগে।'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'শেষ তাৰিখ আছিল $1। এতিয়া দাখিল কৰা ৰিটাৰ্ণত $2 পলম মাচুল (ধাৰা 428(a)) লাগে, আৰু শেষ তাৰিখত নিদিয়া কৰৰ ওপৰত প্ৰতি মাহ বা মাহৰ অংশৰ বাবে $3 সুত (ধাৰা 423)। $4পলম দাখিল মাচুল কেলকুলেটৰ$5 চাওক।'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 ৰ আপডেট কৰা ৰিটাৰ্ণ (ধাৰা 263(6)) $1 লৈকে খোলা। ইয়াত কৰ বাঢ়িব লাগিব: ই আপোনাৰ কৰ কমাব বা ৰিফাণ্ড বঢ়াব নোৱাৰে, আৰু বছৰত এটাহে হয়। $2 ৰ ভিতৰত দাখিল কৰিলে কৰ আৰু সুতৰ $3 অতিৰিক্ত কৰ লাগে (ধাৰা 267(5))। $4আপডেট কৰা ৰিটাৰ্ণ কেলকুলেটৰ$5 চাওক।'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'পলম ক্ষমাৰ পিছত ৰিটাৰ্ণ: ৰিফাণ্ড ল’বলগীয়া থাকিলে বা লোকচান আগলৈ নিবলগীয়া থাকিলে, আৰু সঁচা অসুবিধা থাকিলে, আপুনি পলম ক্ষমা (condonation) বিচাৰিব পাৰে আৰু অনুমোদনৰ পিছতহে দাখিল কৰিব পাৰে। ৰিটাৰ্ণ দাখিল নিৰ্দেশিকাত $1পলম ক্ষমাৰ পিছত দাখিল$2 চাওক।'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 ৰ ভিতৰত সংশোধন কৰিলে কোনো মাচুল নাই; এইটো কৰ বছৰ শেষ হোৱাৰ ন মাহৰ তাৰিখ। তাৰ পিছত মাচুল $2 (ধাৰা 428(b))।'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 ৰ পিছত, অৰ্থাৎ কৰ বছৰ শেষ হোৱাৰ ন মাহৰ পিছত, সংশোধিত ৰিটাৰ্ণত $2 মাচুল লাগে (ধাৰা 428(b))।'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'সংশোধিত ৰিটাৰ্ণে আপুনি দাখিল কৰা ৰিটাৰ্ণৰ ঠাই লয়: আয়, কৰ্তন, TDS ক্ৰেডিট বা বিৱৰণ। $1সংশোধিত ৰিটাৰ্ণ পৰীক্ষা$2 চাওক।'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'কিবা ভুল পালে সংশোধিত ৰিটাৰ্ণ $1 লৈকে খোলা। $2সংশোধিত ৰিটাৰ্ণ পৰীক্ষা$3 চাওক।'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'সংশোধনৰ সময় $1 ত শেষ হ’ল। বাদ পৰা আয় পালে আপডেট কৰা ৰিটাৰ্ণ $2 লৈকে খোলা।'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'আপডেট কৰা ৰিটাৰ্ণৰ সময় $1 লৈকে আছিল। তাৰ পিছতো বিভাগে পুনৰ মূল্যায়ন কৰিব পাৰে।'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'তাৰিখ পাৰ হ’লে পলমকৈ ৰিটাৰ্ণ $1 লৈকে খোলা, $2 পলম মাচুল (ধাৰা 428(a)) আৰু নিদিয়া কৰৰ ওপৰত মাহে $3 সুতসহ (ধাৰা 423)।'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 বাকী কৰৰ ওপৰত সুত: $4 লৈকে $3 মাহৰ $2, আৰু $6 ত দাখিল কৰিলে $5।'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 লৈকে খোলা (দাখিল কৰা ৰিটাৰ্ণৰ পিছত হয়তো $2 ৰ পিছদিনাৰ পৰাহে: প’ৰ্টেলত চাওক)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 লৈকে খোলা'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ৰ পৰা বন্ধ'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ৰ পিছদিনাৰ পৰা'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 মাচুল, লগতে সুত'),
    ('^(₹[\\d,]+) fee$',
     '$1 মাচুল'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 লৈকে কোনো মাচুল নাই'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 ৰ পৰা $2 অতিৰিক্ত কৰ'),
    ('^(\\d+%) more tax$',
     '$1 অতিৰিক্ত কৰ'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 তাৰিখত পৰীক্ষা কৰা। যিকোনো ৰিটাৰ্ণ $2 দিনৰ ভিতৰত ই-ভেৰিফাই কৰক, নহ’লে সেয়া দাখিল নোহোৱা বুলি ধৰা হয়। এয়া তথ্য, পৰামৰ্শ নহয়: যি বছৰৰ মূল্যায়ন চলি আছে, তাৰ বাবে চাৰ্টাৰ্ড একাউণ্টেণ্টক সোধক।'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 ৰ ৰিটাৰ্ণৰ বাবে মোৰ পথ: $1'),
]
