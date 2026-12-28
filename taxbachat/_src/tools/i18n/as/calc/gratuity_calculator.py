"""Assamese page as/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "আপোনাৰ নিয়োগকৰ্তাই TDS বেলেগ ধৰণে কাটিব পাৰে।"

PAGE = dict(
    name="গ্ৰেচুইটি কেলকুলেটৰ",
    title=f"অসমীয়াত গ্ৰেচুইটি কেলকুলেটৰ, {Y} | {C.SITE_NAME}",
    desc="চাকৰিত যোগদানৰ তাৰিখ, শেষ কৰ্মদিৱস আৰু দৰমহা দিয়ক: আপোনাৰ গ্ৰেচুইটি কিমান হয়, তাৰ কিমান কৰমুক্ত আৰু বাকীখিনিত কিমান কৰ লাগিব।",
    blurb="চাকৰি এৰিলে পোৱা গ্ৰেচুইটি, তাৰ কৰমুক্ত অংশ আৰু বাকীখিনিৰ কৰ।",
    h1="গ্ৰেচুইটি কেলকুলেটৰ",
    lede="চাকৰিত যোগদানৰ তাৰিখ, শেষ কৰ্মদিৱস আৰু দৰমহা দিয়ক, আৰু চাওক আপোনাৰ গ্ৰেচুইটি কিমান হ’ব লাগে, আপুনি ইয়াৰ যোগ্য হৈছে নে নাই, ইয়াৰ কিমান কৰমুক্ত আৰু বাকীখিনিত কিমান কৰ লাগিব।",
    small=f"কৰ {Y} ৰ, আৰু গ্ৰেচুইটিৰ কৰযোগ্য অংশ আপুনি দিয়া দৰমহাৰ ওপৰত দৰমহা বুলি ধৰি যোগ কৰা হৈছে। কৰমুক্ত সীমা মূল দৰমহা আৰু মহঙা বানচ (DA) ৰ পৰা উলিওৱা হয়। আইনী পৰিমাণ শ্ৰম সংহিতা (labour codes) ৰ মজুৰিৰ পৰা উলিওৱা হয়, যিটো বেছি হ’ব পাৰে। " + SHORT,
    secs=[("গ্ৰেচুইটি কেনেকৈ উলিওৱা হয়", [
        "চাকৰিত যোগদানৰ তাৰিখৰ পৰা শেষ কৰ্মদিৱসলৈকে সেৱা গণনা কৰক। ছমাহতকৈ বেছি অসম্পূৰ্ণ বছৰক সম্পূৰ্ণ বছৰ বুলি ধৰা হয়; ছমাহ বা তাতকৈ কম বাদ দিয়া হয়।",
        "শেষ মাহৰ মজুৰি: মূল দৰমহা আৰু মহঙা বানচ (DA)। শ্ৰম সংহিতাত, যদি বাকী ভাট্টা (HRA, বিশেষ ভাট্টা আদি) মুঠ দৰমহাৰ আধাতকৈ বেছি হয়, তেন্তে বেছি অংশ মজুৰিত পুনৰ যোগ কৰা হয়, যাতে মজুৰি মুঠ দৰমহাৰ 50% তকৈ কম নহয়।",
        "সূত্ৰ: প্ৰতি বছৰৰ বাবে 15 দিনৰ মজুৰি, অৰ্থাৎ মাহৰ মজুৰি × 15 ÷ 26 × সেৱাৰ বছৰ। 26 হৈছে মাহৰ কৰ্মদিৱস।",
        "আইনী সৰ্বোচ্চ সীমা ₹20 লাখ। নিয়োগকৰ্তাই নিজ ইচ্ছাৰে বেছি দিব পাৰে, কিন্তু গোটেই কেৰিয়াৰত ₹20 লাখৰ ওপৰত কোনো কৰ ৰেহাই নাই।"]),
          ("কোন যোগ্য", [
        "বেছিভাগ লোকৰ বাবে একেৰাহে পাঁচ বছৰৰ সেৱা, যেতিয়া আপুনি পদত্যাগ কৰে, অৱসৰ লয় বা চাকৰিৰ পৰা আঁতৰোৱা হয়।",
        "নিৰ্দিষ্ট ম্যাদৰ (fixed-term) কৰ্মচাৰী এবছৰৰ পিছত যোগ্য: সামাজিক সুৰক্ষা সংহিতা, 2020 (21 নৱেম্বৰ 2025 ৰ পৰা বলবৎ) এ তেওঁলোকক কৰা সেৱাৰ অনুপাতে গ্ৰেচুইটি দিয়ে।",
        "মৃত্যু বা অক্ষমতাত কোনো নিম্নতম সেৱা নালাগে: গ্ৰেচুইটি আপুনি বা আপোনাৰ মনোনীত ব্যক্তি (nominee) য়ে পায়।",
        "গুৰুতৰ অসদাচৰণৰ বাবে বৰখাস্ত হ’লে গ্ৰেচুইটি কমাব বা ৰখাব পাৰি। এইটো আইনী প্ৰশ্ন; কোনো উকীলক সোধক।"]),
          ("কৰ কেনেকৈ লাগে", [
        "চৰকাৰী কৰ্মচাৰী: সম্পূৰ্ণ গ্ৰেচুইটি কৰমুক্ত।",
        "গ্ৰেচুইটি আইনৰ আওতাত থকা ব্যক্তিগত নিয়োগকৰ্তা: এই তিনিওটাৰ ভিতৰত আটাইতকৈ কমটো কৰমুক্ত: ₹20 লাখ (গোটেই কেৰিয়াৰত), 15 ÷ 26 × শেষ মাহৰ মূল দৰমহা আৰু DA × বছৰ, আৰু আপুনি যি পাইছে।",
        "আওতাৰ বাহিৰৰ ব্যক্তিগত নিয়োগকৰ্তা: ₹20 লাখ, যোৱা 10 মাহৰ গড় মূল দৰমহা আৰু DA ৰ আধা × সম্পূৰ্ণ কৰা বছৰ, আৰু যি পাইছে, এইবোৰৰ ভিতৰত আটাইতকৈ কম।",
        "কৰমুক্ত অংশ আয়কৰ আইন, 2025 ৰ ধাৰা 19 (পুৰণি ধাৰা 10(10)) অনুসৰি দুয়োটা ব্যৱস্থাতে দৰমহাৰ পৰা বাদ যায়। বাকীখিনি আপোনাৰ স্লেবৰ হাৰত দৰমহাৰ দৰে কৰযোগ্য। চাকৰিৰ সময়ত পোৱা গ্ৰেচুইটি সম্পূৰ্ণ কৰযোগ্য।"])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "আপোনাৰ চাকৰি",
    "Who is your employer": "আপোনাৰ নিয়োগকৰ্তা কোন",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "দোকান, কাৰখানা, খনি, বাগান, বন্দৰ, ৰেলৱে আৰু 10 বা তাতকৈ বেছি কৰ্মচাৰী থকা বেছিভাগ প্ৰতিষ্ঠান আওতাত আছে। নিশ্চিত নহ’লে প্ৰথমটো বাছক।",
    "A private employer covered by the gratuity law": "গ্ৰেচুইটি আইনৰ আওতাত থকা ব্যক্তিগত নিয়োগকৰ্তা",
    "A private employer not covered by it": "এই আইনৰ আওতাৰ বাহিৰৰ ব্যক্তিগত নিয়োগকৰ্তা",
    "Government (central, state or local body)": "চৰকাৰী (কেন্দ্ৰ, ৰাজ্য বা স্থানীয় সংস্থা)",
    "How your service ends": "আপোনাৰ সেৱা কেনেকৈ শেষ হয়",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "আপুনি এতিয়াও চাকৰিত থাকিলে কেৱল পোৱা গ্ৰেচুইটি দিব লাগে, “আপুনি প্ৰকৃততে কিমান পালে” ৰ তলত।",
    "Resignation, retirement or termination": "পদত্যাগ, অৱসৰ বা চাকৰিৰ পৰা আঁতৰোৱা",
    "A fixed-term contract ends": "নিৰ্দিষ্ট ম্যাদৰ (fixed-term) চুক্তি শেষ হোৱা",
    "Death or disablement": "মৃত্যু বা অক্ষমতা",
    "Still working (paid during the job)": "এতিয়াও চাকৰিত (চাকৰিৰ সময়ত পোৱা)",
    "Date you joined": "চাকৰিত যোগদানৰ তাৰিখ",
    "Your last working day": "আপোনাৰ শেষ কৰ্মদিৱস",
    "The gratuity runs to the end of this day": "গ্ৰেচুইটি এই দিনটোৰ শেষলৈকে গণনা হয়",
    "Your pay each month": "আপোনাৰ মাহৰ দৰমহা",
    "Per month, in the last month you were paid": "মাহত, যি শেষ মাহৰ দৰমহা পাইছিল",
    "Dearness allowance": "মহঙা বানচ (DA)",
    "Per month, if your pay has it": "মাহত, যদি আপোনাৰ দৰমহাত আছে",
    "Total monthly pay, all allowances included": "মাহৰ মুঠ দৰমহা, সকলো ভাট্টাসহ",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "মূল দৰমহা, DA, HRA, বিশেষ ভাট্টা, নিয়োগকৰ্তাৰ PF আৰু বাকী সকলো, কোনো কৰ্তনৰ আগত। তলৰ 50% নিয়মৰ বাবে।",
    "Apply the 50% rule of the labour codes": "শ্ৰম সংহিতা (labour codes) ৰ 50% নিয়ম প্ৰয়োগ কৰক",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "সংহিতা অনুসৰি গ্ৰেচুইটি উলিওৱাৰ সময়ত মূল দৰমহা আৰু DA আপোনাৰ মুঠ দৰমহাৰ অন্ততঃ আধা হ’ব লাগে। কেৱল মূল দৰমহা আৰু DA ল’বলৈ চিন আঁতৰাওক।",
    "Average monthly basic and DA of the last 10 months": "যোৱা 10 মাহৰ গড় মাহেকীয়া মূল দৰমহা আৰু DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "কেৱল আইনৰ আওতাৰ বাহিৰৰ নিয়োগকৰ্তাৰ বাবে। এই মাহৰ মূল দৰমহা আৰু DA ল’বলৈ খালী ৰাখক।",
    "What you actually received, and earlier gratuity": "আপুনি প্ৰকৃততে কিমান পালে, আৰু আগৰ গ্ৰেচুইটি",
    "Gratuity your employer paid or offered": "নিয়োগকৰ্তাই দিয়া বা প্ৰস্তাৱ কৰা গ্ৰেচুইটি",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "ইয়াত উলিওৱা পৰিমাণ ল’বলৈ খালী ৰাখক। চৰকাৰী কৰ্মচাৰীয়ে ইয়াক দিবই লাগিব।",
    "Gratuity already treated as tax-free earlier in your career": "কেৰিয়াৰত আগতে কৰমুক্ত বুলি ধৰা গ্ৰেচুইটি",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "আগৰ নিয়োগকৰ্তাৰ পৰা। ₹20 লাখৰ সীমা গোটেই কেৰিয়াৰৰ বাবে।",
    "Your tax this year": "এই বছৰ আপোনাৰ কৰ",
    "Your other salary this year": "এই বছৰ আপোনাৰ বাকী দৰমহা",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "এই কৰ বৰ্ষত সকলো নিয়োগকৰ্তাৰ পৰা মুঠ দৰমহা, মানক কৰ্তনৰ আগত, গ্ৰেচুইটি বাদ দি। ইতিমধ্যে কাম কৰা মাহবোৰৰ দৰমহাও যোগ কৰক।",
    "Over 60 or 80 changes the old regime only": "60 বা 80 ৰ ওপৰৰ বয়সে কেৱল পুৰণি ব্যৱস্থাৰ কৰহে সলনি কৰে",
    "Other income and deductions": "অন্য আয় আৰু কৰ্তন",
    "Interest, rent after 30%, and so on": "সুত, 30% বাদ দিয়াৰ পিছৰ ভাড়া, আদি",
    "Deductions in the old regime": "পুৰণি ব্যৱস্থাত কৰ্তন",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D আৰু বাকীবোৰ; নতুন ব্যৱস্থাত এইবোৰ গণনা নহয়",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D আৰু বাকীবোৰ (এতিয়া ধাৰা 123 ৰ পৰা 154); নতুন ব্যৱস্থাত এইবোৰ গণনা নহয়",  # R62 section numbers: add-only
    "Work out your full and final settlement": "আপোনাৰ ফুল এণ্ড ফাইনেল ছেটলমেণ্ট (চাকৰি এৰোঁতে শেষ হিচাপ) উলিয়াওক",
    "Leave encashment calculator": "ছুটীৰ নগদীকৰণ (leave encashment) কেলকুলেটৰ",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "গ্ৰেচুইটি চাবলৈ যোগদানৰ তাৰিখ আৰু শেষ দিন দিয়ক।",
    "Enter the date you joined and your last working day.": "চাকৰিত যোগদানৰ তাৰিখ আৰু শেষ কৰ্মদিৱস দিয়ক।",
    "Now enter your last working day to see your gratuity.": "এতিয়া গ্ৰেচুইটি চাবলৈ আপোনাৰ শেষ কৰ্মদিৱস দিয়ক।",
    "Your last working day must be on or after the day you joined.": "শেষ কৰ্মদিৱস যোগদানৰ দিনটোত বা তাৰ পিছত হ’ব লাগে।",
    "Enter your monthly basic pay.": "আপোনাৰ মাহেকীয়া মূল দৰমহা দিয়ক।",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "চাকৰিৰ সময়ত পোৱা গ্ৰেচুইটি “আপুনি প্ৰকৃততে কিমান পালে” ৰ তলত দিয়ক।",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "আপুনি পোৱা গ্ৰেচুইটি দিয়ক। চৰকাৰী গ্ৰেচুইটি আপোনাৰ সেৱা নিয়মেৰে নিৰ্ধাৰিত হয়, সেয়েহে এই পৃষ্ঠাই ইয়াক উলিয়াব নোৱাৰে।",
    "Gratuity paid": "পোৱা গ্ৰেচুইটি", "Gratuity received": "পোৱা গ্ৰেচুইটি",
    "Tax-free": "কৰমুক্ত", "Taxable": "কৰযোগ্য", "Extra tax this year": "এই বছৰৰ অতিৰিক্ত কৰ", "You keep": "আপোনাৰ হাতত",
    "Your service": "আপোনাৰ সেৱা", "Years counted": "গণনা কৰা বছৰ",
    "A part year over six months counts as a full year": "ছমাহতকৈ বেছি অসম্পূৰ্ণ বছৰক সম্পূৰ্ণ বছৰ বুলি ধৰা হয়",
    "Completed years only": "কেৱল সম্পূৰ্ণ কৰা বছৰ",
    "Monthly wages": "মাহৰ মজুৰি (wages)", "Average monthly salary": "গড় মাহেকীয়া দৰমহা",
    "Last 10 months’ basic and DA": "যোৱা 10 মাহৰ মূল দৰমহা আৰু DA",
    "Gratuity by the formula": "সূত্ৰ অনুসৰি গ্ৰেচুইটি",
    "Ceiling": "সৰ্বোচ্চ সীমা", "The legal ceiling is ₹20 lakh": "আইনী সৰ্বোচ্চ সীমা ₹20 লাখ",
    "You have not qualified yet": "আপুনি এতিয়াও যোগ্য হোৱা নাই",
    "As above": "ওপৰৰ দৰে", "The amount you entered": "আপুনি দিয়া পৰিমাণ", "As you entered it": "আপুনি দিয়াৰ দৰে",
    "Limit for tax-free": "কৰমুক্তৰ সীমা", "₹20 lakh over your career": "গোটেই কেৰিয়াৰত ₹20 লাখ",
    "Tax-free formula amount": "কৰমুক্ত সূত্ৰৰ পৰিমাণ",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × মূল দৰমহা আৰু DA × বছৰ",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × গড় দৰমহা × সম্পূৰ্ণ কৰা বছৰ",
    "Tax-free part": "কৰমুক্ত অংশ",
    "The least of the limit, the formula amount and the amount paid": "সীমা, সূত্ৰৰ পৰিমাণ আৰু পোৱা পৰিমাণৰ ভিতৰত আটাইতকৈ কম",
    "Taxable part": "কৰযোগ্য অংশ", "Added to your salary": "আপোনাৰ দৰমহাত যোগ হয়",
    "Extra tax": "অতিৰিক্ত কৰ",
    "Tax with the gratuity less tax without it, cess included": "গ্ৰেচুইটিসহ কৰৰ পৰা ইয়াৰ অবিহনে কৰ বাদ, উপকৰ (cess) সহ",
    "Your gratuity": "আপোনাৰ গ্ৰেচুইটি", "Tax-free part plus taxable part": "কৰমুক্ত অংশ যোগ কৰযোগ্য অংশ",
    "No gratuity is due yet": "এতিয়াও কোনো গ্ৰেচুইটি প্ৰাপ্য নহয়",
    "Government employees pay no tax on gratuity, under both regimes.": "চৰকাৰী কৰ্মচাৰীয়ে গ্ৰেচুইটিত কোনো ব্যৱস্থাতে কৰ নিদিয়ে।",
    "Tax on it": "ইয়াৰ ওপৰত কৰ", "All of it for government staff": "চৰকাৰী কৰ্মচাৰীৰ বাবে সম্পূৰ্ণ",
    "None while you are still in the job": "চাকৰিৰ সময়ত একো নহয়", "All of it, added to your salary": "সম্পূৰ্ণ, আপোনাৰ দৰমহাত যোগ হয়",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“চাকৰিৰ সময়ত পোৱা গ্ৰেচুইটিত কৰ লাগে।” সেয়েহে সম্পূৰ্ণ পৰিমাণত দৰমহাৰ দৰে কৰ লাগে।",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>এতিয়াও চাকৰিত।</b> পাঁচ বছৰৰ সেৱাৰ চৰ্ত, 15 দিনৰ সূত্ৰ আৰু ₹20 লাখৰ সীমা চাকৰি এৰোঁতে পোৱা গ্ৰেচুইটিত প্ৰযোজ্য, সেয়েহে ইয়াত সেইবোৰ ব্যৱহাৰ কৰা হোৱা নাই।",
    "Still in the job.": "এতিয়াও চাকৰিত।",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "পাঁচ বছৰৰ সেৱাৰ চৰ্ত, 15 দিনৰ সূত্ৰ আৰু ₹20 লাখৰ সীমা চাকৰি এৰোঁতে পোৱা গ্ৰেচুইটিত প্ৰযোজ্য, সেয়েহে ইয়াত সেইবোৰ ব্যৱহাৰ কৰা হোৱা নাই।",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>নিৰ্দিষ্ট ম্যাদৰ চুক্তি।</b> সামাজিক সুৰক্ষা সংহিতা অনুসৰি গ্ৰেচুইটি এবছৰৰ পিছত প্ৰাপ্য, আপোনাৰ সেৱাৰ অনুপাতে।",
    "Fixed-term contract.": "নিৰ্দিষ্ট ম্যাদৰ চুক্তি।",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "সামাজিক সুৰক্ষা সংহিতা অনুসৰি গ্ৰেচুইটি এবছৰৰ পিছত প্ৰাপ্য, আপোনাৰ সেৱাৰ অনুপাতে।",
    "The 50% rule.": "50% নিয়ম।", "Ceiling.": "সৰ্বোচ্চ সীমা।",
    "less than a day": "এদিনতকৈ কম",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 বছৰ"),
    (r"^(\d+) days?$", "$1 দিন"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 ৰ পৰা $2 লৈকে, শেষ দিনটোসহ"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "মাহৰ মজুৰি × 15 ÷ 26 × $1 বছৰ"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "গড় মাহেকীয়া দৰমহা × 15 ÷ 30 × $1 সম্পূৰ্ণ কৰা বছৰ"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "মূল দৰমহা আৰু DA $1 আপোনাৰ মুঠ দৰমহাৰ আধাতকৈ কম, সেয়েহে মজুৰি $2 ৰ 50%"),
    (r"^You need (\d+) years of service for this kind of exit$", "এনেকৈ সেৱা শেষ হ’লে $1 বছৰৰ সেৱা লাগে"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "গোটেই কেৰিয়াৰত ₹20 লাখ, আগতে ব্যৱহাৰ হোৱা $1 বাদ"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "আপোনাৰ গ্ৰেচুইটি: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "এই গ্ৰেচুইটিৰ সম্পূৰ্ণ $1$2$3 কৰযোগ্য"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "আপোনাৰ $1$2$3 গ্ৰেচুইটি সম্পূৰ্ণ কৰমুক্ত"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "চাকৰিৰ সময়ত পোৱা গ্ৰেচুইটিৰ কোনো অংশ কৰমুক্ত নহয়। ই আপোনাৰ দৰমহাত যোগ হয়, আৰু তাৰ বাবে প্ৰায় $1 কৰ লাগে।"),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 কৰমুক্ত আৰু $2 ত কৰ লাগিব, প্ৰায় $3। গণনা কৰা সেৱা: $4।"),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "সম্পূৰ্ণ কৰমুক্ত। গণনা কৰা সেৱা: $1।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "আপোনাৰ সেৱা $1, আৰু এনেকৈ সেৱা শেষ হ’লে $2 বছৰ লাগে। শেষ দিনলৈকে সূত্ৰ অনুসৰি $3 হ’লহেঁতেন। আপুনি ওচৰ চাপিছে; HR ক সোধক তেওঁলোকে আপোনাৰ সেৱা পাঁচ বছৰ বুলি গণনা কৰে নেকি।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "আপোনাৰ সেৱা $1, আৰু এনেকৈ সেৱা শেষ হ’লে $2 বছৰ লাগে। শেষ দিনলৈকে সূত্ৰ অনুসৰি $3 হ’লহেঁতেন।"),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "কৰ হৈছে কৰযোগ্য অংশসহ আৰু অবিহনে আপোনাৰ $1 ৰ কৰৰ পাৰ্থক্য, $2 ব্যৱস্থাৰ হাৰত। " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "কৰ হৈছে ইয়াৰ সৈতে আৰু অবিহনে আপোনাৰ $1 ৰ কৰৰ পাৰ্থক্য, $2 ব্যৱস্থাৰ হাৰত। " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% নিয়ম।</b> আপোনাৰ মূল দৰমহা আৰু DA মুঠ দৰমহাৰ আধাতকৈ কম, সেয়েহে শ্ৰম সংহিতাই আপোনাৰ মজুৰি বঢ়াই $1 কৰে। কৰমুক্ত অংশ তথাপি কেৱল মূল দৰমহা আৰু DA ($2) ৰ পৰা গণনা হয়, সেয়েহে গ্ৰেচুইটিৰ $3 কৰযোগ্য।"),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "আপোনাৰ মূল দৰমহা আৰু DA মুঠ দৰমহাৰ আধাতকৈ কম, সেয়েহে শ্ৰম সংহিতাই আপোনাৰ মজুৰি বঢ়াই $1 কৰে। কৰমুক্ত অংশ তথাপি কেৱল মূল দৰমহা আৰু DA ($2) ৰ পৰা গণনা হয়, সেয়েহে গ্ৰেচুইটিৰ $3 কৰযোগ্য।"),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>সৰ্বোচ্চ সীমা।</b> সূত্ৰ অনুসৰি $1 হয়, কিন্তু আইন অনুসৰি গ্ৰেচুইটি ₹20 লাখলৈকে সীমিত। নিয়োগকৰ্তাই তাতকৈ বেছি যি দিয়ে সেয়া তেওঁৰ ইচ্ছা, আৰু তাত কৰ লাগে।"),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "সূত্ৰ অনুসৰি $1 হয়, কিন্তু আইন অনুসৰি গ্ৰেচুইটি ₹20 লাখলৈকে সীমিত। নিয়োগকৰ্তাই তাতকৈ বেছি যি দিয়ে সেয়া তেওঁৰ ইচ্ছা, আৰু তাত কৰ লাগে।"),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "মোৰ গ্ৰেচুইটি $1 হয়, যাৰ $2 কৰমুক্ত।"),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "চাকৰিৰ সময়ত পোৱা মোৰ গ্ৰেচুইটি $1, সম্পূৰ্ণ কৰযোগ্য।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>এবছৰতকৈ কমৰ কথা নিশ্চিত নহয়।</b> নিৰ্দিষ্ট ম্যাদ শেষ হ’লে ধাৰা 53এ পাঁচ বছৰৰ চৰ্ত আঁতৰায় আৰু এবছৰৰ কোনো নিম্নতম সীমা নিদিয়ে। কিন্তু চৰকাৰী প্ৰেছ নোটে কয় যে গ্ৰেচুইটি “এবছৰৰ একেৰাহে সেৱাৰ পিছত” আৰম্ভ হয়। নিয়োগকৰ্তাই নিদিব পাৰে; কাৰণ লিখিতভাৱে বিচাৰক।",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "এইটো শেষ তাৰিখলৈকে চলা লিখিত চুক্তিৰ বাবে। আপুনি আগতেই পদত্যাগ কৰিলে, পাঁচ বছৰৰ চৰ্ত তথাপি লাগিব পাৰে।",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "আধা বছৰ কেনেকৈ গণিব সংহিতাই স্পষ্টকৈ নকয়, সেয়েহে ইয়াক অনুমান বুলি ধৰক। এই পৃষ্ঠাত দেখুওৱা কৰ মূল ফলাফলৰ ওপৰত, এই অংকৰ ওপৰত নহয়।",
    "Contract ended, death, still working, government job":
        "চুক্তি শেষ, মৃত্যু, এতিয়াও চাকৰিত, চৰকাৰী চাকৰি",
    "DA and total pay. Can raise your gratuity":
        "DA আৰু মুঠ দৰমহা। ইয়াৰ ফলত গ্ৰেচুইটি বাঢ়িব পাৰে",
    "Salary, regime and age":
        "দৰমহা, ব্যৱস্থা আৰু বয়স",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "এবছৰতকৈ কমৰ কথা নিশ্চিত নহয়। নিৰ্দিষ্ট ম্যাদ শেষ হ’লে ধাৰা 53এ পাঁচ বছৰৰ চৰ্ত আঁতৰায় আৰু এবছৰৰ কোনো নিম্নতম সীমা নিদিয়ে। কিন্তু চৰকাৰী প্ৰেছ নোটে কয় যে গ্ৰেচুইটি “এবছৰৰ একেৰাহে সেৱাৰ পিছত” আৰম্ভ হয়। নিয়োগকৰ্তাই নিদিব পাৰে; কাৰণ লিখিতভাৱে বিচাৰক।",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "সেৱাৰ সঠিক সময় ধৰি: প্ৰায় $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "সামাজিক সুৰক্ষা সংহিতা, 2020 অনুসৰি নিৰ্দিষ্ট ম্যাদৰ চুক্তিৰ গ্ৰেচুইটি “আনুপাতিক ভিত্তিত” দিয়া হয়: আপুনি যিমান সময় কাম কৰিছে, সেই অনুপাতে। সঠিকভাৱে $1 গণিলে: $2 × 15 ÷ 26 × $3 বছৰ = $4$5।"),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "কৰ্মচাৰীৰ মৃত্যু হ’লে, সামাজিক সুৰক্ষা সংহিতা, 2020 অনুসৰি গ্ৰেচুইটি “আনুপাতিক ভিত্তিত” দিয়া হয়: যিমান সময় কাম কৰিছে, সেই অনুপাতে। অক্ষমতাৰ বাবে ইয়াত তেনেকৈ কোৱা নাই। সঠিকভাৱে $1 গণিলে: $2 × 15 ÷ 26 × $3 বছৰ = $4$5।"),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", $1 ৰ সৰ্বোচ্চ সীমাত ৰখা"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "এই পৃষ্ঠাৰ মূল ফলাফলে $1 দেখুৱায়, কাৰণ ই কেৱল সম্পূৰ্ণ বছৰ গণে।"),
]
