"""Nepali page hi/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.ne.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS ढिलाइको ब्याज र लेट शुल्क",
    title=f"TDS ढिलाइको ब्याज र लेट शुल्क क्याल्कुलेटर, नेपालीमा | {C.SITE_NAME}",
    desc=f"TDS ढिलो काट्नुभयो, काट्नुभएन वा ढिलो जम्मा गर्नुभयो? {_R1} र {_R15} मासिक ब्याज र ढिलो भरेको विवरणको "
         f"{_FEE} दैनिक शुल्क, हरेक चरणसहित हेर्नुहोस्।",
    blurb=f"TDS ढिलो काट्दा वा जम्मा गर्दा {_R1} र {_R15} मासिक ब्याज, र ढिलो भरेको विवरणको {_FEE} दैनिक शुल्क।",
    h1="TDS ढिलाइको ब्याज र लेट शुल्क क्याल्कुलेटर",
    lede="रोजगारदाता, व्यवसाय, भाडामा TDS काट्ने भाडावाल वा सम्पत्ति किन्नेका लागि। TDS को रकम, त्यसलाई काट्नुपर्ने मिति, "
         "तपाईंले कहिले काट्नुभयो र कहिले जम्मा गर्नुभयो, र विवरण कहिले भर्नुभयो, यी हाल्नुहोस्। ढिलाइको हरेक महिनाको ब्याज र लेट शुल्क हेर्नुहोस्, हिसाबको "
         "हरेक चरणसहित।",
    small="1 अप्रिल 2026 देखि तिर्नुपर्ने TDS का लागि, आयकर ऐन, 2025 अन्तर्गत, सरकारी कार्यालय नभएको भुक्तानीकर्ताका लागि। TDS को एउटा "
          "रकम, एकै पटकमा जम्मा। ब्याज हालेको TDS रकममा, नजिकको रुपैयाँसम्म। यो एउटा कार्य-पत्र (worksheet) हो: माग गरिने "
          "रकम TRACES मा TDS को प्रोसेसिङले तय गर्छ। " + SHORT,
    secs=[("के लाग्छ, र कहिलेदेखि", [
        f"TDS काटिएन, वा ढिलो काटियो: काट्नुपर्ने मितिदेखि काटेको मितिसम्म, हरेक महिना वा महिनाको भागको {_R1} ब्याज "
        "(धारा 398(3)(a)(i), पुरानो 201(1A)(i))।",
        f"काटियो, तर ढिलो जम्मा भयो: काटेको मितिदेखि (जम्माको अन्तिम मितिदेखि होइन) जम्मा गरेको मितिसम्म, हरेक महिना वा महिनाको "
        f"भागको {_R15} ब्याज (धारा 398(3)(a)(ii), पुरानो 201(1A)(ii))।",
        f"विवरण ढिलो भरियो: अन्तिम मितिको भोलिपल्टदेखि भरेको दिनसम्म {_FEE} दैनिक, विवरणको TDS सम्म सीमित (धारा 427, पुरानो 234E)।",
        "ब्याज साधारण ब्याज हो। एउटै TDS मा दुवै भाग लाग्न सक्छन्। ब्याज विवरण भर्नुअघि तिर्नुपर्छ (धारा 398(3)(b)), "
        "र शुल्क पनि (धारा 427(2)(b))।"]),
          ("प्रयोग गरिएका अन्तिम मिति", [
        "जम्मा, Form 138, 140, 144: अर्को महिनाको 7 गतेसम्म; मार्चमा काटिएको TDS 30 अप्रिलसम्म (आयकर नियम, 2026 को नियम 218(2))।",
        "जम्मा र विवरण, Form 141: कटौतीको महिना सकिएको 30 दिनभित्र (नियम 218(3) र 219(5))।",
        "त्रैमासिक विवरण, Form 138, 140, 144: 31 जुलाई (अप्रिलदेखि जुन), 31 अक्टोबर (जुलाईदेखि सेप्टेम्बर), 31 जनवरी (अक्टोबरदेखि "
        "डिसेम्बर), 31 मे (जनवरीदेखि मार्च) (नियम 219(4))।",
        "ढिलो काटिएको भए जम्मा र विवरणका मिति तपाईंले वास्तवमा काटेको महिनाबाट चल्छन्; कहिल्यै नकाटिएको भए त्यो महिनाबाट "
        "जुन महिनामा TDS तिर्नुपर्थ्यो। तपाईंको विवरणको अन्तिम मिति फरक थियो, जस्तै थपिएको थियो भने, त्यो हाल्नुहोस्।"]),
          ("महिना कसरी गनिन्छन्", [
        "महिनाको भाग पूरा महिना हो: धारा 398(3)(a) मा “every month or part of a month” लेखिएको छ, र नियम 269(b) मा “any "
        "fraction of a month shall be deemed to be a full month”।",
        "कुन महिना, यो पाठले तय गर्दैन। एउटा व्याख्यामा अवधिले छुने सबै क्यालेन्डर महिना गनिन्छन्: 31 मे मा तिर्नुपर्ने, "
        "1 जुनमा काटियो भने 2 महिना। अर्कोमा सुरुको मितिबाट महिना गनिन्छन्: 31 मे देखि 1 जुन 1 महिना। यो पेजले क्यालेन्डर महिना "
        "लिन्छ, जबसम्म तपाईं अर्को छान्नुहुन्न, र अर्को व्याख्याको नतिजा पनि देखाउँछ। आफ्नो एकाउन्टेन्ट वा TRACES को डिफल्ट सारांशसँग "
        "जाँच गर्नुहोस्।",
        "पूर्णाङ्कन: नियम 269(c) ले “payable by the assessee” ब्याजका लागि रकमलाई ₹100 को गुणनसम्म तल झार्छ। TDS को प्रोसेसिङले "
        "भुक्तानीकर्तामा यो लगाउँछ कि लगाउँदैन, पक्का छैन, त्यसैले पेजले पूरै रकममा हिसाब गर्छ र फरक परे पूर्णाङ्कित "
        "अङ्क नोटमा देखाउँछ।",
        "विवरण ढिलो भर्दा कर निर्धारण अधिकारी (Assessing Officer) ले ₹10,000 देखि ₹1,00,000 सम्म जरिवाना पनि लगाउन सक्छ "
        "(धारा 461, पुरानो 271H); TDS, शुल्क र ब्याज तिरेर अन्तिम मितिको एक महिनाभित्र विवरण भर्नुभयो भने ढिलाइको जरिवाना "
        "लाग्दैन।",
        "1 अप्रिल 2026 अघि तिर्नुपर्ने TDS (भुक्तानी वा क्रेडिट, जुन पहिले हुन्छ, 31 मार्च 2026 वा त्यसअघि) मा 1961 को ऐन लागू हुन्छ "
        "(धाराहरू 201(1A) र 234E)।"])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "छोइएका क्यालेन्डर महिना", "months from the start date": "सुरुको मितिबाट गनिएका महिना",
    "calendar months": "क्यालेन्डर महिना", "months counted from the start date": "सुरुको मितिबाट गनिएका महिना",
    "for deducting late": "ढिलो काटेको", "for not deducting": "नकाटेको", "for depositing late": "ढिलो जम्मा गरेको",
    "late fee": "लेट शुल्क",
    ", the date you deducted it": " (तपाईंले काटेको दिन)", ", the date you deposited it": " (तपाईंले जम्मा गरेको दिन)",
    ", the date of the payee’s return (398(3)(c))": " (पाउनेको रिटर्नको मिति, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS को रकम",
    "The tax that should have been deducted on this payment": "यो भुक्तानीमा जति कर काटिनुपर्थ्यो",
    "Date it should have been deducted": "काट्नुपर्ने मिति",
    "The date you paid or credited the amount, whichever came first": "तपाईंले रकम दिएको वा खातामा हालेको दिन, जुन पहिले भयो",
    "Did you deduct it?": "के तपाईंले काट्नुभयो?", "Yes, late": "हो, ढिलो", "Yes, on time": "हो, समयमै", "No, not deducted": "होइन, काटिएन",
    "Date you actually deducted it": "तपाईंले वास्तवमा काटेको दिन", "Only if you deducted it late": "तपाईंले ढिलो काट्नुभएको भए मात्र",
    "Date you deposited it": "तपाईंले जम्मा गरेको दिन", "Or the day you plan to deposit it": "वा जम्मा गर्ने योजना भएको दिन",
    "The statement": "विवरण", "Statement or return": "विवरण वा रिटर्न",
    "This also sets the deposit due date": "यसैले जम्माको अन्तिम मिति पनि तय गर्छ",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: त्रैमासिक विवरण, बासिन्दालाई भुक्तानी (पुरानो 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: त्रैमासिक विवरण, तलब (पुरानो 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: त्रैमासिक विवरण, गैर-बासिन्दालाई भुक्तानी (पुरानो 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: चलान-सह-विवरण, व्यक्तिको भाडा वा सम्पत्ति खरिद, 194M भुक्तानी, क्रिप्टो",
    "Due date of the statement": "विवरणको अन्तिम मिति",
    "Blank: worked out from the Rules for the quarter or month of deduction": "खाली छोडे कटौतीको त्रैमास वा महिनाबाट, नियमअनुसार निकालिन्छ",
    "Date you filed it": "तपाईंले भरेको दिन",
    "Or the day you plan to file it. Blank: no late fee is worked out": "वा भर्ने योजना भएको दिन। खाली छोडे लेट शुल्क निकालिँदैन",
    "TDS in the whole statement": "पूरै विवरणको TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "शुल्क योभन्दा बढी हुन सक्दैन। खाली छोडे माथिको TDS रकम",
    "Counting months, and the payee’s own return": "महिना कसरी गन्ने, र पाउनेको आफ्नै रिटर्न",
    "Count part of a month as": "महिनाको भागलाई कसरी गन्ने",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ऐनले “every month or part of a month” भन्छ, तर कुन महिना भन्दैन। क्यालेन्डर महिनाले उत्ति नै वा बढी बन्छ।",
    "Each calendar month touched": "छोइएको हरेक क्यालेन्डर महिना", "Months from the start date": "सुरुको मितिबाट महिना",
    "Payee filed their return on": "पाउनेले रिटर्न यो दिन भर्यो",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "तपाईंले नकाटेको अवस्थामा मात्र, र पाउनेले रिटर्न भरेर यो आय गनेर कर तिरेको छ, र एकाउन्टेन्टले Form 149 मा यसको प्रमाणपत्र दिन्छ भने",
    "Interest and fee on this TDS": "यो TDS मा ब्याज र शुल्क",
    "Keep a TDS ledger for the year": "वर्षभरिको TDS खाता राख्नुहोस्", "Check the TDS rate and limit": "TDS को दर र सीमा हेर्नुहोस्",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "दरहरू लोड भएनन्। पेज फेरि खोल्नुहोस्।",
    "Enter the TDS amount and the date it should have been deducted.": "TDS को रकम र त्यसलाई काट्नुपर्ने मिति हाल्नुहोस्।",
    "The TDS amount can’t be below zero.": "TDS को रकम शून्यभन्दा कम हुन सक्दैन।",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS काट्नुपर्ने मिति हाल्नुहोस्: तपाईंले रकम दिएको वा खातामा हालेको दिन, जुन पहिले भयो।",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "तपाईंले वास्तवमा TDS काटेको मिति हाल्नुहोस्, वा “हो, समयमै” वा “होइन, काटिएन” छान्नुहोस्।",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "काटेको मिति काट्नुपर्ने मितिभन्दा अघि हुन सक्दैन। पहिल्यै काट्नुभएको भए “हो, समयमै” छान्नुहोस्।",
    "Enter the date you deposited the TDS, or the day you plan to.": "तपाईंले TDS जम्मा गरेको दिन, वा जम्मा गर्ने योजना भएको दिन हाल्नुहोस्।",
    "The deposit date can’t be before the date you deducted the TDS.": "जम्माको मिति TDS काटेको मितिभन्दा अघि हुन सक्दैन।",
    "The deposit date can’t be before the date the TDS should have been deducted.": "जम्माको मिति TDS काट्नुपर्ने मितिभन्दा अघि हुन सक्दैन।",
    "No interest or fee <em>on these dates</em>": "<em>यी मितिमा</em> कुनै ब्याज वा शुल्क छैन",
    "No interest or fee on these dates": "यी मितिमा कुनै ब्याज वा शुल्क छैन",
    "No interest or fee on these dates.": "यी मितिमा कुनै ब्याज वा शुल्क छैन।",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS समयमै काटियो र जम्मा भयो, र विवरण अन्तिम मितिसम्म भरियो।",
    "TDS deducted and deposited on time.": "TDS समयमै काटियो र जम्मा भयो।",
    "Late statement fee": "ढिलो भरेको विवरणको शुल्क", "Days late": "कति दिन ढिलो", "Not entered": "हालिएन",
    "Deposit was due by": "जम्माको अन्तिम मिति", "Statement was due by": "विवरणको अन्तिम मिति",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "विवरण भर्नुअघि ब्याज तिर्नुहोस् (धारा 398(3)(b))। कुनै लेट शुल्क हेर्न भरेको मिति हाल्नुहोस्।",
    "Should have been deducted on": "यो दिन काट्नुपर्थ्यो", "The date of payment or credit, whichever came first": "भुक्तानी वा क्रेडिटको मिति, जुन पहिले हुन्छ",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "ढिलो काटेको ब्याज, 398(3)(a)(i), पुरानो 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "नकाटेको ब्याज, 398(3)(a)(i), पुरानो 201(1A)",
    "Deducted on time, so nothing is charged": "समयमै काटियो, त्यसैले केही लाग्दैन",
    "Deposit due date": "जम्माको अन्तिम मिति",
    "The 7th of the next month after you deducted it (rule 218)": "तपाईंले काटेको महिनाको अर्को महिनाको 7 गते (नियम 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "TDS तिर्नुपर्ने महिनाको अर्को महिनाको 7 गते (नियम 218)",
    "30 April, for March after you deducted it (rule 218)": "मार्चमा काटेको TDS का लागि 30 अप्रिल (नियम 218)",
    "30 April, for March after the TDS fell due (rule 218)": "मार्चमा तिर्नुपर्ने TDS का लागि 30 अप्रिल (नियम 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "तपाईंले काटेको महिना सकिएको 30 दिन (नियम 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "TDS तिर्नुपर्ने महिना सकिएको 30 दिन (नियम 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "ढिलो जम्मा गरेको ब्याज, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "ढिलो जम्मा गरेको ब्याज, 398(3)(a)(ii), पुरानो 201(1A)",
    "Nothing was deducted, so this part does not apply": "केही काटिएकै छैन, त्यसैले यो भाग लागू हुँदैन",
    "Statement due date": "विवरणको अन्तिम मिति",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: महिना सकिएको 30 दिन (नियम 219(5))",
    "Late fee, section 427, old 234E": "लेट शुल्क, धारा 427, पुरानो 234E",
    "Enter the date you filed or plan to file to work it out": "यो निकाल्न भरेको मिति, वा भर्ने योजना भएको दिन हाल्नुहोस्",
    "Interest and fee in all": "कुल ब्याज र शुल्क",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% पाउनेको रिटर्नसम्म तब मात्र चल्छ जब तपाईंलाई चुककर्ता (in default) मानिँदैन: पाउनेले आय गन्यो, कर तिर्यो, र एकाउन्टेन्टले "
        "Form 149 मा यसको प्रमाणपत्र दिन्छ (धारा 398(2))।",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "ऐनले 1% लाई कर “is deducted” भएको मितिसम्म चलाउँछ। जहाँ कहिल्यै काटिएकै छैन, हामी जम्मा गरेको मितिसम्म गन्छौँ। यो व्याख्या "
        "पक्का होइन; पाउनेले रिटर्न भरेर कर तिरिसकेको भए, पाउनेको रिटर्नवाला ऐच्छिक कोठा हेर्नुहोस्।",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "विवरणको मिति TDS तिर्नुपर्ने महिनाबाट चल्छ। तपाईंको विवरण अर्कै मितिसम्म तिर्नुपर्ने थियो भने, त्यो हाल्नुहोस्।",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "ब्याज र शुल्क: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1। महिना गन्ने तरिका: $2।"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 र $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "ढिलो काटेको, $1 महिना"),
    (r"^Depositing late, " + RATE + r" a month$", "ढिलो जम्मा गरेको, $1 महिना"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>जरिवानाको जोखिम।</b> $1 को एक महिनाभन्दा बढीपछि भरियो, त्यसैले कर निर्धारण अधिकारी (Assessing Officer) ले $2 देखि $3 सम्मको जरिवाना पनि "
     "लगाउन सक्छ (धारा 461, पुरानो 271H)।"),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>ढिलाइको कुनै जरिवाना छैन</b>, यदि TDS, शुल्क र ब्याज भर्नुअघि तिरिए र तपाईं $1 सम्म भर्नुहुन्छ भने (धारा 461(2))।"),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 देखि $2$3 सम्म: $4 ($5)। $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 मा जम्मा गरियो, अन्तिम मितिसम्म, त्यसैले केही लाग्दैन"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 मा जम्मा गरियो, अन्तिम मितिपछि, त्यसैले ब्याज काटेको मिति $2 देखि चल्छ: $3 ($4)। $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: त्रैमासको अन्तिम मिति (नियम 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 मा भरियो, अन्तिम मितिसम्म, त्यसैले कुनै शुल्क छैन"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 देखि $2 सम्म: $3 × $4 = $5, काटिनुपर्ने कर $6 सम्म सीमित"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 देखि $2 सम्म: $3 × $4 = $5, $6 को सीमाभित्र"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>गन्ने अर्को तरिका।</b> $1 बाट ब्याज $3 को सट्टा $2 बन्छ ($4), कुल $5। ऐनले कुन महिना भन्ने हो भन्दैन।"),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 मा $1, $4 मा $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 मा $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "TDS लाई पहिले $1 सम्म तल पूर्णाङ्कन गरियो भने (नियम 269(c); TDS को ब्याजका लागि पक्का छैन), ब्याज $2 बन्छ।"),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "जम्मा र विवरणका मिति $1 बाट चल्छन्, तपाईंले काटेको महिना। त्यो भुक्तानीको विवरण अर्कै मितिसम्म तिर्नुपर्ने थियो भने, त्यो हाल्नुहोस्।"),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "पूरै विवरणको TDS यो TDS भन्दा कम हुन सक्दैन, त्यसैले सीमा $1 हो।"),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "यो आयकर ऐन, 2025 अन्तर्गत $1 देखि तिर्नुपर्ने TDS का लागि हो। जहाँ भुक्तानी वा क्रेडिट 31 मार्च 2026 वा त्यसअघि भयो, त्यहाँ 1961 को ऐन लागू हुन्छ (धाराहरू 201(1A) र 234E)।"),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS ढिलाइको ब्याज र शुल्क: $1 (ढिलो काटेको $2, ढिलो जम्मा गरेको $3, लेट शुल्क $4)। TaxBachat मा निकालिएको; सल्लाह होइन।"),
]
