"""Assamese page as/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from ..ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="হাতত পোৱা দৰমহা",
    title=f"অসমীয়াত ইন-হেণ্ড দৰমহা কেলকুলেটৰ, {Y} | {C.SITE_NAME}",
    desc="বছৰেকীয়া CTC দিয়ক আৰু চাওক PF, বৃত্তি কৰ আৰু আয়কৰ কটাৰ পিছত প্ৰতি মাহে বেংক একাউণ্টত কিমান আহিব, দুয়োটা কৰ ব্যৱস্থাত।",
    blurb="বছৰেকীয়া CTC ৰ পৰা প্ৰতি মাহে হাতত পোৱা দৰমহা, দুয়োটা কৰ ব্যৱস্থাত।",
    h1="ইন-হেণ্ড দৰমহা কেলকুলেটৰ",
    lede="আপোনাৰ বছৰেকীয়া CTC দিয়ক, আৰু চাওক PF, বৃত্তি কৰ আৰু আয়কৰ কটাৰ পিছত প্ৰতি মাহে আপোনাৰ বেংক একাউণ্টত কিমান আহিব, নতুন আৰু পুৰণি দুয়োটা ব্যৱস্থাত।",
    small="আপোনাৰ কৰ বছৰৰ কৰ 12 মাহত সমানকৈ ভাগ কৰি উলিওৱা হৈছে, কেৱল নিৰ্দিষ্ট দৰমহাত। ধৰি লোৱা হৈছে যে আপুনি নিবাসী, 60 ৰ তলৰ বয়সৰ, আৰু এই চাকৰিৰ বাহিৰে কোনো আয় নাই। " + SHORT,
    secs=[("ই কেনেকৈ কাম কৰে", [
        "CTC হৈছে কোম্পানীয়ে বছৰটোত আপোনাৰ বাবে কৰা মুঠ খৰচ। ইয়াত নিয়োগকৰ্তাৰ PF আৰু গ্ৰেচুইটিও থাকিব পাৰে, যিবোৰ আপোনাৰ হাতলৈ নাহে।",
        "নিৰ্দিষ্ট দৰমহাৰ পৰা আপোনাৰ নিজৰ PF, বৃত্তি কৰ আৰু আয়কৰ (TDS) কটা হয়, আৰু যি বাকী থাকে সেয়াই মাহৰ ইন-হেণ্ড দৰমহা।",
        "পৰিৱৰ্তনশীল দৰমহা (বোনাচ, ইনচেণ্টিভ) মাহেকীয়া সংখ্যাত ধৰা নহয়; সেয়া পালে ওপৰঞ্চি হিচাপে আহে।",
        "শেষ কথা আপোনাৰ দৰমহাৰ স্লিপ (payslip) ৰ: নিয়োগকৰ্তাই কিছুমান মাহত বেছি TDS কাটিব পাৰে।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "পৰিৱৰ্তনশীল দৰমহা, মূল দৰমহা, PF, ভাড়া বা পুৰণি ব্যৱস্থা। ইয়াৰ কোনোবা প্ৰযোজ্য হ’লে খোলক",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "মোৰ দৰমহাৰ স্লিপৰ (payslip) সৈতে মিলাওক",
})
