"""Bengali page bn/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/bond_debenture.py (the form and the page; the holding period, the section 76 date,
the carry-forward years and the TDS row in RULES, read here too), static/t/bond-tax.js (the results). Generated
for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.bond_debenture import LTR, NPR, RULES, THR, TDSR

# The figures, from the English page's data: 12 months, the 12.5% rate, the TDS rate, limit and no-PAN rate,
# the 23 July 2024 date of section 76 (day and year; the month is a word) and the carry-forward years.
_F = dict(M=RULES["listed"], R=LTR, T=TDSR, X=THR, N=NPR, CD=int(RULES["cut"][8:]), CY=RULES["cut"][:4],
          Y=RULES["carry"], TY=C.TAX_YEAR)

PAGE = dict(
    name='বন্ড ও ডিবেঞ্চারে কর ক্যালকুলেটর',
    title='বন্ড ও ডিবেঞ্চারে কর ক্যালকুলেটর: তালিকাভুক্ত, অতালিকাভুক্ত, মার্কেট-লিঙ্কড, বাংলায়' + " | " + C.SITE_NAME,
    desc='বন্ড, ডিবেঞ্চার, মার্কেট-লিঙ্কড ডিবেঞ্চার বা জিরো-কুপন বন্ড বিক্রি বা রিডিম করেছেন? দেখুন লাভ স্বল্পমেয়াদি না দীর্ঘমেয়াদি, তার ওপর আর সুদের ওপর কত কর।',
    blurb='তালিকাভুক্ত, অতালিকাভুক্ত, মার্কেট-লিঙ্কড বা জিরো-কুপন: স্বল্পমেয়াদি না দীর্ঘমেয়াদি, লাভ আর সুদের ওপর কর, আর TDS।',
    h1='বন্ড ও ডিবেঞ্চারে কর ক্যালকুলেটর',
    lede='আপনার কী ছিল বেছে নিন, কত দিয়েছেন, কত পেয়েছেন, তারিখ আর বছরের সুদ লিখুন। দেখুন লাভ স্বল্পমেয়াদি না দীর্ঘমেয়াদি, প্রতিটি ব্যবস্থায় তার ওপর আর সুদের ওপর কর, আর সুদে TDS।',
    small='বিনিয়োগ হিসেবে বন্ড রাখা নিবাসী ব্যক্তির জন্য, {CD} জুলাই {CY} থেকে কর বছর {TY}-এর শেষ পর্যন্ত বিক্রিতে। কর হল লাভ সহ আর ছাড়া, তারপর সুদ যোগ করে, বছরে আপনার করের তফাত, রিবেট, সারচার্জ আর সেস সমেত।'.format(**_F) + " " + SHORT,
    secs=[
        ('হিসাব কীভাবে হয়', [
            'লাভ = যা পেয়েছেন, তা থেকে দেওয়া দাম আর বিক্রির খরচ বাদ দিয়ে, ইনডেক্সেশন ছাড়া (ধারা 72)। তালিকাভুক্ত বন্ড বা ডিবেঞ্চার, বা জিরো-কুপন বন্ড, {M} মাসের বেশি রাখলে দীর্ঘমেয়াদি (ধারা 2(101)) আর তার ওপর {R} কর (ধারা 197)।'.format(**_F),
            'মার্কেট-লিঙ্কড ডিবেঞ্চার, আর {CD} জুলাই {CY} থেকে বিক্রি, রিডিম বা মেয়াদপূর্ণ অতালিকাভুক্ত বন্ড বা ডিবেঞ্চার, সবসময় স্বল্পমেয়াদি (ধারা 76)। স্বল্পমেয়াদি লাভ আপনার আয়ে যোগ হয় আর স্ল্যাব হারে কর হয়।'.format(**_F),
            'সুদে সেই বছরেই স্ল্যাব হারে কর হয় যে বছরে পান। বছরে {X}-এর বেশি হলে যিনি দেন তিনি {T} TDS কাটেন (ধারা 393(1)), PAN না থাকলে {N}; এটা আপনার করের মধ্যেই গোনা হয়।'.format(**_F),
        ]),
        ('যা দেখে নেবেন', [
            'এখানে জিরো-কুপন বন্ড মানে কেন্দ্রীয় সরকারের বিজ্ঞাপিত বন্ড (ধারা 2(112))। এই পাতা ধারা 76-কে অতালিকাভুক্ত জিরো-কুপন বন্ডেও প্রযোজ্য ধরে; কর বিশেষজ্ঞকে জিজ্ঞেস করুন।',
            'করমুক্ত বন্ডের সুদ ছাড়ের মধ্যে: সুদের ঘর খালি রাখুন। দুই কুপন তারিখের মাঝে বিক্রি করা তালিকাভুক্ত বন্ডের দাম কনট্র্যাক্ট নোট অনুযায়ী লিখুন; দামের মধ্যে থাকা সুদের কর এখানে হিসাব হয় না।',
            'লোকসান মূলধনী লাভ থেকে বাদ যায় (দীর্ঘমেয়াদি লোকসান শুধু দীর্ঘমেয়াদি লাভ থেকে) আর {Y} কর বছর পর্যন্ত এগিয়ে নেওয়া যায়। কর বছর {TY}-এর আগের বিক্রিতে একই নিয়ম আয়কর আইন, 1961-এ ছিল।'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'বন্ড বা ডিবেঞ্চার',
    'What you held':
        'আপনার কী ছিল',
    'Listed bond or debenture':
        'তালিকাভুক্ত বন্ড বা ডিবেঞ্চার',
    'Unlisted bond or debenture':
        'অতালিকাভুক্ত বন্ড বা ডিবেঞ্চার',
    'Market-linked debenture':
        'মার্কেট-লিঙ্কড ডিবেঞ্চার',
    'Zero-coupon bond, listed':
        'জিরো-কুপন বন্ড, তালিকাভুক্ত',
    'Zero-coupon bond, not listed':
        'জিরো-কুপন বন্ড, তালিকাভুক্ত নয়',
    'Date you bought it':
        'কেনার তারিখ',
    'The day it was allotted to you, or the day you bought it':
        'যেদিন আপনাকে বরাদ্দ হয়েছে, বা যেদিন কিনেছেন',
    'What you paid':
        'আপনি কত দিয়েছেন',
    'The price, plus brokerage when you bought':
        'দাম, আর কেনার সময়ের ব্রোকারেজ',
    'Date you sold it, or it was redeemed or matured':
        'বিক্রি, রিডিম বা মেয়াদপূর্তির তারিখ',
    'What you got':
        'আপনি কত পেয়েছেন',
    'The sale price or the redemption amount, without the interest':
        'বিক্রির দাম বা রিডিমের টাকা, সুদ ছাড়া',
    'Costs of selling':
        'বিক্রির খরচ',
    'Brokerage and charges':
        'ব্রোকারেজ আর চার্জ',
    'Interest you got in that tax year':
        'সেই কর বছরে পাওয়া সুদ',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'বছরে এই বন্ড বা ডিবেঞ্চারে পাওয়া কুপন; না পেলে খালি রাখুন',
    'Tax on your bond':
        'আপনার বন্ডে কর',
    'Pick what you held and enter the dates and the amounts.':
        'আপনার কী ছিল বেছে নিন আর তারিখ ও টাকার অঙ্ক লিখুন।',
    'TDS rates on interest and more':
        'সুদ আর অন্য পেমেন্টে TDS-এর হার',
    'Short or long-term, any asset':
        'স্বল্পমেয়াদি না দীর্ঘমেয়াদি, যেকোনো সম্পদে',
    'Enter both dates, what you paid and what you got.':
        'দুটো তারিখ, কত দিয়েছেন আর কত পেয়েছেন, লিখুন।',
    'The sale date is before the purchase date. Check both dates.':
        'বিক্রির তারিখ কেনার তারিখের আগে। দুটো তারিখই দেখে নিন।',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'মার্কেট-লিঙ্কড ডিবেঞ্চারের লাভ সবসময় স্বল্পমেয়াদি (ধারা 76)।',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'স্বল্পমেয়াদি লাভ আপনার আয়ে যোগ হয় আর আপনার স্ল্যাব হারে কর হয়।',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'জিরো-কুপন বন্ডে সুদ নেই: মেয়াদপূর্তিতে পাওয়া পুরো তফাতটাই মূলধনী লাভ। শুধু কেন্দ্রীয় সরকারের বিজ্ঞাপিত বন্ডই গোনা হয় (ধারা 2(112))।',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'এই পাতা ধারা 76-কে অতালিকাভুক্ত জিরো-কুপন বন্ডেও প্রযোজ্য ধরে। কর বিশেষজ্ঞকে জিজ্ঞেস করুন।',
    'No gain and no loss':
        'লাভও নেই, লোকসানও নেই',
    'Long-term loss':
        'দীর্ঘমেয়াদি লোকসান',
    'Short-term loss':
        'স্বল্পমেয়াদি লোকসান',
    'Gain':
        'লাভ',
    'Loss':
        'লোকসান',
    'Tax on the gain, new regime':
        'লাভের ওপর কর, নতুন ব্যবস্থা',
    'Tax on the gain, old regime':
        'লাভের ওপর কর, পুরনো ব্যবস্থা',
    'Tax on the interest, new regime':
        'সুদের ওপর কর, নতুন ব্যবস্থা',
    'Tax on the interest, old regime':
        'সুদের ওপর কর, পুরনো ব্যবস্থা',
    'TDS on the interest':
        'সুদে TDS',
    'On the gain':
        'লাভের ওপর',
    'On the interest':
        'সুদের ওপর',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'এই ক্যালকুলেটর $1 থেকে হওয়া বিক্রির জন্য, যখন এখনকার নিয়ম শুরু হয়।'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'এই ক্যালকুলেটর কর বছর $1-এর শেষ পর্যন্ত বিক্রির জন্য।'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 থেকে বিক্রি বা রিডিম করা অতালিকাভুক্ত বন্ড বা ডিবেঞ্চার সবসময় স্বল্পমেয়াদি (ধারা 76)।'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 মাসের বেশি রেখেছেন, তাই দীর্ঘমেয়াদি (ধারা 2(101))।'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 মাস বা তার কম রেখেছেন, তাই স্বল্পমেয়াদি (ধারা 2(101))।'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'বন্ড বা ডিবেঞ্চারের দীর্ঘমেয়াদি লাভে ইনডেক্সেশন নেই; তার ওপর $1 কর (ধারা 197)।'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'স্বল্পমেয়াদি লোকসান যেকোনো মূলধনী লাভ থেকে বাদ যায়, দীর্ঘমেয়াদি লোকসান শুধু দীর্ঘমেয়াদি লাভ থেকে। যা বাকি থাকে তা $1 কর বছর পর্যন্ত এগিয়ে নেওয়া যায় (ধারা 108 ও 111)।'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'একজন দাতার কাছ থেকে বছরে সুদ $2-এর বেশি হলে $1 TDS কাটা হয় (ধারা 393(1)), PAN ছাড়া $3। এটা আপনার করেরই অংশ, বাড়তি নয়: রিটার্নে ক্লেম করুন।'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'দীর্ঘমেয়াদি লাভ: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'দীর্ঘমেয়াদি লোকসান: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'স্বল্পমেয়াদি লাভ: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'স্বল্পমেয়াদি লোকসান: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1-এর আগের কর বছরের জন্য একই নিয়ম আয়কর আইন, $2-এ ছিল।'),
]
