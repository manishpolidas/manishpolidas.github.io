"""as page as/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='আপীলৰ শেষ তাৰিখ আৰু মাচুল',
    title='আয়কৰ আপীলৰ শেষ তাৰিখ আৰু মাচুল: কমিছনাৰ (আপীল) আৰু ট্ৰাইবিউনেল' + " | " + C.SITE_NAME,
    desc='আয়কৰ আদেশৰ বিৰুদ্ধে আপীলৰ শেষ তাৰিখ, মাচুল, ফৰ্ম (Form 35 / 99 বা Form 36 / 115) আৰু আগতে দিবলগীয়া কৰ, ধাৰা 358 আৰু 362 মতে।',
    blurb='আয়কৰ আদেশৰ বিৰুদ্ধে আপীলৰ শেষ তাৰিখ, মাচুল, ফৰ্ম, আৰু আপীলৰ আগতে দিবলগীয়া কৰ।',
    h1='আপীলৰ শেষ তাৰিখ আৰু মাচুল',
    lede='কৰ নিৰ্ধাৰণ, জৰিমনা বা আন আদেশ ভুল যেন লাগিছে? সেয়া পোৱাৰ তাৰিখ দিয়ক। আপীলৰ শেষ তাৰিখ, মাচুল, ফৰ্ম, প্ৰথম আপীলৰ আগতে দিবলগীয়া কৰ, আৰু সংশোধন (rectification) সহজ হ’ব নে নাই দেখিব।',
    small='ত্ৰিশ দিন আদেশ পোৱাৰ পিছদিনাৰ পৰা গণনা কৰা হয়, সাধাৰণতে যেনেকৈ হয়; বন্ধৰ দিনত পৰা শেষ দিন আগুৱাই দিয়া নহয়। এইটো সময়সীমাৰ গাইড, আপোনাৰ গোচৰৰ ৰায় নহয়। ' + SHORT,
    secs=[
        ('সময়সীমা, মাচুল আৰু ফৰ্ম', [
            'প্ৰথম আপীল: কমিছনাৰ (আপীল) বা যুটীয়া কমিছনাৰ (আপীল)ৰ ওচৰত Form 35 / 99 (নিয়ম 167), ই-ফাইলিং পৰ্টেলত, দাবীৰ জাননী বা আদেশ পোৱাৰ 30 দিনৰ ভিতৰত (আয়কৰ আইন, 2025ৰ ধাৰা 358(3); পুৰণি 249)। মাচুল (ধাৰা 358(2)): মুঠ আয় ₹1,00,000লৈকে ₹250, ₹2,00,000লৈকে ₹500, তাতকৈ বেছি ₹1,000; মুঠ আয়ৰ বিষয়ে নহ’লে ₹250।',
            'আপীল ট্ৰাইবিউনেল: Form 36 / 115 (নিয়ম 193), আদেশ পোৱা মাহৰ শেষৰ পৰা দুমাহৰ ভিতৰত (ধাৰা 362(3); পুৰণি 253)। মাচুল (ধাৰা 362(6)): ₹500, ₹1,500, বা নিৰ্ধাৰিত আয়ৰ 1%, সৰ্বাধিক ₹10,000; আন ক্ষেত্ৰত ₹500। পলমকৈ আপীল যথেষ্ট কাৰণ থাকিলেহে গ্ৰহণ হয় (ধাৰা 358(5), 362(5))।',
        ]),
        ('প্ৰথমে কৰ দিয়ক, আৰু ৰেহাইৰ আবেদন', [
            'নিজৰ ৰিটাৰ্ণৰ আয়ৰ কৰ দিলেহে প্ৰথম আপীল গ্ৰহণ হয় (ধাৰা 358(6)(a)); ৰিটাৰ্ণ নাথাকিলে বাকী অগ্ৰিম কৰৰ সমান অংক, যাৰ পৰা কমিছনাৰ (আপীল)এ ৰেহাই দিব পাৰে (ধাৰা 358(7))।',
            'ধাৰা 440ৰ অধীনত আপীলৰ সলনি জৰিমনা ৰেহাই বিচাৰিব পাৰি (বিত্ত আইন, 2026এ ধাৰা 440 সলনি কৰিছে)। নাকচ হ’লে আবেদনৰ পৰা নাকচলৈকে দিনবোৰ ত্ৰিশ দিনত ধৰা নহয় (ধাৰা 358(4)); মঞ্জুৰ হ’লে আপীল কৰিব নোৱাৰি। এই সিদ্ধান্ত চাৰ্টাৰ্ড একাউণ্টেণ্টৰ সৈতে লওক।',
        ]),
        ('সংশোধন নে আপীল?', [
            'সংশোধন (rectification) (ধাৰা 287, পুৰণি 154)এ ৰেকৰ্ডৰ স্পষ্ট ভুল শুধৰায়, যেনে বাদ পৰা TDS ক্ৰেডিট। মাচুল নাই; আদেশৰ বিত্তীয় বছৰৰ শেষৰ পৰা চাৰি বছৰলৈ বিচাৰিব পাৰি (ধাৰা 287(8))।',
            'আপীল মতভেদৰ বাবে। আমাৰ বুজাত সংশোধন বিচাৰিলে আপীলৰ সময় নৰখে, গতিকে প্ৰয়োজন হ’লে সময়মতে আপীলো কৰক।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'আদেশ',
    'Where does the appeal go?':
        'আপীল ক’লৈ যাব?',
    'Commissioner (Appeals)':
        'কমিছনাৰ (আপীল)',
    'Appellate Tribunal':
        'আপীল ট্ৰাইবিউনেল',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'এছেছিং অফিচাৰৰ আদেশৰ বিৰুদ্ধে প্ৰথম আপীল কমিছনাৰ (আপীল) বা যুটীয়া কমিছনাৰ (আপীল)ৰ ওচৰলৈ যায়। তেওঁলোকৰ আদেশৰ বিৰুদ্ধে আপীল আপীল ট্ৰাইবিউনেললৈ যায়।',
    'What is the order?':
        'আদেশটো কি ধৰণৰ?',
    'Assessment or reassessment':
        'কৰ নিৰ্ধাৰণ বা পুনৰ্নিৰ্ধাৰণ',
    'Penalty order':
        'জৰিমনাৰ আদেশ',
    'Intimation that changed your return':
        'আপোনাৰ ৰিটাৰ্ণ সলনি কৰা জাননী',
    'Rectification order':
        'সংশোধনৰ (rectification) আদেশ',
    'TDS or TCS order':
        'TDS বা TCSৰ আদেশ',
    'Other order':
        'আন আদেশ',
    'Used for an appeal to the Commissioner (Appeals)':
        'কমিছনাৰ (আপীল)ৰ ওচৰত আপীলৰ বাবে ব্যৱহাৰ হয়',
    'Date you received it':
        'আপুনি পোৱাৰ তাৰিখ',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'নিৰ্ধাৰণ বা জৰিমনাৰ ক্ষেত্ৰত, দাবীৰ জাননী (notice of demand) পোৱাৰ তাৰিখ; আন আদেশত, আদেশ পোৱাৰ তাৰিখ',
    'Check as on':
        'এই তাৰিখত চাওক',
    'Blank is today':
        'খালী থাকিলে আজি',
    'Fee':
        'মাচুল',
    'Total income in the order':
        'আদেশত মুঠ আয়',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'এছেছিং অফিচাৰে হিচাপ কৰা মতে। আপীল মুঠ আয়ৰ বিষয়ে নহ’লে খালী ৰাখক',
    'Tax to pay before a first appeal':
        'প্ৰথম আপীলৰ আগতে দিবলগীয়া কৰ',
    'Did you file a return for that year?':
        'সেই বছৰৰ ৰিটাৰ্ণ দাখিল কৰিছিল নেকি?',
    'Tax due on the income in your return':
        'আপোনাৰ ৰিটাৰ্ণৰ আয়ৰ ওপৰত দিবলগীয়া কৰ',
    'Tax on the income you returned, before TDS and other payments':
        'আপুনি দেখুওৱা আয়ৰ ওপৰত কৰ, TDS আৰু আন পৰিশোধৰ আগতে',
    'Tax already paid for that year':
        'সেই বছৰৰ বাবে আগতেই দিয়া কৰ',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, অগ্ৰিম কৰ আৰু স্ব-নিৰ্ধাৰণ কৰ',
    'Waiver application (section 440)':
        'ৰেহাইৰ আবেদন (ধাৰা 440)',
    'Date you applied for the waiver':
        'ৰেহাইৰ বাবে আবেদন কৰা তাৰিখ',
    'Date the rejection reached you':
        'নাকচ পোৱাৰ তাৰিখ',
    'Blank if there is no decision yet':
        'এতিয়াও সিদ্ধান্ত নহ’লে খালী ৰাখক',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'কেৱল যদি এছেছিং অফিচাৰৰ ওচৰত জৰিমনা ৰেহাই বিচাৰিছে',
    'Your appeal':
        'আপোনাৰ আপীল',
    'Enter the date you received the order.':
        'আদেশ পোৱাৰ তাৰিখ দিয়ক।',
    'Check the dates.':
        'তাৰিখবোৰ পৰীক্ষা কৰক।',
    'Enter the date you applied for the waiver as well.':
        'ৰেহাইৰ আবেদনৰ তাৰিখো দিয়ক।',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'তাৰিখবোৰ পৰীক্ষা কৰক: ৰেহাইৰ আবেদন আদেশৰ পিছত, আৰু নাকচ আবেদনৰ পিছত আহে।',
    'Amounts can’t be below zero.':
        'অংক শূন্যতকৈ কম হ’ব নোৱাৰে।',
    'Appeal not about total income':
        'আপীল মুঠ আয়ৰ বিষয়ে নহয়',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'আপোনাৰ ৰেহাইৰ আবেদন ত্ৰিশ দিন শেষ হোৱাৰ পিছত কৰা হৈছে, গতিকে কোনো সময় বাদ নপৰে।',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'ধাৰা 440ৰ ৰেহাইৰ আবেদনে কেৱল নিৰ্ধাৰণ বা জৰিমনাৰ আদেশত সময় ৰখায়, গতিকে তাৰ তাৰিখ ইয়াত লোৱা হোৱা নাই।',
    'Time paused while your waiver application is pending':
        'ৰেহাইৰ আবেদন বিবেচনাধীন থকালৈকে সময় ৰখা আছে',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'আবেদন নাকচ হ’লে, নাকচ পোৱাৰ পিছদিনাৰ পৰা বাকী দিন আকৌ গণনা হ’ব (ধাৰা 358(4))।',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ই-ফাইলিং পৰ্টেলত কমিছনাৰ (আপীল)ৰ ওচৰত Form 35 / 99 দাখিল কৰক।',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'আপীল ট্ৰাইবিউনেলত Form 36 / 115 দাখিল কৰক।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'পলমৰ ক্ষমাৰ অনুৰোধৰ সৈতে এতিয়াও আপীল কৰিব পাৰে। যথেষ্ট কাৰণ থাকিলেহে গ্ৰহণ হয় (ধাৰা 358(5))।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'পলমৰ ক্ষমাৰ অনুৰোধৰ সৈতে এতিয়াও আপীল কৰিব পাৰে। যথেষ্ট কাৰণ থাকিলেহে গ্ৰহণ হয় (ধাৰা 362(5))।',
    'Appeal to':
        'আপীল কাৰ ওচৰত',
    'Form':
        'ফৰ্ম',
    'Time limit':
        'সময়সীমা',
    '30 days, section 358(3)':
        '30 দিন, ধাৰা 358(3)',
    'Two months, section 362(3)':
        'দুমাহ, ধাৰা 362(3)',
    'Days left once the rejection reaches you':
        'নাকচ পোৱাৰ পিছত বাকী দিন',
    'Last date':
        'শেষ তাৰিখ',
    'Days left':
        'বাকী দিন',
    'Days late':
        'পলমৰ দিন',
    'Waiver application days left out (section 358(4))':
        'ৰেহাইৰ আবেদনৰ বাবে বাদ দিয়া দিন (ধাৰা 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'ৰেহাইৰ আবেদনৰ শেষ তাৰিখ (ধাৰা 440(2))',
    'Appeal fee':
        'আপীলৰ মাচুল',
    'Pay before filing (section 358(6))':
        'আপীলৰ আগতে দিয়ক (ধাৰা 358(6))',
    'Advance tax due':
        'বাকী অগ্ৰিম কৰ',
    'Rectification open until (section 287(8))':
        'সংশোধন এই তাৰিখলৈ (ধাৰা 287(8))',
    'Form 35 / 99':
        'ফৰ্ম 35 / 99',
    'Form 36 / 115':
        'ফৰ্ম 36 / 115',
    'As you entered':
        'আপুনি দিয়া মতে',
    'Less tax already paid':
        'বাদ: আগতেই দিয়া কৰ',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, অগ্ৰিম আৰু স্ব-নিৰ্ধাৰণ কৰ',
    'Pay before filing':
        'আপীলৰ আগতে দিয়ক',
    'Not less than zero':
        'শূন্যতকৈ কম নহয়',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'আপুনি ৰিটাৰ্ণ দাখিল কৰা নাই, গতিকে আপীলৰ আগতে সেই বছৰৰ বাকী অগ্ৰিম কৰৰ সমান অংক দিয়ক, বা কমিছনাৰ (আপীল)ৰ ওচৰত ৰেহাই বিচাৰক (ধাৰা 358(7))।',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'সংশোধন ৰেকৰ্ডত স্পষ্টকৈ দেখা ভুলৰ বাবে; চাৰি বছৰ আদেশ দিয়া বিত্তীয় বছৰৰ শেষৰ পৰা গণনা হয়: ওপৰৰ তাৰিখে সেয়া আদেশ পোৱা বছৰ বুলি ধৰিছে।',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'ত্ৰিশ দিন বা দুমাহ আদেশ পোৱাৰ পিছদিনাৰ পৰা গণনা কৰা হৈছে। শেষ দিনটো দেওবাৰ বা বন্ধৰ দিন হ’লে, তাৰ আগতেই দাখিল কৰক।',
    'Before you file':
        'দাখিলৰ আগতে',
    'Keep the order, the notice of demand and the date each reached you.':
        'আদেশ, দাবীৰ জাননী আৰু প্ৰতিটো পোৱাৰ তাৰিখ সাঁচি ৰাখক।',
    'Pay the tax on your own return first, and keep the challan.':
        'প্ৰথমে নিজৰ ৰিটাৰ্ণৰ কৰ দিয়ক, আৰু চালান ৰাখক।',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'কমিছনাৰ (আপীল)ৰ আদেশ আৰু আপোনাৰ Form 35 / 99 আপীল ৰাখক।',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'আপীলৰ কাৰণ (grounds of appeal) লিখক: যি কথাত অসন্মত, প্ৰতিটো বেলেগ শাৰীত।',
    'Value':
        'মূল্য',
    'Notice explainer':
        'জাননী বুজক',
    'Revised return checker':
        'সংশোধিত ৰিটাৰ্ণ পৰীক্ষা',
    'Intimation checker':
        'জাননী (intimation) পৰীক্ষা',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'আপীলৰ শেষ তাৰিখ: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'আপীলৰ সময় $1$2$3ত শেষ হ’ল'),
    ('^(\\d+) days?$',
     '$1 দিন'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'মুঠ আয় $1লৈকে'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'মুঠ আয় $1তকৈ বেছি'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'মুঠ আয়ৰ $1, সৰ্বাধিক $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'মুঠ আয়ৰ $1, পিছৰ পূৰা টকালৈ'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ট্ৰাইবিউনেলত দাবী স্থগিত (stay of demand) বিচাৰিবলৈ আৰু $1 লাগে (ধাৰা 362(8))। ধাৰা 358(6) মতে আপীলৰ আগতে নিজৰ ৰিটাৰ্ণৰ কৰ দিব লাগে: সেয়া প্ৰথম আপীলতেই হৈ গৈছে।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 মাচুল দিয়ক আৰু ই-ফাইলিং পৰ্টেলত Form 35 / 99 দাখিল কৰক।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 মাচুল দিয়ক আৰু ট্ৰাইবিউনেলত Form 36 / 115 দাখিল কৰক।'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'নোটিচ সময়মতে আহিলনে?'})
# ---- END round-64 tax-time-limits-checker
