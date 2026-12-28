"""Bengali page bn/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.bn.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="আয়কর ক্যালকুলেটর",
    title=f"আয়কর ক্যালকুলেটর বাংলায়, {Y} | {C.SITE_NAME}",
    desc="বেতন আর অন্য আয় লিখুন: পুরনো আর নতুন, দুই ব্যবস্থাতেই আপনার কর, কোনটা সস্তা আর TDS-এর পরে কত দেওয়া বাকি।",
    blurb="সব রকম আয় থেকে দুই ব্যবস্থায় আপনার কর, আর এখনও কত দেওয়া বাকি।",
    h1="আয়কর ক্যালকুলেটর",
    lede="আপনার বেতন আর বাকি আয় লিখুন, আর বছরের কর নতুন ও পুরনো ব্যবস্থায় পাশাপাশি দেখুন: কোনটা সস্তা, কেন, আর TDS-এর পরে এখনও কত দেওয়া বাকি। 2023-24 থেকে 2026-27 পর্যন্ত।",
    small="একজন ব্যক্তির জন্য, পুরো বছরের অঙ্কসহ। মূলধনী লাভ এ বছরের লোকসানের পরের। দেরিতে জমার সুদ, এগিয়ে আনা লোকসান আর কৃষি আয় ধরা হয়নি। " + SHORT,
    secs=[("এটি কীভাবে কাজ করে", [
        "আপনার লেখা অঙ্ক থেকে দুই ব্যবস্থায় আলাদা আলাদা কর বের হয়, আর যেটায় কম সেটা সবার ওপরে দেখায়।",
        "নতুন ব্যবস্থায় ₹75,000 স্ট্যান্ডার্ড ডিডাকশন আর ₹12 লাখ পর্যন্ত করযোগ্য আয়ে রিবেট (rebate) পাওয়া যায়; HRA আর 80C-র মতো বেশিরভাগ ছাড় পাওয়া যায় না।",
        "পুরনো ব্যবস্থায় HRA, 80C, 80D আর গৃহঋণের সুদের মতো ছাড় পাওয়া যায়।",
        "নীচের হিসাবে প্রতিটি ধাপ দেখা যায়, যাতে আপনি নিজের Form 16-এর সঙ্গে মিলিয়ে নিতে পারেন।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "নিয়োগকর্তা 12 মাসে ভাগ করলে, মাসে প্রায় এতটা TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "নিয়োগকর্তা 12 মাসে ভাগ করলে, মাসে প্রায় এতটা TDS (আর আপনি তাঁকে জানিয়েছেন যে পুরনো ব্যবস্থা চান)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "আপনার বয়স 60 বা তার বেশি, আপনি অনাবাসী, বা অন্য বছর চাইলে খুলুন",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "আপনার শেয়ার বিক্রি থেকে হিসাব করুন",
    "Use this in the income tax calculator":
        "এটা আয়কর ক্যালকুলেটরে ব্যবহার করুন",
    "Filled in from the other calculator.":
        "অন্য ক্যালকুলেটর থেকে বসানো হয়েছে।",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "এই ঘরে আগে থেকেই একটা অঙ্ক ছিল, তাই আমরা সেটা রেখে দিয়েছি। এই লাভ নিজে যোগ করুন:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 ফেরত পেতে $1-এর মধ্যে রিটার্ন জমা দিন।"),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "আর কিছু দেওয়ার নেই। $1-এর মধ্যে রিটার্ন জমা দিন।"),
]
