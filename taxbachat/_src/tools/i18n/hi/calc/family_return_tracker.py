"""Hindi page hi/family-return-tracker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_returns.py (the form, with its repeating rows), static/t/fam-returns.js. Names and
notes the reader types stay as typed."""
from tools.i18n.hi.calc.vehicle_loan_emi_calculator import untag
from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

PAGE = dict(
    name="परिवार के रिटर्न का ट्रैकर",
    title="परिवार के रिटर्न फ़ाइलिंग का ट्रैकर | TaxBachat",
    desc="परिवार के हर सदस्य के 2026-27 के रिटर्न पर नज़र रखें: आख़िरी तारीख़, बचे दिन, ई-वेरिफ़ाई की तारीख़ और अगला क़दम, साथ में कैलेंडर फ़ाइल।",
    blurb="परिवार के हर सदस्य का 2026-27 का रिटर्न: आख़िरी तारीख़, बचे दिन, ई-वेरिफ़ाई की तारीख़ और अगला क़दम, कैलेंडर फ़ाइल के साथ।",
    h1="परिवार के रिटर्न फ़ाइलिंग का ट्रैकर",
    lede="रिटर्न भरने वाले हर व्यक्ति को जोड़ें। हर एक की आख़िरी तारीख़, बचे दिन, ई-वेरिफ़ाई करने की तारीख़ और अगला क़दम दिखेगा, सबसे पहली तारीख़ के क्रम में। "
         "कैलेंडर फ़ाइल या छापने लायक सारांश डाउनलोड करें।",
    small="तारीख़ें कर वर्ष 2026-27 की हैं और इस साइट के कर कैलेंडर से ली गई हैं। “सामान्य” बताई गई तारीख़ हर साल की उम्मीद वाली तारीख़ है: पोर्टल पर पक्का करें। "
          "यह आयकर पोर्टल से जुड़ा नहीं है, इसलिए हर स्थिति आप ख़ुद बदलते हैं। आपकी सूची सिर्फ़ इसी ब्राउज़र में रहती है। " + SHORT,
    secs=[("हर तारीख़ कहाँ से आती है", [
        "वेतन, पेंशन या निवेश, कोई कारोबार नहीं: 31 जुलाई 2027 (क़ानून या अधिसूचना से तय)।",
        "कारोबार या पेशा, ऑडिट नहीं, और ऐसी फ़र्मों के साझेदार: 31 अगस्त 2027 (सामान्य तारीख़: पोर्टल पर पक्का करें)।",
        "जिनके खातों का टैक्स ऑडिट ज़रूरी है: 31 अक्टूबर 2027 (सामान्य तारीख़: पोर्टल पर पक्का करें)।",
        "जिन्हें ट्रांसफ़र प्राइसिंग रिपोर्ट चाहिए: 30 नवंबर 2027 (सामान्य तारीख़: पोर्टल पर पक्का करें)।",
        "देर से रिटर्न, कोई भी: 31 दिसंबर 2027 (क़ानून या अधिसूचना से तय)। हर तारीख़ का स्रोत कर कैलेंडर में है।"]),
          ("ई-वेरिफ़ाई की तारीख़ कैसे गिनी जाती है", [
        "रिटर्न तब तक पूरा नहीं होता जब तक आप उसे आधार OTP या नेट बैंकिंग से, भरने के 30 दिन के अंदर, ई-वेरिफ़ाई न करें।",
        "यह ट्रैकर भरने के दिन को दिन 0 गिनता है, इसलिए आख़िरी दिन 30 दिन बाद है। 1 जुलाई को भरा: 31 जुलाई। सटीक गिनती पोर्टल पर जाँचें, जिसके FAQ का लिंक नीचे है।",
        "30 दिन चूक गए तो पोर्टल के ई-वेरिफ़ाई FAQ के अनुसार रिटर्न न भरा माना जाता है, न भरने के सारे नतीजों के साथ; आप वजह बताकर देरी माफ़ी (condonation) माँग सकते हैं, "
        "और रिटर्न तभी गिना जाता है जब वह मंज़ूर हो।"]),
          ("सवाल", [
        "क्या PAN या आधार नंबर लिखूँ? नहीं। नाम या शुरुआती अक्षर (initials) लिखें। अगर लिखा हुआ PAN जैसा दिखे, तो पन्ना उसे सूची से हटा देता है और आपको बताता है।",
        "क्या मेरी सूची कहीं भेजी जाती है? नहीं। वह इसी ब्राउज़र में रहती है और कभी बाहर नहीं जाती।",
        "क्या यह मेरे लिए पोर्टल जाँचता है? नहीं। यह आयकर पोर्टल से जुड़ा नहीं है। हर स्थिति आप ख़ुद बदलते हैं।"])])

W = {}

_LN = {"Pre-filing checklist": "फ़ाइल करने से पहले की चेकलिस्ट", "Filing guide": "फ़ाइलिंग गाइड",
       "Refund estimator": "रिफ़ंड का अनुमान", "Late filing fee calculator": "लेट फ़ाइलिंग फ़ीस कैलकुलेटर",
       "Revised return checker": "संशोधित रिटर्न जाँच", "Notice explainer": "नोटिस की व्याख्या"}

E = dict(_LN, **{
    # the form (tools/family_returns.py)
    "People in your family who file a return": "आपके परिवार में रिटर्न भरने वाले लोग",
    "Your list stays in this browser. It is saved here as you type and goes nowhere else. Not linked to the income tax portal: you update the status yourself.":
        "आपकी सूची इसी ब्राउज़र में रहती है। लिखते ही यहीं सेव होती है और कहीं और नहीं जाती। यह आयकर पोर्टल से जुड़ी नहीं है: स्थिति आप ख़ुद बदलते हैं।",
    "Person": "व्यक्ति", "Add a person": "व्यक्ति जोड़ें", "Name or initials": "नाम या शुरुआती अक्षर",
    "Not a PAN or Aadhaar number. Initials are enough, for example Mum": "PAN या आधार नंबर नहीं। शुरुआती अक्षर काफ़ी हैं, जैसे “माँ”",
    "Category (2026-27)": "श्रेणी (2026-27)",
    "Salary, pension or investments, no business (ITR-1 or ITR-2)": "वेतन, पेंशन या निवेश, कोई कारोबार नहीं (ITR-1 या ITR-2)",
    "Business or profession, no audit (or a partner in such a firm)": "कारोबार या पेशा, ऑडिट नहीं (या ऐसी फ़र्म में साझेदार)",
    "Accounts need a tax audit": "खातों का टैक्स ऑडिट ज़रूरी", "Transfer pricing report needed": "ट्रांसफ़र प्राइसिंग रिपोर्ट ज़रूरी",
    "ITR form": "ITR फ़ॉर्म", "Not sure yet": "अभी पक्का नहीं", "Another form": "कोई और फ़ॉर्म", "Status": "स्थिति",
    "Documents pending": "दस्तावेज़ बाक़ी", "Filed, not e-verified": "भरा, ई-वेरिफ़ाई नहीं", "E-verified": "ई-वेरिफ़ाई हो गया",
    "Processed": "प्रोसेस हो गया", "Refund received": "रिफ़ंड मिल गया", "Notice received": "नोटिस मिला",
    "Date filed": "भरने की तारीख़", "Only once filed": "सिर्फ़ भरने के बाद", "Note": "नोट",
    "Keep or move your list": "अपनी सूची रखें या ले जाएँ", "Download my list (JSON)": "मेरी सूची डाउनलोड करें (JSON)", "Load a list": "सूची लोड करें",
    "Return status by person": "हर व्यक्ति के रिटर्न की स्थिति",
    "Download calendar file (.ics)": "कैलेंडर फ़ाइल डाउनलोड करें (.ics)",
    # what static/t/fam-returns.js writes
    "Dates for 2026-27 only. Change the tax year at the top of the page to 2026-27 to use this tracker.":
        "तारीख़ें सिर्फ़ 2026-27 की हैं। यह ट्रैकर इस्तेमाल करने के लिए पन्ने के ऊपर कर वर्ष 2026-27 चुनें।",
    "Add a name or initials and a status for each person.": "हर व्यक्ति का नाम या शुरुआती अक्षर और स्थिति डालें।",
    "No dated deadline pending": "तारीख़ वाली कोई समय-सीमा बाक़ी नहीं", "Nothing has a date from you right now.": "अभी आपसे किसी काम की तारीख़ नहीं है।",
    "Next deadline": "अगली समय-सीमा", "Days left": "बचे दिन", "Next step": "अगला क़दम",
    "Done": "हो गया", "Nothing due from you now. The department processes the return; check the portal.": "अभी आपसे कुछ बाक़ी नहीं। विभाग रिटर्न प्रोसेस करता है; पोर्टल देखें।",
    "Read the notice and note its reply date": "नोटिस पढ़ें और जवाब की तारीख़ नोट करें",
    "The late-return date on this page has passed. See the filing guide": "इस पन्ने पर दी देर से रिटर्न की तारीख़ निकल चुकी है। फ़ाइलिंग गाइड देखें",
    "Enter the date you filed to see the e-verify date": "ई-वेरिफ़ाई की तारीख़ देखने के लिए भरने की तारीख़ डालें",
    "Information, not advice. Your list stays in this browser.": "यह जानकारी है, सलाह नहीं। आपकी सूची इसी ब्राउज़र में रहती है।",
    "Not linked to the income tax portal; you update the status yourself.": "यह आयकर पोर्टल से जुड़ा नहीं है; स्थिति आप ख़ुद बदलते हैं।",
    "Dates are for tax year 2026-27 from this site's tax calendar. A usual date is not law: confirm it on the portal.":
        "तारीख़ें कर वर्ष 2026-27 की हैं, इस साइट के कर कैलेंडर से। सामान्य तारीख़ क़ानून नहीं है: पोर्टल पर पक्का करें।",
    "E-verify: within 30 days of filing, by Aadhaar OTP or net banking. The filing day is counted as day 0.":
        "ई-वेरिफ़ाई: भरने के 30 दिन के अंदर, आधार OTP या नेट बैंकिंग से। भरने का दिन, दिन 0 गिना जाता है।",
    "A name looked like a PAN or Aadhaar number, so it is shown as \"Person N\" and not kept. Use initials only.":
        "एक नाम PAN या आधार नंबर जैसा दिखा, इसलिए उसे “व्यक्ति N” दिखाया गया है और रखा नहीं गया। सिर्फ़ शुरुआती अक्षर लिखें।",
    "Nothing has a pending date, so there is no calendar file to make.": "किसी काम की तारीख़ बाक़ी नहीं, इसलिए कैलेंडर फ़ाइल बनाने को कुछ नहीं।",
    "That looked like a PAN or Aadhaar number, so it was cleared. Use a name or initials only.": "यह PAN या आधार नंबर जैसा दिखा, इसलिए हटा दिया गया। सिर्फ़ नाम या शुरुआती अक्षर लिखें।",
    "That file is not a list from this page.": "यह फ़ाइल इस पन्ने की सूची नहीं है।", "That file has no rows this page can use.": "इस फ़ाइल में ऐसी कोई पंक्ति नहीं जो यह पन्ना इस्तेमाल कर सके।",
    "See:": "देखें:",
    # the two notes with a link, whole (fam-returns.js writes the links as "../<slug>/"), so no other page's link pattern takes them
    'Filed after the due date? See the <a href="../late-filing-fee-calculator/">late filing fee calculator</a>.':
        'आख़िरी तारीख़ के बाद भरा? <a href="../late-filing-fee-calculator/">लेट फ़ाइलिंग फ़ीस कैलकुलेटर</a> देखें।',
    'A notice has its own reply date on the notice. See the <a href="../notice-explainer/">notice explainer</a>.':
        'नोटिस पर उसके जवाब की अपनी तारीख़ होती है। <a href="../notice-explainer/">नोटिस की व्याख्या</a> देखें।',
})

_PEND = "बाक़ी"

P = [
    # "Copy result" (r.text: the verdict and the line below it, tags stripped)
    (r"^1 deadline pending\. (Next: [^<]+)$", "1 समय-सीमा " + _PEND + "। $1"),
    (r"^(\d+) deadlines pending\. (Next: [^<]+)$", "$1 समय-सीमाएँ " + _PEND + "। $2"),
    (r"^No dated deadline pending\. Nothing has a date from you right now\.$", "तारीख़ वाली कोई समय-सीमा बाक़ी नहीं। अभी आपसे किसी काम की तारीख़ नहीं है।"),
    (r"^<em>1</em> deadline pending$", "<em>1</em> समय-सीमा " + _PEND),
    (r"^<em>(\d+)</em> deadlines pending$", "<em>$1</em> समय-सीमाएँ " + _PEND),
    (r"^Person (\d+)$", "व्यक्ति $1"),
    (r"^Next: ([^<]+?)\. ([^<]+?) \((\d+) days left\)\.$", "अगला: $1। $2 ($3 दिन बचे)।"),
    (r"^Next: ([^<]+?)\. ([^<]+?) \((\d+) days ago\)\.$", "अगला: $1। $2 ($3 दिन पहले)।"),
    (r"^File by " + D + r"$", "$1 तक भरें"),
    (r"^Late: file a belated return by " + D + r"$", "देर हो चुकी: $1 तक विलंबित रिटर्न भरें"),
    (r"^E-verify by " + D + r"$", "$1 तक ई-वेरिफ़ाई करें"),
    (r"^E-verify by " + D + r" Filed after the due date\.$", "$1 तक ई-वेरिफ़ाई करें। आख़िरी तारीख़ के बाद भरा।"),
    (r"^The 30 days to e-verify ended on " + D + r"\. See the filing guide$", "ई-वेरिफ़ाई के 30 दिन $1 को ख़त्म हो गए। फ़ाइलिंग गाइड देखें"),
    (r"^The 30 days to e-verify ended on " + D + r"\. See the filing guide Filed after the due date\.$",
     "ई-वेरिफ़ाई के 30 दिन $1 को ख़त्म हो गए। फ़ाइलिंग गाइड देखें। आख़िरी तारीख़ के बाद भरा।"),
    (r"^([^<]+) Filed after the due date\.$", "$1 आख़िरी तारीख़ के बाद भरा।"),
    (r"^" + D + r" \(set by law or notice\)$", "$1 (क़ानून या अधिसूचना से तय)"),
    (r"^" + D + r" \(usual date: confirm on the portal\)$", "$1 (सामान्य तारीख़: पोर्टल पर पक्का करें)"),
    (r"^Passed by (\d+)$", "$1 दिन पहले निकल गई"),
    (r"^Filed after the due date\? See the " + _LNK + r"late filing fee calculator(</a>)\.$", "आख़िरी तारीख़ के बाद भरा? $1लेट फ़ाइलिंग फ़ीस कैलकुलेटर$2 देखें।"),
    (r"^A notice has its own reply date on the notice\. See the " + _LNK + r"notice explainer(</a>)\.$", "नोटिस पर उसके जवाब की अपनी तारीख़ होती है। $1नोटिस की व्याख्या$2 देखें।"),
    (r"^(\d+) rows downloaded\. The file holds the names and notes you typed, so keep it private\.$", "$1 पंक्तियाँ डाउनलोड हुईं। फ़ाइल में आपके लिखे नाम और नोट हैं, इसलिए इसे निजी रखें।"),
    (r"^Loaded (\d+) rows, replacing the list above\.$", "$1 पंक्तियाँ लोड हुईं, ऊपर की सूची की जगह।"),
]
P = untag(P)
