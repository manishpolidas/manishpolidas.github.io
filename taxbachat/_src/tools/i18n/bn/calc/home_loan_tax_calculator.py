"""Bengali page bn/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "পুরনো ব্যবস্থায় "

PAGE = dict(
    name="গৃহঋণ (home loan) কর ক্যালকুলেটর",
    title=f"গৃহঋণ কর ক্যালকুলেটর: সুদ, আসল, 80EE, 80EEA, বাংলায়, {Y} | {C.SITE_NAME}",
    desc="ঋণদাতার সার্টিফিকেট থেকে সুদ আর আসল লিখুন: গৃহঋণে দুই ব্যবস্থায় কত কর বাঁচে, নিজের বা ভাড়া দেওয়া বাড়িতে, একা বা সহ-মালিকের সঙ্গে।",
    blurb="গৃহঋণে দুই ব্যবস্থায় কত কর বাঁচে: সুদ, আসল, ভাড়া দেওয়া বাড়ি, যৌথ ঋণ।",
    h1="গৃহঋণ (home loan) কর ক্যালকুলেটর",
    lede="আপনার ঋণদাতার সার্টিফিকেট থেকে এ বছরের সুদ আর আসল লিখুন, আর দেখুন আপনার গৃহঋণ প্রতিটি ব্যবস্থায় কত কর বাঁচায়, "
         "নিজে থাকার বাড়ির জন্য বা ভাড়া দেওয়া বাড়ির জন্য, একা বা কোনো সহ-মালিকের সঙ্গে।",
    small="ধরে নেওয়া হয়েছে একটি বাড়ি আর একটি ঋণ আছে, আপনি 60-এর কম বয়সী বাসিন্দা যদি না বয়স লেখেন, আর বাড়ি থেকে অন্য কোনো আয় নেই। " + SHORT,
    secs=[("এটি কীভাবে কাজ করে", [
        "নিজে থাকার বাড়ি: পুরনো ব্যবস্থায় বছরে ₹2 লাখ পর্যন্ত সুদ আপনার আয় থেকে বাড়ির সম্পত্তির লোকসান হিসেবে বাদ যায়। ঋণ মেরামতের জন্য হলে, "
        "বা ঋণ নেওয়ার বছরের শেষ থেকে পাঁচ বছর পরে বাড়ি তৈরি শেষ হলে, সীমা ₹30,000। নতুন ব্যবস্থায় কিছুই পাওয়া যায় না।",
        "ভাড়া দেওয়া বাড়ি: ভাড়া বাদ সম্পত্তি কর, বাদ 30%, বাদ পুরো সুদ। দুই ব্যবস্থাতেই সুদ ভাড়া থেকে পুরোটা বাদ যায়। লোকসান থাকলে পুরনো "
        "ব্যবস্থা তার ₹2 লাখ পর্যন্ত বেতন থেকে বাদ দেয় আর বাকিটা 8 বছর পর্যন্ত এগিয়ে নিয়ে যায়; নতুন ব্যবস্থা তা ধরে না।",
        "আসল আর স্ট্যাম্প ডিউটি: পুরনো ব্যবস্থায় 80C-তে, আপনার EPF, PPF আর বিমার সঙ্গে একই ₹1.5 লাখের মধ্যে। এই ক্যালকুলেটর আসল ধরে বাড়ি তৈরি শেষ হওয়ার বছর থেকে।",
        "দখলের আগের সুদ: বাড়ি তৈরি শেষ হওয়ার বছর থেকে পাঁচটি সমান ভাগে বাদ যায়। নিজে থাকার বাড়ির জন্য এটা একই ₹2 লাখের সীমার মধ্যে।",
        "যৌথ ঋণ: প্রত্যেক সহ-মালিক যিনি সহ-ঋণগ্রহীতাও, সুদ আর আসলের নিজের ভাগ দাবি করেন, নিজের ₹2 লাখ আর ₹1.5 লাখের সীমাসহ।"]),
          ("আইন এখন কোথায়", [
        "সুদ: 1961 সালের আইনের ধারা 24(b) এখন আয়কর আইন, 2025-এর ধারা 22। লোকসানের সমন্বয় আর এগিয়ে নেওয়া: ধারা 109 আর 110।",
        "নতুন ব্যবস্থা: ধারা 202 (পুরনো 115BAC) নিজে থাকার বাড়ির সুদ আর বাড়ির সম্পত্তির লোকসান ধরে না।",
        "আসল আর স্ট্যাম্প ডিউটি: 80C এখন ধারা 123। 80EE আর 80EEA এখন ধারা 130 আর 131, আগের তারিখ আর সীমাসহ।"])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", কারণ ঋণ মেরামতের জন্য বা বাড়ি ঋণ নেওয়ার বছরের পাঁচ বছরের বেশি পরে তৈরি শেষ হয়েছে",
    ", after 80EE or 80EEA": ", 80EE বা 80EEA-র পরে", ", inside the same cap": ", একই সীমার মধ্যে",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "আপনার গৃহঋণ", "The home": "বাড়ি",
    "I live in it, or it’s empty": "আমি এতে থাকি, বা এটা খালি", "It’s let out": "এটা ভাড়া দেওয়া",
    "Interest this year": "এ বছরের সুদ",
    "From your lender’s certificate, for the whole loan": "ঋণদাতার সার্টিফিকেট থেকে, পুরো ঋণের",
    "Principal repaid this year": "এ বছর শোধ করা আসল",
    "Your share of the loan and home, %": "ঋণ আর বাড়িতে আপনার ভাগ, %",
    "For a joint loan with a co-owner; blank for 100%": "সহ-মালিকের সঙ্গে যৌথ ঋণের জন্য; 100%-এর জন্য খালি রাখুন",
    "Rent you receive a year": "বছরে পাওয়া ভাড়া", "Your whole home’s rent": "পুরো বাড়ির ভাড়া",
    "Property tax you pay a year": "বছরে দেওয়া সম্পত্তি কর",
    "The loan was to": "ঋণ কীসের জন্য নেওয়া", "Buy or build": "কেনা বা তৈরির জন্য", "Repair or renovate": "মেরামত বা সংস্কারের জন্য",
    "Bought under construction, first-home deductions, stamp duty": "নির্মাণাধীন কেনা, প্রথম বাড়ির ছাড়, স্ট্যাম্প ডিউটি",
    "When you got possession": "দখল কবে পেয়েছেন", "Or when building was completed": "বা নির্মাণ কবে শেষ হয়েছে",
    "Before April 2022, or none": "এপ্রিল 2022-এর আগে, বা কোনোটাই নয়", "2026-27, this year": "2026-27, এই বছর",
    "Not finished yet": "এখনও শেষ হয়নি",
    "Interest paid before that year, in total": "ওই বছরের আগে দেওয়া সুদ, মোট",
    "Before possession; it comes off in five parts": "দখলের আগের; এটা পাঁচ ভাগে বাদ যায়",
    "Finished more than five years after the year you borrowed": "ঋণ নেওয়ার বছরের পাঁচ বছরের বেশি পরে শেষ হয়েছে",
    "The limit for a home you live in drops to ₹30,000": "নিজে থাকার বাড়ির সীমা কমে ₹30,000 হয়",
    "Extra deduction for a first home": "প্রথম বাড়ির জন্য বাড়তি ছাড়",
    "Only if the loan and home meet its conditions": "শুধু তখন, যখন ঋণ আর বাড়ি এর শর্ত পূরণ করে",
    "No, or not sure": "না, বা নিশ্চিত নই",
    "80EE: loan sanctioned in 2016-17": "80EE: ঋণ 2016-17-এ মঞ্জুর হয়েছে",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: ঋণ এপ্রিল 2019 থেকে মার্চ 2022-এর মধ্যে মঞ্জুর হয়েছে",
    "Stamp duty and registration paid this year": "এ বছর দেওয়া স্ট্যাম্প ডিউটি আর রেজিস্ট্রেশন",
    "For 80C, in the year you bought": "80C-র জন্য, কেনার বছরে",
    "Tax-free HRA you claim": "আপনার দাবি করা করমুক্ত HRA",
    "Old regime only; work it out with the HRA calculator": "শুধু পুরনো ব্যবস্থা; HRA ক্যালকুলেটর থেকে বের করুন",
    "Interest and the like": "সুদ ইত্যাদি", "Your other old-regime deductions": "পুরনো ব্যবস্থার আপনার অন্য ছাড়",
    "Your own EPF a year": "বছরে আপনার নিজের EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "এটা আসলের সঙ্গে 80C-র ₹1.5 লাখের সীমা ভাগ করে",
    "Other 80C: PPF, ELSS, insurance, school fees": "অন্য 80C: PPF, ELSS, বিমা, স্কুলের ফি",
    "Other deductions: 80D, NPS and the like": "অন্য ছাড়: 80D, NPS ইত্যাদি",
    "Prepay the loan or not?": "ঋণ আগে শোধ করবেন কি না?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "আপনার ভাগ 0%-এর বেশি আর সর্বোচ্চ 100% হতে হবে।",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "আপনার ঋণদাতার সার্টিফিকেট থেকে এ বছর দেওয়া সুদ আর আসল লিখুন।",
    "The property tax is more than the rent. Check the two figures.": "সম্পত্তি কর ভাড়ার চেয়ে বেশি। দুটো অঙ্কই যাচাই করুন।",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "বাড়ি তৈরি শেষ হওয়া পর্যন্ত বাদ দেওয়ার কিছু নেই: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "বাড়ি তৈরি শেষ হওয়া পর্যন্ত বাদ দেওয়ার কিছু নেই: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "দখলের আগে দেওয়া সুদ বাড়ি তৈরি শেষ হওয়ার বছর থেকে পাঁচটি সমান ভাগে বাদ যায়, আর এই ক্যালকুলেটর 80C-র জন্য আসলও তখন থেকেই ধরে।",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "এতে কত কর বাঁচে আর কোন ব্যবস্থা সস্তা, তা দেখতে আপনার বেতন বা অন্য আয় লিখুন।",
    "Keep every interest certificate.": "সুদের প্রতিটি সার্টিফিকেট যত্ন করে রাখুন।",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "বাড়ি তৈরি শেষ হওয়ার বছরের আগের 31 মার্চ পর্যন্ত দেওয়া সুদ যোগ করুন; সেই বছর থেকে পাঁচ বছর ধরে প্রতি বছর এর পাঁচ ভাগের এক ভাগ বাদ যায়।",
    "The new regime can’t use the loss.": "নতুন ব্যবস্থা লোকসান কাজে লাগাতে পারে না।",
    "The new regime is still cheaper.": "নতুন ব্যবস্থা তবুও সস্তা।",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "আপনি HRA-ও দাবি করছেন: এটা তখনই চলে যখন আপনি ভাড়া বাড়িতে থাকেন, যেমন আপনার নিজের বাড়ি অন্য শহরে বা এখনও তৈরি হচ্ছে।",
    "Your share of the interest": "সুদে আপনার ভাগ", "Rent after property tax": "সম্পত্তি করের পরে ভাড়া",
    "Less 30% for repairs": "বাদ: মেরামতের জন্য 30%", "Interest deducted, old regime": "বাদ দেওয়া সুদ, পুরনো ব্যবস্থা",
    "Interest above the limit": "সীমার বেশি সুদ", "Principal and stamp duty in 80C": "80C-তে আসল আর স্ট্যাম্প ডিউটি",
    "Income or loss from the house": "বাড়ি থেকে আয় বা লোকসান", "Loss carried forward, old regime": "এগিয়ে নেওয়া লোকসান, পুরনো ব্যবস্থা",
    "Loss lost in the new regime": "নতুন ব্যবস্থায় বৃথা যাওয়া লোকসান", "Old regime tax": "পুরনো ব্যবস্থার কর",
    "Your co-owner’s share: interest": "সহ-মালিকের ভাগ: সুদ", "Your co-owner’s share: principal": "সহ-মালিকের ভাগ: আসল",
    "Your share": "আপনার ভাগ", "Rent less property tax": "ভাড়া বাদ সম্পত্তি কর",
    "Less 30% standard deduction": "বাদ: 30% স্ট্যান্ডার্ড ডিডাকশন", "Whatever you spend on repairs": "মেরামতে আপনি যা-ই খরচ করুন",
    "Less interest": "বাদ: সুদ", "In full, in both regimes": "পুরোটা, দুই ব্যবস্থাতেই", "Interest": "সুদ",
    "Pre-construction interest": "নির্মাণের আগের সুদ", "Income from the house": "বাড়ি থেকে আয়",
    "Loss from the house, old regime": "বাড়ি থেকে লোকসান, পুরনো ব্যবস্থা", "Negative is a loss": "মাইনাস মানে লোকসান",
    "Set off against other income, old regime": "অন্য আয় থেকে সমন্বয়, পুরনো ব্যবস্থা",
    "Carried forward, old regime": "এগিয়ে নেওয়া, পুরনো ব্যবস্থা",
    "Against house income for up to 8 years": "বাড়ির আয়ের বিপরীতে 8 বছর পর্যন্ত",
    "80C room left": "80C-তে বাকি জায়গা", "Principal and stamp duty used": "ব্যবহৃত আসল আর স্ট্যাম্প ডিউটি",
    "Old regime tax without the loan": "ঋণ ছাড়া পুরনো ব্যবস্থার কর",
    "New regime tax without the loan": "ঋণ ছাড়া নতুন ব্যবস্থার কর", "New regime tax with it": "ঋণসহ নতুন ব্যবস্থার কর",
    "Interest comes off the rent; a loss isn’t set off": "সুদ ভাড়া থেকে বাদ যায়; লোকসানের সমন্বয় হয় না",
    "Nothing for a home you live in": "নিজে থাকার বাড়ির জন্য কিছুই নয়", "Saved": "সাশ্রয়",
    "Cheaper regime without the loan minus cheaper regime with it": "ঋণ ছাড়া সস্তা ব্যবস্থার কর বাদ ঋণসহ সস্তা ব্যবস্থার কর",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "পুরনো ব্যবস্থা নিজে থাকার বাড়ির সুদ, আসল আর স্ট্যাম্প ডিউটি, আর 80EE বা 80EEA ধরে; নতুন ব্যবস্থা শুধু ভাড়া দেওয়া বাড়ির সুদ, তার ভাড়ার বিপরীতে, ধরে।",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "পুরনো ব্যবস্থা নিতে রিটার্ন শেষ তারিখের মধ্যে জমা দেওয়া জরুরি, যা বেশিরভাগ বেতনভোগীর জন্য 31 জুলাই।",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE-র জন্য ঋণ 1 এপ্রিল 2016 থেকে 31 মার্চ 2017-এর মধ্যে মঞ্জুর হতে হবে, ₹35 লাখ পর্যন্ত, ₹50 লাখ পর্যন্ত দামের বাড়ির জন্য, আর তখন আপনার অন্য কোনো বাড়ি থাকা চলবে না।",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA-র জন্য ঋণ 1 এপ্রিল 2019 থেকে 31 মার্চ 2022-এর মধ্যে মঞ্জুর হতে হবে, ₹45 লাখ পর্যন্ত স্ট্যাম্প ডিউটি মূল্যের বাড়ির জন্য, তখন অন্য কোনো বাড়ি থাকা চলবে না, আর 80EE-তে কোনো দাবি করা চলবে না।",
    "Interest deducted": "বাদ দেওয়া সুদ", "Principal in 80C": "80C-তে আসল", "80EE or 80EEA": "80EE বা 80EEA",
    "Saved by the loan": "ঋণে সাশ্রয়", "Loss not used": "কাজে না লাগা লোকসান", "Principal": "আসল",
    "Tax without the loan": "ঋণ ছাড়া কর", "Tax with the loan": "ঋণসহ কর",
    "My home isn’t finished yet, so nothing is deductible this year.": "আমার বাড়ি এখনও তৈরি শেষ হয়নি, তাই এ বছর কিছু বাদ দেওয়া যাবে না।",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "আপনি <em>$1</em> বাদ দিতে পারেন"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "আপনি $1 বাদ দিতে পারেন"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "আপনার গৃহঋণ এ বছর <em>$1</em> কর বাঁচায়"),
    (r"^Your home loan saves " + A + r" in tax this year$", "আপনার গৃহঋণ এ বছর $1 কর বাঁচায়"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "পুরনো ব্যবস্থা: $1 (ঋণ ছাড়া থেকে $2 কম)। নতুন ব্যবস্থা: $3 ($4 কম)। $5 ব্যবস্থা $6 সস্তা।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "পুরনো ব্যবস্থা: $1 (ঋণ ছাড়া থেকে $2 কম)। নতুন ব্যবস্থা: $3 ($4 কম)। $5 ব্যবস্থা সস্তা।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "পুরনো ব্যবস্থা: $1 (ঋণ ছাড়া থেকে $2 কম)। নতুন ব্যবস্থা: $3, যাতে নিজে থাকার বাড়িতে কিছুই পাওয়া যায় না। $4 ব্যবস্থা $5 সস্তা।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "পুরনো ব্যবস্থা: $1 (ঋণ ছাড়া থেকে $2 কম)। নতুন ব্যবস্থা: $3, যাতে নিজে থাকার বাড়িতে কিছুই পাওয়া যায় না। $4 ব্যবস্থা সস্তা।"),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 সুদে কোনো ছাড় পাওয়া যায় না।"),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "নিজে থাকার বাড়ির জন্য বছরে $1 সীমা$2$3। বাড়ি ভাড়া দেওয়া থাকলে সব সুদ ভাড়ার বিপরীতে ধরা হত।"),
    (r"^" + A + r" of the loss carries forward\.$", "$1 লোকসান এগিয়ে যায়।"),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "বাড়ির সম্পত্তির লোকসানের শুধু ₹2 লাখ এ বছর আপনার অন্য আয় থেকে বাদ যায়; বাকিটা পরের 8 বছরে বাড়ির সম্পত্তির আয় থেকে সমন্বয় করা যায়। "
     "নতুন ব্যবস্থায় $1 পুরো লোকসান বৃথা যায়।"),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "বাড়ি থেকে আপনার $1 লোকসান নতুন ব্যবস্থায় আপনার বেতন বা অন্য আয় কমাতে পারে না, আর এগিয়েও নেওয়া যায় না। পুরনো ব্যবস্থায় এটা পুরোটা এ বছরেই বাদ যায়।"),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "নতুন ব্যবস্থায় নিজে থাকার বাড়ি থেকে কিছুই পাওয়া যায় না, তবুও ঋণসহও পুরনো ব্যবস্থায় $1 বেশি কর লাগে। "
     "সুদ আর আসল তখনই কাজে আসে যখন পুরনো ব্যবস্থায় আপনার ছাড় এর চেয়ে বেশি।"),
    (r"^Pre-construction interest, part (\d) of 5$", "নির্মাণের আগের সুদ, 5-এর মধ্যে ভাগ $1"),
    (r"^(80EEA?) on interest above the limit$", "সীমার বেশি সুদে $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "সুদ $2 আর আসল $3-এর $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "নিজে থাকার বাড়ির জন্য $1 পর্যন্ত সীমিত, শুধু পুরনো ব্যবস্থা"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5-এর মধ্যে ভাগ $2$3"),
    (r"^Up to " + _RS + r" a year$", "বছরে $1 পর্যন্ত"),
    (r"^Interest above the limit, up to " + A + r"$", "সীমার বেশি সুদ, $1 পর্যন্ত"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 বাদ EPF $2 আর অন্য 80C $3"),
    (r"^" + A + r" paid$", "$1 দেওয়া হয়েছে"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "প্রত্যেক সহ-মালিক যিনি ঋণগ্রহীতাও আর নিজের টাকায় শোধ করেন, নিজের রিটার্নে নিজের ভাগ দাবি করেন, নিজের $1 আর $2 সীমাসহ।"),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "আমার গৃহঋণ এ বছর আমার $1 কর বাঁচায়।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; অন্য আয় আর বয়সও",
    "Joint loan, or a loan for repairs":
        "যৌথ ঋণ, বা মেরামতের ঋণ",
    "Can lower what you can claim":
        "আপনি যতটা দাবি করতে পারেন তা কমতে পারে",
})
