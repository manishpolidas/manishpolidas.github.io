"""Hindi page hi/ais-matcher/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/ais_matcher.py (the form), static/t/ais-check.js, static/t/ais-parse.js and
static/t/doc-parse.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, LNK, RATE

PAGE = dict(
    name="AIS और Form 26AS मिलान",
    title=f"AIS और Form 26AS मिलान: रिटर्न से अंतर और अगला क़दम, हिन्दी में | {C.SITE_NAME}",
    desc="डाउनलोड किया AIS या Form 26AS खोलें: ब्राउज़र उसे पढ़ता है, आपके रिटर्न से अंतर ढूँढता है, और हर अंतर पर क्या करना है बताता है।",
    blurb="डाउनलोड किया AIS या Form 26AS खोलें: रिटर्न से अंतर, और हर एक पर क्या करें।",
    h1="AIS और Form 26AS मिलान",
    lede="ई-फ़ाइलिंग पोर्टल से डाउनलोड किया AIS या Form 26AS चुनें, PDF, JSON या CSV फ़ाइल के रूप में, या उसका टेक्स्ट चिपकाएँ। आपका ब्राउज़र "
         "उसे आपके डिवाइस पर पढ़ता है और वेतन, ब्याज, डिविडेंड, बिक्री, किराया, बड़े लेन-देन और TDS में बाँटता है। इसे उससे मिलाएँ जो आप रिटर्न में "
         "बताने वाले हैं: आपको अंतरों की सूची मिलेगी, गंभीरता के क्रम में, हर एक के अगले क़दम के साथ। कुछ भी अपलोड नहीं होता।",
    small="रीडर शब्दों और section कोड से चलता है, किसी तय लेआउट से नहीं, इसलिए कोई लाइन छूट सकती है या ग़लत पढ़ी जा सकती है: हर आँकड़ा अपनी फ़ाइल "
          "से जाँचें। दिखाया गया कर वेतन, ब्याज, डिविडेंड, किराये और फ़ीस पर है, पूँजीगत लाभ के बिना, और नई व्यवस्था में बिना कटौतियों के। "
          "नोटिस आया हो तो ई-फ़ाइलिंग पोर्टल पर जाँचें और चार्टर्ड अकाउंटेंट से मिलें। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "<b>स्टेटमेंट डाउनलोड करें:</b> ई-फ़ाइलिंग पोर्टल पर लॉग इन करें, AIS खोलें और PDF, JSON या CSV में डाउनलोड करें। Form 26AS (कर वर्ष 2026-27 से Form 168) भी पोर्टल पर है। PDF पासवर्ड से सुरक्षित हो सकता है: डाउनलोड पन्ना बताता है कि पासवर्ड क्या है।",
        "<b>यहाँ खोलें:</b> फ़ाइल चुनें, या उसका टेक्स्ट चिपकाएँ। पासवर्ड पूछा जाए तो लिखें: वह एक बार इसी पन्ने की मेमोरी में इस्तेमाल होता है और सहेजा नहीं जाता।",
        "<b>जो बताने वाले हैं वह लिखें:</b> वेतन, ब्याज, डिविडेंड और बाक़ी, जैसे रिटर्न में होंगे, और जो TDS लेंगे।",
        "<b>अंतर पढ़ें:</b> हर लाइन बताती है कि विभाग के पास क्या है, आप क्या बताने वाले हैं, अंतर कितना गंभीर है, और अगला क़दम।"]),
          ("स्तर कैसे पढ़ें", [
        "लाइन का मतलब है विभाग के रिकॉर्ड से अंतर, नोटिस की भविष्यवाणी नहीं। रिटर्न से पहले ठीक करना बाद में नोटिस का जवाब देने से सस्ता है।",
        "<b>ऊँचा:</b> विभाग के पास ऐसी आय है जो आपने छोड़ दी, या ऐसा दावा जिसे उसका रिकॉर्ड नहीं मानता। ऐसे ही भरा तो समायोजन (adjustment) की संभावना है।",
        "<b>मध्यम:</b> ऐसा अंतर जो विभाग की जाँच अक्सर पकड़ती है। ठीक करें या सबूत रखें।",
        "<b>कम:</b> जानने लायक बात या ऐसा क्रेडिट जो आप ले सकते हैं। इससे शायद ही दिक़्क़त होती है।"]),
          ("AIS की कोई प्रविष्टि ग़लत हो तो", [
        "ई-फ़ाइलिंग पोर्टल पर AIS में उस प्रविष्टि पर फ़ीडबैक दें: पोर्टल पर दिए विकल्पों में से सही विकल्प चुनें, और जहाँ माँगा जाए सबूत लगाएँ।",
        "ग़लत TDS प्रविष्टि के लिए कटौतीकर्ता से उनका TDS रिटर्न सुधारने को कहें।",
        "जो आय आपकी है और सही है, उसे बताएँ, चाहे प्रविष्टि देर से आई हो।"]),
          ("सवाल", [
        "<b>क्या मेरी फ़ाइल कहीं भेजी जाती है?</b> नहीं। वह आपके ब्राउज़र में खोली और पढ़ी जाती है।",
        "<b>कोई लाइन क्यों छूटी?</b> लेआउट अलग-अलग होते हैं, और PDF एक पंक्ति को कई लाइनों में तोड़ सकता है। आँकड़े ख़ुद बदलें या छूटी लाइन जोड़ें।",
        "<b>क्या बिक्री रकम पर मुझे कर देना है?</b> नहीं। AIS बताता है कि आपने किस दाम पर बेचा। कर लाभ पर है, जो आप ब्रोकर के स्टेटमेंट से निकालते हैं।"])])

W = {}

E = {
    "1. Open your AIS or Form 26AS": "1. अपना AIS या Form 26AS खोलें",
    "Your file never leaves this device.": "आपकी फ़ाइल इस डिवाइस से बाहर नहीं जाती।",
    "Your browser reads it here. Nothing is uploaded or sent, neither the file nor its password is kept, and the figures are gone when you close the page unless you choose to keep them below.": "आपका ब्राउज़र इसे यहीं पढ़ता है। कुछ भी अपलोड या भेजा नहीं जाता, न फ़ाइल रखी जाती है न उसका पासवर्ड, और पन्ना बंद करते ही आँकड़े मिट जाते हैं, जब तक आप नीचे उन्हें रखना न चुनें।",
    "Choose a file (PDF, JSON, CSV or text)": "फ़ाइल चुनें (PDF, JSON, CSV या टेक्स्ट)",
    "Open": "खोलें",
    "Or paste the text": "या टेक्स्ट चिपकाएँ",
    "If your file won’t open": "अगर फ़ाइल न खुले",
    "Open the file in any viewer, select all, copy, and paste here. The text stays on this device.": "फ़ाइल किसी भी व्यूअर में खोलें, सब चुनें, कॉपी करें और यहाँ चिपकाएँ। टेक्स्ट इसी डिवाइस पर रहता है।",
    "Read this text": "यह टेक्स्ट पढ़ें",
    "Try the sample (made-up data)": "नमूना आज़माएँ (काल्पनिक आँकड़े)",
    "2. What you plan to report": "2. आप रिटर्न में क्या बताने वाले हैं",
    "Type the figures as they will appear in your return, or press the button to bring in what you kept. Leave blank what you have none of.": "आँकड़े वैसे लिखें जैसे रिटर्न में होंगे, या बटन दबाकर अपने रखे आँकड़े ले आएँ। जो नहीं है वह ख़ाली छोड़ दें।",
    "Gross, a year": "कुल, सालाना",
    "Savings, deposits, post office": "बचत खाता, जमा, डाकघर",
    "Rent received": "मिला किराया",
    "Before the 30% deduction": "30% की कटौती से पहले",
    "Capital gains": "पूँजीगत लाभ",
    "The gain, not the sale value": "लाभ, बिक्री रकम नहीं",
    "Fees, commission, business and other income": "फ़ीस, कमीशन, कारोबार और अन्य आय",
    "TDS you will claim": "जो TDS आप लेंगे",
    "From Form 16 or your own records": "Form 16 या अपने रिकॉर्ड से",
    "Regime you will file in": "जिस व्यवस्था में रिटर्न भरेंगे",
    "Deductions you will claim": "जो कटौतियाँ आप लेंगे",
    "Old regime only: 80C, 80D and the rest (now sections 123 to 154), added up": "सिर्फ़ पुरानी व्यवस्था: 80C, 80D और बाक़ी (अब sections 123 से 154), जोड़कर",
    "Fill from my profile and Form 16 reader": "मेरी प्रोफ़ाइल और Form 16 रीडर से भरें",
    "3. Check what was read": "3. जो पढ़ा गया उसे जाँचें",
    # round-95 F33: the folds and the "do this first" answer
    "Rent, capital gains or other income": "किराया, पूँजीगत लाभ या दूसरी आय",
    "Regime, deductions and age": "व्यवस्था, कटौतियाँ और उम्र", "New regime unless you change it": "न बदलें तो नई व्यवस्था",
    "Only if you have them": "सिर्फ़ तब, जब ये हों", "What the department holds": "विभाग के पास क्या है",
    "Or type it here if you have no file": "फ़ाइल न हो तो यहाँ लिखें",
    "Mismatches": "अंतर", "Do this first:": "पहले यह करें:",
    "Every figure can be changed. They are added up from the lines of your file by the words and section codes on each line.": "हर आँकड़ा बदला जा सकता है। ये आपकी फ़ाइल की लाइनों से, हर लाइन के शब्दों और section कोड के हिसाब से जोड़े गए हैं।",
    "AIS or 26AS, before exemptions": "AIS या 26AS, छूट से पहले",
    "Savings, deposits, recurring deposits": "बचत खाता, जमा, आवर्ती जमा (RD)",
    "Fees, commission, contract receipts": "फ़ीस, कमीशन, ठेके की प्राप्तियाँ",
    "Sale of shares and units": "शेयरों और यूनिटों की बिक्री",
    "Sale value, not gain": "बिक्री रकम, लाभ नहीं",
    "TDS in total": "कुल TDS",
    "Tax deducted against your PAN": "आपके PAN पर काटा गया कर",
    "TCS in total": "कुल TCS",
    "Tax collected at source": "स्रोत पर वसूला गया कर",
    "Big transactions and other entries": "बड़े लेन-देन और अन्य प्रविष्टियाँ",
    "Filled from the file. Change any that is wrong.": "फ़ाइल से भरा गया। जो ग़लत हो उसे बदलें।",
    "Cash deposited": "नक़द जमा",
    "Property bought or sold": "संपत्ति ख़रीदी या बेची",
    "Credit-card payments": "क्रेडिट कार्ड भुगतान",
    "Money sent abroad": "विदेश भेजा पैसा",
    "Shares and funds bought": "ख़रीदे गए शेयर और फ़ंड",
    "Crypto transfers": "क्रिप्टो लेन-देन",
    "Refund of an earlier year": "पिछले साल का रिफ़ंड",
    "Deductors found": "मिले कटौतीकर्ता (deductors)",
    "One per line: TAN, name, section, amount paid, TDS": "हर लाइन में एक: TAN, नाम, section, दी गई रकम, TDS",
    "Keep these figures in this browser": "ये आँकड़े इसी ब्राउज़र में रखें",
    "Load the figures I kept": "मेरे रखे आँकड़े लाएँ",
    "Delete them": "उन्हें मिटाएँ",
    "Your mismatches": "आपके अंतर",
}

P = [
]

# ---- what static/t/ais-check.js and TB.ais (static/t/ais-parse.js) write
_FB = (" If the entry is wrong or not yours, give feedback on it in the AIS (choose the feedback option that fits, as listed on the portal "
       "(Optional button in the Feedback column)) and keep your proof.")
_FB_HI = (" प्रविष्टि ग़लत हो या आपकी न हो तो AIS में उस पर फ़ीडबैक दें (पोर्टल पर दिए विकल्पों में से सही विकल्प चुनें (Feedback कॉलम में Optional बटन)) "
          "और अपना सबूत रखें।")
W.update({"salary": "वेतन", "interest": "ब्याज", "dividends": "डिविडेंड", "rent": "किराया", "fees and commission": "फ़ीस और कमीशन",
          "none": "कुछ नहीं", "new": "नई", "old": "पुरानी",
          "a made-up statement": "काल्पनिक स्टेटमेंट", "the text you pasted": "आपके चिपकाए टेक्स्ट"})
E.update({
    "Choose your AIS or Form 26AS file, or try the sample.": "अपनी AIS या Form 26AS फ़ाइल चुनें, या नमूना आज़माएँ।",
    "Enter what you plan to report": "जो आप बताने वाले हैं वह डालें",
    "<em>No mismatch</em> found": "<em>कोई अंतर नहीं</em> मिला", "No mismatch found": "कोई अंतर नहीं मिला",
    "Type your planned figures in step 2 to see the gaps against what the department holds.": "विभाग के रिकॉर्ड से अंतर देखने के लिए चरण 2 में अपने आँकड़े लिखें।",
    "On salary, interest, dividends, rent and fees your plan covers what the AIS shows. Check the notes below.":
        "वेतन, ब्याज, डिविडेंड, किराये और फ़ीस में आपकी योजना AIS में दिखी रकम को पूरा करती है। नीचे की बातें देखें।",
    "Salary": "वेतन", "Interest": "ब्याज", "Dividends": "डिविडेंड", "Rent received": "मिला किराया", "Fees, commission, other": "फ़ीस, कमीशन, अन्य",
    "Sale of shares and units (value, not gain)": "शेयरों और यूनिटों की बिक्री (मूल्य, लाभ नहीं)", "TDS": "TDS",
    "High": "ऊँचा", "Medium": "मध्यम", "Low": "कम", "Next:": "आगे:", "Next": "आगे",
    "Nothing to fix in what you entered.": "आपके डाले आँकड़ों में ठीक करने को कुछ नहीं।",
    "That covers only the lines read from your file.": "यह सिर्फ़ आपकी फ़ाइल से पढ़ी लाइनों पर लागू है।",
    "Deductor": "कटौतीकर्ता", "TAN": "TAN", "Section": "धारा (section)", "Paid": "दी गई रकम",
    "TDS reconciliation": "TDS मिलान", "Form 16 reader": "Form 16 रीडर", "old vs new regime calculator": "पुरानी बनाम नई व्यवस्था कैलकुलेटर",
    "tax notice risk checker": "कर नोटिस जोखिम जाँच", "guide to checking AIS and Form 26AS": "AIS और Form 26AS जाँचने की गाइड",
    "Next step": "अगला क़दम", "You plan to report": "आप बताने वाले हैं", "AIS or 26AS": "AIS या 26AS",
    "Tax on your plan": "आपकी योजना पर कर", "Tax with AIS income added": "AIS की आय जोड़कर कर",
    "Income in the AIS (salary, interest, dividends, rent, fees)": "AIS में आय (वेतन, ब्याज, डिविडेंड, किराया, फ़ीस)",
    "Income you plan to report (same heads)": "आप जो आय बताने वाले हैं (वही शीर्ष)", "TDS and TCS in the statement": "स्टेटमेंट में TDS और TCS",
    "Tax if the AIS income is added": "AIS की आय जोड़ने पर कर", "Extra tax from the gaps": "अंतर से अतिरिक्त कर",
    "Head": "शीर्ष", "You plan": "आपकी योजना", "AIS is higher by": "AIS इतना ज़्यादा",
    "Mismatches, most serious first": "अंतर, सबसे गंभीर पहले",
    "A reading of a PDF can miss or misread a line. Check each figure against your file, and change any that is wrong in step 3.":
        "PDF पढ़ते समय कोई लाइन छूट सकती है या ग़लत पढ़ी जा सकती है। हर आँकड़ा अपनी फ़ाइल से जाँचें, और जो ग़लत हो उसे चरण 3 में बदलें।",
    "Match your AIS and Form 26AS with your return in your browser, with nothing uploaded.": "अपना AIS और Form 26AS अपने रिटर्न से ब्राउज़र में मिलाएँ, कुछ भी अपलोड किए बिना।",
    "Look over the figures in step 3 and change any that is wrong. Where a summary and its detail both appear, the larger is kept.":
        "चरण 3 में आँकड़े देखें और जो ग़लत हो उसे बदलें। जहाँ सारांश और ब्योरा दोनों हों, बड़ा वाला रखा जाता है।",
    "<b>No AIS or Form 26AS lines found in this text.</b> It may not be one, or the columns may have scrambled. Paste the text, or type the figures in step 3. The figures from your earlier reading were cleared.":
        "<b>इस टेक्स्ट में AIS या Form 26AS की लाइनें नहीं मिलीं।</b> शायद यह वह नहीं है, या कॉलम गड़बड़ा गए हैं। टेक्स्ट चिपकाएँ, या चरण 3 में आँकड़े लिखें। पिछली बार पढ़े आँकड़े हटा दिए गए।",
    "<b>This PDF is password-protected.</b> Enter its password. It is used only here, on this device, and is not kept.":
        "<b>यह PDF पासवर्ड से सुरक्षित है।</b> इसका पासवर्ड लिखें। यह सिर्फ़ यहीं, इस डिवाइस पर इस्तेमाल होता है, और रखा नहीं जाता।",
    "<b>This doesn’t look like a PDF we can open.</b> Choose the file you downloaded, or paste its text below.": "<b>यह ऐसा PDF नहीं लगता जिसे हम खोल सकें।</b> डाउनलोड की फ़ाइल चुनें, या नीचे उसका टेक्स्ट चिपकाएँ।",
    "<b>The PDF reader didn’t load.</b> Check your connection and try again, or paste the text below.": "<b>PDF रीडर लोड नहीं हुआ।</b> अपना कनेक्शन जाँचें और फिर कोशिश करें, या नीचे टेक्स्ट चिपकाएँ।",
    "<b>Couldn’t read this PDF.</b> Try the CSV or JSON, paste its text below, or type the figures.": "<b>यह PDF नहीं पढ़ा जा सका।</b> CSV या JSON आज़माएँ, नीचे उसका टेक्स्ट चिपकाएँ, या आँकड़े लिखें।",
    "<b>This JSON file couldn’t be read.</b> It may be protected or not a plain JSON file. Paste the text from the PDF instead.":
        "<b>यह JSON फ़ाइल नहीं पढ़ी जा सकी।</b> शायद यह सुरक्षित है या सामान्य JSON फ़ाइल नहीं। इसकी जगह PDF का टेक्स्ट चिपकाएँ।",
    "<b>That password didn’t open it.</b> Try again.": "<b>उस पासवर्ड से नहीं खुला।</b> फिर कोशिश करें।",
    "Paste the text first.": "पहले टेक्स्ट चिपकाएँ।", "TDS from your Form 16 reading": "आपके Form 16 से पढ़ा TDS",
    "Nothing saved in this browser to bring in. Type your figures, or read your Form 16 first.": "इस ब्राउज़र में लाने लायक कुछ सहेजा नहीं है। अपने आँकड़े लिखें, या पहले अपना Form 16 पढ़ें।",
    "Interest (savings, deposits)": "ब्याज (बचत, जमा)", "Sale of shares or units (sale value)": "शेयरों या यूनिटों की बिक्री (बिक्री मूल्य)",
    "Shares and units bought": "ख़रीदे गए शेयर और यूनिट", "Cash deposits": "नक़द जमा", "Cash withdrawals (TDS only)": "नक़द निकासी (सिर्फ़ TDS)",
    "Refund of tax": "कर का रिफ़ंड", "Other entries": "अन्य प्रविष्टियाँ", "Fees, commission, contract receipts": "फ़ीस, कमीशन, ठेके की प्राप्तियाँ",
    "Fees, commission or contract receipts": "फ़ीस, कमीशन या ठेके की प्राप्तियाँ",
    "Add it as business, professional or other income after your expenses.": "इसे अपने ख़र्च घटाकर कारोबार, पेशे या अन्य आय के रूप में जोड़ें।",
    "Add it as business, professional or other income after your expenses." + _FB: "इसे अपने ख़र्च घटाकर कारोबार, पेशे या अन्य आय के रूप में जोड़ें।" + _FB_HI,
    "Add it to your return." + _FB: "इसे अपने रिटर्न में जोड़ें।" + _FB_HI,
    "Add the difference to your return." + _FB: "अंतर अपने रिटर्न में जोड़ें।" + _FB_HI,
    "Check it against your Form 16 or Form 130 (AIS salary is before exemptions and the standard deduction, so it can be higher than taxable salary). Report salary as gross; if the entry is wrong, ask the employer to correct their TDS return, or give feedback in the AIS.":
        "इसे अपने Form 16 या Form 130 से मिलाएँ (AIS में वेतन छूट और मानक कटौती से पहले का है, इसलिए कर योग्य वेतन से ज़्यादा हो सकता है)। वेतन कुल रकम में बताएँ; प्रविष्टि ग़लत हो तो नियोक्ता से उनका TDS रिटर्न सुधारने को कहें, या AIS में फ़ीडबैक दें।",
    "Sales of shares or units in the AIS, no capital gains planned": "AIS में शेयरों या यूनिटों की बिक्री, पर पूँजीगत लाभ नहीं बताया",
    "Download the capital gains statement from your broker or fund house and report the gain or loss in the capital gains schedule.":
        "ब्रोकर या फ़ंड हाउस से पूँजीगत लाभ स्टेटमेंट डाउनलोड करें और लाभ या घाटा पूँजीगत लाभ शेड्यूल में बताएँ।",
    "Sale value in the AIS: check your gain against it": "AIS में बिक्री मूल्य: अपना लाभ इससे जाँचें",
    "Keep the broker’s statement to show how you got from one to the other.": "ब्रोकर का स्टेटमेंट रखें, ताकि दिखा सकें कि एक से दूसरे तक कैसे पहुँचे।",
    "TDS claimed is more than the AIS or Form 26AS shows": "लिया गया TDS AIS या Form 26AS में दिखे से ज़्यादा है",
    "Claim only what shows, or ask the deductor to correct their TDS return. The TDS reconciliation tool can match it deductor by deductor.":
        "सिर्फ़ उतना लें जितना दिखता है, या कटौतीकर्ता से उनका TDS रिटर्न सुधारने को कहें। TDS मिलान वाला पन्ना इसे हर कटौतीकर्ता के हिसाब से मिला सकता है।",
    "TDS in the statement that you have not claimed": "स्टेटमेंट का TDS जो आपने नहीं लिया",
    "Check which deductor it is, and include it in the TDS credit in your return so you do not pay it twice.": "देखें कि कौन सा कटौतीकर्ता है, और इसे रिटर्न के TDS क्रेडिट में जोड़ें ताकि दो बार न चुकाना पड़े।",
    "TDS credit available": "TDS क्रेडिट उपलब्ध", "Enter what you will claim above to compare.": "मिलाने के लिए ऊपर लिखें कि आप कितना लेंगे।",
    "Tax collected at source": "स्रोत पर वसूला गया कर",
    "Claim it in your return; it shows against your PAN only if the collector filed it.": "इसे रिटर्न में लें; यह आपके PAN पर तभी दिखता है जब वसूलने वाले ने रिटर्न भरा हो।",
    "Large transactions reported about you": "आपके बारे में बताए गए बड़े लेन-देन",
    "Be ready to say where the money came from (savings, sale, loan, gift) and keep the papers. If a figure is wrong, give feedback on it in the AIS.":
        "बताने को तैयार रहें कि पैसा कहाँ से आया (बचत, बिक्री, लोन, उपहार) और काग़ज़ रखें। कोई आँकड़ा ग़लत हो तो AIS में उस पर फ़ीडबैक दें।",
    "Money sent abroad": "विदेश भेजा पैसा",
    "If any of it bought an asset abroad, fill in the foreign assets schedule. Money sent to family or for study is not income, but keep the record.":
        "अगर इससे विदेश में कोई संपत्ति ख़रीदी, तो विदेशी संपत्ति वाला शेड्यूल भरें। परिवार को या पढ़ाई के लिए भेजा पैसा आय नहीं है, पर रिकॉर्ड रखें।",
    "Other transactions listed": "सूची में अन्य लेन-देन", "Check that each is yours.": "जाँचें कि हर एक आपका है।",
    "Check the interest part and include it under other income.": "ब्याज वाला हिस्सा देखें और उसे अन्य आय में जोड़ें।",
    "Crypto transfers in the AIS": "AIS में क्रिप्टो ट्रांसफ़र", "Report each sale in the virtual digital assets schedule.": "हर बिक्री वर्चुअल डिजिटल संपत्ति वाले शेड्यूल में बताएँ।",
    "Refund": "रिफ़ंड", "Refund of an earlier year": "पिछले साल का रिफ़ंड",
})
_TX = r"((?:cash deposits|property|credit-card payments|shares and units bought) ₹[\d,]+(?:, (?:cash deposits|property|credit-card payments|shares and units bought) ₹[\d,]+)*)"
W.update({"cash deposits": "नक़द जमा", "property": "संपत्ति", "credit-card payments": "क्रेडिट कार्ड भुगतान", "shares and units bought": "ख़रीदे गए शेयर और यूनिट"})
P += [
    (r"^<em>(\d+) High, (\d+) Medium, (\d+) Low</em>$", "<em>$1 ऊँचे, $2 मध्यम, $3 कम</em>"),
    (r"^(\d+) High, (\d+) Medium, (\d+) Low$", "$1 ऊँचे, $2 मध्यम, $3 कम"),
    (r"^<em>No mismatch</em>, (\d+) notes?$", "<em>कोई अंतर नहीं</em>, $1 बातें"), (r"^No mismatch, (\d+) notes?$", "कोई अंतर नहीं, $1 बातें"),
    (r"^Adding the income the AIS shows beyond your plan would raise your tax by about " + A + r" \(before capital gains\), on top of the " + A + r" on your plan\.$",
     "AIS में आपकी योजना से ज़्यादा दिखी आय जोड़ने पर आपका कर लगभग $1 बढ़ेगा (पूँजीगत लाभ से पहले), आपकी योजना पर लगे $2 के ऊपर।"),
    (r"^(Salary|Interest|Dividends|Rent received|Fees, commission or contract receipts): AIS is higher than your plan$", "$1: AIS में आपकी योजना से ज़्यादा"),
    (r"^The AIS shows " + A + r" of (salary|interest|dividends|rent|fees and commission) and you plan to report " + A + r": " + A
     + r" less \(" + RATE + r"\)\. The department compares the return with this record and can adjust the income\.$",
     "AIS में $2 $1 है और आप $3 बताने वाले हैं: $4 कम ($5)। विभाग रिटर्न को इस रिकॉर्ड से मिलाता है और आय समायोजित कर सकता है।"),
    (r"^The AIS shows " + A + r" of (salary|interest|dividends|rent|fees and commission) and you plan to report none: " + A
     + r" less\. The department compares the return with this record and can adjust the income\.$",
     "AIS में $2 $1 है और आप कुछ नहीं बताने वाले: $3 कम। विभाग रिटर्न को इस रिकॉर्ड से मिलाता है और आय समायोजित कर सकता है।"),
    (r"^The AIS shows " + A + r" of sale value\. That is the price, not your gain\. You still report the gain or loss, and a loss can only be carried forward if you report it\.$",
     "AIS $1 बिक्री मूल्य दिखाता है। यह दाम है, आपका लाभ नहीं। फिर भी लाभ या घाटा बताना है, और घाटा तभी आगे जाता है जब आप उसे बताएँ।"),
    (r"^The AIS shows " + A + r" of sale value and you plan to report " + A + r" of gain\. The two are not meant to match; the gain is the sale value less cost and expenses\.$",
     "AIS $1 बिक्री मूल्य दिखाता है और आप $2 लाभ बताने वाले हैं। दोनों का मेल खाना ज़रूरी नहीं; लाभ बिक्री मूल्य में से लागत और ख़र्च घटाकर है।"),
    (r"^You claim " + A + r" but the statement shows " + A + r": " + A + r" more\. Credit is given for tax that shows against your PAN\.$",
     "आप $1 ले रहे हैं पर स्टेटमेंट $2 दिखाता है: $3 ज़्यादा। क्रेडिट उसी कर का मिलता है जो आपके PAN पर दिखता है।"),
    (r"^The statement shows " + A + r" of TDS against your PAN and you claim " + A + r": " + A + r" not claimed\. That is tax already paid on your behalf\.$",
     "स्टेटमेंट आपके PAN पर $1 TDS दिखाता है और आप $2 ले रहे हैं: $3 नहीं लिया। यह आपकी ओर से पहले ही चुकाया कर है।"),
    (r"^The statement shows " + A + r" of TDS against your PAN\. You can claim it in your return\.$", "स्टेटमेंट आपके PAN पर $1 TDS दिखाता है। आप इसे रिटर्न में ले सकते हैं।"),
    (r"^The statement shows " + A + r" of TCS, for example on foreign remittances or an overseas tour package\. It is credit against your tax\.$",
     "स्टेटमेंट $1 TCS दिखाता है, जैसे विदेश भेजे पैसे या विदेशी टूर पैकेज पर। यह आपके कर के सामने क्रेडिट है।"),
    (r"^Banks, registrars, card companies and funds report these to the department: " + _TX + r"\. Together they are more than the " + A + r" of income you plan to report\.$",
     "बैंक, रजिस्ट्रार, कार्ड कंपनियाँ और फ़ंड ये विभाग को बताते हैं: $1। मिलाकर ये आपकी बताने वाली $2 की आय से ज़्यादा हैं।"),
    (r"^Banks, registrars, card companies and funds report these to the department: " + _TX + r"\. Your planned income of " + A + r" covers them\.$",
     "बैंक, रजिस्ट्रार, कार्ड कंपनियाँ और फ़ंड ये विभाग को बताते हैं: $1। आपकी बताने वाली $2 की आय इन्हें पूरा करती है।"),
    (r"^(cash deposits|property|credit-card payments|shares and units bought) (₹[\d,]+), (.+)$", "$1 $2, $3"),
    (r"^(cash deposits|property|credit-card payments|shares and units bought) (₹[\d,]+)$", "$1 $2"),
    (r"^The AIS shows " + A + r" sent abroad\. Foreign assets or income, and shares in a foreign company, go in the foreign assets schedule of the return even when no tax is due\.$",
     "AIS $1 विदेश भेजे दिखाता है। विदेशी संपत्ति या आय, और विदेशी कंपनी के शेयर, रिटर्न के विदेशी संपत्ति शेड्यूल में जाते हैं, चाहे कर न बने।"),
    (r"^The AIS also lists " + _TX + r"\. These are under the usual reporting levels used here but still appear in your record\.$",
     "AIS में ये भी हैं: $1। ये यहाँ इस्तेमाल होने वाले सामान्य स्तरों से कम हैं, पर फिर भी आपके रिकॉर्ड में दिखते हैं।"),
    (r"^The AIS shows " + A + r" of refund\. Interest paid with a refund is usually taxable in the year you receive it\.$",
     "AIS $1 रिफ़ंड दिखाता है। रिफ़ंड के साथ मिला ब्याज आम तौर पर उसी साल कर योग्य है जिसमें मिला।"),
    (r"^The AIS shows " + A + r" of virtual digital asset transfers\. These are taxed separately and have their own schedule\.$",
     "AIS $1 के वर्चुअल डिजिटल संपत्ति ट्रांसफ़र दिखाता है। इन पर अलग से कर लगता है और इनका अपना शेड्यूल है।"),
    (r"^Showing the first (\d+) of (\d+) deductors\. The totals above use all of them\. (<button [^>]+>)Show all (\d+)(</button>)$",
     "$2 में से पहले $1 कटौतीकर्ता दिख रहे हैं। ऊपर के कुल सब पर आधारित हैं। $3सभी $4 दिखाएँ$5"),
    (r"^Set the deductors against Form 16 and Form 26AS: " + LNK + r"TDS reconciliation(</a>)\.$", "कटौतीकर्ताओं को Form 16 और Form 26AS से मिलाएँ: $1TDS मिलान$2।"),
    (r"^Work out your tax with the figures: " + LNK + r"Form 16 reader(</a>) and the " + LNK + r"old vs new regime calculator(</a>)\.$",
     "इन आँकड़ों से अपना कर निकालें: $1Form 16 रीडर$2 और $3पुरानी बनाम नई व्यवस्था कैलकुलेटर$4।"),
    (r"^Before you file: " + LNK + r"tax notice risk checker(</a>) and the " + LNK + r"guide to checking AIS and Form 26AS(</a>)\.$",
     "रिटर्न से पहले: $1कर नोटिस जोखिम जाँच$2 और $3AIS और Form 26AS जाँचने की गाइड$4।"),
    (r"^The tax figures use the same tax engine as the rest of the site, on salary, interest, dividends, rent \(after 30%\) and fees, in the (old|new) regime\. They leave out capital gains and, in the new regime, deductions\.$",
     "कर के आँकड़े साइट के उसी कर इंजन से हैं, वेतन, ब्याज, डिविडेंड, किराये (30% के बाद) और फ़ीस पर, $1 व्यवस्था में। इनमें पूँजीगत लाभ नहीं है, और नई व्यवस्था में कटौतियाँ नहीं।"),
    (r"^AIS match: (.+)$", "AIS मिलान: $1"),
    # the reading message, a sentence at a time
    (r"^<b>Read (\d+) lines?</b> from (.+?), with (\d+) deductors?\. (.*)$", "<b>$2 से $1 लाइनें पढ़ी गईं</b>, $3 कटौतीकर्ताओं के साथ। $4"),
    (r"^PAN shown as (\S+)\. (.*)$", "PAN इस तरह दिखाया गया: $1। $2"),
    (r"^Year: (.+?)\. (.*)$", "साल: $1। $2"),
    (r"^Only the first (\d+) deductors are listed on screen; the totals use all (\d+)\. (.*)$", "स्क्रीन पर सिर्फ़ पहले $1 कटौतीकर्ता दिखाए गए हैं; कुल सभी $2 पर आधारित हैं। $3"),
    (r"^<b>Only the first (\d+) of (\d+) pages were read</b>, so the totals may be too low\. Download the CSV or JSON from the portal, or paste the text of the later pages\. (.*)$",
     "<b>$2 में से सिर्फ़ पहले $1 पन्ने पढ़े गए</b>, इसलिए कुल कम हो सकते हैं। पोर्टल से CSV या JSON डाउनलोड करें, या बाद के पन्नों का टेक्स्ट चिपकाएँ। $3"),
    (r"^<b>The same text appeared twice</b>, so one copy was used\. (.*)$", "<b>वही टेक्स्ट दो बार आया</b>, इसलिए एक ही कॉपी ली गई। $1"),
    (r"^<b>That text is too large to read here</b> \((.+?); the limit is (.+?)\)\. An AIS or Form 26AS is far smaller: check that you chose the right file, or paste only the part you need\.$",
     "<b>यह टेक्स्ट यहाँ पढ़ने के लिए बहुत बड़ा है</b> ($1; सीमा $2)। AIS या Form 26AS इससे बहुत छोटा होता है: जाँचें कि सही फ़ाइल चुनी, या सिर्फ़ ज़रूरी हिस्सा चिपकाएँ।"),
    (r"^<b>That file is too large to read here</b> \((.+?); the limit is (.+?)\)\. An AIS or Form 26AS is far smaller: check that you chose the right file\.$",
     "<b>यह फ़ाइल यहाँ पढ़ने के लिए बहुत बड़ी है</b> ($1; सीमा $2)। AIS या Form 26AS इससे बहुत छोटा होता है: जाँचें कि सही फ़ाइल चुनी।"),
    (r"^<b>This looks like a Form 16, not an AIS or Form 26AS\.</b> Reading it here would give wrong figures\. Use the " + LNK + r"(.+?)(</a>) for it, and download the AIS or Form 26AS from the e-filing portal for this page\. If it really is an AIS, paste its text below\.$",
     "<b>यह Form 16 लगता है, AIS या Form 26AS नहीं।</b> इसे यहाँ पढ़ने से ग़लत आँकड़े आएँगे। इसके लिए $1$2$3 इस्तेमाल करें, और इस पन्ने के लिए ई-फ़ाइलिंग पोर्टल से AIS या Form 26AS डाउनलोड करें। अगर यह सच में AIS है, तो नीचे इसका टेक्स्ट चिपकाएँ।"),
    (r"^Reading (.+) on this device…$", "इस डिवाइस पर $1 पढ़ा जा रहा है…"),
    (r"^<b>This PDF has no text to read\.</b> It looks like a scan or a photo, and reading pictures of text isn’t possible here without sending the file to a service, which this page never does\. Download the CSV or JSON from the portal, or type the figures (.*)$",
     "<b>इस PDF में पढ़ने लायक टेक्स्ट नहीं है।</b> यह स्कैन या फ़ोटो लगता है, और टेक्स्ट की तस्वीरें फ़ाइल को किसी सेवा पर भेजे बिना यहाँ नहीं पढ़ी जा सकतीं, जो यह पन्ना कभी नहीं करता। पोर्टल से CSV या JSON डाउनलोड करें, या आँकड़े ख़ुद लिखें।"),
    (r"^Filled in: (.+)\. Change any that is out of date\.$", "भरा गया: $1। जो पुराना हो उसे बदलें।"),
]

P += [  # "Copy result": "AIS match: 1 High, 2 Medium, 3 Low." then "High: <title>" a line each
    (r"^AIS match: (\d+) High, (\d+) Medium, (\d+) Low\.$", "AIS मिलान: $1 ऊँचे, $2 मध्यम, $3 कम।"),
    (r"^High: (.+)$", "ऊँचा: $1"), (r"^Medium: (.+)$", "मध्यम: $1"), (r"^Low: (.+)$", "कम: $1"),
]

# A finding whole (its <div>): before a shared pattern such as "^([^,₹]+?) (₹..), (.+)$" takes the div's HTML in one go.
P[0:0] = [
    (r"^Extra tax if you add it: about " + A + "$", "इसे जोड़ने पर अतिरिक्त कर: लगभग $1"),
    (r"^Tax credit at stake: " + A + "$", "दाँव पर टैक्स क्रेडिट: $1"),
    (r"^<b>Do this first:</b> (.+)$", "<b>पहले यह करें:</b> $1"),
    (r'^<p><span class="ais-l">(High|Medium|Low)</span><b>([^<]+)</b></p><p>([^<]+)</p><p>([^<]+)</p><p><b>Next:</b> ([^<]+)</p>$',
     '<p><span class="ais-l">$1</span><b>$2</b></p><p>$3</p><p>$4</p><p><b>आगे:</b> $5</p>'),
    (r'^<p><span class="ais-l">(High|Medium|Low)</span><b>([^<]+)</b></p><p>([^<]+)</p><p><b>Next:</b> ([^<]+)</p>$',
     '<p><span class="ais-l">$1</span><b>$2</b></p><p>$3</p><p><b>आगे:</b> $4</p>'),
    (r'^<p><span class="ais-l">(High|Medium|Low)</span><b>([^<]+)</b></p><p>([^<]+)</p>$', '<p><span class="ais-l">$1</span><b>$2</b></p><p>$3</p>'),
]
