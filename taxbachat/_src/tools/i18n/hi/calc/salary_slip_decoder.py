"""Hindi page hi/salary-slip-decoder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/slip_decoder.py (the form), static/t/sd-tool.js with t/doc-parse.js, t/sd-parse.js and
t/sd-ocr.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="सैलरी स्लिप और ऑफ़र लेटर डिकोडर",
    title=f"सैलरी स्लिप और ऑफ़र लेटर डिकोडर हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="सैलरी स्लिप या ऑफ़र लेटर चिपकाएँ, या PDF या फ़ोटो चुनें: दोनों व्यवस्थाओं में हाथ में आने वाला वेतन और छूटी कर-छूटें देखें।",
    blurb="सैलरी स्लिप या ऑफ़र लेटर चिपकाएँ, या PDF या फ़ोटो चुनें: दोनों व्यवस्थाओं में हाथ का वेतन और छूटी कर-छूटें।",
    h1="सैलरी स्लिप और ऑफ़र लेटर डिकोडर",
    lede="अपनी सैलरी स्लिप या ऑफ़र लेटर चिपकाएँ, या PDF या फ़ोटो चुनें। आपका ब्राउज़र आँकड़े पढ़ता है, ग़लत पढ़े आँकड़े आप ठीक करते हैं, "
         "और देखते हैं कि दोनों व्यवस्थाओं में हर महीने हाथ में कितना आता है और आपके वेतन ढाँचे में कौन-सी कर-छूटें छूट रही हैं। "
         "कुछ भी अपलोड नहीं होता।",
    small="एक महीने के वेतन (× 12) या साल के ब्योरे पर चलता है, ऐसे निवासी के लिए जिसकी कोई और आय नहीं। एक बार का बोनस, बकाया (arrears), "
          "अनुलाभ और दूसरे स्रोतों की आय शामिल नहीं। कर उसी इंजन से आता है जो स्लैब कैलकुलेटर में है। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "टेक्स्ट दें: सैलरी स्लिप या ऑफ़र लेटर का टेक्स्ट चिपकाएँ, टेक्स्ट वाली PDF चुनें (आपका ब्राउज़र उसे pdf.js से पढ़ता है), या फ़ोटो या "
        "स्कैन की गई PDF को आपके डिवाइस पर चलने वाले टेक्स्ट रीडर से पढ़ें।",
        "आँकड़े जाँचें: हर पंक्ति उसकी संख्या के पास के शब्दों से पहचानी जाती है: “Basic”, “HRA”, “Special allowance”, “PF”, “Professional tax”, “TDS” वग़ैरह। "
        "यह ₹, Rs. और INR, भारतीय कॉमा, “12.5 LPA” और “₹12 lakh”, और महीने, साल और साल-अब-तक के कॉलम समझता है। जो ग़लत हो, बदल दें।",
        "नतीजा पढ़ें: दोनों व्यवस्थाओं में महीने और साल का हाथ का वेतन, और वे कर-छूटें जो आपका वेतन ढाँचा इस्तेमाल नहीं करता।"]),
          ("यह क्या पढ़ता है", [
        "मूल वेतन, DA, HRA, LTA, विशेष और फ़्लेक्सी भत्ते, वाहन भत्ता, चिकित्सा भत्ता, बोनस और परिवर्तनशील वेतन, मील कार्ड, टेलीफ़ोन, कुल वेतन, "
        "CTC, आपका और नियोक्ता का PF, नियोक्ता का NPS, ग्रेच्युटी, बीमा, प्रोफ़ेशनल टैक्स, TDS और शुद्ध वेतन।",
        "रकम वाली कोई और पंक्ति अलग दिखाई जाती है ताकि आप देख सकें कि क्या छूटा। यह आपका नाम, PAN, बैंक खाता या पता नहीं पढ़ता, और टेक्स्ट की "
        "कोई कॉपी नहीं रखता।"]),
          ("यह क्या मानकर चलता है", [
        "महीने का आँकड़ा 12 से गुणा होता है। एक बार के बोनस या बकाया वाली स्लिप साल को बढ़ा-चढ़ाकर दिखाएगी: पहले उन्हें हटा दें।",
        "HRA सिर्फ़ पुरानी व्यवस्था में, और किराया देने पर ही, कर-मुक्त है: मिला HRA, मूल वेतन और DA के 10% से ऊपर का किराया, और मूल वेतन और DA "
        "का 50% (8 बड़े शहर) या 40%, इनमें सबसे कम।",
        "मील कार्ड या फ़ूड कूपन दोनों व्यवस्थाओं में ₹200 प्रति भोजन तक कर-मुक्त हैं (बदलें नहीं तो महीने में 22 कार्य-दिवस, साल में ₹52,800)। "
        "नक़द भोजन भत्ता पूरा कर योग्य है।",
        "नियोक्ता का NPS नई व्यवस्था में मूल वेतन और DA के 14% तक और पुरानी में 10% तक कर-मुक्त है। नियोक्ता का PF, NPS और सुपरएनुएशन मिलाकर साल "
        "में ₹7.5 लाख से ऊपर कर योग्य है।",
        "पुरानी व्यवस्था में आपका PF और प्रोफ़ेशनल टैक्स गिने जाते हैं, नीचे डाली 80C और दूसरी कटौतियों के साथ। नई व्यवस्था में इनमें से कुछ नहीं, "
        "सिर्फ़ मानक कटौती।",
        "आपका कर पूरे साल इसी वेतन पर निकाला गया है। नियोक्ता का TDS आपकी घोषणाओं और बचे महीनों पर चलता है, इसलिए अलग होता है।"]),
          ("फ़ोटो या स्कैन पढ़ना", [
        "तस्वीरों के लिए टेक्स्ट रीडर (OCR) चाहिए। यह पन्ना Tesseract.js और उसका अंग्रेज़ी डेटा इस्तेमाल करता है; दोनों इसी साइट पर हैं, इसलिए "
        "बटन दबाने पर किसी दूसरी वेबसाइट से कुछ नहीं आता और तस्वीर आपके डिवाइस से बाहर नहीं जाती। पहली बार लगभग 7 MB लोड होता है।",
        "OCR अंक बदल सकता है (5 की जगह 6, 0 की जगह 8), इसलिए नतीजे पर भरोसा करने से पहले तालिका का हर आँकड़ा जाँचें।"])])

_N = r"([\d,]+)"   # a figure the parser writes with toLocaleString("en-IN"), no ₹

W = {
    " a month": " महीने का", " a year": " साल का", "a month": "एक महीने", "a year": "एक साल",
    "new": "नई", "old": "पुरानी", " more": " ज़्यादा", " less": " कम",
    "the text you pasted": "आपका चिपकाया टेक्स्ट", "a made-up payslip": "एक काल्पनिक सैलरी स्लिप",
}

E = {
    # salary-slip-decoder: the form (tools/slip_decoder.py)
    "1. Give it your slip or letter": "1. अपनी स्लिप या लेटर दें",
    "Nothing leaves this device.": "इस डिवाइस से कुछ बाहर नहीं जाता।",
    "Your browser reads the text, the PDF or the photo here. Nothing is uploaded, sent or saved, and the figures are gone when you close the page.":
        "आपका ब्राउज़र टेक्स्ट, PDF या फ़ोटो यहीं पढ़ता है। कुछ भी अपलोड, भेजा या सहेजा नहीं जाता, और पन्ना बंद करते ही आँकड़े चले जाते हैं।",
    "Paste the text of your payslip or offer letter": "अपनी सैलरी स्लिप या ऑफ़र लेटर का टेक्स्ट चिपकाएँ",
    "Open the document, select all, copy, and paste here. Lines like “Basic 50,000” work best.": "दस्तावेज़ खोलें, सब चुनें, कॉपी करें और यहाँ चिपकाएँ। “Basic 50,000” जैसी पंक्तियाँ सबसे अच्छी चलती हैं।",
    "Read this text": "यह टेक्स्ट पढ़ें", "Try a made-up payslip": "काल्पनिक सैलरी स्लिप आज़माएँ",
    "Choose a PDF that has text": "टेक्स्ट वाली PDF चुनें", "Open": "खोलें",
    "Read a photo or scanned PDF": "फ़ोटो या स्कैन की गई PDF पढ़ें", "Optional, loads a reader on your device": "वैकल्पिक, आपके डिवाइस पर एक रीडर लोड होता है",
    "A photo or a scan has no text to copy, so a text reader has to look at the picture. The first time you press the button below, your browser loads a reader (about 7 MB, from this site and nowhere else) and then works on your device. The picture is never uploaded. Reading takes from a few seconds to a minute, and it can misread digits: check every figure.":
        "फ़ोटो या स्कैन में कॉपी करने लायक़ टेक्स्ट नहीं होता, इसलिए टेक्स्ट रीडर को तस्वीर देखनी पड़ती है। नीचे का बटन पहली बार दबाने पर आपका ब्राउज़र एक रीडर लोड करता है (लगभग 7 MB, सिर्फ़ इसी साइट से) और फिर आपके डिवाइस पर काम करता है। तस्वीर कभी अपलोड नहीं होती। पढ़ने में कुछ सेकंड से एक मिनट लगता है, और यह अंक ग़लत पढ़ सकता है: हर आँकड़ा जाँचें।",
    "Choose a photo or scanned PDF": "फ़ोटो या स्कैन की गई PDF चुनें", "Working": "काम चल रहा है", "Cancel": "रद्द करें",
    "2. Check what we found": "2. जो मिला उसे जाँचें",
    "Every figure can be changed. A tag shows whether it was read from your text.": "हर आँकड़ा बदला जा सकता है। टैग बताता है कि वह आपके टेक्स्ट से पढ़ा गया या नहीं।",
    "The figures below are": "नीचे के आँकड़े हैं",
    "A payslip is a month; an offer letter’s table is usually a year": "सैलरी स्लिप एक महीने की होती है; ऑफ़र लेटर की तालिका आमतौर पर साल की",
    "Dearness allowance (DA)": "महँगाई भत्ता (DA)", "Part of the salary on which PF is worked, if you have it": "वेतन का वह हिस्सा जिस पर PF निकलता है, अगर हो",
    "Special, flexi and other allowances": "विशेष, फ़्लेक्सी और दूसरे भत्ते", "Everything else that is paid in cash": "नक़द में मिलने वाला बाक़ी सब",
    "Conveyance or transport allowance": "वाहन या परिवहन भत्ता", "Medical allowance": "चिकित्सा भत्ता",
    "Bonus, variable or performance pay": "बोनस, परिवर्तनशील या प्रदर्शन वेतन", "Paid in cash": "नक़द में मिला",
    "Meal card or food coupons": "मील कार्ड या फ़ूड कूपन", "Tax-free up to ₹200 a meal when it is a card or coupon": "कार्ड या कूपन हो तो ₹200 प्रति भोजन तक कर-मुक्त",
    "Meals a month on the meal card": "मील कार्ड से महीने में कितने भोजन", "Days you eat from it, up to 31; 22 working days if blank": "जितने दिन इससे खाते हैं, 31 तक; ख़ाली हो तो 22 कार्य-दिवस",
    "Telephone or internet reimbursement": "टेलीफ़ोन या इंटरनेट प्रतिपूर्ति", "Gross pay on the document": "दस्तावेज़ पर कुल वेतन",
    "Used to check the parts; blank means the parts added up": "हिस्से जाँचने के लिए; ख़ाली हो तो हिस्सों का जोड़",
    "Paid by your employer on top of your pay": "आपके वेतन के ऊपर नियोक्ता का दिया", "CTC, for a year": "CTC, साल का",
    "Cost to company on the letter, always a year here": "लेटर पर कॉस्ट टू कंपनी, यहाँ हमेशा साल का",
    "Employer’s PF": "नियोक्ता का PF", "Employer’s NPS": "नियोक्ता का NPS", "Gratuity provision": "ग्रेच्युटी प्रावधान",
    "Insurance paid by your employer": "नियोक्ता का दिया बीमा", "Taken from your pay": "आपके वेतन से कटा", "Your PF": "आपका PF",
    "Income tax (TDS) on the slip": "स्लिप पर आयकर (TDS)", "Net pay on the document": "दस्तावेज़ पर शुद्ध वेतन", "Used to check the sums": "जोड़ जाँचने के लिए",
    "3. A few facts": "3. कुछ बातें", "Old regime only. Blank means none, so HRA is fully taxed there": "सिर्फ़ पुरानी व्यवस्था। ख़ाली मतलब कुछ नहीं, तब वहाँ HRA पूरा कर योग्य है",
    "More 80C savings a year": "साल की और 80C बचत", "Besides your PF. Old regime only": "आपके PF के अलावा। सिर्फ़ पुरानी व्यवस्था",
    "80D, home-loan interest, 80CCD(1B)": "80D, होम लोन का ब्याज, 80CCD(1B)",
    "What your pay comes to": "आपका वेतन कितना बनता है",
    "Choose a payslip or offer letter PDF": "सैलरी स्लिप या ऑफ़र लेटर की PDF चुनें", "PDF password": "PDF पासवर्ड",
    "Password for this PDF": "इस PDF का पासवर्ड", "Choose a photo or a scanned PDF": "फ़ोटो या स्कैन की गई PDF चुनें",
    "Read": "पढ़ा", "Check": "जाँचें", "Edited": "बदला गया", "Saved to your profile": "आपकी प्रोफ़ाइल में सहेजा गया",
    # the result (static/t/sd-tool.js)
    "Only a CTC was found.": "सिर्फ़ CTC मिला।",
    "Enter your basic pay and allowances, or paste a payslip or offer letter.": "अपना मूल वेतन और भत्ते डालें, या सैलरी स्लिप या ऑफ़र लेटर चिपकाएँ।",
    "The two regimes come to the same.": "दोनों व्यवस्थाओं में बराबर आता है।",
    "Take-home a month": "महीने का हाथ में वेतन", "Take-home a year": "साल का हाथ में वेतन", "Income tax a year": "साल का आयकर",
    "HRA tax-free": "कर-मुक्त HRA", "New regime": "नई व्यवस्था", "Old regime": "पुरानी व्यवस्था",
    "Your TDS.": "आपका TDS।", "check the slip": "स्लिप जाँचें",
    "No employer NPS.": "नियोक्ता का NPS नहीं।", "Employer NPS calculator": "नियोक्ता NPS कैलकुलेटर",
    "No meal card.": "मील कार्ड नहीं।", "Salary structure optimiser": "वेतन ढाँचा ऑप्टिमाइज़र",
    "HRA with no rent given.": "HRA है, पर किराया नहीं डाला।", "rent to parents": "माता-पिता को किराया", "HRA calculator": "HRA कैलकुलेटर",
    "HRA only helps in the old regime.": "HRA सिर्फ़ पुरानी व्यवस्था में काम आता है।", "Old vs new regime calculator": "पुरानी बनाम नई व्यवस्था कैलकुलेटर",
    "LTA unclaimed.": "LTA का दावा नहीं।", "How LTA works": "LTA कैसे काम करता है",
    "A large special allowance.": "बड़ा विशेष भत्ता।", "Meal card above the limit.": "सीमा से ऊपर मील कार्ड।",
    "Compare with another offer": "किसी दूसरे ऑफ़र से तुलना करें", "Save salary, basic and HRA to my profile": "वेतन, मूल वेतन और HRA मेरी प्रोफ़ाइल में सहेजें",
    "Check this slip": "यह स्लिप जाँचें", "Tax breaks your pay structure misses": "आपके वेतन ढाँचे में छूटी कर-छूटें", "Tax breaks": "कर-छूटें",
    "Nothing obvious is missed: you already have the usual structure, or the figures are not enough to tell. Type your rent, NPS and meal card if you have them.":
        "कुछ साफ़ तौर पर नहीं छूटा: आपका ढाँचा पहले से आम है, या आँकड़े बताने के लिए काफ़ी नहीं। किराया, NPS और मील कार्ड हों तो डालें।",
    "Basic pay": "मूल वेतन", "Dearness allowance": "महँगाई भत्ता", "House rent allowance": "मकान किराया भत्ता (HRA)",
    "Leave travel allowance": "छुट्टी यात्रा भत्ता (LTA)", "Special and other allowances": "विशेष और दूसरे भत्ते", "Conveyance": "वाहन भत्ता",
    "Bonus and variable pay": "बोनस और परिवर्तनशील वेतन", "Meal card": "मील कार्ड", "Telephone and internet": "टेलीफ़ोन और इंटरनेट",
    "Gross pay": "कुल वेतन", "Less your PF": "घटाएँ: आपका PF", "Less professional tax": "घटाएँ: प्रोफ़ेशनल टैक्स",
    "Less income tax, new regime": "घटाएँ: आयकर, नई व्यवस्था", "Less income tax, old regime": "घटाएँ: आयकर, पुरानी व्यवस्था", "Take-home": "हाथ में वेतन",
    "Insurance, bonus or other benefits may be missing.": "बीमा, बोनस या दूसरे लाभ छूट गए हो सकते हैं।", "Check for a figure counted twice.": "जाँचें कि कोई आँकड़ा दो बार तो नहीं गिना गया।",
    "The meal card is treated as vouchers, tax-free up to ₹200 a meal. A cash meal allowance would be fully taxed.": "मील कार्ड को वाउचर माना गया है, ₹200 प्रति भोजन तक कर-मुक्त। नक़द भोजन भत्ता पूरा कर योग्य होता।",
    "Monthly figures times 12": "महीने के आँकड़े × 12", "As given": "जैसा दिया", "Less tax-free meal card": "घटाएँ: कर-मुक्त मील कार्ड",
    "Add employer money above the limit": "जोड़ें: सीमा से ऊपर नियोक्ता का पैसा", "NPS over 14% of basic and DA, or PF and NPS over ₹7.5 lakh": "मूल वेतन और DA के 14% से ऊपर NPS, या ₹7.5 लाख से ऊपर PF और NPS",
    "Old regime: HRA tax-free": "पुरानी व्यवस्था: कर-मुक्त HRA",
    "Least of HRA, rent less 10% of basic and DA, and 50% or 40% of basic and DA": "HRA, किराए में से मूल वेतन और DA का 10% घटाकर, और मूल वेतन और DA का 50% या 40%, इनमें सबसे कम",
    "Take-home, new regime": "हाथ में वेतन, नई व्यवस्था", "Take-home, old regime": "हाथ में वेतन, पुरानी व्यवस्था",
    "Gross less your PF and professional tax less tax": "कुल वेतन में से आपका PF, प्रोफ़ेशनल टैक्स और कर घटाकर",
    "What we worked from": "हमने किससे हिसाब लगाया", "A year": "साल का", "A month": "महीने का", "Year": "साल", "Month": "महीना",
    "Tax is for the whole year on this pay, for a resident with no other income, with 4% cess. Your employer’s TDS follows your declarations.":
        "कर इसी वेतन पर पूरे साल का है, ऐसे निवासी के लिए जिसकी कोई और आय नहीं, 4% सेस समेत। नियोक्ता का TDS आपकी घोषणाओं पर चलता है।",
    "I decoded my payslip in my browser: nothing was uploaded.": "मैंने अपनी सैलरी स्लिप अपने ब्राउज़र में समझी: कुछ भी अपलोड नहीं हुआ।",
    "This text seems to contain the same lines more than once": "इस टेक्स्ट में वही पंक्तियाँ एक से ज़्यादा बार लगती हैं",
    "Look over each figure and change any that is wrong.": "हर आँकड़ा देखें और जो ग़लत हो उसे बदलें।",
    "No pay figures found in this text.": "इस टेक्स्ट में वेतन के आँकड़े नहीं मिले।",
    "It may not be a payslip or offer letter, or the columns may be scrambled. Type the figures below.": "हो सकता है यह सैलरी स्लिप या ऑफ़र लेटर न हो, या कॉलम गड़बड़ हों। नीचे आँकड़े लिखें।",
    "That text is too long to read here": "यह टेक्स्ट यहाँ पढ़ने के लिए बहुत लंबा है",
    "This PDF has no text.": "इस PDF में टेक्स्ट नहीं है।",
    "It looks like a scan. Open “Read a photo or scanned PDF” above and choose it there.": "यह स्कैन लगती है। ऊपर “फ़ोटो या स्कैन की गई PDF पढ़ें” खोलें और वहाँ इसे चुनें।",
    "That password didn’t open it.": "उस पासवर्ड से नहीं खुली।", "Try again.": "फिर कोशिश करें।",
    "This PDF is password-protected.": "यह PDF पासवर्ड से सुरक्षित है।", "Enter its password. It is used only here, on this device.": "इसका पासवर्ड डालें। यह सिर्फ़ यहीं, इसी डिवाइस पर इस्तेमाल होता है।",
    "Couldn’t read this PDF.": "यह PDF पढ़ी नहीं जा सकी।", "Paste its text, or type the figures.": "इसका टेक्स्ट चिपकाएँ, या आँकड़े लिखें।",
    "Couldn’t open that file.": "वह फ़ाइल खुल नहीं सकी।", "That isn’t a PDF.": "यह PDF नहीं है।",
    "For a photo use “Read a photo or scanned PDF”.": "फ़ोटो के लिए “फ़ोटो या स्कैन की गई PDF पढ़ें” इस्तेमाल करें।",
    "Reading the text": "टेक्स्ट पढ़ा जा रहा है", "Paste the text first.": "पहले टेक्स्ट चिपकाएँ।",
    "Cancelled. Nothing was read. Choose another file, paste the text, or type the figures.": "रद्द किया। कुछ नहीं पढ़ा गया। दूसरी फ़ाइल चुनें, टेक्स्ट चिपकाएँ, या आँकड़े लिखें।",
    "Loading the reader from this site. It runs on your device.": "इसी साइट से रीडर लोड हो रहा है। यह आपके डिवाइस पर चलता है।",
    "The reader is ready. Choose a photo or a scanned PDF. It is read here and never uploaded.": "रीडर तैयार है। फ़ोटो या स्कैन की गई PDF चुनें। यह यहीं पढ़ी जाती है और कभी अपलोड नहीं होती।",
    "The reader could not start.": "रीडर शुरू नहीं हो सका।",
    "This browser may be too old for it (it needs WebAssembly SIMD). Paste the text, or type the figures.": "यह ब्राउज़र इसके लिए बहुत पुराना हो सकता है (इसे WebAssembly SIMD चाहिए)। टेक्स्ट चिपकाएँ, या आँकड़े लिखें।",
    "The reader files could not be loaded (perhaps you are offline). Paste the text, or type the figures.": "रीडर की फ़ाइलें लोड नहीं हो सकीं (शायद आप ऑफ़लाइन हैं)। टेक्स्ट चिपकाएँ, या आँकड़े लिखें।",
    "That file is over 20 MB.": "यह फ़ाइल 20 MB से बड़ी है।", "Choose a smaller photo, or type the figures.": "छोटी फ़ोटो चुनें, या आँकड़े लिखें।",
    "That file is empty.": "यह फ़ाइल ख़ाली है।", "Choose another photo or PDF, or type the figures.": "दूसरी फ़ोटो या PDF चुनें, या आँकड़े लिखें।",
    "Couldn’t read that.": "यह पढ़ा नहीं जा सका।",
    "It does not look like a clear photo or a PDF we can read. Try a clearer picture, or type the figures.": "यह साफ़ फ़ोटो या पढ़ने लायक़ PDF नहीं लगती। ज़्यादा साफ़ तस्वीर आज़माएँ, या आँकड़े लिखें।",
    "Something went wrong while reading it. Try a clearer picture, or type the figures.": "पढ़ते समय कुछ गड़बड़ हुई। ज़्यादा साफ़ तस्वीर आज़माएँ, या आँकड़े लिखें।",
    "That is not a photo or a PDF we can read.": "यह पढ़ने लायक़ फ़ोटो या PDF नहीं है।", "Choose a JPG, PNG or PDF, or type the figures.": "JPG, PNG या PDF चुनें, या आँकड़े लिखें।",
    ",Year,Month": ",साल,महीना",
    "Table (scrollable)": "तालिका (स्क्रॉल करें)",
    "Not understood: type a number like 12,00,000 or 12 lakh. Minus signs are not accepted here.": "समझ नहीं आया: 12,00,000 या 12 lakh जैसी संख्या लिखें। यहाँ ऋण चिह्न (minus) नहीं चलता।",
    "Not understood: type a number like 12,00,000 or 12 lakh.": "समझ नहीं आया: 12,00,000 या 12 lakh जैसी संख्या लिखें।",
}

P = [
    (r"^We assumed basic pay is half of it, employer PF and gratuity on that basic, HRA at (50%|40%) of basic and the rest as special allowance\. Type your real break-up to replace this\.$",
     "हमने माना कि मूल वेतन इसका आधा है, नियोक्ता का PF और ग्रेच्युटी उसी मूल वेतन पर, HRA मूल वेतन का $1 और बाक़ी विशेष भत्ता। इसकी जगह अपना असली ब्योरा डालें।"),
    (r"^Gross pay is " + A + r"( a month| a year) more than the parts add up to; the difference is counted as taxable allowance\.$",
     "कुल वेतन हिस्सों के जोड़ से$2 $1 ज़्यादा है; यह फ़र्क़ कर योग्य भत्ता गिना गया है।"),
    (r"^Your own PF was not given, so we took it as equal to your employer’s, " + A + r" a year\.$", "आपका अपना PF नहीं दिया गया, इसलिए उसे नियोक्ता के बराबर माना गया, साल में $1।"),
    (r"^Your PF and professional tax \(" + A + r" a year\) are more than your gross pay of " + A + r"\. Nothing would be left to take home\. Check those lines, and the month or year choice\.$",
     "आपका PF और प्रोफ़ेशनल टैक्स (साल में $1) आपके $2 के कुल वेतन से ज़्यादा हैं। हाथ में कुछ नहीं बचेगा। वे पंक्तियाँ, और महीने या साल का चुनाव, जाँचें।"),
    (r"^With these figures your PF, professional tax and the income tax on your pay, including employer PF and NPS above the tax-free limits, come to more than your gross pay of " + A + r"\. Nothing would be left to take home\. Check those lines, and the month or year choice\.$",
     "इन आँकड़ों से आपका PF, प्रोफ़ेशनल टैक्स और वेतन पर आयकर (कर-मुक्त सीमा से ऊपर नियोक्ता के PF और NPS समेत) आपके $1 के कुल वेतन से ज़्यादा हो जाते हैं। हाथ में कुछ नहीं बचेगा। वे पंक्तियाँ, और महीने या साल का चुनाव, जाँचें।"),
    (r"^You take home about <em>" + A + r"</em> a month$", "आपके हाथ में लगभग <em>$1</em> प्रति माह आते हैं"),
    (r"^You take home about " + A + r" a month$", "आपके हाथ में लगभग $1 प्रति माह आते हैं"),
    (r"^That is " + A + r" a year after tax in the (new|old) regime, on gross pay of " + A + r" a year\. The two regimes come to the same\.$",
     "यानी $2 व्यवस्था में कर के बाद साल में $1, $3 के साल के कुल वेतन पर। दोनों व्यवस्थाओं में बराबर आता है।"),
    (r"^That is " + A + r" a year after tax in the (new|old) regime, on gross pay of " + A + r" a year\. The (new|old) regime leaves you " + A + r" a year more, with the rent, PF and deductions you gave\.$",
     "यानी $2 व्यवस्था में कर के बाद साल में $1, $3 के साल के कुल वेतन पर। आपके दिए किराए, PF और कटौतियों के साथ $4 व्यवस्था में साल में $5 ज़्यादा बचते हैं।"),
    (r"^That is " + A + r" a year after tax in the (new|old) regime, on gross pay of " + A + r" a year\. The (new|old) regime leaves you " + A + r" a year more\.$",
     "यानी $2 व्यवस्था में कर के बाद साल में $1, $3 के साल के कुल वेतन पर। $4 व्यवस्था में साल में $5 ज़्यादा बचते हैं।"),
    (r"^The slip’s tax of " + A + r"( a month| a year) is " + A + r" over a year; on this pay we get " + A + r" in the new regime and " + A + r" in the old\. That is close to the (new|old) regime\.$",
     "स्लिप पर$2 $1 का कर साल भर में $3 है; इस वेतन पर हमें नई व्यवस्था में $4 और पुरानी में $5 मिलता है। यह $6 व्यवस्था के क़रीब है।"),
    (r"^The slip’s tax of " + A + r"( a month| a year) is " + A + r" over a year; on this pay we get " + A + r" in the new regime and " + A + r" in the old\. It matches neither, which is common when pay changes mid-year or you declared investments:$",
     "स्लिप पर$2 $1 का कर साल भर में $3 है; इस वेतन पर हमें नई व्यवस्था में $4 और पुरानी में $5 मिलता है। यह किसी से नहीं मिलता, जो आम है जब साल के बीच वेतन बदले या आपने निवेश घोषित किए हों: "),
    (r"^Your employer can put up to 14% of basic pay and DA, " + A + r" a year for you, into NPS\. In the new regime that is tax-free, and here it would cut your tax by about " + A + r" a year\. The money stays yours at retirement, locked until then\.$",
     "नियोक्ता मूल वेतन और DA का 14% तक, यानी आपके लिए साल में $1, NPS में डाल सकता है। नई व्यवस्था में यह कर-मुक्त है, और यहाँ इससे आपका कर साल में लगभग $2 घटेगा। यह पैसा सेवानिवृत्ति पर आपका है, तब तक बंद।"),
    (r"^Meal vouchers are tax-free up to ₹200 a meal\. Moving " + A + r" a year of special allowance into a meal card would cut your tax by about " + A + r", if your employer offers one\.$",
     "मील वाउचर ₹200 प्रति भोजन तक कर-मुक्त हैं। साल के $1 विशेष भत्ते को मील कार्ड में ले जाने से आपका कर लगभग $2 घटेगा, अगर नियोक्ता यह देता हो।"),
    (r"^You get " + A + r" a year of HRA, and with no rent typed in it is taxed in full\. In the old regime part of it is tax-free if you pay rent\. If you pay rent to your parents, see$",
     "आपको साल में $1 का HRA मिलता है, और किराया न डालने पर उस पर पूरा कर लगता है। पुरानी व्यवस्था में किराया देने पर इसका कुछ हिस्सा कर-मुक्त है। अगर आप माता-पिता को किराया देते हैं, तो देखें: "),
    (r"^Your HRA exemption is worth " + A + r" a year in the old regime, but the new regime still leaves you with more after tax\.$",
     "पुरानी व्यवस्था में आपकी HRA छूट साल में $1 की है, फिर भी कर के बाद नई व्यवस्था में ज़्यादा बचता है।"),
    (r"^The " + A + r" of LTA is taxed here\. In the old regime the fare for trips within India on leave is tax-free, with bills, for two journeys in a four-year block\.$",
     "यहाँ $1 के LTA पर कर लगता है। पुरानी व्यवस्था में छुट्टी पर भारत के भीतर यात्राओं का किराया, बिलों के साथ, चार साल के ब्लॉक में दो यात्राओं के लिए कर-मुक्त है।"),
    (r"^It is (\d+)% of your pay and basic pay is (\d+)%\. A structure that routes part of it into employer NPS, a meal card or other tax-free pay can raise your take-home\.$",
     "यह आपके वेतन का $1% है और मूल वेतन $2%। जो ढाँचा इसका कुछ हिस्सा नियोक्ता के NPS, मील कार्ड या दूसरे कर-मुक्त वेतन में ले जाए, वह आपका हाथ का वेतन बढ़ा सकता है।"),
    (r"^Only " + A + r" a year \(₹200 a meal, (\d+) meals a month\) is tax-free here; the rest is taxed\. If you have more meals on it, change the meals a month\.$",
     "यहाँ साल में सिर्फ़ $1 (₹200 प्रति भोजन, महीने में $2 भोजन) कर-मुक्त है; बाक़ी पर कर लगता है। इससे ज़्यादा भोजन लेते हों तो महीने के भोजन बदलें।"),
    (r"^Less income tax, (new|old) regime$", "घटाएँ: आयकर, $1 व्यवस्था"),
    (r"^The CTC of " + A + r" is " + A + r"( more| less) than the parts you gave add up to \(" + A + r"\)\. (.+)$",
     "$1 का CTC आपके दिए हिस्सों के जोड़ ($4) से $2$3 है। $5"),
    (r"^Up to ₹200 a meal, (\d+) meals a month: " + A + r" a year$", "₹200 प्रति भोजन तक, महीने में $1 भोजन: साल में $2"),
    (r"^New regime: ((?:Salary|Standard deduction|Deductions|Income taxed at slab rates|Total income|Tax at slab rates|Health and education cess|Total tax|Rebate|Marginal relief|Surcharge).*)$", "नई व्यवस्था: $1"),
    (r"^Old regime: ((?:Salary|Standard deduction|Deductions|Income taxed at slab rates|Total income|Tax at slab rates|Health and education cess|Total tax|Rebate|Marginal relief|Surcharge).*)$", "पुरानी व्यवस्था: $1"),
    (r"^Read (\d+) figures$", "$1 आँकड़े पढ़े"),
    (r"^ ?from (.+), in (a year|a month)\. $", " $1 से, $2 के। "),
    (r"^ ?from (.+), in (a year|a month)\.$", " $1 से, $2 के।"),
    (r"^ ?from (.+), in (a year|a month)\. Look over each figure and change any that is wrong\.$", " $1 से, $2 के। हर आँकड़ा देखें और जो ग़लत हो उसे बदलें।"),
    (r"^(\d+) to check$", "$1 जाँचने हैं"),
    (r"^: they are tagged\. Look over each figure and change any that is wrong\.$", ": उन पर टैग है। हर आँकड़ा देखें और जो ग़लत हो उसे बदलें।"),
    (r"^ ?\(the slip may be pasted twice, or pages repeated\), so some figures may be added up twice and look too high\. Paste it once and read again\. $",
     " (स्लिप दो बार चिपकी हो सकती है, या पन्ने दोहराए गए हों), इसलिए कुछ आँकड़े दो बार जुड़कर ज़्यादा दिख सकते हैं। एक बार चिपकाएँ और फिर पढ़ें। "),
    (r"^This PDF has (\d+) pages: only the first (\d+) were read\.$", "इस PDF में $1 पन्ने हैं: सिर्फ़ पहले $2 पढ़े गए।"),
    (r"^The gross pay is " + _N + r" more than the parts we read add up to\. Another earning may be missing: add it under special and other allowances\.$",
     "कुल वेतन पढ़े गए हिस्सों के जोड़ से $1 ज़्यादा है। कोई और कमाई छूट गई हो सकती है: उसे विशेष और दूसरे भत्तों में जोड़ें।"),
    (r"^The parts we read add up to " + _N + r" more than the gross pay\. A figure may be read twice or from the wrong column\.$",
     "पढ़े गए हिस्सों का जोड़ कुल वेतन से $1 ज़्यादा है। कोई आँकड़ा दो बार या ग़लत कॉलम से पढ़ा गया हो सकता है।"),
    (r"^Gross less PF, professional tax and TDS is " + _N + r", not the net pay of " + _N + r"\. Other deductions on the slip would explain a gap\.$",
     "कुल वेतन में से PF, प्रोफ़ेशनल टैक्स और TDS घटाकर $1 बनता है, शुद्ध वेतन $2 नहीं। स्लिप की दूसरी कटौतियाँ इस फ़र्क़ को समझा सकती हैं।"),
    (r"^Not used: (.+)\.$", "इस्तेमाल नहीं हुआ: $1।"),
    (r"^ ?\(over (\d+) KB\)\. A payslip or offer letter is far shorter\. Paste just the slip, or type the figures\.$",
     " ($1 KB से ज़्यादा)। सैलरी स्लिप या ऑफ़र लेटर इससे बहुत छोटा होता है। सिर्फ़ स्लिप चिपकाएँ, या आँकड़े लिखें।"),
    (r"^Reading (.+) on this device…$", "$1 इस डिवाइस पर पढ़ी जा रही है…"),
    (r"^Reading (.+)…$", "$1 पढ़ी जा रही है…"),
    (r"^Reading page (\d+) of (\d+)$", "पन्ना $1, कुल $2 में से, पढ़ा जा रहा है"),
]
