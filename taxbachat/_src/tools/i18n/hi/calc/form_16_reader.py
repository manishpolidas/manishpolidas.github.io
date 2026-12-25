"""Hindi page hi/form-16-reader/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/documents.py (the form), static/t/doc-form16.js, static/t/doc-parse.js and
static/t/fguide-lib.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, LNK, RS

PAGE = dict(
    name="Form 16 रीडर",
    title=f"Form 16 और Form 130 रीडर: दोनों व्यवस्थाओं में कर और रिफ़ंड, हिन्दी में | {C.SITE_NAME}",
    desc="अपना Form 16 या Form 130 PDF चुनें: ब्राउज़र उसे पढ़ता है और आपको दोनों व्यवस्थाओं में कर, छूटी कटौतियाँ और रिफ़ंड या बकाया कर दिखता है।",
    blurb="Form 16 या Form 130 का PDF चुनें: दोनों व्यवस्थाओं में कर, छूटी कटौतियाँ और रिफ़ंड या बकाया।",
    h1="Form 16 और Form 130 रीडर",
    lede="अपना Form 16 (कर वर्ष 2026-27 से Form 130) PDF के रूप में चुनें। आपका ब्राउज़र आपके डिवाइस पर ही आँकड़े पढ़ता है, ग़लत पढ़े आँकड़े आप "
         "ठीक करते हैं, और आपको दोनों व्यवस्थाओं में कर, इस्तेमाल न हुई कटौतियाँ और आपका रिफ़ंड या बकाया कर दिखता है। कुछ भी अपलोड नहीं होता।",
    small="यह आपके PDF का टेक्स्ट पढ़ता है और साइट के उसी कर इंजन से गणना करता है। यह मानता है कि नई व्यवस्था सिर्फ़ मकान किराया भत्ता (HRA) और "
          "यात्रा भत्ता (LTA) की छूट हटाती है, कटौतियाँ अपनी सीमा के भीतर हैं, और कारोबार की आय नहीं है। कर रिटर्न की तरह पूर्णांकित (round) "
          "होता है। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "<b>PDF चुनें:</b> ब्राउज़र उसे pdf.js से खोलता है, जो एक ओपन-सोर्स रीडर है और फ़ाइल चुनने पर ही इसी साइट से लोड होता है। कुछ भी कहीं नहीं भेजा जाता। PDF पर पासवर्ड हो तो वह पूछा जाता है।",
        "<b>आँकड़े जाँचें:</b> हर आँकड़ा फ़ॉर्म पर उसके पास लिखे शब्दों से पहचाना जाता है, फिर फ़ॉर्म के अपने जोड़-घटाव से परखा जाता है। ग़लत को बदल दें।",
        "<b>रिपोर्ट पढ़ें:</b> इन आँकड़ों पर दोनों व्यवस्थाओं में कर, नियोक्ता के काटे कर के सामने: आपका रिफ़ंड या बाक़ी कर।",
        "<b>इस्तेमाल करें:</b> पन्ना प्रिंट करें या PDF के रूप में सहेजें, और छूटी कटौतियाँ लेने और TDS को Form 26AS और AIS से मिलाने के लिंक देखें।"]),
          ("यह क्या पढ़ता है", [
        "वेतन वाले हिस्से से: 17(1) का वेतन, अनुलाभ, छूट वाले भत्ते, मानक कटौती, व्यवसाय कर (professional tax), मकान संपत्ति और अन्य आय, Chapter VI-A की कटौतियाँ, "
        "कर योग्य आय, कर, छूट (rebate), सरचार्ज, सेस, section 89 की राहत और काटा गया कर।",
        "पहले हिस्से से: नियोक्ता का TAN, साल और नियोक्ता के पास की अवधि। यह आपका नाम, PAN या पता नहीं पढ़ता।"]),
          ("Form 16 और Form 130", [
        "31 मार्च 2026 तक की आय (कर वर्ष 2025-26, निर्धारण वर्ष 2026-27) के लिए नियोक्ता Form 16 देता है: Part A में नियोक्ता का ब्योरा और हर तिमाही का TDS, Part B में वेतन और कर का हिसाब।",
        "कर वर्ष 2026-27 से यह प्रमाणपत्र आयकर अधिनियम, 2025 और आयकर नियम, 2026 के तहत Form 130 है। इसके छपे रूप को हमने अधिसूचित फ़ॉर्म से नहीं मिलाया है, इसलिए Form 130 से पढ़ा हर आँकड़ा जाँचें।",
        "नए अधिनियम में section नंबर बदले हैं (80C अब 123, 80D अब 126), और रीडर दोनों जानता है। बाक़ी नए नंबर मेल न खाएँ तो वे आँकड़े ख़ुद भरें।"]),
          ("सवाल", [
        "<b>Form 16 कहाँ मिलेगा?</b> नियोक्ता से, आम तौर पर साल ख़त्म होने के बाद 15 जून तक, अक्सर पेरोल या HR पोर्टल पर। नौकरी बदली हो तो हर नियोक्ता से माँगें।",
        "<b>रीडर कहता है PDF में टेक्स्ट नहीं है।</b> तब वह स्कैन या फ़ोटो है। छपे फ़ॉर्म से आँकड़े ख़ुद भरें, या नियोक्ता से असली डिजिटल PDF माँगें।",
        "<b>मेरा रिफ़ंड रिटर्न वाले से अलग क्यों है?</b> रिपोर्ट सिर्फ़ फ़ॉर्म के और आपके जोड़े आँकड़े लेती है। ब्याज, पूँजीगत लाभ, किराया और ख़ुद चुकाया कर जवाब बदलते हैं।",
        "<b>क्या फ़ाइल कहीं रखी जाती है?</b> नहीं। वह ब्राउज़र की मेमोरी में पढ़ी जाती है और छोड़ दी जाती है।"])])

W = {}

E = {
    "1. Pick your Form 16 or Form 130": "1. अपना Form 16 या Form 130 चुनें",
    "Your browser reads the PDF here. Nothing is uploaded, sent or saved, and the figures are gone when you close the page unless you choose to keep them below.": "आपका ब्राउज़र PDF यहीं पढ़ता है। कुछ भी अपलोड, भेजा या सहेजा नहीं जाता, और पन्ना बंद करते ही आँकड़े मिट जाते हैं, जब तक आप नीचे उन्हें रखना न चुनें।",
    "Choose a PDF": "PDF चुनें",
    "Or paste the text of the form": "या फ़ॉर्म का टेक्स्ट चिपकाएँ",
    "If your PDF won’t open": "अगर PDF न खुले",
    "Open the PDF in any viewer, select all, copy, and paste here. The text stays on this device.": "PDF किसी भी व्यूअर में खोलें, सब चुनें, कॉपी करें और यहाँ चिपकाएँ। टेक्स्ट इसी डिवाइस पर रहता है।",
    "Try it with a made-up Form 16": "काल्पनिक Form 16 से आज़माएँ",
    "2. Check the figures": "2. आँकड़े जाँचें",
    "Every figure can be changed. A tag next to it says whether it was read from your form and checked against its own arithmetic.": "हर आँकड़ा बदला जा सकता है। उसके पास का टैग बताता है कि वह आपके फ़ॉर्म से पढ़ा गया या नहीं, और फ़ॉर्म के अपने हिसाब से मिलाया गया या नहीं।",
    "2025-26 is Form 16 with assessment year 2026-27; 2026-27 is Form 130": "2025-26 यानी निर्धारण वर्ष 2026-27 वाला Form 16; 2026-27 यानी Form 130",
    "Employer’s TAN": "नियोक्ता का TAN",
    "The ten-character number of the deductor on the form": "फ़ॉर्म पर कटौतीकर्ता का दस अक्षरों वाला नंबर",
    "Period with this employer": "इस नियोक्ता के पास की अवधि",
    "From the form": "फ़ॉर्म से",
    "Regime your employer used": "नियोक्ता ने कौन सी व्यवस्था ली",
    "Form 16 says ‘Yes’ to opting out of the new regime if it was the old one": "पुरानी व्यवस्था थी तो Form 16 में नई व्यवस्था से बाहर होने (opting out) के आगे ‘Yes’ लिखा होता है",
    "Salary under 17(1)": "17(1) के तहत वेतन",
    "Line 1(a): basic, allowances and bonus": "लाइन 1(a): मूल वेतन, भत्ते और बोनस",
    "Perquisites, 17(2)": "अनुलाभ (perquisites), 17(2)",
    "Line 1(b)": "लाइन 1(b)",
    "Profits in lieu of salary, 17(3)": "वेतन के बदले लाभ, 17(3)",
    "Line 1(c)": "लाइन 1(c)",
    "Allowances exempt under section 10": "section 10 के तहत छूट वाले भत्ते",
    "Line 2: total of all exempt allowances": "लाइन 2: सभी छूट वाले भत्तों का जोड़",
    "Of which house rent allowance": "इनमें से मकान किराया भत्ता (HRA)",
    "Only the old regime lets you keep this": "यह सिर्फ़ पुरानी व्यवस्था में मिलता है",
    "Of which leave travel allowance": "इनमें से यात्रा भत्ता (LTA)",
    "Line 4(a): ₹50,000 in the old regime, ₹75,000 in the new": "लाइन 4(a): पुरानी व्यवस्था में ₹50,000, नई में ₹75,000",
    "Line 4(c): tax on employment": "लाइन 4(c): रोज़गार पर कर",
    "Line 7(a), as reported to your employer; a loss is negative": "लाइन 7(a), जैसा नियोक्ता को बताया; घाटा ऋण (माइनस) में",
    "Other income reported to your employer": "नियोक्ता को बताई अन्य आय",
    "Line 7(b)": "लाइन 7(b)",
    "80C, 80CCC and 80CCD(1)": "80C, 80CCC और 80CCD(1)",
    "Line 10: the deductible amount, up to ₹1.5 lakh together (now sections 123 and 124)": "लाइन 10: कटौती योग्य रकम, मिलाकर ₹1.5 lakh तक (अब sections 123 और 124)",
    "NPS extra, 80CCD(1B)": "NPS अतिरिक्त, 80CCD(1B)",
    "Up to ₹50,000": "₹50,000 तक",
    "Employer’s NPS, 80CCD(2)": "नियोक्ता का NPS, 80CCD(2)",
    "Allowed in both regimes": "दोनों व्यवस्थाओं में मिलता है",
    "Health insurance, 80D": "स्वास्थ्य बीमा, 80D",
    "Other Chapter VI-A deductions": "Chapter VI-A की अन्य कटौतियाँ",
    "80E, 80G, 80TTA and the rest, added up (now sections 123 to 154)": "80E, 80G, 80TTA और बाक़ी, जोड़कर (अब sections 123 से 154)",
    "Total taxable income on the form": "फ़ॉर्म पर कुल कर योग्य आय",
    "Line 12; used only to check our sums": "लाइन 12; सिर्फ़ हमारा हिसाब जाँचने के लिए",
    "Tax on total income on the form": "फ़ॉर्म पर कुल आय पर कर",
    "Line 13, before cess; used only to check our sums": "लाइन 13, सेस से पहले; सिर्फ़ हमारा हिसाब जाँचने के लिए",
    "Rebate under 87A (now section 156)": "87A के तहत छूट (rebate) (अब section 156)",
    "Health and education cess": "स्वास्थ्य और शिक्षा सेस",
    "Relief under section 89": "section 89 के तहत राहत",
    "Net tax payable on the form": "फ़ॉर्म पर देय शुद्ध कर",
    "Line 19; used only to check our sums": "लाइन 19; सिर्फ़ हमारा हिसाब जाँचने के लिए",
    "Tax deducted by your employer": "नियोक्ता का काटा कर",
    "The Total row of the quarterly summary in Part A": "Part A के तिमाही सारांश की Total पंक्ति",
    "3. Your other facts": "3. आपकी बाक़ी बातें",
    "Other income not on the form": "फ़ॉर्म में न दिखी अन्य आय",
    "Bank and deposit interest, dividends and rent after 30%, added up": "बैंक और जमा का ब्याज, डिविडेंड, और 30% के बाद का किराया, जोड़कर",
    "TDS on that other income": "उस अन्य आय पर TDS",
    "From Form 26AS": "Form 26AS से",
    "Advance tax or self-assessment tax paid": "चुकाया अग्रिम कर या स्व-निर्धारण कर",
    "I will file after the due date": "मैं अंतिम तारीख़ के बाद रिटर्न भरूँगा",
    "Filing late takes the old regime away if you have no business income": "कारोबार की आय न हो तो देर से भरने पर पुरानी व्यवस्था नहीं मिलती",
    "I sold shares, funds, property or crypto": "मैंने शेयर, फ़ंड, संपत्ति या क्रिप्टो बेचे",
    "Capital gains decide the return form": "पूँजीगत लाभ से रिटर्न फ़ॉर्म तय होता है",
    "What you sold": "आपने क्या बेचा",
    "Small long-term gains on listed shares and equity funds still fit the simplest return form": "सूचीबद्ध शेयरों और इक्विटी फ़ंड के छोटे दीर्घकालिक लाभ अब भी सबसे सरल रिटर्न फ़ॉर्म में आते हैं",
    "I have more than two house properties": "मेरी दो से ज़्यादा मकान संपत्तियाँ हैं",
    "I have foreign assets or income": "मेरी विदेशी संपत्ति या आय है",
    "I have business or freelance income": "मेरी कारोबार या फ़्रीलांस आय है",
    "I am a company director or hold unlisted shares": "मैं कंपनी डायरेक्टर हूँ या असूचीबद्ध (unlisted) शेयर रखता हूँ",
    "I have a loss to carry forward": "मेरा आगे ले जाने वाला घाटा है",
    "My farm income is over ₹5,000": "मेरी खेती की आय ₹5,000 से ज़्यादा है",
    "Your Form 16 report": "आपकी Form 16 रिपोर्ट",
    "Anything else: held a year or less, property, gold, bonds, crypto, or long-term share gains over ₹1.25 lakh": "कुछ और: एक साल या कम रखा, संपत्ति, सोना, बॉन्ड, क्रिप्टो, या ₹1.25 lakh से ज़्यादा का शेयरों का दीर्घकालिक लाभ",
    "Only listed shares or equity funds held over a year, with long-term gains of ₹1.25 lakh or less": "सिर्फ़ एक साल से ज़्यादा रखे सूचीबद्ध शेयर या इक्विटी फ़ंड, ₹1.25 lakh या कम दीर्घकालिक लाभ के साथ",
}

P = [
]

# ---- what static/t/doc-form16.js and TB.doc.parseForm16 (static/t/doc-parse.js) write
_Q = r"(\d[\d,]*)"  # a figure without ₹ (the parser's notes)
E.update({
    "Keep these figures": "ये आँकड़े रखें", "Kept in this browser": "इस ब्राउज़र में रखा गया",
    "Loaded the figures you kept in this browser.": "इस ब्राउज़र में रखे आपके आँकड़े लाए गए।",
    "Deleted the figures kept in this browser.": "इस ब्राउज़र में रखे आँकड़े मिटा दिए गए।",
    "ITR-3 or ITR-4": "ITR-3 या ITR-4", "ITR-1 (Sahaj)": "ITR-1 (सहज)",
    "You have business or freelance income. ITR-4 is for the presumptive schemes, ITR-3 for everything else.":
        "आपकी कारोबार या फ़्रीलांस आय है। अनुमानित योजनाओं के लिए ITR-4 है, बाक़ी सब के लिए ITR-3।",
    "ITR-1 is only for residents.": "ITR-1 सिर्फ़ निवासियों के लिए है।",
    "ITR-1 takes up to two house properties, and two only in the newer forms: check the form you open.": "ITR-1 में दो मकान संपत्तियाँ तक आती हैं, और दो सिर्फ़ नए फ़ॉर्म में: जो फ़ॉर्म खोलें उसमें जाँचें।",
    "ITR-1 can’t be used with a foreign asset or foreign income.": "विदेशी संपत्ति या विदेशी आय के साथ ITR-1 नहीं भर सकते।",
    "ITR-1 can’t be used by a company director or someone holding unlisted shares.": "कंपनी डायरेक्टर या असूचीबद्ध शेयर रखने वाले ITR-1 नहीं भर सकते।",
    "ITR-1 can’t carry forward a loss.": "ITR-1 में घाटा आगे नहीं जाता।",
    "ITR-1 allows farm income up to ₹5,000 only.": "ITR-1 में खेती की आय सिर्फ़ ₹5,000 तक चलती है।",
    "ITR-1 is for total income up to ₹50 lakh.": "ITR-1 कुल ₹50 lakh तक की आय के लिए है।",
    "Choose your PDF above, or type the figures from your form.": "ऊपर अपना PDF चुनें, या अपने फ़ॉर्म से आँकड़े लिखें।",
    "We could not read your gross salary (the total of Part B, section 17). Type it in the gross salary box and the result will follow. Without it the tax and refund would be wrong.":
        "हम आपका कुल वेतन (Part B, section 17 का जोड़) नहीं पढ़ पाए। इसे कुल वेतन वाले ख़ाने में लिखें, नतीजा आ जाएगा। इसके बिना कर और रिफ़ंड ग़लत होंगे।",
    "That gross salary is more than ₹100 crore. Check the figure; it may be misread.": "यह कुल वेतन ₹100 crore से ज़्यादा है। आँकड़ा जाँचें; शायद ग़लत पढ़ा गया हो।",
    "Nothing to pay and nothing to claim": "न कुछ चुकाना, न कुछ वापस लेना",
    "Filing late leaves only the new regime.": "देर से भरने पर सिर्फ़ नई व्यवस्था बचती है।",
    "Depends on your bills": "आपके बिलों पर निर्भर", "Health insurance, family": "स्वास्थ्य बीमा, परिवार", "Health insurance, parents": "स्वास्थ्य बीमा, माता-पिता",
    "Home-loan interest": "होम लोन ब्याज", "HRA, if you pay rent": "HRA, अगर आप किराया देते हैं", "Depends on your rent": "आपके किराये पर निर्भर",
    "Education-loan interest": "शिक्षा ऋण ब्याज", "All of the interest": "पूरा ब्याज", "Donations (80G)": "दान (80G)", "Half or all of the gift": "दान का आधा या पूरा",
    "Employer’s NPS": "नियोक्ता का NPS", "Ask HR": "HR से पूछें", "80C (PPF, ELSS, fees)": "80C (PPF, ELSS, फ़ीस)",
    "Check it with the ITR form finder": "ITR फ़ॉर्म खोजने वाले पन्ने पर जाँचें", "documents checklist": "काग़ज़ों की सूची",
    "how to claim a TDS refund": "TDS रिफ़ंड कैसे लें", "TDS reconciliation": "TDS मिलान", "Choose the cheaper regime": "सस्ती व्यवस्था चुनें",
    "Before you file": "रिटर्न से पहले", "Tax rounded to the nearest ₹10": "नज़दीकी ₹10 तक पूर्णांकित कर", "Less tax deducted or paid": "घटाएँ: कटा या चुकाया कर",
    "Refund": "रिफ़ंड", "Tax still to pay": "अभी चुकाना बाक़ी कर", "Tax deducted or paid": "कटा या चुकाया कर", "To pay or claim": "चुकाना या वापस लेना",
    "Still to pay": "चुकाना बाक़ी", "Nil": "शून्य", "Taxable income": "कर योग्य आय",
    "Old regime (not open if you file late)": "पुरानी व्यवस्था (देर से भरने पर नहीं मिलती)", "Old regime": "पुरानी व्यवस्था", "New regime": "नई व्यवस्था",
    "Have": "है", "Room": "गुंजाइश", "Saves up to": "बचत, अधिकतम",
    "Tax is rounded to the nearest ₹10, as section 288B requires for the tax in the return (the other calculators on this site show it to the rupee), and includes the 4% cess. It leaves out capital gains and business income.":
        "रिटर्न के कर के लिए section 288B के अनुसार कर नज़दीकी ₹10 तक पूर्णांकित है (इस साइट के बाक़ी कैलकुलेटर इसे रुपये तक दिखाते हैं), और इसमें 4% सेस शामिल है। इसमें पूँजीगत लाभ और कारोबार की आय नहीं है।",
    "Deductions in the table help only in the old regime, and the saving is the most each could bring at your income.":
        "तालिका की कटौतियाँ सिर्फ़ पुरानी व्यवस्था में काम आती हैं, और बचत वह अधिकतम है जो हर एक आपकी आय पर दिला सकती है।",
    "Read your Form 16 in your browser, with nothing uploaded, and see your tax in both regimes.": "अपना Form 16 ब्राउज़र में पढ़ें, कुछ अपलोड किए बिना, और दोनों व्यवस्थाओं में अपना कर देखें।",
    "Refund (minus) or to pay": "रिफ़ंड (माइनस) या चुकाना", "Read": "पढ़ा गया", "Check": "जाँचें", "Not found": "नहीं मिला",
    "Look over every figure below and change any that is wrong.": "नीचे हर आँकड़ा देखें और जो ग़लत हो उसे बदलें।",
    "<b>No Form 16 figures found in this text.</b> It may not be a Form 16 or Form 130, or the columns may have scrambled. Type the figures from your form below.":
        "<b>इस टेक्स्ट में Form 16 के आँकड़े नहीं मिले।</b> शायद यह Form 16 या Form 130 नहीं है, या कॉलम गड़बड़ा गए हैं। नीचे अपने फ़ॉर्म से आँकड़े लिखें।",
    "<b>This PDF has no text to read.</b> It looks like a scan or a photo, and reading pictures of text isn’t possible here without sending the file to a service, which this page never does. Type the figures from your form below, or ask your employer for the digital Form 16.":
        "<b>इस PDF में पढ़ने लायक टेक्स्ट नहीं है।</b> यह स्कैन या फ़ोटो लगता है, और टेक्स्ट की तस्वीरें फ़ाइल को किसी सेवा पर भेजे बिना यहाँ नहीं पढ़ी जा सकतीं, जो यह पन्ना कभी नहीं करता। नीचे अपने फ़ॉर्म से आँकड़े लिखें, या नियोक्ता से डिजिटल Form 16 माँगें।",
    "<b>That password didn’t open it.</b> Try again.": "<b>उस पासवर्ड से नहीं खुला।</b> फिर कोशिश करें।",
    "<b>This PDF is password-protected.</b> Enter its password. It is used only here, on this device.": "<b>यह PDF पासवर्ड से सुरक्षित है।</b> इसका पासवर्ड लिखें। यह सिर्फ़ यहीं, इस डिवाइस पर इस्तेमाल होता है।",
    "<b>This doesn’t look like a PDF we can open.</b> Choose the PDF file of your Form 16 or Form 130, or paste its text below.":
        "<b>यह ऐसा PDF नहीं लगता जिसे हम खोल सकें।</b> अपने Form 16 या Form 130 की PDF फ़ाइल चुनें, या नीचे उसका टेक्स्ट चिपकाएँ।",
    "<b>The PDF reader didn’t load.</b> Check your connection and try again, or paste the text of the form below.": "<b>PDF रीडर लोड नहीं हुआ।</b> अपना कनेक्शन जाँचें और फिर कोशिश करें, या नीचे फ़ॉर्म का टेक्स्ट चिपकाएँ।",
    "<b>Couldn’t read this PDF.</b> Paste its text below, or type the figures.": "<b>यह PDF नहीं पढ़ा जा सका।</b> नीचे उसका टेक्स्ट चिपकाएँ, या आँकड़े लिखें।",
    "<b>That isn’t a PDF.</b> Choose the PDF file of your Form 16 or Form 130.": "<b>यह PDF नहीं है।</b> अपने Form 16 या Form 130 की PDF फ़ाइल चुनें।",
    "<b>Couldn’t open that file.</b>": "<b>वह फ़ाइल नहीं खुली।</b>",
    "Paste the text of your form first.": "पहले अपने फ़ॉर्म का टेक्स्ट चिपकाएँ।",
    "Worked out as the total less the rows read above.": "कुल में से ऊपर पढ़ी पंक्तियाँ घटाकर निकाला गया।",
    "Worked out as gross salary less line 3 of the form.": "कुल वेतन में से फ़ॉर्म की लाइन 3 घटाकर निकाला गया।",
    "The form shows less tax deposited than deducted.": "फ़ॉर्म में जमा कर काटे गए कर से कम दिखता है।",
    "Gross salary less exempt allowances doesn’t equal line 3 of the form. Check those figures.": "कुल वेतन में से छूट वाले भत्ते घटाकर फ़ॉर्म की लाइन 3 के बराबर नहीं आता। वे आँकड़े जाँचें।",
    "Salary less the section 16 deductions doesn’t equal ‘Income chargeable under the head Salaries’. Check them.": "वेतन में से section 16 की कटौतियाँ घटाकर ‘वेतन शीर्ष में कर योग्य आय’ के बराबर नहीं आता। इन्हें जाँचें।",
    "The standard deduction and professional tax don’t add up to the form’s total deductions under section 16 (an entertainment allowance would explain it). Check them.":
        "मानक कटौती और व्यवसाय कर मिलाकर फ़ॉर्म की section 16 की कुल कटौतियों के बराबर नहीं आते (मनोरंजन भत्ता इसकी वजह हो सकता है)। इन्हें जाँचें।",
    "Return form:": "रिटर्न फ़ॉर्म:",
    "Salary, house property (two houses are taken in the newer forms: check the form you open) and interest or dividends, with total income up to ₹50 lakh, a resident, and none of the other things you ticked, fit ITR-1.":
        "वेतन, मकान संपत्ति (नए फ़ॉर्म में दो घर आते हैं: जो फ़ॉर्म खोलें उसमें जाँचें) और ब्याज या डिविडेंड, कुल ₹50 lakh तक की आय, निवासी, और आपकी टिक की कोई और बात नहीं: ये ITR-1 में आते हैं।",
})
P += [
    (r"^Your refund: <em>" + A + r"</em>$", "आपका रिफ़ंड: <em>$1</em>"), (r"^Your refund: " + A + r"$", "आपका रिफ़ंड: $1"),
    (r"^Tax still to pay: <em>" + A + r"</em>$", "अभी चुकाना बाक़ी कर: <em>$1</em>"), (r"^Tax still to pay: " + A + r"$", "अभी चुकाना बाक़ी कर: $1"),
    (r"^In the (new|old) regime your tax on these figures is " + A + r", and " + A + r" has been deducted or paid\. ?(.*)$",
     "$1 व्यवस्था में इन आँकड़ों पर आपका कर $2 है, और $3 कट चुका या चुकाया जा चुका है। $4"),
    (r"^The (new|old) regime would cost " + A + r" more\.$", "$1 व्यवस्था में $2 ज़्यादा लगेंगे।"),
    (r"^The (new|old) regime would cost " + A + r" more\. Filing late leaves only the new regime\.$", "$1 व्यवस्था में $2 ज़्यादा लगेंगे। देर से भरने पर सिर्फ़ नई व्यवस्था बचती है।"),
    (r"^Capital gains: ITR-1 takes only long-term gains on listed shares and equity funds up to " + RS + r", and no short-term gains\.$",
     "पूँजीगत लाभ: ITR-1 में सिर्फ़ $1 तक सूचीबद्ध शेयरों और इक्विटी फ़ंड का दीर्घकालिक लाभ आता है, अल्पकालिक लाभ बिल्कुल नहीं।"),
    (r"^Salary, house property \(two houses are taken in the newer forms: check the form you open\) and interest or dividends, with total income up to " + RS
     + r", a resident, and none of the other things you ticked, fit ITR-1\. ITR-1 also takes long-term gains on listed shares and equity funds of up to " + RS + r"\.$",
     "वेतन, मकान संपत्ति (नए फ़ॉर्म में दो घर आते हैं: जो फ़ॉर्म खोलें उसमें जाँचें) और ब्याज या डिविडेंड, कुल $1 तक की आय, निवासी, और आपकी टिक की कोई और बात नहीं: ये ITR-1 में आते हैं। ITR-1 में $2 तक सूचीबद्ध शेयरों और इक्विटी फ़ंड का दीर्घकालिक लाभ भी आता है।"),
    (r"^A figure is negative \((.+)\)\. Exemptions, TDS and salary figures on a Form 16 are not negative; check what was read or typed\.$",
     "एक आँकड़ा ऋण (माइनस) में है ($1)। Form 16 पर छूट, TDS और वेतन के आँकड़े ऋण में नहीं होते; जो पढ़ा या लिखा गया उसे जाँचें।"),
    (r"^<b>Check your figures\.</b> From the figures above your taxable income in the (old|new) regime comes to " + A + r", but the form says " + A + r"\. A figure may have been misread, or the form used a different rule\.$",
     "<b>अपने आँकड़े जाँचें।</b> ऊपर के आँकड़ों से $1 व्यवस्था में आपकी कर योग्य आय $2 आती है, पर फ़ॉर्म $3 कहता है। शायद कोई आँकड़ा ग़लत पढ़ा गया, या फ़ॉर्म ने कोई और नियम लगाया।"),
    (r"^<b>The form’s tax differs from the slab tax\.</b> On a taxable income of " + A + r" the slabs give " + A + r", and the form shows " + A + r" before cess\. Check the figure, or your age\.$",
     "<b>फ़ॉर्म का कर स्लैब वाले कर से अलग है।</b> $1 की कर योग्य आय पर स्लैब से $2 आता है, और फ़ॉर्म सेस से पहले $3 दिखाता है। आँकड़ा जाँचें, या अपनी उम्र।"),
    (r"^Your own NPS above " + A + r": " + A + r" counts under 80CCD\(1B\) and " + A + r" under 80CCD\(1\), inside the " + RS
     + r" 80C limit \(taken as up to 10% of basic pay, with basic assumed to be half your 17\(1\) salary\): " + A + r" of it fits alongside your 80C of " + A + r"\.$",
     "$1 से ऊपर आपका अपना NPS: $2 80CCD(1B) में और $3 80CCD(1) में गिना जाता है, $4 की 80C सीमा के भीतर (मूल वेतन के 10% तक माना गया, मूल वेतन को 17(1) वेतन का आधा मानकर): इसमें से $5 आपके $6 के 80C के साथ आ जाता है।"),
    (r"^The net tax payable on your form is " + A + r"\. We get " + A + r" in the regime it used, as we add other income you entered and don’t apply rounding in the same way\. Small differences are normal\.$",
     "आपके फ़ॉर्म पर देय शुद्ध कर $1 है। उसकी व्यवस्था में हमें $2 मिलता है, क्योंकि हम आपकी डाली अन्य आय जोड़ते हैं और पूर्णांकन उसी तरह नहीं करते। छोटा अंतर सामान्य है।"),
    (r"^NPS, extra " + A + r"$", "NPS, अतिरिक्त $1"),
    (r"^The old regime would match the new one only if your deductions rose by about " + A + r", to " + A + r" in all\.$",
     "पुरानी व्यवस्था नई के बराबर तभी होगी जब आपकी कटौतियाँ लगभग $1 बढ़कर कुल $2 हो जाएँ।"),
    (r"^From your form: (.+)\.$", "आपके फ़ॉर्म से: $1।"),
    (r"^employer TAN ([A-Z0-9]+), period (.+), tax year (\d{4}-\d{2})$", "नियोक्ता TAN $1, अवधि $2, कर वर्ष $3"),
    (r"^employer TAN ([A-Z0-9]+), tax year (\d{4}-\d{2})$", "नियोक्ता TAN $1, कर वर्ष $2"),
    (r"^period (.+), tax year (\d{4}-\d{2})$", "अवधि $1, कर वर्ष $2"),
    (r"^tax year (\d{4}-\d{2})$", "कर वर्ष $1"),
    (r"^Return form: (.+)$", "रिटर्न फ़ॉर्म: $1"),
    (r"^(.+) " + LNK + r"Check it with the ITR form finder(</a>)\.$", "$1 $2ITR फ़ॉर्म खोजने वाले पन्ने पर जाँचें$3।"),
    (r"^Match the " + A + r" of TDS with Form 26AS and the AIS: " + LNK + r"TDS reconciliation(</a>)\.$", "$1 TDS को Form 26AS और AIS से मिलाएँ: $2TDS मिलान$3।"),
    (r"^Collect your proofs: " + LNK + r"documents checklist(</a>)\.$", "अपने सबूत जुटाएँ: $1काग़ज़ों की सूची$2।"),
    (r"^To get the refund, validate your bank account on the e-filing portal: " + LNK + r"how to claim a TDS refund(</a>)\.$",
     "रिफ़ंड पाने के लिए ई-फ़ाइलिंग पोर्टल पर अपना बैंक खाता सत्यापित करें: $1TDS रिफ़ंड कैसे लें$2।"),
    (r"^Pay the tax before you file, so interest doesn’t build up: " + LNK + r"(.+)(</a>)\.$", "रिटर्न से पहले कर चुका दें, ताकि ब्याज न बढ़े: $1$2$3।"),
    (r"^The choice of regime is yours each year if you have no business income: " + LNK + r"(.+)(</a>)\.$",
     "कारोबार की आय न हो तो व्यवस्था का चुनाव हर साल आपका है: $1$2$3।"),
    (r"^Match the " + A + r" of TDS with Form 26AS and the AIS:$", "$1 TDS को Form 26AS और AIS से मिलाएँ:"),
    (r"^<b>Read (\d+) figures</b> from (.+?) \(Form (16|130)\)\. (.*)$", "<b>$2 से $1 आँकड़े पढ़े गए</b> (Form $3)। $4"),
    (r"^<b>Read (\d+) figures</b> from (.+?)\. (.*)$", "<b>$2 से $1 आँकड़े पढ़े गए</b>। $3"),
    (r"^<b>(\d+) to check</b>: they are tagged\. (.*)$", "<b>$1 जाँचने हैं</b>: उन पर टैग लगा है। $2"),
    (r"^Look over every figure below and change any that is wrong\. This looks like a Form 130\. We haven’t checked its printed layout, so check each figure carefully\.(.*)$",
     "नीचे हर आँकड़ा देखें और जो ग़लत हो उसे बदलें। यह Form 130 लगता है। हमने इसका छपा लेआउट नहीं जाँचा, इसलिए हर आँकड़ा ध्यान से जाँचें।$1"),
    (r"^Look over every figure below and change any that is wrong\.(<br>.*)$", "नीचे हर आँकड़ा देखें और जो ग़लत हो उसे बदलें।$1"),
    (r"^Reading (.+) on this device…$", "इस डिवाइस पर $1 पढ़ा जा रहा है…"),
    (r"^Salary income plus other income less deductions comes to " + _Q + r", not the taxable income on the form\. Check these figures\.$",
     "वेतन की आय और अन्य आय में से कटौतियाँ घटाकर $1 आता है, फ़ॉर्म की कर योग्य आय नहीं। ये आँकड़े जाँचें।"),
    (r"^The deductions read add up to " + _Q + r", but the form’s total is " + _Q + r"\. A row may be missing\.$",
     "पढ़ी गई कटौतियों का जोड़ $1 है, पर फ़ॉर्म का कुल $2 है। शायद कोई पंक्ति छूट गई।"),
]
W.update({"new": "नई", "old": "पुरानी", "a made-up Form 16": "काल्पनिक Form 16", "the text you pasted": "आपके चिपकाए टेक्स्ट"})

# The reasons for the return form come joined in one paragraph: one sentence at a time.
_W16 = ("(ITR-1 is only for residents\\.|ITR-1 takes up to two house properties, and two only in the newer forms: check the form you open\\."
        "|ITR-1 can’t be used with a foreign asset or foreign income\\.|ITR-1 can’t be used by a company director or someone holding unlisted shares\\."
        "|ITR-1 can’t carry forward a loss\\.|ITR-1 allows farm income up to ₹5,000 only\\.|ITR-1 is for total income up to ₹50 lakh\\."
        "|Capital gains: ITR-1 takes only long-term gains on listed shares and equity funds up to ₹[\\d.]+ lakh, and no short-term gains\\.)")
P[0:0] = [
    (r"^" + _W16 + r" (.+)$", "$1 $2"),
    (r"^Pay the tax before you file, so interest doesn’t build up: ([^<>]+)\.$", "रिटर्न से पहले कर चुका दें, ताकि ब्याज न बढ़े: $1।"),
]
P[0:0] = [(r"^" + LNK + r"Check it with the ITR form finder(</a>)\.$", "$1ITR फ़ॉर्म खोजने वाले पन्ने पर जाँचें$2।")]
E["pay-self-assessment-tax-before-filing"] = "बकाया कर रिटर्न से पहले चुकाएँ"  # the English page shows this link with its slug as the text
P[0:0] = [(r"^(<b>Check your figures\.</b> .+?)<br>(<b>The form’s tax differs from the slab tax\.</b> .+)$", "$1<br>$2")]
