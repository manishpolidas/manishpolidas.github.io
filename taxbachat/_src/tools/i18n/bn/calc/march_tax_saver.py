"""Bengali page bn/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.bn.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 মার্চের আগে কর সাশ্রয়",
    title=f"31 মার্চের আগে 80C আর কর সাশ্রয়, বাংলায় | {C.SITE_NAME}",
    desc="দেখুন 80C, 80D আর NPS-এ এখনও কতটা জায়গা বাকি, না ভরলে কত কর যায়, আর ভরাটা পুরনো ব্যবস্থায় লাভজনক কি না।",
    blurb="80C, 80D আর NPS-এ বাকি জায়গা, আর না ভরলে করের ক্ষতি।",
    h1="31 মার্চের আগে কর সাশ্রয় (80C সহ)",
    lede=f"কর বছর {Y} -এর জন্য যা আগেই বিনিয়োগ করেছেন তা লিখুন। এই পাতা প্রতিটি সীমায় বাকি জায়গা, প্রতিটি ফাঁক থেকে করের ক্ষতি, আর এগুলি ভরলে পুরনো ব্যবস্থা সত্যিই লাভজনক হয় কি না তা দেখায়।",
    small=f"বেতনের আয় থাকা বাসিন্দা ব্যক্তির জন্য, কর বছর {Y}। গোনা হয় আপনার ডিভাইসের তারিখ থেকে। " + SHORT,
    secs=[("মনে রাখুন", [
        "80C-র সীমা ₹1.5 লাখ আর তাতে EPF, PPF, ELSS, জীবনবিমা, সন্তানের টিউশন ফি আর গৃহঋণের আসল ধরা হয়। 80D আর NPS-এর জায়গা আলাদা।",
        "এই সব ছাড় শুধু পুরনো ব্যবস্থায় পাওয়া যায়। নতুন ব্যবস্থা সস্তা হলে শুধু কর বাঁচাতে বিনিয়োগ করে লাভ নেই।",
        "শুধু করের জন্য এমন বিনিয়োগ করবেন না যার লক-ইন আপনি সামলাতে পারবেন না।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, গৃহঋণ, স্বাস্থ্য প্রিমিয়াম, NPS, বয়স। এর যে কোনোটা উত্তর বদলাতে পারে",
})
