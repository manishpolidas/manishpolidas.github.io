"""Nepali page hi/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.ne.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="अनुमानित कर (presumptive tax) क्याल्कुलेटर",
    title=f"अनुमानित कर क्याल्कुलेटर: 44AD, 44ADA, 44AE, नेपालीमा, {Y} | {C.SITE_NAME}",
    desc="सानो व्यवसाय, पेसा वा मालवाहक गाडीको प्राप्ति हाल्नुहोस्: 44AD, 44ADA वा 44AE मा मानिएको नाफा, दुवै व्यवस्थामा कर र वास्तविक नाफासँग तुलना।",
    blurb="44AD, 44ADA वा 44AE मा मानिएको नाफा र दुवै व्यवस्थामा कर।",
    h1="अनुमानित कर (presumptive tax) क्याल्कुलेटर",
    lede="साना व्यवसायी, सूचीमा परेका पेसाकर्मी र 10 सम्म मालवाहक गाडीका मालिकले हिसाबकिताब राख्नुको सट्टा आफ्नो प्राप्तिको तोकिएको भागमा कर "
         "तिर्न सक्छन्। आफ्नो प्राप्ति हाल्नुहोस् र हेर्नुहोस् कि कानुनले कति नाफा मान्छ, दुवै व्यवस्थामा तपाईंको कर कति छ, र "
         "वास्तविक नाफा घोषणा गर्दा कम कर लाग्छ कि लाग्दैन।",
    small=f"एक व्यक्ति (individual) का लागि, कर वर्ष {Y} का प्राप्तिसहित। व्यवसायको घाटा तलबबाट घटाइएको छैन। " + SHORT,
    secs=[("अनुमानित कर कसरी काम गर्छ", [
        "हिसाबकिताबबाट नाफा निकाल्नुको सट्टा तपाईं प्राप्तिको तोकिएको भागलाई नाफा घोषणा गर्नुहुन्छ: व्यवसायमा 6% वा 8%, पेसामा 50%, "
        "वा हरेक मालवाहक गाडीका लागि हरेक महिना तोकिएको रकम। खर्च र ह्रासकट्टी (depreciation) पहिल्यै मानिएका हुन्छन्।",
        "व्यवसाय: बैंक, UPI वा कार्डबाट आएको रकमको 6% र बाँकी (नगद) को 8%। सीमा ₹2 करोड, वा नगद 5% वा कम भए ₹3 करोड।",
        "पेसा (डाक्टर, वकिल, इन्जिनियर, आर्किटेक्ट, एकाउन्टेन्ट आदि): प्राप्तिको 50%। सीमा ₹50 लाख, वा नगद 5% वा कम भए ₹75 लाख।",
        "मालवाहक गाडी: 12,000 किलोभन्दा गह्रौँ गाडीका लागि हरेक टन हरेक महिना ₹1,000, बाँकी हरेक गाडीका लागि हरेक महिना ₹7,500। वर्षमा कहिल्यै 10 भन्दा बढी हुनु हुँदैन।",
        "यो नाफा तपाईंको तलब र अन्य आयमा जोडिएर स्ल्याब दरमा करयोग्य हुन्छ। आयकर ऐन, 2025 मा तीनै योजना अब धारा 58 मा छन्।"]),
          ("ध्यान दिनुहोस्", [
        "व्यवसाय वा पेसामा अनुमानित कर लिनेले पूरै अग्रिम कर 15 मार्च 2027 सम्म एकै पटक तिर्न सक्छन्; मालवाहक गाडी भएकाले चार किस्तामा तिर्छन्।",
        "मानिएको नाफाभन्दा कम घोषणा गर्नुभयो र कुल आय आधारभूत छुटभन्दा माथि छ भने, हिसाबकिताब र कर अडिट (tax audit) अनिवार्य हुन्छ (धारा 58(3))।",
        "व्यवसायको आय हुँदा, समयमै भरेको रिटर्नमा पुरानो नछानेसम्म तपाईं नयाँ व्यवस्थामै रहनुहुन्छ; नयाँमा फर्कन एक पटक मात्र मिल्छ।",
        "गैर-बासिन्दा (non-resident) ले व्यवसाय र पेसाको योजना लिन सक्दैनन्; LLP र कम्पनीले पनि सक्दैनन्।"])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "मानिएको नाफा", "your actual profit": "तपाईंको वास्तविक नाफा",
    "not change your tax": "तपाईंको कर बदलिँदैन", "5% or less": "5% वा कम", "more than 5%": "5% भन्दा बढी",
    "business": "व्यवसाय", "profession": "पेसा", "goods vehicles": "मालवाहक गाडी", ", salary": ", तलब", ", other income": ", अन्य आय",
}

E = {
    # shared by the three pages
    "Tax with cess": "उपकर (cess) सहित कर", "new regime": "नयाँ व्यवस्था", "old regime": "पुरानो व्यवस्था",
    "Step": "चरण", "How": "कसरी", "Share": "भाग", "All of it": "पूरै", "Advance tax": "अग्रिम कर",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "तपाईंको काम", "What you do": "तपाईं के गर्नुहुन्छ",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "पेसा: डाक्टर, वकिल, इन्जिनियर, आर्किटेक्ट, एकाउन्टेन्ट, प्राविधिक सल्लाहकार, इन्टेरियर डेकोरेटर, IT पेसाकर्मी, फिल्म कलाकार, कम्पनी सचिव",
    "Business": "व्यवसाय", "Profession": "पेसा", "Vehicles": "मालवाहक गाडी",
    "Receipts for tax year 2026-27": "कर वर्ष 2026-27 का प्राप्ति",
    "Received by bank, UPI or card": "बैंक, UPI वा कार्डबाट पाएको",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "बैंक ट्रान्सफर, UPI, कार्ड र अकाउन्ट-पेयी चेक, जुन वर्षभित्र वा रिटर्नको अन्तिम मितिसम्म पाइयो",
    "Received in cash": "नगद पाएको",
    "Cash, and cheques or drafts that aren’t account payee": "नगद, र अकाउन्ट-पेयी नभएका चेक वा ड्राफ्ट",
    "Your goods vehicles": "तपाईंका मालवाहक गाडी",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "तपाईंका, वा तपाईंले भाडा वा लिजमा दिने ट्रक, टेम्पो र अन्य मालवाहक गाडी। ट्याक्सी वा बस होइन।",
    "Vehicle": "गाडी", "Type": "किसिम", "Weight": "तौल", "Profit taken": "मानिएको नाफा",
    "Gross vehicle weight on the registration certificate": "दर्ता प्रमाणपत्र (RC) मा लेखिएको कुल सवारी तौल",
    "Over 12,000 kg": "12,000 किलोभन्दा बढी", "12,000 kg or less": "12,000 किलो वा कम",
    "Gross vehicle weight in tonnes": "कुल सवारी तौल, टनमा",
    "Heavy vehicles only, for example 16.2": "गह्रौँ गाडीका लागि मात्र, जस्तै 16.2",
    "Months you owned it in 2026-27": "2026-27 मा कति महिना यो तपाईंको रह्यो",
    "A part of a month counts as a whole month": "महिनाको केही भाग पनि पूरा महिना गनिन्छ",
    "Add a vehicle": "गाडी थप्नुहोस्",
    "Your actual profit": "तपाईंको वास्तविक नाफा",
    "Profit from your books, if you keep them": "तपाईंको हिसाबकिताबबाट नाफा, राख्नुहुन्छ भने",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "प्राप्ति घटाउ वास्तविक व्यवसाय खर्च। घाटा माइनसमा हाल्नुहोस्। थाहा छैन भने खाली छोड्नुहोस्",
    "Your other income, deductions and tax paid": "तपाईंको अन्य आय, कटौती र तिरिसकेको कर",
    "Salary for the year": "वर्षको तलब",
    "Gross salary, before the standard deduction": "कुल तलब, मानक कटौतीअघि",
    "Interest, rent after its 30% deduction, and the rest": "ब्याज, 30% कटौतीपछिको भाडा, र बाँकी",
    "Deductions, old regime only": "कटौती, पुरानो व्यवस्था मात्र",
    "80C, 80D and the rest": "80C, 80D र बाँकी",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D र बाँकी (अब धारा 123 देखि 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "पहिल्यै तिरेको TDS र अग्रिम कर",
    "From your AIS or Form 26AS": "आफ्नो AIS वा Form 26AS बाट",
    "Do you need a tax audit?": "के तपाईंलाई कर अडिट (tax audit) चाहिन्छ?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "हरेक मालवाहक गाडी थप्नुहोस्: त्यसको किसिम, त्यसको तौल र 2026-27 मा कति महिना त्यो तपाईंको रह्यो।",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 को आफ्नो कारोबार (turnover) हाल्नुहोस्: बैंक, UPI वा कार्डबाट कति आयो, र नगद कति।",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 को आफ्नो शुल्क हाल्नुहोस्: बैंक, UPI वा कार्डबाट कति आयो, र नगद कति।",
    "Limit for presumptive tax": "अनुमानित कर: सीमा", "Presumptive profit": "मानिएको नाफा", "No turnover limit for goods vehicles": "मालवाहक गाडीका लागि कारोबारको कुनै सीमा छैन",
    "Up to 12 tonnes": "12 टनसम्म", "Up to 10 vehicles at any time.": "कुनै पनि बेला 10 गाडीसम्म।",
    "Not a heavy vehicle.": "गह्रौँ गाडी होइन।",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 टन वा कम कुल तौल भएको गाडी हरेक महिना ₹7,500 मा मानिन्छ, त्यसैले त्यही लिइएको छ।",
    "A year has 12 months, so months above 12 are left out.": "वर्षमा 12 महिना हुन्छन्, त्यसैले 12 भन्दा माथिका महिना छोडिएका छन्।",
    "Turnover": "कारोबार (turnover)", "Gross receipts": "कुल प्राप्ति",
    "6% of what came in by bank, UPI or card": "बैंक, UPI वा कार्डबाट आएको रकमको 6%",
    "8% of what came in cash": "नगद आएको रकमको 8%", "The two added together": "दुवैको जोड",
    "Presumptive tax isn’t open to you": "अनुमानित कर (presumptive tax) तपाईंका लागि उपलब्ध छैन",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "व्यवसाय वा पेसाका योजना बासिन्दाका लागि मात्र हुन्; गैर-बासिन्दाले हिसाबकिताबको वास्तविक नाफामा कर तिर्छन्।",
    "Keep books instead.": "यसको सट्टा हिसाबकिताब राख्नुहोस्।",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "तपाईंको नाफा तपाईंको खाताले देखाएकै हो। कुनै CA लाई सोध्नुहोस् कि तपाईंलाई कर अडिट (tax audit) पनि चाहिन्छ कि।",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "तपाईंको नाफा तपाईंको खाताले देखाएकै हो। कारोबार ₹1 करोडभन्दा बढी भए कर अडिट (tax audit) अनिवार्य हुन्छ, वा ₹10 करोडभन्दा बढी भए, "
        "यदि नगद प्राप्ति र नगद भुक्तानी दुवै 5% वा कम छन् भने: कर अडिट जाँचबाट हेर्नुहोस्।",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "तपाईंको नाफा तपाईंको खाताले देखाएकै हो, र ₹50 लाखभन्दा बढी प्राप्तिमा कर अडिट (tax audit) अनिवार्य हुन्छ।",
    "Enter your actual profit to see the tax on it.": "त्यसमा कर हेर्न आफ्नो वास्तविक नाफा हाल्नुहोस्।",
    "TDS and advance tax paid": "तिरिसकेको TDS र अग्रिम कर", "Advance tax still to pay": "अझै तिर्न बाँकी अग्रिम कर",
    "Tax still to pay, no advance tax needed": "तिर्न बाँकी कर, अग्रिम कर चाहिँदैन",
    "Less TDS and advance tax paid": "घटाउ: तिरिसकेको TDS र अग्रिम कर",
    "Advance tax to pay": "तिर्नुपर्ने अग्रिम कर", "Left to pay with your return": "रिटर्नसँग तिर्न बाँकी",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "अनुमानित करमा यो 15 मार्च 2027 सम्म तिर्नुपर्थ्यो; कमीमा ब्याज लाग्न सक्छ",
    "All by 15 March 2027 on presumptive tax": "अनुमानित करमा पूरै 15 मार्च 2027 सम्म",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 जुन, सेप्टेम्बर, डिसेम्बर र मार्चसम्म 15%, 45%, 75% र 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 भन्दा कम, त्यसैले अग्रिम कर छैन",
    "TDS is more than the tax": "TDS करभन्दा बढी छ",
    "The old regime costs less.": "पुरानो व्यवस्था सस्तो छ।",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "व्यवसायको आय हुँदा, अन्तिम मितिसम्म भरेको रिटर्नमा पुरानो व्यवस्था नछानेसम्म तपाईं नयाँ व्यवस्थामै रहनुहुन्छ (पुराना नियममा Form 10-IEA; "
        "अब यो छनोट रिटर्नमै हुन्छ), र नयाँ व्यवस्थामा तपाईं एक पटक मात्र फर्कन सक्नुहुन्छ।",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "ढिलो तिरेको अग्रिम करमा 1% ब्याज लाग्छ; 31 मार्चपछि भुक्तानी नभएसम्म हरेक महिना 1% लाग्छ।",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "गाडी $1"),
    (r"^Vehicle (\d+), heavy$", "गाडी $1, गह्रौँ"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "गाडी $1, गह्रौँ, $2 टन"),
    (r"^Vehicle (\d+), not heavy$", "गाडी $1, गह्रौँ होइन"),
    (r"^([\d.]+) tonnes$", "$1 टन"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 टन × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "गाडी $1 $2 मा कति महिना तपाईंको रह्यो, त्यो हाल्नुहोस्।"),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "गाडी $1 को कुल सवारी तौल टनमा हाल्नुहोस्।"),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "यो योजना वर्षभरि हरेक बेला 10 वा कम गाडी भएकाका लागि मात्र हो। यी $1 गाडी ठीक छन्, यदि एकै साथ कहिल्यै 10 भन्दा बढी भएनन् भने।"),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "तपाईंले $1 मालवाहक गाडी लेख्नुभयो। यो योजना वर्षमा कुनै पनि बेला 10 वा कम गाडी भएकाका लागि मात्र हो, त्यसैले एकै साथ 10 भन्दा बढी भए यो उपलब्ध छैन।"),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "यसमा नगद $1 छ, $2, त्यसैले सीमा $3 हो"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 को 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "तपाईंको कारोबार $1 छ, जुन $2 को सीमाभन्दा बढी हो।"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "तपाईंको कारोबार $1 छ, जुन $2 को सीमाभन्दा बढी हो; यो सीमा लागू भएको हो किनकि 5% भन्दा बढी रकम नगदमा आयो।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "तपाईंको प्राप्ति $1 छ, जुन $2 को सीमाभन्दा बढी हो।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "तपाईंको प्राप्ति $1 छ, जुन $2 को सीमाभन्दा बढी हो; यो सीमा लागू भएको हो किनकि 5% भन्दा बढी रकम नगदमा आयो।"),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 का लागि अनुमानित कर (presumptive tax) मेरा लागि उपलब्ध छैन।"),
    (r"^Your tax: <em>" + A + r"</em>$", "तपाईंको कर: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "तपाईंको कर: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$1 $2 मा, $3 व्यवस्थामा, जुन $5 व्यवस्थाभन्दा $4 कम हो।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$1 $2 मा, दुवै व्यवस्थामा बराबर।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$1 $2 मा। कुनै पनि व्यवस्थामा कर छैन।"),
    (r"^Tax, (new|old) regime$", "कर, $1 व्यवस्था"),
    (r"^Tax in the (new|old) regime$", "$1 व्यवस्थामा कर"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "तपाईंको $1 को नाफा$2$3, स्ल्याब दरमा"),
    (r"^Your books show less: " + A + r"\.$", "तपाईंको खाताले कम देखाउँछ: $1।"),
    (r"^cut your tax by " + A + r"$", "तपाईंको कर $1 ले घट्नेछ"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "तपाईंले हिसाबकिताब राख्नुपर्नेछ र कर अडिट (tax audit) गराउनुपर्नेछ, किनकि तपाईंको कुल आय $1 छ, जुन $2 को आधारभूत छुटभन्दा बढी हो (धारा 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "तपाईंले हिसाबकिताब राख्नुपर्नेछ; अडिट चाहिँदैन, किनकि तपाईंको कुल आय $1 को आधारभूत छुटभित्र छ"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 को सट्टा यो घोषणा गर्दा $2, तर $3। तपाईंले पछिल्ला पाँच वर्षमध्ये कुनै वर्ष यो योजना लिनुभएको थियो भने, अर्को पाँच वर्ष पनि यो लिन पाउनुहुने छैन।"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 को सट्टा यो घोषणा गर्दा $2, तर $3।"),
    (r"^Your books show more: " + A + r"\.$", "तपाईंको खाताले बढी देखाउँछ: $1।"),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "तपाईंको वास्तविक कमाइ जति भए पनि, योजनाले $1 लाई तपाईंको नाफा मान्छ; चाहनुहुन्छ भने बढी घोषणा गर्न सक्नुहुन्छ।"),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 सम्म: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 सम्म"),
    (r"^(\d+%) in all$", "कुल $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 सम्म"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "ढिलो: अन्तिम मिति बितिसकेको छ, र ढिलो रिटर्न $1 सम्म भर्न सकिन्छ, ₹1,000 को शुल्कसहित, वा आय ₹5 लाखभन्दा बढी भए ₹5,000 सहित"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "हिसाबकिताब वा अडिट चाहिँदैन, यदि तपाईं कम्तीमा $1 घोषणा गर्नुहुन्छ भने। $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "हिसाबकिताब वा अडिट चाहिँदैन। $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "यदि तपाईंको कुल आय $1 सम्म छ, कुनै अल्पकालीन पुँजीगत लाभ छैन, दुईभन्दा बढी घर छैनन् र खेतीको आय $2 भन्दा बढी छैन भने, "
     "ITR-4 (सुगम) भर्नुहोस् (बाँकी सर्त $3ITR फारम खोजक$4 ले जाँच्छ); नत्र ITR-3, $5।"),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 लाखभन्दा बढी कारोबार: तपाईंलाई GST दर्ता चाहिन्छ कि चाहिँदैन $1GST दर्ता जाँच$2 बाट हेर्नुहोस्।"),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 लाखभन्दा बढी कारोबार: मणिपुर, मिजोरम, नागाल्यान्ड र त्रिपुरामा सेवा दिने व्यवसायलाई ₹10 लाखदेखि GST दर्ता चाहिन्छ; $1GST दर्ता जाँच$2 बाट हेर्नुहोस्।"),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 का लागि मेरो मानिएको नाफा $2 हो। मेरो आयकर: $4 व्यवस्थामा $3।"),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "मेरो आयकर: $2 व्यवस्थामा $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "पसल, व्यापार, वर्कशप, खानेकुराको ठेला वा ठेक्काको काम: व्यवसाय छान्नुहोस्। तपाईंको आफ्नै ट्रक वा टेम्पो: मालवाहक गाडी छान्नुहोस्।",
})
