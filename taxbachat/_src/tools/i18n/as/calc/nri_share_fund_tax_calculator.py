"""as page as/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' লাখ')

PAGE = dict(
    name='শ্বেয়াৰ আৰু মিউচুৱেল ফাণ্ডত NRIৰ কৰ',
    title='ভাৰতীয় শ্বেয়াৰ আৰু মিউচুৱেল ফাণ্ডত NRIৰ কৰ: কৰ, TDS আৰু ৰিফাণ্ড' + " | " + C.SITE_NAME,
    desc='NRI হিচাপে ভাৰতীয় শ্বেয়াৰ বা মিউচুৱেল ফাণ্ড বিক্ৰী কৰিছে? অনাবাসী হিচাপে কৰ, কিয় মৌলিক ৰেহাই বা ৰিবেট নাই, আৰু TDSৰ ৰিফাণ্ড বা বাকী কৰ চাওক।',
    blurb='ভাৰতীয় শ্বেয়াৰ আৰু মিউচুৱেল ফাণ্ডৰ লাভত অনাবাসীৰ কৰ, লাভত মৌলিক ৰেহাইৰ সীমা আৰু ৰিবেট নোহোৱাকৈ, TDSৰ সৈতে মিলাই: আপোনাৰ ৰিফাণ্ড বা বাকী কৰ।',
    h1='ভাৰতীয় শ্বেয়াৰ আৰু মিউচুৱেল ফাণ্ডত NRIৰ কৰ: কৰ, TDS আৰু ৰিফাণ্ড',
    lede='গোটেই বছৰ আপুনি অনাবাসী (non-resident) হৈ থাকি ভাৰতীয় শ্বেয়াৰ বা মিউচুৱেল ফাণ্ডৰ ইউনিট বিক্ৰী কৰিলে, প্ৰকাৰ অনুসৰি আপোনাৰ লাভ, অন্য ভাৰতীয় আয় আৰু TDS দিয়ক। আপুনি অনাবাসী হিচাপে কৰ, একে আয়ৰ বাসিন্দাৰ কৰ, আৰু ৰিফাণ্ড পাব নে কৰ বাকী আছে সেয়া দেখিব।',
    small=('কৰ বছৰ {ty}, গোটেই বছৰ অনাবাসী এজন ব্যক্তি, লাভ আগতেই টকাত হিচাপ কৰা, আৰু কোনো কৰ চুক্তিৰ (treaty) ৰেহাই নাই। অধিভাৰ (surcharge) আৰু 4% চেছ (cess) ধৰা হৈছে। বাসিন্দাৰ অংকটো 60 বছৰৰ কম বয়সৰ বাসিন্দাৰ।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('অনাবাসীৰ কৰ কেনেকৈ হিচাপ হয়', [
            ('হাৰ বাসিন্দাৰ দৰেই: তালিকাভুক্ত শ্বেয়াৰ আৰু ইকুইটি ফাণ্ডৰ চুটিম্যাদী লাভ {st} (ধাৰা 196); দীৰ্ঘম্যাদী লাভত বছৰত {ex}তকৈ বেছি অংশত {lt} (ধাৰা 198); অন্য দীৰ্ঘম্যাদী লাভ {lt} (ধাৰা 197); বাকী চুটিম্যাদী লাভ স্লেবৰ হাৰত।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'লাভত মৌলিক ৰেহাই নাই: ধাৰা 196(2), 197(2) আৰু 198(3)এ অব্যৱহৃত মৌলিক ৰেহাইৰ সীমাৰে এই লাভ কমোৱাৰ সুবিধা কেৱল “বাসিন্দা ব্যক্তি বা হিন্দু অবিভক্ত পৰিয়াল”ক দিয়ে।',
            'ৰিবেট নাই: ধাৰা 156 “ভাৰতত বাসিন্দা ব্যক্তি”ৰ বাবে, গতিকে অনাবাসীয়ে কোনো ব্যৱস্থাতে এইটো নাপায়।',
            'ডাঙৰ আয়ত অধিভাৰ (surcharge), এই লাভত কেতিয়াও 15%তকৈ বেছি নহয়, তাৰ পিছত 4% স্বাস্থ্য আৰু শিক্ষা চেছ (cess)।',
            'TDS কৰৰ পৰা বাদ যায়। আপোনাৰ কৰতকৈ বেছি TDS কটা হ’লে, বাঢ়তি ধন কেৱল ৰিটাৰ্ণ (ITR-2) দাখিল কৰিলেহে ঘূৰি আহে।',
        ]),
        ('অনাবাসীৰ TDS', [
            ('বিত্ত আইন, 2026, প্ৰথম অনুসূচী, অংশ II: ধাৰা 196ৰ চুটিম্যাদী লাভত {st}, দীৰ্ঘম্যাদী লাভত {lt} (ধাৰা 198ৰ লাভত কেৱল {ex}তকৈ বেছিত), NRO সুতৰ দৰে অন্য আয়ত {top}, লগতে অধিভাৰ আৰু চেছ।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'প্ৰতিজন পৰিশোধকাৰীয়ে কেৱল নিজৰ পৰিশোধত TDS হিচাপ কৰে, গতিকে Form 168 (পুৰণি Form 26AS)ৰ মুঠ আপোনাৰ বছৰৰ কৰতকৈ বেলেগ হ’ব পাৰে।',
        ]),
        ('এই পৃষ্ঠাই কি নকৰে', [
            'ই প্ৰতিটো লাভ বেলেগকৈ হিচাপ নকৰে: শ্বেয়াৰ বা মিউচুৱেল ফাণ্ড কেলকুলেটৰ, বা আপোনাৰ ব্ৰ’কাৰৰ ষ্টেটমেণ্ট ব্যৱহাৰ কৰক, আৰু ইয়াত মুঠ অংক দিয়ক।',
            'ই লাভক বিদেশী মুদ্ৰালৈ সলনি নকৰে। অনাবাসীৰ বাবে ভাৰতীয় কোম্পানীৰ শ্বেয়াৰৰ লাভ, তালিকাভুক্ত ইকুইটি শ্বেয়াৰৰ বাহিৰে, যি বিদেশী মুদ্ৰাৰে কিনা হৈছিল তাতেই হিচাপ হয় (ধাৰা 72(6))। তাৰ বাবে এটা কেলকুলেটৰ আহি আছে।',
            'ই কোনো কৰ চুক্তি (treaty) প্ৰয়োগ নকৰে; আপোনাৰ দেশৰ সৈতে চুক্তিয়ে কিছুমান লাভত কৰ কমাব পাৰে।',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'এই বছৰৰ বাবে আপোনাৰ কৰ ব্যৱস্থা',
    'Non-residents can choose either. The new regime is the default':
        'অনাবাসীয়ে যিকোনো এটা বাছিব পাৰে। নতুন ব্যৱস্থা নিজে নিজে লাগু হয়',
    'Your gains in the year, after costs':
        'বছৰত আপোনাৰ লাভ, খৰচ বাদ দি',
    'Short-term gains: listed shares and equity funds':
        'চুটিম্যাদী লাভ: তালিকাভুক্ত শ্বেয়াৰ আৰু ইকুইটি ফাণ্ড',
    'Long-term gains: listed shares and equity funds':
        'দীৰ্ঘম্যাদী লাভ: তালিকাভুক্ত শ্বেয়াৰ আৰু ইকুইটি ফাণ্ড',
    'Short-term gains taxed at slab rates':
        'স্লেবৰ হাৰত কৰ লগা চুটিম্যাদী লাভ',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'লোকচান মাইনাছ চিহ্নৰে দিয়ক। লাভ আপোনাৰ ব্ৰ’কাৰ বা ফাণ্ড হাউছৰ মূলধনী লাভৰ ষ্টেটমেণ্টৰ পৰা লওক।',
    'Your other Indian income and TDS':
        'আপোনাৰ অন্য ভাৰতীয় আয় আৰু TDS',
    'Other Indian income':
        'অন্য ভাৰতীয় আয়',
    'TDS deducted in the year':
        'বছৰত কটা TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'সকলোখিনি, Form 168 (পুৰণি Form 26AS) বা আপোনাৰ AISৰ পৰা',
    'Advance or self-assessment tax paid':
        'দিয়া অগ্ৰিম কৰ বা স্ব-মূল্যায়ন কৰ',
    'Losses from earlier years':
        'আগৰ বছৰবোৰৰ লোকচান',
    'Short-term loss brought forward':
        'আগবঢ়াই অনা চুটিম্যাদী লোকচান',
    'Long-term loss brought forward':
        'আগবঢ়াই অনা দীৰ্ঘম্যাদী লোকচান',
    'Enter your gains to see the tax and the refund.':
        'কৰ আৰু ৰিফাণ্ড চাবলৈ আপোনাৰ লাভ দিয়ক।',
    'Your tax and TDS':
        'আপোনাৰ কৰ আৰু TDS',
    'Work out the gain on each share sale':
        'প্ৰতিটো শ্বেয়াৰ বিক্ৰীৰ লাভ হিচাপ কৰক',
    'Work out the gain on each fund redemption':
        'প্ৰতিটো ফাণ্ড ৰিডেম্পচনৰ লাভ হিচাপ কৰক',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'ৰিফাণ্ড বা বাকী কৰ চাবলৈ Form 168 (পুৰণি Form 26AS) বা AISৰ পৰা TDS দিয়ক।',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>আপোনাৰ TDS ঠিক আপোনাৰ কৰৰ সমান</em>',
    'Your TDS covers your tax exactly':
        'আপোনাৰ TDS ঠিক আপোনাৰ কৰৰ সমান',
    'Short-term gains, listed shares and equity funds':
        'চুটিম্যাদী লাভ, তালিকাভুক্ত শ্বেয়াৰ আৰু ইকুইটি ফাণ্ড',
    'Short-term gains at slab rates':
        'স্লেব হাৰৰ চুটিম্যাদী লাভ',
    'Long-term gains, listed shares and equity funds':
        'দীৰ্ঘম্যাদী লাভ, তালিকাভুক্ত শ্বেয়াৰ আৰু ইকুইটি ফাণ্ড',
    'Of which tax-free':
        'ইয়াৰে কৰমুক্ত',
    'Tax as a non-resident':
        'অনাবাসী হিচাপে কৰ',
    'TDS and tax paid':
        'TDS আৰু দিয়া কৰ',
    'Balance to pay':
        'দিবলগীয়া বাকী',
    'A resident with the same income would pay':
        'একে আয়ৰ বাসিন্দাই দিয়া কৰ',
    'TDS on these gains at the Part II rates (estimate)':
        'অংশ IIৰ হাৰত এই লাভত TDS (আনুমানিক)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'ৰিফাণ্ড কেৱল ৰিটাৰ্ণৰ জৰিয়তেহে আহে: বছৰটোৰ ITR-2 দাখিল কৰক আৰু চাওক সকলো TDS Form 168 (পুৰণি Form 26AS)ত দেখুৱাইছে নে নাই।',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'বাকী কৰ ৰিটাৰ্ণ দাখিলৰ আগতে স্ব-মূল্যায়ন কৰ হিচাপে, বা বছৰৰ ভিতৰত অগ্ৰিম কৰ হিচাপে দিয়ক: পলমকৈ দিয়া কৰত সুত লাগিব পাৰে।',
    'Losses set off':
        'লোকচান সমন্বয়',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'চুটিম্যাদী লোকচান যিকোনো লাভৰ পৰা বাদ যায়, দীৰ্ঘম্যাদী লোকচান কেৱল দীৰ্ঘম্যাদী লাভৰ পৰা',
    'Other Indian income and short-term gains at slab rates':
        'অন্য ভাৰতীয় আয় আৰু স্লেব হাৰৰ চুটিম্যাদী লাভ',
    'No rebate for a non-resident':
        'অনাবাসীৰ বাবে ৰিবেট নাই',
    'Tax-free long-term gains':
        'কৰমুক্ত দীৰ্ঘম্যাদী লাভ',
    'Tax at special rates':
        'বিশেষ হাৰত কৰ',
    'On a larger income, capped on these gains':
        'ডাঙৰ আয়ত, এই লাভত সীমাৰে',
    'Health and education cess':
        'স্বাস্থ্য আৰু শিক্ষা চেছ (cess)',
    'On the tax and surcharge':
        'কৰ আৰু অধিভাৰৰ ওপৰত',
    'Less TDS and tax paid':
        'বাদ: TDS আৰু দিয়া কৰ',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'লাভ আপুনি যেনেকৈ দিয়ে তেনেকৈয়ে টকাত লোৱা হয়। ভাৰতীয় কোম্পানীৰ শ্বেয়াৰত অনাবাসীৰ লাভ, তালিকাভুক্ত ইকুইটি শ্বেয়াৰৰ বাহিৰে, প্ৰথমে যি বিদেশী মুদ্ৰাৰে কিনা হৈছিল তাত হিচাপ হয় (ধাৰা 72(6)); তাৰ বাবে এটা কেলকুলেটৰ আহি আছে।',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 মাহ বা কম ৰখা, বিক্ৰীত STT দিয়া। কৰ $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 মাহতকৈ বেছি ৰখা, STT দিয়া। $3তকৈ বেছি অংশত $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'অতালিকাভুক্ত শ্বেয়াৰ, আৰু ইকুইটি ফাণ্ডৰ বাহিৰে অন্য ফাণ্ড, $1 মাহতকৈ বেছি ৰখা। কৰ $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 মাহ বা কম ৰখা অতালিকাভুক্ত শ্বেয়াৰ, আৰু $2ৰ পৰা কিনা ডেট ফাণ্ড'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO সুত, $1 কৰ্তনৰ পিছৰ ভাড়া, লাভাংশ'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'অনাবাসী হিচাপে আপোনাৰ কৰ: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'পাবলগীয়া TDS ৰিফাণ্ড: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'এতিয়াও দিবলগীয়া কৰ: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'অনাবাসী হিচাপে কৰ: $1। TDS আৰু দিয়া কৰ: $2।'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'লাভত মৌলিক ৰেহাই নাই: একে আয়ৰ বাসিন্দাৰ এই লাভৰ পৰা $1 অব্যৱহৃত মৌলিক ৰেহাই বাদ গ’লহেঁতেন (ধাৰা 196(2), 197(2) আৰু 198(3) কেৱল “বাসিন্দা ব্যক্তি বা হিন্দু অবিভক্ত পৰিয়াল”ৰ বাবে)।'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'ৰিবেট নাই: বাসিন্দাই ধাৰা 156ৰ অধীনত $1 ৰেহাই পালেহেঁতেন, যিটো কেৱল “ভাৰতত বাসিন্দা ব্যক্তি”ৰ বাবে।'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'অংশ IIৰ হাৰত ব্ৰ’কাৰ বা ফাণ্ড হাউছে এই লাভত সাধাৰণতে প্ৰায় $1 TDS কাটিব। আচলতে কিমান কটা হৈছে সেয়া Form 168 (পুৰণি Form 26AS)ত দেখা যায়।'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'বাকী লোকচান: $1, নিৰ্ধাৰিত তাৰিখৰ ভিতৰত ৰিটাৰ্ণ দাখিল কৰিলে আগবঢ়াই নিব পাৰি।'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'তালিকাভুক্ত শ্বেয়াৰ আৰু ইকুইটি ফাণ্ডৰ দীৰ্ঘম্যাদী লাভৰ প্ৰথম $1 (ধাৰা 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'চুটিম্যাদী লাভ $1, দীৰ্ঘম্যাদী $2, সেইবোৰত মৌলিক ৰেহাই বাদ নিদিয়াকৈ'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1ৰ বাবে ভাৰতীয় শ্বেয়াৰ আৰু ফাণ্ডত অনাবাসী হিচাপে মোৰ কৰ: $2। TDS আৰু দিয়া কৰ: $3।'),
]
