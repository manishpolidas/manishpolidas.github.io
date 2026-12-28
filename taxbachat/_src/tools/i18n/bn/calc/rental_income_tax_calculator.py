"""Bengali page bn/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ভাড়ার আয়ে কর ক্যালকুলেটর",
    title=f"ভাড়ার আয়ে কর ক্যালকুলেটর: 30% ছাড়, সুদ, TDS, বাংলায়, {Y} | {C.SITE_NAME}",
    desc="ভাড়া দেওয়া বাড়ির ভাড়া আর খরচ লিখুন: বাড়ি থেকে আয় বা লোকসান, 30% ছাড়, সম্পত্তি কর, ঋণের সুদ, ভাড়াটের TDS আর দুই ব্যবস্থায় কর।",
    blurb="ভাড়া দেওয়া বাড়ির কর: 30% ছাড়, সম্পত্তি কর, ঋণের সুদ, লোকসান, সহ-মালিক আর TDS, দুই ব্যবস্থায়।",
    h1="ভাড়ার আয়ে কর ক্যালকুলেটর",
    lede="ভাড়া দেওয়া বাড়ির ভাড়া আর তার ওপর আপনার খরচ লিখুন। আপনি পাবেন বাড়ির সম্পত্তি থেকে আয় বা লোকসান, লোকসানের কতটা এখন কাজে লাগে, "
         "আপনার ভাড়াটে কত TDS কাটতে পারেন, আর পুরনো ও নতুন ব্যবস্থায় আপনার কর।",
    small="ভাড়াকে বাড়ির সম্পত্তির আয় ধরা হয়েছে। ধরে নেওয়া হয়েছে বাড়িটি বসবাসের, পুরো কর বছর ভাড়া দেওয়া ছিল যদি না কম মাস লেখেন, বাড়িটি আপনার, "
          "আর 2% বা 10% TDS ভাড়াটের ধরনের ওপর নির্ভর করে। বিদেশে দেওয়া সুদ, বাড়ির ব্যবসায়িক ব্যবহার আর জিনিসে ভাড়া ধরা হয়নি। " + SHORT,
    secs=[("এটি কীভাবে কাজ করে", [
        "বার্ষিক মূল্য (annual value): বাড়িটি যত ভাড়া আনতে পারে আর আপনি যে ভাড়া পান, তার মধ্যে যেটা বেশি। বছরের কিছু সময় বাড়ি খালি থাকলে "
        "আর ভাড়া যত পাওয়া যেত তার চেয়ে কম হলে, যে ভাড়া পেয়েছেন সেটাই।",
        "সম্পত্তি কর বাদ দিন: বছরে আপনার দেওয়া পুরসভার কর বাদ যায়। ভাড়াটের দেওয়া কর নয়।",
        "30% বাদ দিন: বাকি অংশের 30%, মেরামত আর রক্ষণাবেক্ষণের জন্য। কোনো বিল লাগে না।",
        "সুদ বাদ দিন: বাড়ির ঋণের পুরো সুদ, কোনো সীমা নেই। বাড়ি তৈরি শেষ হওয়ার আগের সুদ পাঁচ ভাগে আসে।",
        "বাকিটায় কর: মুনাফা আপনার অন্য আয়ের সঙ্গে যোগ হয়। লোকসান পুরনো ব্যবস্থায় ₹2 লাখ পর্যন্ত বাদ যায়, নতুনে একদমই নয়।"]),
          ("মনে রাখুন", [
        "30%-এর মধ্যেই মেরামত, ভাড়া আদায় আর রক্ষণাবেক্ষণের সব খরচ ধরা; মেরামত আলাদা করে বাদ দেবেন না।",
        "TDS কাটা হলেও পুরো ভাড়া দেখান, তারপর Form 26AS থেকে TDS-এর ক্রেডিট নিন।",
        "ব্যক্তি বা HUF ভাড়াটে ভাড়া মাসে ₹50,000-এর বেশি হলে 2% কাটেন; কোম্পানি বা ফার্ম বাড়ির জন্য 10% (ধারা 393)।",
        "নতুন ব্যবস্থায় ভাড়া দেওয়া বাড়ির লোকসান আপনার বেতনের কর কমায় না আর চিরতরে চলে যায়। লোকসান বড় হলে দুই ব্যবস্থার তুলনা করুন।",
        "সহ-মালিকরা নিজের নিজের ভাগ দেখান, যদি দলিলে ভাগ লেখা থাকে আর প্রত্যেকে নিজের টাকায় দিয়ে থাকেন।"])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "ভাড়া", "Rent you get each month": "প্রতি মাসে পাওয়া ভাড়া", "From your tenant, before any TDS they cut": "ভাড়াটের থেকে, তাঁর কাটা TDS-এর আগে",
    "Months the home was let out": "কত মাস বাড়ি ভাড়া দেওয়া ছিল",
    "Blank means all 12. Fewer means it stood empty for part of the year": "খালি মানে পুরো 12। কম মানে বছরের কিছু সময় বাড়ি খালি ছিল",
    "Rent it could fetch each month": "প্রতি মাসে এটা কত ভাড়া আনতে পারে",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "শুধু যদি এটা আপনার পাওয়া ভাড়ার চেয়ে বেশি হয়, যেমন বাজারের চেয়ে কম ভাড়া। খালি: যে ভাড়া পান",
    "Rent you could not recover this year": "এ বছর যে ভাড়া আদায় হয়নি",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "যে ভাড়া ভাড়াটে কখনও দেননি আর আপনি আদায়ের চেষ্টা করেছেন। শর্তগুলি ইংরেজি পাতায় আছে",
    "Your share of the home, %": "বাড়িতে আপনার ভাগ, %",
    "Co-owners each report their own share. Blank means you own all of it": "প্রত্যেক সহ-মালিক নিজের ভাগ দেখান। খালি মানে পুরো বাড়ি আপনার",
    "What you pay": "আপনি কী দেন", "Property tax you paid this year": "এ বছর আপনার দেওয়া সম্পত্তি কর",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "এই কর বছরে পুরসভাকে আপনার দেওয়া কর, তা যে বছরেরই হোক",
    "Home-loan interest for the year": "বছরের গৃহঋণের সুদ",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "পুরো বাড়ির; আপনার ভাগ নিজে থেকেই বের হয়। ভাড়া দেওয়া বাড়িতে কোনো সীমা নেই",
    "Interest paid before the home was finished": "বাড়ি তৈরি শেষ হওয়ার আগে দেওয়া সুদ",
    "Home finished this year: part 1 of 5": "বাড়ি এ বছর শেষ হয়েছে: 5-এর মধ্যে ভাগ 1", "Finished last year: part 2 of 5": "গত বছর শেষ হয়েছে: 5-এর মধ্যে ভাগ 2",
    "Finished 2 years ago: part 3 of 5": "2 বছর আগে শেষ হয়েছে: 5-এর মধ্যে ভাগ 3", "Finished 3 years ago: part 4 of 5": "3 বছর আগে শেষ হয়েছে: 5-এর মধ্যে ভাগ 4",
    "Finished 4 years ago: part 5 of 5": "4 বছর আগে শেষ হয়েছে: 5-এর মধ্যে ভাগ 5",
    "It is claimed in five equal parts from the year the home is finished": "এটা বাড়ি তৈরি শেষ হওয়ার বছর থেকে পাঁচটি সমান ভাগে বাদ যায়",
    "Total interest paid before it was finished": "তৈরি শেষ হওয়ার আগে দেওয়া মোট সুদ", "All of it, from your lender’s certificates": "পুরোটা, আপনার ঋণদাতার সার্টিফিকেট থেকে",
    "House property loss brought forward": "এগিয়ে আনা বাড়ির সম্পত্তির লোকসান",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "আগের কর বছরগুলি থেকে, 8 বছর পেছন পর্যন্ত; আগে এ বছরের ভাড়া থেকে বাদ যায়",
    "Your tenant": "আপনার ভাড়াটে", "Who pays you rent": "আপনাকে ভাড়া কে দেন", "An individual or HUF": "কোনো ব্যক্তি বা HUF",
    "A company, firm or audited business": "কোনো কোম্পানি, ফার্ম বা অডিট হওয়া ব্যবসা", "Decides the TDS rate, if any": "এতেই TDS-এর হার ঠিক হয়, যদি লাগে",
    "Your other income, to work out the tax": "কর হিসাবের জন্য আপনার অন্য আয়", "Other income a year": "বছরের অন্য আয়",
    "Old-regime deductions": "পুরনো ব্যবস্থার ছাড়",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS আর বাকিগুলি, শুধু পুরনো ব্যবস্থার জন্য",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS আর বাকিগুলি (এখন ধারা 123 থেকে 154), শুধু পুরনো ব্যবস্থার জন্য",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "প্রতি মাসে পাওয়া ভাড়া লিখুন।",
    "Your share should be more than 0% and at most 100%.": "আপনার ভাগ 0%-এর বেশি আর সর্বোচ্চ 100% হতে হবে।",
    "Months let out should be between 0 and 12.": "ভাড়ার মাস 0 থেকে 12-র মধ্যে হতে হবে।",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "বাড়ি থেকে আপনার আয় দেখতে মাসিক ভাড়া, বা আপনার দেওয়া সুদ আর সম্পত্তি কর লিখুন।",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "যে ভাড়া আদায় হয়নি তা ভাড়ার মাসগুলির ভাড়ার চেয়ে বেশি। দুটো অঙ্কই যাচাই করুন।",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "নতুন ব্যবস্থায় লোকসান আপনার অন্য আয় কমাতে পারে না, তাই সেখানে আপনার কর বদলায় না।",
    "Vacancy relief.": "খালি থাকার ছাড়।", "The annual value is the higher figure.": "বার্ষিক মূল্য বড় অঙ্কটা।",
    "Your tenant should cut tax.": "আপনার ভাড়াটের কর কাটা উচিত।",
    "Annual value": "বার্ষিক মূল্য (annual value)", "Annual value, your share": "বার্ষিক মূল্য, আপনার ভাগ",
    "Less property tax you paid": "বাদ: আপনার দেওয়া সম্পত্তি কর", "Less 30% standard deduction": "বাদ: 30% স্ট্যান্ডার্ড ডিডাকশন",
    "Less home-loan interest": "বাদ: গৃহঋণের সুদ", "Less loss brought forward": "বাদ: এগিয়ে আনা লোকসান",
    "Loss from house property": "বাড়ির সম্পত্তি থেকে লোকসান", "Income or loss from house property": "বাড়ির সম্পত্তি থেকে আয় বা লোকসান",
    "Carried forward, old regime": "এগিয়ে নেওয়া, পুরনো ব্যবস্থা",
    "Earlier loss still to carry forward": "আগের লোকসান যা এখনও এগিয়ে যাবে", "New regime tax": "নতুন ব্যবস্থার কর",
    "TDS your tenant may cut": "ভাড়াটে যে TDS কাটতে পারেন",
    "Rent for the year": "বছরের ভাড়া", "Less rent you couldn’t recover": "বাদ: যে ভাড়া আদায় হয়নি",
    "Left out if the tenant defaulted and you took the steps the rules ask": "বাদ দেওয়া, যদি ভাড়াটে না দিয়ে থাকেন আর আপনি নিয়মে বলা পদক্ষেপ নিয়ে থাকেন",
    "Rent it could fetch": "এটা কত ভাড়া আনতে পারে",
    "Empty part of the year and the rent is lower, so the rent received": "বছরের কিছু সময় খালি ছিল আর ভাড়া কম, তাই পাওয়া ভাড়া",
    "The higher of the rent it could fetch and the rent received": "যত ভাড়া আনতে পারে আর যা পেয়েছেন, তার মধ্যে বেশিটা",
    "Your share": "আপনার ভাগ", "Less property tax paid": "বাদ: দেওয়া সম্পত্তি কর",
    "Tax you paid to the local body in the year": "বছরে স্থানীয় সংস্থাকে আপনার দেওয়া কর",
    "Tax you paid to the local body in the year, your share": "বছরে স্থানীয় সংস্থাকে আপনার দেওয়া কর, আপনার ভাগ",
    "Net annual value": "নিট বার্ষিক মূল্য", "Less 30%": "বাদ: 30%", "A flat allowance for repairs; no bills needed": "মেরামতের সোজা ছাড়; কোনো বিল লাগে না",
    "Less interest": "বাদ: সুদ", "In full for a let-out home": "ভাড়া দেওয়া বাড়িতে পুরোটা", "In full for a let-out home, your share": "ভাড়া দেওয়া বাড়িতে পুরোটা, আপনার ভাগ",
    "Less pre-construction interest": "বাদ: নির্মাণের আগের সুদ",
    "Set off against house property income only": "শুধু বাড়ির সম্পত্তির আয় থেকে বাদ যায়", "A minus sign is a loss": "মাইনাস চিহ্ন মানে লোকসান",
    "Set off this year, old regime": "এ বছর সমন্বয়, পুরনো ব্যবস্থা", "Up to ₹2 lakh against other income (section 109)": "অন্য আয় থেকে ₹2 লাখ পর্যন্ত (ধারা 109)",
    "Carried forward": "এগিয়ে নেওয়া", "Up to 8 years, against house property income (section 110)": "8 বছর পর্যন্ত, বাড়ির সম্পত্তির আয় থেকে (ধারা 110)",
    "Old regime tax without the house": "বাড়ি ছাড়া পুরনো ব্যবস্থার কর", "New regime tax without the house": "বাড়ি ছাড়া নতুন ব্যবস্থার কর",
    "A loss can’t reduce other income": "লোকসান অন্য আয় কমাতে পারে না",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "আপনার দোকান বা অফিসের ভাড়াও বাড়ির সম্পত্তির আয়, যদি না আপনি নিজে সেখানে ব্যবসা চালান।",
    "To use the old regime a salaried person must file by the due date.":
        "পুরনো ব্যবস্থা নিতে বেতনভোগীকে শেষ তারিখের মধ্যে রিটার্ন জমা দিতে হবে।",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "প্রত্যেক সহ-মালিক নিজের ভাগ দেখান, যদি দলিলে ভাগ লেখা থাকে আর প্রত্যেকে নিজের টাকায় দিয়ে থাকেন।",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS আগেই দেওয়া কর: এটা আপনার করে ক্রেডিট হয় আর Form 26AS আর আপনার AIS-এ দেখা যায়। এটা পুরো ভাড়ার ওপর কাটা হয়, তাই সহ-মালিকদের মধ্যে ভাগ হয়।",
    "Old regime": "পুরনো ব্যবস্থা", "New regime": "নতুন ব্যবস্থা", "House saves": "বাড়িতে সাশ্রয়", "House adds": "বাড়িতে বাড়ল",
    "Loss set off": "সমন্বয় করা লোকসান", "Loss used": "কাজে লাগা লোকসান",
    "Item": "খাত", "Amount": "অঙ্ক", "Property tax": "সম্পত্তি কর", "30% deduction": "30% ছাড়", "Annual value (your share)": "বার্ষিক মূল্য (আপনার ভাগ)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "এই বাড়ি থেকে আপনার আয়: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "এই বাড়ি থেকে আপনার লোকসান: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "এই বাড়িতে করযোগ্য কিছু নেই: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "এটা কত কর যোগ করে তা দেখতে আপনার বেতন বা অন্য আয় লিখুন। 30% ছাড় আর সুদের পরে বাড়ি থেকে $1।"),
    (r"^a loss of " + A + r"$", "$1 লোকসান"),
    (r"^income of " + A + r"$", "$1 আয়"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "পুরনো ব্যবস্থায় এটা আপনার কর $1 কমায়, কারণ লোকসানের ₹2 লাখ পর্যন্ত আপনার অন্য আয় থেকে বাদ যায়।"),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "পুরনো ব্যবস্থায় এটা আপনার কর কমায় না, যা লোকসানসহ বা ছাড়া $1।"),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "এটা পুরনো ব্যবস্থায় আপনার করে $1 আর নতুনে $2 যোগ করে।"),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 ব্যবস্থায় আপনি মোট $1 দেন$3।"),
    (r"^, " + A + r" less than in the other$", ", অন্যটার চেয়ে $1 কম"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 লোকসান।</b> পুরনো ব্যবস্থা: এ বছর $2 আপনার অন্য আয় থেকে বাদ যায়$3। নতুন ব্যবস্থা: এর কিছুই আপনার অন্য আয় কমাতে পারে না, আর আইন এটাকে শেষ ধরে, "
     "তাই কিছুই এগিয়ে যাবে বলে ধরবেন না।"),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " আর $1 8 বছর এগিয়ে যায়, শুধু বাড়ির সম্পত্তির আয় থেকে বাদ যাওয়ার জন্য"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " আর $1 8 বছর এগিয়ে যায়, শুধু বাড়ির সম্পত্তির আয় থেকে বাদ যাওয়ার জন্য"),
    (r"^A loss of " + A + r"\.$", "$1 লোকসান।"),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>খালি থাকার ছাড়।</b> বাড়ি $1 মাস খালি ছিল আর ভাড়া যত পাওয়া যেত তার চেয়ে কম ছিল, তাই বার্ষিক মূল্য আপনার পাওয়া $2, এটা যা আয় করতে পারত সেই $3 নয়।"),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>বার্ষিক মূল্য বড় অঙ্কটা।</b> বাড়ি $1 আনতে পারত, আপনার পাওয়া $2-এর চেয়ে বেশি, আর খালি থাকার ছাড় তখনই মেলে যখন বাড়ি বছরের কিছু সময় খালি ছিল।"),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>আপনার ভাড়াটের কর কাটা উচিত।</b> মাসে ₹50,000-এর বেশি ভাড়া: $2-এর ওপর প্রায় $1, যার ক্রেডিট আপনি নিজের রিটার্নে নেন।"),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "মাসে ₹50,000-এর বেশি ভাড়া: $2-এর ওপর প্রায় $1, যার ক্রেডিট আপনি নিজের রিটার্নে নেন।"),
    (r"^Less pre-construction interest, part (\d) of 5$", "বাদ: নির্মাণের আগের সুদ, 5-এর মধ্যে ভাগ $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 মাস"),
    (r"^([\d.]+%) of the annual value$", "বার্ষিক মূল্যের $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; ভাড়া মাসে ₹50,000-এর বেশি"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% ছাড় আর সুদের পরে এ বছর ভাড়া দেওয়া বাড়ি থেকে আমার আয় $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "শুধু দেরিতে রিটার্ন জমা দিলেই বাড়ির লোকসান বাতিল হয় না (ধারা 121-এ এর উল্লেখ নেই)। কিন্তু দেরিতে জমা দেওয়া বেতনভোগীর কর নতুন ব্যবস্থায় হয়, যেখানে এই পাতা লোকসান এগিয়ে যায় না বলে ধরে।",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>আগের লোকসান কোথা থেকে এসেছে দেখুন।</b> আপনি নিজে যে বাড়িতে থাকেন, তার ঋণের সুদ থেকে হওয়া লোকসান নতুন ব্যবস্থায় বাদ যায় না (ধারা 202(2)(b))। আপনারটা তেমন হলে, নতুন ব্যবস্থার কর এখানে দেখানোর চেয়ে বেশি হবে।",
    "Empty months, co-owners or unpaid rent":
        "খালি মাস, সহ-মালিক বা না পাওয়া ভাড়া",
    "Also a rent below the market":
        "বাজারের চেয়ে কম ভাড়াও",
    "Earlier interest or loss":
        "আগের সুদ বা লোকসান",
    "Before it was finished":
        "বাড়ি শেষ হওয়ার আগের",
    "Matters above ₹50,000 a month":
        "মাসে ₹50,000-এর বেশি হলে দরকারি",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "আগের লোকসান কোথা থেকে এসেছে দেখুন। আপনি নিজে যে বাড়িতে থাকেন, তার ঋণের সুদ থেকে হওয়া লোকসান নতুন ব্যবস্থায় বাদ যায় না (ধারা 202(2)(b))। আপনারটা তেমন হলে, নতুন ব্যবস্থার কর এখানে দেখানোর চেয়ে বেশি হবে।",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>আরেকটি ব্যাখ্যা।</b> ধারা 21(2) এই ছাড় দেয় যখন ভাড়া “এমন খালি থাকার কারণে” কম হয়। খালি মাস না থাকলেও আপনার ভাড়া $1-এর কম হত, তাই আধিকারিক বলতে পারেন যে খালি থাকাটা কারণ নয়, আর $2-কে বার্ষিক মূল্য ধরতে পারেন। এই পাতা আপনার পাওয়া ভাড়া ধরে; $3খালি থাকা আর অনাদায়ী ভাড়ার যাচাই</a> দুটোই দেখায়।"),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "আরেকটি ব্যাখ্যা। ধারা 21(2) এই ছাড় দেয় যখন ভাড়া “এমন খালি থাকার কারণে” কম হয়। খালি মাস না থাকলেও আপনার ভাড়া $1-এর কম হত, তাই আধিকারিক বলতে পারেন যে খালি থাকাটা কারণ নয়, আর $2-কে বার্ষিক মূল্য ধরতে পারেন। এই পাতা আপনার পাওয়া ভাড়া ধরে; খালি থাকা আর অনাদায়ী ভাড়ার যাচাই দুটোই দেখায়।"),
]
