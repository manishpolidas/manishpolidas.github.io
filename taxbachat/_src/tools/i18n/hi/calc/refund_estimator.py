"""Hindi page hi/refund-estimator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/returns.py (the form, refund_form), static/t/ret-core.js (R.refund).
Amounts and dates in the results come through the patterns (A, D), never typed here."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, LNK

PAGE = dict(
    name="आयकर रिफंड का अनुमान",
    title=f"आयकर रिफंड अनुमान कैलकुलेटर, हिन्दी में | {C.SITE_NAME}",
    desc="साल का कर और पहले से भरा TDS, TCS और अग्रिम कर मिलाकर देखें: रिफंड मिलेगा या कर बाक़ी है, रिफंड पर कितना ब्याज बनता है, "
         "और रिफंड क्यों अटकता है।",
    blurb="पहले से भरे TDS, TCS और अग्रिम कर के सामने आपका कर: रिफंड या बाक़ी कर, रिफंड पर ब्याज, और रिफंड क्यों अटकता है।",
    h1="आयकर रिफंड का अनुमान",
    lede="साल के अपने कर को उससे मिलाएँ जो पहले ही भरा जा चुका है। आप देखेंगे कि रिफंड मिलेगा या कर अभी बाक़ी है, रिफंड पर कितना "
         "ब्याज बनता है, और आम तौर पर रिफंड किस वजह से अटकता है।",
    small="ब्याज सिर्फ़ TDS, TCS और अग्रिम कर के रिफंड पर निकाला गया है। स्व-आकलन कर (self-assessment tax) से बनने वाला रिफंड कम ही होता "
          "है और छोड़ दिया गया है। असली रिफंड और उसकी तारीख़ विभाग तय करता है। " + SHORT,
    secs=[("रिफंड कैसे निकलता है", [
        "<b>अपना कर पता करें:</b> साल की पूरी आय पर कर, 4% सेस के साथ। इसे ख़ुद डालें, या कैलकुलेटर को किसी भी व्यवस्था में आपकी आय से "
        "निकालने दें।",
        "<b>जो भरा जा चुका है उसे जोड़ें:</b> वेतन और दूसरी आय पर TDS (Form 26AS और AIS में दिखता है), TCS, अग्रिम कर और स्व-आकलन कर।",
        "<b>घटाएँ:</b> कर से ज़्यादा भरा है तो फ़र्क़ रिफंड के रूप में लौटता है। कम भरा है तो बाक़ी रकम रिटर्न भरने से पहले भरें।",
        "<b>ब्याज जोड़ें:</b> रिफंड पर हर महीने या महीने के हिस्से के लिए 0.5% साधारण ब्याज मिलता है। यह कब से गिना जाएगा, यह इस पर "
        "निर्भर है कि रिटर्न समय पर भरा था या नहीं।"]),
          ("रिफंड पर ब्याज", [
        "1961 के अधिनियम की धारा 244A, अब आयकर अधिनियम, 2025 की धारा 437, रिफंड पर साधारण ब्याज देती है। महीने का हिस्सा पूरा महीना गिना "
        "जाता है। यह ब्याज जिस साल मिलता है, उस साल की आय है और उस पर कर लगता है।",
        "रिटर्न अंतिम तारीख़ तक भरा: कर वर्ष के बाद 1 अप्रैल से (2025-26 के लिए 1 अप्रैल 2026) रिफंड मिलने के दिन तक, 0.5% महीना।",
        "रिटर्न अंतिम तारीख़ के बाद भरा: रिटर्न भरने के दिन से रिफंड मिलने के दिन तक, 0.5% महीना।",
        "रिफंड आपके कर के 10% से कम हो तो उस पर कोई ब्याज नहीं। आपकी वजह से हुई देरी, जैसे रिटर्न देर से सत्यापित (verify) करना, का "
        "ब्याज भी नहीं मिलता।"]),
          ("रिफंड क्यों अटकता है", [
        "<b>रिटर्न सत्यापित नहीं हुआ।</b> 30 दिन के भीतर ई-सत्यापन (e-verify) न हुआ रिटर्न भरा हुआ नहीं माना जाता।",
        "<b>बैंक खाता पहले से सत्यापित (pre-validated) नहीं।</b> रिफंड सिर्फ़ आपके नाम के उस खाते में जाता है जो आपके PAN से जुड़ा हो और "
        "पोर्टल पर सत्यापित हो। बंद खाता या ग़लत IFSC कोड हो तो रकम नहीं पहुँचती।",
        "<b>PAN और आधार जुड़े नहीं।</b> निष्क्रिय PAN से रिफंड रुक सकता है जब तक उसे जोड़ा न जाए।",
        "<b>आँकड़े मेल नहीं खाते।</b> रिटर्न का TDS Form 26AS में न दिखे, या AIS की आय रिटर्न में छूट जाए, तो रिफंड कट सकता है या नोटिस आ "
        "सकता है।",
        "<b>पुरानी माँग (demand)।</b> विभाग आपको लिखकर रिफंड को पुरानी माँग से समायोजित कर सकता है (1961 के अधिनियम की धारा 245, अब 438)। "
        "असहमत हों तो पोर्टल पर जवाब दें।",
        "<b>रिटर्न में कमी है या जाँच के लिए चुना गया।</b> नोटिस का जवाब उसकी तारीख़ तक दें।"]),
          ("रिफंड की स्थिति देखें", [
        "अपने PAN और पासवर्ड से ई-फ़ाइलिंग पोर्टल पर लॉग इन करें, फिर <span lang=\"en-IN\">e-File, Income Tax Returns, View Filed Returns</span> में जाकर रिटर्न "
        "खोलें। वहाँ दिखता है कि रिटर्न सत्यापित और प्रोसेस हुआ या नहीं, और रिफंड जारी हुआ या अटक गया।",
        "रिफंड के नाम पर फ़ोन करने वाले किसी को भी अपना पासवर्ड या OTP कभी न बताएँ।",
        "रिफंड नहीं पहुँचा तो पोर्टल पर Services, Refund Reissue में Create Refund Reissue Request से फिर से माँगें: सत्यापित खाता चुनें, "
        "ई-सत्यापन करें (आधार OTP, DSC या EVC) और Transaction ID सँभाल कर रखें।"])])

W = {
    "the date you filed": "रिटर्न भरने की तारीख़",
}

E = {
    # the form (tools/returns.py refund_form)
    "Your result": "आपका नतीजा", "Your tax for the year": "साल का आपका कर",
    "2025-26 is the year that ended on 31 March 2026": "2025-26 वह साल है जो 31 मार्च 2026 को ख़त्म हुआ",
    "Your tax for the year, with cess": "साल का आपका कर, सेस के साथ",
    "From your return or the tax payable line of your computation. Leave blank to work it out below":
        "आपके रिटर्न से, या हिसाब (computation) की देय कर वाली पंक्ति से। नीचे से निकालना हो तो खाली छोड़ें",
    "Work out my tax instead": "इसके बजाय मेरा कर निकालें", "Before the standard deduction": "मानक कटौती (standard deduction) से पहले",
    "Interest, rent after its 30% deduction, and the like": "ब्याज, 30% कटौती के बाद का किराया, वग़ैरह",
    "Deductions in the old regime": "पुरानी व्यवस्था में कटौतियाँ",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D वग़ैरह (अब धाराएँ 123 से 154); नई व्यवस्था में नहीं गिनी जातीं",
    "Your age on 31 March": "31 मार्च को आपकी उम्र", "60 and 80 change the old regime only": "60 और 80 की उम्र सिर्फ़ पुरानी व्यवस्था बदलती है",
    "What has already been paid": "जो पहले ही भरा जा चुका है", "TDS on your salary": "आपके वेतन पर TDS",
    "Form 130 (Form 16) and Form 26AS show it": "Form 130 (Form 16) और Form 26AS में दिखता है",
    "TDS on interest, rent and other income": "ब्याज, किराये और दूसरी आय पर TDS",
    "Banks, tenants, payers of dividends: see Form 26AS and the AIS": "बैंक, किरायेदार, लाभांश देने वाले: Form 26AS और AIS देखें",
    "Tax collected at source, on foreign remittances or an overseas tour package": "स्रोत पर वसूला गया कर, विदेश भेजे पैसे या विदेशी टूर पैकेज पर",
    "Paid in instalments during the year": "साल के दौरान किस्तों में भरा", "Self-assessment tax": "स्व-आकलन कर (self-assessment tax)",
    "Paid when you filed, with the challan": "रिटर्न भरते समय चालान से भरा",
    "Dates, for the interest on a refund": "तारीख़ें, रिफंड पर ब्याज के लिए", "Your return was filed": "आपका रिटर्न भरा गया",
    "Due dates: 31 July for salaried people, 31 August for non-audit business income":
        "अंतिम तारीख़ें: वेतन वालों के लिए 31 जुलाई, ऑडिट के बिना कारोबार की आय के लिए 31 अगस्त",
    "By the due date": "अंतिम तारीख़ तक", "After the due date": "अंतिम तारीख़ के बाद",
    "Date you filed": "जिस दिन आपने रिटर्न भरा", "Needed only if you filed late": "सिर्फ़ देर से भरा हो तो चाहिए",
    "Date the refund came, or you expect it": "जिस दिन रिफंड आया, या आने की उम्मीद है", "Interest runs to this day": "ब्याज इस दिन तक गिना जाता है",
    "Enter your tax and what has been paid to see the refund.": "रिफंड देखने के लिए अपना कर और भरी गई रकम डालें।",
    # results (static/t/ret-core.js R.refund)
    "Enter your tax for the year, or your income so the tax can be worked out, and then what has already been paid.":
        "साल का अपना कर डालें, या आय डालें ताकि कर निकाला जा सके, और फिर जो पहले से भरा जा चुका है।",
    "The refund date comes before the date you filed. Check the two dates.": "रिफंड की तारीख़ रिटर्न भरने की तारीख़ से पहले है। दोनों तारीख़ें जाँचें।",
    "No refund and no tax to pay": "न रिफंड, न भरने को कर",
    "Tax for the year, with cess": "साल का कर, सेस के साथ", "TDS (Form 16 / 130, Form 26AS)": "TDS (Form 16 / 130, Form 26AS में दिखा)",
    "Advance tax": "अग्रिम कर", "Total already paid": "अब तक कुल भरा", "Refund before interest": "ब्याज से पहले रिफंड",
    "Tax still to pay": "अभी भरने को कर", "Interest on the refund": "रिफंड पर ब्याज", "Refund with interest": "ब्याज के साथ रिफंड",
    "Add the dates to see the interest.": "ब्याज देखने के लिए तारीख़ें डालें।", "Add the date you filed.": "रिटर्न भरने की तारीख़ डालें।",
    "For a late return, interest is counted only from that date.": "देर से भरे रिटर्न पर ब्याज सिर्फ़ उसी तारीख़ से गिना जाता है।",
    "Pay before you file.": "रिटर्न से पहले भरें।",
    "Tax for the year": "साल का कर", "You entered your tax": "कर आपने डाला",
    "Add up what is already paid": "जो भरा जा चुका है उसे जोड़ें",
    "TDS, TCS, advance tax and self-assessment tax": "TDS, TCS, अग्रिम कर और स्व-आकलन कर",
    "Paid more than the tax: refund": "कर से ज़्यादा भरा: रिफंड", "Paid less than the tax: balance due": "कर से कम भरा: बाक़ी देय",
    "Paid exactly the tax": "ठीक कर जितना भरा", "Interest starts": "ब्याज कब से",
    "A return filed late counts from the day you filed it": "देर से भरे रिटर्न पर, रिटर्न भरने के दिन से गिना जाता है",
    "No interest": "कोई ब्याज नहीं", "Refund that earns interest": "जिस रिफंड पर ब्याज मिलता है",
    "Only TDS, TCS and advance tax are counted here": "यहाँ सिर्फ़ TDS, TCS और अग्रिम कर गिने गए हैं",
    "Interest": "ब्याज", "Your refund": "आपका रिफंड", "Paid less tax": "भरी रकम में से कर घटाकर",
    "interest 234 calculator": "234 ब्याज कैलकुलेटर",
    "Item": "मद", "Amount": "रकम", "Refund": "रिफंड", "Tax due": "देय कर", "TDS": "TDS", "TCS": "TCS",
}

P = [
    # refund-estimator (static/t/ret-core.js R.refund)
    (r"^The refund date is before interest starts \(" + D + r"\)\. Check the dates\.$",
     "रिफंड की तारीख़ ब्याज शुरू होने ($1) से पहले है। तारीख़ें जाँचें।"),
    (r"^Your refund: " + EM + A + EM2 + r"$", "आपका रिफंड: $1$2$3"),
    (r"^You owe " + EM + A + EM2 + r" more$", "आपको $1$2$3 और भरने हैं"),
    (r"^Your refund:$", "आपका रिफंड:"), (r"^You owe$", "आपको"), (r"^more$", "और भरने हैं"),
    (r"^You have paid " + A + r" against tax of " + A + r"\. The refund is under 10% of your tax, so no interest is added\.$",
     "आपने $2 के कर के सामने $1 भरे हैं। रिफंड आपके कर के 10% से कम है, इसलिए कोई ब्याज नहीं जुड़ता।"),
    (r"^You have paid " + A + r" against tax of " + A + r"\. Interest at 0\.5% a month for (\d+ months?) adds " + A + r"\.$",
     "आपने $2 के कर के सामने $1 भरे हैं। $3 के लिए 0.5% महीने का ब्याज $4 जोड़ता है।"),
    (r"^You have paid " + A + r" against tax of " + A + r"\. Interest adds about " + A + r" for every month it takes, counted from ([^<]+)\.$",
     "आपने $2 के कर के सामने $1 भरे हैं। रिफंड में लगने वाले हर महीने पर लगभग $3 ब्याज जुड़ता है, $4 से गिना जाता है।"),
    (r"^You have paid " + A + r" against tax of " + A + r"\.$", "आपने $2 के कर के सामने $1 भरे हैं।"),
    (r"^Tax of " + A + r" is more than the " + A + r" already paid\. Pay the rest before you file\.$",
     "$1 का कर पहले से भरे $2 से ज़्यादा है। बाक़ी रकम रिटर्न भरने से पहले भरें।"),
    (r"^What you have paid, " + A + r", matches your tax of " + A + r"\.$", "आपने जो भरा, $1, वह आपके $2 के कर के बराबर है।"),
    (r"^<b>Add the dates to see the interest\.</b> Interest is 0\.5% for every month or part of a month, so each month adds about " + A + r"\.$",
     "<b>ब्याज देखने के लिए तारीख़ें डालें।</b> ब्याज हर महीने या महीने के हिस्से का 0.5% है, यानी हर महीना लगभग $1 जोड़ता है।"),
    (r"^Interest is 0\.5% for every month or part of a month, so each month adds about " + A + r"\.$",
     "ब्याज हर महीने या महीने के हिस्से का 0.5% है, यानी हर महीना लगभग $1 जोड़ता है।"),
    (r"^<b>Pay before you file\.</b> Pay the balance through e-Pay Tax as self-assessment tax and put the challan in your return\. If " + A
     + r" or more is due after TDS, interest under sections 234B and 234C may apply: try the " + LNK + r"interest 234 calculator</a>\.$",
     "<b>रिटर्न से पहले भरें।</b> बाक़ी रकम e-Pay Tax से स्व-आकलन कर के रूप में भरें और चालान अपने रिटर्न में डालें। TDS के बाद $1 या "
     "ज़्यादा बाक़ी हो तो धारा 234B और 234C का ब्याज लग सकता है: $2234 ब्याज कैलकुलेटर</a> आज़माएँ।"),
    (r"^Pay the balance through e-Pay Tax as self-assessment tax and put the challan in your return\. If " + A
     + r" or more is due after TDS, interest under sections 234B and 234C may apply: try the$",
     "बाक़ी रकम e-Pay Tax से स्व-आकलन कर के रूप में भरें और चालान अपने रिटर्न में डालें। TDS के बाद $1 या ज़्यादा बाक़ी हो तो धारा 234B और "
     "234C का ब्याज लग सकता है: आज़माएँ"),
    (r"^<b>Add the date you filed\.</b> For a late return, interest is counted only from that date\.$",
     "<b>रिटर्न भरने की तारीख़ डालें।</b> देर से भरे रिटर्न पर ब्याज सिर्फ़ उसी तारीख़ से गिना जाता है।"),
    (r"^Worked out in the (new|old) regime: taxable income " + A + r"$", "$1 व्यवस्था में निकाला गया: कर योग्य आय $2"),
    (r"^Paid " + A + r" less tax " + A + r"$", "भरे $1 में से कर $2 घटाकर"),
    (r"^A return filed by the due date counts from 1 April after the tax year, here " + D + r"$",
     "अंतिम तारीख़ तक भरे रिटर्न पर, कर वर्ष के बाद 1 अप्रैल से गिना जाता है, यहाँ $1"),
    (r"^The refund is under 10% of the tax \(" + A + r"\)$", "रिफंड कर के 10% ($1) से कम है"),
    (r"^0\.5% × (\d+) months × " + A + r"$", "0.5% × $1 महीने × $2"),
    (r"^Paid less tax; the " + A + r" of interest comes on top$", "भरी रकम में से कर घटाकर; $1 का ब्याज इसके ऊपर आता है"),
    (r"^Interest on a refund is taxable in the year you receive it\. Check your refund status on the " + LNK + r"e-filing portal</a> under e-File, Income Tax Returns, View Filed Returns; never share your password or OTP with anyone who calls about a refund\.$",
     "रिफंड पर मिला ब्याज उसी साल की आय है जिसमें वह मिलता है, और उस पर कर लगता है। रिफंड की स्थिति $1ई-फ़ाइलिंग पोर्टल</a> पर "
     "<span lang=\"en-IN\">e-File, Income Tax Returns, View Filed Returns</span> में देखें; रिफंड के नाम पर फ़ोन करने वाले किसी को भी अपना पासवर्ड या OTP कभी न बताएँ।"),
    (r"^Interest on a refund is taxable in the year you receive it\. Check your refund status on the$",
     "रिफंड पर मिला ब्याज उसी साल की आय है जिसमें वह मिलता है, और उस पर कर लगता है। रिफंड की स्थिति यहाँ देखें:"),
    (r"^under e-File, Income Tax Returns, View Filed Returns; never share your password or OTP with anyone who calls about a refund\.$",
     "पर, e-File, Income Tax Returns, View Filed Returns में; रिफंड के नाम पर फ़ोन करने वाले किसी को भी अपना पासवर्ड या OTP कभी न बताएँ।"),
    (r"^My estimated income tax refund for (\d{4}-\d{2}): " + A + r"\.$", "$1 का मेरा अनुमानित आयकर रिफंड: $2।"),
    (r"^My income tax for (\d{4}-\d{2}): " + A + r" to pay\.$", "$1 का मेरा आयकर: $2 भरने हैं।"),
    (r"^My income tax for (\d{4}-\d{2}): nothing to pay or get back\.$", "$1 का मेरा आयकर: न कुछ भरना, न कुछ वापस मिलना।"),
]


def _plain(pats):
    """Tag-less copies of the patterns with a link (Copy result and WhatsApp strip the tags): the link's group stays,
    empty, so the template's numbers still fit."""
    out = []
    for rx, tpl in pats:
        if LNK in rx:
            out.append((rx.replace(LNK, "()").replace("</a>", ""), tpl.replace("</a>", "")))
    return out

P += _plain(P)
