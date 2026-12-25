"""Hindi page hi/pro-plan-tracker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pro_tracker.py (the form), static/t/pro-tracker-page.js with t/pro-tracker.js,
t/pro-common.js. The steps bar and the shared pay fields are in pro_life_events_plan.PRO_E."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR
_ITEM = (r"(80C investments \(PPF, ELSS, tax-saver FD, life cover, tuition fees\)|Home-loan principal \(counts inside the 80C limit\)|"
         r"Health premium for you, spouse and children \(80D\)|Health premium for your parents \(80D\)|Your own NPS, 80CCD\(1B\)|"
         r"Home-loan interest \(section 24\(b\), a home you live in\)|Rent paid \(for the HRA exemption\))")
_OPT = (r"(ELSS fund \(80C\)|5-year tax-saver FD \(80C\)|PPF \(80C\)|Your own NPS, 80CCD\(1B\)|Health premium for you and your family \(80D\)|"
        r"Health premium for your parents \(80D\)|Employer NPS through your salary \(80CCD\(2\)\))")
_SHORTN = r"(80C investments|Home-loan principal|Health premium for you, spouse and children|Health premium for your parents|Your own NPS, 80CCD|Home-loan interest|Rent paid)"

PAGE = dict(
    name="अपनी कर योजना पर नज़र रखें",
    title=f"साल भर अपनी कर योजना पर नज़र रखें, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="अब तक भरा पैसा अपनी कर योजना से महीने-दर-महीने मिलाएँ: पीछे या आगे, कमी पर कितना कर, TDS की जाँच और साल के अंत के बचाव के रास्ते।",
    blurb="अब तक भरी रक़म डालें और देखें कि योजना से क्या पीछे है, उस पर कितना कर, अपेक्षित TDS, और 31 मार्च से पहले आख़िरी रास्ते।",
    h1="साल भर अपनी कर योजना पर नज़र रखें",
    lede="आपकी सहेजी योजना के लिए औज़ार। इस साल अब तक भरी रक़म डालें। आपको हर मद ठीक, पीछे या आगे दिखेगी, रुपयों में कमी, उस कमी पर कर, 31 मार्च तक पूरा करने की रक़म, "
         "TDS की जाँच, और जनवरी से वे आख़िरी रास्ते जो अब भी चलते हैं।",
    small="यह जानकारी है, सलाह नहीं। यह आपकी डाली जानकारी और इस साइट के अपने आँकड़ों पर बनी योजना है। हर आँकड़ा आयकर विभाग के पोर्टल और नियोक्ता के पेरोल से मिलाएँ, "
          "और कुछ करने से पहले किसी चार्टर्ड अकाउंटेंट से मिलें। " + SHORT,
    secs=[("इसे कैसे पढ़ें", [
        "हर मद की योजना वह है जो आपने घोषित किया, और दूसरे पन्नों पर सहेजी योजना जो जोड़ती है, क़ानूनी सीमा के भीतर।",
        "किराया, गृह ऋण जैसी मद, जो साल भर में भरी जाती है, बराबर फैलाव से मिलाई जाती है: उसके 10% के भीतर हो तो ठीक। एकमुश्त मद (निवेश या प्रीमियम) जनवरी से पहले देर से नहीं मानी जाती।",
        "कमी पर कर = बाक़ी सब योजना के हिसाब से और यह मद आपकी भरी रक़म पर रखकर कर, घटा योजना वाला कर। ज़्यादातर मदें सिर्फ़ पुरानी व्यवस्था में मायने रखती हैं; नई व्यवस्था में पन्ना यह बताता है।"]),
          ("यह पन्ना कौन से नियम लगाता है", [
        "सीमाएँ: 80C (अब धारा 123) कुल ₹1.5 लाख, NPS 80CCD(1B) (धारा 124) ₹50,000, 80D (धारा 126) ₹25,000 या वरिष्ठ नागरिक के लिए ₹50,000, गृह ऋण ब्याज ₹2 लाख।",
        "साल के लिए सिर्फ़ 31 मार्च तक भरा पैसा गिना जाता है। सबूत जमा करने की नियोक्ता की अंतिम तारीख़ पहले होती है और नियोक्ता के हिसाब से बदलती है (HR से पूछें; देर वाली मद रिटर्न में माँगी जा सकती है)।",
        "TDS: पेरोल आपके वेतन और अपने पास के सबूतों से साल का कर आँकता है, बचा हुआ बाक़ी महीनों में काटता है, और अंतिम कर रिटर्न भरते समय तय होता है (आम शब्दों में; आपके नियोक्ता का तरीक़ा अलग हो सकता है)।"]),
          ("सवाल", [
        "क्या मेरा डेटा कहीं भेजा जाता है? नहीं। गणना आपके ब्राउज़र में होती है। आँकड़े सिर्फ़ इसी ब्राउज़र में रखे जाते हैं, ताकि योजना के दूसरे पन्ने उन्हें फिर इस्तेमाल कर सकें।",
        "नई व्यवस्था में कुछ भी पीछे क्यों नहीं दिखता? क्योंकि वहाँ 80C, 80D और 80CCD(1B) कर नहीं घटाते, इसलिए कमी पर कोई कर नहीं लगता।"])])

W = {
    "80C investments": "80C निवेश", "Home-loan principal": "गृह ऋण का मूलधन", "Health premium for you, spouse and children": "आपके, पति/पत्नी और बच्चों का स्वास्थ्य प्रीमियम",
    "Health premium for your parents": "माता-पिता का स्वास्थ्य प्रीमियम", "Your own NPS, 80CCD": "आपका अपना NPS, 80CCD", "Home-loan interest": "गृह ऋण का ब्याज",
    "Rent paid": "दिया गया किराया", "old": "पुरानी", "new": "नई",
}

E = {
    # the form (tools/pro_tracker.py)
    "Where you are in the year": "साल में आप कहाँ हैं", "Salary months received so far": "अब तक मिले वेतन के महीने",
    "0 to 12; blank uses today’s date (April = 0 until the April pay)": "0 से 12; खाली हो तो आज की तारीख़ से (अप्रैल का वेतन आने तक 0)",
    "The year-to-date figure on your latest payslip": "आपकी नई वेतन पर्ची पर साल का अब तक का आँकड़ा", "Show year-end rescue options now": "साल के अंत के बचाव के रास्ते अभी दिखाएँ",
    "They switch on by themselves from January": "ये जनवरी से अपने आप दिखने लगते हैं",
    "The planned amounts come from your pay and deductions below and from the plan you saved on the other planning pages.":
        "योजना वाली रक़में नीचे दिए आपके वेतन और कटौतियों से, और योजना के दूसरे पन्नों पर सहेजी योजना से आती हैं।",
    "80C investments paid so far": "अब तक भरे 80C निवेश", "PPF, ELSS, FD, life cover, tuition; not your PF": "PPF, ELSS, FD, जीवन बीमा, ट्यूशन फ़ीस; आपका PF नहीं",
    "I have given the proof to my employer": "मैंने नियोक्ता को सबूत दे दिया है", "Home-loan principal paid so far": "अब तक चुकाया गृह ऋण मूलधन",
    "Health premium paid so far: you and family": "अब तक भरा स्वास्थ्य प्रीमियम: आप और परिवार", "Health premium paid so far: your parents": "अब तक भरा स्वास्थ्य प्रीमियम: आपके माता-पिता",
    "Own NPS paid so far (80CCD(1B))": "अब तक भरा अपना NPS (80CCD(1B))", "Home-loan interest paid so far": "अब तक भरा गृह ऋण ब्याज",
    "Your share, a home you live in": "आपका हिस्सा, अपने रहने वाला घर", "Rent paid so far": "अब तक दिया किराया", "Your plan inputs": "आपकी योजना की जानकारी",
    "Health premium planned: you and family": "योजना में स्वास्थ्य प्रीमियम: आप और परिवार", "Health premium planned: your parents": "योजना में स्वास्थ्य प्रीमियम: आपके माता-पिता",
    "Other 80C planned": "योजना में दूसरा 80C", "A year, not your PF": "साल का, आपका PF नहीं", "Own NPS planned (80CCD(1B))": "योजना में अपना NPS (80CCD(1B))",
    "Home-loan interest planned a year": "योजना में साल का गृह ऋण ब्याज", "Home-loan principal planned a year": "योजना में साल का गृह ऋण मूलधन",
    "Your plan, tracked": "आपकी योजना, नज़र में", "Enter your pay to see where you stand.": "आप कहाँ हैं, यह देखने के लिए अपना वेतन डालें।",
    # results (static/t/pro-tracker-page.js, t/pro-tracker.js)
    "Enter your yearly pay package (CTC) to start, or finish your plan on the other planning pages first.":
        "शुरू करने के लिए अपना साल का वेतन पैकेज (CTC) डालें, या पहले योजना के दूसरे पन्नों पर अपनी योजना पूरी करें।",
    "Done": "पूरा", "Ahead": "आगे", "On track": "ठीक", "Behind": "पीछे", "Not due yet": "अभी देय नहीं",
    "Short, but no tax effect in the new regime": "कम, पर नई व्यवस्था में कर पर कोई असर नहीं",
    "Item": "मद", "Planned for the year": "साल की योजना", "Paid so far": "अब तक भरा", "Expected by now": "अब तक अपेक्षित", "Status": "स्थिति",
    "Gap by year end at this pace": "इस रफ़्तार पर साल के अंत तक कमी", "Tax the gap costs": "कमी पर कर", "To catch up": "पूरा करने के लिए",
    "Item by item": "मद-दर-मद", "How this is worked out": "यह कैसे निकाला गया", "TDS check": "TDS जाँच", "TDS deducted so far": "अब तक कटा TDS",
    "not entered": "नहीं डाला", "Tax you are on course to owe this year": "इस साल आप पर बनने वाला कर",
    "Tax payroll should collect (counting only items with proofs given)": "पेरोल को जितना कर काटना चाहिए (सिर्फ़ सबूत दी गई मदें गिनकर)",
    "Still to deduct": "अभी काटना बाक़ी", "Year’s TDS if the monthly cut stays as it is": "महीने की कटौती ऐसी ही रहे तो साल का TDS",
    "TDS is the employer’s estimate. Bonus, a change of job, other income and the proofs payroll has seen can all move it. The final tax is settled when you file.":
        "TDS नियोक्ता का अंदाज़ा है। बोनस, नौकरी बदलना, दूसरी आय और पेरोल के देखे सबूत, सब इसे बदल सकते हैं। अंतिम कर रिटर्न भरते समय तय होता है।",
    "Proofs not given yet": "अभी तक न दिए सबूत", "Dated steps from your saved plan": "आपकी सहेजी योजना के तारीख़ वाले क़दम",
    "Option": "रास्ता", "Most you can add": "ज़्यादा से ज़्यादा कितना जोड़ सकते हैं", "Tax saved": "बचा कर", "Per ₹100": "हर ₹100 पर", "Lock-in": "बंद रहने की अवधि",
    "Your money": "आपका पैसा", "Year-end rescue": "साल के अंत का बचाव", "Year-end rescue (shown automatically from January)": "साल के अंत का बचाव (जनवरी से अपने आप दिखता है)",
    "Ranked by tax saved per rupee, then by the shorter lock-in. Do not lock up money you may need just for tax. Only payments made on or before 31 March count for this year. Your employer’s proof cut-off is often earlier and varies, so ask HR; payments after it can still be claimed when you file.":
        "हर रुपये पर बचे कर के क्रम में, फिर कम बंद रहने की अवधि से। सिर्फ़ कर के लिए वह पैसा बंद न करें जिसकी ज़रूरत पड़ सकती है। इस साल के लिए सिर्फ़ 31 मार्च तक का भुगतान गिना जाता है। "
        "नियोक्ता की सबूत की अंतिम तारीख़ अक्सर पहले होती है और बदलती है, इसलिए HR से पूछें; उसके बाद का भुगतान रिटर्न में माँगा जा सकता है।",
    "Year-end rescue switches on by itself from January. Tick the box above to see it now.": "साल के अंत का बचाव जनवरी से अपने आप दिखता है। अभी देखने के लिए ऊपर का बॉक्स चुनें।",
    "<b>Nothing is behind.</b>": "<b>कुछ भी पीछे नहीं।</b>", "Nothing is behind.": "कुछ भी पीछे नहीं।",
    "Tax at the pace you are on": "आपकी रफ़्तार पर कर", "Difference": "फ़र्क़", "You are <em>on track</em> with your plan": "आप अपनी योजना के हिसाब से <em>ठीक</em> चल रहे हैं",
    "You are on track with your plan": "आप अपनी योजना के हिसाब से ठीक चल रहे हैं", "Your investments are <em>on track</em>; check the TDS warning below":
        "आपके निवेश <em>ठीक</em> चल रहे हैं; नीचे TDS की चेतावनी देखें", "Your investments are on track; check the TDS warning below": "आपके निवेश ठीक चल रहे हैं; नीचे TDS की चेतावनी देखें",
    "Information, not advice. Check dates with your employer’s payroll.": "यह जानकारी है, सलाह नहीं। तारीख़ें नियोक्ता के पेरोल से मिलाएँ।",
    "In the new regime these deductions do not cut tax, so a gap costs nothing in tax. Only employer NPS and the standard deduction count.":
        "नई व्यवस्था में ये कटौतियाँ कर नहीं घटातीं, इसलिए कमी पर कोई कर नहीं। सिर्फ़ नियोक्ता NPS और मानक कटौती गिनी जाती हैं।",
    "At most ₹1.5 lakh a year in PPF; deposits made by the 5th of the month earn that month’s interest.": "PPF में साल में ज़्यादा से ज़्यादा ₹1.5 लाख; महीने की 5 तारीख़ तक जमा पर उस महीने का ब्याज मिलता है।",
    "Market risk: the value can fall. Gains above ₹1.25 lakh a year are taxed when sold.": "बाज़ार का जोखिम: मूल्य गिर सकता है। बेचने पर साल में ₹1.25 लाख से ऊपर के लाभ पर कर लगता है।",
    "Interest is taxed at your slab rate every year.": "ब्याज पर हर साल आपकी स्लैब दर से कर लगता है।",
    "Extra ₹50,000 on top of 80C. Part of the corpus is taxed when you take it.": "80C के ऊपर ₹50,000 और। निकालते समय कोष के एक हिस्से पर कर लगता है।",
    "Buy it only if you need the cover. A cash payment does not count, except up to ₹5,000 for a preventive check-up.": "बीमा तभी लें जब ज़रूरत हो। नक़द भुगतान नहीं गिना जाता, जाँच (preventive check-up) के ₹5,000 तक को छोड़कर।",
    "Pay by bank transfer or card, not cash.": "बैंक ट्रांसफ़र या कार्ड से भरें, नक़द नहीं।",
    "3 years": "3 साल", "5 years, no early exit": "5 साल, पहले नहीं निकाल सकते", "15 years; part-withdrawals from year 7": "15 साल; 7वें साल से आंशिक निकासी",
    "Until age 60; limited early exit": "60 की उम्र तक; पहले सीमित निकासी", "None, but the premium is spent": "कोई नहीं, पर प्रीमियम ख़र्च हो जाता है",
    "Yes, locked for 3 years": "हाँ, 3 साल बंद", "Yes, locked for 5 years": "हाँ, 5 साल बंद", "Yes, locked long": "हाँ, लंबे समय बंद", "Yes, locked until 60": "हाँ, 60 तक बंद",
    "No: the premium is a cost, you get cover": "नहीं: प्रीमियम ख़र्च है, बदले में बीमा मिलता है",
    "In the new regime almost every last-minute option is closed: 80C, 80D and NPS 80CCD(1B) do not apply. If the old regime would still win once you add them, you can pick the old regime when you file your return.":
        "नई व्यवस्था में आख़िरी समय के लगभग सारे रास्ते बंद हैं: 80C, 80D और NPS 80CCD(1B) लागू नहीं होते। अगर इन्हें जोड़कर पुरानी व्यवस्था जीतती हो, तो रिटर्न भरते समय पुरानी व्यवस्था चुन सकते हैं।",
    "Your TDS is in line with the tax you are on course to owe.": "आपका TDS आप पर बनने वाले कर के हिसाब से ठीक है।",
    "No salary month has passed yet, so there is no TDS to check.": "अभी वेतन का कोई महीना नहीं बीता, इसलिए जाँचने को कोई TDS नहीं।",
    "Enter the TDS deducted so far (the year-to-date figure on your latest payslip) to see what is expected for the remaining months.":
        "बाक़ी महीनों में क्या अपेक्षित है, यह देखने के लिए अब तक कटा TDS डालें (नई वेतन पर्ची पर साल का अब तक का आँकड़ा)।",
    "Payroll counts only what it holds. Dates vary by employer: ask HR for the cut-off.": "पेरोल सिर्फ़ वही गिनता है जो उसके पास है। तारीख़ें नियोक्ता के हिसाब से बदलती हैं: अंतिम तारीख़ HR से पूछें।",
    "No plan saved yet": "अभी कोई योजना सहेजी नहीं", "Payment receipt dated on or before 31 March": "31 मार्च या उससे पहले की तारीख़ वाली भुगतान रसीद",
    "Receipts and certificates for the items listed": "सूची की मदों की रसीदें और प्रमाणपत्र",
}

P = [
    (r"^" + _ITEM + r"$", "$0"),  # dropped below; the item labels are W-free E entries
    (r"^(\d+) items? behind</em>: " + A + r" short of your plan$", "$0"),
    (r"^<em>(\d+) items? behind</em>: " + A + r" short of your plan$", "<em>$1 मदें पीछे</em>: योजना से $2 कम"),
    (r"^(\d+) items? behind: " + A + r" short of your plan$", "$1 मदें पीछे: योजना से $2 कम"),
    (r"^Month (\d+) of 12 paid\. Tax at plan " + A + r", at your pace " + A + r"\.$", "12 में से $1 महीने का वेतन मिला। योजना पर कर $2, आपकी रफ़्तार पर $3।"),
    (r"^<b>(\d+) items? behind</b>, " + A + r" short of the plan in all\. Catching up recovers about " + A + r" in tax\.$",
     "<b>$1 मदें पीछे</b>, योजना से कुल $2 कम। पूरा करने से लगभग $3 कर बचता है।"),
    (r"^<b>Nothing is behind\.</b> At this pace you are ahead of the plan: tax would be " + A + r" lower than planned\.$",
     "<b>कुछ भी पीछे नहीं।</b> इस रफ़्तार पर आप योजना से आगे हैं: कर योजना से $1 कम रहेगा।"),
    (r"^(On track|Ahead|Behind|Done|Not due yet) \(no proof yet\)$", "$1 (अभी सबूत नहीं)"),
    (r"^" + A + r" a month$", "महीने का $1"), (r"^" + A + r" now$", "अभी $1"),
    (r"^<b>(.+?)\.</b> Planned " + A + r" = " + A + r" declared(?: \+ " + A + r" added by your saved plan)?(\. Expected by now = .+|\. A lump-sum item is called late only from January \(month 9 on\); before that it shows as not due yet\.)( Tax the gap costs = .+)?$", "$0"),
    (r"^Tax at plan " + A + r" in the (old|new) regime \(new " + A + r", old " + A + r"\)\. Tax at the pace you are on " + A + r"\. The difference is " + A + r"\.$",
     "$2 व्यवस्था में योजना पर कर $1 (नई $3, पुरानी $4)। आपकी रफ़्तार पर कर $5। फ़र्क़ $6 है।"),
    (r"^Average a month so far \((\d+) months\)$", "अब तक महीने का औसत ($1 महीने)"),
    (r"^Expected TDS a month for the last (\d+) months$", "आख़िरी $1 महीनों में महीने का अपेक्षित TDS"),
    (r"^Tax at plan \((old|new) regime\)$", "योजना पर कर ($1 व्यवस्था)"),
    (r"^Your TDS may rise from about " + A + r" a month to about " + A + r" a month for the last (\d+) months\. Check with payroll before the proof deadline\.$",
     "आख़िरी $3 महीनों में आपका TDS महीने के लगभग $1 से बढ़कर लगभग $2 हो सकता है। सबूत की अंतिम तारीख़ से पहले पेरोल से पूछ लें।"),
    (r"^At the pace so far you would have about " + A + r" more TDS deducted than the tax you owe\. That comes back as a refund when you file, not during the year\.$",
     "अब तक की रफ़्तार पर आपका TDS आपके कर से लगभग $1 ज़्यादा कटेगा। यह रिटर्न भरने पर रिफ़ंड बनकर लौटेगा, साल के दौरान नहीं।"),
    (r"^At the pace so far, TDS would fall about " + A + r" short of the tax payroll should be collecting, which is why the monthly cut is expected to rise\.$",
     "अब तक की रफ़्तार पर TDS उस कर से लगभग $1 कम रहेगा जो पेरोल को काटना चाहिए, इसीलिए महीने की कटौती बढ़ने की उम्मीद है।"),
    (r"^The year’s pay is done\. TDS " + A + r" against tax of about " + A + r": a refund of about " + A + r" is likely\.$",
     "साल का वेतन पूरा हुआ। लगभग $2 के कर के सामने TDS $1: लगभग $3 का रिफ़ंड संभव है।"),
    (r"^The year’s pay is done\. TDS " + A + r" against tax of about " + A + r": about " + A + r" is left to pay when you file\.$",
     "साल का वेतन पूरा हुआ। लगभग $2 के कर के सामने TDS $1: रिटर्न भरते समय लगभग $3 भरना बाक़ी है।"),
    (r"^The year’s pay is done\. TDS " + A + r" against tax of about " + A + r"\.$", "साल का वेतन पूरा हुआ। लगभग $2 के कर के सामने TDS $1।"),
    (r"^The three 80C options share one room of " + A + r" this year, so you cannot add their savings together\. Each line shows the tax cut if you used the whole room on that option alone\.$",
     "80C के तीनों रास्ते इस साल $1 की एक ही जगह साझा करते हैं, इसलिए इनकी बचत जोड़ी नहीं जा सकती। हर पंक्ति दिखाती है कि पूरी जगह सिर्फ़ उसी रास्ते में लगाने पर कितना कर घटेगा।"),
    (r"^Only your employer can set this up, from a future payroll; pay already paid cannot be changed\. The room shown is for the (\d+) months left\. Many employers do not offer it mid-year\.$",
     "इसे सिर्फ़ नियोक्ता आगे के पेरोल से शुरू कर सकता है; पहले दिया वेतन बदला नहीं जा सकता। दिखाई जगह बचे $1 महीनों की है। बहुत से नियोक्ता साल के बीच यह नहीं देते।"),
    (r"^<b>" + _OPT + r":</b> (.+)$", "<b>$1:</b> $2"),
    (r"^No last-minute option cuts your tax under these figures: the limits are used, or the (old|new) regime does not allow them\.$",
     "इन आँकड़ों पर आख़िरी समय का कोई रास्ता आपका कर नहीं घटाता: सीमाएँ भर चुकी हैं, या $1 व्यवस्था इनकी इजाज़त नहीं देती।"),
    (r"^<b>Worth a look:</b> with the old-regime limits filled, the old regime would be about " + A + r" cheaper than the new one\. You can choose it when you file\.$",
     "<b>देखने लायक़:</b> पुरानी व्यवस्था की सीमाएँ भरने पर पुरानी व्यवस्था नई से लगभग $1 सस्ती होगी। रिटर्न भरते समय इसे चुन सकते हैं।"),
    (r"^Payroll counts only what it holds\. Without proofs for (.+), it may deduct about " + A + r" more TDS than your true tax\. You get that back as a refund when you file, but your cash is tied up until then\. Proof dates vary by employer; ask HR for yours\.$",
     "पेरोल सिर्फ़ वही गिनता है जो उसके पास है। $1 के सबूतों के बिना यह आपके असली कर से लगभग $2 ज़्यादा TDS काट सकता है। यह रिटर्न भरने पर रिफ़ंड बनकर लौटता है, पर तब तक आपका पैसा अटका रहता है। "
     "सबूत की तारीख़ें नियोक्ता के हिसाब से बदलती हैं; अपनी HR से पूछें।"),
    (r"^" + _ITEM + r"; (.+)$", "$1; $2"),
    (r"^No saved plan was found in this browser, so only what you entered here is tracked\. Build your plan on (<a [^>]+>)step 1</a> and the other planning pages\.$",
     "इस ब्राउज़र में कोई सहेजी योजना नहीं मिली, इसलिए सिर्फ़ यहाँ डाली जानकारी पर नज़र रखी जा रही है। अपनी योजना $1क़दम 1</a> और योजना के दूसरे पन्नों पर बनाएँ।"),
    (r"^by (\d{4}-\d\d-\d\d)$", "$1 तक"), (r"^by (\d{4}-\d\d-\d\d) — date has passed$", "$1 तक — तारीख़ निकल चुकी है"),
    (r"^Catch up on " + _SHORTN + r": " + A + r" more by 31 March$", "$1 पूरा करें: 31 मार्च तक $2 और"),
    (r"^About " + A + r" a month for (\d+) months, or " + A + r" in one go\. Leaving it costs about " + A + r" in tax this year\.$",
     "$2 महीनों तक महीने का लगभग $1, या एक बार में $3। छोड़ देने पर इस साल लगभग $4 कर लगता है।"),
    (r"^Pay " + A + r" before 31 March\. Leaving it costs about " + A + r" in tax this year\.$", "31 मार्च से पहले $1 भरें। छोड़ देने पर इस साल लगभग $2 कर लगता है।"),
    (r"^Year-end option: " + _OPT + r" up to " + A + r"$", "साल के अंत का रास्ता: $1, $2 तक"),
    (r"^Cuts tax by about " + A + r" if you use the whole room\. Lock-in: (.+)\.$", "पूरी जगह इस्तेमाल करें तो लगभग $1 कर घटता है। बंद रहने की अवधि: $2।"),
    (r"^Give your employer proofs for (\d+) items?$", "नियोक्ता को $1 मदों के सबूत दें"),
    (r"^Tracking my tax plan: (.+)$", "अपनी कर योजना पर नज़र: $1"),
    (r"^(\d+) items? (?:are|is) behind, " + A + r" short of your plan; catching up saves about " + A + r" in tax(, but the tax deducted from your pay is running short of what you owe|, but the tax deducted from your pay may jump in the last months)?$",
     "$1 मदें पीछे हैं, योजना से $2 कम; पूरा करने से लगभग $3 कर बचता है$4"),
    (r"^No plan saved yet(, but the tax deducted from your pay is running short of what you owe|, but the tax deducted from your pay may jump in the last months)$",
     "अभी कोई योजना सहेजी नहीं$1"),
    (r"^You are on track with your plan(, but the tax deducted from your pay is running short of what you owe|, but the tax deducted from your pay may jump in the last months)$",
     "आप अपनी योजना के हिसाब से ठीक चल रहे हैं$1"),
]
W.update({", but the tax deducted from your pay is running short of what you owe": ", पर आपके वेतन से कटा कर आपके देय कर से कम पड़ रहा है",
          ", but the tax deducted from your pay may jump in the last months": ", पर आख़िरी महीनों में आपके वेतन से कटने वाला कर बढ़ सकता है"})
E.update({
    "80C investments (PPF, ELSS, tax-saver FD, life cover, tuition fees)": "80C निवेश (PPF, ELSS, टैक्स-सेवर FD, जीवन बीमा, ट्यूशन फ़ीस)",
    "Home-loan principal (counts inside the 80C limit)": "गृह ऋण का मूलधन (80C की सीमा में गिना जाता है)",
    "Health premium for you, spouse and children (80D)": "आपके, पति/पत्नी और बच्चों का स्वास्थ्य प्रीमियम (80D)",
    "Health premium for your parents (80D)": "माता-पिता का स्वास्थ्य प्रीमियम (80D)", "Your own NPS, 80CCD(1B)": "आपका अपना NPS, 80CCD(1B)",
    "Home-loan interest (section 24(b), a home you live in)": "गृह ऋण का ब्याज (धारा 24(b), अपने रहने वाला घर)",
    "Rent paid (for the HRA exemption)": "दिया गया किराया (HRA छूट के लिए)",
    "ELSS fund (80C)": "ELSS फ़ंड (80C)", "5-year tax-saver FD (80C)": "5 साल की टैक्स-सेवर FD (80C)", "PPF (80C)": "PPF (80C)",
    "Health premium for you and your family (80D)": "आपका और परिवार का स्वास्थ्य प्रीमियम (80D)",
    "Employer NPS through your salary (80CCD(2))": "वेतन के ज़रिए नियोक्ता NPS (80CCD(2))",
})

# Each "How this is worked out" item, with its optional parts as separate entries.
_LUMP = r"\. A lump-sum item is called late only from January \(month 9 on\); before that it shows as not due yet\."
_LUMP_HI = "। एकमुश्त मद जनवरी (महीना 9) से ही देर मानी जाती है; उससे पहले यह ‘अभी देय नहीं’ दिखती है।"
_MON = r"\. Expected by now = " + A + r" × (\d+)/12 = " + A + r"; you are (more than 10% under it|more than 10% over it|within 10% of it)\."
_GAP = r" Tax the gap costs = tax with everything else at plan and this item at " + A + r", less tax at plan \(" + A + r"\)\."
W.update({"more than 10% under it": "इससे 10% से ज़्यादा कम", "more than 10% over it": "इससे 10% से ज़्यादा ऊपर", "within 10% of it": "इसके 10% के भीतर"})


def _gap(a, b):
    return f" कमी पर कर = बाक़ी सब योजना पर और यह मद ${a} पर रखकर कर, घटा योजना वाला कर (${b})।"


def _mon(a, b, c, d):
    return f"। अब तक अपेक्षित = ${a} × ${b}/12 = ${c}; आप ${d} हैं।"


_HEAD = r"^<b>(.+?)\.</b> Planned " + A + r" = " + A + r" declared"
_HEAD_HI = "<b>$1।</b> योजना $2 = घोषित $3"
_PLAN = r" \+ " + A + r" added by your saved plan"
_PLAN_HI = " + सहेजी योजना से जुड़ा $4"
P = [p for p in P if p[1] != "$0"]
for plan in (0, 1):
    k = 4 + plan
    head, head_hi = (_HEAD + _PLAN, _HEAD_HI + _PLAN_HI) if plan else (_HEAD, _HEAD_HI)
    P += [
        (head + _MON + _GAP + "$", head_hi + _mon(k, k + 1, k + 2, k + 3) + _gap(k + 4, k + 5)),
        (head + _MON + "$", head_hi + _mon(k, k + 1, k + 2, k + 3)),
        (head + _LUMP + _GAP + "$", head_hi + _LUMP_HI + _gap(k, k + 1)),
        (head + _LUMP + "$", head_hi + _LUMP_HI),
    ]
