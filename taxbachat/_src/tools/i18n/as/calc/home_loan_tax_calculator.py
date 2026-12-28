"""Assamese page as/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "পুৰণি ব্যৱস্থাত "

PAGE = dict(
    name="গৃহ ঋণ (home loan) কৰ কেলকুলেটৰ",
    title=f"গৃহ ঋণ কৰ কেলকুলেটৰ: সুত, মূল ধন, 80EE, 80EEA, অসমীয়াত, {Y} | {C.SITE_NAME}",
    desc="ঋণদাতাৰ প্ৰমাণপত্ৰৰ পৰা সুত আৰু মূল ধন দিয়ক: গৃহ ঋণে দুয়োটা ব্যৱস্থাত কিমান কৰ বচায়, নিজে থকা বা ভাড়াত দিয়া ঘৰত, অকলে বা সহ-গৰাকীৰ সৈতে।",
    blurb="গৃহ ঋণে দুয়োটা ব্যৱস্থাত কিমান কৰ বচায়: সুত, মূল ধন, ভাড়াত দিয়া ঘৰ, যৌথ ঋণ।",
    h1="গৃহ ঋণ (home loan) কৰ কেলকুলেটৰ",
    lede="আপোনাৰ ঋণদাতাৰ প্ৰমাণপত্ৰৰ পৰা এই বছৰৰ সুত আৰু মূল ধন দিয়ক, আৰু চাওক আপোনাৰ গৃহ ঋণে প্ৰতিটো ব্যৱস্থাত কিমান কৰ বচায়, নিজে থকা ঘৰৰ বাবে বা ভাড়াত দিয়া ঘৰৰ বাবে, অকলে বা কোনো সহ-গৰাকীৰ সৈতে।",
    small="ধৰি লোৱা হৈছে যে এটা ঘৰ আৰু এটা ঋণ আছে, আপুনি বয়স নিদিয়ালৈকে 60 ৰ তলৰ নিবাসী, আৰু ঘৰ-সম্পত্তিৰ পৰা আন কোনো আয় নাই। " + SHORT,
    secs=[("ই কেনেকৈ কাম কৰে", [
        "নিজে থকা ঘৰ: পুৰণি ব্যৱস্থাত বছৰত ₹2 লাখলৈকে সুত আপোনাৰ আয়ৰ পৰা ঘৰ-সম্পত্তিৰ লোকচান হিচাপে বাদ যায়। ঋণ মেৰামতিৰ বাবে হ’লে, বা ঋণ লোৱা বছৰৰ শেষৰ পৰা পাঁচ বছৰৰ পিছত ঘৰ সম্পূৰ্ণ হ’লে সীমা ₹30,000। নতুন ব্যৱস্থাত একো পোৱা নাযায়।",
        "ভাড়াত দিয়া ঘৰ: ভাড়াৰ পৰা সম্পত্তি কৰ বাদ, 30% বাদ, সম্পূৰ্ণ সুত বাদ। দুয়োটা ব্যৱস্থাতে সুত ভাড়াৰ পৰা সম্পূৰ্ণ বাদ যায়। লোকচান বাকী থাকিলে পুৰণি ব্যৱস্থাই তাৰ ₹2 লাখলৈকে দৰমহাৰ পৰা বাদ দিয়ে আৰু বাকীখিনি 8 বছৰলৈ আগবঢ়াই নিয়ে; নতুন ব্যৱস্থাই ইয়াক গণনা নকৰে।",
        "মূল ধন আৰু ষ্টাম্প মাচুল: পুৰণি ব্যৱস্থাত 80C ত, আপোনাৰ EPF, PPF আৰু বীমাৰ সৈতে একেটা ₹1.5 লাখৰ ভিতৰত। এই কেলকুলেটৰে মূল ধন ঘৰ সম্পূৰ্ণ হোৱা বছৰৰ পৰা গণনা কৰে।",
        "দখলৰ আগৰ সুত: ঘৰ সম্পূৰ্ণ হোৱা বছৰৰ পৰা পাঁচটা সমান ভাগত বাদ যায়। নিজে থকা ঘৰৰ বাবে ই একেটা ₹2 লাখৰ সীমাৰ ভিতৰত।",
        "যৌথ ঋণ: সহ-ঋণগ্ৰহীতাও হোৱা প্ৰতিজন সহ-গৰাকীয়ে সুত আৰু মূল ধনৰ নিজৰ অংশ দাবী কৰে, নিজৰ ₹2 লাখ আৰু ₹1.5 লাখৰ সীমাৰ সৈতে।"]),
          ("আইনখন এতিয়া ক’ত আছে", [
        "সুত: 1961 ৰ আইনৰ ধাৰা 24(b) এতিয়া আয়কৰ আইন, 2025 ৰ ধাৰা 22। লোকচানৰ সমন্বয় আৰু আগবঢ়াই নিয়া: ধাৰা 109 আৰু 110।",
        "নতুন ব্যৱস্থা: ধাৰা 202 (পুৰণি 115BAC) এ নিজে থকা ঘৰৰ সুত আৰু ঘৰ-সম্পত্তিৰ লোকচান গণনা নকৰে।",
        "মূল ধন আৰু ষ্টাম্প মাচুল: 80C এতিয়া ধাৰা 123। 80EE আৰু 80EEA এতিয়া ধাৰা 130 আৰু 131, আগৰ তাৰিখ আৰু সীমাৰ সৈতে।"])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", কাৰণ ঋণ মেৰামতিৰ বাবে বা ঘৰ ঋণ লোৱা বছৰৰ পাঁচ বছৰতকৈ বেছি পিছত সম্পূৰ্ণ হৈছে",
    ", after 80EE or 80EEA": ", 80EE বা 80EEA ৰ পিছত", ", inside the same cap": ", একেটা সীমাৰ ভিতৰত",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "আপোনাৰ গৃহ ঋণ", "The home": "ঘৰটো",
    "I live in it, or it’s empty": "মই ইয়াত থাকোঁ, বা ই খালী", "It’s let out": "ই ভাড়াত দিয়া আছে",
    "Interest this year": "এই বছৰৰ সুত",
    "From your lender’s certificate, for the whole loan": "ঋণদাতাৰ প্ৰমাণপত্ৰৰ পৰা, সম্পূৰ্ণ ঋণৰ",
    "Principal repaid this year": "এই বছৰ পৰিশোধ কৰা মূল ধন",
    "Your share of the loan and home, %": "ঋণ আৰু ঘৰত আপোনাৰ অংশ, %",
    "For a joint loan with a co-owner; blank for 100%": "সহ-গৰাকীৰ সৈতে যৌথ ঋণৰ বাবে; 100% ৰ বাবে খালী ৰাখক",
    "Rent you receive a year": "বছৰত পোৱা ভাড়া", "Your whole home’s rent": "গোটেই ঘৰৰ ভাড়া",
    "Property tax you pay a year": "বছৰত দিয়া সম্পত্তি কৰ",
    "The loan was to": "ঋণ কিহৰ বাবে লৈছিল", "Buy or build": "কিনিবলৈ বা সাজিবলৈ", "Repair or renovate": "মেৰামতি বা নবীকৰণৰ বাবে",
    "Bought under construction, first-home deductions, stamp duty": "নিৰ্মীয়মাণ অৱস্থাত কিনা, প্ৰথম ঘৰৰ কৰ্তন, ষ্টাম্প মাচুল",
    "When you got possession": "দখল কেতিয়া পাইছিল", "Or when building was completed": "বা নিৰ্মাণ কেতিয়া সম্পূৰ্ণ হৈছিল",
    "Before April 2022, or none": "এপ্ৰিল 2022 ৰ আগতে, বা নাই", "2026-27, this year": "2026-27, এই বছৰ",
    "Not finished yet": "এতিয়াও সম্পূৰ্ণ হোৱা নাই",
    "Interest paid before that year, in total": "সেই বছৰৰ আগতে দিয়া সুত, মুঠ",
    "Before possession; it comes off in five parts": "দখলৰ আগৰ; ই পাঁচটা ভাগত বাদ যায়",
    "Finished more than five years after the year you borrowed": "ঋণ লোৱা বছৰৰ পাঁচ বছৰতকৈ বেছি পিছত সম্পূৰ্ণ হৈছে",
    "The limit for a home you live in drops to ₹30,000": "নিজে থকা ঘৰৰ সীমা কমি ₹30,000 হয়",
    "Extra deduction for a first home": "প্ৰথম ঘৰৰ বাবে অতিৰিক্ত কৰ্তন",
    "Only if the loan and home meet its conditions": "কেৱল যদি ঋণ আৰু ঘৰে ইয়াৰ চৰ্ত পূৰণ কৰে",
    "No, or not sure": "নহয়, বা নিশ্চিত নহয়",
    "80EE: loan sanctioned in 2016-17": "80EE: ঋণ 2016-17 ত মঞ্জুৰ হৈছিল",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: ঋণ এপ্ৰিল 2019 ৰ পৰা মাৰ্চ 2022 ৰ ভিতৰত মঞ্জুৰ হৈছিল",
    "Stamp duty and registration paid this year": "এই বছৰ দিয়া ষ্টাম্প মাচুল আৰু পঞ্জীয়ন",
    "For 80C, in the year you bought": "80C ৰ বাবে, কিনা বছৰত",
    "Tax-free HRA you claim": "আপুনি দাবী কৰা কৰমুক্ত HRA",
    "Old regime only; work it out with the HRA calculator": "কেৱল পুৰণি ব্যৱস্থা; HRA কেলকুলেটৰেৰে উলিয়াওক",
    "Interest and the like": "সুত আদি", "Your other old-regime deductions": "পুৰণি ব্যৱস্থাৰ আপোনাৰ অন্যান্য কৰ্তন",
    "Your own EPF a year": "বছৰত আপোনাৰ নিজৰ EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "ই মূল ধনৰ সৈতে 80C ৰ ₹1.5 লাখৰ সীমা ভাগ কৰে",
    "Other 80C: PPF, ELSS, insurance, school fees": "অন্য 80C: PPF, ELSS, বীমা, স্কুলৰ মাচুল",
    "Other deductions: 80D, NPS and the like": "অন্যান্য কৰ্তন: 80D, NPS আদি",
    "Prepay the loan or not?": "ঋণ আগতীয়াকৈ পৰিশোধ কৰিবনে নকৰে?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "আপোনাৰ অংশ 0% তকৈ বেছি আৰু বেছিকৈ 100% হ’ব লাগে।",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "আপোনাৰ ঋণদাতাৰ প্ৰমাণপত্ৰৰ পৰা এই বছৰ দিয়া সুত আৰু মূল ধন দিয়ক।",
    "The property tax is more than the rent. Check the two figures.": "সম্পত্তি কৰ ভাড়াতকৈ বেছি। দুয়োটা সংখ্যা পৰীক্ষা কৰক।",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "ঘৰ সম্পূৰ্ণ নোহোৱালৈকে কাটিবলৈ একো নাই: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "ঘৰ সম্পূৰ্ণ নোহোৱালৈকে কাটিবলৈ একো নাই: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "দখলৰ আগতে দিয়া সুত ঘৰ সম্পূৰ্ণ হোৱা বছৰৰ পৰা পাঁচটা সমান ভাগত বাদ যায়, আৰু এই কেলকুলেটৰে 80C ৰ বাবে মূল ধনো তেতিয়াৰ পৰাহে গণনা কৰে।",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "ইয়াৰ ফলত কিমান কৰ বাচে আৰু কোনটো ব্যৱস্থা সস্তা চাবলৈ আপোনাৰ দৰমহা বা অন্য আয় দিয়ক।",
    "Keep every interest certificate.": "সুতৰ প্ৰতিখন প্ৰমাণপত্ৰ সাঁচি ৰাখক।",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "ঘৰ সম্পূৰ্ণ হোৱা বছৰৰ আগৰ 31 মাৰ্চলৈকে দিয়া সুত যোগ কৰক; সেই বছৰৰ পৰা পাঁচ বছৰলৈ প্ৰতি বছৰে ইয়াৰ পাঁচ ভাগৰ এভাগ বাদ যায়।",
    "The new regime can’t use the loss.": "নতুন ব্যৱস্থাই লোকচান ব্যৱহাৰ কৰিব নোৱাৰে।",
    "The new regime is still cheaper.": "নতুন ব্যৱস্থা তথাপি সস্তা।",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "আপুনি HRA ও দাবী কৰিছে: ই তেতিয়াহে চলে যেতিয়া আপুনি ভাড়াঘৰত থাকে, যেনে আপোনাৰ নিজৰ ঘৰ আন চহৰত আছে বা এতিয়াও নিৰ্মাণ হৈ আছে।",
    "Your share of the interest": "সুতত আপোনাৰ অংশ", "Rent after property tax": "সম্পত্তি কৰৰ পিছৰ ভাড়া",
    "Less 30% for repairs": "বাদ: মেৰামতিৰ বাবে 30%", "Interest deducted, old regime": "বাদ দিয়া সুত, পুৰণি ব্যৱস্থা",
    "Interest above the limit": "সীমাৰ ওপৰৰ সুত", "Principal and stamp duty in 80C": "80C ত মূল ধন আৰু ষ্টাম্প মাচুল",
    "Income or loss from the house": "ঘৰৰ পৰা আয় বা লোকচান", "Loss carried forward, old regime": "আগবঢ়াই নিয়া লোকচান, পুৰণি ব্যৱস্থা",
    "Loss lost in the new regime": "নতুন ব্যৱস্থাত হেৰুওৱা লোকচান", "Old regime tax": "পুৰণি ব্যৱস্থাৰ কৰ",
    "Your co-owner’s share: interest": "সহ-গৰাকীৰ অংশ: সুত", "Your co-owner’s share: principal": "সহ-গৰাকীৰ অংশ: মূল ধন",
    "Your share": "আপোনাৰ অংশ", "Rent less property tax": "ভাড়াৰ পৰা সম্পত্তি কৰ বাদ",
    "Less 30% standard deduction": "বাদ: 30% মানক কৰ্তন", "Whatever you spend on repairs": "মেৰামতিত আপুনি যিমানেই খৰচ নকৰক",
    "Less interest": "বাদ: সুত", "In full, in both regimes": "সম্পূৰ্ণ, দুয়োটা ব্যৱস্থাতে", "Interest": "সুত",
    "Pre-construction interest": "নিৰ্মাণৰ আগৰ সুত", "Income from the house": "ঘৰৰ পৰা আয়",
    "Loss from the house, old regime": "ঘৰৰ পৰা লোকচান, পুৰণি ব্যৱস্থা", "Negative is a loss": "বিয়োগ চিহ্ন মানে লোকচান",
    "Set off against other income, old regime": "অন্য আয়ৰ সৈতে সমন্বয়, পুৰণি ব্যৱস্থা",
    "Carried forward, old regime": "আগবঢ়াই নিয়া, পুৰণি ব্যৱস্থা",
    "Against house income for up to 8 years": "ঘৰৰ আয়ৰ বিপৰীতে 8 বছৰলৈকে",
    "80C room left": "80C ত বাকী থকা সুবিধা", "Principal and stamp duty used": "ব্যৱহাৰ হোৱা মূল ধন আৰু ষ্টাম্প মাচুল",
    "Old regime tax without the loan": "ঋণ অবিহনে পুৰণি ব্যৱস্থাৰ কৰ",
    "New regime tax without the loan": "ঋণ অবিহনে নতুন ব্যৱস্থাৰ কৰ", "New regime tax with it": "ইয়াৰ সৈতে নতুন ব্যৱস্থাৰ কৰ",
    "Interest comes off the rent; a loss isn’t set off": "সুত ভাড়াৰ পৰা বাদ যায়; লোকচান সমন্বয় নহয়",
    "Nothing for a home you live in": "নিজে থকা ঘৰৰ বাবে একো নাই", "Saved": "সঞ্চয়",
    "Cheaper regime without the loan minus cheaper regime with it": "ঋণ অবিহনে সস্তা ব্যৱস্থাৰ কৰৰ পৰা ঋণসহ সস্তা ব্যৱস্থাৰ কৰ বাদ",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "পুৰণি ব্যৱস্থাই নিজে থকা ঘৰৰ সুত, মূল ধন আৰু ষ্টাম্প মাচুল, আৰু 80EE বা 80EEA গণনা কৰে; নতুন ব্যৱস্থাই কেৱল ভাড়াত দিয়া ঘৰৰ সুত, তাৰ ভাড়াৰ বিপৰীতে, গণনা কৰে।",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "পুৰণি ব্যৱস্থা ল’বলৈ ৰিটাৰ্ণ শেষ তাৰিখৰ ভিতৰত দাখিল কৰিব লাগিব, যিটো বেছিভাগ দৰমহা পোৱা লোকৰ বাবে 31 জুলাই।",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE ৰ বাবে ঋণ 1 এপ্ৰিল 2016 ৰ পৰা 31 মাৰ্চ 2017 ৰ ভিতৰত মঞ্জুৰ হ’ব লাগে, ₹35 লাখলৈকে, ₹50 লাখলৈকে মূল্যৰ ঘৰৰ বাবে, আৰু তেতিয়া আপোনাৰ আন কোনো ঘৰ থাকিব নালাগে।",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA ৰ বাবে ঋণ 1 এপ্ৰিল 2019 ৰ পৰা 31 মাৰ্চ 2022 ৰ ভিতৰত মঞ্জুৰ হ’ব লাগে, ₹45 লাখলৈকে ষ্টাম্প মাচুল মূল্যৰ ঘৰৰ বাবে, তেতিয়া আন কোনো ঘৰ থাকিব নালাগে, আৰু 80EE ত কোনো দাবী কৰিব নালাগে।",
    "Interest deducted": "বাদ দিয়া সুত", "Principal in 80C": "80C ত মূল ধন", "80EE or 80EEA": "80EE বা 80EEA",
    "Saved by the loan": "ঋণৰ বাবে সঞ্চয়", "Loss not used": "ব্যৱহাৰ নোহোৱা লোকচান", "Principal": "মূল ধন",
    "Tax without the loan": "ঋণ অবিহনে কৰ", "Tax with the loan": "ঋণসহ কৰ",
    "My home isn’t finished yet, so nothing is deductible this year.": "মোৰ ঘৰ এতিয়াও সম্পূৰ্ণ হোৱা নাই, সেয়েহে এই বছৰ একো বাদ দিব নোৱাৰি।",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "আপুনি <em>$1</em> কাটিব পাৰে"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "আপুনি $1 কাটিব পাৰে"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "আপোনাৰ গৃহ ঋণে এই বছৰ <em>$1</em> কৰ বচায়"),
    (r"^Your home loan saves " + A + r" in tax this year$", "আপোনাৰ গৃহ ঋণে এই বছৰ $1 কৰ বচায়"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "পুৰণি ব্যৱস্থা: $1 (ঋণ অবিহনেতকৈ $2 কম)। নতুন ব্যৱস্থা: $3 ($4 কম)। $5 ব্যৱস্থা $6 সস্তা।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "পুৰণি ব্যৱস্থা: $1 (ঋণ অবিহনেতকৈ $2 কম)। নতুন ব্যৱস্থা: $3 ($4 কম)। $5 ব্যৱস্থা সস্তা।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "পুৰণি ব্যৱস্থা: $1 (ঋণ অবিহনেতকৈ $2 কম)। নতুন ব্যৱস্থা: $3, য’ত নিজে থকা ঘৰৰ বাবে একো পোৱা নাযায়। $4 ব্যৱস্থা $5 সস্তা।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "পুৰণি ব্যৱস্থা: $1 (ঋণ অবিহনেতকৈ $2 কম)। নতুন ব্যৱস্থা: $3, য’ত নিজে থকা ঘৰৰ বাবে একো পোৱা নাযায়। $4 ব্যৱস্থা সস্তা।"),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 সুতত কোনো কৰ্তন পোৱা নাযায়।"),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "নিজে থকা ঘৰৰ বাবে বছৰত $1 ৰ সীমা আছে$2$3। ঘৰটো ভাড়াত দিয়া হ’লে সকলো সুত ভাড়াৰ বিপৰীতে গণনা হ’লহেঁতেন।"),
    (r"^" + A + r" of the loss carries forward\.$", "$1 লোকচান আগবঢ়াই নিয়া হয়।"),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "ঘৰ-সম্পত্তিৰ লোকচানৰ মাত্ৰ ₹2 লাখহে এই বছৰ আপোনাৰ অন্য আয়ৰ পৰা বাদ যায়; বাকীখিনি পিছৰ 8 বছৰত ঘৰ-সম্পত্তিৰ আয়ৰ সৈতে সমন্বয় কৰিব পাৰি। নতুন ব্যৱস্থাত $1 ৰ সম্পূৰ্ণ লোকচান হেৰাই যায়।"),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "ঘৰৰ পৰা আপোনাৰ $1 লোকচানে নতুন ব্যৱস্থাত আপোনাৰ দৰমহা বা অন্য আয় কমাব নোৱাৰে, আৰু আগবঢ়াই নিবও নোৱাৰি। পুৰণি ব্যৱস্থাত ই সম্পূৰ্ণ এই বছৰতে বাদ যায়।"),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "নতুন ব্যৱস্থাত নিজে থকা ঘৰৰ বাবে একো পোৱা নাযায়, তথাপি ঋণসহো পুৰণি ব্যৱস্থাত $1 বেছি কৰ লাগে। সুত আৰু মূল ধনে তেতিয়াহে সহায় কৰে যেতিয়া পুৰণি ব্যৱস্থাৰ আপোনাৰ কৰ্তন ইয়াতকৈ বেছি হয়।"),
    (r"^Pre-construction interest, part (\d) of 5$", "নিৰ্মাণৰ আগৰ সুত, 5 ৰ ভিতৰত ভাগ $1"),
    (r"^(80EEA?) on interest above the limit$", "সীমাৰ ওপৰৰ সুতত $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "সুত $2 আৰু মূল ধন $3 ৰ $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "নিজে থকা ঘৰৰ বাবে $1 লৈকে সীমিত, কেৱল পুৰণি ব্যৱস্থা"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5 ৰ ভিতৰত ভাগ $2$3"),
    (r"^Up to " + _RS + r" a year$", "বছৰত $1 লৈকে"),
    (r"^Interest above the limit, up to " + A + r"$", "সীমাৰ ওপৰৰ সুত, $1 লৈকে"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 ৰ পৰা EPF $2 আৰু অন্য 80C $3 বাদ"),
    (r"^" + A + r" paid$", "$1 দিয়া হৈছে"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "সহ-ঋণগ্ৰহীতাও হোৱা আৰু নিজৰ ধনেৰে পৰিশোধ কৰা প্ৰতিজন সহ-গৰাকীয়ে নিজৰ ৰিটাৰ্ণত নিজৰ অংশ দাবী কৰে, নিজৰ $1 আৰু $2 ৰ সীমাৰ সৈতে।"),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "মোৰ গৃহ ঋণে এই বছৰ মোৰ $1 কৰ বচায়।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; অন্য আয় আৰু বয়সো",
    "Joint loan, or a loan for repairs":
        "যুটীয়া ঋণ, বা মেৰামতিৰ ঋণ",
    "Can lower what you can claim":
        "আপুনি দাবী কৰিব পৰা পৰিমাণ ইয়াৰ ফলত কমিব পাৰে",
})
