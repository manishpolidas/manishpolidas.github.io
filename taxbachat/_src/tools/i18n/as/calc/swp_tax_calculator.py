"""Assamese page as/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from ..ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "লাখ")   # ₹1.25 লাখ
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP কৰ কেলকুলেটৰ",
    title=f"SWP কৰ কেলকুলেটৰ: ফাণ্ডৰ পৰা মাহে মাহে উলিওৱা ধনত কৰ | {C.SITE_NAME}",
    desc="মিউচুৱেল ফাণ্ডৰ পৰা মাহে মাহে উলিওৱা ধন (SWP) ত কেৱল লাভৰ ওপৰতহে কৰ লাগে। প্ৰতি বছৰৰ লাভ, কৰ আৰু হাতত থকা ধন চাওক, FD ৰ সৈতে তুলনাসহ।",
    blurb="SWP ৰ প্ৰতিটো উলিওৱাত লাভ, চুটিম্যাদী বা দীৰ্ঘম্যাদী, কৰ আৰু প্ৰতি বছৰে হাতত থকা ধন, FD ৰ সৈতে তুলনাসহ।",
    h1="SWP কৰ কেলকুলেটৰ",
    lede="ছিষ্টেমেটিক উইথড্ৰল প্লেন (SWP) ত সম্পূৰ্ণ উলিওৱা ধনত নহয়, কেৱল তাৰ ভিতৰৰ লাভতহে কৰ লাগে। বিনিয়োগ কৰা ধন, মাহেকীয়া উলিওৱা ধন আৰু এটা আনুমানিক লাভৰ হাৰ দিয়ক, আৰু বছৰে বছৰে লাভ, কৰ আৰু হাতত অহা ধন চাওক, প্লেন শেষ নোহোৱা বা ধন শেষ নোহোৱালৈকে।",
    small=f"লাভৰ হাৰ আপোনাৰ অনুমান। প্ৰকৃত ফাণ্ডৰ NAV প্ৰতিদিনে সলনি হয়, সেয়েহে প্ৰতিটো উলিওৱাৰ লাভ আৰু কৰ বেলেগ হ’ব। {Y} ৰ পিছৰ বছৰবোৰ {Y} ৰ হাৰত গণনা কৰা হৈছে, আৰু আপোনাৰ অন্য আয় প্ৰতি বছৰে একে বুলি ধৰা হৈছে। এক্সিট লোড আৰু STT ধৰা হোৱা নাই। " + SHORT,
    secs=[("SWP ত কৰ কেনেকৈ লাগে", [
        "প্ৰতিটো উলিওৱা এটা বিক্ৰী (redemption): আপোনাক ধন দিবলৈ ফাণ্ডে সেইদিনাৰ NAV ত প্ৰয়োজনীয় ইউনিট বিক্ৰী কৰে। ইউনিট × NAV = আপুনি পোৱা ধন।",
        "আটাইতকৈ পুৰণি ইউনিট প্ৰথমে বিক্ৰী হয়, অৰ্থাৎ যিটো প্ৰথমে কিনা, সেইটো প্ৰথমে বিক্ৰী (আয়কৰ আইন, 2025 ৰ ধাৰা 67(7)(c))। SIP ত প্ৰতিটো কিস্তি সুকীয়া খেপ।",
        "প্ৰতিটো উলিওৱাত বিক্ৰী হোৱা ইউনিটৰ খৰচ আপোনাৰ নিজৰ ধন যিটো ঘূৰি আহিছে; তাত কৰ নালাগে। কেৱল বাকী অংশহে মূলধনী লাভ (capital gain)।",
        "ইকুইটি-কেন্দ্ৰিক ফাণ্ড: 12 মাহতকৈ বেছি ৰখা ইউনিট দীৰ্ঘম্যাদী। অন্য হাইব্ৰিড ফাণ্ড: 24 মাহতকৈ বেছি। 1 এপ্ৰিল 2023 ৰ পৰা কিনা ডেট ফাণ্ডৰ ইউনিট: যিমান দিনেই ৰাখক, চুটিম্যাদী (ধাৰা 76)।",
        f"বছৰটোৰ সকলো লাভ যোগ কৰি আপোনাৰ অন্য আয়ৰ ওপৰত কৰ লাগে: ইকুইটি ফাণ্ডত চুটিম্যাদী লাভত {_ST}, দীৰ্ঘম্যাদী লাভত বছৰত {_EX} ৰ ওপৰত {_LT}; অন্য হাইব্ৰিড ফাণ্ডত আপোনাৰ স্লেবৰ হাৰ বা {_LT}; ডেট ফাণ্ডত আপোনাৰ স্লেবৰ হাৰ।"]),
          ("SWP ত কৰ কিয় কম লাগিব পাৰে", [
        "প্ৰথম উলিওৱাবোৰৰ বেছিভাগেই আপোনাৰ নিজৰ ধন: ইউনিট কম বাঢ়িলে প্ৰতিটো উলিওৱাৰ ডাঙৰ অংশ বিক্ৰী হোৱা ইউনিটৰ খৰচ, যাত কৰ নালাগে।",
        f"{_EX} ৰ সীমা গোটেই বছৰৰ: ইকুইটি ফাণ্ড আৰু তালিকাভুক্ত শ্বেয়াৰৰ দীৰ্ঘম্যাদী লাভ, মিলাই, বছৰত {_EX} লৈকে কৰমুক্ত। 12 টা উলিওৱাত ভাগ হৈ এটা সৰু SWP ইয়াৰ ভিতৰত থাকিব পাৰে।",
        "FD ৰ সম্পূৰ্ণ সুত প্ৰতি বছৰে আপোনাৰ স্লেবৰ হাৰত কৰযোগ্য, আপুনি উলিয়াওক বা নুলিয়াওক। SWP ত কেৱল উলিওৱা ধনৰ লাভতহে কৰ লাগে।",
        f"ইকুইটি ফাণ্ডৰ প্ৰথম 12 মাহ খৰচী: 12 মাহ বা তাতকৈ কম ৰখা ইউনিটৰ লাভত {_ST} কৰ। বিনিয়োগৰ 12 মাহৰ পিছত SWP আৰম্ভ কৰিলে ইয়াৰ পৰা বাচিব পাৰি।"]),
          ("ইয়াত কি ধৰা হোৱা নাই", [
        "প্ৰকৃত NAV প্ৰতিদিনে সলনি হয়; ইয়াত লাভৰ হাৰ আপোনাৰ অনুমান আৰু প্ৰতি বছৰে একে।",
        f"{Y} ৰ পিছৰ কৰৰ নিয়ম এতিয়াও জনা নাই; পিছৰ বছৰবোৰ {Y} ৰ স্লেব আৰু হাৰত গণনা কৰা হৈছে।",
        "এক্সিট লোড, STT আৰু ষ্টাম্প মাচুল, আৰু আগৰ বছৰৰ পৰা আগবঢ়াই অনা লোকচান।",
        "1 ফেব্ৰুৱাৰী 2018 ৰ আগতে কিনা ইউনিট (31 জানুৱাৰী 2018 ৰ মূল্যৰ নিয়ম), আৰু 1 এপ্ৰিল 2023 ৰ আগতে কিনা, দীৰ্ঘম্যাদীকৈ ৰখা ডেট ইউনিট: এইবোৰৰ বাবে ইংৰাজী পৃষ্ঠাৰ মিউচুৱেল ফাণ্ড কৰ কেলকুলেটৰ চাওক।",
        "TDS: নিবাসীৰ বিক্ৰীত ফাণ্ড হাউছে কৰ নাকাটে; অনিবাসী (non-resident) ৰ বিক্ৰীত উৎসতে কৰ কটা হয়।"])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: সুত প্ৰতি মাহে আপুনি দিয়া হাৰত যোগ হয় আৰু প্ৰতি বছৰে আপোনাৰ স্লেবৰ হাৰত কৰযোগ্য; TDS ধৰা হোৱা নাই।",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "আপোনাৰ বিনিয়োগ", "Amount you invested": "আপুনি কিমান বিনিয়োগ কৰিছিল",
    "The total you put in, in rupees": "আপুনি দিয়া মুঠ ধন, টকাত",
    "How you put it in": "কেনেকৈ বিনিয়োগ কৰিছিল", "All at once": "একেলগে", "Monthly SIP": "মাহেকীয়া SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP ত ধন মাহেকীয়া সমান কিস্তিত ভাগ হয়",
    "Invested on": "বিনিয়োগৰ তাৰিখ", "For a SIP, the date of the first instalment": "SIP ৰ বাবে, প্ৰথম কিস্তিৰ তাৰিখ",
    "SIP instalments": "SIP ৰ কিস্তি", "Only for a SIP: how many months it ran (1 to 120)": "কেৱল SIP ৰ বাবে: কিমান মাহ চলিছিল (1 ৰ পৰা 120)",
    "Type of fund": "ফাণ্ডৰ প্ৰকাৰ",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "ফাণ্ডৰ ফেক্টশ্বীট চাওক: আইনে ফাণ্ডৰ নামেৰে নহয়, তাত ৰখা সম্পদেৰে বিচাৰ কৰে",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "ইকুইটি-কেন্দ্ৰিক ফাণ্ড: 65% বা তাতকৈ বেছি ভাৰতীয় শ্বেয়াৰত (ইকুইটি, ইণ্ডেক্স, এগ্ৰেছিভ হাইব্ৰিড)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "ডেট ফাণ্ড: 65% তকৈ বেছি ডেট আৰু মানি মাৰ্কেটত (নিৰ্দিষ্ট মিউচুৱেল ফাণ্ড, specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "অন্য হাইব্ৰিড: 65% তকৈ কম ভাৰতীয় শ্বেয়াৰত আৰু 65% তকৈ বেছি ডেটত নহয়",
    "The withdrawals": "ধন উলিওৱা", "First withdrawal on": "প্ৰথম উলিওৱাৰ তাৰিখ",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "তাৰ পিছত প্ৰতি মাহে একেটা দিনতে উলিওৱা হয়। খালী থাকিলে অহা মাহৰ 1 তাৰিখ।",
    "Monthly withdrawal": "মাহেকীয়া উলিওৱা ধন", "₹ taken out each month": "প্ৰতি মাহে উলিওৱা ₹",
    "For how many years": "কিমান বছৰলৈ", "Up to 40": "40 লৈকে",
    "Assumed return a year, %": "আনুমানিক বছৰেকীয়া লাভৰ হাৰ, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "এয়া অনুমান, ভৱিষ্যদ্বাণী নহয়: ফাণ্ডৰ মূল্য বাঢ়ে-কমে। 0 চলে; 50 তকৈ বেছি হ’লে 50 ধৰা হয়।",
    "Compare with a fixed deposit": "ফিক্সড ডিপজিট (FD) ৰ সৈতে তুলনা কৰক", "FD interest rate, % a year": "FD ৰ সুতৰ হাৰ, বছৰত %",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "প্ৰথম উলিওৱাৰ তাৰিখত ফাণ্ডৰ মূল্য FD ত, প্ৰতি মাহে একে পৰিমাণ উলিওৱাৰ সৈতে",
    "Your SWP, year by year": "আপোনাৰ SWP, বছৰে বছৰে",
    "Tax on a one-off redemption": "এবাৰৰ বিক্ৰী (redemption) ত কৰ",
    "FD, debt fund or arbitrage fund after tax": "কৰৰ পিছত FD, ডেট ফাণ্ড বা আৰ্বিট্ৰেজ ফাণ্ড",
    "Advance tax on the gains": "লাভত অগ্ৰিম কৰ",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "বিনিয়োগ কৰা ধন দিয়ক।",
    "Add the date you invested (for a SIP, the first instalment).": "বিনিয়োগৰ তাৰিখ দিয়ক (SIP ৰ বাবে, প্ৰথম কিস্তিৰ)।",
    "Enter the monthly withdrawal.": "মাহেকীয়া উলিওৱা ধন দিয়ক।",
    "Enter for how many years you will withdraw.": "কিমান বছৰলৈ ধন উলিয়াব দিয়ক।",
    "Enter how many monthly SIP instalments you made.": "SIP ৰ কিমান মাহেকীয়া কিস্তি দিছিল দিয়ক।",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 ফেব্ৰুৱাৰী 2018 ৰ আগৰ ক্ৰয় ইয়াত ধৰা হোৱা নাই: সেইবোৰত 31 জানুৱাৰী 2018 ৰ মূল্যৰ নিয়ম লাগে। সেই ইউনিটবোৰৰ বাবে মিউচুৱেল ফাণ্ড কৰ কেলকুলেটৰ ব্যৱহাৰ কৰক।",
    "The first withdrawal must come after the date you invested.": "প্ৰথম উলিওৱা বিনিয়োগৰ তাৰিখৰ পিছত হ’ব লাগে।",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "প্ৰথম উলিওৱা 23 জুলাই 2024 ৰ আগত, যেতিয়া মূলধনী লাভৰ আজিৰ হাৰ আৰম্ভ হৈছিল। এই কেলকুলেটৰ সেই তাৰিখৰ পৰা কৰা উলিওৱাৰ বাবে।",
    "<em>No tax</em> on these withdrawals": "এই উলিওৱাবোৰত <em>কোনো কৰ নাই</em>",
    "No tax on these withdrawals": "এই উলিওৱাবোৰত কোনো কৰ নাই",
    "SWP from the fund: tax": "ফাণ্ডৰ পৰা SWP: কৰ", "Taken out": "উলিওৱা ধন", "Left at the end": "শেষত বাকী থকা",
    "Tax on interest": "সুতত কৰ",
    "Withdrawals made": "কিমানবাৰ উলিওৱা হ’ল", "Total withdrawn": "মুঠ উলিওৱা ধন", "Of which your money back": "ইয়াৰ ভিতৰত আপোনাৰ নিজৰ ধন ঘূৰি অহা",
    "Of which gain": "ইয়াৰ ভিতৰত লাভ", "Short-term gains, all years": "চুটিম্যাদী লাভ, সকলো বছৰ", "Long-term gains, all years": "দীৰ্ঘম্যাদী লাভ, সকলো বছৰ",
    "Tax, all years": "কৰ, সকলো বছৰ", "In hand after tax": "কৰৰ পিছত হাতত", "Left in the fund at the end": "শেষত ফাণ্ডত বাকী থকা",
    "Withdrawn": "উলিওৱা", "Your money back": "আপোনাৰ ধন ঘূৰি অহা", "Short-term gain": "চুটিম্যাদী লাভ", "Long-term gain": "দীৰ্ঘম্যাদী লাভ",
    "FD: tax on interest": "FD: সুতত কৰ",
    "NAV path": "NAV ৰ গতি", "Units bought": "কিনা ইউনিট", "Value on the first withdrawal date": "প্ৰথম উলিওৱাৰ তাৰিখত মূল্য",
    "Withdrawals": "উলিওৱা ধন", "Less your money back": "বাদ: আপোনাৰ ধন ঘূৰি অহা", "What the units sold cost": "বিক্ৰী হোৱা ইউনিটৰ খৰচ",
    "Gains": "লাভ",
    "Extra tax on these gains on top of your other income, cess included": "আপোনাৰ অন্য আয়ৰ ওপৰত এই লাভবোৰত অতিৰিক্ত কৰ, উপকৰ (cess) সহ",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% লাভৰ হাৰত কোনো লাভ নাই: প্ৰতিটো উলিওৱা আপোনাৰ নিজৰ ধন ঘূৰি অহা, সেয়েহে কোনো কৰ নাই।",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 এপ্ৰিল 2023 ৰ পৰা কিনা ডেট ফাণ্ডৰ ইউনিটত</b> যিমান দিনেই ৰাখক, আপোনাৰ স্লেবৰ হাৰত কৰ লাগে (আয়কৰ আইন, 2025 ৰ ধাৰা 76)।",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat ৰ পৰা: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "আপোনাৰ উলিওৱা ধনত কৰ: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "আপুনি $2 বাৰত মুঠ $1 উলিয়ায়; ইয়াৰ $3 আপোনাৰ নিজৰ ধন ঘূৰি অহা আৰু $4 লাভ।"),
    (r"^The tax is " + RATE + r" of what you take out\.$", "কৰ আপুনি উলিওৱা ধনৰ $1।"),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 ৰ উলিওৱাৰ সৈতে ধন শেষ হয়।"),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 ৰ শেষ উলিওৱাৰ পিছত ফাণ্ডত প্ৰায় $2 বাকী থাকে।"),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 মাহ)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 মাহ)"),
    (r"^FD at " + RATE + r": tax$", "$1 হাৰত FD: কৰ"),
    (r"^(\d+) \(money runs out\)$", "$1 (ধন শেষ)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 বাৰৰ উলিওৱাত 12 মাহ বা তাতকৈ কম ৰখা ইউনিট বিক্ৰী হয়</b>, যাত $2 কৰ লাগে। 12 মাহতকৈ বেছি ৰখা ইউনিট দীৰ্ঘম্যাদী।"),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 বাৰৰ উলিওৱাত 24 মাহ বা তাতকৈ কম ৰখা ইউনিট বিক্ৰী হয়</b>, যাত আপোনাৰ স্লেবৰ হাৰত কৰ লাগে। বেছি দিন ৰাখিলে লাভত $2 কৰ।"),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "ইকুইটি ফাণ্ড আৰু তালিকাভুক্ত শ্বেয়াৰৰ দীৰ্ঘম্যাদী লাভ, মিলাই, বছৰত $1 লৈকে কৰমুক্ত। একেটা বছৰত বেচা শ্বেয়াৰ বা অন্য ফাণ্ডৰ লাভেও এই সীমাতে গণনা হয়।"),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>ইয়াত FD ত কৰ কম।</b> FD ৰ সুত স্লেবৰ হাৰত কৰযোগ্য, য’ত মূল ৰেহাই সীমা আৰু ৰেহাই (rebate; ধাৰা 156, আগতে 87A) এ ইয়াক শেষ কৰিব পাৰে; নতুন ব্যৱস্থাত ৰেহাই কেৱল স্লেবৰ হাৰৰ কৰলৈকে (ধাৰা 156(3)), সেয়েহে ই $1 আৰু $2 হাৰৰ লাভৰ কৰত নালাগে।"),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "উলিওৱা ধন $1 বছৰলৈকে গণনা কৰা হৈছে, এই কেলকুলেটৰে যিমানলৈকে গণনা কৰে।"),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "বছৰত $1% তকৈ বেছি লাভৰ হাৰ বাস্তৱসন্মত নহয়; $2% লোৱা হৈছে।"),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 টা কিস্তিলৈকে SIP গণনা কৰা হয়; $2 টা লোৱা হৈছে।"),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "প্ৰথম উলিওৱাৰ তাৰিখ দিয়া নাই: $1 লোৱা হৈছে।"),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "প্ৰথম উলিওৱা SIP ৰ শেষ কিস্তি ($1) ৰ পিছত হ’ব লাগে।"),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 ত প্ৰতি ইউনিট $1 ৰ পৰা আৰম্ভ, দিনৰ হিচাপত বছৰত $3 বাঢ়ে"),
    (r"^All on " + _SD + r"$", "সকলো $1 ত"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 ৰ $1 টা কিস্তি, $3 ৰ পৰা প্ৰতি মাহে এটা"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 বাৰ উলিওৱা, প্ৰতিবাৰ $2 লৈকে, আটাইতকৈ পুৰণি ইউনিট প্ৰথমে বিক্ৰী"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "চুটিম্যাদী $1, দীৰ্ঘম্যাদী $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 ৰ কৰ"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 ৰ স্লেব আৰু হাৰেৰে। আপোনাৰ অন্য আয়ৰ ওপৰত এই লাভবোৰত অতিৰিক্ত কৰ, উপকৰ (cess) সহ"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "লাভৰ হাৰ আপোনাৰ অনুমান: প্ৰকৃত ফাণ্ডৰ NAV প্ৰতিদিনে সলনি হয়, সেয়েহে লাভ আৰু কৰ বেলেগ হ’ব। $1 ৰ পিছৰ বছৰবোৰ $2 ৰ স্লেব আৰু হাৰত গণনা কৰা হৈছে, আৰু আপোনাৰ অন্য আয় প্ৰতি বছৰে একে বুলি ধৰা হৈছে।$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "মোৰ SWP: $1 উলিওৱা, 1 কৰ বৰ্ষত $2 কৰ।"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "মোৰ SWP: $1 উলিওৱা, $3 কৰ বৰ্ষত $2 কৰ।"),
]
