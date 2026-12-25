"""Bengali page bn/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="বকেয়া ভাড়ায় কর".format(P=_P, K=_K),
    title="বকেয়া ভাড়ায় কর ক্যালকুলেটর (ধারা 23, পুরনো 25A), বাংলায়".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="ভাড়াটের কাছ থেকে পুরনো বকেয়া বা অনাদায়ী ভাড়া ফেরত পেয়েছেন? {P} সরাসরি ছাড়ের পরে করযোগ্য {K} অংশ আর দুই ব্যবস্থায় বাড়তি কর দেখুন।".format(P=_P, K=_K),
    blurb="পুরনো বকেয়া বা অনাদায়ী ভাড়া ফেরত পেলেন? {P} বাদ দিয়ে করযোগ্য অংশ আর প্রতিটি ব্যবস্থায় বাড়তি কর দেখুন।".format(P=_P, K=_K),
    h1="বকেয়া ভাড়ায় কর ক্যালকুলেটর".format(P=_P, K=_K),
    lede="যে বাড়িওয়ালারা পুরনো ভাড়া দেরিতে পান তাঁদের জন্য: ভাড়া বাড়ার বা বিবাদের পরের বকেয়া, অথবা যে ভাড়া অনাদায়ী ধরে বাদ দিয়েছিলেন আর পরে আদায় হয়েছে। অঙ্ক আর আপনার অন্য আয় দিন, দেখুন কতটায় কর বসবে আর প্রতিটি ব্যবস্থায় কত বাড়তি কর হবে।".format(P=_P, K=_K),
    small="যে কর বছরে টাকা পেয়েছেন সেই বছরেই এর ওপর কর বসে, বাড়ির সম্পত্তি থেকে আয় হিসেবে, {P} সরাসরি ছাড়ের পরে (ধারা 23)। বাড়তি কর হল এই অঙ্ক সহ আর বাদে আপনার করের তফাত, রিবেট, সারচার্জ আর সেস ধরে।".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("হিসাব কীভাবে হয়", [
            "বকেয়া ভাড়া, বা পরে আদায় হওয়া অনাদায়ী ভাড়া, সেই কর বছরের আয় যে বছরে টাকা পেয়েছেন, যে বছরের ভাড়া সেই বছরের নয় (আয়কর আইন, 2025-এর ধারা 23(1), পুরনো 25A)।".format(P=_P, K=_K),
            "কোনো বিল ছাড়াই {P} বাদ যায় (ধারা 23(3)); এ ছাড়া আর কিছু বাদ যায় না, ঋণের সুদ বা পৌরকর কোনোটাই নয়। বাকি {K}-এর ওপর আপনার স্ল্যাব হারে কর বসে।".format(P=_P, K=_K),
            "সম্পত্তি আর আপনার না থাকলেও কর আপনারই (ধারা 23(2))। নতুন ব্যবস্থাতেও {P} ছাড় মেলে: ধারা 202(2) এটি সরায় না।".format(P=_P, K=_K),
        ]),
        ("যা দেখে নেবেন", [
            "না-পাওয়া ভাড়া সেই বছরের আয় থেকে তখনই বাদ থাকে যখন আয়কর নিয়ম, 2026-এর নিয়ম 21-এর শর্ত পূরণ হয়: ভাড়াটে সত্যিকারের, ভাড়াটে চলে গেছেন বা তাঁকে সরানোর পদক্ষেপ নেওয়া হয়েছে, আর আদায়ের জন্য আইনি পদক্ষেপ নেওয়া হয়েছে বা তা নিষ্ফল। যে ভাড়ায় তখন কর হয়ে গেছে, তা আবার গুনবেন না।".format(P=_P, K=_K),
            "অঙ্কটি রিটার্নের Schedule HP-তে দেখান, আর ভাড়াটের টাকা দেওয়ার রেকর্ড এবং আদালত বা মীমাংসার কাগজ রাখুন।".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "দেরিতে পাওয়া ভাড়া",
    "Arrears of rent received":
        "পাওয়া বকেয়া ভাড়া",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "আগের সময়ের ভাড়া যা ভাড়াটে দেরিতে দিয়েছেন, যেমন ভাড়া বাড়ার পরের বকেয়া",
    "Unpaid rent recovered":
        "আদায় হওয়া অনাদায়ী ভাড়া",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "যে ভাড়া আগের কোনো বছরের আয় থেকে অনাদায়ী ধরে বাদ দিয়েছিলেন আর এখন ফেরত পেয়েছেন",
    "Do you still own the property?":
        "সম্পত্তিটি কি এখনও আপনার?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "বিক্রি করেছেন বা উপহার দিয়েছেন? তবুও এই অঙ্কে কর আপনারই।",
    "Tax on rent received late":
        "দেরিতে পাওয়া ভাড়ায় কর",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "কর দেখতে পাওয়া বকেয়া বা অনাদায়ী ভাড়ার অঙ্ক দিন।",
    "Tax on this year’s rent":
        "এই বছরের ভাড়ায় কর",
    "With this rent, your tax for the year is the same in both regimes.":
        "এই ভাড়া ধরে বছরের কর দুই ব্যবস্থাতেই সমান।",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "সম্পত্তি আর আপনার নয়, তবুও এই অঙ্ক আপনারই আয় (ধারা 23(2))।",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "এই অঙ্ক থেকে আর কিছু বাদ যায় না: ঋণের সুদ বা পৌরকর কোনোটাই নয়।",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "অনাদায়ী ভাড়া এখানে তখনই ধরুন যদি নিয়ম 21 অনুযায়ী আগের কোনো বছরের আয় থেকে বাদ রাখা হয়ে থাকে। তখন কর হয়ে থাকলে আবার গুনবেন না।",
    "Received":
        "পাওয়া গেছে",
    "Arrears and unpaid rent recovered":
        "বকেয়া আর আদায় হওয়া অনাদায়ী ভাড়া",
    "Section 23(3), no bills needed":
        "ধারা 23(3), বিল লাগে না",
    "Taxed as income from house property":
        "বাড়ির সম্পত্তি থেকে আয় হিসেবে করযোগ্য",
    "Extra tax, new regime":
        "বাড়তি কর, নতুন ব্যবস্থা",
    "Extra tax, old regime":
        "বাড়তি কর, পুরনো ব্যবস্থা",
    "Without this rent":
        "এই ভাড়া বাদে",
    "With this rent":
        "এই ভাড়া সহ",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 বাদ"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "বাড়ির সম্পত্তি থেকে আয় হিসেবে করযোগ্য: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "কর বছর $2-এ $1 পাওয়া গেছে, $3 বাদ (ধারা 23(3))। বাড়তি কর: নতুন ব্যবস্থায় $4, পুরনো ব্যবস্থায় $5।"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "এই ভাড়া ধরে বছরের কর নতুন ব্যবস্থায় $1 কম।"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "এই ভাড়া ধরে বছরের কর পুরনো ব্যবস্থায় $1 কম।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "আয়কর আইন, 2025-এর ধারা 23 অনুযায়ী এই অঙ্কে কর বসে যে কর বছরে পেয়েছেন সেই বছরে, বাড়ির সম্পত্তি থেকে আয় হিসেবে, $1 সরাসরি ছাড়ের পরে।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "আয়কর আইন, 2025-এর ধারা 23 অনুযায়ী এই অঙ্কে কর বসে যে কর বছরে পেয়েছেন সেই বছরে, বাড়ির সম্পত্তি থেকে আয় হিসেবে, $1 সরাসরি ছাড়ের পরে। 2026-27-এর আগের কর বছরের জন্য একই নিয়ম আয়কর আইন, 1961-এর ধারা 25A-তে।"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "কর বছর $1-এর আয়ে যোগ হয়েছে"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "এটি সহ কর $1, বাদে $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "দেরিতে পাওয়া ভাড়া $1, কর বছর $2: $4 বাদ দিয়ে $3-এ কর। বাড়তি কর $5 (নতুন ব্যবস্থা), $6 (পুরনো ব্যবস্থা)।"),
]
