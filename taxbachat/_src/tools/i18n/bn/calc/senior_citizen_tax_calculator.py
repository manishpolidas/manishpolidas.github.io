"""Bengali page bn/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="প্রবীণ নাগরিক কর ক্যালকুলেটর",
    title=f"প্রবীণ নাগরিক কর ক্যালকুলেটর বাংলায়, {Y} | {C.SITE_NAME}",
    desc="60 বছর বা তার বেশি বয়সীদের জন্য: পেনশন, সুদ, SCSS আর ভাড়ায় দুই ব্যবস্থায় কর, 80TTB, TDS, অগ্রিম কর আর 75 বছরে রিটার্ন না জমার নিয়ম।",
    blurb="60 বছর আর তার বেশি: পেনশন, সুদ আর ভাড়ায় দুই ব্যবস্থায় কর, 80TTB সহ।",
    h1="প্রবীণ নাগরিক কর ক্যালকুলেটর",
    lede="আপনার পেনশন, সুদ, SCSS আর ভাড়া লিখুন। দুই ব্যবস্থায় আপনার কর দেখুন, পুরনোতে 80TTB-তে কী বাঁচে, TDS কখন কাটা হয়, "
         "আর 75 বছরে আপনার রিটার্ন জমা দেওয়ার দরকার নেই কি না।",
    small=f"ধরে নেওয়া হয়েছে যে {Y} -এ যেকোনো সময় আপনার বয়স 60 বছর বা বেশি। ভাড়া 30% ছাড়ের পরে দেখানো হয়েছে, পুরসভার কর ছাড়া। "
          "SCSS-এর সুদ করযোগ্য আর 80TTB-তে আপনার অন্য জমার সুদের সঙ্গে, একই ₹50,000-এর একটি সীমায় ধরা হয়। " + SHORT,
    secs=[("এটি কীভাবে কাজ করে", [
        "পুরনো নিয়োগকর্তার থেকে পাওয়া পেনশন বেতনের মতো করযোগ্য, তাই তাতে স্ট্যান্ডার্ড ডিডাকশন মেলে: নতুন ব্যবস্থায় ₹75,000, পুরনোয় ₹50,000, "
        "পেনশনের বেশি নয়। অ্যানুইটি (annuity) আর পারিবারিক পেনশন বেতন নয়।",
        "জমার সুদ, SCSS-এর সুদ আর ভাড়া (30% বাদ দিয়ে) স্ল্যাব হারে যোগ হয়।",
        "নতুন ব্যবস্থা: যেকোনো বয়সে ₹4 লাখ পর্যন্ত শূন্য, আর রিবেট (rebate) ₹12 লাখ পর্যন্ত আয় করমুক্ত করে দেয়। পুরনো ব্যবস্থা: বাসিন্দাদের জন্য "
        "60 থেকে ₹3 লাখ আর 80 থেকে ₹5 লাখ পর্যন্ত শূন্য, জমার সুদের ₹50,000 পর্যন্ত 80TTB, আর আপনার অন্য ছাড়।",
        "ব্যবসার আয় না থাকলে আপনি প্রতি বছর রিটার্ন জমার সময় ব্যবস্থা বেছে নেন।"]),
          ("TDS, অগ্রিম কর আর রিটার্ন", [
        "ব্যাংক, সমবায় ব্যাংক বা ডাকঘর প্রবীণ নাগরিকের সুদে TDS তখনই কাটে যখন সেই ব্যাংকে সুদ বছরে ₹1 লাখ ছাড়ায়। বছরের কর শূন্য হলে "
        "প্রতিটি ব্যাংককে Form 121 দিন (এটা Form 15G আর 15H-এর জায়গা নিয়েছে)।",
        "60 বছর বা তার বেশি বয়সের যে বাসিন্দাদের ব্যবসা বা পেশার কোনো আয় নেই, তাঁরা অগ্রিম কর দেন না। বাকি কর রিটার্ন জমার আগে সেলফ-অ্যাসেসমেন্ট কর (self-assessment tax) হিসেবে দিন।",
        "75 বছর বা তার বেশি বয়সের যে বাসিন্দাদের আয় শুধু পেনশন আর পেনশন দেওয়া সেই ব্যাংকেরই সুদ, তাঁরা সেই ব্যাংককে Form 125 (পুরনো Form 12BBA) দেন আর "
        "ব্যাংক কর কেটে নেয়। তখন রিটার্ন জমা জরুরি নয়; রিফান্ডের জন্য বা অন্য আয় থাকলে জমা দিন।"])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS-এর সুদসহ", "60 to 79": "60 থেকে 79", "80 or older": "80 বা তার বেশি",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "আপনার সম্পর্কে", "60 to 79, or 80 and over": "60 থেকে 79, বা 80 আর তার বেশি",
    "Only residents get the higher old-regime limit and 80TTB": "পুরনো ব্যবস্থার উঁচু সীমা আর 80TTB শুধু বাসিন্দারা পান",
    "Your income for the year": "বছরে আপনার আয়",
    "Pension from a former employer": "পুরনো নিয়োগকর্তার থেকে পেনশন",
    "Taxed as salary; the standard deduction comes off": "বেতনের মতো করযোগ্য; স্ট্যান্ডার্ড ডিডাকশন বাদ যায়",
    "Interest on bank, co-operative bank and post office deposits": "ব্যাংক, সমবায় ব্যাংক আর ডাকঘরের জমার সুদ",
    "Savings, fixed and recurring deposits": "সেভিংস অ্যাকাউন্ট, স্থায়ী (FD) আর রেকারিং (RD) জমা",
    "Senior Citizens Savings Scheme interest": "সিনিয়র সিটিজেন সেভিংস স্কিম (SCSS)-এর সুদ",
    "Taxable; counts for 80TTB with your deposit interest": "করযোগ্য; আপনার জমার সুদের সঙ্গে 80TTB-তে ধরা হয়",
    "Annuity and other income": "অ্যানুইটি (annuity) আর অন্য আয়",
    "Annuity from an insurer, dividends and the like": "বিমা কোম্পানির অ্যানুইটি, ডিভিডেন্ড (dividend) ইত্যাদি",
    "Rent received a year": "বছরে পাওয়া ভাড়া", "30% comes off automatically": "30% নিজে থেকেই বাদ যায়",
    "Deductions and other facts": "ছাড় আর অন্য তথ্য", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB ইত্যাদি",
    "I have business or professional income": "আমার ব্যবসা বা পেশার আয় আছে",
    "No advance tax exemption then": "তখন অগ্রিম কর থেকে ছাড় মেলে না",
    "My pension and interest are all with the one bank that pays my pension": "আমার পেনশন আর সব সুদ সেই একটি ব্যাংকেই যেটা আমার পেনশন দেয়",
    "For the 75-and-over no-return rule": "75 আর তার বেশি বয়সে রিটার্ন না জমার নিয়মের জন্য",
    "Can you file Form 15H?": "আপনি কি Form 15H দিতে পারেন?",
    "Senior Citizens Savings Scheme": "সিনিয়র সিটিজেন সেভিংস স্কিম (SCSS)",
    "Health insurance deduction (80D)": "স্বাস্থ্যবিমার ছাড় (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "বছরের আপনার পেনশন, সুদ বা ভাড়া লিখুন।",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 মার্চ 2027-এ আপনার বয়স লিখুন। পুরনো ব্যবস্থার উঁচু করমুক্ত সীমা 60-এ শুরু হয় আর 80-তে আবার বাড়ে।",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "এই ক্যালকুলেটর তাঁদের জন্য যাঁরা বছরের যেকোনো সময় 60 বা তার বেশি বয়সী। কম বয়সী করদাতারা আয়কর ক্যালকুলেটর ব্যবহার করুন।",
    "Check the age: it should be your age in years.": "বয়স যাচাই করুন: এটা বছরে আপনার বয়স হওয়া উচিত।",
    "Both regimes give the same tax.": "দুই ব্যবস্থাতেই কর সমান।",
    "Non-resident.": "অনাবাসী।",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "অনাবাসীর জন্য উঁচু করমুক্ত সীমা নেই, 80TTB নেই, রিবেটও (rebate) নেই, তাই পুরনো ব্যবস্থায় কর ₹2.5 লাখের বেশি আয়ে শুরু হয়।",
    "80TTB.": "80TTB।", "TDS.": "TDS।", "Form 121.": "Form 121।",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "বছরে আপনার কর শূন্য, তাই সুদে TDS আটকাতে আপনি প্রতিটি ব্যাংককে Form 121 ঘোষণা (পুরনো Form 15H) দিতে পারেন।",
    "No advance tax.": "অগ্রিম কর নেই।",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "আপনি 60 বা তার বেশি বয়সী বাসিন্দা আর আপনার কোনো ব্যবসার আয় নেই, তাই বকেয়া কর রিটার্ন জমার আগে একবারে দিতে পারেন।",
    "Advance tax applies.": "অগ্রিম কর প্রযোজ্য।",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ব্যবসা বা পেশার আয় থাকলে প্রবীণ নাগরিকদের ছাড় মেলে না, তাই TDS-এর পরে বাকি কর ₹10,000 বা তার বেশি হলে কিস্তিতে কর দিন।",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "অনাবাসী হওয়ায়, TDS-এর পরে বাকি কর ₹10,000 বা তার বেশি হলে কিস্তিতে কর দিন।",
    "You may not need to file a return.": "হয়তো আপনার রিটার্ন জমা দেওয়ার দরকার নেই।",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 বা তার বেশি বয়সে, যদি শুধু পেনশন আর সুদ থাকে আর সব সেই একটি ব্যাংকেই হয় যেটা আপনার পেনশন দেয়, তবে আপনি সেই ব্যাংককে Form 125 (এটা Form 12BBA-র জায়গা নিয়েছে) "
        "দিতে পারেন আর ব্যাংক আপনার কর কেটে নেয়। বেশি কাটা করের রিফান্ড চাইলে বা অন্য আয় থাকলে তবুও রিটার্ন জমা দিতে হবে।",
    "The no-return rule for age 75 and over does not apply yet.": "75 আর তার বেশি বয়সে রিটার্ন না জমার নিয়ম এখন খাটে না।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "এর জন্য শুধু পেনশন আর সুদ থাকতে হবে, সুদ সেই ব্যাংক থেকেই যেটা আপনার পেনশন দেয়, আর ভাড়া, SCSS বা অ্যানুইটির মতো অন্য কোনো আয় থাকা চলবে না।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "এর জন্য শুধু পেনশন আর সুদ থাকতে হবে, সুদ সেই ব্যাংক থেকেই যেটা আপনার পেনশন দেয়, আর ভাড়া, SCSS বা অ্যানুইটির মতো অন্য কোনো আয় থাকা চলবে না। "
        "আপনার পেনশন আর সুদ একই ব্যাংকে থাকলে বাক্সে টিক দিন।",
    "Taxed as salary": "বেতনের মতো করযোগ্য", "Standard deduction on it": "তার ওপর স্ট্যান্ডার্ড ডিডাকশন",
    "Bank, co-operative and post office deposit interest": "ব্যাংক, সমবায় ব্যাংক আর ডাকঘরের জমার সুদ",
    "SCSS interest": "SCSS-এর সুদ", "No standard deduction": "কোনো স্ট্যান্ডার্ড ডিডাকশন নেই",
    "Rent after the 30% deduction": "30% ছাড়ের পরে ভাড়া",
    "New regime: income taxed at slab rates": "নতুন ব্যবস্থা: স্ল্যাব হারে করযোগ্য আয়",
    "New regime: tax with cess": "নতুন ব্যবস্থা: সেস (cess) সহ কর",
    "Old regime: income before deductions": "পুরনো ব্যবস্থা: ছাড়ের আগে আয়",
    "Less 80TTB": "বাদ: 80TTB", "Less other old-regime deductions": "বাদ: পুরনো ব্যবস্থার অন্য ছাড়",
    "80C, 80D and the like": "80C, 80D ইত্যাদি",
    "Old regime: income taxed at slab rates": "পুরনো ব্যবস্থা: স্ল্যাব হারে করযোগ্য আয়",
    "Old regime: tax with cess": "পুরনো ব্যবস্থা: সেস (cess) সহ কর", "The cheaper regime": "সস্তা ব্যবস্থা",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "সুদে কর লাগে, TDS কাটা হোক বা না হোক; আপনার Form 26AS আর AIS যাচাই করুন। ভাড়া 30% ছাড়ের পরে দেখানো হয়েছে, পুরসভার কর ছাড়া; "
        "গৃহঋণের সুদের ছাড় পুরনো ব্যবস্থার ছাড়ে যোগ করুন।",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "আপনার কর: $2 ব্যবস্থায় <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "আপনার কর: $2 ব্যবস্থায় $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "কোনো কর নেই: $1 ব্যবস্থায় <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "কোনো কর নেই: $1 ব্যবস্থায় ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 ব্যবস্থা $2 সস্তা।"),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "ব্যাংক, সমবায় ব্যাংক আর ডাকঘরের জমায় আপনার সুদ থেকে $1 পুরনো ব্যবস্থায় বাদ দেওয়া যায়$2। অ্যানুইটি আর অন্য আয় ধরা হয় না।"),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "জমার আপনার পুরো সুদ $1 যদি একটি ব্যাংকেই থাকে, তবে সেই ব্যাংক তাতে 10% TDS ($2) কাটে কারণ এটা ₹1 লাখের বেশি, যদি না আপনি Form 121 দেন। "
     "একাধিক ব্যাংকের সুদ প্রতিটি ব্যাংকে আলাদা গোনা হয়।"),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "যতক্ষণ প্রতিটি ব্যাংক, ডাকঘর বা সমবায় ব্যাংকে সুদ বছরে ₹1 লাখ বা কম থাকে, জমার আপনার $1 সুদে TDS কাটা হয় না।"),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "নতুন ব্যবস্থায় $1, পুরনোয় $2, পেনশনের বেশি নয়"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 পর্যন্ত শূন্য; রিবেট (rebate) $2 পর্যন্ত আয় করমুক্ত করে"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "জমা আর SCSS-এর সুদের $1 পর্যন্ত"),
    (r"^Nil up to " + A + r" for your age$", "আপনার বয়সের জন্য $1 পর্যন্ত শূন্য"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 বছর বয়সে আপনি $2 দলে আছেন: পুরনো ব্যবস্থায় আয়ের প্রথম $3 করমুক্ত।"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 বছর বয়সে আপনি $2 দলে আছেন: পুরনো ব্যবস্থায় আয়ের প্রথম $3 শুধু বাসিন্দাদের জন্য করমুক্ত, তাই অনাবাসীদের কর ₹2.5 লাখের ওপর থেকে শুরু হয়।"),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "প্রবীণ নাগরিক হিসেবে $1-এর জন্য আমার কর: $3 ব্যবস্থায় $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, অ্যানুইটি বা ভাড়া",
    "Open if you have any other income":
        "অন্য কোনো আয় থাকলে খুলুন",
})
