"""Hindi page hi/tax-notice-risk-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/notice_risk.py (the form), static/t/nr-check.js. Amounts and limits come through the
patterns (A, RS, RATE), never typed here."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE, RS

PAGE = dict(
    name="कर नोटिस का जोखिम जाँचें",
    title=f"कर नोटिस का जोखिम: रिटर्न भरने से पहले जाँच, हिन्दी में | {C.SITE_NAME}",
    desc="रिटर्न भरने से पहले देखें कि उसके कौन से हिस्से अक्सर अपने आप नोटिस बुलाते हैं, ज़्यादा, मध्यम या कम के क्रम में, हर एक के उपाय के साथ।",
    blurb="रिटर्न भरने से पहले: कौन सी बातें अक्सर अपने आप नोटिस लाती हैं, ज़्यादा, मध्यम या कम, हर एक का उपाय।",
    h1="कर नोटिस का जोखिम जाँचें",
    lede="जो आप रिटर्न में भरने वाले हैं वह डालें, और हो सके तो वह भी जो आपके AIS और Form 26AS में दिखता है। आपको लागू होने वाली आम वजहें "
         "(triggers) क्रम से मिलेंगी, कारण और अगले क़दम के साथ। यह नोटिस आने की भविष्यवाणी नहीं करता।",
    small="यह सिर्फ़ वही जाँचता है जो आप डालते हैं, पन्ने पर बताए मोटे नियमों से। यह आपका AIS नहीं पढ़ता। हर आँकड़ा ई-फ़ाइलिंग पोर्टल पर "
          "जाँचें, और नोटिस आए तो चार्टर्ड अकाउंटेंट से मिलें। " + SHORT,
    secs=[("इसे कैसे पढ़ें", [
        "हर पंक्ति एक आम वजह है, भविष्यवाणी नहीं। “ज़्यादा” का मतलब है कि कोई नियम या रिकॉर्ड ग़लत दिशा में इशारा करता है; भरने से पहले इसे ठीक करना "
        "बाद में नोटिस का जवाब देने से सस्ता है।",
        "<b>ज़्यादा:</b> कोई नियम साफ़ तौर पर पूरा नहीं होता, या विभाग के अपने रिकॉर्ड से फ़र्क़ बड़ा है। ऐसे ही भरा तो बदलाव या नोटिस की संभावना है।",
        "<b>मध्यम:</b> ऐसा फ़र्क़ या ढर्रा जिसे विभाग की जाँच अक्सर पकड़ती है। ठीक करना या सबूत रखना ठीक रहेगा।",
        "<b>कम:</b> एक याद दिलाना। अकेले यह शायद ही नोटिस लाता है।"]),
          ("भरने से पहले क्या करें", [
        "<b>अपना AIS और Form 26AS डाउनलोड करें।</b> हर मद और अपना TDS मिलाएँ।",
        "<b>जो हो सके, स्रोत पर ठीक करवाएँ।</b> काटने वाले से ग़लत प्रविष्टि सुधरवाएँ; AIS की ग़लत प्रविष्टि पर फ़ीडबैक दें।",
        "<b>रिटर्न भरने से पहले की जाँच-सूची चलाएँ।</b> फिर रिटर्न भरें, और 143(1) की सूचना आने पर उसे जाँचें।"]),
          ("इस पन्ने के नियम", [
        "<b>AIS से ₹1,000 और 1% से ज़्यादा कम आय।</b> यह इस पन्ने की अपनी सीमा है। उस मद में कुछ न दिखाएँ, या फ़र्क़ ₹10,000 और 10% या ज़्यादा "
        "हो, तो ज़्यादा। <i>हमारा मोटा नियम।</i>",
        "<b>Form 26AS से ज़्यादा TDS का दावा।</b> क्रेडिट उसी कर का मिलता है जो आपके PAN पर दिखता है। फ़र्क़ ₹1,000 या ज़्यादा हो तो ज़्यादा। "
        "<i>हमारा मोटा नियम।</i>",
        "<b>किराया साल में ₹1 लाख से ज़्यादा हो तो मकान-मालिक का PAN।</b> HRA घोषणा (Form 124, पहले 12BB) और नियम 279 का हिस्सा।",
        "<b>₹2,000 से ज़्यादा नक़द दान पर 80G की कटौती नहीं।</b> धारा 80G (अब 133)।",
        "<b>रिटर्न में Form 16 से ज़्यादा कटौतियाँ।</b> सिर्फ़ रिटर्न में किए दावे का पूछे जाने पर सबूत चाहिए। <i>हमारा मोटा नियम।</i>",
        "<b>बड़ा रिफंड: ₹50,000 और आपके TDS का आधा (ज़्यादा: ₹1 लाख और 80%)।</b> बड़े रिफंड को ज़्यादा ध्यान से देखा जाता है। "
        "<i>हमारा मोटा नियम।</i>",
        "<b>बड़े लेन-देन: हर एक ₹10 लाख (संपत्ति के लिए ₹45 लाख)।</b> इन सीमाओं पर बैंक, रजिस्ट्रार और कार्ड कंपनियाँ विभाग को बताते हैं "
        "(आयकर नियम, 2026 का नियम 237)। ये मिलकर आपकी बताई आय से ज़्यादा हों तो ज़्यादा।",
        "<b>कारोबार की आय वाले को पुरानी व्यवस्था समय पर भरे रिटर्न में चुननी होती है।</b> पुराने नियमों में यह Form 10-IEA था; आयकर नियम, 2026 "
        "(नियम 136) में यह विकल्प रिटर्न में ही दिया जाता है।"]),
          ("सवाल", [
        "<b>“ज़्यादा” वाली पंक्ति का मतलब नोटिस आएगा?</b> नहीं। इसका मतलब है कि ऐसे ही भरा तो आम जाँच इसे पकड़ लेगी। कई लोगों से “ज़्यादा” "
        "पंक्ति के बावजूद कभी संपर्क नहीं होता, और कुछ से बिना किसी पंक्ति के भी होता है।",
        "<b>क्या मेरा डेटा कहीं भेजा जाता है?</b> नहीं। हिसाब आपके ब्राउज़र में चलता है; कुछ अपलोड नहीं होता।"])])

_HEAD = r"(Salary|Interest|Dividends|Rent|Capital gains|Business receipts)"
_HEADL = r"(salary|interest|dividends|rent|capital gains|business receipts)"
_TX = r"(cash deposits|property|foreign travel or remittance|credit-card spend|share and fund purchases)"

W = {
    "Salary": "वेतन", "Interest": "ब्याज", "Dividends": "लाभांश", "Rent": "किराया", "Capital gains": "पूँजीगत लाभ",
    "Business receipts": "कारोबार की प्राप्तियाँ",
    "salary": "वेतन", "interest": "ब्याज", "dividends": "लाभांश", "rent": "किराया", "capital gains": "पूँजीगत लाभ",
    "business receipts": "कारोबार की प्राप्तियाँ",
    "cash deposits": "नक़द जमा", "property": "संपत्ति", "foreign travel or remittance": "विदेश यात्रा या विदेश भेजा पैसा",
    "credit-card spend": "क्रेडिट कार्ड ख़र्च", "share and fund purchases": "शेयर और फ़ंड ख़रीद",
}

E = {
    # the form (tools/notice_risk.py)
    "Likely triggers": "संभावित वजहें (triggers)", "Income you plan to report": "जो आय आप रिटर्न में दिखाएँगे",
    "Type the figures as they will appear in your return. Leave blank what you have none of.":
        "आँकड़े वैसे डालें जैसे रिटर्न में आएँगे। जो आपके पास नहीं, उसे खाली छोड़ें।",
    "Gross, a year": "कुल, साल भर का", "Savings, FD, post office": "बचत खाता, FD, डाकघर", "Rent received": "मिला किराया",
    "Before the 30% deduction": "30% कटौती से पहले", "Shares, funds, property, crypto": "शेयर, फ़ंड, संपत्ति, क्रिप्टो",
    "Business or profession": "कारोबार या पेशा", "Gross receipts or turnover": "कुल प्राप्तियाँ या टर्नओवर",
    "Income shown in your AIS and Form 26AS": "आपके AIS और Form 26AS में दिखी आय",
    "Download it from the e-filing portal. Blank means you haven’t looked yet.": "इसे ई-फ़ाइलिंग पोर्टल से डाउनलोड करें। खाली का मतलब है आपने अभी देखा नहीं।",
    "Capital gains": "पूँजीगत लाभ", "Capital gains (sale value or gain as listed)": "पूँजीगत लाभ (बिक्री मूल्य या लाभ, जैसा लिखा है)", "Business receipts": "कारोबार की प्राप्तियाँ",
    "Tax deducted and refund": "कटा कर और रिफंड", "TDS you will claim": "जिस TDS का आप दावा करेंगे", "From your own records": "आपके अपने रिकॉर्ड से",
    "TDS shown in Form 26AS": "Form 26AS में दिखा TDS", "Blank if you haven’t checked": "नहीं देखा तो खाली छोड़ें",
    "Refund you expect": "जितने रिफंड की उम्मीद है", "Deductions you will claim": "जिन कटौतियों का आप दावा करेंगे",
    "Regime you will file in": "जिस व्यवस्था में रिटर्न भरेंगे", "80C (now 123)": "80C (अब 123)",
    "PPF, ELSS, life insurance, EPF": "PPF, ELSS, जीवन बीमा, EPF", "80D (now 126)": "80D (अब 126)", "Health insurance": "स्वास्थ्य बीमा",
    "Home loan interest": "होम लोन का ब्याज", "80G donations (now 133)": "80G दान (अब 133)", "80E education loan interest": "80E शिक्षा ऋण का ब्याज",
    "Now section 129": "अब धारा 129", "Other deductions": "अन्य कटौतियाँ",
    "NPS extra, 80TTA, and the rest (now sections 124 to 154)": "अतिरिक्त NPS, 80TTA वग़ैरह (अब धाराएँ 124 से 154)",
    "HRA exemption": "HRA छूट", "Rent you paid in the year": "साल में आपने जो किराया दिया",
    "Total deductions shown in Form 16": "Form 16 में दिखी कुल कटौतियाँ",
    "Blank if you have no Form 16 (called Form 130 from tax year 2026-27)": "Form 16 नहीं है तो खाली छोड़ें (कर वर्ष 2026-27 से इसे Form 130 कहते हैं)",
    "I hold proof for every claim above what Form 16 shows": "Form 16 से ऊपर के हर दावे का सबूत मेरे पास है",
    "Receipts, certificates, statements": "रसीदें, प्रमाणपत्र, स्टेटमेंट", "I have my landlord’s PAN": "मेरे पास मकान-मालिक का PAN है",
    "Some donation was paid in cash above ₹2,000": "कोई दान ₹2,000 से ज़्यादा नक़द में दिया",
    "I have not checked that every charity is registered for 80G": "मैंने नहीं जाँचा कि हर संस्था 80G के लिए पंजीकृत है",
    "Big transactions during the year": "साल के बड़े लेन-देन",
    "The department receives these from banks, registrars and card companies.": "विभाग को ये बैंकों, रजिस्ट्रारों और कार्ड कंपनियों से मिलते हैं।",
    "Cash deposited in bank accounts": "बैंक खातों में जमा नक़द", "Property bought or sold": "ख़रीदी या बेची संपत्ति",
    "Foreign travel or money sent abroad": "विदेश यात्रा या विदेश भेजा पैसा", "Credit-card spend": "क्रेडिट कार्ड ख़र्च",
    "Shares and mutual funds bought": "ख़रीदे शेयर और म्यूचुअल फ़ंड", "Other facts": "और बातें",
    "I have foreign assets or foreign income": "मेरी विदेशी संपत्ति या विदेशी आय है", "I will fill Schedule FA in my return": "मैं रिटर्न में Schedule FA भरूँगा/भरूँगी",
    "I have business income and chose the old regime in my return, filed on time": "मेरी कारोबार की आय है और मैंने समय पर भरे रिटर्न में पुरानी व्यवस्था चुनी",
    "I will file after the due date": "मैं अंतिम तारीख़ के बाद भरूँगा/भरूँगी",
    "I had a notice or demand in an earlier year that is not closed": "पिछले किसी साल का नोटिस या माँग अभी बंद नहीं हुई",
    "Employers in the year": "साल में नियोक्ता", "Number": "संख्या",
    "The standard deduction or rebate is counted against each employer’s salary separately": "मानक कटौती या छूट (rebate) हर नियोक्ता के वेतन पर अलग से गिनी गई है",
    "Enter your numbers to see the triggers.": "वजहें देखने के लिए अपने आँकड़े डालें।",
    # results (static/t/nr-check.js)
    "Enter your planned income to start.": "शुरू करने के लिए वह आय डालें जो आप दिखाएँगे।",
    "Low": "कम", "Medium": "मध्यम", "High": "ज़्यादा", "Next:": "आगे:",
    "Add it, or give feedback on the AIS entry if it is wrong.": "इसे जोड़ें, या AIS की प्रविष्टि ग़लत हो तो उस पर फ़ीडबैक दें।",
    "Checking AIS": "AIS कैसे जाँचें", "TDS reconciliation": "TDS का मिलान", "Refund estimator": "रिफंड का अनुमान",
    "Schedule FA helper": "Schedule FA सहायक", "late filing fee": "देर से रिटर्न की फ़ीस", "updated return": "अपडेटेड रिटर्न",
    "Replying to a notice": "नोटिस का जवाब देना", "Two employers calculator": "दो नियोक्ता कैलकुलेटर",
    "TDS claimed above Form 26AS": "Form 26AS से ज़्यादा TDS का दावा",
    "Ask the deductor to file a correction, or claim only what shows.": "काटने वाले से सुधार भरवाएँ, या सिर्फ़ उतने का दावा करें जितना दिखता है।",
    "Old-regime claims in the new regime": "नई व्यवस्था में पुरानी व्यवस्था के दावे",
    "Switch to the old regime if it is cheaper, or drop the claims.": "पुरानी व्यवस्था सस्ती हो तो उस पर जाएँ, या ये दावे हटा दें।",
    "Deductions above Form 16, with proof": "Form 16 से ज़्यादा कटौतियाँ, सबूत के साथ",
    "Keep receipts and certificates for several years.": "रसीदें और प्रमाणपत्र कई साल तक रखें।",
    "Deductions above Form 16 with no proof": "Form 16 से ज़्यादा कटौतियाँ, बिना सबूत",
    "Collect the receipts, or claim only what you can prove.": "रसीदें जुटाएँ, या सिर्फ़ उतना दावा करें जितना साबित कर सकें।",
    "HRA with rent over ₹1 lakh and no landlord PAN": "₹1 लाख से ज़्यादा किराये पर HRA, मकान-मालिक के PAN के बिना",
    "Get the PAN, or a declaration from the landlord if there is none. Check the rule on the HRA page.":
        "PAN लें, या PAN न हो तो मकान-मालिक से घोषणा-पत्र। HRA वाले पन्ने पर नियम देखें।",
    "80G donation paid in cash over ₹2,000": "₹2,000 से ज़्यादा नक़द में दिया 80G दान",
    "A cash gift above ₹2,000 gets no deduction.": "₹2,000 से ज़्यादा नक़द दान पर कोई कटौती नहीं मिलती।",
    "Leave that gift out of the claim.": "उस दान को दावे से हटा दें।",
    "Donations to bodies not checked for 80G": "ऐसी संस्थाओं को दान जिनका 80G नहीं जाँचा",
    "A gift to a body without 80G approval, or one not reported under your PAN, can be disallowed.":
        "बिना 80G मंज़ूरी वाली संस्था को दान, या जो आपके PAN पर दर्ज नहीं हुआ, नामंज़ूर हो सकता है।",
    "Check the charity’s registration and ask for its certificate.": "संस्था का पंजीकरण जाँचें और उसका प्रमाणपत्र माँगें।",
    "80D above the usual limits": "80D आम सीमाओं से ज़्यादा",
    "Claim only the premium you can show, within the limit for each person.": "सिर्फ़ उतने प्रीमियम का दावा करें जो दिखा सकें, हर व्यक्ति की सीमा के भीतर।",
    "HRA or rent looks too high": "HRA या किराया बहुत ज़्यादा लगता है",
    "Check the figures against your rent receipts and payslips. The HRA page shows the three-way limit.":
        "आँकड़ों को किराये की रसीदों और वेतन पर्चियों से मिलाएँ। HRA वाला पन्ना तीनों सीमाएँ दिखाता है।",
    "Refund larger than the TDS claimed": "रिफंड दावा किए TDS से ज़्यादा",
    "Re-check the TDS and any advance tax in Form 26AS and your challans.": "Form 26AS और अपने चालानों में TDS और अग्रिम कर दोबारा जाँचें।",
    "Large refund against TDS": "TDS के मुक़ाबले बड़ा रिफंड", "Be ready to show the claims behind it.": "इसके पीछे के दावे दिखाने के लिए तैयार रहें।",
    "Big transactions": "बड़े लेन-देन",
    "Be ready to say where the money came from (savings, sale, loan, gift).": "बताने के लिए तैयार रहें कि पैसा कहाँ से आया (बचत, बिक्री, क़र्ज़, तोहफ़ा)।",
    "Foreign assets without Schedule FA": "Schedule FA के बिना विदेशी संपत्ति",
    "Foreign assets or income must be disclosed in Schedule FA even when no tax is due. Leaving it out can bring a notice and a penalty.":
        "विदेशी संपत्ति या आय Schedule FA में बतानी होती है, कोई कर न बनता हो तब भी। इसे छोड़ने पर नोटिस और जुर्माना आ सकता है।",
    "Fill it in.": "इसे भरें।",
    "Old regime for business income without choosing it in the return": "कारोबार की आय पर पुरानी व्यवस्था, रिटर्न में चुने बिना",
    "A person with business income is in the new regime unless they chose the old regime in a return filed by the due date (Form 10-IEA under the old rules; under rule 136 of the 2026 Rules the choice is made in the return itself). The old-regime claims can be refused.":
        "कारोबार की आय वाला व्यक्ति नई व्यवस्था में रहता है, जब तक उसने अंतिम तारीख़ तक भरे रिटर्न में पुरानी व्यवस्था न चुनी हो (पुराने नियमों में "
        "Form 10-IEA; 2026 के नियमों के नियम 136 में यह चुनाव रिटर्न में ही होता है)। पुरानी व्यवस्था के दावे नामंज़ूर हो सकते हैं।",
    "Check that your return, filed by the due date, makes the choice. If not, plan on the new regime.":
        "जाँचें कि अंतिम तारीख़ तक भरे आपके रिटर्न में यह चुनाव है। नहीं तो नई व्यवस्था मानकर चलें।",
    "Filing after the due date": "अंतिम तारीख़ के बाद रिटर्न",
    "A late return pays a fee and interest, and some benefits, such as carrying forward a loss, may be lost.":
        "देर से भरे रिटर्न पर फ़ीस और ब्याज लगता है, और घाटा आगे ले जाने जैसे कुछ फ़ायदे छूट सकते हैं।",
    "See": "देखें:", "and the": "और",
    "Earlier notice or demand not closed": "पिछला नोटिस या माँग बंद नहीं",
    "An open demand can be set off against this year’s refund, and the file may be looked at again.":
        "खुली माँग इस साल के रिफंड से समायोजित हो सकती है, और आपकी फ़ाइल फिर से देखी जा सकती है।",
    "Close it first.": "पहले उसे बंद करें।",
    "Two employers: standard deduction or rebate counted twice": "दो नियोक्ता: मानक कटौती या छूट (rebate) दो बार गिनी गई",
    "The standard deduction is allowed once, and the rebate once, on your total income.": "मानक कटौती एक बार मिलती है, और छूट (rebate) भी एक बार, आपकी कुल आय पर।",
    "Combine both salaries first.": "पहले दोनों वेतन जोड़ें।", "Two employers": "दो नियोक्ता",
    "Each employer deducts tax as if it paid you alone, so tax is often short. Add both Form 16s together.":
        "हर नियोक्ता ऐसे कर काटता है जैसे सिर्फ़ वही आपको वेतन देता हो, इसलिए कर अक्सर कम कटता है। दोनों Form 16 जोड़ें।",
    "No common triggers": "कोई आम वजह नहीं", "found in what you entered": "आपके डाले आँकड़ों में मिली",
    "Common triggers for the facts you entered, most serious first. This is a count, not a chance of getting a notice.":
        "आपके डाले तथ्यों पर लागू आम वजहें, सबसे गंभीर पहले। यह गिनती है, नोटिस आने की संभावना नहीं।",
    "That is not a guarantee: the checks cover only what you entered. Compare each figure with your AIS.":
        "यह कोई गारंटी नहीं: जाँच सिर्फ़ उसी की है जो आपने डाला। हर आँकड़ा अपने AIS से मिलाएँ।",
    "Information, not advice. Verify each figure against your AIS and the e-filing portal before you file.":
        "यह जानकारी है, सलाह नहीं। रिटर्न भरने से पहले हर आँकड़ा अपने AIS और ई-फ़ाइलिंग पोर्टल से जाँचें।",
    "Level": "स्तर", "Trigger": "वजह", "Why": "क्यों",
}

P = [
    # tax-notice-risk-checker (static/t/nr-check.js)
    (r"^" + _HEAD + r" lower than AIS$", "$1 AIS से कम"),
    (r"^Your AIS shows " + A + r" of " + _HEADL + r" and you plan to report " + A + r": " + A + r" lower \(" + RATE
     + r"\)\. The department matches the return against the AIS and can adjust the income\.$",
     "आपका AIS $2 के रूप में $1 दिखाता है और आप $3 दिखाने वाले हैं: $4 कम ($5)। विभाग रिटर्न को AIS से मिलाता है और आय बदल सकता है।"),
    (r"^Your AIS shows " + A + r" of interest and you report none\. Banks report interest, so this one is matched automatically\.$",
     "आपका AIS $1 ब्याज दिखाता है और आप कुछ नहीं दिखाते। बैंक ब्याज की जानकारी देते हैं, इसलिए यह अपने आप मिलाया जाता है।"),
    (r"^Your AIS shows " + A + r" of share, fund or property sales and you report no capital gains\. Sales are reported by brokers and registrars\.$",
     "आपका AIS $1 की शेयर, फ़ंड या संपत्ति की बिक्री दिखाता है और आप कोई पूँजीगत लाभ नहीं दिखाते। बिक्री की जानकारी ब्रोकर और रजिस्ट्रार देते हैं।"),
    (r"^You claim " + A + r" but Form 26AS shows " + A + r": " + A + r" more\. Credit is allowed only for tax that shows against your PAN\.$",
     "आप $1 का दावा करते हैं पर Form 26AS $2 दिखाता है: $3 ज़्यादा। क्रेडिट सिर्फ़ उसी कर का मिलता है जो आपके PAN पर दिखता है।"),
    (r"^You entered " + A + r" of deductions or HRA but chose the new regime, which allows almost none of them\. The return will be adjusted\.$",
     "आपने $1 की कटौतियाँ या HRA डाले पर नई व्यवस्था चुनी, जिसमें इनमें से लगभग कुछ नहीं मिलता। रिटर्न में बदलाव किया जाएगा।"),
    (r"^You claim " + A + r" more than Form 16 shows\. That is fine with proof\.$", "आप Form 16 से $1 ज़्यादा का दावा करते हैं। सबूत हो तो यह ठीक है।"),
    (r"^You claim " + A + r" more than Form 16 shows and have no proof ready\. Claims made only in the return are the ones asked about\.$",
     "आप Form 16 से $1 ज़्यादा का दावा करते हैं और सबूत तैयार नहीं। जो दावे सिर्फ़ रिटर्न में किए जाते हैं, उन्हीं के बारे में पूछा जाता है।"),
    (r"^Rent of " + A + r" a year needs the landlord’s PAN\. Without it the HRA claim is easily questioned\.$",
     "साल में $1 के किराये के लिए मकान-मालिक का PAN चाहिए। इसके बिना HRA के दावे पर आसानी से सवाल उठता है।"),
    (r"^80C claimed above " + RS + r"$", "$1 से ज़्यादा 80C का दावा"),
    (r"^You entered " + A + r" under 80C, and the limit is " + RS + r" a year in total\. The extra " + A + r" will not be allowed\.$",
     "आपने 80C में $1 डाले, और कुल सीमा साल में $2 है। ऊपर के $3 नहीं मिलेंगे।"),
    (r"^Claim up to " + RS + r"\. NPS \(80CCD\(1B\)\) and health insurance \(80D\) have their own limits\.$",
     "$1 तक का दावा करें। NPS (80CCD(1B)) और स्वास्थ्य बीमा (80D) की अपनी अलग सीमाएँ हैं।"),
    (r"^You entered " + A + r" under 80D\. The limits are " + A + r" for you and " + A + r" for parents, or " + A
     + r" each where that person is a senior citizen, so more than " + RS + r" is not allowed\.$",
     "आपने 80D में $1 डाले। सीमा आपके लिए $2 और माता-पिता के लिए $3 है, या वरिष्ठ नागरिक हो तो हर एक के लिए $4, इसलिए $5 से ज़्यादा नहीं मिलता।"),
    (r"^You entered " + A + r" under 80D\. The limits are " + A + r" for you and " + A + r" for parents, or " + A
     + r" each where that person is a senior citizen, so this fits only if you or a parent is a senior citizen\. Check with your policy papers\.$",
     "आपने 80D में $1 डाले। सीमा आपके लिए $2 और माता-पिता के लिए $3 है, या वरिष्ठ नागरिक हो तो हर एक के लिए $4, इसलिए यह तभी ठीक है जब आप "
     "या माता-पिता में से कोई वरिष्ठ नागरिक हो। अपनी पॉलिसी के काग़ज़ों से जाँचें।"),
    (r"^You claim " + A + r" of HRA against rent of " + A + r"\. HRA exemption cannot be more than the rent you actually pay, and is limited by your pay\.$",
     "आप $2 के किराये पर $1 HRA का दावा करते हैं। HRA छूट असल में दिए किराये से ज़्यादा नहीं हो सकती, और आपके वेतन से भी सीमित है।"),
    (r"^HRA or rent above your salary of " + A + r" is not possible to justify\.$", "आपके $1 के वेतन से ज़्यादा HRA या किराये को सही ठहराना संभव नहीं।"),
    (r"^Your refund of " + A + r" is more than the " + A + r" of TDS you claim\. A refund cannot exceed the tax you have paid, so check your figures\. It can be right only if you also paid advance or self-assessment tax\.$",
     "आपका $1 का रिफंड आपके दावा किए $2 TDS से ज़्यादा है। रिफंड भरे गए कर से ज़्यादा नहीं हो सकता, इसलिए आँकड़े जाँचें। यह तभी सही हो सकता है "
     "जब आपने अग्रिम या स्व-आकलन कर भी भरा हो।"),
    (r"^Your refund of " + A + r" is " + RATE + r" of the " + A + r" TDS\. Big refunds are looked at more closely before they are paid\.$",
     "आपका $1 का रिफंड $3 TDS का $2 है। बड़े रिफंड को देने से पहले ज़्यादा ध्यान से देखा जाता है।"),
    (r"^Your refund of " + A + r" is large with no TDS claimed\. Big refunds are looked at more closely before they are paid\.$",
     "आपका $1 का रिफंड बड़ा है और कोई TDS दावा नहीं किया। बड़े रिफंड को देने से पहले ज़्यादा ध्यान से देखा जाता है।"),
    (r"^" + _TX + r" " + A + r"$", "$1 $2"),
    (r"^((?:" + _TX[1:-1] + r") ₹[\d,.]+), ([^<]+)$", "$1, $2"),
    (r"^These are reported to the department: ([^<]+)\. Together they are more than the " + A + r" of income and business receipts you plan to report\.$",
     "इनकी जानकारी विभाग को मिलती है: $1। मिलकर ये उस $2 से ज़्यादा हैं जो आप आय और कारोबार की प्राप्तियों के रूप में दिखाने वाले हैं।"),
    (r"^These are reported to the department: ([^<]+)\. Your reported figure of " + A + r" covers them\.$",
     "इनकी जानकारी विभाग को मिलती है: $1। आपका दिखाया $2 का आँकड़ा इन्हें ढक लेता है।"),
    (r"^" + EM + r"(\d+) High, (\d+) Medium, (\d+) Low" + EM2 + r"$", "$1$2 ज़्यादा, $3 मध्यम, $4 कम$5"),
    (r"^" + EM + r"No common triggers" + EM2 + r" found in what you entered$", "आपके डाले आँकड़ों में $1कोई आम वजह नहीं$2 मिली"),
    (r"^Notice risk check: (\d+) High, (\d+) Medium, (\d+) Low\.$", "नोटिस जोखिम जाँच: $1 ज़्यादा, $2 मध्यम, $3 कम।"),
]

# The result's blocks, whole (static/t/nr-check.js html): narrow patterns, so the common catch-all for "<text> ₹<amount>, <rest>"
# never takes a block or the panel holding them.
_LK = r'(<a href="\.\./(?:check-ais-and-form-26as|tds-reconciliation|refund-estimator|schedule-fa-helper|reply-to-a-mismatch-notice|two-employers-tax-calculator|late-filing-fee-calculator|updated-return)/">)'
_BLK = r'<div class="nr-f nr-\d">(?:[^<]|<(?!/div>))*</div>'
P[0:0] = [
    (r'^(' + _BLK + r')(<div class="nr-f nr-\d">[\s\S]*)$', "$1$2"),
    (r'^<div class="nr-f nr-(\d)">((?:[^<]|<(?!/div>))*)</div>$', '<div class="nr-f nr-$1">$2</div>'),
    (r'^<p><span class="nr-l">(Low|Medium|High)</span><b>([^<]*)</b></p><p>([^<]*)</p>$',
     '<p><span class="nr-l">$1</span><b>$2</b></p><p>$3</p>'),
    (r'^<p><span class="nr-l">(Low|Medium|High)</span><b>([^<]*)</b></p><p>([^<]*)</p><p><b>Next:</b> ((?:[^<]|<a [^>]*>[^<]*</a>)*)</p>$',
     '<p><span class="nr-l">$1</span><b>$2</b></p><p>$3</p><p><b>आगे:</b> $4</p>'),
    (r'^([^<:]+?) ' + _LK + r'([^<]*)</a>\.$', "$1 $2$3</a>।"),
    (r'^' + _LK + r'([^<]*)</a>\.$', "$1$2</a>।"),
    (r'^See ' + _LK + r'late filing fee</a> and the ' + _LK + r'updated return</a>\.$',
     "देखें: $1देर से रिटर्न की फ़ीस</a> और $2अपडेटेड रिटर्न</a>।"),
]

# Copy result (the script's text: "Low: <title>" lines).
P += [(r"^(Low|Medium|High): ([^\n<]+)$", "$1: $2")]
