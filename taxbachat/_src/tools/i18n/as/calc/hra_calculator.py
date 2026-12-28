"""Assamese page as/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from ..ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA কেলকুলেটৰ",
    title=f"অসমীয়াত HRA কেলকুলেটৰ, {Y} | {C.SITE_NAME}",
    desc="ঘৰ ভাড়া ভাট্টা (HRA) ৰ কৰমুক্ত অংশ উলিয়াওক: তিনিটা সীমাৰ ভিতৰত যিটো আটাইতকৈ কম, আৰু পুৰণি আৰু নতুন ব্যৱস্থাত তাৰ প্ৰভাৱ।",
    blurb="ঘৰ ভাড়া ভাট্টা (HRA) ৰ কৰমুক্ত অংশ, আৰু তাৰ বাবে কিমান কৰ বাচে।",
    h1="HRA কেলকুলেটৰ",
    lede="মূল দৰমহা, HRA আৰু ভাড়া দিয়ক, আৰু চাওক আপোনাৰ ঘৰ ভাড়া ভাট্টাৰ কিমান অংশ কৰমুক্ত, আৰু পুৰণি ব্যৱস্থাত ইয়াৰ বাবে কিমান কৰ বাচে।",
    small="ধৰি লোৱা হৈছে যে দৰমহা, HRA আৰু ভাড়া আপুনি দিয়া মাহবোৰত সমানকৈ ভাগ হৈছে, আৰু আপুনি নিবাসী। " + SHORT,
    secs=[("তিনিটা সীমা", [
        "কৰমুক্ত HRA এই তিনিওটাৰ ভিতৰত আটাইতকৈ কম: আপুনি পোৱা HRA; ভাড়াৰ পৰা মূল দৰমহা আৰু DA ৰ 10% বাদ; আৰু মূল দৰমহা আৰু DA ৰ 50% (মুম্বাই, দিল্লী, কলকাতা, চেন্নাই, বেংগালুৰু, হায়দৰাবাদ, পুনে, আহমেদাবাদত) বা 40% (আন ঠাইত)।",
        "HRA ৰ এই ৰেহাই কেৱল পুৰণি ব্যৱস্থাতহে পোৱা যায়।",
        "বছৰত ₹1 লাখতকৈ বেছি ভাড়া হ’লে নিয়োগকৰ্তাক ঘৰৰ গৰাকীৰ PAN দিব লাগে।",
        "ভাড়াৰ চুক্তি (rent agreement) আৰু ভাড়াৰ ৰচিদ বা বেংকৰ ৰেকৰ্ড সাঁচি ৰাখক।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "পুৰণি আৰু নতুন ব্যৱস্থা তুলনা কৰক",
    "Needs your gross salary":
        "আপোনাৰ মুঠ দৰমহা লাগিব",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, সলনি হোৱা বা বছৰৰ কিছু অংশৰ ভাড়া, আৰু ঘৰৰ মালিক কোন, প্ৰমাণৰ তালিকাৰ বাবে",
})
