"""Bengali page bn/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.bn.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="অগ্রিম কর ক্যালকুলেটর",
    title=f"অগ্রিম কর ক্যালকুলেটর বাংলায়, {Y} | {C.SITE_NAME}",
    desc="বছরের কর লিখুন আর দেখুন অগ্রিম করের (advance tax) প্রতিটি কিস্তি কবে আর কত দিতে হবে, আর দেরি হলে 234C-এর সুদ কত হবে।",
    blurb="অগ্রিম করের প্রতিটি কিস্তি, তার তারিখ আর দেরি হলে সুদ।",
    h1="অগ্রিম কর ক্যালকুলেটর",
    lede="বছরের নিজের কর লিখুন, বা আয় থেকে হিসাব করুন, আর দেখুন অগ্রিম করের প্রতিটি কিস্তি কবে আর কত দিতে হবে, এখন পর্যন্ত কত দেওয়া হয়েছে, আর দেরি হলে সুদ কত হবে।",
    small="ধরে নেওয়া হয়েছে যে বছরের করের আপনার আন্দাজ ঠিক; আয় বদলালে আবার হিসাব করুন আর পরের কিস্তি বদলে নিন। " + SHORT,
    secs=[("কিস্তি আর তারিখ", [
        "TDS আর TCS-এর পরে যাঁদের বছরের কর ₹10,000 বা তার বেশি হয়, তাঁদের অগ্রিম কর দিতে হয়।",
        "কিস্তিগুলি 15 জুন (15%), 15 সেপ্টেম্বর (45%), 15 ডিসেম্বর (75%) আর 15 মার্চ (100%) পর্যন্ত।",
        "60 বছর বা তার বেশি বয়সের যে বাসিন্দাদের কোনো ব্যবসার আয় নেই, তাঁদের অগ্রিম কর দিতে হয় না।",
        "আনুমানিক (presumptive) আয় যাঁদের, তাঁরা পুরো অগ্রিম কর 15 মার্চের মধ্যে একবারে দিতে পারেন।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "আয়করের ই-ফাইলিং পোর্টালে ই-পে ট্যাক্স (e-Pay Tax) খুলুন।",
    "Pay, then keep the challan: you enter it in your return.":
        "টাকা দিন, তারপর চালান রেখে দিন: রিটার্নে সেটা লিখতে হবে।",
    "300, self-assessment tax":
        "300, সেলফ-অ্যাসেসমেন্ট কর (self-assessment tax)",
    "100, advance tax":
        "100, অগ্রিম কর (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 কীভাবে দেবেন"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "চালান ITNS 280N, কর বছর $1 আর মাইনর হেড (minor head) $2 বাছুন।"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "চালান ITNS 280N, কর বছর $1 আর মাইনর হেড (minor head) $2 বাছুন। সুদ $3 যোগ করুন: মোট $4।"),
]
