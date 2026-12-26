"""Assamese page as/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='লক-ইন ভাঙিলে কৰ',
    title='সোনকালে বিক্ৰী বা বন্ধ কৰিলে? লক-ইন ভাঙিলে কৰ (Schedule XV), অসমীয়াত' + " | " + C.SITE_NAME,
    desc='ঘৰ {H} বছৰৰ ভিতৰত বিক্ৰী কৰিলে, পলিচি বন্ধ কৰিলে, SCSS বা ডাকঘৰৰ জমা সোনকালে ভাঙিলে? পুনৰ যোগ হোৱা কৰ্তন, অতিৰিক্ত কৰ আৰু সুৰক্ষিত তাৰিখ চাওক।'.format(**_F),
    blurb='ঘৰ, পলিচি বা জমা সোনকালে ভাঙিলে? কিমান পুনৰ কৰৰ আওতালৈ আহে, অতিৰিক্ত কৰ আৰু সুৰক্ষিত তাৰিখ চাওক।',
    h1='সোনকালে বিক্ৰী বা বন্ধ কৰিলে? কি পুনৰ কৰৰ আওতালৈ আহে',
    lede='পুৰণি ব্যৱস্থাৰ কিছুমান কৰ সঞ্চয় চৰ্তৰ সৈতে আহে: ঘৰ বৰ সোনকালে বিক্ৰী কৰিলে, পলিচি বন্ধ কৰিলে বা জমা ভাঙিলে, লোৱা কৰ্তন আয় হৈ ঘূৰি আহে। আপুনি কি কৰিলে বাছক, তাৰিখ আৰু ধন দিয়ক, আৰু চাওক কিমান পুনৰ যোগ হয়, প্ৰতিটো ব্যৱস্থাত অতিৰিক্ত কৰ, আৰু কোন তাৰিখৰ পৰা ই সুৰক্ষিত হ’লহেঁতেন।',
    small='কৰ্তন বা ৰেহাই সেই কৰ বৰ্ষৰ আয় হৈ ঘূৰি আহে যি বছৰত আপুনি বিক্ৰী, বন্ধ বা ধন উলিয়াইছে (Schedule XV, অনুচ্ছেদ 4 আৰু 5; ধাৰা 82 আৰু 86)। অতিৰিক্ত কৰ হৈছে সেই বছৰত এই ধনৰ সৈতে আৰু অবিহনে আপোনাৰ কৰৰ পাৰ্থক্য, ৰিবেট, ছাৰচাৰ্জ আৰু চেছ সহ।' + " " + SHORT,
    secs=[
        ('হিচাপ কেনেকৈ হয়', [
            'যি ঘূৰি আহে সেয়া সেই কৰ বৰ্ষৰ আয় যি বছৰত আপুনি বিক্ৰী, বন্ধ বা ধন উলিয়াইছে (আয়কৰ আইন, 2025 ৰ Schedule XV, অনুচ্ছেদ 4 আৰু 5)। দখল পোৱা কৰ বৰ্ষৰ শেষৰ পৰা {H} বছৰ পূৰ হোৱাৰ আগতে ঘৰ বিক্ৰী কৰিলে, তাত লোৱা ধাৰা 123 (পুৰণি 80C) ৰ প্ৰতিটো কৰ্তন ঘূৰি আহে।'.format(**_F),
            'জীৱন বীমা পলিচি: আৰম্ভণিৰ পৰা {L} বছৰৰ ভিতৰত বন্ধ (একক প্ৰিমিয়াম) বা {L} বছৰৰ প্ৰিমিয়াম দিয়াৰ আগতে। UTI বা LIC Mutual Fund ৰ ULIP: {U} বছৰৰ বৰঙণিৰ আগতে। অনুমোদিত eligible issue ৰ শ্বেয়াৰ: {S} বছৰৰ ভিতৰত বিক্ৰী। SCSS বা পাঁচ বছৰীয়া ডাকঘৰ জমা: {D} বছৰৰ আগতে উলিওৱা ধনত কৰ, আগতে কৰ লগা সুত বাদ দি। বীমা কোম্পানীৰ পেঞ্চন আঁচনি (পুৰণি 80CCC): যি পায় সকলোতে কৰ।'.format(**_F),
            'ধাৰা 82 বা 86 ৰ ৰেহাইৰে কিনা নতুন ঘৰ {G} বছৰৰ ভিতৰত বিক্ৰী: ৰেহাই মূলধনী লাভ হৈ ঘূৰি আহে। অতিৰিক্ত কৰ হৈছে প্ৰতিটো ব্যৱস্থাত এই ধনৰ সৈতে আৰু অবিহনে আপোনাৰ কৰৰ পাৰ্থক্য।'.format(**_F),
        ]),
        ('মন কৰিব', [
            'এই কৰ্তনবোৰ কেৱল পুৰণি ব্যৱস্থাত পোৱা যায় (ধাৰা 202(2))। আপুনি কেতিয়াও কৰ্তন লোৱা নাই যদি একো ঘূৰি নাহে। নতুন ব্যৱস্থাত এই ধন বাদ পৰে বুলি আইনে কোৱা নাই, সেয়েহে দুয়োটা ব্যৱস্থা দেখুওৱা হৈছে।',
            'বীমা কোম্পানীৰ ULIP, Schedule XV ত জীৱন বীমা পলিচি, সেয়েহে পাঠে {L} বছৰৰ নিয়মলৈকে আঙুলিয়ায়; আপোনাৰ বীমা কোম্পানী বা কৰ বিশেষজ্ঞক সোধক।'.format(**_F),
            'ঘৰ বিক্ৰী কৰিলে গৃহ ঋণৰ সুত ঘূৰাই লোৱা নহয়। 2026-27 ৰ আগৰ কৰ বৰ্ষৰ বাবে একে নিয়ম আয়কৰ আইন, 1961 ত আছিল।',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'আপুনি কি বিক্ৰী, বন্ধ বা উলিয়ালে',
    'What was it?':
        'সেয়া কি আছিল?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'গৃহ ঋণেৰে কিনা ঘৰ (মূলধন বা ষ্টাম্প ডিউটিৰ কৰ্তন লোৱা)',
    'Life insurance policy, regular premiums':
        'জীৱন বীমা পলিচি, নিয়মীয়া প্ৰিমিয়াম',
    'Life insurance policy, single premium':
        'জীৱন বীমা পলিচি, একক প্ৰিমিয়াম',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 আঁচনি) বা LIC Mutual Fund ৰ ULIP',
    'Shares or debentures of an approved eligible issue':
        'অনুমোদিত eligible issue ৰ শ্বেয়াৰ বা ডিবেঞ্চাৰ',
    'Senior Citizens’ Savings Scheme deposit':
        'জ্যেষ্ঠ নাগৰিক সঞ্চয় আঁচনি (SCSS) ৰ জমা',
    'Five-year post office time deposit':
        'পাঁচ বছৰীয়া ডাকঘৰ ম্যাদী জমা',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC বা আন বীমা কোম্পানীৰ পেঞ্চন আঁচনি (পুৰণি 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'ঘৰ বিক্ৰীৰ কৰ বচাবলৈ কিনা নতুন ঘৰ (ধাৰা 82)',
    'New house bought to save tax on another sale (section 86)':
        'আন বিক্ৰীৰ কৰ বচাবলৈ কিনা নতুন ঘৰ (ধাৰা 86)',
    'Start date':
        'আৰম্ভণিৰ তাৰিখ',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'ঘৰ: যিদিনা দখল পালে। পলিচি, আঁচনি বা জমা: যিদিনা আৰম্ভ হ’ল। শ্বেয়াৰ: যিদিনা ৰেজিষ্টাৰত আপোনাৰ নাম উঠিল। নতুন ঘৰ: যিদিনা কিনিলে বা সাজি শেষ হ’ল।',
    'Date you sold, stopped or withdrew':
        'বিক্ৰী, বন্ধ বা উলিওৱাৰ তাৰিখ',
    'Leave it blank to see what happens if you do it today.':
        'খালী এৰিলে আজি কৰিলে কি হ’ব দেখুৱাব।',
    'Years of premiums paid':
        'কিমান বছৰৰ প্ৰিমিয়াম দিলে',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'নিয়মীয়া প্ৰিমিয়ামৰ জীৱন বীমা পলিচি বা ULIP: আপুনি কিমান বছৰৰ প্ৰিমিয়াম দিছে',
    'The money':
        'ধন',
    'Deduction or exemption you claimed on it':
        'ইয়াত লোৱা কৰ্তন বা ৰেহাই',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'ঘৰ, পলিচি, ULIP বা শ্বেয়াৰ: বছৰবোৰত ধাৰা 123 (পুৰণি 80C) ত লোৱা মুঠ কৰ্তন। নতুন ঘৰ: যি মূলধনী লাভত কৰ দিয়া নাই।',
    'Amount you received or withdrew':
        'পোৱা বা উলিওৱা ধন',
    'Deposit or pension plan: what you got, interest included':
        'জমা বা পেঞ্চন আঁচনি: যি পালে, সুতকে ধৰি',
    'Interest already taxed in earlier years':
        'আগৰ বছৰবোৰত কৰ লগা সুত',
    'Deposit: interest you showed in earlier returns':
        'জমা: আগৰ ৰিটাৰ্নত দেখুওৱা সুত',
    'Did you claim the deduction on what you put in?':
        'জমা কৰা ধনত আপুনি কৰ্তন লৈছিল নে?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'জমা বা পেঞ্চন আঁচনি: পুৰণি ব্যৱস্থাত ধাৰা 123 (পুৰণি 80C বা 80CCC) ৰ কৰ্তন',
    'Your other income that year':
        'সেই বছৰত আপোনাৰ আন আয়',
    'What is taxed back':
        'কি পুনৰ কৰৰ আওতালৈ আহে',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'আপুনি কি বিক্ৰী, বন্ধ বা উলিয়ালে বাছক, আৰু তাৰ আৰম্ভণিৰ তাৰিখ দিয়ক।',
    'When each tax saver unlocks':
        'প্ৰতিটো কৰ সঞ্চয় কেতিয়া মুকলি হয়',
    'SCSS interest and tax':
        'SCSS ৰ সুত আৰু কৰ',
    'The rules did not load. Reload the page.':
        'নিয়ম ল’ড নহ’ল। পৃষ্ঠাটো পুনৰ খোলক।',
    'Enter the start date.':
        'আৰম্ভণিৰ তাৰিখ দিয়ক।',
    'The date you sold, stopped or withdrew is before the start date.':
        'বিক্ৰী, বন্ধ বা উলিওৱাৰ তাৰিখ আৰম্ভণিৰ তাৰিখৰ আগৰ।',
    'Enter the deduction or exemption you claimed on it.':
        'ইয়াত লোৱা কৰ্তন বা ৰেহাই দিয়ক।',
    'Enter the amount you received or withdrew.':
        'পোৱা বা উলিওৱা ধন দিয়ক।',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'বিক্ৰী বা উলিওৱাৰ তাৰিখ দিয়া হোৱা নাই, সেয়েহে আজিৰ তাৰিখ লোৱা হৈছে।',
    'Amount you received':
        'পোৱা ধন',
    'Less interest already taxed':
        'বাদ: আগতে কৰ লগা সুত',
    'Deduction or exemption you claimed':
        'লোৱা কৰ্তন বা ৰেহাই',
    'Safe date':
        'সুৰক্ষিত তাৰিখ',
    'Safe after':
        'সুৰক্ষিত, ইয়াৰ পিছত',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'এই আঁচনিৰ কোনো সুৰক্ষিত তাৰিখ নাই: ইয়াৰ পৰা যি পায়, ছাৰেণ্ডাৰত বা পেঞ্চন হিচাপে, পোৱা বছৰতেই কৰ লাগে।',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'একো পুনৰ কৰৰ আওতালৈ নাহে: জমা কৰা ধনত আপুনি কোনো কৰ্তন লোৱা নাই।',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'একো পুনৰ কৰৰ আওতালৈ নাহে: আগতে কৰ লগা সুত এই ধনৰ সমান বা বেছি।',
    'Nothing is taxed back: you are past the safe date.':
        'একো পুনৰ কৰৰ আওতালৈ নাহে: আপুনি সুৰক্ষিত তাৰিখ পাৰ হৈ গৈছে।',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'সুতত প্ৰতি বছৰৰ দৰে কৰ লাগে; কেৱল ম্যাদৰ আগতে উলিওৱা ধনত এনেদৰে কৰ লাগে।',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'আপুনি ধাৰা 123 (পুৰণি 80C) ত কৰ্তন লোৱা মূলধন, ষ্টাম্প ডিউটি আৰু পঞ্জীয়নহে ঘূৰি আহে। গৃহ ঋণৰ সুত ঘূৰি নাহে।',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'এই নিয়ম UTI আৰু LIC Mutual Fund ৰ আঁচনিৰ বাবে লিখা। বীমা কোম্পানীৰ ULIP আইনত জীৱন বীমা পলিচি: আপোনাৰ আঁচনিত কোনটো নিয়ম খাটে পৰীক্ষা কৰক।',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'তিনি বছৰ সেই দিনৰ পৰা গণনা কৰা হয় যিদিনা সদস্য বা ডিবেঞ্চাৰধাৰীৰ ৰেজিষ্টাৰত আপোনাৰ নাম উঠিল।',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'জমাকাৰীৰ মৃত্যুত মনোনীত বা আইনী উত্তৰাধিকাৰীয়ে পোৱা ধনত এনেদৰে কৰ নালাগে, আগতে কৰ নলগা সুতৰ বাহিৰে।',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'ধাৰা 82 এ ৰেহাইৰ ধন নতুন ঘৰৰ খৰচৰ পৰা বাদ দিয়ে, সেয়েহে তাত আপোনাৰ লাভ সিমানেই বাঢ়ে। লোকচানত বিক্ৰী কৰিলে লোকচান সিমানেই কমে।',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'আইনে ইয়াক সেই বছৰৰ আয় বুলি ধৰে যি বছৰত আপুনি বিক্ৰী, বন্ধ বা উলিয়ালে। নতুন ব্যৱস্থাত ই বাদ পৰে বুলি ই কোৱা নাই, সেয়েহে দুয়োটা ব্যৱস্থা দেখুওৱা হৈছে।',
    'Added to your capital gains':
        'আপোনাৰ মূলধনী লাভত যোগ হ’ল',
    'Added back to your income':
        'আপোনাৰ আয়ত পুনৰ যোগ হ’ল',
    'Without it':
        'ইয়াৰ অবিহনে',
    'With it':
        'ইয়াৰ সৈতে',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 বছৰৰ প্ৰিমিয়াম'),
    (r"^Safe from " + D + r"\.$",
     '$1 ৰ পৰা সুৰক্ষিত।'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 বছৰৰ প্ৰিমিয়াম দিয়াৰ পিছত সুৰক্ষিত। এতিয়ালৈকে দিয়া বছৰ: $2।'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'আপোনাৰ মূলধনী লাভত যোগ হ’ল: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'আপোনাৰ আয়ত পুনৰ যোগ হ’ল: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'কৰ বৰ্ষ $1। অতিৰিক্ত কৰ: নতুন ব্যৱস্থাত $2, পুৰণি ব্যৱস্থাত $3।'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'আপুনি নতুন ঘৰটো $1 মাহ বা কম ৰাখিলে, সেয়েহে লাভ চুটি ম্যাদী আৰু শ্লেব হাৰত কৰ লাগে।'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'আপুনি নতুন ঘৰটো $1 মাহতকৈ বেছি ৰাখিলে, সেয়েহে লাভ দীঘলীয়া ম্যাদী, $2 হাৰত কৰ।'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'ধাৰা 86(7) এ ৰেহাইৰ ধনত নতুন ঘৰ বিক্ৰী কৰা বছৰৰ দীঘলীয়া ম্যাদী মূলধনী লাভ হিচাপে $1 হাৰত কৰ লগায়।'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'কৰ $1 ৰ হাৰত হিচাপ কৰা হৈছে; কৰ বৰ্ষ $2 ৰ হাৰ এই চাইটত নাই।'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 ৰ আগৰ কৰ বৰ্ষৰ বাবে একে নিয়ম আয়কৰ আইন, $2 ত আছিল।'),
    (r"^Safe date: " + D + r"$",
     'সুৰক্ষিত তাৰিখ: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'সুৰক্ষিত, ইয়াৰ পিছত: $1 বছৰৰ প্ৰিমিয়াম'),
]
