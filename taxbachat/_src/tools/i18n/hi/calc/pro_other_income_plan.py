"""Hindi page hi/pro-other-income-plan/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pro_income.py (the form), tools/_pro_steps.py (the step strip, in pro_family_multi_year_plan.py),
static/t/pro-income-page.js (the report) and static/t/pro-income.js (each move: its title, how and documents)."""
import config as C

from tools.i18n.hi.calc.pro_family_multi_year_plan import STRIP
from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, LNK, RATE, RS

PAGE = dict(
    name="अन्य आय और पूँजीगत लाभ की योजना",
    title=f"अन्य आय और पूँजीगत लाभ की कर योजना, हिन्दी में | {C.SITE_NAME}",
    desc="ब्याज, किराया, लाभांश, शेयर पर लाभ, ESOP, फ़्रीलांस और क्रिप्टो पर कर निकालें, अग्रिम कर की तारीख़ें, ITR फ़ॉर्म और कर घटाने के क़दम देखें।",
    blurb="हर तरह की अन्य आय के साथ और बिना कर, अग्रिम कर की तारीख़ें, ज़रूरी ITR फ़ॉर्म, और कर घटाने के क़दम, बचत के क्रम में।",
    h1="अन्य आय और पूँजीगत लाभ की योजना",
    lede="पेशेवर कर योजना का यह एक क़दम है। वेतन के अलावा जो कमाते हैं वह डालें: ब्याज, लाभांश, किराया, शेयर और फ़ंड पर लाभ, ESOP या "
         "RSU, फ़्रीलांस काम और क्रिप्टो। आपको मिलता है: हर आय से कितना कर जुड़ता है, उस पर कर कैसे लगता है, अग्रिम कर की तारीख़ें, ज़रूरी "
         "ITR फ़ॉर्म, और कर घटाने वाले क़दम, बचत के क्रम में।",
    small="यह जानकारी है, सलाह नहीं। आपके डाले आँकड़ों और इस साइट के अपने डेटा पर बनी योजना। दरें 23 जुलाई 2024 से हुई बिक्री पर लागू हैं। "
          "हर आँकड़ा आयकर विभाग के पोर्टल से मिलाएँ और कोई क़दम उठाने से पहले चार्टर्ड अकाउंटेंट से मिलें। " + SHORT,
    secs=[
        ("इसे कैसे पढ़ें", [
            "पहले आपका वेतन गिना जाता है, फिर हर अन्य आय अपने अलग खाने में। “साथ और बिना” एक तरह की आय हटाकर पूरे साल का कर फिर से निकालता है, "
            "इसलिए फ़र्क़ वह कर है जो वह आय जोड़ती है, स्लैब, छूट (rebate) या अधिभार (surcharge) के बदलाव समेत।",
            "क़दम एक के बाद एक उन्हीं आँकड़ों पर लगाए जाते हैं, इसलिए उनकी रकमें जुड़ती हैं। जो क़दम सिर्फ़ आगे के सालों में फ़ायदा देते हैं, जैसे "
            "अभी कर-मुक्त लाभ बुक करना, उन्हें अलग दिखाया और इस साल के कर से अलग गिना जाता है।"]),
        ("हर आय पर कर कैसे लगता है", [
            "<b>बचत और FD का ब्याज।</b> आय में जुड़कर स्लैब की दर से। सिर्फ़ पुरानी व्यवस्था में बचत खाते के ब्याज के ₹10,000 तक 80TTA में, "
            "या 60 साल की उम्र से जमा के ब्याज के ₹50,000 तक 80TTB में घटते हैं (दोनों अब धारा 153)।",
            "<b>लाभांश।</b> स्लैब की दर से आय में जुड़ता है।",
            "<b>मिला किराया।</b> किराया घटा भरा नगरपालिका कर, घटा मरम्मत के लिए सीधे 30%, घटा ऋण का ब्याज। नुकसान सिर्फ़ पुरानी व्यवस्था में दूसरी "
            "आय से घटता है, साल में ₹2 लाख तक।",
            "<b>सूचीबद्ध शेयर और इक्विटी फ़ंड।</b> अल्पकालिक लाभ (12 महीने या कम) पर 20%। दीर्घकालिक लाभ पर साल के ₹1.25 लाख के ऊपर 12.5%, "
            "₹1.25 लाख तक कर-मुक्त। ये दरें 23 जुलाई 2024 से हुई बिक्री पर हैं।",
            "<b>दूसरी संपत्तियाँ।</b> दीर्घकालिक लाभ पर 12.5%। 23 जुलाई 2024 से पहले ख़रीदी ज़मीन या इमारत बेचने वाला निवासी, कम पड़े तो, "
            "इंडेक्सेशन के साथ 20% दे सकता है: वह लाभ अपने अलग खाने में डालें। अल्पकालिक लाभ और 1 अप्रैल 2023 के बाद ख़रीदे डेट फ़ंड स्लैब "
            "की दर से।",
            "<b>ESOP या RSU।</b> वेस्ट या एक्सरसाइज़ पर मूल्य, घटा आपकी दी क़ीमत, वेतन है और पहले से Form 16 में है। बाद की बिक्री उस मूल्य के "
            "ऊपर पूँजीगत लाभ है। विदेशी शेयर 24 महीने बाद दीर्घकालिक होते हैं।",
            "<b>फ़्रीलांस आय।</b> मुनाफ़ा = प्राप्तियाँ घटा ख़र्च। सूचीबद्ध पेशा बिना बही-खाते के प्राप्तियों का 50% दिखा सकता है (धारा 44ADA, अब "
            "धारा 58); यहाँ प्राप्तियों की सीमा ₹50 लाख ली गई है।",
            "<b>क्रिप्टो।</b> ख़रीद की लागत के बाद लाभ पर सीधे 30%, कोई और ख़र्च नहीं, नुकसान का समायोजन या आगे ले जाना नहीं, और स्रोत पर 1% TDS।"]),
        ("सवाल", [
            "<b>क्या मेरा डेटा कहीं भेजा जाता है?</b> नहीं। हिसाब आपके ब्राउज़र में चलता है। आँकड़े सिर्फ़ इसी ब्राउज़र में रखे जाते हैं, ताकि "
            "योजना के दूसरे पन्ने उन्हें फिर इस्तेमाल कर सकें।",
            "<b>क्या ESOP का मूल्य दो बार गिना जाता है?</b> सिर्फ़ तब, जब आप इसे यहाँ डालें और आपके वेतन में यह पहले से हो। “पहले से वेतन में है” "
            "वाला खाना चुनें, तो यह एक बार, वेतन के रूप में गिना जाता है।",
            "<b>कोई क़दम बेकार क्यों दिखता है?</b> क्योंकि आपके लिए नई व्यवस्था सस्ती है, सीमा पहले से इस्तेमाल हो चुकी है, या उससे बचने वाला कर "
            "शून्य है।"]),
    ])

# Each move's papers to keep (static/t/pro-income.js), joined as the report joins them.
_DOCS = [
    (["Bank interest certificates or the AIS", "Savings-account and deposit statements"],
     ["बैंक के ब्याज प्रमाणपत्र या AIS", "बचत खाते और जमा के स्टेटमेंट"]),
    (["Receipts register or bank statements showing fees", "Form 26AS or AIS for TDS on fees", "Proof your work is a listed profession"],
     ["प्राप्तियों का रजिस्टर या फ़ीस दिखाने वाले बैंक स्टेटमेंट", "फ़ीस पर TDS के लिए Form 26AS या AIS", "सबूत कि आपका काम सूचीबद्ध पेशा है"]),
    (["Contract notes and the broker’s capital gains statement", "Purchase dates for each lot"],
     ["कॉन्ट्रैक्ट नोट और ब्रोकर का पूँजीगत लाभ स्टेटमेंट", "हर लॉट की ख़रीद की तारीख़"]),
    (["Broker’s capital gains statement", "Contract notes showing each sale date"],
     ["ब्रोकर का पूँजीगत लाभ स्टेटमेंट", "हर बिक्री की तारीख़ दिखाने वाले कॉन्ट्रैक्ट नोट"]),
    (["Purchase contract note or statement showing the buy date", "Sale date plan"],
     ["ख़रीद की तारीख़ दिखाने वाला कॉन्ट्रैक्ट नोट या स्टेटमेंट", "बिक्री की तारीख़ की योजना"]),
    (["Broker’s capital gains statement", "Contract notes for the sale and the re-purchase"],
     ["ब्रोकर का पूँजीगत लाभ स्टेटमेंट", "बिक्री और दोबारा ख़रीद के कॉन्ट्रैक्ट नोट"]),
    (["Form 121 declaration to each bank, before the interest is credited", "Your PAN"],
     ["हर बैंक को Form 121 घोषणा, ब्याज जमा होने से पहले", "आपका PAN"]),
    (["Broker’s capital gains statement", "Return filed by the due date"],
     ["ब्रोकर का पूँजीगत लाभ स्टेटमेंट", "अंतिम तारीख़ तक भरा रिटर्न"]),
    (["Rent agreement and receipts", "Municipal tax receipts", "Home-loan interest certificate", "Tenant’s TDS certificate, if any"],
     ["किराये का अनुबंध और रसीदें", "नगरपालिका कर की रसीदें", "गृह ऋण के ब्याज का प्रमाणपत्र", "किरायेदार का TDS प्रमाणपत्र, अगर हो"]),
]

W = {
    "old regime": "पुरानी व्यवस्था", "new regime": "नई व्यवस्था",
    "long-term loss off against long-term gains only": "दीर्घकालिक नुकसान सिर्फ़ दीर्घकालिक लाभ से घटता है",
    "short-term loss off against any gain": "अल्पकालिक नुकसान किसी भी लाभ से घटता है",
}

E = dict(STRIP)
E.update({
    # the form (tools/pro_income.py)
    "Your salary sets the slab your other income is added to. Old-regime claims below are used only if the old regime is the one used.":
        "आपका वेतन तय करता है कि अन्य आय किस स्लैब में जुड़ती है। नीचे के पुरानी व्यवस्था वाले दावे तभी इस्तेमाल होते हैं जब पुरानी व्यवस्था ली जाए।",
    "Everything in the offer, bonus included. Blank: no salary": "ऑफ़र में सब कुछ, बोनस समेत। खाली: कोई वेतन नहीं",
    "Old-regime claims": "पुरानी व्यवस्था के दावे", "Up to ₹50,000": "₹50,000 तक", "Home you live in": "जिस घर में रहते हैं",
    "Interest and dividends, a year": "ब्याज और लाभांश, साल का", "Savings-account interest": "बचत खाते का ब्याज",
    "All your savings accounts": "आपके सभी बचत खाते", "FD, RD and other deposit interest": "FD, RD और दूसरी जमा का ब्याज",
    "Bank, post office, company deposits": "बैंक, डाकघर, कंपनी जमा", "TDS the bank has deducted on interest": "बैंक का ब्याज पर काटा TDS",
    "From Form 26AS or the bank’s certificate": "Form 26AS या बैंक के प्रमाणपत्र से", "From Indian shares and funds": "भारतीय शेयरों और फ़ंड से",
    "TDS on dividends": "लाभांश पर TDS", "10% once a company pays over the yearly limit": "कंपनी साल की सीमा से ज़्यादा दे तो 10%",
    "Rent you receive": "आपको मिलने वाला किराया", "From a home you let out": "किराये पर दिए घर से",
    "Only what you actually paid": "सिर्फ़ जो सच में भरा", "Loan interest on that home": "उस घर के ऋण का ब्याज",
    "A home loan taken for the let-out home": "किराये पर दिए घर के लिए लिया गृह ऋण",
    "Shares and equity funds, sold this year": "शेयर और इक्विटी फ़ंड, इस साल बेचे", "Short-term gains": "अल्पकालिक लाभ",
    "Held 12 months or less. Sale price less cost, summed": "12 महीने या कम रखे। बिक्री मूल्य घटा लागत, सबका जोड़",
    "Long-term gains": "दीर्घकालिक लाभ", "Held more than 12 months": "12 महीने से ज़्यादा रखे",
    "Long-term gain still unsold in your holdings": "आपकी होल्डिंग में बिना बिका दीर्घकालिक लाभ",
    "Optional. To test booking gains before 31 March": "वैकल्पिक। 31 मार्च से पहले लाभ बुक करने की जाँच के लिए",
    "A sale you are still planning: the gain": "जिस बिक्री की अभी योजना है: उसका लाभ",
    "Optional. With both dates below, tests if waiting turns it long-term": "वैकल्पिक। नीचे की दोनों तारीख़ों के साथ, जाँचता है कि रुकने से यह दीर्घकालिक बनता है या नहीं",
    "That holding was bought on": "वह होल्डिंग इस दिन ख़रीदी", "You plan to sell it on": "आप इसे इस दिन बेचना चाहते हैं",
    "Other gains and losses, sold this year": "दूसरे लाभ और नुकसान, इस साल बेचे", "Short-term gains on other assets": "दूसरी संपत्तियों पर अल्पकालिक लाभ",
    "Debt funds bought after 1 April 2023, bonds, and anything else taxed at slab rates": "1 अप्रैल 2023 के बाद ख़रीदे डेट फ़ंड, बॉन्ड, और स्लैब की दर से कर वाली हर चीज़",
    "Long-term gains on other assets": "दूसरी संपत्तियों पर दीर्घकालिक लाभ",
    "Gold, property, unlisted or foreign shares: 12.5%": "सोना, संपत्ति, असूचीबद्ध या विदेशी शेयर: 12.5%",
    "Bought before 23 July 2024, if 20% on the indexed gain is less (residents only). Not in the 12.5% box too":
        "23 जुलाई 2024 से पहले ख़रीदी, अगर इंडेक्स किए लाभ पर 20% कम पड़े (सिर्फ़ निवासी)। 12.5% वाले खाने में भी न डालें",
    "Short-term capital loss": "अल्पकालिक पूँजीगत नुकसान", "Losses already sold at a loss, as a positive number": "नुकसान पर पहले ही बेचे, धनात्मक संख्या में",
    "Long-term capital loss": "दीर्घकालिक पूँजीगत नुकसान", "Sets off long-term gains only": "सिर्फ़ दीर्घकालिक लाभ से घटता है",
    "Loss you could still book before 31 March": "31 मार्च से पहले बुक हो सकने वाला नुकसान",
    "Optional. Holdings that are down, not yet sold": "वैकल्पिक। घाटे वाली होल्डिंग, जो अभी बिकी नहीं",
    "Those holdings were held": "वे होल्डिंग कितने समय रखीं", "12 months or less": "12 महीने या कम", "More than 12 months": "12 महीने से ज़्यादा",
    "ESOP or RSU": "ESOP या RSU", "Value at vest or exercise, less the price you paid": "वेस्ट या एक्सरसाइज़ पर मूल्य, घटा आपकी दी क़ीमत",
    "Taxed as salary. Blank if none this year": "वेतन की तरह कर। इस साल न हो तो खाली",
    "That value is already in the pay entered above": "यह मूल्य ऊपर डाले वेतन में पहले से है",
    "Tick if your Form 16 salary already shows it, so it is not counted twice": "आपके Form 16 के वेतन में यह पहले से दिखे तो चुनें, ताकि दो बार न गिना जाए",
    "Gain on shares you sold: sale price less value at vest": "बेचे शेयरों पर लाभ: बिक्री मूल्य घटा वेस्ट पर मूल्य",
    "Blank if you have not sold": "नहीं बेचे तो खाली", "Those shares were": "वे शेयर थे",
    "Listed Indian, over 12 months": "सूचीबद्ध भारतीय, 12 महीने से ज़्यादा", "Listed Indian, 12 months or less": "सूचीबद्ध भारतीय, 12 महीने या कम",
    "Foreign or unlisted, over 24 months": "विदेशी या असूचीबद्ध, 24 महीने से ज़्यादा", "Foreign or unlisted, 24 months or less": "विदेशी या असूचीबद्ध, 24 महीने या कम",
    "Freelance or side income": "फ़्रीलांस या साइड आय", "Receipts for the year": "साल की प्राप्तियाँ",
    "What clients paid or owe you": "ग्राहकों ने जो दिया या जो बकाया है", "Costs you can show": "जो ख़र्च आप दिखा सकते हैं", "Blank: none": "खाली: कोई नहीं",
    "TDS clients deducted": "ग्राहकों का काटा TDS", "Is it a listed profession?": "क्या यह सूचीबद्ध पेशा है?",
    "Tech, design, consulting, medical, legal and the like can use the 50% scheme": "टेक, डिज़ाइन, कंसल्टिंग, चिकित्सा, क़ानूनी जैसे पेशे 50% वाली योजना ले सकते हैं",
    "Crypto": "क्रिप्टो", "Profit on crypto and other virtual digital assets": "क्रिप्टो और दूसरी वर्चुअल डिजिटल संपत्तियों पर मुनाफ़ा",
    "Cost of buying only is deducted. Add up the profitable sales": "सिर्फ़ ख़रीद की लागत घटती है। मुनाफ़े वाली बिक्रियाँ जोड़ें",
    "Losses on crypto": "क्रिप्टो पर नुकसान", "For information: they save no tax": "जानकारी के लिए: इनसे कोई कर नहीं बचता",
    "TDS deducted on crypto sales": "क्रिप्टो बिक्री पर कटा TDS", "1% at source": "स्रोत पर 1%",
    "Your other income plan": "आपकी अन्य आय की योजना",
    "Long-term gains with indexation, 20%": "इंडेक्सेशन के साथ दीर्घकालिक लाभ, 20%",
    "Basic exemption left over from slab income, used against gains": "स्लैब वाली आय से बची मूल छूट, लाभ के सामने इस्तेमाल",
    "Marginal relief on surcharge": "अधिभार (surcharge) पर राहत (marginal relief)",
    # the report (static/t/pro-income-page.js)
    "Enter your pay, or at least one other income, to start.": "शुरू करने के लिए अपना वेतन, या कम से कम एक अन्य आय डालें।",
    "Tax a year": "साल का कर", "Today, as entered": "आज, जैसा डाला", "With the moves": "क़दमों के साथ",
    "Income": "आय", "Tax with it": "इसके साथ कर", "Tax without it": "इसके बिना कर", "It adds": "यह जोड़ती है",
    "Savings and FD interest": "बचत और FD का ब्याज", "Rent from a let-out home": "किराये पर दिए घर से किराया",
    "Gains on listed shares and equity funds": "सूचीबद्ध शेयरों और इक्विटी फ़ंड पर लाभ",
    "Other capital gains (debt funds, gold, property, unlisted)": "दूसरे पूँजीगत लाभ (डेट फ़ंड, सोना, संपत्ति, असूचीबद्ध)",
    "Capital losses set off": "समायोजित पूँजीगत नुकसान", "ESOP or RSU value at vest or exercise (salary)": "वेस्ट या एक्सरसाइज़ पर ESOP या RSU का मूल्य (वेतन)",
    "Sale of ESOP or RSU shares": "ESOP या RSU शेयरों की बिक्री", "Crypto and other virtual digital assets": "क्रिप्टो और दूसरी वर्चुअल डिजिटल संपत्तियाँ",
    "Slab rates. 80TTA or 80TTB comes off in the old regime only.": "स्लैब की दरें। 80TTA या 80TTB सिर्फ़ पुरानी व्यवस्था में घटता है।",
    "Slab rates, on top of your salary.": "स्लैब की दरें, आपके वेतन के ऊपर।",
    "Rent less municipal tax, less 30%, less loan interest, at slab rates.": "किराया घटा नगरपालिका कर, घटा 30%, घटा ऋण का ब्याज, स्लैब की दर से।",
    "Short-term loss sets off any gain; long-term loss only long-term gains.": "अल्पकालिक नुकसान किसी भी लाभ से घटता है; दीर्घकालिक नुकसान सिर्फ़ दीर्घकालिक लाभ से।",
    "Salary: slab rates, usually already in Form 16.": "वेतन: स्लैब की दरें, आम तौर पर पहले से Form 16 में।",
    "A capital gain: the bucket depends on listed or foreign and how long held.": "पूँजीगत लाभ: खाना इस पर निर्भर है कि सूचीबद्ध है या विदेशी, और कितने समय रखा।",
    "Profit at slab rates; 50% of receipts if you use the presumptive scheme.": "मुनाफ़ा स्लैब की दर से; अनुमानित (presumptive) योजना लें तो प्राप्तियों का 50%।",
    "30% flat on the gain after cost, no set-off, 1% TDS.": "लागत के बाद लाभ पर सीधे 30%, कोई समायोजन नहीं, 1% TDS।",
    "No change in tax; it keeps your position safe": "कर में बदलाव नहीं; यह आपकी स्थिति सुरक्षित रखता है",
    "No move cuts tax under the figures entered. Either the limits are used, or the new regime is cheaper and these moves work only in the old one.":
        "डाले गए आँकड़ों पर कोई क़दम कर नहीं घटाता। या तो सीमाएँ इस्तेमाल हो चुकी हैं, या नई व्यवस्था सस्ती है और ये क़दम सिर्फ़ पुरानी में काम करते हैं।",
    "By": "तक", "Total paid by then": "तब तक कुल भरा", "Pay in this instalment": "इस किस्त में भरें",
    "If an instalment date has passed, pay the shortfall now; interest under sections 234B and 234C may apply, so check it with the Income Tax Department’s portal. Gains that arise after a date are counted in the next instalment.":
        "किस्त की तारीख़ निकल गई हो तो कमी अभी भरें; धारा 234B और 234C का ब्याज लग सकता है, इसलिए आयकर विभाग के पोर्टल से जाँचें। किसी तारीख़ "
        "के बाद हुआ लाभ अगली किस्त में गिना जाता है।",
    "Residents aged 60 or more with no business or professional income do not pay advance tax. Pay any balance, with interest if any, when you file.":
        "60 साल या ज़्यादा उम्र के निवासी, जिनकी कोई कारोबारी या पेशेवर आय नहीं, अग्रिम कर नहीं भरते। बाकी कर, कोई ब्याज हो तो उसके साथ, रिटर्न "
        "भरते समय भरें।",
    "Freelance income with capital gains or other items that ITR-4 does not take means ITR-3.":
        "पूँजीगत लाभ या ऐसी दूसरी चीज़ों के साथ फ़्रीलांस आय, जो ITR-4 नहीं लेता, का मतलब ITR-3।",
    "Freelance income reported under the 50% scheme can go in ITR-4 if nothing else rules it out; on actual profit with books it goes in ITR-3.":
        "50% वाली योजना में दिखाई फ़्रीलांस आय ITR-4 में जा सकती है, अगर कुछ और रोकता न हो; बही-खाते के साथ असल मुनाफ़े पर ITR-3 में जाती है।",
    "These items rule out ITR-1.": "इन चीज़ों की वजह से ITR-1 नहीं चलेगा।",
    "ITR-4 (50% scheme) or ITR-3 (actual profit)": "ITR-4 (50% वाली योजना) या ITR-3 (असल मुनाफ़ा)",
    "short-term capital gains or losses": "अल्पकालिक पूँजीगत लाभ या नुकसान", "crypto (Schedule VDA)": "क्रिप्टो (Schedule VDA)",
    "capital losses to set off or carry forward": "समायोजित करने या आगे ले जाने वाले पूँजीगत नुकसान",
    "shares that may be foreign or unlisted (Schedule FA may apply)": "शेयर जो विदेशी या असूचीबद्ध हो सकते हैं (Schedule FA लागू हो सकता है)",
    "total income above ₹50 lakh": "₹50 लाख से ऊपर कुल आय",
    "Tax, today and with the moves": "कर, आज और क़दमों के साथ", "Tax with and without each income": "हर आय के साथ और बिना कर",
    "Moves, ranked by rupees": "क़दम, रुपयों के क्रम में", "Also note": "यह भी ध्यान दें", "Advance tax": "अग्रिम कर", "Which ITR form": "कौन सा ITR फ़ॉर्म",
    "Salary, each income in its own bucket, losses set off, then slab, special rates and cess": "वेतन, हर आय अपने खाने में, नुकसान समायोजित, फिर स्लैब, विशेष दरें और उपकर (cess)",
    "Total income tax with the moves": "क़दमों के साथ कुल आयकर", "This year’s moves save": "इस साल के क़दमों से बचत",
    "Later-year saving from booking gains tax-free now": "अभी कर-मुक्त लाभ बुक करने से आगे के सालों में बचत",
    "No move cuts the tax on your other income this year": "इस साल कोई क़दम आपकी अन्य आय का कर नहीं घटाता",
    "Rupees": "रुपये", "Tax with": "साथ में कर", "Tax without": "बिना कर", "Adds": "जोड़ता है", "Move": "क़दम",
    "Information, not advice. Rates apply to sales from 23 July 2024.": "यह जानकारी है, सलाह नहीं। दरें 23 जुलाई 2024 से हुई बिक्री पर लागू हैं।",
    "Under the figures entered, no move cuts the tax on your other income this year.": "डाले गए आँकड़ों पर इस साल कोई क़दम आपकी अन्य आय का कर नहीं घटाता।",
    # the moves and notes (static/t/pro-income.js)
    "Claim up to ₹50,000 of deposit interest under 80TTB": "80TTB में जमा के ब्याज के ₹50,000 तक माँगें",
    "Claim up to ₹10,000 of savings-account interest under 80TTA": "80TTA में बचत खाते के ब्याज के ₹10,000 तक माँगें",
    "From age 60, up to ₹50,000 of interest on savings, FDs and RDs with banks, co-operative banks and the post office comes off income.":
        "60 साल की उम्र से, बैंकों, सहकारी बैंकों और डाकघर में बचत, FD और RD के ब्याज के ₹50,000 तक आय से घटते हैं।",
    "Up to ₹10,000 of savings-account interest (not FD or RD interest) comes off income.": "बचत खाते के ब्याज के ₹10,000 तक (FD या RD का ब्याज नहीं) आय से घटते हैं।",
    "Report freelance profit under the 50% presumptive scheme (44ADA)": "फ़्रीलांस मुनाफ़ा 50% वाली अनुमानित योजना (44ADA) में दिखाएँ",
    "Sell loss-making holdings before 31 March to set the loss off against your gains": "घाटे वाली होल्डिंग 31 मार्च से पहले बेचें, ताकि नुकसान आपके लाभ से घटे",
    "Keep the rent agreement, receipts and municipal tax receipts for the let-out home": "किराये पर दिए घर का अनुबंध, रसीदें और नगरपालिका कर की रसीदें रखें",
    "The 30% repairs deduction is automatic (nothing to prove); municipal tax and loan interest need the papers if the department asks.":
        "मरम्मत की 30% कटौती अपने आप मिलती है (कुछ साबित नहीं करना); विभाग पूछे तो नगरपालिका कर और ऋण के ब्याज के काग़ज़ चाहिए।",
    "80TTA and 80TTB apply only in the old regime, and the old regime does not lower your tax here even with them, so no claim is listed.":
        "80TTA और 80TTB सिर्फ़ पुरानी व्यवस्था में लागू हैं, और उनके साथ भी यहाँ पुरानी व्यवस्था आपका कर नहीं घटाती, इसलिए कोई दावा नहीं दिखाया गया।",
    "Receipts above ₹50 lakh: the 50% scheme (44ADA) is not assumed to apply.": "₹50 लाख से ऊपर प्राप्तियाँ: 50% वाली योजना (44ADA) लागू नहीं मानी गई।",
    "The 50% scheme (44ADA) covers only certain professions; other freelance work is taxed on actual profit with books.":
        "50% वाली योजना (44ADA) सिर्फ़ कुछ पेशों के लिए है; दूसरे फ़्रीलांस काम पर बही-खाते के साथ असल मुनाफ़े पर कर लगता है।",
    "Enter both the buy date and the planned sale date to test the holding.": "होल्डिंग जाँचने के लिए ख़रीद की तारीख़ और बिक्री की योजना वाली तारीख़, दोनों डालें।",
    "You said your ESOP or RSU value is already in the pay above (Form 16 salary), so it is counted once, as salary.":
        "आपने बताया कि ESOP या RSU का मूल्य ऊपर के वेतन (Form 16 का वेतन) में पहले से है, इसलिए यह एक बार, वेतन के रूप में गिना गया।",
    "Your ESOP or RSU value is added to your salary here. If your Form 16 already shows it, tick that box so it is not counted twice.":
        "यहाँ आपका ESOP या RSU मूल्य वेतन में जोड़ा गया है। आपके Form 16 में यह पहले से दिखे, तो वह खाना चुनें ताकि दो बार न गिना जाए।",
    "Give the bank Form 121 (the old 15G) so it stops deducting TDS on interest": "बैंक को Form 121 (पुराना 15G) दें ताकि वह ब्याज पर TDS न काटे",
    "Give the bank Form 121 (the old 15H) so it stops deducting TDS on interest": "बैंक को Form 121 (पुराना 15H) दें ताकि वह ब्याज पर TDS न काटे",
})
for _den, _dhi in _DOCS:
    E["<b>Keep:</b> " + "; ".join(_den) + "."] = "<b>रखें:</b> " + "; ".join(_dhi) + "।"

P = [
    (r"^Total income tax \((old regime|new regime)\)$", "कुल आयकर ($1)"),
    (r"^Total income tax today, (old regime|new regime)$", "आज का कुल आयकर, $1"),
    (r"^Saves " + A + r"$", "$1 बचाती है"),
    (r"^Short-term " + RATE + r"; long-term " + RATE + r" above " + RS + r" a year\.$", "अल्पकालिक $1; दीर्घकालिक, साल के $3 के ऊपर $2।"),
    (r"^Long-term " + RATE + r", or " + RATE + r" with indexation on land or buildings bought before 23 July 2024; short-term and debt funds bought after 1 April 2023 at slab rates\.$",
     "दीर्घकालिक $1, या 23 जुलाई 2024 से पहले ख़रीदी ज़मीन या इमारत पर इंडेक्सेशन के साथ $2; अल्पकालिक और 1 अप्रैल 2023 के बाद ख़रीदे डेट फ़ंड "
     "स्लैब की दर से।"),
    # a move's line under its title
    (r"^Worth " + A + r" in later years\. Do it by " + D + r"$", "आगे के सालों में $1 की बचत। $2 तक करें"),
    (r"^Worth " + A + r" this year\. Do it by " + D + r"$", "इस साल $1 की बचत। $2 तक करें"),
    (r"^Worth " + A + r" in later years$", "आगे के सालों में $1 की बचत"),
    (r"^Worth " + A + r" this year$", "इस साल $1 की बचत"),
    (r"^No change in tax; it keeps your position safe\. Do it by " + D + r"$", "कर में बदलाव नहीं; यह आपकी स्थिति सुरक्षित रखता है। $1 तक करें"),
    # the moves
    (r"^(From age 60, .+ comes off income\.|Up to ₹10,000 .+ comes off income\.) Old regime only, claimed in the return\. Using it takes your tax in the (old|new) regime to " + A + r"\.$",
     "$1 सिर्फ़ पुरानी व्यवस्था, रिटर्न में माँगा जाता है। इससे $2 व्यवस्था में आपका कर $3 हो जाता है।"),
    (r"^Profit is taken as 50% of receipts \(" + A + r"\) instead of your actual " + A + r", with no books needed if you stay at or above it\. Only certain professions qualify, and the receipts limit is ₹50 lakh here \(₹75 lakh only if 5% or less is in cash: not assumed\)\. It cuts your tax from " + A + r" to " + A + r"\.$",
     "मुनाफ़ा आपके असल $2 के बजाय प्राप्तियों का 50% ($1) माना जाता है, और इतना या ज़्यादा दिखाएँ तो बही-खाते नहीं चाहिए। सिर्फ़ कुछ पेशे योग्य हैं, "
     "और यहाँ प्राप्तियों की सीमा ₹50 लाख है (₹75 लाख सिर्फ़ तब, जब 5% या कम नकद हो: यह नहीं माना गया)। इससे आपका कर $3 से $4 हो जाता है।"),
    (r"^Selling holdings that are down by " + A + r" now sets that (long-term loss off against long-term gains only|short-term loss off against any gain) this year, cutting tax by " + A + r"\. Check how long you held them: the holding period decides which kind of loss it is\. You can buy back, but the shares you hold afterwards start a new cost and date\.$",
     "$1 के घाटे वाली होल्डिंग अभी बेचें, तो इस साल वह $2, और कर $3 घटता है। देखें कि कितने समय रखीं: रखने की अवधि तय करती है कि नुकसान किस तरह का है। "
     "आप फिर ख़रीद सकते हैं, पर बाद के शेयरों की लागत और तारीख़ नई शुरू होती है।"),
    (r"^Move " + A + r" of long-term share gains into next tax year$", "शेयरों के $1 के दीर्घकालिक लाभ को अगले कर वर्ष में ले जाएँ"),
    (r"^Your long-term gains on listed shares and equity funds are " + A + r", " + A + r" over the " + RS + r" tax-free limit\. Selling " + A + r" of it after 31 March uses next year’s fresh " + RS + r" instead, so the saving is " + A + r" if next year’s exemption is unused\. A fall in price while you wait is a risk\.$",
     "सूचीबद्ध शेयरों और इक्विटी फ़ंड पर आपका दीर्घकालिक लाभ $1 है, $3 की कर-मुक्त सीमा से $2 ज़्यादा। इसमें से $4 31 मार्च के बाद बेचें तो अगले साल "
     "की नई $5 की सीमा लगती है, इसलिए अगले साल की छूट इस्तेमाल न हुई हो तो बचत $6 है। रुकने के दौरान दाम गिरने का जोखिम है।"),
    (r"^Hold the share or fund until " + D + r", when the gain turns long-term$", "शेयर या फ़ंड $1 तक रखें, जब लाभ दीर्घकालिक हो जाता है"),
    (r"^Bought " + D + r" and planned to sell " + D + r": under a year, so the " + A + r" gain is short-term at " + RATE + r"\. Sold on or after " + D
     + r" it is long-term at " + RATE + r", with the first " + RS + r" a year tax-free\. The saving is " + A + r"\. The price can move while you wait\.$",
     "$1 को ख़रीदा और $2 को बेचने की योजना: एक साल से कम, इसलिए $3 का लाभ $4 पर अल्पकालिक है। $5 को या उसके बाद बेचें तो यह $6 पर दीर्घकालिक है, "
     "और साल के पहले $7 कर-मुक्त। बचत $8 है। रुकने के दौरान दाम बदल सकता है।"),
    (r"^Book long-term gains up to " + A + r" before 31 March \(tax-free\) and buy back$", "31 मार्च से पहले $1 तक दीर्घकालिक लाभ बुक करें (कर-मुक्त) और फिर ख़रीदें"),
    (r"^(You have .+ of long-term gain not yet booked\.|Enter the long-term gain still sitting in your holdings to see the figure\.) (Selling up to .+)$", "$1 $2"),
    (r"^You have " + A + r" of long-term gain not yet booked\.$", "आपका $1 का दीर्घकालिक लाभ अभी बुक नहीं हुआ है।"),
    (r"^Enter the long-term gain still sitting in your holdings to see the figure\.$", "आँकड़ा देखने के लिए होल्डिंग में पड़ा दीर्घकालिक लाभ डालें।"),
    (r"^Selling up to " + A + r" \(the part of the " + RS + r" limit your sales have not used\) costs no tax, and buying back resets your cost, so that much is never taxed later\. The saving, " + A
     + r" per (₹[\d,]+) booked, at most, comes when you later sell at today’s " + RATE + r" plus cess, before any surcharge\. Brokerage and STT apply, and the buy-back price can differ from your sale price\.$",
     "$1 तक बेचना ($2 की सीमा का वह हिस्सा जो आपकी बिक्री ने इस्तेमाल नहीं किया) कर-मुक्त है, और फिर ख़रीदने से आपकी लागत नई हो जाती है, इसलिए "
     "इतने पर बाद में कभी कर नहीं लगता। बचत, $3 (हर $4 बुक करने पर, ज़्यादा से ज़्यादा), तब मिलती है जब आप बाद में बेचते हैं, आज की $5 दर और उपकर (cess) पर, अधिभार से पहले। ब्रोकरेज "
     "और STT लगते हैं, और दोबारा ख़रीद का दाम बिक्री के दाम से अलग हो सकता है।"),
    (r"^Selling up to " + A + r" \(the part of the " + RS + r" limit your sales have not used\) costs no tax, and buying back resets your cost, so that much is never taxed later\. The saving, " + A
     + r", comes when you later sell at today’s " + RATE + r" plus cess, before any surcharge\. Brokerage and STT apply, and the buy-back price can differ from your sale price\.$",
     "$1 तक बेचना ($2 की सीमा का वह हिस्सा जो आपकी बिक्री ने इस्तेमाल नहीं किया) कर-मुक्त है, और फिर ख़रीदने से आपकी लागत नई हो जाती है, इसलिए "
     "इतने पर बाद में कभी कर नहीं लगता। बचत, $3, तब मिलती है जब आप बाद में बेचते हैं, आज की $4 दर और उपकर (cess) पर, अधिभार से पहले। ब्रोकरेज "
     "और STT लगते हैं, और दोबारा ख़रीद का दाम बिक्री के दाम से अलग हो सकता है।"),
    (r"^Your total tax for the year works out at " + A + r", so you may give the bank this declaration and keep " + A + r" of TDS in hand instead of waiting for a refund\. It is not a saving of tax, only of cash flow, and it is allowed only when your tax for the year will really be nil\.$",
     "साल का आपका कुल कर $1 बनता है, इसलिए आप बैंक को यह घोषणा देकर रिफंड का इंतज़ार करने के बजाय $2 का TDS हाथ में रख सकते हैं। यह कर की बचत "
     "नहीं, सिर्फ़ नकदी की है, और तभी दी जा सकती है जब साल का कर सच में शून्य हो।"),
    (r"^File your return on time so " + A + r" of unused capital loss carries forward$", "रिटर्न समय पर भरें ताकि $1 का बिना इस्तेमाल पूँजीगत नुकसान आगे जाए"),
    (r"^Losses left after set-off \(" + A + r" short-term, " + A + r" long-term\) carry forward for eight years only if you report them in a return filed on time\. A long-term loss sets off only long-term gains\.$",
     "समायोजन के बाद बचे नुकसान ($1 अल्पकालिक, $2 दीर्घकालिक) आठ साल आगे तभी जाते हैं जब आप इन्हें समय पर भरे रिटर्न में दिखाएँ। दीर्घकालिक नुकसान "
     "सिर्फ़ दीर्घकालिक लाभ से घटता है।"),
    (r"^The 50% scheme would add " + A + r" to your tax against your actual profit, so it is not recommended; if you report less than 50% you need books, and an audit above the basic exemption\.$",
     "असल मुनाफ़े के मुक़ाबले 50% वाली योजना आपके कर में $1 जोड़ती, इसलिए यह सुझाई नहीं जाती; 50% से कम दिखाएँ तो बही-खाते चाहिए, और मूल छूट से "
     "ऊपर ऑडिट।"),
    (r"^The long-term date, " + D + r", falls after 31 March, so waiting moves the sale into the next tax year\.$",
     "दीर्घकालिक होने की तारीख़, $1, 31 मार्च के बाद है, इसलिए रुकने से बिक्री अगले कर वर्ष में चली जाती है।"),
    (r"^Form 121 \(the old 15G and 15H\) is for people whose tax for the year will be nil\. Your tax comes to " + A + r", so TDS of " + A + r" is simply a credit against it in your return\.$",
     "Form 121 (पुराने 15G और 15H) उन लोगों के लिए है जिनका साल का कर शून्य होगा। आपका कर $1 बनता है, इसलिए $2 का TDS रिटर्न में बस उसके सामने "
     "क्रेडिट है।"),
    (r"^A loss on crypto \(" + A + r"\) cannot be set off against any other income or gain, and cannot be carried forward, so it saves no tax\.$",
     "क्रिप्टो पर नुकसान ($1) किसी दूसरी आय या लाभ से नहीं घटता, और आगे भी नहीं जाता, इसलिए इससे कोई कर नहीं बचता।"),
    # the sections of the report
    (r"^Long-term gains on listed shares and equity funds after losses: " + A + r"\. Tax-free limit for the year " + A + r": " + A + r" used, " + A + r" left\. Only the part above the limit is taxed, at " + RATE + r"\.$",
     "नुकसान के बाद सूचीबद्ध शेयरों और इक्विटी फ़ंड पर दीर्घकालिक लाभ: $1। साल की कर-मुक्त सीमा $2: $3 इस्तेमाल, $4 बाकी। सिर्फ़ सीमा से ऊपर का "
     "हिस्सा $5 पर कर योग्य है।"),
    (r"^Tax on these incomes after " + A + r" of TDS is <b>" + A + r"</b>, so advance tax is due\. " + A + r" of it is on freelance profit under the 50% scheme, which can all be paid by 15 March\.$",
     "$1 TDS के बाद इन आयों पर कर <b>$2</b> है, इसलिए अग्रिम कर देय है। इसमें से $3 50% वाली योजना के फ़्रीलांस मुनाफ़े पर है, जो पूरा 15 मार्च तक भरा जा सकता है।"),
    (r"^Tax on these incomes after " + A + r" of TDS is <b>" + A + r"</b>, so advance tax is due\.$",
     "$1 TDS के बाद इन आयों पर कर <b>$2</b> है, इसलिए अग्रिम कर देय है।"),
    (r"^" + D + r" \(passed\)$", "$1 (निकल गई)"),
    (r"^Tax on this income after TDS is " + A + r", under " + A + r", so advance tax is not due\. Pay any balance when you file\.$",
     "TDS के बाद इस आय पर कर $1 है, $2 से कम, इसलिए अग्रिम कर देय नहीं। बाकी कर रिटर्न भरते समय भरें।"),
    (r"^<b>(ITR-\d)\.</b> (.+) Today as entered: (.+)\.$", "<b>$1।</b> $2 अभी जैसा डाला: $3।"),
    (r"^<b>(ITR-\d)\.</b> (.+)$", "<b>$1।</b> $2"),
    (r"^Salary, interest, dividends, rent from up to two homes and long-term share gains up to " + RS + r" fit ITR-1\.$",
     "वेतन, ब्याज, लाभांश, दो घरों तक का किराया और $1 तक के शेयरों के दीर्घकालिक लाभ ITR-1 में आते हैं।"),
    (r"^long-term gains above " + RS + r" on listed shares, or long-term gains on other assets$", "सूचीबद्ध शेयरों पर $1 से ऊपर दीर्घकालिक लाभ, या दूसरी संपत्तियों पर दीर्घकालिक लाभ"),
    (r"^Form rules change and have exceptions\. Check the form’s own instructions on the Income Tax Department’s portal, or see this site’s " + LNK + r"ITR form guide(</a>)\.$",
     "फ़ॉर्म के नियम बदलते हैं और उनमें अपवाद हैं। आयकर विभाग के पोर्टल पर फ़ॉर्म के अपने निर्देश देखें, या इस साइट की $1ITR फ़ॉर्म गाइड$2 देखें।"),
    (r"^<b>ESOP and RSU: do not count it twice\.</b> You said the " + A + r" value is already in the pay entered, so it is taxed once, as salary\. Your later sale is only the gain over the value at vest\.$",
     "<b>ESOP और RSU: दो बार न गिनें।</b> आपने बताया कि $1 का मूल्य डाले वेतन में पहले से है, इसलिए इस पर एक बार, वेतन के रूप में कर लगता है। बाद की "
     "बिक्री पर सिर्फ़ वेस्ट के मूल्य से ऊपर का लाभ है।"),
    (r"^<b>ESOP and RSU: do not count it twice\.</b> The " + A + r" value at vest or exercise is added to your salary here\. If your Form 16 already shows it, tick the box in the form so it is not added again\. Your later sale is only the gain over the value at vest\.$",
     "<b>ESOP और RSU: दो बार न गिनें।</b> वेस्ट या एक्सरसाइज़ पर $1 का मूल्य यहाँ आपके वेतन में जोड़ा गया है। आपके Form 16 में यह पहले से दिखे, तो फ़ॉर्म "
     "में वह खाना चुनें ताकि यह फिर न जुड़े। बाद की बिक्री पर सिर्फ़ वेस्ट के मूल्य से ऊपर का लाभ है।"),
    (r"^At " + RATE + r" plus " + RATE + r" cess on the gain booked$", "बुक किए लाभ पर $1 और $2 उपकर (cess)"),
    (r"^Your other-income moves are worth " + EM + A + EM2 + r"$", "आपकी अन्य आय के क़दमों की क़ीमत $1$2$3 है"),
    (r"^Tax " + A + r" today, " + A + r" with this year’s moves; " + A + r" more comes in later years\.$",
     "कर आज $1, इस साल के क़दमों के साथ $2; आगे के सालों में $3 और मिलते हैं।"),
    (r"^Tax " + A + r" today, " + A + r" with this year’s moves\.$", "कर आज $1, इस साल के क़दमों के साथ $2।"),
    (r"^My other-income tax plan: (.+)$", "मेरी अन्य आय की कर योजना: $1"),
    (r"^Moves on your other income are worth about " + A + r", of which " + A + r" comes in later years\.$",
     "आपकी अन्य आय के क़दमों की क़ीमत लगभग $1 है, जिसमें से $2 आगे के सालों में मिलते हैं।"),
    (r"^Moves on your other income are worth about " + A + r" this year\.$", "इस साल आपकी अन्य आय के क़दमों की क़ीमत लगभग $1 है।"),
]

# Keys another Hindi page already translates: its wording is kept.
for _k in ("Crypto and other virtual digital assets",):
    E.pop(_k, None)
