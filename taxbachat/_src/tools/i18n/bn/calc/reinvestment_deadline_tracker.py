"""Bengali page bn/reinvestment-deadline-tracker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reinvest_deadline.py (the form and the page), static/t/reinvest-deadline.js (the results).
Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import D, EM, EM2

PAGE = dict(
    name='পুনর্বিনিয়োগের শেষ তারিখ',
    title='পুনর্বিনিয়োগের শেষ তারিখ: ধারা 82, 85, 86, বাংলায়' + " | " + C.SITE_NAME,
    desc='বাড়ি, জমি বা শেয়ার বিক্রির পর নতুন বাড়ি কেনা বা তৈরি, ধারা 85-এর বন্ড কেনা আর ক্যাপিটাল গেইনস অ্যাকাউন্টে জমার শেষ তারিখ, ক্যালেন্ডার ফাইল সহ।',
    blurb='বিক্রির পর বাড়ি কেনা বা তৈরি, বন্ড কেনা আর ক্যাপিটাল গেইনস অ্যাকাউন্টের শেষ তারিখ।',
    h1='দীর্ঘমেয়াদি লাভ পুনর্বিনিয়োগের শেষ তারিখ',
    lede='বিক্রির তারিখ আর এ পর্যন্ত কী করেছেন তা দিন। আপনি দেখবেন প্রতিটি শেষ তারিখ, কোনগুলি পূরণ হয়েছে, নতুন বাড়ি বা বন্ড কতদিন রাখতে হবে, জমা অব্যবহৃত থাকলে কত কর লাগবে, আর একটি ক্যালেন্ডার ফাইল।',
    small='দীর্ঘমেয়াদি লাভ থাকা ব্যক্তি বা HUF-এর জন্য। তারিখগুলি আপনার দেওয়া বিক্রির তারিখ থেকে গোনা হয়। এটি শুধু তারিখ দেখে: ছাড়ের পরিমাণ ক্যাপিটাল গেইনস ছাড় ক্যালকুলেটরে (ইংরেজি পাতা) বের হয়। ' + SHORT,
    empty='আপনার শেষ তারিখগুলি দেখতে বিক্রির তারিখ দিন।',
    secs=[
        ('শেষ তারিখগুলি', [
            '<b>বাড়ি কিনুন:</b> বিক্রির এক বছর আগে থেকে দুই বছর পর পর্যন্ত। <b>বাড়ি তৈরি করুন:</b> বিক্রির তিন বছরের মধ্যে (ধারা 82, পুরনো 54; ধারা 86, পুরনো 54F)।',
            '<b>ধারা 85 (পুরনো 54EC)-এর বন্ড:</b> জমি বা ভবন বিক্রির ছয় মাসের মধ্যে। ক্যাপিটাল গেইনস অ্যাকাউন্টে জমা দিলে এই সময় বাড়ে না।',
            '<b>ক্যাপিটাল গেইনস অ্যাকাউন্ট স্কিম:</b> রিটার্ন জমার আগে যে টাকা বাড়িতে খরচ হয়নি, তা রিটার্ন জমার আগে এবং তার শেষ তারিখের মধ্যে এতে জমা দিন, আর জমার প্রমাণ রিটার্নের সঙ্গে দিন (ধারা 82(2), 86(2))।',
            '<b>রাখুন:</b> নতুন বাড়ি তিন বছর, বন্ড পাঁচ বছর। বন্ডের বিপরীতে ঋণ নেওয়াও বিক্রি বলে ধরা হয় (ধারা 85(4))।',
        ]),
        ('ভরসা করার আগে', [
            'বিক্রির এক বছর পর মানে পরের বছরের একই তারিখ; যেখানে সেই তারিখ নেই, সেখানে মাসের শেষ দিন দেখানো হয়। শেষ তারিখের অনেক আগেই কাজ সেরে নিন।',
            'অব্যবহৃত জমার উপর সেই কর বছরে কর লাগে যে বছরে বিক্রির তিন বছর পূর্ণ হয়: বাড়ি বিক্রি হলে বাকি টাকার উপর, অন্য সম্পদে লাভের যতটা অংশ ওই টাকা বোঝায় তার উপর (ধারা 82(4), 86(4))। আন্দাজটি এ বছরের নতুন ব্যবস্থার হারে।',
            'ধারা 86: বিক্রির দিন নতুন বাড়ি ছাড়া আপনার একটির বেশি বাড়ি থাকা চলবে না; দুই বছরের মধ্যে আর একটি বাড়ি কিনলে বা তিন বছরের মধ্যে তৈরি করলে লাভে আবার কর লাগে।',
            'আপনার তারিখগুলি এই ব্রাউজারেই থাকে; ক্যালেন্ডার ফাইল এই ডিভাইসেই তৈরি হয়।',
        ]),
    ])

W = {}

E = {
    'The sale':
        'বিক্রি',
    'What you sold':
        'আপনি কী বিক্রি করেছেন',
    'A residential house':
        'বসবাসের বাড়ি',
    'Land or a building, not a house':
        'জমি বা ভবন, যা বসতবাড়ি নয়',
    'Shares, gold or another long-term asset':
        'শেয়ার, সোনা বা অন্য কোনো দীর্ঘমেয়াদি সম্পদ',
    'Date of the sale':
        'বিক্রির তারিখ',
    'The day the sale was registered':
        'যেদিন বিক্রির রেজিস্ট্রি হয়েছে',
    'Long-term capital gain':
        'দীর্ঘমেয়াদি মূলধনী লাভ',
    'Optional. For the tax on an unused deposit':
        'ঐচ্ছিক। অব্যবহৃত জমার উপর করের জন্য',
    'Net sale price':
        'নিট বিক্রয়মূল্য',
    'The price less selling costs. Not needed for a house':
        'দাম থেকে বিক্রির খরচ বাদ দিয়ে। বাড়ির জন্য লাগবে না',
    'What you have done':
        'আপনি এ পর্যন্ত কী করেছেন',
    'New house bought on':
        'নতুন বাড়ি কেনা হয়েছে',
    'Leave dates blank if not done yet':
        'যা এখনও করেননি, তার তারিখ ফাঁকা রাখুন',
    'New house built by':
        'নতুন বাড়ি তৈরি শেষ',
    'The day construction finished':
        'যেদিন নির্মাণ শেষ হয়েছে',
    'Section 85 bonds bought on':
        'ধারা 85-এর বন্ড কেনা হয়েছে',
    'Land or building sales only':
        'শুধু জমি বা ভবন বিক্রিতে',
    'Capital Gains Account Scheme':
        'ক্যাপিটাল গেইনস অ্যাকাউন্ট স্কিম',
    'Your return’s due date':
        'আপনার রিটার্নের শেষ তারিখ',
    'Return filed on':
        'রিটার্ন জমা দেওয়া হয়েছে',
    'Amount deposited':
        'জমা দেওয়া টাকা',
    'Deposited on':
        'জমার তারিখ',
    'Spent from it so far':
        'তা থেকে এ পর্যন্ত খরচ',
    'If you sold the new house or the bonds':
        'যদি নতুন বাড়ি বা বন্ড বিক্রি করে থাকেন',
    'New house sold on':
        'নতুন বাড়ি বিক্রি হয়েছে',
    'Bonds sold, redeemed or pledged on':
        'বন্ড বিক্রি, ভাঙানো বা বন্ধক রাখা হয়েছে',
    'Other income in the year the deposit runs out':
        'যে বছরে জমার মেয়াদ শেষ হয়, সে বছরের অন্য আয়',
    'For the tax estimate':
        'করের আন্দাজের জন্য',
    'Work out how much is exempt':
        'কতটা ছাড় পাবেন দেখুন',
    'What you keep from the sale':
        'বিক্রি থেকে আপনার হাতে কত থাকে',
    'Your last dates':
        'আপনার শেষ তারিখগুলি',
    'Buy a new house (from a year before the sale)':
        'নতুন বাড়ি কিনুন (বিক্রির এক বছর আগে থেকে)',
    'Build a new house':
        'নতুন বাড়ি তৈরি করুন',
    'Buy section 85 bonds (old 54EC)':
        'ধারা 85-এর বন্ড কিনুন (পুরনো 54EC)',
    'Deposit in the Capital Gains Account Scheme':
        'ক্যাপিটাল গেইনস অ্যাকাউন্ট স্কিমে জমা দিন',
    'Use the deposit to buy a house':
        'জমার টাকায় বাড়ি কিনুন',
    'Use the deposit to build a house':
        'জমার টাকায় বাড়ি তৈরি করুন',
    'Keep the new house until':
        'নতুন বাড়ি এই তারিখ পর্যন্ত রাখুন',
    'Keep the bonds until':
        'বন্ড এই তারিখ পর্যন্ত রাখুন',
    'Don’t buy another house before':
        'এই তারিখের আগে আর একটি বাড়ি কিনবেন না',
    'Don’t build another house before':
        'এই তারিখের আগে আর একটি বাড়ি তৈরি করবেন না',
    'Done in time':
        'সময়মতো হয়েছে',
    'Too early: doesn’t count':
        'অনেক আগে: গণ্য হবে না',
    'Too late: doesn’t count':
        'অনেক দেরিতে: গণ্য হবে না',
    'Missed':
        'সময় পেরিয়ে গেছে',
    'Last day today':
        'আজ শেষ দিন',
    'Not used':
        'ব্যবহার হয়নি',
    'Used in full':
        'পুরোটা ব্যবহার হয়েছে',
    'Lock-in over':
        'লক-ইন শেষ',
    'Sold too soon: the exempt gain is taxed':
        'খুব তাড়াতাড়ি বিক্রি: ছাড় পাওয়া লাভে কর লাগবে',
    'Period over':
        'মেয়াদ শেষ',
    'Enter the date of the sale to start.':
        'শুরু করতে বিক্রির তারিখ দিন।',
    'No reinvestment dates still open':
        'পুনর্বিনিয়োগের কোনো তারিখ আর খোলা নেই',
    'The table shows what was done in time and what was missed.':
        'সারণিতে দেখুন কোনটা সময়মতো হয়েছে আর কোনটা হয়নি।',
    'What to do':
        'কী করতে হবে',
    'Last date':
        'শেষ তারিখ',
    'Your date':
        'আপনার তারিখ',
    'Status':
        'অবস্থা',
    'You sold the new house within three years. The exempt gain comes off its cost (to nil if the gain was more), so it is taxed in the gain on this sale (section 82(1)).':
        'আপনি তিন বছরের মধ্যে নতুন বাড়ি বিক্রি করেছেন। ছাড় পাওয়া লাভ তার খরচ থেকে বাদ যায় (লাভ বেশি হলে খরচ শূন্য), তাই এই বিক্রির লাভে তার উপর কর লাগে (ধারা 82(1))।',
    'You sold the new house within three years. The gain left untaxed on the old sale is taxed as long-term capital gain in the year of this sale (section 86(7)).':
        'আপনি তিন বছরের মধ্যে নতুন বাড়ি বিক্রি করেছেন। আগের বিক্রির যে লাভে কর লাগেনি, এই বিক্রির বছরে তা দীর্ঘমেয়াদি মূলধনী লাভ হিসেবে করযোগ্য (ধারা 86(7))।',
    'You sold, redeemed or borrowed against the bonds within five years. The gain left untaxed is taxed as long-term capital gain in that year (section 85(3) and (4)).':
        'আপনি পাঁচ বছরের মধ্যে বন্ড বিক্রি করেছেন, ভাঙিয়েছেন বা তার বিপরীতে ঋণ নিয়েছেন। যে লাভে কর লাগেনি, সেই বছরে তা দীর্ঘমেয়াদি মূলধনী লাভ হিসেবে করযোগ্য (ধারা 85(3) ও (4))।',
    'The deposit was made after its last date, so it doesn’t count towards the cost of the new house (section 82(2) or 86(2)).':
        'জমা শেষ তারিখের পরে হয়েছে, তাই তা নতুন বাড়ির খরচে ধরা হয় না (ধারা 82(2) বা 86(2))।',
    'Enter the date of the deposit to check it was made in time.':
        'জমা সময়মতো হয়েছে কি না দেখতে জমার তারিখ দিন।',
    'Enter the gain and the net sale price to see the tax on an unused deposit.':
        'অব্যবহৃত জমার উপর কর দেখতে লাভ আর নিট বিক্রয়মূল্য দিন।',
    'Deposit not yet used':
        'জমার যে টাকা এখনও ব্যবহার হয়নি',
    'Taxed as long-term capital gain if left unused':
        'ব্যবহার না হলে দীর্ঘমেয়াদি মূলধনী লাভ হিসেবে করযোগ্য',
    'Extra tax at this year’s rates (new regime)':
        'এ বছরের হারে বাড়তি কর (নতুন ব্যবস্থা)',
    'Dates are counted from the sale date you entered. Act well before a last date.':
        'তারিখগুলি আপনার দেওয়া বিক্রির তারিখ থেকে গোনা হয়েছে। শেষ তারিখের অনেক আগেই কাজ সেরে নিন।',
    'Section 82 (old 54): buy a house one year before to two years after the sale, or build one within three years.':
        'ধারা 82 (পুরনো 54): বিক্রির এক বছর আগে থেকে দুই বছর পর পর্যন্ত বাড়ি কিনুন, বা তিন বছরের মধ্যে তৈরি করুন।',
    'Section 86 (old 54F): the same dates as for a house sold. On the day of the sale you must not own more than one other house.':
        'ধারা 86 (পুরনো 54F): বাড়ি বিক্রির মতোই তারিখ। বিক্রির দিন নতুন বাড়ি ছাড়া আপনার একটির বেশি বাড়ি থাকা চলবে না।',
    'Section 85 (old 54EC) bonds: within six months of the sale. A Capital Gains Account deposit doesn’t extend this.':
        'ধারা 85 (পুরনো 54EC)-এর বন্ড: বিক্রির ছয় মাসের মধ্যে। ক্যাপিটাল গেইনস অ্যাকাউন্টে জমা দিলে এই সময় বাড়ে না।',
    'This page tracks dates only. How much is exempt is worked out on the capital gains exemption calculator.':
        'এই পাতা শুধু তারিখ দেখায়। কতটা ছাড় পাবেন, তা ক্যাপিটাল গেইনস ছাড় ক্যালকুলেটরে বের হয়।',
    'Download calendar file (.ics)':
        'ক্যালেন্ডার ফাইল ডাউনলোড করুন (.ics)',
    'No dates are left to put in a calendar.':
        'ক্যালেন্ডারে রাখার মতো কোনো তারিখ বাকি নেই।',
}

# the row labels a result line starts with (the next last date, the days left)
_L = "(" + "|".join(['Buy a new house \\(from a year before the sale\\)', 'Build a new house', 'Buy section 85 bonds \\(old 54EC\\)', 'Deposit in the Capital Gains Account Scheme', 'Use the deposit to buy a house', 'Use the deposit to build a house']) + ")"

P = [
    (r"^Open: (\d+) days? left$",
     'খোলা: আর $1 দিন'),
    (r"^Locked: (\d+) days? to go$",
     'রেখে দিন: আর $1 দিন'),
    (r"^Avoid: (\d+) days? to go$",
     'এড়িয়ে চলুন: আর $1 দিন'),
    (r"^Next last date: " + EM + D + EM2 + r"$",
     'পরের শেষ তারিখ: $1$2$3'),
    (r"^" + _L + r": (\d+) days? left\.$",
     '$1: আর $2 দিন বাকি।'),
    (r"^" + _L + r": today is the last day\.$",
     '$1: আজ শেষ দিন।'),
    (r"^Any part of the deposit still unused on " + D + r" is taxed as long-term capital gain in tax year (\d{4}-\d{2})\.$",
     'জমার যে অংশ $1-এ এখনও অব্যবহৃত থাকবে, তা কর বছর $2-এ দীর্ঘমেয়াদি মূলধনী লাভ হিসেবে করযোগ্য।'),
    (r"^(\d{1,2}) (July): most people$",
     '$1 $2: বেশিরভাগ মানুষ'),
    (r"^(\d{1,2}) (August): business income, no audit$",
     '$1 $2: ব্যবসার আয়, অডিট নেই'),
    (r"^(\d{1,2}) (October): accounts audited$",
     '$1 $2: হিসাবের অডিট হয়'),
    (r"^(\d{1,2}) (November): transfer pricing report$",
     '$1 $2: ট্রান্সফার প্রাইসিং রিপোর্ট'),
]
