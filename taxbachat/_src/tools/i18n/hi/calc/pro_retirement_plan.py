"""Hindi page hi/pro-retirement-plan/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pro_retire.py (the form), static/t/pro-retire-page.js with t/pro-retire.js, t/grow-lib.js,
t/pro-common.js. The steps bar and the shared pay fields are in pro_life_events_plan.PRO_E."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, RATE

Y = C.TAX_YEAR
N = r"([\d.]+)"

PAGE = dict(
    name="रिटायरमेंट और लंबी अवधि की कर योजना",
    title=f"रिटायरमेंट और लंबी अवधि की कर योजना, वेतनभोगियों के लिए, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="अपने EPF, VPF, NPS और PPF का रिटायरमेंट तक अनुमान लगाएँ, रास्ते में और निकलते समय कर देखें, और पूरे करियर में दोनों व्यवस्थाओं की तुलना करें।",
    blurb="EPF, NPS और PPF का साल-दर-साल अनुमान, ग्रेच्युटी, छुट्टी और NPS पर निकलते समय कर, और क्या पुरानी व्यवस्था फ़ायदा देती रहती है।",
    h1="रिटायरमेंट और लंबी अवधि की कर योजना",
    lede="पेशेवर कर योजना के 8 में से क़दम 7। अपनी उम्र, अब तक की बचत और हर साल का योगदान डालें। आपको EPF और VPF, NPS और PPF का साल-दर-साल अनुमान, रास्ते में और "
         "निकलते समय का कर, पूरे करियर में कौन सी व्यवस्था फ़ायदेमंद है, और अगला रुपया कहाँ लगाएँ, यह मिलेगा।",
    small="यह जानकारी है, सलाह नहीं, और आयकर विभाग या किसी सरकारी संस्था से नहीं। रिटर्न आपके अनुमान हैं। आगे के साल आज के स्लैब और सीमाएँ मानते हैं। हर आँकड़ा "
          "आयकर विभाग के पोर्टल से मिलाएँ और कुछ करने से पहले किसी चार्टर्ड अकाउंटेंट से मिलें। " + SHORT,
    secs=[("इसे कैसे पढ़ें", [
        "तालिका हर खाते का आपके डाले बैलेंस और सालाना रक़म से साल-दर-साल अनुमान लगाती है। वेतन, EPF और नियोक्ता NPS आपकी डाली वेतन बढ़ोतरी से बढ़ते हैं; आपका अपना "
        "NPS, PPF जमा और दूसरे दावे वैसे ही रहते हैं।",
        "रिटर्न आपकी चुनी दरें हैं, और हर एक पर ‘अनुमान’ लिखा है। आगे के साल आज के स्लैब, सीमाएँ और छूट मानते हैं: बजट इनमें से कुछ भी बदल सकता है। हर क़दम एक के बाद "
        "एक निकाला जाता है, इसलिए सूची के रुपये जुड़कर कुल बनते हैं।",
        "योगदान कैसे कमाते हैं: EPF और VPF में ब्याज महीने के बैलेंस पर लगता है, इसलिए हर महीने का पैसा अगले महीने से कमाता है, और साल का ब्याज साल के अंत में जुड़ता है। "
        "NPS बाज़ार से जुड़ा फ़ंड है: हर साल के पैसे का बारहवाँ हिस्सा हर महीने के अंत में जाता है और आपके NPS रिटर्न पर महीने-दर-महीने बढ़ता है। PPF जमा साल की शुरुआत में गिना जाता है।"]),
          ("यह पन्ना कौन से नियम लगाता है", [
        "EPF और VPF का ब्याज: आपके अपने योगदान का ब्याज साल में ₹2.5 लाख तक ही कर-मुक्त है (नियोक्ता कुछ न डाले तो ₹5 लाख)। उससे ऊपर वाले हिस्से का ब्याज हर साल आय की तरह कर योग्य है।",
        "नियोक्ता की सीमा: नियोक्ता का EPF, NPS और सुपरएनुएशन मिलकर साल में ₹7.5 लाख तक ही कर-मुक्त है; बाक़ी वेतन की तरह कर योग्य है।",
        "नियोक्ता NPS: मूल वेतन और DA के 14% (नई व्यवस्था) या 10% (पुरानी) तक घटता है, ₹7.5 लाख की सीमा में। आपका अपना NPS सिर्फ़ पुरानी व्यवस्था में ₹50,000 और जोड़ता है।",
        "निकलते समय NPS: कोष का 60% तक कर-मुक्त है; वार्षिकी (annuity) वाला हिस्सा पेंशन देता है जिस पर आय की तरह कर लगता है। सरकारी कर्मचारी कम से कम 40% से, बाक़ी कम से कम 20% "
        "से वार्षिकी ख़रीदते हैं। 60% से ऊपर का नक़द स्लैब दर पर कर योग्य दिखाया गया है, जो इस साइट की समझ है, कोई प्रकाशित फ़ैसला नहीं।",
        "ग्रेच्युटी: सरकारी कर्मचारियों के लिए पूरी कर-मुक्त; निजी के लिए करियर में ₹20 लाख, 15 ÷ 26 × आख़िरी महीने का मूल वेतन और DA × साल, और मिली रक़म, इनमें सबसे कम।",
        "छुट्टी नक़दीकरण: सरकारी कर्मचारियों के लिए पूरा कर-मुक्त; दूसरों के लिए मिली रक़म, करियर में ₹25 लाख, 10 महीने का औसत वेतन, और साल की 30 दिन की दर से जमा छुट्टी, इनमें सबसे कम।",
        "पेंशन का एकमुश्त हिस्सा (commuted pension): सरकारी कर्मचारियों के लिए पूरा कर-मुक्त; दूसरों के लिए, ग्रेच्युटी भी मिली हो तो पूरे एकमुश्त मूल्य का एक-तिहाई, न मिली हो तो आधा।",
        "EPF निकासी: लगातार पाँच साल की नौकरी के बाद कर-मुक्त। उससे पहले रक़म कर योग्य हो सकती है (आम नियम; EPFO या किसी चार्टर्ड अकाउंटेंट से पक्का करें)।"]),
          ("सवाल", [
        "क्या मेरा डेटा कहीं भेजा जाता है? नहीं। गणना आपके ब्राउज़र में होती है। आँकड़े सिर्फ़ इसी ब्राउज़र में रखे जाते हैं, ताकि योजना के दूसरे पन्ने उन्हें फिर इस्तेमाल कर सकें।",
        "क्या रिटर्न भविष्यवाणी हैं? नहीं। ये आपकी डाली दरें हैं, और पहले से भरी दरों पर ‘अनुमान’ लिखा है। EPF, PPF और NPS के असली रिटर्न अलग होते हैं और बदलते रहते हैं।",
        "कर का आँकड़ा क्यों नहीं दिखता? कर के लिए आपका वेतन पैकेज चाहिए। उसके बिना भी पन्ना तीनों खातों का अनुमान और निकलने के नियम दिखाता है।"])])

W = {
    "Extra VPF": "अतिरिक्त VPF", "PPF": "PPF", "Your own NPS, 80CCD(1B)": "आपका अपना NPS, 80CCD(1B)",
    "Employer NPS, through step 1": "नियोक्ता NPS, क़दम 1 से", "old": "पुरानी", "new": "नई", "Old": "पुरानी", "New": "नई",
}

E = {
    # the form (tools/pro_retire.py)
    "You and your retirement": "आप और आपका रिटायरमेंट", "Your age now": "अभी आपकी उम्र", "Age you plan to retire": "रिटायर होने की सोची उम्र",
    "Years; blank means 60": "साल; खाली का मतलब 60", "Employer type": "नियोक्ता का प्रकार",
    "Changes the exempt gratuity and leave rules and the NPS annuity minimum": "इससे ग्रेच्युटी और छुट्टी की छूट के नियम और NPS वार्षिकी का न्यूनतम बदलता है",
    "Expected pay rise a year, %": "साल की अनुमानित वेतन बढ़ोतरी, %",
    "Pay, EPF and employer NPS are assumed to grow with it": "वेतन, EPF और नियोक्ता NPS इसी से बढ़ते माने गए हैं",
    "Everything in the offer, bonus included. Blank: tax moves are skipped": "ऑफ़र में सब कुछ, बोनस समेत। खाली: कर वाले क़दम छोड़ दिए जाते हैं",
    "For the NPS limit": "NPS सीमा के लिए", "Employer superannuation fund": "नियोक्ता सुपरएनुएशन फ़ंड",
    "A year, if any; counts toward the ₹7.5 lakh employer cap": "साल का, अगर हो; नियोक्ता की ₹7.5 लाख की सीमा में गिना जाता है",
    "Your own PF and VPF a year": "साल का आपका अपना PF और VPF", "Blank: same as employer PF": "खाली: नियोक्ता PF जितना",
    "Your own NPS a year (80CCD(1B))": "साल का आपका अपना NPS (80CCD(1B))", "PPF deposit a year": "साल का PPF जमा", "Up to ₹1.5 lakh": "₹1.5 लाख तक",
    "What you have saved now": "अब तक की बचत", "EPF and VPF balance": "EPF और VPF बैलेंस", "From your passbook": "आपकी पासबुक से",
    "NPS balance": "NPS बैलेंस", "Tier 1 only": "सिर्फ़ टियर 1", "PPF balance": "PPF बैलेंस",
    "Assumed returns, a year (your own guesses)": "माने गए रिटर्न, साल के (आपके अपने अंदाज़े)",
    "Every return here is an assumption, not a promise and not a forecast.": "यहाँ हर रिटर्न एक अनुमान है, न वादा, न भविष्यवाणी।",
    "EPF and VPF, %": "EPF और VPF, %", "NPS, %": "NPS, %", "PPF, %": "PPF, %",
    "Assumed 8.25% unless you change it; the rate is set each year by the government": "बदलें नहीं तो 8.25% माना गया; दर हर साल सरकार तय करती है",
    "Assumed 10%; not guaranteed and depends on the mix you choose": "10% माना गया; पक्का नहीं, आपके चुने मिश्रण पर निर्भर",
    "Assumed 7.1%, the rate for October to December 2026; reset every quarter": "7.1% माना गया, अक्टूबर से दिसंबर 2026 की दर; हर तिमाही बदलती है",
    "Annuity (pension) rate on the NPS annuity part, %": "NPS वार्षिकी वाले हिस्से पर पेंशन दर, %", "Assumed 6%": "6% माना गया",
    "Inflation, %": "महँगाई, %", "Only for the figure in today’s money; assumed 6%": "सिर्फ़ आज के पैसे वाले आँकड़े के लिए; 6% माना गया",
    "At exit": "निकलते समय", "Share of NPS used to buy an annuity, %": "NPS का वार्षिकी ख़रीदने वाला हिस्सा, %",
    "At least 40% for government staff, 20% for others; blank means 40%": "सरकारी कर्मचारियों के लिए कम से कम 40%, दूसरों के लिए 20%; खाली का मतलब 40%",
    "Years of service with this employer so far": "अब तक इस नियोक्ता के साथ नौकरी के साल",
    "For gratuity and leave; 4.5 for four and a half years": "ग्रेच्युटी और छुट्टी के लिए; साढ़े चार साल के लिए 4.5",
    "Gratuity you expect, if your employer pays a set figure": "अनुमानित ग्रेच्युटी, अगर नियोक्ता तय रक़म देता है", "Blank: the legal formula": "खाली: क़ानूनी फ़ॉर्मूला",
    "Leave at credit when you retire, days": "रिटायरमेंट पर जमा छुट्टी, दिन", "For leave encashment": "छुट्टी नक़दीकरण के लिए",
    "Other pension a month": "महीने की दूसरी पेंशन", "Employer pension, if any": "नियोक्ता पेंशन, अगर हो",
    "Commuted pension lump sum you expect": "पेंशन का अनुमानित एकमुश्त हिस्सा", "If you plan to commute part of a pension": "अगर पेंशन का कुछ हिस्सा एकमुश्त लेने की सोच है",
    "Share of pension commuted, %": "पेंशन का एकमुश्त लिया हिस्सा, %",
    "For example 33 or 50. Blank: 100%, the smallest tax-free part": "जैसे 33 या 50। खाली: 100%, जिससे कर-मुक्त हिस्सा सबसे कम बनता है",
    "Other claims you make now": "अभी आपके दूसरे दावे", "These fixed rupee claims are assumed to stay the same over the years.": "ये तय रुपये वाले दावे सालों तक वैसे ही माने गए हैं।",
    "Life insurance, ELSS, tuition; not your PF or PPF": "जीवन बीमा, ELSS, ट्यूशन फ़ीस; आपका PF या PPF नहीं",
    "Home-loan interest a year": "साल का गृह ऋण ब्याज", "Home you live in": "अपने रहने वाला घर", "Home-loan principal a year": "साल का गृह ऋण मूलधन",
    "Your retirement plan": "आपकी रिटायरमेंट योजना", "Private": "निजी", "Government": "सरकारी",
    "Enter your age and retirement age to see your plan.": "अपनी योजना देखने के लिए अपनी उम्र और रिटायरमेंट की उम्र डालें।",
    # results (static/t/pro-retire-page.js, t/pro-retire.js)
    "Enter your age, and a retirement age above it, to start.": "शुरू करने के लिए अपनी उम्र, और उससे ज़्यादा रिटायरमेंट की उम्र डालें।",
    "Age": "उम्र", "EPF and VPF in": "EPF और VPF में जमा", "EPF and VPF at year end": "साल के अंत में EPF और VPF", "NPS in": "NPS में जमा",
    "NPS at year end": "साल के अंत में NPS", "PPF in": "PPF में जमा", "PPF at year end": "साल के अंत में PPF",
    "Tax on the way": "रास्ते में कर", "Taxed as income": "आय की तरह कर योग्य", "Taxed as pension, year by year": "पेंशन की तरह कर योग्य, हर साल",
    "Commuted pension lump sum": "पेंशन का एकमुश्त हिस्सा", "EPF and VPF withdrawal": "EPF और VPF निकासी",
    "Tax-free (5 years of service)": "कर-मुक्त (5 साल की नौकरी)", "Check: under 5 years of service": "जाँचें: 5 साल से कम नौकरी",
    "Interest on the taxed account was taxed as it was earned": "कर योग्य खाते का ब्याज कमाते समय ही कर योग्य था",
    "Regime choice over your career": "करियर भर व्यवस्था का चुनाव", "Pay": "वेतन", "Your old-regime claims": "पुरानी व्यवस्था में आपके दावे",
    "Deductions are fixed in rupees (80C ₹1.5 lakh, 80D, NPS ₹50,000, interest ₹2 lakh), and slabs are not raised in these years, so as pay grows they matter less. Later years assume today’s law.":
        "कटौतियाँ रुपयों में तय हैं (80C ₹1.5 लाख, 80D, NPS ₹50,000, ब्याज ₹2 लाख), और इन सालों में स्लैब नहीं बढ़ाए गए, इसलिए वेतन बढ़ने के साथ इनका असर घटता है। आगे के साल आज का क़ानून मानते हैं।",
    "Where the next rupee goes: ₹1,00,000 now": "अगला रुपया कहाँ लगाएँ: अभी ₹1,00,000", "Route": "रास्ता", "Room this year": "इस साल जगह",
    "Tax cut now": "अभी कर में कमी", "After tax at exit": "निकलते समय कर के बाद", "Lock-in": "बंद रहने की अवधि",
    "Until you leave the job; withdrawals rules apply": "नौकरी छोड़ने तक; निकासी के नियम लागू", "15-year account, partial withdrawals only after 5 years": "15 साल का खाता, आंशिक निकासी 5 साल बाद ही",
    "Till retirement age; the annuity part is paid as a taxed pension": "रिटायरमेंट की उम्र तक; वार्षिकी वाला हिस्सा कर योग्य पेंशन बनकर मिलता है",
    "Till retirement age": "रिटायरमेंट की उम्र तक",
    "Interest is tax-free while own EPF and VPF stay within the limit.": "जब तक अपना EPF और VPF सीमा में रहे, ब्याज कर-मुक्त है।",
    "Interest and maturity are tax-free.": "ब्याज और पूरी होने पर मिली रक़म कर-मुक्त हैं।",
    "60% of the corpus is tax-free at exit; the annuity share is taxed as income.": "निकलते समय कोष का 60% कर-मुक्त है; वार्षिकी वाला हिस्सा आय की तरह कर योग्य है।",
    "Cuts tax in both regimes; your employer must offer it.": "दोनों व्यवस्थाओं में कर घटाता है; नियोक्ता को यह देना होगा।",
    "Actions now, ranked by rupees": "अभी के क़दम, रुपयों के क्रम में",
    "Keeps your tax down; no saving counted": "आपका कर कम रखता है; कोई बचत नहीं गिनी गई",
    "80CCD(1B) lets you deduct up to ₹50,000 more in the old regime, on top of 80C.": "80CCD(1B) से पुरानी व्यवस्था में 80C के ऊपर ₹50,000 तक और घटा सकते हैं।",
    "Old regime only: PPF fills the rest of the ₹1.5 lakh 80C limit; interest and maturity are tax-free. Skip it when your PF and loan principal already fill 80C.":
        "सिर्फ़ पुरानी व्यवस्था: PPF 80C की ₹1.5 लाख की सीमा का बचा हिस्सा भरता है; ब्याज और पूरी होने पर मिली रक़म कर-मुक्त हैं। अगर PF और ऋण का मूलधन पहले ही 80C भर दें, तो इसे छोड़ें।",
    "Payroll NPS option form; PRAN statement": "पेरोल का NPS विकल्प फ़ॉर्म; PRAN विवरण", "NPS contribution statement": "NPS योगदान का विवरण",
    "PPF passbook entry": "PPF पासबुक में एंट्री", "PF passbook; Form 16 / payslip showing PF": "PF पासबुक; PF दिखाने वाला Form 16 / वेतन पर्ची",
    "Salary structure; Form 16": "वेतन ढाँचा; Form 16", "PF passbook": "PF पासबुक",
    "Locked in till retirement; 60% tax-free at exit and the rest as a taxed pension. Your employer must offer it.":
        "रिटायरमेंट तक बंद; निकलते समय 60% कर-मुक्त और बाक़ी कर योग्य पेंशन बनकर। नियोक्ता को यह देना होगा।",
    "Old regime only. Locked in till retirement; part of the corpus must buy a pension.": "सिर्फ़ पुरानी व्यवस्था। रिटायरमेंट तक बंद; कोष के एक हिस्से से पेंशन ख़रीदनी होगी।",
    "15-year lock-in; the deposit must reach the account within the year.": "15 साल बंद; जमा साल के भीतर खाते में पहुँचना चाहिए।",
    "The saving shown is one year's tax on that year's interest; it grows each year the excess stays.": "दिखाई बचत उस साल के ब्याज पर एक साल का कर है; अतिरिक्त जितने साल रहे, यह हर साल बढ़ती है।",
    "Ask payroll which part to trim.": "पेरोल से पूछें कि कौन सा हिस्सा घटाएँ।",
    "Add your pay to see the tax. Interest on the part above the limit is taxed.": "कर देखने के लिए अपना वेतन डालें। सीमा से ऊपर वाले हिस्से का ब्याज कर योग्य है।",
    "No retirement move lowers this year’s tax under the figures entered. Either the new regime is cheaper for you or the limits are used.":
        "डाले गए आँकड़ों पर रिटायरमेंट का कोई क़दम इस साल का कर नहीं घटाता। या तो नई व्यवस्था आपके लिए सस्ती है, या सीमाएँ भर चुकी हैं।",
    "Enter your pay package to see tax moves.": "कर वाले क़दम देखने के लिए अपना वेतन पैकेज डालें।",
    "Information, not advice. Returns are assumptions; later years assume today’s law. Nothing here is from the Income Tax Department.":
        "यह जानकारी है, सलाह नहीं। रिटर्न अनुमान हैं; आगे के साल आज का क़ानून मानते हैं। यहाँ कुछ भी आयकर विभाग से नहीं है।",
    "Projection": "अनुमान", "Balance × (1 + return) + contributions × (1 + return × 5.5 ÷ 12) each year": "हर साल: बैलेंस × (1 + रिटर्न) + योगदान × (1 + रिटर्न × 5.5 ÷ 12)",
    "Gratuity exempt": "ग्रेच्युटी छूट", "Leave exempt": "छुट्टी नक़दीकरण छूट", "NPS tax-free": "NPS कर-मुक्त", "Tax with the plan": "योजना के साथ कर", "Saved": "बचत",
    "No move lowers this year’s tax.": "कोई क़दम इस साल का कर नहीं घटाता।", "Add your pay package to see the tax moves.": "कर वाले क़दम देखने के लिए अपना वेतन पैकेज डालें।",
    "Information, not advice. Returns are assumptions. Later years assume today’s law.": "यह जानकारी है, सलाह नहीं। रिटर्न अनुमान हैं। आगे के साल आज का क़ानून मानते हैं।",
    "At exit (scrollable)": "निकलते समय (स्क्रॉल करें)", "Where the next rupee goes: ₹1,00,000 now (scrollable)": "अगला रुपया कहाँ लगाएँ: अभी ₹1,00,000 (स्क्रॉल करें)",
    "Government employee: gratuity, leave encashment and commuted pension are fully exempt.": "सरकारी कर्मचारी: ग्रेच्युटी, छुट्टी नक़दीकरण और पेंशन का एकमुश्त हिस्सा पूरी तरह छूट में हैं।",
    "Year": "साल",
}

_GRAT = ("Gratuity formula uses your basic and DA at retirement of about " + A + r" a year, " + A + r" a month, and assumes the payment of gratuity law applies\. "
         r"The exempt limits are for your whole career: deduct any amount already exempted earlier\.")
_GRAT_HI = ("ग्रेच्युटी का फ़ॉर्मूला रिटायरमेंट पर आपके लगभग $1 सालाना, यानी $2 महीने के मूल वेतन और DA पर चलता है, और मानता है कि ग्रेच्युटी भुगतान क़ानून लागू है। "
            "छूट की सीमाएँ पूरे करियर के लिए हैं: पहले मिली छूट घटा दें।")
_STAY = (r" Total tax to retirement: new regime every year " + A + r", old regime every year " + A + r", the cheaper regime each year " + A
         + r"\. Staying on the old regime throughout costs " + A + r" more than choosing each year; staying on the new costs " + A + r" more\.$")


def _stay(k):
    return (f" रिटायरमेंट तक कुल कर: हर साल नई व्यवस्था ${k}, हर साल पुरानी व्यवस्था ${k + 1}, हर साल सस्ती व्यवस्था ${k + 2}। पूरे समय पुरानी व्यवस्था में रहना हर साल "
            f"चुनने से ${k + 3} महँगा है; नई में रहना ${k + 4} महँगा।")


P = [
    (r"^Projected corpus <em>" + A + r"</em> at (\d+)$", "$2 की उम्र पर अनुमानित कोष <em>$1</em>"),
    (r"^Projected corpus " + A + r" at (\d+)$", "$2 की उम्र पर अनुमानित कोष $1"),
    (r"^Moves worth " + A + r" of tax a year now\.$", "क़दम जिनसे अभी साल में $1 कर बचता है।"),
    (r"^Projected corpus at (\d+)$", "$1 की उम्र पर अनुमानित कोष"),
    (r"^EPF and VPF <b>" + A + r"</b>, NPS <b>" + A + r"</b>, PPF <b>" + A + r"</b>: together <b>" + A + r"</b>, about " + A
     + r" in today’s money at " + N + r"% inflation\. Returns assumed: EPF and VPF " + N + r"%, NPS " + N + r"%, PPF " + N + r"% a year\. These are your assumptions, not forecasts\.$",
     "EPF और VPF <b>$1</b>, NPS <b>$2</b>, PPF <b>$3</b>: कुल <b>$4</b>, $6% महँगाई पर आज के पैसे में लगभग $5। माने गए रिटर्न: EPF और VPF $7%, NPS $8%, PPF $9% सालाना। "
     "ये आपके अनुमान हैं, भविष्यवाणी नहीं।"),
    (r"^At (\d+)$", "$1 पर"),
    (r"^Each year: balance × \(1 \+ return\) plus the year’s contributions earning half a year of interest on average; PPF deposits are assumed to reach the account by 5 April\. Pay, EPF and employer NPS grow " + N + r"% a year\.$",
     "हर साल: बैलेंस × (1 + रिटर्न), और साल का योगदान औसतन आधे साल का ब्याज कमाता है; PPF जमा 5 अप्रैल तक खाते में पहुँचा माना गया है। वेतन, EPF और नियोक्ता NPS साल में $1% बढ़ते हैं।"),
    (r"^<b>EPF and VPF interest\.</b> Own contributions above " + A + r" a year earn taxable interest\. Yours cross the limit from (\d{4}-\d\d); over (\d+) years the taxable interest adds up to " + A + r" and costs about " + A + r" in tax\.$",
     "<b>EPF और VPF का ब्याज।</b> साल में $1 से ऊपर के अपने योगदान पर ब्याज कर योग्य है। आपका योगदान $2 से सीमा पार करता है; $3 साल में कर योग्य ब्याज कुल $4 बनता है और उस पर लगभग $5 कर लगता है।"),
    (r"^<b>EPF and VPF interest\.</b> Own contributions above " + A + r" a year earn taxable interest\. Yours cross the limit from (\d{4}-\d\d); over (\d+) years the taxable interest adds up to " + A + r"\.$",
     "<b>EPF और VPF का ब्याज।</b> साल में $1 से ऊपर के अपने योगदान पर ब्याज कर योग्य है। आपका योगदान $2 से सीमा पार करता है; $3 साल में कर योग्य ब्याज कुल $4 बनता है।"),
    (r"^<b>EPF and VPF interest\.</b> Own contributions above " + A + r" a year earn taxable interest\. Under the figures entered, your own contributions stay within the limit, so the interest stays tax-free\.$",
     "<b>EPF और VPF का ब्याज।</b> साल में $1 से ऊपर के अपने योगदान पर ब्याज कर योग्य है। डाले गए आँकड़ों पर आपका योगदान सीमा में रहता है, इसलिए ब्याज कर-मुक्त रहता है।"),
    (r"^<b>Employer cap\.</b> Employer EPF, NPS and superannuation together stay within ₹7\.5 lakh until (\d{4}-\d\d), when they cross it; the excess is taxed as salary\.$",
     "<b>नियोक्ता की सीमा।</b> नियोक्ता का EPF, NPS और सुपरएनुएशन मिलकर $1 तक ₹7.5 लाख के भीतर रहते हैं, फिर सीमा पार करते हैं; अतिरिक्त वेतन की तरह कर योग्य है।"),
    (r"^<b>Employer cap\.</b> Employer EPF, NPS and superannuation together stay within ₹7\.5 lakh in every year shown\.$",
     "<b>नियोक्ता की सीमा।</b> नियोक्ता का EPF, NPS और सुपरएनुएशन मिलकर दिखाए हर साल में ₹7.5 लाख के भीतर रहते हैं।"),
    (r"^<b>NPS\.</b> Contributions are locked in until exit\. Employer NPS is deductible in both regimes within 14% \(new\) or 10% \(old\) of basic; your own extra ₹50,000 is old regime only\.$",
     "<b>NPS।</b> योगदान निकलने तक बंद रहता है। नियोक्ता NPS दोनों व्यवस्थाओं में मूल वेतन के 14% (नई) या 10% (पुरानी) तक घटता है; आपका अपना अतिरिक्त ₹50,000 सिर्फ़ पुरानी व्यवस्था में।"),
    (r"^NPS lump sum \((\d+)% cash\)$", "NPS एकमुश्त ($1% नक़द)"),
    (r"^NPS annuity \((\d+)% of corpus buys a pension of about " + A + r" a year at " + N + r"%\)$", "NPS वार्षिकी (कोष का $1% लगभग $2 सालाना की पेंशन ख़रीदता है, $3% पर)"),
    (r"^(\d+) a year$", "$1 सालाना"),
    (r"^(₹[\d,]+) a year$", "$1 सालाना"),
    (r"^Gratuity \((\d+) years counted\)$", "ग्रेच्युटी ($1 साल गिने गए)"),
    (r"^Gratuity \((\d+) years counted, a part year over six months counts as a full year\)$", "ग्रेच्युटी ($1 साल गिने गए, छह महीने से ज़्यादा का हिस्सा पूरा साल)"),
    (r"^Gratuity \((\d+) years counted; under 5 completed years: usually not payable\)$", "ग्रेच्युटी ($1 साल गिने गए; 5 पूरे साल से कम: आम तौर पर देय नहीं)"),
    (r"^Gratuity \((\d+) years counted, a part year over six months counts as a full year; under 5 completed years: usually not payable\)$",
     "ग्रेच्युटी ($1 साल गिने गए, छह महीने से ज़्यादा का हिस्सा पूरा साल; 5 पूरे साल से कम: आम तौर पर देय नहीं)"),
    (r"^Leave encashment \((\d+) days\)$", "छुट्टी नक़दीकरण ($1 दिन)"),
    (r"^Commuted pension lump sum \((\d+)% of the pension commuted\)$", "पेंशन का एकमुश्त हिस्सा (पेंशन का $1% एकमुश्त)"),
    (r"^Commuted pension lump sum \(share commuted not entered: 100% assumed, which gives the smallest tax-free part; enter your share for the exact figure\)$",
     "पेंशन का एकमुश्त हिस्सा (हिस्सा नहीं डाला: 100% माना, जिससे कर-मुक्त हिस्सा सबसे कम बनता है; सटीक आँकड़े के लिए अपना हिस्सा डालें)"),
    (r"^In a year whose only income is your pension \(about " + A + r" a year\), tax is about <b>" + A + r"</b> in the (old|new) regime\. Taking the taxable exit amounts in that year adds about <b>"
     + A + r"</b>\. If they fall in a year when you still draw salary, the tax is higher; spreading them over years can lower it\.$",
     "जिस साल आपकी अकेली आय पेंशन हो (लगभग $1 सालाना), $3 व्यवस्था में कर लगभग <b>$2</b> है। निकलते समय की कर योग्य रक़में उसी साल लेने पर लगभग <b>$4</b> और जुड़ता है। "
     "अगर ये उस साल आएँ जब वेतन भी मिल रहा हो, तो कर ज़्यादा होगा; इन्हें कई सालों में बाँटने से कर घट सकता है।"),
    (r"^" + _GRAT + r"$", _GRAT_HI), (r"^" + _GRAT + r" (Government employee: .+)$", _GRAT_HI + " $3"),
    (r"^<b>No change of regime over the career\.</b> The (old|new) regime stays cheaper each year with today’s claims\." + _STAY,
     "<b>पूरे करियर में व्यवस्था नहीं बदलती।</b> आज के दावों के साथ हर साल $1 व्यवस्था सस्ती रहती है।" + _stay(2)),
    (r"^<b>Your cheaper regime changes in (\d{4}-\d\d) \(age (\d+)\)\.</b> You start on the (old|new) regime and it flips to the (old|new) as pay grows and the fixed deductions cover less of it\." + _STAY,
     "<b>आपकी सस्ती व्यवस्था $1 में बदलती है ($2 की उम्र)।</b> आप $3 व्यवस्था से शुरू करते हैं और वेतन बढ़ने व तय कटौतियों का असर घटने पर यह $4 में बदल जाती है।" + _stay(5)),
    (r"^Grows to at (\d+) years$", "$1 साल में बढ़कर"),
    (r"^(Extra VPF|PPF|Your own NPS, 80CCD\(1B\)|Employer NPS, through step 1) \(" + N + r"% assumed\)$", "$1 ($2% माना गया)"),
    (r"^<b>(Extra VPF|PPF|Your own NPS, 80CCD\(1B\)|Employer NPS, through step 1)\.</b> (.+?) Limit: (.+)\.$", "<b>$1।</b> $2 सीमा: $3।"),
    (r"^Interest on the part above the limit is taxed every year at your rate, so it grows at about " + N + r"% after tax\.$",
     "सीमा से ऊपर वाले हिस्से का ब्याज हर साल आपकी दर पर कर योग्य है, इसलिए कर के बाद यह लगभग $1% बढ़ता है।"),
    (r"^Own EPF \+ VPF within ([\d,]+)$", "अपना EPF + VPF $1 के भीतर"),
    (r"^₹1\.5 lakh a year$", "साल में ₹1.5 लाख"), (r"^₹50,000 a year, old regime$", "साल में ₹50,000, पुरानी व्यवस्था"),
    (r"^(\d+%) of basic, within the ₹7\.5 lakh employer cap$", "मूल वेतन का $1, नियोक्ता की ₹7.5 लाख की सीमा में"),
    (r"^Tax cut now counts only the part that fits in the room, in the regime you use\. In the new regime only employer NPS cuts tax; VPF, PPF and your own NPS then compete on return, access and exit tax\. After tax at exit for NPS takes the annuity share at about (\d+%) tax on pension\.$",
     "‘अभी कर में कमी’ सिर्फ़ उतना गिनती है जितना आपकी व्यवस्था में जगह में समाए। नई व्यवस्था में सिर्फ़ नियोक्ता NPS कर घटाता है; तब VPF, PPF और आपका अपना NPS रिटर्न, "
     "पैसे तक पहुँच और निकलने के कर पर मुक़ाबला करते हैं। NPS के ‘निकलते समय कर के बाद’ में वार्षिकी वाले हिस्से पर पेंशन का लगभग $1 कर माना गया है।"),
    (r"^Cuts about " + A + r" of tax this year\. By (\d{4}-\d\d-\d\d)$", "इस साल लगभग $1 कर घटाता है। $2 तक"),
    (r"^Cuts about " + A + r" of tax this year$", "इस साल लगभग $1 कर घटाता है"),
    (r"^Keeps your tax down; no saving counted\. By (\d{4}-\d\d-\d\d)$", "आपका कर कम रखता है; कोई बचत नहीं गिनी गई। $1 तक"),
    (r"^Ask for " + A + r" a year more as employer NPS$", "नियोक्ता NPS के रूप में साल में $1 और माँगें"),
    (r"^Put " + A + r" into your own NPS$", "अपने NPS में $1 डालें"),
    (r"^Put " + A + r" into PPF to use up 80C$", "80C पूरा भरने के लिए PPF में $1 डालें"),
    (r"^Keep own EPF and VPF within " + A + r" a year$", "अपना EPF और VPF साल में $1 के भीतर रखें"),
    (r"^Cut employer EPF, NPS and superannuation by " + A + r"$", "नियोक्ता का EPF, NPS और सुपरएनुएशन $1 घटाएँ"),
    (r"^Employer NPS comes off taxable pay in both regimes, up to (\d+%) of basic and within the ₹7\.5 lakh cap on employer EPF, NPS and superannuation together\. It must be set up through payroll: see step 1\.$",
     "नियोक्ता NPS दोनों व्यवस्थाओं में कर योग्य वेतन से घटता है, मूल वेतन के $1 तक और नियोक्ता के EPF, NPS और सुपरएनुएशन की मिली-जुली ₹7.5 लाख की सीमा में। इसे पेरोल से शुरू करना होता है: क़दम 1 देखें।"),
    (r"^Your own EPF and VPF this year are " + A + r", " + A + r" over the limit\. Interest on the part above the limit is taxed as income each year\. Lower the VPF, or move the excess to PPF or NPS\.$",
     "इस साल आपका अपना EPF और VPF $1 है, सीमा से $2 ऊपर। सीमा से ऊपर वाले हिस्से का ब्याज हर साल आय की तरह कर योग्य है। VPF घटाएँ, या अतिरिक्त पैसा PPF या NPS में डालें।"),
    (r"^Together they are " + A + r", above the ₹7\.5 lakh cap, so the excess is taxed as salary \(already counted in your tax above\)\. Its tax is not counted as a saving here\.$",
     "ये मिलकर $1 हैं, ₹7.5 लाख की सीमा से ऊपर, इसलिए अतिरिक्त वेतन की तरह कर योग्य है (ऊपर के कर में पहले ही गिना गया)। इसका कर यहाँ बचत में नहीं गिना गया।"),
    (r"^Left out because (.+) would not lower your tax under these figures\.$", "छोड़े गए, क्योंकि इन आँकड़ों पर ये आपका कर नहीं घटाते: $1।"),
    (r"^((?:Ask for|Put|Keep own) [^;]+); (.+)$", "$1; $2"),
    (r"^(EPF and VPF|NPS|PPF) at (\d+)$", "$2 पर $1"),
    (r"^(\d+) years at " + N + r"%$", "$1 साल, $2% पर"),
    (r"^(\d+) yrs: 15 ÷ 26 × " + A + r" × years = " + A + r"; cap ₹20 lakh$", "$1 साल: 15 ÷ 26 × $2 × साल = $3; सीमा ₹20 लाख"),
    (r"^least of cash " + A + r", ₹25 lakh, " + A + r" \(10 months\), " + A + r" \(30 days a year\)$", "इनमें सबसे कम: नक़द $1, ₹25 लाख, $2 (10 महीने), $3 (साल के 30 दिन)"),
    (r"^60% of " + A + r"$", "$1 का 60%"),
    (r"^Tax now \((old regime|new regime)\)$", "अभी कर ($1)"),
    (r"^PPF is assumed at " + N + r"% a year; left blank, that is the government rate for (.+?)\. (.+)$", "PPF साल में $1% माना गया है; खाली छोड़ें तो यह $2 की सरकारी दर है। $3"),
    (r"^My retirement projection: " + A + r" at (\d+)\. (.+)$", "मेरा रिटायरमेंट अनुमान: $2 पर $1। $3"),
    (r"^Retirement moves can cut about (₹[\d,]+) of tax a year now, and your projected corpus is about (₹[\d,]+) at (\d+)\.$",
     "रिटायरमेंट के क़दम अभी साल में लगभग $1 कर घटा सकते हैं, और $3 पर आपका अनुमानित कोष लगभग $2 है।"),
    (r"^Projected corpus about (₹[\d,]+) at (\d+)\. No retirement move lowers this year's tax under the figures entered\.$",
     "$2 पर अनुमानित कोष लगभग $1। डाले गए आँकड़ों पर रिटायरमेंट का कोई क़दम इस साल का कर नहीं घटाता।"),
    (r"^Projected corpus about (₹[\d,]+) at (\d+)\. Add your pay to see the tax moves\.$", "$2 पर अनुमानित कोष लगभग $1। कर वाले क़दम देखने के लिए अपना वेतन डालें।"),
]
