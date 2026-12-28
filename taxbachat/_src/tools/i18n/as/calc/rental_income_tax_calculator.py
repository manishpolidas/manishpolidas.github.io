"""Assamese page as/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ভাড়াৰ আয়ৰ কৰ কেলকুলেটৰ",
    title=f"ভাড়াৰ আয়ৰ কৰ কেলকুলেটৰ: 30% কৰ্তন, সুত, TDS, অসমীয়াত, {Y} | {C.SITE_NAME}",
    desc="ভাড়াত দিয়া ঘৰৰ ভাড়া আৰু খৰচ দিয়ক: ঘৰ-সম্পত্তিৰ আয় বা লোকচান, 30% কৰ্তন, সম্পত্তি কৰ, ঋণৰ সুত, ভাড়াতীয়াৰ TDS আৰু দুয়োটা ব্যৱস্থাত কৰ।",
    blurb="ভাড়াত দিয়া ঘৰৰ কৰ: 30% কৰ্তন, সম্পত্তি কৰ, ঋণৰ সুত, লোকচান, সহ-গৰাকী আৰু TDS, দুয়োটা ব্যৱস্থাত।",
    h1="ভাড়াৰ আয়ৰ কৰ কেলকুলেটৰ",
    lede="ভাড়াত দিয়া ঘৰৰ ভাড়া আৰু তাৰ ওপৰত আপোনাৰ খৰচ দিয়ক। আপুনি ঘৰ-সম্পত্তিৰ পৰা আয় বা লোকচান পাব, লোকচানৰ কিমান অংশ এতিয়া কামত আহে, আপোনাৰ ভাড়াতীয়াই কিমান TDS কাটিব পাৰে, আৰু পুৰণি আৰু নতুন ব্যৱস্থাত আপোনাৰ কৰ।",
    small="ভাড়াক ঘৰ-সম্পত্তিৰ আয় বুলি ধৰা হৈছে। ধৰি লোৱা হৈছে যে ঘৰটো আৱাসিক, আপুনি কম মাহ নিদিয়ালৈকে গোটেই কৰ বৰ্ষ ভাড়াত আছিল, ঘৰটো আপোনাৰ, আৰু 2% বা 10% TDS ভাড়াতীয়াৰ প্ৰকাৰৰ ওপৰত নিৰ্ভৰ কৰে। বিদেশত দিয়া সুত, ঘৰৰ ব্যৱসায়িক ব্যৱহাৰ আৰু বস্তুৰ ৰূপত ভাড়া ধৰা হোৱা নাই। " + SHORT,
    secs=[("ই কেনেকৈ কাম কৰে", [
        "বাৰ্ষিক মূল্য (annual value): ঘৰটোৱে যিমান ভাড়া আনিব পাৰে আৰু আপুনি যিমান ভাড়া পায়, তাৰ ভিতৰত যিটো বেছি। বছৰৰ কিছু সময় ঘৰ খালী আছিল আৰু ভাড়া পাব পৰাতকৈ কম আছিল, তেন্তে যি ভাড়া পালে সেইটোৱেই।",
        "সম্পত্তি কৰ বাদ দিয়ক: বছৰত আপুনি দিয়া পৌৰ কৰ বাদ যায়। ভাড়াতীয়াই দিয়া কৰ নহয়।",
        "30% বাদ দিয়ক: বাকী অংশৰ 30%, মেৰামতি আৰু ৰক্ষণাবেক্ষণৰ বাবে। কোনো বিল নালাগে।",
        "সুত বাদ দিয়ক: ঘৰৰ ঋণৰ সম্পূৰ্ণ সুত, কোনো সীমা নাই। ঘৰ সম্পূৰ্ণ হোৱাৰ আগৰ সুত পাঁচটা ভাগত আহে।",
        "বাকীখিনিত কৰ: লাভ আপোনাৰ অন্য আয়ত যোগ হয়। লোকচান পুৰণি ব্যৱস্থাত ₹2 লাখলৈকে বাদ যায়, নতুনত একেবাৰে নাযায়।"]),
          ("মনত ৰাখক", [
        "30% ৰ ভিতৰতে মেৰামতি, ভাড়া সংগ্ৰহ আৰু ৰক্ষণাবেক্ষণৰ সকলো খৰচ আছে; মেৰামতি সুকীয়াকৈ বাদ নিদিব।",
        "TDS কটা হ’লেও সম্পূৰ্ণ ভাড়া দেখুৱাওক, তাৰ পিছত Form 26AS ৰ পৰা TDS ৰ ক্ৰেডিট লওক।",
        "ব্যক্তি বা HUF ভাড়াতীয়াই মাহত ভাড়া ₹50,000 তকৈ বেছি হ’লে 2% কাটে; কোম্পানী বা ফাৰ্মে অট্টালিকাৰ বাবে 10% (ধাৰা 393)।",
        "নতুন ব্যৱস্থাত ভাড়াঘৰৰ লোকচানে আপোনাৰ দৰমহাৰ কৰ নকমায় আৰু চিৰদিনৰ বাবে হেৰাই যায়। লোকচান ডাঙৰ হ’লে দুয়োটা ব্যৱস্থা তুলনা কৰক।",
        "সহ-গৰাকীয়ে নিজৰ নিজৰ অংশ দেখুৱায়, যদি দলিলত অংশ লিখা থাকে আৰু প্ৰত্যেকে নিজৰ ধনেৰে দিছে।"])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "ভাড়া", "Rent you get each month": "প্ৰতি মাহে পোৱা ভাড়া", "From your tenant, before any TDS they cut": "ভাড়াতীয়াৰ পৰা, তেওঁ কটা TDS ৰ আগত",
    "Months the home was let out": "কিমান মাহ ঘৰটো ভাড়াত আছিল",
    "Blank means all 12. Fewer means it stood empty for part of the year": "খালী মানে সম্পূৰ্ণ 12। কম মানে বছৰৰ কিছু সময় ঘৰ খালী আছিল",
    "Rent it could fetch each month": "প্ৰতি মাহে ই কিমান ভাড়া আনিব পাৰে",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "কেৱল যদি ই আপুনি পোৱা ভাড়াতকৈ বেছি, যেনে বজাৰতকৈ কম ভাড়া। খালী: আপুনি পোৱা ভাড়া",
    "Rent you could not recover this year": "এই বছৰ আদায় কৰিব নোৱাৰা ভাড়া",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "ভাড়াতীয়াই কেতিয়াও নিদিয়া ভাড়া যিটো আপুনি আদায় কৰিবলৈ চেষ্টা কৰিছিল। চৰ্তবোৰ ইংৰাজী পৃষ্ঠাত আছে",
    "Your share of the home, %": "ঘৰত আপোনাৰ অংশ, %",
    "Co-owners each report their own share. Blank means you own all of it": "প্ৰতিজন সহ-গৰাকীয়ে নিজৰ অংশ দেখুৱায়। খালী মানে সম্পূৰ্ণ ঘৰ আপোনাৰ",
    "What you pay": "আপুনি কি দিয়ে", "Property tax you paid this year": "এই বছৰ আপুনি দিয়া সম্পত্তি কৰ",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "এই কৰ বৰ্ষত আপুনি পৌৰসভাক দিয়া কৰ, যিকোনো বছৰৰ বাবেই নহওক",
    "Home-loan interest for the year": "বছৰটোৰ গৃহ ঋণৰ সুত",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "গোটেই ঘৰৰ; আপোনাৰ অংশ নিজে নিজে উলিওৱা হয়। ভাড়াত দিয়া ঘৰত কোনো সীমা নাই",
    "Interest paid before the home was finished": "ঘৰ সম্পূৰ্ণ হোৱাৰ আগতে দিয়া সুত",
    "Home finished this year: part 1 of 5": "ঘৰ এই বছৰ সম্পূৰ্ণ হৈছে: 5 ৰ ভিতৰত ভাগ 1", "Finished last year: part 2 of 5": "যোৱা বছৰ সম্পূৰ্ণ হৈছে: 5 ৰ ভিতৰত ভাগ 2",
    "Finished 2 years ago: part 3 of 5": "2 বছৰ আগতে সম্পূৰ্ণ হৈছে: 5 ৰ ভিতৰত ভাগ 3", "Finished 3 years ago: part 4 of 5": "3 বছৰ আগতে সম্পূৰ্ণ হৈছে: 5 ৰ ভিতৰত ভাগ 4",
    "Finished 4 years ago: part 5 of 5": "4 বছৰ আগতে সম্পূৰ্ণ হৈছে: 5 ৰ ভিতৰত ভাগ 5",
    "It is claimed in five equal parts from the year the home is finished": "ঘৰ সম্পূৰ্ণ হোৱা বছৰৰ পৰা ই পাঁচটা সমান ভাগত দাবী কৰা হয়",
    "Total interest paid before it was finished": "সম্পূৰ্ণ হোৱাৰ আগতে দিয়া মুঠ সুত", "All of it, from your lender’s certificates": "সম্পূৰ্ণ, আপোনাৰ ঋণদাতাৰ প্ৰমাণপত্ৰৰ পৰা",
    "House property loss brought forward": "আগবঢ়াই অনা ঘৰ-সম্পত্তিৰ লোকচান",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "আগৰ কৰ বৰ্ষৰ পৰা, 8 বছৰ পিছলৈকে; প্ৰথমে এই বছৰৰ ভাড়াৰ পৰা বাদ যায়",
    "Your tenant": "আপোনাৰ ভাড়াতীয়া", "Who pays you rent": "আপোনাক ভাড়া কোনে দিয়ে", "An individual or HUF": "কোনো ব্যক্তি বা HUF",
    "A company, firm or audited business": "কোনো কোম্পানী, ফাৰ্ম বা অডিট হোৱা ব্যৱসায়", "Decides the TDS rate, if any": "ইয়াৰ দ্বাৰাই TDS ৰ হাৰ নিৰ্ধাৰিত হয়, যদি লাগে",
    "Your other income, to work out the tax": "কৰ উলিয়াবলৈ আপোনাৰ অন্য আয়", "Other income a year": "বছৰত অন্য আয়",
    "Old-regime deductions": "পুৰণি ব্যৱস্থাৰ কৰ্তন",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS আৰু বাকীবোৰ, কেৱল পুৰণি ব্যৱস্থাৰ বাবে",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS আৰু বাকীবোৰ (এতিয়া ধাৰা 123 ৰ পৰা 154), কেৱল পুৰণি ব্যৱস্থাৰ বাবে",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "প্ৰতি মাহে পোৱা ভাড়া দিয়ক।",
    "Your share should be more than 0% and at most 100%.": "আপোনাৰ অংশ 0% তকৈ বেছি আৰু বেছিকৈ 100% হ’ব লাগে।",
    "Months let out should be between 0 and 12.": "ভাড়াৰ মাহ 0 ৰ পৰা 12 ৰ ভিতৰত হ’ব লাগে।",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "ঘৰৰ পৰা আপোনাৰ আয় চাবলৈ পোৱা মাহেকীয়া ভাড়া, বা আপুনি দিয়া সুত আৰু সম্পত্তি কৰ দিয়ক।",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "আদায় নোহোৱা ভাড়া ভাড়াত থকা মাহবোৰৰ ভাড়াতকৈ বেছি। দুয়োটা সংখ্যা পৰীক্ষা কৰক।",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "নতুন ব্যৱস্থাত লোকচানে আপোনাৰ অন্য আয় কমাব নোৱাৰে, সেয়েহে তাত আপোনাৰ কৰ সলনি নহয়।",
    "Vacancy relief.": "খালী থকাৰ সকাহ।", "The annual value is the higher figure.": "বাৰ্ষিক মূল্য ডাঙৰ সংখ্যাটো।",
    "Your tenant should cut tax.": "আপোনাৰ ভাড়াতীয়াই কৰ কাটিব লাগে।",
    "Annual value": "বাৰ্ষিক মূল্য (annual value)", "Annual value, your share": "বাৰ্ষিক মূল্য, আপোনাৰ অংশ",
    "Less property tax you paid": "বাদ: আপুনি দিয়া সম্পত্তি কৰ", "Less 30% standard deduction": "বাদ: 30% মানক কৰ্তন",
    "Less home-loan interest": "বাদ: গৃহ ঋণৰ সুত", "Less loss brought forward": "বাদ: আগবঢ়াই অনা লোকচান",
    "Loss from house property": "ঘৰ-সম্পত্তিৰ লোকচান", "Income or loss from house property": "ঘৰ-সম্পত্তিৰ আয় বা লোকচান",
    "Carried forward, old regime": "আগবঢ়াই নিয়া, পুৰণি ব্যৱস্থা",
    "Earlier loss still to carry forward": "আগৰ লোকচান যিটো এতিয়াও আগবঢ়াই নিব লাগে", "New regime tax": "নতুন ব্যৱস্থাৰ কৰ",
    "TDS your tenant may cut": "ভাড়াতীয়াই কাটিব পৰা TDS",
    "Rent for the year": "বছৰৰ ভাড়া", "Less rent you couldn’t recover": "বাদ: আদায় নোহোৱা ভাড়া",
    "Left out if the tenant defaulted and you took the steps the rules ask": "বাদ দিয়া হৈছে, যদি ভাড়াতীয়াই নিদিলে আৰু আপুনি নিয়মত কোৱা পদক্ষেপ ল’লে",
    "Rent it could fetch": "ই কিমান ভাড়া আনিব পাৰে",
    "Empty part of the year and the rent is lower, so the rent received": "বছৰৰ কিছু সময় খালী আছিল আৰু ভাড়া কম, সেয়েহে পোৱা ভাড়া",
    "The higher of the rent it could fetch and the rent received": "আনিব পৰা ভাড়া আৰু পোৱা ভাড়াৰ ভিতৰত যিটো বেছি",
    "Your share": "আপোনাৰ অংশ", "Less property tax paid": "বাদ: দিয়া সম্পত্তি কৰ",
    "Tax you paid to the local body in the year": "বছৰত স্থানীয় সংস্থাক আপুনি দিয়া কৰ",
    "Tax you paid to the local body in the year, your share": "বছৰত স্থানীয় সংস্থাক আপুনি দিয়া কৰ, আপোনাৰ অংশ",
    "Net annual value": "নিট বাৰ্ষিক মূল্য", "Less 30%": "বাদ: 30%", "A flat allowance for repairs; no bills needed": "মেৰামতিৰ বাবে নিৰ্দিষ্ট ৰেহাই; কোনো বিল নালাগে",
    "Less interest": "বাদ: সুত", "In full for a let-out home": "ভাড়াত দিয়া ঘৰত সম্পূৰ্ণ", "In full for a let-out home, your share": "ভাড়াত দিয়া ঘৰত সম্পূৰ্ণ, আপোনাৰ অংশ",
    "Less pre-construction interest": "বাদ: নিৰ্মাণৰ আগৰ সুত",
    "Set off against house property income only": "কেৱল ঘৰ-সম্পত্তিৰ আয়ৰ পৰা বাদ যায়", "A minus sign is a loss": "বিয়োগ চিহ্ন মানে লোকচান",
    "Set off this year, old regime": "এই বছৰ সমন্বয়, পুৰণি ব্যৱস্থা", "Up to ₹2 lakh against other income (section 109)": "অন্য আয়ৰ পৰা ₹2 লাখলৈকে (ধাৰা 109)",
    "Carried forward": "আগবঢ়াই নিয়া", "Up to 8 years, against house property income (section 110)": "8 বছৰলৈকে, ঘৰ-সম্পত্তিৰ আয়ৰ বিপৰীতে (ধাৰা 110)",
    "Old regime tax without the house": "ঘৰ অবিহনে পুৰণি ব্যৱস্থাৰ কৰ", "New regime tax without the house": "ঘৰ অবিহনে নতুন ব্যৱস্থাৰ কৰ",
    "A loss can’t reduce other income": "লোকচানে অন্য আয় কমাব নোৱাৰে",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "আপোনাৰ নিজৰ দোকান বা কাৰ্যালয়ৰ ভাড়াও ঘৰ-সম্পত্তিৰ আয়, যদিহে আপুনি নিজে তাত ব্যৱসায় নচলায়।",
    "To use the old regime a salaried person must file by the due date.":
        "পুৰণি ব্যৱস্থা ল’বলৈ দৰমহা পোৱা লোকে শেষ তাৰিখৰ ভিতৰত ৰিটাৰ্ণ দাখিল কৰিব লাগিব।",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "প্ৰতিজন সহ-গৰাকীয়ে নিজৰ অংশ দেখুৱায়, যদি দলিলত অংশ লিখা থাকে আৰু প্ৰত্যেকে নিজৰ ধনেৰে দিছে।",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS আগতীয়াকৈ দিয়া কৰ: ই আপোনাৰ কৰত ক্ৰেডিট হয় আৰু Form 26AS আৰু আপোনাৰ AIS ত দেখা যায়। ই সম্পূৰ্ণ ভাড়াত কটা হয়, সেয়েহে সহ-গৰাকীৰ মাজত ভাগ হয়।",
    "Old regime": "পুৰণি ব্যৱস্থা", "New regime": "নতুন ব্যৱস্থা", "House saves": "ঘৰৰ বাবে সঞ্চয়", "House adds": "ঘৰৰ বাবে বৃদ্ধি",
    "Loss set off": "সমন্বয় কৰা লোকচান", "Loss used": "ব্যৱহাৰ হোৱা লোকচান",
    "Item": "বিষয়", "Amount": "ধনৰ পৰিমাণ", "Property tax": "সম্পত্তি কৰ", "30% deduction": "30% কৰ্তন", "Annual value (your share)": "বাৰ্ষিক মূল্য (আপোনাৰ অংশ)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "এই ঘৰৰ পৰা আপোনাৰ আয়: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "এই ঘৰৰ পৰা আপোনাৰ লোকচান: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "এই ঘৰত একো কৰযোগ্য নহয়: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "ই কিমান কৰ যোগ কৰে চাবলৈ আপোনাৰ দৰমহা বা অন্য আয় দিয়ক। 30% কৰ্তন আৰু সুতৰ পিছত ঘৰৰ পৰা $1।"),
    (r"^a loss of " + A + r"$", "$1 লোকচান"),
    (r"^income of " + A + r"$", "$1 আয়"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "পুৰণি ব্যৱস্থাত ই আপোনাৰ কৰ $1 কমায়, কাৰণ লোকচানৰ ₹2 লাখলৈকে আপোনাৰ অন্য আয়ৰ পৰা বাদ যায়।"),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "পুৰণি ব্যৱস্থাত ই আপোনাৰ কৰ নকমায়, যিটো লোকচানসহ বা অবিহনে $1।"),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "ই পুৰণি ব্যৱস্থাত আপোনাৰ কৰত $1 আৰু নতুনত $2 যোগ কৰে।"),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 ব্যৱস্থাত আপুনি মুঠ $1 দিয়ে$3।"),
    (r"^, " + A + r" less than in the other$", ", আনটোতকৈ $1 কম"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 লোকচান।</b> পুৰণি ব্যৱস্থা: এই বছৰ $2 আপোনাৰ অন্য আয়ৰ পৰা বাদ যায়$3। নতুন ব্যৱস্থা: ইয়াৰ একোৱেই আপোনাৰ অন্য আয় কমাব নোৱাৰে, আৰু আইনে ইয়াক শেষ হোৱা বুলি ধৰে, সেয়েহে একো আগবঢ়াই নিয়া বুলি নাভাবিব।"),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " আৰু $1 8 বছৰলৈ আগবঢ়াই নিয়া হয়, কেৱল ঘৰ-সম্পত্তিৰ আয়ৰ বিপৰীতে"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " আৰু $1 8 বছৰলৈ আগবঢ়াই নিয়া হয়, কেৱল ঘৰ-সম্পত্তিৰ আয়ৰ বিপৰীতে"),
    (r"^A loss of " + A + r"\.$", "$1 লোকচান।"),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>খালী থকাৰ সকাহ।</b> ঘৰ $1 মাহ খালী আছিল আৰু ভাড়া পাব পৰাতকৈ কম আছিল, সেয়েহে বাৰ্ষিক মূল্য আপুনি পোৱা $2, ই উপাৰ্জন কৰিব পৰা $3 নহয়।"),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>বাৰ্ষিক মূল্য ডাঙৰ সংখ্যাটো।</b> ঘৰে $1 আনিব পাৰিলেহেঁতেন, আপুনি পোৱা $2 তকৈ বেছি, আৰু খালী থকাৰ সকাহ তেতিয়াহে পোৱা যায় যেতিয়া ঘৰ বছৰৰ কিছু সময় খালী আছিল।"),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>আপোনাৰ ভাড়াতীয়াই কৰ কাটিব লাগে।</b> মাহত ₹50,000 তকৈ বেছি ভাড়া: $2 হাৰত প্ৰায় $1, যাৰ ক্ৰেডিট আপুনি ৰিটাৰ্ণত লয়।"),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "মাহত ₹50,000 তকৈ বেছি ভাড়া: $2 হাৰত প্ৰায় $1, যাৰ ক্ৰেডিট আপুনি ৰিটাৰ্ণত লয়।"),
    (r"^Less pre-construction interest, part (\d) of 5$", "বাদ: নিৰ্মাণৰ আগৰ সুত, 5 ৰ ভিতৰত ভাগ $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 মাহ"),
    (r"^([\d.]+%) of the annual value$", "বাৰ্ষিক মূল্যৰ $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; ভাড়া মাহত ₹50,000 তকৈ বেছি"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% কৰ্তন আৰু সুতৰ পিছত এই বছৰ ভাড়াত দিয়া ঘৰৰ পৰা মোৰ আয় $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "কেৱল পলমকৈ ৰিটাৰ্ণ দাখিল কৰাৰ বাবে ঘৰৰ লোকচান বাতিল নহয় (ধাৰা 121ত ইয়াৰ উল্লেখ নাই)। কিন্তু পলমকৈ দাখিল কৰা দৰমহা পোৱা লোকৰ কৰ নতুন ব্যৱস্থাত হয়, য’ত এই পৃষ্ঠাই লোকচান আগবঢ়াই নিয়া নহয় বুলি ধৰে।",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>আগৰ লোকচান ক’ৰ পৰা আহিল চাওক।</b> আপুনি থকা ঘৰৰ ঋণৰ সুতৰ পৰা হোৱা লোকচান নতুন ব্যৱস্থাত বাদ দিব নোৱাৰি (ধাৰা 202(2)(b))। আপোনাৰ লোকচান তেনেকুৱা হ’লে, নতুন ব্যৱস্থাৰ কৰ ইয়াত দেখুওৱাতকৈ বেছি হ’ব।",
    "Empty months, co-owners or unpaid rent":
        "খালী মাহ, সহ-মালিক বা নোপোৱা ভাড়া",
    "Also a rent below the market":
        "বজাৰতকৈ কম ভাড়াও",
    "Earlier interest or loss":
        "আগৰ সুত বা লোকচান",
    "Before it was finished":
        "ঘৰ সম্পূৰ্ণ হোৱাৰ আগৰ",
    "Matters above ₹50,000 a month":
        "মাহে ₹50,000তকৈ বেছি হ’লে গুৰুত্বপূৰ্ণ",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "আগৰ লোকচান ক’ৰ পৰা আহিল চাওক। আপুনি থকা ঘৰৰ ঋণৰ সুতৰ পৰা হোৱা লোকচান নতুন ব্যৱস্থাত বাদ দিব নোৱাৰি (ধাৰা 202(2)(b))। আপোনাৰ লোকচান তেনেকুৱা হ’লে, নতুন ব্যৱস্থাৰ কৰ ইয়াত দেখুওৱাতকৈ বেছি হ’ব।",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>আন এক ব্যাখ্যা।</b> ধাৰা 21(2)এ এই সকাহ দিয়ে যেতিয়া ভাড়া “তেনেকৈ খালী থকাৰ বাবে” কম হয়। খালী মাহ নাথাকিলেও আপোনাৰ ভাড়া $1তকৈ কম হ’লহেঁতেন, সেয়েহে বিষয়াই ক’ব পাৰে যে খালী থকাটো কাৰণ নহয়, আৰু $2ক বাৰ্ষিক মূল্য হিচাপে ল’ব পাৰে। এই পৃষ্ঠাই আপুনি পোৱা ভাড়া লয়; $3খালী থকা আৰু নোপোৱা ভাড়াৰ পৰীক্ষাই</a> দুয়োটা দেখুৱায়।"),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "আন এক ব্যাখ্যা। ধাৰা 21(2)এ এই সকাহ দিয়ে যেতিয়া ভাড়া “তেনেকৈ খালী থকাৰ বাবে” কম হয়। খালী মাহ নাথাকিলেও আপোনাৰ ভাড়া $1তকৈ কম হ’লহেঁতেন, সেয়েহে বিষয়াই ক’ব পাৰে যে খালী থকাটো কাৰণ নহয়, আৰু $2ক বাৰ্ষিক মূল্য হিচাপে ল’ব পাৰে। এই পৃষ্ঠাই আপুনি পোৱা ভাড়া লয়; খালী থকা আৰু নোপোৱা ভাড়াৰ পৰীক্ষাই দুয়োটা দেখুৱায়।"),
]
