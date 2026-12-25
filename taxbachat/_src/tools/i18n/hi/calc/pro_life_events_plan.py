"""Hindi page hi/pro-life-events-plan/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pro_events.py (the form) and tools/_pro_steps.py (the steps bar), static/t/pro-events-page.js
with t/pro-events.js, t/pro-common.js, t/struct-common.js and t/leave-lib.js.

PRO_E holds the words the four planner pages of this chunk share (the steps bar and the pay fields); it is merged into
this page's E, and the other three pages (pro_retirement_plan, pro_scenario_compare, pro_plan_tracker) rely on it.
steps() makes the patterns for "label: ₹amount" lines (the "How this is worked out" lists), one per label, so no
pattern here is broad enough to take another page's text."""
import re

import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, Q

Y = C.TAX_YEAR
_SPECIAL = re.compile(r"([.^$*+?{}\[\]|()\\])")


def esc(s):
    """A literal for a regex both Python and JavaScript read the same way."""
    return _SPECIAL.sub(r"\\\1", s)


def steps(fixed=None, rx=()):
    """P entries for "label: ₹amount" lines: fixed is {English label: Hindi}, rx is [(regex for the label, Hindi with $n)]."""
    out = []
    for en, hi in (fixed or {}).items():
        out.append((r"^" + esc(en) + r": " + A + r"$", hi + ": $1"))
    for r_, hi in rx:
        out.append((r"^" + r_ + r": " + A + r"$", hi + ": $" + str(re.compile(r_).groups + 1)))
    return out


PAGE = dict(
    name="जीवन की घटनाओं की कर योजना",
    title=f"जीवन की घटनाओं की कर योजना, वेतनभोगियों के लिए, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="नौकरी बदलना, बोनस का समय, शहर बदलना, शादी, बच्चा, घर, माता-पिता की देखभाल, नौकरी छोड़ना या विदेश जाना: हर घटना का कर पर असर रुपयों में देखें।",
    blurb="इस साल हुई या होने वाली घटनाएँ चुनें और देखें कर में रुपयों में बदलाव, रखने वाले काग़ज़, तारीख़ें और जोखिम।",
    h1="जीवन की घटनाओं की कर योजना",
    lede="पेशेवर कर योजना का क़दम 6। इस साल जो घटनाएँ हुई हैं या होने वाली हैं, उन्हें चुनें और कुछ आँकड़े भरें। हर घटना के लिए आपको रुपयों में कर का "
         "बदलाव, रखने वाले काग़ज़, तारीख़ें और जोखिम मिलेंगे, और बचत के रुपयों के हिसाब से क्रम में लगे क़दम।",
    small="यह जानकारी है, सलाह नहीं। यह आपकी डाली जानकारी और इस साइट के अपने आँकड़ों पर बनी योजना है, आज के स्लैब और सीमाएँ मानकर। हर आँकड़ा आयकर विभाग के "
          "पोर्टल से मिलाएँ और कुछ करने से पहले किसी चार्टर्ड अकाउंटेंट से मिलें। " + SHORT,
    secs=[("इसे कैसे पढ़ें", [
        "हर चुनी घटना का एक कार्ड है, जिसमें इस साल कर का बदलाव है: घटना के साथ आपका कर घटा उसके बिना कर, बाक़ी सब वैसा ही रखकर। प्लस का निशान मतलब ज़्यादा कर।",
        "क़दम बचत के रुपयों के क्रम में हैं; क़दम एक-दूसरे पर असर डालते हैं, इसलिए योजना सारे काम के क़दम एक साथ लगाकर बनती है और बचत को उसी कुल से मिलाया जाता है। "
        "जो क़दम कर बढ़ाए, उसकी सलाह नहीं दी जाती और उसे महँगा दिखाया जाता है।",
        "ज़्यादातर कटौतियाँ सिर्फ़ पुरानी व्यवस्था में चलती हैं, इसलिए हर एक का फ़ायदा तभी है जब घटना के बाद वही व्यवस्था आपके लिए सस्ती हो।"]),
          ("यह पन्ना कौन से नियम लगाता है", [
        "दो नियोक्ता: साल में कुल पर एक मानक कटौती और एक छूट (rebate) मिलती है। हर नियोक्ता ऐसे कर काटता है मानो यही आपकी अकेली नौकरी हो, जब तक आप उसे पिछला वेतन "
        "और कर का ब्योरा न दें। कमी रिटर्न भरते समय भरनी होती है। (इस साइट के अपने पन्ने से; ब्योरे का मौजूदा फ़ॉर्म नंबर इस साइट के आँकड़ों में नहीं है, HR से पूछें।)",
        "शहर बदलने के बाद HRA: मिला HRA, किराया घटा मूल वेतन का 10%, और मूल वेतन का 50% (8 बड़े शहर) या 40%, इनमें सबसे कम, हर शहर के लिए महीने-दर-महीने। (इस साइट के HRA पन्ने से।)",
        "गृह ऋण: अपने रहने वाले घर पर ₹2 लाख तक ब्याज, मूलधन और स्टांप शुल्क 80C की ₹1.5 लाख की सीमा में, सिर्फ़ पुरानी व्यवस्था। किराये के घर में सच में रहते हों तो HRA "
        "और ऋण दोनों माँगे जा सकते हैं। पहली बार ख़रीदने वालों की कटौतियाँ (80EE और 80EEA, अब धारा 130 और 131) नए ऋणों के लिए बंद हैं। (स्टांप शुल्क का 80C में होना "
        "अधिनियम की आम समझ से बताया गया है और इस साइट के आँकड़ों में नहीं है, पक्का कर लें।)",
        "ग्रेच्युटी और छुट्टी: ग्रेच्युटी पूरे करियर में ₹20 लाख, 15 ÷ 26 × आख़िरी मूल वेतन × साल, और मिली रक़म, इनमें सबसे कम तक कर-मुक्त है। नौकरी छोड़ने पर छुट्टी का "
        "नक़दीकरण नक़द, करियर में ₹25 लाख और 10 महीने के औसत वेतन में सबसे कम तक कर-मुक्त है। (छुट्टी के दिनों की सीमा यहाँ नहीं गिनी जाती।)",
        "पाँच साल से पहले PF: नियोक्ता का हिस्सा और ब्याज कर योग्य हैं, और ₹50,000 या ज़्यादा पर 10% TDS लगता है। PF को नए नियोक्ता के यहाँ ले जाने से नौकरी लगातार गिनी जाती है।",
        "बकाया (arrears): पिछले वेतन पर राहत यहाँ उपकर के साथ मोटे तौर पर निकाली जाती है; Form 39 जैसे आँकड़ों के लिए बकाया राहत कैलकुलेटर देखें।",
        "निवास: 182 दिन होने पर आप निवासी हैं; 60 दिन और पिछले चार साल में 365 दिन होने पर भी, सिवाय विदेश में नौकरी के लिए जाने वाले नागरिक के (उसके लिए सिर्फ़ 182)। "
        "(120 दिन और माने गए निवासी के नियम यहाँ नहीं गिने जाते।)"]),
          ("सवाल", [
        "क्या मेरा डेटा कहीं भेजा जाता है? नहीं। गणना आपके ब्राउज़र में होती है। आँकड़े सिर्फ़ इसी ब्राउज़र में रखे जाते हैं, ताकि योजना के दूसरे पन्ने उन्हें फिर इस्तेमाल कर सकें।",
        "कोई क़दम बेकार क्यों दिखता है? क्योंकि घटना के बाद आपके लिए नई व्यवस्था सस्ती है, या सीमा पहले ही भर चुकी है। दोनों बातें दिखाई जाती हैं।",
        "पति/पत्नी और परिवार की योजना कहाँ है? परिवार और 3 साल वाले क़दम पर, जो किराया, ऋण और स्वास्थ्य बीमा घर के सदस्यों में बाँटता है।"])])

# ---- shared by the four planner pages of this chunk: the steps bar (tools/_pro_steps.py) and the pay fields
PRO_E = {
    "Professional tax planning:": "पेशेवर कर योजना:", "Professional tax planning steps": "पेशेवर कर योजना के क़दम",
    "1 Restructure salary": "1 वेतन ढाँचा बदलें", "2 Month by month": "2 महीने-दर-महीने", "3 Family and 3 years": "3 परिवार और 3 साल",
    "4 Where to invest": "4 कहाँ निवेश करें", "5 Other income": "5 दूसरी आय", "6 Life events": "6 जीवन की घटनाएँ",
    "7 Retirement": "7 रिटायरमेंट", "8 Your full report": "8 आपकी पूरी रिपोर्ट", "Planner tools:": "योजना के औज़ार:",
    "Compare scenarios": "स्थितियों की तुलना", "Track the year": "साल पर नज़र",
    "Your pay, a year": "आपका साल का वेतन", "Yearly pay package (CTC)": "साल का वेतन पैकेज (CTC)",
    "Everything in the offer, bonus included": "ऑफ़र में सब कुछ, बोनस समेत",
    "Basic pay with DA": "मूल वेतन DA समेत", "HRA you receive": "आपको मिलने वाला HRA", "Employer PF": "नियोक्ता PF",
    "Part of the package, not paid to you": "पैकेज का हिस्सा, आपको नहीं मिलता", "Gratuity in the package": "पैकेज में ग्रेच्युटी",
    "Not paid out while you work": "नौकरी के दौरान नहीं मिलती", "Your own PF and VPF": "आपका अपना PF और VPF",
    "Rent paid a year": "साल में दिया किराया", "Years": "साल", "Regime you use now": "अभी आपकी व्यवस्था", "Cheaper": "जो सस्ती हो",
    "Health premium: you, spouse and children": "स्वास्थ्य बीमा प्रीमियम: आप, पति/पत्नी और बच्चे", "Paid in the year": "साल में भरा",
    "Health premium: your parents": "स्वास्थ्य बीमा प्रीमियम: आपके माता-पिता", "Other 80C": "दूसरा 80C",
    "Over ₹50,000 counts under 80CCD(1), within the 80C limit (now sections 124 and 123)":
        "₹50,000 से ऊपर 80CCD(1) में गिना जाता है, 80C की सीमा के भीतर (अब धारा 124 और 123)",
    "Your own NPS (80CCD(1B))": "आपका अपना NPS (80CCD(1B))",
    "PPF, ELSS, life insurance, tuition; not your PF. 80C is now section 123": "PPF, ELSS, जीवन बीमा, ट्यूशन फ़ीस; आपका PF नहीं। 80C अब धारा 123 है",
    "Information, not advice. Assumes today’s slabs and limits.": "यह जानकारी है, सलाह नहीं। आज के स्लैब और सीमाएँ मानी गई हैं।",
    "Gross pay used for tax": "कर के लिए गिना गया कुल वेतन",
    "old regime": "पुरानी व्यवस्था", "new regime": "नई व्यवस्था",
}

W = {
    "old regime": "पुरानी व्यवस्था", "new regime": "नई व्यवस्था", "home finished": "घर पूरा हुआ",
    "not claimed this year: the home is not finished": "इस साल नहीं माँगा: घर पूरा नहीं हुआ",
    "not counted until the home is finished": "घर पूरा होने तक नहीं गिना जाता",
    "8 big cities, 50% of basic": "8 बड़े शहर, मूल वेतन का 50%", "elsewhere, 40% of basic": "बाक़ी जगह, मूल वेतन का 40%",
    "resident": "निवासी", "non-resident": "अनिवासी", "this": "इस", "next": "अगले",
    "more this year than next": "अगले साल से इस साल ज़्यादा", "less this year than next": "अगले साल से इस साल कम",
    "none this year": "इस साल कोई नहीं",
}

# The life events, the levers and their papers, dates and risks (static/t/pro-events.js)
_DOCS = {
    "Insurer’s premium receipt or certificate; Proof of payment by bank, card or UPI (not cash); Marriage or birth certificate for the insurer’s records":
        "बीमा कंपनी की प्रीमियम रसीद या प्रमाणपत्र; बैंक, कार्ड या UPI से भुगतान का सबूत (नक़द नहीं); बीमा कंपनी के रिकॉर्ड के लिए शादी या जन्म प्रमाणपत्र",
    "Premium receipt in your parents’ names; Proof you paid it from your own account; Parents’ dates of birth":
        "माता-पिता के नाम की प्रीमियम रसीद; अपने खाते से भुगतान का सबूत; माता-पिता की जन्मतिथि",
    "A specialist’s prescription naming the disease; Treatment bills; Insurance claim settlement letter, if any":
        "बीमारी का नाम लिखा विशेषज्ञ का पर्चा; इलाज के बिल; बीमा दावे के निपटारे का पत्र, अगर हो",
    "Girl’s birth certificate; Your and your guardian ID and address proof; Deposit receipts or passbook":
        "बेटी का जन्म प्रमाणपत्र; आपका और अभिभावक का पहचान और पते का सबूत; जमा की रसीदें या पासबुक",
    "Lender’s interest and principal certificate; Sale deed, with the names of the owners and the share; Stamp duty and registration receipts; Possession or completion certificate":
        "ऋणदाता का ब्याज और मूलधन प्रमाणपत्र; बिक्री विलेख (sale deed), मालिकों के नाम और हिस्से के साथ; स्टांप शुल्क और रजिस्ट्रेशन की रसीदें; क़ब्ज़े या निर्माण पूरा होने का प्रमाणपत्र",
    "UAN linked to Aadhaar, PAN and bank account; Transfer claim made on the EPFO member portal":
        "आधार, PAN और बैंक खाते से जुड़ा UAN; EPFO सदस्य पोर्टल पर किया गया ट्रांसफ़र दावा",
    "Form 16 or the final pay slip and tax statement from the old employer; The previous-salary details form for the new employer (Form 12B in the old numbering; ask HR for the current form)":
        "पुराने नियोक्ता से Form 16 या आख़िरी वेतन पर्ची और कर विवरण; नए नियोक्ता के लिए पिछले वेतन के ब्योरे का फ़ॉर्म (पुरानी गिनती में Form 12B; मौजूदा फ़ॉर्म HR से पूछें)",
    "The bonus letter or the HR payout calendar": "बोनस का पत्र या HR का भुगतान कैलेंडर",
    "Form 39 for arrears received in tax year 2026-27 onwards (Form 10E for 2025-26 and earlier); Statement of the arrears by year; Your income and tax for each earlier year":
        "कर वर्ष 2026-27 और आगे मिले बकाये के लिए Form 39 (2025-26 और पहले के लिए Form 10E); साल-वार बकाये का विवरण; हर पिछले साल की आपकी आय और कर",
    "Form 16 from each employer; Final settlement and relieving letter from the old employer; Offer letter showing the joining bonus and its repayment terms; Notice-pay recovery statement, if any":
        "हर नियोक्ता से Form 16; पुराने नियोक्ता से फ़ाइनल सेटलमेंट और रिलीविंग लेटर; जॉइनिंग बोनस और उसे लौटाने की शर्तों वाला ऑफ़र लेटर; नोटिस पे वसूली का विवरण, अगर हो",
    "Bonus letter showing the amount and the payout month; Pay slip for the month paid":
        "रक़म और भुगतान का महीना दिखाने वाला बोनस पत्र; भुगतान वाले महीने की वेतन पर्ची",
    "Rent agreement or signed rent receipts for each home; Bank transfer record each month; Landlord’s PAN if rent is over ₹1 lakh a year; Updated Form 124 for your employer":
        "हर घर का किराया समझौता या दस्तख़त वाली किराया रसीदें; हर महीने बैंक ट्रांसफ़र का रिकॉर्ड; किराया साल में ₹1 लाख से ज़्यादा हो तो मकान मालिक का PAN; नियोक्ता के लिए नया Form 124",
    "Marriage certificate; Insurer’s endorsement adding your spouse; Spouse’s PAN, for later joint planning":
        "शादी का प्रमाणपत्र; पति/पत्नी को जोड़ने का बीमा कंपनी का पृष्ठांकन; बाद की साझा योजना के लिए पति/पत्नी का PAN",
    "Birth certificate; Insurer’s endorsement for the child; Sukanya Samriddhi account papers, if a daughter":
        "जन्म प्रमाणपत्र; बच्चे के लिए बीमा कंपनी का पृष्ठांकन; बेटी हो तो सुकन्या समृद्धि खाते के काग़ज़",
    "Sanction letter and loan statements; Interest and principal certificate from the lender; Sale deed and registration receipts; Possession letter; Rent agreement and receipts for the months you still pay rent":
        "मंज़ूरी पत्र और ऋण विवरण; ऋणदाता से ब्याज और मूलधन प्रमाणपत्र; बिक्री विलेख और रजिस्ट्रेशन की रसीदें; क़ब्ज़े का पत्र; जिन महीनों में अभी किराया देते हैं उनका किराया समझौता और रसीदें",
    "Premium receipts in your parents’ names; Bank record that you paid; Treatment bills and a specialist’s prescription, for 80DDB; Parents’ proof of age":
        "माता-पिता के नाम की प्रीमियम रसीदें; आपके भुगतान का बैंक रिकॉर्ड; 80DDB के लिए इलाज के बिल और विशेषज्ञ का पर्चा; माता-पिता की उम्र का सबूत",
    "Full-and-final settlement statement; Gratuity and leave encashment calculation sheets; Form 16 for the months worked; PF withdrawal or transfer acknowledgment; Form 39 for arrears relief (Form 10E for 2025-26 and earlier)":
        "फ़ुल एंड फ़ाइनल सेटलमेंट विवरण; ग्रेच्युटी और छुट्टी नक़दीकरण की गणना; काम वाले महीनों का Form 16; PF निकासी या ट्रांसफ़र की पावती; बकाया राहत के लिए Form 39 (2025-26 और पहले के लिए Form 10E)",
    "Passport stamps and travel record for each day; Employment letter for work abroad; Updated KYC and NRE/NRO account papers; Tax residency certificate, if the country you move to asks for one":
        "हर दिन के पासपोर्ट ठप्पे और यात्रा रिकॉर्ड; विदेश में नौकरी का पत्र; नया KYC और NRE/NRO खाते के काग़ज़; कर निवास प्रमाणपत्र, अगर नया देश माँगे",
}
_RISKS = {
    "Old regime only. Cash payments do not count, except the ₹5,000 check-up. An employer’s group cover is not your premium and does not count.":
        "सिर्फ़ पुरानी व्यवस्था। नक़द भुगतान नहीं गिना जाता, ₹5,000 की जाँच को छोड़कर। नियोक्ता का ग्रुप बीमा आपका प्रीमियम नहीं है और नहीं गिना जाता।",
    "Old regime only. Pay it from your own account, not your parents’. A parent of 60 or older with no insurance can use up to ₹50,000 of medical bills instead (see the 80D medical bills page).":
        "सिर्फ़ पुरानी व्यवस्था। भुगतान अपने खाते से करें, माता-पिता के खाते से नहीं। 60 या ज़्यादा उम्र के माता-पिता का बीमा न हो तो उसकी जगह ₹50,000 तक के इलाज के बिल गिने जा सकते हैं (80D इलाज के बिल वाला पन्ना देखें)।",
    "Old regime only, and only if you are resident in India. Only the listed diseases count; ordinary hospital bills do not. The parent must depend on you.":
        "सिर्फ़ पुरानी व्यवस्था, और सिर्फ़ तब जब आप भारत के निवासी हों। सिर्फ़ सूची की बीमारियाँ गिनी जाती हैं; अस्पताल के आम बिल नहीं। माता-पिता आप पर निर्भर होने चाहिए।",
    "Old regime only for the deduction. The money is locked: the account matures 21 years after opening, with limited early withdrawals. Room under 80C is shared with PF, life insurance and tuition.":
        "कटौती सिर्फ़ पुरानी व्यवस्था में। पैसा बंद रहता है: खाता खुलने के 21 साल बाद पूरा होता है, बीच में सीमित निकासी। 80C की जगह PF, जीवन बीमा और ट्यूशन फ़ीस के साथ साझा है।",
    "Old regime only. Interest before possession is claimed in five equal parts from the year the home is finished or bought. Selling within five years undoes the 80C claim (check the rule for your case). The loan, the home and the repayments should be in your own name.":
        "सिर्फ़ पुरानी व्यवस्था। क़ब्ज़े से पहले का ब्याज घर पूरा होने या ख़रीदने वाले साल से पाँच बराबर हिस्सों में माँगा जाता है। पाँच साल के भीतर बेचने पर 80C का दावा पलट जाता है (अपने मामले का नियम देखें)। ऋण, घर और किस्तें आपके अपने नाम पर होनी चाहिए।",
    "Only works if you join a new employer, or the account earns interest and you can wait. Interest on your contributions above ₹2.5 lakh a year is taxed each year anyway. Leaving because of ill-health or a closed business keeps the withdrawal tax-free even before five years.":
        "यह तभी चलता है जब आप नई नौकरी पकड़ें, या खाते में ब्याज मिलता रहे और आप रुक सकें। साल में ₹2.5 लाख से ऊपर के आपके योगदान का ब्याज हर साल वैसे भी कर योग्य है। बीमारी या कारोबार बंद होने से नौकरी छूटे तो पाँच साल से पहले भी निकासी कर-मुक्त रहती है।",
    "If you enter no previous salary, each employer’s tax is too low and you owe the gap, with interest, at filing. Do not claim the standard deduction twice. A joining bonus with a clawback is taxed when paid, even if you later repay it.":
        "पिछला वेतन न बताएँ तो हर नियोक्ता का काटा कर कम पड़ता है और कमी आपको रिटर्न भरते समय ब्याज के साथ भरनी होती है। मानक कटौती दो बार न माँगें। लौटाने की शर्त वाला जॉइनिंग बोनस मिलते समय ही कर योग्य है, चाहे बाद में लौटाना पड़े।",
    "Deferring pay is your employer’s call, and a deferred bonus can be lost or cut. Tax is on the year it is paid or due, not the year it is earned.":
        "वेतन आगे खिसकाना नियोक्ता का फ़ैसला है, और टला हुआ बोनस कट या ख़त्म हो सकता है। कर उस साल लगता है जब पैसा मिले या देय हो, कमाने वाले साल में नहीं।",
    "Only the rent you actually pay counts, and only in the old regime. A move from a big city to a smaller one cuts the HRA cap from 50% to 40% of basic pay.":
        "सिर्फ़ असल में दिया किराया गिना जाता है, और सिर्फ़ पुरानी व्यवस्था में। बड़े शहर से छोटे शहर जाने पर HRA की सीमा मूल वेतन के 50% से घटकर 40% हो जाती है।",
    "Do not claim the same premium or the same rent twice in the household. Income on gifts to your spouse is clubbed with yours.":
        "घर में एक ही प्रीमियम या एक ही किराया दो बार न माँगें। पति/पत्नी को दिए उपहार से हुई आय आपकी आय में जोड़ी जाती है।",
    "Deductions work only in the old regime. The 80C limit is shared with PF, life insurance and home-loan principal.":
        "कटौतियाँ सिर्फ़ पुरानी व्यवस्था में चलती हैं। 80C की सीमा PF, जीवन बीमा और गृह ऋण के मूलधन के साथ साझा है।",
    "Old regime only. Stamp duty inside 80C is stated from the Act as commonly understood and is not in this site’s data: confirm it. Selling within five years undoes the 80C claim (check the rule for your case).":
        "सिर्फ़ पुरानी व्यवस्था। स्टांप शुल्क का 80C में होना अधिनियम की आम समझ से बताया गया है और इस साइट के आँकड़ों में नहीं है: पक्का कर लें। पाँच साल के भीतर बेचने पर 80C का दावा पलट जाता है (अपने मामले का नियम देखें)।",
    "Old regime only. Pay the premium from your own account. 80DDB is only for the listed serious diseases and for a dependent parent.":
        "सिर्फ़ पुरानी व्यवस्था। प्रीमियम अपने खाते से भरें। 80DDB सिर्फ़ सूची की गंभीर बीमारियों और आश्रित माता-पिता के लिए है।",
    "Gratuity from earlier jobs counts against the same ₹20 lakh career limit; leave encashment against ₹25 lakh. Withdrawing PF before five years makes part of it taxable and can break your service count.":
        "पिछली नौकरियों की ग्रेच्युटी उसी ₹20 लाख की करियर सीमा में गिनी जाती है; छुट्टी नक़दीकरण ₹25 लाख में। पाँच साल से पहले PF निकालने से उसका एक हिस्सा कर योग्य हो जाता है और नौकरी की गिनती टूट सकती है।",
    "Being off by a few days around 182 changes the whole year’s tax treatment. Foreign income is taxed in India while you are resident: relief under a tax treaty may apply. Mid-year departures need Form 16 for the months in India.":
        "182 के आसपास कुछ दिनों की चूक पूरे साल का कर बदल देती है। निवासी रहते हुए विदेशी आय पर भारत में कर लगता है: कर संधि (tax treaty) से राहत मिल सकती है। साल के बीच जाने पर भारत वाले महीनों का Form 16 चाहिए।",
}

E = dict(PRO_E)
E.update({
    # the form (tools/pro_events.py)
    "Gross pay used for tax = CTC less employer PF, employer NPS above its limit stays taxable, and gratuity.":
        "कर के लिए कुल वेतन = CTC घटा नियोक्ता PF और ग्रेच्युटी; सीमा से ऊपर का नियोक्ता NPS कर योग्य रहता है।",
    "Everything in the offer, bonus included. After a job switch, the new employer’s package": "ऑफ़र में सब कुछ, बोनस समेत। नौकरी बदलने के बाद, नए नियोक्ता का पैकेज",
    "For the HRA and employer NPS limits": "HRA और नियोक्ता NPS की सीमाओं के लिए",
    "Rent, you and your claims": "किराया, आप और आपके दावे",
    "Tick the events below that are planned or have happened this tax year. Events that are not ticked are ignored.":
        "नीचे वे घटनाएँ चुनें जो इस कर वर्ष में हुई हैं या होने वाली हैं। जो नहीं चुनी गईं, उन्हें छोड़ दिया जाता है।",
    "Before any move": "शहर बदलने से पहले", "City you live in now": "अभी आप किस शहर में रहते हैं",
    "Home-loan interest a year (a home you already have)": "साल का गृह ऋण ब्याज (आपका पहले से मौजूद घर)",
    "Your share, the part you claim": "आपका हिस्सा, जितना आप माँगते हैं",
    "Home-loan principal a year (a home you already have)": "साल का गृह ऋण मूलधन (आपका पहले से मौजूद घर)",
    "Job switch in the middle of the year": "साल के बीच में नौकरी बदलना",
    "I am changing, or changed, my employer this year": "मैं इस साल नौकरी बदल रहा हूँ, या बदल चुका हूँ",
    "Months with the old employer this year": "इस साल पुराने नियोक्ता के साथ महीने", "1 to 11": "1 से 11",
    "Salary the old employer paid you this year": "इस साल पुराने नियोक्ता से मिला वेतन",
    "Blank: the same rate as the package above for those months": "खाली: उन महीनों के लिए ऊपर वाले पैकेज की दर से",
    "I gave (or will give) the new employer my previous salary and tax details": "मैंने नए नियोक्ता को पिछले वेतन और कर का ब्योरा दिया है (या दूँगा)",
    "Without them each employer deducts tax as if it were your only job": "इनके बिना हर नियोक्ता ऐसे कर काटता है मानो यही आपकी अकेली नौकरी हो",
    "Joining bonus": "जॉइनिंग बोनस", "On top of the package above": "ऊपर वाले पैकेज के अलावा",
    "The joining bonus has to be repaid if I leave within a set time": "तय समय के भीतर नौकरी छोड़ूँ तो जॉइनिंग बोनस लौटाना होगा",
    "Notice pay you pay the old employer": "पुराने नियोक्ता को दिया नोटिस पे", "Recovered from your final settlement": "फ़ाइनल सेटलमेंट में से वसूला गया",
    "Bonus or increment timing": "बोनस या बढ़ोतरी का समय", "A bonus or increment is due, or could move between years": "बोनस या बढ़ोतरी आने वाली है, या साल बदल सकती है",
    "Bonus or incentive, on top of the package above": "बोनस या इंसेंटिव, ऊपर वाले पैकेज के अलावा",
    "I can choose whether it is paid this year or next": "मैं चुन सकता हूँ कि यह इस साल मिले या अगले साल",
    "Pay rise next year, %": "अगले साल वेतन बढ़ोतरी, %", "Used for next year’s pay": "अगले साल के वेतन के लिए",
    "Month the rise starts this year": "इस साल बढ़ोतरी किस महीने से", "1 = April, 4 = July, 10 = January; blank: no rise this year":
        "1 = अप्रैल, 4 = जुलाई, 10 = जनवरी; खाली: इस साल बढ़ोतरी नहीं",
    "Moving to another city": "दूसरे शहर जाना", "I am moving to another city": "मैं दूसरे शहर जा रहा हूँ",
    "Months in the new city this year": "इस साल नए शहर में महीने", "Rent in the new city, a year": "नए शहर में साल का किराया",
    "The yearly figure, even if you pay it for fewer months": "सालाना आँकड़ा, चाहे आप कम महीने दें", "New city": "नया शहर",
    "Marriage": "शादी", "I am getting, or got, married this year": "इस साल मेरी शादी हो रही है, या हो चुकी है",
    "Your spouse’s income a year": "पति/पत्नी की साल की आय", "Blank or 0 if none": "न हो तो खाली या 0", "Your spouse’s age": "पति/पत्नी की उम्र",
    "New child": "नया बच्चा", "A child is born, or comes into the family, this year": "इस साल बच्चा पैदा हुआ या परिवार में आया",
    "A daughter under 10 (Sukanya Samriddhi can be opened)": "10 साल से कम की बेटी (सुकन्या समृद्धि खुल सकता है)",
    "Sukanya Samriddhi deposit this year": "इस साल सुकन्या समृद्धि में जमा",
    "₹250 to ₹1.5 lakh a year. Blank: fill your 80C room": "साल में ₹250 से ₹1.5 लाख। खाली: 80C की बची जगह भरें",
    "Buying a home": "घर ख़रीदना", "I am buying a home with a loan this year": "मैं इस साल ऋण लेकर घर ख़रीद रहा हूँ",
    "Loan amount": "ऋण की रक़म", "Interest rate, % a year": "ब्याज दर, साल का %", "Loan term, years": "ऋण की अवधि, साल",
    "Months of EMI paid this year": "इस साल भरी EMI के महीने", "0 to 12": "0 से 12",
    "The home is finished and in my name this year": "इस साल घर पूरा हो गया और मेरे नाम पर है",
    "Interest before possession is claimed in five equal parts from the year it is finished": "क़ब्ज़े से पहले का ब्याज घर पूरा होने वाले साल से पाँच बराबर हिस्सों में माँगा जाता है",
    "Months you still pay rent this year": "इस साल कितने महीने अभी किराया देंगे", "0 to 12; blank means all 12": "0 से 12; खाली का मतलब सारे 12",
    "Counts inside your 80C limit in the old regime": "पुरानी व्यवस्था में आपकी 80C सीमा के भीतर गिना जाता है",
    "Parents moving in, or needing care": "माता-पिता साथ रहने आ रहे हैं, या देखभाल चाहिए",
    "My parents are moving in, or need medical care": "मेरे माता-पिता साथ रहने आ रहे हैं, या उन्हें इलाज चाहिए",
    "Health premium you will pay for your parents this year": "इस साल माता-पिता के लिए भरा जाने वाला स्वास्थ्य बीमा प्रीमियम",
    "Blank: the full limit": "खाली: पूरी सीमा", "Treatment cost of a listed serious disease this year": "इस साल सूची की किसी गंभीर बीमारी के इलाज का ख़र्च",
    "Cancer, kidney failure, neurological diseases and the like, for a dependent parent": "कैंसर, किडनी फ़ेल होना, तंत्रिका रोग वग़ैरह, आश्रित माता-पिता के लिए",
    "Of that, paid back by insurance or your employer": "इसमें से बीमा या नियोक्ता ने लौटाया",
    "Leaving a job or a sabbatical": "नौकरी छोड़ना या लंबी छुट्टी", "I am leaving a job, or taking a break, this year": "मैं इस साल नौकरी छोड़ रहा हूँ, या ब्रेक ले रहा हूँ",
    "Months you are paid this year": "इस साल कितने महीने वेतन मिलेगा", "Years of service with this employer": "इस नियोक्ता के साथ नौकरी के साल",
    "As served, e.g. 4.5 for four and a half years. Counted for you: a part year over six months is a full year if your employer is covered by the gratuity law, completed years only if not":
        "जितनी नौकरी की, जैसे साढ़े चार साल के लिए 4.5। गिनती आपके लिए होती है: नियोक्ता ग्रेच्युटी क़ानून में आता हो तो छह महीने से ज़्यादा का हिस्सा पूरा साल, वरना सिर्फ़ पूरे साल",
    "Last monthly basic pay with DA": "आख़िरी महीने का मूल वेतन DA समेत", "My employer is covered by the gratuity law": "मेरा नियोक्ता ग्रेच्युटी क़ानून में आता है",
    "Most private employers with 10 or more staff are": "10 या ज़्यादा कर्मचारियों वाले ज़्यादातर निजी नियोक्ता आते हैं",
    "Leave encashment received": "मिला छुट्टी नक़दीकरण", "Provident fund taken out": "निकाला गया भविष्य निधि (PF)", "Your whole payout": "आपकी पूरी रक़म",
    "Of that, employer share and interest": "इसमें से नियोक्ता का हिस्सा और ब्याज",
    "The part that is taxed if you have under 5 years of service": "5 साल से कम नौकरी हो तो कर योग्य हिस्सा",
    "Years of continuous service for the PF": "PF के लिए लगातार नौकरी के साल", "Counting earlier jobs whose PF you transferred": "उन पिछली नौकरियों समेत जिनका PF ट्रांसफ़र किया",
    "Arrears (back pay) paid to you this year": "इस साल मिला बकाया (पिछला वेतन)", "For an earlier year": "किसी पिछले साल का",
    "Your taxable income in that earlier year": "उस पिछले साल आपकी कर योग्य आय",
    "Without the arrears. Needs the year before this one to be 2024-25 or later": "बकाये के बिना। इससे पिछला साल 2024-25 या बाद का होना चाहिए",
    "Moving abroad": "विदेश जाना", "I am moving, or moved, abroad this year": "मैं इस साल विदेश जा रहा हूँ, या जा चुका हूँ",
    "Months you were in India this tax year": "इस कर वर्ष में भारत में महीने",
    "0 to 12; your salary for these months is Indian salary": "0 से 12; इन महीनों का वेतन भारतीय वेतन है",
    "Days in India this tax year": "इस कर वर्ष में भारत में दिन", "1 April to 31 March": "1 अप्रैल से 31 मार्च",
    "Days in India in the four years before": "पिछले चार साल में भारत में दिन", "Add up all four": "चारों का जोड़",
    "I am an Indian citizen leaving India for work abroad": "मैं भारतीय नागरिक हूँ और विदेश में नौकरी के लिए भारत छोड़ रहा हूँ",
    "Salary you earn abroad this year": "इस साल विदेश में कमाया वेतन", "In rupees; taxed in India only if you stay resident": "रुपयों में; भारत में कर तभी, जब आप निवासी रहें",
    "Your life events plan": "आपकी जीवन घटनाओं की योजना",
    # results (static/t/pro-events-page.js)
    "Enter your pay and tick an event to see your plan.": "अपनी योजना देखने के लिए अपना वेतन डालें और कोई घटना चुनें।",
    "Enter your yearly pay package (CTC) to start.": "शुरू करने के लिए अपना साल का वेतन पैकेज (CTC) डालें।",
    "Choose at least one life event.": "कम से कम एक घटना चुनें।",
    "Tax change by event": "हर घटना से कर में बदलाव", "Change": "बदलाव", "Tax with it": "इसके साथ कर",
    "Your tax today, with no event": "आज आपका कर, बिना किसी घटना के", "All events together": "सारी घटनाएँ एक साथ",
    "Actions, ranked by rupees saved": "क़दम, बचत के रुपयों के क्रम में", "Each event": "हर घटना",
    "How this is worked out": "यह कैसे निकाला गया", "no change": "कोई बदलाव नहीं",
    "No action cuts your tax this year": "इस साल कोई क़दम आपका कर नहीं घटाता",
    "<p>No action cuts your tax under the figures entered. Either the new regime is cheaper for you after the events, or the limits are already used.</p>":
        "<p>डाले गए आँकड़ों पर कोई क़दम आपका कर नहीं घटाता। या तो घटनाओं के बाद नई व्यवस्था आपके लिए सस्ती है, या सीमाएँ पहले ही भर चुकी हैं।</p>",
    "No action cuts your tax under the figures entered. Either the new regime is cheaper for you after the events, or the limits are already used.":
        "डाले गए आँकड़ों पर कोई क़दम आपका कर नहीं घटाता। या तो घटनाओं के बाद नई व्यवस्था आपके लिए सस्ती है, या सीमाएँ पहले ही भर चुकी हैं।",
    "CTC less employer PF and gratuity": "CTC घटा नियोक्ता PF और ग्रेच्युटी", "Tax after the events and the actions": "घटनाओं और क़दमों के बाद कर",
    "Table: (scrollable)": "तालिका (स्क्रॉल करें)", "Tax change by event (scrollable)": "हर घटना से कर में बदलाव (स्क्रॉल करें)",
    # the events (static/t/pro-events.js)
    "Parents moving in or needing care": "माता-पिता साथ रहने आ रहे हैं या देखभाल चाहिए",
    "Claim the home-loan interest, principal and stamp duty": "गृह ऋण का ब्याज, मूलधन और स्टांप शुल्क माँगें",
    "Keep the PF in the account instead of withdrawing it": "PF निकालने की जगह खाते में रहने दें",
    "Give the new employer your previous salary and tax details": "नए नियोक्ता को पिछला वेतन और कर का ब्योरा दें",
    "Claim relief for the arrears (section 157, old section 89(1))": "बकाये पर राहत माँगें (धारा 157, पुरानी धारा 89(1))",
    "A limit of its own for your parents: ₹25,000, or ₹50,000 if either parent is 60 or older. It adds to your family limit. Pay the premium yourself.":
        "माता-पिता के लिए अलग सीमा: ₹25,000, या कोई भी 60 या ज़्यादा का हो तो ₹50,000। यह आपकी परिवार वाली सीमा के ऊपर है। प्रीमियम ख़ुद भरें।",
    "What you spend treating a listed disease for a dependent parent comes off income, up to ₹40,000 or ₹1 lakh for a patient of 60 or older, less anything insurance or your employer paid back.":
        "आश्रित माता-पिता की सूची वाली बीमारी के इलाज का ख़र्च आय से घटता है, ₹40,000 तक, या 60 या ज़्यादा उम्र के मरीज़ के लिए ₹1 लाख तक, बीमा या नियोक्ता ने जो लौटाया उसे घटाकर।",
    "For a daughter under 10: ₹250 to ₹1.5 lakh a year for 15 years. Deposits count for 80C in the old regime inside the ₹1.5 lakh limit shared with your PF; interest and the maturity amount are tax-free in both regimes.":
        "10 साल से कम की बेटी के लिए: 15 साल तक साल में ₹250 से ₹1.5 लाख। जमा पुरानी व्यवस्था में आपके PF के साथ साझा ₹1.5 लाख की 80C सीमा में गिने जाते हैं; ब्याज और पूरी होने पर मिली रक़म दोनों व्यवस्थाओं में कर-मुक्त हैं।",
    "Give your employer the loan certificate and the sale papers in Form 124 (the old Form 12BB), or claim at filing. Interest on a home you live in is capped at ₹2 lakh including any other home loan; principal and stamp duty sit inside the ₹1.5 lakh 80C limit.":
        "नियोक्ता को ऋण प्रमाणपत्र और ख़रीद के काग़ज़ Form 124 (पुराना Form 12BB) में दें, या रिटर्न भरते समय माँगें। अपने रहने वाले घर का ब्याज किसी भी दूसरे गृह ऋण समेत ₹2 लाख तक सीमित है; मूलधन और स्टांप शुल्क 80C की ₹1.5 लाख की सीमा में आते हैं।",
    "Under 5 years of service, the employer’s share and the interest you withdraw are taxed. Transferring the account to the next employer with your UAN, instead of withdrawing, keeps service continuous, and the balance is tax-free after five years in total.":
        "5 साल से कम नौकरी पर निकाला गया नियोक्ता का हिस्सा और ब्याज कर योग्य है। निकालने की जगह UAN से खाता अगले नियोक्ता के यहाँ ट्रांसफ़र करने से नौकरी लगातार गिनी जाती है, और कुल पाँच साल के बाद रक़म कर-मुक्त है।",
    "The standard deduction (₹75,000 in the new regime, ₹50,000 in the old) and the rebate are counted once, on the total of both jobs. Each employer’s own Form 16 may show them, so add the two Form 16s together and claim them once.":
        "मानक कटौती (नई व्यवस्था में ₹75,000, पुरानी में ₹50,000) और छूट (rebate) दोनों नौकरियों के कुल पर एक ही बार गिनी जाती हैं। हर नियोक्ता का अपना Form 16 इन्हें दिखा सकता है, इसलिए दोनों Form 16 जोड़ें और इन्हें एक ही बार माँगें।",
    "Before the first payroll at the new employer: hand over the previous salary and tax details":
        "नए नियोक्ता के पहले पेरोल से पहले: पिछले वेतन और कर का ब्योरा दें",
    "Two employers calculator": "दो नियोक्ता कैलकुलेटर",
    "The bonus is taxed at the same rate in both years under these figures, so timing does not change the tax.":
        "इन आँकड़ों पर बोनस पर दोनों सालों में एक ही दर से कर लगता है, इसलिए समय बदलने से कर नहीं बदलता।",
    "Next year assumes today’s slabs and limits; a Budget can change them. Employers also deduct tax on a bonus in the month it is paid, so the monthly take-home dips even where the yearly tax is the same.":
        "अगला साल आज के स्लैब और सीमाएँ मानता है; बजट इन्हें बदल सकता है। नियोक्ता बोनस पर कर उसी महीने काटते हैं जब वह मिलता है, इसलिए साल का कर बराबर होने पर भी उस महीने हाथ में कम आता है।",
    "Near ₹12 lakh of taxable income in the new regime, the rebate cuts off and a small bonus can cost more tax than usual; see the bonus tax calculator.":
        "नई व्यवस्था में ₹12 लाख की कर योग्य आय के आसपास छूट (rebate) ख़त्म होती है और छोटा बोनस भी आम से ज़्यादा कर ला सकता है; बोनस कर कैलकुलेटर देखें।",
    "Ask HR for the payout month before the year’s last payroll in March": "मार्च के आख़िरी पेरोल से पहले HR से भुगतान का महीना पूछें",
    "Bonus tax calculator": "बोनस कर कैलकुलेटर",
    "HRA is the least of the HRA received, rent less 10% of basic pay, and 50% (8 big cities) or 40% of basic pay, worked month by month for each stay. Old regime only.":
        "HRA छूट मिले HRA, किराया घटा मूल वेतन का 10%, और मूल वेतन का 50% (8 बड़े शहर) या 40%, इनमें सबसे कम है, हर ठिकाने के लिए महीने-दर-महीने। सिर्फ़ पुरानी व्यवस्था।",
    "Relocation payments from your employer are taxed unless an exemption applies: see the relocation allowance calculator.":
        "नियोक्ता से शहर बदलने का भुगतान कर योग्य है, जब तक कोई छूट लागू न हो: स्थानांतरण भत्ता कैलकुलेटर देखें।",
    "Your rent in the new city is under 10% of basic pay, so it gives no HRA there.": "नए शहर में आपका किराया मूल वेतन के 10% से कम है, इसलिए वहाँ कोई HRA छूट नहीं मिलती।",
    "Give the new city and rent to payroll in the month you move": "जिस महीने शहर बदलें, उसी महीने पेरोल को नया शहर और किराया बताएँ",
    "By your employer’s cut-off, usually January to March: submit proofs": "नियोक्ता की अंतिम तारीख़ तक, आम तौर पर जनवरी से मार्च: सबूत जमा करें",
    "HRA calculator": "HRA कैलकुलेटर", "Relocation allowance calculator": "स्थानांतरण भत्ता कैलकुलेटर",
    "Each person is taxed on their own income; there is no joint return. The first move is health cover: one family limit covers you, your spouse and your children.":
        "हर व्यक्ति पर अपनी आय का कर लगता है; साझा रिटर्न नहीं होता। पहला क़दम स्वास्थ्य बीमा है: एक परिवार सीमा में आप, पति/पत्नी और बच्चे आते हैं।",
    "Gifts received on your marriage are not taxed, whatever the amount (this site’s gifts page). Money you give your spouse later is taxed as yours if invested in their name.":
        "शादी पर मिले उपहारों पर कर नहीं लगता, रक़म चाहे जितनी हो (इस साइट का उपहार वाला पन्ना)। बाद में पति/पत्नी को दिया पैसा उनके नाम पर निवेश हो तो उसकी आय आपकी मानी जाती है।",
    "For rent, loans and NPS across both incomes, use the family step.": "दोनों आय में किराया, ऋण और NPS बाँटने के लिए परिवार वाला क़दम देखें।",
    "Tell the insurer and HR within the window after marriage (often 30 days; check your policy)": "शादी के बाद तय समय में बीमा कंपनी और HR को बताएँ (अक्सर 30 दिन; अपनी पॉलिसी देखें)",
    "March 31: the premium must be paid inside the year to count": "31 मार्च: गिने जाने के लिए प्रीमियम साल के भीतर भरा होना चाहिए",
    "Step 3: family and 3 years": "क़दम 3: परिवार और 3 साल", "Clubbing": "आय जोड़ना (clubbing)", "Gifts from relatives": "रिश्तेदारों से उपहार",
    "A children’s education allowance from your employer, if your pay includes one, is ₹3,000 a month for each of two children from April 2026 (old regime only; this site’s allowance page). It applies once the child is in school.":
        "अगर आपके वेतन में बच्चों का शिक्षा भत्ता है, तो अप्रैल 2026 से दो बच्चों तक हर बच्चे के लिए महीने का ₹3,000 (सिर्फ़ पुरानी व्यवस्था; इस साइट का भत्ते वाला पन्ना)। यह बच्चे के स्कूल जाने पर लागू होता है।",
    "School tuition fees count under 80C in the old regime later, inside the same ₹1.5 lakh limit, for up to two children.":
        "बाद में स्कूल की ट्यूशन फ़ीस पुरानी व्यवस्था में 80C में गिनी जाती है, उसी ₹1.5 लाख की सीमा में, दो बच्चों तक।",
    "A girl’s Sukanya Samriddhi account has deposits under 80C and tax-free interest. A boy’s birth gives no extra deduction.":
        "बेटी के सुकन्या समृद्धि खाते में जमा 80C में आता है और ब्याज कर-मुक्त है। बेटे के जन्म पर कोई अतिरिक्त कटौती नहीं मिलती।",
    "Ask the insurer to add the child within the window (often 30 days; check your policy)": "तय समय में बीमा कंपनी से बच्चे को जोड़ने को कहें (अक्सर 30 दिन; अपनी पॉलिसी देखें)",
    "March 31: pay the premium and the deposit inside the year": "31 मार्च: प्रीमियम और जमा साल के भीतर भरें",
    "Sukanya Samriddhi calculator": "सुकन्या समृद्धि कैलकुलेटर", "Health insurance 80D calculator": "स्वास्थ्य बीमा 80D कैलकुलेटर",
    "The tax change shown is only the HRA lost when the rent stops. The home-loan deductions are the actions ranked below: they cut tax in the old regime only.":
        "दिखाया गया कर बदलाव सिर्फ़ किराया रुकने से छूटा HRA है। गृह ऋण की कटौतियाँ नीचे के क़दमों में हैं: वे सिर्फ़ पुरानी व्यवस्था में कर घटाती हैं।",
    "HRA and a home loan can both be claimed while you rent where you live and own a home elsewhere, if you really live in the rented one. Renting in the city where you own a home needs a real reason.":
        "जहाँ रहते हैं वहाँ किराया दें और घर कहीं और हो, तो HRA और गृह ऋण दोनों माँगे जा सकते हैं, अगर आप सच में किराये के घर में रहते हैं। जिस शहर में अपना घर हो वहीं किराये पर रहने की असली वजह होनी चाहिए।",
    "First-time-buyer deductions (80EE and 80EEA) are closed for new loans, so a loan taken now gets only the ₹2 lakh interest and the 80C principal.":
        "पहली बार ख़रीदने वालों की कटौतियाँ (80EE और 80EEA) नए ऋणों के लिए बंद हैं, इसलिए अभी लिए ऋण पर सिर्फ़ ₹2 लाख का ब्याज और 80C में मूलधन मिलता है।",
    "In the new regime a home you live in gets no interest or principal deduction.": "नई व्यवस्था में अपने रहने वाले घर पर न ब्याज की कटौती मिलती है, न मूलधन की।",
    "Give the loan certificate to payroll by your employer’s cut-off, usually January to March": "नियोक्ता की अंतिम तारीख़ तक, आम तौर पर जनवरी से मार्च, ऋण प्रमाणपत्र पेरोल को दें",
    "March 31: stamp duty must be paid inside the year to count in that year": "31 मार्च: उस साल गिने जाने के लिए स्टांप शुल्क साल के भीतर भरा होना चाहिए",
    "HRA and a home loan together": "HRA और गृह ऋण एक साथ", "Home loan tax calculator": "गृह ऋण कर कैलकुलेटर", "Rent vs buy calculator": "किराया बनाम ख़रीद कैलकुलेटर",
    "Parents moving in does not change your slabs. Your parents’ premium has its own 80D limit on top of your family limit.":
        "माता-पिता के साथ रहने से आपके स्लैब नहीं बदलते। माता-पिता के प्रीमियम की 80D में अपनी अलग सीमा है, आपकी परिवार वाली सीमा के ऊपर।",
    "A parent of 60 or older can also use up to ₹50,000 of medical bills, if they have no insurance (this site’s 80D page).":
        "60 या ज़्यादा उम्र के माता-पिता का बीमा न हो, तो ₹50,000 तक के इलाज के बिल भी गिने जा सकते हैं (इस साइट का 80D पन्ना)।",
    "If you live in a home your parent owns, rent paid to them can count for HRA, and they add it to their income: see the family step.":
        "अगर आप माता या पिता के घर में रहते हैं, तो उन्हें दिया किराया HRA में गिन सकता है, और वे इसे अपनी आय में जोड़ते हैं: परिवार वाला क़दम देखें।",
    "March 31: pay the premium inside the year": "31 मार्च: प्रीमियम साल के भीतर भरें", "Give HR the proofs by the cut-off, usually January to March":
        "अंतिम तारीख़ तक, आम तौर पर जनवरी से मार्च, HR को सबूत दें",
    "Parents tax planner": "माता-पिता कर योजना", "Rent to parents calculator": "माता-पिता को किराया कैलकुलेटर",
    "Gratuity and leave encashment can fall inside their tax-free limits, so many people pay nothing on them. The leave-days cap is not worked here: see the calculators.":
        "ग्रेच्युटी और छुट्टी नक़दीकरण अपनी कर-मुक्त सीमाओं में आ सकते हैं, इसलिए बहुत लोग इन पर कुछ नहीं देते। छुट्टी के दिनों की सीमा यहाँ नहीं गिनी जाती: कैलकुलेटर देखें।",
    "Income that stops mid-year can leave tax over-deducted: file the return to get a refund, and check whether advance tax is due on any income you still have.":
        "साल के बीच आय रुक जाए तो कर ज़्यादा कट सकता है: रिफ़ंड के लिए रिटर्न भरें, और देखें कि बची हुई किसी आय पर अग्रिम कर (advance tax) तो नहीं बनता।",
    "A sabbatical without pay cuts your taxable income, which can bring the rebate into play; the figures above already show it.":
        "बिना वेतन की लंबी छुट्टी कर योग्य आय घटाती है, जिससे छूट (rebate) मिल सकती है; ऊपर के आँकड़ों में यह पहले से दिख रहा है।",
    "Within the PF window after you leave: decide between transfer and withdrawal": "नौकरी छोड़ने के बाद PF की तय अवधि में: ट्रांसफ़र या निकासी, तय करें",
    "Before filing: Form 39 (Form 10E for 2025-26 and earlier) if you claim arrears relief": "रिटर्न से पहले: बकाया राहत माँगनी हो तो Form 39 (2025-26 और पहले के लिए Form 10E)",
    "Gratuity calculator": "ग्रेच्युटी कैलकुलेटर", "Leave encashment calculator": "छुट्टी नक़दीकरण कैलकुलेटर",
    "Full and final settlement calculator": "फ़ुल एंड फ़ाइनल सेटलमेंट कैलकुलेटर", "Arrears relief calculator": "बकाया राहत कैलकुलेटर",
    "This is a simple day count. The 120-day rule for people with Indian income over ₹15 lakh, deemed residence, and the resident-but-not-ordinarily-resident (RNOR) years are not worked here: use the residential status calculator.":
        "यह सीधी दिनों की गिनती है। ₹15 लाख से ज़्यादा भारतीय आय वालों का 120 दिन का नियम, माना गया निवास, और निवासी पर सामान्य निवासी नहीं (RNOR) वाले साल यहाँ नहीं गिने जाते: निवास स्थिति कैलकुलेटर देखें।",
    "A non-resident is taxed in India on Indian income, which includes salary for work done in India for the months you were here. Salary paid into an Indian account may be treated as received in India: confirm with a chartered accountant.":
        "अनिवासी पर भारत में भारतीय आय का कर लगता है, जिसमें यहाँ रहने वाले महीनों में भारत में किए काम का वेतन शामिल है। भारतीय खाते में आया वेतन भारत में मिला माना जा सकता है: किसी चार्टर्ड अकाउंटेंट से पक्का करें।",
    "Slabs for a non-resident are the same, but there is no 87A rebate and age-based old-regime relief is for residents only; the figures above use the site’s calculator for a non-resident.":
        "अनिवासी के लिए स्लैब वही हैं, पर 87A की छूट नहीं मिलती और पुरानी व्यवस्था की उम्र वाली राहत सिर्फ़ निवासियों के लिए है; ऊपर के आँकड़े अनिवासी के लिए साइट के कैलकुलेटर से हैं।",
    "An EPF, NPS and bank accounts in India usually need their status updated (NRE/NRO accounts): see the NRI pages.":
        "भारत में EPF, NPS और बैंक खातों की स्थिति आम तौर पर बदलवानी पड़ती है (NRE/NRO खाते): NRI वाले पन्ने देखें।",
    "Keep a day log from the day you leave": "जाने के दिन से दिनों का हिसाब रखें",
    "Residential status calculator": "निवास स्थिति कैलकुलेटर", "India days tracker": "भारत में दिनों का हिसाब",
    "RNOR calculator": "RNOR कैलकुलेटर", "NRE and NRO calculator": "NRE और NRO कैलकुलेटर",
    "Tick the life events that apply to you this year to see their tax effect.": "कर पर असर देखने के लिए इस साल आप पर लागू घटनाएँ चुनें।",
    "Under the figures entered, none of these events leaves an action that cuts your tax this year.": "डाले गए आँकड़ों पर इनमें से कोई घटना ऐसा क़दम नहीं छोड़ती जो इस साल आपका कर घटाए।",
    "Action": "क़दम", "Tax saved this year": "इस साल बचा कर", "By": "तक", "Event": "घटना", "Tax change this year": "इस साल कर में बदलाव",
})
E.update(_DOCS)
E.update(_RISKS)

_ITR = r"Within the return’s due date \(31 July for most salaried people; check this year’s date in the calendar\): "
_ITR_HI = "रिटर्न की अंतिम तारीख़ के भीतर (ज़्यादातर वेतनभोगियों के लिए 31 जुलाई; इस साल की तारीख़ कैलेंडर में देखें): "
E.update({
    "Within the return’s due date (31 July for most salaried people; check this year’s date in the calendar): claim one standard deduction and add both Form 16s":
        _ITR_HI + "एक मानक कटौती माँगें और दोनों Form 16 जोड़ें",
    "Within the return’s due date (31 July for most salaried people; check this year’s date in the calendar): file to claim any refund":
        _ITR_HI + "कोई रिफ़ंड हो तो उसके लिए रिटर्न भरें",
    "Within the return’s due date (31 July for most salaried people; check this year’s date in the calendar): file as resident or non-resident, whichever the days say":
        _ITR_HI + "दिनों के हिसाब से निवासी या अनिवासी के रूप में रिटर्न भरें",
})

_SGN = [(r"^\+" + A + r" more tax$", "+$1 ज़्यादा कर"), (r"^" + A + r" less tax$", "$1 कम कर")]
_TITLES = r"((?:Health cover|Sukanya Samriddhi|Serious-disease|Claim the home-loan|Keep the PF)[^;]*)"

P = _SGN + [
    (r"^Days in India this tax year \(citizen leaving for work abroad: 182 days is the test\): (\d+) days$", "इस कर वर्ष में भारत में दिन (विदेश में नौकरी के लिए जाने वाला नागरिक: कसौटी 182 दिन): $1 दिन"),
    (r"^Days in India this tax year \(182 days, or 60 days with 365 in the four years before\): (\d+) days$", "इस कर वर्ष में भारत में दिन (182 दिन, या 60 दिन और पिछले चार साल में 365): $1 दिन"),
    (r"^Days in India in the four years before: (\d+) days$", "पिछले चार साल में भारत में दिन: $1 दिन"),
    (r"^These actions can save you <em>" + A + r"</em> this year$", "ये क़दम इस साल आपके <em>$1</em> बचा सकते हैं"),
    (r"^These actions can save you " + A + r" this year$", "ये क़दम इस साल आपके $1 बचा सकते हैं"),
    (r"^Tax " + A + r" today, " + A + r" after the events, " + A + r" with the actions\.$", "आज कर $1, घटनाओं के बाद $2, क़दमों के साथ $3।"),
    (r"^" + A + r" \((old regime|new regime)\)$", "$1 ($2)"),
    (r"^With the actions: " + A + r"$", "क़दमों के साथ: $1"),
    (r"^Tax change this year: (.+)$", "इस साल कर में बदलाव: $1"),
    (r"^Extra to pay when you file: <b>" + A + r"</b>$", "रिटर्न भरते समय और भरना होगा: <b>$1</b>"),
    (r"^Saves " + A + r" a year$", "साल में $1 बचाता है"),
    (r"^Saves " + A + r" a year; you spend or invest " + A + r"$", "साल में $1 बचाता है; आप $2 ख़र्च या निवेश करते हैं"),
    (r"^Tax with every other action but this one " + A + r"; with all of them " + A + r"\. On its own, from the state after the events, it saves " + A + r"\.$",
     "इसे छोड़ बाक़ी सारे क़दमों के साथ कर $1; सारे क़दमों के साथ $2। अकेले, घटनाओं के बाद की स्थिति से, यह $3 बचाता है।"),
    (r"^<b>Keep:</b> (.+)\. <b>By:</b> (\d{4}-\d\d-\d\d)\.$", "<b>रखें:</b> $1। <b>कब तक:</b> $2।"),
    (r"^<b>Keep:</b> (.+)\.$", "<b>रखें:</b> $1।"),
    (r"^<b>Dates:</b>$", "<b>तारीख़ें:</b>"),
    (r"^<b>Watch:</b> (.+)$", "<b>ध्यान दें:</b> $1"),
    (r"^Left out, because they do not lower your tax under these figures: (.+)\.$", "छोड़े गए, क्योंकि इन आँकड़ों पर ये आपका कर नहीं घटाते: $1।"),
    (r"^" + _TITLES + r"; (.+)$", "$1; $2"),
    (r"^Moves overlap, so the savings are scaled to add up to what all of them save together \(" + A + r"\)\.$",
     "क़दम एक-दूसरे पर असर डालते हैं, इसलिए बचत को इस तरह मिलाया गया है कि जोड़ सारे क़दमों की कुल बचत ($1) के बराबर हो।"),
    (r"^Tax (today|after the events) \((old regime|new regime)\)$", "$1 कर ($2)"),
    (r"^My life events tax plan: " + A + r" a year\. (.+)$", "मेरी जीवन घटनाओं की कर योजना: साल में $1। $2"),
    (r"^Across (\d+) life events?, these actions can cut your tax by about (₹[\d,]+) this year\.$", "$1 घटनाओं में, ये क़दम इस साल आपका कर लगभग $2 घटा सकते हैं।"),
    # levers
    (r"^Health cover for you, your spouse and your children: up to " + A + r"$", "आपके, पति/पत्नी और बच्चों के लिए स्वास्थ्य बीमा: $1 तक"),
    (r"^Health cover for your parents: " + A + r" of the " + A + r" limit$", "माता-पिता के लिए स्वास्थ्य बीमा: $2 की सीमा में से $1"),
    (r"^Serious-disease treatment \(80DDB\): " + A + r"$", "गंभीर बीमारी का इलाज (80DDB): $1"),
    (r"^Sukanya Samriddhi deposit of " + A + r" for your daughter$", "बेटी के लिए सुकन्या समृद्धि में $1 जमा"),
    (r"^Add your spouse and child to your health policy or take a family floater\. One family limit of " + A + r" covers you, your spouse and your children, and it includes up to ₹5,000 for a preventive check-up\.$",
     "पति/पत्नी और बच्चे को अपनी स्वास्थ्य पॉलिसी में जोड़ें या फ़ैमिली फ़्लोटर लें। $1 की एक परिवार सीमा में आप, पति/पत्नी और बच्चे आते हैं, और इसमें जाँच (preventive check-up) के लिए ₹5,000 तक शामिल है।"),
    (r"^Ask for the bonus (this|next) year$", "बोनस $1 साल माँगें"),
    (r"^Tax on the bonus this year is about " + A + r"; next year, with a ([\d.]+)% rise on the same slabs, about " + A + r"\. Asking for it (this|next) year costs " + A + r" less\. Only if your employer lets you choose\.$",
     "इस साल बोनस पर कर लगभग $1 है; अगले साल, उन्हीं स्लैब पर $2% बढ़ोतरी के साथ, लगभग $3। इसे $4 साल माँगने से $5 कम कर लगता है। सिर्फ़ तब, जब नियोक्ता आपको चुनने दे।"),
    (r"^Without them the new employer deducts tax as if it were your only job, so about " + A + r" is left to pay when you file\. The rupees here are a rough interest estimate on that gap \(about 1% a month for about 3 months under the advance-tax rules\); the gap itself is not a saving, only cash you owe either way\.$",
     "इनके बिना नया नियोक्ता ऐसे कर काटता है मानो यही आपकी अकेली नौकरी हो, इसलिए रिटर्न भरते समय लगभग $1 भरना बाक़ी रहता है। यहाँ के रुपये उस कमी पर ब्याज का मोटा अंदाज़ा हैं (अग्रिम कर के नियमों में लगभग 3 महीने तक 1% महीना); कमी ख़ुद बचत नहीं है, वह पैसा आपको भरना ही है।"),
    (r"^File Form 39 \(Form 10E for 2025-26 and earlier\) before the return, then claim the relief in it\. Extra tax this year because of the arrears: " + A + r"\. The same back pay in (\d{4}-\d\d) would have added " + A + r" \(new regime, on the income you entered\)\. This is a rough worked figure with cess; the arrears calculator works it as the form does\.$",
     "रिटर्न से पहले Form 39 (2025-26 और पहले के लिए Form 10E) भरें, फिर रिटर्न में राहत माँगें। बकाये की वजह से इस साल अतिरिक्त कर: $1। यही पिछला वेतन $2 में मिलता तो $3 जुड़ता (नई व्यवस्था, आपकी डाली आय पर)। यह उपकर के साथ मोटा आँकड़ा है; बकाया कैलकुलेटर इसे फ़ॉर्म के तरीक़े से निकालता है।"),
    (r"^Extra tax this year because of the arrears: " + A + r"\. The same back pay in (\d{4}-\d\d) would have added " + A + r" \(new regime, on the income you entered\)\.$",
     "बकाये की वजह से इस साल अतिरिक्त कर: $1। यही पिछला वेतन $2 में मिलता तो $3 जुड़ता (नई व्यवस्था, आपकी डाली आय पर)।"),
    # event notes with figures
    (r"^Notice pay of " + A + r": if your old employer nets it from your final salary and issues the Form 16 for the net pay, it could cut about " + A + r" of tax\. If you pay it separately, it may not reduce taxable pay\. The treatment is not in this site’s data: confirm with your employer or a chartered accountant\.$",
     "$1 का नोटिस पे: अगर पुराना नियोक्ता इसे आख़िरी वेतन में से घटाकर नेट वेतन का Form 16 दे, तो इससे लगभग $2 कर घट सकता है। अलग से भरें तो हो सकता है कर योग्य वेतन न घटे। इसका तरीक़ा इस साइट के आँकड़ों में नहीं है: नियोक्ता या किसी चार्टर्ड अकाउंटेंट से पक्का करें।"),
    (r"^If you leave inside the clawback period and repay the joining bonus, you will have paid about " + A + r" of tax on it\. Relief for repaid salary is not covered here: ask a chartered accountant before you repay\.$",
     "अगर लौटाने की अवधि में नौकरी छोड़कर जॉइनिंग बोनस लौटाते हैं, तो उस पर आप लगभग $1 कर भर चुके होंगे। लौटाए वेतन पर राहत यहाँ नहीं गिनी जाती: लौटाने से पहले किसी चार्टर्ड अकाउंटेंट से पूछें।"),
    (r"^The bonus is taxed (more this year than next|less this year than next), by " + A + r"\.$", "बोनस पर $1 कर लगता है, $2 से।"),
    (r"^Add the child to your health policy: the family limit of " + A + r" covers a child\.$", "बच्चे को अपनी स्वास्थ्य पॉलिसी में जोड़ें: $1 की परिवार सीमा में बच्चा आता है।"),
    (r"^The home is not finished, so interest is not claimed this year\. It is claimed in five equal parts from the year the home is finished, about " + A + r" a year on the interest above\.$",
     "घर पूरा नहीं हुआ, इसलिए इस साल ब्याज नहीं माँगा जाता। यह घर पूरा होने वाले साल से पाँच बराबर हिस्सों में माँगा जाता है, ऊपर के ब्याज पर साल में लगभग $1।"),
    (r"^TDS of about " + A + r" \(10%\) comes off a PF withdrawal of ₹50,000 or more taken before five years\. It is not the final tax: it is set against your tax when you file\.$",
     "पाँच साल से पहले ₹50,000 या ज़्यादा की PF निकासी पर लगभग $1 (10%) TDS कटता है। यह अंतिम कर नहीं है: रिटर्न भरते समय यह आपके कर में गिना जाता है।"),
]

_STEP_FIX = {
    "Already declared": "पहले से बताया", "Extra premium counted": "गिना गया अतिरिक्त प्रीमियम", "Premium counted": "गिना गया प्रीमियम",
    "Treatment cost": "इलाज का ख़र्च", "Paid back by insurance or employer": "बीमा या नियोक्ता ने लौटाया", "Deduction": "कटौती",
    "80C room after your PF and other 80C": "आपके PF और दूसरे 80C के बाद 80C में जगह", "Deposit counted": "गिना गया जमा",
    "Interest counted (up to ₹2 lakh with any other loan)": "गिना गया ब्याज (किसी दूसरे ऋण समेत ₹2 लाख तक)", "Principal repaid": "चुकाया मूलधन",
    "Stamp duty and registration": "स्टांप शुल्क और रजिस्ट्रेशन", "PF taken out": "निकाला गया PF",
    "Taxed part (employer share and interest)": "कर योग्य हिस्सा (नियोक्ता का हिस्सा और ब्याज)", "TDS at 10% on ₹50,000 or more": "₹50,000 या ज़्यादा पर 10% TDS",
    "Total salary for the year": "साल का कुल वेतन", "Tax on the total: one standard deduction, one rebate": "कुल पर कर: एक मानक कटौती, एक छूट (rebate)",
    "Tax the old employer deducts, as if it were your only job (annualised)": "पुराना नियोक्ता जो कर काटता है, मानो यही अकेली नौकरी हो (साल के हिसाब से)",
    "Tax the new employer deducts without your details": "आपके ब्योरे के बिना नया नियोक्ता जो कर काटता है",
    "Extra to pay when you file, if you give no details": "ब्योरा न दें तो रिटर्न भरते समय और भरना होगा",
    "Extra to pay when you file, as you entered": "आपकी डाली जानकारी पर रिटर्न भरते समय और भरना होगा",
    "Tax on the joining bonus (the tax you pay if it has to be repaid)": "जॉइनिंग बोनस पर कर (लौटाना पड़े तो जो कर आप भर चुके होंगे)",
    "Bonus or incentive": "बोनस या इंसेंटिव", "Tax on the bonus if paid this year": "इस साल मिले तो बोनस पर कर",
    "Tax on this year’s part of the rise": "बढ़ोतरी के इस साल वाले हिस्से पर कर", "HRA exemption without the move": "शहर बदले बिना HRA छूट",
    "HRA exemption with the move": "शहर बदलने के साथ HRA छूट", "Rent needed in the new city to use the full HRA (a year)": "पूरा HRA इस्तेमाल करने के लिए नए शहर में ज़रूरी किराया (साल का)",
    "Your tax: marriage does not change how you are taxed": "आपका कर: शादी से आपके कर का तरीक़ा नहीं बदलता",
    "Your spouse’s tax on their own income (their cheaper regime, no deductions)": "पति/पत्नी का अपनी आय पर कर (उनकी सस्ती व्यवस्था, बिना कटौती)",
    "A child does not change your slabs: no tax change on its own": "बच्चे से आपके स्लैब नहीं बदलते: अपने आप कर में बदलाव नहीं",
    "80C room left after your PF and other 80C": "आपके PF और दूसरे 80C के बाद 80C में बची जगह", "Months of rent you still pay": "किराये के बचे महीने",
    "Tax change from the rent stopping (less HRA)": "किराया रुकने से कर में बदलाव (कम HRA)", "Treatment you can claim": "इलाज जो आप माँग सकते हैं",
    "Gratuity: taxable part": "ग्रेच्युटी: कर योग्य हिस्सा", "Leave encashment: tax-free part (least of received, ₹25 lakh and 10 months’ pay)":
        "छुट्टी नक़दीकरण: कर-मुक्त हिस्सा (मिली रक़म, ₹25 लाख और 10 महीने का वेतन, इनमें सबसे कम)",
    "Leave encashment: taxable part": "छुट्टी नक़दीकरण: कर योग्य हिस्सा", "PF: taxable part (under 5 years: employer share and interest)":
        "PF: कर योग्य हिस्सा (5 साल से कम: नियोक्ता का हिस्सा और ब्याज)", "PF: taxable part (5 years or more: tax-free)": "PF: कर योग्य हिस्सा (5 साल या ज़्यादा: कर-मुक्त)",
    "Arrears added this year": "इस साल जोड़ा गया बकाया", "Tax with the event": "घटना के साथ कर", "Tax change against a full year of pay": "पूरे साल के वेतन के मुक़ाबले कर में बदलाव",
    "Days in India this tax year (citizen leaving for work abroad: 182 days is the test)": "इस कर वर्ष में भारत में दिन (विदेश में नौकरी के लिए जाने वाला नागरिक: कसौटी 182 दिन)",
    "Days in India this tax year (182 days, or 60 days with 365 in the four years before)": "इस कर वर्ष में भारत में दिन (182 दिन, या 60 दिन और पिछले चार साल में 365)",
    "Days in India in the four years before": "पिछले चार साल में भारत में दिन", "Likely status on these days (resident)": "इन दिनों पर संभावित स्थिति (निवासी)",
    "Likely status on these days (non-resident)": "इन दिनों पर संभावित स्थिति (अनिवासी)", "Tax if resident (foreign pay taxed too)": "निवासी हों तो कर (विदेशी वेतन पर भी)",
    "Tax if non-resident (Indian salary only)": "अनिवासी हों तो कर (सिर्फ़ भारतीय वेतन)",
    "Interest paid this year (home finished)": "इस साल भरा ब्याज (घर पूरा हुआ)",
    "Interest paid this year (not claimed this year: the home is not finished)": "इस साल भरा ब्याज (इस साल नहीं माँगा: घर पूरा नहीं हुआ)",
    "Principal repaid (not counted until the home is finished)": "चुकाया मूलधन (घर पूरा होने तक नहीं गिना जाता)",
}
_STEP_RX = [
    (r"Your limit \(" + A + r"\)", "आपकी सीमा ($1)"),
    (r"Parents’ limit \(" + A + r"( \(a parent is 60 or older\)|)\)", "माता-पिता की सीमा ($1$2)"),
    (r"Limit \(" + A + r"\)", "सीमा ($1)"),
    (r"Salary from the old employer \((\d+) months\)", "पुराने नियोक्ता से वेतन ($1 महीने)"),
    (r"Salary from the new employer \((\d+) months\) including the joining bonus", "नए नियोक्ता से वेतन ($1 महीने), जॉइनिंग बोनस समेत"),
    (r"Salary from the new employer \((\d+) months\)", "नए नियोक्ता से वेतन ($1 महीने)"),
    (r"Pay rise paid this year \(from month (\d+)\)", "इस साल मिली वेतन बढ़ोतरी (महीना $1 से)"),
    (r"Pay rise paid this year \(none this year\)", "इस साल मिली वेतन बढ़ोतरी (इस साल कोई नहीं)"),
    (r"Tax on the bonus if paid next year, with a ([\d.]+)% rise", "अगले साल मिले तो बोनस पर कर, $1% बढ़ोतरी के साथ"),
    (r"(Old|New) city, (\d+) months, rent " + A + r" \((8 big cities, 50% of basic|elsewhere, 40% of basic)\)", "$1 शहर, $2 महीने, किराया $3 ($4)"),
    (r"Health cover limit for you, spouse and children \(" + A + r"\)", "आपके, पति/पत्नी और बच्चों के स्वास्थ्य बीमा की सीमा ($1)"),
    (r"EMI a month \(loan " + A + r" at ([\d.]+)% for (" + Q[1:-1] + r") years\)", "महीने की EMI ($1 का ऋण, $2% पर, $3 साल के लिए)"),
    (r"Interest in (\d+) months", "$1 महीनों में ब्याज"), (r"Principal in (\d+) months", "$1 महीनों में मूलधन"),
    (r"Health limit for parents \(" + A + r"( \(a parent is 60 or older\)|)\)", "माता-पिता के स्वास्थ्य बीमा की सीमा ($1$2)"),
    (r"Treatment limit \(80DDB\) \(" + A + r"\)", "इलाज की सीमा (80DDB) ($1)"),
    (r"Salary for the (\d+) months you are paid", "वेतन वाले $1 महीनों का वेतन"),
    (r"Gratuity: tax-free part \(least of ₹20 lakh, 15/26 × last basic × ([\d.]+) years \(a part year over six months counts as a full year\), and received\)",
     "ग्रेच्युटी: कर-मुक्त हिस्सा (₹20 लाख, 15/26 × आख़िरी मूल वेतन × $1 साल (छह महीने से ज़्यादा का हिस्सा पूरा साल), और मिली रक़म, इनमें सबसे कम)"),
    (r"Gratuity: tax-free part \(least of ₹20 lakh, ½ × last basic × ([\d.]+) completed years, and received\)",
     "ग्रेच्युटी: कर-मुक्त हिस्सा (₹20 लाख, ½ × आख़िरी मूल वेतन × $1 पूरे साल, और मिली रक़म, इनमें सबसे कम)"),
]
W.update({"Old": "पुराना", "New": "नया", " (a parent is 60 or older)": " (माता या पिता 60 या ज़्यादा के हैं)"})
P += steps(_STEP_FIX, _STEP_RX)
# the status line now has no amount after it (it was ": ₹0"), so it needs plain entries too
E.update({
    "Likely status on these days (resident)": "इन दिनों पर संभावित स्थिति (निवासी)",
    "Likely status on these days (non-resident)": "इन दिनों पर संभावित स्थिति (अनिवासी)",
})
