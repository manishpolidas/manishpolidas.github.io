"""Bengali page bn/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.bn.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA ক্যালকুলেটর",
    title=f"HRA ক্যালকুলেটর বাংলায়, {Y} | {C.SITE_NAME}",
    desc="বাড়িভাড়া ভাতার (HRA) করমুক্ত অংশ বের করুন: তিনটি সীমার মধ্যে যেটা সবচেয়ে কম, আর পুরনো ও নতুন ব্যবস্থায় তার প্রভাব।",
    blurb="বাড়িভাড়া ভাতার (HRA) করমুক্ত অংশ, আর তাতে কত কর বাঁচে।",
    h1="HRA ক্যালকুলেটর",
    lede="মূল বেতন, HRA আর ভাড়া লিখুন, আর দেখুন আপনার বাড়িভাড়া ভাতার কতটা করমুক্ত, আর পুরনো ব্যবস্থায় এতে কত কর বাঁচে।",
    small="ধরে নেওয়া হয়েছে বেতন, HRA আর ভাড়া আপনার দেওয়া মাসগুলিতে সমানভাবে ভাগ করা, আর আপনি বাসিন্দা। " + SHORT,
    secs=[("তিনটি সীমা", [
        "করমুক্ত HRA এই তিনটির মধ্যে সবচেয়ে কমটা: আপনার পাওয়া HRA; ভাড়া বাদ মূল বেতন আর DA-র 10%; আর মূল বেতন আর DA-র 50% (মুম্বই, দিল্লি, কলকাতা, চেন্নাই, বেঙ্গালুরু, হায়দরাবাদ, পুনে, আমেদাবাদে) বা 40% (অন্য জায়গায়)।",
        "HRA-র এই ছাড় শুধু পুরনো ব্যবস্থায় পাওয়া যায়।",
        "বছরে ভাড়া ₹1 লাখের বেশি হলে নিয়োগকর্তাকে বাড়িওয়ালার PAN দিতে হয়।",
        "ভাড়ার চুক্তি (rent agreement) আর ভাড়ার রসিদ বা ব্যাংকের রেকর্ড যত্ন করে রাখুন।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "পুরনো আর নতুন ব্যবস্থার তুলনা করুন",
    "Needs your gross salary":
        "আপনার মোট বেতন লাগবে",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, বদলানো বা বছরের কিছু অংশের ভাড়া, আর বাড়িওয়ালা কে, প্রমাণের তালিকার জন্য",
})
