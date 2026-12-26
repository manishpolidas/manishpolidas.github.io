"""Assamese page as/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='REIT আৰু InvIT পেআউটত কৰ',
    title='REIT আৰু InvIT পেআউট কৰ কেলকুলেটৰ: কৰযোগ্য, ৰেহাইপ্ৰাপ্ত অংশ আৰু নতুন খৰচ, অসমীয়াত' + " | " + C.SITE_NAME,
    desc='REIT বা InvIT ৰ পেআউট সুত, লাভাংশ, ভাড়া আৰু ঘূৰাই দিয়া ধনত ভাগ কৰক: কিহত কৰ, কি ৰেহাইপ্ৰাপ্ত, TDS আৰু প্ৰতিটো ইউনিটৰ নতুন খৰচ চাওক।',
    blurb='REIT বা InvIT ৰ পেআউট ভাগ কৰক: কৰযোগ্য অংশ, ৰেহাইপ্ৰাপ্ত অংশ, TDS আৰু প্ৰতিটো ইউনিটৰ নতুন খৰচ।',
    h1='REIT আৰু InvIT পেআউট: কিহত কৰ লাগে আৰু কিহত নালাগে',
    lede='REIT বা InvIT এ আপোনাক ভাগে ভাগে ধন দিয়ে: সুত, লাভাংশ, ভাড়া আৰু ঋণ ঘূৰাই দিয়া। প্ৰতিটো ভাগে ট্ৰাষ্টত যি প্ৰকৃতিৰ আছিল সেয়াই ৰাখে, সেয়ে কিছুমানত কৰ লাগে আৰু কিছুমানত নালাগে। ট্ৰাষ্টৰ ষ্টেটমেণ্টৰ পৰা ভাগবোৰ লিখক আৰু কৰযোগ্য আৰু ৰেহাইপ্ৰাপ্ত ধন, TDS, অতিৰিক্ত কৰ আৰু প্ৰতিটো ইউনিটৰ নতুন খৰচ চাওক।',
    small='প্ৰতিটো ভাগে ট্ৰাষ্টত যি প্ৰকৃতিৰ আছিল সেয়াই ৰাখে (আয়কৰ আইন, 2025 ৰ ধাৰা 223(1))। কৰযোগ্য ভাগবোৰ অন্য উৎসৰ আয়, আপোনাৰ স্লেবৰ হাৰত; অতিৰিক্ত কৰ মানে সেইবোৰৰ সৈতে আৰু অবিহনে বছৰটোৰ কৰৰ পাৰ্থক্য, উপকৰ সহ। নিবাসীৰ বাবে, 2026-27 ৰ হাৰত।' + " " + SHORT,
    secs=[
        ('হিচাপ কেনেকৈ কৰা হয়', [
            'পেআউটৰ প্ৰতিটো ভাগে ট্ৰাষ্টত যি প্ৰকৃতিৰ আছিল সেয়াই ৰাখে (আয়কৰ আইন, 2025 ৰ ধাৰা 223(1))। ট্ৰাষ্টে নিজৰ প্ৰকল্প কোম্পানীৰ পৰা পোৱা সুত, REIT এ পোনপটীয়াকৈ নিজৰ সম্পত্তিৰ পৰা পোৱা ভাড়া, আৰু ধাৰা 200 ৰ কম হাৰ বাছি লোৱা কোম্পানীৰ লাভাংশ আপোনাৰ স্লেবৰ হাৰত কৰযোগ্য। বাকীখিনি ৰেহাইপ্ৰাপ্ত (Schedule V, Sl. 5)।',
            "ঋণ বা মূলধন ঘূৰাই দিয়া প্ৰথমতে আয় নহয়: সেয়া প্ৰতিটো ইউনিটত আপোনাৰ খৰচৰ পৰা কটা যায় (ধাৰা 72(4))। জাৰি হোৱাৰ পৰা এটা ইউনিটত ঘূৰাই দিয়া ধন ইয়াৰ ইছ্যু মূল্য পাৰ হ'লে ওপৰৰ অংশ কৰযোগ্য: ধাৰা 92(2)(k) ৰ নিৰ্দিষ্ট ধন A − B − C।",
            'ট্ৰাষ্টে নিবাসীৰ সুত, ভাড়া আৰু কৰযোগ্য লাভাংশত {T}% TDS কাটে (ধাৰা 393(1), Table Sl. 4(ii))। অতিৰিক্ত কৰ মানে কৰযোগ্য ভাগবোৰৰ সৈতে আৰু অবিহনে বছৰটোৰ আপোনাৰ কৰৰ পাৰ্থক্য।'.format(**_F),
        ]),
        ('এইবোৰ চাই লওক', [
            'ট্ৰাষ্টৰ ষ্টেটমেণ্ট (Form 77) বা আপোনাৰ AIS ৰ ভাগ ব্যৱহাৰ কৰক; এই পৃষ্ঠাই তাত কেৱল নিয়ম লগায়। জাৰি হোৱাৰ পৰা প্ৰতিটো ইউনিটত ঘূৰাই দিয়া ধন নাজানিলে ট্ৰাষ্টক সোধক।',
            "যি ঘূৰাই দিয়া ধনত কৰ লগা নাই সেয়া আপোনাৰ খৰচতকৈ বেছি হ'লে এই পৃষ্ঠাই শূন্য দেখুৱায়; বাকীখিনিৰ কি হয় ইয়াত থিৰ কৰা হোৱা নাই। এই পৃষ্ঠা নিবাসীৰ বাবে; অনাবাসীৰ বাবে অন্য হাৰ।",
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'এই বছৰৰ পেআউট, আপোনাৰ সকলো ইউনিটত',
    'Interest':
        'সুত',
    'From the trust’s statement (Form 77) or your AIS':
        'ট্ৰাষ্টৰ ষ্টেটমেণ্ট (Form 77) বা আপোনাৰ AIS ৰ পৰা',
    'Dividend':
        'লাভাংশ (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'লাভাংশ দিয়া কোম্পানীয়ে ধাৰা 200 ৰ কম কৰৰ হাৰ বাছি লৈছে নেকি?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'লাভাংশ কৰযোগ্য নে ৰেহাইপ্ৰাপ্ত, সেয়া ট্ৰাষ্টৰ ষ্টেটমেণ্টত লিখা থাকে',
    'Rent':
        'ভাড়া',
    'REIT only: rent from property the trust owns directly':
        'কেৱল REIT: ট্ৰাষ্টৰ পোনপটীয়াকৈ নিজৰ সম্পত্তিৰ ভাড়া',
    'Other income, exempt':
        'অন্য আয়, ৰেহাইপ্ৰাপ্ত',
    'Income the trust has already paid tax on':
        'যি আয়ত ট্ৰাষ্টে আগতেই কৰ দিছে',
    'Repayment of debt or capital':
        'ঋণ বা মূলধন ঘূৰাই দিয়া',
    'Also called return of capital or capital reduction':
        'ইয়াক মূলধন ঘূৰাই দিয়া (return of capital) বা মূলধন হ্ৰাস বুলিও কোৱা হয়',
    'Your units':
        'আপোনাৰ ইউনিট',
    'Number of units':
        'ইউনিটৰ সংখ্যা',
    'Issue price per unit':
        'প্ৰতিটো ইউনিটৰ ইছ্যু মূল্য',
    'The price at which the trust first issued the unit (in the offer document)':
        'যি মূল্যত ট্ৰাষ্টে প্ৰথমে ইউনিটটো জাৰি কৰিছিল (অফাৰ নথিত)',
    'Repaid per unit in earlier years':
        'আগৰ বছৰবোৰত প্ৰতিটো ইউনিটত ঘূৰাই দিয়া ধন',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'জাৰি হোৱাৰ পৰা প্ৰতিটো ইউনিটত ঋণ বা মূলধন ঘূৰাই দিয়া ধন, আপোনাক বা আগৰ ধাৰকসকলক',
    'Taxed per unit in earlier years':
        'আগৰ বছৰবোৰত প্ৰতিটো ইউনিটত কৰ লগা ধন',
    'Specified sum on each unit already taxed in an earlier year':
        'প্ৰতিটো ইউনিটৰ নিৰ্দিষ্ট ধন (specified sum) যাৰ ওপৰত আগৰ বছৰত কৰ লাগি গৈছে',
    'Your cost per unit now':
        'এতিয়া প্ৰতিটো ইউনিটত আপোনাৰ খৰচ',
    'What you paid, less repayments already taken off it':
        'আপুনি যি দিছিল, আগতে কটা ঘূৰাই দিয়া ধন বাদ দি',
    'Your other income':
        'আপোনাৰ অন্য আয়',
    'Other income for the year, after deductions':
        'বছৰৰ অন্য আয়, কৰ্তনৰ পিছত',
    'Salary after the standard deduction, interest and the rest':
        'ষ্টেণ্ডাৰ্ড ডিডাকচনৰ পিছৰ দৰমহা, সুত আৰু বাকী',
    'Your payout, part by part':
        'আপোনাৰ পেআউট, ভাগে ভাগে',
    'Enter the parts of your payout from the trust’s statement.':
        'ট্ৰাষ্টৰ ষ্টেটমেণ্টৰ পৰা আপোনাৰ পেআউটৰ ভাগবোৰ লিখক।',
    'Tax on dividends from companies':
        'কোম্পানীৰ লাভাংশত কৰ',
    'Short-term or long-term gain when you sell':
        'বিক্ৰী কৰোঁতে লাভ চুটি ম্যাদী নে দীঘলীয়া ম্যাদী',
    'The rules did not load. Reload the page.':
        "নিয়মবোৰ লোড নহ'ল। পৃষ্ঠাটো আকৌ খোলক।",
    'The amount can’t be below zero.':
        "ধন শূন্যতকৈ কম হ'ব নোৱাৰে।",
    'Enter the number of units you hold.':
        'আপোনাৰ কিমানটা ইউনিট আছে লিখক।',
    'Enter the issue price per unit.':
        'প্ৰতিটো ইউনিটৰ ইছ্যু মূল্য লিখক।',
    'Dividend, taxable':
        'লাভাংশ, কৰযোগ্য',
    'Dividend, exempt':
        'লাভাংশ, ৰেহাইপ্ৰাপ্ত',
    'Repayment taxed as specified sum':
        'নিৰ্দিষ্ট ধন (specified sum) হিচাপে কৰযোগ্য ঘূৰাই দিয়া ধন',
    'Repayment that cuts your cost':
        'আপোনাৰ খৰচ কমোৱা ঘূৰাই দিয়া ধন',
    'Taxable in your hands':
        'আপোনাৰ হাতত কৰযোগ্য',
    'Exempt':
        'ৰেহাইপ্ৰাপ্ত',
    'TDS by the trust':
        'ট্ৰাষ্টে কটা TDS',
    'Extra tax, new regime':
        'অতিৰিক্ত কৰ, নতুন ব্যৱস্থা',
    'Extra tax, old regime':
        'অতিৰিক্ত কৰ, পুৰণি ব্যৱস্থা',
    'Repaid per unit, earlier years and this year (A)':
        'প্ৰতিটো ইউনিটত ঘূৰাই দিয়া ধন, আগৰ বছৰ আৰু এই বছৰ (A)',
    'Issue price per unit (B)':
        'প্ৰতিটো ইউনিটৰ ইছ্যু মূল্য (B)',
    'Taxed per unit in earlier years (C)':
        'আগৰ বছৰবোৰত প্ৰতিটো ইউনিটত কৰ লগা ধন (C)',
    'Specified sum per unit (A − B − C)':
        'প্ৰতিটো ইউনিটৰ নিৰ্দিষ্ট ধন (A − B − C)',
    'Cost per unit, before':
        'প্ৰতিটো ইউনিটৰ খৰচ, আগতে',
    'Cost per unit, after':
        'প্ৰতিটো ইউনিটৰ খৰচ, পিছত',
    'Tax for the year':
        'বছৰটোৰ কৰ',
    'Without the payout':
        'পেআউট অবিহনে',
    'With the payout':
        'পেআউটৰ সৈতে',
    'Extra tax':
        'অতিৰিক্ত কৰ',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'যি ঘূৰাই দিয়া ধনত কৰ লগা নাই সেয়া আপোনাৰ খৰচতকৈ বেছি, সেয়ে নতুন খৰচ শূন্য দেখুওৱা হৈছে। বাকীখিনিৰ কি হয়, সেয়া এই চাইটত থিৰ কৰা হোৱা নাই।',
    'Enter your cost per unit to see the new cost.':
        'নতুন খৰচ চাবলৈ প্ৰতিটো ইউনিটত আপোনাৰ খৰচ লিখক।',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'কোম্পানীয়ে ধাৰা 200 বাছি লোৱা নাই, সেয়ে লাভাংশ ৰেহাইপ্ৰাপ্ত। ইয়াত TDS কটা নহয়।',
    'The dividend is taxed because the company chose section 200.':
        'কোম্পানীয়ে ধাৰা 200 বাছি লৈছে, সেয়ে লাভাংশত কৰ লাগে।',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'প্ৰতিটো ইউনিটত ঘূৰাই দিয়া ধন এতিয়াও ইয়াৰ ইছ্যু মূল্যৰ ভিতৰত, সেয়ে এই বছৰৰ ঘূৰাই দিয়া ধনত কৰ নালাগে। বৰঞ্চ সেয়া আপোনাৰ খৰচৰ পৰা কটা যায়।',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'প্ৰতিটো ইউনিটত ঘূৰাই দিয়া ধন ইয়াৰ ইছ্যু মূল্য পাৰ হৈ গৈছে। তাৰ ওপৰৰ অংশ অন্য উৎসৰ আয় হিচাপে কৰযোগ্য (ধাৰা 92(2)(k)); আইনৰ TDS তালিকাত ইয়াৰ কোনো শাৰী নাই।',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'আপোনাৰ হাতত কৰযোগ্য: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'ৰেহাইপ্ৰাপ্ত: $1। আপোনাৰ খৰচ কমে: $2।'),
    (r"^Exempt: " + A + r"\.$",
     'ৰেহাইপ্ৰাপ্ত: $1।'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'সুত, ভাড়া আৰু কৰযোগ্য লাভাংশত $1 TDS (ধাৰা 393(1), Table Sl. 4(ii)), নিবাসীৰ বাবে। আপোনাৰ ৰিটাৰ্নত ইয়াক দাবী কৰক।'),
]
