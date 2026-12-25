"""Hindi page hi/professional-tax-planning/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pro_report.py (the form), static/t/pro-report.js with t/pro-common.js, t/doc-parse.js,
t/sd-parse.js, t/sd-ocr.js and t/pro-import.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.hi.calc import pro_salary_restructuring as _R
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="पेशेवर कर योजना: आपकी पूरी रिपोर्ट",
    title=f"पेशेवर कर योजना: आपकी पूरी रिपोर्ट, {Y} | {C.SITE_NAME}",
    desc="वेतनभोगियों के लिए: आपके सारे योजना-क़दमों की एक रिपोर्ट, बचत के रुपयों के क्रम में, कर स्वास्थ्य स्कोर, तीन मुख्य काम और तारीख़ें।",
    blurb="वेतनभोगियों के लिए: सारे योजना-क़दम एक रिपोर्ट में, बचत के क्रम में, कर स्वास्थ्य स्कोर, तीन मुख्य काम, तारीख़ें और कैलेंडर फ़ाइल।",
    h1="पेशेवर कर योजना: आपकी पूरी रिपोर्ट",
    lede="मुफ़्त, वेतनभोगियों के लिए, और निजी: क़दम आपके ब्राउज़र में चलते हैं और कुछ भी अपलोड नहीं होता। क़दम 1 से 7 पूरे करें, फिर यह "
         "पन्ना उन्हें एक रिपोर्ट में जोड़ता है: कर स्वास्थ्य स्कोर, हर काम बचत के रुपयों के क्रम में, उसकी आख़िरी तारीख़, जुटाने वाले "
         "दस्तावेज़ और एक चेकलिस्ट। यह जानकारी है, सलाह नहीं।",
    small="यह जानकारी है, सलाह नहीं, और आयकर विभाग या किसी सरकारी संस्था की ओर से नहीं। रिपोर्ट सिर्फ़ इस ब्राउज़र में क़दमों के सहेजे "
          "नतीजे जोड़ती है; यह ख़ुद कोई कर नहीं निकालती। " + SHORT,
    secs=[("आठ क़दम कैसे जुड़ते हैं", [
        "क़दम 1, वेतन पुनर्गठन: वेतन को कर योग्य और कर-मुक्त हिस्सों के बीच ले जाता है और वे आँकड़े जुटाता है जो बाक़ी क़दम दोबारा इस्तेमाल करते हैं।",
        "क़दम 2, महीने-दर-महीने: कर और उपायों को साल के बचे महीनों में बाँटता है।",
        "क़दम 3, परिवार और 3 साल: जीवनसाथी, माता-पिता और अगले तीन साल देखता है।",
        "क़दम 4, कहाँ निवेश करें: कर बचाने वाले विकल्पों को इस क्रम में रखता है कि हर एक कितना बचाता है और कितना पैसा बंद करता है।",
        "क़दम 5, दूसरी आय: ब्याज, किराया, पूँजीगत लाभ और वेतन के अलावा दूसरी आय।",
        "क़दम 6, जीवन की घटनाएँ: साल में घर बदलना, शादी, बच्चा, नया ऋण या नौकरी बदलना।",
        "क़दम 7, सेवानिवृत्ति: पेंशन की तरफ़: NPS, PF और बाद में आप क्या निकाल सकते हैं।",
        "क़दम 8, आपकी पूरी रिपोर्ट: यह पन्ना। यह सिर्फ़ वही पढ़ता है जो क़दमों ने यहाँ सहेजा, इसलिए जो क़दम आपने नहीं किया वह “अभी नहीं किया” दिखता है।"]),
          ("अपने दस्तावेज़ों से भरें और HR को भेजें", [
        "रिपोर्ट के ऊपर का पैनल प्लानर के खानों के लिए आँकड़े आपकी सहेजी प्रोफ़ाइल, Form 16 PDF या सैलरी स्लिप PDF से सुझा सकता है। हर आँकड़ा "
        "अपना स्रोत और अभी सहेजा मान दिखाता है, और जब तक आप टिक करके Save न दबाएँ, कुछ नहीं सहेजा जाता। फ़ाइलें इसी ब्राउज़र में पढ़ी जाती हैं; कुछ अपलोड नहीं होता।",
        "नीचे “HR को भेजें” एक सादा नोट बनाता है: आपकी व्यवस्था, वेतन ढाँचे की माँगें, धारा के हिसाब से घोषणा की रकमें और सबूत तारीख़ों के साथ, "
        "कॉपी या डाउनलोड करने के लिए। यह कोई सरकारी फ़ॉर्म नहीं है।"]),
          ("आपका डेटा कहाँ रहता है", [
        "आपके आँकड़े और हर क़दम का नतीजा इसी ब्राउज़र के अपने स्टोरेज में रहते हैं (tb-pro, tb-pro-restructure और ऐसे ही नाम)। सर्वर पर कुछ नहीं जाता। "
        "ब्राउज़र का डेटा साफ़ करने से ये हट जाते हैं। फ़ाइल छापने या साझा करने से पहले “निजी विवरण हटाएँ” इस्तेमाल करें।"]),
          ("सवाल", [
        "कोई क़दम “अभी नहीं किया” क्यों दिखाता है? उस क़दम ने इस ब्राउज़र में नतीजा नहीं सहेजा। उसे खोलें, भरें और वापस आएँ।",
        "कुल रकम सिर्फ़ ऊपरी अनुमान क्यों है? हर क़दम अपनी बचत अलग निकालता है, इसलिए दो क़दमों में आया उपाय एक बार गिना जाता है, पर दूसरा दोहराव हो सकता है।",
        "कर स्वास्थ्य स्कोर क्या है? 0 से 100 तक का आँकड़ा कि आपकी योजना कितनी पूरी और समय पर है: तुलना से चुनी व्यवस्था, सीमाओं के मुक़ाबले "
        "इस्तेमाल हुई कटौतियाँ, निभाई गई तारीख़ें, जोखिम वाले क़दम और पूरे हुए क़दम। यह अगली जाँच के लिए गाइड है, आपके कर पर फ़ैसला नहीं।",
        "क्या यह कर सलाह है? नहीं। अपनी पेरोल टीम या चार्टर्ड अकाउंटेंट से पक्का करें।"])])

_D = r"(\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{4})"   # fmtD(): 31 Mar 2027

# The steps' names, and what step 1 (pro-salary-restructuring) saves for this report: its action titles, how and documents.
W = dict(_R.W)
W.update({"Restructure salary": "वेतन पुनर्गठन", "Month by month": "महीने-दर-महीने", "Family and 3 years": "परिवार और 3 साल",
          "Where to invest": "कहाँ निवेश करें", "Other income": "दूसरी आय", "Life events": "जीवन की घटनाएँ", "Retirement": "सेवानिवृत्ति"})

E = dict(_R.E)
E.update({
    # professional-tax-planning: the form (tools/pro_report.py)
    "Printing": "प्रिंट करना", "Remove personal details": "निजी विवरण हटाएँ",
    "Hides your inputs list from this page, the printout and the CSV or Excel file. Action titles and rupee figures stay, and they are worked from your inputs.":
        "आपके आँकड़ों की सूची इस पन्ने, प्रिंट और CSV या Excel फ़ाइल से छिपाता है। क़दमों के नाम और रुपयों के आँकड़े रहते हैं, और वे आपके आँकड़ों से निकले हैं।",
    "Your full professional tax plan": "आपकी पूरी पेशेवर कर योजना",
    # Fill from your documents (static/t/pro-import.js)
    "Fill from your documents": "अपने दस्तावेज़ों से भरें",
    "Offer the planner’s fields from what you already have on this device. Each value shows where it came from and what is saved now; tick the ones you accept. Files are read in this browser and nothing is uploaded. This is information, not advice, and a read figure can be wrong, so check each one.":
        "इस डिवाइस पर जो पहले से है, उससे प्लानर के खाने भरने का सुझाव। हर आँकड़ा बताता है कि वह कहाँ से आया और अभी क्या सहेजा है; जो मानें उन पर टिक करें। फ़ाइलें इसी ब्राउज़र में पढ़ी जाती हैं और कुछ अपलोड नहीं होता। यह जानकारी है, सलाह नहीं, और पढ़ा गया आँकड़ा ग़लत हो सकता है, इसलिए हर एक जाँचें।",
    "Use my saved profile": "मेरी सहेजी प्रोफ़ाइल इस्तेमाल करें", "Form 16 PDF": "Form 16 की PDF", "Payslip or offer letter PDF": "सैलरी स्लिप या ऑफ़र लेटर PDF",
    "Use": "इस्तेमाल", "Field": "खाना", "Source": "स्रोत", "Saved now": "अभी सहेजा", "From the document": "दस्तावेज़ से", "(check)": "(जाँचें)",
    "Save the ticked fields": "टिक किए खाने सहेजें", "Blank": "ख़ाली", "Metro": "मेट्रो", "Other city": "दूसरा शहर",
    "Payslip or offer letter": "सैलरी स्लिप या ऑफ़र लेटर", "Your saved profile": "आपकी सहेजी प्रोफ़ाइल",
    "Cost to company a year": "साल का कॉस्ट टू कंपनी", "Pay a year, before tax": "साल का वेतन, कर से पहले", "Basic with DA, a year": "DA समेत मूल वेतन, साल का",
    "HRA, a year": "HRA, साल का", "LTA, a year": "LTA, साल का", "Food coupons, a year": "फ़ूड कूपन, साल के", "Phone and internet, a year": "फ़ोन और इंटरनेट, साल का",
    "Bonus, a year": "बोनस, साल का", "Gratuity, a year": "ग्रेच्युटी, साल की", "Special allowance, a year": "विशेष भत्ता, साल का", "Your PF, a year": "आपका PF, साल का",
    "City": "शहर", "Age": "उम्र", "Regime": "व्यवस्था", "Home loan interest, a year": "होम लोन का ब्याज, साल का", "Home loan principal, a year": "होम लोन का मूलधन, साल का",
    "Other 80C, a year": "दूसरा 80C, साल का", "Your extra NPS, a year": "आपका अतिरिक्त NPS, साल का", "Health cover: self and family, a year": "स्वास्थ्य बीमा: ख़ुद और परिवार, साल का",
    "Could not open that file.": "वह फ़ाइल खुल नहीं सकी।", "The PDF reader did not load.": "PDF रीडर लोड नहीं हुआ।",
    "This PDF has no text to read (a scan or photo). The Form 16 and payslip pages explain the options; or type the figures into step 1.": "इस PDF में पढ़ने लायक़ टेक्स्ट नहीं है (स्कैन या फ़ोटो)। Form 16 और सैलरी स्लिप वाले पन्ने विकल्प बताते हैं; या आँकड़े क़दम 1 में लिखें।",
    "No Form 16 figures were found in that file.": "उस फ़ाइल में Form 16 के आँकड़े नहीं मिले।", "No pay figures were found in that file.": "उस फ़ाइल में वेतन के आँकड़े नहीं मिले।",
    "That PDF is password protected. Open it, save an unprotected copy, and try again.": "वह PDF पासवर्ड से सुरक्षित है। उसे खोलें, बिना पासवर्ड की कॉपी सहेजें, और फिर कोशिश करें।",
    "Could not read that PDF.": "वह PDF पढ़ी नहीं जा सकी।", "Read your saved profile.": "आपकी सहेजी प्रोफ़ाइल पढ़ी गई।",
    "Your saved profile has nothing to offer yet.": "आपकी सहेजी प्रोफ़ाइल में अभी देने को कुछ नहीं।", "Nothing was ticked, so nothing was saved.": "कुछ टिक नहीं किया, इसलिए कुछ नहीं सहेजा गया।",
    "Your profile’s gross salary is cash pay, so it is offered as pay before tax, not as CTC.": "आपकी प्रोफ़ाइल का कुल वेतन नक़द वेतन है, इसलिए इसे कर से पहले के वेतन के रूप में सुझाया गया है, CTC के रूप में नहीं।",
    "Gross salary on the form for the year it covers (a part-year if you joined or left in it).": "फ़ॉर्म पर उसके साल का कुल वेतन (अगर साल के बीच नौकरी शुरू की या छोड़ी तो साल का हिस्सा)।",
    "Added up from the salary lines of the form.": "फ़ॉर्म की वेतन पंक्तियों को जोड़कर।", "Deduction claimed on the form (80CCD(1B)).": "फ़ॉर्म पर दावा की गई कटौती (80CCD(1B))।",
    "The form shows one health figure; it may include your parents’ premium. Check before you accept.": "फ़ॉर्म में स्वास्थ्य का एक ही आँकड़ा है; इसमें माता-पिता का प्रीमियम भी हो सकता है। मानने से पहले जाँचें।",
    "Form 16: the 80C total includes your PF, and your PF is not known from another source, so other 80C is not offered. Enter it by hand.": "Form 16: 80C के कुल में आपका PF शामिल है, और आपका PF किसी दूसरे स्रोत से पता नहीं, इसलिए दूसरा 80C नहीं सुझाया गया। इसे ख़ुद डालें।",
    "Read from the form; some forms do not state it.": "फ़ॉर्म से पढ़ा; कुछ फ़ॉर्म इसे नहीं बताते।", "CTC on the letter (always a year).": "लेटर पर CTC (हमेशा साल का)।",
    # the report (static/t/pro-report.js)
    "No steps done yet": "अभी कोई क़दम पूरा नहीं", "<em>No steps done yet</em>": "<em>अभी कोई क़दम पूरा नहीं</em>",
    "Start with step 1. Each step saves its result in this browser, and this page joins them.": "क़दम 1 से शुरू करें। हर क़दम अपना नतीजा इसी ब्राउज़र में सहेजता है, और यह पन्ना उन्हें जोड़ता है।",
    "If you do only three things": "अगर सिर्फ़ तीन काम करें", "The three biggest actions not yet ticked, in the regime the total uses. Information, not advice.": "अभी टिक न किए तीन सबसे बड़े क़दम, उस व्यवस्था में जिससे कुल बना है। जानकारी, सलाह नहीं।",
    "Tax health score": "कर स्वास्थ्य स्कोर", "out of 100. A guide to what to look at next, not a verdict on your tax.": "100 में से। आगे क्या देखें इसका गाइड, आपके कर पर फ़ैसला नहीं।",
    "To raise it:": "बढ़ाने के लिए:",
    "Set your regime to “Cheaper of the two” in step 1 so the plan follows whichever regime costs you less.": "क़दम 1 में अपनी व्यवस्था “दोनों में सस्ती” रखें, ताकि योजना उस व्यवस्था पर चले जिसमें आपका कम लगे।",
    "Your regime is set to the cheaper of the two, so it was chosen by comparison.": "आपकी व्यवस्था दोनों में सस्ती पर रखी है, इसलिए तुलना से चुनी गई।",
    "No regime has been compared yet.": "अभी किसी व्यवस्था की तुलना नहीं हुई।",
    "No regime fixed; the steps worked their own comparison.": "कोई व्यवस्था तय नहीं; क़दमों ने अपनी तुलना की।",
    "No regime fixed; the steps worked their own comparison, but in different regimes.": "कोई व्यवस्था तय नहीं; क़दमों ने अपनी तुलना की, पर अलग-अलग व्यवस्थाओं में।",
    "Needs your pay and a regime from step 1.": "क़दम 1 से आपका वेतन और व्यवस्था चाहिए।", "Fill step 1 so the report can see what you use.": "क़दम 1 भरें ताकि रिपोर्ट देख सके कि आप क्या इस्तेमाल करते हैं।",
    "In the new regime the main one open to salaried people is employer NPS, and you have it.": "नई व्यवस्था में वेतनभोगियों के लिए मुख्य कटौती नियोक्ता का NPS है, और वह आपके पास है।",
    "In the new regime the main deduction open to salaried people is employer NPS, and none is set.": "नई व्यवस्था में वेतनभोगियों के लिए मुख्य कटौती नियोक्ता का NPS है, और वह नहीं रखा गया।",
    "Ask whether your employer can pay part of your CTC as employer NPS (step 1 works the amount).": "पूछें कि क्या नियोक्ता आपके CTC का कुछ हिस्सा नियोक्ता के NPS के रूप में दे सकता है (रकम क़दम 1 निकालता है)।",
    "No dated actions yet, so nothing is late; half marks.": "अभी तारीख़ वाला कोई क़दम नहीं, इसलिए कुछ देर से नहीं; आधे अंक।",
    "Finish steps 1 and 2 to get dated actions.": "तारीख़ वाले क़दमों के लिए क़दम 1 और 2 पूरे करें।",
    "No actions yet.": "अभी कोई क़दम नहीं।", "Finish a step to get actions with their conditions.": "शर्तों समेत क़दम पाने के लिए कोई क़दम पूरा करें।",
    "Open the steps behind the actions with no note and read their conditions.": "जिन क़दमों पर नोट नहीं, उनके पीछे के चरण खोलें और उनकी शर्तें पढ़ें।",
    "Check the moves that cost money and keep only those a bigger saving needs.": "पैसा लगने वाले क़दम जाँचें और सिर्फ़ वही रखें जो किसी बड़ी बचत के लिए ज़रूरी हों।",
    "Your inputs": "आपके आँकड़े", "Personal details are hidden in this view. Untick “Remove personal details” to show them.": "इस दृश्य में निजी विवरण छिपे हैं। उन्हें दिखाने के लिए “निजी विवरण हटाएँ” से टिक हटाएँ।",
    "Nothing saved yet. Your inputs are kept in this browser only.": "अभी कुछ सहेजा नहीं गया। आपके आँकड़े सिर्फ़ इसी ब्राउज़र में रहते हैं।",
    "Edit your inputs in step 1": "क़दम 1 में अपने आँकड़े बदलें", "The seven steps": "सात क़दम",
    "Not done yet.": "अभी नहीं किया।", "This step is not available on the site yet.": "यह क़दम अभी साइट पर उपलब्ध नहीं।", "Do this step": "यह क़दम करें", "Open": "खोलें",
    "The total is the sum of the actions listed below. A lever that two steps both list is counted once, at the larger figure. The steps still start from their own assumptions, so other overlap is possible: check the total against each step’s working.":
        "कुल नीचे के क़दमों का जोड़ है। जो उपाय दो क़दमों में आता है वह एक बार, बड़े आँकड़े पर, गिना जाता है। क़दम फिर भी अपनी-अपनी मान्यताओं से शुरू होते हैं, इसलिए दूसरा दोहराव हो सकता है: कुल को हर क़दम के हिसाब से मिलाएँ।",
    "The steps were saved for different tax years. Open each and recheck before you act.": "क़दम अलग-अलग कर वर्षों के लिए सहेजे गए। कुछ करने से पहले हर एक खोलकर दोबारा जाँचें।",
    "Every action, biggest saving first": "हर क़दम, सबसे बड़ी बचत पहले", "A file made in your browser; nothing is uploaded.": "आपके ब्राउज़र में बनी फ़ाइल; कुछ अपलोड नहीं होता।",
    "No actions yet. Finish a step above and they will appear here.": "अभी कोई क़दम नहीं। ऊपर कोई चरण पूरा करें, क़दम यहाँ दिखेंगे।",
    "Saving not counted": "बचत नहीं गिनी गई", "Documents:": "दस्तावेज़:", "Documents to gather": "जुटाने वाले दस्तावेज़",
    "Send to HR": "HR को भेजें",
    "A plain note for your payroll team: regime, salary-structure requests, declaration amounts by section, proofs with dates and a polite request.": "आपकी पेरोल टीम के लिए सादा नोट: व्यवस्था, वेतन ढाँचे की माँगें, धारा के हिसाब से घोषणा की रकमें, तारीख़ों के साथ सबूत और एक विनम्र अनुरोध।",
    "A plain note for your payroll team: regime, salary-structure requests, declaration amounts by section, proofs with dates and a polite request. It is made here from your saved steps and is not an official form. Edit it before you send.":
        "आपकी पेरोल टीम के लिए सादा नोट: व्यवस्था, वेतन ढाँचे की माँगें, धारा के हिसाब से घोषणा की रकमें, तारीख़ों के साथ सबूत और एक विनम्र अनुरोध। यह आपके सहेजे क़दमों से यहीं बनता है और कोई सरकारी फ़ॉर्म नहीं है। भेजने से पहले इसे बदल लें।",
    "Copy the note": "नोट कॉपी करें", "Download .txt": ".txt डाउनलोड करें", "Copied.": "कॉपी हो गया।",
    "Could not copy; select the note and copy it by hand.": "कॉपी नहीं हो सका; नोट चुनकर ख़ुद कॉपी करें।",
    "Check the figures": "आँकड़े जाँचें",
    "These pages give information, not advice. Each saving is an estimate from what you entered under the rules built into this site; your employer’s payroll, your actual claims and the law on the day can differ. Confirm with your employer’s payroll team or a chartered accountant before you act, and check limits on the e-filing portal.":
        "ये पन्ने जानकारी देते हैं, सलाह नहीं। हर बचत आपके डाले आँकड़ों से, इस साइट के नियमों पर, एक अनुमान है; आपके नियोक्ता का पेरोल, आपके असली दावे और उस दिन का क़ानून अलग हो सकते हैं। कुछ करने से पहले नियोक्ता की पेरोल टीम या चार्टर्ड अकाउंटेंट से पक्का करें, और सीमाएँ ई-फ़ाइलिंग पोर्टल पर जाँचें।",
    "Clear all your saved planning inputs, step results and ticks from this browser? This cannot be undone.": "इस ब्राउज़र से आपके सहेजे सारे योजना आँकड़े, क़दमों के नतीजे और टिक हटा दें? यह वापस नहीं हो सकता।",
    "Cost to company": "कॉस्ट टू कंपनी", "Basic with DA": "DA समेत मूल वेतन", "HRA": "HRA", "LTA": "LTA", "Food coupons": "फ़ूड कूपन", "Employer car lease": "नियोक्ता की कार लीज़",
    "Bonus": "बोनस", "Your PF and VPF": "आपका PF और VPF", "Rent you pay": "आपका दिया किराया", "Home loan interest (your share)": "होम लोन का ब्याज (आपका हिस्सा)",
    "Home loan principal (your share)": "होम लोन का मूलधन (आपका हिस्सा)", "Whole loan interest (both names)": "पूरे लोन का ब्याज (दोनों नाम)", "Whole loan principal (both names)": "पूरे लोन का मूलधन (दोनों नाम)",
    "Other 80C": "दूसरा 80C", "Health cover: self and family": "स्वास्थ्य बीमा: ख़ुद और परिवार", "Health cover: parents": "स्वास्थ्य बीमा: माता-पिता",
    "Your extra NPS": "आपका अतिरिक्त NPS", "Spouse income": "जीवनसाथी की आय", "Parents income": "माता-पिता की आय", "Other": "दूसरा",
    "New": "नई", "Old": "पुरानी", "Cheaper of the two": "दोनों में सस्ती", "Spouse age": "जीवनसाथी की उम्र", "Pay rise a year (%)": "साल की वेतन बढ़ोतरी (%)",
    "Months paid by this employer": "इस नियोक्ता से कितने महीने वेतन", "Months of rent left to pay to parents": "माता-पिता को किराए के बचे महीने",
    "A parent is 60 or over": "माता-पिता में कोई 60 या ज़्यादा का है", "Home loan is joint": "होम लोन संयुक्त है", "Hidden": "छिपा", "Yes": "हाँ", "No": "नहीं",
    "Professional tax planning": "पेशेवर कर योजना",
    "Regime chosen by comparison": "तुलना से चुनी व्यवस्था", "Main deductions used against their room": "मुख्य कटौतियाँ, गुंजाइश के मुक़ाबले",
    "Deadlines on track": "तारीख़ें समय पर", "Risky moves flagged": "जोखिम वाले क़दम चिह्नित", "Steps done": "पूरे क़दम",
    "Restructure salary": "वेतन पुनर्गठन", "Month by month": "महीने-दर-महीने", "Family and 3 years": "परिवार और 3 साल",
    "Where to invest": "कहाँ निवेश करें", "Other income": "दूसरी आय", "Life events": "जीवन की घटनाएँ", "Retirement": "सेवानिवृत्ति",
    ": Not done yet.": ": अभी नहीं किया।", ": Not done yet. This step is not available on the site yet.": ": अभी नहीं किया। यह क़दम अभी साइट पर उपलब्ध नहीं।",
})

import re as _re
_DOC = "(" + "|".join(_re.escape(k) for k in _R._DOCS) + ")"
P = list(_R.P) + [
    (r"^Professional tax plan \(health score (\d+)/100\): about " + A + r" a year across (\d+) actions\.$",
     "पेशेवर कर योजना (कर स्वास्थ्य स्कोर $1/100): $3 क़दमों में साल में लगभग $2।"),
    (r"^Worked on tax year (\d{4}-\d{2})\. (https?://\S+)$", "कर वर्ष $1 के हिसाब से। $2"),
    (r"^(\d)\. ((?:Ask HR|Size HRA|Set basic|Declare the).+) \((−?₹[\d,]+)\)$", "$1. $2 ($3)"),
    (r"^(\d)\. ((?:Ask HR|Size HRA|Set basic|Declare the).+)$", "$1. $2"),
    (r"^" + _DOC + r"; " + _DOC + r"; " + _DOC + r"$", "$1; $2; $3"),
    (r"^" + _DOC + r"; " + _DOC + r"$", "$1; $2"),
    (r"^Saves about <em>" + A + r"</em> a year$", "साल में लगभग <em>$1</em> बचत"),
    (r"^Saves about " + A + r" a year$", "साल में लगभग $1 बचत"),
    (r"^(\d) of 7 steps done, score (\d+) of 100, (\d+) actions for tax year (\d{4}-\d{2})\. Information, not advice\.$",
     "7 में से $1 क़दम पूरे, स्कोर 100 में से $2, कर वर्ष $4 के लिए $3 काम। जानकारी, सलाह नहीं।"),
    (r"^(Regime chosen by comparison|Main deductions used against their room|Deadlines on track|Risky moves flagged|Steps done): (\d+) of (\d+)$", "$1: $3 में से $2"),
    (r"^(\d) of 7 steps have a saved result\.$", "7 में से $1 क़दमों का नतीजा सहेजा है।"),
    (r"^Not done yet: (.+)\.$", "अभी नहीं किए: $1।"),
    (r"^((?:Restructure salary|Month by month|Family and 3 years|Where to invest|Other income|Life events|Retirement)), (.+)$", "$1, $2"),
    (r"^You fixed the (new|old) regime(, and the steps worked in different regimes|), so it was not chosen by comparison\.$", "आपने $1 व्यवस्था तय की$2, इसलिए यह तुलना से नहीं चुनी गई।"),
    (r"^Old regime: (.+)\. Points are the average share of room used\.$", "पुरानी व्यवस्था: $1। अंक इस्तेमाल हुई गुंजाइश का औसत हिस्सा हैं।"),
    (r"^(80C|80CCD\(1B\)|80D[^₹]*|24\(b\)[^₹]*) " + A + r" of " + A + r"(, .+)?$", "$1 $3 में से $2$4"),
    (r"^Room left in (.+)\. Steps 3 and 4 show where it is worth using\.$", "$1 में गुंजाइश बची है। क़दम 3 और 4 बताते हैं कि इसे कहाँ इस्तेमाल करना फ़ायदेमंद है।"),
    (r"^(\d+) of (\d+) dated actions are done or still ahead of their date\.$", "तारीख़ वाले $2 में से $1 क़दम पूरे हैं या अभी तारीख़ से पहले हैं।"),
    (r"^(\d+) (?:date has|dates have) passed without a tick\. Do them if still possible, or tick them if done\.$", "$1 तारीख़ें बिना टिक के निकल गईं। अगर अब भी हो सके तो करें, या हो चुके हों तो टिक करें।"),
    (r"^(\d+) of (\d+) actions explain how and on what conditions\.$", "$2 में से $1 क़दम बताते हैं कि कैसे और किन शर्तों पर।"),
    (r"^(\d+) of (\d+) actions explain how and on what conditions; (\d+) costs? money on its own \(5 points off each\)\.$",
     "$2 में से $1 क़दम बताते हैं कि कैसे और किन शर्तों पर; $3 अकेले पैसा लेते हैं (हर एक पर 5 अंक कम)।"),
    (r"^: (saves .+)$", ": $1"),
    (r"^saves " + A + r" a year in the (new|old) regime \(worked " + _D + r"\)\. (.+)$", "$2 व्यवस्था में साल में $1 बचाता है ($3 को निकाला)। $4"),
    (r"^saves " + A + r" a year in the (new|old) regime\. (.+)$", "$2 व्यवस्था में साल में $1 बचाता है। $3"),
    (r"^saves " + A + r" a year(.*)$", "साल में $1 बचाता है$2"),
    (r"^Not done yet\. This step is not available on the site yet\.$", "अभी नहीं किया। यह क़दम अभी साइट पर उपलब्ध नहीं।"),
    (r"^The steps worked in different regimes\. The total adds only the savings worked in the (new|old) regime; actions worked in the other regime are listed but not added \(together " + A + r"\)\. Set the same regime on each step to compare like with like\.$",
     "क़दमों ने अलग-अलग व्यवस्थाओं में हिसाब लगाया। कुल में सिर्फ़ $1 व्यवस्था की बचत जुड़ी है; दूसरी व्यवस्था के क़दम दिखाए गए हैं पर जोड़े नहीं गए (मिलाकर $2)। एक जैसी तुलना के लिए हर क़दम पर एक ही व्यवस्था रखें।"),
    (r"^Add (\d+) dated actions? to my calendar \(\.ics\)$", "तारीख़ वाले $1 क़दम मेरे कैलेंडर में जोड़ें (.ics)"),
    (r"^Tick an action when it is done\. Ticks are kept in this browser\. (\d+) of (\d+) done(?:, " + A + r" a year secured)?\.$",
     "क़दम पूरा होने पर टिक करें। टिक इसी ब्राउज़र में रहते हैं। $2 में से $1 पूरे$3।"),
    (r"^Worked in the (new|old) regime, not in the total: (costs|saves) about " + A + r" a year$", "$1 व्यवस्था में निकाला, कुल में नहीं: साल में लगभग $3 ($2)"),
    (r"^Costs about " + A + r" on its own, counted in the total$", "अकेले लगभग $1 लगता है, कुल में गिना गया"),
    (r"^(Restructure salary|Month by month|Family and 3 years|Where to invest|Other income|Life events|Retirement) \(also in (.+); counted once, the larger figure\)$",
     "$1 ($2 में भी; एक बार गिना गया, बड़ा आँकड़ा)"),
    (r"^Do by " + _D + r"( \(date has passed\))?$", "$1 तक करें$2"),
    (r"^ ?\(date has passed\)$", " (तारीख़ निकल गई)"),
    (r"^: about " + A + r" a year(?:, by " + _D + r")?$", ": साल में लगभग $1, $2 तक"),
    (r"^Read (\d+) figures from (.+?)( \(a month; offered times 12\)| \(a year\)|)\. Tick what you accept\.$", "$2 से $1 आँकड़े पढ़े$3। जो मानें उन पर टिक करें।"),
    (r"^Saved (\d+) fields? to your planner inputs\.$", "प्लानर के आँकड़ों में $1 खाने सहेजे गए।"),
    (r"^Use (.+)$", "$1 इस्तेमाल करें"),
    (r"^(.+) says " + A + r"\.$", "$1 के अनुसार $2।"),
    (r"^The form’s 80C total of " + A + r" less your PF of " + A + r" \((.+)\)\.$", "फ़ॉर्म का 80C कुल $1, घटा आपका PF $2 ($3)।"),
    (r"^Basic plus DA\. (.*)$", "मूल वेतन और DA। $1"),
    (r"^Used by the planner only as a check\. (.*)$", "प्लानर इसे सिर्फ़ जाँच के लिए इस्तेमाल करता है। $1"),
    (r"^Variable pay differs by month, so check it\. (.*)$", "परिवर्तनशील वेतन हर महीने अलग होता है, इसलिए जाँचें। $1"),
    (r"^Gross of one month times 12\. (.*)$", "एक महीने का कुल × 12। $1"),
    (r"^Monthly figure times 12; pay that changes month to month will differ\.$", "महीने का आँकड़ा × 12; हर महीने बदलने वाला वेतन अलग होगा।"),
    (r"^Year tracker: (.+)$", "साल का ट्रैकर: $1"),
    (r"^Scenario chosen: (.+)\.$", "चुना गया परिदृश्य: $1।"),
]
