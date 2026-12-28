"""Assamese page as/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>উত্তৰাধিকাৰ বা উপহাৰ।</b> আপোনাৰ খৰচ সেইটোৱেই যিটো আগৰ গৰাকীয়ে দিছিল, আৰু তেওঁলোকৰ ৰখা সময় আপোনাৰ বুলি গণনা হয় (আয়কৰ আইন, 2025, ধাৰা 73(1), তালিকাৰ ক্ৰম 1; ধাৰা 2(101)(c) আৰু 90(9)-(10); পুৰণি ধাৰা 49(1) আৰু 2(42A))। 31 জানুৱাৰী 2018 ৰ নিয়ম আগৰ গৰাকীৰ ক্ৰয়ৰ তাৰিখৰ পৰা প্ৰযোজ্য।")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on as/<slug>/ only advance-tax-calculator has a Assamese page, so the other two go up a level.
_NEXT_HI = ("<b>ইয়াৰ পিছত কি কৰিব:</b> <a href=\"../advance-tax-calculator/\">লাভত অগ্ৰিম কৰ লাগিব পাৰে</a> · <a hreflang=\"en-IN\" href=\"../../which-itr-form/\">কোনটো ITR ফৰ্ম? (চুটিম্যাদী লাভ, বা ₹1.25 লাখতকৈ বেছি দীৰ্ঘম্যাদী লাভ থাকিলে সাধাৰণতে ITR-2)</a> · <a hreflang=\"en-IN\" href=\"../../capital-gains-statement-analyser/\">ব্ৰ’কাৰৰ ষ্টেটমেণ্ট আছে নেকি?</a>")

PAGE = dict(
    name="শ্বেয়াৰৰ মূলধনী লাভ (capital gains) কেলকুলেটৰ",
    title=f"শ্বেয়াৰৰ মূলধনী লাভ কেলকুলেটৰ: STCG, LTCG, ₹1.25 লাখৰ ৰেহাই, অসমীয়াত, {Y} | {C.SITE_NAME}",
    desc="বিক্ৰী কৰা শ্বেয়াৰ দিয়ক: প্ৰতিটো বিক্ৰীত লাভ বা লোকচান, চুটিম্যাদী বা দীৰ্ঘম্যাদী, ₹1.25 লাখৰ কৰমুক্ত সীমা, 2018 ৰ খৰচৰ নিয়ম আৰু আপোনাৰ অন্য আয়ৰ ওপৰত লগা কৰ।",
    blurb="বিক্ৰী কৰা শ্বেয়াৰত লাভ বা লোকচান, চুটিম্যাদী বা দীৰ্ঘম্যাদী, ₹1.25 লাখৰ ৰেহাই আৰু কৰ।",
    h1="শ্বেয়াৰৰ মূলধনী লাভ (capital gains) কেলকুলেটৰ",
    lede="আপুনি বিক্ৰী কৰা শ্বেয়াৰ দিয়ক: কেতিয়া কিনিছিল আৰু কেতিয়া বেচিলে, কিমান, আৰু দুয়োটা দাম। আপুনি প্ৰতিটো বিক্ৰীত লাভ বা লোকচান পাব, সেয়া চুটিম্যাদী নে দীৰ্ঘম্যাদী, তাৰ কিমান অংশ কৰমুক্ত, আৰু আপোনাৰ অন্য আয়ৰ ওপৰত তাত কিমান কৰ লাগে।",
    small="ধৰি লোৱা হৈছে যে শ্বেয়াৰ ভাৰতীয় এক্সচেঞ্জত STT দি বিক্ৰী কৰা হৈছে, আপুনি সেইবোৰ ট্ৰেডাৰৰ দৰে নহয়, বিনিয়োগকাৰীৰ দৰে ৰাখে, আৰু আপোনাৰ সকলো বিক্ৰী একেটা কৰ বৰ্ষত। হাৰবোৰ 23 জুলাই 2024 ৰ পৰা হোৱা বিক্ৰীৰ বাবে। " + SHORT,
    secs=[("শ্বেয়াৰৰ কৰ কেনেকৈ উলিওৱা হয়", [
        "লাভ: বিক্ৰীৰ ধন, তাৰ পৰা বিক্ৰীৰ ব্ৰ’কাৰেজ আৰু অন্য মাচুল বাদ, তাৰ পৰা শ্বেয়াৰৰ খৰচ (ক্ৰয়ৰ মাচুলসহ) বাদ। STT বাদ নাযায়।",
        "কিমান মাহ ৰাখিলে: তালিকাভুক্ত (listed) শ্বেয়াৰ 12 মাহতকৈ বেছি ৰাখিলে দীৰ্ঘম্যাদী, তালিকাভুক্ত নোহোৱা (unlisted) 24 মাহতকৈ বেছি। ম্যাদৰ ঠিক শেষ দিনটোত কৰা বিক্ৰী এতিয়াও চুটিম্যাদী।",
        "2018 ৰ নিয়ম: 1 ফেব্ৰুৱাৰী 2018 ৰ আগতে কিনা তালিকাভুক্ত শ্বেয়াৰৰ খৰচ, আপুনি দিয়া দাম আৰু (31 জানুৱাৰী 2018 ৰ দাম আৰু বিক্ৰীৰ দামৰ ভিতৰত কমটো) ৰ ভিতৰত যিটো বেছি, সেইটো ধৰা হয়।",
        "লোকচানৰ সমন্বয়: চুটিম্যাদী লোকচান যিকোনো লাভৰ পৰা বাদ যায়, দীৰ্ঘম্যাদী লোকচান কেৱল দীৰ্ঘম্যাদী লাভৰ পৰা। বাকী থকা লোকচান 8 বছৰলৈ আগবঢ়াই নিব পাৰি, যদি ৰিটাৰ্ণ সময়মতে দাখিল কৰা হয়।",
        "₹1.25 লাখৰ ৰেহাই: তালিকাভুক্ত শ্বেয়াৰ আৰু ইকুইটি ফাণ্ডৰ দীৰ্ঘম্যাদী লাভৰ প্ৰথম ₹1,25,000 প্ৰতি বছৰে কৰমুক্ত। ই বছৰটোৰ সকলো বিক্ৰী আৰু ফাণ্ডৰ বাবে একেটা সীমা।",
        "কৰ: তালিকাভুক্ত শ্বেয়াৰৰ চুটিম্যাদী লাভত 20%, দীৰ্ঘম্যাদীত 12.5%। তালিকাভুক্ত নোহোৱা শ্বেয়াৰৰ চুটিম্যাদী লাভ আপোনাৰ আয়ত যোগ হৈ স্লেবৰ হাৰত। তাৰ পিছত অধিভাৰ (surcharge), এই লাভবোৰত 15% লৈকে সীমিত, আৰু 4% উপকৰ (cess)।"]),
          ("মনত ৰাখক", [
        "₹1.25 লাখ, 2018 ৰ নিয়ম আৰু অধিভাৰৰ 15% সীমা পুৰণি আৰু নতুন দুয়োটা ব্যৱস্থাতে একে। নতুন ব্যৱস্থাত 87A ৰ ৰেহাই (rebate) এ এই লাভবোৰৰ কৰ নকমায়।",
        "নিবাসীৰ অন্য আয় মূল ৰেহাই সীমাতকৈ কম হ’লে বাকী অংশ প্ৰথমে লাভৰ পৰা বাদ যায়।",
        "ডিমেট একাউণ্টৰ শ্বেয়াৰ যি ক্ৰমত কিনা হৈছিল সেই ক্ৰমতে বিক্ৰী হোৱা বুলি ধৰা হয় (প্ৰথমে অহা, প্ৰথমে যোৱা)। বেলেগ বেলেগ দিনত কিনিছিল যদি প্ৰতিটো খেপৰ বাবে এটা শাৰী দিয়ক।",
        "উত্তৰাধিকাৰ বা উপহাৰত পোৱা শ্বেয়াৰ: আগৰ গৰাকীৰ খৰচ আৰু তেওঁলোকৰ ৰখা সময় আপোনাৰ বুলি গণনা হয়।",
        "ইণ্ট্ৰাডে আৰু F&O ৰ লেনদেন ব্যৱসায়ৰ আয়, মূলধনী লাভ নহয়। 2026-27 ৰ পৰা কোম্পানীৰ বাইবেক (buyback) ও মূলধনী লাভ: ইয়াক বাইবেকৰ দামত বিক্ৰীৰ দৰে দিয়ক।"])])

W = {
    "Jan": "জানুৱাৰী", "Feb": "ফেব্ৰুৱাৰী", "Mar": "মাৰ্চ", "Apr": "এপ্ৰিল", "Jun": "জুন", "Jul": "জুলাই", "Aug": "আগষ্ট",
    "Sep": "ছেপ্তেম্বৰ", "Oct": "অক্টোবৰ", "Nov": "নৱেম্বৰ", "Dec": "ডিচেম্বৰ",
    "the purchase date": "ক্ৰয়ৰ তাৰিখ", "the sale date": "বিক্ৰীৰ তাৰিখ", "the quantity": "সংখ্যা",
    "the buy price": "ক্ৰয়ৰ দাম", "the sell price": "বিক্ৰীৰ দাম",
    "long-term, 12.5% over ₹1.25 lakh": "দীৰ্ঘম্যাদী, ₹1.25 লাখৰ ওপৰত 12.5%", "short-term, 20%": "চুটিম্যাদী, 20%",
    "long-term, 12.5%": "দীৰ্ঘম্যাদী, 12.5%", "short-term, slab rate": "চুটিম্যাদী, স্লেবৰ হাৰ",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "শ্বেয়াৰ কেনেকৈ পালে",
    "Did you buy the shares you sold, or inherit them?": "বিক্ৰী কৰা শ্বেয়াৰ আপুনি কিনিছিল, নে উত্তৰাধিকাৰত পাইছিল?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>কিনিছিলোঁ</b>: আপোনাৰ নিজৰ ক্ৰয়ৰ তাৰিখ আৰু দাম দিয়ক। <b>উত্তৰাধিকাৰ, উপহাৰ বা উইলৰ জৰিয়তে পোৱা</b>: আগৰ গৰাকীৰ ক্ৰয়ৰ তাৰিখ আৰু খৰচ দিয়ক, কিয়নো তেওঁলোকৰ ৰখা সময় আৰু খৰচ আপোনাৰ বুলি গণনা হয়।",
    "Bought them": "কিনিছিলোঁ", "Inherited, or got by gift or will": "উত্তৰাধিকাৰ, উপহাৰ বা উইলৰ জৰিয়তে পোৱা",
    "Your sales": "আপোনাৰ বিক্ৰী", "Sale": "বিক্ৰী",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "বিক্ৰী কৰা প্ৰতিটো ক্ৰয়ৰ বাবে এটা শাৰী। বেলেগ বেলেগ দিনত কিনা শ্বেয়াৰ বেচিছে? প্ৰতিটো দিনৰ বাবে এটা শাৰী যোগ কৰক।",
    "Share name": "শ্বেয়াৰৰ নাম", "Optional, to tell the sales apart": "ইচ্ছাধীন, বিক্ৰীবোৰ চিনি পাবলৈ",
    "Kind of share": "শ্বেয়াৰৰ প্ৰকাৰ", "Listed share, bought and sold on an exchange": "তালিকাভুক্ত (listed) শ্বেয়াৰ, এক্সচেঞ্জত কিনা আৰু বেচা",
    "Listed share, STT not paid when you bought it": "তালিকাভুক্ত শ্বেয়াৰ, কিনোঁতে STT দিয়া হোৱা নাছিল", "Unlisted share": "তালিকাভুক্ত নোহোৱা (unlisted) শ্বেয়াৰ",
    "Bought on": "কিনাৰ তাৰিখ", "Sold on": "বেচাৰ তাৰিখ", "Quantity": "সংখ্যা", "Number of shares sold": "বিক্ৰী কৰা শ্বেয়াৰৰ সংখ্যা",
    "Buy price a share": "প্ৰতিটো শ্বেয়াৰৰ ক্ৰয়মূল্য", "₹, without charges. 0 for bonus shares.": "₹, মাচুল অবিহনে। বোনাচ শ্বেয়াৰৰ বাবে 0।",
    "Sell price a share": "প্ৰতিটো শ্বেয়াৰৰ বিক্ৰীমূল্য", "₹, without charges": "₹, মাচুল অবিহনে",
    "Charges and the 2018 price": "মাচুল আৰু 2018 ৰ দাম",
    "Charges when buying": "কিনোঁতে লগা মাচুল", "Brokerage, stamp duty, GST on them. Leave out STT.": "ব্ৰ’কাৰেজ, ষ্টাম্প মাচুল, তাৰ ওপৰত GST। STT যোগ নকৰিব।",
    "Charges when selling": "বেচোঁতে লগা মাচুল", "Brokerage, DP charges, GST on them. Leave out STT.": "ব্ৰ’কাৰেজ, DP মাচুল, তাৰ ওপৰত GST। STT যোগ নকৰিব।",
    "Price on 31 January 2018 a share": "31 জানুৱাৰী 2018 ত প্ৰতিটো শ্বেয়াৰৰ দাম",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "কেৱল 1 ফেব্ৰুৱাৰী 2018 ৰ আগতে কিনা তালিকাভুক্ত শ্বেয়াৰৰ বাবে: সেইদিনাৰ আটাইতকৈ বেছি দাম",
    "Add another sale": "আৰু এটা বিক্ৰী যোগ কৰক",
    "Your income": "আপোনাৰ আয়", "Your other taxable income this year": "এই বছৰ আপোনাৰ অন্য কৰযোগ্য আয়",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "দৰমহা, সুত, ভাড়া আদি, কৰ্তনৰ পিছত, এই লাভবোৰ বাদ দি। নাথাকিলে 0।",
    "Tax regime": "কৰ ব্যৱস্থা",     "Where you live for tax": "কৰৰ বাবে আপুনি ক’ৰ নিবাসী",
    "The rest of your year": "আপোনাৰ বছৰৰ বাকী অংশ",
    "Other long-term gains on listed shares and equity funds this year": "এই বছৰ তালিকাভুক্ত শ্বেয়াৰ আৰু ইকুইটি ফাণ্ডৰ অন্য দীৰ্ঘম্যাদী লাভ",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "আন ঠাইত বিক্ৰী কৰা। ₹1.25 লাখৰ কৰমুক্ত সীমা এই সকলোবোৰৰ মাজত ভাগ হয়।",
    "Other short-term gains on listed shares and equity funds this year": "এই বছৰ তালিকাভুক্ত শ্বেয়াৰ আৰু ইকুইটি ফাণ্ডৰ অন্য চুটিম্যাদী লাভ",
    "Taxed at 20%": "20% হাৰত কৰ",
    "Long-term capital losses brought forward": "আগৰ বছৰৰ পৰা আগবঢ়াই অনা দীৰ্ঘম্যাদী মূলধনী লোকচান",
    "From returns for the last 8 years, filed on time": "যোৱা 8 বছৰৰ সময়মতে দাখিল কৰা ৰিটাৰ্ণৰ পৰা",
    "Short-term capital losses brought forward": "আগৰ বছৰৰ পৰা আগবঢ়াই অনা চুটিম্যাদী মূলধনী লোকচান",
    "Can meet any capital gain": "যিকোনো মূলধনী লাভৰ পৰা বাদ যাব পাৰে",
    "Previous owner’s purchase date": "আগৰ গৰাকীৰ ক্ৰয়ৰ তাৰিখ", "Previous owner’s cost a share": "আগৰ গৰাকীৰ প্ৰতিটো শ্বেয়াৰৰ খৰচ",
    "Previous owner’s charges when buying": "আগৰ গৰাকীয়ে কিনোঁতে লগা মাচুল",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "লাভ আৰু কৰ চাবলৈ এটা বিক্ৰী যোগ কৰক।",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "এটা বিক্ৰী যোগ কৰক: কিনা আৰু বেচাৰ তাৰিখ, সংখ্যা আৰু দুয়োটা দাম।",
    "No tax": "কোনো কৰ নাই", "<em>No tax</em> on these sales": "এই বিক্ৰীত <em>কোনো কৰ নাই</em>",
    "Losses cancel the gains.": "লোকচানে লাভ সমান কৰি দিলে।",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "এই লাভবোৰ তালিকাভুক্ত শ্বেয়াৰ আৰু ইকুইটি ফাণ্ডৰ দীৰ্ঘম্যাদী লাভ, বছৰৰ কৰমুক্ত ₹1.25 লাখৰ ভিতৰত।",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "আপোনাৰ অন্য আয় ইমান কম যে বাকী থকা মূল ৰেহাই সীমা বা ৰেহাই (rebate) এ কৰ সামৰি লয়।",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "তালিকাভুক্ত শ্বেয়াৰ আৰু ইকুইটি ফাণ্ডত আপোনাৰ দীৰ্ঘম্যাদী লাভ ₹1.25 লাখৰ মুক্ত সীমাৰ ভিতৰত।",
    "Held": "কিমান দিন ৰাখিলে", "Taxed as": "কি হিচাপে কৰ", "Cost": "খৰচ", "Sale value less charges": "বিক্ৰীৰ ধনৰ পৰা মাচুল বাদ", "Gain or loss": "লাভ বা লোকচান",
    "Short-term, listed shares (20%)": "চুটিম্যাদী, তালিকাভুক্ত শ্বেয়াৰ (20%)", "Short-term, unlisted shares (your slab rate)": "চুটিম্যাদী, তালিকাভুক্ত নোহোৱা শ্বেয়াৰ (আপোনাৰ স্লেবৰ হাৰ)",
    "Long-term, listed shares": "দীৰ্ঘম্যাদী, তালিকাভুক্ত শ্বেয়াৰ", "Long-term, unlisted shares (12.5%)": "দীৰ্ঘম্যাদী, তালিকাভুক্ত নোহোৱা শ্বেয়াৰ (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "দীৰ্ঘম্যাদী, ₹1.25 লাখৰ ওপৰত 12.5%", "Short-term, 20%": "চুটিম্যাদী, 20%",
    "Long-term, 12.5%": "দীৰ্ঘম্যাদী, 12.5%", "Short-term, slab rate": "চুটিম্যাদী, স্লেবৰ হাৰ",
    "Of which tax-free, up to ₹1.25 lakh a year": "ইয়াৰ কৰমুক্ত অংশ, বছৰত ₹1.25 লাখলৈকে",
    "Your tax with these gains": "এই লাভবোৰৰ সৈতে আপোনাৰ কৰ", "Your tax without them": "এইবোৰ অবিহনে আপোনাৰ কৰ", "Extra tax": "অতিৰিক্ত কৰ",
    "Next steps:": "ইয়াৰ পিছত কি কৰিব:", "Gains can mean advance tax": "লাভত অগ্ৰিম কৰ লাগিব পাৰে",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "কোনটো ITR ফৰ্ম? (চুটিম্যাদী লাভ, বা ₹1.25 লাখতকৈ বেছি দীৰ্ঘম্যাদী লাভ থাকিলে সাধাৰণতে ITR-2)",
    "Got a broker statement?": "ব্ৰ’কাৰৰ ষ্টেটমেণ্ট আছে নেকি?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "উত্তৰাধিকাৰ বা উপহাৰ।", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“মাচুল আৰু 2018 ৰ দাম” ত 31 জানুৱাৰী 2018 ৰ আটাইতকৈ বেছি দাম দিয়ক; আপোনাৰ খৰচ বাঢ়িব পাৰে, যাৰ ফলত লাভ কমে।",
    "Other gains you entered": "আপুনি দিয়া অন্য লাভ", "Losses set off": "লোকচানৰ সমন্বয়",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "চুটিম্যাদী লোকচান যিকোনো লাভৰ পৰা বাদ যায়, দীৰ্ঘম্যাদী লোকচান কেৱল দীৰ্ঘম্যাদী লাভৰ পৰা। আগবঢ়াই অনা লোকচানো একেদৰেই চলে।",
    "Tax-free long-term gains on listed shares and equity funds": "তালিকাভুক্ত শ্বেয়াৰ আৰু ইকুইটি ফাণ্ডৰ কৰমুক্ত দীৰ্ঘম্যাদী লাভ",
    "Tax on your income and these gains": "আপোনাৰ আয় আৰু এই লাভবোৰৰ কৰ",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "স্লেব, বিশেষ হাৰ, ৰেহাই (rebate), অধিভাৰ (surcharge) আৰু উপকৰ (cess), স্লেব কেলকুলেটৰৰ একেটা হিচাপেৰে",
    "Less tax without them": "বাদ: এইবোৰ অবিহনে কৰ", "Your other income, and any other gains you entered": "আপোনাৰ অন্য আয়, আৰু আপুনি দিয়া অন্য লাভ",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (চিকিউৰিটিজ লেনদেন কৰ) লাভৰ পৰা বাদ নাযায়। চুটিম্যাদী লাভৰ বাবে বিক্ৰীত STT দিয়া হ’ব লাগে; তালিকাভুক্ত শ্বেয়াৰৰ দীৰ্ঘম্যাদী লাভৰ বাবে ক্ৰয়তো, চৰকাৰে জাননী দিয়া ব্যতিক্ৰমৰ বাহিৰে। হাৰবোৰ 23 জুলাই 2024 ৰ পৰা হোৱা বিক্ৰীৰ বাবে।",
    "Bought": "কিনা", "Sold": "বেচা",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "বিক্ৰী $1"),
    (r"^Trade (\d+)$", "লেনদেন $1"),
    (r"^Table: (.+) \(scrollable\)$", "তালিকা: $1 (স্ক্ৰ’ল কৰক)"),
    (r"^1 month$", "1 মাহ"),
    (r"^(\d+) months?$", "$1 মাহ"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 আৰু $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 আৰু $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "বিক্ৰী $1 এতিয়াও গণনা কৰা হোৱা নাই: $2 দিয়ক।"),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "বিক্ৰী $1: বিক্ৰীৰ তাৰিখ ক্ৰয়ৰ তাৰিখৰ আগত। দুয়োটা তাৰিখ পৰীক্ষা কৰক।"),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "বিক্ৰী $1 23 জুলাই 2024 ৰ আগৰ, যেতিয়া আজিৰ মূলধনী লাভৰ হাৰ আৰম্ভ হৈছিল। এই কেলকুলেটৰ সেই তাৰিখত বা তাৰ পিছৰ বিক্ৰীৰ বাবে।"),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "আপোনাৰ বিক্ৰী বেলেগ বেলেগ কৰ বৰ্ষত পৰিছে ($1)। প্ৰতি বছৰৰ নিজা ₹1.25 লাখৰ ৰেহাই আৰু স্লেব আছে, সেয়েহে এবাৰত এটা বছৰৰ বিক্ৰী দিয়ক।"),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "এই বিক্ৰীত কৰ: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> লোকচান, সেয়েহে কোনো কৰ নাই"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "এয়া আপোনাৰ $2 লাভৰ $1।"),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "শেষ তাৰিখৰ ভিতৰত ৰিটাৰ্ণ দাখিল কৰিলে $1 লোকচান 8 বছৰলৈ আগবঢ়াই নিব পাৰি।"),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "এই বিক্ৰী কৰ বৰ্ষ $1 ৰ পিছৰ; সংখ্যাবোৰ $2 ৰ স্লেবৰ পৰা।"),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>বিক্ৰী $1 1 ফেব্ৰুৱাৰী 2018 ৰ আগতে কিনা হৈছিল।</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "বিক্ৰী $1 1 ফেব্ৰুৱাৰী 2018 ৰ আগতে কিনা হৈছিল।"),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>বিক্ৰী $1:</b> $2"),
    (r"^Sale (\d+):$", "বিক্ৰী $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 জানুৱাৰী 2018 ৰ মূল্যৰ বাবে খৰচ $1 ৰ পৰা বাঢ়ি $2 হৈছে।"),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>বিক্ৰী $1 দীৰ্ঘম্যাদী হ’বলৈ $2 দিন কম।</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "বিক্ৰী $1 দীৰ্ঘম্যাদী হ’বলৈ $2 দিন কম।"),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 ত বা তাৰ পিছত বেচিলে লাভত 20% ৰ সলনি 12.5% কৰ লাগিলহেঁতেন।"),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; খৰচ $2। $3 ৰখা: $4।"),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 বিক্ৰী$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 মাচুল = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", বাদ $1 মাচুল"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 জানুৱাৰী 2018 ৰ বাবে বাঢ়ি $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "দীৰ্ঘম্যাদী $1, চুটিম্যাদী $2। এইবোৰ একেটা সীমাতে গণনা হয়।"),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "বছৰৰ প্ৰথম $1 (আয়কৰ আইন, 2025 ৰ ধাৰা 198; আগতে 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 ত মোৰ শ্বেয়াৰ বিক্ৰীৰ কৰ: $3 লাভত $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "লিষ্টেড বুলি ধৰা হৈছে",
    "Regime and residence":
        "ব্যৱস্থা আৰু নিবাস",
    "New, resident":
        "নতুন, নিবাসী",
    "Inherited, a gift?":
        "উত্তৰাধিকাৰত পোৱা, বা উপহাৰ?",
})
