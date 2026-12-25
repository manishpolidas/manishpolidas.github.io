"""Dogri page doi/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS चिर दा ब्याज ते लेट फीस",
    title=f"TDS चिर दा ब्याज ते लेट फीस कैलकुलेटर, डोगरी च | {C.SITE_NAME}",
    desc=f"TDS चिरें कट्टेआ, कट्टेआ गै नेईं जां चिरें जमा कीता? {_R1} ते {_R15} म्हीने दा ब्याज ते चिरें भरे स्टेटमेंट दी "
         f"{_FEE} रोज दी फीस, हर कदम कन्नै दिक्खो।",
    blurb=f"TDS चिरें कट्टने जां जमा करने पर {_R1} ते {_R15} म्हीने दा ब्याज, ते चिरें भरे स्टेटमेंट दी {_FEE} रोज दी फीस।",
    h1="TDS चिर दा ब्याज ते लेट फीस कैलकुलेटर",
    lede="नियोक्ता, कारोबार, कराए पर TDS कट्टने आह्ले करायेदार जां संपत्ति खरीदने आह्ले आस्तै। TDS दी रकम, उसगी कट्टने दी तरीक, "
         "तुसें कदूं कट्टेआ ते कदूं जमा कीता, ते स्टेटमेंट कदूं भरेआ, एह् पाओ। चिर दे हर म्हीने दा ब्याज ते लेट फीस दिक्खो, हिसाब दे "
         "हर कदम कन्नै।",
    small="1 अप्रैल 2026 थमां देय TDS आस्तै, इन्कम टैक्स अधिनियम, 2025 दे तहत, ऐसे भुगतानकर्ता आस्तै जेह्ड़ा सरकारी दफ्तर नेईं ऐ। TDS दी इक "
          "रकम, इक गै बारी च जमा। ब्याज पाई गेई TDS रकम पर, निकटतम रुपये तगर। एह् इक कार्य-पत्रक (worksheet) ऐ: मांगी जाने आह्ली "
          "रकम TRACES पर TDS दी प्रोसेसिंग तय करदी ऐ। " + SHORT,
    secs=[("केह् लगदा ऐ, ते कदूं थमां", [
        f"TDS कट्टेआ नेईं, जां चिरें कट्टेआ: जिस तरीक गी कट्टना हा उस थमां कट्टने दी तरीक तगर, हर म्हीने जां म्हीने दे हिस्से दा {_R1} ब्याज "
        "(धारा 398(3)(a)(i), परानी 201(1A)(i))।",
        f"कट्टेआ, पर चिरें जमा कीता: कट्टने दी तरीक थमां (जमा दी आखरी तरीक थमां नेईं) जमा करने दी तरीक तगर, हर म्हीने जां म्हीने दे "
        f"हिस्से दा {_R15} ब्याज (धारा 398(3)(a)(ii), परानी 201(1A)(ii))।",
        f"स्टेटमेंट चिरें भरेआ: आखरी तरीक दे अगले दिन थमां भरने दे दिन तगर {_FEE} रोज, स्टेटमेंट दे TDS तगर सीमित (धारा 427, परानी 234E)।",
        "ब्याज साधारण ब्याज ऐ। इक गै TDS पर दौनें हिस्से लग्गी सकदे न। ब्याज स्टेटमेंट भरने शा पैह्लें भरना होंदा ऐ (धारा 398(3)(b)), "
        "ते फीस बी (धारा 427(2)(b))।"]),
          ("इस्तेमाल कीती गेई आखरी तरीकां", [
        "जमा, Form 138, 140, 144: अगले म्हीने दी 7 तरीक तगर; मार्च च कटेआ TDS 30 अप्रैल तगर (इन्कम टैक्स नियम, 2026 दा नियम 218(2))।",
        "जमा ते स्टेटमेंट, Form 141: कटौती दे म्हीने दे खत्म होने थमां 30 दिन दे अंदर (नियम 218(3) ते 219(5))।",
        "तिमाही स्टेटमेंट, Form 138, 140, 144: 31 जुलाई (अप्रैल थमां जून), 31 अक्टूबर (जुलाई थमां सितंबर), 31 जनवरी (अक्टूबर थमां "
        "दिसंबर), 31 मई (जनवरी थमां मार्च) (नियम 219(4))।",
        "चिरें कट्टेआ होऐ तां जमा ते स्टेटमेंट दी तरीकां उस म्हीने थमां चलदी न जिस च तुसें असल च कट्टेआ; कदें नेईं कट्टेआ होऐ तां उस म्हीने थमां "
        "जिस च TDS देय हा। तुंदे स्टेटमेंट दी आखरी तरीक बक्खरा रेही होऐ, जियां बढ़ाई गेई होऐ, तां उसगी पाओ।"]),
          ("म्हीने कियां गिने जंदे न", [
        "म्हीने दा हिस्सा पूरा म्हीना ऐ: धारा 398(3)(a) च “every month or part of a month” लिखेआ ऐ, ते नियम 269(b) च “any "
        "fraction of a month shall be deemed to be a full month”।",
        "केह्ड़ा म्हीना, एह् पाठ तय नेईं करदा। इक पढ़ाई च अवधि जिनें कैलेंडर म्हीनें गी छूंदी ऐ ओह् सब गिने जंदे न: 31 मई गी देय, "
        "1 जून गी कट्टेआ तां 2 म्हीने। दूई च शुरू दी तरीक थमां म्हीने गिने जंदे न: 31 मई थमां 1 जून 1 म्हीना। एह् सफा कैलेंडर म्हीने "
        "लैंदा ऐ, जदूं तगर तुस दूआ नेईं चुनो, ते दूई पढ़ाई दा नतीजा बी दसदा ऐ। अपने अकाउंटेंट जां TRACES दे डिफॉल्ट सारांश थमां "
        "जांची लैओ।",
        "पूर्णांकन: नियम 269(c) “payable by the assessee” ब्याज आस्तै रकम गी ₹100 दे गुणज तगर थल्लै करदा ऐ। TDS दी प्रोसेसिंग "
        "भुगतानकर्ता पर इसगी लांदी ऐ जां नेईं, एह् पक्का नेईं, इस करी सफा पूरी रकम पर हिसाब लांदा ऐ ते बक्खरा होऐ तां पूर्णांकित "
        "आंकड़ा नोट च दसदा ऐ।",
        "स्टेटमेंट चिरें भरने पर टैक्स निर्धारण अधिकारी (Assessing Officer) ₹10,000 थमां ₹1,00,000 तगर जुर्माना बी लाई सकदा ऐ "
        "(धारा 461, परानी 271H); TDS, फीस ते ब्याज भरियै आखरी तरीक दे इक म्हीने दे अंदर स्टेटमेंट भरी देओ तां चिर दा जुर्माना "
        "नेईं।",
        "1 अप्रैल 2026 शा पैह्लें देय TDS (भुगतान जां क्रेडिट, जेह्ड़ा पैह्लें होऐ, 31 मार्च 2026 जां उस थमां पैह्लें) पर 1961 दा अधिनियम लागू ऐ "
        "(धारां 201(1A) ते 234E)।"])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "छुए गे कैलेंडर म्हीने", "months from the start date": "शुरू दी तरीक थमां गिने म्हीने",
    "calendar months": "कैलेंडर म्हीनें", "months counted from the start date": "शुरू दी तरीक थमां गिने म्हीनें",
    "for deducting late": "चिरें कट्टने दा", "for not deducting": "नेईं कट्टने दा", "for depositing late": "चिरें जमा करने दा",
    "late fee": "लेट फीस",
    ", the date you deducted it": " (जिस दिन तुसें कट्टेआ)", ", the date you deposited it": " (जिस दिन तुसें जमा कीता)",
    ", the date of the payee’s return (398(3)(c))": " (पाने आह्ले दे रिटर्न दी तरीक, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS दी रकम",
    "The tax that should have been deducted on this payment": "इस भुगतान पर जिन्ना टैक्स कट्टेआ जाना चाहिदा हा",
    "Date it should have been deducted": "जिस तरीक गी कट्टना हा",
    "The date you paid or credited the amount, whichever came first": "जिस दिन तुसें रकम दित्ती जां खाते च पाई, जेह्ड़ा पैह्लें होआ",
    "Did you deduct it?": "केह् तुसें कट्टेआ?", "Yes, late": "हां, चिरें", "Yes, on time": "हां, बेल्लै सिर", "No, not deducted": "नेईं, नेईं कट्टेआ",
    "Date you actually deducted it": "जिस दिन तुसें असल च कट्टेआ", "Only if you deducted it late": "सिर्फ तां, जदूं तुसें चिरें कट्टेआ",
    "Date you deposited it": "जिस दिन तुसें जमा कीता", "Or the day you plan to deposit it": "जां जिस दिन जमा करने दा इरादा ऐ",
    "The statement": "स्टेटमेंट", "Statement or return": "स्टेटमेंट जां रिटर्न",
    "This also sets the deposit due date": "इस्सै थमां जमा दी आखरी तरीक बी तय होंदी ऐ",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: तिमाही स्टेटमेंट, निवासियें गी भुगतान (पराना 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: तिमाही स्टेटमेंट, तनखाह (पराना 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: तिमाही स्टेटमेंट, अनिवासियें गी भुगतान (पराना 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: चालान-सह-स्टेटमेंट, व्यक्ति दा कराया जां संपत्ति खरीद, 194M भुगतान, क्रिप्टो",
    "Due date of the statement": "स्टेटमेंट दी आखरी तरीक",
    "Blank: worked out from the Rules for the quarter or month of deduction": "खाल्ली छोड़ो तां कटौती दी तिमाही जां म्हीने थमां, नियमें दे हिसाब थमां कड्ढी जंदी ऐ",
    "Date you filed it": "जिस दिन तुसें भरेआ",
    "Or the day you plan to file it. Blank: no late fee is worked out": "जां जिस दिन भरने दा इरादा ऐ। खाल्ली छोड़ो तां लेट फीस नेईं कड्ढी जंदी",
    "TDS in the whole statement": "पूरे स्टेटमेंट दा TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "फीस इस कन्नै मता नेईं होई सकदी। खाल्ली छोड़ो तां उप्पर दी TDS रकम",
    "Counting months, and the payee’s own return": "म्हीने कियां गिनो, ते पाने आह्ले दा अपना रिटर्न",
    "Count part of a month as": "म्हीने दे हिस्से गी कियां गिनो",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "अधिनियम “every month or part of a month” आखदा ऐ, पर एह् नेईं जे केह्ड़ा म्हीना। कैलेंडर म्हीनें थमां उन्ना गै जां मता बनदा ऐ।",
    "Each calendar month touched": "छुआ गेआ हर कैलेंडर म्हीना", "Months from the start date": "शुरू दी तरीक थमां म्हीने",
    "Payee filed their return on": "पाने आह्ले नै रिटर्न इस दिन भरेआ",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "सिर्फ तां, जदूं तुसें नेईं कट्टेआ, ते पाने आह्ले नै रिटर्न भरियै एह् आमदनी गिनी ते टैक्स भरेआ, ते अकाउंटेंट Form 149 च इसदा प्रमाणपत्र दिंदा ऐ",
    "Interest and fee on this TDS": "इस TDS पर ब्याज ते फीस",
    "Keep a TDS ledger for the year": "साल भर दा TDS खाता रक्खो", "Check the TDS rate and limit": "TDS दी दर ते सीमा दिक्खो",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "दरां लोड नेईं होइयां। सफा परतियै खोलो।",
    "Enter the TDS amount and the date it should have been deducted.": "TDS दी रकम ते उसगी कट्टने दी तरीक पाओ।",
    "The TDS amount can’t be below zero.": "TDS दी रकम शून्य शा घट्ट नेईं होई सकदी।",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS कट्टने दी तरीक पाओ: जिस दिन तुसें रकम दित्ती जां खाते च पाई, जेह्ड़ा पैह्लें होआ।",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "जिस दिन तुसें असल च TDS कट्टेआ ओह् तरीक पाओ, जां “हां, बेल्लै सिर” जां “नेईं, नेईं कट्टेआ” चुनो।",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "कट्टने दी तरीक उस तरीक शा पैह्लें नेईं होई सकदी जिस दिन कट्टना हा। पैह्लें कट्टी लैता होऐ तां “हां, बेल्लै सिर” चुनो।",
    "Enter the date you deposited the TDS, or the day you plan to.": "जिस दिन तुसें TDS जमा कीता, जां जिस दिन जमा करने दा इरादा ऐ, ओह् पाओ।",
    "The deposit date can’t be before the date you deducted the TDS.": "जमा दी तरीक TDS कट्टने दी तरीक शा पैह्लें नेईं होई सकदी।",
    "The deposit date can’t be before the date the TDS should have been deducted.": "जमा दी तरीक उस तरीक शा पैह्लें नेईं होई सकदी जिस दिन TDS कट्टना हा।",
    "No interest or fee <em>on these dates</em>": "<em>इनें तरीकें पर</em> कोई ब्याज जां फीस नेईं",
    "No interest or fee on these dates": "इनें तरीकें पर कोई ब्याज जां फीस नेईं",
    "No interest or fee on these dates.": "इनें तरीकें पर कोई ब्याज जां फीस नेईं।",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS बेल्लै सिर कट्टेआ ते जमा कीता गेआ, ते स्टेटमेंट आखरी तरीक तगर भरेआ गेआ।",
    "TDS deducted and deposited on time.": "TDS बेल्लै सिर कट्टेआ ते जमा कीता गेआ।",
    "Late statement fee": "चिरें भरे स्टेटमेंट दी फीस", "Days late": "किन्ने दिन चिर", "Not entered": "नेईं पाया",
    "Deposit was due by": "जमा दी आखरी तरीक", "Statement was due by": "स्टेटमेंट दी आखरी तरीक",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "स्टेटमेंट भरने शा पैह्लें ब्याज भरो (धारा 398(3)(b))। कोई लेट फीस दिक्खने आस्तै भरने दी तरीक पाओ।",
    "Should have been deducted on": "कट्टना हा इस दिन", "The date of payment or credit, whichever came first": "भुगतान जां क्रेडिट दी तरीक, जेह्ड़ा पैह्लें होऐ",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "चिरें कट्टने दा ब्याज, 398(3)(a)(i), परानी 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "नेईं कट्टने दा ब्याज, 398(3)(a)(i), परानी 201(1A)",
    "Deducted on time, so nothing is charged": "बेल्लै सिर कट्टेआ, इस करी किश नेईं लगदा",
    "Deposit due date": "जमा दी आखरी तरीक",
    "The 7th of the next month after you deducted it (rule 218)": "जिस म्हीने तुसें कट्टेआ, उसदे अगले म्हीने दी 7 तरीक (नियम 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "जिस म्हीने TDS देय हा, उसदे अगले म्हीने दी 7 तरीक (नियम 218)",
    "30 April, for March after you deducted it (rule 218)": "मार्च च कट्टे TDS आस्तै 30 अप्रैल (नियम 218)",
    "30 April, for March after the TDS fell due (rule 218)": "मार्च च देय TDS आस्तै 30 अप्रैल (नियम 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "जिस म्हीने तुसें कट्टेआ, उसदे खत्म होने थमां 30 दिन (नियम 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "जिस म्हीने TDS देय हा, उसदे खत्म होने थमां 30 दिन (नियम 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "चिरें जमा करने दा ब्याज, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "चिरें जमा करने दा ब्याज, 398(3)(a)(ii), परानी 201(1A)",
    "Nothing was deducted, so this part does not apply": "किश कट्टेआ गै नेईं गेआ, इस करी एह् हिस्सा लागू नेईं",
    "Statement due date": "स्टेटमेंट दी आखरी तरीक",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: म्हीना खत्म होने थमां 30 दिन (नियम 219(5))",
    "Late fee, section 427, old 234E": "लेट फीस, धारा 427, परानी 234E",
    "Enter the date you filed or plan to file to work it out": "इसगी कड्ढने आस्तै भरने दी तरीक, जां जिस दिन भरने दा इरादा ऐ, पाओ",
    "Interest and fee in all": "कुल ब्याज ते फीस",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% पाने आह्ले दे रिटर्न तगर तां गै चलदा ऐ जदूं तुसें गी चूककर्ता (in default) नेईं मन्नेआ जा: पाने आह्ले नै आमदनी गिनी, टैक्स भरेआ, ते अकाउंटेंट "
        "Form 149 च इसदा प्रमाणपत्र दिंदा ऐ (धारा 398(2))।",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "अधिनियम 1% गी उस तरीक तगर चलाता ऐ जदूं टैक्स “is deducted”। जित्थें कदें कट्टेआ गै नेईं गेआ, अस जमा करने दी तरीक तगर गिनदे न। एह् पढ़ाई "
        "पक्की नेईं; पाने आह्ले नै रिटर्न भरियै करी चुकाई दित्ता होऐ, तां पाने आह्ले दे रिटर्न आह्ला वैकल्पिक खाना दिक्खो।",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "स्टेटमेंट दी तरीक उस म्हीने थमां चलदी ऐ जिस च TDS देय हा। तुंदा स्टेटमेंट कुसै ते तरीक तगर देय हा, तां ओह् पाओ।",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "ब्याज ते फीस: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1। म्हीने गिनने दा तरीका: $2।"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 ते $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "चिरें कट्टना, $1 म्हीना"),
    (r"^Depositing late, " + RATE + r" a month$", "चिरें जमा करना, $1 म्हीना"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>जुर्माने दा जोखिम।</b> $1 दे इक म्हीने शा मता बाद भरेआ, इस करी टैक्स निर्धारण अधिकारी (Assessing Officer) $2 थमां $3 तगर दा जुर्माना बी "
     "लाई सकदा ऐ (धारा 461, परानी 271H)।"),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>चिर दा कोई जुर्माना नेईं</b>, जेकर TDS, फीस ते ब्याज भरने शा पैह्लें चुकाई दित्ते जाओ ते तुस $1 तगर भरी देओ (धारा 461(2))।"),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 थमां $2$3 तगर: $4 ($5)। $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 गी जमा कीता, आखरी तरीक तगर, इस करी किश नेईं लगदा"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 गी जमा कीता, आखरी तरीक दे बाद, इस करी ब्याज कट्टने दी तरीक $2 थमां चलदा ऐ: $3 ($4)। $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: तिमाही दी आखरी तरीक (नियम 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 गी भरेआ, आखरी तरीक तगर, इस करी कोई फीस नेईं"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 थमां $2 तगर: $3 × $4 = $5, कट्टे जाने लायक टैक्स $6 तगर सीमित"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 थमां $2 तगर: $3 × $4 = $5, $6 दी सीमा दे अंदर"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>गिनने दा दूआ तरीका।</b> $1 थमां ब्याज $3 दी थाह्र $2 बनदा ऐ ($4), कुल $5। अधिनियम एह् नेईं दसदा जे केह्ड़ा म्हीना मतलब ऐ।"),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 पर $1, $4 पर $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 पर $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "जेकर TDS गी पैह्लें $1 तगर थल्लै पूर्णांकित कीता जा (नियम 269(c); TDS दे ब्याज आस्तै पक्का नेईं), तां ब्याज $2 बनदा ऐ।"),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "जमा ते स्टेटमेंट दी तरीकां $1 थमां चलदी न, जिस म्हीने तुसें कट्टेआ। उस भुगतान दा स्टेटमेंट कुसै ते तरीक तगर देय हा, तां ओह् पाओ।"),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "पूरे स्टेटमेंट दा TDS इस TDS शा घट्ट नेईं होई सकदा, इस करी सीमा $1 ऐ।"),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "एह् इन्कम टैक्स अधिनियम, 2025 दे तहत $1 थमां देय TDS आस्तै ऐ। जित्थें भुगतान जां क्रेडिट 31 मार्च 2026 जां उस थमां पैह्लें होआ, उत्थें 1961 दा अधिनियम लागू ऐ (धारां 201(1A) ते 234E)।"),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS चिर दा ब्याज ते फीस: $1 (चिरें कट्टने दा $2, चिरें जमा करने दा $3, लेट फीस $4)। TaxBachat पर कड्ढेआ गेआ; सलाह् नेईं।"),
]
