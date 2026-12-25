"""Sanskrit page sa/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.sa.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS विलम्बव्याजः विलम्बशुल्कं च",
    title=f"TDS विलम्बव्याज-विलम्बशुल्क-गणकं, संस्कृते | {C.SITE_NAME}",
    desc=f"TDS विलम्बेन कर्तितम्, न कर्तितं, विलम्बेन निक्षिप्तं वा? {_R1}, {_R15} च मासिकं व्याजं विलम्बेन पूरितविवरणस्य "
         f"{_FEE} दैनिकं शुल्कं च, प्रत्येकपदेन सह पश्यतु।",
    blurb=f"TDS विलम्बेन कर्तने निक्षेपे वा {_R1}, {_R15} मासिकं व्याजं, विलम्बेन पूरितविवरणस्य {_FEE} दैनिकं शुल्कं च।",
    h1="TDS विलम्बव्याज-विलम्बशुल्क-गणकम्",
    lede="नियोक्त्रे, व्यापाराय, भाटके TDS कर्तयते भाटकग्राहिणे, सम्पत्तिक्रेत्रे वा। TDS धनं, तस्य कर्तनतिथिं, "
         "भवता कदा कर्तितं कदा निक्षिप्तं च, विवरणं (statement) कदा पूरितं च, एतानि लिखतु। विलम्बस्य प्रत्येकमासस्य व्याजं विलम्बशुल्कं च पश्यतु, गणनायाः "
         "प्रत्येकपदेन सह।",
    small="1 अप्रैल 2026 तः देयाय TDS कृते, आयकर-अधिनियम, 2025 अनुसारम्, यः भुगतानकर्ता सर्वकारीयकार्यालयः नास्ति तस्मै। TDS एकं "
          "धनम्, एकवारम् एव निक्षिप्तम्। व्याजः लिखिते TDS धने, निकटतमरूप्यकपर्यन्तम्। इदं कार्यपत्रकम् (worksheet): याच्यमानं "
          "धनं TRACES मध्ये TDS प्रक्रिया निर्धारयति। " + SHORT,
    secs=[("किं भवति, कदा प्रभृति च", [
        f"TDS न कर्तितं, विलम्बेन कर्तितं वा: यस्यां तिथौ कर्तनीयम् आसीत् ततः कर्तनतिथिपर्यन्तं, प्रत्येकमासस्य मासभागस्य वा {_R1} व्याजः "
        "(धारा 398(3)(a)(i), पुरातनी 201(1A)(i))।",
        f"कर्तितं किन्तु विलम्बेन निक्षिप्तम्: कर्तनतिथितः (न निक्षेपान्तिमतिथितः) निक्षेपतिथिपर्यन्तं, प्रत्येकमासस्य मासस्य "
        f"भागस्य वा {_R15} व्याजः (धारा 398(3)(a)(ii), पुरातनी 201(1A)(ii))।",
        f"विवरणं विलम्बेन पूरितम्: अन्तिमतिथेः अग्रिमदिनात् पूरणदिनपर्यन्तं {_FEE} प्रतिदिनं, विवरणस्य TDS पर्यन्तं सीमितम् (धारा 427, पुरातनी 234E)।",
        "व्याजः साधारणव्याजः। एकस्मिन् एव TDS उभौ भागौ भवितुम् अर्हतः। व्याजः विवरणपूरणात् पूर्वं देयः (धारा 398(3)(b)), "
        "शुल्कम् अपि (धारा 427(2)(b))।"]),
          ("उपयुक्ताः अन्तिमतिथयः", [
        "निक्षेपः, Form 138, 140, 144: अग्रिममासस्य 7 दिनाङ्कपर्यन्तम्; मार्च-मासे कर्तितं TDS 30 अप्रैल पर्यन्तम् (आयकर-नियम, 2026 इत्यस्य नियमः 218(2))।",
        "निक्षेपः विवरणं च, Form 141: कर्तनमासस्य समाप्तेः 30 दिनानाम् अन्तः (नियमः 218(3) 219(5) च)।",
        "त्रैमासिकविवरणम्, Form 138, 140, 144: 31 जुलाई (अप्रैलतः जूनपर्यन्तम्), 31 अक्टूबर (जुलाईतः सितंबरपर्यन्तम्), 31 जनवरी (अक्टूबरतः "
        "दिसंबरपर्यन्तम्), 31 मई (जनवरीतः मार्चपर्यन्तम्) (नियमः 219(4))।",
        "विलम्बेन कर्तितं चेत् निक्षेप-विवरण-तिथयः तस्मात् मासात् चलन्ति यस्मिन् भवता वस्तुतः कर्तितम्; कदापि न कर्तितं चेत् तस्मात् मासात् "
        "यस्मिन् TDS देयम् आसीत्। भवतः विवरणस्य अन्तिमतिथिः भिन्ना आसीत्, यथा वर्धिता, तर्हि तां लिखतु।"]),
          ("मासाः कथं गण्यन्ते", [
        "मासभागः पूर्णमासः: धारा 398(3)(a) मध्ये “every month or part of a month” लिखितम्, नियमे 269(b) च “any "
        "fraction of a month shall be deemed to be a full month”।",
        "कतमः मासः, इति पाठः न निर्धारयति। एकस्यां व्याख्यायाम् अवधिः यान् पञ्चाङ्गमासान् स्पृशति ते सर्वे गण्यन्ते: 31 मई देयं, "
        "1 जून कर्तितं चेत् 2 मासौ। अन्यस्याम् आरम्भतिथितः मासाः गण्यन्ते: 31 मई तः 1 जून 1 मासः। इदं पृष्ठं पञ्चाङ्गमासान् "
        "गृह्णाति, यावत् भवान् अन्यां न चिनोति, अन्यव्याख्यायाः परिणामम् अपि दर्शयति। स्वलेखाकारेण TRACES पूर्वनिर्धारितसारांशेन वा "
        "परीक्षताम्।",
        "पूर्णाङ्कनम्: नियमः 269(c) “payable by the assessee” व्याजाय धनं ₹100 गुणकपर्यन्तम् अधः करोति। TDS प्रक्रिया "
        "भुगतानकर्तरि एतत् प्रयुङ्क्ते न वा इति निश्चितं न, अतः पृष्ठं सम्पूर्णधने गणयति भिन्नं चेत् पूर्णाङ्कितम् "
        "अङ्कं टिप्पण्यां दर्शयति।",
        "विवरणविलम्बपूरणे करनिर्धारणाधिकारी (Assessing Officer) ₹10,000 तः ₹1,00,000 पर्यन्तं दण्डम् अपि आरोपयितुं शक्नोति "
        "(धारा 461, पुरातनी 271H); TDS, शुल्कं, व्याजं च दत्त्वा अन्तिमतिथेः एकमासस्य अन्तः विवरणं पूरयति चेत् विलम्बदण्डः "
        "नास्ति।",
        "1 अप्रैल 2026 तः पूर्वं देये TDS (भुगतानं श्रेयः वा, यत् पूर्वं, 31 मार्च 2026 तस्मात् पूर्वं वा) 1961 अधिनियमः प्रवर्तते "
        "(धाराः 201(1A) 234E च)।"])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "स्पृष्टाः पञ्चाङ्गमासाः", "months from the start date": "आरम्भतिथितः गणिताः मासाः",
    "calendar months": "पञ्चाङ्गमासैः", "months counted from the start date": "आरम्भतिथितः गणितैः मासैः",
    "for deducting late": "विलम्बकर्तनस्य", "for not deducting": "अकर्तनस्य", "for depositing late": "विलम्बनिक्षेपस्य",
    "late fee": "विलम्बशुल्कम्",
    ", the date you deducted it": " (यस्मिन् दिने भवता कर्तितम्)", ", the date you deposited it": " (यस्मिन् दिने भवता निक्षिप्तम्)",
    ", the date of the payee’s return (398(3)(c))": " (प्राप्तकर्तुः विवरणपत्रतिथिः, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS धनम्",
    "The tax that should have been deducted on this payment": "अस्मिन् भुगतानं यावान् करः कर्तनीयः आसीत्",
    "Date it should have been deducted": "यस्यां तिथौ कर्तनीयम् आसीत्",
    "The date you paid or credited the amount, whichever came first": "यस्मिन् दिने भवता धनं दत्तं खाते योजितं वा, यत् पूर्वं जातम्",
    "Did you deduct it?": "किं भवता कर्तितम्?", "Yes, late": "आम्, विलम्बेन", "Yes, on time": "आम्, समये", "No, not deducted": "न, न कर्तितम्",
    "Date you actually deducted it": "यस्मिन् दिने भवता वस्तुतः कर्तितम्", "Only if you deducted it late": "केवलं तदा, यदा भवता विलम्बेन कर्तितम्",
    "Date you deposited it": "यस्मिन् दिने भवता निक्षिप्तम्", "Or the day you plan to deposit it": "अथवा यस्मिन् दिने निक्षेप्तुम् इच्छा अस्ति",
    "The statement": "विवरणम् (statement)", "Statement or return": "विवरणं विवरणपत्रं वा",
    "This also sets the deposit due date": "अनेन एव निक्षेपान्तिमतिथिः अपि निर्धार्यते",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: त्रैमासिकविवरणं, निवासिभ्यः भुगतानम् (पुरातनं 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: त्रैमासिकविवरणं, वेतनम् (पुरातनं 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: त्रैमासिकविवरणम्, अनिवासिभ्यः भुगतानम् (पुरातनं 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: चालान-सह-विवरणम्, व्यक्तेः भाटकं सम्पत्तिक्रयः वा, 194M भुगतानम्, क्रिप्टो",
    "Due date of the statement": "विवरणस्य अन्तिमतिथिः",
    "Blank: worked out from the Rules for the quarter or month of deduction": "रिक्तं त्यजति चेत् कर्तनत्रैमासिकात् मासात् वा, नियमानुसारं गण्यते",
    "Date you filed it": "यस्मिन् दिने भवता पूरितम्",
    "Or the day you plan to file it. Blank: no late fee is worked out": "अथवा यस्मिन् दिने पूरयितुम् इच्छा अस्ति। रिक्तं त्यजति चेत् विलम्बशुल्कं न गण्यते",
    "TDS in the whole statement": "सम्पूर्णविवरणस्य TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "शुल्कं ततः अधिकं न भवितुम् अर्हति। रिक्तं त्यजति चेत् उपरितनं TDS धनम्",
    "Counting months, and the payee’s own return": "मासाः कथं गण्याः, प्राप्तकर्तुः स्वविवरणपत्रं च",
    "Count part of a month as": "मासभागः कथं गण्यः",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "अधिनियमः “every month or part of a month” वदति, किन्तु न कतमः मासः इति। पञ्चाङ्गमासैः तावत् अधिकं वा भवति।",
    "Each calendar month touched": "स्पृष्टः प्रत्येकः पञ्चाङ्गमासः", "Months from the start date": "आरम्भतिथितः मासाः",
    "Payee filed their return on": "प्राप्तकर्त्रा अस्मिन् दिने विवरणपत्रं पूरितम्",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "केवलं तदा, यदा भवता न कर्तितं, प्राप्तकर्त्रा च विवरणपत्रं पूरयित्वा एषः आयः गणितः करः च दत्तः, लेखाकारः च Form 149 मध्ये अस्य प्रमाणपत्रं ददाति",
    "Interest and fee on this TDS": "अस्मिन् TDS व्याजः शुल्कं च",
    "Keep a TDS ledger for the year": "सम्पूर्णवर्षस्य TDS खातं रक्षतु", "Check the TDS rate and limit": "TDS दरं सीमां च पश्यतु",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "दराः न आरोपिताः। पृष्ठं पुनः उद्घाटयतु।",
    "Enter the TDS amount and the date it should have been deducted.": "TDS धनं तस्य कर्तनतिथिं च लिखतु।",
    "The TDS amount can’t be below zero.": "TDS धनं शून्यात् न्यूनं भवितुं न अर्हति।",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS कर्तनतिथिं लिखतु: यस्मिन् दिने भवता धनं दत्तं खाते योजितं वा, यत् पूर्वं जातम्।",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "यस्मिन् दिने भवता वस्तुतः TDS कर्तितं तां तिथिं लिखतु, अथवा “आम्, समये” “न, न कर्तितम्” वा चिनोतु।",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "कर्तनतिथिः तस्याः तिथेः पूर्वं न भवितुम् अर्हति यस्मिन् दिने कर्तनीयम् आसीत्। पूर्वं कर्तितं चेत् “आम्, समये” चिनोतु।",
    "Enter the date you deposited the TDS, or the day you plan to.": "यस्मिन् दिने भवता TDS निक्षिप्तं, यस्मिन् वा निक्षेप्तुम् इच्छा अस्ति, तत् लिखतु।",
    "The deposit date can’t be before the date you deducted the TDS.": "निक्षेपतिथिः TDS कर्तनतिथेः पूर्वं न भवितुम् अर्हति।",
    "The deposit date can’t be before the date the TDS should have been deducted.": "निक्षेपतिथिः तस्याः तिथेः पूर्वं न भवितुम् अर्हति यस्मिन् दिने TDS कर्तनीयम् आसीत्।",
    "No interest or fee <em>on these dates</em>": "<em>एतासु तिथिषु</em> व्याजः शुल्कं वा नास्ति",
    "No interest or fee on these dates": "एतासु तिथिषु व्याजः शुल्कं वा नास्ति",
    "No interest or fee on these dates.": "एतासु तिथिषु व्याजः शुल्कं वा नास्ति।",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS समये कर्तितं निक्षिप्तं च, विवरणं च अन्तिमतिथिपर्यन्तं पूरितम्।",
    "TDS deducted and deposited on time.": "TDS समये कर्तितं निक्षिप्तं च।",
    "Late statement fee": "विलम्बेन पूरितविवरणस्य शुल्कम्", "Days late": "कति दिनानि विलम्बः", "Not entered": "न लिखितम्",
    "Deposit was due by": "निक्षेपस्य अन्तिमतिथिः", "Statement was due by": "विवरणस्य अन्तिमतिथिः",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "विवरणपूरणात् पूर्वं व्याजं ददातु (धारा 398(3)(b))। विलम्बशुल्कं द्रष्टुं पूरणतिथिं लिखतु।",
    "Should have been deducted on": "अस्मिन् दिने कर्तनीयम् आसीत्", "The date of payment or credit, whichever came first": "भुगतानस्य श्रेयस्य वा तिथिः, यत् पूर्वम्",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "विलम्बकर्तनस्य व्याजः, 398(3)(a)(i), पुरातनी 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "अकर्तनस्य व्याजः, 398(3)(a)(i), पुरातनी 201(1A)",
    "Deducted on time, so nothing is charged": "समये कर्तितम्, अतः किमपि न भवति",
    "Deposit due date": "निक्षेपस्य अन्तिमतिथिः",
    "The 7th of the next month after you deducted it (rule 218)": "यस्मिन् मासे भवता कर्तितं, तस्य अग्रिममासस्य 7 दिनाङ्कः (नियमः 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "यस्मिन् मासे TDS देयम् आसीत्, तस्य अग्रिममासस्य 7 दिनाङ्कः (नियमः 218)",
    "30 April, for March after you deducted it (rule 218)": "मार्च-मासे कर्तिताय TDS कृते 30 अप्रैल (नियमः 218)",
    "30 April, for March after the TDS fell due (rule 218)": "मार्च-मासे देयाय TDS कृते 30 अप्रैल (नियमः 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "यस्मिन् मासे भवता कर्तितं, तस्य समाप्तेः 30 दिनानि (नियमः 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "यस्मिन् मासे TDS देयम् आसीत्, तस्य समाप्तेः 30 दिनानि (नियमः 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "विलम्बनिक्षेपस्य व्याजः, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "विलम्बनिक्षेपस्य व्याजः, 398(3)(a)(ii), पुरातनी 201(1A)",
    "Nothing was deducted, so this part does not apply": "किमपि न कर्तितम्, अतः अयं भागः न प्रवर्तते",
    "Statement due date": "विवरणस्य अन्तिमतिथिः",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: मासस्य समाप्तेः 30 दिनानि (नियमः 219(5))",
    "Late fee, section 427, old 234E": "विलम्बशुल्कं, धारा 427, पुरातनी 234E",
    "Enter the date you filed or plan to file to work it out": "एतत् गणयितुं पूरणतिथिं, यस्मिन् वा दिने पूरयितुम् इच्छा अस्ति, लिखतु",
    "Interest and fee in all": "सकलः व्याजः शुल्कं च",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% प्राप्तकर्तुः विवरणपत्रपर्यन्तं तदा एव चलति यदा भवान् प्रमादी (in default) न मन्यते: प्राप्तकर्त्रा आयः गणितः, करः दत्तः, लेखाकारः च "
        "Form 149 मध्ये अस्य प्रमाणपत्रं ददाति (धारा 398(2))।",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "अधिनियमः 1% तां तिथिं यावत् चालयति यदा करः “is deducted”। यत्र कदापि न कर्तितं, तत्र वयं निक्षेपतिथिपर्यन्तं गणयामः। इयं व्याख्या "
        "निश्चिता न; प्राप्तकर्त्रा विवरणपत्रं पूरयित्वा करः दत्तः चेत्, प्राप्तकर्तुः विवरणपत्रस्य वैकल्पिकं कोष्ठं पश्यतु।",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "विवरणतिथिः तस्मात् मासात् चलति यस्मिन् TDS देयम् आसीत्। भवतः विवरणम् अन्यतिथिपर्यन्तं देयम् आसीत् चेत्, तां लिखतु।",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "व्याजः शुल्कं च: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1। मासाः $2 गणिताः।"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1, $3 च"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "विलम्बकर्तनम्, $1 मासिकम्"),
    (r"^Depositing late, " + RATE + r" a month$", "विलम्बनिक्षेपः, $1 मासिकम्"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>दण्डसङ्कटः।</b> $1 अनन्तरम् एकमासात् अधिकं पश्चात् पूरितम्, अतः करनिर्धारणाधिकारी (Assessing Officer) $2 तः $3 पर्यन्तं दण्डम् अपि "
     "आरोपयितुं शक्नोति (धारा 461, पुरातनी 271H)।"),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>विलम्बदण्डः नास्ति</b>, यदि TDS, शुल्कं, व्याजः च पूरणात् पूर्वं दत्तानि भवान् च $1 पर्यन्तं पूरयति (धारा 461(2))।"),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 तः $2$3 पर्यन्तम्: $4 ($5)। $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 दिनाङ्के निक्षिप्तम्, अन्तिमतिथिपर्यन्तम्, अतः किमपि न भवति"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 दिनाङ्के निक्षिप्तम्, अन्तिमतिथेः अनन्तरम्, अतः व्याजः कर्तनतिथेः $2 तः चलति: $3 ($4)। $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: त्रैमासिकस्य अन्तिमतिथिः (नियमः 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 दिनाङ्के पूरितम्, अन्तिमतिथिपर्यन्तम्, अतः शुल्कं नास्ति"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 तः $2 पर्यन्तम्: $3 × $4 = $5, कर्तनयोग्यकरस्य $6 पर्यन्तं सीमितम्"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 तः $2 पर्यन्तम्: $3 × $4 = $5, $6 सीमायाः अन्तः"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>गणनायाः अन्यः उपायः।</b> $1 द्वारा व्याजः $3 स्थाने $2 भवति ($4), सकलम् $5। अधिनियमः न वदति कतमः मासः अभिप्रेतः।"),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 दरेण $1, $4 दरेण $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 दरेण $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "यदि TDS प्रथमं $1 पर्यन्तम् अधः पूर्णाङ्क्यते (नियमः 269(c); TDS व्याजाय निश्चितं न), तर्हि व्याजः $2 भवति।"),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "निक्षेप-विवरण-तिथयः $1 तः चलन्ति, यस्मिन् मासे भवता कर्तितम्। तस्य भुगतानस्य विवरणम् अन्यतिथिपर्यन्तं देयम् आसीत् चेत्, तां लिखतु।"),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "सम्पूर्णविवरणस्य TDS अस्मात् TDS तः न्यूनं न भवितुम् अर्हति, अतः सीमा $1।"),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "एतत् आयकर-अधिनियम, 2025 अनुसारं $1 तः देयाय TDS कृते। यत्र भुगतानं श्रेयः वा 31 मार्च 2026 तस्मात् पूर्वं वा जातं, तत्र 1961 अधिनियमः प्रवर्तते (धाराः 201(1A) 234E च)।"),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS विलम्बव्याजः शुल्कं च: $1 (विलम्बकर्तनस्य $2, विलम्बनिक्षेपस्य $3, विलम्बशुल्कम् $4)। TaxBachat मध्ये गणितम्; परामर्शः न।"),
]
