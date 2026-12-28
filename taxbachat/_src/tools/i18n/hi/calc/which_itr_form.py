"""Hindi page hi/which-itr-form/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/filing_guide.py (the form), static/t/fguide-itr.js and static/t/fguide-lib.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, LNK

PAGE = dict(
    name="कौन सा ITR फ़ॉर्म भरूँ?",
    title=f"कौन सा ITR फ़ॉर्म भरूँ? ITR-1, 2, 3 या 4, हिन्दी में | {C.SITE_NAME}",
    desc="कुछ सवालों के जवाब दें और जानें कि आपको ITR-1, ITR-2, ITR-3 या ITR-4 भरना है, किन कारणों से, और उसकी अंतिम तारीख़ क्या है।",
    blurb="कुछ सवालों से जानें कि ITR-1, 2, 3 या 4 में से कौन सा फ़ॉर्म, क्यों, और कब तक।",
    h1="कौन सा ITR फ़ॉर्म भरूँ?",
    lede="बताएँ कि कर के हिसाब से आप कहाँ रहते हैं और आपकी आय किस तरह की थी। आपको दिखेगा कि कौन सा फ़ॉर्म भरना है, बाक़ी फ़ॉर्म क्यों नहीं, "
         "क्या बदलने से जवाब बदलेगा, और अंतिम तारीख़ कब है।",
    small="यह 30 मार्च 2026 को अधिसूचित (notified) रिटर्न फ़ॉर्म पर चलता है, जो 2025-26 की आय के लिए हैं (पोर्टल पर सबसे नए), क्योंकि कर वर्ष "
          "2026-27 के फ़ॉर्म अभी नहीं आए। कंपनी, फ़र्म, ट्रस्ट या ITR-5 से ITR-7 इसमें नहीं हैं। " + SHORT,
    secs=[("जवाब कैसे निकलता है", [
        "चार बातें तय करती हैं: आप साधारण निवासी (ordinarily resident) व्यक्ति हैं या नहीं, आपकी आय किस तरह की है, कितनी है, और विदेश में आपका कुछ है या नहीं।",
        "पन्ना सबसे सरल फ़ॉर्म ITR-1 से शुरू करता है, और जब भी आपकी कोई बात किसी फ़ॉर्म को बाहर करती है, अगले फ़ॉर्म पर जाता है। हर लागू नियम “हमने कैसे निकाला” में दिखता है।",
        "<b>ITR-1 (सहज):</b> वेतन या पेंशन, दो घर तक, अन्य स्रोत, थोड़ी खेती की आय और सीमा तक शेयरों का दीर्घकालिक लाभ वाला निवासी व्यक्ति।",
        "<b>ITR-2:</b> कारोबार या पेशे की आय के बिना व्यक्ति या HUF।",
        "<b>ITR-3:</b> कारोबार या पेशे की आय वाला व्यक्ति या HUF, जो खाते रखता है, ट्रेडिंग करता है, या ITR-4 नहीं भर सकता।",
        "<b>ITR-4 (सुगम):</b> निवासी व्यक्ति या HUF जिसकी कारोबार या पेशे की आय अनुमानित (presumptive: 44AD, 44ADA, 44AE) है, साथ में ITR-1 वाली रोज़मर्रा की आय।"]),
          ("आम ग़लतियाँ", [
        "साल के भीतर शेयर बेचकर ITR-1 भरना। Form 130 में यह नहीं दिखता, पर आपके AIS में दिखता है।",
        "शेयरों के दीर्घकालिक लाभ की सीमा को हर बिक्री की सीमा समझना। यह पूरे साल का कुल लाभ है।",
        "विदेशी शेयर, RSU या विदेशी बैंक खाता होते हुए ITR-1 चुनना। इनके लिए Schedule FA चाहिए, जो सिर्फ़ ITR-2 और ITR-3 में है।",
        "खाते रखते हुए, F&O ट्रेडिंग करते हुए, आगे ले जाने वाला घाटा होते हुए, या कंपनी डायरेक्टर होते हुए ITR-4 चुनना।",
        "ग़लत फ़ॉर्म भरकर दोषपूर्ण रिटर्न (defective return) का नोटिस पाना। तब सही फ़ॉर्म पर फिर से भरना पड़ता है।"]),
          ("कर वर्ष 2026-27 के फ़ॉर्म", [
        "कर वर्ष 2026-27 के रिटर्न 2027 में आयकर अधिनियम, 2025 के section 263 (पुराना section 139) के तहत भरे जाएँगे। पोर्टल पर आप निर्धारण वर्ष की जगह “कर वर्ष” चुनेंगे।",
        "उसके फ़ॉर्म आयकर नियम, 2026 के तहत अधिसूचित होंगे; यह पन्ना जाँचते समय वे पोर्टल पर नहीं थे। नए फ़ॉर्म आने पर उन्हें देख लें।",
        "जिस व्यक्ति की कारोबार की आय नहीं है और वह देर से रिटर्न भरता है, उस पर नई व्यवस्था में कर लगता है।"]),
          ("सवाल", [
        "<b>ITR-1 भर सकता हूँ तो क्या ITR-2 भर सकता हूँ?</b> हाँ। ITR-2 में वह सब आता है जो ITR-1 में, पर वह लंबा है।",
        "<b>मैं NRI हूँ। कौन सा फ़ॉर्म?</b> कारोबार की आय न हो तो ITR-2, हो तो ITR-3। अनिवासी और RNOR, दोनों ITR-1 या ITR-4 नहीं भर सकते।",
        "<b>छोटी फ़्रीलांस आय के लिए क्या ITR-3 चाहिए?</b> हमेशा नहीं। अनुमानित योजना (presumptive scheme) अपनाएँ और कोई और शर्त लागू न हो तो ITR-4 काफ़ी है।"])])

W = {}

E = {
    "Quick start": "जल्दी शुरू करें",
    "Fills the form for a common case; change anything after": "एक आम मामले के लिए फ़ॉर्म भर देता है; बाद में कुछ भी बदलें",
    "Salaried only": "सिर्फ़ वेतनभोगी",
    "Salary + shares or mutual funds": "वेतन + शेयर या म्यूचुअल फ़ंड",
    "Freelancer or professional": "फ़्रीलांसर या पेशेवर",
    "Small business": "छोटा कारोबार",
    "Where you lived for tax in 2026-27": "2026-27 में कर के हिसाब से आप कहाँ रहे",
    "In India for 182 days or more in the year makes you resident; other tests apply. Not sure? Use the residential status calculator": "साल में 182 दिन या ज़्यादा भारत में रहने पर आप निवासी हैं; और भी शर्तें हैं। पक्का नहीं? निवास स्थिति कैलकुलेटर इस्तेमाल करें",
    "You are filing as": "आप किस रूप में भर रहे हैं",
    "HUF is a Hindu undivided family": "HUF यानी हिन्दू अविभाजित परिवार",
    "Individual": "व्यक्ति",
    "My total income is more than ₹50 lakh": "मेरी कुल आय ₹50 lakh से ज़्यादा है",
    "Before deductions, but leave out long-term gains on shares of up to ₹1.25 lakh": "कटौतियों से पहले, पर ₹1.25 lakh तक का शेयरों का दीर्घकालिक लाभ छोड़कर",
    "I have salary or a pension": "मुझे वेतन या पेंशन मिलती है",
    "House properties you own": "आपकी मकान संपत्तियाँ",
    "Count homes you live in as well as houses you let out": "रहने वाले घर और किराये पर दिए घर, दोनों गिनें",
    "3 or more": "3 या ज़्यादा",
    "Shares and equity funds held more than a year": "एक साल से ज़्यादा रखे शेयर और इक्विटी फ़ंड",
    "I sold shares or equity funds within a year (short-term gains)": "मैंने एक साल के भीतर शेयर या इक्विटी फ़ंड बेचे (अल्पकालिक लाभ)",
    "I sold property, gold, bonds, debt funds, or unlisted or foreign shares": "मैंने संपत्ति, सोना, बॉन्ड, डेट फ़ंड, या असूचीबद्ध या विदेशी शेयर बेचे",
    "I sold or traded crypto or other digital assets": "मैंने क्रिप्टो या अन्य डिजिटल संपत्ति बेची या उसका लेन-देन किया",
    "I won a lottery, betting or online game prize": "मैंने लॉटरी, सट्टे या ऑनलाइन गेम का इनाम जीता",
    "My farming income is more than ₹5,000": "मेरी खेती की आय ₹5,000 से ज़्यादा है",
    "A spouse’s or child’s income is added to mine": "पति/पत्नी या बच्चे की आय मेरी आय में जुड़ती है",
    "Clubbing": "आय जोड़ना (clubbing)",
    "Business or professional income": "कारोबार या पेशे की आय",
    "Freelancing, consulting, YouTube and shops count as business or profession": "फ़्रीलांसिंग, कंसल्टिंग, YouTube और दुकान कारोबार या पेशे में गिने जाते हैं",
    "I trade futures and options, or intraday": "मैं फ़्यूचर्स और ऑप्शंस, या इंट्राडे ट्रेडिंग करता हूँ",
    "I own more than ten goods vehicles (trucks or lorries) that I ply, hire or lease": "मेरे दस से ज़्यादा माल वाहन (ट्रक या लॉरी) हैं जिन्हें मैं चलाता, भाड़े या लीज़ पर देता हूँ",
    "Section 44AE covers up to ten at any time in the year": "Section 44AE साल में किसी भी समय दस वाहनों तक लागू है",
    # round-112 I19: the folds
    "Income over ₹50 lakh, or filing for an HUF": "₹50 lakh से ज़्यादा आय, या HUF के लिए रिटर्न",
    "Open it if either is true": "इनमें से कोई बात सही हो तो खोलें",
    "Any other income": "कोई और आय",
    "Property, gold, crypto, lottery, farming, family": "संपत्ति, सोना, क्रिप्टो, लॉटरी, खेती, परिवार",
    "F&O or intraday trading, or many trucks": "F&O या इंट्राडे ट्रेडिंग, या बहुत सारे ट्रक",
    "Assets abroad, director, losses, ESOPs, cash": "विदेश में संपत्ति, डायरेक्टर, घाटे, ESOP, नक़द",
    "Other things that decide it": "और बातें जो इसे तय करती हैं",
    "Tick any that apply": "जो लागू हों उन पर टिक करें",
    "I hold assets or earn income abroad": "मेरी विदेश में संपत्ति या आय है",
    "Bank account, shares, property, or signing authority": "बैंक खाता, शेयर, संपत्ति, या हस्ताक्षर का अधिकार",
    "I am a director of a company, or held unlisted shares": "मैं कंपनी डायरेक्टर हूँ, या असूचीबद्ध शेयर रखे",
    "I have a loss to carry forward, or one carried from earlier years": "मेरा आगे ले जाने वाला घाटा है, या पिछले सालों से आया घाटा",
    "Tax on my startup ESOPs is deferred": "मेरे स्टार्टअप ESOP का कर टला हुआ (deferred) है",
    "TDS was cut on my cash withdrawals": "मेरी नक़द निकासी पर TDS कटा",
    "Section 194N, now 393": "Section 194N, अब 393",
    "Your ITR form": "आपका ITR फ़ॉर्म",
    "Choose one": "एक चुनें",
    "Resident but not ordinarily resident (RNOR)": "निवासी पर साधारण निवासी नहीं (RNOR)",
    "Up to ₹1.25 lakh in the year": "साल में ₹1.25 lakh तक",
    "More than ₹1.25 lakh": "₹1.25 lakh से ज़्यादा",
    "Presumptive scheme (44AD, 44ADA, 44AE; now section 58)": "अनुमानित योजना (44AD, 44ADA, 44AE; अब section 58)",
    "With books of account": "खाते (books of account) रखकर",
    "Pay from a firm I am a partner in": "जिस फ़र्म में मैं पार्टनर हूँ उससे वेतन",
}

P = [
]

# ---- what static/t/fguide-lib.js (TB.fguide.itr) and static/t/fguide-itr.js write
import re as _re

# The reasons a form is ruled out; they come joined ("a, b and c"), so a list of them is matched piece by piece.
_WHY = {
    "being an HUF": "HUF होना", "being a non-resident": "अनिवासी होना",
    "being resident but not ordinarily resident": "निवासी पर साधारण निवासी नहीं (RNOR) होना",
    "income above ₹50 lakh": "₹50 lakh से ज़्यादा आय", "more than two house properties": "दो से ज़्यादा मकान संपत्तियाँ",
    "long-term gains on shares above ₹1.25 lakh": "शेयरों पर ₹1.25 lakh से ज़्यादा दीर्घकालिक लाभ",
    "short-term capital gains": "अल्पकालिक पूँजीगत लाभ", "gains on property, gold or other assets": "संपत्ति, सोने या अन्य परिसंपत्तियों पर लाभ",
    "crypto": "क्रिप्टो", "income or assets abroad": "विदेश में आय या संपत्ति",
    "a directorship or unlisted shares": "डायरेक्टर होना या असूचीबद्ध शेयर", "agricultural income above ₹5,000": "₹5,000 से ज़्यादा खेती की आय",
    "losses to carry forward": "आगे ले जाने वाले घाटे", "deferred tax on startup ESOPs": "स्टार्टअप ESOP पर टला हुआ कर",
    "lottery, betting or online game winnings": "लॉटरी, सट्टे या ऑनलाइन गेम के इनाम", "TDS on cash withdrawals": "नक़द निकासी पर TDS",
    "business or professional income": "कारोबार या पेशे की आय",
    "keeping regular accounts instead of the presumptive scheme": "अनुमानित योजना की जगह नियमित खाते रखना",
    "pay from a firm you’re a partner in": "जिस फ़र्म में आप पार्टनर हैं उससे वेतन",
    "a partner’s pay from a firm, which isn’t presumptive income": "फ़र्म से पार्टनर का वेतन, जो अनुमानित आय नहीं है",
    "more than ten goods vehicles, which section 44AE doesn’t cover": "दस से ज़्यादा माल वाहन, जो section 44AE में नहीं आते",
    "F&O or intraday trading": "F&O या इंट्राडे ट्रेडिंग",
    "trading, which is reported with its actual profit or loss": "ट्रेडिंग, जो असली लाभ या घाटे के साथ बताई जाती है",
}
W.update(_WHY)
_R = "(" + "|".join(_re.escape(k) for k in sorted(_WHY, key=len, reverse=True)) + ")"

E.update({
    "File": "भरें",
    "ITR-1 (Sahaj)": "ITR-1 (सहज)", "ITR-4 (Sugam)": "ITR-4 (सुगम)",
    "Your form": "आपका फ़ॉर्म", "Not for you": "आपके लिए नहीं", "Not needed": "ज़रूरत नहीं", "Also possible": "यह भी चल सकता है",
    "Due date": "अंतिम तारीख़", "Late return": "विलंबित रिटर्न",
    "with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh": "₹1,000 शुल्क के साथ, या आय ₹5 lakh से ज़्यादा हो तो ₹5,000",
    "E-verify": "ई-सत्यापन (E-verify)", "Aadhaar OTP, net banking or a bank EVC": "आधार OTP, नेट बैंकिंग या बैंक EVC",
    "Within 30 days": "30 दिनों के भीतर",
    "For residents with salary or pension, up to two houses, interest and other everyday income, up to ₹50 lakh in all.":
        "वेतन या पेंशन, दो घर तक, ब्याज और अन्य रोज़मर्रा की आय वाले निवासियों के लिए, कुल ₹50 lakh तक।",
    "For individuals and HUFs with no business income: capital gains, income or assets abroad, more than two houses, or income above ₹50 lakh.":
        "बिना कारोबारी आय वाले व्यक्तियों और HUF के लिए: पूँजीगत लाभ, विदेश में आय या संपत्ति, दो से ज़्यादा घर, या ₹50 lakh से ज़्यादा आय।",
    "For individuals and HUFs with business or professional income, including F&O and intraday trading.":
        "कारोबार या पेशे की आय वाले व्यक्तियों और HUF के लिए, F&O और इंट्राडे ट्रेडिंग सहित।",
    "For residents with presumptive business or professional income under sections 44AD, 44ADA or 44AE, up to ₹50 lakh in all.":
        "sections 44AD, 44ADA या 44AE के तहत अनुमानित कारोबारी या पेशेवर आय वाले निवासियों के लिए, कुल ₹50 lakh तक।",
    "Only for business or professional income.": "सिर्फ़ कारोबार या पेशे की आय के लिए।",
    "Only for presumptive business or professional income.": "सिर्फ़ अनुमानित कारोबारी या पेशेवर आय के लिए।",
    "What would change it.": "क्या बदलने से जवाब बदलेगा।",
    "Selling shares or funds within a year, over ₹1.25 lakh of long-term gains on shares, selling property, gold or crypto, a third house, assets abroad or income above ₹50 lakh would mean ITR-2. Freelance or business income would mean ITR-4 or ITR-3.":
        "एक साल के भीतर शेयर या फ़ंड बेचना, शेयरों पर ₹1.25 lakh से ज़्यादा दीर्घकालिक लाभ, संपत्ति, सोना या क्रिप्टो बेचना, तीसरा घर, विदेश में संपत्ति या ₹50 lakh से ज़्यादा आय हो तो ITR-2। फ़्रीलांस या कारोबार की आय हो तो ITR-4 या ITR-3।",
    "Short-term gains, over ₹1.25 lakh of long-term gains on shares, other capital gains, crypto, a third house, assets abroad, income above ₹50 lakh or keeping regular accounts would mean ITR-3.":
        "अल्पकालिक लाभ, शेयरों पर ₹1.25 lakh से ज़्यादा दीर्घकालिक लाभ, अन्य पूँजीगत लाभ, क्रिप्टो, तीसरा घर, विदेश में संपत्ति, ₹50 lakh से ज़्यादा आय या नियमित खाते रखना हो तो ITR-3।",
    "Business or professional income, or F&O or intraday trading, would mean ITR-3.": "कारोबार या पेशे की आय, या F&O या इंट्राडे ट्रेडिंग हो तो ITR-3।",
    "With no business income you’d file ITR-2.": "कारोबार की आय न हो तो आप ITR-2 भरेंगे।",
    "With no business income you’d file ITR-1.": "कारोबार की आय न हो तो आप ITR-1 भरेंगे।",
    "Resident": "निवासी", "Every form is open to you so far.": "अब तक हर फ़ॉर्म आपके लिए खुला है।",
    "Non-resident": "अनिवासी", "ITR-1 and ITR-4 are only for residents who are ordinarily resident.": "ITR-1 और ITR-4 सिर्फ़ साधारण निवासियों के लिए हैं।",
    "Filing for an HUF": "HUF के लिए भरना", "ITR-1 is for individuals only. An HUF files ITR-2, ITR-3 or ITR-4.": "ITR-1 सिर्फ़ व्यक्तियों के लिए है। HUF ITR-2, ITR-3 या ITR-4 भरता है।",
    "Total income above ₹50 lakh": "₹50 lakh से ज़्यादा कुल आय", "ITR-1 and ITR-4 stop at ₹50 lakh.": "ITR-1 और ITR-4 ₹50 lakh तक ही हैं।",
    "Salary or pension": "वेतन या पेंशन", "Every form takes it.": "हर फ़ॉर्म में यह आता है।",
    "Three or more house properties": "तीन या ज़्यादा मकान संपत्तियाँ", "ITR-1 and ITR-4 take up to two.": "ITR-1 और ITR-4 में दो तक आती हैं।",
    "One house property": "एक मकान संपत्ति", "Two house properties": "दो मकान संपत्तियाँ",
    "Fine in every form: ITR-1 and ITR-4 take up to two.": "हर फ़ॉर्म में ठीक: ITR-1 और ITR-4 में दो तक आती हैं।",
    "Fine in every form: ITR-1 and ITR-4 take up to two, a change in the newer forms: check the form you open.":
        "हर फ़ॉर्म में ठीक: ITR-1 और ITR-4 में दो तक आती हैं, यह नए फ़ॉर्म का बदलाव है: जो फ़ॉर्म खोलें उसमें जाँच लें।",
    "Long-term gains on listed shares and equity funds, up to ₹1.25 lakh": "सूचीबद्ध शेयरों और इक्विटी फ़ंड पर दीर्घकालिक लाभ, ₹1.25 lakh तक",
    "ITR-1 and ITR-4 take these.": "ITR-1 और ITR-4 में ये आते हैं।",
    "Long-term gains on listed shares and equity funds above ₹1.25 lakh": "सूचीबद्ध शेयरों और इक्विटी फ़ंड पर ₹1.25 lakh से ज़्यादा दीर्घकालिक लाभ",
    "ITR-1 and ITR-4 take them only up to ₹1.25 lakh.": "ITR-1 और ITR-4 में ये सिर्फ़ ₹1.25 lakh तक आते हैं।",
    "Short-term capital gains": "अल्पकालिक पूँजीगत लाभ", "ITR-1 and ITR-4 can’t take any.": "ITR-1 और ITR-4 में ये बिल्कुल नहीं आते।",
    "Long-term gains on property, gold, bonds, or unlisted or foreign shares": "संपत्ति, सोने, बॉन्ड, या असूचीबद्ध या विदेशी शेयरों पर दीर्घकालिक लाभ",
    "ITR-1 and ITR-4 take only long-term gains on listed shares and equity funds.": "ITR-1 और ITR-4 में सिर्फ़ सूचीबद्ध शेयरों और इक्विटी फ़ंड का दीर्घकालिक लाभ आता है।",
    "Crypto or other virtual digital assets": "क्रिप्टो या अन्य वर्चुअल डिजिटल संपत्ति",
    "They go in Schedule VDA, which only ITR-2 and ITR-3 have.": "ये Schedule VDA में जाते हैं, जो सिर्फ़ ITR-2 और ITR-3 में है।",
    "Foreign assets or income": "विदेशी संपत्ति या आय", "ITR-1 and ITR-4 can’t take them.": "ITR-1 और ITR-4 में ये नहीं आते।",
    "ITR-1 and ITR-4 can’t take them. As a resident you also list what you hold abroad in Schedule FA.":
        "ITR-1 और ITR-4 में ये नहीं आते। निवासी के रूप में आप विदेश में रखी चीज़ें Schedule FA में भी बताते हैं।",
    "Director of a company, or unlisted shares": "कंपनी के डायरेक्टर, या असूचीबद्ध शेयर", "Rules out ITR-1 and ITR-4.": "ITR-1 और ITR-4 बाहर।",
    "Agricultural income above ₹5,000": "₹5,000 से ज़्यादा खेती की आय", "ITR-1 and ITR-4 take only up to ₹5,000.": "ITR-1 और ITR-4 में सिर्फ़ ₹5,000 तक आती है।",
    "Losses to carry forward, or brought forward from earlier years": "आगे ले जाने वाले घाटे, या पिछले सालों से आए घाटे",
    "ITR-1 and ITR-4 can’t carry losses.": "ITR-1 और ITR-4 में घाटा आगे नहीं जाता।",
    "Tax on startup ESOPs deferred": "स्टार्टअप ESOP का कर टला हुआ",
    "Lottery, betting or online game winnings": "लॉटरी, सट्टे या ऑनलाइन गेम के इनाम",
    "Taxed at a flat 30%, which ITR-1 and ITR-4 don’t handle.": "इन पर सीधा 30% कर लगता है, जो ITR-1 और ITR-4 में नहीं आता।",
    "TDS on cash withdrawals (section 194N)": "नक़द निकासी पर TDS (section 194N)", "Rules out ITR-1. ITR-4 allows it.": "ITR-1 बाहर। ITR-4 में चलता है।",
    "A spouse’s or child’s income added to yours": "पति/पत्नी या बच्चे की आय आपकी आय में जुड़ी",
    "Doesn’t change the form by itself: answer the other questions counting that income as yours.": "अकेले इससे फ़ॉर्म नहीं बदलता: बाक़ी सवालों के जवाब उस आय को अपनी मानकर दें।",
    "Presumptive business or professional income": "अनुमानित कारोबारी या पेशेवर आय",
    "ITR-4 is made for it, unless something else rules ITR-4 out. ITR-3 takes it too.": "ITR-4 इसी के लिए बना है, जब तक कोई और बात ITR-4 को बाहर न करे। ITR-3 में भी आती है।",
    "Business or profession with regular accounts": "नियमित खातों वाला कारोबार या पेशा", "Needs ITR-3.": "ITR-3 चाहिए।",
    "Salary, interest or commission from a firm or LLP you’re a partner in": "जिस फ़र्म या LLP में आप पार्टनर हैं उससे वेतन, ब्याज या कमीशन",
    "Business income, so it needs ITR-3. Your share of the firm’s profit is tax-free.": "यह कारोबार की आय है, इसलिए ITR-3 चाहिए। फ़र्म के मुनाफ़े में आपका हिस्सा कर-मुक्त है।",
    "More than ten goods vehicles": "दस से ज़्यादा माल वाहन",
    "Section 44AE covers only someone who owns not more than ten goods carriages at any time in the year, so ITR-4 is out and the business goes in ITR-3.":
        "Section 44AE सिर्फ़ उसी पर लागू है जिसके पास साल में किसी भी समय दस से ज़्यादा माल वाहन न हों, इसलिए ITR-4 बाहर है और कारोबार ITR-3 में जाता है।",
    "F&O or intraday trading": "F&O या इंट्राडे ट्रेडिंग",
    "Business income, reported with its actual profit or loss in ITR-3, which also keeps a loss for later years.":
        "कारोबार की आय, जो ITR-3 में असली लाभ या घाटे के साथ बताई जाती है; ITR-3 घाटे को आगे के सालों के लिए भी रखता है।",
    "Nothing you told us rules it out, and it is the simplest form.": "आपकी बताई कोई बात इसे बाहर नहीं करती, और यह सबसे सरल फ़ॉर्म है।",
    "ITR-3 is the form for business income reported with its actual profit or loss.": "असली लाभ या घाटे के साथ बताई जाने वाली कारोबारी आय का फ़ॉर्म ITR-3 है।",
    "Presumptive income, and nothing that rules ITR-4 out.": "अनुमानित आय, और ITR-4 को बाहर करने वाली कोई बात नहीं।",
    "These rules come from the return forms notified on 30 March 2026 for income of 2025-26. Returns for tax year 2026-27 are filed in 2027 on new forms under the Income-tax Rules, 2026, which aren’t out yet: check them when they’re released.":
        "ये नियम 2025-26 की आय के लिए 30 मार्च 2026 को अधिसूचित रिटर्न फ़ॉर्म से हैं। कर वर्ष 2026-27 के रिटर्न 2027 में आयकर नियम, 2026 के तहत नए फ़ॉर्म पर भरे जाएँगे, जो अभी नहीं आए: आने पर उन्हें देख लें।",
    "These rules come from the return forms notified on 30 March 2026 for income of 2025-26. Returns for tax year 2026-27 are filed in 2027 on new forms under the Income-tax Rules, 2026: check the e-filing portal for the forms for 2026-27.":
        "ये नियम 2025-26 की आय के लिए 30 मार्च 2026 को अधिसूचित रिटर्न फ़ॉर्म से हैं। कर वर्ष 2026-27 के रिटर्न 2027 में आयकर नियम, 2026 के तहत नए फ़ॉर्म पर भरे जाते हैं: 2026-27 के फ़ॉर्म ई-फ़ाइलिंग पोर्टल पर देखें।",
    "Under the Income-tax Act, 2025 the return is filed under section 263 (the old 139), and on the e-filing portal you pick a tax year instead of an assessment year.":
        "आयकर अधिनियम, 2025 में रिटर्न section 263 (पुराना 139) के तहत भरा जाता है, और ई-फ़ाइलिंग पोर्टल पर आप निर्धारण वर्ष की जगह कर वर्ष चुनते हैं।",
    "With business income the new regime applies unless you choose the old regime in a return filed by the due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can switch back only once.":
        "कारोबार की आय हो तो नई व्यवस्था लागू होती है, जब तक आप अंतिम तारीख़ तक भरे रिटर्न में पुरानी व्यवस्था न चुनें (पुराने नियमों में Form 10-IEA; अब यह चुनाव रिटर्न में ही होता है), और आप सिर्फ़ एक बार वापस बदल सकते हैं।",
    "how to file it, step by step": "इसे कैसे भरें, क़दम-दर-क़दम", "work out your presumptive income": "अपनी अनुमानित आय निकालें",
    "check whether you’re ordinarily resident": "जाँचें कि आप साधारण निवासी हैं या नहीं",
    "Next:": "आगे:", "Nothing rules it out.": "कोई बात इसे बाहर नहीं करती।",
})

P += [
    # a list of reasons: "a, b and c" (each piece one of _WHY, so nothing else is caught)
    (r"^" + _R + r", " + _R + r", " + _R + r", " + _R + r", (.+)$", "$1, $2, $3, $4, $5"),  # four at a time: a long list stays within 8 levels
    (r"^" + _R + r", (.+)$", "$1, $2"),
    (r"^" + _R + r" and " + _R + r"$", "$1 और $2"),
    (r"^Ruled out by (.+)\.$", "बाहर करने वाली बात: $1।"),
    (r"^No business income, and ITR-1 is ruled out by (.+)\.$", "कारोबार की आय नहीं, और ITR-1 बाहर है: $1।"),
    (r"^ITR-4 is ruled out by (.+), so your presumptive income goes in ITR-3\.$", "ITR-4 बाहर है ($1), इसलिए आपकी अनुमानित आय ITR-3 में जाती है।"),
    (r"^Without (.+), your presumptive income could go in ITR-4\. With no business income you’d file (ITR-\d)\.$",
     "$1 न हो तो आपकी अनुमानित आय ITR-4 में जा सकती है। कारोबार की आय न हो तो आप $2 भरेंगे।"),
    (r"^Without (.+), ITR-1 would do\. Business or professional income, or F&O or intraday trading, would mean ITR-3\.$",
     "$1 न हो तो ITR-1 चलेगा। कारोबार या पेशे की आय, या F&O या इंट्राडे ट्रेडिंग हो तो ITR-3।"),
    (r"^As a non-resident you can’t use ITR-1 or ITR-4 whatever you earn\. (.+)$", "अनिवासी के रूप में आप कमाई कितनी भी हो, ITR-1 या ITR-4 नहीं भर सकते। $1"),
    (r"^While you’re not ordinarily resident you can’t use ITR-1 or ITR-4 whatever you earn\. (.+)$", "जब तक आप साधारण निवासी नहीं हैं, कमाई कितनी भी हो, ITR-1 या ITR-4 नहीं भर सकते। $1"),
    (r"^As an HUF you can’t use ITR-1 whatever the income\. (.+)$", "HUF के रूप में आय कितनी भी हो, आप ITR-1 नहीं भर सकते। $1"),
    (r"^It would take your income, but (ITR-\d) is simpler\.$", "इसमें आपकी आय आ जाएगी, पर $1 ज़्यादा सरल है।"),
    (r"^So: (ITR-\d)$", "तो: $1"),
    (r"^ITR-1 is ruled out by (.+)\.$", "ITR-1 बाहर है: $1।"),
    (r"^File <em>(ITR-\d(?: \((?:Sahaj|Sugam)\))?)</em>$", "<em>$1</em> भरें"),
    (r"^File (ITR-\d(?: \((?:Sahaj|Sugam)\))?)$", "$1 भरें"),
    (r"^Due " + D + r" for tax year (\d{4}-\d{2}), or " + D + r" if your accounts need a tax audit\. (.+)$",
     "कर वर्ष $2 के लिए अंतिम तारीख़ $1, या खातों का टैक्स ऑडिट ज़रूरी हो तो $3। $4"),
    (r"^Due " + D + r" for tax year (\d{4}-\d{2}), or " + D + r" if your accounts, or the firm’s, are audited\. (.+)$",
     "कर वर्ष $2 के लिए अंतिम तारीख़ $1, या आपके या फ़र्म के खातों का ऑडिट हो तो $3। $4"),
    (r"^Due " + D + r" for tax year (\d{4}-\d{2})\. (.+)$", "कर वर्ष $2 के लिए अंतिम तारीख़ $1। $3"),
    (r"^or " + D + r" if your accounts need a tax audit$", "या खातों का टैक्स ऑडिट ज़रूरी हो तो $1"),
    (r"^or " + D + r" if your accounts, or the firm’s, are audited$", "या आपके या फ़र्म के खातों का ऑडिट हो तो $1"),
    (r"^Start with your residential status\. If you were in India for 182 days or more in the year you are resident; if you have lived abroad in recent years, "
     + LNK + r"check whether you’re ordinarily resident(</a>)\.$",
     "अपनी निवास स्थिति से शुरू करें। साल में 182 दिन या ज़्यादा भारत में रहे तो आप निवासी हैं; हाल के सालों में विदेश में रहे हों तो $1जाँचें कि आप साधारण निवासी हैं या नहीं$2।"),
    (r"^<b>Next:</b> " + LNK + r"how to file it, step by step(</a>)$", "<b>आगे:</b> $1इसे कैसे भरें, क़दम-दर-क़दम$2"),
    (r"^<b>Next:</b> " + LNK + r"how to file it, step by step(</a>) · " + LNK + r"work out your presumptive income(</a>)$",
     "<b>आगे:</b> $1इसे कैसे भरें, क़दम-दर-क़दम$2 · $3अपनी अनुमानित आय निकालें$4"),
    (r"^Which ITR form for tax year (\d{4}-\d{2}): (ITR-\d(?: \((?:Sahaj|Sugam)\))?), due " + D + r"\.$", "कर वर्ष $1 के लिए ITR फ़ॉर्म: $2, अंतिम तारीख़ $3।"),
    (r"^What would change it: (.+)$", "क्या बदलने से जवाब बदलेगा: $1"),
    (r"^My income tax return for tax year (\d{4}-\d{2}) goes on (ITR-\d), due " + D + r"\.$", "कर वर्ष $1 का मेरा आयकर रिटर्न $2 पर भरा जाएगा, अंतिम तारीख़ $3।"),
]
