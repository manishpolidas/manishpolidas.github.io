"""Hindi break page hi/additional-depreciation-on-new-machinery/ (chunk breaks_business_1). The words every break page
shares, and build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "A business that manufactures or produces goods, or generates, transmits or distributes power, can write off an extra 20% of the cost of new plant and machinery in the year it’s put to use, on top of normal depreciation, in the old regime.":
        "जो कारोबार माल बनाता या पैदा करता है, या बिजली बनाता, भेजता या बाँटता है, वह नए प्लांट और मशीनरी की लागत का 20% अतिरिक्त उसी साल घटा सकता है जिस साल वह इस्तेमाल में आए, सामान्य मूल्यह्रास (depreciation) के ऊपर, पुरानी व्यवस्था में।",
    "A manufacturer or power business can write off an extra 20% of the cost of new plant and machinery in the year it’s put to use, in the old regime.":
        "माल बनाने वाला या बिजली का कारोबार नए प्लांट और मशीनरी की लागत का 20% अतिरिक्त उसी साल घटा सकता है जिस साल वह इस्तेमाल में आए, पुरानी व्यवस्था में।",
    "Work out your tax saved by additional depreciation": "अतिरिक्त मूल्यह्रास से बचा अपना कर निकालें",
    "Check your business qualifies": "देखें कि आपका कारोबार योग्य है",
    "You manufacture or produce an article or thing, or generate, transmit or distribute power.":
        "आप कोई वस्तु या चीज़ बनाते या पैदा करते हैं, या बिजली बनाते, भेजते या बाँटते हैं।",
    "Check the machine qualifies": "देखें कि मशीन योग्य है",
    "New plant or machinery that no one used before you, in India or abroad. Ships, aircraft, office appliances, road vehicles, machines installed in an office or a home, and anything written off in full in one year don’t count.":
        "नया प्लांट या मशीनरी जिसे आपसे पहले किसी ने भारत या विदेश में इस्तेमाल नहीं किया। जहाज़, विमान, दफ़्तर के उपकरण, सड़क पर चलने वाली गाड़ियाँ, दफ़्तर या घर में लगी मशीनें, और जो चीज़ एक ही साल में पूरी घटा दी जाती है, वे नहीं गिनी जातीं।",
    "Put it to use early for the full 20%": "पूरे 20% के लिए जल्दी इस्तेमाल शुरू करें",
    "Used for under 180 days in the year, you get 10% now and the other 10% next year. Bought and put to use by 31 March, it still gets the first 10% this year.":
        "साल में 180 दिन से कम इस्तेमाल हुई, तो अभी 10% और बाक़ी 10% अगले साल मिलता है। 31 मार्च तक ख़रीदी और इस्तेमाल में लाई गई मशीन को भी पहला 10% इसी साल मिलता है।",
    "Claim it in the depreciation schedule": "इसे मूल्यह्रास की अनुसूची (depreciation schedule) में माँगें",
    "With books of account, in an old-regime return.": "खाते-बही के साथ, पुरानी व्यवस्था वाले रिटर्न में।",
    "Tax saved on new machinery or business capital spending": "नई मशीनरी या कारोबार के पूँजीगत ख़र्च पर बचा कर",
    "Purchase invoice showing the machine is new": "ख़रीद का इनवॉइस, जिससे दिखे कि मशीन नई है",
    "The installation and first-use dates": "लगाने और पहली बार इस्तेमाल की तारीख़ें",
    "Old regime only: section 202, the new regime, leaves out section 33(8).": "सिर्फ़ पुरानी व्यवस्था में: नई व्यवस्था, धारा 202, धारा 33(8) को बाहर रखती है।",
    "Not on presumptive tax (section 58), where depreciation is built into the deemed profit.":
        "अनुमानित कर (धारा 58) में नहीं, जहाँ मूल्यह्रास माने गए मुनाफ़े में पहले से शामिल है।",
    "Income-tax Act, 2025: section 33(8) and (9), additional depreciation, and section 202(2)(a)(vi)":
        "आयकर अधिनियम, 2025: धारा 33(8) और (9), अतिरिक्त मूल्यह्रास, और धारा 202(2)(a)(vi)",
}
PAGE.update(law("32(1)(iia)", "33(8) and 33(9)", "section", "sections"))

E, W, P = build(PAGE)
