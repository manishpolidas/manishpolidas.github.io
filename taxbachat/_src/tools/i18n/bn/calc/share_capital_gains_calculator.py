"""Bengali page bn/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>উত্তরাধিকার বা উপহার।</b> আপনার খরচ সেটাই যা আগের মালিক দিয়েছিলেন, আর তাঁর রাখার সময় আপনার বলে ধরা হয় "
           "(আয়কর আইন, 2025, ধারা 73(1), সারণি ক্রম 1; ধারা 2(101)(c) আর 90(9)-(10); পুরনো ধারা 49(1) আর 2(42A))। "
           "31 জানুয়ারি 2018-এর নিয়ম আগের মালিকের কেনার তারিখ থেকে খাটে।")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on bn/<slug>/ only advance-tax-calculator has a Bengali page, so the other two go up a level.
_NEXT_HI = ("<b>এরপর কী করবেন:</b> <a href=\"../advance-tax-calculator/\">লাভে অগ্রিম কর লাগতে পারে</a> · "
            "<a hreflang=\"en-IN\" href=\"../../which-itr-form/\">কোন ITR ফর্ম? (স্বল্পমেয়াদি লাভ, বা ₹1.25 লাখের বেশি দীর্ঘমেয়াদি লাভ থাকলে সাধারণত ITR-2)</a> · "
            "<a hreflang=\"en-IN\" href=\"../../capital-gains-statement-analyser/\">ব্রোকারের স্টেটমেন্ট আছে?</a>")

PAGE = dict(
    name="শেয়ারের মূলধনী লাভ (capital gains) ক্যালকুলেটর",
    title=f"শেয়ারের মূলধনী লাভ ক্যালকুলেটর: STCG, LTCG, ₹1.25 লাখের ছাড়, বাংলায়, {Y} | {C.SITE_NAME}",
    desc="বিক্রি করা শেয়ার লিখুন: প্রতিটি বিক্রিতে লাভ বা লোকসান, স্বল্পমেয়াদি বা দীর্ঘমেয়াদি, ₹1.25 লাখের করমুক্ত সীমা, 2018-এর খরচের নিয়ম "
         "আর আপনার অন্য আয়ের ওপর লাগা কর।",
    blurb="বিক্রি করা শেয়ারে লাভ বা লোকসান, স্বল্পমেয়াদি বা দীর্ঘমেয়াদি, ₹1.25 লাখের ছাড় আর কর।",
    h1="শেয়ারের মূলধনী লাভ (capital gains) ক্যালকুলেটর",
    lede="আপনার বিক্রি করা শেয়ার লিখুন: কবে কিনেছেন আর কবে বেচেছেন, কতগুলি, আর দুটো দাম। আপনি পাবেন প্রতিটি বিক্রিতে লাভ বা লোকসান, সেটা স্বল্পমেয়াদি না "
         "দীর্ঘমেয়াদি, তার কতটা করমুক্ত, আর আপনার অন্য আয়ের ওপর তাতে কত কর লাগে।",
    small="ধরে নেওয়া হয়েছে শেয়ারগুলি ভারতীয় এক্সচেঞ্জে STT দিয়ে বিক্রি হয়েছে, আপনি সেগুলি বিনিয়োগকারী হিসেবে রাখেন, ট্রেডার হিসেবে নয়, আর আপনার সব "
          "বিক্রি একই কর বছরে। হারগুলি 23 জুলাই 2024 থেকে হওয়া বিক্রির জন্য। " + SHORT,
    secs=[("শেয়ারে কর কীভাবে বের হয়", [
        "লাভ: বিক্রির টাকা, বাদ বিক্রির ব্রোকারেজ আর অন্য চার্জ, বাদ শেয়ারের খরচ (কেনার চার্জসহ)। STT বাদ যায় না।",
        "কত মাস রেখেছেন: তালিকাভুক্ত (listed) শেয়ার 12 মাসের বেশি রাখলে দীর্ঘমেয়াদি, অতালিকাভুক্ত (unlisted) 24 মাসের বেশি। "
        "মেয়াদের ঠিক শেষ দিনে বিক্রি এখনও স্বল্পমেয়াদি।",
        "2018-এর নিয়ম: 1 ফেব্রুয়ারি 2018-এর আগে কেনা তালিকাভুক্ত শেয়ারের খরচ ধরা হয় আপনার দেওয়া দাম আর (31 জানুয়ারি 2018-এর দাম ও বিক্রির দামের মধ্যে কমটা) "
        "—এই দুটোর মধ্যে যেটা বেশি।",
        "লোকসান সমন্বয়: স্বল্পমেয়াদি লোকসান যেকোনো লাভ থেকে বাদ যায়, দীর্ঘমেয়াদি লোকসান শুধু দীর্ঘমেয়াদি লাভ থেকে। বাকি লোকসান 8 বছর এগিয়ে যায়, যদি রিটার্ন সময়মতো জমা হয়।",
        "₹1.25 লাখের ছাড়: তালিকাভুক্ত শেয়ার আর ইক্যুইটি ফান্ডের দীর্ঘমেয়াদি লাভের প্রথম ₹1,25,000 প্রতি বছর করমুক্ত। এটা সারা বছরের সব বিক্রি আর ফান্ডের জন্য একটাই সীমা।",
        "কর: তালিকাভুক্ত শেয়ারের স্বল্পমেয়াদি লাভে 20%, দীর্ঘমেয়াদিতে 12.5%। অতালিকাভুক্ত শেয়ারের স্বল্পমেয়াদি লাভ আপনার আয়ের সঙ্গে যোগ হয়ে স্ল্যাব হারে। "
        "তারপর সারচার্জ (surcharge), এই লাভে 15%-এ সীমিত, আর 4% সেস (cess)।"]),
          ("মনে রাখুন", [
        "₹1.25 লাখ, 2018-এর নিয়ম আর সারচার্জের 15% সীমা পুরনো আর নতুন, দুই ব্যবস্থাতেই একই। নতুন ব্যবস্থায় 87A-র রিবেট (rebate) "
        "এই লাভের কর কমায় না।",
        "বাসিন্দার অন্য আয় মূল ছাড়ের সীমার কম হলে, বাকি অংশ আগে লাভ থেকে বাদ যায়।",
        "ডিম্যাট অ্যাকাউন্টের শেয়ার যে ক্রমে কেনা হয়েছিল সেই ক্রমেই বিক্রি হয়েছে ধরা হয় (আগে এলে আগে যায়)। কয়েক দিনে কিনে থাকলে প্রতিটি দফার আলাদা সারি লিখুন।",
        "উত্তরাধিকার বা উপহারে পাওয়া শেয়ার: আগের মালিকের খরচ আর তাঁর রাখার সময় আপনার বলে ধরা হয়।",
        "ইনট্রাডে আর F&O লেনদেন ব্যবসার আয়, মূলধনী লাভ নয়। 2026-27 থেকে কোম্পানির বাইব্যাকও (buyback) মূলধনী লাভ: সেটা বাইব্যাকের দামে বিক্রি হিসেবে লিখুন।"])])

W = {
    "Jan": "জানুয়ারি", "Feb": "ফেব্রুয়ারি", "Mar": "মার্চ", "Apr": "এপ্রিল", "Jun": "জুন", "Jul": "জুলাই", "Aug": "আগস্ট",
    "Sep": "সেপ্টেম্বর", "Oct": "অক্টোবর", "Nov": "নভেম্বর", "Dec": "ডিসেম্বর",
    "the purchase date": "কেনার তারিখ", "the sale date": "বিক্রির তারিখ", "the quantity": "সংখ্যা",
    "the buy price": "কেনার দাম", "the sell price": "বিক্রির দাম",
    "long-term, 12.5% over ₹1.25 lakh": "দীর্ঘমেয়াদি, ₹1.25 লাখের বেশিতে 12.5%", "short-term, 20%": "স্বল্পমেয়াদি, 20%",
    "long-term, 12.5%": "দীর্ঘমেয়াদি, 12.5%", "short-term, slab rate": "স্বল্পমেয়াদি, স্ল্যাব হার",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "শেয়ার কীভাবে পেয়েছেন",
    "Did you buy the shares you sold, or inherit them?": "বিক্রি করা শেয়ার আপনি কিনেছিলেন, না উত্তরাধিকারে পেয়েছেন?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>কিনেছিলাম</b>: আপনার কেনার তারিখ আর দাম লিখুন। <b>উত্তরাধিকার, উপহার বা উইলে পাওয়া</b>: আগের মালিকের কেনার তারিখ আর খরচ লিখুন, "
        "কারণ তাঁর রাখার সময় আর খরচ আপনার বলে ধরা হয়।",
    "Bought them": "কিনেছিলাম", "Inherited, or got by gift or will": "উত্তরাধিকার, উপহার বা উইলে পাওয়া",
    "Your sales": "আপনার বিক্রি", "Sale": "বিক্রি",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "বিক্রি করা প্রতিটি কেনার জন্য এক সারি। আলাদা দিনে কেনা শেয়ার বিক্রি করেছেন? প্রতিটি দিনের জন্য এক সারি যোগ করুন।",
    "Share name": "শেয়ারের নাম", "Optional, to tell the sales apart": "ঐচ্ছিক, বিক্রিটা আলাদা করে চেনার জন্য",
    "Kind of share": "শেয়ারের ধরন", "Listed share, bought and sold on an exchange": "তালিকাভুক্ত (listed) শেয়ার, এক্সচেঞ্জে কেনা আর বেচা",
    "Listed share, STT not paid when you bought it": "তালিকাভুক্ত শেয়ার, কেনার সময় STT দেওয়া হয়নি", "Unlisted share": "অতালিকাভুক্ত (unlisted) শেয়ার",
    "Bought on": "কেনার তারিখ", "Sold on": "বিক্রির তারিখ", "Quantity": "সংখ্যা", "Number of shares sold": "বিক্রি করা শেয়ারের সংখ্যা",
    "Buy price a share": "প্রতিটি শেয়ারের কেনার দাম", "₹, without charges. 0 for bonus shares.": "₹, চার্জ ছাড়া। বোনাস শেয়ারের জন্য 0।",
    "Sell price a share": "প্রতিটি শেয়ারের বিক্রির দাম", "₹, without charges": "₹, চার্জ ছাড়া",
    "Charges and the 2018 price": "চার্জ আর 2018-এর দাম",
    "Charges when buying": "কেনার সময়ের চার্জ", "Brokerage, stamp duty, GST on them. Leave out STT.": "ব্রোকারেজ, স্ট্যাম্প ডিউটি, তার ওপর GST। STT যোগ করবেন না।",
    "Charges when selling": "বিক্রির সময়ের চার্জ", "Brokerage, DP charges, GST on them. Leave out STT.": "ব্রোকারেজ, DP চার্জ, তার ওপর GST। STT যোগ করবেন না।",
    "Price on 31 January 2018 a share": "31 জানুয়ারি 2018-এ প্রতিটি শেয়ারের দাম",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "শুধু 1 ফেব্রুয়ারি 2018-এর আগে কেনা তালিকাভুক্ত শেয়ারের জন্য: সেদিনের সর্বোচ্চ দাম",
    "Add another sale": "আরেকটা বিক্রি যোগ করুন",
    "Your income": "আপনার আয়", "Your other taxable income this year": "এ বছর আপনার অন্য করযোগ্য আয়",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "বেতন, সুদ, ভাড়া ইত্যাদি, ছাড়ের পরে, এই লাভ ছাড়া। না থাকলে 0।",
    "Tax regime": "কর ব্যবস্থা",     "Where you live for tax": "করের জন্য আপনি কোথাকার বাসিন্দা",
    "The rest of your year": "আপনার বছরের বাকি অংশ",
    "Other long-term gains on listed shares and equity funds this year": "এ বছর তালিকাভুক্ত শেয়ার আর ইক্যুইটি ফান্ডের অন্য দীর্ঘমেয়াদি লাভ",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "অন্য কোথাও বিক্রি করা। ₹1.25 লাখের করমুক্ত সীমা এগুলির সবার মধ্যে ভাগ হয়।",
    "Other short-term gains on listed shares and equity funds this year": "এ বছর তালিকাভুক্ত শেয়ার আর ইক্যুইটি ফান্ডের অন্য স্বল্পমেয়াদি লাভ",
    "Taxed at 20%": "20%-এ কর",
    "Long-term capital losses brought forward": "আগের বছরগুলি থেকে এগিয়ে আনা দীর্ঘমেয়াদি মূলধনী লোকসান",
    "From returns for the last 8 years, filed on time": "গত 8 বছরের সময়মতো জমা দেওয়া রিটার্ন থেকে",
    "Short-term capital losses brought forward": "আগের বছরগুলি থেকে এগিয়ে আনা স্বল্পমেয়াদি মূলধনী লোকসান",
    "Can meet any capital gain": "যেকোনো মূলধনী লাভ থেকে বাদ যেতে পারে",
    "Previous owner’s purchase date": "আগের মালিকের কেনার তারিখ", "Previous owner’s cost a share": "আগের মালিকের প্রতিটি শেয়ারের খরচ",
    "Previous owner’s charges when buying": "আগের মালিকের কেনার সময়ের চার্জ",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "লাভ আর কর দেখতে একটা বিক্রি যোগ করুন।",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "একটা বিক্রি যোগ করুন: কেনা আর বেচার তারিখ, সংখ্যা আর দুটো দাম।",
    "No tax": "কোনো কর নেই", "<em>No tax</em> on these sales": "এই বিক্রিতে <em>কোনো কর নেই</em>",
    "Losses cancel the gains.": "লোকসান লাভকে কাটাকাটি করে দিয়েছে।",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "এই লাভগুলি তালিকাভুক্ত শেয়ার আর ইক্যুইটি ফান্ডের দীর্ঘমেয়াদি লাভ, বছরের ₹1.25 লাখের মধ্যে যা করমুক্ত।",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "আপনার অন্য আয় এত কম যে বাকি মূল ছাড় বা রিবেট (rebate) করকে ঢেকে দেয়।",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "তালিকাভুক্ত শেয়ার আর ইক্যুইটি ফান্ডে আপনার দীর্ঘমেয়াদি লাভ ₹1.25 লাখের ছাড়ের সীমার মধ্যে।",
    "Held": "কতদিন রেখেছেন", "Taxed as": "কর কীভাবে", "Cost": "খরচ", "Sale value less charges": "বিক্রির টাকা, বাদ চার্জ", "Gain or loss": "লাভ বা লোকসান",
    "Short-term, listed shares (20%)": "স্বল্পমেয়াদি, তালিকাভুক্ত শেয়ার (20%)", "Short-term, unlisted shares (your slab rate)": "স্বল্পমেয়াদি, অতালিকাভুক্ত শেয়ার (আপনার স্ল্যাব হার)",
    "Long-term, listed shares": "দীর্ঘমেয়াদি, তালিকাভুক্ত শেয়ার", "Long-term, unlisted shares (12.5%)": "দীর্ঘমেয়াদি, অতালিকাভুক্ত শেয়ার (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "দীর্ঘমেয়াদি, ₹1.25 লাখের বেশিতে 12.5%", "Short-term, 20%": "স্বল্পমেয়াদি, 20%",
    "Long-term, 12.5%": "দীর্ঘমেয়াদি, 12.5%", "Short-term, slab rate": "স্বল্পমেয়াদি, স্ল্যাব হার",
    "Of which tax-free, up to ₹1.25 lakh a year": "এর মধ্যে করমুক্ত, বছরে ₹1.25 লাখ পর্যন্ত",
    "Your tax with these gains": "এই লাভসহ আপনার কর", "Your tax without them": "এগুলি ছাড়া আপনার কর", "Extra tax": "বাড়তি কর",
    "Next steps:": "এরপর কী করবেন:", "Gains can mean advance tax": "লাভে অগ্রিম কর লাগতে পারে",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "কোন ITR ফর্ম? (স্বল্পমেয়াদি লাভ, বা ₹1.25 লাখের বেশি দীর্ঘমেয়াদি লাভ থাকলে সাধারণত ITR-2)",
    "Got a broker statement?": "ব্রোকারের স্টেটমেন্ট আছে?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "উত্তরাধিকার বা উপহার।", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“চার্জ আর 2018-এর দাম”-এ 31 জানুয়ারি 2018-এর সর্বোচ্চ দাম লিখুন; আপনার খরচ বাড়তে পারে, তাতে লাভ কমে।",
    "Other gains you entered": "আপনার লেখা অন্য লাভ", "Losses set off": "লোকসানের সমন্বয়",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "স্বল্পমেয়াদি লোকসান যেকোনো লাভ থেকে বাদ যায়, দীর্ঘমেয়াদি লোকসান শুধু দীর্ঘমেয়াদি লাভ থেকে। এগিয়ে আনা লোকসানও এভাবেই চলে।",
    "Tax-free long-term gains on listed shares and equity funds": "তালিকাভুক্ত শেয়ার আর ইক্যুইটি ফান্ডের করমুক্ত দীর্ঘমেয়াদি লাভ",
    "Tax on your income and these gains": "আপনার আয় আর এই লাভে কর",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "স্ল্যাব, বিশেষ হার, রিবেট (rebate), সারচার্জ (surcharge) আর সেস (cess), স্ল্যাব ক্যালকুলেটরের একই হিসাবে",
    "Less tax without them": "বাদ: এগুলি ছাড়া কর", "Your other income, and any other gains you entered": "আপনার অন্য আয়, আর আপনার লেখা অন্য কোনো লাভ",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (সিকিউরিটিজ লেনদেন কর) লাভ থেকে বাদ যায় না। স্বল্পমেয়াদি লাভের জন্য বিক্রিতে STT দেওয়া থাকতে হবে; তালিকাভুক্ত শেয়ারের দীর্ঘমেয়াদি লাভের জন্য "
        "কেনার সময়েও, সরকারের বিজ্ঞাপিত ছাড়গুলি বাদে। হারগুলি 23 জুলাই 2024 থেকে হওয়া বিক্রির জন্য।",
    "Bought": "কেনা", "Sold": "বেচা",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "বিক্রি $1"),
    (r"^Trade (\d+)$", "লেনদেন $1"),
    (r"^Table: (.+) \(scrollable\)$", "সারণি: $1 (স্ক্রোল করুন)"),
    (r"^1 month$", "1 মাস"),
    (r"^(\d+) months?$", "$1 মাস"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 আর $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 আর $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "বিক্রি $1 এখনও ধরা হয়নি: $2 লিখুন।"),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "বিক্রি $1: বিক্রির তারিখ কেনার তারিখের আগে। দুটো তারিখই যাচাই করুন।"),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "বিক্রি $1 23 জুলাই 2024-এর আগের, যখন আজকের মূলধনী লাভের হার শুরু হয়। এই ক্যালকুলেটর সেই তারিখে বা তার পরের বিক্রির জন্য।"),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "আপনার বিক্রিগুলি আলাদা আলাদা কর বছরে ($1)। প্রতিটি বছরের নিজস্ব ₹1.25 লাখের ছাড় আর স্ল্যাব আছে, তাই একবারে এক বছরের বিক্রি লিখুন।"),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "এই বিক্রিতে কর: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> লোকসান, তাই কোনো কর নেই"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "এটা আপনার $2 লাভের $1।"),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 লোকসান 8 বছর এগিয়ে যায়, যদি আপনি শেষ তারিখের মধ্যে রিটার্ন জমা দেন।"),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "এই বিক্রি কর বছর $1-এর পরের; অঙ্কগুলি $2-এর স্ল্যাব থেকে।"),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>বিক্রি $1 1 ফেব্রুয়ারি 2018-এর আগে কেনা হয়েছিল।</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "বিক্রি $1 1 ফেব্রুয়ারি 2018-এর আগে কেনা হয়েছিল।"),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>বিক্রি $1:</b> $2"),
    (r"^Sale (\d+):$", "বিক্রি $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 জানুয়ারি 2018-এর মূল্যের জন্য খরচ $1 থেকে বেড়ে $2 হয়েছে।"),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>বিক্রি $1 দীর্ঘমেয়াদি হতে $2 দিন বাকি ছিল।</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "বিক্রি $1 দীর্ঘমেয়াদি হতে $2 দিন বাকি ছিল।"),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1-এ বা তার পরে বেচলে লাভে 20%-এর বদলে 12.5% কর লাগত।"),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; খরচ $2। $3 রাখা: $4।"),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 বিক্রি$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 চার্জ = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", বাদ $1 চার্জ"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 জানুয়ারি 2018-এর জন্য বেড়ে $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "দীর্ঘমেয়াদি $1, স্বল্পমেয়াদি $2। এগুলি একই সীমায় ধরা হয়।"),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "বছরের প্রথম $1 (আয়কর আইন, 2025-এর ধারা 198; আগে 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1-এ আমার শেয়ার বিক্রিতে কর: $3 লাভে $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "লিস্টেড ধরা হয়েছে",
    "Regime and residence":
        "ব্যবস্থা আর বসবাস",
    "New, resident":
        "নতুন, নিবাসী",
    "Inherited, a gift?":
        "উত্তরাধিকারে পাওয়া, না উপহার?",
})
