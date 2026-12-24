"""Bengali page bn/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "লাখ")   # ₹1.25 लाख
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP কর ক্যালকুলেটর",
    title=f"SWP কর ক্যালকুলেটর: ফান্ড থেকে মাসিক তোলায় কর | {C.SITE_NAME}",
    desc="মিউচুয়াল ফান্ড থেকে মাসিক তোলায় (SWP) শুধু লাভে কর লাগে। প্রতি বছরের লাভ, কর আর হাতে থাকা টাকা "
         "দেখুন, FD-র সঙ্গে তুলনাসহ।",
    blurb="SWP-র প্রতিটি তোলায় লাভ, স্বল্পমেয়াদি বা দীর্ঘমেয়াদি, কর আর প্রতি বছর হাতে থাকা টাকা, FD-র সঙ্গে তুলনাসহ।",
    h1="SWP কর ক্যালকুলেটর",
    lede="সিস্টেমেটিক উইথড্রয়াল প্ল্যানে (SWP) পুরো তোলা টাকায় নয়, শুধু তার মধ্যের লাভে কর লাগে। বিনিয়োগ করা টাকা, প্রতি মাসের "
         "তোলা আর একটা আন্দাজি রিটার্ন লিখুন, আর বছর বছর লাভ, কর আর হাতে আসা টাকা দেখুন, প্ল্যান শেষ হওয়া বা টাকা শেষ "
         "হওয়া পর্যন্ত।",
    small=f"রিটার্ন আপনার আন্দাজ। আসল ফান্ডের NAV প্রতিদিন বদলায়, তাই প্রতিটি তোলার লাভ আর কর আলাদা হবে। {Y} -এর পরের বছরগুলি "
          f"{Y} -এর হারে গোনা হয়েছে, আর আপনার অন্য আয় প্রতি বছর একই ধরা হয়েছে। এক্সিট লোড আর STT ধরা হয়নি। " + SHORT,
    secs=[("SWP-তে কর কীভাবে লাগে", [
        "প্রতিটি তোলা একটা বিক্রি (redemption): আপনাকে টাকা দিতে ফান্ড সেদিনের NAV-এ দরকারি ইউনিট বিক্রি করে। ইউনিট × NAV "
        "= আপনার পাওয়া টাকা।",
        "সবচেয়ে পুরনো ইউনিট আগে বিক্রি হয়, মানে যা আগে কেনা, তা আগে বিক্রি (আয়কর আইন, 2025-এর ধারা 67(7)(c))। SIP-তে প্রতিটি "
        "কিস্তি আলাদা দফা।",
        "প্রতিটি তোলায় বিক্রি হওয়া ইউনিটের খরচ আপনার নিজের টাকা যা ফিরে আসছে; তাতে কর নেই। শুধু বাকি অংশ মূলধনী লাভ "
        "(capital gain)।",
        "ইক্যুইটি-ভিত্তিক ফান্ড: 12 মাসের বেশি রাখা ইউনিট দীর্ঘমেয়াদি। অন্য হাইব্রিড ফান্ড: 24 মাসের বেশি। 1 এপ্রিল 2023 "
        "থেকে কেনা ডেট ফান্ডের ইউনিট: যতদিনই রাখুন, স্বল্পমেয়াদি (ধারা 76)।",
        f"বছরের সব লাভ যোগ করে আপনার অন্য আয়ের ওপর কর লাগে: ইক্যুইটি ফান্ডে স্বল্পমেয়াদি লাভে {_ST}, দীর্ঘমেয়াদি লাভ বছরে "
        f"{_EX} -এর বেশি হলে {_LT}; অন্য হাইব্রিড ফান্ডে আপনার স্ল্যাব হার বা {_LT}; ডেট ফান্ডে আপনার স্ল্যাব হার।"]),
          ("SWP-তে কর কম লাগতে পারে কেন", [
        "শুরুর তোলাগুলিতে বেশিরভাগটাই আপনার নিজের টাকা: ইউনিটের দাম কম বাড়লে প্রতিটি তোলার বড় অংশ বিক্রি হওয়া ইউনিটের "
        "খরচ, যাতে কর নেই।",
        f"{_EX} -এর সীমা সারা বছরের: ইক্যুইটি ফান্ড আর তালিকাভুক্ত শেয়ারের দীর্ঘমেয়াদি লাভ, মিলিয়ে, বছরে {_EX} পর্যন্ত করমুক্ত। "
        "12টি তোলায় ভাগ হয়ে একটা ছোট SWP এর মধ্যে থাকতে পারে।",
        "FD-র পুরো সুদ প্রতি বছর আপনার স্ল্যাব হারে করযোগ্য, আপনি তুলুন বা না তুলুন। SWP-তে শুধু তোলা টাকার লাভে কর লাগে।",
        f"ইক্যুইটি ফান্ডের প্রথম 12 মাস দামি: 12 মাস বা কম রাখা ইউনিটের লাভে {_ST} কর। বিনিয়োগের 12 মাস পরে SWP শুরু করলে "
        "এটা এড়ানো যায়।"]),
          ("এতে কী ধরা নেই", [
        "আসল NAV প্রতিদিন বদলায়; এখানে রিটার্ন আপনার আন্দাজ আর প্রতি বছর একই।",
        f"{Y} -এর পরের করের নিয়ম এখনও জানা নেই; পরের বছরগুলি {Y} -এর স্ল্যাব আর হারে গোনা হয়েছে।",
        "এক্সিট লোড, STT আর স্ট্যাম্প ডিউটি, আর আগের বছরগুলি থেকে এগিয়ে আনা লোকসান।",
        "1 ফেব্রুয়ারি 2018-এর আগে কেনা ইউনিট (31 জানুয়ারি 2018-এর মূল্যের নিয়ম), আর 1 এপ্রিল 2023-এর আগে কেনা, দীর্ঘমেয়াদি রাখা "
        "ডেট ইউনিট: এগুলির জন্য ইংরেজি পাতার মিউচুয়াল ফান্ড কর ক্যালকুলেটর দেখুন।",
        "TDS: বাসিন্দার বিক্রিতে ফান্ড হাউস কর কাটে না; অনাবাসীর (non-resident) বিক্রিতে উৎসে কর কাটা হয়।"])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: সুদ প্রতি মাসে আপনার লেখা হারে যোগ হয় আর প্রতি বছর আপনার স্ল্যাব হারে করযোগ্য; TDS ধরা হয়নি।",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "আপনার বিনিয়োগ", "Amount you invested": "আপনি কত বিনিয়োগ করেছেন",
    "The total you put in, in rupees": "আপনার লাগানো মোট টাকা, টাকায়",
    "How you put it in": "কীভাবে বিনিয়োগ করেছেন", "All at once": "একবারে", "Monthly SIP": "মাসিক SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP-তে টাকা প্রতি মাসের সমান কিস্তিতে ভাগ হয়",
    "Invested on": "বিনিয়োগের তারিখ", "For a SIP, the date of the first instalment": "SIP-র জন্য, প্রথম কিস্তির তারিখ",
    "SIP instalments": "SIP-র কিস্তি", "Only for a SIP: how many months it ran (1 to 120)": "শুধু SIP-র জন্য: কত মাস চলেছে (1 থেকে 120)",
    "Type of fund": "ফান্ডের ধরন",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "ফান্ডের ফ্যাক্টশিট দেখুন: আইন ফান্ডের নাম দিয়ে নয়, তাতে রাখা জিনিস দিয়ে চলে",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "ইক্যুইটি-ভিত্তিক ফান্ড: 65% বা বেশি ভারতীয় শেয়ারে (ইক্যুইটি, ইনডেক্স, অ্যাগ্রেসিভ হাইব্রিড)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "ডেট ফান্ড: 65%-এর বেশি ডেট আর মানি মার্কেটে (নির্দিষ্ট মিউচুয়াল ফান্ড, specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "অন্য হাইব্রিড: 65%-এর কম ভারতীয় শেয়ারে আর 65%-এর বেশি ডেটে নয়",
    "The withdrawals": "তোলা", "First withdrawal on": "প্রথম তোলার তারিখ",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "তারপর প্রতি মাসে একই দিনে তোলা হয়। খালি রাখলে পরের মাসের 1 তারিখ।",
    "Monthly withdrawal": "মাসিক তোলা", "₹ taken out each month": "প্রতি মাসে তোলা ₹",
    "For how many years": "কত বছর ধরে", "Up to 40": "40 পর্যন্ত",
    "Assumed return a year, %": "আন্দাজি বার্ষিক রিটার্ন, %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "এটা আন্দাজ, ভবিষ্যদ্বাণী নয়: ফান্ডের দাম ওঠানামা করে। 0 চলবে; 50-এর বেশি হলে 50 ধরা হয়।",
    "Compare with a fixed deposit": "ফিক্সড ডিপোজিট (FD)-র সঙ্গে তুলনা করুন", "FD interest rate, % a year": "FD-র সুদের হার, বছরে %",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "প্রথম তোলার তারিখে ফান্ডের মূল্য FD-তে, প্রতি মাসে একই তোলাসহ",
    "Your SWP, year by year": "আপনার SWP, বছর বছর",
    "Tax on a one-off redemption": "এককালীন বিক্রিতে (redemption) কর",
    "FD, debt fund or arbitrage fund after tax": "করের পরে FD, ডেট ফান্ড বা আর্বিট্রাজ ফান্ড",
    "Advance tax on the gains": "লাভে অগ্রিম কর",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "বিনিয়োগ করা টাকা লিখুন।",
    "Add the date you invested (for a SIP, the first instalment).": "বিনিয়োগের তারিখ লিখুন (SIP-র জন্য, প্রথম কিস্তির)।",
    "Enter the monthly withdrawal.": "মাসিক তোলার অঙ্ক লিখুন।",
    "Enter for how many years you will withdraw.": "কত বছর ধরে তুলবেন, তা লিখুন।",
    "Enter how many monthly SIP instalments you made.": "SIP-র কতগুলি মাসিক কিস্তি দিয়েছেন, তা লিখুন।",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 ফেব্রুয়ারি 2018-এর আগের কেনা এখানে ধরা নেই: সেগুলিতে 31 জানুয়ারি 2018-এর মূল্যের নিয়ম খাটে। সেই ইউনিটের জন্য মিউচুয়াল ফান্ড "
        "কর ক্যালকুলেটর ব্যবহার করুন।",
    "The first withdrawal must come after the date you invested.": "প্রথম তোলা বিনিয়োগের তারিখের পরে হতে হবে।",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "প্রথম তোলা 23 জুলাই 2024-এর আগে, যখন মূলধনী লাভের আজকের হার শুরু হয়। এই ক্যালকুলেটর সেই তারিখ থেকে করা তোলার জন্য।",
    "<em>No tax</em> on these withdrawals": "এই তোলাগুলিতে <em>কোনো কর নেই</em>",
    "No tax on these withdrawals": "এই তোলাগুলিতে কোনো কর নেই",
    "SWP from the fund: tax": "ফান্ড থেকে SWP: কর", "Taken out": "তোলা হয়েছে", "Left at the end": "শেষে বাকি",
    "Tax on interest": "সুদে কর",
    "Withdrawals made": "কতবার তোলা হয়েছে", "Total withdrawn": "মোট তোলা", "Of which your money back": "এর মধ্যে আপনার নিজের টাকা ফেরত",
    "Of which gain": "এর মধ্যে লাভ", "Short-term gains, all years": "স্বল্পমেয়াদি লাভ, সব বছর", "Long-term gains, all years": "দীর্ঘমেয়াদি লাভ, সব বছর",
    "Tax, all years": "কর, সব বছর", "In hand after tax": "করের পরে হাতে", "Left in the fund at the end": "শেষে ফান্ডে বাকি",
    "Withdrawn": "তোলা", "Your money back": "আপনার টাকা ফেরত", "Short-term gain": "স্বল্পমেয়াদি লাভ", "Long-term gain": "দীর্ঘমেয়াদি লাভ",
    "FD: tax on interest": "FD: সুদে কর",
    "NAV path": "NAV-এর গতিপথ", "Units bought": "কেনা ইউনিট", "Value on the first withdrawal date": "প্রথম তোলার তারিখে মূল্য",
    "Withdrawals": "তোলা", "Less your money back": "বাদ: আপনার টাকা ফেরত", "What the units sold cost": "বিক্রি হওয়া ইউনিটের খরচ",
    "Gains": "লাভ",
    "Extra tax on these gains on top of your other income, cess included": "আপনার অন্য আয়ের ওপর এই লাভে বাড়তি কর, সেস (cess) সহ",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% রিটার্নে কোনো লাভ নেই: প্রতিটি তোলা আপনার নিজের টাকা যা ফিরে আসছে, তাই কোনো কর নেই।",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 এপ্রিল 2023 থেকে কেনা ডেট ফান্ডের ইউনিটে</b>, যতদিনই রাখুন, আপনার স্ল্যাব হারে কর লাগে (আয়কর আইন, 2025-এর ধারা 76)।",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat থেকে: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "আপনার তোলায় কর: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "আপনি $2 বারে মোট $1 তোলেন; এর মধ্যে $3 আপনার নিজের টাকা ফেরত আর $4 লাভ।"),
    (r"^The tax is " + RATE + r" of what you take out\.$", "কর আপনার তোলা টাকার $1।"),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1-এর তোলার সঙ্গে টাকা শেষ হয়ে যায়।"),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1-এর শেষ তোলার পরে ফান্ডে প্রায় $2 থাকে।"),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 মাস)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 মাস)"),
    (r"^FD at " + RATE + r": tax$", "$1-এ FD: কর"),
    (r"^(\d+) \(money runs out\)$", "$1 (টাকা শেষ)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 বারের তোলায় 12 মাস বা কম রাখা ইউনিট বিক্রি হয়</b>, যাতে $2 কর লাগে। 12 মাসের বেশি রাখা ইউনিট দীর্ঘমেয়াদি।"),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 বারের তোলায় 24 মাস বা কম রাখা ইউনিট বিক্রি হয়</b>, যাতে আপনার স্ল্যাব হারে কর লাগে। বেশিদিন রাখলে লাভে $2 কর।"),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "ইক্যুইটি ফান্ড আর তালিকাভুক্ত শেয়ারের দীর্ঘমেয়াদি লাভ, মিলিয়ে, বছরে $1 পর্যন্ত করমুক্ত। একই বছরে বিক্রি করা শেয়ার বা অন্য ফান্ডের লাভও এই সীমায় ধরা হয়।"),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>এখানে FD-তে কর কম।</b> FD-র সুদ স্ল্যাব হারে করযোগ্য, যেখানে মূল ছাড় আর রিবেট (rebate; ধারা 156, আগে 87A) তা শেষ করে দিতে পারে; "
     "নতুন ব্যবস্থায় রিবেট শুধু স্ল্যাব হারের কর পর্যন্ত (ধারা 156(3)), তাই এটা $1 আর $2 হারের লাভের করে খাটে না।"),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "তোলা $1 বছর পর্যন্ত গোনা হয়েছে, যতটা এই ক্যালকুলেটর গোনে।"),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "বছরে $1%-এর বেশি রিটার্ন বাস্তবসম্মত নয়; $2% নেওয়া হয়েছে।"),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 কিস্তি পর্যন্ত SIP গোনা হয়; $2 নেওয়া হয়েছে।"),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "প্রথম তোলার তারিখ দেওয়া হয়নি: $1 নেওয়া হয়েছে।"),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "প্রথম তোলা SIP-র শেষ কিস্তির ($1) পরে হতে হবে।"),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2-এ প্রতি ইউনিট $1 থেকে শুরু, দৈনিক হিসাবে বছরে $3 বাড়ে"),
    (r"^All on " + _SD + r"$", "সব $1-এ"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2-এর $1 কিস্তি, $3 থেকে প্রতি মাসে একটা"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 তোলা, প্রতিটি $2 পর্যন্ত, সবচেয়ে পুরনো ইউনিট আগে বিক্রি"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "স্বল্পমেয়াদি $1, দীর্ঘমেয়াদি $2"),
    (r"^Tax for " + _Y2 + r"$", "$1-এর কর"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1-এর স্ল্যাব আর হার অনুযায়ী। আপনার অন্য আয়ের ওপর এই লাভে বাড়তি কর, সেস (cess) সহ"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "রিটার্ন আপনার আন্দাজ: আসল ফান্ডের NAV প্রতিদিন বদলায়, তাই লাভ আর কর আলাদা হবে। $1-এর পরের বছরগুলি $2-এর স্ল্যাব আর হারে গোনা হয়েছে, "
     "আর আপনার অন্য আয় প্রতি বছর একই ধরা হয়েছে।$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "আমার SWP: $1 তোলা, 1 কর বছরে $2 কর।"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "আমার SWP: $1 তোলা, $3 কর বছরে $2 কর।"),
]
