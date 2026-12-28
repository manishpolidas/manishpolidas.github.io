"""Assamese page as/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from ..ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="অগ্ৰিম কৰ কেলকুলেটৰ",
    title=f"অসমীয়াত অগ্ৰিম কৰ কেলকুলেটৰ, {Y} | {C.SITE_NAME}",
    desc="বছৰটোৰ কৰ দিয়ক আৰু চাওক অগ্ৰিম কৰ (advance tax) ৰ প্ৰতিটো কিস্তি কেতিয়া আৰু কিমান দিব লাগে, আৰু পলম হ’লে 234C ৰ সুত কিমান হ’ব।",
    blurb="অগ্ৰিম কৰৰ প্ৰতিটো কিস্তি, তাৰ তাৰিখ আৰু পলম হ’লে সুত।",
    h1="অগ্ৰিম কৰ কেলকুলেটৰ",
    lede="বছৰটোৰ আপোনাৰ কৰ দিয়ক, বা আয়ৰ পৰা উলিয়াওক, আৰু চাওক অগ্ৰিম কৰৰ প্ৰতিটো কিস্তি কেতিয়া আৰু কিমান দিব লাগে, এতিয়ালৈকে কিমান দিয়া হৈছে, আৰু পলম হ’লে সুত কিমান হ’ব।",
    small="ধৰি লোৱা হৈছে যে বছৰটোৰ কৰৰ আপোনাৰ অনুমান শুদ্ধ; আয় সলনি হ’লে আকৌ উলিয়াওক আৰু পিছৰ কিস্তি সলনি কৰক। " + SHORT,
    secs=[("কিস্তি আৰু তাৰিখ", [
        "TDS আৰু TCS ৰ পিছত যাৰ বছৰটোৰ কৰ ₹10,000 বা তাতকৈ বেছি হয়, তেওঁলোকে অগ্ৰিম কৰ দিব লাগে।",
        "কিস্তিবোৰ 15 জুন (15%), 15 ছেপ্তেম্বৰ (45%), 15 ডিচেম্বৰ (75%) আৰু 15 মাৰ্চ (100%) লৈকে।",
        "ব্যৱসায়িক আয় নথকা 60 বা তাতকৈ বেছি বয়সৰ নিবাসীয়ে অগ্ৰিম কৰ দিব নালাগে।",
        "আনুমানিক (presumptive) আয় থকাসকলে সম্পূৰ্ণ অগ্ৰিম কৰ 15 মাৰ্চৰ ভিতৰত এবাৰতে দিব পাৰে।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "আয়কৰৰ ই-ফাইলিং প’ৰ্টেলত ই-পে টেক্স (e-Pay Tax) খোলক।",
    "Pay, then keep the challan: you enter it in your return.":
        "দিয়ক, তাৰ পিছত চালান সাঁচি ৰাখক: ৰিটাৰ্ণত সেইটো দিব লাগিব।",
    "300, self-assessment tax":
        "300, স্ব-মূল্যায়ন কৰ (self-assessment tax)",
    "100, advance tax":
        "100, অগ্ৰিম কৰ (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 কেনেকৈ দিব"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "চালান ITNS 280N, কৰ বৰ্ষ $1 আৰু মাইনৰ হেড (minor head) $2 বাছক।"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "চালান ITNS 280N, কৰ বৰ্ষ $1 আৰু মাইনৰ হেড (minor head) $2 বাছক। সুত $3 যোগ কৰক: মুঠ $4।"),
]
