"""Hindi page hi/company-car-perquisite-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator
writes. Sources of the English: tools/allowances.py (the form), static/t/allow-car.js with t/allow-common.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, Q

Y = C.TAX_YEAR

PAGE = dict(
    name="कंपनी कार अनुलाभ (perquisite) कैलकुलेटर",
    title=f"कंपनी कार अनुलाभ कैलकुलेटर: 2026 के नियम, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="नियोक्ता से मिली कार का 2026 के नियमों में कर योग्य मूल्य, उस पर कितना कर लगता है, और कार लीज़ बनाम वेतन की तुलना देखें।",
    blurb="नियोक्ता की कार का 2026 के नियमों में कर योग्य मूल्य, उस पर कर, और कार लीज़ बनाम वेतन।",
    h1="कंपनी कार अनुलाभ (perquisite) कैलकुलेटर",
    lede="नियोक्ता से मिली कार पर कर एक तय मूल्य पर लगता है, कार की असली लागत पर नहीं। अप्रैल 2026 से यह महीने का ₹5,000 या ₹7,000 है, और "
         "ड्राइवर के लिए ₹3,000 और। देखें कि कार आपकी आय में कितना जोड़ती है, उस पर कितना कर लगता है, और वही पैसा वेतन में लेने से तुलना कैसी है।",
    small="मानकर चला गया है कि एक कार है, आप निवासी हैं, और आपका नकद वेतन ₹4 लाख से ज़्यादा है जब तक आप कम न डालें। " + SHORT,
    secs=[(f"{Y} के मूल्य", [
        "काम और निजी, दोनों के लिए इस्तेमाल होने वाली कार, नियोक्ता चलाने का ख़र्च देता है: 1.6 लीटर तक या इलेक्ट्रिक पर महीने का ₹5,000, 1.6 लीटर से ऊपर पर ₹7,000।",
        "निजी इस्तेमाल का ख़र्च आप देते हैं: 1.6 लीटर तक पर महीने का ₹2,000, उससे ऊपर पर ₹3,000।",
        "ड्राइवर हो तो, दोनों हालत में, महीने का ₹3,000 और।",
        "ये आयकर नियम, 2026 के नियम 15(3) की तालिका II से हैं; 1962 के नियमों में ये ₹1,800 और ₹2,400 थे, और ड्राइवर के ₹900। इलेक्ट्रिक कार 1.6 लीटर तक "
        "वाली कार की तरह गिनी जाती है। मूल्य महीने के हिसाब से हैं, इसलिए साल के कुछ ही महीने कार रही तो सिर्फ़ उतने महीने गिने जाते हैं।"]),
          ("दूसरी स्थितियाँ", [
        "सिर्फ़ काम के लिए: कोई मूल्य नहीं, अगर नियोक्ता सरकारी यात्राओं का लॉग (तारीख़, जगह, दूरी, ख़र्च) रखता है और इस्तेमाल को प्रमाणित करता है। घर से दफ़्तर "
        "आना-जाना अनुलाभ नहीं है (2025 के अधिनियम की धारा 17(2)(e))।",
        "सिर्फ़ निजी इस्तेमाल: नियोक्ता का चलाने और रख-रखाव पर ख़र्च, ड्राइवर समेत, और कार नियोक्ता की हो तो उसकी लागत का साल का 10% (या किराये पर ली हो तो लीज़ का "
        "किराया), घटा जो आप इसके लिए देते हैं।",
        "आपकी अपनी कार, ख़र्च नियोक्ता देता है: भुगतान घटा महीने का ₹5,000 या ₹7,000 (ड्राइवर हो तो ₹3,000 और) काम के इस्तेमाल के लिए, अगर नियोक्ता लॉग और "
        "प्रमाणपत्र रखे; सिर्फ़ निजी इस्तेमाल हो तो पूरा कर योग्य।",
        "एक से ज़्यादा कारें: एक का मूल्य महीने की दर से; बाक़ी निजी इस्तेमाल वाली कार की तरह।",
        "₹4 लाख या कम वेतन: नियोक्ता की कार अनुलाभ के रूप में कर योग्य नहीं (नियम 17), जब तक आप कंपनी के निदेशक न हों या उसमें आपकी बड़ी हिस्सेदारी न हो।"]),
          ("कार लीज़ या वेतन?", [
        "कार लीज़ में नियोक्ता आपके वेतन में से लीज़, ईंधन और रख-रखाव का पैसा देता है। वेतन में लेते तो यह सारा पैसा कर योग्य होता; कार के साथ कर सिर्फ़ तय मूल्य पर लगता है।",
        "अगर कार पर नियोक्ता का साल का ख़र्च ₹6 लाख है और आपकी सीमांत दर 31.2% है, तो वेतन में लेने पर ₹1,87,200 कर लगता; ड्राइवर समेत 1.6 लीटर तक की कार पर कर "
        "₹96,000 पर लगता है, यानी ₹29,952।",
        "लीज़ की अवधि, नौकरी छोड़ने पर क्या होगा, और आख़िर में कार रखने के लिए कितना देना होगा, यह पूछ लें।"]),
          ("आम ग़लतियाँ", [
        "पुराने ₹1,800 या ₹2,400 के मूल्य मान लेना: 1 अप्रैल 2026 से ये बढ़ गए हैं, इसलिए बचत कम है।",
        "सिर्फ़ काम वाली कार का यात्रा लॉग न रखना: उसके बिना कार को आंशिक निजी माना जा सकता है।",
        "अपनी कार के ईंधन कार्ड को कर-मुक्त मानना: यह अनुलाभ है, काम वाला हिस्सा घटाकर।"]),
          ("सवाल", [
        "क्या नई व्यवस्था में कंपनी कार पर कर लगता है? हाँ, दोनों व्यवस्थाओं में एक ही तरह। यह उन गिनी-चुनी सुविधाओं में है जो नई व्यवस्था में भी कर बचाती हैं।",
        "क्या इलेक्ट्रिक कार का मूल्य कम है? इसे 1.6 लीटर तक वाली कार की तरह गिना जाता है: महीने का ₹5,000, या निजी इस्तेमाल का ख़र्च आप दें तो ₹2,000।",
        "क्या कार की क़ीमत मायने रखती है? काम और निजी दोनों वाली कार के लिए नहीं: मूल्य इंजन के आकार और चलाने का ख़र्च कौन देता है, इससे तय होता है।",
        "अगर मैं कार के लिए नियोक्ता को कुछ देता हूँ? सिर्फ़ निजी इस्तेमाल वाली कार में आपका दिया पैसा घटता है। दोनों तरह इस्तेमाल वाली कार के महीने के मूल्य नहीं बदलते।"])])

W = {
    "up to 1.6 litres, or electric": "1.6 लीटर तक, या इलेक्ट्रिक", "above 1.6 litres": "1.6 लीटर से ऊपर",
    "You pay for private running": "निजी इस्तेमाल का ख़र्च आप देते हैं", "Your employer pays the running costs": "चलाने का ख़र्च नियोक्ता देता है",
    "Fuel, upkeep": "ईंधन, रख-रखाव", "Fuel, upkeep, driver": "ईंधन, रख-रखाव, ड्राइवर",
}

E = {
    # the form (tools/allowances.py)
    "The car": "कार", "Whose car": "किसकी कार", "Employer’s, owned or leased": "नियोक्ता की, अपनी या लीज़ पर",
    "Mine, employer pays costs": "मेरी, ख़र्च नियोक्ता देता है", "Used for": "इस्तेमाल",
    "Work and private": "काम और निजी", "Private only": "सिर्फ़ निजी", "Work only": "सिर्फ़ काम",
    "Engine": "इंजन", "Up to 1.6 litres, or electric": "1.6 लीटर तक, या इलेक्ट्रिक", "Above 1.6 litres": "1.6 लीटर से ऊपर",
    "Running costs for private use": "निजी इस्तेमाल का चलाने का ख़र्च", "Employer pays": "नियोक्ता देता है", "I pay": "मैं देता हूँ",
    "A driver is provided": "ड्राइवर मिला है", "By your employer, or paid for by it": "नियोक्ता की ओर से, या उसके पैसे से",
    "Months you had it this year": "इस साल कितने महीने कार रही", "What your employer spends": "नियोक्ता का ख़र्च",
    "Running and upkeep a year, driver included": "साल का चलाने और रख-रखाव का ख़र्च, ड्राइवर समेत",
    "Fuel, servicing, insurance, driver’s pay": "ईंधन, सर्विसिंग, बीमा, ड्राइवर का वेतन",
    "Lease or hire charges a year": "साल का लीज़ या किराया", "If your employer leases the car": "अगर नियोक्ता ने कार लीज़ पर ली है",
    "Car’s cost": "कार की लागत", "If your employer owns it: 10% a year counts as wear and tear": "अगर कार नियोक्ता की है: साल का 10% घिसाई के रूप में गिना जाता है",
    "What you pay your employer for it a year": "इसके लिए आप नियोक्ता को साल में जो देते हैं",
    "What your employer pays": "नियोक्ता क्या देता है", "Paid or repaid to you a year": "साल में आपको दिया या लौटाया गया",
    "Fuel, upkeep and driver for your own car": "आपकी अपनी कार का ईंधन, रख-रखाव और ड्राइवर",
    "Your employer keeps a trip log and certifies official use": "नियोक्ता यात्रा लॉग रखता है और सरकारी इस्तेमाल प्रमाणित करता है",
    "Needed for the work share to come off": "काम वाला हिस्सा घटाने के लिए ज़रूरी",
    "Gross salary a year, without the car": "साल का कुल वेतन, कार के बिना",
    "What the car costs your employer a year": "कार पर नियोक्ता का साल का ख़र्च",
    "Lease, fuel, upkeep, insurance, driver: to compare with taking it as salary": "लीज़, ईंधन, रख-रखाव, बीमा, ड्राइवर: वेतन में लेने से तुलना के लिए",
    "80C, 80D (now sections 123 and 126), HRA exemption and the like": "80C, 80D (अब धारा 123 और 126), HRA छूट वग़ैरह",
    # results (static/t/allow-car.js)
    "Months you had the car should be from 1 to 12.": "कार कितने महीने रही, यह 1 से 12 के बीच होना चाहिए।",
    "A car used only for work isn’t a perk, as long as your employer keeps a log of official trips and certifies them. Driving between home and office doesn’t count as private use.":
        "सिर्फ़ काम के लिए इस्तेमाल होने वाली कार अनुलाभ नहीं है, बशर्ते नियोक्ता सरकारी यात्राओं का लॉग रखे और उन्हें प्रमाणित करे। घर से दफ़्तर आना-जाना निजी इस्तेमाल नहीं गिना जाता।",
    "With a salary of ₹4 lakh or less, a car from your employer isn’t a taxable perk (rule 17), unless you are a director of the company or have a substantial interest in it.":
        "₹4 लाख या कम वेतन पर नियोक्ता की कार कर योग्य अनुलाभ नहीं है (नियम 17), जब तक आप कंपनी के निदेशक न हों या उसमें आपकी बड़ी हिस्सेदारी न हो।",
    "For a car used only privately, enter what your employer spends on it: running costs, lease rent or the car’s cost.":
        "सिर्फ़ निजी इस्तेमाल वाली कार के लिए, नियोक्ता का उस पर ख़र्च डालें: चलाने का ख़र्च, लीज़ का किराया या कार की लागत।",
    "Enter what your employer pays or repays you for running your car in the year.": "आपकी कार चलाने के लिए नियोक्ता साल में जो देता या लौटाता है, वह डालें।",
    "Value a month": "महीने का मूल्य", "For the year": "साल भर का",
    "Running and upkeep, driver included": "चलाना और रख-रखाव, ड्राइवर समेत", "What your employer spends in the year": "साल में नियोक्ता का ख़र्च",
    "Lease or hire charges": "लीज़ या किराया", "Wear and tear": "घिसाई", "Less what you pay your employer for it": "घटा: इसके लिए आप नियोक्ता को जो देते हैं",
    "Taxable value": "कर योग्य मूल्य", "Paid or repaid by your employer": "नियोक्ता ने दिया या लौटाया",
    "Less the official-use amount": "घटा: सरकारी इस्तेमाल की रक़म", "All of it is for private use": "सारा निजी इस्तेमाल के लिए है",
    "Without a trip log, all of it can be taxed": "यात्रा लॉग के बिना, पूरे पर कर लग सकता है",
    "Add your salary to see the tax it costs.": "इस पर कितना कर लगता है, यह देखने के लिए अपना वेतन डालें।",
    "<b>Compare it with salary.</b> Enter what the car costs your employer a year (lease, fuel, upkeep, insurance, driver) to see the tax you save over taking that money as salary.":
        "<b>वेतन से तुलना करें।</b> कार पर नियोक्ता का साल का ख़र्च (लीज़, ईंधन, रख-रखाव, बीमा, ड्राइवर) डालें, और देखें कि वही पैसा वेतन में लेने के मुक़ाबले कितना कर बचता है।",
    "Leaving the job, or buying the car at the end of a lease, can bring its own tax: ask your employer for the lease terms.":
        "नौकरी छोड़ने पर, या लीज़ के आख़िर में कार ख़रीदने पर, अलग से कर लग सकता है: नियोक्ता से लीज़ की शर्तें पूछें।",
    "Company car: tax a year": "कंपनी कार: साल का कर", "Take it as salary: tax a year": "वेतन में लें: साल का कर", "Taxed on": "कर इस पर",
    "Taxable value for the year": "साल का कर योग्य मूल्य", "Tax it costs you": "इस पर आपका कर",
    "Your tax without the car": "कार के बिना आपका कर", "Your tax with it": "इसके साथ आपका कर",
    "Extra tax over taking it as salary": "वेतन में लेने के मुक़ाबले ज़्यादा कर", "Tax saved over taking it as salary": "वेतन में लेने के मुक़ाबले बचा कर",
    "Tax the car costs": "कार पर कर", "Tax if paid as salary instead": "वेतन में मिलता तो कर", "Extra tax with the car": "कार के साथ ज़्यादा कर",
    "Saved with the car": "कार से बचत", "The car is taxed the same way in both regimes.": "दोनों व्यवस्थाओं में कार पर कर एक ही तरह लगता है।",
    "These are the values in rule 15 of the Income-tax Rules, 2026, from 1 April 2026. An electric car counts with cars up to 1.6 litres.":
        "ये आयकर नियम, 2026 के नियम 15 के मूल्य हैं, 1 अप्रैल 2026 से। इलेक्ट्रिक कार 1.6 लीटर तक वाली कारों में गिनी जाती है।",
    "My company car isn’t taxed as a perk.": "मेरी कंपनी कार पर अनुलाभ के रूप में कर नहीं लगता।",
}

_RUN = r"(Your employer pays the running costs|You pay for private running), engine (up to 1\.6 litres, or electric|above 1\.6 litres): "
P = [
    (r"^The car adds <em>" + A + r"</em> to your taxable salary$", "कार आपके कर योग्य वेतन में <em>$1</em> जोड़ती है"),
    (r"^The car adds " + A + r" to your taxable salary$", "कार आपके कर योग्य वेतन में $1 जोड़ती है"),
    (r"^<em>" + A + r"</em>: the car isn’t taxed as a perk$", "<em>$1</em>: कार पर अनुलाभ के रूप में कर नहीं"),
    (r"^" + A + r": the car isn’t taxed as a perk$", "$1: कार पर अनुलाभ के रूप में कर नहीं"),
    (r"^That is " + A + r" a month, whatever the car really costs\. (.+)$", "यह महीने का $1 है, कार की असली लागत चाहे जो हो। $2"),
    (r"^In the (new|old) regime it costs you " + A + r" in tax, " + Q + r"% of the value\.$", "$1 व्यवस्था में इस पर आपका $2 कर लगता है, मूल्य का $3%।"),
    (r"^" + _RUN + A + r", plus " + A + r" for the driver$", "$1, इंजन $2: $3, और ड्राइवर के लिए $4"),
    (r"^" + _RUN + A + r"$", "$1, इंजन $2: $3"),
    (r"^" + A + r" × " + Q + r" months$", "$1 × $2 महीने"),
    (r"^" + A + r" a month × " + Q + r" months$", "महीने का $1 × $2 महीने"),
    (r"^10% a year of the car’s cost " + A + r"$", "कार की लागत $1 का साल का 10%"),
    (r"^10% a year of the car’s cost " + A + r", for " + Q + r" months$", "कार की लागत $1 का साल का 10%, $2 महीने के लिए"),
    (r"^" + A + r" more salary$", "$1 ज़्यादा वेतन"),
    (r"^<b>The company car saves you " + A + r" a year\.</b> Taking the " + A + r" car budget as salary would cost " + A
     + r" in tax; with the car you are taxed on " + A + r" instead, costing " + A + r"\.(?: (.+))?$",
     "<b>कंपनी कार से आपके साल में $1 बचते हैं।</b> कार का $2 का बजट वेतन में लेते तो $3 कर लगता; कार के साथ कर $4 पर लगता है, यानी $5। $6"),
    (r"^<b>Salary is cheaper here\.</b> Taking the " + A + r" as salary costs " + A + r" in tax against " + A + r" for the car: the car costs you "
     + A + r" more in tax a year\.(?: (.+))?$",
     "<b>यहाँ वेतन सस्ता है।</b> $1 वेतन में लेने पर $2 कर लगता है, जबकि कार पर $3: कार से आपका साल में $4 ज़्यादा कर लगता है। $5"),
    (r"^<b>Salary costs no more here\.</b> Taking the " + A + r" as salary costs " + A + r" in tax against " + A + r" for the car\.(?: (.+))?$",
     "<b>यहाँ वेतन महँगा नहीं है।</b> $1 वेतन में लेने पर $2 कर लगता है, जबकि कार पर $3। $4"),
    (r"^(<b>Compare it with salary\.</b> .+?) (Leaving the job, .+)$", "$1 $2"),
    (r"^My company car adds " + A + r" a year to my taxable salary\.$", "मेरी कंपनी कार मेरे कर योग्य वेतन में साल का $1 जोड़ती है।"),
]
