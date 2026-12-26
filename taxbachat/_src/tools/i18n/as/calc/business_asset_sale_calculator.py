"""as page as/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='ব্যৱসায়িক সম্পত্তিৰ বিক্ৰী আৰু অৱক্ষয়',
    title='ব্যৱসায়িক সম্পত্তিৰ বিক্ৰী: অৱক্ষয়, শেষ মূল্য আৰু চুটিম্যাদী লাভ' + " | " + C.SITE_NAME,
    desc='ব্যৱসায়িক সম্পত্তিৰ ব্লকত 2026-27 ৰ অৱক্ষয়, বছৰৰ শেষৰ লিখিত মূল্য আৰু বিক্ৰীত চুটিম্যাদী মূলধনী লাভ, ধাৰা 74 অনুসৰি।',
    blurb='ব্যৱসায়ত ব্যৱহাৰ কৰা যন্ত্ৰ, গাড়ী বা কম্পিউটাৰ বিক্ৰী কৰিলে বছৰৰ অৱক্ষয়, ব্লকৰ শেষ মূল্য আৰু চুটিম্যাদী লাভ।',
    h1='ব্যৱসায়িক সম্পত্তিৰ বিক্ৰী আৰু অৱক্ষয়',
    lede='বছৰৰ আৰম্ভণিত ব্লকৰ মূল্য, আপুনি কি কিনিলে আৰু কেতিয়াৰ পৰা ব্যৱহাৰ কৰিছে, আৰু কি বিক্ৰী কৰিলে লিখক। বছৰৰ অৱক্ষয়, অহা বছৰলৈ যোৱা মূল্য আৰু বিক্ৰীত কোনো চুটিম্যাদী মূলধনী লাভ বা লোকচান দেখিব।',
    small='এটা ব্লক, কৰ বছৰ 2026-27, কেৱল সাধাৰণ অৱক্ষয় (অতিৰিক্ত অৱক্ষয় নহয়), সম্পত্তি কেৱল ব্যৱসায়ত ব্যৱহৃত, আৰু ব্যৱসায় হিচাপৰ বহীত চলে, অনুমানভিত্তিক কৰ (presumptive tax) ত নহয়। অৱক্ষয় বছৰৰ লাভলৈকেহে (ধাৰা 33(11))।' + ' ' + SHORT,
    secs=[
        ('ই কেনেকৈ কাম কৰে', [
            'একে প্ৰকাৰৰ সম্পত্তি মিলি এটা ব্লক, যাৰ লিখিত মূল্যত তাৰ হাৰত অৱক্ষয় পোৱা যায় (ধাৰা 33(3), নিয়ম 25 আৰু Appendix I)। বছৰত কিনি {d} দিনতকৈ কম ব্যৱহৃত সম্পত্তিয়ে সেই বছৰ আধা হাৰ পায় (ধাৰা 33(4))।'.format(d=_R['halfDays']),
            'বিক্ৰী মূল্য, লেতেৰা মূল্যকে ধৰি, ব্লকৰ মূল্যৰ পৰা বাদ যায়, কিন্তু শূন্যৰ তললৈ নহয় (ধাৰা 41(1)(c))। আমি ইয়াক প্ৰথমে সম্পূৰ্ণ হাৰৰ মূল্যৰ পৰা, তাৰ পিছত আধা হাৰৰ সম্পত্তিৰ পৰা বাদ দিওঁ, ৰিটাৰ্ণৰ অৱক্ষয় অনুসূচীত হৈ অহাৰ দৰে; আপোনাৰ কৰ পৰামৰ্শদাতাৰ সৈতে মিলাই লওক।',
            'বিক্ৰী মূল্য আৰম্ভণিৰ মূল্য, বছৰত কিনা সম্পত্তি আৰু বিক্ৰীৰ খৰচ মিলাই তাতকৈ বেছি হ’লে, যিমান বেছি সেয়া চুটিম্যাদী মূলধনী লাভ, সম্পত্তি যিমান দিনেই ৰাখক (ধাৰা 74(2))।',
            'ব্লকৰ সকলো সম্পত্তি বিক্ৰী হ’লে সেই বছৰ অৱক্ষয় নাই: বিক্ৰী মূল্যৰ পৰা বিক্ৰীৰ খৰচ, আৰম্ভণিৰ মূল্য আৰু বছৰৰ কিনা বাদ দি যি থাকে সেয়া চুটিম্যাদী মূলধনী লাভ বা লোকচান (ধাৰা 74(3))।',
        ]),
        ('প্ৰশ্ন', [
            'দহ বছৰ পুৰণা যন্ত্ৰ চুটিম্যাদী সম্পত্তি কিয়? ধাৰা 74 এ অৱক্ষয় পোৱা সম্পত্তিৰ ব্লকৰ সকলো লাভ চুটিম্যাদী বুলি ধৰে, গতিকে দীঘলীয়া ম্যাদৰ হাৰ নাই।',
            'বিক্ৰীৰ খৰচে ব্লকৰ মূল্য কমায় নেকি? নকমায়। ব্লকৰ পৰা কেৱল বিক্ৰী মূল্য বাদ যায় (ধাৰা 41(1)(c)); খৰচ কেৱল লাভ উলিওৱাৰ সময়ত গণনা হয় (ধাৰা 74(2)(a))।',
            'উৎপাদকসকলে নতুন যন্ত্ৰপাতিত পোৱা অতিৰিক্ত অৱক্ষয় (ধাৰা 33(8)) ইয়াত ধৰা হোৱা নাই।',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'সম্পত্তিৰ ব্লক (block of assets)',
    'Kind of asset (its depreciation rate)':
        'সম্পত্তিৰ প্ৰকাৰ (ইয়াৰ অৱক্ষয়ৰ হাৰ)',
    'Machinery and plant, general (15%)':
        'যন্ত্ৰপাতি আৰু প্লাণ্ট, সাধাৰণ (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'ৰবৰ আৰু প্লাষ্টিকৰ বস্তু তৈয়াৰ কৰা কাৰখানাৰ ছাঁচ (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'প্ৰদূষণ নিয়ন্ত্ৰণ, শক্তি সঞ্চয় বা নৱীকৰণযোগ্য শক্তিৰ প্লাণ্ট (40%)',
    'Computers and computer software (40%)':
        'কম্পিউটাৰ আৰু কম্পিউটাৰ ছফ্টৱেৰ (40%)',
    'Motor cars not run on hire (15%)':
        'ভাড়াত নচলা মটৰ গাড়ী (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'ভাড়াত চলা বাছ, লৰী আৰু টেক্সী (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'মূলতঃ বসবাসৰ নহয় এনে ঘৰ, যেনে কাৰখানা, হোটেল বা গুদাম (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'মূলতঃ বসবাসৰ ঘৰ, হোটেল বা ব’ৰ্ডিং হাউছ নহয় (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'সম্পূৰ্ণ অস্থায়ী গাঁথনি, যেনে কাঠৰ (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'আচবাব আৰু ফিটিং, বৈদ্যুতিক ফিটিংকে ধৰি (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'ন’-হাউ, পেটেণ্ট, কপীৰাইট, ট্ৰেডমাৰ্ক, অনুজ্ঞাপত্ৰ, ফ্ৰেঞ্চাইজ (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'হাৰ আয়কৰ নিয়ম, 2026 ৰ পৰিশিষ্ট I (Appendix I) ৰ পৰা',
    'Written-down value on 1 April 2026':
        '1 এপ্ৰিল 2026 ত লিখিত মূল্য (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'বছৰৰ আৰম্ভণিতে ব্লকৰ মূল্য: যোৱা বছৰৰ শেষ মূল্য, তাৰ অৱক্ষয়ৰ পিছত',
    'Bought during the year':
        'বছৰত কিনা',
    'First asset bought: cost':
        'প্ৰথম কিনা সম্পত্তি: খৰচ',
    'What it cost, with freight and installation':
        'ইয়াৰ খৰচ, পৰিবহণ আৰু বহুওৱা খৰচকে ধৰি',
    'Date it was first put to use':
        'প্ৰথমবাৰ ব্যৱহাৰ আৰম্ভ হোৱা তাৰিখ',
    'Between 1 April 2026 and 31 March 2027':
        '1 এপ্ৰিল 2026 আৰু 31 মাৰ্চ 2027 ৰ ভিতৰত',
    'Second asset bought: cost':
        'দ্বিতীয় কিনা সম্পত্তি: খৰচ',
    'Leave blank if none':
        'নাথাকিলে খালী ৰাখক',
    'Date the second asset was first put to use':
        'দ্বিতীয় সম্পত্তিৰ প্ৰথমবাৰ ব্যৱহাৰ আৰম্ভ হোৱা তাৰিখ',
    'Sold during the year':
        'বছৰত বিক্ৰী কৰা',
    'Sale price':
        'বিক্ৰী মূল্য',
    'What you got for the assets of this block you sold, with any scrap value':
        'এই ব্লকৰ বিক্ৰী কৰা সম্পত্তিৰ বাবে পোৱা ধন, লেতেৰা (scrap) মূল্যকে ধৰি',
    'Selling expenses':
        'বিক্ৰীৰ খৰচ',
    'Brokerage, transport and other costs of the sale only':
        'দালালি, পৰিবহণ আৰু কেৱল বিক্ৰীৰ আন খৰচ',
    'Is anything left in the block after the sale?':
        'বিক্ৰীৰ পিছত ব্লকত কিবা বাকী আছে নেকি?',
    'Yes, some assets remain':
        'হয়, কিছু সম্পত্তি বাকী আছে',
    'No, all were sold':
        'নাই, সকলো বিক্ৰী হ’ল',
    'Your block of assets':
        'আপোনাৰ সম্পত্তিৰ ব্লক',
    'Enter the block’s value, an asset you bought or a sale.':
        'ব্লকৰ মূল্য, কিনা সম্পত্তি বা বিক্ৰী লিখক।',
    'Tax saved on new machinery':
        'নতুন যন্ত্ৰপাতিত কৰ সঞ্চয়',
    'Business expense calculator':
        'ব্যৱসায়ৰ খৰচৰ কেলকুলেটৰ',
    'Work out your advance tax':
        'আপোনাৰ অগ্ৰিম কৰ উলিয়াওক',
    'Enter the date each asset you bought was first put to use.':
        'প্ৰতিটো কিনা সম্পত্তিৰ প্ৰথম ব্যৱহাৰৰ তাৰিখ লিখক।',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'এইটো কৰ বছৰ 2026-27 ৰ হিচাপ: 1 এপ্ৰিল 2026 ৰ পৰা 31 মাৰ্চ 2027 ৰ ভিতৰৰ তাৰিখ লিখক।',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ব্লকৰ সকলো সম্পত্তি বিক্ৰী হ’ল: বিক্ৰী মূল্যৰ পৰা খৰচ আৰু ব্লকৰ মূল্য বাদ দি যি থাকে সেয়া চুটিম্যাদী লাভ, আৰু এই বছৰ অৱক্ষয় নাই (ধাৰা 74(3))।',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'বিক্ৰী মূল্য ব্লকৰ মূল্য আৰু বিক্ৰীৰ খৰচ মিলাই তাতকৈ বেছি: যিমান বেছি, সেয়া চুটিম্যাদী লাভ, সম্পত্তি যিমান দিনেই ৰাখক (ধাৰা 74(2))।',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ব্লকৰ সকলো সম্পত্তি তাৰ মূল্য আৰু খৰচতকৈ কমত বিক্ৰী হ’ল: পাৰ্থক্যটো চুটিম্যাদী লোকচান, আৰু এই বছৰ অৱক্ষয় নাই (ধাৰা 74(3))।',
    'No gain or loss: the block ends':
        'লাভো নাই, লোকচানো নাই: ব্লক শেষ',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ব্লকৰ সকলো সম্পত্তি ঠিক তাৰ মূল্য আৰু খৰচৰ সমানত বিক্ৰী হ’ল, গতিকে এই বছৰ অৱক্ষয় নাই (ধাৰা 74(3))।',
    'No depreciation and no gain for 2026-27':
        '2026-27 ত অৱক্ষয়ো নাই, লাভো নাই',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'বিক্ৰী মূল্যই ব্লকৰ মূল্য সম্পূৰ্ণ শেষ কৰিলে, কিন্তু ব্লকৰ মূল্য আৰু বিক্ৰীৰ খৰচ মিলাই তাতকৈ বেছি নহ’ল।',
    'Rate for this block':
        'এই ব্লকৰ হাৰ',
    'Depreciation for 2026-27':
        '2026-27 ৰ অৱক্ষয়',
    'Written-down value on 31 March 2027':
        '31 মাৰ্চ 2027 ত লিখিত মূল্য (WDV)',
    'Short-term capital gain':
        'চুটিম্যাদী মূলধনী লাভ',
    'Short-term capital loss':
        'চুটিম্যাদী মূলধনী লোকচান',
    'As you entered':
        'আপুনি লিখাৰ দৰে',
    'First asset bought':
        'প্ৰথম কিনা সম্পত্তি',
    'Second asset bought':
        'দ্বিতীয় কিনা সম্পত্তি',
    'Less: sale price':
        'বাদ: বিক্ৰী মূল্য',
    'Section 41(1)(c)':
        'ধাৰা 41(1)(c)',
    'Depreciation at the full rate':
        'সম্পূৰ্ণ হাৰত অৱক্ষয়',
    'Depreciation at half the rate':
        'আধা হাৰত অৱক্ষয়',
    'Less: selling expenses':
        'বাদ: বিক্ৰীৰ খৰচ',
    'Section 74(2)(a)':
        'ধাৰা 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'বাদ: কিনা সম্পত্তিকে ধৰি ব্লকৰ মূল্য',
    'Section 74(3)(a)':
        'ধাৰা 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'ধাৰা 74(2)(b) আৰু (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'অৱক্ষয় কেৱল বছৰৰ ব্যৱসায়িক লাভলৈকে লোৱা যায়; বাকীখিনি পিছৰ বছৰলৈ যায় (ধাৰা 33(11))।',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ব্লকটো শূন্য মূল্যত থাকে: এই প্ৰকাৰৰ সম্পত্তি আকৌ কিনিলেহে ইয়াত আকৌ অৱক্ষয় পোৱা যাব।',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'অৱক্ষয় পোৱা সম্পত্তিৰ ব্লকত লাভ সদায় চুটিম্যাদী, সম্পত্তি যিমান দিনেই ৰাখক, গতিকে দীঘলীয়া ম্যাদৰ হাৰ নালাগে (ধাৰা 74(2) আৰু (3))।',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'বিক্ৰীৰ খৰচে ব্লকৰ মূল্য নকমায়; লাভ হ’লেহে ইয়াক গণনা কৰা হয় (ধাৰা 74(2)(a))।',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 ৰ অৱক্ষয়: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 মাৰ্চ 2027 ত ব্লকৰ মূল্য $1, অহা বছৰ ইয়াৰ পৰাই আৰম্ভ।'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'চুটিম্যাদী মূলধনী লাভ: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'চুটিম্যাদী মূলধনী লোকচান: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 দিন ব্যৱহাৰ: আধা হাৰ'),
    ('^(\\d+) days in use: full rate$',
     '$1 দিন ব্যৱহাৰ: সম্পূৰ্ণ হাৰ'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'বিক্ৰী মূল্য প্ৰথমে সম্পূৰ্ণ হাৰৰ মূল্যৰ পৰা, তাৰ পিছত $1 দিনতকৈ কম ব্যৱহৃত সম্পত্তিৰ পৰা বাদ দিয়া হৈছে, ৰিটাৰ্ণৰ অৱক্ষয় অনুসূচীত হৈ অহাৰ দৰে।'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
