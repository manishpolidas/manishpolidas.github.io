"""bn page bn/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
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
    name='শেয়ার ও মিউচুয়াল ফান্ডে NRI-এর কর',
    title='ভারতীয় শেয়ার ও মিউচুয়াল ফান্ডে NRI-এর কর: কর, TDS আর রিফান্ড' + " | " + C.SITE_NAME,
    desc='NRI হিসেবে ভারতীয় শেয়ার বা মিউচুয়াল ফান্ড বিক্রি করেছেন? অনাবাসী হিসেবে কর, কেন মৌলিক ছাড় বা রিবেট নেই, আর TDS-এর রিফান্ড বা বাকি কর দেখুন।',
    blurb='ভারতীয় শেয়ার ও মিউচুয়াল ফান্ডের লাভে অনাবাসীর কর, লাভে মৌলিক ছাড়ের সীমা আর রিবেট ছাড়া, TDS-এর সঙ্গে মিলিয়ে: আপনার রিফান্ড বা বাকি কর।',
    h1='ভারতীয় শেয়ার ও মিউচুয়াল ফান্ডে NRI-এর কর: কর, TDS আর রিফান্ড',
    lede='সারা বছর অনাবাসী (non-resident) থেকে ভারতীয় শেয়ার বা মিউচুয়াল ফান্ডের ইউনিট বিক্রি করলে, ধরন অনুযায়ী আপনার লাভ, অন্য ভারতীয় আয় আর TDS দিন। আপনি দেখবেন অনাবাসী হিসেবে কর, একই আয়ের আবাসী কত কর দিতেন, আর রিফান্ড পাবেন নাকি কর বাকি আছে।',
    small=('কর বছর {ty}, সারা বছর অনাবাসী একজন ব্যক্তি, লাভ আগেই টাকায় হিসাব করা, আর কোনো কর চুক্তির (treaty) ছাড় নেই। সারচার্জ (surcharge) আর 4% সেস (cess) ধরা আছে। আবাসীর অঙ্কটি 60 বছরের কম বয়সী আবাসীর।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('অনাবাসীর কর কীভাবে হিসাব হয়', [
            ('হার আবাসীর মতোই: তালিকাভুক্ত শেয়ার ও ইক্যুইটি ফান্ডের স্বল্পমেয়াদি লাভ {st} (ধারা 196); দীর্ঘমেয়াদি লাভে বছরে {ex}-এর বেশি অংশে {lt} (ধারা 198); অন্য দীর্ঘমেয়াদি লাভ {lt} (ধারা 197); বাকি স্বল্পমেয়াদি লাভ স্ল্যাব হারে।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'লাভে মৌলিক ছাড় নেই: ধারা 196(2), 197(2) আর 198(3) অব্যবহৃত মৌলিক ছাড়ের সীমা দিয়ে এই লাভ কমানোর সুযোগ শুধু “আবাসী ব্যক্তি বা হিন্দু অবিভক্ত পরিবার”-কে দেয়।',
            'রিবেট নেই: ধারা 156 “ভারতে আবাসী ব্যক্তি”-র জন্য, তাই অনাবাসী কোনো ব্যবস্থাতেই এটি পান না।',
            'বড় আয়ে সারচার্জ (surcharge), এই লাভে কখনও 15%-এর বেশি নয়, তারপর 4% স্বাস্থ্য ও শিক্ষা সেস (cess)।',
            'TDS করের থেকে বাদ যায়। আপনার করের চেয়ে বেশি TDS কাটা হলে বাড়তি টাকা শুধু রিটার্ন (ITR-2) জমা দিলে ফেরত আসে।',
        ]),
        ('অনাবাসীর TDS', [
            ('অর্থ আইন, 2026, প্রথম তফসিল, অংশ II: ধারা 196-এর স্বল্পমেয়াদি লাভে {st}, দীর্ঘমেয়াদি লাভে {lt} (ধারা 198-এর লাভে শুধু {ex}-এর বেশিতে), NRO সুদের মতো অন্য আয়ে {top}, সঙ্গে সারচার্জ আর সেস।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'প্রতিটি প্রদানকারী শুধু নিজের প্রদানে TDS হিসাব করে, তাই Form 168 (পুরনো Form 26AS)-এর মোট আপনার সারা বছরের কর থেকে আলাদা হতে পারে।',
        ]),
        ('এই পাতা যা করে না', [
            'এটি প্রতিটি লাভ আলাদা হিসাব করে না: শেয়ার বা মিউচুয়াল ফান্ড ক্যালকুলেটর, বা ব্রোকারের স্টেটমেন্ট ব্যবহার করুন, আর এখানে মোট অঙ্ক দিন।',
            'এটি লাভকে বিদেশি মুদ্রায় বদলায় না। অনাবাসীর ক্ষেত্রে ভারতীয় কোম্পানির শেয়ারের লাভ, তালিকাভুক্ত ইক্যুইটি শেয়ার বাদে, যে বিদেশি মুদ্রায় কেনা হয়েছিল সেই মুদ্রায় হিসাব হয় (ধারা 72(6))। এর জন্য একটি ক্যালকুলেটর আসছে।',
            'এটি কোনো কর চুক্তি (treaty) প্রয়োগ করে না; আপনার দেশের সঙ্গে চুক্তি কিছু লাভে কর কমাতে পারে।',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'এ বছরের জন্য আপনার কর ব্যবস্থা',
    'Non-residents can choose either. The new regime is the default':
        'অনাবাসী যেকোনোটি বেছে নিতে পারেন। নতুন ব্যবস্থা নিজে থেকেই লাগু হয়',
    'Your gains in the year, after costs':
        'এ বছরে আপনার লাভ, খরচ বাদ দিয়ে',
    'Short-term gains: listed shares and equity funds':
        'স্বল্পমেয়াদি লাভ: তালিকাভুক্ত শেয়ার ও ইক্যুইটি ফান্ড',
    'Long-term gains: listed shares and equity funds':
        'দীর্ঘমেয়াদি লাভ: তালিকাভুক্ত শেয়ার ও ইক্যুইটি ফান্ড',
    'Short-term gains taxed at slab rates':
        'স্ল্যাব হারে করযোগ্য স্বল্পমেয়াদি লাভ',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'লোকসান মাইনাস চিহ্ন দিয়ে লিখুন। লাভের অঙ্ক ব্রোকার বা ফান্ড হাউসের মূলধনী লাভের স্টেটমেন্ট থেকে নিন।',
    'Your other Indian income and TDS':
        'আপনার অন্য ভারতীয় আয় আর TDS',
    'Other Indian income':
        'অন্য ভারতীয় আয়',
    'TDS deducted in the year':
        'এ বছরে কাটা TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'পুরোটা, Form 168 (পুরনো Form 26AS) বা আপনার AIS থেকে',
    'Advance or self-assessment tax paid':
        'জমা দেওয়া অগ্রিম কর বা স্ব-মূল্যায়ন কর',
    'Losses from earlier years':
        'আগের বছরগুলির লোকসান',
    'Short-term loss brought forward':
        'এগিয়ে আনা স্বল্পমেয়াদি লোকসান',
    'Long-term loss brought forward':
        'এগিয়ে আনা দীর্ঘমেয়াদি লোকসান',
    'Enter your gains to see the tax and the refund.':
        'কর আর রিফান্ড দেখতে আপনার লাভ লিখুন।',
    'Your tax and TDS':
        'আপনার কর আর TDS',
    'Work out the gain on each share sale':
        'প্রতিটি শেয়ার বিক্রির লাভ হিসাব করুন',
    'Work out the gain on each fund redemption':
        'প্রতিটি ফান্ড রিডেম্পশনের লাভ হিসাব করুন',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'রিফান্ড বা বাকি কর দেখতে Form 168 (পুরনো Form 26AS) বা AIS থেকে TDS লিখুন।',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>আপনার TDS ঠিক আপনার করের সমান</em>',
    'Your TDS covers your tax exactly':
        'আপনার TDS ঠিক আপনার করের সমান',
    'Short-term gains, listed shares and equity funds':
        'স্বল্পমেয়াদি লাভ, তালিকাভুক্ত শেয়ার ও ইক্যুইটি ফান্ড',
    'Short-term gains at slab rates':
        'স্ল্যাব হারের স্বল্পমেয়াদি লাভ',
    'Long-term gains, listed shares and equity funds':
        'দীর্ঘমেয়াদি লাভ, তালিকাভুক্ত শেয়ার ও ইক্যুইটি ফান্ড',
    'Of which tax-free':
        'এর মধ্যে করমুক্ত',
    'Tax as a non-resident':
        'অনাবাসী হিসেবে কর',
    'TDS and tax paid':
        'TDS আর জমা দেওয়া কর',
    'Balance to pay':
        'দিতে বাকি',
    'A resident with the same income would pay':
        'একই আয়ের আবাসী যত কর দিতেন',
    'TDS on these gains at the Part II rates (estimate)':
        'অংশ II-এর হারে এই লাভে TDS (আনুমানিক)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'রিফান্ড শুধু রিটার্নের মাধ্যমেই আসে: বছরের ITR-2 জমা দিন আর দেখে নিন সব TDS Form 168 (পুরনো Form 26AS)-এ দেখাচ্ছে কিনা।',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'বাকি কর রিটার্ন জমার আগে স্ব-মূল্যায়ন কর হিসেবে, বা বছরের মধ্যে অগ্রিম কর হিসেবে দিন: দেরিতে দেওয়া করে সুদ লাগতে পারে।',
    'Losses set off':
        'লোকসান সমন্বয়',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'স্বল্পমেয়াদি লোকসান যেকোনো লাভ থেকে বাদ যায়, দীর্ঘমেয়াদি লোকসান শুধু দীর্ঘমেয়াদি লাভ থেকে',
    'Other Indian income and short-term gains at slab rates':
        'অন্য ভারতীয় আয় আর স্ল্যাব হারের স্বল্পমেয়াদি লাভ',
    'No rebate for a non-resident':
        'অনাবাসীর রিবেট নেই',
    'Tax-free long-term gains':
        'করমুক্ত দীর্ঘমেয়াদি লাভ',
    'Tax at special rates':
        'বিশেষ হারে কর',
    'On a larger income, capped on these gains':
        'বড় আয়ে, এই লাভে সীমা সহ',
    'Health and education cess':
        'স্বাস্থ্য ও শিক্ষা সেস (cess)',
    'On the tax and surcharge':
        'কর আর সারচার্জের উপর',
    'Less TDS and tax paid':
        'বাদ: TDS আর জমা দেওয়া কর',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'লাভ টাকায় নেওয়া হয়, যেমন আপনি লেখেন। ভারতীয় কোম্পানির শেয়ারে অনাবাসীর লাভ, তালিকাভুক্ত ইক্যুইটি শেয়ার বাদে, আগে যে বিদেশি মুদ্রায় কেনা হয়েছিল তাতে হিসাব হয় (ধারা 72(6)); এর জন্য একটি ক্যালকুলেটর আসছে।',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 মাস বা কম রাখা, বিক্রিতে STT দেওয়া। কর $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 মাসের বেশি রাখা, STT দেওয়া। $3-এর বেশি অংশে $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'অতালিকাভুক্ত শেয়ার, আর ইক্যুইটি ফান্ড ছাড়া অন্য ফান্ড, $1 মাসের বেশি রাখা। কর $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 মাস বা কম রাখা অতালিকাভুক্ত শেয়ার, আর $2 থেকে কেনা ডেট ফান্ড'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO সুদ, $1 বাদের পর ভাড়া, লভ্যাংশ'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'অনাবাসী হিসেবে আপনার কর: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'TDS-এর রিফান্ড প্রাপ্য: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'এখনও দিতে বাকি কর: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'অনাবাসী হিসেবে কর: $1। TDS আর জমা দেওয়া কর: $2।'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'লাভে মৌলিক ছাড় নেই: একই আয়ের আবাসীর এই লাভ থেকে $1 অব্যবহৃত মৌলিক ছাড় বাদ যেত (ধারা 196(2), 197(2) আর 198(3) শুধু “আবাসী ব্যক্তি বা হিন্দু অবিভক্ত পরিবার”-এর জন্য)।'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'রিবেট নেই: আবাসী ধারা 156-এ $1 ছাড় পেতেন, যা শুধু “ভারতে আবাসী ব্যক্তি”-র জন্য।'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'অংশ II-এর হারে কোনো ব্রোকার বা ফান্ড হাউস এই লাভে সাধারণত প্রায় $1 TDS কাটবে। আসলে কত কাটা হয়েছে তা Form 168 (পুরনো Form 26AS)-এ দেখা যায়।'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'বাকি লোকসান: $1, নির্ধারিত তারিখের মধ্যে রিটার্ন জমা দিলে এগিয়ে নেওয়া যায়।'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'তালিকাভুক্ত শেয়ার ও ইক্যুইটি ফান্ডের দীর্ঘমেয়াদি লাভের প্রথম $1 (ধারা 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'স্বল্পমেয়াদি লাভ $1, দীর্ঘমেয়াদি $2, এদের উপর মৌলিক ছাড় বাদ না দিয়ে'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1-এর জন্য ভারতীয় শেয়ার ও ফান্ডে অনাবাসী হিসেবে আমার কর: $2। TDS আর জমা দেওয়া কর: $3।'),
]
