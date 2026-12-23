"""Hindi page hi/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS देरी का ब्याज और लेट फ़ीस",
    title=f"TDS देरी का ब्याज और लेट फ़ीस कैलकुलेटर, हिन्दी में | {C.SITE_NAME}",
    desc=f"TDS देर से काटा, काटा ही नहीं या देर से जमा किया? {_R1} और {_R15} महीने का ब्याज और देर से भरे स्टेटमेंट की "
         f"{_FEE} रोज़ की फ़ीस, हर क़दम के साथ देखें।",
    blurb=f"TDS देर से काटने या जमा करने पर {_R1} और {_R15} महीने का ब्याज, और देर से भरे स्टेटमेंट की {_FEE} रोज़ की फ़ीस।",
    h1="TDS देरी का ब्याज और लेट फ़ीस कैलकुलेटर",
    lede="नियोक्ता, कारोबार, किराये पर TDS काटने वाले किरायेदार या संपत्ति ख़रीदने वाले के लिए। TDS की रकम, उसे काटने की तारीख़, "
         "आपने कब काटा और कब जमा किया, और स्टेटमेंट कब भरा, ये डालें। देरी के हर महीने का ब्याज और लेट फ़ीस देखें, हिसाब के "
         "हर क़दम के साथ।",
    small="1 अप्रैल 2026 से देय TDS के लिए, आयकर अधिनियम, 2025 के तहत, ऐसे भुगतानकर्ता के लिए जो सरकारी दफ़्तर नहीं है। TDS की एक "
          "रकम, एक ही बार में जमा। ब्याज डाली गई TDS रकम पर, निकटतम रुपये तक। यह एक कार्य-पत्रक (worksheet) है: माँगी जाने वाली "
          "रकम TRACES पर TDS की प्रोसेसिंग तय करती है। " + SHORT,
    secs=[("क्या लगता है, और कब से", [
        f"TDS काटा नहीं, या देर से काटा: जिस तारीख़ को काटना था उससे काटने की तारीख़ तक, हर महीने या महीने के हिस्से का {_R1} ब्याज "
        "(धारा 398(3)(a)(i), पुरानी 201(1A)(i))।",
        f"काटा, पर देर से जमा किया: काटने की तारीख़ से (जमा की अंतिम तारीख़ से नहीं) जमा करने की तारीख़ तक, हर महीने या महीने के "
        f"हिस्से का {_R15} ब्याज (धारा 398(3)(a)(ii), पुरानी 201(1A)(ii))।",
        f"स्टेटमेंट देर से भरा: अंतिम तारीख़ के अगले दिन से भरने के दिन तक {_FEE} रोज़, स्टेटमेंट के TDS तक सीमित (धारा 427, पुरानी 234E)।",
        "ब्याज साधारण ब्याज है। एक ही TDS पर दोनों हिस्से लग सकते हैं। ब्याज स्टेटमेंट भरने से पहले भरना होता है (धारा 398(3)(b)), "
        "और फ़ीस भी (धारा 427(2)(b))।"]),
          ("इस्तेमाल की गई अंतिम तारीख़ें", [
        "जमा, Form 138, 140, 144: अगले महीने की 7 तारीख़ तक; मार्च में कटा TDS 30 अप्रैल तक (आयकर नियम, 2026 का नियम 218(2))।",
        "जमा और स्टेटमेंट, Form 141: कटौती के महीने के ख़त्म होने से 30 दिन के भीतर (नियम 218(3) और 219(5))।",
        "तिमाही स्टेटमेंट, Form 138, 140, 144: 31 जुलाई (अप्रैल से जून), 31 अक्टूबर (जुलाई से सितंबर), 31 जनवरी (अक्टूबर से "
        "दिसंबर), 31 मई (जनवरी से मार्च) (नियम 219(4))।",
        "देर से काटा हो तो जमा और स्टेटमेंट की तारीख़ें उस महीने से चलती हैं जिसमें आपने असल में काटा; कभी न काटा हो तो उस महीने से "
        "जिसमें TDS देय था। आपके स्टेटमेंट की अंतिम तारीख़ अलग रही हो, जैसे बढ़ाई गई हो, तो उसे डालें।"]),
          ("महीने कैसे गिने जाते हैं", [
        "महीने का हिस्सा पूरा महीना है: धारा 398(3)(a) में “every month or part of a month” लिखा है, और नियम 269(b) में “any "
        "fraction of a month shall be deemed to be a full month”।",
        "कौन सा महीना, यह पाठ तय नहीं करता। एक पढ़ाई में अवधि जिन कैलेंडर महीनों को छूती है वे सब गिने जाते हैं: 31 मई को देय, "
        "1 जून को काटा तो 2 महीने। दूसरी में शुरू की तारीख़ से महीने गिने जाते हैं: 31 मई से 1 जून 1 महीना। यह पन्ना कैलेंडर महीने "
        "लेता है, जब तक आप दूसरा न चुनें, और दूसरी पढ़ाई का नतीजा भी दिखाता है। अपने अकाउंटेंट या TRACES के डिफ़ॉल्ट सारांश से "
        "जाँच लें।",
        "पूर्णांकन: नियम 269(c) “payable by the assessee” ब्याज के लिए रकम को ₹100 के गुणज तक नीचे करता है। TDS की प्रोसेसिंग "
        "भुगतानकर्ता पर इसे लगाती है या नहीं, यह पक्का नहीं, इसलिए पन्ना पूरी रकम पर हिसाब लगाता है और अलग हो तो पूर्णांकित "
        "आँकड़ा नोट में दिखाता है।",
        "स्टेटमेंट देर से भरने पर कर निर्धारण अधिकारी (Assessing Officer) ₹10,000 से ₹1,00,000 तक जुर्माना भी लगा सकता है "
        "(धारा 461, पुरानी 271H); TDS, फ़ीस और ब्याज भरकर अंतिम तारीख़ के एक महीने के भीतर स्टेटमेंट भर दें तो देरी का जुर्माना "
        "नहीं।",
        "1 अप्रैल 2026 से पहले देय TDS (भुगतान या क्रेडिट, जो पहले हो, 31 मार्च 2026 या उससे पहले) पर 1961 का अधिनियम लागू है "
        "(धाराएँ 201(1A) और 234E)।"])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "छुए गए कैलेंडर महीने", "months from the start date": "शुरू की तारीख़ से गिने महीने",
    "calendar months": "कैलेंडर महीनों", "months counted from the start date": "शुरू की तारीख़ से गिने महीनों",
    "for deducting late": "देर से काटने का", "for not deducting": "न काटने का", "for depositing late": "देर से जमा करने का",
    "late fee": "लेट फ़ीस",
    ", the date you deducted it": " (जिस दिन आपने काटा)", ", the date you deposited it": " (जिस दिन आपने जमा किया)",
    ", the date of the payee’s return (398(3)(c))": " (पाने वाले के रिटर्न की तारीख़, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS की रकम",
    "The tax that should have been deducted on this payment": "इस भुगतान पर जितना कर काटा जाना चाहिए था",
    "Date it should have been deducted": "जिस तारीख़ को काटना था",
    "The date you paid or credited the amount, whichever came first": "जिस दिन आपने रकम दी या खाते में डाली, जो पहले हुआ",
    "Did you deduct it?": "क्या आपने काटा?", "Yes, late": "हाँ, देर से", "Yes, on time": "हाँ, समय पर", "No, not deducted": "नहीं, नहीं काटा",
    "Date you actually deducted it": "जिस दिन आपने असल में काटा", "Only if you deducted it late": "सिर्फ़ तब, जब आपने देर से काटा",
    "Date you deposited it": "जिस दिन आपने जमा किया", "Or the day you plan to deposit it": "या जिस दिन जमा करने का इरादा है",
    "The statement": "स्टेटमेंट", "Statement or return": "स्टेटमेंट या रिटर्न",
    "This also sets the deposit due date": "इसी से जमा की अंतिम तारीख़ भी तय होती है",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: तिमाही स्टेटमेंट, निवासियों को भुगतान (पुराना 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: तिमाही स्टेटमेंट, वेतन (पुराना 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: तिमाही स्टेटमेंट, अनिवासियों को भुगतान (पुराना 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: चालान-सह-स्टेटमेंट, व्यक्ति का किराया या संपत्ति ख़रीद, 194M भुगतान, क्रिप्टो",
    "Due date of the statement": "स्टेटमेंट की अंतिम तारीख़",
    "Blank: worked out from the Rules for the quarter or month of deduction": "खाली छोड़ें तो कटौती की तिमाही या महीने से, नियमों के हिसाब से निकाली जाती है",
    "Date you filed it": "जिस दिन आपने भरा",
    "Or the day you plan to file it. Blank: no late fee is worked out": "या जिस दिन भरने का इरादा है। खाली छोड़ें तो लेट फ़ीस नहीं निकाली जाती",
    "TDS in the whole statement": "पूरे स्टेटमेंट का TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "फ़ीस इससे ज़्यादा नहीं हो सकती। खाली छोड़ें तो ऊपर की TDS रकम",
    "Counting months, and the payee’s own return": "महीने कैसे गिनें, और पाने वाले का अपना रिटर्न",
    "Count part of a month as": "महीने के हिस्से को कैसे गिनें",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "अधिनियम “every month or part of a month” कहता है, पर यह नहीं कि कौन सा महीना। कैलेंडर महीनों से उतना ही या ज़्यादा बनता है।",
    "Each calendar month touched": "छुआ गया हर कैलेंडर महीना", "Months from the start date": "शुरू की तारीख़ से महीने",
    "Payee filed their return on": "पाने वाले ने रिटर्न इस दिन भरा",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "सिर्फ़ तब, जब आपने नहीं काटा, और पाने वाले ने रिटर्न भरकर यह आय गिनी और कर भरा, और अकाउंटेंट Form 149 में इसका प्रमाणपत्र देता है",
    "Interest and fee on this TDS": "इस TDS पर ब्याज और फ़ीस",
    "Keep a TDS ledger for the year": "साल भर का TDS खाता रखें", "Check the TDS rate and limit": "TDS की दर और सीमा देखें",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "दरें लोड नहीं हुईं। पन्ना फिर से खोलें।",
    "Enter the TDS amount and the date it should have been deducted.": "TDS की रकम और उसे काटने की तारीख़ डालें।",
    "The TDS amount can’t be below zero.": "TDS की रकम शून्य से कम नहीं हो सकती।",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS काटने की तारीख़ डालें: जिस दिन आपने रकम दी या खाते में डाली, जो पहले हुआ।",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "जिस दिन आपने असल में TDS काटा वह तारीख़ डालें, या “हाँ, समय पर” या “नहीं, नहीं काटा” चुनें।",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "काटने की तारीख़ उस तारीख़ से पहले नहीं हो सकती जिस दिन काटना था। पहले काट लिया हो तो “हाँ, समय पर” चुनें।",
    "Enter the date you deposited the TDS, or the day you plan to.": "जिस दिन आपने TDS जमा किया, या जिस दिन जमा करने का इरादा है, वह डालें।",
    "The deposit date can’t be before the date you deducted the TDS.": "जमा की तारीख़ TDS काटने की तारीख़ से पहले नहीं हो सकती।",
    "The deposit date can’t be before the date the TDS should have been deducted.": "जमा की तारीख़ उस तारीख़ से पहले नहीं हो सकती जिस दिन TDS काटना था।",
    "No interest or fee <em>on these dates</em>": "<em>इन तारीख़ों पर</em> कोई ब्याज या फ़ीस नहीं",
    "No interest or fee on these dates": "इन तारीख़ों पर कोई ब्याज या फ़ीस नहीं",
    "No interest or fee on these dates.": "इन तारीख़ों पर कोई ब्याज या फ़ीस नहीं।",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS समय पर काटा और जमा किया गया, और स्टेटमेंट अंतिम तारीख़ तक भरा गया।",
    "TDS deducted and deposited on time.": "TDS समय पर काटा और जमा किया गया।",
    "Late statement fee": "देर से भरे स्टेटमेंट की फ़ीस", "Days late": "कितने दिन देर", "Not entered": "नहीं डाला",
    "Deposit was due by": "जमा की अंतिम तारीख़", "Statement was due by": "स्टेटमेंट की अंतिम तारीख़",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "स्टेटमेंट भरने से पहले ब्याज भरें (धारा 398(3)(b))। कोई लेट फ़ीस देखने के लिए भरने की तारीख़ डालें।",
    "Should have been deducted on": "काटना था इस दिन", "The date of payment or credit, whichever came first": "भुगतान या क्रेडिट की तारीख़, जो पहले हो",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "देर से काटने का ब्याज, 398(3)(a)(i), पुरानी 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "न काटने का ब्याज, 398(3)(a)(i), पुरानी 201(1A)",
    "Deducted on time, so nothing is charged": "समय पर काटा, इसलिए कुछ नहीं लगता",
    "Deposit due date": "जमा की अंतिम तारीख़",
    "The 7th of the next month after you deducted it (rule 218)": "जिस महीने आपने काटा, उसके अगले महीने की 7 तारीख़ (नियम 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "जिस महीने TDS देय था, उसके अगले महीने की 7 तारीख़ (नियम 218)",
    "30 April, for March after you deducted it (rule 218)": "मार्च में काटे TDS के लिए 30 अप्रैल (नियम 218)",
    "30 April, for March after the TDS fell due (rule 218)": "मार्च में देय TDS के लिए 30 अप्रैल (नियम 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "जिस महीने आपने काटा, उसके ख़त्म होने से 30 दिन (नियम 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "जिस महीने TDS देय था, उसके ख़त्म होने से 30 दिन (नियम 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "देर से जमा करने का ब्याज, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "देर से जमा करने का ब्याज, 398(3)(a)(ii), पुरानी 201(1A)",
    "Nothing was deducted, so this part does not apply": "कुछ काटा ही नहीं गया, इसलिए यह हिस्सा लागू नहीं",
    "Statement due date": "स्टेटमेंट की अंतिम तारीख़",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: महीना ख़त्म होने से 30 दिन (नियम 219(5))",
    "Late fee, section 427, old 234E": "लेट फ़ीस, धारा 427, पुरानी 234E",
    "Enter the date you filed or plan to file to work it out": "इसे निकालने के लिए भरने की तारीख़, या जिस दिन भरने का इरादा है, डालें",
    "Interest and fee in all": "कुल ब्याज और फ़ीस",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% पाने वाले के रिटर्न तक तभी चलता है जब आपको चूककर्ता (in default) न माना जाए: पाने वाले ने आय गिनी, कर भरा, और अकाउंटेंट "
        "Form 149 में इसका प्रमाणपत्र देता है (धारा 398(2))।",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "अधिनियम 1% को उस तारीख़ तक चलाता है जब कर “is deducted”। जहाँ कभी काटा ही नहीं गया, हम जमा करने की तारीख़ तक गिनते हैं। यह पढ़ाई "
        "पक्की नहीं; पाने वाले ने रिटर्न भरकर कर चुका दिया हो, तो पाने वाले के रिटर्न वाला वैकल्पिक खाना देखें।",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "स्टेटमेंट की तारीख़ उस महीने से चलती है जिसमें TDS देय था। आपका स्टेटमेंट किसी और तारीख़ तक देय था, तो वह डालें।",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "ब्याज और फ़ीस: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1। महीने गिनने का तरीक़ा: $2।"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 और $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "देर से काटना, $1 महीना"),
    (r"^Depositing late, " + RATE + r" a month$", "देर से जमा करना, $1 महीना"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>जुर्माने का जोखिम।</b> $1 के एक महीने से ज़्यादा बाद भरा, इसलिए कर निर्धारण अधिकारी (Assessing Officer) $2 से $3 तक का जुर्माना भी "
     "लगा सकता है (धारा 461, पुरानी 271H)।"),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>देरी का कोई जुर्माना नहीं</b>, अगर TDS, फ़ीस और ब्याज भरने से पहले चुका दिए जाएँ और आप $1 तक भर दें (धारा 461(2))।"),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 से $2$3 तक: $4 ($5)। $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 को जमा किया, अंतिम तारीख़ तक, इसलिए कुछ नहीं लगता"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 को जमा किया, अंतिम तारीख़ के बाद, इसलिए ब्याज काटने की तारीख़ $2 से चलता है: $3 ($4)। $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: तिमाही की अंतिम तारीख़ (नियम 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 को भरा, अंतिम तारीख़ तक, इसलिए कोई फ़ीस नहीं"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 से $2 तक: $3 × $4 = $5, काटे जाने लायक़ कर $6 तक सीमित"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 से $2 तक: $3 × $4 = $5, $6 की सीमा के भीतर"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>गिनने का दूसरा तरीक़ा।</b> $1 से ब्याज $3 की जगह $2 बनता है ($4), कुल $5। अधिनियम यह नहीं बताता कि कौन सा महीना मतलब है।"),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 पर $1, $4 पर $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 पर $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "अगर TDS को पहले $1 तक नीचे पूर्णांकित किया जाए (नियम 269(c); TDS के ब्याज के लिए पक्का नहीं), तो ब्याज $2 बनता है।"),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "जमा और स्टेटमेंट की तारीख़ें $1 से चलती हैं, जिस महीने आपने काटा। उस भुगतान का स्टेटमेंट किसी और तारीख़ तक देय था, तो वह डालें।"),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "पूरे स्टेटमेंट का TDS इस TDS से कम नहीं हो सकता, इसलिए सीमा $1 है।"),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "यह आयकर अधिनियम, 2025 के तहत $1 से देय TDS के लिए है। जहाँ भुगतान या क्रेडिट 31 मार्च 2026 या उससे पहले हुआ, वहाँ 1961 का अधिनियम लागू है (धाराएँ 201(1A) और 234E)।"),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS देरी का ब्याज और फ़ीस: $1 (देर से काटने का $2, देर से जमा करने का $3, लेट फ़ीस $4)। TaxBachat पर निकाला गया; सलाह नहीं।"),
]
