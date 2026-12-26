"""Hindi page hi/late-filing-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/returns.py (the form, late_form), static/t/ret-core.js (R.late, R.noFee, R.interest423).
Amounts and dates in the results come through the patterns (A, D), never typed here."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, LNK

PAGE = dict(
    name="देर से रिटर्न भरने की फ़ीस और ब्याज",
    title=f"देर से ITR भरने की लेट फ़ीस और ब्याज कैलकुलेटर, हिन्दी में | {C.SITE_NAME}",
    desc="अंतिम तारीख़ के बाद रिटर्न भरा? लेट फ़ीस, बकाया कर पर हर महीने 1% ब्याज, देर से भरे रिटर्न की आख़िरी तारीख़ और देर से "
         "भरने पर क्या छूटता है, देखें।",
    blurb="अंतिम तारीख़ के बाद रिटर्न: लेट फ़ीस, 1% महीने का ब्याज, देर से भरे रिटर्न की आख़िरी तारीख़, और क्या छूट जाता है।",
    h1="देर से रिटर्न भरने की फ़ीस और ब्याज का कैलकुलेटर",
    lede="अंतिम तारीख़ के बाद रिटर्न भरें तो लेट फ़ीस लगती है, और जो कर अभी बाक़ी है उस पर हर महीने 1% ब्याज। देखें कि आपकी तारीख़ पर "
         "कितना बनता है, और रुकने से कितना बढ़ता है, और देर से भरे रिटर्न में और क्या छूट जाता है।",
    small="ब्याज उस कर पर है जो TDS और अग्रिम कर के बाद बचा, ₹100 के गुणज तक नीचे करके, अंतिम तारीख़ के अगले दिन से हर महीने या महीने के "
          "हिस्से के लिए। फ़ीस कुल आय पर तय होती है, और शून्य होती है जब वह आय नई व्यवस्था की मूल छूट से ज़्यादा नहीं और आपने “मुझे "
          "वैसे भी रिटर्न भरना था” नहीं चुना (रिटर्न भरना ज़रूरी है या नहीं, यह 80C जैसी कटौतियों से पहले की आय पर देखा जाता है)। "
          "2025-26 के ऑडिट मामलों की अंतिम तारीख़ बढ़ाकर 21 नवंबर 2026 की गई है, और ब्याज के लिए भी यही ली गई है: Circular 07/2026 "
          "इसके लिए कोई अपवाद नहीं बताता (यह हमारी समझ है)। " + SHORT,
    secs=[("देर से भरने की क़ीमत", [
        "<b>लेट फ़ीस:</b> कुल आय ₹5 लाख या कम हो तो ₹1,000, ज़्यादा हो तो ₹5,000। आयकर अधिनियम, 2025 की धारा 428(a) (1961 के अधिनियम "
        "की धारा 234F)। फ़ीस उस व्यक्ति पर है जिसे रिटर्न भरना ज़रूरी था, इसलिए आय छूट की सीमा से कम थी और रिटर्न ज़रूरी नहीं था, "
        "तो फ़ीस नहीं लगती और कैलकुलेटर ₹0 दिखाता है।",
        "आगे ले जाने लायक़ घाटा, विदेश में संपत्ति, या तय सीमा से ज़्यादा जमा, बिल, यात्रा या TDS हो तो छूट की सीमा से कम आय पर भी "
        "रिटर्न ज़रूरी हो जाता है: तब “मुझे वैसे भी रिटर्न भरना था” चुनें।",
        "<b>बकाया कर पर ब्याज:</b> अंतिम तारीख़ तक न भरे कर पर हर महीने या महीने के हिस्से का 1%, अंतिम तारीख़ के अगले दिन से रिटर्न "
        "भरने के दिन तक: धारा 423, पहले 234A। रिटर्न से पहले भरा स्व-आकलन कर (self-assessment tax) उस हिस्से पर ब्याज भरने के दिन से "
        "रोक देता है।",
        "<b>क्या छूटता है:</b> ज़्यादातर घाटे आगे नहीं ले जाए जा सकते, कारोबार की आय न हो तो पुरानी व्यवस्था चली जाती है, और रिफंड पर "
        "ब्याज सिर्फ़ रिटर्न भरने के दिन से मिलता है।"]),
          ("अंतिम तारीख़ और देर से भरे रिटर्न की आख़िरी तारीख़", [
        "कर वर्ष 2025-26: रिटर्न 31 जुलाई 2026 तक (ऑडिट के बिना कारोबार के लिए 31 अगस्त 2026; ऑडिट वाले मामलों में 21 नवंबर 2026)। "
        "देर से भरा रिटर्न (belated return) 31 दिसंबर 2026 तक, संशोधित रिटर्न (revised return) 31 मार्च 2027 तक।",
        "कर वर्ष 2026-27: रिटर्न 31 जुलाई 2027 तक (ऑडिट के बिना कारोबार के लिए 31 अगस्त 2027; ऑडिट वाले मामलों में 31 अक्टूबर 2027)। "
        "देर से भरा रिटर्न 31 दिसंबर 2027 तक, संशोधित रिटर्न 31 मार्च 2028 तक।",
        "देर से भरा रिटर्न कर वर्ष ख़त्म होने के नौ महीने बाद तक भरा जा सकता है। उसके बाद सिर्फ़ अपडेटेड रिटर्न (ITR-U) बचता है, "
        "जिसमें कर के ऊपर 25% या ज़्यादा लगता है।"]),
          ("देर से भरे रिटर्न में क्या छूट जाता है", [
        "पुरानी व्यवस्था (कारोबार की आय न हो तो): समय पर भरे रिटर्न में चुनी जा सकती है; देर से भरे रिटर्न में नहीं, सिर्फ़ नई व्यवस्था।",
        "कारोबार और पूँजीगत घाटा: समय पर भरें तो आठ साल तक आगे ले जा सकते हैं; देर से भरें तो नहीं।",
        "किराये पर दिए मकान का घाटा: पुरानी व्यवस्था में देर से भरने पर भी आगे जाता है; नई व्यवस्था में कभी नहीं।",
        "रिफंड पर ब्याज: समय पर भरें तो 1 अप्रैल से; देर से भरें तो रिटर्न भरने के दिन से।"]),
          ("सवाल", [
        "<b>कोई कर बाक़ी न हो तो भी फ़ीस लगेगी?</b> फ़ीस देर से भरने की है, कर बाक़ी हो या न हो। आय छूट की सीमा से कम थी और रिटर्न "
        "ज़रूरी नहीं था, तो फ़ीस नहीं।",
        "<b>मुझे रिफंड मिलना है। क्या फिर भी फ़ीस भरनी होगी?</b> हाँ। रिफंड पर ब्याज भी सिर्फ़ रिटर्न भरने के दिन से मिलेगा।",
        "<b>देर से भरे रिटर्न में कटौतियाँ मिलेंगी?</b> हाँ, 80C और 80D (अब धाराएँ 123 और 126) जैसी ज़्यादातर कटौतियाँ मिलती हैं। जो "
        "छूटता है वह पुरानी व्यवस्था ख़ुद है, अगर कारोबार की आय नहीं, और कुछ घाटों को आगे ले जाना।",
        "<b>आख़िरी तारीख़ निकल गई। अब क्या?</b> अपडेटेड रिटर्न भरें, जिसमें ज़्यादा कर लगता है।"])])

_KIND = r"(salary, pension, interest or gains|business income without audit|business income with audit)"

W = {
    "salary, pension, interest or gains": "वेतन, पेंशन, ब्याज या लाभ", "business income without audit": "ऑडिट के बिना कारोबार की आय",
    "business income with audit": "ऑडिट वाली कारोबार की आय",
}

E = {
    # the form (tools/returns.py late_form)
    "Your result": "आपका नतीजा", "Your return": "आपका रिटर्न", "Your income": "आपकी आय",
    "Salary etc.": "वेतन वग़ैरह", "Business": "कारोबार", "Audit": "ऑडिट",
    "Salary, interest or gains: 31 July. Business without audit: 31 August. Business with audit: 31 October":
        "वेतन, ब्याज या लाभ: 31 जुलाई। ऑडिट के बिना कारोबार: 31 अगस्त। ऑडिट वाला कारोबार: 31 अक्टूबर",
    "Your total income for the year": "साल की आपकी कुल आय",
    "After deductions. It decides whether the fee is ₹1,000 or ₹5,000": "कटौतियों के बाद। इसी से तय होता है कि फ़ीस ₹1,000 है या ₹5,000",
    "I had to file anyway": "मुझे वैसे भी रिटर्न भरना था",
    "Tick if your income was below the exemption but a loss to carry forward, an asset abroad, or deposits, bills, travel or TDS above the reported limits made the return compulsory":
        "चुनें, अगर आय छूट की सीमा से कम थी पर आगे ले जाने लायक़ घाटा, विदेश में संपत्ति, या तय सीमा से ज़्यादा जमा, बिल, यात्रा या TDS "
        "की वजह से रिटर्न ज़रूरी था",
    "Tax still unpaid at the due date": "अंतिम तारीख़ पर बकाया कर",
    "Your tax less TDS and advance tax. Nil if those covered it all": "आपका कर, TDS और अग्रिम कर घटाकर। इनसे पूरा भर गया हो तो शून्य",
    "Date you will file": "जिस दिन आप रिटर्न भरेंगे", "Blank is today": "खाली छोड़ें तो आज की तारीख़",
    "Tax paid before you file, and what you could lose": "रिटर्न से पहले भरा कर, और क्या छूट सकता है",
    "Self-assessment tax you paid before filing": "रिटर्न से पहले भरा स्व-आकलन कर (self-assessment tax)",
    "Date you paid it": "जिस दिन आपने भरा",
    "A loss from business or capital gains to carry forward": "आगे ले जाने वाला कारोबार या पूँजीगत लाभ का घाटा",
    "The loss you would report this year": "इस साल रिटर्न में दिखाया जाने वाला घाटा",
    "I wanted the old regime": "मुझे पुरानी व्यवस्था चाहिए थी", "To claim deductions such as HRA or 80C": "HRA या 80C जैसी कटौतियाँ लेने के लिए",
    "Enter your total income to see the cost of filing late.": "देर से भरने की क़ीमत देखने के लिए अपनी कुल आय डालें।",
    # results (static/t/ret-core.js R.late)
    "Due date": "अंतिम तारीख़", "Late fee": "लेट फ़ीस", "Interest on unpaid tax": "बकाया कर पर ब्याज",
    "Last date for a belated return": "देर से भरे रिटर्न की आख़िरी तारीख़",
    "Late fee if you had filed on that last date": "उस आख़िरी तारीख़ को भरते तो लेट फ़ीस", "Interest to that date": "उस तारीख़ तक ब्याज",
    "Total on that last date": "उस आख़िरी तारीख़ पर कुल", "Months late": "कितने महीने देर", "Interest at 1% a month": "1% महीने की दर से ब्याज",
    "Total cost of filing late": "देर से भरने की कुल क़ीमत", "Tax unpaid at the due date": "अंतिम तारीख़ पर बकाया कर",
    "After TDS and advance tax": "TDS और अग्रिम कर के बाद", "Late fee plus interest": "लेट फ़ीस और ब्याज",
    "A belated return must be filed by the last date": "देर से भरा रिटर्न आख़िरी तारीख़ तक भरना होता है",
    "Interest": "ब्याज", "Total": "कुल",
    "Check first.": "पहले जाँचें।", "The last date is close.": "आख़िरी तारीख़ पास है।",
    "No fee only if nothing else made filing compulsory.": "फ़ीस तभी नहीं, जब किसी और वजह से रिटर्न ज़रूरी न हुआ हो।",
    "Refund interest": "रिफंड पर ब्याज", "The old regime is gone": "पुरानी व्यवस्था चली जाती है",
    "The old regime is gone.": "पुरानी व्यवस्था चली गई।", "The old regime": "पुरानी व्यवस्था",
    "counts only from the day you file, not from 1 April.": "सिर्फ़ रिटर्न भरने के दिन से गिना जाता है, 1 अप्रैल से नहीं।",
    "if it is a business or capital loss. A loss on house property still can.": "अगर यह कारोबार या पूँजीगत घाटा है। मकान से हुआ घाटा अब भी आगे जा सकता है।",
    "if you wanted it: without business income it has to be chosen in a return filed on time.":
        ", अगर आप उसे चाहते थे: कारोबार की आय न हो तो उसे समय पर भरे रिटर्न में ही चुनना होता है।",
    "You wanted to claim deductions, but without business income the old regime has to be chosen in a return filed on time. This return will be taxed in the new regime: compare them with the":
        "आप कटौतियाँ लेना चाहते थे, पर कारोबार की आय न हो तो पुरानी व्यवस्था समय पर भरे रिटर्न में ही चुनी जा सकती है। इस रिटर्न पर नई "
        "व्यवस्था से कर लगेगा: दोनों की तुलना करें,",
    "for business income is chosen in a return filed by the due date (Form 10-IEA under the old rules), so a late return is taxed in the new regime.":
        "कारोबार की आय के लिए अंतिम तारीख़ तक भरे रिटर्न में चुनी जाती है (पुराने नियमों में Form 10-IEA), इसलिए देर से भरे रिटर्न पर नई "
        "व्यवस्था से कर लगता है।",
    "A loss you want to carry forward, an asset or account abroad, deposits, electricity bills, foreign travel or TDS above the reported limits make the return compulsory even below the exemption, and then the fee is ₹1,000. Tick “I had to file anyway” if one applies, and check with the":
        "आगे ले जाने वाला घाटा, विदेश में संपत्ति या खाता, या तय सीमा से ज़्यादा जमा, बिजली के बिल, विदेश यात्रा या TDS हो तो छूट की "
        "सीमा से कम आय पर भी रिटर्न ज़रूरी है, और तब फ़ीस ₹1,000 है। इनमें से कुछ लागू हो तो “मुझे वैसे भी रिटर्न भरना था” चुनें, और "
        "जाँचें:",
    ". The exemption test is on income before deductions such as 80C and 80D.": "। छूट की जाँच 80C और 80D जैसी कटौतियों से पहले की आय पर होती है।",
    "must I file checker": "क्या मुझे रिटर्न भरना है, जाँचें", "old vs new calculator": "पुरानी बनाम नई व्यवस्था कैलकुलेटर",
    "revised return checker": "संशोधित रिटर्न जाँच", "updated return calculator": "अपडेटेड रिटर्न कैलकुलेटर",
    "no late fee and no interest": "न लेट फ़ीस, न ब्याज", "no late fee": "कोई लेट फ़ीस नहीं", "no longer possible": "अब संभव नहीं",
    "Item": "मद", "Amount": "रकम",
}

_NOFEE = (r"total income of " + A + r" is not above the basic exemption of " + A
          + r" and you ticked no other reason to file, so you were not required to file \(section 428\(a\)\)")
_NOFEE_HI = "कुल आय $1 मूल छूट $2 से ज़्यादा नहीं, और आपने रिटर्न भरने की कोई और वजह नहीं चुनी, इसलिए आपको रिटर्न भरना ज़रूरी नहीं था (धारा 428(a))"

P = [
    # late-filing-fee-calculator (static/t/ret-core.js R.late)
    (r"^Enter your total income for (\d{4}-\d{2})\. It decides whether the fee is ₹1,000 or ₹5,000\.$",
     "$1 की अपनी कुल आय डालें। इसी से तय होता है कि फ़ीस ₹1,000 है या ₹5,000।"),
    (r"^You are on time: " + EM + r"no late fee and no interest" + EM2 + r"$", "आप समय पर हैं: $1न लेट फ़ीस, न ब्याज$2"),
    (r"^The due date for " + _KIND + r" in (\d{4}-\d{2}) is " + D + r"\. Filing by then also keeps the old regime open, keeps your loss carry-forward and starts refund interest on 1 April\.$",
     "$2 में $1 के लिए अंतिम तारीख़ $3 है। तब तक भरने से पुरानी व्यवस्था का विकल्प भी बना रहता है, घाटा आगे जाता है, और रिफंड पर ब्याज "
     "1 अप्रैल से शुरू होता है।"),
    (r"^A belated return is " + EM + r"no longer possible" + EM2 + r" for (\d{4}-\d{2})$", "$3 के लिए देर से भरा रिटर्न $1अब संभव नहीं$2"),
    (r"^The last date was " + D + r"\. After it, the way to file is an updated return, with 25% or more of the tax and interest on top: use the " + LNK
     + r"updated return calculator</a>\.$",
     "आख़िरी तारीख़ $1 थी। उसके बाद रिटर्न भरने का रास्ता अपडेटेड रिटर्न है, जिसमें कर और ब्याज के ऊपर 25% या ज़्यादा लगता है: $2अपडेटेड "
     "रिटर्न कैलकुलेटर</a> देखें।"),
    (r"^The last date was " + D + r"\. After it, the way to file is an updated return, with 25% or more of the tax and interest on top: use the$",
     "आख़िरी तारीख़ $1 थी। उसके बाद रिटर्न भरने का रास्ता अपडेटेड रिटर्न है, जिसमें कर और ब्याज के ऊपर 25% या ज़्यादा लगता है: देखें"),
    (r"^<b>Check first\.</b> If you already filed a return for (\d{4}-\d{2}) and want to correct it, a revised return may still be open: use the " + LNK
     + r"revised return checker</a>\.$",
     "<b>पहले जाँचें।</b> अगर आपने $1 का रिटर्न पहले ही भर दिया है और उसे ठीक करना चाहते हैं, तो संशोधित रिटर्न (revised return) अब भी खुला "
     "हो सकता है: $2संशोधित रिटर्न जाँच</a> देखें।"),
    (r"^If you already filed a return for (\d{4}-\d{2}) and want to correct it, a revised return may still be open: use the$",
     "अगर आपने $1 का रिटर्न पहले ही भर दिया है और उसे ठीक करना चाहते हैं, तो संशोधित रिटर्न (revised return) अब भी खुला हो सकता है: देखें"),
    (r"^Return is after " + D + r"$", "रिटर्न $1 के बाद है"),
    (r"^Filing on " + D + r": " + EM + r"no late fee" + EM2 + r" if you were not required to file$",
     "$1 को भरने पर: $2कोई लेट फ़ीस नहीं$3, अगर आपको रिटर्न भरना ज़रूरी नहीं था"),
    (r"^Filing on " + D + r" costs " + EM + A + EM2 + r" in late fee and interest$", "$1 को भरने पर लेट फ़ीस और ब्याज में $2$3$4 लगते हैं"),
    (r"^Filing on " + D + r":$", "$1 को भरने पर:"), (r"^Filing on " + D + r"$", "$1 को भरने पर"),
    (r"^Filing on " + D + r" costs$", "$1 को भरने पर लगते हैं"),
    (r"^in late fee and interest$", "लेट फ़ीस और ब्याज में"),
    (r"^if you were not required to file$", ", अगर आपको रिटर्न भरना ज़रूरी नहीं था"),
    (r"^A belated return is$", "देर से भरा रिटर्न"), (r"^for (\d{4}-\d{2})$", "$1 के लिए"),
    (r"^You are on time:$", "आप समय पर हैं:"),
    (r"^<b>No fee only if nothing else made filing compulsory\.</b> ([^<]+) " + LNK + r"must I file checker</a>\. The exemption test is on income before deductions such as 80C and 80D\.$",
     "<b>फ़ीस तभी नहीं, जब किसी और वजह से रिटर्न ज़रूरी न हुआ हो।</b> आगे ले जाने वाला घाटा, विदेश में संपत्ति या खाता, या तय सीमा से "
     "ज़्यादा जमा, बिजली के बिल, विदेश यात्रा या TDS हो तो छूट की सीमा से कम आय पर भी रिटर्न ज़रूरी है, और तब फ़ीस ₹1,000 है। इनमें से कुछ "
     "लागू हो तो “मुझे वैसे भी रिटर्न भरना था” चुनें, और $2क्या मुझे रिटर्न भरना है, जाँचें</a>। छूट की जाँच 80C और 80D जैसी कटौतियों से "
     "पहले की आय पर होती है।"),
    (r"^No late fee: your " + _NOFEE + r"\. Interest: " + A + r" interest for (\d+ months?) on unpaid tax\. You can file a belated return until " + D + r"\.$",
     "कोई लेट फ़ीस नहीं: आपकी " + _NOFEE_HI + "। ब्याज: बकाया कर पर $4 का $3 ब्याज। देर से भरा रिटर्न $5 तक भर सकते हैं।"),
    (r"^No late fee: your " + _NOFEE + r"\. You can file a belated return until " + D + r"\.$",
     "कोई लेट फ़ीस नहीं: आपकी " + _NOFEE_HI + "। देर से भरा रिटर्न $3 तक भर सकते हैं।"),
    (r"^Late fee " + A + r" plus " + A + r" interest for (\d+ months?) on unpaid tax\. You can file a belated return until " + D + r"\.$",
     "लेट फ़ीस $1, और बकाया कर पर $3 का $2 ब्याज। देर से भरा रिटर्न $4 तक भर सकते हैं।"),
    (r"^Late fee " + A + r"\. No interest, because no tax is unpaid\. You can file a belated return until " + D + r"\.$",
     "लेट फ़ीस $1। कोई ब्याज नहीं, क्योंकि कोई कर बकाया नहीं। देर से भरा रिटर्न $2 तक भर सकते हैं।"),
    (r"^Filed by " + D + r"$", "$1 तक भरा"), (r"^On the last date, " + D + r"$", "आख़िरी तारीख़, $1 को"),
    (r"^<b>Your loss of " + A + r" cannot be carried forward</b> if it is a business or capital loss\. A loss on house property still can\.$",
     "<b>आपका " + "$1 का घाटा आगे नहीं जा सकता</b>, अगर यह कारोबार या पूँजीगत घाटा है। मकान से हुआ घाटा अब भी आगे जा सकता है।"),
    (r"^Your loss of " + A + r" cannot be carried forward$", "आपका $1 का घाटा आगे नहीं जा सकता"),
    (r"^<b>The old regime is gone\.</b> (You wanted to claim deductions, .+?) " + LNK + r"old vs new calculator</a>\.$",
     "<b>पुरानी व्यवस्था चली गई।</b> आप कटौतियाँ लेना चाहते थे, पर कारोबार की आय न हो तो पुरानी व्यवस्था समय पर भरे रिटर्न में ही चुनी "
     "जा सकती है। इस रिटर्न पर नई व्यवस्था से कर लगेगा: $2पुरानी बनाम नई व्यवस्था कैलकुलेटर</a> से दोनों की तुलना करें।"),
    (r"^(\d{4}-\d{2}) for " + _KIND + r"$", "$1, $2 के लिए"),
    (r"^Total income " + A + r": ₹0, because " + _NOFEE + r"$", "कुल आय $1: ₹0, क्योंकि " + _NOFEE_HI.replace("$2", "$3").replace("$1", "$2")),
    (r"^Total income " + A + r": " + A + r", because your income is above ₹5 lakh$", "कुल आय $1: $2, क्योंकि आपकी आय ₹5 लाख से ज़्यादा है"),
    (r"^Total income " + A + r": " + A + r", because your income is ₹5 lakh or less$", "कुल आय $1: $2, क्योंकि आपकी आय ₹5 लाख या कम है"),
    (r"^From the day after " + D + r" to " + D + r", a part of a month counts as a month$",
     "$1 के अगले दिन से $2 तक, महीने का हिस्सा पूरा महीना गिना जाता है"),
    (r"^After TDS and advance tax, less " + A + r" paid on " + D + r"$", "TDS और अग्रिम कर के बाद, $2 को भरे $1 घटाकर"),
    (r"^After TDS and advance tax, less " + A + r" paid on an unknown date, so not counted$",
     "TDS और अग्रिम कर के बाद, $1 घटाकर जो किसी अनजान तारीख़ को भरा, इसलिए गिना नहीं गया"),
    (r"^1% × (\d+) months on the unpaid tax$", "बकाया कर पर 1% × $1 महीने"),
    (r"^(\d+) months$", "$1 महीने"),
    (r"^<b>The last date is close\.</b> After " + D + r" a belated return is not possible\.(?: (<b>[^<]*</b>[^<]*<a [^>]*>[^<]*</a>[^<]*))?$",
     "<b>आख़िरी तारीख़ पास है।</b> $1 के बाद देर से भरा रिटर्न संभव नहीं। $2"),
    (r"^After " + D + r" a belated return is not possible\.$", "$1 के बाद देर से भरा रिटर्न संभव नहीं।"),
    (r"^Filing my (\d{4}-\d{2}) return on " + D + r" costs " + A + r" in late fee and interest\.$",
     "$2 को अपना $1 का रिटर्न भरने पर लेट फ़ीस और ब्याज में $3 लगते हैं।"),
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

# ---- BEGIN round-64 return-routes-2026-27 (the "What next" link to the 2026-27 routes page)
E["Your 2026-27 routes and fees"] = "2026-27 के आपके रास्ते और फ़ीस"
# ---- END round-64 return-routes-2026-27
