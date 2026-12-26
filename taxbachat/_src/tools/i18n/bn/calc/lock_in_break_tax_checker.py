"""Bengali page bn/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='লক-ইন ভাঙলে কর',
    title='আগেভাগে বিক্রি বা বন্ধ করেছেন? লক-ইন ভাঙলে কর (Schedule XV), বাংলায়' + " | " + C.SITE_NAME,
    desc='বাড়ি {H} বছরের মধ্যে বিক্রি, পলিসি বন্ধ, SCSS বা ডাকঘরের জমা আগে ভাঙলেন? দেখুন কত কাটতি আয়ে আবার যোগ হয়, বাড়তি কর কত আর নিরাপদ তারিখ কবে।'.format(**_F),
    blurb='বাড়ি, পলিসি বা জমা আগেভাগে ভাঙলেন? দেখুন কতটা আবার করের আওতায় আসে, বাড়তি কর আর নিরাপদ তারিখ।',
    h1='আগেভাগে বিক্রি বা বন্ধ করেছেন? কী আবার করের আওতায় আসে',
    lede='পুরনো ব্যবস্থার কিছু কর-সাশ্রয় শর্ত নিয়ে আসে: খুব তাড়াতাড়ি বাড়ি বিক্রি করলে, পলিসি বন্ধ করলে বা জমা ভাঙলে, নেওয়া কাটতি আয় হয়ে ফিরে আসে। আপনি কী করেছেন বেছে নিন, তারিখ আর টাকার অঙ্ক দিন, আর দেখুন কত আবার যোগ হয়, প্রতিটি ব্যবস্থায় বাড়তি কর, আর কোন তারিখ থেকে এটা নিরাপদ হত।',
    small='কাটতি বা অব্যাহতি সেই কর বছরের আয় হয়ে ফেরে যে বছরে আপনি বিক্রি, বন্ধ বা টাকা তুলেছেন (Schedule XV, অনুচ্ছেদ 4 ও 5; ধারা 82 ও 86)। বাড়তি কর হল সেই বছরে এই অঙ্ক সহ আর ছাড়া আপনার করের তফাত, রিবেট, সারচার্জ আর সেস সমেত।' + " " + SHORT,
    secs=[
        ('হিসাব কীভাবে হয়', [
            'যা ফেরে তা সেই কর বছরের আয় যে বছরে আপনি বিক্রি, বন্ধ বা টাকা তুলেছেন (আয়কর আইন, 2025-এর Schedule XV, অনুচ্ছেদ 4 ও 5)। দখল পাওয়ার কর বছরের শেষ থেকে {H} বছর পূর্ণ হওয়ার আগে বাড়ি বিক্রি করলে, তাতে নেওয়া ধারা 123 (পুরনো 80C)-এর প্রতিটি কাটতি ফেরে।'.format(**_F),
            'জীবন বিমা পলিসি: শুরু থেকে {L} বছরের মধ্যে বন্ধ (একক প্রিমিয়াম) বা {L} বছরের প্রিমিয়াম দেওয়ার আগে। UTI বা LIC Mutual Fund-এর ULIP: {U} বছরের অবদানের আগে। অনুমোদিত eligible issue-এর শেয়ার: {S} বছরের মধ্যে বিক্রি। SCSS বা পাঁচ বছরের ডাকঘর জমা: {D} বছরের আগে তোলা টাকায় কর, আগে কর হওয়া সুদ বাদ দিয়ে। বিমা কোম্পানির পেনশন প্ল্যান (পুরনো 80CCC): যা পাবেন সবেতেই কর।'.format(**_F),
            'ধারা 82 বা 86-এর অব্যাহতিতে কেনা নতুন বাড়ি {G} বছরের মধ্যে বিক্রি: অব্যাহতি মূলধনী লাভ হয়ে ফেরে। বাড়তি কর হল প্রতিটি ব্যবস্থায় এই অঙ্ক সহ আর ছাড়া আপনার করের তফাত।'.format(**_F),
        ]),
        ('যা দেখে নেবেন', [
            'এই কাটতিগুলি শুধু পুরনো ব্যবস্থায় মেলে (ধারা 202(2))। কখনও কাটতি না নিয়ে থাকলে কিছুই ফেরে না। আইন বলে না যে নতুন ব্যবস্থায় এই অঙ্ক বাদ যায়, তাই দুটো ব্যবস্থাই দেখানো হয়েছে।',
            'বিমা কোম্পানির ULIP, Schedule XV-তে জীবন বিমা পলিসি, তাই লেখাটি {L} বছরের নিয়মের দিকেই ইঙ্গিত করে; আপনার বিমা কোম্পানি বা কর পেশাদারের কাছে জেনে নিন।'.format(**_F),
            'বাড়ি বিক্রি করলে গৃহঋণের সুদ ফেরত নেওয়া হয় না। 2026-27-এর আগের কর বছরের জন্য একই নিয়ম আয়কর আইন, 1961-এ ছিল।',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'আপনি কী বিক্রি, বন্ধ বা তুলেছেন',
    'What was it?':
        'সেটা কী ছিল?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'গৃহঋণে কেনা বাড়ি (আসল বা স্ট্যাম্প ডিউটির কাটতি নেওয়া)',
    'Life insurance policy, regular premiums':
        'জীবন বিমা পলিসি, নিয়মিত প্রিমিয়াম',
    'Life insurance policy, single premium':
        'জীবন বিমা পলিসি, একক প্রিমিয়াম',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 প্ল্যান) বা LIC Mutual Fund-এর ULIP',
    'Shares or debentures of an approved eligible issue':
        'অনুমোদিত eligible issue-এর শেয়ার বা ডিবেঞ্চার',
    'Senior Citizens’ Savings Scheme deposit':
        'প্রবীণ নাগরিক সঞ্চয় প্রকল্প (SCSS)-এর জমা',
    'Five-year post office time deposit':
        'পাঁচ বছরের ডাকঘর মেয়াদি জমা',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC বা অন্য বিমা কোম্পানির পেনশন প্ল্যান (পুরনো 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'বাড়ি বিক্রির কর বাঁচাতে কেনা নতুন বাড়ি (ধারা 82)',
    'New house bought to save tax on another sale (section 86)':
        'অন্য বিক্রির কর বাঁচাতে কেনা নতুন বাড়ি (ধারা 86)',
    'Start date':
        'শুরুর তারিখ',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'বাড়ি: যেদিন দখল পেয়েছেন। পলিসি, প্ল্যান বা জমা: যেদিন শুরু হয়েছে। শেয়ার: যেদিন রেজিস্টারে আপনার নাম উঠেছে। নতুন বাড়ি: যেদিন কিনেছেন বা তৈরি শেষ হয়েছে।',
    'Date you sold, stopped or withdrew':
        'বিক্রি, বন্ধ বা তোলার তারিখ',
    'Leave it blank to see what happens if you do it today.':
        'ফাঁকা রাখলে দেখাবে আজ করলে কী হবে।',
    'Years of premiums paid':
        'কত বছরের প্রিমিয়াম দিয়েছেন',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'নিয়মিত প্রিমিয়ামের জীবন বিমা পলিসি বা ULIP: কত বছরের প্রিমিয়াম দিয়েছেন',
    'The money':
        'টাকার অঙ্ক',
    'Deduction or exemption you claimed on it':
        'এর উপর নেওয়া কাটতি বা অব্যাহতি',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'বাড়ি, পলিসি, ULIP বা শেয়ার: বছরগুলিতে ধারা 123 (পুরনো 80C)-এ নেওয়া মোট কাটতি। নতুন বাড়ি: যে মূলধনী লাভে কর দেননি।',
    'Amount you received or withdrew':
        'পাওয়া বা তোলা অঙ্ক',
    'Deposit or pension plan: what you got, interest included':
        'জমা বা পেনশন প্ল্যান: যা পেয়েছেন, সুদ সমেত',
    'Interest already taxed in earlier years':
        'আগের বছরগুলিতে কর হয়ে যাওয়া সুদ',
    'Deposit: interest you showed in earlier returns':
        'জমা: আগের রিটার্নে দেখানো সুদ',
    'Did you claim the deduction on what you put in?':
        'জমা করা টাকায় কি কাটতি নিয়েছিলেন?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'জমা বা পেনশন প্ল্যান: পুরনো ব্যবস্থায় ধারা 123 (পুরনো 80C বা 80CCC)-এর কাটতি',
    'Your other income that year':
        'সেই বছরে আপনার অন্য আয়',
    'What is taxed back':
        'কী আবার করের আওতায় আসে',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'আপনি কী বিক্রি, বন্ধ বা তুলেছেন বেছে নিন, আর তার শুরুর তারিখ দিন।',
    'When each tax saver unlocks':
        'প্রতিটি কর-সাশ্রয় কবে খোলে',
    'SCSS interest and tax':
        'SCSS-এর সুদ আর কর',
    'The rules did not load. Reload the page.':
        'নিয়ম লোড হয়নি। পাতাটি আবার খুলুন।',
    'Enter the start date.':
        'শুরুর তারিখ দিন।',
    'The date you sold, stopped or withdrew is before the start date.':
        'বিক্রি, বন্ধ বা তোলার তারিখ শুরুর তারিখের আগে।',
    'Enter the deduction or exemption you claimed on it.':
        'এর উপর নেওয়া কাটতি বা অব্যাহতি দিন।',
    'Enter the amount you received or withdrew.':
        'পাওয়া বা তোলা অঙ্ক দিন।',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'বিক্রি বা তোলার তারিখ দেওয়া হয়নি, তাই আজকের তারিখ ধরা হয়েছে।',
    'Amount you received':
        'পাওয়া অঙ্ক',
    'Less interest already taxed':
        'বাদ: আগে কর হওয়া সুদ',
    'Deduction or exemption you claimed':
        'নেওয়া কাটতি বা অব্যাহতি',
    'Safe date':
        'নিরাপদ তারিখ',
    'Safe after':
        'নিরাপদ, এর পরে',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'এই প্ল্যানের কোনও নিরাপদ তারিখ নেই: এ থেকে যা পাবেন, সারেন্ডারে বা পেনশন হিসেবে, যে বছরে পাবেন সেই বছরেই কর হয়।',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'কিছুই আবার করের আওতায় আসে না: জমা করা টাকায় আপনি কোনও কাটতি নেননি।',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'কিছুই আবার করের আওতায় আসে না: আগে কর হওয়া সুদ এই অঙ্কের সমান বা বেশি।',
    'Nothing is taxed back: you are past the safe date.':
        'কিছুই আবার করের আওতায় আসে না: আপনি নিরাপদ তারিখ পার করে গেছেন।',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'সুদে প্রতি বছরের মতোই কর হয়; শুধু মেয়াদের আগে তোলায় এভাবে কর হয়।',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'শুধু আসল আর স্ট্যাম্প ডিউটি ও রেজিস্ট্রেশন, যাতে আপনি ধারা 123 (পুরনো 80C)-এ কাটতি নিয়েছেন, ফেরে। গৃহঋণের সুদ ফেরে না।',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'এই নিয়ম UTI আর LIC Mutual Fund-এর প্ল্যানের জন্য লেখা। বিমা কোম্পানির ULIP আইনে জীবন বিমা পলিসি: দেখে নিন আপনার প্ল্যানে কোন নিয়ম খাটে।',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'তিন বছর গোনা হয় সেই দিন থেকে যেদিন সদস্য বা ডিবেঞ্চার-ধারকদের রেজিস্টারে আপনার নাম ওঠে।',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'জমাকারীর মৃত্যুতে নমিনি বা আইনি উত্তরাধিকারী যা পান তাতে এভাবে কর হয় না, শুধু আগে কর না হওয়া সুদ ছাড়া।',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'ধারা 82 অব্যাহতির অঙ্ক নতুন বাড়ির খরচ থেকে বাদ দেয়, তাই তাতে আপনার লাভ ততটা বাড়ে। লোকসানে বিক্রি করলে লোকসান ততটা কমে।',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'আইন এটিকে সেই বছরের আয় ধরে যে বছরে আপনি বিক্রি, বন্ধ বা তুলেছেন। নতুন ব্যবস্থায় এটা বাদ যায় এমন কথা আইনে নেই, তাই দুটো ব্যবস্থাই দেখানো হয়েছে।',
    'Added to your capital gains':
        'আপনার মূলধনী লাভে যোগ হয়েছে',
    'Added back to your income':
        'আপনার আয়ে আবার যোগ হয়েছে',
    'Without it':
        'এটা ছাড়া',
    'With it':
        'এটা সহ',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 বছরের প্রিমিয়াম'),
    (r"^Safe from " + D + r"\.$",
     '$1 থেকে নিরাপদ।'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 বছরের প্রিমিয়াম দেওয়ার পর নিরাপদ। এখনও পর্যন্ত দেওয়া বছর: $2।'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'আপনার মূলধনী লাভে যোগ হয়েছে: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'আপনার আয়ে আবার যোগ হয়েছে: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'কর বছর $1। বাড়তি কর: নতুন ব্যবস্থায় $2, পুরনো ব্যবস্থায় $3।'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'নতুন বাড়িটি আপনি $1 মাস বা তার কম রেখেছেন, তাই লাভ স্বল্পমেয়াদি এবং স্ল্যাব হারে কর হয়।'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'নতুন বাড়িটি আপনি $1 মাসের বেশি রেখেছেন, তাই লাভ দীর্ঘমেয়াদি, $2 হারে কর।'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'ধারা 86(7) অব্যাহতির অঙ্কে নতুন বাড়ি বিক্রির বছরের দীর্ঘমেয়াদি মূলধনী লাভ হিসেবে $1 হারে কর বসায়।'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'কর হিসাব হয়েছে $1-এর হারে; কর বছর $2-এর হার এই সাইটে নেই।'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1-এর আগের কর বছরের জন্য একই নিয়ম আয়কর আইন, $2-এ ছিল।'),
    (r"^Safe date: " + D + r"$",
     'নিরাপদ তারিখ: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'নিরাপদ, এর পরে: $1 বছরের প্রিমিয়াম'),
]
