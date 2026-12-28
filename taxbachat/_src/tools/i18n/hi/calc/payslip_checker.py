"""Hindi page hi/payslip-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/structure.py payslip() (the form), static/t/struct-payslip.js with t/struct-common.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.hi.words import MONTHS_HI
from tools.i18n.rx import A, SM

Y = C.TAX_YEAR

PAGE = dict(
    name="वेतन पर्ची (payslip) जाँच",
    title=f"वेतन पर्ची (payslip) जाँच: PF, पेशेवर कर, TDS, HRA, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="एक महीने की वेतन पर्ची डालें और PF, पेशेवर कर, TDS, HRA और हाथ में आने वाला वेतन जाँचें, हर गड़बड़ी पर क्या करना है उसके साथ।",
    blurb="एक महीने की वेतन पर्ची डालकर PF, पेशेवर कर, TDS, HRA और नेट वेतन जाँचें, हर गड़बड़ी पर क्या करें उसके साथ।",
    h1="वेतन पर्ची (payslip) जाँच",
    lede="एक महीने की वेतन पर्ची की पंक्तियाँ डालें। आपको सूची मिलेगी कि क्या ठीक दिखता है और HR से क्या पूछना है: PF, पेशेवर कर, TDS, HRA, और क्या "
         "नेट वेतन का जोड़ सही बैठता है। पर्ची चिपकाना या स्कैन करना आसान लगे तो वेतन पर्ची डिकोडर (salary slip decoder) उसे आपके लिए पढ़ लेता है।",
    small="मानकर चला गया है कि यह पर्ची पूरे साल जैसी ही है, आपके डाले बोनस को छोड़कर। यह आपके अनुलाभ, दूसरी आय या पिछले नियोक्ता का वेतन नहीं जानता। " + SHORT,
    secs=[("यह क्या जाँचता है", [
        "भविष्य निधि (PF): आपका कर्मचारी PF मूल वेतन (DA समेत) का 12% होना चाहिए, या मूल वेतन वेतन सीमा से ऊपर हो तो सीमा का 12%। सीमा महीने का ₹15,000 थी और "
        "17 सितंबर 2026 से ₹25,000 है, इसलिए ₹25,000 से ऊपर के मूल वेतन पर न्यूनतम अब ₹3,000 है, पहले ₹1,800 था। सितंबर 2026 बँटा हुआ महीना है।",
        "पेशेवर कर: नीचे दिए राज्यों की आम रक़म से, और हर राज्य के लिए साल में ₹2,500 की सीमा से मिलाया जाता है।",
        "TDS: इस पर्ची से आपके साल के वेतन का अनुमान लगाया जाता है, आपकी चुनी व्यवस्था में छूट (rebate), मानक कटौती और उपकर (cess) के साथ कर निकाला जाता है, और एक "
        "महीने का हिस्सा पर्ची के TDS से मिलाया जाता है।",
        "HRA: पुरानी व्यवस्था में, क्या आपका TDS ऐसा दिखता है कि HRA का कर-मुक्त हिस्सा गिना गया है।",
        "नेट वेतन: कुल वेतन घटा PF, पेशेवर कर, TDS और दूसरी कटौतियाँ, नेट वेतन के बराबर होना चाहिए।"]),
          ("पेशेवर कर: हमने क्या जाँचा", [
        "महाराष्ट्र और कर्नाटक: महीने के ₹25,000 या ज़्यादा वेतन पर आम तौर पर ₹200 महीना (फ़रवरी में ₹300)।",
        "गुजरात: ₹12,000 या ज़्यादा पर ₹200। तेलंगाना और आंध्र प्रदेश: ₹20,000 से ज़्यादा पर ₹200।",
        "दिल्ली, हरियाणा, राजस्थान, उत्तर प्रदेश: कोई पेशेवर कर नहीं।",
        "ये कई पेरोल गाइडों में बताई गई ऊपरी स्लैब की आम रक़में हैं; असली फ़ैसला राज्य की अपनी अनुसूची करती है। पश्चिम बंगाल, तमिलनाडु, केरल और दूसरे राज्यों के "
        "स्लैब अलग हैं या वे छमाही वसूलते हैं, इसलिए उनके लिए सिर्फ़ सालाना सीमा जाँची जाती है। पेशेवर कर सिर्फ़ पुरानी व्यवस्था में आय से घटता है।"]),
          ("एक उदाहरण", [
        "मूल वेतन ₹50,000, HRA ₹20,000 और विशेष भत्ता ₹30,000 से महीने का कुल वेतन ₹1,00,000 बनता है। वेतन सीमा पर PF ₹25,000 का 12%, यानी ₹3,000 है (पूरे मूल "
        "वेतन का 12%, ₹6,000, भी ठीक माना जाता)। महाराष्ट्र का पेशेवर कर ₹200 है। ₹9,000 TDS के साथ नेट वेतन ₹1,00,000 − ₹3,000 − ₹200 − ₹9,000 = ₹87,800 है, और जोड़ सही बैठता है।",
        "साल के लिए, ₹12 लाख घटा ₹75,000 की मानक कटौती ₹11.25 लाख है, जो ₹12 लाख की छूट सीमा से कम है, इसलिए नई व्यवस्था में अनुमानित कर शून्य है और ₹9,000 का TDS "
        "“जाँचें” दिखता है: HR से पूछें कि क्या वह पुरानी व्यवस्था लगा रहा है या छूट नहीं गिनी।"]),
          ("इन ग़लतियों से बचें", [
        "सालाना आँकड़ा डालना: हर पंक्ति पर्ची वाले एक महीने की है, सालाना खानों को छोड़कर।",
        "एक बार की रक़म भूलना: इस महीने मिला बोनस उस महीने का TDS बदलता है; इसे दूसरे भत्तों में और साल के बोनस वाले खाने में भी डालें।",
        "हर निशान को ग़लती समझना: निशान का मतलब है पूछें। पेरोल वे बातें जानता है जो यह पन्ना नहीं जानता, जैसे अनुलाभ और दूसरे स्रोतों से आय।",
        "पुरानी सीमा लगाना: कैबिनेट ने 17 सितंबर 2026 से PF की वेतन सीमा ₹25,000 मंज़ूर की है; उस तारीख़ से वेतन के लिए यही लगाएँ, और अपना पेरोल इसे कैसे लागू करता है, "
        "यह नियोक्ता या EPFO से पूछें।"]),
          ("सवाल", [
        "क्या PF की वेतन सीमा सच में बढ़ी? हाँ। श्रम मंत्रालय ने 17 सितंबर 2026 से महीने का ₹25,000 वेतन सीमा अधिसूचित किया, ₹15,000 की जगह, जो 2014 से चल रही थी। "
        "यह उस वेतन की सीमा है जिस पर 12% योगदान ज़रूरी है; आप और नियोक्ता ज़्यादा पर सहमत हो सकते हैं।",
        "मेरा TDS इस पन्ने से अलग क्यों है? पेरोल आपकी घोषणाओं से चलता है: निवेश, किराया, पिछले नियोक्ता का वेतन। वह कर को बचे हुए महीनों में बाँटता है, सीधे बारहवें हिस्से में नहीं। फ़र्क़ HR को बताएँ।",
        "HR को क्या जमा करूँ? किराये का ब्योरा और रसीदें, निवेश और बीमा के सबूत और गृह ऋण का प्रमाणपत्र, Form 124 में, जिसने Form 12BB की जगह ली। छूट के लिए HRA कैलकुलेटर देखें।"])])

W = dict(zip(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], MONTHS_HI))
W.update({"new": "नई", "old": "पुरानी", " less": " कम", " more": " ज़्यादा", "below": "कम", "above": "ज़्यादा",
          "Tamil Nadu collects it twice a year, so a larger amount in some months can be right.":
              "तमिलनाडु इसे साल में दो बार वसूलता है, इसलिए कुछ महीनों में बड़ी रक़म ठीक हो सकती है।",
          "Kerala collects it twice a year, so a larger amount in some months can be right.":
              "केरल इसे साल में दो बार वसूलता है, इसलिए कुछ महीनों में बड़ी रक़म ठीक हो सकती है।",
          "Some states collect it in only some months, or a higher amount in February.":
              "कुछ राज्य इसे कुछ ही महीनों में वसूलते हैं, या फ़रवरी में ज़्यादा रक़म लेते हैं।"})

E = {
    # the form (tools/structure.py)
    "One month’s payslip": "एक महीने की वेतन पर्ची", "Payslip month": "पर्ची का महीना",
    "Basic pay (with DA)": "मूल वेतन (DA समेत)", "For the month": "महीने का", "Other allowances": "दूसरे भत्ते",
    "Conveyance, LTA, bonus paid this month and the like": "वाहन भत्ता, LTA, इस महीने मिला बोनस वग़ैरह",
    "Employee PF": "कर्मचारी PF", "Deducted this month": "इस महीने कटा", "Income tax deducted this month": "इस महीने कटा आयकर",
    "Loan, insurance, meal card and the like": "ऋण, बीमा, मील कार्ड वग़ैरह",
    "Net pay on the slip": "पर्ची पर नेट वेतन", "Optional: to check that the sum adds up": "वैकल्पिक: जोड़ सही बैठता है या नहीं, यह जाँचने के लिए",
    "Regime HR uses": "HR कौन सी व्यवस्था लगाता है", "For professional tax": "पेशेवर कर के लिए", "Not sure": "पक्का नहीं",
    "Rent you pay in a year": "साल में आप जितना किराया देते हैं", "Old regime: for the HRA check": "पुरानी व्यवस्था: HRA जाँच के लिए",
    "For the tax check": "कर जाँच के लिए", "Months of pay this tax year": "इस कर वर्ष में वेतन के महीने",
    "12 if you worked all year": "पूरे साल काम किया हो तो 12", "Bonus and other pay for the year": "साल का बोनस और दूसरा वेतन",
    "Beyond the monthly pay on this slip": "इस पर्ची के महीने के वेतन के अलावा", "Deductions you have told HR about": "HR को बताई गई कटौतियाँ",
    "For the year, besides your PF: 80C, 80D, home-loan interest. Old regime": "साल की, आपके PF के अलावा: 80C, 80D, गृह ऋण का ब्याज। पुरानी व्यवस्था",
    # results (static/t/struct-payslip.js)
    "Enter at least your basic pay and the other pay lines from one payslip.": "एक वेतन पर्ची से कम से कम अपना मूल वेतन और वेतन की दूसरी पंक्तियाँ डालें।",
    "OK": "ठीक", "Check": "जाँचें", "Flag": "गड़बड़", "Skipped": "छोड़ा",
    "Provident fund": "भविष्य निधि (PF)", "Tax deducted (TDS)": "कटा कर (TDS)", "HRA exemption": "HRA छूट",
    "Net pay adds up": "नेट वेतन का जोड़", "Basic pay share": "मूल वेतन का हिस्सा",
    "Nothing to do.": "कुछ करने की ज़रूरत नहीं।",
    "Ask HR how it worked out September’s PF.": "HR से पूछें कि सितंबर का PF कैसे निकाला।",
    "Ask HR whether you are covered by the PF scheme or have opted out. Most employees of firms with 20 or more staff are covered.":
        "HR से पूछें कि क्या आप PF योजना में शामिल हैं या बाहर हो चुके हैं। 20 या ज़्यादा कर्मचारियों वाली फ़र्मों के ज़्यादातर कर्मचारी इसमें आते हैं।",
    "Nothing to do. This is your choice with your employer; it raises your PF savings and lowers take-home.":
        "कुछ करने की ज़रूरत नहीं। यह आपका और नियोक्ता का फ़ैसला है; इससे आपकी PF बचत बढ़ती है और हाथ में आने वाला वेतन घटता है।",
    "Ask HR whether payroll has applied the new ceiling, and whether the difference will be made up.":
        "HR से पूछें कि क्या पेरोल ने नई सीमा लगाई है, और क्या फ़र्क़ की भरपाई होगी।",
    "Check what your payslip calls basic. PF is worked out on basic pay plus dearness allowance; ask HR for the PF wage.":
        "देखें कि आपकी पर्ची किसे मूल वेतन कहती है। PF मूल वेतन और महँगाई भत्ते पर निकलता है; HR से PF वेतन पूछें।",
    "Ask HR why. Money taken for a tax that does not apply in your state should be refunded.":
        "HR से वजह पूछें। आपके राज्य में न लगने वाले कर के लिए कटा पैसा लौटाया जाना चाहिए।",
    "Nothing to do. The total is at most ₹2,500 a year.": "कुछ करने की ज़रूरत नहीं। कुल रक़म साल में ज़्यादा से ज़्यादा ₹2,500 है।",
    "Ask HR which slab it used. States set the schedule, and rates have changed recently.":
        "HR से पूछें कि कौन सा स्लैब लगाया। अनुसूची राज्य तय करते हैं, और दरें हाल में बदली हैं।",
    "Ask HR to correct it.": "HR से इसे ठीक करने को कहें।",
    "Check the year’s total in your Form 130; it should not pass ₹2,500.": "अपने Form 130 में साल का कुल देखें; यह ₹2,500 से ऊपर नहीं जाना चाहिए।",
    "No professional tax is deducted.": "कोई पेशेवर कर नहीं कटा।",
    "Pick your state to check it against the state’s usual amount.": "राज्य की आम रक़म से मिलाने के लिए अपना राज्य चुनें।",
    "Nothing to do. Tell HR about any raise, bonus or new deduction so the rest of the year is adjusted.":
        "कुछ करने की ज़रूरत नहीं। कोई बढ़ोतरी, बोनस या नई कटौती हो तो HR को बताएँ, ताकि बाक़ी साल का हिसाब ठीक हो।",
    "Any extra deducted comes back as a refund when you file, but it is your money in the meantime.":
        "ज़्यादा कटा पैसा रिटर्न भरने पर रिफ़ंड बनकर लौटता है, लेकिन तब तक वह आपका ही पैसा रुका रहता है।",
    "In the new regime HRA is fully taxable, so no exemption is expected.": "नई व्यवस्था में HRA पूरा कर योग्य है, इसलिए कोई छूट अपेक्षित नहीं।",
    "No HRA on the slip, and the new regime gives no exemption anyway.": "पर्ची पर HRA नहीं है, और वैसे भी नई व्यवस्था में कोई छूट नहीं मिलती।",
    "Nothing to do. HRA saves tax only in the old regime.": "कुछ करने की ज़रूरत नहीं। HRA सिर्फ़ पुरानी व्यवस्था में कर बचाता है।",
    "Your payslip has no HRA. In the old regime rent can still come off under section 80GG, up to ₹60,000 a year, if you get no HRA at all.":
        "आपकी पर्ची पर HRA नहीं है। पुरानी व्यवस्था में, अगर आपको कोई HRA नहीं मिलता, तो किराया धारा 80GG में साल के ₹60,000 तक फिर भी घट सकता है।",
    "Claim 80GG in your return if you pay rent; it is not worked out here.": "किराया देते हों तो अपने रिटर्न में 80GG माँगें; यहाँ इसकी गणना नहीं होती।",
    "You get HRA but entered no rent, so none of it is tax-free in this check.": "आपको HRA मिलता है पर आपने किराया नहीं डाला, इसलिए इस जाँच में उसका कोई हिस्सा कर-मुक्त नहीं।",
    "If you pay rent, give HR your rent details in Form 124 with receipts, and your landlord’s PAN if rent is over ₹1 lakh a year.":
        "किराया देते हों तो HR को Form 124 में किराये का ब्योरा रसीदों के साथ दें, और किराया साल में ₹1 लाख से ज़्यादा हो तो मकान मालिक का PAN भी।",
    "Your rent is under 10% of your basic pay, so none of your HRA is tax-free.": "आपका किराया मूल वेतन के 10% से कम है, इसलिए आपके HRA का कोई हिस्सा कर-मुक्त नहीं।",
    "Nothing to claim; check your rent figure.": "माँगने को कुछ नहीं; अपना किराये का आँकड़ा जाँचें।",
    "Give HR your rent details in Form 124 with receipts, so it counts the exemption. If it is missed, claim it in your return.":
        "HR को Form 124 में किराये का ब्योरा रसीदों के साथ दें, ताकि वह छूट गिने। छूट जाए तो अपने रिटर्न में माँगें।",
    "Keep rent receipts and the landlord’s details ready for HR’s proof deadline.": "HR की सबूत जमा करने की अंतिम तारीख़ के लिए किराये की रसीदें और मकान मालिक का ब्योरा तैयार रखें।",
    "Check each deduction for a typing slip, such as a yearly figure in a monthly line, or an amount entered twice.":
        "हर कटौती में टाइपिंग की ग़लती देखें, जैसे महीने की पंक्ति में सालाना आँकड़ा, या दो बार डाली गई रक़म।",
    "Enter the net pay.": "नेट वेतन डालें।",
    "Look for a deduction you did not enter (a loan, an advance, insurance, a reimbursement), or ask HR for a breakdown.":
        "कोई ऐसी कटौती देखें जो आपने नहीं डाली (ऋण, अग्रिम, बीमा, प्रतिपूर्ति), या HR से पूरा ब्योरा माँगें।",
    "Ask HR how it counts wages. Lower basic means less PF and gratuity, but more take-home.":
        "HR से पूछें कि वह वेतन (wages) कैसे गिनता है। कम मूल वेतन का मतलब कम PF और ग्रेच्युटी, पर हाथ में ज़्यादा।",
    "Your payslip looks consistent with the rules for tax year 2026-27.": "आपकी वेतन पर्ची कर वर्ष 2026-27 के नियमों से मेल खाती दिखती है।",
    "Projected tax for the year": "साल का अनुमानित कर", "Net pay from the lines you entered": "आपकी डाली पंक्तियों से नेट वेतन",
    "Deductions more than gross pay by": "कटौतियाँ कुल वेतन से इतनी ज़्यादा",
    "Gross pay this month": "इस महीने का कुल वेतन", "Basic, HRA, special and other allowances": "मूल वेतन, HRA, विशेष और दूसरे भत्ते",
    "Projected pay for the year": "साल का अनुमानित वेतन", "Tax a month": "महीने का कर",
    "A guide from the lines you entered. Payroll also counts perks, other income and deductions it knows of, so a small gap is normal.":
        "यह आपकी डाली पंक्तियों से एक अंदाज़ा है। पेरोल अनुलाभ, दूसरी आय और अपनी जानकारी की कटौतियाँ भी गिनता है, इसलिए थोड़ा फ़र्क़ आम है।",
    "I checked my payslip: all checks pass.": "मैंने अपनी वेतन पर्ची जाँची: सारी जाँचें ठीक हैं।",
    "Check": "जाँचें", "Result": "नतीजा", "Finding": "क्या मिला", "What to do": "क्या करें",
}

P = [
    (r"^(" + SM[3:-1] + r") (\d{4})$", "$1 $2"),  # "Apr 2026" in the payslip month list
    (r"^<i>What to do:</i> (.+)$", "<i>क्या करें:</i> $1"),
    (r"^<em>(\d+) of (\d+)</em> checks need a look$", "<em>$2 में से $1</em> जाँचों पर ध्यान दें"),
    (r"^(\d+) of (\d+) checks need a look$", "$2 में से $1 जाँचों पर ध्यान दें"),
    (r"^<em>All (\d+)</em> checks pass$", "<em>सारी $1</em> जाँचें ठीक हैं"),
    (r"^All (\d+) checks pass$", "सारी $1 जाँचें ठीक हैं"),
    (r"^(\d+) flagged, (\d+) to check\. The list below says what to do about each\.$", "$1 गड़बड़, $2 जाँचने को। नीचे की सूची बताती है कि हर एक पर क्या करें।"),
    (r"^(\d+) to check\. The list below says what to do about each\.$", "$1 जाँचने को। नीचे की सूची बताती है कि हर एक पर क्या करें।"),
    (r"^I checked my payslip: (\d+) of (\d+) checks need a look\.$", "मैंने अपनी वेतन पर्ची जाँची: $2 में से $1 जाँचों पर ध्यान देना है।"),
    # provident fund
    (r"^Your PF of " + A + r" is in the range for September 2026, a split month: " + A + r" at the old ceiling of ₹15,000 to " + A
     + r" at the new ₹25,000, or up to " + A + r" on full basic\.$",
     "आपका $1 का PF सितंबर 2026 की सीमा में है, जो बँटा हुआ महीना है: ₹15,000 की पुरानी सीमा पर $2 से ₹25,000 की नई सीमा पर $3 तक, या पूरे मूल वेतन पर $4 तक।"),
    (r"^September 2026 is a split month: the PF wage ceiling rose from ₹15,000 to ₹25,000 on 17 September\. For your basic, PF of " + A + r" is outside " + A + r" to " + A + r"\.$",
     "सितंबर 2026 बँटा हुआ महीना है: PF की वेतन सीमा 17 सितंबर को ₹15,000 से बढ़कर ₹25,000 हुई। आपके मूल वेतन पर $1 का PF, $2 से $3 की सीमा से बाहर है।"),
    (r"^No PF is deducted\. 12% of your basic, or of the " + A + r" ceiling, would be " + A + r" a month\.$",
     "कोई PF नहीं कटा। आपके मूल वेतन का, या $1 की सीमा का 12%, महीने का $2 होता।"),
    (r"^Your PF of " + A + r" is 12% of your basic pay, which is also within the wage ceiling of " + A + r" a month\.$",
     "आपका $1 का PF आपके मूल वेतन का 12% है, जो महीने की $2 की वेतन सीमा के भीतर भी है।"),
    (r"^Your PF of " + A + r" is 12% of the wage ceiling \(" + A + r" a month\), the legal minimum for your basic\.$",
     "आपका $1 का PF वेतन सीमा (महीने का $2) का 12% है, जो आपके मूल वेतन के लिए क़ानूनी न्यूनतम है।"),
    (r"^Nothing to do\. Ask HR if you want PF on full basic instead \(" + A + r"\): your take-home falls and your PF savings rise\.$",
     "कुछ करने की ज़रूरत नहीं। अगर आप पूरे मूल वेतन पर PF ($1) चाहते हैं तो HR से कहें: हाथ में आने वाला वेतन घटेगा और PF बचत बढ़ेगी।"),
    (r"^Your PF of " + A + r" is 12% of your full basic pay, more than the minimum of " + A + r"\.$",
     "आपका $1 का PF आपके पूरे मूल वेतन का 12% है, न्यूनतम $2 से ज़्यादा।"),
    (r"^Your PF of " + A + r" is 12% of ₹15,000, the old wage ceiling\. Since 17 September 2026 the ceiling is ₹25,000, so 12% of it is " + A + r" for your basic\.$",
     "आपका $1 का PF ₹15,000 का 12% है, जो पुरानी वेतन सीमा है। 17 सितंबर 2026 से सीमा ₹25,000 है, इसलिए आपके मूल वेतन पर इसका 12%, $2 बनता है।"),
    (r"^Your PF of " + A + r" is neither 12% of basic \(" + A + r"\) nor 12% of the " + A + r" ceiling \(" + A + r"\)\.$",
     "आपका $1 का PF न मूल वेतन का 12% ($2) है, न $3 की सीमा का 12% ($4)।"),
    # professional tax
    (r"^(.+) does not charge professional tax, and none is deducted\.$", "$1 में पेशेवर कर नहीं लगता, और कोई नहीं कटा।"),
    (r"^(.+) does not charge professional tax, but " + A + r" is deducted\.$", "$1 में पेशेवर कर नहीं लगता, फिर भी $2 कटा है।"),
    (r"^(.+) has lower bands below ₹([\d,]+) a month, and your pay is under that\. You show " + A + r"\.$",
     "$1 में महीने के ₹$2 से नीचे के वेतन पर कम स्लैब हैं, और आपका वेतन उससे कम है। आपकी पर्ची पर $3 है।"),
    (r"^Compare it with (.+)’s professional tax schedule or ask HR\.$", "इसे $1 की पेशेवर कर अनुसूची से मिलाएँ या HR से पूछें।"),
    (r"^(.+) charges " + A + r" a month at your pay \(₹300 in February\), and that is what is deducted\.$",
     "$1 आपके वेतन पर महीने का $2 लेता है (फ़रवरी में ₹300), और इतना ही कटा है।"),
    (r"^(.+) charges " + A + r" a month at your pay, and that is what is deducted\.$", "$1 आपके वेतन पर महीने का $2 लेता है, और इतना ही कटा है।"),
    (r"^(.+) usually charges " + A + r" a month at your pay, but your payslip shows " + A + r"\.$",
     "$1 आम तौर पर आपके वेतन पर महीने का $2 लेता है, लेकिन आपकी पर्ची पर $3 है।"),
    (r"^" + A + r" in a month is more than the ₹2,500 a year that is the most a state can charge\.$",
     "महीने में $1, साल के उस ₹2,500 से ज़्यादा है जो कोई राज्य ज़्यादा से ज़्यादा ले सकता है।"),
    (r"^" + A + r" every month would come to " + A + r" a year, over the ₹2,500 limit\. (.+)$",
     "हर महीने $1 साल में $2 बनेगा, ₹2,500 की सीमा से ऊपर। $3"),
    (r"^" + A + r" is deducted, within the ₹2,500 a year limit\.$", "$1 कटा है, साल की ₹2,500 की सीमा के भीतर।"),
    # TDS
    (r"^Your TDS of " + A + r" is close to " + A + r" a month, your projected tax of " + A + r" for the year over ([\d.]+) months in the (new|old) regime\.$",
     "आपका $1 का TDS महीने के $2 के क़रीब है, जो $5 व्यवस्था में साल के आपके $3 के अनुमानित कर को $4 महीनों में बाँटकर बनता है।"),
    # HRA
    (r"^Your TDS of " + A + r" matches a calculation with no HRA exemption \(" + A + r"\)\. With your rent about " + A + r" a year of HRA should be tax-free, which gives " + A + r"\.$",
     "आपका $1 का TDS बिना HRA छूट वाली गणना ($2) से मेल खाता है। आपके किराये पर साल में लगभग $3 HRA कर-मुक्त होना चाहिए, जिससे $4 बनता है।"),
    (r"^About " + A + r" of your HRA is tax-free in a year, the least of your HRA, rent less 10% of basic, and (\d+%) of basic\. Your TDS is consistent with it being applied\.$",
     "साल में आपके HRA का लगभग $1 कर-मुक्त है: आपका HRA, किराया घटा मूल वेतन का 10%, और मूल वेतन का $2, इनमें से सबसे कम। आपका TDS इसके लागू होने से मेल खाता है।"),
    # net pay and basic share
    (r"^The deductions you entered \(PF, professional tax, TDS and other deductions, " + A + r"\) are more than the gross pay of " + A + r", by " + A + r"\. A payslip cannot take more than it pays\.$",
     "आपकी डाली कटौतियाँ (PF, पेशेवर कर, TDS और दूसरी कटौतियाँ, $1) $2 के कुल वेतन से $3 ज़्यादा हैं। कोई पर्ची जितना देती है उससे ज़्यादा नहीं काट सकती।"),
    (r"^Add the net pay from your payslip to check the sum\. The lines you entered give " + A + r"\.$",
     "जोड़ जाँचने के लिए अपनी पर्ची का नेट वेतन डालें। आपकी डाली पंक्तियों से $1 बनता है।"),
    (r"^Gross " + A + r" less PF, professional tax, TDS and other deductions of " + A + r" is " + A + r", as on your slip\.$",
     "कुल $1 घटा PF, पेशेवर कर, TDS और दूसरी कटौतियाँ $2 = $3, जैसा आपकी पर्ची पर है।"),
    (r"^The lines give " + A + r" but the slip shows " + A + r", a difference of " + A + r"( less| more)\.$",
     "पंक्तियों से $1 बनता है पर पर्ची पर $2 है, यानी $3$4।"),
    (r"^Basic pay is (\d+%) of your gross pay\. The labour codes expect wages \(basic and DA\) to be at least half of total pay, and PF and gratuity are worked out on wages\.$",
     "मूल वेतन आपके कुल वेतन का $1 है। श्रम संहिताएँ (labour codes) उम्मीद करती हैं कि वेतन (मूल और DA) कुल वेतन का कम से कम आधा हो, और PF व ग्रेच्युटी इसी वेतन पर निकलते हैं।"),
    (r"^Basic pay is (\d+%) of your gross pay, at least the half the labour codes expect\.$",
     "मूल वेतन आपके कुल वेतन का $1 है, यानी कम से कम उतना आधा जितना श्रम संहिताएँ (labour codes) चाहती हैं।"),
    # working
    (r"^This month’s gross times (\d+) months, plus bonus and extras$", "इस महीने का कुल वेतन × $1 महीने, और बोनस व अतिरिक्त"),
    (r"^Total tax divided by (\d+)$", "कुल कर ÷ $1"),
    (r"^Tax: (.+)$", "कर: $1"),
    (r"^Tax a month, (new|old) regime$", "महीने का कर, $1 व्यवस्था"),
]

# The rows that need two templates (the optional parts change the sentence), as separate entries.
_CLOSE = " यह $1 व्यवस्था के कर ($2) के क़रीब है, इसलिए हो सकता है HR वही व्यवस्था लगा रहा हो।"
_rx_tds = r"^Your TDS of " + A + r" is (below|above) " + A + r" a month, the " + A + r" of projected yearly tax spread over (\d+) months\."
_rx_nil = r"^On this slip your projected tax for the year is nil in the (new|old) regime, so no TDS is expected, but " + A + r" is deducted\."
_rx_close = r" (?:It|That) is close to what the (new|old) regime gives \(" + A + r"\), so HR may be using that regime\.$"
_LOW = "अगर TDS इतना ही कम रहा तो रिटर्न भरते समय आपको कर भरना पड़ सकता है, और वह $1 या ज़्यादा हो तो ब्याज भी। HR से ज़्यादा कटौती को कहें, या अग्रिम कर (advance tax) भरें।"
_WANT = "HR को बताएँ कि आप कौन सी व्यवस्था चाहते हैं, ताकि TDS उसी हिसाब से कटे। "
_REF = "ज़्यादा कटा पैसा रिटर्न भरने पर रिफ़ंड बनकर लौटता है, लेकिन तब तक वह आपका ही पैसा रुका रहता है।"
_PROOF = "अपने निवेश, किराये और ऋण के सबूत Form 124 में जमा करें"
P += [
    (_rx_tds + r" (?:It|That) is close to what the (new|old) regime gives \(" + A + r"\), so HR may be using that regime\.$",
     "आपका $1 का TDS महीने के $3 से $2 है, जो साल के $4 के अनुमानित कर को $5 महीनों में बाँटकर बनता है।" + _CLOSE.replace("$1", "$6").replace("$2", "$7")),
    (_rx_tds + r"$", "आपका $1 का TDS महीने के $3 से $2 है, जो साल के $4 के अनुमानित कर को $5 महीनों में बाँटकर बनता है।"),
    (_rx_nil + _rx_close, "इस पर्ची पर $1 व्यवस्था में साल का आपका अनुमानित कर शून्य है, इसलिए कोई TDS अपेक्षित नहीं, फिर भी $2 कटा है।" + _CLOSE.replace("$1", "$3").replace("$2", "$4")),
    (_rx_nil + r"$", "इस पर्ची पर $1 व्यवस्था में साल का आपका अनुमानित कर शून्य है, इसलिए कोई TDS अपेक्षित नहीं, फिर भी $2 कटा है।"),
    (r"^Tell HR which regime you want so TDS follows it\. If TDS stays this low you may owe tax when you file, with interest if it is " + A + r" or more\. Ask HR for a larger deduction, or pay advance tax\.$",
     _WANT + _LOW),
    (r"^If TDS stays this low you may owe tax when you file, with interest if it is " + A + r" or more\. Ask HR for a larger deduction, or pay advance tax\.$", _LOW),
    (r"^Tell HR which regime you want and ask whether the rebate has been counted\. Submit your investment, rent and loan proofs in Form 124\. Any extra deducted comes back as a refund when you file, but it is your money in the meantime\.$",
     "HR को बताएँ कि आप कौन सी व्यवस्था चाहते हैं, और पूछें कि क्या छूट (rebate) गिनी गई है। " + _PROOF + "। " + _REF),
    (r"^Tell HR which regime you want and ask whether the rebate has been counted\. Any extra deducted comes back as a refund when you file, but it is your money in the meantime\.$",
     "HR को बताएँ कि आप कौन सी व्यवस्था चाहते हैं, और पूछें कि क्या छूट (rebate) गिनी गई है। " + _REF),
    (r"^Tell HR which regime you want\. Submit your investment, rent and loan proofs in Form 124 so HR counts them\. Any extra deducted comes back as a refund when you file, but it is your money in the meantime\.$",
     "HR को बताएँ कि आप कौन सी व्यवस्था चाहते हैं। " + _PROOF + ", ताकि HR उन्हें गिने। " + _REF),
    (r"^Tell HR which regime you want\. Any extra deducted comes back as a refund when you file, but it is your money in the meantime\.$",
     "HR को बताएँ कि आप कौन सी व्यवस्था चाहते हैं। " + _REF),
    (r"^Submit your investment, rent and loan proofs in Form 124 so HR counts them\. Any extra deducted comes back as a refund when you file, but it is your money in the meantime\.$",
     _PROOF + ", ताकि HR उन्हें गिने। " + _REF),
]
