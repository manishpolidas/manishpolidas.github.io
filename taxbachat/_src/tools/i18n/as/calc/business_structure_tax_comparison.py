"""Assamese page as/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from ..ui import SHORT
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
    name="মালিক, ফাৰ্ম নে কোম্পানী: কৰৰ তুলনা",
    title=f"মালিক, ফাৰ্ম নে কোম্পানী: কৰৰ তুলনা, {Y} | {C.SITE_NAME}",
    desc=f"একেটা ব্যৱসায়িক লাভত {Y} ৰ আয়কৰ চাওক: একক মালিক, অংশীদাৰী ফাৰ্ম বা LLP, আৰু ব্যক্তিগত কোম্পানী হিচাপে, গৰাকীসকলে ধন উলিওৱাৰ কৰসহ।",
    blurb="একেটা ব্যৱসায়িক লাভত একক মালিক, অংশীদাৰী ফাৰ্ম বা LLP, আৰু সৰু ব্যক্তিগত কোম্পানীৰ কৰ, গৰাকীসকলে ধন উলিওৱাৰ কৰসহ।",
    h1="মালিক, ফাৰ্ম নে কোম্পানী: কৰৰ তুলনা",
    lede=f"এবছৰৰ ব্যৱসায়িক লাভ দিয়ক। কৰ বৰ্ষ {Y} ৰ কৰ চাওক: যদি আপুনি ইয়াক নিজে একক মালিক (sole proprietor) হিচাপে চলায়, অংশীদাৰী ফাৰ্ম বা LLP হিচাপে, বা সৰু ব্যক্তিগত কোম্পানী হিচাপে, গৰাকীসকলে ধন উলিওৱাত লগা কৰসহ। কেৱল কৰ গণনা কৰা হৈছে, প্ৰতিটো গাঁথনিৰ আন খৰচ নহয়।",
    small="এয়া তথ্য, পৰামৰ্শ নহয়; আয়কৰ বিভাগ বা কোনো চৰকাৰী সংস্থা নহয়। কেৱল আয়কৰ গণনা কৰা হৈছে: অনুপালন, অডিট, হিচাপ-নিকাচ আৰু দায়বদ্ধতা (liability) নহয়। প্ৰতিজন গৰাকীক নিবাসী ব্যক্তি বুলি ধৰা হৈছে, সমান অংশ আৰু একে অন্য আয়ৰ সৈতে, আৰু প্ৰতিজন গৰাকীয়ে সস্তা ব্যৱস্থাটো বাছে। ব্যৱসায়ৰ গাঁথনি বাছনি বা সলনি কৰাৰ আগতে চাৰ্টাৰ্ড একাউণ্টেণ্টৰ সৈতে আলোচনা কৰক। " + SHORT,
    secs=[("প্ৰতিটো গাঁথনিৰ হিচাপ কেনেকৈ কৰা হয়", [
        "একক মালিক: সম্পূৰ্ণ লাভ আপোনাৰ ব্যৱসায়িক আয়, সস্তা ব্যৱস্থাত আপোনাৰ স্লেবৰ হাৰত। টাৰ্নঅভাৰ আনুমানিক কৰ আঁচনি (presumptive scheme) ৰ আওতাত পৰিলে আৰু তাৰ লাভ (টাৰ্নঅভাৰৰ 6% বা 8%, বৃত্তিৰ প্ৰাপ্তিৰ 50%) আপোনাৰ প্ৰকৃত লাভতকৈ কম হ’লে, সেই সংখ্যাও দেখুওৱা হয়।",
        f"ফাৰ্ম বা LLP: ফাৰ্মে মূলধনৰ সুত ({R['intMax']}% লৈকে) আৰু কাম কৰা অংশীদাৰৰ দৰমহা ধাৰা 35(e) ৰ সীমালৈকে বাদ দিয়ে: বুক প্ৰফিটৰ প্ৰথম {_inr(R['slab'])} ত {_inr(R['floor'])} বা {R['pct1']}%, যিটো বেছি, আৰু বাকীখিনিৰ {R['pct2']}%। ফাৰ্মে বাকী থকা ধনত {_FIRM_R} (আৰু উপকৰ) দিয়ে; অংশীদাৰসকলে দৰমহা আৰু সুতত নিজৰ স্লেবৰ হাৰত (ধাৰা 26(2)(g)); লাভত তেওঁলোকৰ অংশ কৰমুক্ত (অনুসূচী III, ক্ৰম 2)।",
        f"কোম্পানী: কোম্পানীয়ে সঞ্চালকৰ দৰমহা বাদ দিয়ে আৰু বাকীখিনিত ধাৰা 200 অনুসৰি {_C2_R} (উপকৰ আৰু অধিভাৰ মিলাই {_C2_ALL}) দিয়ে, বা সাধাৰণ হাৰ, যদি কম হয়। তাৰ কৰৰ পিছত বাকী থকা ধন লাভাংশ (dividend) হিচাপে বিতৰণ হয় বা কোম্পানীত থাকে। সঞ্চালকসকলে দৰমহা (মানক কৰ্তনৰ পিছত) আৰু লাভাংশত নিজৰ স্লেবৰ হাৰত কৰ দিয়ে। আপুনি দৰমহা নিদিলে, দৰমহা নোহোৱাৰ পৰা সম্পূৰ্ণ লাভলৈকে, 1% ৰ খোজত প্ৰতিটো ভাগ চেষ্টা কৰা হয়।",
        "তুলনা: মুঠ পৰিমাণ হৈছে ব্যৱসায়ৰ কৰ আৰু তাৰ বাবে গৰাকীসকলৰ ওপৰত লগা অতিৰিক্ত কৰ। কোম্পানীত ৰখা ধনে কেৱল এবাৰহে কৰ দিছে, সেয়েহে ইয়াক সুকীয়াকৈ দেখুওৱা হয়: বিতৰণ কৰিলে আৰু কৰ লাগিব।"]),
          ("আৰু কি জানিব", [
        "এইটো কেৱল আয়কৰৰ তুলনা। পঞ্জীয়ন, কোম্পানী বা LLP ৰ বাৰ্ষিক দাখিল আৰু অডিট, হিচাপ-নিকাচৰ মাচুল, GST আৰু LLP বা কোম্পানীৰ পৰা পোৱা সীমিত দায়বদ্ধতা ইয়াত নাই, আৰু প্ৰায়ে কৰৰ পাৰ্থক্যতকৈ বেছি গুৰুত্বপূৰ্ণ।",
        f"কোম্পানী সদায় সস্তা নহয়: {_C2_ALL} ৰ হাৰ কেৱল কোম্পানীত ৰখা ধনত। লাভাংশ হিচাপে বিতৰণ কৰিলে শ্বেয়াৰধাৰীয়ে তাত পুনৰ স্লেবৰ হাৰত কৰ দিয়ে (ধাৰা 92(2)(a))।",
        "শ্বেয়াৰধাৰী সঞ্চালকৰ দৰমহা কামৰ হিচাপত যুক্তিসংগত হ’ব লাগে। সম্পৰ্কীয় ব্যক্তিক দিয়া ধন মূল্যায়ন বিষয়াই বেছি বুলি ভাবিলে সেয়া বাদ নাযায় (ধাৰা 36(2), পুৰণি 40A(2))।",
        "ধাৰা 200 ৰ বিকল্প এবাৰ ল’লে ঘূৰাই লোৱা নাযায়, আৰু কোম্পানীয়ে ইয়াৰ বাবে বেছিভাগ বিশেষ কৰ্তন এৰি দিয়ে। ফাৰ্ম আৰু কোম্পানীৰ হাৰ বিত্ত আইন, 2026 ৰ পৰা।",
        "LLP ত আয়কৰ ফাৰ্মৰ দৰেই লাগে। ব্যৱসায়ৰ আনুমানিক কৰ আঁচনি LLP ৰ বাবে নহয়; এই কেলকুলেটৰে ইয়াক কেৱল একক মালিকৰ বাবেহে দেখুৱায়।",
        "কেৱল কৰৰ বাবে গাঁথনি সলনি নকৰিব: সলনিৰ নিজা খৰচ আৰু কৰৰ ফলাফল আছে। ইয়াক প্ৰথম দৃষ্টি বুলি ধৰক আৰু সংখ্যাবোৰ চাৰ্টাৰ্ড একাউণ্টেণ্টৰ ওচৰলৈ লৈ যাওক।"])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Assamese)
    "Sole proprietor": "একক মালিক (sole proprietor)", "Sole proprietor (presumptive)": "একক মালিক (আনুমানিক কৰ)",
    "Firm or LLP": "ফাৰ্ম বা LLP", "Private company": "ব্যক্তিগত কোম্পানী",
    "sole proprietor": "একক মালিক", "sole proprietor (presumptive)": "একক মালিক (আনুমানিক কৰ)",
    "firm or LLP": "ফাৰ্ম বা LLP", "firm or llp": "ফাৰ্ম বা LLP", "private company": "ব্যক্তিগত কোম্পানী",
    "Receipts": "প্ৰাপ্তি",
    " with surcharge and marginal relief": " অধিভাৰ (surcharge) আৰু মাৰ্জিনেল ৰিলিফসহ",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "ব্যৱসায়", "Profit a year, before paying the owners": "বছৰৰ লাভ, গৰাকীসকলক দিয়াৰ আগত",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "প্ৰাপ্তিৰ পৰা ব্যৱসায়িক খৰচ বাদ, গৰাকীসকলক কোনো দৰমহা, অংশীদাৰৰ পাৰিশ্ৰমিক বা সুত দিয়াৰ আগত",
    "How many owners": "কিমানজন গৰাকী",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "ফাৰ্মত কাম কৰা অংশীদাৰ, বা কোম্পানীৰ শ্বেয়াৰ থকা সঞ্চালক। একক মালিকৰ ব্যৱসায়ত সদায় এজনেই।",
    "Each owner’s own position": "প্ৰতিজন গৰাকীৰ নিজৰ অৱস্থা", "Each owner’s other income": "প্ৰতিজন গৰাকীৰ অন্য আয়",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "সুত, 30% কৰ্তনৰ পিছৰ ভাড়া আদি। প্ৰতিজন গৰাকীৰ বাবে একে বুলি ধৰা হৈছে",
    "Each owner’s deductions, old regime only": "প্ৰতিজন গৰাকীৰ কৰ্তন, কেৱল পুৰণি ব্যৱস্থাত",
    "Presumptive tax for the sole proprietor": "একক মালিকৰ বাবে আনুমানিক কৰ (presumptive tax)",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "ইচ্ছাধীন: আনুমানিক কৰ আঁচনি চাবলৈ (পুৰণি 44AD আৰু 44ADA)",
    "What the business does": "ব্যৱসায়ে কি কৰে",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "বৃত্তি: তালিকাভুক্ত বৃত্তি, যেনে চিকিৎসক, উকীল, অভিযন্তা, স্থপতি, একাউণ্টেণ্ট আৰু কাৰিকৰী পৰামৰ্শদাতা",
    "Turnover or gross receipts": "টাৰ্নঅভাৰ বা মুঠ প্ৰাপ্তি", "Of which received in cash": "ইয়াৰ ভিতৰত নগদ পোৱা",
    "The firm or LLP": "ফাৰ্ম বা LLP", "Optional: partners’ pay and interest": "ইচ্ছাধীন: অংশীদাৰৰ পাৰিশ্ৰমিক আৰু সুত",
    "Pay to working partners, all of them": "কাম কৰা সকলো অংশীদাৰৰ পাৰিশ্ৰমিক",
    "Leave blank to use the most the firm can deduct": "ফাৰ্মে বেছিকৈ যিমান বাদ দিব পাৰে সেইটো ল’বলৈ খালী ৰাখক",
    "Partners’ capital, all of them": "সকলো অংশীদাৰৰ মূলধন", "For interest on capital": "মূলধনৰ সুতৰ বাবে",
    "Interest on capital, % a year": "মূলধনৰ সুত, বছৰত %",
    "The company": "কোম্পানী", "Optional: salary, dividend or keep it in": "ইচ্ছাধীন: দৰমহা, লাভাংশ বা কোম্পানীতে ৰাখক",
    "Salary to directors, all of them, a year": "সকলো সঞ্চালকৰ দৰমহা, বছৰত",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "দৰমহা আৰু লাভাংশৰ প্ৰতিটো ভাগ চেষ্টা কৰি আটাইতকৈ কম কৰৰটো ল’বলৈ খালী ৰাখক",
    "Profit left after the company’s tax": "কোম্পানীৰ কৰৰ পিছত বাকী থকা লাভ",
    "Paid out as dividend": "লাভাংশ (dividend) হিচাপে বিতৰণ", "Kept in the company": "কোম্পানীত ৰখা",
    "Partner salary and interest a firm can deduct": "ফাৰ্মে কিমান অংশীদাৰৰ দৰমহা আৰু সুত বাদ দিব পাৰে",
    "Presumptive tax calculator": "আনুমানিক কৰ কেলকুলেটৰ", "Dividend tax calculator": "লাভাংশ কৰ কেলকুলেটৰ",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "গৰাকীসকলক দিয়াৰ আগৰ বছৰটোৰ ব্যৱসায়িক লাভ দিয়ক। ই লাভৰ ওপৰত কৰৰ তুলনা কৰে, সেয়েহে শূন্যতকৈ বেছি সংখ্যা দিয়ক।",
    "Sole proprietor": "একক মালিক", "Firm or LLP": "ফাৰ্ম বা LLP", "Private company": "ব্যক্তিগত কোম্পানী",
    "Business income": "ব্যৱসায়ৰ আয়", "Money with you": "আপোনাৰ হাতত ধন",
    "Firm’s tax": "ফাৰ্মৰ কৰ", "Partners’ tax": "অংশীদাৰৰ কৰ", "Money with partners": "অংশীদাৰৰ হাতত ধন",
    "Company’s tax": "কোম্পানীৰ কৰ", "Directors’ tax": "সঞ্চালকৰ কৰ", "Money with directors": "সঞ্চালকৰ হাতত ধন",
    "Profit": "লাভ", "Owners": "গৰাকী",
    "Sole proprietor, on actual profit": "একক মালিক, প্ৰকৃত লাভত", "Sole proprietor, presumptive": "একক মালিক, আনুমানিক কৰ",
    "Firm or LLP, firm and partners together": "ফাৰ্ম বা LLP, ফাৰ্ম আৰু অংশীদাৰ মিলাই",
    "Private company, company and directors together": "ব্যক্তিগত কোম্পানী, কোম্পানী আৰু সঞ্চালক মিলাই",
    "Kept in the company, taxed once": "কোম্পানীত ৰখা, এবাৰ কৰ লাগিছে",
    "Your turnover is less than your profit. Check the two figures.": "আপোনাৰ টাৰ্নঅভাৰ আপোনাৰ লাভতকৈ কম। দুয়োটা সংখ্যা পৰীক্ষা কৰক।",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>এজন গৰাকীৰ ফাৰ্ম নহয়।</b> অংশীদাৰীত অন্ততঃ দুজন অংশীদাৰ লাগে। সেইটো চাবলৈ 2 বা তাতকৈ বেছি গৰাকী দিয়ক।",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "কেৱল আয়কৰ গণনা কৰা হৈছে। পঞ্জীয়ন, বাৰ্ষিক দাখিল, অডিট, হিচাপ-নিকাচৰ মাচুল, GST আৰু দায়বদ্ধতা গণনা কৰা হোৱা নাই, আৰু প্ৰায়ে সেইবোৰেই সিদ্ধান্ত নিৰ্ধাৰণ কৰে।",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "এয়া তথ্য, পৰামৰ্শ নহয়; এইটো আয়কৰ বিভাগ নহয়। হাৰ: বিত্ত আইন, 2026 আৰু আয়কৰ আইন, 2025 ৰ ধাৰা 200।",
    "Sole proprietor: business income": "একক মালিক: ব্যৱসায়ৰ আয়", "The whole profit, taxed to one owner": "সম্পূৰ্ণ লাভ, এজন গৰাকীৰ ওপৰত কৰ",
    "Sole proprietor: tax": "একক মালিক: কৰ",
    "Sole proprietor, presumptive: profit taken": "একক মালিক, আনুমানিক কৰ: ধৰি লোৱা লাভ",
    "6% of receipts by bank or UPI, 8% of cash": "বেংক বা UPI ৰে পোৱা প্ৰাপ্তিৰ 6%, নগদৰ 8%",
    "50% of gross receipts": "মুঠ প্ৰাপ্তিৰ 50%", "Sole proprietor, presumptive: tax": "একক মালিক, আনুমানিক কৰ: কৰ",
    "Firm: interest on capital": "ফাৰ্ম: মূলধনৰ সুত", "Firm: book profit": "ফাৰ্ম: বুক প্ৰফিট", "Profit less interest": "লাভৰ পৰা সুত বাদ",
    "Firm: limit on partners’ pay": "ফাৰ্ম: অংশীদাৰৰ পাৰিশ্ৰমিকৰ সীমা", "Firm: partners’ pay deducted": "ফাৰ্ম: বাদ দিয়া অংশীদাৰৰ পাৰিশ্ৰমিক",
    "The most it can deduct, up to the book profit": "বেছিকৈ যিমান বাদ দিব পাৰে, বুক প্ৰফিটলৈকে",
    "What you entered, up to the limit": "আপুনি দিয়া পৰিমাণ, সীমালৈকে", "Firm: taxable profit": "ফাৰ্ম: কৰযোগ্য লাভ",
    "Book profit less partners’ pay": "বুক প্ৰফিটৰ পৰা অংশীদাৰৰ পাৰিশ্ৰমিক বাদ", "Firm: tax": "ফাৰ্ম: কৰ",
    "Partners: tax on pay and interest": "অংশীদাৰ: পাৰিশ্ৰমিক আৰু সুতত কৰ", "Partners: share of profit": "অংশীদাৰ: লাভত অংশ",
    "Tax-free in their hands": "তেওঁলোকৰ হাতত কৰমুক্ত",
    "Company: directors’ salary": "কোম্পানী: সঞ্চালকৰ দৰমহা", "The split with the least tax, of every 1% step": "1% ৰ প্ৰতিটো খোজৰ ভিতৰত আটাইতকৈ কম কৰৰ ভাগ",
    "What you entered": "আপুনি দিয়া পৰিমাণ", "Company: taxable profit": "কোম্পানী: কৰযোগ্য লাভ", "Profit less salary": "লাভৰ পৰা দৰমহা বাদ",
    "Company: tax": "কোম্পানী: কৰ", "Normal rate with cess": "সাধাৰণ হাৰ, উপকৰসহ",
    "Company: tax at the normal rate, for comparison": "কোম্পানী: সাধাৰণ হাৰত কৰ, তুলনাৰ বাবে",
    "Company: profit kept after its tax": "কোম্পানী: কৰৰ পিছত ৰখা লাভ", "Not paid out this year": "এই বছৰ বিতৰণ কৰা হোৱা নাই",
    "Company: dividend paid out": "কোম্পানী: বিতৰণ কৰা লাভাংশ", "All the profit left after its tax": "কোম্পানীৰ কৰৰ পিছত বাকী থকা সকলো লাভ",
    "Directors: tax on salary and dividend": "সঞ্চালক: দৰমহা আৰু লাভাংশত কৰ",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 মাৰ্চ $1 ত বয়স"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "সম্পূৰ্ণ, কৰ বৰ্ষ $1 ৰ বাবে"),
    (r"^The firm can deduct up to (\d+)% simple$", "ফাৰ্মে $1% লৈকে সৰল সুত বাদ দিব পাৰে"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "আটাইতকৈ কম কৰ $1 হিচাপে: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 হিচাপে কৰ: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 লাভত, $2 তকৈ বছৰত $1 কম।"),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>আনুমানিক কৰ আঁচনি উপলব্ধ নহয়।</b> $2 ৰ $1 আঁচনিৰ $3 ৰ সীমাতকৈ বেছি।"),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>ইয়াত আনুমানিক কৰে সহায় নকৰে।</b> আঁচনিয়ে আপোনাৰ লাভ অন্ততঃ $1 বুলি ধৰে, যিটো আপোনাৰ $2 তকৈ বেছি। তাতকৈ কম দেখুৱাবলৈ হিচাপ-বহী (books of account) লাগে, আৰু হয়তো অডিটো।"),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>কোম্পানীয়ে $1 নিজৰ ওচৰত ৰাখে।</b> এতিয়ালৈকে ইয়াৰ কৰ $2, কিন্তু সেই ধনত কেৱল এবাৰহে কৰ লাগিছে: লাভাংশ হিচাপে বিতৰণ কৰিলে শ্বেয়াৰধাৰীয়ে তাত নিজৰ স্লেবৰ হাৰত কৰ দিব। সেয়েহে ইয়াত কোম্পানীক ক্ৰমত ৰখা হোৱা নাই।"),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>সঞ্চালকৰ দৰমহা যুক্তিসংগত হ’ব লাগে।</b> প্ৰত্যেকৰ $1 বাদ দিব পৰা বুলি ধৰা হৈছে; মূল্যায়ন বিষয়া (Assessing Officer) এ সম্পৰ্কীয় ব্যক্তিক দিয়া ধন কামৰ তুলনাত বেছি বুলি পালে বেছি অংশ বাদ দিয়া নহয় (ধাৰা 36(2))।"),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "একক মালিকৰ ব্যৱসায় এজন ব্যক্তিৰ, সেয়েহে তাৰ সংখ্যা সম্পূৰ্ণ লাভত এজন ব্যক্তিৰ কৰ। ফাৰ্ম বা কোম্পানীৰ সৈতে পাৰ্থক্যৰ এটা অংশ হৈছে লাভ $1 জন গৰাকীৰ মাজত ভাগ হোৱা।"),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "মূলধনৰ $1 সুত লাভতকৈ বেছি; কেৱল $2 দিয়া বুলি ধৰা হৈছে।"),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "বছৰত $1% তকৈ বেছি সুত ফাৰ্মে বাদ দিব নোৱাৰে, সেয়েহে $2% লোৱা হৈছে।"),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "অংশীদাৰৰ $1 পাৰিশ্ৰমিক $2 ৰ সীমাতকৈ বেছি: ফাৰ্মে $3 বাদ দিয়ে, আৰু বাকীখিনিত ফাৰ্মত কৰ লাগে।"),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "অংশীদাৰৰ পাৰিশ্ৰমিকৰ পিছত ফাৰ্মৰ $1 লোকচান: এই বছৰ তাৰ বাবে কোনো কৰ নাই; লোকচান আগবঢ়াই নিব পাৰি।"),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 দৰমহা লাভতকৈ বেছি; $2 লোৱা হৈছে, সেয়েহে কোম্পানীৰ কোনো কৰযোগ্য লাভ নাই।"),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "স্লেবৰ হাৰ, $1, কেৱল অন্য আয়ৰ কৰৰ ওপৰত"),
    (r"^Slab rates, " + _RG + r"$", "স্লেবৰ হাৰ, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 বা বুক প্ৰফিটৰ $2%, যিটো বেছি"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 বা $3 ৰ $2%, যিটো বেছি, আৰু বাকীখিনিৰ $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, উপকৰসহ"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (প্ৰত্যেকৰ $3 ত কৰ, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "ধাৰা 200: $1%, $2% নিৰ্দিষ্ট অধিভাৰ আৰু উপকৰসহ"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 লৈকে টাৰ্নঅভাৰত $1%, উপকৰসহ"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (প্ৰত্যেকৰ: দৰমহা $3, লাভাংশ $4, $5)"),
]
