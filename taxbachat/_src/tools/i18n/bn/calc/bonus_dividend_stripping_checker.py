"""Bengali page bn/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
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
    name='বোনাস ও ডিভিডেন্ড স্ট্রিপিং যাচাই',
    title='বোনাস ও ডিভিডেন্ড স্ট্রিপিং: আপনার লোকসান কি ধরা হবে না? (ধারা 175), বাংলায়' + " | " + C.SITE_NAME,
    desc='রেকর্ড তারিখের ঠিক আগে শেয়ার বা ইউনিট কিনে লোকসানে বেচেছেন? দেখুন ধারা 175 লোকসান ধরে কি না, আর বোনাস ইউনিটের খরচ কত হয়।',
    blurb='রেকর্ড তারিখের আগে কিনে লোকসানে বেচেছেন? দেখুন লোকসান ধরা হবে কি না, আর বোনাস ইউনিটের খরচ।',
    h1='বোনাস ও ডিভিডেন্ড স্ট্রিপিং যাচাই',
    lede='বছর শেষের আগে লোকসান দেখাচ্ছেন? রেকর্ড তারিখের ঠিক আগে কেনা আর তার কিছু পরেই বেচা শেয়ার বা ইউনিটের লোকসান ধরা না-ও হতে পারে। তারিখ আর অঙ্ক দিন, দেখুন ধারা 175 খাটে কি না, লোকসানের কতটা ধরা হয় না, কতটা ধরা হয়, আর বোনাস শেয়ার বা ইউনিট কত খরচ পায়।',
    small='আয়কর আইন, 2025-এর ধারা 175(8) থেকে (10) অনুযায়ী, কর বছর 2026-27 বা তার পরের বিক্রির জন্য। ডিভিডেন্ড বা আয় আপনার ক্ষেত্রে করমুক্ত ছিল কি না, সেটা আপনার উত্তর; এই পাতা তা যাচাই করে না।' + " " + SHORT,
    secs=[
        ('হিসাব কীভাবে হয়', [
            'কেনার সময়সীমা: রেকর্ড তারিখের {P} মাস আগে থেকে রেকর্ড তারিখ পর্যন্ত। বেচার সময়সীমা: রেকর্ড তারিখ থেকে, ডিভিডেন্ড বা আয়ের ক্ষেত্রে শেয়ার ও অন্য সিকিউরিটির জন্য {S} মাস, ইউনিটের জন্য {U} মাস, আর বোনাসে {B} মাস পর্যন্ত। কোনো একটি সময়সীমার বাইরে হলে নিয়ম খাটে না, আপনার লোকসান ধরা হয়।'.format(**_F),
            'ডিভিডেন্ড বা আয়: আয়কর আইন, 2025-এর ধারা 175(8) লোকসান তখনই ধরে না যখন সেই ডিভিডেন্ড বা আয় আপনার জন্য করমুক্ত ছিল, আর কেবল সেই অঙ্ক পর্যন্ত। বাকি লোকসান ধরা হয়।',
            'বোনাস: বিক্রির দিন আপনার কাছে কিছু বোনাস শেয়ার বা ইউনিট থাকলে ধারা 175(9) পুরো লোকসানই ধরে না। ধারা 175(10) এই লোকসানকে সেই বোনাস শেয়ার বা ইউনিটের খরচ বানিয়ে দেয়, তাই সেগুলো বেচার সময় এটা ফিরে আসে।',
        ]),
        ('যা দেখে নেবেন', [
            'রেকর্ড তারিখে বা কোনো সময়সীমার শেষ দিনে কেনা বা বেচা এখানে সময়সীমার ভেতরে ধরা হয়েছে; আইন বলে না দিন কীভাবে গোনা হবে, তাই এক দিনের ফাঁক রাখলে সন্দেহ থাকে না। খরচ সব বোনাস শেয়ার বা ইউনিটে সমান ভাগ করা হয়েছে।',
            'ডিভিডেন্ড আর মিউচুয়াল ফান্ডের আয়ে সাধারণত আপনার হাতে কর বসে; তখন ধারা 175(8) খাটে না। 1 এপ্রিল 2026-এর আগের বিক্রির জন্য আয়কর আইন, 1961-এর ধারা 94(7) ও (8)-এ একই ধরনের নিয়ম ছিল।',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'আপনি কী কিনেছেন আর বেচেছেন',
    'What came on the record date?':
        'রেকর্ড তারিখে কী এসেছে?',
    'A dividend or income':
        'ডিভিডেন্ড বা আয়',
    'Bonus shares or units':
        'বোনাস শেয়ার বা ইউনিট',
    'What did you buy?':
        'আপনি কী কিনেছিলেন?',
    'Shares or other securities':
        'শেয়ার বা অন্য সিকিউরিটি',
    'Units':
        'ইউনিট',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'ইউনিট: মিউচুয়াল ফান্ড, REIT বা InvIT, কিংবা AIF-এর',
    'Date you bought':
        'কেনার তারিখ',
    'Record date':
        'রেকর্ড তারিখ',
    'The date the company or fund fixed for the dividend, income or bonus':
        'কোম্পানি বা ফান্ড ডিভিডেন্ড, আয় বা বোনাসের জন্য যে তারিখ ঠিক করেছে',
    'Date you sold':
        'বেচার তারিখ',
    'Leave it blank to see what happens if you sell today.':
        'ফাঁকা রাখলে দেখা যাবে আজ বেচলে কী হয়।',
    'The amounts':
        'অঙ্কগুলো',
    'Loss on the sale':
        'বিক্রিতে লোকসান',
    'What you paid for the shares or units you sold, minus what you got for them':
        'বেচা শেয়ার বা ইউনিটের জন্য যা দিয়েছিলেন, তা থেকে বিক্রিতে যা পেয়েছেন বাদ দিয়ে',
    'Dividend or income received on them':
        'সেগুলোর ওপর পাওয়া ডিভিডেন্ড বা আয়',
    'Dividend: what was paid on the shares or units you sold':
        'ডিভিডেন্ড: বেচা শেয়ার বা ইউনিটের ওপর যা দেওয়া হয়েছে',
    'Was that dividend or income exempt from tax for you?':
        'সেই ডিভিডেন্ড বা আয় কি আপনার জন্য করমুক্ত ছিল?',
    'No, it is taxed':
        'না, তাতে কর বসে',
    'Yes, it is exempt':
        'হ্যাঁ, করমুক্ত',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'ডিভিডেন্ড আর মিউচুয়াল ফান্ডের আয় সাধারণত আপনার আয়ে যোগ হয় আর তাতে কর বসে',
    'Bonus shares or units you still hold on the sale day':
        'বিক্রির দিন আপনার কাছে থাকা বোনাস শেয়ার বা ইউনিট',
    'Bonus: how many of the free ones you kept':
        'বোনাস: বিনামূল্যে পাওয়াগুলোর কতগুলো রেখেছেন',
    'Enter the date you bought, the record date and the date you sold.':
        'কেনার তারিখ, রেকর্ড তারিখ আর বেচার তারিখ দিন।',
    'Is the loss ignored?':
        'লোকসান কি ধরা হয় না?',
    'Plan your tax-loss harvesting':
        'ট্যাক্স-লস হার্ভেস্টিংয়ের পরিকল্পনা করুন',
    'Tax on your dividends':
        'আপনার ডিভিডেন্ডে কর',
    'The rules did not load. Reload the page.':
        'নিয়ম লোড হয়নি। পাতাটি আবার খুলুন।',
    'The sale date is before the date you bought.':
        'বেচার তারিখ কেনার তারিখের আগে।',
    'The amount can’t be below zero.':
        'অঙ্ক শূন্যের কম হতে পারে না।',
    'Enter your loss on the sale.':
        'বিক্রিতে আপনার লোকসান দিন।',
    'No sale date entered, so today’s date is used.':
        'বেচার তারিখ দেওয়া হয়নি, তাই আজকের তারিখ ধরা হয়েছে।',
    'You bought after the record date, so this record date does not touch the sale.':
        'আপনি রেকর্ড তারিখের পরে কিনেছেন, তাই এই রেকর্ড তারিখ এই বিক্রিকে ছোঁয় না।',
    'You sold before the record date.':
        'আপনি রেকর্ড তারিখের আগে বেচেছেন।',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'ডিভিডেন্ড বা আয়ে আপনার হাতে কর বসে, তাই ধারা 175(8) খাটে না।',
    'No dividend or income was received on these, so nothing is ignored.':
        'এগুলোর ওপর কোনো ডিভিডেন্ড বা আয় পাননি, তাই কিছুই বাদ যায় না।',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'আপনার কাছে আর কোনো বোনাস শেয়ার বা ইউনিট নেই, তাই ধারা 175(9) খাটে না।',
    'Exempt dividend or income':
        'করমুক্ত ডিভিডেন্ড বা আয়',
    'Dividend or income (taxed)':
        'ডিভিডেন্ড বা আয় (করযোগ্য)',
    'Loss ignored':
        'যে লোকসান ধরা হয় না',
    'Loss you can still set off':
        'যে লোকসান এখনও সমন্বয় (set off) করতে পারেন',
    'Cost of the bonus shares or units you hold':
        'আপনার কাছে থাকা বোনাস শেয়ার বা ইউনিটের খরচ',
    'Cost per bonus share or unit':
        'প্রতিটি বোনাস শেয়ার বা ইউনিটের খরচ',
    'Buying window':
        'কেনার সময়সীমা',
    'Selling window':
        'বেচার সময়সীমা',
    'Safe to sell from':
        'এই তারিখ থেকে বেচা নিরাপদ',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'ধারা 175(9) খাটে: পুরো লোকসান ধরা হয় না, তা আপনার বোনাস শেয়ার বা ইউনিটের খরচ হয়ে যায়।',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'ধারা 175(8) খাটে: করমুক্ত ডিভিডেন্ড বা আয়ের অঙ্ক পর্যন্ত লোকসান ধরা হয় না।',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'লোকসানের কেবল করমুক্ত ডিভিডেন্ড বা আয় পর্যন্ত অংশটুকু ধরা হয় না; বাকিটা মূলধনী লোকসান হিসেবে ধরা হয়।',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'বোনাস শেয়ার বা ইউনিট বেচলে এই খরচ বিক্রির দাম থেকে বাদ যাবে, তাই না-ধরা লোকসান তখন ফিরে আসে।',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'আইন বলে না খরচ বোনাস শেয়ার বা ইউনিটে কীভাবে ভাগ হবে; এখানে সমান ভাগ করা হয়েছে।',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'রেকর্ড তারিখে, বা কোনো সময়সীমার শেষ দিনে কেনা বা বেচা এখানে সময়সীমার ভেতরে ধরা হয়েছে; আইন বলে না দিন কীভাবে গোনা হবে।',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 তারিখে কেনা, কেনার সময়সীমার আগে, যা শুরু $2 তারিখে।'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 তারিখে বেচা, বেচার সময়সীমার পরে, যা শেষ $2 তারিখে।'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'আপনার লোকসান ধরা হয়: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'যে লোকসান ধরা হয় না: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'কর বছর $1-এ এই লোকসান দেখালে কাজ হয় না: তা ধরা হয় না। $2 থেকে বিক্রি নিয়মের বাইরে, কর বছর $3-এ।'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 থেকে বিক্রি নিয়মের বাইরে, আর তবুও কর বছর $2-এর মধ্যে পড়ে।'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1-এর আগের বিক্রির জন্য আয়কর আইন, $2-এর ধারা 94(7) ও (8)-এ একই ধরনের নিয়ম ছিল।'),
    (r"^" + D + r" to " + D + r"$",
     '$1 থেকে $2'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'কেনার সময়সীমা: $1 থেকে $2'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'বেচার সময়সীমা: $1 থেকে $2'),
    (r"^Safe to sell from: " + D + r"$",
     'এই তারিখ থেকে বেচা নিরাপদ: $1'),
]
