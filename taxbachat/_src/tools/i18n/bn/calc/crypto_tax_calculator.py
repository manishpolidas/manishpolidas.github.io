"""Bengali page bn/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ক্রিপ্টো কর ক্যালকুলেটর",
    title=f"ক্রিপ্টো কর ক্যালকুলেটর: 30% কর, 1% TDS, বাংলায়, {Y} | {C.SITE_NAME}",
    desc="ক্রিপ্টো বিক্রি লিখুন: প্রতিটি লাভে 30% কর, শুধু খরচ বাদ যায়, লোকসানের কোনো সমন্বয় নেই, 1% TDS-এর ক্রেডিট, আর স্টেকিং, মাইনিং, এয়ারড্রপ ও উপহার।",
    blurb="প্রতিটি ক্রিপ্টো লাভে 30%, লোকসানের কোনো সমন্বয় নেই, 1% TDS-এর ক্রেডিট, স্টেকিং আর উপহার।",
    h1="ক্রিপ্টো কর ক্যালকুলেটর",
    lede="ক্রিপ্টো আর অন্য ভার্চুয়াল ডিজিটাল অ্যাসেটের (VDA) লাভে সরাসরি 30% কর লাগে, আর শুধু কেনার খরচ বাদ যায়। এক কয়েনের লোকসান "
         "অন্য কয়েনের লাভ থেকে, বা অন্য কোনো আয় থেকে বাদ যায় না। আপনার বিক্রিগুলি লিখুন আর দেখুন কত কর লাগে, কোন লোকসান বৃথা যায় আর কত TDS-এর ক্রেডিট পাওয়া যায়।",
    small="একজন বাসিন্দা ব্যক্তির জন্য যিনি ক্রিপ্টোকে বিনিয়োগ ধরেন (লাভে 30%)। স্টেকিং, মাইনিং আর এয়ারড্রপকে পাওয়ার দিনের দামে "
          "স্ল্যাব হারের আয় ধরা হয়েছে; আইনে এর আলাদা নিয়ম নেই আর কোনো CA মাইনিংকে ব্যবসার আয় ধরতে পারেন। 1% TDS মোট বিক্রির ওপর "
          "আন্দাজ; এক্সচেঞ্জ প্রতিটি লেনদেনে আলাদা কাটে। " + SHORT,
    secs=[("ক্রিপ্টোর ওপর কর কীভাবে লাগে", [
        "লাভে 30%: ভার্চুয়াল ডিজিটাল অ্যাসেট বিক্রির আয়ে 30% কর (ধারা 115BBH, নতুন আইনেও), সঙ্গে 4% সেস (cess) আর সারচার্জ (surcharge) লাগলে। "
        "এটা স্ল্যাবে যোগ হয় না, তাই ₹12 লাখ পর্যন্ত রিবেট (rebate) একে ঢাকে না।",
        "শুধু খরচ বাদ যায়: লাভ = যা পেলেন বাদ যা দিলেন, কেনার ফি খরচের মধ্যে। বিক্রির এক্সচেঞ্জ ফি, গ্যাস ফি, ইন্টারনেট আর বিদ্যুৎ বাদ যায় না।",
        "লোকসান বৃথা যায়: কোনো লেনদেনের লোকসান অন্য কোনো আয় থেকে, এমনকি অন্য ক্রিপ্টোর লাভ থেকেও বাদ যায় না, আর পরের বছরেও যায় না। প্রতিটি বিক্রি আলাদা।",
        "বিক্রিতে 1% TDS: এক্সচেঞ্জ, বা সরাসরি লেনদেনে ক্রেতা, বিক্রির টাকার 1% কাটে (ধারা 194S, এখন 393(1))। এটা ক্রেডিট, আলাদা কর নয়: "
        "এটা আপনার কর থেকে বাদ যায় বা রিফান্ড হয়।",
        "Schedule VDA-তে দেখান: ITR-2 বা ITR-3 জমা দিন। প্রতিটি বিক্রির তারিখ, খরচ, বিক্রির টাকা আর আয় জানাতে হয়। ITR-1 আর ITR-4 চলে না।"]),
          ("স্টেকিং, মাইনিং, এয়ারড্রপ আর উপহার", [
        "স্টেকিং, মাইনিং আর এয়ারড্রপ: এদের আলাদা নিয়ম নেই। সাধারণ মত হল পাওয়ার দিনের দাম স্ল্যাব হারে আয়, আর সেটাই পরে বিক্রির সময় আপনার খরচ হয়। "
        "অঙ্ক বড় হলে CA-কে জিজ্ঞেস করুন।",
        "ক্রিপ্টো উপহার: আত্মীয়দের থেকে পাওয়া উপহারে কর নেই। অন্য কারও থেকে পাওয়া ক্রিপ্টো অন্য সম্পত্তি (যেমন গয়না বা শেয়ার) ধরা হয়: বছরে "
        "এদের মোট ₹50,000-এর বেশি হলে পুরোটা স্ল্যাব হারে করযোগ্য। টাকার উপহারের নিজস্ব ₹50,000 সীমা আছে।",
        "এক কয়েনকে অন্য কয়েনে বদলানো মানে সেদিনের দামে প্রথম কয়েনটি বিক্রি।",
        "₹50,000-এর TDS সীমা কোনো ছাড় নয়: এর ওপরেই এক্সচেঞ্জ 1% কাটা শুরু করে। 30% কর লাভের প্রথম টাকা থেকেই লাগে, আপনি এক দিন রাখুন বা দশ বছর।"])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "বিক্রি করা, বা অন্য কয়েনে বদলানো, প্রতিটি অ্যাসেটের জন্য এক সারি।",
    "Add a sale": "বিক্রি যোগ করুন", "Asset": "অ্যাসেট", "Bitcoin, an NFT or a token. Only for your own reference": "বিটকয়েন, কোনো NFT বা টোকেন। শুধু আপনার চেনার জন্য",
    "Bought for": "কেনার দাম", "What you paid for what you sold": "যা বিক্রি করলেন তার জন্য আপনি কত দিয়েছিলেন",
    "Sold for": "বিক্রির দাম", "What you got, before the fee": "আপনি কত পেলেন, ফি-র আগে",
    "Fee when buying": "কেনার সময়ের ফি", "Counts as part of the cost": "খরচের অংশ ধরা হয়",
    "Fee when selling": "বিক্রির সময়ের ফি", "Not deductible: shown so you can see it is left out": "বাদ যায় না: শুধু দেখানোর জন্য যে এটা বাদ পড়েছে",
    "Staking, mining, airdrops and gifts": "স্টেকিং, মাইনিং, এয়ারড্রপ আর উপহার",
    "Staking, mining and airdrop income": "স্টেকিং, মাইনিং আর এয়ারড্রপের আয়",
    "The value in rupees on the day you got each reward, added up": "প্রতিটি পুরস্কার পাওয়ার দিনের টাকায় দাম, যোগ করে",
    "Gifts of crypto from people who are not relatives": "অনাত্মীয়দের থেকে পাওয়া ক্রিপ্টো উপহার",
    "The value on the day, added up. Gifts from relatives are not taxed": "সেদিনের দাম, যোগ করে। আত্মীয়দের উপহারে কর নেই",
    "Only if you have them": "শুধু যদি থাকে", "TDS already deducted": "আগেই কাটা TDS",
    "TDS limit that applies to you": "আপনার ওপর প্রযোজ্য TDS সীমা", "₹50,000 a year (most people)": "বছরে ₹50,000 (বেশিরভাগ মানুষ)", "₹10,000 a year": "বছরে ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "ব্যবসার আয় নেই এমন ব্যক্তি আর HUF, বা ₹1 কোটি পর্যন্ত টার্নওভার (পেশায় ₹50 লাখ) যাঁদের, তাঁদের জন্য ₹50,000; বাকি সবার জন্য ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS বা আপনার AIS-এ দেখানো TDS", "Blank: 1% of your sales is estimated": "খালি: আপনার বিক্রির 1% আন্দাজ করা হয়",
    "Your other income": "আপনার অন্য আয়", "For the year, before the standard deduction. Blank if none": "বছরের, স্ট্যান্ডার্ড ডিডাকশনের আগে। না থাকলে খালি",
    "Interest, rent after its 30% deduction, business profit": "সুদ, 30% ছাড়ের পরে ভাড়া, ব্যবসার মুনাফা",
    "Your regime": "আপনার ব্যবস্থা", "60 and 80 change the old regime only": "60 আর 80 বছর বয়স শুধু পুরনো ব্যবস্থা বদলায়",
    "Deductions in the old regime": "পুরনো ব্যবস্থায় ছাড়", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D আর বাকিগুলি। নতুন ব্যবস্থায় ধরা হয় না", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D আর বাকিগুলি (এখন ধারা 123 থেকে 154)। নতুন ব্যবস্থায় ধরা হয় না",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "আপনার লাভ কোন করের হারে পড়ে তা জানতে। আপনাকে ভারতের বাসিন্দা ধরা হয়েছে।",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "কর দেখতে আপনার ক্রিপ্টো বিক্রি যোগ করুন।",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "উপহারে পাওয়া ক্রিপ্টো অন্য সম্পত্তি ধরা হয়, যেমন গয়না বা শেয়ার: অনাত্মীয়দের থেকে বছরে ₹50,000 বা কমে কর নেই। টাকার উপহারের নিজস্ব "
        "₹50,000 সীমা আছে। কর দেখতে আপনার লেনদেন, বা স্টেকিং, মাইনিং বা এয়ারড্রপের আয় লিখুন।",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "প্রতিটি বিক্রি যোগ করুন: আপনি কত দিয়েছিলেন আর কত পেলেন। যে লেনদেনে দুটোই নেই, সেটা কিছু যোগ করে না। আপনি স্টেকিং, মাইনিং বা এয়ারড্রপের আয়ও লিখতে পারেন।",
    "Cost is what you paid. Nothing else is deducted": "খরচ সেটাই যা আপনি দিয়েছিলেন। আর কিছু বাদ যায় না",
    "Gains that are taxed": "করযোগ্য লাভ", "Every trade that made money, added up. A trade that lost counts as nil": "লাভের প্রতিটি লেনদেন, যোগ করে। লোকসানের লেনদেন শূন্য ধরা হয়",
    "Losses ignored": "বাদ পড়া লোকসান", "They can’t be set off against any gain or carried forward": "এগুলি কোনো লাভ থেকে বাদ যায় না আর পরের বছরেও যায় না",
    "Tax on the gains at 30%": "লাভে 30% কর", "Flat rate, no slab, no exemption, no rebate": "সোজা হার, কোনো স্ল্যাব নেই, কোনো ছাড় বা rebate নেই",
    "Tax on staking, mining, airdrops and gifts": "স্টেকিং, মাইনিং, এয়ারড্রপ আর উপহারে কর",
    "Added to your other income and taxed at your slab rate": "আপনার অন্য আয়ের সঙ্গে যোগ হয়ে আপনার স্ল্যাব হারে কর",
    "Total extra tax": "মোট বাড়তি কর",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "ক্রিপ্টোসহ কর, বাদ ক্রিপ্টো ছাড়া কর (সারচার্জ আর 4% সেসসহ)",
    "Less TDS deducted (from your statement)": "বাদ: কাটা TDS (আপনার স্টেটমেন্ট থেকে)", "Less 1% TDS (estimated)": "বাদ: 1% TDS (আন্দাজ)",
    "As shown in Form 26AS or your AIS": "যেমন Form 26AS বা আপনার AIS-এ দেখানো আছে", "Refund due": "প্রাপ্য রিফান্ড",
    "Losses don’t offset gains.": "লোকসান লাভ থেকে বাদ যায় না।", "No tax, and no relief.": "কর নেই, ছাড়ও নেই।",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>কর নেই, ছাড়ও নেই।</b> ক্রিপ্টোর লোকসান বেতন, শেয়ার বা অন্য ক্রিপ্টো থেকে বাদ যায় না, আর পরের বছরেও যায় না।",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "ক্রিপ্টোর লোকসান বেতন, শেয়ার বা অন্য ক্রিপ্টো থেকে বাদ যায় না, আর পরের বছরেও যায় না।",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "বিক্রির সময় দেওয়া ফি বাদ যায় না: শুধু কেনার খরচ ধরা হয়। TDS বিক্রির টাকার ওপর আর 30% লাভের ওপর।",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "লেনদেন করানো এক্সচেঞ্জ 1% TDS কাটে আর সেটা Form 26AS আর আপনার AIS-এ দেখা যায়। সেখানকার অঙ্কটা নিন; প্রতিটি লেনদেনে আলাদা কাটা হতে পারে, তাই ওপরের আন্দাজ মোটামুটি।",
    "No tax on your crypto this year": "এ বছর আপনার ক্রিপ্টোর ওপর কোনো কর নেই", "Taxed at your slab rate, not 30%.": "30%-এ নয়, আপনার স্ল্যাব হারে কর।",
    "Advance tax on the gain": "লাভের ওপর অগ্রিম কর", "Which ITR form to file": "কোন ITR ফর্ম জমা দেবেন",
    "Tax on more than one house": "একাধিক বাড়ির ওপর কর", "Home loan tax benefit": "গৃহঋণে করের সুবিধা",
    "A rate above 100% is not allowed here, so we used 100%.": "এখানে 100%-এর বেশি হার চলে না, তাই আমরা 100% নিয়েছি।",
    "Trade": "লেনদেন", "Tax at 30%": "30%-এ কর", "Taxed gains": "করযোগ্য লাভ",
    "Tax on gains": "লাভের ওপর কর", "Tax on staking, mining, airdrops, gifts": "স্টেকিং, মাইনিং, এয়ারড্রপ, উপহারে কর", "TDS credit": "TDS ক্রেডিট",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2-এ বিক্রি, বাদ খরচ $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "খরচ: আপনার দেওয়া $1 আর কেনার ফি $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "বিক্রির টাকার 1%, যখন বছরে বিক্রি $1 ছাড়ায়"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>লোকসান লাভ থেকে বাদ যায় না।</b> অন্য লেনদেনে $2 হারানো সত্ত্বেও আপনি $1 লাভে 30% দেন। লোকসান বাদ গেলে আপনি $3 দিতেন; এই নিয়মে আপনার খরচ $4।"),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "অন্য লেনদেনে $2 হারানো সত্ত্বেও আপনি $1 লাভে 30% দেন। লোকসান বাদ গেলে আপনি $3 দিতেন; এই নিয়মে আপনার খরচ $4।"),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "বিক্রির সময় দেওয়া ফি, এখানে $1, বাদ যায় না: শুধু কেনার খরচ ধরা হয়। TDS বিক্রির টাকার ওপর আর 30% লাভের ওপর।"),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "অনাত্মীয়দের থেকে ক্রিপ্টোতে পাওয়া $1-এর উপহার বছরে ₹50,000 বা কম, তাই কোনো কর নেই। ক্রিপ্টো অন্য সম্পত্তি ধরা হয়: বছরে তাঁদের থেকে পাওয়া গয়না, "
     "শেয়ার বা এমন উপহার এই যোগফলে ধরুন; টাকার উপহারের নিজস্ব ₹50,000 সীমা আছে। আত্মীয়দের উপহারে কখনও কর নেই।"),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "আপনার ক্রিপ্টো আয়ে কর: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "আপনার ক্রিপ্টোর ওপর কর: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 লাভে 30% কর$2। $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 লাভে 30% কর$2।"),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", আর আপনার স্ল্যাব হারে $1 স্টেকিং, মাইনিং, এয়ারড্রপ বা উপহারের আয়ে কর"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 TDS-এর পরে আপনি $2 দেন।"),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 TDS করের চেয়ে বেশি: $2 রিফান্ড পাওয়া উচিত।"),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1-এর জন্য আমার ক্রিপ্টো কর: $2 ($3 লাভে 30%)।"),
]
