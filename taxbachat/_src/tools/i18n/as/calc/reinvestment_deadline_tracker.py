"""Assamese page as/reinvestment-deadline-tracker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reinvest_deadline.py (the form and the page), static/t/reinvest-deadline.js (the results).
Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import D, EM, EM2

PAGE = dict(
    name='পুনৰ বিনিয়োগৰ শেষ তাৰিখ',
    title='পুনৰ বিনিয়োগৰ শেষ তাৰিখ: ধাৰা 82, 85, 86, অসমীয়াত' + " | " + C.SITE_NAME,
    desc='ঘৰ, মাটি বা শ্বেয়াৰ বিক্ৰীৰ পিছত নতুন ঘৰ কিনা বা সজা, ধাৰা 85ৰ বণ্ড কিনা আৰু কেপিটেল গেইনছ একাউণ্টত জমা কৰাৰ শেষ তাৰিখ, কেলেণ্ডাৰ ফাইলৰ সৈতে।',
    blurb='বিক্ৰীৰ পিছত ঘৰ কিনা বা সজা, বণ্ড আৰু কেপিটেল গেইনছ একাউণ্টৰ শেষ তাৰিখ।',
    h1='দীৰ্ঘম্যাদী লাভ পুনৰ বিনিয়োগৰ শেষ তাৰিখ',
    lede='বিক্ৰীৰ তাৰিখ আৰু এতিয়ালৈকে কি কৰিলে দিয়ক। প্ৰতিটো শেষ তাৰিখ, কোনবোৰ পালন কৰিলে, নতুন ঘৰ বা বণ্ড কিমান দিন ৰাখিব লাগে, জমা ব্যৱহাৰ নহ’লে কিমান কৰ, আৰু এটা কেলেণ্ডাৰ ফাইল দেখিব।',
    small='দীৰ্ঘম্যাদী লাভ থকা ব্যক্তি বা HUFৰ বাবে। তাৰিখবোৰ আপুনি দিয়া বিক্ৰীৰ তাৰিখৰ পৰা গণা হয়। ই কেৱল তাৰিখ চায়: ৰেহাইৰ পৰিমাণ কেপিটেল গেইনছ ৰেহাই কেলকুলেটৰত (ইংৰাজী পৃষ্ঠা) হিচাপ কৰা হয়। ' + SHORT,
    empty='আপোনাৰ শেষ তাৰিখবোৰ চাবলৈ বিক্ৰীৰ তাৰিখ দিয়ক।',
    secs=[
        ('শেষ তাৰিখবোৰ', [
            '<b>ঘৰ কিনক:</b> বিক্ৰীৰ এবছৰ আগৰ পৰা দুবছৰ পিছলৈকে। <b>ঘৰ সাজক:</b> বিক্ৰীৰ পিছত তিনি বছৰৰ ভিতৰত (ধাৰা 82, পুৰণি 54; ধাৰা 86, পুৰণি 54F)।',
            '<b>ধাৰা 85 (পুৰণি 54EC)ৰ বণ্ড:</b> মাটি বা অট্টালিকা বিক্ৰীৰ ছমাহৰ ভিতৰত। কেপিটেল গেইনছ একাউণ্টত জমাই এই ম্যাদ নবঢ়ায়।',
            '<b>কেপিটেল গেইনছ একাউণ্ট আঁচনি:</b> ৰিটাৰ্ণ দাখিললৈকে ঘৰত খৰচ নোহোৱা ধন ৰিটাৰ্ণ দাখিলৰ আগতে আৰু তাৰ শেষ তাৰিখৰ ভিতৰত ইয়াত জমা কৰক, আৰু জমাৰ প্ৰমাণ ৰিটাৰ্ণৰ সৈতে দিয়ক (ধাৰা 82(2), 86(2))।',
            '<b>ৰাখক:</b> নতুন ঘৰ তিনি বছৰ, বণ্ড পাঁচ বছৰ। বণ্ডৰ বিপৰীতে ঋণ লোৱাও বিক্ৰী বুলি ধৰা হয় (ধাৰা 85(4))।',
        ]),
        ('ভৰসা কৰাৰ আগতে', [
            'বিক্ৰীৰ এবছৰ পিছত মানে পিছৰ বছৰৰ একেটা তাৰিখ; য’ত সেই তাৰিখ নাই, তাত মাহৰ শেষ দিন দেখুওৱা হয়। শেষ তাৰিখৰ বহু আগতেই কাম কৰক।',
            'ব্যৱহাৰ নোহোৱা জমাৰ ওপৰত সেই কৰ বছৰত কৰ লাগে যিটোত বিক্ৰীৰ তিনি বছৰ পূৰ হয়: ঘৰ বিক্ৰী হ’লে বাকী ধনৰ ওপৰত, আন সম্পত্তিত সেই ধনে লাভৰ যিমান অংশ বুজায় তাৰ ওপৰত (ধাৰা 82(4), 86(4))। আনুমানিক হিচাপ এই বছৰৰ নতুন ব্যৱস্থাৰ হাৰত।',
            'ধাৰা 86: বিক্ৰীৰ দিনা নতুন ঘৰৰ বাহিৰে এটাতকৈ বেছি ঘৰ থাকিব নালাগে; দুবছৰৰ ভিতৰত আন এটা ঘৰ কিনিলে বা তিনি বছৰৰ ভিতৰত সাজিলে লাভত পুনৰ কৰ লাগে।',
            'আপোনাৰ তাৰিখবোৰ এই ব্ৰাউজাৰতে থাকে; কেলেণ্ডাৰ ফাইল এই ডিভাইচতে তৈয়াৰ হয়।',
        ]),
    ])

W = {}

E = {
    'The sale':
        'বিক্ৰী',
    'What you sold':
        'আপুনি কি বিক্ৰী কৰিলে',
    'A residential house':
        'বসবাসৰ ঘৰ',
    'Land or a building, not a house':
        'মাটি বা অট্টালিকা, যিটো ঘৰ নহয়',
    'Shares, gold or another long-term asset':
        'শ্বেয়াৰ, সোণ বা আন দীৰ্ঘম্যাদী সম্পত্তি',
    'Date of the sale':
        'বিক্ৰীৰ তাৰিখ',
    'The day the sale was registered':
        'যিদিনা বিক্ৰীৰ পঞ্জীয়ন হ’ল',
    'Long-term capital gain':
        'দীৰ্ঘম্যাদী মূলধনী লাভ',
    'Optional. For the tax on an unused deposit':
        'ঐচ্ছিক। ব্যৱহাৰ নোহোৱা জমাৰ ওপৰত কৰৰ বাবে',
    'Net sale price':
        'নিকা বিক্ৰী মূল্য',
    'The price less selling costs. Not needed for a house':
        'দামৰ পৰা বিক্ৰীৰ খৰচ বাদ দি। ঘৰৰ বাবে নালাগে',
    'What you have done':
        'আপুনি এতিয়ালৈকে কি কৰিলে',
    'New house bought on':
        'নতুন ঘৰ কিনিলে',
    'Leave dates blank if not done yet':
        'যিটো এতিয়াও কৰা নাই, তাৰ তাৰিখ খালী ৰাখক',
    'New house built by':
        'নতুন ঘৰ সাজি শেষ',
    'The day construction finished':
        'যিদিনা নিৰ্মাণ শেষ হ’ল',
    'Section 85 bonds bought on':
        'ধাৰা 85ৰ বণ্ড কিনিলে',
    'Land or building sales only':
        'কেৱল মাটি বা অট্টালিকা বিক্ৰীত',
    'Capital Gains Account Scheme':
        'কেপিটেল গেইনছ একাউণ্ট আঁচনি',
    'Your return’s due date':
        'আপোনাৰ ৰিটাৰ্ণৰ শেষ তাৰিখ',
    'Return filed on':
        'ৰিটাৰ্ণ দাখিল কৰিলে',
    'Amount deposited':
        'জমা কৰা ধন',
    'Deposited on':
        'জমাৰ তাৰিখ',
    'Spent from it so far':
        'তাৰ পৰা এতিয়ালৈকে খৰচ',
    'If you sold the new house or the bonds':
        'যদি আপুনি নতুন ঘৰ বা বণ্ড বিক্ৰী কৰিছে',
    'New house sold on':
        'নতুন ঘৰ বিক্ৰী কৰিলে',
    'Bonds sold, redeemed or pledged on':
        'বণ্ড বিক্ৰী, ভঙা বা বন্ধক দিয়া হ’ল',
    'Other income in the year the deposit runs out':
        'যি বছৰত জমাৰ ম্যাদ শেষ হয়, সেই বছৰৰ আন আয়',
    'For the tax estimate':
        'কৰৰ আনুমানিক হিচাপৰ বাবে',
    'Work out how much is exempt':
        'কিমান ৰেহাই পায় চাওক',
    'What you keep from the sale':
        'বিক্ৰীৰ পৰা আপোনাৰ হাতত কিমান থাকে',
    'Your last dates':
        'আপোনাৰ শেষ তাৰিখবোৰ',
    'Buy a new house (from a year before the sale)':
        'নতুন ঘৰ কিনক (বিক্ৰীৰ এবছৰ আগৰ পৰা)',
    'Build a new house':
        'নতুন ঘৰ সাজক',
    'Buy section 85 bonds (old 54EC)':
        'ধাৰা 85ৰ বণ্ড কিনক (পুৰণি 54EC)',
    'Deposit in the Capital Gains Account Scheme':
        'কেপিটেল গেইনছ একাউণ্ট আঁচনিত জমা কৰক',
    'Use the deposit to buy a house':
        'জমা ধনেৰে ঘৰ কিনক',
    'Use the deposit to build a house':
        'জমা ধনেৰে ঘৰ সাজক',
    'Keep the new house until':
        'নতুন ঘৰ এই তাৰিখলৈ ৰাখক',
    'Keep the bonds until':
        'বণ্ড এই তাৰিখলৈ ৰাখক',
    'Don’t buy another house before':
        'এই তাৰিখৰ আগতে আন এটা ঘৰ নিকিনিব',
    'Don’t build another house before':
        'এই তাৰিখৰ আগতে আন এটা ঘৰ নাসাজিব',
    'Done in time':
        'সময়মতে হ’ল',
    'Too early: doesn’t count':
        'বহুত আগতে: গণ্য নহয়',
    'Too late: doesn’t count':
        'বহুত পলমকৈ: গণ্য নহয়',
    'Missed':
        'সময় পাৰ হ’ল',
    'Last day today':
        'আজি শেষ দিন',
    'Not used':
        'ব্যৱহাৰ হোৱা নাই',
    'Used in full':
        'সম্পূৰ্ণ ব্যৱহাৰ হ’ল',
    'Lock-in over':
        'লক-ইন শেষ',
    'Sold too soon: the exempt gain is taxed':
        'বহুত সোনকালে বিক্ৰী: ৰেহাই পোৱা লাভত কৰ লাগিব',
    'Period over':
        'ম্যাদ শেষ',
    'Enter the date of the sale to start.':
        'আৰম্ভ কৰিবলৈ বিক্ৰীৰ তাৰিখ দিয়ক।',
    'No reinvestment dates still open':
        'পুনৰ বিনিয়োগৰ কোনো তাৰিখ আৰু খোলা নাই',
    'The table shows what was done in time and what was missed.':
        'কি সময়মতে হ’ল আৰু কি বাদ পৰিল, তালিকাত চাওক।',
    'What to do':
        'কি কৰিব লাগে',
    'Last date':
        'শেষ তাৰিখ',
    'Your date':
        'আপোনাৰ তাৰিখ',
    'Status':
        'অৱস্থা',
    'You sold the new house within three years. The exempt gain comes off its cost (to nil if the gain was more), so it is taxed in the gain on this sale (section 82(1)).':
        'আপুনি নতুন ঘৰ তিনি বছৰৰ ভিতৰত বিক্ৰী কৰিলে। ৰেহাই পোৱা লাভ তাৰ খৰচৰ পৰা কটা যায় (লাভ বেছি হ’লে খৰচ শূন্য), সেয়ে এই বিক্ৰীৰ লাভত তাৰ ওপৰত কৰ লাগে (ধাৰা 82(1))।',
    'You sold the new house within three years. The gain left untaxed on the old sale is taxed as long-term capital gain in the year of this sale (section 86(7)).':
        'আপুনি নতুন ঘৰ তিনি বছৰৰ ভিতৰত বিক্ৰী কৰিলে। পুৰণি বিক্ৰীৰ যি লাভত কৰ লগা নাছিল, এই বিক্ৰীৰ বছৰত সেয়া দীৰ্ঘম্যাদী মূলধনী লাভ হিচাপে কৰযোগ্য (ধাৰা 86(7))।',
    'You sold, redeemed or borrowed against the bonds within five years. The gain left untaxed is taxed as long-term capital gain in that year (section 85(3) and (4)).':
        'আপুনি পাঁচ বছৰৰ ভিতৰত বণ্ড বিক্ৰী কৰিলে, ভাঙিলে বা তাৰ বিপৰীতে ঋণ ল’লে। যি লাভত কৰ লগা নাছিল, সেই বছৰত সেয়া দীৰ্ঘম্যাদী মূলধনী লাভ হিচাপে কৰযোগ্য (ধাৰা 85(3) আৰু (4))।',
    'The deposit was made after its last date, so it doesn’t count towards the cost of the new house (section 82(2) or 86(2)).':
        'জমা শেষ তাৰিখৰ পিছত হ’ল, সেয়ে নতুন ঘৰৰ খৰচত ইয়াক গণ্য কৰা নহয় (ধাৰা 82(2) বা 86(2))।',
    'Enter the date of the deposit to check it was made in time.':
        'জমা সময়মতে হ’ল নে নাই চাবলৈ জমাৰ তাৰিখ দিয়ক।',
    'Enter the gain and the net sale price to see the tax on an unused deposit.':
        'ব্যৱহাৰ নোহোৱা জমাৰ ওপৰত কৰ চাবলৈ লাভ আৰু নিকা বিক্ৰী মূল্য দিয়ক।',
    'Deposit not yet used':
        'এতিয়াও ব্যৱহাৰ নোহোৱা জমা',
    'Taxed as long-term capital gain if left unused':
        'ব্যৱহাৰ নহ’লে দীৰ্ঘম্যাদী মূলধনী লাভ হিচাপে কৰযোগ্য',
    'Extra tax at this year’s rates (new regime)':
        'এই বছৰৰ হাৰত অতিৰিক্ত কৰ (নতুন ব্যৱস্থা)',
    'Dates are counted from the sale date you entered. Act well before a last date.':
        'তাৰিখবোৰ আপুনি দিয়া বিক্ৰীৰ তাৰিখৰ পৰা গণা হৈছে। শেষ তাৰিখৰ বহু আগতেই কাম কৰক।',
    'Section 82 (old 54): buy a house one year before to two years after the sale, or build one within three years.':
        'ধাৰা 82 (পুৰণি 54): বিক্ৰীৰ এবছৰ আগৰ পৰা দুবছৰ পিছলৈকে ঘৰ কিনক, বা তিনি বছৰৰ ভিতৰত সাজক।',
    'Section 86 (old 54F): the same dates as for a house sold. On the day of the sale you must not own more than one other house.':
        'ধাৰা 86 (পুৰণি 54F): ঘৰ বিক্ৰীৰ দৰেই তাৰিখ। বিক্ৰীৰ দিনা নতুন ঘৰৰ বাহিৰে আপোনাৰ এটাতকৈ বেছি ঘৰ থাকিব নালাগে।',
    'Section 85 (old 54EC) bonds: within six months of the sale. A Capital Gains Account deposit doesn’t extend this.':
        'ধাৰা 85 (পুৰণি 54EC)ৰ বণ্ড: বিক্ৰীৰ ছমাহৰ ভিতৰত। কেপিটেল গেইনছ একাউণ্টত জমাই এই ম্যাদ নবঢ়ায়।',
    'This page tracks dates only. How much is exempt is worked out on the capital gains exemption calculator.':
        'এই পৃষ্ঠাই কেৱল তাৰিখ চায়। কিমান ৰেহাই পায়, সেয়া কেপিটেল গেইনছ ৰেহাই কেলকুলেটৰত হিচাপ কৰা হয়।',
    'Download calendar file (.ics)':
        'কেলেণ্ডাৰ ফাইল ডাউনলোড কৰক (.ics)',
    'No dates are left to put in a calendar.':
        'কেলেণ্ডাৰত ৰাখিবলৈ কোনো তাৰিখ বাকী নাই।',
}

# the row labels a result line starts with (the next last date, the days left)
_L = "(" + "|".join(['Buy a new house \\(from a year before the sale\\)', 'Build a new house', 'Buy section 85 bonds \\(old 54EC\\)', 'Deposit in the Capital Gains Account Scheme', 'Use the deposit to buy a house', 'Use the deposit to build a house']) + ")"

P = [
    (r"^Open: (\d+) days? left$",
     'খোলা: আৰু $1 দিন'),
    (r"^Locked: (\d+) days? to go$",
     'ৰাখি থওক: আৰু $1 দিন'),
    (r"^Avoid: (\d+) days? to go$",
     'এৰাই চলক: আৰু $1 দিন'),
    (r"^Next last date: " + EM + D + EM2 + r"$",
     'পৰৱৰ্তী শেষ তাৰিখ: $1$2$3'),
    (r"^" + _L + r": (\d+) days? left\.$",
     '$1: আৰু $2 দিন বাকী।'),
    (r"^" + _L + r": today is the last day\.$",
     '$1: আজি শেষ দিন।'),
    (r"^Any part of the deposit still unused on " + D + r" is taxed as long-term capital gain in tax year (\d{4}-\d{2})\.$",
     'জমাৰ যি অংশ $1ত ব্যৱহাৰ নোহোৱাকৈ থাকিব, সেয়া কৰ বছৰ $2ত দীৰ্ঘম্যাদী মূলধনী লাভ হিচাপে কৰযোগ্য হ’ব।'),
    (r"^(\d{1,2}) (July): most people$",
     '$1 $2: বেছিভাগ মানুহ'),
    (r"^(\d{1,2}) (August): business income, no audit$",
     '$1 $2: ব্যৱসায়ৰ আয়, অডিট নাই'),
    (r"^(\d{1,2}) (October): accounts audited$",
     '$1 $2: হিচাপৰ অডিট হয়'),
    (r"^(\d{1,2}) (November): transfer pricing report$",
     '$1 $2: ট্ৰান্সফাৰ প্ৰাইচিং প্ৰতিবেদন'),
]
