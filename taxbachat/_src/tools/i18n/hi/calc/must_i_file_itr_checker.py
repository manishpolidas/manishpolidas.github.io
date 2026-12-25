"""Hindi page hi/must-i-file-itr-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/must_file.py (the form), static/t/must-file.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, LNK, RS

PAGE = dict(
    name="क्या मुझे ITR भरना ज़रूरी है?",
    title=f"क्या मुझे आयकर रिटर्न (ITR) भरना ज़रूरी है? जाँचें, हिन्दी में | {C.SITE_NAME}",
    desc="आय छूट की सीमा से कम है? देखें कि कोई जमा, बिजली का बिल, विदेश यात्रा, TDS या विदेशी संपत्ति फिर भी रिटर्न भरना ज़रूरी बनाती है या नहीं।",
    blurb="आय सीमा से कम हो, तब भी जमा, बिल, यात्रा, TDS या विदेशी संपत्ति से रिटर्न ज़रूरी हो सकता है; और कब भरना फ़ायदेमंद है।",
    h1="क्या मुझे आयकर रिटर्न भरना ज़रूरी है?",
    lede="अपनी आय और साल की कुछ बातें डालें। आपको दिखेगा कि मूल छूट सीमा (basic exemption) से कम आय होने पर भी रिटर्न भरना ज़रूरी है या "
         "नहीं, कौन सी शर्तें लागू होती हैं और किस स्तर पर, और रिफ़ंड या घाटे के लिए रिटर्न भरना फिर भी फ़ायदेमंद है या नहीं।",
    small="मूल छूट सीमा इस साइट के स्लैब आँकड़ों से ली गई है, ऊपर चुने कर वर्ष के लिए। बाक़ी स्तर वे हैं जो 1961 के अधिनियम (section 139(1) का "
          "सातवाँ परंतुक और Rule 12AB) के तहत आम तौर पर बताए जाते हैं; आयकर अधिनियम, 2025 और नियम, 2026 में इनकी जगह यहाँ पक्की नहीं की गई है। "
          "ई-फ़ाइलिंग पोर्टल पर जाँचें। " + SHORT,
    secs=[("यह पन्ना कौन सी शर्तें जाँचता है", [
        "कटौतियों से पहले की कुल आय मूल छूट सीमा से ज़्यादा: सीमा आपकी कर व्यवस्था, उम्र और निवास से तय होती है।",
        "बचत और चालू खातों में साल भर में जमा रकम, बिजली के बिल, विदेश यात्रा का ख़र्च, और TDS व TCS मिलाकर: हर एक का स्तर नतीजे में दिखता है।",
        "कारोबार का टर्नओवर और पेशे की कुल प्राप्तियाँ (gross receipts), अगर आपका कारोबार या पेशा है।",
        "भारत के बाहर कोई संपत्ति, या विदेशी खाते पर हस्ताक्षर का अधिकार (निवासियों के लिए), किसी भी रकम का।",
        "आय वाली शर्त के सिवा हर स्तर “बताई गई सीमा, ई-फ़ाइलिंग पोर्टल पर जाँचें” के रूप में दिखाया गया है।"]),
          ("भरोसा करने से पहले", [
        "आय 80C और 80D जैसी कटौतियों से पहले गिनी जाती है। छूट (rebate) से कर शून्य हो जाए, तब भी रिटर्न भरने का दायित्व नहीं हटता।",
        "2025 के अधिनियम ने रिटर्न भरने का नियम section 263 में रखा है; ये स्तर अब कहाँ हैं, यह पन्ना पक्का नहीं कर पाया है।",
        "डायरेक्टर होना या असूचीबद्ध (unlisted) शेयर रखना जाँचने की बात के रूप में दिखाया गया है, रिटर्न के दायित्व के रूप में नहीं। पर ऐसे लोग, "
        "और भारत के बाहर संपत्ति वाले, ITR-1 नहीं भर सकते।",
        "75 या ज़्यादा उम्र में, सिर्फ़ पेंशन और उसी बैंक के ब्याज वाली आय हो, तो शायद रिटर्न भरना ज़रूरी न हो।"]),
          ("सवाल", [
        "<b>छूट (rebate) से मेरा कर शून्य है। क्या रिटर्न भरना है?</b> हाँ, अगर कटौतियों से पहले की आय मूल छूट सीमा से ज़्यादा है। छूट कर हटाती है, रिटर्न का दायित्व नहीं।",
        "<b>मैं NRI हूँ और भारत में कोई आय नहीं। क्या रिटर्न भरना है?</b> आम तौर पर नहीं, जब तक यहाँ की कोई शर्त लागू न हो। विदेशी संपत्ति वाली शर्त सिर्फ़ निवासियों के लिए है।",
        "<b>क्या मेरे आँकड़े कहीं भेजे जाते हैं?</b> नहीं। जाँच आपके ब्राउज़र में होती है; कुछ अपलोड नहीं होता।"])])

W = {"resident": "निवासी", "non-resident": "अनिवासी", "60 to 79": "60 से 79", "80 or more": "80 या ज़्यादा"}

E = {
    # what static/t/must-file.js writes
    "Enter your income or a fact about the year.": "अपनी आय या साल की कोई बात डालें।",
    "Basic exemption used": "ली गई मूल छूट सीमा", "Income before deductions": "कटौतियों से पहले की आय",
    "Compulsory triggers": "अनिवार्य शर्तें",
    "You must file because": "आपको रिटर्न भरना है, क्योंकि", "Worth filing, or worth checking": "भरना फ़ायदेमंद है, या जाँचने लायक",
    "<em>You must file</em>": "<em>आपको रिटर्न भरना है</em>", "You must file": "आपको रिटर्न भरना है",
    "Filing is still worth it": "रिटर्न भरना फिर भी फ़ायदेमंद है",
    "You probably don't have to file": "शायद आपको रिटर्न भरना ज़रूरी नहीं", "You probably don’t have to file": "शायद आपको रिटर्न भरना ज़रूरी नहीं",
    "Do you have to file?": "क्या आपको रिटर्न भरना है?", "<em>Filing is still worth it</em>": "<em>रिटर्न भरना फिर भी फ़ायदेमंद है</em>",
    "<em>You probably don't have to</em> file": "<em>शायद आपको रिटर्न भरना</em> ज़रूरी नहीं",
    "<em>You probably don’t have to</em> file": "<em>शायद आपको रिटर्न भरना</em> ज़रूरी नहीं",
    "1 trigger for a compulsory return apply.": "अनिवार्य रिटर्न की 1 शर्त लागू होती है।",
    "No compulsory trigger found in what you entered, but a return helps you.": "आपके डाले आँकड़ों में कोई अनिवार्य शर्त नहीं मिली, पर रिटर्न भरने से आपको फ़ायदा है।",
    "No trigger found in what you entered.": "आपके डाले आँकड़ों में कोई शर्त नहीं मिली।",
    "No trigger found in what you entered. As a non-resident, the foreign-asset trigger does not apply; check other Indian income or tax deducted on the e-filing portal.":
        "आपके डाले आँकड़ों में कोई शर्त नहीं मिली। अनिवासी होने से विदेशी संपत्ति वाली शर्त लागू नहीं होती; भारत की अन्य आय या कटा कर ई-फ़ाइलिंग पोर्टल पर जाँचें।",
    "Information, not advice. Levels marked \"reported threshold\" are not confirmed for the Income-tax Act, 2025; check the e-filing portal. Nothing you enter leaves this browser.":
        "यह जानकारी है, सलाह नहीं। “बताई गई सीमा” वाले स्तर आयकर अधिनियम, 2025 के लिए पक्के नहीं हैं; ई-फ़ाइलिंग पोर्टल पर जाँचें। आपका डाला कुछ भी इस ब्राउज़र से बाहर नहीं जाता।",
    "Information, not advice. Levels marked “reported threshold” are not confirmed for the Income-tax Act, 2025; check the e-filing portal. Nothing you enter leaves this browser.":
        "यह जानकारी है, सलाह नहीं। “बताई गई सीमा” वाले स्तर आयकर अधिनियम, 2025 के लिए पक्के नहीं हैं; ई-फ़ाइलिंग पोर्टल पर जाँचें। आपका डाला कुछ भी इस ब्राउज़र से बाहर नहीं जाता।",
    "<small>(reported threshold, check the e-filing portal)</small>": "<small>(बताई गई सीमा, ई-फ़ाइलिंग पोर्टल पर जाँचें)</small>",
    "(reported threshold, check the e-filing portal)": "(बताई गई सीमा, ई-फ़ाइलिंग पोर्टल पर जाँचें)",
    "Next:": "आगे:", "which ITR form": "कौन सा ITR फ़ॉर्म", "pre-filing checklist": "रिटर्न से पहले की जाँच-सूची",
    "tax notice risk checker": "कर नोटिस जोखिम जाँच", "first job tax calculator": "पहली नौकरी कर कैलकुलेटर",
    "Belated return": "विलंबित रिटर्न", "late filing fee": "देर से भरने का शुल्क",
    "Refund estimator": "रिफ़ंड अनुमान", "claiming a TDS refund": "TDS रिफ़ंड लेना", "Loss carry-forward register": "घाटा आगे ले जाने का रजिस्टर",
    "Schedule FA helper": "Schedule FA सहायक",
    "Director of a company": "कंपनी का डायरेक्टर", "Unlisted equity shares": "असूचीबद्ध इक्विटी शेयर",
    "Age during the year": "साल के दौरान उम्र",
    "Below 60": "60 से कम",
    "80 or more": "80 या ज़्यादा",
    "Residence": "निवास",
    "Not sure? The NRI status checker works it out": "पक्का नहीं? NRI स्थिति जाँच इसे बताती है",
    "Total income before deductions": "कटौतियों से पहले की कुल आय",
    "₹ a year: salary, interest, rent, gains and the rest, before 80C, 80D and the like (now sections 123 to 154)": "₹ सालाना: वेतन, ब्याज, किराया, लाभ और बाक़ी, 80C, 80D जैसी कटौतियों से पहले (अब sections 123 से 154)",
    "Money moved in the year": "साल में पैसों का लेन-देन",
    "Deposited in savings accounts": "बचत खातों में जमा",
    "₹, all your savings accounts together": "₹, आपके सभी बचत खाते मिलाकर",
    "Deposited in current accounts": "चालू खातों में जमा",
    "₹, all your current accounts together": "₹, आपके सभी चालू खाते मिलाकर",
    "Electricity bills you paid": "चुकाए बिजली बिल",
    "₹ in the year": "₹ साल में",
    "Spent on foreign travel": "विदेश यात्रा पर ख़र्च",
    "₹, for yourself or anyone else": "₹, अपने या किसी और के लिए",
    "TDS and TCS together": "TDS और TCS मिलाकर",
    "₹, from Form 26AS or your AIS": "₹, Form 26AS या आपके AIS से",
    "Business turnover": "कारोबार का टर्नओवर",
    "₹ sales or turnover in the year": "₹ साल की बिक्री या टर्नओवर",
    "Professional gross receipts": "पेशे की कुल प्राप्तियाँ",
    "₹ fees received in the year": "₹ साल में मिली फ़ीस",
    "Other facts": "अन्य बातें",
    "I hold an asset outside India, or can sign for a foreign account": "भारत के बाहर मेरी संपत्ति है, या मैं किसी विदेशी खाते पर हस्ताक्षर कर सकता हूँ",
    "Residents": "निवासी",
    "I was a director of a company": "मैं किसी कंपनी का डायरेक्टर था",
    "I held unlisted equity shares": "मेरे पास असूचीबद्ध इक्विटी शेयर थे",
    "Tax was deducted that I want back as a refund": "कर कटा है जो मैं रिफ़ंड के रूप में वापस चाहता हूँ",
    "I have a loss I want to carry forward": "मेरा घाटा है जिसे मैं आगे ले जाना चाहता हूँ",
    "Do you have to file?": "क्या आपको रिटर्न भरना है?",
}

# the "Next:" line: six links, each kept with its own text (a template can use only $1 to $9)
_NEXT = (LNK + r"which ITR form</a>, " + LNK + r"pre-filing checklist</a>, " + LNK + r"tax notice risk checker</a>, " + LNK
         + r"first job tax calculator</a>\. Missed the due date\? " + LNK + r"Belated return</a> and the " + LNK + r"late filing fee</a>\.")
_NEXT_HI = ("$1कौन सा ITR फ़ॉर्म</a>, $2रिटर्न से पहले की जाँच-सूची</a>, $3कर नोटिस जोखिम जाँच</a>, $4पहली नौकरी कर कैलकुलेटर</a>। "
            "अंतिम तारीख़ निकल गई? $5विलंबित रिटर्न</a> और $6देर से भरने का शुल्क</a>।")

P = [
    # must-file.js: the result lines (each <li> whole: "<b>title</b>: why")
    (r"^(\d+) triggers for a compulsory return apply\.$", "अनिवार्य रिटर्न की $1 शर्तें लागू होती हैं।"),
    (r"^<p class=\"nx\"><b>Next:</b> " + _NEXT + r"</p>$", "<p class=\"nx\"><b>आगे:</b> " + _NEXT_HI + "</p>"),
    (r"^<b>Next:</b> " + _NEXT + r"$", "<b>आगे:</b> " + _NEXT_HI),
    (r"^Next: which ITR form, pre-filing checklist, tax notice risk checker, first job tax calculator\. Missed the due date\? Belated return and the late filing fee\.$",
     "आगे: कौन सा ITR फ़ॉर्म, रिटर्न से पहले की जाँच-सूची, कर नोटिस जोखिम जाँच, पहली नौकरी कर कैलकुलेटर। अंतिम तारीख़ निकल गई? विलंबित रिटर्न और देर से भरने का शुल्क।"),
    (r"^<b>Income above the basic exemption</b>: Your income before deductions, " + A + r", is above the basic exemption of " + A
     + r" \((new|old) regime, (resident|non-resident), age (80 or more|60 to 79)\)\. A rebate that makes the tax nil does not remove the duty to file\.$",
     "<b>मूल छूट सीमा से ज़्यादा आय</b>: कटौतियों से पहले आपकी आय, $1, मूल छूट सीमा $2 से ज़्यादा है ($3 व्यवस्था, $4, उम्र $5)। छूट (rebate) से कर शून्य हो जाए, तब भी रिटर्न भरने का दायित्व नहीं हटता।"),
    (r"^<b>Income above the basic exemption</b>: Your income before deductions, " + A + r", is above the basic exemption of " + A
     + r" \((new|old) regime, (resident|non-resident)\)\. A rebate that makes the tax nil does not remove the duty to file\.$",
     "<b>मूल छूट सीमा से ज़्यादा आय</b>: कटौतियों से पहले आपकी आय, $1, मूल छूट सीमा $2 से ज़्यादा है ($3 व्यवस्था, $4)। छूट (rebate) से कर शून्य हो जाए, तब भी रिटर्न भरने का दायित्व नहीं हटता।"),
    (r"^<b>Savings account deposits of " + RS + r" or more</b>: You deposited " + A + r" in savings accounts\. Level: " + RS
     + r" or more in the year <small>\(reported threshold, check the e-filing portal\)</small>\.$",
     "<b>बचत खातों में $1 या ज़्यादा जमा</b>: आपने बचत खातों में $2 जमा किए। स्तर: साल में $3 या ज़्यादा <small>(बताई गई सीमा, ई-फ़ाइलिंग पोर्टल पर जाँचें)</small>।"),
    (r"^<b>Current account deposits above " + RS + r"</b>: You deposited " + A + r" in current accounts\. Level: more than " + RS
     + r" in the year <small>\(reported threshold, check the e-filing portal\)</small>\.$",
     "<b>चालू खातों में $1 से ज़्यादा जमा</b>: आपने चालू खातों में $2 जमा किए। स्तर: साल में $3 से ज़्यादा <small>(बताई गई सीमा, ई-फ़ाइलिंग पोर्टल पर जाँचें)</small>।"),
    (r"^<b>Electricity bills above " + RS + r"</b>: You paid " + A + r" for electricity\. Level: more than " + RS
     + r" in the year <small>\(reported threshold, check the e-filing portal\)</small>\.$",
     "<b>बिजली के बिल $1 से ज़्यादा</b>: आपने बिजली पर $2 चुकाए। स्तर: साल में $3 से ज़्यादा <small>(बताई गई सीमा, ई-फ़ाइलिंग पोर्टल पर जाँचें)</small>।"),
    (r"^<b>Foreign travel above " + RS + r"</b>: You spent " + A + r" on foreign travel, for yourself or another person\. Level: more than " + RS
     + r" <small>\(reported threshold, check the e-filing portal\)</small>\.$",
     "<b>विदेश यात्रा पर $1 से ज़्यादा</b>: आपने अपने या किसी और के लिए विदेश यात्रा पर $2 ख़र्च किए। स्तर: $3 से ज़्यादा <small>(बताई गई सीमा, ई-फ़ाइलिंग पोर्टल पर जाँचें)</small>।"),
    (r"^<b>TDS and TCS of " + A + r" or more</b>: Tax of " + A + r" was deducted or collected\. Level: " + A
     + r" or more for a resident aged 60 or more <small>\(reported threshold, check the e-filing portal\)</small>\.$",
     "<b>$1 या ज़्यादा TDS और TCS</b>: $2 कर काटा या वसूला गया। स्तर: 60 या ज़्यादा उम्र के निवासी के लिए $3 या ज़्यादा <small>(बताई गई सीमा, ई-फ़ाइलिंग पोर्टल पर जाँचें)</small>।"),
    (r"^<b>TDS and TCS of " + A + r" or more</b>: Tax of " + A + r" was deducted or collected\. Level: " + A
     + r" or more \(" + A + r" for a resident aged 60 or more\) <small>\(reported threshold, check the e-filing portal\)</small>\.$",
     "<b>$1 या ज़्यादा TDS और TCS</b>: $2 कर काटा या वसूला गया। स्तर: $3 या ज़्यादा (60 या ज़्यादा उम्र के निवासी के लिए $4) <small>(बताई गई सीमा, ई-फ़ाइलिंग पोर्टल पर जाँचें)</small>।"),
    (r"^<b>Business turnover above " + RS + r"</b>: Your turnover was " + A + r"\. Level: more than " + RS
     + r" <small>\(reported threshold, check the e-filing portal\)</small>\.$",
     "<b>कारोबार का टर्नओवर $1 से ज़्यादा</b>: आपका टर्नओवर $2 था। स्तर: $3 से ज़्यादा <small>(बताई गई सीमा, ई-फ़ाइलिंग पोर्टल पर जाँचें)</small>।"),
    (r"^<b>Professional receipts above " + RS + r"</b>: Your gross receipts were " + A + r"\. Level: more than " + RS
     + r" <small>\(reported threshold, check the e-filing portal\)</small>\.$",
     "<b>पेशे की प्राप्तियाँ $1 से ज़्यादा</b>: आपकी कुल प्राप्तियाँ $2 थीं। स्तर: $3 से ज़्यादा <small>(बताई गई सीमा, ई-फ़ाइलिंग पोर्टल पर जाँचें)</small>।"),
    (r"^<b>Foreign asset or signing authority</b>: A resident with an asset outside India, or signing authority for a foreign account, must file and fill Schedule FA, whatever the income "
     r"<small>\(reported, check the e-filing portal; not ordinarily residents may be outside this\)</small>\. " + LNK + r"Schedule FA helper(</a>)\. ?(.*)$",
     "<b>विदेशी संपत्ति या हस्ताक्षर का अधिकार</b>: भारत के बाहर संपत्ति, या विदेशी खाते पर हस्ताक्षर का अधिकार रखने वाले निवासी को आय कितनी भी हो, रिटर्न भरना "
     "और Schedule FA भरना है <small>(बताया गया, ई-फ़ाइलिंग पोर्टल पर जाँचें; साधारण निवासी नहीं (RNOR) वाले शायद इसके बाहर हैं)</small>। $1Schedule FA सहायक$2। $3"),
    (r"^<b>You cannot use ITR-1 \(the simplest form\)</b>; see " + LNK + r"which ITR form(</a>) <small>\(confirmed: e-filing portal, ITR applicability page\)</small>\. ?(.*)$",
     "<b>आप ITR-1 (सबसे सरल फ़ॉर्म) नहीं भर सकते</b>; देखें: $1कौन सा ITR फ़ॉर्म$2 <small>(पक्का: ई-फ़ाइलिंग पोर्टल, ITR लागू होने वाला पन्ना)</small>। $3"),
    (r"^It also rules out ITR-4\.$", "इससे ITR-4 भी बाहर हो जाता है।"),
    (r"^<b>(Director of a company|Unlisted equity shares)</b>: Worth checking: as far as this page can confirm, this alone does not make filing compulsory\. ?(.*)$",
     "<b>$1</b>: जाँचने लायक: जहाँ तक यह पन्ना पक्का कर सकता है, सिर्फ़ इससे रिटर्न भरना अनिवार्य नहीं होता। $2"),
    (r"^<b>You want a refund</b>: Tax deducted comes back only through a return\. " + LNK + r"Refund estimator(</a>) and " + LNK + r"claiming a TDS refund(</a>)\.$",
     "<b>आप रिफ़ंड चाहते हैं</b>: कटा कर सिर्फ़ रिटर्न से वापस मिलता है। $1रिफ़ंड अनुमान$2 और $3TDS रिफ़ंड लेना$4।"),
    (r"^<b>Tax was deducted</b>: If more tax was deducted \(" + A + r"\) than you owe, a return is the only way to get it back\. " + LNK + r"Refund estimator(</a>)\.$",
     "<b>कर कटा है</b>: अगर आपके देय कर से ज़्यादा कर कटा ($1), तो उसे वापस पाने का एक ही रास्ता रिटर्न है। $2रिफ़ंड अनुमान$3।"),
    (r"^<b>A loss to carry forward</b>: A loss carries forward only in a return filed by the due date\. " + LNK + r"Loss carry-forward register(</a>)\.$",
     "<b>आगे ले जाने वाला घाटा</b>: घाटा सिर्फ़ अंतिम तारीख़ तक भरे रिटर्न में आगे जाता है। $1घाटा आगे ले जाने का रजिस्टर$2।"),
]
