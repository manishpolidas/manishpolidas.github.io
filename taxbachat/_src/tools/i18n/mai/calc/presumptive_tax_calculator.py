"""Maithili page mai/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.mai.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="अनुमानित कर (presumptive tax) कैलकुलेटर",
    title=f"अनुमानित कर कैलकुलेटर: 44AD, 44ADA, 44AE, मैथिलीमे, {Y} | {C.SITE_NAME}",
    desc="छोट कारोबार, पेशा वा माल गाड़ीक प्राप्ति भरू: 44AD, 44ADA वा 44AE मे मानल गेल मुनाफा, दुनू व्यवस्थामे कर आ असल मुनाफासँ तुलना।",
    blurb="44AD, 44ADA वा 44AE मे मानल गेल मुनाफा आ दुनू व्यवस्थामे कर।",
    h1="अनुमानित कर (presumptive tax) कैलकुलेटर",
    lede="छोट कारोबारी, सूचीबद्ध पेशेवर आ 10 धरि माल गाड़ीक मालिक खाता-बही रखबाक बदला अपन प्राप्तिक एक तय भाग पर कर भरि सकैत छथि। अपन प्राप्ति भरू आ देखू जे कानून कतेक मुनाफा मानैत अछि, दुनू व्यवस्थामे अहाँक कर कतेक अछि, आ की असल मुनाफा घोषित करबामे कम कर लागत।",
    small=f"एक व्यक्ति (individual) लेल, कर वर्ष {Y} क प्राप्तिक संग। कारोबारक घाटा दरमाहासँ नहि घटाओल गेल अछि। " + SHORT,
    secs=[("अनुमानित कर कोना काज करैत अछि", [
        "खाता-बहीसँ मुनाफा निकालबाक बदला अहाँ प्राप्तिक एक तय भाग मुनाफा घोषित करैत छी: कारोबारमे 6% वा 8%, पेशामे 50%, वा प्रत्येक माल गाड़ी लेल सभ मास एक तय रकम। खर्च आ मूल्यह्रास (depreciation) पहिनहि मानल अछि।",
        "कारोबार: बैंक, UPI वा कार्डसँ आयल रकमक 6% आ बाँकी (नगद) क 8%। सीमा ₹2 करोड़, वा ₹3 करोड़ जँ नगद 5% वा कम हो।",
        "पेशा (डॉक्टर, वकील, इंजीनियर, आर्किटेक्ट, अकाउंटेंट आदि): प्राप्तिक 50%। सीमा ₹50 लाख, वा ₹75 लाख जँ नगद 5% वा कम हो।",
        "माल गाड़ी: 12,000 किलोसँ भारी गाड़ी लेल प्रत्येक टन सभ मास ₹1,000, बाँकी प्रत्येक गाड़ी लेल सभ मास ₹7,500। सालमे कहियो 10 सँ बेसी नहि हो।",
        "ई मुनाफा अहाँक दरमाहा आ आन आयमे जुड़ि क' स्लैब दर पर करयोग्य अछि। आयकर अधिनियम, 2025 मे तीनू योजना आब धारा 58 मे अछि।"]),
          ("ध्यान राखू", [
        "कारोबार वा पेशा पर अनुमानित कर बला पूरा अग्रिम कर 15 मार्च 2027 धरि एके बेरमे भरि सकैत छथि; माल गाड़ी बला चारि किस्तमे भरैत छथि।",
        "मानल गेल मुनाफासँ कम घोषित करी आ कुल आय मूल छूटसँ ऊपर हो, तँ खाता-बही आ कर ऑडिट (tax audit) जरूरी अछि (धारा 58(3))।",
        "कारोबारक आयक संग अहाँ नव व्यवस्थामे रहैत छी, जा धरि समय पर भरल रिटर्नमे पुरान नहि चुनी; नवमे घुरब मात्र एक बेर भ' सकैत अछि।",
        "अनिवासी (non-resident) कारोबार आ पेशाक योजना नहि ल' सकैत छथि; LLP आ कंपनी सेहो नहि।"])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "मानल गेल मुनाफा", "your actual profit": "अहाँक असल मुनाफा",
    "not change your tax": "अहाँक कर नहि बदलत", "5% or less": "5% वा कम", "more than 5%": "5% सँ बेसी",
    "business": "कारोबार", "profession": "पेशा", "goods vehicles": "माल गाड़ी", ", salary": ", दरमाहा", ", other income": ", आन आय",
}

E = {
    # shared by the three pages
    "Tax with cess": "उपकर (cess) सहित कर", "new regime": "नव व्यवस्था", "old regime": "पुरान व्यवस्था",
    "Step": "डेग", "How": "कोना", "Share": "भाग", "All of it": "पूरा", "Advance tax": "अग्रिम कर",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "अहाँक काज", "What you do": "अहाँ की करैत छी",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "पेशा: डॉक्टर, वकील, इंजीनियर, आर्किटेक्ट, अकाउंटेंट, तकनीकी सलाहकार, इंटीरियर डेकोरेटर, IT पेशेवर, फिल्म कलाकार, कंपनी सचिव",
    "Business": "कारोबार", "Profession": "पेशा", "Vehicles": "माल गाड़ी",
    "Receipts for tax year 2026-27": "कर वर्ष 2026-27 क प्राप्ति",
    "Received by bank, UPI or card": "बैंक, UPI वा कार्डसँ भेटल",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "बैंक ट्रांसफर, UPI, कार्ड आ अकाउंट-पेयी चेक, जे सालमे वा रिटर्नक अंतिम तारीख धरि भेटल",
    "Received in cash": "नगद भेटल",
    "Cash, and cheques or drafts that aren’t account payee": "नगद, आ एहन चेक वा ड्राफ्ट जे अकाउंट-पेयी नहि अछि",
    "Your goods vehicles": "अहाँक माल गाड़ी",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ट्रक, टेम्पो आ आन माल गाड़ी जे अहाँक अछि, वा जकरा अहाँ भाड़ा वा लीज पर दैत छी। टैक्सी वा बस नहि।",
    "Vehicle": "गाड़ी", "Type": "किस्म", "Weight": "वजन", "Profit taken": "मानल गेल मुनाफा",
    "Gross vehicle weight on the registration certificate": "पंजीकरण प्रमाणपत्र (RC) पर लिखल कुल वाहन वजन",
    "Over 12,000 kg": "12,000 किलोसँ बेसी", "12,000 kg or less": "12,000 किलो वा कम",
    "Gross vehicle weight in tonnes": "कुल वाहन वजन, टनमे",
    "Heavy vehicles only, for example 16.2": "मात्र भारी गाड़ी लेल, जेना 16.2",
    "Months you owned it in 2026-27": "2026-27 मे कतेक मास ई अहाँक रहल",
    "A part of a month counts as a whole month": "मासक किछुओ भाग पूरा मास गनल जाइत अछि",
    "Add a vehicle": "गाड़ी जोड़ू",
    "Your actual profit": "अहाँक असल मुनाफा",
    "Profit from your books, if you keep them": "अहाँक खाता-बहीसँ मुनाफा, जँ अहाँ राखैत छी",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "प्राप्ति घटाउ असल कारोबारी खर्च। घाटा माइनसमे भरू। नहि बुझल हो तँ खाली छोड़ू",
    "Your other income, deductions and tax paid": "अहाँक आन आय, कटौती आ भरल कर",
    "Salary for the year": "सालक दरमाहा",
    "Gross salary, before the standard deduction": "कुल दरमाहा, मानक कटौतीसँ पहिने",
    "Interest, rent after its 30% deduction, and the rest": "सूद, 30% कटौतीक बाद भाड़ा, आ बाँकी",
    "Deductions, old regime only": "कटौती, मात्र पुरान व्यवस्था",
    "80C, 80D and the rest": "80C, 80D आ बाँकी",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D आ बाँकी (आब धारा 123 सँ 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "पहिनहि भरल TDS आ अग्रिम कर",
    "From your AIS or Form 26AS": "अपन AIS वा Form 26AS सँ",
    "Do you need a tax audit?": "की अहाँकेँ कर ऑडिट (tax audit) चाही?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "प्रत्येक माल गाड़ी जोड़ू: ओकर किस्म, ओकर वजन आ 2026-27 मे कतेक मास ओ अहाँक रहल।",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 क अपन टर्नओवर भरू: बैंक, UPI वा कार्डसँ कतेक आयल, आ नगद कतेक।",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 क अपन फीस भरू: बैंक, UPI वा कार्डसँ कतेक आयल, आ नगद कतेक।",
    "Limit for presumptive tax": "अनुमानित कर: सीमा", "Presumptive profit": "मानल गेल मुनाफा", "No turnover limit for goods vehicles": "माल गाड़ी लेल टर्नओवरक कोनो सीमा नहि",
    "Up to 12 tonnes": "12 टन धरि", "Up to 10 vehicles at any time.": "कोनो समय 10 गाड़ी धरि।",
    "Not a heavy vehicle.": "भारी गाड़ी नहि।",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 टन वा कम कुल वजन बला गाड़ी सभ मास ₹7,500 पर मानल जाइत अछि, तेँ वैह लेल गेल अछि।",
    "A year has 12 months, so months above 12 are left out.": "सालमे 12 मास होइत अछि, तेँ 12 सँ ऊपरक मास छोड़ि देल गेल अछि।",
    "Turnover": "टर्नओवर", "Gross receipts": "कुल प्राप्ति",
    "6% of what came in by bank, UPI or card": "बैंक, UPI वा कार्डसँ आयल रकमक 6%",
    "8% of what came in cash": "नगद आयल रकमक 8%", "The two added together": "दुनूक जोड़",
    "Presumptive tax isn’t open to you": "अनुमानित कर (presumptive tax) अहाँक लेल उपलब्ध नहि",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "कारोबार वा पेशाक योजना मात्र निवासी लेल अछि; अनिवासी खाता-बहीक असल मुनाफा पर कर भरैत छथि।",
    "Keep books instead.": "एकर बदला खाता-बही राखू।",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "अहाँक मुनाफा वैह अछि जे अहाँक खाता देखबैत अछि। कोनो CA सँ पूछू जे की अहाँकेँ कर ऑडिट (tax audit) सेहो चाही।",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "अहाँक मुनाफा वैह अछि जे अहाँक खाता देखबैत अछि। टर्नओवर ₹1 करोड़सँ बेसी हो तँ कर ऑडिट (tax audit) जरूरी अछि, वा ₹10 करोड़सँ बेसी, जँ नगद प्राप्ति आ नगद भुगतान दुनू 5% वा कम हो: कर ऑडिट जाँचसँ देखू।",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "अहाँक मुनाफा वैह अछि जे अहाँक खाता देखबैत अछि, आ ₹50 लाखसँ बेसी प्राप्ति पर कर ऑडिट (tax audit) जरूरी अछि।",
    "Enter your actual profit to see the tax on it.": "ओहि पर कर देखबाक लेल अपन असल मुनाफा भरू।",
    "TDS and advance tax paid": "भरल TDS आ अग्रिम कर", "Advance tax still to pay": "एखन भरब बाँकी अग्रिम कर",
    "Tax still to pay, no advance tax needed": "भरब बाँकी कर, अग्रिम करक जरूरति नहि",
    "Less TDS and advance tax paid": "घटाउ: भरल TDS आ अग्रिम कर",
    "Advance tax to pay": "भरबाक अग्रिम कर", "Left to pay with your return": "रिटर्नक संग भरब बाँकी",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "अनुमानित कर पर ई 15 मार्च 2027 धरि देय छल; कमी पर सूद लागि सकैत अछि",
    "All by 15 March 2027 on presumptive tax": "अनुमानित कर पर पूरा 15 मार्च 2027 धरि",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 जून, सितम्बर, दिसम्बर आ मार्च धरि 15%, 45%, 75% आ 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 सँ कम, तेँ अग्रिम कर नहि",
    "TDS is more than the tax": "TDS करसँ बेसी अछि",
    "The old regime costs less.": "पुरान व्यवस्था सस्त अछि।",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "कारोबारक आयक संग अहाँ नव व्यवस्थामे रहैत छी, जा धरि अंतिम तारीख धरि भरल रिटर्नमे पुरान व्यवस्था नहि चुनी (पुरान नियममे Form 10-IEA; आब ई चुनाव रिटर्नेमे होइत अछि), आ नव व्यवस्थामे अहाँ मात्र एक बेर घुरि सकैत छी।",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "देरीसँ भरल अग्रिम कर पर 1% सूद लगैत अछि; 31 मार्चक बाद भुगतान होबा धरि सभ मास 1% लगैत अछि।",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "गाड़ी $1"),
    (r"^Vehicle (\d+), heavy$", "गाड़ी $1, भारी"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "गाड़ी $1, भारी, $2 टन"),
    (r"^Vehicle (\d+), not heavy$", "गाड़ी $1, भारी नहि"),
    (r"^([\d.]+) tonnes$", "$1 टन"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 टन × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "गाड़ी $1 $2 मे कतेक मास अहाँक रहल, से भरू।"),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "गाड़ी $1 क कुल वाहन वजन टनमे भरू।"),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "ई योजना मात्र हुनका लेल अछि जिनका लग सालमे सभ समय 10 वा कम गाड़ी हो। ई $1 गाड़ी ठीक अछि, जँ एक संग कहियो 10 सँ बेसी नहि रहल।"),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "अहाँ $1 माल गाड़ी लिखलहुँ। ई योजना मात्र हुनका लेल अछि जिनका लग सालमे कोनो समय 10 वा कम गाड़ी हो, तेँ एक संग 10 सँ बेसी रहल तँ ई उपलब्ध नहि।"),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "एहिमे नगद $1 अछि, $2, तेँ सीमा $3 अछि"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 क 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "अहाँक टर्नओवर $1 अछि, जे $2 क सीमासँ बेसी अछि।"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "अहाँक टर्नओवर $1 अछि, जे $2 क सीमासँ बेसी अछि; ई सीमा एहि लेल लागू अछि जे 5% सँ बेसी रकम नगद आयल।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "अहाँक प्राप्ति $1 अछि, जे $2 क सीमासँ बेसी अछि।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "अहाँक प्राप्ति $1 अछि, जे $2 क सीमासँ बेसी अछि; ई सीमा एहि लेल लागू अछि जे 5% सँ बेसी रकम नगद आयल।"),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 लेल अनुमानित कर (presumptive tax) हमरा लेल उपलब्ध नहि।"),
    (r"^Your tax: <em>" + A + r"</em>$", "अहाँक कर: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "अहाँक कर: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2 पर, $3 व्यवस्थामे, जे $5 व्यवस्थासँ $4 कम अछि।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2 पर, दुनू व्यवस्थामे बराबर।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2 पर। कोनो व्यवस्थामे कर नहि।"),
    (r"^Tax, (new|old) regime$", "कर, $1 व्यवस्था"),
    (r"^Tax in the (new|old) regime$", "$1 व्यवस्थामे कर"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "अहाँक $1 क मुनाफा$2$3, स्लैब दर पर"),
    (r"^Your books show less: " + A + r"\.$", "अहाँक खाता कम देखबैत अछि: $1।"),
    (r"^cut your tax by " + A + r"$", "अहाँक कर $1 घटि जायत"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "अहाँकेँ खाता-बही राखय पड़त आ कर ऑडिट (tax audit) कराबय पड़त, किएक तँ अहाँक कुल आय $1 अछि, जे $2 क मूल छूटसँ बेसी अछि (धारा 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "अहाँकेँ खाता-बही राखय पड़त; ऑडिट नहि, किएक तँ अहाँक कुल आय $1 क मूल छूटक भीतर अछि"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 क बदला ई घोषित करलासँ $2, मुदा $3। जँ अहाँ पछिला पाँच सालमे कोनो साल ई योजना लेने छलहुँ, तँ अगिला पाँच साल सेहो एकरा नहि ल' सकब।"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 क बदला ई घोषित करलासँ $2, मुदा $3।"),
    (r"^Your books show more: " + A + r"\.$", "अहाँक खाता बेसी देखबैत अछि: $1।"),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "अहाँक असल कमाइ जे हो, योजना $1 केँ अहाँक मुनाफा मानैत अछि; अहाँ चाही तँ बेसी घोषित क' सकैत छी।"),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 धरि: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 धरि"),
    (r"^(\d+%) in all$", "कुल $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 धरि"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "देरीसँ: अंतिम तारीख बीति गेल अछि, आ देरीसँ रिटर्न $1 धरि भरल जा सकैत अछि, ₹1,000 क शुल्कक संग, वा आय ₹5 लाखसँ बेसी हो तँ ₹5,000 क संग"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "खाता-बही वा ऑडिटक जरूरति नहि, शर्त ई जे अहाँ कमसँ कम $1 घोषित करी। $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "खाता-बही वा ऑडिटक जरूरति नहि। $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "जँ अहाँक कुल आय $1 धरि अछि, कोनो अल्पकालीन पूँजीगत लाभ नहि अछि, दूसँ बेसी मकान नहि अछि आ खेतीक आय $2 सँ बेसी नहि अछि, तँ ITR-4 (सुगम) भरू (बाँकी शर्त $3ITR फॉर्म खोजक$4 जाँचैत अछि); नहि तँ ITR-3, $5।"),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 लाखसँ बेसी टर्नओवर: $1GST पंजीकरण जाँच$2 सँ देखू जे की अहाँकेँ GST पंजीकरण चाही।"),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 लाखसँ बेसी टर्नओवर: मणिपुर, मिजोरम, नागालैंड आ त्रिपुरामे सेवा देबय बला कारोबार केँ ₹10 लाखसँ GST पंजीकरण चाही; $1GST पंजीकरण जाँच$2 सँ देखू।"),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 लेल हमर मानल गेल मुनाफा $2 अछि। हमर आयकर: $4 व्यवस्थामे $3।"),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "हमर आयकर: $2 व्यवस्थामे $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "दोकान, व्यापार, वर्कशॉप, खाय-पीबाक ठेला वा ठेकाक काज: कारोबार चुनू। अहाँक अपन ट्रक वा टेम्पो: माल गाड़ी चुनू।",
})
