"""as page as/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='বোনাছ, ৰাইটছ আৰু ডিমাৰ্জাৰ খৰচ কেলকুলেটৰ',
    title='বোনাছ শ্বেয়াৰ, ৰাইটছ ইছ্যু আৰু ডিমাৰ্জাৰ: খৰচ আৰু ধৰি ৰখাৰ তাৰিখ' + " | " + C.SITE_NAME,
    desc='বোনাছ ইছ্যু, ৰাইটছ ইছ্যু বা ডিমাৰ্জাৰৰ পিছত প্ৰতিটো লটৰ খৰচ আৰু ধৰি ৰখাৰ তাৰিখ, 2025 চনৰ আইনৰ ধাৰা 90(6), 73 আৰু 2(101) অনুসৰি।',
    blurb='বোনাছ শ্বেয়াৰ, ৰাইটছ শ্বেয়াৰ বা ডিমাৰ্জাৰৰ পৰা শ্বেয়াৰ পাইছে? প্ৰতিটো লটৰ খৰচ আৰু ধৰি ৰখাৰ তাৰিখ চাওক।',
    h1='বোনাছ, ৰাইটছ আৰু ডিমাৰ্জাৰ খৰচ কেলকুলেটৰ',
    lede='বোনাছ ইছ্যু, ৰাইটছ ইছ্যু বা ডিমাৰ্জাৰে আপোনাৰ শ্বেয়াৰক বেলেগ বেলেগ লটত ভাগ কৰে, প্ৰতিটোৰ নিজা খৰচ আৰু তাৰিখ। আপোনাৰ হাতত থকা শ্বেয়াৰ আৰু কোম্পানীৰ চৰ্ত দিয়ক। প্ৰতিটো লটৰ খৰচ, প্ৰতি শ্বেয়াৰৰ খৰচ, কোন তাৰিখৰ পৰা ধৰা হ’ব আৰু কেতিয়া দীৰ্ঘম্যাদী হ’ব, দেখিব।',
    small='শ্বেয়াৰৰ ভগ্নাংশ বাদ দিয়া হয়। দেখুওৱা তাৰিখৰ পৰা 12 মাহ (তালিকাভুক্ত) বা 24 মাহ পূৰ হোৱাৰ পিছদিনাৰ পৰা লট দীৰ্ঘম্যাদী হয়, গতিকে ঠিক বৰ্ষপূৰ্তিৰ দিনা বেচিলে এতিয়াও চুটিম্যাদী। প্ৰকৃত হিচাপ আপোনাৰ কণ্ট্ৰেক্ট নোট আৰু কোম্পানীৰ জাননীয়ে ঠিক কৰে। ' + SHORT,
    secs=[
        ('প্ৰতিটো কৰ্প’ৰেট একচনৰ নিয়ম', [
            'বোনাছ শ্বেয়াৰৰ খৰচ শূন্য, আৰু সেইবোৰ আবণ্টন (allotment)ৰ তাৰিখৰ পৰা ধৰা হয় (ধাৰা 90(6)(d), পুৰণি 55(2)(aa); ধাৰা 2(101))। মূল শ্বেয়াৰে নিজৰ খৰচ আৰু তাৰিখ ৰাখে। লোৱা ৰাইটছ শ্বেয়াৰৰ খৰচ আপুনি যি দিছে সেয়াই (ধাৰা 90(6)(c)), আৰু আবণ্টনৰ তাৰিখৰ পৰা ধৰা হয়। বেচা বা এৰি দিয়া ৰাইটছৰ অধিকাৰৰ খৰচ শূন্য, অফাৰৰ তাৰিখৰ পৰা ধৰা হয় (ধাৰা 90(6)(b))।',
            'ডিমাৰ্জাৰত নতুন কোম্পানীৰ শ্বেয়াৰৰ খৰচ আপোনাৰ মূল খৰচৰ A × B ÷ C, বাকীখিনি মূল শ্বেয়াৰৰ লগত থাকে (ধাৰা 73, তালিকা: ক্ৰম 14 আৰু 15, পুৰণি 49(2C) আৰু (2D))। B হৈছে ডিমাৰ্জাৰত স্থানান্তৰিত সম্পত্তিৰ নিট বুক ভেল্যু, C হৈছে ডিমাৰ্জাৰৰ ঠিক আগতে কোম্পানীৰ নেটৱৰ্থ: পৰিশোধিত শ্বেয়াৰ মূলধন আৰু সাধাৰণ ৰিজাৰ্ভ (ধাৰা 73(2)(c))। নতুন কোম্পানী ভাৰতীয় হ’লে তাৰ শ্বেয়াৰ মূল শ্বেয়াৰ কিনাৰ তাৰিখৰ পৰা ধৰা হয় (ধাৰা 2(101))।',
        ]),
        ('চুটিম্যাদী নে দীৰ্ঘম্যাদী', [
            'ভাৰতৰ ষ্টক এক্সচেঞ্জত তালিকাভুক্ত শ্বেয়াৰ 12 মাহতকৈ বেছি ৰাখিলে দীৰ্ঘম্যাদী; তালিকাভুক্ত নোহোৱা বা বিদেশী শ্বেয়াৰ 24 মাহতকৈ বেছি ৰাখিলে (ধাৰা 2(101), পুৰণি 2(42A))। বোনাছ আৰু ৰাইটছ শ্বেয়াৰৰ হিচাপ আবণ্টনৰ তাৰিখৰ পৰা বেলেগকৈ আৰম্ভ হয়, গতিকে মূল শ্বেয়াৰ দীৰ্ঘম্যাদী হ’লেও এইবোৰ চুটিম্যাদী হ’ব পাৰে।',
            'শ্বেয়াৰ পোৱাটো বিক্ৰী নহয়। আমাৰ বুজাত কৰ কেৱল বেচোঁতে হয়, আৰু তেতিয়া এই খৰচ আৰু তাৰিখ কামত আহে।',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'কৰ্প’ৰেট একচন',
    'What did the company do?':
        'কোম্পানীয়ে কি কৰিলে?',
    'Bonus issue':
        'বোনাছ ইছ্যু',
    'Rights issue':
        'ৰাইটছ ইছ্যু',
    'Demerger':
        'ডিমাৰ্জাৰ',
    'Are the shares listed on a stock exchange in India?':
        'শ্বেয়াৰবোৰ ভাৰতৰ কোনো ষ্টক এক্সচেঞ্জত তালিকাভুক্ত নেকি?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'তালিকাভুক্ত: 12 মাহৰ পিছত দীৰ্ঘম্যাদী। নহ’লে 24 মাহৰ পিছত (ধাৰা 2(101))',
    'Your shares before it':
        'তাৰ আগৰ আপোনাৰ শ্বেয়াৰ',
    'Number of shares you held':
        'আপোনাৰ হাতত কিমান শ্বেয়াৰ আছিল',
    'Before the bonus, rights or demerger':
        'বোনাছ, ৰাইটছ বা ডিমাৰ্জাৰৰ আগতে',
    'What you paid for them, in all':
        'সেইবোৰৰ বাবে মুঠ কিমান দিছিল',
    '₹, with the charges of buying':
        '₹, কিনাৰ খৰচসহ',
    'Date you bought them':
        'আপুনি সেইবোৰ কেতিয়া কিনিছিল',
    'Shares bought on different days: one purchase at a time':
        'বেলেগ বেলেগ দিনত কিনা শ্বেয়াৰ: এবাৰত এটা কিনা',
    'The company’s terms':
        'কোম্পানীৰ চৰ্ত',
    'New shares in the ratio':
        'অনুপাতত নতুন শ্বেয়াৰ',
    'The first number: 1 in a 1:2 ratio':
        'প্ৰথম সংখ্যা: 1:2 অনুপাতত 1',
    'For every this many shares held':
        'প্ৰতি ইমানটা শ্বেয়াৰত',
    'The second number: 2 in a 1:2 ratio':
        'দ্বিতীয় সংখ্যা: 1:2 অনুপাতত 2',
    'Date of allotment':
        'আবণ্টন (allotment)ৰ তাৰিখ',
    'For rights you sold, the date of the offer':
        'বেচা ৰাইটছৰ বাবে অফাৰৰ তাৰিখ',
    'Did you take the rights shares?':
        'আপুনি ৰাইটছ শ্বেয়াৰ লৈছিল নেকি?',
    'Yes, I paid for them':
        'হয়, মই ধন দিছিলোঁ',
    'No, I sold or gave up the right':
        'নহয়, মই অধিকাৰ বেচিলোঁ বা এৰি দিলোঁ',
    'Price paid per rights share':
        'প্ৰতিটো ৰাইটছ শ্বেয়াৰত দিয়া দাম',
    '₹, as in the offer':
        '₹, অফাৰত থকাৰ দৰে',
    'What did the company publish?':
        'কোম্পানীয়ে কি প্ৰকাশ কৰিলে?',
    'Net book value and net worth':
        'নিট বুক ভেল্যু আৰু নেটৱৰ্থ',
    'A cost split percentage':
        'খৰচ ভগাৰ শতাংশ',
    'Net book value of the assets transferred':
        'ডিমাৰ্জাৰত স্থানান্তৰিত সম্পত্তিৰ নিট বুক ভেল্যু (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'কোম্পানীয়ে প্ৰকাশ কৰাৰ দৰে, যিকোনো এককত, যেনে ₹ কোটি',
    'Net worth of the company before the demerger':
        'ডিমাৰ্জাৰৰ আগতে কোম্পানীৰ নেটৱৰ্থ',
    'Paid-up capital plus general reserves, in the same unit':
        'পৰিশোধিত মূলধন আৰু সাধাৰণ ৰিজাৰ্ভ, একে এককত',
    'Share of the cost for the new company, in %':
        'নতুন কোম্পানীৰ ভাগৰ খৰচ, %ত',
    'From the company’s note to shareholders':
        'শ্বেয়াৰধাৰীৰ বাবে কোম্পানীৰ টোকাৰ পৰা',
    'Enter your shares and the company’s terms to see each lot.':
        'প্ৰতিটো লট চাবলৈ আপোনাৰ শ্বেয়াৰ আৰু কোম্পানীৰ চৰ্ত দিয়ক।',
    'Your lots':
        'আপোনাৰ লট',
    'Short-term or long-term on the sale date':
        'বেচাৰ তাৰিখত চুটিম্যাদী নে দীৰ্ঘম্যাদী',
    'Tax on the shares you sell':
        'বেচা শ্বেয়াৰৰ কৰ',
    'Check the dates.':
        'তাৰিখবোৰ পৰীক্ষা কৰক।',
    'Enter the number of shares you held and the date you bought them.':
        'আপোনাৰ হাতত কিমান শ্বেয়াৰ আছিল আৰু কেতিয়া কিনিছিল, দিয়ক।',
    'Enter what you paid for the shares.':
        'শ্বেয়াৰৰ বাবে আপুনি যি দিছিল, দিয়ক।',
    'Enter the ratio: new shares for every so many shares held.':
        'অনুপাত দিয়ক: প্ৰতি ইমানটা শ্বেয়াৰত কিমানটা নতুন শ্বেয়াৰ।',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'এই অনুপাতত আপুনি এটাও নতুন শ্বেয়াৰ নাপায়। অনুপাত আৰু শ্বেয়াৰৰ সংখ্যা পৰীক্ষা কৰক।',
    'Enter the date of the offer.':
        'অফাৰৰ তাৰিখ দিয়ক।',
    'Enter the date of allotment.':
        'আবণ্টনৰ তাৰিখ দিয়ক।',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'আবণ্টনৰ তাৰিখ শ্বেয়াৰ কিনাৰ তাৰিখৰ আগৰ। দুয়োটা তাৰিখ পৰীক্ষা কৰক।',
    'Enter the price you paid per rights share.':
        'প্ৰতিটো ৰাইটছ শ্বেয়াৰত দিয়া দাম দিয়ক।',
    'Enter the net book value and the net worth the company published.':
        'কোম্পানীয়ে প্ৰকাশ কৰা নিট বুক ভেল্যু আৰু নেটৱৰ্থ দিয়ক।',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'নিট বুক ভেল্যু নেটৱৰ্থতকৈ বেছি: ইয়াৰ ফলত নতুন শ্বেয়াৰত আপোনাৰ গোটেই খৰচতকৈও বেছি যাব। কোম্পানীৰ সংখ্যাবোৰ পৰীক্ষা কৰক।',
    'Lot':
        'লট',
    'Shares':
        'শ্বেয়াৰ',
    'Cost per share':
        'প্ৰতি শ্বেয়াৰৰ খৰচ',
    'Held from':
        'কোন তাৰিখৰ পৰা',
    'Long-term if sold from':
        'এই তাৰিখৰ পৰা বেচিলে দীৰ্ঘম্যাদী',
    'Original shares':
        'মূল শ্বেয়াৰ',
    'Original shares, after the demerger':
        'মূল শ্বেয়াৰ, ডিমাৰ্জাৰৰ পিছত',
    'Bonus shares':
        'বোনাছ শ্বেয়াৰ',
    'Rights shares':
        'ৰাইটছ শ্বেয়াৰ',
    'Rights entitlement sold':
        'বেচা ৰাইটছৰ অধিকাৰ',
    'New company’s shares':
        'নতুন কোম্পানীৰ শ্বেয়াৰ',
    'New shares':
        'নতুন শ্বেয়াৰ',
    'Cost of the bonus shares':
        'বোনাছ শ্বেয়াৰৰ খৰচ',
    'Nil (section 90(6)(d))':
        'শূন্য (ধাৰা 90(6)(d))',
    'Cost of the rights shares':
        'ৰাইটছ শ্বেয়াৰৰ খৰচ',
    'Cost of the rights entitlement':
        'ৰাইটছৰ অধিকাৰৰ খৰচ',
    'Nil (section 90(6)(b))':
        'শূন্য (ধাৰা 90(6)(b))',
    'New company’s share of the cost':
        'নতুন কোম্পানীৰ ভাগৰ খৰচ',
    'Left with the original shares':
        'মূল শ্বেয়াৰৰ লগত থকা খৰচ',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'ৰাইটছৰ অধিকাৰ 12 মাহৰ নিয়মৰ বাবে তালিকাভুক্ত বুলি ধৰা হয় নে নহয়, সেয়া ইয়াত ঠিক কৰা নাই। বেছিভাগ অধিকাৰ অফাৰৰ কেইসপ্তাহমানৰ ভিতৰত বিক্ৰী হয়, যি দুয়োটা ক্ষেত্ৰতে চুটিম্যাদী।',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'আমাৰ বুজাত নতুন কোম্পানীৰ শ্বেয়াৰে আপোনাৰ কিনাৰ তাৰিখ ৰাখে কেৱল যদি সেয়া ভাৰতীয় কোম্পানী হয় (ধাৰা 2(101))। নেটৱৰ্থ মানে ডিমাৰ্জাৰৰ ঠিক আগতে কোম্পানীৰ বহীত থকা পৰিশোধিত শ্বেয়াৰ মূলধন আৰু সাধাৰণ ৰিজাৰ্ভ (ধাৰা 73(2)(c))। কোম্পানীয়ে প্ৰকাশ কৰা সংখ্যাই লওক।',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'শ্বেয়াৰৰ ভগ্নাংশ বাদ দিয়া হৈছে; কোম্পানীয়ে সাধাৰণতে তাৰ সলনি নগদ দিয়ে। আপোনাৰ ডিমেট একাউণ্টত শ্বেয়াৰৰ সংখ্যা পৰীক্ষা কৰক।',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 ফেব্ৰুৱাৰী 2018ৰ আগতে কিনা তালিকাভুক্ত শ্বেয়াৰ, বা তাৰ আগতে আবণ্টিত বোনাছ শ্বেয়াৰে বেছি খৰচ ল’ব পাৰে: 31 জানুৱাৰী 2018ৰ দাম (ধাৰা 90(7))। শ্বেয়াৰ মূলধনী লাভ কেলকুলেটৰে সেয়া হিচাপ কৰে।',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 এপ্ৰিল 2001ৰ আগৰ পৰা থকা শ্বেয়াৰৰ বাবে খৰচৰ সলনি 1 এপ্ৰিল 2001ৰ মূল্য ল’ব পাৰে (ধাৰা 90(9)(a))।',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'এয়া তথ্য, পৰামৰ্শ নহয়। প্ৰকৃত খৰচ আৰু তাৰিখ কোম্পানীৰ জাননী আৰু আপোনাৰ কণ্ট্ৰেক্ট নোটে ঠিক কৰে। শ্বেয়াৰ পোৱাটো বিক্ৰী নহয়: খৰচ আৰু তাৰিখ বেচোঁতে কামত আহে।',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3টা বোনাছ শ্বেয়াৰ, $4শূন্য$5 খৰচত'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3টা ৰাইটছ শ্বেয়াৰ, খৰচ $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'বেচা ৰাইটছৰ অধিকাৰ: খৰচ $1শূন্য$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'আপোনাৰ খৰচৰ $1$2$3 নতুন কোম্পানীৰ শ্বেয়াৰলৈ যায়'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'আপোনাৰ বোনাছ শ্বেয়াৰ $1ৰ পৰা ধৰা হয়, যিটো আবণ্টনৰ তাৰিখ (ধাৰা 2(101))। মূল শ্বেয়াৰে নিজৰ খৰচ আৰু তাৰিখ ৰাখে।'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'আপোনাৰ ৰাইটছ শ্বেয়াৰ $1ৰ পৰা ধৰা হয়, যিটো আবণ্টনৰ তাৰিখ (ধাৰা 2(101))। মূল শ্বেয়াৰে নিজৰ খৰচ আৰু তাৰিখ ৰাখে।'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'অধিকাৰৰ বাবে পোৱা গোটেই দাম, বেচাৰ খৰচ বাদ দি, লাভ। ই $1ৰ পৰা ধৰা হয়, যিটো অফাৰৰ তাৰিখ (ধাৰা 2(101))।'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'দুয়োটা লট $1ৰ পৰা ধৰা হয়, যিদিনা আপুনি মূল শ্বেয়াৰ কিনিছিল (ধাৰা 2(101))। দুয়োটাৰ খৰচ মিলি আপুনি দিয়া $2।'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, কেৱল গোটা শ্বেয়াৰ'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (ধাৰা 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (ধাৰা 73, তালিকা: ক্ৰম 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (ধাৰা 73, তালিকা: ক্ৰম 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (ক্ৰম 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'কোম্পানীয়ে দিয়া শতাংশ দিয়ক, $1তকৈ বেছি আৰু $2লৈকে।'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1টা শ্বেয়াৰ, খৰচ $2, $3ৰ পৰা'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
