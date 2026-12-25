"""Bengali page bn/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RS
from tools.partner_pay import RULE as R

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:.4f}".rstrip("0").rstrip(".") + "%"


def _inr(n):
    s = str(int(n))
    if len(s) > 3:
        h, t = s[:-3], s[-3:]
        g = []
        while len(h) > 2:
            g.insert(0, h[-2:])
            h = h[:-2]
        if h:
            g.insert(0, h)
        s = ",".join(g) + "," + t
    return "₹" + s


_d = entity()
_E, _CESS = _d["E"], _d["cess"]
_F, _C, _C2 = _E["firm"], _E["company"], _E["company200"]
_FIRM_R, _C2_R = _pc(_F["rate"]), _pc(_C2["rate"])
_C2_ALL = _pc(round(_C2["rate"] * (1 + _C2["sur"][0][1]) * (1 + _CESS), 6))

PAGE = dict(
    name="প্রোপ্রাইটর, ফার্ম না কোম্পানি: করের তুলনা",
    title=f"প্রোপ্রাইটর, ফার্ম না কোম্পানি: করের তুলনা, {Y} | {C.SITE_NAME}",
    desc=f"একই ব্যবসার মুনাফার ওপর {Y} সালের আয়কর দেখুন: একক মালিক, অংশীদারি ফার্ম বা LLP, আর প্রাইভেট কোম্পানি হিসেবে, মালিকদের "
         "টাকা তোলার করসহ।",
    blurb="একই ব্যবসার মুনাফায় একক মালিক, অংশীদারি ফার্ম বা LLP, আর ছোট প্রাইভেট কোম্পানির কর, মালিকদের টাকা তোলার করসহ।",
    h1="প্রোপ্রাইটর, ফার্ম না কোম্পানি: করের তুলনা",
    lede=f"এক বছরের ব্যবসার মুনাফা লিখুন। কর বছর {Y}-এর কর দেখুন: যদি আপনি নিজে একক মালিক (sole proprietor) হিসেবে চালান, "
         "অংশীদারি ফার্ম বা LLP হিসেবে, বা ছোট প্রাইভেট কোম্পানি হিসেবে, মালিকদের টাকা তোলার সময় লাগা করসহ। শুধু কর "
         "ধরা হয়েছে, প্রতিটি কাঠামোর অন্য খরচ নয়।",
    small="এটি তথ্য, পরামর্শ নয়; আয়কর বিভাগ বা কোনো সরকারি সংস্থা নয়। শুধু আয়কর ধরা হয়েছে: নিয়ম মানা (compliance), অডিট, হিসাবরক্ষা আর "
          "দায় (liability) নয়। প্রত্যেক মালিককে বাসিন্দা ব্যক্তি ধরা হয়েছে, সমান ভাগ আর একই রকম অন্য আয়সহ, আর প্রত্যেক মালিক সস্তা "
          "ব্যবস্থা বেছে নেন। ব্যবসার কাঠামো বাছার বা বদলানোর আগে চার্টার্ড অ্যাকাউন্ট্যান্টের সঙ্গে কথা বলুন। " + SHORT,
    secs=[("প্রতিটি কাঠামোর হিসাব কীভাবে হয়", [
        "একক মালিক: পুরো মুনাফা আপনার ব্যবসার আয়, সস্তা ব্যবস্থায় আপনার স্ল্যাব হারে। টার্নওভার আনুমানিক কর প্রকল্পে "
        "(presumptive scheme) পড়লে আর তার মুনাফা (টার্নওভারের 6% বা 8%, পেশার প্রাপ্তির 50%) আপনার আসল মুনাফার চেয়ে কম "
        "হলে, সেই অঙ্কও দেখানো হয়।",
        f"ফার্ম বা LLP: ফার্ম মূলধনের ওপর সুদ ({R['intMax']}% পর্যন্ত) আর কাজ করা অংশীদারদের বেতন ধারা 35(e)-এর সীমা পর্যন্ত বাদ দেয়: "
        f"বুক প্রফিটের প্রথম {_inr(R['slab'])}-এর ওপর {_inr(R['floor'])} বা {R['pct1']}%, যেটা বেশি, আর বাকিটার {R['pct2']}%। "
        f"ফার্ম বাকি টাকার ওপর {_FIRM_R} (আর সেস) দেয়; অংশীদাররা বেতন আর সুদের ওপর নিজের স্ল্যাব হারে (ধারা 26(2)(g)); মুনাফায় "
        "তাঁদের ভাগ করমুক্ত (তফসিল III, ক্রম 2)।",
        f"কোম্পানি: কোম্পানি ডিরেক্টরদের বেতন বাদ দেয় আর বাকিটার ওপর ধারা 200 অনুযায়ী {_C2_R} (সেস আর সারচার্জ মিলিয়ে {_C2_ALL}) দেয়, বা "
        "সাধারণ হার, যদি তা কম হয়। তার কর দেওয়ার পরে বাকি টাকা ডিভিডেন্ড (dividend) হিসেবে ভাগ হয় বা কোম্পানিতে থাকে। ডিরেক্টররা বেতন "
        "(স্ট্যান্ডার্ড ডিডাকশনের পরে) আর ডিভিডেন্ডের ওপর নিজের স্ল্যাব হারে কর দেন। আপনি বেতন না লিখলে শূন্য বেতন থেকে পুরো মুনাফা পর্যন্ত, 1%-এর "
        "ধাপে প্রতিটি ভাগ যাচাই করা হয়।",
        "তুলনা: মোট অঙ্কটি ব্যবসার ওপর কর আর তার জন্য মালিকদের ওপর লাগা বাড়তি কর। কোম্পানিতে রাখা টাকায় মাত্র একবার কর লেগেছে, "
        "তাই সেটা আলাদা দেখানো হয়: ভাগ করলে আরও কর লাগবে।"]),
          ("আর কী জানা দরকার", [
        "এটি শুধু আয়করের তুলনা। নিবন্ধন, কোম্পানি বা LLP-র বার্ষিক ফাইলিং আর অডিট, হিসাবরক্ষার ফি, GST আর LLP বা কোম্পানি থেকে "
        "পাওয়া সীমিত দায় এতে নেই, আর প্রায়ই সেগুলি করের পার্থক্যের চেয়ে বেশি গুরুত্বপূর্ণ।",
        f"কোম্পানি সবসময় সস্তা নয়: {_C2_ALL} হার শুধু কোম্পানিতে রাখা টাকার ওপর। ডিভিডেন্ড হিসেবে ভাগ করলে শেয়ারহোল্ডার তার ওপর আবার "
        "স্ল্যাব হারে কর দেন (ধারা 92(2)(a))।",
        "শেয়ারহোল্ডার ডিরেক্টরের বেতন কাজের তুলনায় যুক্তিসঙ্গত হওয়া উচিত। সম্পর্কিত ব্যক্তিকে দেওয়া টাকা কর নির্ধারণ আধিকারিকের বেশি মনে হলে "
        "তা বাদ যায় না (ধারা 36(2), পুরনো 40A(2))।",
        "ধারা 200-এর বিকল্প একবার নিলে আর ফেরানো যায় না, আর এর জন্য কোম্পানিকে বেশিরভাগ বিশেষ ছাড় ছাড়তে হয়। ফার্ম আর কোম্পানির "
        "হার অর্থ আইন, 2026 অনুযায়ী।",
        "LLP-র ওপর আয়কর ফার্মের মতোই লাগে। ব্যবসার আনুমানিক কর প্রকল্প LLP-র জন্য নয়; এই ক্যালকুলেটর সেটা শুধু একক মালিকের "
        "জন্য দেখায়।",
        "শুধু করের জন্য কাঠামো বদলাবেন না: বদলানোর নিজস্ব খরচ আর করের ফল আছে। এটিকে প্রথম আন্দাজ ধরুন আর অঙ্কগুলি চার্টার্ড অ্যাকাউন্ট্যান্টের "
        "কাছে নিয়ে যান।"])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence
    "Sole proprietor": "একক মালিক (sole proprietor)", "Sole proprietor (presumptive)": "একক মালিক (আনুমানিক কর)",
    "Firm or LLP": "ফার্ম বা LLP", "Private company": "প্রাইভেট কোম্পানি",
    "sole proprietor": "একক মালিক", "sole proprietor (presumptive)": "একক মালিক (আনুমানিক কর)",
    "firm or LLP": "ফার্ম বা LLP", "firm or llp": "ফার্ম বা LLP", "private company": "প্রাইভেট কোম্পানি",
    "Receipts": "প্রাপ্তি",
    " with surcharge and marginal relief": " সারচার্জ (surcharge) আর মার্জিনাল রিলিফসহ",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "ব্যবসা", "Profit a year, before paying the owners": "বছরের মুনাফা, মালিকদের টাকা দেওয়ার আগে",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "প্রাপ্তি থেকে ব্যবসার খরচ বাদ দিয়ে, মালিকদের কোনো বেতন, অংশীদারদের টাকা বা সুদের আগে",
    "How many owners": "কতজন মালিক",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "ফার্মে কাজ করা অংশীদার, বা কোম্পানির শেয়ার রাখা ডিরেক্টর। একক মালিকের ব্যবসা সবসময় একজনের।",
    "Each owner’s own position": "প্রত্যেক মালিকের নিজের অবস্থা", "Each owner’s other income": "প্রত্যেক মালিকের অন্য আয়",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "সুদ, 30% ছাড়ের পরে ভাড়া ইত্যাদি। প্রত্যেক মালিকের জন্য একই ধরা হয়েছে",
    "Each owner’s deductions, old regime only": "প্রত্যেক মালিকের ছাড়, শুধু পুরনো ব্যবস্থায়",
    "Presumptive tax for the sole proprietor": "একক মালিকের জন্য আনুমানিক কর (presumptive tax)",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "ঐচ্ছিক: আনুমানিক কর প্রকল্প দেখতে (পুরনো 44AD আর 44ADA)",
    "What the business does": "ব্যবসাটি কী করে",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "পেশা: তালিকাভুক্ত পেশা, যেমন ডাক্তার, উকিল, ইঞ্জিনিয়ার, আর্কিটেক্ট, অ্যাকাউন্ট্যান্ট আর কারিগরি পরামর্শদাতা",
    "Turnover or gross receipts": "টার্নওভার বা মোট প্রাপ্তি", "Of which received in cash": "এর মধ্যে নগদে পাওয়া",
    "The firm or LLP": "ফার্ম বা LLP", "Optional: partners’ pay and interest": "ঐচ্ছিক: অংশীদারদের টাকা আর সুদ",
    "Pay to working partners, all of them": "কাজ করা সব অংশীদারের টাকা",
    "Leave blank to use the most the firm can deduct": "ফার্ম সর্বোচ্চ যত বাদ দিতে পারে, সেটা নিতে খালি রাখুন",
    "Partners’ capital, all of them": "সব অংশীদারের মূলধন", "For interest on capital": "মূলধনের ওপর সুদের জন্য",
    "Interest on capital, % a year": "মূলধনের ওপর সুদ, বছরে %",
    "The company": "কোম্পানি", "Optional: salary, dividend or keep it in": "ঐচ্ছিক: বেতন, ডিভিডেন্ড, না কোম্পানিতেই রাখা",
    "Salary to directors, all of them, a year": "সব ডিরেক্টরের বেতন, বছরে",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "বেতন আর ডিভিডেন্ডের প্রতিটি ভাগ যাচাই করে সবচেয়ে কম করেরটা নিতে খালি রাখুন",
    "Profit left after the company’s tax": "কোম্পানির কর দেওয়ার পরে বাকি মুনাফা",
    "Paid out as dividend": "ডিভিডেন্ড (dividend) হিসেবে ভাগ করা", "Kept in the company": "কোম্পানিতে রাখা",
    "Partner salary and interest a firm can deduct": "ফার্ম অংশীদারদের বেতন আর সুদ কত বাদ দিতে পারে",
    "Presumptive tax calculator": "আনুমানিক কর ক্যালকুলেটর", "Dividend tax calculator": "ডিভিডেন্ড কর ক্যালকুলেটর",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "মালিকদের টাকা দেওয়ার আগে বছরের ব্যবসার মুনাফা লিখুন। এটি মুনাফার ওপর করের তুলনা করে, তাই শূন্যের বেশি অঙ্ক লিখুন।",
    "Sole proprietor": "একক মালিক", "Firm or LLP": "ফার্ম বা LLP", "Private company": "প্রাইভেট কোম্পানি",
    "Business income": "ব্যবসার আয়", "Money with you": "আপনার হাতে টাকা",
    "Firm’s tax": "ফার্মের কর", "Partners’ tax": "অংশীদারদের কর", "Money with partners": "অংশীদারদের হাতে টাকা",
    "Company’s tax": "কোম্পানির কর", "Directors’ tax": "ডিরেক্টরদের কর", "Money with directors": "ডিরেক্টরদের হাতে টাকা",
    "Profit": "মুনাফা", "Owners": "মালিক",
    "Sole proprietor, on actual profit": "একক মালিক, আসল মুনাফায়", "Sole proprietor, presumptive": "একক মালিক, আনুমানিক কর",
    "Firm or LLP, firm and partners together": "ফার্ম বা LLP, ফার্ম আর অংশীদার মিলিয়ে",
    "Private company, company and directors together": "প্রাইভেট কোম্পানি, কোম্পানি আর ডিরেক্টর মিলিয়ে",
    "Kept in the company, taxed once": "কোম্পানিতে রাখা, একবার কর লেগেছে",
    "Your turnover is less than your profit. Check the two figures.": "আপনার টার্নওভার আপনার মুনাফার চেয়ে কম। দুটো অঙ্কই যাচাই করুন।",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>একজন মালিকের ফার্ম হয় না।</b> অংশীদারিতে অন্তত দুজন অংশীদার লাগে। সেটা দেখতে 2 বা তার বেশি মালিক লিখুন।",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "শুধু আয়কর ধরা হয়েছে। নিবন্ধন, বার্ষিক ফাইলিং, অডিট, হিসাবরক্ষার ফি, GST আর দায় ধরা হয়নি, আর প্রায়ই সেগুলিই সিদ্ধান্ত ঠিক করে।",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "এটি তথ্য, পরামর্শ নয়; এটি আয়কর বিভাগ নয়। হার: অর্থ আইন, 2026 আর আয়কর আইন, 2025-এর ধারা 200।",
    "Sole proprietor: business income": "একক মালিক: ব্যবসার আয়", "The whole profit, taxed to one owner": "পুরো মুনাফা, একজন মালিকের ওপর কর",
    "Sole proprietor: tax": "একক মালিক: কর",
    "Sole proprietor, presumptive: profit taken": "একক মালিক, আনুমানিক কর: ধরে নেওয়া মুনাফা",
    "6% of receipts by bank or UPI, 8% of cash": "ব্যাংক বা UPI-তে পাওয়া প্রাপ্তির 6%, নগদের 8%",
    "50% of gross receipts": "মোট প্রাপ্তির 50%", "Sole proprietor, presumptive: tax": "একক মালিক, আনুমানিক কর: কর",
    "Firm: interest on capital": "ফার্ম: মূলধনের ওপর সুদ", "Firm: book profit": "ফার্ম: বুক প্রফিট", "Profit less interest": "মুনাফা থেকে সুদ বাদ দিয়ে",
    "Firm: limit on partners’ pay": "ফার্ম: অংশীদারদের টাকার সীমা", "Firm: partners’ pay deducted": "ফার্ম: বাদ দেওয়া অংশীদারদের টাকা",
    "The most it can deduct, up to the book profit": "সর্বোচ্চ যত বাদ দিতে পারে, বুক প্রফিট পর্যন্ত",
    "What you entered, up to the limit": "আপনি যা লিখেছেন, সীমা পর্যন্ত", "Firm: taxable profit": "ফার্ম: করযোগ্য মুনাফা",
    "Book profit less partners’ pay": "বুক প্রফিট থেকে অংশীদারদের টাকা বাদ দিয়ে", "Firm: tax": "ফার্ম: কর",
    "Partners: tax on pay and interest": "অংশীদার: টাকা আর সুদের ওপর কর", "Partners: share of profit": "অংশীদার: মুনাফায় ভাগ",
    "Tax-free in their hands": "তাঁদের হাতে করমুক্ত",
    "Company: directors’ salary": "কোম্পানি: ডিরেক্টরদের বেতন", "The split with the least tax, of every 1% step": "1%-এর প্রতিটি ধাপের মধ্যে সবচেয়ে কম করের ভাগ",
    "What you entered": "আপনি যা লিখেছেন", "Company: taxable profit": "কোম্পানি: করযোগ্য মুনাফা", "Profit less salary": "মুনাফা থেকে বেতন বাদ দিয়ে",
    "Company: tax": "কোম্পানি: কর", "Normal rate with cess": "সাধারণ হার, সেসসহ",
    "Company: tax at the normal rate, for comparison": "কোম্পানি: সাধারণ হারে কর, তুলনার জন্য",
    "Company: profit kept after its tax": "কোম্পানি: কর দেওয়ার পরে রাখা মুনাফা", "Not paid out this year": "এ বছর ভাগ করা হয়নি",
    "Company: dividend paid out": "কোম্পানি: ভাগ করা ডিভিডেন্ড", "All the profit left after its tax": "কোম্পানির কর দেওয়ার পরে বাকি সব মুনাফা",
    "Directors: tax on salary and dividend": "ডিরেক্টর: বেতন আর ডিভিডেন্ডের ওপর কর",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 মার্চ $1-এ বয়স"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "পুরোটা, কর বছর $1-এর জন্য"),
    (r"^The firm can deduct up to (\d+)% simple$", "ফার্ম $1% পর্যন্ত সরল সুদ বাদ দিতে পারে"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "সবচেয়ে কম কর $1 হিসেবে: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 হিসেবে কর: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 মুনাফায়, $2-এর চেয়ে বছরে $1 কম।"),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>আনুমানিক কর প্রকল্প পাওয়া যায় না।</b> $2-এর $1 প্রকল্পের $3 সীমার চেয়ে বেশি।"),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>এখানে আনুমানিক করে লাভ নেই।</b> প্রকল্পটি আপনার মুনাফা অন্তত $1 ধরে, যা আপনার $2-এর চেয়ে বেশি। এর কম দেখাতে "
     "হিসাবের খাতা (books of account) লাগবে, আর হয়তো অডিটও।"),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>কোম্পানি $1 নিজের কাছে রাখে।</b> এখন পর্যন্ত তার কর $2, কিন্তু সেই টাকায় মাত্র একবার কর লেগেছে: ডিভিডেন্ড হিসেবে ভাগ করলে শেয়ারহোল্ডাররা "
     "তার ওপর নিজের স্ল্যাব হারে কর দেবেন। তাই এখানে কোম্পানিকে ক্রমে রাখা হয়নি।"),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>ডিরেক্টরদের বেতন যুক্তিসঙ্গত হতে হবে।</b> প্রত্যেকের $1 বাদযোগ্য ধরা হয়েছে; কর নির্ধারণ আধিকারিকের (Assessing Officer) সম্পর্কিত ব্যক্তিকে "
     "দেওয়া টাকা কাজের তুলনায় বেশি মনে হলে, বাড়তি অংশ বাদ যায় না (ধারা 36(2))।"),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "একক মালিকের ব্যবসা একজন ব্যক্তির, তাই তার অঙ্কটি পুরো মুনাফায় একজনের কর। ফার্ম বা কোম্পানির সঙ্গে পার্থক্যের একটা অংশ হল "
     "মুনাফা $1 মালিকের মধ্যে ভাগ হওয়া।"),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "মূলধনের ওপর $1 সুদ মুনাফার চেয়ে বেশি; শুধু $2 দেওয়া হয়েছে ধরা হয়েছে।"),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "বছরে $1%-এর বেশি সুদ ফার্ম বাদ দিতে পারে না, তাই $2% নেওয়া হয়েছে।"),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "অংশীদারদের $1 টাকা $2 সীমার চেয়ে বেশি: ফার্ম $3 বাদ দেয়, আর বাকিটার ওপর ফার্মে কর লাগে।"),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "অংশীদারদের টাকা দেওয়ার পরে ফার্মের $1 লোকসান: এ বছর তার ওপর কোনো কর নেই; লোকসান পরের বছরে নিয়ে যাওয়া যায়।"),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 বেতন মুনাফার চেয়ে বেশি; $2 নেওয়া হয়েছে, তাই কোম্পানির কোনো করযোগ্য মুনাফা নেই।"),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "স্ল্যাব হার, $1, শুধু অন্য আয়ের করের ওপরে"),
    (r"^Slab rates, " + _RG + r"$", "স্ল্যাব হার, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 বা বুক প্রফিটের $2%, যেটা বেশি"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 বা $3-এর $2%, যেটা বেশি, আর বাকিটার $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, সেসসহ"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (প্রত্যেকের ওপর $3 কর, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "ধারা 200: $1%, $2% এককালীন সারচার্জ আর সেসসহ"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 পর্যন্ত টার্নওভারে $1%, সেসসহ"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (প্রত্যেক: বেতন $3, ডিভিডেন্ড $4, $5)"),
]
