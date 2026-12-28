"""Assamese page as/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from ..ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="আয়কৰ কেলকুলেটৰ",
    title=f"অসমীয়াত আয়কৰ কেলকুলেটৰ, {Y} | {C.SITE_NAME}",
    desc="দৰমহা আৰু অন্য আয় দিয়ক: পুৰণি আৰু নতুন দুয়োটা ব্যৱস্থাত আপোনাৰ কৰ, কোনটো সস্তা আৰু TDS ৰ পিছত কিমান দিবলৈ বাকী।",
    blurb="সকলো ধৰণৰ আয়ৰ পৰা দুয়োটা ব্যৱস্থাত আপোনাৰ কৰ, আৰু এতিয়াও কিমান দিবলৈ বাকী।",
    h1="আয়কৰ কেলকুলেটৰ",
    lede="আপোনাৰ দৰমহা আৰু অন্য আয় দিয়ক, আৰু বছৰটোৰ কৰ নতুন আৰু পুৰণি ব্যৱস্থাত কাষে কাষে চাওক: কোনটো সস্তা, কিয়, আৰু TDS ৰ পিছত এতিয়াও কিমান দিবলৈ বাকী। 2023-24 ৰ পৰা 2026-27 লৈকে।",
    small="এজন ব্যক্তিৰ বাবে, গোটেই বছৰৰ সংখ্যাৰে। মূলধনী লাভ এই বছৰৰ লোকচান কটাৰ পিছৰ। পলমকৈ দিয়াৰ সুত, আগবঢ়াই নিয়া লোকচান আৰু কৃষিৰ আয় ধৰা হোৱা নাই। " + SHORT,
    secs=[("ই কেনেকৈ কাম কৰে", [
        "আপুনি দিয়া সংখ্যাৰ পৰা দুয়োটা ব্যৱস্থাত কৰ সুকীয়াকৈ উলিওৱা হয়, আৰু যিটোত কম সেইটো আটাইতকৈ ওপৰত দেখা যায়।",
        "নতুন ব্যৱস্থাত ₹75,000 মানক কৰ্তন আৰু ₹12 লাখলৈকে কৰযোগ্য আয়ত ৰেহাই (rebate) পোৱা যায়; HRA আৰু 80C ৰ দৰে বেছিভাগ কৰ্তন পোৱা নাযায়।",
        "পুৰণি ব্যৱস্থাত HRA, 80C, 80D আৰু গৃহ ঋণৰ সুতৰ দৰে কৰ্তন পোৱা যায়।",
        "তলৰ হিচাপত প্ৰতিটো খোজ দেখা যায়, যাতে আপুনি আপোনাৰ Form 16 ৰ সৈতে মিলাব পাৰে।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "নিয়োগকৰ্তাই 12 মাহত ভাগ কৰিলে, প্ৰতি মাহে প্ৰায় ইমান TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "নিয়োগকৰ্তাই 12 মাহত ভাগ কৰিলে, প্ৰতি মাহে প্ৰায় ইমান TDS (আৰু আপুনি তেওঁক পুৰণি ব্যৱস্থা বিচাৰে বুলি জনাইছে)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "আপোনাৰ বয়স 60 বা তাতকৈ বেছি, আপুনি অনিবাসী, বা আন বছৰ লাগিলে খোলক",
})
