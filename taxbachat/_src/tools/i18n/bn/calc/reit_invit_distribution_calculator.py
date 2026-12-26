"""Bengali page bn/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reit_invit.py (the form and the page; the TDS rate of section 393(1), Table Sl. 4(ii),
in RULES, read here too), static/t/reit-invit.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.reit_invit import RULES

# The TDS rate, from the English page's data (section 393(1), Table Sl. 4(ii) of the Income-tax Act, 2025).
_F = dict(T=RULES["tds"])

PAGE = dict(
    name='REIT ও InvIT পেআউটে কর',
    title='REIT ও InvIT পেআউট কর ক্যালকুলেটর: করযোগ্য, ছাড়প্রাপ্ত অংশ ও নতুন খরচ, বাংলায়' + " | " + C.SITE_NAME,
    desc='REIT বা InvIT-এর পেআউটকে সুদ, ডিভিডেন্ড, ভাড়া ও ফেরতে ভাগ করুন: দেখুন কীসে কর, কী ছাড়প্রাপ্ত, TDS ও প্রতি ইউনিটের নতুন খরচ।',
    blurb='REIT বা InvIT-এর পেআউট ভাগ করুন: করযোগ্য অংশ, ছাড়প্রাপ্ত অংশ, TDS ও প্রতি ইউনিটের নতুন খরচ।',
    h1='REIT ও InvIT পেআউট: কীসে কর লাগে আর কীসে লাগে না',
    lede='REIT বা InvIT আপনাকে ভাগে ভাগে টাকা দেয়: সুদ, ডিভিডেন্ড, ভাড়া আর ঋণ ফেরত। প্রতিটি ভাগ ট্রাস্টে যে প্রকৃতির ছিল সেটাই রাখে, তাই কিছুতে কর লাগে আর কিছুতে লাগে না। ট্রাস্টের স্টেটমেন্ট থেকে ভাগগুলো লিখুন আর দেখুন করযোগ্য ও ছাড়প্রাপ্ত অঙ্ক, TDS, বাড়তি কর আর প্রতি ইউনিটের নতুন খরচ।',
    small='প্রতিটি ভাগ ট্রাস্টে যে প্রকৃতির ছিল সেটাই রাখে (আয়কর আইন, 2025-এর ধারা 223(1))। করযোগ্য ভাগগুলো অন্যান্য উৎস থেকে আয়, আপনার স্ল্যাব হারে; বাড়তি কর হলো এগুলো সহ ও ছাড়া বছরের করের তফাত, সেস সহ। বাসিন্দার জন্য, 2026-27-এর হারে।' + " " + SHORT,
    secs=[
        ('হিসাব কীভাবে হয়', [
            'পেআউটের প্রতিটি ভাগ ট্রাস্টে যে প্রকৃতির ছিল সেটাই রাখে (আয়কর আইন, 2025-এর ধারা 223(1))। ট্রাস্টের প্রজেক্ট কোম্পানিগুলো থেকে পাওয়া সুদ, REIT-এর সরাসরি নিজের সম্পত্তির ভাড়া, আর ধারা 200-এর কম হার বেছে নেওয়া কোম্পানির ডিভিডেন্ড আপনার স্ল্যাব হারে করযোগ্য। বাকিটা ছাড়প্রাপ্ত (Schedule V, Sl. 5)।',
            'ঋণ বা মূলধন ফেরত শুরুতে আয় নয়: তা প্রতি ইউনিটে আপনার খরচ থেকে বাদ যায় (ধারা 72(4))। ইস্যুর পর থেকে একটি ইউনিটে মোট ফেরত তার ইস্যু দাম পেরোলে ওপরের অংশ করযোগ্য: ধারা 92(2)(k)-এর নির্দিষ্ট অঙ্ক A − B − C।',
            'ট্রাস্ট বাসিন্দার সুদ, ভাড়া ও করযোগ্য ডিভিডেন্ডে {T}% TDS কাটে (ধারা 393(1), Table Sl. 4(ii))। বাড়তি কর হলো করযোগ্য ভাগগুলো সহ ও ছাড়া বছরের আপনার করের তফাত।'.format(**_F),
        ]),
        ('যা দেখে নেবেন', [
            'ট্রাস্টের স্টেটমেন্ট (Form 77) বা আপনার AIS-এর ভাগ ব্যবহার করুন; এই পেজ শুধু তাতে নিয়ম লাগায়। ইস্যুর পর থেকে প্রতি ইউনিটে ফেরত জানা না থাকলে ট্রাস্টকে জিজ্ঞেস করুন।',
            'যে ফেরতে কর লাগেনি তা আপনার খরচের চেয়ে বেশি হলে এই পেজ শূন্য দেখায়; বাকিটার কী হয়, তা এখানে ঠিক করা নেই। এই পেজ বাসিন্দাদের জন্য; অনাবাসীর ক্ষেত্রে অন্য হার।',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'এই বছরের পেআউট, আপনার সব ইউনিট মিলিয়ে',
    'Interest':
        'সুদ',
    'From the trust’s statement (Form 77) or your AIS':
        'ট্রাস্টের স্টেটমেন্ট (Form 77) বা আপনার AIS থেকে',
    'Dividend':
        'ডিভিডেন্ড',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'ডিভিডেন্ড দেওয়া কোম্পানি কি ধারা 200-এর কম করের হার বেছে নিয়েছে?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'ডিভিডেন্ড করযোগ্য না ছাড়প্রাপ্ত, তা ট্রাস্টের স্টেটমেন্টে লেখা থাকে',
    'Rent':
        'ভাড়া',
    'REIT only: rent from property the trust owns directly':
        'শুধু REIT: ট্রাস্টের সরাসরি নিজের সম্পত্তির ভাড়া',
    'Other income, exempt':
        'অন্য আয়, ছাড়প্রাপ্ত',
    'Income the trust has already paid tax on':
        'যে আয়ে ট্রাস্ট আগেই কর দিয়েছে',
    'Repayment of debt or capital':
        'ঋণ বা মূলধন ফেরত',
    'Also called return of capital or capital reduction':
        'একে মূলধন ফেরত (return of capital) বা মূলধন হ্রাসও বলে',
    'Your units':
        'আপনার ইউনিট',
    'Number of units':
        'ইউনিটের সংখ্যা',
    'Issue price per unit':
        'প্রতি ইউনিটের ইস্যু দাম',
    'The price at which the trust first issued the unit (in the offer document)':
        'যে দামে ট্রাস্ট প্রথম ইউনিটটি ইস্যু করেছিল (অফার ডকুমেন্টে)',
    'Repaid per unit in earlier years':
        'আগের বছরগুলোতে প্রতি ইউনিটে ফেরত',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'ইস্যুর পর থেকে প্রতি ইউনিটে ঋণ বা মূলধন ফেরত, আপনাকে বা আগের ধারকদের',
    'Taxed per unit in earlier years':
        'আগের বছরগুলোতে প্রতি ইউনিটে কর লাগা অঙ্ক',
    'Specified sum on each unit already taxed in an earlier year':
        'প্রতি ইউনিটের নির্দিষ্ট অঙ্ক (specified sum) যাতে আগের কোনো বছরে কর লেগেছে',
    'Your cost per unit now':
        'এখন প্রতি ইউনিটে আপনার খরচ',
    'What you paid, less repayments already taken off it':
        'আপনি যা দিয়েছেন, তা থেকে আগে বাদ যাওয়া ফেরত বাদে',
    'Your other income':
        'আপনার অন্য আয়',
    'Other income for the year, after deductions':
        'বছরের অন্য আয়, ছাড়ের পরে',
    'Salary after the standard deduction, interest and the rest':
        'স্ট্যান্ডার্ড ডিডাকশনের পরের বেতন, সুদ ও বাকি সব',
    'Your payout, part by part':
        'আপনার পেআউট, ভাগে ভাগে',
    'Enter the parts of your payout from the trust’s statement.':
        'ট্রাস্টের স্টেটমেন্ট থেকে আপনার পেআউটের ভাগগুলো লিখুন।',
    'Tax on dividends from companies':
        'কোম্পানির ডিভিডেন্ডে কর',
    'Short-term or long-term gain when you sell':
        'বিক্রির লাভ স্বল্পমেয়াদি না দীর্ঘমেয়াদি',
    'The rules did not load. Reload the page.':
        'নিয়মগুলো লোড হয়নি। পেজটি আবার খুলুন।',
    'The amount can’t be below zero.':
        'অঙ্ক শূন্যের কম হতে পারে না।',
    'Enter the number of units you hold.':
        'আপনার কতগুলো ইউনিট আছে লিখুন।',
    'Enter the issue price per unit.':
        'প্রতি ইউনিটের ইস্যু দাম লিখুন।',
    'Dividend, taxable':
        'ডিভিডেন্ড, করযোগ্য',
    'Dividend, exempt':
        'ডিভিডেন্ড, ছাড়প্রাপ্ত',
    'Repayment taxed as specified sum':
        'নির্দিষ্ট অঙ্ক (specified sum) হিসেবে করযোগ্য ফেরত',
    'Repayment that cuts your cost':
        'যে ফেরত আপনার খরচ কমায়',
    'Taxable in your hands':
        'আপনার হাতে করযোগ্য',
    'Exempt':
        'ছাড়প্রাপ্ত',
    'TDS by the trust':
        'ট্রাস্টের কাটা TDS',
    'Extra tax, new regime':
        'বাড়তি কর, নতুন ব্যবস্থা',
    'Extra tax, old regime':
        'বাড়তি কর, পুরনো ব্যবস্থা',
    'Repaid per unit, earlier years and this year (A)':
        'প্রতি ইউনিটে ফেরত, আগের বছর ও এই বছর (A)',
    'Issue price per unit (B)':
        'প্রতি ইউনিটের ইস্যু দাম (B)',
    'Taxed per unit in earlier years (C)':
        'আগের বছরগুলোতে প্রতি ইউনিটে কর লাগা অঙ্ক (C)',
    'Specified sum per unit (A − B − C)':
        'প্রতি ইউনিটের নির্দিষ্ট অঙ্ক (A − B − C)',
    'Cost per unit, before':
        'প্রতি ইউনিটের খরচ, আগে',
    'Cost per unit, after':
        'প্রতি ইউনিটের খরচ, পরে',
    'Tax for the year':
        'বছরের কর',
    'Without the payout':
        'পেআউট ছাড়া',
    'With the payout':
        'পেআউট সহ',
    'Extra tax':
        'বাড়তি কর',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'যে ফেরতে কর লাগেনি তা আপনার খরচের চেয়ে বেশি, তাই নতুন খরচ শূন্য দেখানো হয়েছে। বাকিটার কী হয়, তা এই সাইটে ঠিক করা নেই।',
    'Enter your cost per unit to see the new cost.':
        'নতুন খরচ দেখতে প্রতি ইউনিটে আপনার খরচ লিখুন।',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'ডিভিডেন্ড ছাড়প্রাপ্ত, কারণ কোম্পানি ধারা 200 বেছে নেয়নি। এতে TDS কাটা হয় না।',
    'The dividend is taxed because the company chose section 200.':
        'ডিভিডেন্ডে কর লাগে, কারণ কোম্পানি ধারা 200 বেছে নিয়েছে।',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'প্রতি ইউনিটে ফেরত এখনও তার ইস্যু দামের মধ্যে, তাই এই বছরের ফেরতে কর লাগে না। বদলে তা আপনার খরচ থেকে বাদ যায়।',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'প্রতি ইউনিটে ফেরত তার ইস্যু দাম পেরিয়ে গেছে। তার ওপরের অংশ অন্যান্য উৎস থেকে আয় হিসেবে করযোগ্য (ধারা 92(2)(k)); আইনের TDS তালিকায় এর কোনো সারি নেই।',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'আপনার হাতে করযোগ্য: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'ছাড়প্রাপ্ত: $1। আপনার খরচ কমে: $2।'),
    (r"^Exempt: " + A + r"\.$",
     'ছাড়প্রাপ্ত: $1।'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'সুদ, ভাড়া ও করযোগ্য ডিভিডেন্ডে $1 TDS (ধারা 393(1), Table Sl. 4(ii)), বাসিন্দার জন্য। রিটার্নে এটি দাবি করুন।'),
]
