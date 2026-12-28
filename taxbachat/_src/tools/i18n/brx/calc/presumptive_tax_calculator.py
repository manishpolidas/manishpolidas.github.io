"""Bodo page brx/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.brx.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="प्रेजाम्पटिभ खाजना (presumptive tax) कैलकुलेटर",
    title=f"प्रेजाम्पटिभ खाजना कैलकुलेटर: 44AD, 44ADA, 44AE, बड़ो रावआव, {Y} | {C.SITE_NAME}",
    desc="फिसा बेपार, पेसा एबा मालनि गाडिनि मोननाय रां लिर: 44AD, 44ADA एबा 44AE आव गनायनाय मुनाफा, मोननै बेबस्थायावबो खाजना आरो सैथो मुनाफाजों रुजुनाय।",
    blurb="44AD, 44ADA एबा 44AE आव गनायनाय मुनाफा आरो मोननै बेबस्थायावबो खाजना।",
    h1="प्रेजाम्पटिभ खाजना (presumptive tax) कैलकुलेटर",
    lede="फिसा बेपारि, लिस्टेड पेसानि मानसि आरो 10 सिम मालनि गाडिनि गिरिफोरा हिसाब बहि दोननायनि सलाव गावनि मोननाय रांनि मोनसे थिक बाहागोआव खाजना "
         "होनो हायो। नोंथांनि मोननाय रां लिर आरो नाय आइनआ बेसेबां मुनाफा गनायो, मोननै बेबस्थायावबो नोंथांनि खाजना बेसेबां, आरो "
         "सैथो मुनाफा घोसना खालामब्ला खम खाजना लागोन नामा।",
    small=f"मोनसे मानसि (individual) नि थाखाय, खाजना बोसोर {Y} नि मोननाय रांजों। बेपारनि लोकसानखौ दरमाहानिफ्राय खमायाखै। " + SHORT,
    secs=[("प्रेजाम्पटिभ खाजना माबोरै हाबा मावो", [
        "हिसाब बहिनिफ्राय मुनाफा दिहुननायनि सलाव नोंथां मोननाय रांनि मोनसे थिक बाहागोखौ मुनाफा होनना घोसना खालामो: बेपाराव 6% एबा 8%, पेसायाव 50%, "
        "एबा मालनि गाडि फ्रोमबोनि थाखाय दानफ्रोम मोनसे थिक रां। खरच आरो डेप्रिसिएसन (depreciation) सिगाङावनो गनायनाय जादों।",
        "बेपार: बेंक, UPI एबा कार्डजों फैनाय रांनि 6% आरो बाकिनि (नगद) 8%। सिमा ₹2 क'टि, एबा नगद 5% एबा खम जायोब्ला ₹3 क'टि।",
        "पेसा (डाक्टर, उकिल, इन्जिनियार, आर्किटेक्ट, एकाउन्टेन्ट बादि): मोननाय रांनि 50%। सिमा ₹50 लाख, एबा नगद 5% एबा खम जायोब्ला ₹75 लाख।",
        "मालनि गाडि: 12,000 किल'निख्रुइ गोरोम गाडिनि थाखाय टन फ्रोमबो दानफ्रोम ₹1,000, बाकि गाडि फ्रोमबोनि थाखाय दानफ्रोम ₹7,500। बोसोराव जेब्लाबो 10 निख्रुइ बांसिन जानो नाङा।",
        "बे मुनाफाया नोंथांनि दरमाहा आरो गुबुन आयजों दाजाबनानै स्लेबनि दरजों खाजना गोनां। आय खाजना आइन, 2025 आव थाम आसारबो दासिम दफा 58 आव दं।"]),
          ("गोसो होनानै नाय", [
        "बेपार एबा पेसायाव प्रेजाम्पटिभ खाजना दंनाय मानसिफोरा गासै एडभान्स खाजनाखौ 15 मार्स 2027 सिम खेबसेयाव होनो हायो; मालनि गाडि दंनायफोरा ब्रै किस्तियाव होयो।",
        "गनायनाय मुनाफानिख्रुइ खम घोसना खालामब्ला आरो गासै आया बेसिक रेहाइनिख्रुइ बांसिन जायोब्ला, हिसाब बहि आरो खाजना अडिट (tax audit) नांगौ (दफा 58(3))।",
        "बेपारनि आय लोगो नोंथां गोदान बेबस्थायाव थायो, समाव फाइल खालामनाय रिटार्नआव गोजाम सायखाखै सिम; गोदानआव फिन फैनाया खेबसेल' हायो।",
        "थाग्रा नङै (non-resident) मानसिया बेपार आरो पेसानि आसार लानो हाया; LLP आरो कम्पानिफोराबो नङा।"])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "गनायनाय मुनाफा", "your actual profit": "नोंथांनि सैथो मुनाफा",
    "not change your tax": "नोंथांनि खाजना सोलायाखै", "5% or less": "5% एबा खम", "more than 5%": "5% निख्रुइ बांसिन",
    "business": "बेपार", "profession": "पेसा", "goods vehicles": "मालनि गाडि", ", salary": ", दरमाहा", ", other income": ", गुबुन आय",
}

E = {
    # shared by the three pages
    "Tax with cess": "सेस (cess) लोगो खाजना", "new regime": "गोदान बेबस्था", "old regime": "गोजाम बेबस्था",
    "Step": "आगान", "How": "माबोरै", "Share": "बाहागो", "All of it": "गासैबो", "Advance tax": "एडभान्स खाजना",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "नोंथांनि हाबा", "What you do": "नोंथां मा मावो",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "पेसा: डाक्टर, उकिल, इन्जिनियार, आर्किटेक्ट, एकाउन्टेन्ट, टेकनिकेल बुद्धि होग्रा, इन्टेरियर डेकरेटर, IT पेसानि मानसि, फिल्म कलाकार, कम्पानि सेक्रेटारि",
    "Business": "बेपार", "Profession": "पेसा", "Vehicles": "मालनि गाडि",
    "Receipts for tax year 2026-27": "खाजना बोसोर 2026-27 नि मोननाय रां",
    "Received by bank, UPI or card": "बेंक, UPI एबा कार्डजों मोननाय",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "बेंक ट्रान्सफार, UPI, कार्ड आरो एकाउन्ट-पेयि चेक, जायखौ बोसोराव एबा रिटार्ननि जोबथा तारिख सिम मोनदों",
    "Received in cash": "नगद मोननाय",
    "Cash, and cheques or drafts that aren’t account payee": "नगद, आरो एकाउन्ट-पेयि नङै चेक एबा ड्राफ्ट",
    "Your goods vehicles": "नोंथांनि मालनि गाडि",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ट्राक, टेम्पो आरो गुबुन मालनि गाडि जायफोरा नोंथांनि, एबा जायखौ नोंथां भारा एबा लिजआव होयो। टेक्सि एबा बास नङा।",
    "Vehicle": "गाडि", "Type": "रोखोम", "Weight": "गोरोम", "Profit taken": "गनायनाय मुनाफा",
    "Gross vehicle weight on the registration certificate": "रेजिस्ट्रेसन सार्टिफिकेट (RC) आव लिरनाय गाडिनि गासै गोरोम",
    "Over 12,000 kg": "12,000 किल'निख्रुइ बांसिन", "12,000 kg or less": "12,000 किल' एबा खम",
    "Gross vehicle weight in tonnes": "गाडिनि गासै गोरोम, टनआव",
    "Heavy vehicles only, for example 16.2": "गोरोम गाडिनि थाखायल', जेरै 16.2",
    "Months you owned it in 2026-27": "2026-27 आव बेसेबां दान बेयो नोंथांनि थादोंमोन",
    "A part of a month counts as a whole month": "दाननि इसे बाहागोखौबो आबुं दान होनना गनायो",
    "Add a vehicle": "गाडि दाजाब",
    "Your actual profit": "नोंथांनि सैथो मुनाफा",
    "Profit from your books, if you keep them": "नोंथांनि हिसाब बहिनिफ्राय मुनाफा, नोंथां दोनोब्ला",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "मोननाय रां बिखावनानै सैथो बेपारनि खरच। लोकसानखौ माइनासआव लिर। मिथियाब्ला लांदां दोन",
    "Your other income, deductions and tax paid": "नोंथांनि गुबुन आय, डिडाकसन आरो होनाय खाजना",
    "Salary for the year": "बोसोरनि दरमाहा",
    "Gross salary, before the standard deduction": "गासै दरमाहा, स्टेन्डार्ड डिडाकसननि सिगां",
    "Interest, rent after its 30% deduction, and the rest": "सुद, 30% डिडाकसननि उनाव भारा, आरो गुबुनफोर",
    "Deductions, old regime only": "डिडाकसनफोर, गोजाम बेबस्था ल'",
    "80C, 80D and the rest": "80C, 80D आरो गुबुनफोर",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D आरो गुबुनफोर (दासिम दफा 123 निफ्राय 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "सिगाङावनो होनाय TDS आरो एडभान्स खाजना",
    "From your AIS or Form 26AS": "नोंथांनि AIS एबा Form 26AS निफ्राय",
    "Do you need a tax audit?": "नोंथांहा खाजना अडिट (tax audit) नांगौमा?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "मालनि गाडि फ्रोमबो दाजाब: बेनि रोखोम, बेनि गोरोम आरो 2026-27 आव बेसेबां दान बेयो नोंथांनि थादोंमोन।",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 नि नोंथांनि टार्नअभार लिर: बेंक, UPI एबा कार्डजों बेसेबां फैदों, आरो नगद बेसेबां।",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 नि नोंथांनि फि लिर: बेंक, UPI एबा कार्डजों बेसेबां फैदों, आरो नगद बेसेबां।",
    "Limit for presumptive tax": "प्रेजाम्पटिभ खाजना: सिमा", "Presumptive profit": "गनायनाय मुनाफा", "No turnover limit for goods vehicles": "मालनि गाडिनि थाखाय टार्नअभारनि सिमा गैया",
    "Up to 12 tonnes": "12 टन सिम", "Up to 10 vehicles at any time.": "जेब्लाबो 10 गाडि सिम।",
    "Not a heavy vehicle.": "गोरोम गाडि नङा।",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 टन एबा खम गासै गोरोमनि गाडिखौ दानफ्रोम ₹7,500 आव गनायो, बेनिखायनो बेखौल' लानाय जादों।",
    "A year has 12 months, so months above 12 are left out.": "बोसोराव 12 दान थायो, बेनिखायनो 12 निख्रुइ बांसिन दानखौ नागारनाय जादों।",
    "Turnover": "टार्नअभार", "Gross receipts": "गासै मोननाय रां",
    "6% of what came in by bank, UPI or card": "बेंक, UPI एबा कार्डजों फैनाय रांनि 6%",
    "8% of what came in cash": "नगद फैनाय रांनि 8%", "The two added together": "मोननैनि दाजाबनाय",
    "Presumptive tax isn’t open to you": "प्रेजाम्पटिभ खाजना (presumptive tax) नोंथांनि थाखाय गैया",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "बेपार एबा पेसानि आसारफोरा थाग्राफोरनि थाखायल'; थाग्रा नङै मानसिफोरा हिसाब बहिनि सैथो मुनाफायाव खाजना होयो।",
    "Keep books instead.": "बेनि सलाव हिसाब बहि दोन।",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "नोंथांनि मुनाफाया नोंथांनि हिसाबआ दिन्थिनायखौल'। मोनसे CA निफ्राय सों नोंथांहा खाजना अडिट (tax audit) बो नांगौ नामा।",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "नोंथांनि मुनाफाया नोंथांनि हिसाबआ दिन्थिनायखौल'। टार्नअभार ₹1 क'टिनिख्रुइ बांसिन जायोब्ला खाजना अडिट (tax audit) नांगौ, एबा ₹10 क'टिनिख्रुइ बांसिन, "
        "नगद मोननाय आरो नगद होनाय मोननैबो 5% एबा खम जायोब्ला: खाजना अडिट नायसंनायजों नाय।",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "नोंथांनि मुनाफाया नोंथांनि हिसाबआ दिन्थिनायखौल', आरो ₹50 लाखनिख्रुइ बांसिन मोननाय रांआव खाजना अडिट (tax audit) नांगौ।",
    "Enter your actual profit to see the tax on it.": "बेनि खाजना नायनो नोंथांनि सैथो मुनाफा लिर।",
    "TDS and advance tax paid": "होनाय TDS आरो एडभान्स खाजना", "Advance tax still to pay": "दासिम होनो बाकि एडभान्स खाजना",
    "Tax still to pay, no advance tax needed": "होनो बाकि खाजना, एडभान्स खाजना नांगौ नङा",
    "Less TDS and advance tax paid": "खमाय: होनाय TDS आरो एडभान्स खाजना",
    "Advance tax to pay": "होनांगौ एडभान्स खाजना", "Left to pay with your return": "रिटार्नजों होनो बाकि",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "प्रेजाम्पटिभ खाजनायाव बेयो 15 मार्स 2027 सिम होनांगौमोन; खम जायोब्ला सुद लागोनो हायो",
    "All by 15 March 2027 on presumptive tax": "प्रेजाम्पटिभ खाजनायाव गासैबो 15 मार्स 2027 सिम",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 जुन, सेप्टेम्बर, डिसेम्बर आरो मार्स सिम 15%, 45%, 75% आरो 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 निख्रुइ खम, बेनिखायनो एडभान्स खाजना नङा",
    "TDS is more than the tax": "TDS आ खाजनानिख्रुइ बांसिन",
    "The old regime costs less.": "गोजाम बेबस्थायाव खाजना खम।",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "बेपारनि आय लोगो नोंथां गोदान बेबस्थायाव थायो, जोबथा तारिख सिम फाइल खालामनाय रिटार्नआव गोजाम बेबस्था सायखाखै सिम (गोजाम आइनआव Form 10-IEA; "
        "दासिम बे सायखनाया रिटार्नआवल' जायो), आरो गोदान बेबस्थायाव नोंथां खेबसेल' फिन फैनो हायो।",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "देरिआव होनाय एडभान्स खाजनायाव 1% सुद लागो; 31 मार्सनि उनाव होनाय सिम दानफ्रोम 1% लागो।",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "गाडि $1"),
    (r"^Vehicle (\d+), heavy$", "गाडि $1, गोरोम"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "गाडि $1, गोरोम, $2 टन"),
    (r"^Vehicle (\d+), not heavy$", "गाडि $1, गोरोम नङा"),
    (r"^([\d.]+) tonnes$", "$1 टन"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 टन × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "गाडि $1 $2 आव बेसेबां दान नोंथांनि थादोंमोन, बेखौ लिर।"),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "गाडि $1 नि गासै गोरोम टनआव लिर।"),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "बे आसारआ बोसोरनि गासै समाव 10 एबा खम गाडि दंनाय मानसिफोरनि थाखायल'। बे $1 गाडिया थार, लोगोसे जेब्लाबो 10 निख्रुइ बांसिन थायाखैब्ला।"),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "नोंथां $1 मालनि गाडि लिरदों। बे आसारआ बोसोरनि जेबो समाव 10 एबा खम गाडि दंनाय मानसिफोरनि थाखायल', बेनिखायनो लोगोसे 10 निख्रुइ बांसिन थाखांब्ला बेयो मोनाखै।"),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "बेयाव नगद $1, $2, बेनिखायनो सिमाया $3"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 नि 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "नोंथांनि टार्नअभारआ $1, जाय $2 नि सिमानिख्रुइ बांसिन।"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "नोंथांनि टार्नअभारआ $1, जाय $2 नि सिमानिख्रुइ बांसिन; बे सिमाया लागो मानोना 5% निख्रुइ बांसिन रां नगदआव फैदों।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "नोंथांनि मोननाय रांआ $1, जाय $2 नि सिमानिख्रुइ बांसिन।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "नोंथांनि मोननाय रांआ $1, जाय $2 नि सिमानिख्रुइ बांसिन; बे सिमाया लागो मानोना 5% निख्रुइ बांसिन रां नगदआव फैदों।"),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 नि थाखाय प्रेजाम्पटिभ खाजना (presumptive tax) आंनि थाखाय गैया।"),
    (r"^Your tax: <em>" + A + r"</em>$", "नोंथांनि खाजना: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "नोंथांनि खाजना: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$2 आव $1, $3 बेबस्थायाव, जाय $5 बेबस्थानिख्रुइ $4 खम।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$2 आव $1, मोननै बेबस्थायावबो समान।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$2 आव $1। जेबो बेबस्थायाव खाजना गैया।"),
    (r"^Tax, (new|old) regime$", "खाजना, $1 बेबस्था"),
    (r"^Tax in the (new|old) regime$", "$1 बेबस्थायाव खाजना"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "नोंथांनि $1 नि मुनाफा$2$3, स्लेबनि दरजों"),
    (r"^Your books show less: " + A + r"\.$", "नोंथांनि हिसाबआ खम दिन्थियो: $1।"),
    (r"^cut your tax by " + A + r"$", "नोंथांनि खाजना $1 खमगोन"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "नोंथांहा हिसाब बहि दोननांगोन आरो खाजना अडिट (tax audit) खालामनांगोन, मानोना नोंथांनि गासै आया $1, जाय $2 नि बेसिक रेहाइनिख्रुइ बांसिन (दफा 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "नोंथांहा हिसाब बहि दोननांगोन; अडिट नङा, मानोना नोंथांनि गासै आया $1 नि बेसिक रेहाइनि सिङाव दं"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 नि सलाव बेखौ घोसना खालामब्ला $2, नाथाय $3। नोंथां सिगांनि मोनबा बोसोरनि जायखिजाया बोसोराव बे आसार लादोंमोनब्ला, उननि मोनबा बोसोरबो बेखौ लानो हाया।"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 नि सलाव बेखौ घोसना खालामब्ला $2, नाथाय $3।"),
    (r"^Your books show more: " + A + r"\.$", "नोंथांनि हिसाबआ बांसिन दिन्थियो: $1।"),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "नोंथांनि सैथो मोननाय जेसेबांबो जायोब्लाबो, आसारआ $1 खौ नोंथांनि मुनाफा होनना गनायो; नोंथां सानोब्ला बांसिन घोसना खालामनो हायो।"),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 सिम: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 सिम"),
    (r"^(\d+%) in all$", "गासै $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 सिम"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "देरि: जोबथा तारिख गोजोबबाय, आरो देरि रिटार्नखौ $1 सिम फाइल खालामनो हायो, ₹1,000 नि फिजों, एबा आय ₹5 लाखनिख्रुइ बांसिन जायोब्ला ₹5,000 जों"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "हिसाब बहि एबा अडिट नांगौ नङा, नोंथां खमैबो $1 घोसना खालामोब्ला। $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "हिसाब बहि एबा अडिट नांगौ नङा। $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "नोंथांनि गासै आया $1 सिम जायोब्ला, गुसु समनि केपिटेल गेइन गैयाब्ला, मोननैनिख्रुइ बांसिन न गैयाब्ला आरो आबादनि आया $2 निख्रुइ बांसिन नङाब्ला, "
     "ITR-4 (सुगम) फाइल खालाम (बाकि सर्तफोरखौ $3ITR फर्म नागिरग्रा$4 नायसंयो); नङाब्ला ITR-3, $5।"),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 लाखनिख्रुइ बांसिन टार्नअभार: $1GST रेजिस्ट्रेसन नायसंनाय$2 जों नाय नोंथांहा GST रेजिस्ट्रेसन नांगौ नामा।"),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 लाखनिख्रुइ बांसिन टार्नअभार: मणिपुर, मिजोराम, नागालेण्ड आरो त्रिपुरायाव सेवा होनाय बेपारहा ₹10 लाखनिफ्राय GST रेजिस्ट्रेसन नांगौ; $1GST रेजिस्ट्रेसन नायसंनाय$2 जों नाय।"),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 नि थाखाय आंनि गनायनाय मुनाफा $2। आंनि आय खाजना: $4 बेबस्थायाव $3।"),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "आंनि आय खाजना: $2 बेबस्थायाव $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "दुकान, फालांगि, वार्कशप, जाग्रा दुकान एबा ठिका हाबा: बेपार सायख। नोंथांनि गावनि ट्राक एबा टेम्पो: मालनि गाडि सायख।",
})
