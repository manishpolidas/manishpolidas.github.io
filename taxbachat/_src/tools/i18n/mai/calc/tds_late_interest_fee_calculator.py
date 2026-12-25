"""Maithili page mai/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.mai.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS देरीक सूद आ लेट फीस",
    title=f"TDS देरीक सूद आ लेट फीस कैलकुलेटर, मैथिलीमे | {C.SITE_NAME}",
    desc=f"TDS देरीसँ कटलहुँ, कटबे नहि केलहुँ वा देरीसँ जमा केलहुँ? {_R1} आ {_R15} मासक सूद आ देरीसँ भरल स्टेटमेंटक {_FEE} रोजक फीस, प्रत्येक डेगक संग देखू।",
    blurb=f"TDS देरीसँ काटला वा जमा कयला पर {_R1} आ {_R15} मासक सूद, आ देरीसँ भरल स्टेटमेंटक {_FEE} रोजक फीस।",
    h1="TDS देरीक सूद आ लेट फीस कैलकुलेटर",
    lede="नियोक्ता, कारोबार, भाड़ा पर TDS काटय बला किरायेदार वा संपत्ति कीनय बला लेल। TDS क रकम, ओकरा काटबाक तारीख, अहाँ कहिया कटलहुँ आ कहिया जमा केलहुँ, आ स्टेटमेंट कहिया भरलहुँ, ई भरू। देरीक प्रत्येक मासक सूद आ लेट फीस देखू, हिसाबक प्रत्येक डेगक संग।",
    small="1 अप्रैल 2026 सँ देय TDS लेल, आयकर अधिनियम, 2025 क अंतर्गत, एहन भुगतानकर्ता लेल जे सरकारी दफ्तर नहि अछि। TDS क एक रकम, एके बेरमे जमा। सूद भरल TDS रकम पर, निकटतम टाका धरि। ई एक कार्य-पत्रक (worksheet) अछि: माँगल जाय बला रकम TRACES पर TDS क प्रोसेसिंग तय करैत अछि। " + SHORT,
    secs=[("की लगैत अछि, आ कहियासँ", [
        f"TDS नहि कटलहुँ, वा देरीसँ कटलहुँ: जाहि तारीख केँ काटबाक छल ओहिसँ काटबाक तारीख धरि, प्रत्येक मास वा मासक भागक {_R1} सूद (धारा 398(3)(a)(i), पुरान 201(1A)(i))।",
        f"कटलहुँ, मुदा देरीसँ जमा केलहुँ: काटबाक तारीखसँ (जमाक अंतिम तारीखसँ नहि) जमा करबाक तारीख धरि, प्रत्येक मास वा मासक भागक {_R15} सूद (धारा 398(3)(a)(ii), पुरान 201(1A)(ii))।",
        f"स्टेटमेंट देरीसँ भरल: अंतिम तारीखक अगिला दिनसँ भरबाक दिन धरि {_FEE} रोज, स्टेटमेंटक TDS धरि सीमित (धारा 427, पुरान 234E)।",
        "सूद साधारण सूद अछि। एके TDS पर दुनू भाग लागि सकैत अछि। सूद स्टेटमेंट भरबासँ पहिने भरय पड़ैत अछि (धारा 398(3)(b)), आ फीस सेहो (धारा 427(2)(b))।"]),
          ("उपयोग कयल गेल अंतिम तारीख", [
        "जमा, Form 138, 140, 144: अगिला मासक 7 तारीख धरि; मार्चमे कटल TDS 30 अप्रैल धरि (आयकर नियम, 2026 क नियम 218(2))।",
        "जमा आ स्टेटमेंट, Form 141: कटौतीक मास समाप्त होबासँ 30 दिनक भीतर (नियम 218(3) आ 219(5))।",
        "तिमाही स्टेटमेंट, Form 138, 140, 144: 31 जुलाई (अप्रैलसँ जून), 31 अक्टूबर (जुलाईसँ सितम्बर), 31 जनवरी (अक्टूबरसँ दिसम्बर), 31 मई (जनवरीसँ मार्च) (नियम 219(4))।",
        "देरीसँ कटलहुँ तँ जमा आ स्टेटमेंटक तारीख ओहि माससँ चलैत अछि जाहिमे अहाँ असलमे कटलहुँ; कहियो नहि कटलहुँ तँ ओहि माससँ जाहिमे TDS देय छल। अहाँक स्टेटमेंटक अंतिम तारीख अलग रहल हो, जेना बढ़ाओल गेल हो, तँ ओकरा भरू।"]),
          ("मास कोना गनल जाइत अछि", [
        "मासक भाग पूरा मास अछि: धारा 398(3)(a) मे “every month or part of a month” लिखल अछि, आ नियम 269(b) मे “any fraction of a month shall be deemed to be a full month”।",
        "कोन मास, ई पाठ तय नहि करैत अछि। एक पढ़ाइमे अवधि जाहि कैलेंडर मास सभ केँ छुबैत अछि से सभ गनल जाइत अछि: 31 मई केँ देय, 1 जून केँ काटल तँ 2 मास। दोसरमे शुरुआतक तारीखसँ मास गनल जाइत अछि: 31 मईसँ 1 जून 1 मास। ई पन्ना कैलेंडर मास लैत अछि, जा धरि अहाँ दोसर नहि चुनी, आ दोसर पढ़ाइक परिणाम सेहो देखबैत अछि। अपन अकाउंटेंट वा TRACES क डिफॉल्ट सारांशसँ जाँचि लिअ।",
        "पूर्णांकन: नियम 269(c) “payable by the assessee” सूदक लेल रकम केँ ₹100 क गुणज धरि नीचाँ करैत अछि। TDS क प्रोसेसिंग भुगतानकर्ता पर एकरा लगबैत अछि वा नहि, ई पक्का नहि, तेँ पन्ना पूरा रकम पर हिसाब लगबैत अछि आ अलग हो तँ पूर्णांकित आँकड़ा नोटमे देखबैत अछि।",
        "स्टेटमेंट देरीसँ भरला पर कर निर्धारण अधिकारी (Assessing Officer) ₹10,000 सँ ₹1,00,000 धरि जुर्माना सेहो लगा सकैत छथि (धारा 461, पुरान 271H); TDS, फीस आ सूद भरि क' अंतिम तारीखक एक मासक भीतर स्टेटमेंट भरि दी तँ देरीक जुर्माना नहि।",
        "1 अप्रैल 2026 सँ पहिने देय TDS (भुगतान वा क्रेडिट, जे पहिने हो, 31 मार्च 2026 वा ओहिसँ पहिने) पर 1961 क अधिनियम लागू अछि (धारा 201(1A) आ 234E)।"])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "छुअल गेल कैलेंडर मास", "months from the start date": "शुरुआतक तारीखसँ गनल मास",
    "calendar months": "कैलेंडर मास", "months counted from the start date": "शुरुआतक तारीखसँ गनल मास",
    "for deducting late": "देरीसँ काटबाक", "for not deducting": "नहि काटबाक", "for depositing late": "देरीसँ जमा करबाक",
    "late fee": "लेट फीस",
    ", the date you deducted it": " (जाहि दिन अहाँ कटलहुँ)", ", the date you deposited it": " (जाहि दिन अहाँ जमा केलहुँ)",
    ", the date of the payee’s return (398(3)(c))": " (पाबय बलाक रिटर्नक तारीख, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS क रकम",
    "The tax that should have been deducted on this payment": "एहि भुगतान पर जतेक कर काटल जेबाक चाही छल",
    "Date it should have been deducted": "जाहि तारीख केँ काटबाक छल",
    "The date you paid or credited the amount, whichever came first": "जाहि दिन अहाँ रकम देलहुँ वा खातामे देलहुँ, जे पहिने भेल",
    "Did you deduct it?": "की अहाँ कटलहुँ?", "Yes, late": "हँ, देरीसँ", "Yes, on time": "हँ, समय पर", "No, not deducted": "नहि, नहि कटलहुँ",
    "Date you actually deducted it": "जाहि दिन अहाँ असलमे कटलहुँ", "Only if you deducted it late": "मात्र तखन, जखन अहाँ देरीसँ कटलहुँ",
    "Date you deposited it": "जाहि दिन अहाँ जमा केलहुँ", "Or the day you plan to deposit it": "वा जाहि दिन जमा करबाक विचार अछि",
    "The statement": "स्टेटमेंट", "Statement or return": "स्टेटमेंट वा रिटर्न",
    "This also sets the deposit due date": "एहीसँ जमाक अंतिम तारीख सेहो तय होइत अछि",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: तिमाही स्टेटमेंट, निवासी केँ भुगतान (पुरान 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: तिमाही स्टेटमेंट, दरमाहा (पुरान 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: तिमाही स्टेटमेंट, अनिवासी केँ भुगतान (पुरान 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: चालान-सह-स्टेटमेंट, व्यक्तिक भाड़ा वा संपत्ति खरीद, 194M भुगतान, क्रिप्टो",
    "Due date of the statement": "स्टेटमेंटक अंतिम तारीख",
    "Blank: worked out from the Rules for the quarter or month of deduction": "खाली छोड़ब तँ कटौतीक तिमाही वा माससँ, नियमक हिसाबसँ निकालल जाइत अछि",
    "Date you filed it": "जाहि दिन अहाँ भरलहुँ",
    "Or the day you plan to file it. Blank: no late fee is worked out": "वा जाहि दिन भरबाक विचार अछि। खाली छोड़ब तँ लेट फीस नहि निकालल जाइत अछि",
    "TDS in the whole statement": "पूरा स्टेटमेंटक TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "फीस एहिसँ बेसी नहि भ' सकैत अछि। खाली छोड़ब तँ ऊपरक TDS रकम",
    "Counting months, and the payee’s own return": "मास कोना गनी, आ पाबय बलाक अपन रिटर्न",
    "Count part of a month as": "मासक भाग केँ कोना गनी",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "अधिनियम “every month or part of a month” कहैत अछि, मुदा ई नहि जे कोन मास। कैलेंडर माससँ ओतबे वा बेसी बनैत अछि।",
    "Each calendar month touched": "छुअल गेल प्रत्येक कैलेंडर मास", "Months from the start date": "शुरुआतक तारीखसँ मास",
    "Payee filed their return on": "पाबय बला रिटर्न एहि दिन भरलनि",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "मात्र तखन, जखन अहाँ नहि कटलहुँ, आ पाबय बला रिटर्न भरि क' ई आय गनलनि आ कर भरलनि, आ अकाउंटेंट Form 149 मे एकर प्रमाणपत्र दैत छथि",
    "Interest and fee on this TDS": "एहि TDS पर सूद आ फीस",
    "Keep a TDS ledger for the year": "साल भरिक TDS खाता राखू", "Check the TDS rate and limit": "TDS क दर आ सीमा देखू",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "दर लोड नहि भेल। पन्ना फेरसँ खोलू।",
    "Enter the TDS amount and the date it should have been deducted.": "TDS क रकम आ ओकरा काटबाक तारीख भरू।",
    "The TDS amount can’t be below zero.": "TDS क रकम शून्यसँ कम नहि भ' सकैत अछि।",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS काटबाक तारीख भरू: जाहि दिन अहाँ रकम देलहुँ वा खातामे देलहुँ, जे पहिने भेल।",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "जाहि दिन अहाँ असलमे TDS कटलहुँ से तारीख भरू, वा “हँ, समय पर” वा “नहि, नहि कटलहुँ” चुनू।",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "काटबाक तारीख ओहि तारीखसँ पहिने नहि भ' सकैत अछि जाहि दिन काटबाक छल। पहिने काटि लेने होइ तँ “हँ, समय पर” चुनू।",
    "Enter the date you deposited the TDS, or the day you plan to.": "जाहि दिन अहाँ TDS जमा केलहुँ, वा जाहि दिन जमा करबाक विचार अछि, से भरू।",
    "The deposit date can’t be before the date you deducted the TDS.": "जमाक तारीख TDS काटबाक तारीखसँ पहिने नहि भ' सकैत अछि।",
    "The deposit date can’t be before the date the TDS should have been deducted.": "जमाक तारीख ओहि तारीखसँ पहिने नहि भ' सकैत अछि जाहि दिन TDS काटबाक छल।",
    "No interest or fee <em>on these dates</em>": "<em>एहि तारीख सभ पर</em> कोनो सूद वा फीस नहि",
    "No interest or fee on these dates": "एहि तारीख सभ पर कोनो सूद वा फीस नहि",
    "No interest or fee on these dates.": "एहि तारीख सभ पर कोनो सूद वा फीस नहि।",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS समय पर काटल आ जमा कयल गेल, आ स्टेटमेंट अंतिम तारीख धरि भरल गेल।",
    "TDS deducted and deposited on time.": "TDS समय पर काटल आ जमा कयल गेल।",
    "Late statement fee": "देरीसँ भरल स्टेटमेंटक फीस", "Days late": "कतेक दिन देरी", "Not entered": "नहि भरल",
    "Deposit was due by": "जमाक अंतिम तारीख", "Statement was due by": "स्टेटमेंटक अंतिम तारीख",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "स्टेटमेंट भरबासँ पहिने सूद भरू (धारा 398(3)(b))। कोनो लेट फीस देखबाक लेल भरबाक तारीख भरू।",
    "Should have been deducted on": "एहि दिन काटबाक छल", "The date of payment or credit, whichever came first": "भुगतान वा क्रेडिटक तारीख, जे पहिने हो",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "देरीसँ काटबाक सूद, 398(3)(a)(i), पुरान 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "नहि काटबाक सूद, 398(3)(a)(i), पुरान 201(1A)",
    "Deducted on time, so nothing is charged": "समय पर काटल, तेँ किछु नहि लगैत अछि",
    "Deposit due date": "जमाक अंतिम तारीख",
    "The 7th of the next month after you deducted it (rule 218)": "जाहि मास अहाँ कटलहुँ, ओकर अगिला मासक 7 तारीख (नियम 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "जाहि मास TDS देय छल, ओकर अगिला मासक 7 तारीख (नियम 218)",
    "30 April, for March after you deducted it (rule 218)": "मार्चमे काटल TDS लेल 30 अप्रैल (नियम 218)",
    "30 April, for March after the TDS fell due (rule 218)": "मार्चमे देय TDS लेल 30 अप्रैल (नियम 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "जाहि मास अहाँ कटलहुँ, ओकर समाप्त होबासँ 30 दिन (नियम 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "जाहि मास TDS देय छल, ओकर समाप्त होबासँ 30 दिन (नियम 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "देरीसँ जमा करबाक सूद, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "देरीसँ जमा करबाक सूद, 398(3)(a)(ii), पुरान 201(1A)",
    "Nothing was deducted, so this part does not apply": "किछु काटले नहि गेल, तेँ ई भाग लागू नहि",
    "Statement due date": "स्टेटमेंटक अंतिम तारीख",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: मास समाप्त होबासँ 30 दिन (नियम 219(5))",
    "Late fee, section 427, old 234E": "लेट फीस, धारा 427, पुरान 234E",
    "Enter the date you filed or plan to file to work it out": "एकरा निकालबाक लेल भरबाक तारीख, वा जाहि दिन भरबाक विचार अछि, से भरू",
    "Interest and fee in all": "कुल सूद आ फीस",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% पाबय बलाक रिटर्न धरि तखने चलैत अछि जखन अहाँकेँ चूककर्ता (in default) नहि मानल जाय: पाबय बला आय गनलनि, कर भरलनि, आ अकाउंटेंट Form 149 मे एकर प्रमाणपत्र दैत छथि (धारा 398(2))।",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "अधिनियम 1% केँ ओहि तारीख धरि चलबैत अछि जखन कर “is deducted”। जतय कहियो काटले नहि गेल, हम जमा करबाक तारीख धरि गनैत छी। ई पढ़ाइ पक्का नहि; पाबय बला रिटर्न भरि क' कर चुका देने होथि, तँ पाबय बलाक रिटर्न बला वैकल्पिक खाना देखू।",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "स्टेटमेंटक तारीख ओहि माससँ चलैत अछि जाहिमे TDS देय छल। अहाँक स्टेटमेंट कोनो आन तारीख धरि देय छल, तँ से भरू।",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "सूद आ फीस: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1। मास गनबाक तरीका: $2।"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 आ $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "देरीसँ काटब, $1 मास"),
    (r"^Depositing late, " + RATE + r" a month$", "देरीसँ जमा करब, $1 मास"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>जुर्मानाक जोखिम।</b> $1 क एक माससँ बेसी बाद भरल, तेँ कर निर्धारण अधिकारी (Assessing Officer) $2 सँ $3 धरिक जुर्माना सेहो लगा सकैत छथि (धारा 461, पुरान 271H)।"),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>देरीक कोनो जुर्माना नहि</b>, जँ TDS, फीस आ सूद भरबासँ पहिने चुका देल जाय आ अहाँ $1 धरि भरि दी (धारा 461(2))।"),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 सँ $2$3 धरि: $4 ($5)। $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 केँ जमा कयल, अंतिम तारीख धरि, तेँ किछु नहि लगैत अछि"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 केँ जमा कयल, अंतिम तारीखक बाद, तेँ सूद काटबाक तारीख $2 सँ चलैत अछि: $3 ($4)। $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: तिमाहीक अंतिम तारीख (नियम 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 केँ भरल, अंतिम तारीख धरि, तेँ कोनो फीस नहि"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 सँ $2 धरि: $3 × $4 = $5, काटल जेबा जोग कर $6 धरि सीमित"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 सँ $2 धरि: $3 × $4 = $5, $6 क सीमाक भीतर"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>गनबाक दोसर तरीका।</b> $1 सँ सूद $3 क बदला $2 बनैत अछि ($4), कुल $5। अधिनियम ई नहि बतबैत अछि जे कोन मासक अर्थ अछि।"),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 पर $1, $4 पर $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 पर $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "जँ TDS केँ पहिने $1 धरि नीचाँ पूर्णांकित कयल जाय (नियम 269(c); TDS क सूद लेल पक्का नहि), तँ सूद $2 बनैत अछि।"),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "जमा आ स्टेटमेंटक तारीख $1 सँ चलैत अछि, जाहि मास अहाँ कटलहुँ। ओहि भुगतानक स्टेटमेंट कोनो आन तारीख धरि देय छल, तँ से भरू।"),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "पूरा स्टेटमेंटक TDS एहि TDS सँ कम नहि भ' सकैत अछि, तेँ सीमा $1 अछि।"),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "ई आयकर अधिनियम, 2025 क अंतर्गत $1 सँ देय TDS लेल अछि। जतय भुगतान वा क्रेडिट 31 मार्च 2026 वा ओहिसँ पहिने भेल, ओतय 1961 क अधिनियम लागू अछि (धारा 201(1A) आ 234E)।"),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS देरीक सूद आ फीस: $1 (देरीसँ काटबाक $2, देरीसँ जमा करबाक $3, लेट फीस $4)। TaxBachat पर निकालल; सलाह नहि।"),
]
