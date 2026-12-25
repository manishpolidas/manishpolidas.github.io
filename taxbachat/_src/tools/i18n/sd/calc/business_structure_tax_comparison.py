"""Sindhi page hi/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.sd.ui import SHORT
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
    name="پروپرائيٽر، فرم يا ڪمپني: ٽيڪس جي ڀيٽ",
    title=f"پروپرائيٽر، فرم يا ڪمپني: ٽيڪس جي ڀيٽ، {Y} | {C.SITE_NAME}",
    desc=f"هڪ ئي ڪاروباري نفعي تي {Y} جو انڪم ٽيڪس ڏسو: اڪيلي مالڪ، ڀائيواري فرم يا LLP، ۽ خانگي ڪمپني طور، مالڪن جي "
         "پئسا ڪڍڻ جي ٽيڪس سميت.",
    blurb="هڪ ئي ڪاروباري نفعي تي اڪيلي مالڪ، ڀائيواري فرم يا LLP، ۽ ننڍي خانگي ڪمپني جو ٽيڪس، مالڪن جي پئسا ڪڍڻ جي ٽيڪس سميت.",
    h1="پروپرائيٽر، فرم يا ڪمپني: ٽيڪس جي ڀيٽ",
    lede=f"هڪ سال جو ڪاروباري نفعو وجهو. ٽيڪس سال {Y} جو ٽيڪس ڏسو: جيڪڏهن توهان اهو پاڻ اڪيلي مالڪ (sole proprietor) طور هلايو، "
         "ڀائيواري فرم يا LLP طور، يا ننڍي خانگي ڪمپني طور، مالڪن جي پئسا ڪڍڻ تي لڳندڙ ٽيڪس سميت. رڳو ٽيڪس "
         "ڳڻيو ويو آهي، هر ڍانچي جا ٻيا خرچ نه.",
    small="هي معلومات آهي، صلاح نه؛ انڪم ٽيڪس کاتو يا ڪو سرڪاري ادارو ناهي. رڳو انڪم ٽيڪس ڳڻيو ويو آهي: تعميل، آڊٽ، حساب ڪتاب ۽ "
          "ذميواري (liability) نه. هر مالڪ رهاڪو فرد مڃيو ويو آهي، برابر حصي ۽ هڪ جهڙي ٻي آمدني سان، ۽ هر مالڪ سستو "
          "نظام چونڊي ٿو. ڪاروبار جو ڍانچو چونڊڻ يا بدلائڻ کان اڳ چارٽرڊ اڪائونٽنٽ سان ملو. " + SHORT,
    secs=[("هر ڍانچي جو حساب ڪيئن ٿئي ٿو", [
        "اڪيلو مالڪ: سڄو نفعو توهان جي ڪاروباري آمدني آهي، سستي نظام ۾ توهان جي سليب جي شرحن تي. جيڪڏهن ٽرن اوور اندازي واري ٽيڪس اسڪيم "
        "(presumptive scheme) ۾ اچي ٿو ۽ ان جو نفعو (ٽرن اوور جو 6% يا 8%، پيشي جي وصولي جو 50%) توهان جي اصل نفعي کان گهٽ "
        "آهي، ته اهو انگ به ڏيکاريو وڃي ٿو.",
        f"فرم يا LLP: فرم سرمائي تي وياج ({R['intMax']}% تائين) ۽ ڪم ڪندڙ ڀائيوارن جي پگهار سيڪشن 35(e) جي حد تائين گهٽائي ٿي: "
        f"بڪ پرافٽ جي پهرين {_inr(R['slab'])} تي {_inr(R['floor'])} يا {R['pct1']}%، جيڪو وڌيڪ هجي، ۽ باقي جو {R['pct2']}%. "
        f"فرم بچيل رقم تي {_FIRM_R} (۽ سيس) ڀري ٿي؛ ڀائيوار پگهار ۽ وياج تي پنهنجي سليب جي شرحن تي (سيڪشن 26(2)(g))؛ نفعي ۾ "
        "انهن جو حصو ٽيڪس کان آزاد آهي (Schedule III، نمبر 2).",
        f"ڪمپني: ڪمپني ڊائريڪٽرن جي پگهار گهٽائي ٿي ۽ باقي تي سيڪشن 200 هيٺ {_C2_R} (سيس ۽ سرچارج سميت {_C2_ALL}) ڀري ٿي، يا "
        "عام شرح، جيڪڏهن گهٽ هجي. ان جي ٽيڪس کان پوءِ بچيل پئسو ڊيويڊنڊ (dividend) طور ورهايو وڃي ٿو يا ڪمپني ۾ رهي ٿو. ڊائريڪٽر پگهار "
        "(معياري ڪٽوتي کان پوءِ) ۽ ڊيويڊنڊ تي پنهنجي سليب جي شرحن تي ٽيڪس ڀرين ٿا. جيڪڏهن توهان پگهار نه وجهو ته بنا پگهار کان سڄي نفعي تائين، 1% جي "
        "قدمن ۾ هر ورهاست آزمائي وڃي ٿي.",
        "ڀيٽ: ڪل رقم ڪاروبار تي ٽيڪس ۽ ان سبب مالڪن تي لڳل اضافي ٽيڪس آهي. ڪمپني ۾ رکيل پئسي تي رڳو هڪ ڀيرو ٽيڪس لڳو آهي، "
        "تنهنڪري ان کي الڳ ڏيکاريو وڃي ٿو: ورهائڻ تي وڌيڪ ٽيڪس لڳندو."]),
          ("وڌيڪ ڇا ڄاڻجي", [
        "هي رڳو انڪم ٽيڪس جي ڀيٽ آهي. رجسٽريشن، ڪمپني يا LLP جي سالياني فائلنگ ۽ آڊٽ، حساب ڪتاب جي في، GST ۽ LLP يا ڪمپني مان "
        "ملندڙ محدود ذميواري ان ۾ شامل ناهن، ۽ اڪثر ٽيڪس جي فرق کان وڌيڪ اهميت رکن ٿيون.",
        f"ڪمپني هميشه سستي ناهي: {_C2_ALL} جي شرح رڳو ڪمپني ۾ رکيل پئسي تي آهي. ڊيويڊنڊ طور ورهائڻ تي شيئر هولڊر ان تي وري "
        "سليب جي شرح سان ٽيڪس ڀري ٿو (سيڪشن 92(2)(a)).",
        "شيئر هولڊر ڊائريڪٽر جي پگهار ڪم موجب مناسب هئڻ گهرجي. لاڳاپيل ماڻهوءَ کي ڏنل ادائگي جيڪڏهن ٽيڪس آفيسر کي گهڻي لڳي ته "
        "اها نٿي گهٽجي (سيڪشن 36(2)، پراڻو 40A(2)).",
        "سيڪشن 200 جو اختيار هڪ ڀيرو وٺڻ کان پوءِ واپس نٿو ٿئي، ۽ ڪمپني ان لاءِ گهڻيون خاص ڪٽوتيون ڇڏي ٿي. فرم ۽ ڪمپني "
        "جون شرحون فنانس ايڪٽ 2026 موجب آهن.",
        "LLP تي انڪم ٽيڪس فرم وانگر ئي لڳي ٿو. ڪاروبار جي اندازي واري ٽيڪس اسڪيم LLP لاءِ ناهي؛ هي ڪيلڪيوليٽر اها رڳو اڪيلي مالڪ "
        "لاءِ ڏيکاري ٿو.",
        "رڳو ٽيڪس لاءِ ڍانچو نه بدلايو: بدلائڻ جا پنهنجا خرچ ۽ ٽيڪس جا نتيجا آهن. هن کي پهرين نظر سمجهو ۽ انگ چارٽرڊ اڪائونٽنٽ "
        "وٽ وٺي وڃو."])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Sindhi)
    "Sole proprietor": "اڪيلو مالڪ (sole proprietor)", "Sole proprietor (presumptive)": "اڪيلو مالڪ (اندازي وارو ٽيڪس)",
    "Firm or LLP": "فرم يا LLP", "Private company": "خانگي ڪمپني",
    "sole proprietor": "اڪيلي مالڪ", "sole proprietor (presumptive)": "اڪيلو مالڪ (اندازي وارو ٽيڪس)",
    "firm or LLP": "فرم يا LLP", "firm or llp": "فرم يا LLP", "private company": "خانگي ڪمپني",
    "Receipts": "وصوليون",
    " with surcharge and marginal relief": " سرچارج (surcharge) ۽ مارجنل رليف سان",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "ڪاروبار", "Profit a year, before paying the owners": "سال جو نفعو، مالڪن کي ادائگي کان اڳ",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "وصولي گهٽ ڪاروباري خرچ، مالڪن کي ڪنهن به پگهار، ڀائيوارن جي ادائگي يا وياج کان اڳ",
    "How many owners": "ڪيترا مالڪ",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "فرم ۾ ڪم ڪندڙ ڀائيوار، يا ڪمپني ۾ شيئرن جا مالڪ ڊائريڪٽر. اڪيلي مالڪ واري ڪاروبار ۾ هميشه هڪ هوندو آهي.",
    "Each owner’s own position": "هر مالڪ جي پنهنجي حالت", "Each owner’s other income": "هر مالڪ جي ٻي آمدني",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "وياج، 30% ڪٽوتي کان پوءِ ڪرايو ۽ باقي. هر مالڪ لاءِ ساڳي ورتي وئي آهي",
    "Each owner’s deductions, old regime only": "هر مالڪ جون ڪٽوتيون، رڳو پراڻي نظام ۾",
    "Presumptive tax for the sole proprietor": "اڪيلي مالڪ لاءِ اندازي وارو ٽيڪس",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "اختياري: اندازي واري ٽيڪس اسڪيم ڏسڻ لاءِ (پراڻا 44AD ۽ 44ADA)",
    "What the business does": "ڪاروبار ڇا ڪري ٿو",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "پيشو: لسٽ ۾ ڏنل، جهڙوڪ ڊاڪٽر، وڪيل، انجنيئر، آرڪيٽيڪٽ، اڪائونٽنٽ ۽ ٽيڪنيڪل صلاحڪار",
    "Turnover or gross receipts": "ٽرن اوور يا ڪل وصولي", "Of which received in cash": "جنهن مان نقد ۾ مليل",
    "The firm or LLP": "فرم يا LLP", "Optional: partners’ pay and interest": "اختياري: ڀائيوارن جي ادائگي ۽ وياج",
    "Pay to working partners, all of them": "ڪم ڪندڙ ڀائيوارن کي ادائگي، سڀني جي",
    "Leave blank to use the most the firm can deduct": "فرم جيترو وڌ ۾ وڌ گهٽائي سگهي ٿي اهو وٺڻ لاءِ خالي ڇڏيو",
    "Partners’ capital, all of them": "ڀائيوارن جو سرمايو، سڀني جو", "For interest on capital": "سرمائي تي وياج لاءِ",
    "Interest on capital, % a year": "سرمائي تي وياج، سال جو %",
    "The company": "ڪمپني", "Optional: salary, dividend or keep it in": "اختياري: پگهار، ڊيويڊنڊ يا ڪمپني ۾ رکو",
    "Salary to directors, all of them, a year": "ڊائريڪٽرن جي پگهار، سڀني جي، سال جي",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "پگهار ۽ ڊيويڊنڊ جي هر ورهاست آزمائڻ ۽ سڀ کان گهٽ ٽيڪس واري وٺڻ لاءِ خالي ڇڏيو",
    "Profit left after the company’s tax": "ڪمپني جي ٽيڪس کان پوءِ بچيل نفعو",
    "Paid out as dividend": "ڊيويڊنڊ طور ورهايل", "Kept in the company": "ڪمپني ۾ رکيل",
    "Partner salary and interest a firm can deduct": "ڀائيوارن جي پگهار ۽ وياج جيڪو فرم گهٽائي سگهي ٿي",
    "Presumptive tax calculator": "اندازي واري ٽيڪس جو ڪيلڪيوليٽر", "Dividend tax calculator": "ڊيويڊنڊ ٽيڪس ڪيلڪيوليٽر",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "هڪ سال جو ڪاروباري نفعو وجهو، مالڪن کي ادائگي کان اڳ. هي نفعي تي ٽيڪس جي ڀيٽ ڪري ٿو، تنهنڪري صفر کان مٿي انگ وجهو.",
    "Sole proprietor": "اڪيلو مالڪ", "Firm or LLP": "فرم يا LLP", "Private company": "خانگي ڪمپني",
    "Business income": "ڪاروباري آمدني", "Money with you": "توهان وٽ بچيل پئسو",
    "Firm’s tax": "فرم جو ٽيڪس", "Partners’ tax": "ڀائيوارن جو ٽيڪس", "Money with partners": "ڀائيوارن وٽ پئسو",
    "Company’s tax": "ڪمپني جو ٽيڪس", "Directors’ tax": "ڊائريڪٽرن جو ٽيڪس", "Money with directors": "ڊائريڪٽرن وٽ پئسو",
    "Profit": "نفعو", "Owners": "مالڪ",
    "Sole proprietor, on actual profit": "اڪيلو مالڪ، اصل نفعي تي", "Sole proprietor, presumptive": "اڪيلو مالڪ، اندازي وارو",
    "Firm or LLP, firm and partners together": "فرم يا LLP، فرم ۽ ڀائيوار گڏ",
    "Private company, company and directors together": "خانگي ڪمپني، ڪمپني ۽ ڊائريڪٽر گڏ",
    "Kept in the company, taxed once": "ڪمپني ۾ رکيل، هڪ ڀيرو ٽيڪس ٿيل",
    "Your turnover is less than your profit. Check the two figures.": "توهان جو ٽرن اوور توهان جي نفعي کان گهٽ آهي. ٻئي انگ جانچيو.",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>هڪ مالڪ سان فرم نٿي ٿئي.</b> ڀائيواري لاءِ گهٽ ۾ گهٽ ٻه ڀائيوار گهرجن. اها ڏسڻ لاءِ 2 يا وڌيڪ مالڪ وجهو.",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "رڳو انڪم ٽيڪس ڳڻي ٿو. رجسٽريشن، سالياني فائلنگ، آڊٽ، حساب ڪتاب جي في، GST ۽ ذميواري نه ڳڻيون ويون آهن، ۽ اڪثر چونڊ اهي ئي طئي ڪن ٿيون.",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "معلومات، صلاح نه؛ انڪم ٽيڪس کاتو ناهي. شرحون: فنانس ايڪٽ 2026 ۽ انڪم ٽيڪس ايڪٽ 2025 جو سيڪشن 200.",
    "Sole proprietor: business income": "اڪيلو مالڪ: ڪاروباري آمدني", "The whole profit, taxed to one owner": "سڄو نفعو، هڪ مالڪ تي ٽيڪس",
    "Sole proprietor: tax": "اڪيلو مالڪ: ٽيڪس",
    "Sole proprietor, presumptive: profit taken": "اڪيلو مالڪ، اندازي وارو: ورتل نفعو",
    "6% of receipts by bank or UPI, 8% of cash": "بئنڪ يا UPI ذريعي وصولي جو 6%، نقد جو 8%",
    "50% of gross receipts": "ڪل وصولي جو 50%", "Sole proprietor, presumptive: tax": "اڪيلو مالڪ، اندازي وارو: ٽيڪس",
    "Firm: interest on capital": "فرم: سرمائي تي وياج", "Firm: book profit": "فرم: بڪ پرافٽ", "Profit less interest": "نفعو گهٽ وياج",
    "Firm: limit on partners’ pay": "فرم: ڀائيوارن جي ادائگي جي حد", "Firm: partners’ pay deducted": "فرم: گهٽايل ڀائيوارن جي ادائگي",
    "The most it can deduct, up to the book profit": "جيترو وڌ ۾ وڌ گهٽائي سگهي، بڪ پرافٽ تائين",
    "What you entered, up to the limit": "جيڪو توهان وڌو، حد تائين", "Firm: taxable profit": "فرم: ٽيڪس لائق نفعو",
    "Book profit less partners’ pay": "بڪ پرافٽ گهٽ ڀائيوارن جي ادائگي", "Firm: tax": "فرم: ٽيڪس",
    "Partners: tax on pay and interest": "ڀائيوار: ادائگي ۽ وياج تي ٽيڪس", "Partners: share of profit": "ڀائيوار: نفعي ۾ حصو",
    "Tax-free in their hands": "انهن جي هٿن ۾ ٽيڪس کان آزاد",
    "Company: directors’ salary": "ڪمپني: ڊائريڪٽرن جي پگهار", "The split with the least tax, of every 1% step": "هر 1% قدم مان سڀ کان گهٽ ٽيڪس واري ورهاست",
    "What you entered": "جيڪو توهان وڌو", "Company: taxable profit": "ڪمپني: ٽيڪس لائق نفعو", "Profit less salary": "نفعو گهٽ پگهار",
    "Company: tax": "ڪمپني: ٽيڪس", "Normal rate with cess": "سيس سان عام شرح",
    "Company: tax at the normal rate, for comparison": "ڪمپني: عام شرح تي ٽيڪس، ڀيٽ لاءِ",
    "Company: profit kept after its tax": "ڪمپني: ٽيڪس کان پوءِ رکيل نفعو", "Not paid out this year": "هن سال نه ورهايو ويو",
    "Company: dividend paid out": "ڪمپني: ورهايل ڊيويڊنڊ", "All the profit left after its tax": "ٽيڪس کان پوءِ بچيل سڄو نفعو",
    "Directors: tax on salary and dividend": "ڊائريڪٽر: پگهار ۽ ڊيويڊنڊ تي ٽيڪس",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 مارچ $1 تي عمر"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "سڄو، ٽيڪس سال $1 لاءِ"),
    (r"^The firm can deduct up to (\d+)% simple$", "فرم $1% تائين سادو وياج گهٽائي سگهي ٿي"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "سڀ کان گهٽ ٽيڪس، $1 طور: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 طور ٽيڪس: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 جي نفعي تي، $2 کان سال ۾ $1 گهٽ."),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>اندازي واري ٽيڪس اسڪيم نٿي ملي.</b> $2 جو $1 اسڪيم جي $3 واري حد کان وڌيڪ آهي."),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>هتي اندازي واري ٽيڪس مان فائدو ناهي.</b> اسڪيم توهان جو نفعو گهٽ ۾ گهٽ $1 مڃي ٿي، جيڪو توهان جي $2 کان وڌيڪ آهي. ان کان گهٽ ڏيکارڻ لاءِ "
     "حساب ڪتاب جا ڪتاب (books of account) گهرجن، ۽ شايد آڊٽ به."),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>ڪمپني $1 پاڻ وٽ رکي ٿي.</b> اڃا تائين ان جو ٽيڪس $2 آهي، پر ان پئسي تي رڳو هڪ ڀيرو ٽيڪس لڳو آهي: ڊيويڊنڊ طور ورهائڻ تي شيئر هولڊر "
     "ان تي پنهنجي سليب جي شرحن سان ٽيڪس ڀريندا. تنهنڪري هتي ڪمپني کي ترتيب ۾ نه رکيو ويو آهي."),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>ڊائريڪٽرن جي پگهار مناسب هئڻ گهرجي.</b> هر هڪ جو $1 گهٽجڻ لائق مڃيو ويو آهي؛ ٽيڪس آفيسر (Assessing Officer) کي لاڳاپيل ماڻهوءَ "
     "جي ادائگي ڪم موجب گهڻي لڳي، ته وڌيڪ حصو نٿو گهٽجي (سيڪشن 36(2))."),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "اڪيلي مالڪ جو ڪاروبار هڪ ماڻهوءَ جو هوندو آهي، تنهنڪري ان جو انگ سڄي نفعي تي هڪ ماڻهوءَ جو ٽيڪس آهي. فرم يا ڪمپني کان فرق جو هڪ حصو "
     "نفعي جو $1 مالڪن ۾ ورهائجڻ آهي."),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "سرمائي تي $1 جو وياج نفعي کان وڌيڪ آهي؛ رڳو $2 ڏنل مڃيو ويو آهي."),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "سال ۾ $1% کان مٿي وياج فرم نٿي گهٽائي سگهي، تنهنڪري $2% ورتو ويو آهي."),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "ڀائيوارن جي $1 جي ادائگي $2 جي حد کان وڌيڪ آهي: فرم $3 گهٽائي ٿي، ۽ باقي تي فرم ۾ ٽيڪس لڳي ٿو."),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "ڀائيوارن جي ادائگي کان پوءِ فرم کي $1 جو نقصان آهي: هن سال ان تي ڪو ٽيڪس ناهي؛ نقصان اڳتي کڻي سگهجي ٿو."),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 جي پگهار نفعي کان وڌيڪ آهي؛ $2 ورتي وئي آهي، تنهنڪري ڪمپني جو ڪو ٽيڪس لائق نفعو ناهي."),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "سليب جون شرحون، $1، رڳو ٻي آمدني تي ٽيڪس کان مٿي"),
    (r"^Slab rates, " + _RG + r"$", "سليب جون شرحون، $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 يا بڪ پرافٽ جو $2%، جيڪو وڌيڪ هجي"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 يا $3 جو $2%، جيڪو وڌيڪ هجي، ۽ باقي جو $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2، سيس سميت"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (هر هڪ تي $3 جو ٽيڪس، $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "سيڪشن 200: $1%، $2% جي هڪ مشت سرچارج ۽ سيس سان"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 تائين جي ٽرن اوور تي $1%، سيس سميت"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (هر هڪ: پگهار $3، ڊيويڊنڊ $4، $5)"),
]
