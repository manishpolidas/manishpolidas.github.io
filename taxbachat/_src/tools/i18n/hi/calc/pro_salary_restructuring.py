"""Hindi page hi/pro-salary-restructuring/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pro_restructure.py (the form), static/t/pro-restructure-page.js with t/struct-common.js,
t/pro-common.js and t/pro-restructure.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="वेतन पुनर्गठन प्लानर",
    title=f"वेतन पुनर्गठन प्लानर हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="आपका मौजूदा वेतन ढाँचा बनाम हर व्यवस्था में सबसे अच्छा ढाँचा: महीने का कर और हाथ में वेतन, हर उपाय अलग और मिलाकर।",
    blurb="आपका मौजूदा वेतन ढाँचा बनाम हर व्यवस्था का सबसे अच्छा ढाँचा: महीने का कर और हाथ में वेतन, हर उपाय अलग और मिलाकर, क्रम से।",
    h1="वेतन पुनर्गठन प्लानर",
    lede="पेशेवर कर योजना का पहला क़दम। अपना CTC और आज की सैलरी स्लिप में जो है, वह डालें। आपको अपना मौजूदा ढाँचा हर व्यवस्था के सबसे "
         "अच्छे ढाँचे के साथ मिलेगा: महीने का कर और हाथ में वेतन, हर उपाय से कितनी बचत, और HR से क्या माँगें।",
    small="मान लिया गया है कि आप निजी क्षेत्र के निवासी कर्मचारी हैं, वेतन ही आपकी अकेली आय है, और आज के नियम लागू हैं। बच्चों के भत्तों "
          "की सीमाएँ अप्रैल 2026 वाली हैं। " + SHORT,
    secs=[("यह ढाँचा ऑप्टिमाइज़र से आगे कैसे जाता है", [
        "वेतन ढाँचा ऑप्टिमाइज़र एक व्यवस्था के लिए एक ढाँचा बनाता है। यह प्लानर आपके मौजूदा ढाँचे से शुरू करता है, दोनों व्यवस्थाओं के लिए "
        "सबसे अच्छा ढाँचा बनाता है, और दिखाता है कि हर उपाय अकेले और बाक़ियों के साथ कितना बचाता है।",
        "यह भी जाँचता है कि कम मूल वेतन से फ़ायदा है या नहीं, और HR से माँगने वाली चीज़ों को बचत के रुपयों के क्रम में रखता है। आपके आँकड़े "
        "पेशेवर कर योजना के बाक़ी क़दमों के साथ, सिर्फ़ इसी ब्राउज़र में, साझा होते हैं।"]),
          ("यह कैसे काम करता है", [
        "आपका मौजूदा ढाँचा पढ़ता है: मूल वेतन, HRA, नियोक्ता का NPS, मील कार्ड, फ़ोन, LTA, कार लीज़ और बाक़ी। CTC में से जो बचे, वह विशेष भत्ता है।",
        "हर उपाय को आपके मौजूदा वेतन पर एक-एक करके आज़माता है, ताकि दिखे कि वह अकेले कितना बचाता है।",
        "फ़ायदे वाले उपायों को क्रम से जोड़ता है, हर एक तभी रखता है जब पिछले उपायों के बाद भी वह कर घटाए। नियोक्ता का NPS आख़िर में आता है, "
        "उतना ही जितने से पूरी बचत मिले, जब तक आप बॉक्स पर टिक न करें।",
        "आपकी डाली न्यूनतम सीमा तक कम मूल वेतन आज़माता है, क्योंकि मूल वेतन से PF, ग्रेच्युटी, HRA और NPS की सीमा साथ-साथ बदलती हैं।",
        "दोनों व्यवस्थाओं की तुलना करता है: कर उसी इंजन से आता है जो पूरी साइट पर है: स्लैब, छूट (rebate), अधिभार और सेस।"]),
          ("हर क़दम की शर्तें और जोखिम", [
        "नियोक्ता का NPS 60 की उम्र तक बंद रहता है, और जितना जाता है उतना हाथ का वेतन घटता है। निकालते समय जमा रकम का कुछ हिस्सा कर योग्य है।",
        "HRA के लिए किराए की रसीदें चाहिए, और किराया साल में ₹1 लाख से ज़्यादा हो तो मकान-मालिक का PAN। सिर्फ़ पुरानी व्यवस्था में।",
        "मील कार्ड, फ़ोन और गिफ़्ट वाउचर तभी काम के हैं जब आप वह पैसा वैसे भी ख़र्च करते। बिना दावे वाले बिल खोया हुआ वेतन हैं।",
        "मील कार्ड और फ़ोन दोनों व्यवस्थाओं में: यह इस साइट की समझ है: आयकर नियम, 2026 का नियम 15 ₹200 तक के भोजन और टेलीफ़ोन ख़र्च को "
        "अनुलाभ के मूल्य से बाहर रखता है, और नई व्यवस्था (अधिनियम की धारा 202) नियम 15 को बंद नहीं करती। LTA अनुसूची III की छूट है, जो नई "
        "व्यवस्था में नहीं मिलती।",
        "LTA और बच्चों के भत्तों के लिए टिकट या फ़ीस की रसीदें चाहिए, और ये सिर्फ़ पुरानी व्यवस्था में काम करते हैं।",
        "कार लीज़ तभी फ़ायदेमंद है जब आपको कार चाहिए। मूल्यांकन नियोक्ता की नीति पर निर्भर है; HR से पूछें।",
        "कम मूल वेतन से PF, ग्रेच्युटी और NPS की सीमा घटती है, और नियोक्ता अक्सर एक न्यूनतम सीमा रखते हैं। प्लानर श्रम संहिता की न्यूनतम सीमा "
        "नहीं पढ़ता; यह आँकड़ा आपका है।"]),
          ("सवाल", [
        "क्या यह कर विशेषज्ञ की सलाह की जगह है? नहीं। यह जानकारी है, उन नियमों से बनी जैसे यह साइट उन्हें पढ़ती है।",
        "क्या मेरा वेतन कहीं भेजा जाता है? नहीं। सब कुछ आपके ब्राउज़र में रहता है।",
        "पुनर्गठन के बाद पुरानी व्यवस्था क्यों जीत सकती है? HRA, LTA और बच्चों के भत्ते सिर्फ़ वहीं काम करते हैं। किराया, होम लोन या 80C "
        "बचत हो तो पुरानी व्यवस्था अब कम पड़ सकती है।"])])

_RG = r"(new regime|old regime)"
_LV = ("(employer NPS|meal card|a phone and internet reimbursement|gift vouchers|leave travel allowance|"
       "children’s education and hostel allowance|car lease)")

W = {
    "new regime": "नई व्यवस्था", "old regime": "पुरानी व्यवस्था", "new": "नई", "old": "पुरानी",
    "employer NPS": "नियोक्ता का NPS", "meal card": "मील कार्ड", "a phone and internet reimbursement": "फ़ोन और इंटरनेट प्रतिपूर्ति",
    "gift vouchers": "गिफ़्ट वाउचर", "leave travel allowance": "छुट्टी यात्रा भत्ता (LTA)",
    "children’s education and hostel allowance": "बच्चों की पढ़ाई और हॉस्टल भत्ता", "car lease": "कार लीज़",
}

_DOCS = {
    "Rent receipts or rent agreement": "किराए की रसीदें या किराया अनुबंध",
    "Landlord’s PAN if rent is over ₹1 lakh a year": "किराया साल में ₹1 लाख से ज़्यादा हो तो मकान-मालिक का PAN",
    "Your HRA declaration to payroll": "पेरोल को आपकी HRA घोषणा",
    "Meal card or voucher statement from the provider": "मील कार्ड या वाउचर देने वाले का स्टेटमेंट",
    "Phone and internet bills in your name or paid by you": "आपके नाम के या आपके भरे फ़ोन और इंटरनेट बिल",
    "Voucher records; gifts in kind, never cash": "वाउचर का रिकॉर्ड; तोहफ़े सामान में, नक़द कभी नहीं",
    "Tickets or fare receipts for the trip": "यात्रा के टिकट या किराए की रसीदें", "Your LTA claim form to payroll": "पेरोल को आपका LTA दावा फ़ॉर्म",
    "School fee receipts, or a hostel certificate and fee receipts": "स्कूल फ़ीस की रसीदें, या हॉस्टल प्रमाणपत्र और फ़ीस रसीदें",
    "Lease agreement and the employer’s car policy": "लीज़ अनुबंध और नियोक्ता की कार नीति", "Log of official and private use": "सरकारी और निजी इस्तेमाल का लॉग",
    "Your PRAN and the employer’s NPS contribution schedule": "आपका PRAN और नियोक्ता के NPS योगदान का ब्योरा",
    "Written ask to HR to route part of pay to NPS": "वेतन का कुछ हिस्सा NPS में डालने के लिए HR को लिखित अनुरोध",
    "Your offer letter and the revised salary structure": "आपका ऑफ़र लेटर और संशोधित वेतन ढाँचा",
    "Your regime declaration to payroll": "पेरोल को आपकी व्यवस्था की घोषणा",
}
W.update(_DOCS)

E = {
    # pro-salary-restructuring: the form (tools/pro_restructure.py, tools/_pro_steps.py)
    "Professional tax planning:": "पेशेवर कर योजना:", "1 Restructure salary": "1 वेतन पुनर्गठन", "2 Month by month": "2 महीने-दर-महीने",
    "3 Family and 3 years": "3 परिवार और 3 साल", "4 Where to invest": "4 कहाँ निवेश करें", "5 Other income": "5 दूसरी आय",
    "6 Life events": "6 जीवन की घटनाएँ", "7 Retirement": "7 सेवानिवृत्ति", "8 Your full report": "8 आपकी पूरी रिपोर्ट",
    "Planner tools:": "प्लानर टूल:", "Compare scenarios": "परिदृश्यों की तुलना", "Track the year": "साल पर नज़र",
    "Professional tax planning steps": "पेशेवर कर योजना के क़दम",
    "Cost to company (CTC) a year": "साल का कॉस्ट टू कंपनी (CTC)", "The yearly total on your offer letter": "आपके ऑफ़र लेटर का साल का कुल",
    "Basic pay with DA, a year": "DA समेत मूल वेतन, साल का", "Blank: half of CTC": "ख़ाली: CTC का आधा",
    "HRA now, a year": "अभी HRA, साल का", "Blank: 50% of basic in a big city, 40% elsewhere": "ख़ाली: बड़े शहर में मूल वेतन का 50%, बाक़ी जगह 40%",
    "Special allowance now, a year": "अभी विशेष भत्ता, साल का", "Optional. Used only to check your parts add up to CTC": "वैकल्पिक। सिर्फ़ यह जाँचने के लिए कि हिस्से जुड़कर CTC बनते हैं",
    "Bonus or variable pay, a year": "बोनस या परिवर्तनशील वेतन, साल का", "Taxed as pay; not moved by this page": "वेतन की तरह कर योग्य; यह पन्ना इसे नहीं बदलता",
    "Gratuity and other employer costs inside CTC, a year": "CTC के अंदर ग्रेच्युटी और नियोक्ता के दूसरे ख़र्च, साल के",
    "Never paid to you; leave blank if not in your CTC": "आपको कभी नहीं मिलते; CTC में न हों तो ख़ाली छोड़ें",
    "Regime to plan for": "किस व्यवस्था के लिए योजना", "Whichever is lower": "जिसमें कम हो",
    "Rent you pay, a year": "आपका दिया किराया, साल का", "Monthly rent times 12. Only the old regime uses it": "महीने का किराया × 12। सिर्फ़ पुरानी व्यवस्था में काम आता है",
    "Parts of pay you already have": "वेतन के हिस्से जो आपके पास पहले से हैं",
    "Enter what your payslip shows today. Leave out what you do not have.": "आज आपकी सैलरी स्लिप में जो दिखता है, वह डालें। जो नहीं है, छोड़ दें।",
    "Employer NPS, a year": "नियोक्ता का NPS, साल का", "Employer PF, a year": "नियोक्ता का PF, साल का",
    "Blank: 12% of basic, or of the wage ceiling if lower": "ख़ाली: मूल वेतन का 12%, या वेतन सीमा का, जो कम हो",
    "Your own PF and voluntary PF, a year": "आपका अपना PF और स्वैच्छिक PF, साल का", "Blank: the same as employer PF": "ख़ाली: नियोक्ता के PF जितना",
    "Meal card, a year": "मील कार्ड, साल का", "Phone and internet reimbursement, a year": "फ़ोन और इंटरनेट प्रतिपूर्ति, साल की",
    "Leave travel allowance, a year": "छुट्टी यात्रा भत्ता (LTA), साल का", "Car lease inside CTC, a year": "CTC के अंदर कार लीज़, साल की",
    "Employer car lease value": "नियोक्ता की कार लीज़ का मूल्य", "What you would really use": "आप असल में क्या इस्तेमाल करेंगे",
    "Meals a month on a meal card": "मील कार्ड से महीने में कितने भोजन", "Up to 31. ₹200 a meal is the tax-free limit": "31 तक। ₹200 प्रति भोजन कर-मुक्त सीमा है",
    "Phone and internet bills you pay, a year": "आपके भरे फ़ोन और इंटरनेट बिल, साल के", "Blank: what your payslip repays now": "ख़ाली: जितना अभी स्लिप से लौटता है",
    "Fares for a family trip in India this year": "इस साल भारत में परिवार की यात्रा का किराया", "Old regime only. Blank: your LTA now": "सिर्फ़ पुरानी व्यवस्था। ख़ाली: अभी का आपका LTA",
    "Children getting an education allowance": "पढ़ाई भत्ता पाने वाले बच्चे", "Up to 2": "2 तक", "Children living in a hostel": "हॉस्टल में रहने वाले बच्चे",
    "Car lease you would take, a year": "जो कार लीज़ आप लेंगे, साल की", "Blank: the lease you have now": "ख़ाली: अभी वाली लीज़",
    "Car engine": "कार का इंजन", "Up to 1.6 litres": "1.6 लीटर तक", "Bigger": "उससे बड़ा", "Employer also pays a driver": "नियोक्ता ड्राइवर का ख़र्च भी देता है",
    "Lowest basic your employer will accept": "नियोक्ता जितना कम से कम मूल वेतन मानेगा", "Percentage of CTC. Most use 40% to 50%": "CTC के प्रतिशत में। ज़्यादातर 40% से 50% रखते हैं",
    "Employer PF is worked out on full basic": "नियोक्ता का PF पूरे मूल वेतन पर निकलता है", "Not on the wage ceiling": "वेतन सीमा पर नहीं",
    "Use the full employer NPS limit": "नियोक्ता के NPS की पूरी सीमा इस्तेमाल करें", "Even where more NPS saves no further tax": "भले ही ज़्यादा NPS से और कर न बचे",
    "Your own deductions (old regime)": "आपकी अपनी कटौतियाँ (पुरानी व्यवस्था)", "80C besides your own PF": "आपके अपने PF के अलावा 80C",
    "PPF, ELSS, life insurance": "PPF, ELSS, जीवन बीमा", "Home-loan principal, a year": "होम लोन का मूलधन, साल का", "Counts in the 80C limit": "80C की सीमा में गिना जाता है",
    "Home-loan interest, a year": "होम लोन का ब्याज, साल का", "Self-occupied: up to ₹2 lakh": "अपने रहने वाला मकान: ₹2 लाख तक",
    "The loan is joint": "लोन संयुक्त है", "Enter only your share": "सिर्फ़ अपना हिस्सा डालें",
    "Health insurance for you and family, a year": "आपका और परिवार का स्वास्थ्य बीमा, साल का", "Health insurance for parents, a year": "माता-पिता का स्वास्थ्य बीमा, साल का",
    "Your own NPS, a year": "आपका अपना NPS, साल का",
    "Old regime: ₹50,000 under 80CCD(1B); more counts under 80CCD(1), within the 80C limit (now sections 124 and 123)": "पुरानी व्यवस्था: 80CCD(1B) में ₹50,000; उससे ज़्यादा 80CCD(1) में, 80C की सीमा के भीतर (अब धारा 124 और 123)",
    "Professional tax, a year": "प्रोफ़ेशनल टैक्स, साल का", "Old regime only, up to ₹2,500": "सिर्फ़ पुरानी व्यवस्था, ₹2,500 तक",
    "Fill from your documents": "अपने दस्तावेज़ों से भरें",
    # the result (static/t/pro-restructure-page.js with t/pro-restructure.js)
    "Enter your CTC, the yearly total on your offer letter, and the parts you know.": "अपना CTC (ऑफ़र लेटर का साल का कुल) और जो हिस्से पता हों, वे डालें।",
    "Enter your CTC.": "अपना CTC डालें।",
    "The parts you entered add up to more than your CTC. Check them against your offer letter.": "आपके डाले हिस्से जुड़कर आपके CTC से ज़्यादा हैं। उन्हें ऑफ़र लेटर से मिलाएँ।",
    "With these figures your own PF and the tax on your pay come to more than your pay, so nothing would be left in hand. Check your own PF: it is usually 12% of basic pay, and even with voluntary PF it is at most all of your basic pay.":
        "इन आँकड़ों से आपका अपना PF और वेतन पर कर आपके वेतन से ज़्यादा हो जाते हैं, इसलिए हाथ में कुछ नहीं बचेगा। अपना PF जाँचें: यह आमतौर पर मूल वेतन का 12% होता है, और स्वैच्छिक PF के साथ भी ज़्यादा से ज़्यादा पूरा मूल वेतन।",
    "Restructuring saves little or no tax for you": "पुनर्गठन से आपका कर बहुत कम या बिल्कुल नहीं बचता",
    "The actions below add up to the saving.": "नीचे के क़दम जुड़कर यह बचत बनाते हैं।",
    "Both regimes give the same tax after restructuring.": "पुनर्गठन के बाद दोनों व्यवस्थाओं में कर बराबर है।",
    "New regime, best structure: tax a year": "नई व्यवस्था, सबसे अच्छा ढाँचा: साल का कर", "Old regime, best structure: tax a year": "पुरानी व्यवस्था, सबसे अच्छा ढाँचा: साल का कर",
    "Current structure": "मौजूदा ढाँचा", "Saved": "बचत", "In-hand a month now": "अभी महीने का हाथ में वेतन", "In-hand a month after": "बाद में महीने का हाथ में वेतन",
    "Current against best, side by side": "मौजूदा बनाम सबसे अच्छा, साथ-साथ", "Pay structure a year": "साल का वेतन ढाँचा", "Current": "मौजूदा",
    "Best for new regime": "नई व्यवस्था के लिए सबसे अच्छा", "Best for old regime": "पुरानी व्यवस्था के लिए सबसे अच्छा",
    "Basic pay": "मूल वेतन", "Employer PF": "नियोक्ता का PF", "Employer NPS": "नियोक्ता का NPS", "Meal card": "मील कार्ड", "Phone and internet": "फ़ोन और इंटरनेट",
    "Gift vouchers": "गिफ़्ट वाउचर", "Leave travel allowance": "छुट्टी यात्रा भत्ता (LTA)", "Children’s education and hostel": "बच्चों की पढ़ाई और हॉस्टल",
    "Car lease": "कार लीज़", "Gratuity": "ग्रेच्युटी", "Bonus or variable pay": "बोनस या परिवर्तनशील वेतन", "Special allowance": "विशेष भत्ता",
    "Special allowance (the rest, fully taxed)": "विशेष भत्ता (बाक़ी, पूरा कर योग्य)", "Total (your CTC)": "कुल (आपका CTC)",
    "Current, new": "मौजूदा, नई", "Current, old": "मौजूदा, पुरानी", "Best, new": "सबसे अच्छा, नई", "Best, old": "सबसे अच्छा, पुरानी",
    "Current, new regime": "मौजूदा, नई व्यवस्था", "Current, old regime": "मौजूदा, पुरानी व्यवस्था", "Best, new regime": "सबसे अच्छा, नई व्यवस्था", "Best, old regime": "सबसे अच्छा, पुरानी व्यवस्था",
    "Taxable salary after exemptions": "छूटों के बाद कर योग्य वेतन", "In-hand pay a month": "महीने का हाथ में वेतन", "Goes to PF, NPS and savings a month": "हर महीने PF, NPS और बचत में जाता है",
    "Tax a year": "साल का कर", "Tax": "कर", "Result a year": "साल का नतीजा",
    "What each lever saves": "हर उपाय कितना बचाता है",
    "“Alone” is the lever applied to your current structure with nothing else changed. “In the stack” is what it adds after the levers above it. Rupees of tax a year.":
        "“अकेले” मतलब उपाय आपके मौजूदा ढाँचे पर, बाक़ी कुछ बदले बिना। “साथ में” मतलब ऊपर के उपायों के बाद यह कितना जोड़ता है। साल के कर के रुपये।",
    "Lever": "उपाय", "Limit and conditions": "सीमा और शर्तें", "Regime": "व्यवस्था", "Alone, new": "अकेले, नई", "Alone, old": "अकेले, पुरानी",
    "In the stack, new": "साथ में, नई", "In the stack, old": "साथ में, पुरानी", "All together": "सब मिलाकर", "Both": "दोनों",
    "HRA sized to your rent": "आपके किराए के हिसाब से HRA",
    "Least of the HRA, rent less 10% of basic, and 50% of basic (big 8 cities) or 40%": "HRA, किराए में से मूल वेतन का 10% घटाकर, और मूल वेतन का 50% (8 बड़े शहर) या 40%, इनमें सबसे कम",
    "₹200 a meal, up to 31 meals a month": "₹200 प्रति भोजन, महीने में 31 भोजन तक", "Phone and internet reimbursement": "फ़ोन और इंटरनेट प्रतिपूर्ति",
    "Actual bills, repaid against bills": "असली बिल, बिलों के बदले लौटाए", "Under ₹15,000 in the year, in kind or vouchers, never cash": "साल में ₹15,000 से कम, सामान या वाउचर में, नक़द कभी नहीं",
    "Fares for trips in India, two in a four-year block, with tickets": "भारत में यात्राओं का किराया, चार साल के ब्लॉक में दो, टिकटों के साथ",
    "Children’s education and hostel allowance": "बच्चों की पढ़ाई और हॉस्टल भत्ता",
    "₹3,000 a month a child for two children, ₹9,000 a month for two children in hostels (from April 2026)": "दो बच्चों के लिए हर बच्चे पर ₹3,000 महीना, हॉस्टल में दो बच्चों के लिए ₹9,000 महीना (अप्रैल 2026 से)",
    "Taxed at a flat ₹5,000 a month (up to 1.6 litres) or ₹7,000, plus ₹3,000 for a driver; the rest of the lease is not taxed": "तय ₹5,000 महीने (1.6 लीटर तक) या ₹7,000 पर कर, ड्राइवर के लिए ₹3,000 और; बाक़ी लीज़ पर कर नहीं",
    "14% of basic pay and DA (10% in the old regime), inside ₹7.5 lakh for employer PF and NPS together": "मूल वेतन और DA का 14% (पुरानी व्यवस्था में 10%), नियोक्ता के PF और NPS की मिलाकर ₹7.5 लाख सीमा के भीतर",
    "Lower basic pay share": "मूल वेतन का कम हिस्सा", "Basic pay share": "मूल वेतन का हिस्सा",
    "What to ask for, biggest saving first": "क्या माँगें, सबसे बड़ी बचत पहले",
    "Does a lower basic help?": "क्या कम मूल वेतन से फ़ायदा है?",
    "Each row builds the best structure at that basic and shows tax and in-hand pay. A higher basic raises PF, gratuity, HRA and NPS limits; a lower basic leaves more flexible pay.":
        "हर पंक्ति उस मूल वेतन पर सबसे अच्छा ढाँचा बनाकर कर और हाथ का वेतन दिखाती है। ज़्यादा मूल वेतन से PF, ग्रेच्युटी, HRA और NPS की सीमाएँ बढ़ती हैं; कम मूल वेतन से लचीला वेतन ज़्यादा बचता है।",
    "Basic as share of CTC": "CTC में मूल वेतन का हिस्सा", "Tax, new": "कर, नई", "In-hand a month, new": "महीने का हाथ में, नई",
    "Tax, old": "कर, पुरानी", "In-hand a month, old": "महीने का हाथ में, पुरानी",
    "Your CTC": "आपका CTC", "From your offer letter": "आपके ऑफ़र लेटर से", "New regime: taxable salary": "नई व्यवस्था: कर योग्य वेतन",
    "Old regime: taxable salary": "पुरानी व्यवस्था: कर योग्य वेतन", "New regime: deductions": "नई व्यवस्था: कटौतियाँ", "Old regime: deductions": "पुरानी व्यवस्था: कटौतियाँ",
    "Employer NPS only": "सिर्फ़ नियोक्ता का NPS", "Employer NPS, 80C (own PF and savings), 80D, own NPS, professional tax": "नियोक्ता का NPS, 80C (अपना PF और बचत), 80D, अपना NPS, प्रोफ़ेशनल टैक्स",
    "Hedges": "सावधानियाँ",
    "Gift vouchers, the phone reimbursement and the car valuation depend on your employer’s policy; we have not confirmed each at the source.":
        "गिफ़्ट वाउचर, फ़ोन प्रतिपूर्ति और कार का मूल्यांकन नियोक्ता की नीति पर निर्भर हैं; हमने हर एक को स्रोत पर पक्का नहीं किया है।",
    "The meal card and phone reimbursement are counted as tax-free in both regimes: this site’s reading of rule 15 (perquisite valuation), which section 202 does not switch off; LTA in the old regime only.":
        "मील कार्ड और फ़ोन प्रतिपूर्ति दोनों व्यवस्थाओं में कर-मुक्त गिने गए हैं: यह नियम 15 (अनुलाभ का मूल्यांकन) की इस साइट की समझ है, जिसे धारा 202 बंद नहीं करती; LTA सिर्फ़ पुरानी व्यवस्था में।",
    "Employer NPS up to 10% of basic in the old regime is for private employers; government employers can reach 14%.": "पुरानी व्यवस्था में मूल वेतन के 10% तक नियोक्ता का NPS निजी नियोक्ताओं के लिए है; सरकारी नियोक्ता 14% तक जा सकते हैं।",
    "Professional tax is at most ₹2,500 a year, so we counted ₹2,500.": "प्रोफ़ेशनल टैक्स साल में ज़्यादा से ज़्यादा ₹2,500 है, इसलिए ₹2,500 गिना गया।",
    "Ask HR to size HRA to the tax-free amount for your rent and put the rest in special allowance. HRA above that is taxed like any other pay.":
        "HR से कहें कि HRA आपके किराए की कर-मुक्त रकम जितना रखें और बाक़ी विशेष भत्ते में डालें। उससे ऊपर का HRA बाक़ी वेतन की तरह कर योग्य है।",
    "Ask HR for a meal-card component up to the limit. It is tax-free only for meals you actually have, so size it to what you would spend.":
        "HR से सीमा तक मील कार्ड का हिस्सा माँगें। यह सिर्फ़ उन भोजनों के लिए कर-मुक्त है जो आप असल में करते हैं, इसलिए उतना ही रखें जितना ख़र्च करेंगे।",
    "Ask for a reimbursement head and submit bills each month or quarter. Unclaimed bills are lost pay.": "प्रतिपूर्ति का एक मद माँगें और हर महीने या तिमाही बिल जमा करें। बिना दावे वाले बिल खोया हुआ वेतन हैं।",
    "Ask whether the employer runs gift vouchers. Under ₹15,000 in the year, in kind or vouchers, not cash. We have not confirmed the exact conditions at the source; check with HR.":
        "पूछें कि नियोक्ता गिफ़्ट वाउचर देता है या नहीं। साल में ₹15,000 से कम, सामान या वाउचर में, नक़द नहीं। हमने सही शर्तें स्रोत पर पक्की नहीं की हैं; HR से पूछें।",
    "Claim only for a family trip in India you will really take, with tickets. Old regime only.": "सिर्फ़ उस पारिवारिक यात्रा का दावा करें जो आप भारत में सच में करेंगे, टिकटों के साथ। सिर्फ़ पुरानी व्यवस्था।",
    "Ask HR to add the allowance to your structure and give fee or hostel receipts. Old regime only.": "HR से यह भत्ता अपने ढाँचे में जुड़वाएँ और फ़ीस या हॉस्टल की रसीदें दें। सिर्फ़ पुरानी व्यवस्था।",
    "Only if you want the car. You are taxed on a flat value, not on the lease, so a lease above that value cuts taxable pay. Ask the employer about its policy and fuel and driver terms.":
        "सिर्फ़ अगर आपको कार चाहिए। कर तय मूल्य पर लगता है, लीज़ पर नहीं, इसलिए उस मूल्य से ऊपर की लीज़ कर योग्य वेतन घटाती है। नियोक्ता से उसकी नीति और ईंधन व ड्राइवर की शर्तें पूछें।",
    "Ask HR to route part of your pay as an employer contribution to your NPS account. It is locked until 60, so size it to what you can lock away.":
        "HR से कहें कि आपके वेतन का कुछ हिस्सा नियोक्ता के योगदान के रूप में आपके NPS खाते में डाले। यह 60 की उम्र तक बंद रहता है, इसलिए उतना ही रखें जितना बंद कर सकते हैं।",
    "A lower basic means a lower PF, gratuity and employer NPS limit, but more flexible pay. Many employers fix a floor; the labour codes also push towards a basic of about half of pay.":
        "कम मूल वेतन से PF, ग्रेच्युटी और नियोक्ता के NPS की सीमा कम होती है, पर लचीला वेतन ज़्यादा। कई नियोक्ता न्यूनतम सीमा रखते हैं; श्रम संहिताएँ भी मूल वेतन को लगभग आधे वेतन की ओर ले जाती हैं।",
    "Pay structure a year,Current,Best for new regime,Best for old regime": "साल का वेतन ढाँचा,मौजूदा,नई व्यवस्था के लिए सबसे अच्छा,पुरानी व्यवस्था के लिए सबसे अच्छा",
    "Action (the saving is the sum of these)": "क़दम (बचत इनका जोड़ है)", "Saves a year (rupees)": "साल की बचत (रुपये)", "Do by": "कब तक करें", "How": "कैसे",
    "Total saving a year": "साल की कुल बचत",
    "Table (scrollable)": "तालिका (स्क्रॉल करें)",
    "Current against best, side by side (scrollable)": "मौजूदा बनाम सबसे अच्छा, साथ-साथ (स्क्रॉल करें)",
    "Table: Lever (scrollable)": "तालिका: उपाय (स्क्रॉल करें)", "Table: Basic as share of CTC (scrollable)": "तालिका: CTC में मूल वेतन का हिस्सा (स्क्रॉल करें)",
    "Basic pay taken as half of CTC": "मूल वेतन CTC का आधा माना गया",
    "Not understood: type a number like 12,00,000 or 12 lakh. Minus signs are not accepted here.": "समझ नहीं आया: 12,00,000 या 12 lakh जैसी संख्या लिखें। यहाँ ऋण चिह्न (minus) नहीं चलता।",
    "Not understood: type a number like 12,00,000 or 12 lakh.": "समझ नहीं आया: 12,00,000 या 12 lakh जैसी संख्या लिखें।",
}
E.update(_DOCS)

P = [
    (r"^A restructured salary could cut your tax by <em>" + A + r"</em> a year$", "पुनर्गठित वेतन से आपका कर साल में <em>$1</em> घट सकता है"),
    (r"^A restructured salary could cut your tax by " + A + r" a year$", "पुनर्गठित वेतन से आपका कर साल में $1 घट सकता है"),
    (r"^Tax goes from " + A + r" now \(" + _RG + r"\) to " + A + r" after \(" + _RG + r"\)\. The actions below add up to the saving\. In-hand pay is " + A + r" a month, against " + A + r" now\.(.*)$",
     "कर अभी के $1 ($2) से घटकर बाद में $3 ($4) हो जाता है। नीचे के क़दम जुड़कर यह बचत बनाते हैं। हाथ में महीने का $5 आता है, अभी के $6 के मुक़ाबले। $7"),
    (r"^" + A + r" a month more goes to PF and NPS, which is yours but locked until later\.(.*)$", "हर महीने $1 ज़्यादा PF और NPS में जाता है, जो आपका है पर बाद तक बंद रहता है। $2"),
    (r"^After restructuring, the (new|old) regime wins by " + A + r" a year\.$", "पुनर्गठन के बाद $1 व्यवस्था साल में $2 से जीतती है।"),
    (r"^Ask HR for " + _LV + r" of " + A + r" a year$", "HR से साल में $2 का $1 माँगें"),
    (r"^Size HRA to " + A + r" a year for your rent$", "अपने किराए के लिए HRA साल में $1 रखवाएँ"),
    (r"^Set basic pay at " + A + r" a year \((\d+)% of CTC\)$", "मूल वेतन साल में $1 रखवाएँ (CTC का $2%)"),
    (r"^Declare the (new|old) regime to payroll$", "पेरोल को $1 व्यवस्था की घोषणा करें"),
    (r"^saves about " + A + r" a year$", "साल में लगभग $1 बचाता है"),
    (r"^costs about " + A + r" more on its own; counted in the total$", "अकेले लगभग $1 ज़्यादा लगता है; कुल में गिना गया"),
    (r"^Keep: Voucher records; gifts in kind, never cash$", "रखें: वाउचर का रिकॉर्ड; तोहफ़े सामान में, नक़द कभी नहीं"),
    (r"^(Gift vouchers, the phone reimbursement .+? at the source\.) (The meal card and phone .+? old regime only\.) (The labour-code basic floor .+? own input\.) (Employer NPS up to 10% .+? reach 14%\.)(?: (.+))?$",
     "$1 $2 $3 $4 $5"),
    (r"^(Professional tax is at most ₹2,500 a year, so we counted ₹2,500\.) (The special allowance you entered .+)$", "$1 $2"),
    (r"^Keep: (.+?); (.+?); (.+)$", "रखें: $1; $2; $3"),
    (r"^Keep: (.+?); (.+)$", "रखें: $1; $2"),
    (r"^Keep: (.+)$", "रखें: $1"),
    (r"^On its own this change costs about " + A + r" more tax, but the other actions need the room it makes \(for example the employer NPS limit\)\. It is counted in the total\. (.+)$",
     "अकेले यह बदलाव लगभग $1 ज़्यादा कर लगाता है, पर बाक़ी क़दमों को इससे बनी जगह चाहिए (जैसे नियोक्ता के NPS की सीमा)। यह कुल में गिना गया है। $2"),
    (r"^On today’s structure the (new|old) regime costs " + A + r" more than the (new|old) regime; after the actions above it is the cheaper one\. The figure here is that cost, counted in the total\. You can still switch when you file the return\.$",
     "आज के ढाँचे पर $1 व्यवस्था $3 व्यवस्था से $2 महँगी है; ऊपर के क़दमों के बाद वह सस्ती है। यहाँ का आँकड़ा वही लागत है, कुल में गिनी गई। रिटर्न भरते समय आप फिर भी बदल सकते हैं।"),
    (r"^Restructuring your pay could cut your tax by about " + A + r" a year in the (new|old) regime\.$", "वेतन पुनर्गठन से $2 व्यवस्था में आपका कर साल में लगभग $1 घट सकता है।"),
    (r"^No pay restructuring cuts your tax further in the (new|old) regime\.$", "कोई वेतन पुनर्गठन $1 व्यवस्था में आपका कर और नहीं घटाता।"),
    (r"^Down to your floor of (\d+(?:\.\d+)?)% of CTC; lowers PF, gratuity, HRA and NPS limits$", "आपकी न्यूनतम सीमा, CTC के $1%, तक; PF, ग्रेच्युटी, HRA और NPS की सीमाएँ घटाता है"),
    (r"^The labour-code basic floor is not read from the Act here: the (\d+(?:\.\d+)?)% floor is your own input\.$", "श्रम संहिता की मूल वेतन की न्यूनतम सीमा यहाँ क़ानून से नहीं पढ़ी जाती: $1% की सीमा आपकी अपनी डाली है।"),
    (r"^The special allowance you entered differs from CTC less the other parts by " + A + r"; we used the remainder of CTC\.$",
     "आपका डाला विशेष भत्ता CTC में से बाक़ी हिस्से घटाकर बची रकम से $1 अलग है; हमने CTC की बची रकम ली।"),
    (r"^HRA taken as (50|40)% of basic$", "HRA मूल वेतन का $1% माना गया"),
    (r"^(\d+)% \(" + A + r"\)$", "$1% ($2)"),
    (r"^CTC less gratuity, employer PF and tax-free parts \(" + A + r"\)$", "CTC में से ग्रेच्युटी, नियोक्ता का PF और कर-मुक्त हिस्से ($1) घटाकर"),
    (r"^CTC less gratuity, employer PF and tax-free parts \(" + A + r"\), plus " + A + r" over the ₹7\.5 lakh employer PF and NPS limit$",
     "CTC में से ग्रेच्युटी, नियोक्ता का PF और कर-मुक्त हिस्से ($1) घटाकर, और नियोक्ता के PF और NPS की ₹7.5 लाख सीमा से ऊपर के $2 जोड़कर"),
    (r"^(New regime|Old regime): ((?:Salary|Standard deduction|Deductions|Income taxed at slab rates|Total income|Tax at slab rates|Health and education cess|Total tax|Rebate|Marginal relief|Surcharge).*)$", "$1: $2"),
]
