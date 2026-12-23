"""Hindi page hi/salary-structure-optimiser/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/structure.py (the form), static/t/struct-optimiser.js with t/struct-common.js.
Figures in PAGE are the English page's, as worked there (they come from the same rules)."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="वेतन ढाँचा ऑप्टिमाइज़र",
    title=f"वेतन ढाँचा ऑप्टिमाइज़र हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="अपने CTC से HR से माँगने लायक़ वेतन ढाँचा बनाएँ: मूल वेतन, HRA, नियोक्ता का NPS, मील कार्ड और बाक़ी, कर पहले और बाद में।",
    blurb="आपके CTC से HR से माँगने लायक़ वेतन ढाँचा: मूल वेतन, HRA, नियोक्ता का NPS, मील कार्ड और बाक़ी, कर पहले और बाद में।",
    h1="वेतन ढाँचा ऑप्टिमाइज़र",
    lede="अपना CTC और कुछ बातें डालें। आपको HR के सामने रखने लायक़ लाइन-दर-लाइन वेतन ढाँचा मिलेगा, दोनों व्यवस्थाओं में इसके साथ "
         "और इसके बिना आपका कर, और हर महीने हाथ में आने वाला वेतन।",
    small="मान लिया गया है कि आप 60 से कम उम्र के निजी क्षेत्र के कर्मचारी हैं, निवासी हैं, वेतन ही आपकी अकेली आय है, और आम ढाँचे में "
          "कोई वाउचर, NPS या प्रतिपूर्ति नहीं है। पूरा साल आज के नियमों पर गिना गया है। " + SHORT,
    secs=[("यह वेतन सिम्युलेटर से कैसे अलग है", [
        "वेतन सिम्युलेटर आपके मौजूदा वेतन से कर में सबसे ज़्यादा कितनी कमी हो सकती है, क़दम-दर-क़दम दिखाता है, और उसमें वे चीज़ें भी हैं "
        "जिनका पैसा आप ख़ुद देते हैं, जैसे 80C निवेश और स्वास्थ्य बीमा।",
        "यह पन्ना ज़्यादा व्यावहारिक है: यह रुपयों में, पंक्ति-दर-पंक्ति, वेतन ढाँचा लिखता है, ताकि नौकरी के ऑफ़र पर बात करते समय या साल की "
        "शुरुआत में आप HR से यही माँग सकें। यह सिर्फ़ वेतन को एक रूप से दूसरे रूप में ले जाता है; आपकी जेब से पैसा नहीं माँगता।"]),
          ("ढाँचा कैसे बनता है", [
        "पहले वह तय होता है जो नियोक्ता तय करता है: मूल वेतन CTC के आपके डाले हिस्से पर, और नियोक्ता का PF मूल वेतन का 12%, या "
        "₹25,000 महीने की वेतन सीमा का, जो कम हो। CTC के अंदर की ग्रेच्युटी और बीमा अलग रखे जाते हैं।",
        "फिर एक-एक करके कर-मुक्त हिस्से जुड़ते हैं: HRA (पुरानी व्यवस्था), मील कार्ड, फ़ोन और इंटरनेट बिल, गिफ़्ट वाउचर, किताबें, LTA "
        "और कार लीज़। नियोक्ता का NPS आख़िर में, क्योंकि उसका पैसा 60 की उम्र तक बंद रहता है।",
        "कोई पंक्ति तभी रखी जाती है जब वह कर घटाए। कर पहले से शून्य हो, या पंक्ति कर बढ़ाए, तो वह छोड़ दी जाती है और कारण दिखाया जाता है।",
        "नियोक्ता का NPS उतना ही रखा जाता है जितने से पूरी बचत मिल जाए: नई व्यवस्था में मूल वेतन के 14% तक, पुरानी में 10% तक, और "
        "नियोक्ता के PF, NPS और सुपरएनुएशन की मिलाकर ₹7.5 लाख सालाना सीमा के भीतर। बॉक्स पर टिक करें तो पूरी सीमा इस्तेमाल होगी।",
        "बचा हुआ CTC विशेष भत्ते में जाता है, जो पूरा कर योग्य है।"]),
          ("ध्यान रखने वाली बातें", [
        "NPS को ख़र्च का पैसा न समझें: इससे कर बचता है, पर हाथ में आने वाला वेतन उतना घटता है। कैलकुलेटर दोनों आँकड़े दिखाता है।",
        "मील कार्ड और प्रतिपूर्ति तभी काम की हैं जब आप वह पैसा वैसे भी ख़र्च करते। बिना दावे वाले बिल खोया हुआ वेतन हैं।",
        "नई व्यवस्था में HRA पूरा कर योग्य है, इसलिए वहाँ इससे कुछ नहीं बचता।",
        "नियोक्ता का PF, NPS और सुपरएनुएशन मिलाकर साल में ₹7.5 लाख से ऊपर हो तो ज़्यादा हिस्सा अनुलाभ (perk) की तरह कर योग्य है।",
        "आपका नियोक्ता इनमें से कौन-से विकल्प देता है, यह उसकी नीति पर है। HR से पूछें।"])])

W = {
    "new regime": "नई व्यवस्था", "old regime": "पुरानी व्यवस्था",
    "NPS and the car": "NPS और कार", "your NPS account": "आपके NPS खाते", "the car lease": "कार लीज़",
    "The most allowed": "सबसे ज़्यादा जितना मिलता है", "The least that gives the full saving": "सबसे कम जितने से पूरी बचत मिले",
}

E = {
    # salary-structure-optimiser: the form (tools/structure.py)
    "Cost to company (CTC) a year": "साल का कॉस्ट टू कंपनी (CTC)",
    "The yearly total on your offer letter, employer PF included": "आपके ऑफ़र लेटर का साल का कुल, नियोक्ता के PF समेत",
    "Build the structure for": "ढाँचा किसके लिए बनाएँ",
    "Both are worked out; this one is shown in full": "दोनों निकाले जाते हैं; यह वाला पूरा दिखाया जाता है",
    "Rent you pay in a year": "साल में आप कितना किराया देते हैं",
    "Monthly rent times 12. Only the old regime uses it": "महीने का किराया × 12। सिर्फ़ पुरानी व्यवस्था में काम आता है",
    "What you would really use": "आप असल में क्या इस्तेमाल करेंगे",
    "Each of these moves pay you would spend anyway into a tax-free form. Leave out what you won’t use.":
        "इनमें से हर एक उस वेतन को, जो आप वैसे भी ख़र्च करते, कर-मुक्त रूप में ले जाता है। जो इस्तेमाल नहीं करेंगे, उसे छोड़ दें।",
    "Meals a month on a meal card": "मील कार्ड से महीने में कितने भोजन",
    "Working days you would eat from it, up to 31. ₹200 a meal is tax-free": "जितने कार्य-दिवस आप इससे खाएँगे, 31 तक। ₹200 प्रति भोजन कर-मुक्त है",
    "Phone and internet bills a month": "महीने के फ़ोन और इंटरनेट बिल",
    "Repaid by your employer against bills": "नियोक्ता बिलों के बदले लौटाता है",
    "Books and periodicals a year": "साल की किताबें और पत्रिकाएँ",
    "Repaid against bills, if your employer allows it": "बिलों के बदले लौटाई जाती हैं, अगर नियोक्ता अनुमति दे",
    "Fares for a family trip in India": "भारत में परिवार की यात्रा का किराया",
    "Old regime only: one trip this year, with tickets": "सिर्फ़ पुरानी व्यवस्था: इस साल एक यात्रा, टिकटों के साथ",
    "Car lease rental a month": "महीने का कार लीज़ किराया",
    "If your employer leases cars out of CTC": "अगर नियोक्ता CTC में से कार लीज़ पर देता है",
    "Car engine": "कार का इंजन", "Up to 1.6 litres": "1.6 लीटर तक", "Bigger": "उससे बड़ा",
    "Employer also pays a driver": "नियोक्ता ड्राइवर का ख़र्च भी देता है",
    "Your PF, basic pay and deductions": "आपका PF, मूल वेतन और कटौतियाँ",
    "Lowest basic your employer will accept": "नियोक्ता जितना कम से कम मूल वेतन मानेगा",
    "As a percentage of CTC. Most use 40% to 50%; the labour codes push towards half": "CTC के प्रतिशत में। ज़्यादातर 40% से 50% रखते हैं; श्रम संहिताएँ आधे की ओर ले जाती हैं",
    "Employer PF is worked out on": "नियोक्ता का PF किस पर निकलता है",
    "Ceiling: 12% of ₹25,000 a month at most": "सीमा: ज़्यादा से ज़्यादा ₹25,000 महीने का 12%",
    "The wage ceiling": "वेतन सीमा", "Full basic": "पूरा मूल वेतन",
    "Gratuity, insurance and other employer costs a year": "साल की ग्रेच्युटी, बीमा और नियोक्ता के दूसरे ख़र्च",
    "Inside your CTC but never paid to you": "आपके CTC में शामिल, पर आपको कभी नहीं मिलते",
    "Your basic pay now, a year": "अभी आपका मूल वेतन, साल का",
    "Blank: the same as the new basic. Used for the “usual” column": "ख़ाली: नए मूल वेतन जितना। “आम” कॉलम के लिए",
    "Your HRA now, a year": "अभी आपका HRA, साल का",
    "Blank: 50% of basic in a big city, 40% elsewhere": "ख़ाली: बड़े शहर में मूल वेतन का 50%, बाक़ी जगह 40%",
    "Comes off in the old regime only": "सिर्फ़ पुरानी व्यवस्था में घटता है",
    "80C investments besides your own EPF": "आपके अपने EPF के अलावा 80C निवेश",
    "PPF, ELSS, life insurance, home-loan principal. Old regime; 80C is now section 123": "PPF, ELSS, जीवन बीमा, होम लोन का मूलधन। पुरानी व्यवस्था; 80C अब धारा 123 है",
    "80D health insurance, home-loan interest, your own NPS (now sections 126, 22 and 124)": "80D स्वास्थ्य बीमा, होम लोन का ब्याज, आपका अपना NPS (अब धारा 126, 22 और 124)",
    "Use the full employer NPS limit": "नियोक्ता के NPS की पूरी सीमा इस्तेमाल करें",
    "Even where more NPS saves no further tax": "भले ही ज़्यादा NPS से और कर न बचे",
    "Employer NPS contribution": "नियोक्ता का NPS योगदान",
    # the result (static/t/struct-optimiser.js)
    "Nothing left in your pay to move": "आपके वेतन में ले जाने को कुछ नहीं बचा",
    "Your tax is already nil": "आपका कर पहले से शून्य है", "It saves no tax here": "यहाँ इससे कोई कर नहीं बचता",
    "Meal cards": "मील कार्ड", "Phone and internet bills": "फ़ोन और इंटरनेट बिल", "Repaid against bills": "बिलों के बदले लौटाया",
    "Gift vouchers": "गिफ़्ट वाउचर", "Under ₹15,000 for the year, in vouchers or goods, not cash": "साल में ₹15,000 से कम, वाउचर या सामान में, नक़द नहीं",
    "Books and periodicals": "किताबें और पत्रिकाएँ",
    "Repaid against bills. Check that your employer treats this as tax-free": "बिलों के बदले लौटाया। पक्का करें कि नियोक्ता इसे कर-मुक्त मानता है",
    "Leave travel allowance": "छुट्टी यात्रा भत्ता (LTA)", "For a trip in India this year, with tickets": "इस साल भारत में एक यात्रा के लिए, टिकटों के साथ",
    "Car lease": "कार लीज़", "Employer NPS": "नियोक्ता का NPS",
    "Basic pay": "मूल वेतन", "same as usual": "आम जैसा", "none": "कुछ नहीं",
    "No rent, so no HRA exemption": "किराया नहीं, इसलिए HRA छूट नहीं",
    "HRA is fully taxed in the new regime, so it earns nothing; keep it inside the special allowance": "नई व्यवस्था में HRA पूरा कर योग्य है, इसलिए इससे कुछ नहीं बचता; इसे विशेष भत्ते में रखें",
    "Employer PF": "नियोक्ता का PF", "12% of basic": "मूल वेतन का 12%",
    "12% of the ₹25,000 monthly wage ceiling, or of basic if lower": "₹25,000 की मासिक वेतन सीमा का 12%, या मूल वेतन का, जो कम हो",
    "Left out": "छोड़ा गया", "Special allowance": "विशेष भत्ता", "What is left: fully taxable": "जो बचा: पूरा कर योग्य",
    "Enter your CTC, the yearly total on your offer letter.": "अपना CTC डालें, यानी ऑफ़र लेटर का साल का कुल।",
    "Basic pay must be between 1% and 100% of CTC. Most employers use 40% to 50%.": "मूल वेतन CTC के 1% से 100% के बीच होना चाहिए। ज़्यादातर नियोक्ता 40% से 50% रखते हैं।",
    "The other employer costs you entered are as big as your CTC. Check that figure.": "आपके डाले नियोक्ता के दूसरे ख़र्च आपके CTC जितने बड़े हैं। वह आँकड़ा जाँचें।",
    "Basic pay and employer PF are already more than your CTC. Lower the basic share.": "मूल वेतन और नियोक्ता का PF पहले ही आपके CTC से ज़्यादा हैं। मूल वेतन का हिस्सा घटाएँ।",
    "New regime, tax a year": "नई व्यवस्था, साल का कर", "Old regime, tax a year": "पुरानी व्यवस्था, साल का कर",
    "Usual structure": "आम ढाँचा", "Saved": "बचत", "Take-home a month": "महीने का हाथ में वेतन",
    "Both regimes leave you the same take-home with these structures.": "इन ढाँचों के साथ दोनों व्यवस्थाओं में हाथ में बराबर वेतन आता है।",
    "Component": "हिस्सा", "Ask HR for": "HR से माँगें", "A month": "महीने का", "Tax it saves": "इससे बचा कर",
    "Total (your CTC)": "कुल (आपका CTC)",
    "Gratuity, insurance and other employer costs": "ग्रेच्युटी, बीमा और नियोक्ता के दूसरे ख़र्च",
    "Take-home a month, usual structure": "महीने का हाथ में वेतन, आम ढाँचा", "Take-home a month, this structure": "महीने का हाथ में वेतन, यह ढाँचा",
    "Goes to PF and NPS each month": "हर महीने PF और NPS में जाता है",
    "Tax a year, usual structure": "साल का कर, आम ढाँचा", "Tax a year, this structure": "साल का कर, यह ढाँचा",
    "Your CTC": "आपका CTC", "The yearly total on your offer letter": "आपके ऑफ़र लेटर का साल का कुल",
    "Less employer costs that never reach you": "घटाएँ: नियोक्ता के ख़र्च जो आप तक कभी नहीं पहुँचते",
    "Gratuity, insurance and the like": "ग्रेच्युटी, बीमा वग़ैरह", "Less employer PF": "घटाएँ: नियोक्ता का PF",
    "12% of basic or of the ₹25,000 monthly wage ceiling, whichever is less": "मूल वेतन का या ₹25,000 की मासिक वेतन सीमा का 12%, जो कम हो",
    "What is left of your CTC after the rows above": "ऊपर की पंक्तियों के बाद आपके CTC में जो बचा",
    "Take-home a year": "साल का हाथ में वेतन",
    "CTC less employer-only costs, your PF, professional tax and tax": "CTC में से नियोक्ता के ख़र्च, आपका PF, प्रोफ़ेशनल टैक्स और कर घटाकर",
    "Professional tax is at most ₹2,500 a year, so we counted ₹2,500.": "प्रोफ़ेशनल टैक्स साल में ज़्यादा से ज़्यादा ₹2,500 है, इसलिए ₹2,500 गिना गया।",
    "Your employer’s PF and NPS together pass ₹7.5 lakh, so the excess is taxed as a perk.": "नियोक्ता का PF और NPS मिलाकर ₹7.5 लाख से ऊपर है, इसलिए ज़्यादा हिस्सा अनुलाभ (perk) की तरह कर योग्य है।",
    "The new regime gives no exemption for HRA or LTA. Your rent only counts in the old regime.": "नई व्यवस्था में HRA या LTA की कोई छूट नहीं। आपका किराया सिर्फ़ पुरानी व्यवस्था में गिना जाता है।",
    "You entered no rent, so no HRA exemption is planned. Without HRA, rent can come off under section 80GG, up to ₹60,000 a year, in the old regime.":
        "आपने किराया नहीं डाला, इसलिए HRA छूट नहीं जोड़ी गई। HRA न हो तो पुरानी व्यवस्था में धारा 80GG के तहत साल में ₹60,000 तक किराया घट सकता है।",
    "More would not lower your tax further, so the rest stays in your pay. Tick the box to use the full limit anyway.":
        "इससे ज़्यादा से आपका कर और नहीं घटेगा, इसलिए बाक़ी आपके वेतन में रहता है। फिर भी पूरी सीमा इस्तेमाल करनी हो तो बॉक्स पर टिक करें।",
    "Component,Usual structure a year,Ask HR for a year,A month,Tax it saves": "हिस्सा,आम ढाँचा साल का,HR से साल का माँगें,महीने का,इससे बचा कर",
    "Table (scrollable)": "तालिका (स्क्रॉल करें)",
    "Your in-hand salary": "आपका हाथ में वेतन", "Not paid to you and not taxed": "आपको नहीं मिलता और कर योग्य नहीं",
    "Your tax is already nil.": "आपका कर पहले से शून्य है।", "Nothing left in your pay to move.": "आपके वेतन में ले जाने को कुछ नहीं बचा।",
    "It saves no tax here.": "यहाँ इससे कोई कर नहीं बचता।",
    "Total income": "कुल आय", "Tax at slab rates": "स्लैब दरों पर कर", "Total tax": "कुल कर", "Rebate": "छूट (rebate)",
}

P = [
    (r"^Tax: ((?:Salary|Standard deduction|Deductions|Income taxed at slab rates|Total income|Tax at slab rates|Health and education cess|Total tax|Rebate|Marginal relief|Surcharge).*)$", "कर: $1"),
    (r"^Enough to cover the tax-free part, " + A + r"\. More HRA than this is taxed like any allowance\.$",
     "कर-मुक्त हिस्से, $1, को ढकने लायक़। इससे ज़्यादा HRA पर किसी भी भत्ते की तरह कर लगता है।"),
    (r"^(\d+) meals a month at ₹200, the tax-free limit per meal$", "महीने में $1 भोजन, ₹200 प्रति भोजन की कर-मुक्त सीमा पर"),
    (r"^You are taxed on " + A + r" a year, not on the lease$", "आप पर साल के $1 पर कर लगता है, लीज़ पर नहीं"),
    (r"^(The most allowed|The least that gives the full saving): (\d+)% of basic is " + A + r", held down by the ₹7\.5 lakh limit on employer PF and NPS\. Locked until 60$",
     "$1: मूल वेतन का $2% यानी $3, नियोक्ता के PF और NPS की ₹7.5 लाख सीमा से सीमित। 60 की उम्र तक बंद"),
    (r"^(The most allowed|The least that gives the full saving): (\d+)% of basic is " + A + r"\. Locked until 60$",
     "$1: मूल वेतन का $2% यानी $3। 60 की उम्र तक बंद"),
    (r"^At least (\d+(?:\.\d+)?)% of CTC as you set$", "कम से कम CTC का $1%, जैसा आपने रखा"),
    (r"^(\d+(?:\.\d+)?)% of CTC$", "CTC का $1%"),
    (r"^Your tax is already <em>nil</em> in the (new regime|old regime)$", "$1 में आपका कर पहले से <em>शून्य</em> है"),
    (r"^Your tax is already nil in the (new regime|old regime)$", "$1 में आपका कर पहले से शून्य है"),
    (r"^At this pay the rebate leaves nothing to save, so a plain structure does as well as any\. Take-home is " + A + r" a month\.$",
     "इस वेतन पर छूट (rebate) के बाद बचाने को कुछ नहीं, इसलिए सादा ढाँचा भी उतना ही अच्छा है। हाथ में महीने का " + "$1 आता है।"),
    (r"^This structure cuts your tax by <em>" + A + r"</em> a year$", "यह ढाँचा आपका कर साल में <em>$1</em> घटाता है"),
    (r"^This structure cuts your tax by " + A + r" a year$", "यह ढाँचा आपका कर साल में $1 घटाता है"),
    (r"^Tax in the (new regime|old regime) falls from " + A + r" to " + A + r"\. Take-home is " + A + r" a month, against " + A + r" with the usual structure; " + A + r" a month of the difference goes into (.+) rather than your account\.$",
     "$1 में कर $2 से घटकर $3 हो जाता है। हाथ में महीने का $4 आता है, आम ढाँचे में $5 के मुक़ाबले; फ़र्क़ में से महीने का $6 आपके खाते की जगह $7 में जाता है।"),
    (r"^Tax in the (new regime|old regime) falls from " + A + r" to " + A + r"\. Take-home is " + A + r" a month, against " + A + r" with the usual structure\.$",
     "$1 में कर $2 से घटकर $3 हो जाता है। हाथ में महीने का $4 आता है, आम ढाँचे में $5 के मुक़ाबले।"),
    (r"^No structure change cuts your tax in the <em>(new regime|old regime)</em>$", "ढाँचे का कोई बदलाव <em>$1</em> में आपका कर नहीं घटाता"),
    (r"^No structure change cuts your tax in the (new regime|old regime)$", "ढाँचे का कोई बदलाव $1 में आपका कर नहीं घटाता"),
    (r"^Your tax stays at " + A + r" a year\. Take-home is " + A + r" a month\.$", "आपका कर साल में $1 ही रहता है। हाथ में महीने का $2 आता है।"),
    (r"^The (old|new) regime leaves you " + A + r" a month more$", "$1 व्यवस्था में आपके हाथ में महीने का $2 ज़्यादा आता है"),
    (r"^ ?with the structure built for it, but you have not entered rent or 80C investments, which the old regime needs\. Switch the regime above to see it\.$",
     " उसके लिए बने ढाँचे के साथ, पर आपने किराया या 80C निवेश नहीं डाले, जो पुरानी व्यवस्था को चाहिए। देखने के लिए ऊपर व्यवस्था बदलें।"),
    (r"^ ?with the structure built for it\. Switch the regime above to see it\.$", " उसके लिए बने ढाँचे के साथ। देखने के लिए ऊपर व्यवस्था बदलें।"),
    (r"^ ?with the structure built for it\.$", " उसके लिए बने ढाँचे के साथ।"),
    (r"^(HRA|Meal cards|Phone and internet bills|Gift vouchers|Books and periodicals|Leave travel allowance|Car lease|Employer NPS) left out\.$", "$1 छोड़ा गया।"),
    (r"^Employer NPS is set at " + A + r"\.$", "नियोक्ता का NPS $1 रखा गया है।"),
    (r"^Asking HR for a tax-efficient pay structure could cut my tax by " + A + r" a year in the (new regime|old regime)\.$",
     "HR से कर बचाने वाला वेतन ढाँचा माँगकर मैं $2 में अपना कर साल में $1 घटा सकता हूँ।"),
]
