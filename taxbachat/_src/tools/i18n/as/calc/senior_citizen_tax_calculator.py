"""Assamese page as/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="জ্যেষ্ঠ নাগৰিক কৰ কেলকুলেটৰ",
    title=f"অসমীয়াত জ্যেষ্ঠ নাগৰিক কৰ কেলকুলেটৰ, {Y} | {C.SITE_NAME}",
    desc="60 বছৰ বা তাতকৈ বেছি বয়সৰ লোকৰ বাবে: পেঞ্চন, সুত, SCSS আৰু ভাড়াত দুয়োটা ব্যৱস্থাত কৰ, 80TTB, TDS, অগ্ৰিম কৰ আৰু 75 বছৰত ৰিটাৰ্ণ দাখিল নকৰাৰ নিয়ম।",
    blurb="60 বছৰ আৰু তাতকৈ বেছি: পেঞ্চন, সুত আৰু ভাড়াত দুয়োটা ব্যৱস্থাত কৰ, 80TTB সহ।",
    h1="জ্যেষ্ঠ নাগৰিক কৰ কেলকুলেটৰ",
    lede="আপোনাৰ পেঞ্চন, সুত, SCSS আৰু ভাড়া দিয়ক। দুয়োটা ব্যৱস্থাত আপোনাৰ কৰ চাওক, পুৰণিটোত 80TTB ৰে কি বাচে, TDS কেতিয়া কটা হয়, আৰু 75 বছৰত আপুনি ৰিটাৰ্ণ দাখিল কৰিব নালাগে নেকি।",
    small=f"ধৰি লোৱা হৈছে যে {Y} ত যিকোনো সময়ত আপোনাৰ বয়স 60 বছৰ বা তাতকৈ বেছি। ভাড়া 30% কৰ্তনৰ পিছত দেখুওৱা হৈছে, পৌৰ কৰ অবিহনে। SCSS ৰ সুত কৰযোগ্য আৰু 80TTB ত আপোনাৰ অন্য জমাৰ সুতৰ সৈতে একেটা ₹50,000 সীমাৰ ভিতৰত গণনা হয়। " + SHORT,
    secs=[("ই কেনেকৈ কাম কৰে", [
        "পুৰণি নিয়োগকৰ্তাৰ পৰা পোৱা পেঞ্চন দৰমহাৰ দৰে কৰযোগ্য, সেয়েহে তাত মানক কৰ্তন পোৱা যায়: নতুন ব্যৱস্থাত ₹75,000, পুৰণিত ₹50,000, পেঞ্চনতকৈ বেছি নহয়। বাৰ্ষিকী (annuity) আৰু পাৰিবাৰিক পেঞ্চন দৰমহা নহয়।",
        "জমাৰ সুত, SCSS ৰ সুত আৰু ভাড়া (30% বাদ দি) স্লেবৰ হাৰত যোগ হয়।",
        "নতুন ব্যৱস্থা: যিকোনো বয়সত ₹4 লাখলৈকে শূন্য, আৰু ৰেহাই (rebate) এ ₹12 লাখলৈকে আয় কৰমুক্ত কৰে। পুৰণি ব্যৱস্থা: নিবাসীৰ বাবে 60 ৰ পৰা ₹3 লাখ আৰু 80 ৰ পৰা ₹5 লাখলৈকে শূন্য, জমাৰ সুতৰ ₹50,000 লৈকে 80TTB, আৰু আপোনাৰ অন্য কৰ্তন।",
        "ব্যৱসায়ৰ আয় নাথাকিলে আপুনি প্ৰতি বছৰে ৰিটাৰ্ণ দাখিল কৰোঁতে ব্যৱস্থা বাছে।"]),
          ("TDS, অগ্ৰিম কৰ আৰু ৰিটাৰ্ণ", [
        "বেংক, সমবায় বেংক বা ডাকঘৰে জ্যেষ্ঠ নাগৰিকৰ সুতত TDS তেতিয়াহে কাটে যেতিয়া সেই বেংকত সুত বছৰত ₹1 লাখতকৈ বেছি হয়। বছৰটোৰ কৰ শূন্য হ’লে প্ৰতিটো বেংকক Form 121 দিয়ক (ই Form 15G আৰু 15H ৰ ঠাই লৈছে)।",
        "ব্যৱসায় বা বৃত্তিৰ আয় নথকা 60 বছৰ বা তাতকৈ বেছি বয়সৰ নিবাসীয়ে অগ্ৰিম কৰ নিদিয়ে। বাকী কৰ ৰিটাৰ্ণ দাখিলৰ আগতে স্ব-মূল্যায়ন কৰ (self-assessment tax) হিচাপে দিয়ক।",
        "কেৱল পেঞ্চন আৰু পেঞ্চন দিয়া একেটা বেংকৰ সুত থকা 75 বছৰ বা তাতকৈ বেছি বয়সৰ নিবাসীয়ে সেই বেংকক Form 125 (পুৰণি Form 12BBA) দিয়ে আৰু বেংকে কৰ কাটি লয়। তেতিয়া ৰিটাৰ্ণ দাখিল বাধ্যতামূলক নহয়; ৰিফাণ্ডৰ বাবে বা অন্য আয় থাকিলে দাখিল কৰক।"])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS ৰ সুতসহ", "60 to 79": "60 ৰ পৰা 79", "80 or older": "80 বা তাতকৈ বেছি",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "আপোনাৰ বিষয়ে", "60 to 79, or 80 and over": "60 ৰ পৰা 79, বা 80 আৰু তাতকৈ বেছি",
    "Only residents get the higher old-regime limit and 80TTB": "পুৰণি ব্যৱস্থাৰ উচ্চ সীমা আৰু 80TTB কেৱল নিবাসীয়েহে পায়",
    "Your income for the year": "বছৰটোৰ আপোনাৰ আয়",
    "Pension from a former employer": "পুৰণি নিয়োগকৰ্তাৰ পৰা পেঞ্চন",
    "Taxed as salary; the standard deduction comes off": "দৰমহাৰ দৰে কৰযোগ্য; মানক কৰ্তন বাদ যায়",
    "Interest on bank, co-operative bank and post office deposits": "বেংক, সমবায় বেংক আৰু ডাকঘৰৰ জমাৰ সুত",
    "Savings, fixed and recurring deposits": "সঞ্চয়ী, স্থায়ী (FD) আৰু আৱৰ্তক (RD) জমা",
    "Senior Citizens Savings Scheme interest": "জ্যেষ্ঠ নাগৰিক সঞ্চয় আঁচনি (SCSS) ৰ সুত",
    "Taxable; counts for 80TTB with your deposit interest": "কৰযোগ্য; আপোনাৰ জমাৰ সুতৰ সৈতে 80TTB ত গণনা হয়",
    "Annuity and other income": "বাৰ্ষিকী (annuity) আৰু অন্য আয়",
    "Annuity from an insurer, dividends and the like": "বীমা কোম্পানীৰ পৰা বাৰ্ষিকী, লাভাংশ (dividend) আদি",
    "Rent received a year": "বছৰত পোৱা ভাড়া", "30% comes off automatically": "30% নিজে নিজে বাদ যায়",
    "Deductions and other facts": "কৰ্তন আৰু অন্যান্য কথা", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB আদি",
    "I have business or professional income": "মোৰ ব্যৱসায় বা বৃত্তিৰ আয় আছে",
    "No advance tax exemption then": "তেতিয়া অগ্ৰিম কৰৰ পৰা ৰেহাই নাপায়",
    "My pension and interest are all with the one bank that pays my pension": "মোৰ পেঞ্চন আৰু সকলো সুত মোৰ পেঞ্চন দিয়া একেটা বেংকতে আছে",
    "For the 75-and-over no-return rule": "75 আৰু তাতকৈ বেছি বয়সত ৰিটাৰ্ণ দাখিল নকৰাৰ নিয়মৰ বাবে",
    "Can you file Form 15H?": "আপুনি Form 15H দিব পাৰিবনে?",
    "Senior Citizens Savings Scheme": "জ্যেষ্ঠ নাগৰিক সঞ্চয় আঁচনি (SCSS)",
    "Health insurance deduction (80D)": "স্বাস্থ্য বীমা কৰ্তন (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "বছৰটোৰ আপোনাৰ পেঞ্চন, সুত বা ভাড়া দিয়ক।",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 মাৰ্চ 2027 ত আপোনাৰ বয়স দিয়ক। পুৰণি ব্যৱস্থাৰ উচ্চ কৰমুক্ত সীমা 60 ত আৰম্ভ হয় আৰু 80 ত আকৌ বাঢ়ে।",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "এই কেলকুলেটৰ তেওঁলোকৰ বাবে যিসকল বছৰটোৰ যিকোনো সময়ত 60 বা তাতকৈ বেছি বয়সৰ। কম বয়সৰ কৰদাতাই আয়কৰ কেলকুলেটৰ ব্যৱহাৰ কৰক।",
    "Check the age: it should be your age in years.": "বয়স পৰীক্ষা কৰক: ই বছৰত আপোনাৰ বয়স হ’ব লাগে।",
    "Both regimes give the same tax.": "দুয়োটা ব্যৱস্থাতে কৰ সমান।",
    "Non-resident.": "অনিবাসী।",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "অনিবাসীৰ বাবে উচ্চ কৰমুক্ত সীমা, 80TTB বা ৰেহাই (rebate) একো নাই, সেয়েহে পুৰণি ব্যৱস্থাত ₹2.5 লাখৰ ওপৰৰ আয়ত কৰ আৰম্ভ হয়।",
    "80TTB.": "80TTB।", "TDS.": "TDS।", "Form 121.": "Form 121।",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "বছৰটোৰ আপোনাৰ কৰ শূন্য, সেয়েহে সুতত TDS বন্ধ কৰিবলৈ আপুনি প্ৰতিটো বেংকক Form 121 ঘোষণা (পুৰণি Form 15H) দিব পাৰে।",
    "No advance tax.": "অগ্ৰিম কৰ নালাগে।",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "আপুনি ব্যৱসায়িক আয় নথকা 60 বা তাতকৈ বেছি বয়সৰ নিবাসী, সেয়েহে বাকী কৰ ৰিটাৰ্ণ দাখিলৰ আগতে এবাৰতে দিব পাৰে।",
    "Advance tax applies.": "অগ্ৰিম কৰ প্ৰযোজ্য।",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ব্যৱসায় বা বৃত্তিৰ আয় থাকিলে জ্যেষ্ঠ নাগৰিকৰ ৰেহাই নাপায়, সেয়েহে TDS ৰ পিছত বাকী কৰ ₹10,000 বা তাতকৈ বেছি হ’লে কিস্তিত কৰ দিয়ক।",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "অনিবাসী হিচাপে, TDS ৰ পিছত বাকী কৰ ₹10,000 বা তাতকৈ বেছি হ’লে কিস্তিত কৰ দিয়ক।",
    "You may not need to file a return.": "হয়তো আপুনি ৰিটাৰ্ণ দাখিল কৰিব নালাগে।",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 বা তাতকৈ বেছি বয়সত, কেৱল পেঞ্চন আৰু সুত থাকিলে আৰু সকলো পেঞ্চন দিয়া একেটা বেংকতে থাকিলে, আপুনি সেই বেংকক Form 125 (ই Form 12BBA ৰ ঠাই লৈছে) দিব পাৰে আৰু বেংকে আপোনাৰ কৰ কাটি লয়। বেছিকৈ কটা কৰৰ ৰিফাণ্ড লাগিলে বা অন্য আয় থাকিলে তথাপি ৰিটাৰ্ণ দাখিল কৰিব লাগিব।",
    "The no-return rule for age 75 and over does not apply yet.": "75 আৰু তাতকৈ বেছি বয়সত ৰিটাৰ্ণ দাখিল নকৰাৰ নিয়ম এতিয়াও প্ৰযোজ্য নহয়।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "ইয়াৰ বাবে কেৱল পেঞ্চন আৰু সুত থাকিব লাগে, সুত পেঞ্চন দিয়া একেটা বেংকৰ পৰা, আৰু ভাড়া, SCSS বা বাৰ্ষিকীৰ দৰে কোনো অন্য আয় থাকিব নালাগে।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "ইয়াৰ বাবে কেৱল পেঞ্চন আৰু সুত থাকিব লাগে, সুত পেঞ্চন দিয়া একেটা বেংকৰ পৰা, আৰু ভাড়া, SCSS বা বাৰ্ষিকীৰ দৰে কোনো অন্য আয় থাকিব নালাগে। আপোনাৰ পেঞ্চন আৰু সুত একেটা বেংকত থাকিলে বাকচত চিন দিয়ক।",
    "Taxed as salary": "দৰমহাৰ দৰে কৰযোগ্য", "Standard deduction on it": "তাৰ ওপৰত মানক কৰ্তন",
    "Bank, co-operative and post office deposit interest": "বেংক, সমবায় বেংক আৰু ডাকঘৰৰ জমাৰ সুত",
    "SCSS interest": "SCSS ৰ সুত", "No standard deduction": "কোনো মানক কৰ্তন নাই",
    "Rent after the 30% deduction": "30% কৰ্তনৰ পিছৰ ভাড়া",
    "New regime: income taxed at slab rates": "নতুন ব্যৱস্থা: স্লেবৰ হাৰত কৰ লগা আয়",
    "New regime: tax with cess": "নতুন ব্যৱস্থা: উপকৰ (cess) সহ কৰ",
    "Old regime: income before deductions": "পুৰণি ব্যৱস্থা: কৰ্তনৰ আগৰ আয়",
    "Less 80TTB": "বাদ: 80TTB", "Less other old-regime deductions": "বাদ: পুৰণি ব্যৱস্থাৰ অন্যান্য কৰ্তন",
    "80C, 80D and the like": "80C, 80D আদি",
    "Old regime: income taxed at slab rates": "পুৰণি ব্যৱস্থা: স্লেবৰ হাৰত কৰ লগা আয়",
    "Old regime: tax with cess": "পুৰণি ব্যৱস্থা: উপকৰ (cess) সহ কৰ", "The cheaper regime": "সস্তা ব্যৱস্থাটো",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "TDS কটা হওক বা নহওক, সুতত কৰ লাগে; আপোনাৰ Form 26AS আৰু AIS পৰীক্ষা কৰক। ভাড়া 30% কৰ্তনৰ পিছত দেখুওৱা হৈছে, পৌৰ কৰ অবিহনে; গৃহ ঋণৰ সুতৰ কৰ্তন পুৰণি ব্যৱস্থাৰ কৰ্তনত যোগ কৰক।",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "আপোনাৰ কৰ: $2 ব্যৱস্থাত <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "আপোনাৰ কৰ: $2 ব্যৱস্থাত $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "কোনো কৰ নাই: $1 ব্যৱস্থাত <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "কোনো কৰ নাই: $1 ব্যৱস্থাত ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 ব্যৱস্থা $2 সস্তা।"),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "বেংক, সমবায় বেংক আৰু ডাকঘৰৰ জমাৰ আপোনাৰ সুতৰ $1 পুৰণি ব্যৱস্থাত কাটিব পাৰি$2। বাৰ্ষিকী আৰু অন্য আয় গণনা নহয়।"),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "জমাৰ আপোনাৰ সম্পূৰ্ণ সুত $1 এটা বেংকতে থাকিলে, সেই বেংকে তাৰ ওপৰত 10% TDS ($2) কাটে কাৰণ ই ₹1 লাখতকৈ বেছি, যদিহে আপুনি Form 121 নিদিয়ে। কেইবাটাও বেংকৰ সুত প্ৰতিটো বেংকত সুকীয়াকৈ গণনা হয়।"),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "প্ৰতিটো বেংক, ডাকঘৰ বা সমবায় বেংকত সুত বছৰত ₹1 লাখ বা তাতকৈ কম থাকে যেতিয়ালৈকে, জমাৰ আপোনাৰ $1 সুতত TDS কটা নহয়।"),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "নতুন ব্যৱস্থাত $1, পুৰণিত $2, পেঞ্চনতকৈ বেছি নহয়"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 লৈকে শূন্য; ৰেহাই (rebate) এ $2 লৈকে আয় কৰমুক্ত কৰে"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "জমা আৰু SCSS ৰ সুতৰ $1 লৈকে"),
    (r"^Nil up to " + A + r" for your age$", "আপোনাৰ বয়সৰ বাবে $1 লৈকে শূন্য"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 বছৰ বয়সত আপুনি $2 ৰ গোটত: পুৰণি ব্যৱস্থাত আয়ৰ প্ৰথম $3 কৰমুক্ত।"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 বছৰ বয়সত আপুনি $2 ৰ গোটত: পুৰণি ব্যৱস্থাত আয়ৰ প্ৰথম $3 কেৱল নিবাসীৰ বাবে কৰমুক্ত, সেয়েহে অনিবাসীৰ ক্ষেত্ৰত ₹2.5 লাখৰ ওপৰত কৰ আৰম্ভ হয়।"),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "জ্যেষ্ঠ নাগৰিক হিচাপে $1 ৰ বাবে মোৰ কৰ: $3 ব্যৱস্থাত $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, এনুইটি বা ভাড়া",
    "Open if you have any other income":
        "অন্য কোনো আয় থাকিলে খোলক",
})
