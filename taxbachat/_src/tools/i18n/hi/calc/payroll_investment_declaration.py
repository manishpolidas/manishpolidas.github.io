"""Hindi page hi/payroll-investment-declaration/: PAGE, and the words (E, W) and patterns (P) only this calculator
writes. Sources of the English: tools/payroll_declaration.py (the form), static/t/pd-declare.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR

PAGE = dict(
    name="निवेश घोषणा (payroll) सहायक",
    title=f"पेरोल निवेश घोषणा सहायक हिन्दी में: Form 124, सबूत और TDS | {C.SITE_NAME}",
    desc="नियोक्ता को क्या घोषित करें, कौन-से सबूत रखें, और घोषणा के बाद हर महीने का TDS कितना बदलता है, यह जानें।",
    blurb="नियोक्ता को क्या घोषित करें, कौन-से सबूत रखें, और घोषणा के बाद हर महीने का TDS कैसे बदलता है।",
    h1="पेरोल निवेश घोषणा सहायक",
    lede="साल की शुरुआत में ही नियोक्ता को अपने योजना बनाए निवेश बताएँ, फिर जनवरी और फ़रवरी में सबूत भेजें। अपनी योजना डालें और पाएँ: "
         "घोषणा की शीट, आम तौर पर माँगे जाने वाले सबूत, और घोषणा से पहले और बाद का हर महीने का TDS।",
    small="कर वर्ष ऊपर के साल-चुनाव से, निवासी, सिर्फ़ वेतन की आय। नियोक्ता का NPS पहले से payroll में माना गया है, इसलिए “अभी” के TDS में भी है। "
          "“अभी” का TDS वह है जो बिना घोषणा के कटता है; “बाद में” का TDS बचे हुए कर को, अब तक कटे TDS के बाद, बाक़ी महीनों में बाँटता है। "
          "नियोक्ता का अपना हिसाब पूर्णांकन (rounding) या बोनस के तरीक़े से अलग हो सकता है। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "जल्दी घोषणा करें: साल की शुरुआत में payroll को अपनी कर व्यवस्था और योजना बनाए निवेश या भुगतान बताएँ। अधिनियम की धारा 392 के तहत नियोक्ता इसी से TDS निकालता है। "
        "फ़ॉर्म Form 124 है (पहले Form 12BB; नियोक्ता अपना फ़ॉर्मेट भी इस्तेमाल कर सकता है)।",
        "घोषणा के बिना पुरानी व्यवस्था में सिर्फ़ मानक कटौती मिलती है, इसलिए हर महीने ज़्यादा कर कटता है।",
        "सबूत भेजें: ज़्यादातर नियोक्ता जनवरी और फ़रवरी में सबूत माँगते हैं; तारीख़ नियोक्ता तय करता है। बिना सबूत की चीज़ों पर आख़िरी महीनों में कर कटता है।",
        "कोई सबूत या तारीख़ छूट गई, तो भी आयकर रिटर्न में दस्तावेज़ों के साथ अपना हक़ दावा कर सकते हैं।"]),
          ("किराए की रसीदें और मकान-मालिक का PAN", [
        "HRA के लिए नियोक्ता आम तौर पर किराए की रसीदें या किरायानामा और बैंक रिकॉर्ड माँगते हैं।",
        "साल का किराया ₹1 लाख से ज़्यादा हो तो मकान-मालिक का नाम, पता और PAN दें। PAN के बिना payroll HRA का दावा ठुकरा सकता है।",
        "शीट के नीचे की सबूतों की सूची में हर घोषित चीज़ के लिए दिखता है कि सबूत न होने पर कितना अतिरिक्त कर लगेगा। सबूत तैयार होते ही उस पर टिक करें; टिक इसी ब्राउज़र में रहते हैं।"])])

W = {}

_CHECKS = [
    ("Fill in the declaration (Form 124, earlier Form 12BB) at the start of the year, with your regime", "साल की शुरुआत में अपनी व्यवस्था के साथ घोषणा (Form 124, पहले Form 12BB) भरें",
     "April to June, usually. Your employer sets the date.", "आम तौर पर अप्रैल से जून। तारीख़ नियोक्ता तय करता है।"),
    ("Keep rent receipts and the landlord’s PAN if rent is over ₹1 lakh a year", "किराए की रसीदें रखें, और साल का किराया ₹1 लाख से ज़्यादा हो तो मकान-मालिक का PAN भी",
     "Proofs: January to February. Your employer sets the date.", "सबूत: जनवरी से फ़रवरी। तारीख़ नियोक्ता तय करता है।"),
    ("Gather premium receipts, PPF and ELSS statements, fee receipts", "प्रीमियम की रसीदें, PPF और ELSS के स्टेटमेंट, फ़ीस की रसीदें इकट्ठा करें",
     "Proofs: January to February. Your employer sets the date.", "सबूत: जनवरी से फ़रवरी। तारीख़ नियोक्ता तय करता है।"),
    ("Get the home-loan interest certificate from your lender", "लोन देने वाले से होम लोन ब्याज का प्रमाणपत्र लें",
     "Usually available after 31 March; ask for a provisional one for payroll.", "आम तौर पर 31 मार्च के बाद मिलता है; payroll के लिए अस्थायी (provisional) प्रमाणपत्र माँगें।"),
    ("Get your NPS statement for your own contribution", "अपने योगदान का NPS स्टेटमेंट लें",
     "Before the proofs date; invest before 31 March for the year to count.", "सबूत की तारीख़ से पहले; इस साल में गिने जाने के लिए 31 मार्च से पहले निवेश करें।"),
    ("Keep LTA tickets and bills", "LTA के टिकट और बिल रखें", "With the proofs, if your employer allows LTA in the year.", "सबूतों के साथ, अगर नियोक्ता इस साल LTA देता है।"),
    ("Check the March payslip against the sheet", "मार्च की वेतन पर्ची को इस शीट से मिलाएँ", "After March. Claim anything missed in your return.", "मार्च के बाद। जो छूट गया, वह रिटर्न में माँगें।"),
]

E = {
    # payroll-investment-declaration: the form (tools/payroll_declaration.py)
    "Your pay and regime": "आपका वेतन और व्यवस्था",
    "Gross salary a year": "साल का कुल वेतन",
    "Before any deduction": "किसी भी कटौती से पहले",
    "Basic pay and DA a year": "साल का मूल वेतन और DA",
    "Blank means 40% of gross salary. Sets the HRA and employer NPS limits": "खाली छोड़ें तो कुल वेतन का 40%। इसी से HRA और नियोक्ता NPS की सीमाएँ तय होती हैं",
    "Regime you will tell your employer": "नियोक्ता को कौन-सी व्यवस्था बताएँगे",
    "Rent and HRA": "किराया और HRA",
    "HRA in your salary a year": "आपके वेतन में साल का HRA",
    "Rent you will pay in the year": "साल में आप जितना किराया देंगे",
    "City": "शहर",
    "One of the eight big cities": "आठ बड़े शहरों में से एक",
    "Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad: 50% of basic; elsewhere 40%":
        "मुंबई, दिल्ली, कोलकाता, चेन्नई, बेंगलुरु, हैदराबाद, पुणे, अहमदाबाद: मूल वेतन का 50%; बाक़ी जगह 40%",
    "80C (now section 123): the usual items": "80C (अब धारा 123): आम मदें",
    "Your PF (EPF and VPF) a year": "साल का आपका PF (EPF और VPF)",
    "Home-loan principal you repay in the year": "साल में चुकाया होम लोन का मूलधन",
    "Other 80C: PPF, ELSS, life insurance, tuition fees": "80C की दूसरी मदें: PPF, ELSS, जीवन बीमा, ट्यूशन फ़ीस",
    "Blank means none": "खाली छोड़ें तो शून्य",
    "Other deductions": "दूसरी कटौतियाँ",
    "Your own NPS, 80CCD(1B)": "आपका अपना NPS, 80CCD(1B)",
    "Up to ₹50,000 over and above 80C; more counts under 80CCD(1), within the 80C limit (now sections 124 and 123)":
        "80C के ऊपर ₹50,000 तक; इससे ज़्यादा 80CCD(1) में, 80C की सीमा के भीतर गिना जाता है (अब धारा 124 और 123)",
    "Employer’s NPS a year": "साल का नियोक्ता का NPS",
    "Paid by your employer through payroll": "नियोक्ता payroll से देता है",
    "Health insurance for you, spouse, children": "आपका, जीवनसाथी और बच्चों का स्वास्थ्य बीमा",
    "You or your spouse is 60 or older": "आप या जीवनसाथी 60 या ज़्यादा उम्र के हैं",
    "Raises the limit": "सीमा बढ़ जाती है",
    "Health insurance for your parents": "माता-पिता का स्वास्थ्य बीमा",
    "A parent is 60 or older": "माता-पिता में कोई 60 या ज़्यादा उम्र का है",
    "Home-loan interest you will pay": "आप जो होम लोन ब्याज देंगे",
    "A home you live in; old regime only": "जिस घर में आप रहते हैं; सिर्फ़ पुरानी व्यवस्था",
    "Leave travel allowance you will claim": "आप जो यात्रा भत्ता (LTA) माँगेंगे",
    "Actual fare for a trip inside India, old regime only": "भारत के अंदर यात्रा का असल किराया, सिर्फ़ पुरानी व्यवस्था",
    "For the monthly estimate": "महीने के अनुमान के लिए",
    "Months of the tax year left": "कर वर्ष के बचे महीने",
    "Blank counts from today’s date in India, this month included": "खाली छोड़ें तो भारत की आज की तारीख़ से गिना जाता है, यह महीना मिलाकर",
    "TDS deducted from you so far this year": "इस साल अब तक कटा TDS",
    "Blank assumes it was spread evenly at the no-declaration rate": "खाली छोड़ें तो माना जाता है कि यह बिना घोषणा की दर पर बराबर कटा",
    "Your declaration sheet": "आपकी घोषणा शीट",
    "TDS for the rest of the year, from your tax and TDS so far": "बाक़ी साल का TDS, आपके कर और अब तक के TDS से",
    # payroll-investment-declaration: what static/t/pd-declare.js writes
    "Enter your gross salary to see the sheet.": "शीट देखने के लिए अपना कुल वेतन डालें।",
    "Check the months left": "बचे महीने जाँचें",
    "Months left should be from 0 to 12. Leave it blank to count from today’s date.": "बचे महीने 0 से 12 के बीच होने चाहिए। आज की तारीख़ से गिनने के लिए खाली छोड़ें।",
    "Rent receipts or a rent agreement with bank transfers. Landlord’s name, address and PAN if rent is over ₹1,00,000 a year.":
        "किराए की रसीदें, या किरायानामा और बैंक ट्रांसफ़र। साल का किराया ₹1,00,000 से ज़्यादा हो तो मकान-मालिक का नाम, पता और PAN।",
    "Usually already on your payslip. Otherwise the PF statement.": "आम तौर पर वेतन पर्ची में पहले से होता है। नहीं तो PF स्टेटमेंट।",
    "Home-loan certificate from the lender, showing principal and interest.": "लोन देने वाले का होम लोन प्रमाणपत्र, जिसमें मूलधन और ब्याज दिखें।",
    "Premium receipts, PPF passbook or statement, ELSS statement, school or college fee receipts.": "प्रीमियम की रसीदें, PPF पासबुक या स्टेटमेंट, ELSS स्टेटमेंट, स्कूल या कॉलेज की फ़ीस की रसीदें।",
    "NPS statement or contribution receipt showing your PRAN.": "NPS स्टेटमेंट या योगदान की रसीद, जिसमें आपका PRAN हो।",
    "Payslip or NPS statement showing your employer’s contribution. Nothing else is usually asked.": "वेतन पर्ची या NPS स्टेटमेंट, जिसमें नियोक्ता का योगदान दिखे। आम तौर पर और कुछ नहीं माँगा जाता।",
    "Premium receipt or insurer’s certificate. Not cash, except a small preventive check-up.": "प्रीमियम की रसीद या बीमा कंपनी का प्रमाणपत्र। नक़द भुगतान नहीं चलता, सिवाय छोटे प्रिवेंटिव चेक-अप के।",
    "Premium receipt or insurer’s certificate in your name as payer, with your parent’s age proof if they are 60 or older.":
        "भुगतान करने वाले के रूप में आपके नाम से प्रीमियम की रसीद या बीमा कंपनी का प्रमाणपत्र, और माता-पिता 60 या ज़्यादा के हों तो उनकी उम्र का सबूत।",
    "Interest certificate from the lender. The rules also ask for the lender’s name, address and PAN.": "लोन देने वाले का ब्याज प्रमाणपत्र। नियमों में उसका नाम, पता और PAN भी माँगा गया है।",
    "Tickets or boarding passes and the travel bills for the trip.": "यात्रा के टिकट या बोर्डिंग पास और बिल।",
    "None: it is given automatically.": "कुछ नहीं: यह अपने-आप मिलती है।",
    "Old regime only": "सिर्फ़ पुरानी व्यवस्था",
    "Standard deduction": "मानक कटौती",
    "Employer’s NPS": "नियोक्ता का NPS",
    "80C: your PF": "80C: आपका PF", "80C: home-loan principal": "80C: होम लोन का मूलधन", "80C: other items": "80C: दूसरी मदें",
    "Health insurance, 80D: self and family": "स्वास्थ्य बीमा, 80D: ख़ुद और परिवार", "Health insurance, 80D: parents": "स्वास्थ्य बीमा, 80D: माता-पिता",
    "Home-loan interest": "होम लोन ब्याज", "Leave travel allowance": "यात्रा भत्ता (LTA)",
    "Actual fare for trips in India; usually two in a block of four years": "भारत में यात्राओं का असल किराया; आम तौर पर चार साल के ब्लॉक में दो",
    "80C above the limit": "सीमा से ऊपर 80C", "Counts for nothing": "कुछ नहीं गिना जाता",
    "HRA: rent receipts": "HRA: किराए की रसीदें", "80D: self and family": "80D: ख़ुद और परिवार", "80D: parents": "80D: माता-पिता",
    "Date passed: you can still claim what you are due in your income tax return, with the documents.": "तारीख़ निकल गई: आप अब भी दस्तावेज़ों के साथ आयकर रिटर्न में अपना हक़ माँग सकते हैं।",
    "The proofs date is today.": "सबूत की तारीख़ आज है।",
    "Proofs": "सबूत",
    "Declare an item above to track its proof": "सबूत पर नज़र रखने के लिए ऊपर कोई मद घोषित करें",
    ". Declare an item above to track its proof": "। सबूत पर नज़र रखने के लिए ऊपर कोई मद घोषित करें",
    "Employer’s proof date": "नियोक्ता की सबूत की तारीख़",
    "Optional. Your employer sets the date and which proofs it accepts.": "वैकल्पिक। तारीख़ और कौन-से सबूत चलेंगे, यह नियोक्ता तय करता है।",
    "(no effect in the new regime)": "(नई व्यवस्था में कोई असर नहीं)",
    "(no effect on these figures)": "(इन आँकड़ों पर कोई असर नहीं)",
    "Landlord’s PAN in hand": "मकान-मालिक का PAN मिल गया",
    "Rent over ₹1 lakh a year:": "साल का किराया ₹1 लाख से ज़्यादा:",
    "without the landlord’s PAN, payroll may refuse the HRA claim.": "मकान-मालिक के PAN के बिना payroll HRA का दावा ठुकरा सकता है।",
    ": proof ready": ": सबूत तैयार",
    "Your employer sets the date and which proofs it accepts. An estimate, not your payslip.": "तारीख़ और कौन-से सबूत चलेंगे, यह नियोक्ता तय करता है। यह अनुमान है, वेतन पर्ची नहीं।",
    "The tax year is over": "कर वर्ष ख़त्म हो चुका है",
    "No months are left to spread TDS. Claim what you are due in your income tax return.": "TDS बाँटने के लिए कोई महीना नहीं बचा। अपना हक़ आयकर रिटर्न में माँगें।",
    "In the new regime nearly nothing counts beyond the standard deduction and employer NPS, so declaring changes little.":
        "नई व्यवस्था में मानक कटौती और नियोक्ता के NPS के अलावा लगभग कुछ नहीं गिना जाता, इसलिए घोषणा से ज़्यादा फ़र्क़ नहीं पड़ता।",
    "For the full year the two regimes cost the same on these figures.": "इन आँकड़ों पर पूरे साल दोनों व्यवस्थाओं में कर बराबर है।",
    "Rent over ₹1 lakh a year:</b> give your landlord’s name, address and PAN with the rent receipts.": "साल का किराया ₹1 लाख से ज़्यादा:</b> किराए की रसीदों के साथ मकान-मालिक का नाम, पता और PAN दें।",
    "give your landlord’s name, address and PAN with the rent receipts.": "किराए की रसीदों के साथ मकान-मालिक का नाम, पता और PAN दें।",
    "HRA with no rent:": "किराए के बिना HRA:",
    "without rent you get no HRA exemption.": "किराया न देने पर HRA छूट नहीं मिलती।",
    "You may have paid more than needed:": "शायद आपने ज़रूरत से ज़्यादा कर दे दिया है:",
    "the extra can come back as a refund in your return.": "ज़्यादा रकम रिटर्न में रिफ़ंड बनकर लौट सकती है।",
    "Items left out:": "छोड़ी गई मदें:",
    "in the new regime HRA, 80C, 80D, your own NPS, home-loan interest and LTA do not count. Switch the regime to compare.":
        "नई व्यवस्था में HRA, 80C, 80D, आपका अपना NPS, होम लोन ब्याज और LTA नहीं गिने जाते। तुलना के लिए व्यवस्था बदलकर देखें।",
    "TDS so far is a guess. Put the figure from your payslip for a sharper estimate.": "अब तक का TDS एक अंदाज़ा है। बेहतर अनुमान के लिए वेतन पर्ची से आँकड़ा डालें।",
    "Proof checklist": "सबूतों की सूची",
    "Monthly TDS now": "अभी हर महीने TDS", "After declaring": "घोषणा के बाद",
    "Item": "मद", "You declare": "आप घोषित करते हैं", "Counts": "गिना जाता है", "Limit": "सीमा", "Proof usually asked": "आम तौर पर माँगा जाने वाला सबूत",
    "Total that counts": "गिनी जाने वाली कुल रकम",
    "Tax for the year, no declaration": "साल का कर, बिना घोषणा", "Tax for the year, after declaring": "साल का कर, घोषणा के बाद",
    "Old regime, after declaring": "पुरानी व्यवस्था, घोषणा के बाद", "New regime": "नई व्यवस्था",
    "TDS assumed paid so far": "अब तक कटा माना गया TDS",
    "Months left in the tax year:": "कर वर्ष के बचे महीने:",
    "HRA exemption": "HRA की छूट", "Not in the new regime": "नई व्यवस्था में नहीं",
    "Old regime deductions": "पुरानी व्यवस्था की कटौतियाँ",
    "Tax now, whole year": "अभी का कर, पूरा साल", "Standard deduction and employer NPS only, regime chosen": "चुनी व्यवस्था में सिर्फ़ मानक कटौती और नियोक्ता का NPS",
    "Tax after declaring, whole year": "घोषणा के बाद कर, पूरा साल", "All items that count": "सारी गिनी जाने वाली मदें",
    "TDS paid so far": "अब तक कटा TDS", "As you entered": "जैसा आपने डाला",
    "Monthly TDS after declaring": "घोषणा के बाद हर महीने TDS",
    "Information, not advice: your employer’s payroll works the final TDS from its own records and the form you give it.":
        "यह जानकारी है, सलाह नहीं: नियोक्ता का payroll आख़िरी TDS अपने रिकॉर्ड और आपके दिए फ़ॉर्म से निकालता है।",
    "Form 124 (earlier Form 12BB; your employer may use its own version). Limits are the site’s figures for the year shown; see sources.":
        "Form 124 (पहले Form 12BB; नियोक्ता अपना फ़ॉर्मेट भी इस्तेमाल कर सकता है)। सीमाएँ दिखाए गए साल के लिए इस साइट के आँकड़े हैं; स्रोत देखें।",
    "Items that do not count in your regime are listed at zero so you can see what you would leave out.":
        "जो मदें आपकी व्यवस्था में नहीं गिनी जातीं, वे शून्य पर दिखाई गई हैं, ताकि आप देख सकें कि क्या छूट रहा है।",
    "I worked out my payroll investment declaration for the tax year.": "मैंने इस कर वर्ष के लिए payroll की निवेश घोषणा का हिसाब लगाया।",
}
for _a, _ah, _b, _bh in _CHECKS:
    E[_a] = _ah
    E["(" + _b + ")"] = "(" + _bh + ")"
    E[_a + ' <span class="mu">(' + _b + ")</span>"] = _ah + ' <span class="mu">(' + _bh + ")</span>"

P = [
    # payroll-investment-declaration: what static/t/pd-declare.js writes
    (r"^₹([\d,]+) a year, given automatically$", "साल में ₹$1, अपने-आप मिलती है"),
    (r"^(\d+%) of basic pay and DA: " + A + r"$", "मूल वेतन और DA का $1: $2"),
    (r"^HRA, rent paid " + A + r"$", "HRA, चुकाया किराया $1"),
    (r"^Least of HRA received, rent less 10% of basic, (\d+%) of basic$", "मिला HRA, मूल वेतन के 10% से ऊपर का किराया, और मूल वेतन का $1, इनमें सबसे कम"),
    (r"^All 80C items together up to " + A + r"$", "80C की सारी मदें मिलाकर $1 तक"),
    (r"^Within the same " + A + r"$", "उसी $1 के भीतर"),
    (r"^Up to " + A + r" under 80CCD\(1B\); the rest under 80CCD\(1\), up to 10% of basic \(" + A + r"\), within the same " + A + r" as 80C$",
     "80CCD(1B) में $1 तक; बाक़ी 80CCD(1) में, मूल वेतन के 10% ($2) तक, 80C वाली उसी $3 की सीमा में"),
    (r"^Up to " + A + r", over and above 80C$", "$1 तक, 80C के ऊपर"),
    (r"^Up to " + A + r" for a home you live in$", "जिस घर में आप रहते हैं, उसके लिए $1 तक"),
    (r"^Up to " + A + r"$", "$1 तक"),
    (r"^None: do not declare more than " + A + r"\.$", "कुछ नहीं: $1 से ज़्यादा घोषित न करें।"),
    (r"^(\d+) days? left to the proofs date\.$", "सबूत की तारीख़ में $1 दिन बचे हैं।"),
    (r"^Proofs ready: (\d+) of (\d+)$", "तैयार सबूत: $2 में से $1"),
    (r"^\(if not proven, about " + A + r" more tax for the year, " + A + r" a month over ([\d.]+) months?\)$",
     "(सबूत न होने पर साल में लगभग $1 ज़्यादा कर, बचे $3 महीनों में हर महीने $2)"),
    (r"^\(if not proven, about " + A + r" more tax for the year\)$", "(सबूत न होने पर साल में लगभग $1 ज़्यादा कर)"),
    (r"^Not yet ready: about " + A + r" more tax for the year if none of these is proven \(each figure above is on its own\)\.$",
     "अभी तैयार नहीं: इनमें से किसी का सबूत न हो तो साल में लगभग $1 ज़्यादा कर (ऊपर का हर आँकड़ा अलग-अलग है)।"),
    (r"^Declaring cuts your monthly TDS by about " + _EM + A + _EM2 + r"$", "घोषणा से आपका महीने का TDS लगभग $1$2$3 घटता है"),
    (r"^Monthly TDS stays near " + _EM + A + _EM2 + r"$", "महीने का TDS लगभग $1$2$3 के आसपास रहता है"),
    (r"^Over ([\d.]+) months?: " + A + r" a month now, " + A + r" a month after declaring\. (.+)$", "बचे $1 महीनों में: अभी हर महीने $2, घोषणा के बाद हर महीने $3। $4"),
    (r"^In the new regime nearly nothing counts beyond the standard deduction and employer NPS, so declaring changes little\. (.+)$",
     "नई व्यवस्था में मानक कटौती और नियोक्ता के NPS के अलावा लगभग कुछ नहीं गिना जाता, इसलिए घोषणा से ज़्यादा फ़र्क़ नहीं पड़ता। $1"),
    (r"^For the full year the (old|new) regime costs less, by " + A + r" on these figures\.$", "इन आँकड़ों पर पूरे साल $1 व्यवस्था में $2 कम कर लगता है।"),
    (r"^Least of HRA " + A + r", rent less 10% of basic " + A + r", (\d+%) of basic " + A + r"$",
     "HRA $1, मूल वेतन के 10% से ऊपर का किराया $2, मूल वेतन का $3 यानी $4, इनमें सबसे कम"),
    (r"^80C " + A + r" \+ NPS " + A + r" \+ 80D " + A + r" \+ employer NPS " + A + r"$", "80C $1 + NPS $2 + 80D $3 + नियोक्ता का NPS $4"),
    (r"^Even spread of the tax now over ([\d.]+) months?$", "अभी के कर का $1 महीनों में बराबर बँटवारा"),
    (r"^Tax left over ([\d.]+) months?$", "बचा कर, $1 महीनों में"),
    (r"^Per month, ([\d.]+) months left$", "हर महीने, $1 महीने बचे"),
    (r"^Tax for the year, (old|new) regime$", "साल का कर, $1 व्यवस्था"),
    (r"^([^<]+?\.) (TDS so far is a guess\. Put the figure from your payslip for a sharper estimate\.)$", "$1 $2"),
]
