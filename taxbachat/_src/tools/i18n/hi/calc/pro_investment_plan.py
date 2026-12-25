"""Hindi page hi/pro-investment-plan/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pro_invest.py (the form), tools/_pro_steps.py (the step strip, in pro_family_multi_year_plan.py),
static/t/pro-invest-page.js (the report) and static/t/pro-invest.js (each option: its name, lock-in, reach and how its return is taxed)."""
import config as C

from tools.i18n.hi.calc.pro_family_multi_year_plan import STRIP
from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM, EM2, MON, RATE, RS

PAGE = dict(
    name="कर बचत का पैसा कहाँ लगाएँ",
    title=f"कर बचाने के लिए कहाँ निवेश करें: PPF, NPS, ELSS योजना, हिन्दी में | {C.SITE_NAME}",
    desc="निवेश की रकम EPF, PPF, ELSS, NPS, सुकन्या और FD में बाँटें, सबसे सस्ती कर-जगह पहले, बचे कर, लॉक-इन और कर के बाद मूल्य के साथ।",
    blurb="साल की रकम कहाँ लगाएँ कि सबसे ज़्यादा कर बचे, लॉक-इन, पैसा कब मिलेगा, रिटर्न पर कर और अवधि के अंत में कर के बाद मूल्य के साथ।",
    h1="कर बचत का पैसा कहाँ लगाएँ",
    lede="पेशेवर कर योजना का यह एक क़दम है। हर साल आप कितना निवेश कर सकते हैं, कितने समय रुक सकते हैं और कितना जोखिम ठीक लगता है, यह डालें। "
         "आपको मिलता है पैसा उन विकल्पों में बँटा जो कर घटाते हैं, सबसे सस्ती कर-जगह पहले, उस व्यवस्था में जिसमें आपका कर सबसे कम बचता है।",
    small="यह जानकारी है, सलाह नहीं। आपके डाले आँकड़ों, इस साइट के अपने डेटा और आपके बदल सकने वाले रिटर्न पर बनी योजना। हर आँकड़ा आयकर विभाग "
          "के पोर्टल से मिलाएँ और निवेश से पहले चार्टर्ड अकाउंटेंट या पंजीकृत सलाहकार से मिलें। " + SHORT,
    secs=[
        ("इसे कैसे पढ़ें", [
            "कर बचाने वाले विकल्प में डाला हर रुपया आपका कर एक ही दर से घटाता है, इसलिए क्रम इससे तय होता है कि कौन सी जगह आप इस्तेमाल कर सकते "
            "हैं और कौन सा लॉक-इन आपको ठीक है।",
            "योजना पहले वह जगह लेती है जो 80C को नहीं छूती (नियोक्ता NPS, फिर आपका अपना NPS), फिर 80C के ₹1.5 लाख आपके जोखिम, ज़रूरत और अवधि "
            "के हिसाब से भरती है, फिर बचा पैसा रिटर्न के लिए लगाती है।",
            "अंत का मूल्य दिखाए गए रिटर्न से बना उदाहरण है, जिसे आप बदल सकते हैं; यह भविष्यवाणी नहीं। नई व्यवस्था में सिर्फ़ नियोक्ता NPS कर घटाता "
            "है, इसलिए बाकी पैसा सिर्फ़ रिटर्न के लिए लगाया जाता है।"]),
        ("यह पन्ना कौन से नियम इस्तेमाल करता है", [
            "<b>80C।</b> पुरानी व्यवस्था में साल में ₹1.5 लाख तक, जिसमें आपका PF, PPF, ELSS, सुकन्या, टैक्स-सेवर FD, जीवन बीमा प्रीमियम और गृह "
            "ऋण का मूलधन साथ आते हैं।",
            "<b>NPS।</b> आपका अपना योगदान 80CCD(1B) (अब धारा 124) में ₹50,000 तक, 80C (धारा 123) के ऊपर, सिर्फ़ पुरानी व्यवस्था। नियोक्ता "
            "NPS नई व्यवस्था में मूल वेतन और DA के 14% तक और पुरानी में 10% तक, दोनों में। 60 साल तक बंद।",
            "<b>PPF और सुकन्या।</b> हर एक में साल में ज़्यादा से ज़्यादा ₹1.5 लाख; ब्याज और परिपक्वता कर-मुक्त। सुकन्या 10 साल से कम उम्र की "
            "बेटी के लिए खुलती है। दरें हर तिमाही बदलती हैं।",
            "<b>ELSS।</b> तीन साल का लॉक-इन। साल के ₹1.25 लाख से ऊपर के दीर्घकालिक इक्विटी लाभ पर 12.5% कर।",
            "<b>टैक्स-सेवर FD।</b> पाँच साल, ब्याज पर हर साल आपके स्लैब की दर से कर।",
            "<b>VPF।</b> आपके PF के हिस्से के रूप में 80C में गिना जाता है। ब्याज तभी कर-मुक्त है जब आपकी साल की अपनी PF जमा ₹2.5 लाख के अंदर "
            "रहे (नियोक्ता का हिस्सा न हो तो ₹5 लाख)।",
            "<b>जीवन बीमा और 80D।</b> अप्रैल 2012 से ली पॉलिसियों का प्रीमियम बीमा राशि के 10% तक 80C में गिना जाता है; 80D ₹25,000 है, या 60 "
            "और ज़्यादा उम्र पर ₹50,000, और इतना ही माता-पिता के लिए।"]),
        ("सवाल", [
            "<b>क्या मेरा डेटा कहीं भेजा जाता है?</b> नहीं। हिसाब आपके ब्राउज़र में चलता है। आँकड़े सिर्फ़ इसी ब्राउज़र में रखे जाते हैं।",
            "<b>योजना ऐसे विकल्प में पैसा क्यों डालती है जिसमें कर नहीं बचता?</b> क्योंकि आपकी अवधि, जोखिम और ज़रूरत वाली कर-जगहें भरी हैं, या "
            "आप नई व्यवस्था में हैं। बाकी पैसा रिटर्न के लिए लगाया जाता है।",
            "<b>क्या कर के बाद के मूल्य भविष्यवाणी हैं?</b> नहीं। ये दिखाए गए रिटर्न और आज की कर दरें लेते हैं।"]),
    ])

# Each option (static/t/pro-invest.js META): name, lock-in, how soon you can reach it, how its return is taxed.
_META = {
    "Employer NPS (80CCD(2)), through your salary": "नियोक्ता NPS (80CCD(2)), आपके वेतन से",
    "Your own NPS, 80CCD(1B)": "आपका अपना NPS, 80CCD(1B)", "Sukanya Samriddhi (daughter)": "सुकन्या समृद्धि (बेटी)",
    "VPF (extra PF through payroll)": "VPF (पेरोल से अतिरिक्त PF)", "PPF": "PPF", "ELSS fund": "ELSS फ़ंड", "5-year tax-saver FD": "5 साल की टैक्स-सेवर FD",
    "PPF (no deduction)": "PPF (कटौती नहीं)", "Sukanya Samriddhi (no deduction)": "सुकन्या समृद्धि (कटौती नहीं)",
    "Equity fund (no deduction)": "इक्विटी फ़ंड (कटौती नहीं)", "Bank FD or short-term deposit": "बैंक FD या छोटी अवधि की जमा",
    "Until age 60; limited early exit": "60 साल की उम्र तक; जल्दी निकलना सीमित", "21 years from opening; part out from 18 for education": "खोलने से 21 साल; पढ़ाई के लिए 18 से कुछ हिस्सा",
    "Until you leave work; early withdrawal can be taxed": "नौकरी छोड़ने तक; जल्दी निकालने पर कर लग सकता है",
    "15 years; part-withdrawals from year 7": "15 साल; 7वें साल से आंशिक निकासी", "3 years": "3 साल", "5 years, no early exit": "5 साल, जल्दी नहीं निकल सकते",
    "21 years from opening; part out from 18": "खोलने से 21 साल; 18 से कुछ हिस्सा", "None; ELSS 3 years if you use one": "कोई नहीं; ELSS लें तो 3 साल",
    "As you choose": "जैसा आप चुनें", "Low": "कम", "Low to medium": "कम से मध्यम", "Medium": "मध्यम", "High": "ज़्यादा",
    "60% of the corpus tax-free, the rest taxed (this site's reading)": "कोष का 60% कर-मुक्त, बाकी पर कर (इस साइट की समझ)",
    "Interest and maturity tax-free": "ब्याज और परिपक्वता कर-मुक्त",
    "Tax-free while your yearly PF deposits stay within ₹2.5 lakh (check)": "कर-मुक्त जब तक आपकी साल की PF जमा ₹2.5 लाख के अंदर रहे (जाँचें)",
    "Interest taxed at your slab rate every year": "ब्याज पर हर साल आपके स्लैब की दर से कर",
}

W = dict(_META)
W.update({
    "old": "पुरानी", "new": "नई",
    "needs your employer to offer NPS through salary": "नियोक्ता को वेतन से NPS देना होगा",
    "locked until 60, beyond your horizon": "60 तक बंद, आपकी अवधि से आगे", "your daughter is 10 or older": "आपकी बेटी 10 साल या ज़्यादा की है",
    "no daughter under 10": "10 साल से कम उम्र की बेटी नहीं", "your employer's VPF is not ticked": "नियोक्ता का VPF वाला खाना नहीं चुना",
})

E = dict(STRIP)
E.update(_META)
E.update({
    # the form (tools/pro_invest.py)
    "Gross pay used for tax = CTC less employer PF and gratuity; employer NPS above its limit stays taxable.":
        "कर के लिए लिया गया कुल वेतन = CTC घटा नियोक्ता PF और ग्रेच्युटी; नियोक्ता NPS की सीमा से ऊपर का हिस्सा कर योग्य रहता है।",
    "Employer NPS you have now": "अभी आपका नियोक्ता NPS", "Your own PF and VPF now": "अभी आपका अपना PF और VPF", "Counts inside 80C": "80C के अंदर गिना जाता है",
    "What you can invest": "आप कितना निवेश कर सकते हैं", "Amount you can invest a year": "साल में निवेश की रकम",
    "Money you can put away, after expenses": "ख़र्चों के बाद जितना अलग रख सकते हैं", "Years until you need it": "कितने साल बाद चाहिए",
    "1 to 40; blank means 10": "1 से 40; खाली का मतलब 10", "Risk you are comfortable with": "जितना जोखिम आपको ठीक लगता है", "Balanced": "संतुलित",
    "How soon you may need the money": "पैसा कितनी जल्दी चाहिए हो सकता है", "Maybe": "शायद", "Not before the goal": "लक्ष्य से पहले नहीं",
    "Within a few years": "कुछ सालों में", "Your daughter’s age, if you have one under 10": "बेटी की उम्र, अगर 10 साल से कम की बेटी है",
    "Sukanya needs the account opened before she turns 10": "सुकन्या खाता 10 साल की होने से पहले खुलना चाहिए",
    "I have a daughter and want to consider Sukanya Samriddhi": "मेरी बेटी है और मैं सुकन्या समृद्धि पर विचार करना चाहता/चाहती हूँ",
    "My employer lets me put part of my pay into NPS (employer NPS)": "मेरा नियोक्ता वेतन का कुछ हिस्सा NPS में डालने देता है (नियोक्ता NPS)",
    "Tax-free in both regimes within 14% or 10% of basic pay": "मूल वेतन के 14% या 10% के अंदर दोनों व्यवस्थाओं में कर-मुक्त",
    "My employer lets me add voluntary PF (VPF) through payroll": "मेरा नियोक्ता पेरोल से स्वैच्छिक PF (VPF) जोड़ने देता है",
    "Include a health-cover top-up (80D) in the plan": "योजना में स्वास्थ्य बीमा बढ़ाना (80D) शामिल करें",
    "You pay the premium on top of the amount above": "प्रीमियम आप ऊपर की रकम के अलावा भरते हैं",
    "What you already put in this year": "इस साल आप पहले से जो डाल चुके हैं", "All other 80C": "बाकी सारे 80C",
    "PPF, ELSS, life insurance, FD, tuition; not your PF": "PPF, ELSS, जीवन बीमा, FD, ट्यूशन; आपका PF नहीं", "of which PPF": "जिसमें से PPF",
    "Counts against the ₹1.5 lakh a year PPF limit": "PPF की साल की ₹1.5 लाख की सीमा में गिना जाता है", "of which ELSS": "जिसमें से ELSS",
    "of which tax-saver FD": "जिसमें से टैक्स-सेवर FD", "of which Sukanya Samriddhi": "जिसमें से सुकन्या समृद्धि",
    "of which life insurance premium": "जिसमें से जीवन बीमा प्रीमियम",
    "Counts only up to 10% of the sum assured for newer policies": "नई पॉलिसियों में सिर्फ़ बीमा राशि के 10% तक गिना जाता है",
    "Up to ₹50,000": "₹50,000 तक", "Home you live in": "जिस घर में रहते हैं", "Uses 80C room": "80C की जगह लेता है", "Rent paid a year": "साल में भरा किराया",
    "Years; NPS is locked until 60": "साल; NPS 60 तक बंद रहता है", "Change the returns this page assumes": "यह पन्ना जो रिटर्न मानता है, उन्हें बदलें",
    "EPF and VPF, % a year": "EPF और VPF, % सालाना", "PPF, % a year": "PPF, % सालाना", "Sukanya Samriddhi, % a year": "सुकन्या समृद्धि, % सालाना",
    "Tax-saver FD, % a year": "टैक्स-सेवर FD, % सालाना", "ELSS and equity funds, % a year": "ELSS और इक्विटी फ़ंड, % सालाना", "NPS, % a year": "NPS, % सालाना",
    "Your investment plan": "आपकी निवेश योजना",
    # the report (static/t/pro-invest-page.js)
    "Enter your yearly pay package (CTC) to start.": "शुरू करने के लिए अपना सालाना वेतन पैकेज (CTC) डालें।",
    "None": "कोई नहीं", "Total": "कुल", "Where it goes": "पैसा कहाँ जाता है", "Put in a year": "साल में डालें", "Tax saved this year": "इस साल बचा कर",
    "Lock-in": "लॉक-इन", "Reach it": "कब मिल सकता है", "How the return is taxed": "रिटर्न पर कर कैसे", "Assumed return a year": "माना गया सालाना रिटर्न",
    "Return taxed": "रिटर्न पर कर", "Assumed return %": "माना गया रिटर्न %", "Worth after tax at horizon": "अवधि के अंत में कर के बाद मूल्य",
    "Enter the amount you can invest each year to see where it goes.": "पैसा कहाँ जाता है यह देखने के लिए हर साल निवेश की रकम डालें।",
    "Health cover top-up (80D)": "स्वास्थ्य बीमा बढ़ाना (80D)",
    "Cover you buy for your family and parents, not an investment: the premium is on top of the amount above. Old regime only.":
        "परिवार और माता-पिता के लिए ख़रीदा बीमा, निवेश नहीं: प्रीमियम ऊपर की रकम के अलावा है। सिर्फ़ पुरानी व्यवस्था।",
    "Left out, and why": "क्या छोड़ा गया, और क्यों", "Today, before investing": "आज, निवेश से पहले", "Tax": "कर", "After your plan": "आपकी योजना के बाद",
    "New regime (only employer NPS helps)": "नई व्यवस्था (सिर्फ़ नियोक्ता NPS मदद करता है)",
    "If you fill every old-regime limit": "पुरानी व्यवस्था की हर सीमा भरें तो", "Rupees": "रुपये",
    "Money needed (80C room, NPS 80CCD(1B), employer NPS)": "ज़रूरी पैसा (80C की जगह, NPS 80CCD(1B), नियोक्ता NPS)",
    "Money needed (80C room, NPS 80CCD(1B))": "ज़रूरी पैसा (80C की जगह, NPS 80CCD(1B))",
    "Old regime tax after that": "उसके बाद पुरानी व्यवस्था में कर", "New regime tax (with employer NPS)": "नई व्यवस्था में कर (नियोक्ता NPS के साथ)",
    "New regime tax": "नई व्यवस्था में कर", "Old regime wins by": "पुरानी व्यवस्था इतने से जीतती है", "New regime still wins by": "नई व्यवस्था फिर भी इतने से जीतती है",
    "The old regime already costs no more than the new one on today’s claims.": "आज के दावों पर पुरानी व्यवस्था पहले से नई से महँगी नहीं है।",
    "Tax room, old regime": "कर-जगह, पुरानी व्यवस्था", "Limit": "सीमा", "Left today": "आज बची",
    "80C (with your PF, home-loan principal and other 80C)": "80C (आपके PF, गृह ऋण के मूलधन और दूसरे 80C समेत)", "NPS, 80CCD(1B)": "NPS, 80CCD(1B)",
    "Employer NPS, 80CCD(2), 10% of basic": "नियोक्ता NPS, 80CCD(2), मूल वेतन का 10%", "Health cover, you": "स्वास्थ्य बीमा, आप",
    "Health cover, parents": "स्वास्थ्य बीमा, माता-पिता", "Option": "विकल्प", "Source": "स्रोत", "EPF and VPF": "EPF और VPF",
    "8.25% reported for 2025-26": "2025-26 के लिए बताया गया 8.25%", "Your figure": "आपका आँकड़ा", "Sukanya Samriddhi": "सुकन्या समृद्धि",
    "Tax-saver FD": "टैक्स-सेवर FD", "Assumed; bank rates vary": "माना गया; बैंकों की दरें अलग हैं", "ELSS and equity funds": "ELSS और इक्विटी फ़ंड",
    "Assumed; not a promise": "माना गया; कोई वादा नहीं", "Assumed; depends on the mix you pick": "माना गया; आपके चुने मिश्रण पर निर्भर",
    "Your plan": "आपकी योजना", "Each option, with the working": "हर विकल्प, हिसाब के साथ", "Both regimes, before and after": "दोनों व्यवस्थाएँ, पहले और बाद",
    "Does the old regime win if you invest to its limits?": "सीमाओं तक निवेश करें तो क्या पुरानी व्यवस्था जीतती है?",
    "The new-regime case": "नई व्यवस्था की स्थिति", "Room left in each limit": "हर सीमा में बची जगह", "Returns assumed": "माने गए रिटर्न",
    "Tax today, new regime": "आज का कर, नई व्यवस्था", "Pay less employer PF and gratuity, less standard deduction": "वेतन घटा नियोक्ता PF और ग्रेच्युटी, घटा मानक कटौती",
    "Tax today, old regime": "आज का कर, पुरानी व्यवस्था",
    "After HRA, home-loan interest, 80C, 80D and NPS you already claim": "HRA, गृह ऋण का ब्याज, 80C, 80D और NPS के बाद, जो आप पहले से माँगते हैं",
    "Tax after the plan, new regime": "योजना के बाद कर, नई व्यवस्था", "Tax after the plan, old regime": "योजना के बाद कर, पुरानी व्यवस्था",
    "Tax you pay today in the regime you start from, less the plan’s tax": "जिस व्यवस्था से शुरू करते हैं उसमें आज का कर, घटा योजना का कर",
    "No tax saved this year; the plan is for returns": "इस साल कोई कर नहीं बचता; योजना रिटर्न के लिए है",
    "Information, not advice. Values use assumed returns you can change.": "यह जानकारी है, सलाह नहीं। मूल्य माने गए रिटर्न पर हैं, जिन्हें आप बदल सकते हैं।",
    "Rates are reset every quarter; check the current rate on India Post or the National Savings Institute.":
        "दरें हर तिमाही बदलती हैं; मौजूदा दर India Post या National Savings Institute पर देखें।",
    "Enter the amount you can invest to see where it goes.": "पैसा कहाँ जाता है यह देखने के लिए निवेश की रकम डालें।",
    "interest and maturity tax-free": "ब्याज और परिपक्वता कर-मुक्त",
})

P = [
    (r"^Gains above " + RS + r" a year taxed at " + RATE + r" when sold$", "साल के $1 से ऊपर के लाभ पर बेचते समय $2 कर"),
    (r"^Blank: ([\d.]+)$", "खाली: $1"),
    (r"^Blank: ([\d.]+), the rate for (" + MON + r") to (" + MON + r") (\d{4})$", "खाली: $1, $2 से $3 $4 की दर"),
    (r"^Worth after (\d+) years, after tax$", "$1 साल बाद मूल्य, कर के बाद"),
    (r"^" + A + r" has no place in this plan: the options that fit your horizon, risk and liquidity are full\. Add a deposit or fund of your choice, or lower the amount\.$",
     "$1 की इस योजना में जगह नहीं: आपकी अवधि, जोखिम और ज़रूरत वाले विकल्प भरे हैं। अपनी पसंद की जमा या फ़ंड जोड़ें, या रकम घटाएँ।"),
    (r"^Saves " + A + r" this year · put in " + A + r" · worth about " + A + r" after (\d+) years$",
     "इस साल $1 बचाता है · $2 डालें · $4 साल बाद लगभग $3 का"),
    (r"^No tax saved; chosen for the return · put in " + A + r" · worth about " + A + r" after (\d+) years$",
     "कोई कर नहीं बचता; रिटर्न के लिए चुना · $1 डालें · $3 साल बाद लगभग $2 का"),
    (r"^<b>Lock-in:</b> (.+?)\. <b>Reach it:</b> (.+?)\. <b>Returns:</b> (.+)\.$", "<b>लॉक-इन:</b> $1। <b>कब मिल सकता है:</b> $2। <b>रिटर्न:</b> $3।"),
    (r"^Put in " + A + r" each year for (\d+) years at an assumed ([\d.]+%) a year: " + A + r" before tax\.$",
     "हर साल $1, $2 साल तक, $3 सालाना माने गए रिटर्न पर डालें: कर से पहले $4।"),
    (r"^Tax on the return: (.+?), " + A + r"\. Worth " + A + r" after tax\.$", "रिटर्न पर कर: $1, $2। कर के बाद $3 का।"),
    (r"^Tax on the return: (.+?)\. Worth " + A + r" after tax\.$", "रिटर्न पर कर: $1। कर के बाद $2 का।"),
    (r"^interest taxed every year at ([\d.]+%), so it grows at ([\d.]+%) a year$", "ब्याज पर हर साल $1 कर, इसलिए यह साल में $2 बढ़ता है"),
    (r"^gain above " + A + r" taxed at " + RATE + r" plus cess when sold$", "$1 से ऊपर के लाभ पर बेचते समय $2 और उपकर (cess)"),
    (r"^60% tax-free; the other 40% treated as taxed at ([\d.]+%) \(this site's reading\)$", "60% कर-मुक्त; बाकी 40% पर $1 कर माना गया (इस साइट की समझ)"),
    (r"^Tax before this step " + A + r", after it " + A + r" \(the (old regime|new regime)\): " + A + r"; its share of the plan’s saving is " + A + r"\.$",
     "इस क़दम से पहले कर $1, बाद में $2 ($3): $4; योजना की बचत में इसका हिस्सा $5 है।"),
    (r"^Tax before this step " + A + r", after it " + A + r" \(the (old regime|new regime)\): " + A + r"\.$", "इस क़दम से पहले कर $1, बाद में $2 ($3): $4।"),
    (r"^Locked until 60, (\d+) years away, so the value at your horizon would not all be reachable\.$",
     "60 तक बंद, जो $1 साल दूर है, इसलिए आपकी अवधि के अंत में पूरा मूल्य हाथ में नहीं होगा।"),
    (r"^Saves " + A + r" this year · you pay " + A + r" of premium$", "इस साल $1 बचाता है · आप $2 प्रीमियम भरते हैं"),
    (r"^(.+) \(room " + A + r"\): (.+)\.$", "$1 (जगह $2): $3।"),
    (r"^(\d+)-year lock-in is longer than your (\d+) years$", "$1 साल का लॉक-इन आपके $2 साल से लंबा है"),
    (r"^Old regime \(" + A + r" into its tax options\)$", "पुरानी व्यवस्था ($1 उसके कर-विकल्पों में)"),
    (r"^The old regime needs about <b>" + A + r"</b> more in deductions than you claim today to match the new regime\. Your unused limits add up to " + A + r", so it can be reached by using them\.$",
     "नई व्यवस्था के बराबर होने के लिए पुरानी व्यवस्था को आज के दावों से लगभग <b>$1</b> ज़्यादा कटौती चाहिए। आपकी बची सीमाएँ कुल $2 हैं, इसलिए उन्हें "
     "इस्तेमाल करके यह हो सकता है।"),
    (r"^The old regime needs about <b>" + A + r"</b> more in deductions than you claim today to match the new regime\. Your unused limits add up to " + A + r", so it cannot be reached with the limits alone\.$",
     "नई व्यवस्था के बराबर होने के लिए पुरानी व्यवस्था को आज के दावों से लगभग <b>$1</b> ज़्यादा कटौती चाहिए। आपकी बची सीमाएँ कुल $2 हैं, इसलिए सिर्फ़ "
     "सीमाओं से यह नहीं हो सकता।"),
    (r"^In the new regime no investment cuts tax except employer NPS, and it does not here \(the limit is " + A + r" or your amount is nil\)\.$",
     "नई व्यवस्था में नियोक्ता NPS के सिवा कोई निवेश कर नहीं घटाता, और यहाँ वह भी नहीं (सीमा $1 है या आपकी रकम शून्य है)।"),
    (r"^In the new regime no investment cuts tax except employer NPS; if your employer offers it, " + A + r" through salary would cut tax by " + A + r"\. Tick the employer-NPS box to include it\.$",
     "नई व्यवस्था में नियोक्ता NPS के सिवा कोई निवेश कर नहीं घटाता; नियोक्ता यह देता हो तो वेतन से $1 डालने पर कर $2 घटेगा। इसे शामिल करने के लिए "
     "नियोक्ता NPS वाला खाना चुनें।"),
    (r"^In the new regime only employer NPS helps: putting " + A + r" through salary cuts tax by " + A + r" \(room " + A + r" at 14% of basic pay less what you have\)\.$",
     "नई व्यवस्था में सिर्फ़ नियोक्ता NPS मदद करता है: वेतन से $1 डालने पर कर $2 घटता है (जगह $3, मूल वेतन का 14% घटा जो आपके पास है)।"),
    (r"^The old regime leaves you with the lower tax after this plan \(" + A + r" against " + A + r"\)\.$",
     "इस योजना के बाद पुरानी व्यवस्था में कर कम बचता है ($2 के मुक़ाबले $1)।"),
    (r"^The new regime leaves you with the lower tax \(" + A + r" against " + A + r" in the old regime even after investing\)\.$",
     "नई व्यवस्था में कर कम बचता है (पुरानी व्यवस्था में निवेश के बाद भी $2 के मुक़ाबले $1)।"),
    (r"^The new regime leaves you with the lower tax\.$", "नई व्यवस्था में कर कम बचता है।"),
    (r"^Moving to the old regime costs " + A + r" more than staying put before any of the moves; the saving above is after that\.$",
     "कोई क़दम उठाने से पहले पुरानी व्यवस्था में जाना वहीं रहने से $1 महँगा है; ऊपर की बचत उसके बाद की है।"),
    (r"^Government rate for (" + MON + r") to (" + MON + r") (\d{4})$", "$1 से $2 $3 की सरकारी दर"),
    (r"^These are not forecasts\. Change them above to see how the values move\. Worth after tax: PPF, Sukanya and EPF are tax-free; FD interest is taxed each year at ([\d.]+%) \(your tax rate on the next rupee, with cess\); ELSS and equity gains pay 12\.5% plus cess above ₹1\.25 lakh; 60% of NPS is tax-free and the rest is treated as taxed at that rate\. A later-life tax rate may be lower\.$",
     "ये भविष्यवाणियाँ नहीं हैं। मूल्य कैसे बदलते हैं यह देखने के लिए ऊपर इन्हें बदलें। कर के बाद मूल्य: PPF, सुकन्या और EPF कर-मुक्त हैं; FD के ब्याज "
     "पर हर साल $1 कर (अगले रुपये पर आपकी कर दर, उपकर समेत); ELSS और इक्विटी लाभ पर ₹1.25 लाख से ऊपर 12.5% और उपकर; NPS का 60% कर-मुक्त है और "
     "बाकी पर वही दर मानी गई है। बाद की उम्र में कर दर कम हो सकती है।"),
    (r"^Saving in the (old regime|new regime)$", "$1 में बचत"),
    (r"^Your plan can save " + EM + A + EM2 + r" of tax this year$", "आपकी योजना इस साल $1$2$3 कर बचा सकती है"),
    (r"^Putting " + A + r" here can cut about " + A + r" of tax this year in the (old|new) regime\.$",
     "यहाँ $1 लगाने से इस साल $3 व्यवस्था में लगभग $2 कर घट सकता है।"),
    (r"^Under the figures entered, this amount would not cut your tax this year in the new regime; only employer NPS helps there\.$",
     "डाले गए आँकड़ों पर यह रकम इस साल नई व्यवस्था में आपका कर नहीं घटाती; वहाँ सिर्फ़ नियोक्ता NPS मदद करता है।"),
    (r"^Under the figures entered, this amount would not cut your tax this year\.$", "डाले गए आँकड़ों पर यह रकम इस साल आपका कर नहीं घटाती।"),
    (r"^PPF and Sukanya Samriddhi: These were the rates for (.+?)\. Check the current rate on India Post or the National Savings Institute\.$",
     "PPF और सुकन्या समृद्धि: ये $1 की दरें थीं। मौजूदा दर India Post या National Savings Institute पर देखें।"),
    (r"^PPF and Sukanya Samriddhi: These were the rates for (.+?)\. Rates are reset every quarter; check the current rate on India Post or the National Savings Institute\.$",
     "PPF और सुकन्या समृद्धि: ये $1 की दरें थीं। दरें हर तिमाही बदलती हैं; मौजूदा दर India Post या National Savings Institute पर देखें।"),
    (r"^PPF and Sukanya Samriddhi: (.+)$", "PPF और सुकन्या समृद्धि: $1"),
    (r"^(" + MON + r") to (" + MON + r") (\d{4})$", "$1 से $2 $3"),
    (r"^My investment plan for tax: (.+)$", "कर के लिए मेरी निवेश योजना: $1"),
]

# Keys another Hindi page already translates: its wording is kept.
for _k in ("New regime tax", "NPS, 80CCD(1B)"):
    E.pop(_k, None)
