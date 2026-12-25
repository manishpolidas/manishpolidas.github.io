"""Hindi page hi/pro-family-multi-year-plan/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pro_family.py (the form), tools/_pro_steps.py (the step strip), static/t/pro-family-page.js
(the report) and static/t/pro-family.js (each family move: its title, how, documents and risks)."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM, EM2, LNK

PAGE = dict(
    name="परिवार और 3 साल की कर योजना",
    title=f"वेतनभोगियों के लिए परिवार और 3 साल की कर योजना, हिन्दी में | {C.SITE_NAME}",
    desc="स्वास्थ्य बीमा, माता-पिता को किराया, संयुक्त गृह ऋण का बँटवारा और जीवनसाथी के NPS से परिवार का कर घटाएँ, और अगले तीन साल देखें।",
    blurb="जीवनसाथी और माता-पिता के साथ परिवार के क़दम, बचत के हिसाब से क्रम में, और अगले तीन साल दोनों व्यवस्थाओं में आपका कर।",
    h1="परिवार और 3 साल की कर योजना",
    lede="पेशेवर कर योजना का यह एक क़दम है। अपना वेतन, जीवनसाथी का वेतन और माता-पिता की आय डालें। आपको परिवार का आज का कर मिलता है, "
         "और हर पारिवारिक क़दम के साथ कर, बचत के हिसाब से क्रम में, फिर यह साल और अगले दो साल, दोनों व्यवस्थाओं में।",
    small="यह जानकारी है, सलाह नहीं। आपके डाले आँकड़ों और इस साइट के अपने डेटा पर बनी योजना। आगे के साल आज के स्लैब और सीमाएँ मानते हैं। "
          "हर आँकड़ा आयकर विभाग के पोर्टल से मिलाएँ और कोई क़दम उठाने से पहले चार्टर्ड अकाउंटेंट से मिलें। " + SHORT,
    secs=[
        ("इसे कैसे पढ़ें", [
            "परिवार में आप, आपका जीवनसाथी और, सिर्फ़ किराये वाले क़दम के लिए, आपके माता-पिता हैं। हर व्यक्ति पर उसी व्यवस्था में कर लगाया "
            "जाता है जो उसके लिए सस्ती है।",
            "किसी क़दम की बचत = उसके पहले परिवार का कर घटा उसके बाद का कर, बाकी सब वैसा ही रखकर। क़दम एक-दूसरे पर असर डालते हैं, इसलिए "
            "सूची की बचतें हमेशा कुल से नहीं जुड़तीं; कुल बचत सभी काम के क़दम एक साथ चालू करके निकाली जाती है।",
            "ज़्यादातर क़दम सिर्फ़ पुरानी व्यवस्था में काम करते हैं, इसलिए हर क़दम तभी काम का है जब उस व्यक्ति के लिए पुरानी व्यवस्था सस्ती हो।"]),
        ("यह पन्ना कौन से नियम इस्तेमाल करता है", [
            "<b>80D (अब 126)।</b> आपके, जीवनसाथी और बच्चों के लिए ₹25,000 तक, और माता-पिता के लिए अलग ₹25,000; व्यक्ति 60 या ज़्यादा "
            "उम्र का हो तो ₹50,000। निवारक स्वास्थ्य जाँच के ₹5,000 इसी सीमा में हैं। पुरानी व्यवस्था।",
            "<b>माता-पिता को किराया।</b> HRA इनमें सबसे कम है: मिला HRA, किराया घटा मूल वेतन का 10%, और मूल वेतन का 50% (8 बड़े शहर) या 40%। "
            "माता-पिता किराया, 30% कटौती के बाद, अपनी आय में जोड़ते हैं।",
            "<b>संयुक्त गृह ऋण।</b> हर सह-मालिक जिस घर में रहते हैं उस पर ₹2 लाख तक ब्याज, और अपनी ₹1.5 लाख की 80C सीमा में मूलधन माँग "
            "सकता है। मालिकाना हिस्सा और कौन चुकाता है, यह बँटवारा तय करता है।",
            "<b>जीवनसाथी का NPS।</b> 80C के ऊपर 80CCD(1B) में ₹50,000 तक, सिर्फ़ पुरानी व्यवस्था।",
            "<b>आय जोड़ना (clubbing)।</b> जीवनसाथी को दिए पैसे की आय आपकी मानी जाती है (धारा 99, पुरानी 64)। उनका अपना पैसा, ब्याज पर "
            "दिया असली कर्ज़, और दोबारा लगाई आय पर कमाई उनकी है। ब्योरा चार्टर्ड अकाउंटेंट से पक्का करें।"]),
        ("सवाल", [
            "<b>क्या मेरा डेटा कहीं भेजा जाता है?</b> नहीं। हिसाब आपके ब्राउज़र में चलता है। आँकड़े सिर्फ़ इसी ब्राउज़र में रखे जाते हैं, "
            "ताकि योजना के दूसरे पन्ने उन्हें फिर इस्तेमाल कर सकें।",
            "<b>कोई क़दम बेकार क्यों दिखता है?</b> क्योंकि उस व्यक्ति के लिए नई व्यवस्था सस्ती है, या वह पहले से सीमा पूरी इस्तेमाल करता "
            "है। दोनों दिखाए जाते हैं।"]),
    ])

# The step strip every planning page shares (tools/_pro_steps.py).
STRIP = {
    "Professional tax planning:": "पेशेवर कर योजना:", "Professional tax planning steps": "पेशेवर कर योजना के क़दम",
    "1 Restructure salary": "1 वेतन का ढाँचा", "2 Month by month": "2 महीने दर महीने", "3 Family and 3 years": "3 परिवार और 3 साल",
    "4 Where to invest": "4 कहाँ निवेश करें", "5 Other income": "5 अन्य आय", "6 Life events": "6 जीवन की घटनाएँ",
    "7 Retirement": "7 रिटायरमेंट", "8 Your full report": "8 आपकी पूरी रिपोर्ट", "Planner tools:": "योजना के टूल:",
    "Compare scenarios": "हालात की तुलना करें", "Track the year": "साल पर नज़र रखें",
    # the pay fields the planning pages share
    "Your pay, a year": "आपका वेतन, साल का", "Yearly pay package (CTC)": "सालाना वेतन पैकेज (CTC)",
    "Everything in the offer, bonus included": "ऑफ़र में सब कुछ, बोनस समेत", "Basic pay with DA": "DA समेत मूल वेतन",
    "For the HRA and employer NPS limits": "HRA और नियोक्ता NPS की सीमाओं के लिए", "HRA you receive": "आपको मिलने वाला HRA",
    "Employer PF": "नियोक्ता का PF", "Part of the package, not paid to you": "पैकेज का हिस्सा, आपको नहीं मिलता",
    "Gratuity in the package": "पैकेज में ग्रेच्युटी", "Not paid out while you work": "नौकरी के दौरान नहीं मिलती",
    "Your own PF and VPF": "आपका अपना PF और VPF", "Years": "साल", "Regime you use now": "अभी आपकी व्यवस्था", "Cheaper": "सस्ती",
    "Health premium: you, spouse and children": "स्वास्थ्य प्रीमियम: आप, जीवनसाथी और बच्चे", "Paid in the year": "साल में भरा",
    "Health premium: your parents": "स्वास्थ्य प्रीमियम: आपके माता-पिता", "Other 80C": "दूसरे 80C",
    "PPF, ELSS, life insurance, tuition; not your PF. 80C is now section 123": "PPF, ELSS, जीवन बीमा, ट्यूशन; आपका PF नहीं। 80C अब धारा 123 है",
    "Your own NPS (80CCD(1B))": "आपका अपना NPS (80CCD(1B))", "Home-loan interest a year: your share": "गृह ऋण का साल का ब्याज: आपका हिस्सा",
    "Home-loan principal a year: your share": "गृह ऋण का साल का मूलधन: आपका हिस्सा",
}

# Each family move's papers to keep and points to watch (static/t/pro-family.js), joined as the report joins them.
_MOVES = [
    (["Insurer’s premium receipt or certificate", "Proof of payment by bank, card or UPI (not cash)", "Check-up bill, if you claim it"],
     ["बीमा कंपनी की प्रीमियम रसीद या प्रमाणपत्र", "बैंक, कार्ड या UPI से भुगतान का सबूत (नकद नहीं)", "जाँच का बिल, अगर उसे माँगते हैं"],
     ["Old regime only.", "Cash payments do not count, except the ₹5,000 check-up.", "Parents-in-law are not covered by your limit."],
     ["सिर्फ़ पुरानी व्यवस्था।", "नकद भुगतान नहीं गिने जाते, ₹5,000 की जाँच को छोड़कर।", "सास-ससुर आपकी सीमा में नहीं आते।"]),
    (["Premium receipt in your parents’ names", "Proof you paid it from your own account", "Parents’ dates of birth"],
     ["माता-पिता के नाम पर प्रीमियम रसीद", "अपने खाते से भरने का सबूत", "माता-पिता की जन्म तिथियाँ"],
     ["Old regime only.", "Pay the premium yourself, not from your parents’ account.", "Your spouse claims for their own parents, not you for parents-in-law."],
     ["सिर्फ़ पुरानी व्यवस्था।", "प्रीमियम ख़ुद भरें, माता-पिता के खाते से नहीं।", "जीवनसाथी अपने माता-पिता के लिए माँगते हैं, आप सास-ससुर के लिए नहीं।"]),
    (["Policy and premium receipt in your spouse’s name as payer", "Payment from your spouse’s own bank account"],
     ["भरने वाले के रूप में जीवनसाथी के नाम पर पॉलिसी और प्रीमियम रसीद", "जीवनसाथी के अपने बैंक खाते से भुगतान"],
     ["Old regime only, and only if the old regime is cheaper for your spouse.", "Whoever pays a premium claims it, so do not claim the same one twice."],
     ["सिर्फ़ पुरानी व्यवस्था, और तभी जब जीवनसाथी के लिए पुरानी व्यवस्था सस्ती हो।", "प्रीमियम जो भरता है वही माँगता है, इसलिए एक ही प्रीमियम दो बार न माँगें।"]),
    (["NPS Tier 1 contribution statement", "Your spouse’s PRAN"],
     ["NPS Tier 1 योगदान का विवरण", "जीवनसाथी का PRAN"],
     ["Old regime only.", "Locked in until 60, with part taken as an annuity.", "An employer’s NPS contribution (80CCD(2)) is a separate matter and also counts in the new regime."],
     ["सिर्फ़ पुरानी व्यवस्था।", "60 साल तक बंद, और एक हिस्सा वार्षिकी (annuity) में जाता है।", "नियोक्ता का NPS योगदान (80CCD(2)) अलग बात है और नई व्यवस्था में भी गिना जाता है।"]),
    (["Receipts or certificates for each investment", "Bank statement showing your spouse’s own money was used"],
     ["हर निवेश की रसीद या प्रमाणपत्र", "बैंक स्टेटमेंट, जिसमें दिखे कि जीवनसाथी का अपना पैसा लगा"],
     ["Old regime only.", "Money you gift your spouse is taxed as yours, so use their own earnings (see the clubbing note).",
      "Your spouse’s PF and other 80C items count first: enter them above."],
     ["सिर्फ़ पुरानी व्यवस्था।", "जीवनसाथी को उपहार में दिए पैसे पर कर आपका लगता है, इसलिए उनकी अपनी कमाई लगाएँ (clubbing वाला नोट देखें)।",
      "जीवनसाथी का PF और दूसरे 80C पहले गिने जाते हैं: उन्हें ऊपर डालें।"]),
    (["Loan certificate showing both names", "Sale deed with each owner’s share", "Proof of each person’s own EMI payments"],
     ["दोनों नाम वाला ऋण प्रमाणपत्र", "हर मालिक के हिस्से वाला बिक्री विलेख (sale deed)", "हर व्यक्ति के अपने EMI भुगतान का सबूत"],
     ["Old regime only.", "Claim in line with ownership share and with who actually repays.",
      "Home-loan interest is capped at ₹2 lakh a person for a home you live in; a let-out home has other rules."],
     ["सिर्फ़ पुरानी व्यवस्था।", "मालिकाना हिस्से और असल में कौन चुकाता है, उसके हिसाब से माँगें।",
      "जिस घर में रहते हैं उसके गृह ऋण का ब्याज हर व्यक्ति के लिए ₹2 लाख तक सीमित है; किराये पर दिए घर के नियम अलग हैं।"]),
    (["Rent agreement or signed rent receipts", "Bank transfer record each month", "Your parent’s PAN and address (Form 124 if rent is over ₹1 lakh)",
      "Your parent must show the rent in their return"],
     ["किराये का अनुबंध या हस्ताक्षर वाली किराया रसीदें", "हर महीने के बैंक ट्रांसफ़र का रिकॉर्ड", "माता-पिता का PAN और पता (किराया ₹1 लाख से ज़्यादा हो तो Form 124)",
      "माता-पिता को किराया अपने रिटर्न में दिखाना होगा"],
     ["Old regime only.", "The rent must really move from your account to theirs; your parent declares it as house-property income.",
      "The department can match your claim with their return."],
     ["सिर्फ़ पुरानी व्यवस्था।", "किराया सच में आपके खाते से उनके खाते में जाना चाहिए; माता-पिता इसे गृह संपत्ति की आय के रूप में दिखाते हैं।",
      "विभाग आपके दावे को उनके रिटर्न से मिला सकता है।"]),
]

_LBL = ("Your limit|Already declared|Extra premium counted|Parents’ limit|Spouse’s limit|Limit under 80CCD\\(1B\\)|80C limit"
        "|Already used by your spouse|Room used|Interest and principal you claim|Your tax in the plan|Your spouse’s tax in the plan"
        "|Your HRA exemption|Extra tax your parents pay \\(30% off the rent, their cheaper regime\\)")
_TITLE = "(?:Health cover|Spouse |Split the joint|Pay rent)"
_PCT = r"(\d+%|)"

W = {
    "old regime": "पुरानी व्यवस्था", "new regime": "नई व्यवस्था",
}

E = dict(STRIP)
E.update({
    # the form (tools/pro_family.py)
    "Gross pay used for tax = CTC less employer PF, employer NPS above its limit stays taxable, and gratuity.":
        "कर के लिए लिया गया कुल वेतन = CTC घटा नियोक्ता PF और ग्रेच्युटी; नियोक्ता NPS की सीमा से ऊपर का हिस्सा कर योग्य रहता है।",
    "Rent and where you live": "किराया और आप कहाँ रहते हैं", "Rent paid a year": "साल में भरा किराया",
    "I live in a home my parent owns and do not claim HRA on it yet": "मैं माता-पिता के घर में रहता/रहती हूँ और अभी उस पर HRA नहीं माँगता/माँगती",
    "Rent paid to a parent by bank transfer can count, if the parent shows it as income": "माता-पिता को बैंक ट्रांसफ़र से दिया किराया गिना जा सकता है, अगर वे इसे आय में दिखाएँ",
    "Months of rent still to pay to your parents this year": "इस साल माता-पिता को किराया देने के बचे महीने",
    "1 to 12; blank means all 12": "1 से 12; खाली का मतलब पूरे 12",
    "Over ₹50,000 counts under 80CCD(1), within the 80C limit (now sections 124 and 123)": "₹50,000 से ऊपर 80CCD(1) में, 80C की सीमा के अंदर गिना जाता है (अब धाराएँ 124 और 123)",
    "Home you live in. Only the part you claim": "जिस घर में रहते हैं। सिर्फ़ वह हिस्सा जो आप माँगते हैं", "Only the part you claim": "सिर्फ़ वह हिस्सा जो आप माँगते हैं",
    "The home loan is in joint names with my spouse": "गृह ऋण मेरे और जीवनसाथी के संयुक्त नाम पर है",
    "Whole loan: interest a year, both names": "पूरा ऋण: साल का ब्याज, दोनों नाम",
    "Needed only to find the best split between you and your spouse": "सिर्फ़ आपके और जीवनसाथी के बीच सबसे अच्छा बँटवारा निकालने के लिए",
    "Whole loan: principal a year, both names": "पूरा ऋण: साल का मूलधन, दोनों नाम", "Blank: no split is tried": "खाली: बँटवारा नहीं आज़माया जाता",
    "Spouse and parents": "जीवनसाथी और माता-पिता", "Married?": "शादीशुदा हैं?", "Spouse’s salary a year": "जीवनसाथी का साल का वेतन",
    "Blank or 0 if they have no income": "कोई आय न हो तो खाली या 0", "Spouse’s age": "जीवनसाथी की उम्र",
    "Spouse’s basic pay with DA": "जीवनसाथी का DA समेत मूल वेतन", "For their HRA; blank if no HRA": "उनके HRA के लिए; HRA न हो तो खाली",
    "Spouse’s HRA a year": "जीवनसाथी का साल का HRA", "Rent your spouse pays a year": "जीवनसाथी का साल में भरा किराया",
    "Only if your spouse pays rent and claims HRA": "सिर्फ़ तब, जब जीवनसाथी किराया भरते हैं और HRA माँगते हैं",
    "80C your spouse already uses": "जीवनसाथी पहले से जितना 80C इस्तेमाल करते हैं", "Their own PF and investments": "उनका अपना PF और निवेश",
    "Your parents’ income a year": "माता-पिता की साल की आय", "Pension, interest and the like, taxed at slab rates": "पेंशन, ब्याज और ऐसी आय, स्लैब की दर से कर",
    "Three years ahead": "तीन साल आगे",
    "The later years assume today’s slabs, limits and rebate. Budgets change them.": "आगे के साल आज के स्लैब, सीमाएँ और छूट (rebate) मानते हैं। बजट इन्हें बदलते हैं।",
    "Expected pay rise a year, %": "साल में वेतन बढ़ने का अंदाज़ा, %", "Used for the next two years": "अगले दो साल के लिए",
    "Your household plan": "आपके परिवार की योजना",
    # the report (static/t/pro-family-page.js)
    "Enter your yearly pay package (CTC) to start.": "शुरू करने के लिए अपना सालाना वेतन पैकेज (CTC) डालें।",
    "—": "—", "Your spouse": "आपका जीवनसाथी", "Your parents: extra tax on the rent": "आपके माता-पिता: किराये पर अतिरिक्त कर", "Household": "परिवार",
    "Tax a year": "साल का कर", "Today, as entered": "आज, जैसा डाला", "With the plan": "योजना के साथ",
    "How this is worked out": "यह कैसे निकाला गया",
    "No family move cuts tax under the figures entered. Either the new regime is cheaper for the person each move would help, or the limits are already used.":
        "डाले गए आँकड़ों पर कोई पारिवारिक क़दम कर नहीं घटाता। या तो जिस व्यक्ति की हर क़दम मदद करता उसके लिए नई व्यवस्था सस्ती है, या सीमाएँ "
        "पहले से इस्तेमाल हो चुकी हैं।",
    "Your home loan is joint, but only your own share is entered. Enter the whole loan (both names) under “Whole loan” to see the best split between you and your spouse.":
        "आपका गृह ऋण संयुक्त है, पर सिर्फ़ आपका हिस्सा डाला गया है। आपके और जीवनसाथी के बीच सबसे अच्छा बँटवारा देखने के लिए “पूरा ऋण” में पूरा "
        "ऋण (दोनों नाम) डालें।",
    "Investing in your spouse’s name: clubbing": "जीवनसाथी के नाम पर निवेश: आय जोड़ना (clubbing)",
    "Money you give your spouse and invest in their name does not move the tax: the income on it is taxed as yours (section 99, old section 64). Only your spouse’s own earnings, a genuine loan to them at interest that is actually paid, and income earned on already-clubbed income count as theirs. Example: a gift of ₹10 lakh at 7% earns ₹70,000 a year, all taxed to you.":
        "जीवनसाथी को दिया और उनके नाम पर लगाया पैसा कर नहीं हटाता: उसकी आय पर कर आपका लगता है (धारा 99, पुरानी धारा 64)। सिर्फ़ जीवनसाथी "
        "की अपनी कमाई, उन्हें ब्याज पर दिया असली कर्ज़ जिसका ब्याज सच में भरा जाए, और पहले से जोड़ी गई आय पर कमाई उनकी गिनी जाती है। "
        "उदाहरण: ₹10 लाख का उपहार 7% पर साल में ₹70,000 कमाता है, जिस पूरे पर कर आपका लगता है।",
    "Household tax, before and after": "परिवार का कर, पहले और बाद", "Family moves, ranked by rupees saved": "पारिवारिक क़दम, बचत के हिसाब से क्रम में",
    "This year and the next two": "यह साल और अगले दो", "Where the old regime stands": "पुरानी व्यवस्था कहाँ खड़ी है",
    "Which deductions lose value as pay grows": "वेतन बढ़ने पर कौन सी कटौतियाँ अपना मूल्य खोती हैं",
    "Gross pay": "कुल वेतन", "Household today": "परिवार आज", "With plan": "योजना के साथ", "Plan saves": "योजना से बचत",
    "Your claims (old regime)": "आपके दावे (पुरानी व्यवस्था)", "Needed for old to match new": "पुरानी को नई के बराबर होने के लिए चाहिए",
    "Gap": "अंतर", "Not reachable": "पहुँच से बाहर", "Old already cheaper": "पुरानी पहले से सस्ती",
    "Deduction, tax it cuts in the old regime": "कटौती, पुरानी व्यवस्था में जितना कर घटाती है",
    "80C: PF, investments and home-loan principal": "80C: PF, निवेश और गृह ऋण का मूलधन",
    "80D: health insurance for you and your parents": "80D: आपका और माता-पिता का स्वास्थ्य बीमा",
    "80CCD(1B): your own NPS": "80CCD(1B): आपका अपना NPS", "Home-loan interest (up to ₹2 lakh)": "गृह ऋण का ब्याज (₹2 लाख तक)",
    "HRA exemption": "HRA छूट",
    "Gross pay less employer PF, gratuity and employer NPS within its limit": "कुल वेतन, घटा नियोक्ता PF, ग्रेच्युटी और सीमा के अंदर नियोक्ता NPS",
    "Household tax today": "परिवार का आज का कर", "Household tax with the plan": "योजना के साथ परिवार का कर",
    "No family move cuts your household’s tax this year": "इस साल कोई पारिवारिक क़दम आपके परिवार का कर नहीं घटाता",
    "Tax saved a year": "साल में बचा कर", "Spend or invest": "ख़र्च या निवेश", "Move": "क़दम",
    "Information, not advice. Later years assume today’s slabs and limits.": "यह जानकारी है, सलाह नहीं। आगे के साल आज के स्लैब और सीमाएँ मानते हैं।",
    # the moves (static/t/pro-family.js)
    "A second limit of its own for your parents: ₹25,000, or ₹50,000 if either parent is 60 or older. It adds to your family limit.":
        "माता-पिता के लिए अपनी अलग दूसरी सीमा: ₹25,000, या माता-पिता में से कोई 60 या ज़्यादा का हो तो ₹50,000। यह आपकी पारिवारिक सीमा में जुड़ती है।",
    "Each earner has an 80D limit, so a second policy paid from your spouse’s own account uses their limit instead of leaving it unused. Two people cannot claim the same premium.":
        "हर कमाने वाले की अपनी 80D सीमा होती है, इसलिए जीवनसाथी के अपने खाते से भरी दूसरी पॉलिसी उनकी सीमा इस्तेमाल करती है, वरना वह बेकार "
        "रहती। एक ही प्रीमियम दो लोग नहीं माँग सकते।",
    "Spouse puts ₹50,000 in NPS Tier 1 (80CCD(1B))": "जीवनसाथी NPS Tier 1 में ₹50,000 डालें (80CCD(1B))",
    "NPS contributions up to ₹50,000 a year beat the ₹1.5 lakh 80C limit as a separate deduction. The money stays locked until retirement.":
        "साल में ₹50,000 तक का NPS योगदान ₹1.5 लाख की 80C सीमा से अलग कटौती है। पैसा रिटायरमेंट तक बंद रहता है।",
    "If your spouse has 80C room left, a PPF, ELSS or tax-saver FD funded from their own earnings gets them the deduction.":
        "जीवनसाथी की 80C में जगह बची हो, तो उनकी अपनी कमाई से PPF, ELSS या टैक्स-सेवर FD उन्हें कटौती दिलाता है।",
    "Split the joint home loan claim between you and your spouse": "संयुक्त गृह ऋण का दावा आपके और जीवनसाथी के बीच बाँटें",
    "Each co-owner who repays the loan claims interest up to ₹2 lakh (a home you live in) and principal inside their own ₹1.5 lakh 80C limit. The split below is the cheapest of 0% to 100% in tenths.":
        "ऋण चुकाने वाला हर सह-मालिक ₹2 लाख तक ब्याज (जिस घर में रहते हैं) और अपनी ₹1.5 लाख की 80C सीमा में मूलधन माँगता है। नीचे का बँटवारा "
        "0% से 100% तक दस-दस प्रतिशत के क़दमों में सबसे सस्ता है।",
    "Pay rent to your parents and claim HRA": "माता-पिता को किराया दें और HRA माँगें",
    "If your parent owns the home you live in, rent paid to them by bank transfer can count for HRA. Your parent pays tax on it, so the saving is net of that.":
        "जिस घर में आप रहते हैं वह माता-पिता का हो, तो उन्हें बैंक ट्रांसफ़र से दिया किराया HRA के लिए गिना जा सकता है। माता-पिता उस पर कर "
        "भरते हैं, इसलिए बचत उसे घटाकर है।",
    "Check before you gift money to your spouse or invest in their name": "जीवनसाथी को पैसा उपहार में देने या उनके नाम पर निवेश से पहले जाँचें",
})
for _den, _dhi, _ren, _rhi in _MOVES:
    E["<b>Keep:</b> " + "; ".join(_den) + "."] = "<b>रखें:</b> " + "; ".join(_dhi) + "।"
    E["<b>Watch:</b> " + " ".join(_ren)] = "<b>ध्यान दें:</b> " + " ".join(_rhi)

P = [
    # moves: titles and how
    (r"^Health cover for you, your spouse and children: up to " + A + r"$", "आपके, जीवनसाथी और बच्चों के लिए स्वास्थ्य बीमा: $1 तक"),
    (r"^Health cover for your parents: up to " + A + r"$", "माता-पिता के लिए स्वास्थ्य बीमा: $1 तक"),
    (r"^Spouse buys and pays for their own health cover: up to " + A + r"$", "जीवनसाथी अपना स्वास्थ्य बीमा ख़ुद लें और भरें: $1 तक"),
    (r"^Spouse uses their own 80C room: " + A + r"$", "जीवनसाथी अपनी 80C की जगह इस्तेमाल करें: $1"),
    (r"^One family limit of " + A + r" covers you, your spouse and your children together, and it includes up to ₹5,000 for a preventive health check-up\.$",
     "$1 की एक पारिवारिक सीमा में आप, जीवनसाथी और बच्चे साथ आते हैं, और इसमें निवारक स्वास्थ्य जाँच के ₹5,000 तक शामिल हैं।"),
    (r"^(Each co-owner who repays the loan .+ in tenths\.) Best split here: you (\d+)%, your spouse (\d+)%\.$",
     "$1 यहाँ सबसे अच्छा बँटवारा: आप $2%, जीवनसाथी $3%।"),
    (r"^Adds " + A + r" a year to the plan \(" + A + r" on its own: it pays with the other moves\); you spend or invest " + A + r"$",
     "योजना में साल के $1 जोड़ता है ($2 अकेले: यह दूसरे क़दमों के साथ फ़ायदा देता है); आप $3 ख़र्च या निवेश करते हैं"),
    (r"^Adds " + A + r" a year to the plan \(" + A + r" on its own: it pays with the other moves\)$",
     "योजना में साल के $1 जोड़ता है ($2 अकेले: यह दूसरे क़दमों के साथ फ़ायदा देता है)"),
    (r"^Adds " + A + r" a year to the plan; you spend or invest " + A + r"$", "योजना में साल के $1 जोड़ता है; आप $2 ख़र्च या निवेश करते हैं"),
    (r"^Adds " + A + r" a year to the plan$", "योजना में साल के $1 जोड़ता है"),
    # the steps of a move
    (r"^(" + _LBL + r"): (.+): " + A + r"$", "$1: $2: $3"),
    (r"^(" + _LBL + r"): " + A + r"$", "$1: $2"),
    (r"^(" + _LBL + r"): (\d+%)$", "$1: $2"),
    (r"^" + A + r" \(60 or older\)$", "$1 (60 या ज़्यादा)"),
    (r"^" + A + r" \(a parent is 60 or older\)$", "$1 (माता-पिता में से कोई 60 या ज़्यादा)"),
    (r"^Rent you claim \((\d+) of 12 months\): " + A + r"$", "आपका माँगा किराया (12 में से $1 महीने): $2"),
    (r"^Household tax in the plan " + A + r"; with every other move but this one, " + A + r"\. Where moves pay only together, the plan’s saving is shared between them\. On its own, from today’s " + A + r", this move saves " + A + r"\.$",
     "योजना में परिवार का कर $1; इस एक को छोड़ बाकी सब क़दमों के साथ $2। जहाँ क़दम साथ में ही फ़ायदा देते हैं, वहाँ योजना की बचत उनमें बाँटी "
     "जाती है। अकेले, आज के $3 से, यह क़दम $4 बचाता है।"),
    (r"^Left out of the plan, because they do not lower the household’s tax under these figures: (.+)\. The cheaper regime for that person is the new one, or there is no tax left to cut\.$",
     "योजना से बाहर, क्योंकि इन आँकड़ों पर ये परिवार का कर नहीं घटाते: $1। उस व्यक्ति के लिए सस्ती व्यवस्था नई है, या घटाने को कर बचा ही नहीं।"),
    (r"^(" + _TITLE + r"[^;]*); (" + _TITLE + r".*)$", "$1; $2"),
    (r"^Confirm with a chartered accountant before relying on a loan\. See " + LNK + r"this site’s clubbing page(</a>)\.$",
     "कर्ज़ पर भरोसा करने से पहले चार्टर्ड अकाउंटेंट से पक्का करें। $1इस साइट का clubbing वाला पन्ना$2 देखें।"),
    # the tables
    (r"^" + A + r" \((old|new) regime\)$", "$1 ($2 व्यवस्था)"),
    (r"^Costs " + A + r" more: do not use$", "$1 ज़्यादा लगता है: इस्तेमाल न करें"),
    (r"^" + A + r" short$", "$1 कम"),
    # the three years
    (r"^<b>Your cheaper regime changes in (\d{4}-\d{2})\.</b> You start on the (old|new) regime and it flips to the (old|new) regime as your pay grows\. Cumulative saving from the plan over three years: <b>"
     + A + r"</b>( \(a year where the year-1 plan would cost more is left out; check it again that year\))?\. Choosing the cheaper regime each year, instead of staying on the dearer one, is worth another <b>" + A + r"</b> over the three years\.$",
     "<b>$1 में आपकी सस्ती व्यवस्था बदलती है।</b> आप $2 व्यवस्था से शुरू करते हैं और वेतन बढ़ने पर यह $3 व्यवस्था में बदल जाती है। तीन साल में "
     "योजना से कुल बचत: <b>$4</b>$5। महँगी व्यवस्था में रहने के बजाय हर साल सस्ती चुनना तीन साल में <b>$6</b> और देता है।"),
    (r"^<b>No change of regime in the three years\.</b> The (old|new) regime stays cheaper for you each year, with today’s claims\. Cumulative saving from the plan over three years: <b>"
     + A + r"</b>( \(a year where the year-1 plan would cost more is left out; check it again that year\))?\. Choosing the cheaper regime each year, instead of staying on the dearer one, is worth another <b>" + A + r"</b> over the three years\.$",
     "<b>तीन साल में व्यवस्था नहीं बदलती।</b> आज के दावों के साथ हर साल आपके लिए $1 व्यवस्था सस्ती रहती है। तीन साल में योजना से कुल "
     "बचत: <b>$2</b>$3। महँगी व्यवस्था में रहने के बजाय हर साल सस्ती चुनना तीन साल में <b>$4</b> और देता है।"),
    (r"^Later years assume today’s slabs, rebate and limits, the same claims, a pay rise of ([\d.]+%) a year on your and your spouse’s pay, and fixed rent, parents’ income and loan\. Budgets can change any of these\.$",
     "आगे के साल आज के स्लैब, छूट (rebate) और सीमाएँ, वही दावे, आपके और जीवनसाथी के वेतन में साल में $1 बढ़ोतरी, और स्थिर किराया, माता-पिता "
     "की आय और ऋण मानते हैं। बजट इनमें से कुछ भी बदल सकते हैं।"),
    (r"^The limits are fixed in rupees \(80C ₹1\.5 lakh, 80D ₹25,000 or ₹50,000, NPS ₹50,000, interest ₹2 lakh\), so as pay grows they cover a smaller share of it: (\d{4}-\d{2}) ([\d.]*%?), (\d{4}-\d{2}) ([\d.]*%?), (\d{4}-\d{2}) ([\d.]*%?) of gross pay\. They count only while the old regime is the cheaper one\.$",
     "सीमाएँ रुपयों में तय हैं (80C ₹1.5 लाख, 80D ₹25,000 या ₹50,000, NPS ₹50,000, ब्याज ₹2 लाख), इसलिए वेतन बढ़ने पर ये उसका छोटा हिस्सा "
     "ढकती हैं: कुल वेतन का $1 में $2, $3 में $4, $5 में $6। ये तभी गिनी जाती हैं जब पुरानी व्यवस्था सस्ती हो।"),
    (r"^You: tax in the (old regime|new regime)$", "आप: $1 में कर"),
    (r"^Your spouse: tax in the (old regime|new regime)$", "आपका जीवनसाथी: $1 में कर"),
    (r"^Your household can save " + EM + A + EM2 + r" a year$", "आपका परिवार साल में $1$2$3 बचा सकता है"),
    (r"^Household tax " + A + r" today, " + A + r" with the plan\.$", "परिवार का कर आज $1, योजना के साथ $2।"),
    (r"^My household tax plan: " + A + r" a year in family moves\. (.+)$", "मेरे परिवार की कर योजना: पारिवारिक क़दमों से साल में $1। $2"),
    (r"^Your household can cut its tax by about " + A + r" a year with these family moves\.$", "इन पारिवारिक क़दमों से आपका परिवार साल में लगभग $1 कर घटा सकता है।"),
    (r"^Under the figures entered, family moves would not cut your household’s tax this year, and your cheaper regime changes in (\d{4}-\d{2})\.$",
     "डाले गए आँकड़ों पर इस साल पारिवारिक क़दम आपके परिवार का कर नहीं घटाते, और $1 में आपकी सस्ती व्यवस्था बदलती है।"),
    (r"^Under the figures entered, family moves would not cut your household’s tax this year\.$",
     "डाले गए आँकड़ों पर इस साल पारिवारिक क़दम आपके परिवार का कर नहीं घटाते।"),
]
W.update({
    " (a year where the year-1 plan would cost more is left out; check it again that year)":
        " (जिस साल पहले साल की योजना महँगी पड़ती, वह छोड़ा गया है; उस साल फिर जाँचें)",
    "Your limit": "आपकी सीमा", "Already declared": "पहले से घोषित", "Extra premium counted": "गिना गया अतिरिक्त प्रीमियम",
    "Parents’ limit": "माता-पिता की सीमा", "Spouse’s limit": "जीवनसाथी की सीमा", "Limit under 80CCD(1B)": "80CCD(1B) की सीमा",
    "80C limit": "80C की सीमा", "Already used by your spouse": "जीवनसाथी पहले से इस्तेमाल कर चुके", "Room used": "इस्तेमाल हुई जगह",
    "Interest and principal you claim": "आपका माँगा ब्याज और मूलधन", "Your tax in the plan": "योजना में आपका कर",
    "Your spouse’s tax in the plan": "योजना में जीवनसाथी का कर", "Your HRA exemption": "आपकी HRA छूट",
    "Extra tax your parents pay (30% off the rent, their cheaper regime)": "माता-पिता का अतिरिक्त कर (किराये पर 30% कटौती, उनकी सस्ती व्यवस्था)",
    "₹50,000": "₹50,000", "₹1,50,000": "₹1,50,000",
})

# Keys another Hindi page already translates: its wording is kept.
for _k in ("HRA exemption",):
    E.pop(_k, None)
