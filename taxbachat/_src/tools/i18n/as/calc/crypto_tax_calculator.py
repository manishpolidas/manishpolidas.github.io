"""Assamese page as/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ক্ৰিপ্ট’ কৰ কেলকুলেটৰ",
    title=f"ক্ৰিপ্ট’ কৰ কেলকুলেটৰ: 30% কৰ, 1% TDS, অসমীয়াত, {Y} | {C.SITE_NAME}",
    desc="ক্ৰিপ্ট’ বিক্ৰী দিয়ক: প্ৰতিটো লাভত 30% কৰ, কেৱল ক্ৰয়ৰ খৰচ বাদ যায়, লোকচানৰ কোনো সমন্বয় নাই, 1% TDS ৰ ক্ৰেডিট, আৰু ষ্টেকিং, মাইনিং, এয়াৰড্ৰপ আৰু উপহাৰ।",
    blurb="প্ৰতিটো ক্ৰিপ্ট’ লাভত 30%, লোকচানৰ কোনো সমন্বয় নাই, 1% TDS ৰ ক্ৰেডিট, ষ্টেকিং আৰু উপহাৰ।",
    h1="ক্ৰিপ্ট’ কৰ কেলকুলেটৰ",
    lede="ক্ৰিপ্ট’ আৰু অন্য ভাৰ্চুৱেল ডিজিটেল সম্পদ (VDA) ৰ লাভত পোনপটীয়া 30% কৰ লাগে, আৰু কেৱল ক্ৰয়ৰ খৰচহে বাদ যায়। এটা কইনৰ লোকচান আন কইনৰ লাভৰ পৰা, বা আন কোনো আয়ৰ পৰা বাদ নাযায়। আপোনাৰ বিক্ৰী দিয়ক আৰু চাওক কিমান কৰ লাগে, কোনটো লোকচান হেৰাই যায় আৰু কিমান TDS ৰ ক্ৰেডিট পায়।",
    small="ক্ৰিপ্ট’ক বিনিয়োগ বুলি গণ্য কৰা এজন নিবাসী ব্যক্তিৰ বাবে (লাভত 30%)। ষ্টেকিং, মাইনিং আৰু এয়াৰড্ৰপক পোৱা দিনৰ দামত স্লেবৰ হাৰৰ আয় বুলি ধৰা হৈছে; আইনত ইয়াৰ বাবে সুকীয়া নিয়ম নাই আৰু কোনো CA য়ে মাইনিংক ব্যৱসায়ৰ আয় বুলি ধৰিব পাৰে। 1% TDS মুঠ বিক্ৰীৰ ওপৰত আনুমানিক; এক্সচেঞ্জে প্ৰতিটো লেনদেনত সুকীয়াকৈ কাটে। " + SHORT,
    secs=[("ক্ৰিপ্ট’ত কৰ কেনেকৈ লাগে", [
        "লাভত 30%: ভাৰ্চুৱেল ডিজিটেল সম্পদ বিক্ৰীৰ আয়ত 30% কৰ (ধাৰা 115BBH, নতুন আইনতো), লগতে 4% উপকৰ (cess) আৰু প্ৰযোজ্য হ’লে অধিভাৰ (surcharge)। ই স্লেবত যোগ নহয়, সেয়েহে ₹12 লাখলৈকে ৰেহাই (rebate) এ ইয়াক সামৰি নলয়।",
        "কেৱল খৰচ বাদ যায়: লাভ = যি পালে তাৰ পৰা যি দিলে বাদ, ক্ৰয়ৰ মাচুল খৰচত ধৰা। বিক্ৰীৰ এক্সচেঞ্জ মাচুল, গেছ মাচুল, ইণ্টাৰনেট আৰু বিদ্যুৎ বাদ নাযায়।",
        "লোকচান হেৰাই যায়: কোনো লেনদেনৰ লোকচান আন কোনো আয়ৰ পৰা, আনকি আন ক্ৰিপ্ট’ৰ লাভৰ পৰাও বাদ নাযায়, আৰু আগবঢ়াই নিবও নোৱাৰি। প্ৰতিটো বিক্ৰী সুকীয়া।",
        "বিক্ৰীত 1% TDS: এক্সচেঞ্জে, বা পোনপটীয়া লেনদেনত ক্ৰেতাই, বিক্ৰীৰ ধনৰ 1% কাটে (ধাৰা 194S, এতিয়া 393(1))। ই ক্ৰেডিট, সুকীয়া কৰ নহয়: ই আপোনাৰ কৰৰ পৰা বাদ যায় বা ৰিফাণ্ড হয়।",
        "Schedule VDA ত দেখুৱাওক: ITR-2 বা ITR-3 দাখিল কৰক। প্ৰতিটো বিক্ৰীৰ তাৰিখ, খৰচ, বিক্ৰীৰ ধন আৰু আয় জনাব লাগে। ITR-1 আৰু ITR-4 নচলে।"]),
          ("ষ্টেকিং, মাইনিং, এয়াৰড্ৰপ আৰু উপহাৰ", [
        "ষ্টেকিং, মাইনিং আৰু এয়াৰড্ৰপ: ইয়াৰ সুকীয়া নিয়ম নাই। সাধাৰণ মত হৈছে যে পোৱা দিনৰ দাম স্লেবৰ হাৰত আয়, আৰু সেইটোৱেই পিছত বেচিলে আপোনাৰ খৰচ হয়। পৰিমাণ ডাঙৰ হ’লে CA ক সোধক।",
        "ক্ৰিপ্ট’ উপহাৰ: আত্মীয়ৰ পৰা পোৱা উপহাৰত কৰ নালাগে। আন কাৰোবাৰ পৰা পোৱা ক্ৰিপ্ট’ অন্য সম্পত্তি (যেনে গহনা বা শ্বেয়াৰ) বুলি গণ্য হয়: বছৰত এইবোৰৰ মুঠ ₹50,000 তকৈ বেছি হ’লে সম্পূৰ্ণখিনি স্লেবৰ হাৰত কৰযোগ্য। ধনৰ উপহাৰৰ নিজা ₹50,000 ৰ সীমা আছে।",
        "এটা কইন আন এটাৰ সৈতে সলনি কৰাটো সেইদিনাৰ দামত প্ৰথম কইনটোৰ বিক্ৰী।",
        "₹50,000 ৰ TDS সীমা ৰেহাই নহয়: ইয়াৰ ওপৰতহে এক্সচেঞ্জে 1% কাটিবলৈ আৰম্ভ কৰে। 30% কৰ লাভৰ প্ৰথম টকাৰ পৰাই লাগে, আপুনি এদিন ৰাখক বা দহ বছৰ।"])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "বিক্ৰী কৰা, বা আন কইনৰ সৈতে সলনি কৰা প্ৰতিটো সম্পদৰ বাবে এটা শাৰী।",
    "Add a sale": "বিক্ৰী যোগ কৰক", "Asset": "সম্পদ", "Bitcoin, an NFT or a token. Only for your own reference": "বিটক’ইন, কোনো NFT বা টোকেন। কেৱল আপোনাৰ চিনাক্তকৰণৰ বাবে",
    "Bought for": "কিনা দাম", "What you paid for what you sold": "যি বেচিলে তাৰ বাবে আপুনি কিমান দিছিল",
    "Sold for": "বেচা দাম", "What you got, before the fee": "আপুনি কিমান পালে, মাচুলৰ আগত",
    "Fee when buying": "কিনোঁতে লগা মাচুল", "Counts as part of the cost": "খৰচৰ অংশ বুলি গণ্য হয়",
    "Fee when selling": "বেচোঁতে লগা মাচুল", "Not deductible: shown so you can see it is left out": "বাদ নাযায়: কেৱল ই বাদ দিয়া হৈছে বুলি দেখুৱাবলৈ",
    "Staking, mining, airdrops and gifts": "ষ্টেকিং, মাইনিং, এয়াৰড্ৰপ আৰু উপহাৰ",
    "Staking, mining and airdrop income": "ষ্টেকিং, মাইনিং আৰু এয়াৰড্ৰপৰ আয়",
    "The value in rupees on the day you got each reward, added up": "প্ৰতিটো পুৰস্কাৰ পোৱা দিনৰ টকাৰ মূল্য, যোগ কৰি",
    "Gifts of crypto from people who are not relatives": "আত্মীয় নোহোৱা লোকৰ পৰা পোৱা ক্ৰিপ্ট’ উপহাৰ",
    "The value on the day, added up. Gifts from relatives are not taxed": "সেইদিনাৰ মূল্য, যোগ কৰি। আত্মীয়ৰ উপহাৰত কৰ নালাগে",
    "Only if you have them": "কেৱল যদি আছে", "TDS already deducted": "ইতিমধ্যে কটা TDS",
    "TDS limit that applies to you": "আপোনাৰ ক্ষেত্ৰত প্ৰযোজ্য TDS সীমা", "₹50,000 a year (most people)": "বছৰত ₹50,000 (বেছিভাগ লোক)", "₹10,000 a year": "বছৰত ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "ব্যৱসায়িক আয় নথকা ব্যক্তি আৰু HUF, বা ₹1 কোটিলৈকে টাৰ্নঅভাৰ (বৃত্তিত ₹50 লাখ) থকাসকলৰ বাবে ₹50,000; বাকী সকলোৰে বাবে ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS বা আপোনাৰ AIS ত দেখুওৱা TDS", "Blank: 1% of your sales is estimated": "খালী: আপোনাৰ বিক্ৰীৰ 1% অনুমান কৰা হয়",
    "Your other income": "আপোনাৰ অন্য আয়", "For the year, before the standard deduction. Blank if none": "বছৰটোৰ, মানক কৰ্তনৰ আগত। নাথাকিলে খালী",
    "Interest, rent after its 30% deduction, business profit": "সুত, 30% কৰ্তনৰ পিছৰ ভাড়া, ব্যৱসায়ৰ লাভ",
    "Your regime": "আপোনাৰ ব্যৱস্থা", "60 and 80 change the old regime only": "60 আৰু 80 বয়সে কেৱল পুৰণি ব্যৱস্থাহে সলনি কৰে",
    "Deductions in the old regime": "পুৰণি ব্যৱস্থাত কৰ্তন", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D আৰু বাকীবোৰ। নতুন ব্যৱস্থাত গণনা নহয়", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D আৰু বাকীবোৰ (এতিয়া ধাৰা 123 ৰ পৰা 154)। নতুন ব্যৱস্থাত গণনা নহয়",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "আপোনাৰ লাভ কোনটো কৰৰ হাৰত পৰে উলিয়াবলৈ। আপোনাক ভাৰতৰ নিবাসী বুলি ধৰা হৈছে।",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "কৰ চাবলৈ আপোনাৰ ক্ৰিপ্ট’ বিক্ৰী যোগ কৰক।",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "উপহাৰত পোৱা ক্ৰিপ্ট’ অন্য সম্পত্তি বুলি গণ্য হয়, যেনে গহনা বা শ্বেয়াৰ: আত্মীয় নোহোৱা লোকৰ পৰা বছৰত ₹50,000 বা তাতকৈ কমত কৰ নালাগে। ধনৰ উপহাৰৰ নিজা ₹50,000 ৰ সীমা আছে। কৰ চাবলৈ আপোনাৰ লেনদেন, বা ষ্টেকিং, মাইনিং বা এয়াৰড্ৰপৰ আয় দিয়ক।",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "প্ৰতিটো বিক্ৰী যোগ কৰক: আপুনি কিমান দিলে আৰু কিমান পালে। দুয়োটা নথকা লেনদেনে একো যোগ নকৰে। আপুনি ষ্টেকিং, মাইনিং বা এয়াৰড্ৰপৰ আয়ও দিব পাৰে।",
    "Cost is what you paid. Nothing else is deducted": "খৰচ সেইটোৱেই যিটো আপুনি দিছে। আন একো বাদ নাযায়",
    "Gains that are taxed": "কৰযোগ্য লাভ", "Every trade that made money, added up. A trade that lost counts as nil": "লাভ হোৱা প্ৰতিটো লেনদেন, যোগ কৰি। লোকচান হোৱা লেনদেন শূন্য বুলি গণনা হয়",
    "Losses ignored": "বাদ দিয়া লোকচান", "They can’t be set off against any gain or carried forward": "এইবোৰ কোনো লাভৰ পৰা বাদ নাযায় আৰু আগবঢ়াই নিবও নোৱাৰি",
    "Tax on the gains at 30%": "লাভত 30% কৰ", "Flat rate, no slab, no exemption, no rebate": "নিৰ্দিষ্ট হাৰ, কোনো স্লেব নাই, কোনো ৰেহাই বা rebate নাই",
    "Tax on staking, mining, airdrops and gifts": "ষ্টেকিং, মাইনিং, এয়াৰড্ৰপ আৰু উপহাৰত কৰ",
    "Added to your other income and taxed at your slab rate": "আপোনাৰ অন্য আয়ত যোগ হৈ আপোনাৰ স্লেবৰ হাৰত কৰ",
    "Total extra tax": "মুঠ অতিৰিক্ত কৰ",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "ক্ৰিপ্ট’সহ কৰৰ পৰা ইয়াৰ অবিহনে কৰ বাদ (অধিভাৰ আৰু 4% উপকৰসহ)",
    "Less TDS deducted (from your statement)": "বাদ: কটা TDS (আপোনাৰ ষ্টেটমেণ্টৰ পৰা)", "Less 1% TDS (estimated)": "বাদ: 1% TDS (আনুমানিক)",
    "As shown in Form 26AS or your AIS": "Form 26AS বা আপোনাৰ AIS ত দেখুওৱাৰ দৰে", "Refund due": "ঘূৰাই পাবলগীয়া ৰিফাণ্ড",
    "Losses don’t offset gains.": "লোকচান লাভৰ পৰা বাদ নাযায়।", "No tax, and no relief.": "কৰো নাই, সকাহো নাই।",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>কৰো নাই, সকাহো নাই।</b> ক্ৰিপ্ট’ৰ লোকচান দৰমহা, শ্বেয়াৰ বা আন ক্ৰিপ্ট’ৰ পৰা বাদ নাযায়, আৰু আগবঢ়াই নিবও নোৱাৰি।",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "ক্ৰিপ্ট’ৰ লোকচান দৰমহা, শ্বেয়াৰ বা আন ক্ৰিপ্ট’ৰ পৰা বাদ নাযায়, আৰু আগবঢ়াই নিবও নোৱাৰি।",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "বেচোঁতে দিয়া মাচুল বাদ নাযায়: কেৱল ক্ৰয়ৰ খৰচহে গণনা হয়। TDS বিক্ৰীৰ ধনৰ ওপৰত আৰু 30% লাভৰ ওপৰত।",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "লেনদেন কৰোৱা এক্সচেঞ্জে 1% TDS কাটে আৰু সেয়া Form 26AS আৰু আপোনাৰ AIS ত দেখা যায়। তাৰ সংখ্যাটো লওক; প্ৰতিটো লেনদেনত সুকীয়াকৈ কাটিব পাৰে, সেয়েহে ওপৰৰ অনুমান মোটামুটি।",
    "No tax on your crypto this year": "এই বছৰ আপোনাৰ ক্ৰিপ্ট’ত কোনো কৰ নাই", "Taxed at your slab rate, not 30%.": "30% নহয়, আপোনাৰ স্লেবৰ হাৰত কৰ।",
    "Advance tax on the gain": "লাভত অগ্ৰিম কৰ", "Which ITR form to file": "কোনটো ITR ফৰ্ম দাখিল কৰিব",
    "Tax on more than one house": "এটাতকৈ বেছি ঘৰত কৰ", "Home loan tax benefit": "গৃহ ঋণৰ কৰ সুবিধা",
    "A rate above 100% is not allowed here, so we used 100%.": "ইয়াত 100% তকৈ বেছি হাৰ নচলে, সেয়েহে আমি 100% লৈছোঁ।",
    "Trade": "লেনদেন", "Tax at 30%": "30% হাৰত কৰ", "Taxed gains": "কৰযোগ্য লাভ",
    "Tax on gains": "লাভত কৰ", "Tax on staking, mining, airdrops, gifts": "ষ্টেকিং, মাইনিং, এয়াৰড্ৰপ, উপহাৰত কৰ", "TDS credit": "TDS ক্ৰেডিট",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 ত বেচা, খৰচ $3 বাদ"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "খৰচ: আপুনি দিয়া $1 আৰু ক্ৰয়ৰ মাচুল $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "বিক্ৰীৰ ধনৰ 1%, যেতিয়া বছৰত বিক্ৰী $1 পাৰ হয়"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>লোকচান লাভৰ পৰা বাদ নাযায়।</b> আন লেনদেনত $2 হেৰুওৱাৰ পিছতো আপুনি $1 লাভত 30% দিয়ে। লোকচান বাদ দিব পৰা হ’লে আপুনি $3 দিলেহেঁতেন; এই নিয়মৰ বাবে আপোনাৰ $4 খৰচ হয়।"),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "আন লেনদেনত $2 হেৰুওৱাৰ পিছতো আপুনি $1 লাভত 30% দিয়ে। লোকচান বাদ দিব পৰা হ’লে আপুনি $3 দিলেহেঁতেন; এই নিয়মৰ বাবে আপোনাৰ $4 খৰচ হয়।"),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "বেচোঁতে দিয়া মাচুল, ইয়াত $1, বাদ নাযায়: কেৱল ক্ৰয়ৰ খৰচহে গণনা হয়। TDS বিক্ৰীৰ ধনৰ ওপৰত আৰু 30% লাভৰ ওপৰত।"),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "আত্মীয় নোহোৱা লোকৰ পৰা ক্ৰিপ্ট’ত পোৱা $1 উপহাৰ বছৰত ₹50,000 বা তাতকৈ কম, সেয়েহে কোনো কৰ নাই। ক্ৰিপ্ট’ অন্য সম্পত্তি বুলি গণ্য হয়: বছৰত তেওঁলোকৰ পৰা পোৱা গহনা, শ্বেয়াৰ বা এনে উপহাৰ এই যোগফলত যোগ কৰক; ধনৰ উপহাৰৰ নিজা ₹50,000 ৰ সীমা আছে। আত্মীয়ৰ উপহাৰত কেতিয়াও কৰ নালাগে।"),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "আপোনাৰ ক্ৰিপ্ট’ আয়ত কৰ: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "আপোনাৰ ক্ৰিপ্ট’ত কৰ: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 লাভত 30% কৰ$2। $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 লাভত 30% কৰ$2।"),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", লগতে আপোনাৰ স্লেবৰ হাৰত $1 ষ্টেকিং, মাইনিং, এয়াৰড্ৰপ বা উপহাৰৰ আয়ত কৰ"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 TDS ৰ পিছত আপুনি $2 দিয়ে।"),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 TDS কৰতকৈ বেছি: $2 ৰিফাণ্ড পোৱাৰ আশা কৰক।"),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 ৰ বাবে মোৰ ক্ৰিপ্ট’ কৰ: $2 ($3 লাভত 30%)।"),
]
