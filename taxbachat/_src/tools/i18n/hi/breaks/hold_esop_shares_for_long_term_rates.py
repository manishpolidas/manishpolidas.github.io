"""Hindi for the break page hold-esop-shares-for-long-term-rates/ (English: tools/learn.py and data/business.py, the
break's fields). Rates, amounts, dates and section numbers come through P, so they stay those of the English page.
E also carries the words every break page has (the datasheet, the side panel, the section headings); other break
files may repeat them, and the engine merges duplicates."""
from tools.i18n.rx import D, RATE, RS

_T = "दीर्घकालिक दर के लिए ESOP और RSU शेयर रखे रहें"

E = {
    # the words around every break page
    "Most it saves": "ज़्यादा से ज़्यादा बचत",
    "Depends": "निर्भर है",
    "on your own numbers.": "आपके अपने आँकड़ों पर।",
    "Kind": "प्रकार",
    "Done by": "कौन करता है",
    "Deadline": "आख़िरी तारीख़",
    "None of its own": "इसकी अपनी कोई नहीं",
    "Works in both regimes": "दोनों व्यवस्थाओं में लागू",
    "For": "किसके लिए",
    "Check it at": "यहाँ जाँचें",
    "Income Tax Department": "आयकर विभाग",
    "How to do it": "कैसे करें",
    "Work out your own figure:": "अपना आँकड़ा निकालें:",
    "What you need": "आपको क्या चाहिए",
    "Watch out for": "इनका ध्यान रखें",
    "Sources": "स्रोत",
    "Questions": "सवाल",
    "It depends on your numbers.": "यह आपके आँकड़ों पर निर्भर है।",
    "What is the deadline?": "आख़िरी तारीख़ क्या है?",
    "Does it work in the new regime?": "क्या यह नई व्यवस्था में लागू है?",
    "Yes. It works in both the old and the new regime.": "हाँ। यह पुरानी और नई, दोनों व्यवस्थाओं में लागू है।",
    "Who is it for?": "यह किसके लिए है?",
    "Who does it?": "इसे कौन करता है?",
    "You do, on your own return or with your own accounts.": "आप ख़ुद, अपने रिटर्न में या अपने हिसाब-किताब के साथ।",
    "Where is it in the law?": "यह क़ानून में कहाँ है?",
    "Related breaks": "मिलती-जुलती छूटें",
    "Have your agent do it": "अपने AI सहायक से करवाएँ",
    "Claude, ChatGPT or your own assistant checks it against your ITR and Form 130, takes you through each step and writes what you need to send.":
        "Claude, ChatGPT या आपका अपना सहायक इसे आपके ITR और Form 130 से मिलाकर देखता है, हर क़दम पर साथ चलता है और जो भेजना है वह लिख देता है।",
    "Copy the prompt": "प्रॉम्प्ट कॉपी करें",
    "Open in Claude": "Claude में खोलें",
    "Open in ChatGPT": "ChatGPT में खोलें",
    "Or": "या",
    "copy its rules as Markdown": "इसके नियम Markdown में कॉपी करें",
    ", or": ", या",
    "open them": "उन्हें खोलें",
    "for an agent that reads links.": "उस सहायक के लिए जो लिंक पढ़ता है।",
    "Keep track of it": "इसे याद रखें",
    "Save it to a list in this browser. No sign-up.": "इसे इसी ब्राउज़र में एक सूची में सहेजें। साइन-अप की ज़रूरत नहीं।",
    "Save to my list": "मेरी सूची में सहेजें",
    "Report a mistake": "ग़लती बताएँ",
    "Something wrong or out of date? Open an issue on GitHub with what you found and a link to the rule. Issues are public.":
        "कुछ ग़लत या पुराना है? GitHub पर एक issue खोलें, जिसमें लिखें कि क्या मिला और नियम का लिंक दें। issue सबको दिखते हैं।",
    "Report it on GitHub": "GitHub पर बताएँ",
    "Saved to my list": "मेरी सूची में सहेजा गया",
    # written by static/mylist.js under the Save button
    "Where are you with this break?": "इस छूट पर आप कहाँ तक पहुँचे?",
    "Applied": "लागू किया",
    "Not applicable": "लागू नहीं",
    "Interested": "रुचि है",
    "Lower rate": "कम दर",
    "Investor": "निवेशक",
    # this break
    "Hold ESOP and RSU shares for long-term rates": _T,
    "Hold ESOP and RSU shares for long-term\xa0rates": _T,
    "Work out your tax on selling ESOP shares": "ESOP शेयर बेचने पर अपना कर निकालें",
    "ESOPs or RSUs, Investor": "ESOP या RSU वाले, निवेशक",
    "Know your cost": "अपनी लागत जानें",
    "The value used to tax you at exercise or vesting becomes your cost, so only later growth is a capital gain.":
        "exercise या vesting के समय जिस मूल्य पर आप पर कर लगा, वही आपकी लागत बनता है, इसलिए सिर्फ़ उसके बाद की बढ़त पूँजीगत लाभ है।",
    "Check the holding period": "शेयर कितने समय से हैं, यह देखें",
    "Sell after the date if you can": "हो सके तो उस तारीख़ के बाद बेचें",
    "ESOP tax calculator": "ESOP टैक्स कैलकुलेटर",
    "RSU tax calculator": "RSU टैक्स कैलकुलेटर",
    "Foreign shares tax calculator": "विदेशी शेयर टैक्स कैलकुलेटर",
    "Vesting or exercise dates and the values taxed then": "vesting या exercise की तारीख़ें और उस समय जिन मूल्यों पर कर लगा",
    "Sale contract notes": "बिक्री के contract note",
    "On foreign shares the rupee’s movement is part of the gain.": "विदेशी शेयरों पर रुपये के उतार-चढ़ाव का असर भी लाभ का हिस्सा होता है।",
    "People with ESOPs or RSUs and investors.": "जिनके पास ESOP या RSU हैं, और निवेशक।",
    # titles of the related breaks
    "ESOP tax deferred at eligible startups": "योग्य स्टार्टअप में ESOP पर कर बाद में",
    "Credit for foreign tax on RSU and ESPP shares": "RSU और ESPP शेयरों पर भरे विदेशी कर का क्रेडिट",
    "Three years of tax-free profit for startups": "स्टार्टअप के लिए तीन साल तक कर-मुक्त मुनाफ़ा",
    "No angel tax on startup share premium": "स्टार्टअप के शेयर प्रीमियम पर एंजल टैक्स नहीं",
    "Sell shares, gold or land and put the money into a house": "शेयर, सोना या ज़मीन बेचकर पैसा मकान में लगाएँ",
}

W = {}

P = [
    (r"^Your status for (.+)$", "$1 के लिए आपकी स्थिति"),
    # the <title>: the year phrase is dropped, as seo.fit_title() drops it from the English, to fit 60 characters
    (r"^Hold ESOP and RSU shares for long-term rates: what it saves in (\d{4}-\d{2}) \| TaxBachat$", _T + " | TaxBachat"),
    (r"^ESOP and RSU shares are taxed as salary when you get them; after that, listed Indian shares held over (\d+) months \((\d+) for foreign or unlisted shares\) pay " + RATE + r" on the gain instead of " + RATE + r" or your slab rate\.$",
     "ESOP और RSU शेयर मिलते समय वेतन की तरह कर लगता है; उसके बाद, $1 महीने से ज़्यादा रखे सूचीबद्ध भारतीय शेयरों के लाभ पर $4 या आपके स्लैब की दर की जगह $3 कर लगता है (विदेशी या असूचीबद्ध शेयरों के लिए $2 महीने)।"),
    (r"^After ESOP and RSU shares are taxed as salary, listed Indian shares held over (\d+) months \((\d+) for foreign or unlisted\) pay " + RATE + r" on the gain\.$",
     "ESOP और RSU शेयरों पर वेतन की तरह कर लगने के बाद, $1 महीने से ज़्यादा रखे सूचीबद्ध भारतीय शेयरों (विदेशी या असूचीबद्ध हों तो $2 महीने) के लाभ पर $3 कर लगता है।"),
    (r"^For tax year (\d{4}-\d{2}): what it is worth depends on your numbers, and you can act on it any time in the year\.$",
     "कर वर्ष $1 के लिए: इससे कितना फ़ायदा होगा यह आपके आँकड़ों पर निर्भर है, और आप साल में कभी भी इस पर क़दम उठा सकते हैं।"),
    (r"^Sections (\w+) and (\w+)$", "धारा $1 और $2"),
    (r"^Listed Indian shares: over (\d+) months\. Foreign shares, such as a US parent’s RSUs, and unlisted shares: over (\d+) months\.$",
     "सूचीबद्ध भारतीय शेयर: $1 महीने से ज़्यादा। विदेशी शेयर, जैसे अमेरिकी पैरेंट कंपनी के RSU, और असूचीबद्ध शेयर: $2 महीने से ज़्यादा।"),
    (r"^Long-term gains are taxed at " + RATE + r", and the first " + RS + r" a year is tax-free on listed Indian shares\.$",
     "दीर्घकालिक लाभ पर $1 कर लगता है, और सूचीबद्ध भारतीय शेयरों पर साल के पहले $2 कर-मुक्त हैं।"),
    (r"^Short-term gains on foreign shares are taxed at your slab rate, up to " + RATE + r"\.$",
     "विदेशी शेयरों के अल्पकालिक लाभ पर आपके स्लैब की दर से कर लगता है, $1 तक।"),
    (r"^Income-tax Act, (\d{4}), as amended by the Finance Act, (\d{4}): sections (\w+) and (\w+) \(Income Tax Department\)$",
     "आयकर अधिनियम, $1, वित्त अधिनियम, $2 से संशोधित: धारा $3 और $4 (आयकर विभाग)"),
    (r"^Last checked against these on " + D + r"\.$", "इन स्रोतों से आख़िरी बार $1 को मिलाया गया।"),
    (r"^How much can it save in (\d{4}-\d{2})\?$", "$1 में इससे कितनी बचत हो सकती है?"),
    (r"^None of its own\. You claim it in your return for (\d{4}-\d{2}), due " + D + r" for most salaried people\.$",
     "इसकी अपनी कोई नहीं। आप इसे $1 के अपने रिटर्न में लेते हैं, जो ज़्यादातर वेतनभोगियों के लिए $2 तक भरना होता है।"),
    (r"^Under the Income-tax Act, (\d{4}) it was sections (\w+) and (\w+)\. Under the Income-tax Act, (\d{4}), which applies from " + D + r", it is sections (\w+) and (\w+)\.$",
     "आयकर अधिनियम, $1 में यह धारा $2 और $3 थी। आयकर अधिनियम, $4 में, जो $5 से लागू है, यह धारा $6 और $7 है।"),
    (r"^Indexation or " + RATE + r" on land and buildings bought before " + D + r"$",
     "$2 से पहले ख़रीदी ज़मीन और इमारत पर इंडेक्सेशन या $1"),
    (r"^Checked against the law on " + D + r"\. Information, not advice\.$",
     "$1 को क़ानून से मिलाया गया। यह जानकारी है, सलाह नहीं।"),
]
