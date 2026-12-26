"""bn page bn/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='ব্যবসার সম্পদ বিক্রি ও অবচয়',
    title='ব্যবসার সম্পদ বিক্রি: অবচয়, শেষ মূল্য ও স্বল্পমেয়াদি লাভ' + " | " + C.SITE_NAME,
    desc='ব্যবসার সম্পদের ব্লকে 2026-27-এর অবচয়, বছর শেষের লিখিত মূল্য আর বিক্রিতে স্বল্পমেয়াদি মূলধনী লাভ, ধারা 74 অনুযায়ী।',
    blurb='ব্যবসায় ব্যবহৃত যন্ত্র, গাড়ি বা কম্পিউটার বিক্রি করলে বছরের অবচয়, ব্লকের শেষ মূল্য আর স্বল্পমেয়াদি লাভ।',
    h1='ব্যবসার সম্পদ বিক্রি ও অবচয়',
    lede='বছরের শুরুতে ব্লকের মূল্য, কী কিনেছেন ও কবে থেকে ব্যবহার করছেন, আর কী বিক্রি করেছেন লিখুন। বছরের অবচয়, পরের বছরে যাওয়া মূল্য আর বিক্রিতে কোনো স্বল্পমেয়াদি মূলধনী লাভ বা ক্ষতি দেখতে পাবেন।',
    small='একটি ব্লক, কর বছর 2026-27, শুধু সাধারণ অবচয় (অতিরিক্ত অবচয় নয়), সম্পদ শুধু ব্যবসায় ব্যবহৃত, আর ব্যবসা হিসাবের খাতায় চলে, অনুমানভিত্তিক কর (presumptive tax)-এ নয়। অবচয় বছরের মুনাফা পর্যন্তই নেওয়া যায় (ধারা 33(11))।' + ' ' + SHORT,
    secs=[
        ('কীভাবে কাজ করে', [
            'একই ধরনের সম্পদ মিলে একটি ব্লক, যার লিখিত মূল্যের ওপর তার হারে অবচয় হয় (ধারা 33(3), বিধি 25 ও Appendix I)। বছরে কেনা আর {d} দিনের কম ব্যবহৃত সম্পদ সে বছর অর্ধেক হার পায় (ধারা 33(4))।'.format(d=_R['halfDays']),
            'বিক্রয় মূল্য, স্ক্র্যাপ মূল্য সহ, ব্লকের মূল্য থেকে বাদ যায়, তবে শূন্যের নিচে নয় (ধারা 41(1)(c))। আমরা এটি আগে পুরো হারের মূল্য থেকে, তারপর অর্ধেক হারের সম্পদ থেকে বাদ দিই, যেমন রিটার্নের অবচয় তফসিলে হয়ে এসেছে; আপনার কর পরামর্শদাতার সঙ্গে মিলিয়ে নিন।',
            'বিক্রয় মূল্য যদি শুরুর মূল্য, বছরে কেনা সম্পদ আর বিক্রির খরচ মিলিয়ে তার চেয়ে বেশি হয়, তবে যতটা বেশি তা স্বল্পমেয়াদি মূলধনী লাভ, সম্পদ যতদিনই রাখুন (ধারা 74(2))।',
            'ব্লকের সব সম্পদ বিক্রি হলে সে বছর অবচয় নেই: বিক্রয় মূল্য থেকে বিক্রির খরচ, শুরুর মূল্য আর বছরের কেনা বাদ দিয়ে যা থাকে তা স্বল্পমেয়াদি মূলধনী লাভ বা ক্ষতি (ধারা 74(3))।',
        ]),
        ('প্রশ্ন', [
            'দশ বছরের পুরনো যন্ত্র স্বল্পমেয়াদি সম্পদ কেন? ধারা 74 অবচয় পাওয়া সম্পদের ব্লকে সব লাভকে স্বল্পমেয়াদি ধরে, তাই এতে দীর্ঘমেয়াদি হার নেই।',
            'বিক্রির খরচ কি ব্লকের মূল্য কমায়? না। ব্লক থেকে শুধু বিক্রয় মূল্য বাদ যায় (ধারা 41(1)(c)); খরচ শুধু লাভ হিসাবের সময় গোনা হয় (ধারা 74(2)(a))।',
            'উৎপাদনকারীদের নতুন যন্ত্রপাতিতে অতিরিক্ত অবচয় (ধারা 33(8)) এখানে ধরা হয়নি।',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'সম্পদের ব্লক (block of assets)',
    'Kind of asset (its depreciation rate)':
        'সম্পদের ধরন (তার অবচয়ের হার)',
    'Machinery and plant, general (15%)':
        'যন্ত্রপাতি ও প্ল্যান্ট, সাধারণ (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'রাবার ও প্লাস্টিকের জিনিস তৈরির কারখানার ছাঁচ (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'দূষণ নিয়ন্ত্রণ, শক্তি সাশ্রয় বা পুনর্নবীকরণযোগ্য শক্তির প্ল্যান্ট (40%)',
    'Computers and computer software (40%)':
        'কম্পিউটার ও কম্পিউটার সফটওয়্যার (40%)',
    'Motor cars not run on hire (15%)':
        'ভাড়ায় না চলা মোটরগাড়ি (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'ভাড়ায় চলা বাস, লরি ও ট্যাক্সি (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'মূলত বসবাসের নয় এমন ভবন, যেমন কারখানা, হোটেল বা গুদাম (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'মূলত বসবাসের ভবন, হোটেল বা বোর্ডিং হাউস নয় (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'সম্পূর্ণ অস্থায়ী কাঠামো, যেমন কাঠের (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'আসবাব ও ফিটিং, বৈদ্যুতিক ফিটিং সহ (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'নো-হাউ, পেটেন্ট, কপিরাইট, ট্রেডমার্ক, লাইসেন্স, ফ্র্যাঞ্চাইজি (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'হার আয়কর বিধি, 2026-এর পরিশিষ্ট I (Appendix I) থেকে',
    'Written-down value on 1 April 2026':
        '1 এপ্রিল 2026-এ লিখিত মূল্য (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'বছরের শুরুতে ব্লকের মূল্য: গত বছরের শেষ মূল্য, তার অবচয়ের পরে',
    'Bought during the year':
        'বছরে কেনা',
    'First asset bought: cost':
        'প্রথম কেনা সম্পদ: খরচ',
    'What it cost, with freight and installation':
        'এর দাম, পরিবহন ও বসানোর খরচ সহ',
    'Date it was first put to use':
        'যেদিন প্রথম ব্যবহার শুরু হয়',
    'Between 1 April 2026 and 31 March 2027':
        '1 এপ্রিল 2026 থেকে 31 মার্চ 2027-এর মধ্যে',
    'Second asset bought: cost':
        'দ্বিতীয় কেনা সম্পদ: খরচ',
    'Leave blank if none':
        'না থাকলে ফাঁকা রাখুন',
    'Date the second asset was first put to use':
        'যেদিন দ্বিতীয় সম্পদের প্রথম ব্যবহার শুরু হয়',
    'Sold during the year':
        'বছরে বিক্রি',
    'Sale price':
        'বিক্রয় মূল্য',
    'What you got for the assets of this block you sold, with any scrap value':
        'এই ব্লকের বিক্রি করা সম্পদের জন্য যা পেয়েছেন, স্ক্র্যাপ মূল্য সহ',
    'Selling expenses':
        'বিক্রির খরচ',
    'Brokerage, transport and other costs of the sale only':
        'দালালি, পরিবহন ও শুধু বিক্রির অন্য খরচ',
    'Is anything left in the block after the sale?':
        'বিক্রির পরে ব্লকে কিছু বাকি আছে কি?',
    'Yes, some assets remain':
        'হ্যাঁ, কিছু সম্পদ বাকি আছে',
    'No, all were sold':
        'না, সব বিক্রি হয়েছে',
    'Your block of assets':
        'আপনার সম্পদের ব্লক',
    'Enter the block’s value, an asset you bought or a sale.':
        'ব্লকের মূল্য, কোনো কেনা সম্পদ বা কোনো বিক্রি লিখুন।',
    'Tax saved on new machinery':
        'নতুন যন্ত্রপাতিতে কর সাশ্রয়',
    'Business expense calculator':
        'ব্যবসার খরচের ক্যালকুলেটর',
    'Work out your advance tax':
        'আপনার অগ্রিম কর হিসাব করুন',
    'Enter the date each asset you bought was first put to use.':
        'প্রতিটি কেনা সম্পদের প্রথম ব্যবহারের তারিখ লিখুন।',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'এটি কর বছর 2026-27-এর হিসাব: 1 এপ্রিল 2026 থেকে 31 মার্চ 2027-এর মধ্যের তারিখ লিখুন।',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ব্লকের সব সম্পদ বিক্রি হয়েছে: বিক্রয় মূল্য থেকে খরচ ও ব্লকের মূল্য বাদ দিয়ে যা থাকে তা স্বল্পমেয়াদি লাভ, আর এ বছর কোনো অবচয় নেই (ধারা 74(3))।',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'বিক্রয় মূল্য ব্লকের মূল্য ও বিক্রির খরচ মিলিয়ে তার চেয়ে বেশি: যতটা বেশি, তা স্বল্পমেয়াদি লাভ, সম্পদ যতদিনই রাখুন (ধারা 74(2))।',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ব্লকের সব সম্পদ তার মূল্য ও খরচের চেয়ে কমে বিক্রি হয়েছে: পার্থক্যটি স্বল্পমেয়াদি ক্ষতি, আর এ বছর কোনো অবচয় নেই (ধারা 74(3))।',
    'No gain or loss: the block ends':
        'লাভও নেই, ক্ষতিও নেই: ব্লক শেষ',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ব্লকের সব সম্পদ ঠিক তার মূল্য ও খরচের সমান দামে বিক্রি হয়েছে, তাই এ বছর কোনো অবচয় নেই (ধারা 74(3))।',
    'No depreciation and no gain for 2026-27':
        '2026-27-এ অবচয়ও নেই, লাভও নেই',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'বিক্রয় মূল্য ব্লকের মূল্য পুরো শেষ করেছে, কিন্তু ব্লকের মূল্য ও বিক্রির খরচ মিলিয়ে তার বেশি হয়নি।',
    'Rate for this block':
        'এই ব্লকের হার',
    'Depreciation for 2026-27':
        '2026-27-এর অবচয়',
    'Written-down value on 31 March 2027':
        '31 মার্চ 2027-এ লিখিত মূল্য (WDV)',
    'Short-term capital gain':
        'স্বল্পমেয়াদি মূলধনী লাভ',
    'Short-term capital loss':
        'স্বল্পমেয়াদি মূলধনী ক্ষতি',
    'As you entered':
        'আপনি যেমন লিখেছেন',
    'First asset bought':
        'প্রথম কেনা সম্পদ',
    'Second asset bought':
        'দ্বিতীয় কেনা সম্পদ',
    'Less: sale price':
        'বাদ: বিক্রয় মূল্য',
    'Section 41(1)(c)':
        'ধারা 41(1)(c)',
    'Depreciation at the full rate':
        'পুরো হারে অবচয়',
    'Depreciation at half the rate':
        'অর্ধেক হারে অবচয়',
    'Less: selling expenses':
        'বাদ: বিক্রির খরচ',
    'Section 74(2)(a)':
        'ধারা 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'বাদ: কেনা সম্পদ সহ ব্লকের মূল্য',
    'Section 74(3)(a)':
        'ধারা 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'ধারা 74(2)(b) ও (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'অবচয় শুধু বছরের ব্যবসার মুনাফা পর্যন্ত নেওয়া যায়; বাকিটা পরের বছরে যায় (ধারা 33(11))।',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ব্লক শূন্য মূল্যে থেকে যায়: এই ধরনের সম্পদ আবার কিনলে তবেই এতে আবার অবচয় মিলবে।',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'অবচয় পাওয়া সম্পদের ব্লকে লাভ সবসময় স্বল্পমেয়াদি, সম্পদ যতদিনই রাখুন, তাই এতে দীর্ঘমেয়াদি হার লাগে না (ধারা 74(2) ও (3))।',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'বিক্রির খরচ ব্লকের মূল্য কমায় না; লাভ হলে তবেই তা গোনা হয় (ধারা 74(2)(a))।',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27-এর অবচয়: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 মার্চ 2027-এ ব্লকের মূল্য $1, পরের বছর এখান থেকেই শুরু।'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'স্বল্পমেয়াদি মূলধনী লাভ: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'স্বল্পমেয়াদি মূলধনী ক্ষতি: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 দিন ব্যবহার: অর্ধেক হার'),
    ('^(\\d+) days in use: full rate$',
     '$1 দিন ব্যবহার: পুরো হার'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'বিক্রয় মূল্য আগে পুরো হারের মূল্য থেকে বাদ দেওয়া হয়েছে, তারপর $1 দিনের কম ব্যবহৃত সম্পদ থেকে, যেমন রিটার্নের অবচয় তফসিলে হয়ে এসেছে।'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
