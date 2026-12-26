"""Assamese page as/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/bonus_dividend_stripping.py (the form and the page; the months of
section 175(8) and (9) in RULES, read here too), static/t/bonus-strip.js (the results). Generated for round 64 from
one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2
from tools.bonus_dividend_stripping import RULES

# The months, from the English page's data: bought 3 months before; sold 3 (securities) or 9 (units) after; bonus 9.
_F = dict(P=RULES["pre"], S=RULES["sec"], U=RULES["unit"], B=RULES["bonus"])

PAGE = dict(
    name='বোনাছ আৰু ডিভিডেণ্ড ষ্ট্ৰিপিং পৰীক্ষা',
    title='বোনাছ আৰু ডিভিডেণ্ড ষ্ট্ৰিপিং: আপোনাৰ লোকচান গণনা নহ’বনে? (ধাৰা 175), অসমীয়াত' + " | " + C.SITE_NAME,
    desc='ৰেকৰ্ড তাৰিখৰ ঠিক আগতে শ্বেয়াৰ বা ইউনিট কিনি লোকচানত বিক্ৰী কৰিলে? চাওক ধাৰা 175-এ লোকচান এৰি দিয়ে নেকি আৰু বোনাছ ইউনিটৰ খৰচ কিমান হয়।',
    blurb='ৰেকৰ্ড তাৰিখৰ আগতে কিনি লোকচানত বেচিলে? লোকচান গণনা হ’ব নেকি আৰু বোনাছ ইউনিটৰ খৰচ চাওক।',
    h1='বোনাছ আৰু ডিভিডেণ্ড ষ্ট্ৰিপিং পৰীক্ষা',
    lede='বছৰ শেষ হোৱাৰ আগতে লোকচান বুক কৰিছে নেকি? ৰেকৰ্ড তাৰিখৰ ঠিক আগতে কিনা আৰু তাৰ পিছতে সোনকালে বেচা শ্বেয়াৰ বা ইউনিটৰ লোকচান গণনা নহ’বও পাৰে। তাৰিখ আৰু ধন দিয়ক আৰু চাওক ধাৰা 175 প্ৰযোজ্য হয় নেকি, লোকচানৰ কিমান অংশ এৰা হয়, কিমান গণনা হয়, আৰু বোনাছ শ্বেয়াৰ বা ইউনিটে কিমান খৰচ পায়।',
    small='আয়কৰ আইন, 2025ৰ ধাৰা 175(8)ৰ পৰা (10) অনুসৰি, কৰ বৰ্ষ 2026-27 বা তাৰ পিছৰ বিক্ৰীৰ বাবে। ডিভিডেণ্ড বা আয় আপোনাৰ বাবে কৰমুক্ত আছিল নে নাই, সেয়া আপোনাৰ উত্তৰ; এই পৃষ্ঠাই সেয়া পৰীক্ষা নকৰে।' + " " + SHORT,
    secs=[
        ('হিচাপ কেনেকৈ হয়', [
            'কিনাৰ সময়সীমা: ৰেকৰ্ড তাৰিখৰ {P} মাহ আগৰ পৰা ৰেকৰ্ড তাৰিখলৈ। বেচাৰ সময়সীমা: ৰেকৰ্ড তাৰিখৰ পৰা, ডিভিডেণ্ড বা আয়ৰ ক্ষেত্ৰত শ্বেয়াৰ আৰু অন্য চিকিউৰিটিৰ বাবে {S} মাহ, ইউনিটৰ বাবে {U} মাহ, আৰু বোনাছত {B} মাহলৈ। যিকোনো সময়সীমাৰ বাহিৰত নিয়ম প্ৰযোজ্য নহয় আৰু আপোনাৰ লোকচান গণনা হয়।'.format(**_F),
            'ডিভিডেণ্ড বা আয়: আয়কৰ আইন, 2025ৰ ধাৰা 175(8)-এ লোকচান তেতিয়াহে এৰে যেতিয়া সেই ডিভিডেণ্ড বা আয় আপোনাৰ বাবে কৰমুক্ত আছিল, আৰু কেৱল সেই ধনলৈকে। বাকী লোকচান গণনা হয়।',
            'বোনাছ: বিক্ৰীৰ দিনা আপোনাৰ হাতত কিছু বোনাছ শ্বেয়াৰ বা ইউনিট থাকিলে ধাৰা 175(9)-এ গোটেই লোকচান এৰি দিয়ে। ধাৰা 175(10)-এ এই লোকচানক সেই বোনাছ শ্বেয়াৰ বা ইউনিটৰ খৰচ কৰি দিয়ে, গতিকে সেইবোৰ বেচোঁতে ই ঘূৰি আহে।',
        ]),
        ('এইবোৰ চাই লওক', [
            'ৰেকৰ্ড তাৰিখত বা কোনো সময়সীমাৰ শেষ দিনা কিনা বা বেচা ইয়াত সময়সীমাৰ ভিতৰত ধৰা হৈছে; দিন কেনেকৈ গণিব লাগে আইনে কোৱা নাই, গতিকে এদিনৰ ব্যৱধানে সন্দেহ আঁতৰায়। খৰচ সকলো বোনাছ শ্বেয়াৰ বা ইউনিটত সমানে ভাগ কৰা হৈছে।',
            'ডিভিডেণ্ড আৰু মিউচুৱেল ফাণ্ডৰ আয়ত সাধাৰণতে আপোনাৰ হাতত কৰ লাগে; তেতিয়া ধাৰা 175(8) প্ৰযোজ্য নহয়। 1 এপ্ৰিল 2026ৰ আগৰ বিক্ৰীৰ বাবে আয়কৰ আইন, 1961ৰ ধাৰা 94(7) আৰু (8)ত একে ধৰণৰ নিয়ম আছিল।',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'আপুনি কি কিনিলে আৰু বেচিলে',
    'What came on the record date?':
        'ৰেকৰ্ড তাৰিখত কি আহিল?',
    'A dividend or income':
        'ডিভিডেণ্ড বা আয়',
    'Bonus shares or units':
        'বোনাছ শ্বেয়াৰ বা ইউনিট',
    'What did you buy?':
        'আপুনি কি কিনিছিল?',
    'Shares or other securities':
        'শ্বেয়াৰ বা অন্য চিকিউৰিটি',
    'Units':
        'ইউনিট',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'ইউনিট: মিউচুৱেল ফাণ্ড, REIT বা InvIT, বা AIFৰ',
    'Date you bought':
        'কিনা তাৰিখ',
    'Record date':
        'ৰেকৰ্ড তাৰিখ',
    'The date the company or fund fixed for the dividend, income or bonus':
        'কোম্পানী বা ফাণ্ডে ডিভিডেণ্ড, আয় বা বোনাছৰ বাবে ঠিক কৰা তাৰিখ',
    'Date you sold':
        'বেচা তাৰিখ',
    'Leave it blank to see what happens if you sell today.':
        'খালী ৰাখিলে আজি বেচিলে কি হয় দেখা যাব।',
    'The amounts':
        'ধনৰাশি',
    'Loss on the sale':
        'বিক্ৰীত লোকচান',
    'What you paid for the shares or units you sold, minus what you got for them':
        'বেচা শ্বেয়াৰ বা ইউনিটৰ বাবে আপুনি দিয়া ধনৰ পৰা বিক্ৰীত পোৱা ধন বাদ দি',
    'Dividend or income received on them':
        'সেইবোৰৰ ওপৰত পোৱা ডিভিডেণ্ড বা আয়',
    'Dividend: what was paid on the shares or units you sold':
        'ডিভিডেণ্ড: বেচা শ্বেয়াৰ বা ইউনিটৰ ওপৰত যি দিয়া হৈছিল',
    'Was that dividend or income exempt from tax for you?':
        'সেই ডিভিডেণ্ড বা আয় আপোনাৰ বাবে কৰমুক্ত আছিল নেকি?',
    'No, it is taxed':
        'নহয়, তাত কৰ লাগে',
    'Yes, it is exempt':
        'হয়, কৰমুক্ত',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'ডিভিডেণ্ড আৰু মিউচুৱেল ফাণ্ডৰ আয় সাধাৰণতে আপোনাৰ আয়ত যোগ হয় আৰু তাত কৰ লাগে',
    'Bonus shares or units you still hold on the sale day':
        'বিক্ৰীৰ দিনা আপোনাৰ হাতত থকা বোনাছ শ্বেয়াৰ বা ইউনিট',
    'Bonus: how many of the free ones you kept':
        'বোনাছ: বিনামূলীয়াকৈ পোৱাবোৰৰ কিমানটা ৰাখিছে',
    'Enter the date you bought, the record date and the date you sold.':
        'কিনা তাৰিখ, ৰেকৰ্ড তাৰিখ আৰু বেচা তাৰিখ দিয়ক।',
    'Is the loss ignored?':
        'লোকচান গণনা নহয় নেকি?',
    'Plan your tax-loss harvesting':
        'টেক্স-লছ হাৰ্ভেষ্টিঙৰ পৰিকল্পনা কৰক',
    'Tax on your dividends':
        'আপোনাৰ ডিভিডেণ্ডৰ ওপৰত কৰ',
    'The rules did not load. Reload the page.':
        'নিয়ম ল’ড নহ’ল। পৃষ্ঠাটো আকৌ খোলক।',
    'The sale date is before the date you bought.':
        'বেচা তাৰিখ কিনা তাৰিখৰ আগৰ।',
    'The amount can’t be below zero.':
        'ধন শূন্যতকৈ কম হ’ব নোৱাৰে।',
    'Enter your loss on the sale.':
        'বিক্ৰীত আপোনাৰ লোকচান দিয়ক।',
    'No sale date entered, so today’s date is used.':
        'বেচা তাৰিখ দিয়া হোৱা নাই, গতিকে আজিৰ তাৰিখ লোৱা হৈছে।',
    'You bought after the record date, so this record date does not touch the sale.':
        'আপুনি ৰেকৰ্ড তাৰিখৰ পিছত কিনিছে, গতিকে এই ৰেকৰ্ড তাৰিখে এই বিক্ৰীক নুচুৱে।',
    'You sold before the record date.':
        'আপুনি ৰেকৰ্ড তাৰিখৰ আগতে বেচিছে।',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'ডিভিডেণ্ড বা আয়ত আপোনাৰ হাতত কৰ লাগে, গতিকে ধাৰা 175(8) প্ৰযোজ্য নহয়।',
    'No dividend or income was received on these, so nothing is ignored.':
        'এইবোৰৰ ওপৰত কোনো ডিভিডেণ্ড বা আয় পোৱা নাই, গতিকে একো এৰা নহয়।',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'আপোনাৰ হাতত আৰু কোনো বোনাছ শ্বেয়াৰ বা ইউনিট নাই, গতিকে ধাৰা 175(9) প্ৰযোজ্য নহয়।',
    'Exempt dividend or income':
        'কৰমুক্ত ডিভিডেণ্ড বা আয়',
    'Dividend or income (taxed)':
        'ডিভিডেণ্ড বা আয় (কৰযোগ্য)',
    'Loss ignored':
        'এৰা লোকচান',
    'Loss you can still set off':
        'আপুনি এতিয়াও সমন্বয় (set off) কৰিব পৰা লোকচান',
    'Cost of the bonus shares or units you hold':
        'আপোনাৰ হাতত থকা বোনাছ শ্বেয়াৰ বা ইউনিটৰ খৰচ',
    'Cost per bonus share or unit':
        'প্ৰতিটো বোনাছ শ্বেয়াৰ বা ইউনিটৰ খৰচ',
    'Buying window':
        'কিনাৰ সময়সীমা',
    'Selling window':
        'বেচাৰ সময়সীমা',
    'Safe to sell from':
        'এই তাৰিখৰ পৰা বেচা সুৰক্ষিত',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'ধাৰা 175(9) প্ৰযোজ্য: গোটেই লোকচান এৰা হয় আৰু সেয়া আপোনাৰ বোনাছ শ্বেয়াৰ বা ইউনিটৰ খৰচ হৈ পৰে।',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'ধাৰা 175(8) প্ৰযোজ্য: কৰমুক্ত ডিভিডেণ্ড বা আয়ৰ ধনলৈকে লোকচান এৰা হয়।',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'লোকচানৰ কেৱল কৰমুক্ত ডিভিডেণ্ড বা আয়লৈকে অংশ এৰা হয়; বাকীখিনি মূলধনী লোকচান হিচাপে গণনা হয়।',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'বোনাছ শ্বেয়াৰ বা ইউনিট বেচোঁতে এই খৰচ বিক্ৰী মূল্যৰ পৰা বাদ যাব, গতিকে এৰা লোকচান তেতিয়া ঘূৰি আহে।',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'খৰচ বোনাছ শ্বেয়াৰ বা ইউনিটত কেনেকৈ ভাগ কৰিব লাগে আইনে কোৱা নাই; ইয়াত সমানে ভাগ কৰা হৈছে।',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'ৰেকৰ্ড তাৰিখত, বা কোনো সময়সীমাৰ শেষ দিনা কিনা বা বেচা ইয়াত সময়সীমাৰ ভিতৰত ধৰা হৈছে; দিন কেনেকৈ গণিব লাগে আইনে কোৱা নাই।',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1ত কিনা, কিনাৰ সময়সীমাৰ আগতে, যি $2ত আৰম্ভ হয়।'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1ত বেচা, বেচাৰ সময়সীমাৰ পিছত, যি $2ত শেষ হয়।'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'আপোনাৰ লোকচান গণনা হয়: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'এৰা লোকচান: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'কৰ বৰ্ষ $1ত এই লোকচান বুক কৰিলে কাম নহয়: ই এৰা হয়। $2ৰ পৰা বিক্ৰী নিয়মৰ বাহিৰত, কৰ বৰ্ষ $3ত।'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1ৰ পৰা বিক্ৰী নিয়মৰ বাহিৰত আৰু তথাপি কৰ বৰ্ষ $2তে পৰে।'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1ৰ আগৰ বিক্ৰীৰ বাবে আয়কৰ আইন, $2ৰ ধাৰা 94(7) আৰু (8)ত একে ধৰণৰ নিয়ম আছিল।'),
    (r"^" + D + r" to " + D + r"$",
     '$1ৰ পৰা $2লৈ'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'কিনাৰ সময়সীমা: $1ৰ পৰা $2লৈ'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'বেচাৰ সময়সীমা: $1ৰ পৰা $2লৈ'),
    (r"^Safe to sell from: " + D + r"$",
     'এই তাৰিখৰ পৰা বেচা সুৰক্ষিত: $1'),
]
