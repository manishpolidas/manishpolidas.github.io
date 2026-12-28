"""Hindi page hi/two-employers-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/structure.py two_employers() (the form), static/t/struct-two.js (the result)."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name="दो नियोक्ता, एक साल: कर कैलकुलेटर",
    title=f"दो नियोक्ता वाले साल का कर और TDS की कमी, हिन्दी में | {C.SITE_NAME}",
    desc="इस साल नौकरी बदली? दोनों वेतन पर असली कर, कम कटा TDS, नए नियोक्ता को क्या देना है और देर करने पर ब्याज देखें।",
    blurb="नौकरी बदली? दोनों वेतन पर असली कर, कम कटा TDS और कमी पूरी करने का तरीका देखें।",
    h1="एक साल में दो नियोक्ता: आपका कर और TDS की कमी",
    lede="हर नियोक्ता TDS ऐसे काटता है जैसे उसका वेतन ही आपकी अकेली आय हो, इसलिए दोनों मिलकर कम काटते हैं। दोनों वेतन और "
         "TDS डालें, और देखें आपका असली कर, कितनी कमी है, नए नियोक्ता को क्या देना है और रुकने पर कितना ब्याज लगेगा।",
    small="मान लिया गया है: आप निवासी हैं, वेतन ही मुख्य आय है, और कमी एक ही बार में भरी जाती है, पहले कुछ अग्रिम नहीं भरा। "
          "महीने का हिस्सा पूरा महीना गिना जाता है। रिफंड वाले रिटर्न पर ब्याज नहीं दिखाया गया। " + SHORT,
    secs=[
        ("TDS कम क्यों कटता है", [
            "आयकर अधिनियम, 2025 के तहत नियोक्ता साल के आपके कर का अंदाज़ा लगाकर वेतन से TDS काटता है। एक साल में दो नियोक्ता हों "
            "तो हर एक सिर्फ़ अपना वेतन देखता है।",
            "हर नियोक्ता पूरी मानक कटौती देता है, नीचे के स्लैब शून्य पर रखता है, और छूट (rebate) अकेले उसके वेतन पर पूरा कर मिटा "
            "सकती है। पर मानक कटौती आप एक ही बार ले सकते हैं, और स्लैब और छूट आपकी कुल आय पर लगते हैं, इसलिए असली कर दोनों TDS "
            "के जोड़ से ज़्यादा होता है।"]),
        ("क्या करें", [
            "<b>नए नियोक्ता को पुराने वेतन का ब्योरा दें।</b> Form 122 भरकर पुराने नियोक्ता के TDS और Form 130 (पुराना Form 16) के "
            "साथ नए नियोक्ता को दें। आयकर नियम, 2026 में Form 122 ने Form 12B की जगह ली है। फिर नया नियोक्ता दोनों वेतन पर TDS "
            "निकालकर बचे महीनों में कमी काटता है। जल्दी करें: महीने कम बचें तो हर महीने की कटौती बड़ी होती है।",
            "<b>या ख़ुद अग्रिम कर भरें।</b> TDS के बाद बचा कर ₹10,000 या ज़्यादा हो तो ई-फ़ाइलिंग पोर्टल पर e-Pay Tax से किस्त की "
            "तारीख़ों तक भरें: 15 जून तक 15%, 15 सितंबर तक 45%, 15 दिसंबर तक 75% और 15 मार्च तक 100%।",
            "<b>या रिटर्न से पहले भरें।</b> बचा हुआ कर स्व-आकलन कर के रूप में 31 जुलाई 2027 तक, रिटर्न भरने से पहले भरें, ताकि देर "
            "से रिटर्न का ब्याज न लगे। उससे पहले के महीनों का अग्रिम कर का ब्याज फिर भी लगता है।",
            "<b>रिटर्न में सब माँगें।</b> दोनों नियोक्ताओं का TDS Form 130, AIS और Form 26AS से जोड़ें, और मानक कटौती एक ही बार। "
            "HRA जैसे दावे नए नियोक्ता को Form 124 में जाते हैं, जिसने Form 12BB की जगह ली है।"]),
        ("रुकने पर ब्याज", [
            "ब्याज 1% महीना है, और महीने का हिस्सा पूरा महीना गिना जाता है। यह तीन हिस्सों में आता है।",
            "<b>धारा 234C (अब 425)</b>: छूटी हर अग्रिम कर किस्त के बकाया हिस्से पर, तीन महीने (आख़िरी किस्त के लिए एक महीना)।",
            "<b>धारा 234B (अब 424)</b>: 31 मार्च तक कर का 90% से कम भरा हो तो बकाया कर पर 1 अप्रैल से भरने तक।",
            "<b>धारा 234A (अब 423)</b>: रिटर्न की अंतिम तारीख़ के बाद भी बकाया कर पर।",
            "TDS के बाद बचा कर ₹10,000 से कम हो, या 60 साल या ज़्यादा उम्र के निवासी की कोई कारोबारी आय न हो, तो पहले दो ब्याज नहीं "
            "लगते। तीसरा देर से रिटर्न भरने वाले हर उस व्यक्ति पर लगता है जिसका कर बकाया है। कैलकुलेटर दिखाता है कि हर भुगतान तारीख़ पर कितना लगेगा।"]),
        ("इन गलतियों से बचें", [
            "<b>यह मान लेना कि नया नियोक्ता सब संभाल लेगा।</b> Form 122 दिए बिना उसे पुराने वेतन का पता ही नहीं होता।",
            "<b>मानक कटौती दो बार माँगना।</b> दोनों Form 130 में यह दिखती है। रिटर्न में इसे एक ही बार माँगें; विभाग की प्रोसेसिंग "
            "इसकी जाँच करेगी।",
            "<b>रिटर्न तक रुकना।</b> ब्याज किस्त की तारीख़ों से चलता है, रिटर्न भरने से बहुत पहले।",
            "<b>आने वाले महीने भूल जाना।</b> नए नियोक्ता का वेतन पूरे साल का डालें, आगे के महीनों समेत।"]),
        ("सवाल", [
            "<b>क्या Form 12B बदल गया?</b> हाँ। आयकर नियम, 2026 में Form 122, Form 12B और 12BAA का काम करता है।",
            "<b>क्या पुराना वेतन नए नियोक्ता को बताना ज़रूरी है?</b> क़ानून आप पर छोड़ता है, यह अनिवार्य नहीं, पर इसके बिना नया "
            "नियोक्ता कम काटता है और कमी आपको ब्याज के साथ भरनी पड़ती है।",
            "<b>पुराने नियोक्ता का TDS कर से ज़्यादा था तो?</b> तब रिटर्न भरने पर ज़्यादा वाला हिस्सा रिफंड में वापस आता है।"]),
    ])

W = {
    "Shortfall": "कमी", "Extra TDS to be refunded": "रिफंड होने वाला ज़्यादा TDS",
    "1 month": "1 महीना",
}

E = {
    # the form (tools/structure.py two_employers)
    "Employer 1, the one you left": "नियोक्ता 1, जिसे आपने छोड़ा", "Salary you were paid": "आपको मिला वेतन",
    "Gross, for the months you worked there this tax year": "सकल, इस कर वर्ष में वहाँ काम किए महीनों का",
    "TDS it deducted": "उसका काटा TDS", "From the last payslip or the Form 130 it gave you": "आख़िरी वेतन पर्ची से, या उसके दिए Form 130 से",
    "Employer 2, the one you joined": "नियोक्ता 2, जहाँ आप गए", "Salary for the year": "साल का वेतन",
    "Gross. Include the months still to come until 31 March 2027": "सकल। 31 मार्च 2027 तक आने वाले महीने भी जोड़ें",
    "TDS it deducts": "उसका काटा TDS",
    "So far, or for the whole year if you expect it to stay as it is": "अब तक का, या पूरे साल का अगर आपको लगता है कि यही चलेगा",
    "Salary months still to come": "वेतन के बचे महीने",
    "Used to spread any shortfall over the rest of the year": "कमी को साल के बाकी महीनों में बाँटने के लिए",
    "Interest, rent after the 30% deduction. Leave blank if none": "ब्याज, 30% कटौती के बाद किराया। न हो तो खाली छोड़ें",
    "HRA, LTA and other tax-free pay": "HRA, LTA और दूसरा कर-मुक्त वेतन", "Old regime only, for the whole year": "सिर्फ़ पुरानी व्यवस्था, पूरे साल का",
    "Deductions you will claim": "जो कटौतियाँ आप माँगेंगे",
    "Old regime only: 80C, 80D, home-loan interest, your own NPS": "सिर्फ़ पुरानी व्यवस्था: 80C, 80D, गृह ऋण का ब्याज, आपका अपना NPS",
    "When you would pay, and your age": "आप कब भरेंगे, और आपकी उम्र", "Day you would pay the shortfall": "जिस दिन आप कमी भरेंगे",
    "Blank: 31 July 2027, the due date of your return": "खाली छोड़ें तो 31 जुलाई 2027, आपके रिटर्न की अंतिम तारीख़",
    "I am 60 or older, resident, with no business income": "मेरी उम्र 60 या ज़्यादा है, मैं निवासी हूँ, और कोई कारोबारी आय नहीं",
    "Such people pay no advance tax": "ऐसे लोग अग्रिम कर नहीं भरते",
    # the result (static/t/struct-two.js)
    "Enter the salary from both employers for the year. Include the months still to come from the new one.":
        "दोनों नियोक्ताओं से साल का वेतन डालें। नए नियोक्ता के आने वाले महीने भी जोड़ें।",
    "Nothing more to pay.": "और कुछ नहीं भरना।",
    "<b>No advance tax for you.</b> A resident aged 60 or over with no business income pays no advance tax, so no interest runs before the due date. Pay the balance before you file.":
        "<b>आपके लिए अग्रिम कर नहीं।</b> 60 साल या ज़्यादा उम्र का निवासी, जिसकी कोई कारोबारी आय नहीं, अग्रिम कर नहीं भरता, इसलिए "
        "अंतिम तारीख़ से पहले कोई ब्याज नहीं चलता। बाकी कर रिटर्न भरने से पहले भरें।",
    "<b>When you file,</b> claim both employers’ TDS from Form 130, AIS and Form 26AS, and the standard deduction once.":
        "<b>रिटर्न भरते समय</b> दोनों नियोक्ताओं का TDS Form 130, AIS और Form 26AS से माँगें, और मानक कटौती एक ही बार।",
    "Check that both employers’ TDS appears in your AIS and Form 26AS before you file, and claim the standard deduction once.":
        "रिटर्न भरने से पहले देख लें कि दोनों नियोक्ताओं का TDS आपके AIS और Form 26AS में दिखता है, और मानक कटौती एक ही बार माँगें।",
    "If you pay the shortfall on": "अगर आप कमी इस दिन भरें", "Total to pay": "कुल भरना",
    "Salary from both employers": "दोनों नियोक्ताओं से वेतन", "Tax on the combined pay": "मिले-जुले वेतन पर कर",
    "TDS by employer 1": "नियोक्ता 1 का TDS", "TDS by employer 2": "नियोक्ता 2 का TDS",
    "Shortfall": "कमी", "Extra TDS to be refunded": "रिफंड होने वाला ज़्यादा TDS",
    "Added together: the tax is worked out on the whole year’s income": "दोनों जोड़े गए: कर पूरे साल की आय पर निकलता है",
    "Less HRA, LTA and other exemptions": "घटाएँ: HRA, LTA और दूसरी छूटें", "Old regime": "पुरानी व्यवस्था",
    "Less TDS by employer 1": "घटाएँ: नियोक्ता 1 का TDS", "Less TDS by employer 2": "घटाएँ: नियोक्ता 2 का TDS",
    "Interest under 234C (now 425)": "234C (अब 425) के तहत ब्याज",
    "1% a month on the part of each advance-tax instalment that was missed, rounded down to ₹100":
        "छूटी हर अग्रिम कर किस्त के हिस्से पर 1% महीना, ₹100 तक नीचे पूर्णांकित",
    "Interest under 234B (now 424)": "234B (अब 424) के तहत ब्याज",
    "Interest under 234A (now 423)": "234A (अब 423) के तहत ब्याज",
    "1% a month from the due date, 31 July 2027": "अंतिम तारीख़ 31 जुलाई 2027 से 1% महीना",
    "Interest is estimated for one payment on the date shown, with nothing paid before. Advance tax or self-assessment tax you have already paid should come off the shortfall first.":
        "ब्याज दिखाई गई तारीख़ पर एक ही भुगतान के लिए अंदाज़न है, पहले कुछ नहीं भरा। जो अग्रिम कर या स्व-आकलन कर आप भर चुके हैं, "
        "वह पहले कमी में से घटाएँ।",
    "TDS deducted": "कटा TDS", "Employer 1": "नियोक्ता 1", "Employer 2": "नियोक्ता 2",
    "31 July 2027, the due date": "31 जुलाई 2027, अंतिम तारीख़",
}

P = [
    (r"^Your TDS falls short by " + EM + A + EM2 + r"$", "आपका TDS $1$2$3 कम है"),
    (r"^Your TDS covers your tax, with " + EM + A + EM2 + r" to come back$", "आपका TDS आपका कर पूरा करता है, और $1$2$3 वापस आएँगे"),
    (r"^Your TDS matches your tax of " + EM + A + EM2 + r"$", "आपका TDS आपके कर $1$2$3 के बराबर है"),
    (r"^Your tax for the year is " + A + r" and your two employers deducted " + A + r"\. You owe the difference when you file, or earlier to avoid interest\.$",
     "साल का आपका कर $1 है और आपके दोनों नियोक्ताओं ने $2 काटा। फ़र्क़ आपको रिटर्न भरते समय देना है, या ब्याज से बचने के लिए उससे पहले।"),
    (r"^Your tax is " + A + r" and " + A + r" was deducted\. File your return to claim the refund\.$",
     "आपका कर $1 है और $2 कटा। रिफंड पाने के लिए रिटर्न भरें।"),
    (r"^(Each employer gave you (?:its own|a) .+? of income was left untaxed in TDS\.) (Each also .+)$", "$1 $2"),
    (r"^Each employer gave you its own ₹75,000 standard deduction; you get it once, so " + A + r" of income was left untaxed in TDS\.$",
     "हर नियोक्ता ने आपको अपनी ₹75,000 की मानक कटौती दी; यह एक ही बार मिलती है, इसलिए TDS में $1 की आय पर कर नहीं लगा।"),
    (r"^Each employer gave you a ₹50,000 standard deduction; you get it once, so " + A + r" of income was left untaxed in TDS\.$",
     "हर नियोक्ता ने आपको ₹50,000 की मानक कटौती दी; यह एक ही बार मिलती है, इसलिए TDS में $1 की आय पर कर नहीं लगा।"),
    (r"^Each also applied the zero-tax slabs and the rebate to its own pay alone\. Together the two TDS amounts would be " + A + r" against a true " + A + r"\.$",
     "हर एक ने शून्य कर वाले स्लैब और छूट (rebate) भी सिर्फ़ अपने वेतन पर लगाई। दोनों TDS मिलकर $1 होते, जबकि असली कर $2 है।"),
    (r"^Each also gave you the ₹2\.5 lakh tax-free slab and the lower slabs separately\. Together the two TDS amounts would be about " + A + r" against a true " + A + r"\.$",
     "हर एक ने ₹2.5 लाख का कर-मुक्त स्लैब और नीचे के स्लैब भी अलग-अलग दिए। दोनों TDS मिलकर लगभग $1 होते, जबकि असली कर $2 है।"),
    (r"^<b>Tell the new employer now\.</b> Give it Form 122 with your old salary and the TDS the old employer deducted, with Form 130 from the old employer\. It then deducts tax on the whole year’s pay: about " + A + r" a month over the (\d+) months? left\.$",
     "<b>नए नियोक्ता को अभी बताएँ।</b> उसे Form 122 दें, जिसमें पुराना वेतन और पुराने नियोक्ता का काटा TDS हो, साथ में पुराने नियोक्ता का Form 130। "
     "फिर वह पूरे साल के वेतन पर कर काटता है: बचे $2 महीनों में लगभग $1 महीना।"),
    (r"^<b>Tell the new employer now\.</b> Give it Form 122 with your old salary and the TDS the old employer deducted, with Form 130 from the old employer\. It then deducts tax on the whole year’s pay\.$",
     "<b>नए नियोक्ता को अभी बताएँ।</b> उसे Form 122 दें, जिसमें पुराना वेतन और पुराने नियोक्ता का काटा TDS हो, साथ में पुराने नियोक्ता का Form 130। "
     "फिर वह पूरे साल के वेतन पर कर काटता है।"),
    (r"^<b>Or pay it yourself\.</b> Pay the " + A + r" as advance tax on the e-filing portal by an instalment date, or as self-assessment tax before you file\.$",
     "<b>या ख़ुद भरें।</b> $1 ई-फ़ाइलिंग पोर्टल पर किसी किस्त की तारीख़ तक अग्रिम कर के रूप में भरें, या रिटर्न भरने से पहले स्व-आकलन कर के रूप में।"),
    (r"^<b>Pay early\.</b> With " + A + r" due after TDS, advance tax applies, and interest of 1% a month runs on what you leave unpaid\. Paying on " + D + r" costs about " + A + r"\.$",
     "<b>जल्दी भरें।</b> TDS के बाद $1 बकाया है, इसलिए अग्रिम कर लागू है, और जो बकाया छोड़ें उस पर 1% महीना ब्याज चलता है। $2 को भरने पर लगभग $3 लगेंगे।"),
    (r"^<b>No interest while the shortfall is under ₹10,000\.</b> Advance tax applies only when tax after TDS is ₹10,000 or more\. Pay it before you file by " + D + r"\.$",
     "<b>कमी ₹10,000 से कम रहे तो ब्याज नहीं।</b> अग्रिम कर तभी लागू होता है जब TDS के बाद कर ₹10,000 या ज़्यादा हो। $1 तक रिटर्न भरने से पहले भर दें।"),
    (r"^Interest if you pay on " + D + r"$", "$1 को भरें तो ब्याज"),
    (r"^(\d+) months? at 1% from 1 April 2027$", "1 अप्रैल 2027 से 1% पर $1 महीने"),
    (r"^Changed jobs this year: my TDS falls short by " + A + r" against a tax of " + A + r"\.$",
     "इस साल नौकरी बदली: $2 के कर के मुक़ाबले मेरा TDS $1 कम है।"),
]
