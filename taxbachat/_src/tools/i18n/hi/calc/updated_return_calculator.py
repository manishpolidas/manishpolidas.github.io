"""Hindi page hi/updated-return-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/returns.py (the form, upd_form), static/t/ret-core.js (R.updated).
Amounts and dates in the results come through the patterns (A, D, RATE), never typed here."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, LNK, RATE

PAGE = dict(
    name="अपडेटेड रिटर्न (ITR-U) कैलकुलेटर",
    title=f"अपडेटेड रिटर्न (ITR-U) कैलकुलेटर, हिन्दी में | {C.SITE_NAME}",
    desc="पुराने रिटर्न में आय छूट गई? कर और ब्याज के ऊपर 25% से 70% अतिरिक्त कर देखें, और उसकी तुलना उस जुर्माने से करें जो विभाग "
         "ख़ुद पकड़ने पर लगा सकता है।",
    blurb="पुराने रिटर्न में छूटी आय: कर और ब्याज के ऊपर 25% से 70% अतिरिक्त कर, विभाग के पकड़ने पर लगने वाले जुर्माने के सामने।",
    h1="अपडेटेड रिटर्न (ITR-U) कैलकुलेटर",
    lede="अपडेटेड रिटर्न से आप वह आय बता सकते हैं जो किसी रिटर्न में छूट गई थी, कर वर्ष के बाद वाले साल के ख़त्म होने से चार साल तक। "
         "आप कर, ब्याज, और दोनों के ऊपर 25%, 50%, 60% या 70% अतिरिक्त कर भरते हैं। कुल रकम देखें, और उसकी तुलना उससे करें जो विभाग "
         "पहले आय पकड़ ले तो लगा सकता है।",
    small="ब्याज हर महीने या महीने के हिस्से का 1% है, धारा 234A (अब 423; मूल अंतिम तारीख़ के अगले दिन से, सिर्फ़ तब जब उस साल का रिटर्न भरा ही न हो) और 234B (कर निर्धारण वर्ष "
          "के 1 अप्रैल से) के तहत, अतिरिक्त कर को ₹100 के गुणज तक नीचे करके (आयकर नियम, 2026 का नियम 269(c)), रिटर्न भरने के दिन तक। "
          "धारा 234C (अब 425) छोड़ दी गई है। सही रकम पोर्टल निकालता है। अगर आपने 2025-26 या उसके बाद का रिटर्न भरा है, तो अपडेटेड "
          "रिटर्न शायद संशोधित रिटर्न की अवधि ख़त्म होने के बाद ही खुले। " + SHORT,
    secs=[("अपडेटेड रिटर्न कैसे काम करता है", [
        "<b>कौन भर सकता है:</b> कोई भी, उस साल का रिटर्न भरा हो या नहीं, कर वर्ष के बाद वाले वित्त वर्ष के अंत से 48 महीने के भीतर "
        "(आयकर अधिनियम, 2025 की धारा 263(6); 1961 के अधिनियम की 139(8A))।",
        "<b>पहले क्या भरना है:</b> छूटी आय पर कर, धारा 234B और 234C का ब्याज, और उस कर और ब्याज का 25%, 50%, 60% या 70% अतिरिक्त "
        "कर, इस पर निर्भर कि आप कितनी देर से हैं (धारा 267(5), पहले 140B)। उस साल का रिटर्न भरा ही न हो तो 234A का ब्याज और लेट फ़ीस भी। चालान रिटर्न में जाता है।",
        "<b>इसमें क्या दिखना चाहिए:</b> ज़्यादा कर। अपडेटेड रिटर्न घाटा नहीं दिखा सकता, कर कम नहीं कर सकता और रिफंड नहीं बढ़ा सकता।",
        "<b>पुनर्मूल्यांकन (reassessment) नोटिस के बाद:</b> Finance Act, 2026 से, धारा 280 के नोटिस (1961 के अधिनियम में 148) के जवाब में, "
        "नोटिस में दिए समय के भीतर, 10% और देकर अपडेटेड रिटर्न भरा जा सकता है। इससे पुनर्मूल्यांकन ख़त्म नहीं होता।"]),
          ("साल के हिसाब से अतिरिक्त कर", [
        "बिलेटेड या संशोधित रिटर्न की अवधि के बाद, कर वर्ष के अगले साल के बाद 12 महीने तक: 25% (2021-22 के लिए 31 मार्च 2024 तक)।",
        "अगले 12 महीने: 50% (2021-22 के लिए 31 मार्च 2025 तक)। उसके अगले 12 महीने: 60% (31 मार्च 2026 तक)। आख़िरी 12 महीने: 70% "
        "(31 मार्च 2027 तक)।",
        "2025-26 से संशोधित रिटर्न कर वर्ष के अगले साल के 31 मार्च तक भरा जा सकता है (2025-26 के लिए 31 मार्च 2027)। रिटर्न नहीं भरा था "
        "तो अपडेटेड रिटर्न 31 दिसंबर के बाद खुलता है; भरा था तो शायद संशोधित अवधि के बाद ही। यह यहाँ तय नहीं है। संशोधन में कोई "
        "अतिरिक्त कर नहीं लगता, इसलिए जब तक संशोधित रिटर्न खुला है, उसी का इस्तेमाल करें।"]),
          ("कब नहीं भर सकते", [
        "जब यह घाटे का रिटर्न हो, कर घटाए या रिफंड बढ़ाए। (Finance Act, 2026 से, समय पर भरे घाटे के रिटर्न में दिखाया घाटा सिर्फ़ घटाने वाला "
        "रिटर्न चल सकता है।)",
        "उस साल का कर निर्धारण, पुनर्मूल्यांकन या पुनरीक्षण चल रहा हो या पूरा हो चुका हो, ऊपर बताए धारा 280 वाले मामले को छोड़कर।",
        "आपके ख़िलाफ़ तलाशी (search), सर्वे या अभियोजन शुरू हो चुका हो।",
        "उस साल का अपडेटेड रिटर्न आप पहले ही भर चुके हों। हर साल के लिए एक ही होता है।",
        "और भी रोकें हैं, जैसे काले धन क़ानून के तहत विदेशी संपत्ति की जानकारी। अधिनियम देखें या चार्टर्ड अकाउंटेंट से पूछें।"]),
          ("अपडेटेड रिटर्न या जुर्माना?", [
        "विभाग कम बताई आय पकड़े तो जुर्माना उस पर कर का 50% है, और ग़लत जानकारी (misreporting) पर 200% (अधिनियम की धारा 439; पहले 270A)। "
        "यह कर और ब्याज के ऊपर आता है, और ब्याज चलता रहता है।",
        "अपडेटेड रिटर्न में कर और ब्याज का 25% से 70% लगता है। यह अतिरिक्त कर है, जुर्माना नहीं। अवधि की शुरुआत में (25%) यह 50% के "
        "जुर्माने से सस्ता है; बाद में (60% या 70%) महँगा पड़ सकता है, पर यह पक्का है, जबकि जुर्माना 200% तक हो सकता है और ग़लत जानकारी "
        "पर मुक़दमा भी चल सकता है।",
        "अपडेटेड रिटर्न में बताई आय पर जुर्माना माफ़ होता है या नहीं, यह यहाँ तय नहीं: चार्टर्ड अकाउंटेंट से पूछें।"]),
          ("सवाल", [
        "<b>उस साल का रिटर्न भरा ही नहीं तो?</b> बिलेटेड अवधि ख़त्म होने के बाद भी अपडेटेड रिटर्न भर सकते हैं, उसी अतिरिक्त कर के साथ, और देर से भरने का ब्याज (234A, अब 423) और ₹1,000 या ₹5,000 लेट फ़ीस भी। "
        "उससे पहले देर से भरा रिटर्न (belated return) भरें, जो सस्ता है।",
        "<b>भूली हुई कटौती ठीक कर सकते हैं?</b> अपडेटेड रिटर्न से नहीं, क्योंकि यह कर कम नहीं कर सकता। संशोधित रिटर्न की अवधि खुली हो "
        "तो संशोधन करें।",
        "<b>छूटी आय कहाँ मिलेगी?</b> आपके AIS और Form 26AS में ब्याज, लाभांश, शेयर बिक्री और दूसरी आय दिखती है। उन्हें अपने रिटर्न से "
        "मिलाएँ।",
        "<b>क्या अतिरिक्त कर ख़र्च के रूप में घटता है?</b> नहीं। अतिरिक्त कर और ब्याज की कटौती नहीं मिलती।"])])

W = {
    "new": "नई", "old": "पुरानी",
    "first": "पहले", "second": "दूसरे", "third": "तीसरे", "fourth": "चौथे",
}

E = {
    # the form (tools/returns.py upd_form)
    "Your result": "आपका नतीजा", "The year and the income left out": "साल और छूटी हुई आय",
    "Tax year to correct": "ठीक करने वाला कर वर्ष", "Did you file a return for that year?": "क्या आपने उस साल का रिटर्न भरा था?", "Yes": "हाँ", "No": "नहीं", "Income you left out": "जो आय छूट गई",
    "Taxed at your slab rates. For capital gains, use the box below to type the tax":
        "आपके स्लैब की दरों पर कर। पूँजीगत लाभ के लिए नीचे वाले खाने में कर डालें",
    "Your taxable income in that return": "उस रिटर्न में आपकी कर योग्य आय",
    "Used to find the tax rate on the extra income; 2023-24 and later. If you never filed, any other taxable income of that year": "अतिरिक्त आय पर कर की दर निकालने के लिए; 2023-24 और उसके बाद। रिटर्न भरा ही न हो तो उस साल की बाकी कर योग्य आय",
    "Regime you used": "आपने जो व्यवस्था चुनी थी", "Your age on 31 March of that year": "उस साल 31 मार्च को आपकी उम्र",
    "Old regime only": "सिर्फ़ पुरानी व्यवस्था", "Date you will file": "जिस दिन आप रिटर्न भरेंगे", "Blank is today": "खाली छोड़ें तो आज की तारीख़",
    "If you know the tax or the rate": "अगर आपको कर या दर पता है", "Extra tax on the income left out": "छूटी आय पर अतिरिक्त कर",
    "If you know it, with cess. It replaces the working above": "पता हो तो, सेस के साथ। यह ऊपर के हिसाब की जगह लेता है",
    "Or its tax rate, in %": "या उसकी कर दर, % में",
    "The slab rate on the income, without cess. Needed for 2021-22 and 2022-23": "आय पर स्लैब की दर, सेस के बिना। 2021-22 और 2022-23 के लिए ज़रूरी",
    "Tax was already paid on most of the year’s income": "साल की ज़्यादातर आय पर कर पहले ही भरा जा चुका था",
    "TDS or advance tax covered 90% or more of the total tax, so interest under 234B (now section 424) may not apply":
        "TDS या अग्रिम कर से कुल कर का 90% या ज़्यादा भर गया था, इसलिए 234B (अब धारा 424) का ब्याज शायद न लगे",
    "I am filing in reply to a reassessment notice (section 280)": "मैं पुनर्मूल्यांकन (reassessment) नोटिस के जवाब में भर रहा/रही हूँ (धारा 280)",
    "Adds 10% more": "10% और जुड़ता है",
    "Enter the income you left out to see the cost.": "क़ीमत देखने के लिए छूटी हुई आय डालें।",
    # results (static/t/ret-core.js R.updated)
    "Enter the income you left out of the return, or the extra tax on it.": "रिटर्न में छूटी आय डालें, या उस पर अतिरिक्त कर।",
    "The extra tax you entered": "आपका डाला अतिरिक्त कर",
    "still file a belated or revised return": "अब भी देर से भरा या संशोधित रिटर्न भर सकते हैं", "has closed": "बंद हो चुकी है",
    "Tax": "कर", "Interest": "ब्याज", "Interest, at least": "ब्याज, कम से कम",
    "Penalty, 50% of tax": "जुर्माना, कर का 50%", "Penalty, 200% of tax": "जुर्माना, कर का 200%",
    "If the department finds it: under-reporting, 50%": "अगर विभाग पकड़े: कम बताई आय, 50%",
    "If the department finds it: misreporting, 200%": "अगर विभाग पकड़े: ग़लत जानकारी, 200%",
    "Extra tax on the income left out": "छूटी आय पर अतिरिक्त कर",
    "Interest, sections 234A and 234B (estimate)": "ब्याज, धारा 234A और 234B (अनुमान)",
    "Interest, section 234B (estimate)": "ब्याज, धारा 234B (अनुमान)", "Late filing fee": "लेट फ़ीस",
    "None: you filed a return for the year": "कुछ नहीं: आपने उस साल का रिटर्न भरा था",
    "You said you filed a return for the year, so interest for filing late (234A, now section 423) is left out: section 267(3) lists only the interest on advance tax. If the portal adds it, pay what the portal shows.":
        "आपने बताया कि उस साल का रिटर्न भरा था, इसलिए देर से भरने का ब्याज (234A, अब धारा 423) नहीं जोड़ा गया: धारा 267(3) में सिर्फ़ अग्रिम कर का ब्याज लिखा है। पोर्टल इसे जोड़े तो पोर्टल की रकम भरें।",
    "You said you never filed for the year, so interest for filing late (234A) and the late fee (234F, now section 428) are added: ₹1,000 if total income is ₹5 lakh or less, otherwise ₹5,000. There is no fee if your income was below the basic exemption.":
        "आपने बताया कि उस साल का रिटर्न भरा ही नहीं, इसलिए देर से भरने का ब्याज (234A) और लेट फ़ीस (234F, अब धारा 428) जोड़े गए हैं: कुल आय ₹5 लाख या कम हो तो ₹1,000, नहीं तो ₹5,000। आय मूल छूट से कम थी तो फ़ीस नहीं लगती।",
    "Total to pay before you file": "रिटर्न से पहले भरने की कुल रकम", "Extra tax": "अतिरिक्त कर",
    "Interest, 234A": "ब्याज, 234A", "Interest, 234B": "ब्याज, 234B", "Tax plus interest": "कर और ब्याज",
    "Total payable with the return": "रिटर्न के साथ भरने की कुल रकम",
    "Left out: you said advance tax or TDS covered most of the tax": "छोड़ा गया: आपने बताया कि अग्रिम कर या TDS से ज़्यादातर कर भर गया",
    "Interest is an estimate, on the extra tax rounded down to ₹100 (rule 269(c) of the Income-tax Rules, 2026). The portal works out sections 234A, 234B and 234C itself when you prepare the return, and the challan must match it. Section 234C is not counted here.":
        "ब्याज एक अनुमान है, अतिरिक्त कर को ₹100 के गुणज तक नीचे करके (आयकर नियम, 2026 का नियम 269(c))। रिटर्न तैयार करते समय पोर्टल "
        "धारा 234A, 234B और 234C ख़ुद निकालता है, और चालान उससे मेल खाना चाहिए। धारा 234C यहाँ नहीं गिनी गई।",
    "The penalty boxes assume the same tax and interest. If the department finds the income later, interest keeps running until it is paid, so those totals would be higher.":
        "जुर्माने वाले खानों में वही कर और ब्याज माना गया है। विभाग आय बाद में पकड़े तो ब्याज भरने तक चलता रहता है, इसलिए वे कुल रकमें "
        "ज़्यादा होंगी।",
    "late filing fee calculator": "देर से रिटर्न की फ़ीस कैलकुलेटर", "revised return checker": "संशोधित रिटर्न जाँच",
    "Item": "मद", "Amount": "रकम", "Total": "कुल",
}

_YR = r"(\d{4}-\d{2})"

P = [
    # updated-return-calculator (static/t/ret-core.js R.updated)
    (r"^" + RATE + r" on the income left out, plus 4% cess$", "छूटी आय पर $1, और 4% सेस"),
    (r"^Tax on " + A + r" less tax on " + A + r" in the (new|old) regime$", "$3 व्यवस्था में $1 पर कर, घटाकर $2 पर कर"),
    (r"^For " + _YR + r" the calculator cannot work out the tax itself\. Enter the tax rate on the income you left out, or the extra tax if you know it\.$",
     "$1 के लिए कैलकुलेटर ख़ुद कर नहीं निकाल सकता। छूटी आय पर कर की दर डालें, या पता हो तो अतिरिक्त कर।"),
    (r"^Not yet: for " + _YR + r" you can " + EM + r"still file a belated or revised return" + EM2 + r", with no extra tax$",
     "अभी नहीं: $1 के लिए आप $2अब भी देर से भरा या संशोधित रिटर्न भर सकते हैं$3, बिना अतिरिक्त कर के"),
    (r"^Not yet: for " + _YR + r" you can$", "अभी नहीं: $1 के लिए आप"), (r"^, with no extra tax$", ", बिना अतिरिक्त कर के"),
    (r"^An updated return starts after the belated return window ends on " + D + r"\. Before then, file a belated return if you haven’t filed, or a revised one if you have\.$",
     "अपडेटेड रिटर्न देर से भरे रिटर्न (belated return) की अवधि $1 को ख़त्म होने के बाद शुरू होता है। उससे पहले, रिटर्न नहीं भरा तो देर से "
     "भरा रिटर्न भरें, भरा है तो संशोधित रिटर्न।"),
    (r"^A belated return costs a late fee and 1% a month on unpaid tax: see the " + LNK + r"late filing fee calculator</a>\. To correct a return you filed, see the "
     + LNK + r"revised return checker</a>\.$",
     "देर से भरे रिटर्न पर लेट फ़ीस और बकाया कर पर 1% महीना लगता है: $1देर से रिटर्न की फ़ीस कैलकुलेटर</a> देखें। भरा हुआ रिटर्न ठीक करना "
     "हो तो $2संशोधित रिटर्न जाँच</a> देखें।"),
    (r"^A belated return costs a late fee and 1% a month on unpaid tax: see the$", "देर से भरे रिटर्न पर लेट फ़ीस और बकाया कर पर 1% महीना लगता है: देखें"),
    (r"^\. To correct a return you filed, see the$", "। भरा हुआ रिटर्न ठीक करना हो तो देखें"),
    (r"^The updated return window for " + _YR + r" " + EM + r"has closed" + EM2 + r"$", "$1 के लिए अपडेटेड रिटर्न की अवधि $2बंद हो चुकी है$3"),
    (r"^The updated return window for " + _YR + r"$", "$1 के लिए अपडेटेड रिटर्न की अवधि"),
    (r"^It ran until " + D + r", 48 months after the end of the financial year that follows the tax year\. After that, the department can still reassess; speak to a chartered accountant\.$",
     "यह $1 तक थी, कर वर्ष के बाद वाले वित्त वर्ष के अंत से 48 महीने। उसके बाद भी विभाग पुनर्मूल्यांकन कर सकता है; किसी चार्टर्ड "
     "अकाउंटेंट से बात करें।"),
    (r"^An updated return for " + _YR + r" costs about " + EM + A + EM2 + r"$", "$1 के अपडेटेड रिटर्न पर लगभग $2$3$4 लगते हैं"),
    (r"^An updated return for " + _YR + r" costs about$", "$1 के अपडेटेड रिटर्न पर लगभग इतना लगता है:"),
    (r"^That is the tax " + A + r", interest " + A + r" and extra tax of " + RATE + r" \(" + A + r"\), filed on " + D + r"\. Wait past " + D
     + r" and the extra tax rises to " + RATE + r"\. The total also has the late fee of " + A + r"\.$",
     "यानी कर $1, ब्याज $2 और $3 अतिरिक्त कर ($4), $5 को भरने पर। $6 के बाद तक रुके तो अतिरिक्त कर बढ़कर $7 हो जाता है। कुल में $8 लेट फ़ीस भी है।"),
    (r"^That is the tax " + A + r", interest " + A + r" and extra tax of " + RATE + r" \(" + A + r"\), filed on " + D
     + r"\. This is the last band; the window closes on " + D + r"\. The total also has the late fee of " + A + r"\.$",
     "यानी कर $1, ब्याज $2 और $3 अतिरिक्त कर ($4), $5 को भरने पर। यह आख़िरी दर है; अवधि $6 को बंद होती है। कुल में $7 लेट फ़ीस भी है।"),
    (r"^That is the tax " + A + r", interest " + A + r" and extra tax of " + RATE + r" \(" + A + r"\), filed on " + D + r"\. Wait past " + D
     + r" and the extra tax rises to " + RATE + r"\.$",
     "यानी कर $1, ब्याज $2 और $3 अतिरिक्त कर ($4), $5 को भरने पर। $6 के बाद तक रुके तो अतिरिक्त कर बढ़कर $7 हो जाता है।"),
    (r"^That is the tax " + A + r", interest " + A + r" and extra tax of " + RATE + r" \(" + A + r"\), filed on " + D
     + r"\. This is the last band; the window closes on " + D + r"\.$",
     "यानी कर $1, ब्याज $2 और $3 अतिरिक्त कर ($4), $5 को भरने पर। यह आख़िरी दर है; अवधि $6 को बंद होती है।"),
    (r"^Updated return, filed on " + D + r"$", "अपडेटेड रिटर्न, $1 को भरा"),
    (r"^Extra tax, " + RATE + r"$", "अतिरिक्त कर, $1"), (r"^Extra tax at " + RATE + r"$", "$1 पर अतिरिक्त कर"),
    (r"^Extra tax of " + RATE + r" on tax plus interest$", "कर और ब्याज पर $1 अतिरिक्त कर"),
    (r"^1% × (\d+) months from 1 August (\d{4}) \(day after the original due date\) to " + D + r" on " + A + r" \(the tax rounded down to ₹100\)$",
     "1 अगस्त $2 (मूल अंतिम तारीख़ का अगला दिन) से $3 तक $1 महीने × 1%, $4 पर (कर ₹100 के गुणज तक नीचे किया गया)"),
    (r"^1% × (\d+) months from 1 April (\d{4}) to " + D + r" on " + A + r"$", "1 अप्रैल $2 से $3 तक $1 महीने × 1%, $4 पर"),
    (r"^Filed in the (first|second|third|fourth) year after the financial year that follows the tax year$",
     "कर वर्ष के बाद वाले वित्त वर्ष के बाद $1 साल में भरा"),
    (r"^Filed in the (first|second|third|fourth) year after the financial year that follows the tax year, plus 10% because it replies to a section 280 notice$",
     "कर वर्ष के बाद वाले वित्त वर्ष के बाद $1 साल में भरा, और 10% ज़्यादा क्योंकि यह धारा 280 के नोटिस का जवाब है"),
    (r"^<b>If you filed a return for " + _YR + r", revise it instead\.</b> A revised return is open until " + D
     + r" with no extra tax\. The 25% band starts “after the expiry of the time available” for belated and revised returns \(section 267\(5\)\(a\); 140B\(3\) of the 1961 Act\), so for a filed return the updated return may not open before then: check the portal\. See the "
     + LNK + r"revised return checker</a>\.$",
     "<b>अगर आपने $1 का रिटर्न भरा है, तो उसकी जगह उसे संशोधित करें।</b> संशोधित रिटर्न $2 तक खुला है, बिना अतिरिक्त कर के। 25% वाली दर "
     "देर से भरे और संशोधित रिटर्न के “after the expiry of the time available” से शुरू होती है (धारा 267(5)(a); 1961 के अधिनियम की 140B(3)), "
     "इसलिए भरे हुए रिटर्न के लिए अपडेटेड रिटर्न शायद उससे पहले न खुले: पोर्टल पर जाँचें। $3संशोधित रिटर्न जाँच</a> देखें।"),
    (r"^If you filed a return for " + _YR + r", revise it instead\.$", "अगर आपने $1 का रिटर्न भरा है, तो उसकी जगह उसे संशोधित करें।"),
    (r"^A revised return is open until " + D + r" with no extra tax\. The 25% band starts “after the expiry of the time available” for belated and revised returns \(section 267\(5\)\(a\); 140B\(3\) of the 1961 Act\), so for a filed return the updated return may not open before then: check the portal\. See the$",
     "संशोधित रिटर्न $1 तक खुला है, बिना अतिरिक्त कर के। 25% वाली दर देर से भरे और संशोधित रिटर्न के “after the expiry of the time "
     "available” से शुरू होती है (धारा 267(5)(a); 1961 के अधिनियम की 140B(3)), इसलिए भरे हुए रिटर्न के लिए अपडेटेड रिटर्न शायद उससे पहले न "
     "खुले: पोर्टल पर जाँचें। देखें"),
    (r"^An updated return for " + _YR + r" would cost about " + A + r", against " + A + r" or more if the department finds the income\.$",
     "$1 का अपडेटेड रिटर्न लगभग $2 का पड़ेगा, जबकि विभाग आय पकड़े तो $3 या ज़्यादा।"),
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
