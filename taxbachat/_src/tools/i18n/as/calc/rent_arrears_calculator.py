"""Assamese page as/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="বাকী ভাড়াৰ ওপৰত কৰ".format(P=_P, K=_K),
    title="বাকী ভাড়াৰ কৰ কেলকুলেটৰ (ধাৰা 23, পুৰণি 25A), অসমীয়াত".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="ভাড়াতীয়াৰ পৰা পুৰণি বাকী ভাড়া বা আদায় নোহোৱা ভাড়া ঘূৰাই পালে? পোনপটীয়া {P} কৰ্তনৰ পিছত কৰযোগ্য {K} অংশ আৰু দুয়োটা ব্যৱস্থাত অতিৰিক্ত কৰ চাওক।".format(P=_P, K=_K),
    blurb="পুৰণি বাকী বা আদায় নোহোৱা ভাড়া পালে? {P} বাদ দি কৰযোগ্য অংশ আৰু প্ৰতিটো ব্যৱস্থাত অতিৰিক্ত কৰ চাওক।".format(P=_P, K=_K),
    h1="বাকী ভাড়াৰ কৰ কেলকুলেটৰ".format(P=_P, K=_K),
    lede="যিসকল ঘৰৰ মালিকে পুৰণি ভাড়া পলমকৈ পায় তেওঁলোকৰ বাবে: ভাড়া বৃদ্ধি বা বিবাদৰ পিছৰ বাকী, বা আদায় নহয় বুলি এৰি দিয়া আৰু পিছত আদায় হোৱা ভাড়া। পৰিমাণ আৰু আপোনাৰ আন আয় দিয়ক, কিমানৰ ওপৰত কৰ লাগিব আৰু প্ৰতিটো ব্যৱস্থাত কিমান অতিৰিক্ত কৰ হ'ব চাওক।".format(P=_P, K=_K),
    small="যি কৰ বৰ্ষত টকা পালে সেই বছৰতে এই পৰিমাণৰ ওপৰত কৰ লাগে, ঘৰ-সম্পত্তিৰ পৰা আয় হিচাপে, পোনপটীয়া {P} কৰ্তনৰ পিছত (ধাৰা 23)। অতিৰিক্ত কৰ মানে এই পৰিমাণৰ সৈতে আৰু অবিহনে আপোনাৰ কৰৰ পাৰ্থক্য, ৰিবেট, ছাৰচাৰ্জ আৰু ছেছ ধৰি।".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("হিচাপ কেনেকৈ হয়", [
            "বাকী ভাড়া, বা পিছত আদায় হোৱা আদায় নোহোৱা ভাড়া, যি কৰ বৰ্ষত টকা পালে সেই বছৰৰ আয়, ভাড়া যি বছৰৰ সেই বছৰৰ নহয় (আয়কৰ আইন, 2025ৰ ধাৰা 23(1), পুৰণি 25A)।".format(P=_P, K=_K),
            "কোনো বিল নোহোৱাকৈ {P} বাদ যায় (ধাৰা 23(3)); আন একো বাদ নাযায়, ঋণৰ সুত বা পৌৰ কৰ নহয়। বাকী {K}ৰ ওপৰত আপোনাৰ স্লেব হাৰত কৰ লাগে।".format(P=_P, K=_K),
            "সম্পত্তি এতিয়া আপোনাৰ নহ'লেও কৰ আপোনাৰ ওপৰতে (ধাৰা 23(2))। {P} কৰ্তন নতুন ব্যৱস্থাতো পোৱা যায়: ধাৰা 202(2)এ ইয়াক আঁতৰোৱা নাই।".format(P=_P, K=_K),
        ]),
        ("এইবোৰ চাওক", [
            "নোপোৱা ভাড়া সেই বছৰৰ আয়ৰ পৰা তেতিয়াহে বাদ পৰে যেতিয়া আয়কৰ নিয়ম, 2026ৰ নিয়ম 21ৰ চৰ্ত পূৰণ হয়: প্ৰকৃত ভাড়াচুক্তি, ভাড়াতীয়াই ঘৰ এৰিছে বা উলিয়াবলৈ পদক্ষেপ লোৱা হৈছে, আৰু আদায়ৰ বাবে আইনী পদক্ষেপ লোৱা হৈছে বা সেয়া অৰ্থহীন। তেতিয়াই কৰ লগা ভাড়া আকৌ নিগনিব।".format(P=_P, K=_K),
            "এই পৰিমাণ ৰিটাৰ্ণৰ Schedule HPত দেখুৱাওক, আৰু ভাড়াতীয়াৰ পৰিশোধৰ ৰেকৰ্ড আৰু আদালত বা মীমাংসাৰ কাগজ ৰাখক।".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "পলমকৈ পোৱা ভাড়া",
    "Arrears of rent received":
        "পোৱা বাকী ভাড়া",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "আগৰ সময়ৰ ভাড়া যিটো ভাড়াতীয়াই পলমকৈ দিলে, যেনে ভাড়া বৃদ্ধিৰ পিছৰ বাকী",
    "Unpaid rent recovered":
        "আদায় হোৱা অনাদায়ী ভাড়া",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "যি ভাড়া আগৰ কোনো বছৰৰ আয়ৰ পৰা অনাদায়ী বুলি বাদ দিছিল আৰু এতিয়া ঘূৰাই পালে",
    "Do you still own the property?":
        "সম্পত্তিটো এতিয়াও আপোনাৰ নে?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "বিক্ৰী কৰিলে বা উপহাৰ দিলে? তথাপি এই পৰিমাণৰ ওপৰত কৰ আপোনাৰ ওপৰতে।",
    "Tax on rent received late":
        "পলমকৈ পোৱা ভাড়াৰ ওপৰত কৰ",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "কৰ চাবলৈ পোৱা বাকী বা অনাদায়ী ভাড়া দিয়ক।",
    "Tax on this year’s rent":
        "এই বছৰৰ ভাড়াৰ ওপৰত কৰ",
    "With this rent, your tax for the year is the same in both regimes.":
        "এই ভাড়াৰ সৈতে, বছৰটোৰ আপোনাৰ কৰ দুয়োটা ব্যৱস্থাত সমান।",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "সম্পত্তি এতিয়া আপোনাৰ নহয়, তথাপি এই পৰিমাণ আপোনাৰেই আয় (ধাৰা 23(2))।",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "এই পৰিমাণৰ পৰা আন একো বাদ নাযায়: ঋণৰ সুত বা পৌৰ কৰ নহয়।",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "অনাদায়ী ভাড়া ইয়াত তেতিয়াহে গণক যদি সেয়া নিয়ম 21 অনুসৰি আগৰ কোনো বছৰৰ আয়ৰ পৰা বাদ ৰখা হৈছিল। তেতিয়াই ইয়াৰ ওপৰত কৰ লাগিছিল যদি, আকৌ নিগনিব।",
    "Received":
        "পোৱা গ'ল",
    "Arrears and unpaid rent recovered":
        "বাকী আৰু আদায় হোৱা অনাদায়ী ভাড়া",
    "Section 23(3), no bills needed":
        "ধাৰা 23(3), বিলৰ প্ৰয়োজন নাই",
    "Taxed as income from house property":
        "ঘৰ-সম্পত্তিৰ পৰা আয় হিচাপে কৰযোগ্য",
    "Extra tax, new regime":
        "অতিৰিক্ত কৰ, নতুন ব্যৱস্থা",
    "Extra tax, old regime":
        "অতিৰিক্ত কৰ, পুৰণি ব্যৱস্থা",
    "Without this rent":
        "এই ভাড়া অবিহনে",
    "With this rent":
        "এই ভাড়াৰ সৈতে",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 বাদ"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "ঘৰ-সম্পত্তিৰ পৰা আয় হিচাপে কৰযোগ্য: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "কৰ বৰ্ষ $2ত $1 পোৱা গ'ল, $3 বাদ দি (ধাৰা 23(3))। অতিৰিক্ত কৰ: নতুন ব্যৱস্থাত $4, পুৰণি ব্যৱস্থাত $5।"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "এই ভাড়াৰ সৈতে, বছৰটোৰ আপোনাৰ কৰ নতুন ব্যৱস্থাত $1 কম।"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "এই ভাড়াৰ সৈতে, বছৰটোৰ আপোনাৰ কৰ পুৰণি ব্যৱস্থাত $1 কম।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "আয়কৰ আইন, 2025ৰ ধাৰা 23এ এই পৰিমাণৰ ওপৰত যি কৰ বৰ্ষত পালে সেই বছৰতে কৰ লগায়, ঘৰ-সম্পত্তিৰ পৰা আয় হিচাপে, পোনপটীয়া $1 কৰ্তনৰ পিছত।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "আয়কৰ আইন, 2025ৰ ধাৰা 23এ এই পৰিমাণৰ ওপৰত যি কৰ বৰ্ষত পালে সেই বছৰতে কৰ লগায়, ঘৰ-সম্পত্তিৰ পৰা আয় হিচাপে, পোনপটীয়া $1 কৰ্তনৰ পিছত। 2026-27ৰ আগৰ কৰ বৰ্ষৰ বাবে একেই নিয়ম আয়কৰ আইন, 1961ৰ ধাৰা 25Aত আছে।"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "কৰ বৰ্ষ $1ৰ আপোনাৰ আয়ত যোগ কৰা হ'ল"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "ইয়াৰ সৈতে কৰ $1, অবিহনে $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "পলমকৈ পোৱা ভাড়া $1, কৰ বৰ্ষ $2: $4 বাদ দি $3ৰ ওপৰত কৰ। অতিৰিক্ত কৰ $5 (নতুন ব্যৱস্থা), $6 (পুৰণি ব্যৱস্থা)।"),
]
