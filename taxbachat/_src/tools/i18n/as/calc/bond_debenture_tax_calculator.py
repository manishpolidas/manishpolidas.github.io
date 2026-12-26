"""Assamese page as/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='বণ্ড আৰু ডিবেঞ্চাৰৰ কৰ কেলকুলেটৰ',
    title='বণ্ড আৰু ডিবেঞ্চাৰৰ কৰ কেলকুলেটৰ: তালিকাভুক্ত, তালিকাভুক্ত নোহোৱা, মাৰ্কেট-লিংকড, অসমীয়াত' + " | " + C.SITE_NAME,
    desc='বণ্ড, ডিবেঞ্চাৰ, মাৰ্কেট-লিংকড ডিবেঞ্চাৰ বা জিৰ’-কুপন বণ্ড বেচিলে বা ৰিডিম কৰিলে? লাভ চুটিম্যাদী নে দীৰ্ঘম্যাদী, তাৰ ওপৰত আৰু সুতৰ ওপৰত কিমান কৰ চাওক।',
    blurb='তালিকাভুক্ত, তালিকাভুক্ত নোহোৱা, মাৰ্কেট-লিংকড বা জিৰ’-কুপন: চুটিম্যাদী নে দীৰ্ঘম্যাদী, লাভ আৰু সুতত কৰ, আৰু TDS।',
    h1='বণ্ড আৰু ডিবেঞ্চাৰৰ কৰ কেলকুলেটৰ',
    lede='আপোনাৰ কি আছিল বাছক, কিমান দিলে, কিমান পালে, তাৰিখ আৰু বছৰৰ সুত লিখক। লাভ চুটিম্যাদী নে দীৰ্ঘম্যাদী, প্ৰতিটো ব্যৱস্থাত তাৰ ওপৰত আৰু সুতৰ ওপৰত কৰ, আৰু সুতত TDS চাওক।',
    small='বিনিয়োগ হিচাপে বণ্ড ৰখা নিবাসী ব্যক্তিৰ বাবে, {CD} জুলাই {CY}ৰ পৰা কৰ বৰ্ষ {TY}ৰ শেষলৈকে বিক্ৰীত। কৰ হৈছে লাভৰ সৈতে আৰু অবিহনে, তাৰ পিছত সুত যোগ কৰি, বছৰটোত আপোনাৰ কৰৰ পাৰ্থক্য, ৰিবেট, ছাৰচাৰ্জ আৰু চেছ সহ।'.format(**_F) + " " + SHORT,
    secs=[
        ('হিচাপ কেনেকৈ হয়', [
            'লাভ = যি পালে, তাৰ পৰা দিয়া দাম আৰু বিক্ৰীৰ খৰচ বাদ দি, ইণ্ডেক্সেচন অবিহনে (ধাৰা 72)। তালিকাভুক্ত বণ্ড বা ডিবেঞ্চাৰ, বা জিৰ’-কুপন বণ্ড, {M} মাহতকৈ বেছি ৰাখিলে দীৰ্ঘম্যাদী (ধাৰা 2(101)) আৰু তাৰ ওপৰত {R} কৰ (ধাৰা 197)।'.format(**_F),
            'মাৰ্কেট-লিংকড ডিবেঞ্চাৰ, আৰু {CD} জুলাই {CY}ৰ পৰা বিক্ৰী, ৰিডিম বা ম্যাদ পূৰ হোৱা তালিকাভুক্ত নোহোৱা বণ্ড বা ডিবেঞ্চাৰ, সদায় চুটিম্যাদী (ধাৰা 76)। চুটিম্যাদী লাভ আপোনাৰ আয়ত যোগ হয় আৰু স্লেবৰ হাৰত কৰ লাগে।'.format(**_F),
            'সুতৰ ওপৰত যিটো বছৰত পায় সেই বছৰতে স্লেবৰ হাৰত কৰ লাগে। বছৰত {X}তকৈ বেছি হ’লে দিওঁতাই {T} TDS কাটে (ধাৰা 393(1)), PAN নাথাকিলে {N}; এইটো আপোনাৰ কৰৰ ভিতৰতে গণ্য হয়।'.format(**_F),
        ]),
        ('মন কৰিব', [
            'ইয়াত জিৰ’-কুপন বণ্ড মানে কেন্দ্ৰীয় চৰকাৰে জাননী দিয়া বণ্ড (ধাৰা 2(112))। এই পৃষ্ঠাই ধাৰা 76ক তালিকাভুক্ত নোহোৱা জিৰ’-কুপন বণ্ডতো প্ৰযোজ্য বুলি পঢ়ে; কৰ বিশেষজ্ঞক সোধক।',
            'কৰমুক্ত বণ্ডৰ সুত ৰেহাইৰ ভিতৰত: সুত খালী ৰাখক। দুটা কুপন তাৰিখৰ মাজত বেচা তালিকাভুক্ত বণ্ডৰ দাম কণ্ট্ৰেক্ট ন’ট অনুসৰি লিখক; দামৰ ভিতৰৰ সুতৰ কৰ ইয়াত হিচাপ কৰা হোৱা নাই।',
            'লোকচান মূলধনী লাভৰ পৰা বাদ দিব পাৰি (দীৰ্ঘম্যাদী লোকচান কেৱল দীৰ্ঘম্যাদী লাভৰ পৰা) আৰু {Y} কৰ বৰ্ষলৈকে আগবঢ়াই নিব পাৰি। কৰ বৰ্ষ {TY}ৰ আগৰ বিক্ৰীৰ বাবে একে নিয়ম আয়কৰ আইন, 1961ত আছিল।'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'বণ্ড বা ডিবেঞ্চাৰ',
    'What you held':
        'আপোনাৰ কি আছিল',
    'Listed bond or debenture':
        'তালিকাভুক্ত বণ্ড বা ডিবেঞ্চাৰ',
    'Unlisted bond or debenture':
        'তালিকাভুক্ত নোহোৱা বণ্ড বা ডিবেঞ্চাৰ',
    'Market-linked debenture':
        'মাৰ্কেট-লিংকড ডিবেঞ্চাৰ',
    'Zero-coupon bond, listed':
        'জিৰ’-কুপন বণ্ড, তালিকাভুক্ত',
    'Zero-coupon bond, not listed':
        'জিৰ’-কুপন বণ্ড, তালিকাভুক্ত নোহোৱা',
    'Date you bought it':
        'কিনাৰ তাৰিখ',
    'The day it was allotted to you, or the day you bought it':
        'যিদিনা আপোনাক আবণ্টন দিয়া হ’ল, বা যিদিনা আপুনি কিনিলে',
    'What you paid':
        'আপুনি কিমান দিলে',
    'The price, plus brokerage when you bought':
        'দাম, আৰু কিনোঁতে লগা ব্ৰ’কাৰেজ',
    'Date you sold it, or it was redeemed or matured':
        'বিক্ৰী, ৰিডিম বা ম্যাদ পূৰ হোৱাৰ তাৰিখ',
    'What you got':
        'আপুনি কিমান পালে',
    'The sale price or the redemption amount, without the interest':
        'বিক্ৰীৰ দাম বা ৰিডিমৰ ধন, সুত অবিহনে',
    'Costs of selling':
        'বিক্ৰীৰ খৰচ',
    'Brokerage and charges':
        'ব্ৰ’কাৰেজ আৰু মাচুল',
    'Interest you got in that tax year':
        'সেই কৰ বৰ্ষত পোৱা সুত',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'বছৰটোত এই বণ্ড বা ডিবেঞ্চাৰত পোৱা কুপন; নাপালে খালী ৰাখক',
    'Tax on your bond':
        'আপোনাৰ বণ্ডৰ ওপৰত কৰ',
    'Pick what you held and enter the dates and the amounts.':
        'আপোনাৰ কি আছিল বাছক আৰু তাৰিখ আৰু ধনৰ পৰিমাণ লিখক।',
    'TDS rates on interest and more':
        'সুত আৰু আন পৰিশোধত TDS-ৰ হাৰ',
    'Short or long-term, any asset':
        'চুটিম্যাদী নে দীৰ্ঘম্যাদী, যিকোনো সম্পত্তিত',
    'Enter both dates, what you paid and what you got.':
        'দুয়োটা তাৰিখ, আপুনি কিমান দিলে আৰু কিমান পালে, লিখক।',
    'The sale date is before the purchase date. Check both dates.':
        'বিক্ৰীৰ তাৰিখ কিনাৰ তাৰিখৰ আগত। দুয়োটা তাৰিখ পৰীক্ষা কৰক।',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'মাৰ্কেট-লিংকড ডিবেঞ্চাৰৰ লাভ সদায় চুটিম্যাদী (ধাৰা 76)।',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'চুটিম্যাদী লাভ আপোনাৰ আয়ত যোগ হয় আৰু আপোনাৰ স্লেবৰ হাৰত কৰ লাগে।',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'জিৰ’-কুপন বণ্ডত সুত নাথাকে: ম্যাদ পূৰ হওঁতে পোৱা গোটেই পাৰ্থক্যটোৱেই মূলধনী লাভ। কেৱল কেন্দ্ৰীয় চৰকাৰে জাননী দিয়া বণ্ডহে গণ্য হয় (ধাৰা 2(112))।',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'এই পৃষ্ঠাই ধাৰা 76ক তালিকাভুক্ত নোহোৱা জিৰ’-কুপন বণ্ডতো প্ৰযোজ্য বুলি পঢ়ে। কৰ বিশেষজ্ঞক সোধক।',
    'No gain and no loss':
        'লাভো নাই, লোকচানো নাই',
    'Long-term loss':
        'দীৰ্ঘম্যাদী লোকচান',
    'Short-term loss':
        'চুটিম্যাদী লোকচান',
    'Gain':
        'লাভ',
    'Loss':
        'লোকচান',
    'Tax on the gain, new regime':
        'লাভৰ ওপৰত কৰ, নতুন ব্যৱস্থা',
    'Tax on the gain, old regime':
        'লাভৰ ওপৰত কৰ, পুৰণি ব্যৱস্থা',
    'Tax on the interest, new regime':
        'সুতৰ ওপৰত কৰ, নতুন ব্যৱস্থা',
    'Tax on the interest, old regime':
        'সুতৰ ওপৰত কৰ, পুৰণি ব্যৱস্থা',
    'TDS on the interest':
        'সুতত TDS',
    'On the gain':
        'লাভৰ ওপৰত',
    'On the interest':
        'সুতৰ ওপৰত',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'এই কেলকুলেটৰ $1ৰ পৰা হোৱা বিক্ৰীৰ বাবে, যেতিয়া বৰ্তমানৰ নিয়ম আৰম্ভ হৈছিল।'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'এই কেলকুলেটৰ কৰ বৰ্ষ $1ৰ শেষলৈকে বিক্ৰীৰ বাবে।'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1ৰ পৰা বেচা বা ৰিডিম কৰা তালিকাভুক্ত নোহোৱা বণ্ড বা ডিবেঞ্চাৰ সদায় চুটিম্যাদী (ধাৰা 76)।'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 মাহতকৈ বেছি ৰাখিলে, সেয়েহে দীৰ্ঘম্যাদী (ধাৰা 2(101))।'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 মাহ বা কম ৰাখিলে, সেয়েহে চুটিম্যাদী (ধাৰা 2(101))।'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'বণ্ড বা ডিবেঞ্চাৰৰ দীৰ্ঘম্যাদী লাভত ইণ্ডেক্সেচন নাই; তাৰ ওপৰত $1 কৰ (ধাৰা 197)।'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'চুটিম্যাদী লোকচান যিকোনো মূলধনী লাভৰ পৰা বাদ দিব পাৰি, দীৰ্ঘম্যাদী লোকচান কেৱল দীৰ্ঘম্যাদী লাভৰ পৰা। বাকীখিনি $1 কৰ বৰ্ষলৈকে আগবঢ়াই নিব পাৰি (ধাৰা 108 আৰু 111)।'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'এজন দিওঁতাৰ পৰা বছৰত সুত $2তকৈ বেছি হ’লে $1 TDS কটা হয় (ধাৰা 393(1)), PAN অবিহনে $3। এইটো আপোনাৰ কৰৰে অংশ, অতিৰিক্ত নহয়: ৰিটাৰ্ণত দাবী কৰক।'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'দীৰ্ঘম্যাদী লাভ: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'দীৰ্ঘম্যাদী লোকচান: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'চুটিম্যাদী লাভ: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'চুটিম্যাদী লোকচান: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 ৰ আগৰ কৰ বৰ্ষৰ বাবে একে নিয়ম আয়কৰ আইন, $2 ত আছিল।'),
]
