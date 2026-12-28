"""Bengali page bn/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.bn.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="হাতে পাওয়া বেতন",
    title=f"ইন-হ্যান্ড স্যালারি ক্যালকুলেটর বাংলায়, {Y} | {C.SITE_NAME}",
    desc="বার্ষিক CTC লিখুন আর দেখুন PF, বৃত্তিকর আর আয়কর কাটার পরে প্রতি মাসে ব্যাংক অ্যাকাউন্টে কত আসবে, দুই কর ব্যবস্থাতেই।",
    blurb="বার্ষিক CTC থেকে প্রতি মাসে হাতে পাওয়া বেতন, দুই কর ব্যবস্থাতেই।",
    h1="ইন-হ্যান্ড স্যালারি ক্যালকুলেটর",
    lede="আপনার বার্ষিক CTC লিখুন, আর দেখুন PF, বৃত্তিকর আর আয়কর কাটার পরে প্রতি মাসে আপনার ব্যাংক অ্যাকাউন্টে কত আসবে, নতুন আর পুরনো, দুই ব্যবস্থাতেই।",
    small="আপনার কর বছরের করকে 12 মাসে সমান ভাগ করে বের করা হয়েছে, শুধু নির্দিষ্ট বেতনের ওপর। ধরে নেওয়া হয়েছে আপনি বাসিন্দা, 60-এর কম বয়সী, আর এই চাকরি ছাড়া কোনো আয় নেই। " + SHORT,
    secs=[("এটি কীভাবে কাজ করে", [
        "CTC হল সেই মোট টাকা যা কোম্পানি বছরে আপনার পেছনে খরচ করে। এতে নিয়োগকর্তার PF আর গ্র্যাচুইটিও থাকতে পারে, যা আপনার হাতে আসে না।",
        "নির্দিষ্ট বেতন থেকে আপনার নিজের PF, বৃত্তিকর আর আয়কর (TDS) কাটা যায়, আর যা থাকে তা মাসের ইন-হ্যান্ড বেতন।",
        "পরিবর্তনশীল বেতন (বোনাস, ইনসেনটিভ) মাসের অঙ্কে ধরা হয় না; পেলে সেটা ওপরে আসে।",
        "শেষ কথা আপনার বেতনের স্লিপের (payslip): নিয়োগকর্তা কিছু মাসে বেশি TDS কাটতে পারেন।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "পরিবর্তনশীল বেতন, মূল বেতন, PF, ভাড়া বা পুরনো ব্যবস্থা। এর কোনোটা খাটলে খুলুন",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "আমার বেতনের স্লিপের (payslip) সঙ্গে মেলান",
})
