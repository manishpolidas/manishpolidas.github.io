"""Hindi page hi/pre-filing-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/filing_guide.py (the form, form3), static/t/fguide-lib.js (TB.fguide.list) and
static/t/fguide-list.js (the ticks). Dates and amounts in the list are the script's; the ones with a link come
through the patterns (LNK keeps the link as the script writes it)."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import EM, EM2, LNK

PAGE = dict(
    name="रिटर्न भरने से पहले की जाँच-सूची",
    title=f"ITR भरने से पहले की जाँच-सूची: ज़रूरी काग़ज़ और क़दम, हिन्दी में | {C.SITE_NAME}",
    desc="जो आप पर लागू हो उस पर निशान लगाएँ, और रिटर्न भरने से पहले जुटाने वाले काग़ज़ों और उठाने वाले क़दमों की अपनी सूची पाएँ।",
    blurb="जो लागू हो उस पर निशान लगाएँ: जुटाने वाले काग़ज़ और रिटर्न से पहले के क़दम, आपकी अपनी सूची।",
    h1="रिटर्न भरने से पहले की जाँच-सूची",
    lede="जो आप पर लागू हो उस पर निशान लगाएँ और अपनी सूची पाएँ: जुटाने वाले काग़ज़, ई-फ़ाइलिंग पोर्टल पर हर एक कहाँ मिलेगा, और क़दम सही क्रम में, "
         "AIS जाँचने से लेकर रिटर्न के ई-सत्यापन तक। आपके निशान इसी ब्राउज़र में रहते हैं।",
    small="यह आपकी चुनी स्थितियों के लिए एक आम सूची देता है। कंपनियों, फ़र्मों, ट्रस्टों और असामान्य मामलों के नियम अलग हैं, और पोर्टल के मेन्यू "
          "समय-समय पर बदलते हैं। " + SHORT,
    secs=[("इसे कैसे इस्तेमाल करें", [
        "<b>जो लागू हो उस पर निशान लगाएँ।</b> अपने साल से मेल खाती स्थितियाँ चुनें। सूची आपके निशानों के साथ बदलती है।",
        "<b>काग़ज़ जुटाएँ।</b> पहली सूची से शुरू करें। छोटे अक्षरों में लिखा है कि हर काग़ज़ कहाँ से मिलेगा।",
        "<b>क़दम उठाएँ।</b> इन्हें क्रम से करें: क्रम मायने रखता है, क्योंकि AIS जाँचना व्यवस्था चुनने और रिटर्न भरने से पहले आता है।",
        "<b>प्रिंट करें या सहेजें।</b> सूची के नीचे “प्रिंट करें या PDF में सहेजें” इस्तेमाल करें। आपके निशान इसी ब्राउज़र में रहते हैं, कहीं भेजे नहीं जाते।"]),
          ("ई-फ़ाइलिंग पोर्टल पर चीज़ें कहाँ हैं", [
        "<b>AIS और TIS:</b> लॉग इन करें, फिर AIS (या e-File, Income Tax Return, View AIS)। किसी प्रविष्टि पर “Optional” बटन से फ़ीडबैक दें।",
        "<b>Form 26AS या Form 168:</b> e-File, Income Tax Returns, फिर View Form 26AS (2025-26 तक) या कर वर्ष 2026-27 से View ATS।",
        "<b>बैंक खाते का सत्यापन:</b> My Profile, फिर My Bank Account।",
        "<b>बाक़ी कर भरना:</b> e-File, e-Pay Tax, फिर स्व-आकलन कर (self-assessment tax) चुनें।",
        "<b>रिटर्न भरना:</b> e-File, Income Tax Returns, File Income Tax Return।",
        "<b>ई-सत्यापन:</b> e-File, Income Tax Returns, e-Verify Return, या रिटर्न भरने के बाद आए ईमेल का लिंक।"]),
          ("आम ग़लतियाँ", [
        "सिर्फ़ Form 130 से रिटर्न भरना। ब्याज, लाभांश और शेयर बिक्री AIS में होते हैं, Form 130 में नहीं।",
        "TDS क्रेडिट न जाँचना। Form 26AS में न हो तो उसका दावा नहीं हो सकता।",
        "बैंक खाते की जाँच छोड़ देना। रिफंड सिर्फ़ सत्यापित खाते में जाता है।",
        "रिटर्न भरकर ई-सत्यापन भूल जाना। 30 दिन में सत्यापित न हुआ रिटर्न अमान्य माना जाता है।",
        "ग़लत चालान से कर भरना। चालान ITNS 280N में माइनर हेड 300 स्व-आकलन कर है और 100 अग्रिम कर। ग़लत कर निर्धारण वर्ष या हेड में भरा हो तो "
        "ई-फ़ाइलिंग पोर्टल पर Challan Correction से एक बार ख़ुद ठीक कर सकते हैं: कर निर्धारण वर्ष भुगतान के 7 दिन के भीतर, हेड 30 दिन के भीतर। "
        "उसके बाद अपने कर निर्धारण अधिकारी से कहें।"]),
          ("सवाल", [
        "<b>ई-सत्यापन के लिए कितना समय है?</b> रिटर्न भरने से 30 दिन। बाद में सत्यापन करें तो रिटर्न उसी दिन भरा माना जाता है, और कभी सत्यापित न "
        "हुआ रिटर्न अमान्य माना जाता है।",
        "<b>क्या रिटर्न के साथ काग़ज़ लगाने हैं?</b> नहीं। रिटर्न बिना काग़ज़ों के भरा जाता है, पर विभाग माँगे तो दिखाने के लिए सबूत रखने होते हैं।",
        "<b>AIS क्या है और पहले क्यों?</b> सालाना सूचना विवरण (Annual Information Statement) में वह आय होती है जो विभाग जानता है, जैसे वेतन, "
        "ब्याज, लाभांश और शेयर बिक्री। इससे रिटर्न मेल न खाए तो नोटिस आ सकता है, इसलिए पहले इसे जाँचें और ग़लत प्रविष्टियों पर फ़ीडबैक दें।",
        "<b>क्या Form 16 अब Form 130 है?</b> हाँ, आयकर नियम, 2026 के तहत। Form 26AS कर वर्ष 2026-27 से Form 168 के रूप में दिखता है, हालाँकि पोर्टल "
        "अब भी दोनों नाम इस्तेमाल करता है।",
        "<b>कौन सी व्यवस्था चुनूँ?</b> दोनों तरह से अपना कर निकालें। कारोबार की आय न हो तो चुनाव रिटर्न में होता है, अंतिम तारीख़ तक भरे रिटर्न में।"])])

W = {}

E = {
    # the form (tools/filing_guide.py form3)
    "Your checklist": "आपकी जाँच-सूची", "This year I had": "इस साल मेरे पास था",
    "Salary from one employer": "एक नियोक्ता से वेतन",
    "Salary from more than one employer, or I changed jobs": "एक से ज़्यादा नियोक्ताओं से वेतन, या मैंने नौकरी बदली",
    "Interest from savings accounts, FDs or the post office": "बचत खाते, FD या डाकघर से ब्याज",
    "Rent I pay, for HRA or the 80GG deduction (now section 134)": "मेरा दिया किराया, HRA या 80GG कटौती (अब धारा 134) के लिए",
    "A home loan": "होम लोन", "A house I let out": "किराये पर दिया मकान",
    "Investments or insurance for 80C, 80D or NPS (now sections 123, 126 and 124)": "80C, 80D या NPS के लिए निवेश या बीमा (अब धाराएँ 123, 126 और 124)",
    "Donations to charity": "संस्थाओं को दान", "Sales of shares, funds, property, gold or crypto": "शेयर, फ़ंड, संपत्ति, सोना या क्रिप्टो की बिक्री",
    "Freelance, business or professional income": "फ़्रीलांस, कारोबार या पेशे की आय", "Assets or income abroad": "विदेश में संपत्ति या आय",
    "Your regime": "आपकी व्यवस्था", "Tax regime": "कर व्यवस्था", "Not sure yet": "अभी पक्का नहीं",
    "The new regime is the default; the old one needs the proofs for rent, 80C and the like":
        "नई व्यवस्था अपने आप लागू होती है; पुरानी के लिए किराये, 80C वग़ैरह के सबूत चाहिए",
    "Choose what applies to you to see your list.": "अपनी सूची देखने के लिए चुनें कि आप पर क्या लागू होता है।",
    # results (static/t/fguide-lib.js F.list)
    "Choose what applies to you this year. Everyone needs the AIS and Form 26AS; the rest of the list depends on your answers.":
        "चुनें कि इस साल आप पर क्या लागू होता है। AIS और Form 26AS सबको चाहिए; बाक़ी सूची आपके जवाबों पर निर्भर है।",
    "Form 130, the old Form 16": "Form 130, पुराना Form 16", "Form 130, the old Form 16, from each employer": "हर नियोक्ता से Form 130, पुराना Form 16",
    "Your employer’s HR or payroll team gives it after the year ends, usually by mid-June 2027. It shows your salary, the exemptions and deductions they allowed, and the tax they deducted.":
        "साल ख़त्म होने के बाद नियोक्ता की HR या पेरोल टीम देती है, आम तौर पर जून 2027 के बीच तक। इसमें आपका वेतन, उनकी दी छूटें और कटौतियाँ, और "
        "उनका काटा कर दिखता है।",
    "Your employer’s HR or payroll team gives it after the year ends, usually by mid-June 2027. It shows your salary, the exemptions and deductions they allowed, and the tax they deducted. Each employer’s covers only its own months: add them up, and check the standard deduction and 80C weren’t given by both.":
        "साल ख़त्म होने के बाद नियोक्ता की HR या पेरोल टीम देती है, आम तौर पर जून 2027 के बीच तक। इसमें आपका वेतन, उनकी दी छूटें और कटौतियाँ, और "
        "उनका काटा कर दिखता है। हर नियोक्ता का Form सिर्फ़ उसके अपने महीनों का होता है: इन्हें जोड़ें, और जाँचें कि मानक कटौती और 80C दोनों ने न "
        "दे दिए हों।",
    "Your March 2027 payslip": "मार्च 2027 की आपकी वेतन पर्ची",
    "It shows the year’s totals, so you can check Form 130 and the allowances in it.": "इसमें साल भर का जोड़ होता है, जिससे आप Form 130 और उसके भत्ते जाँच सकते हैं।",
    "Annual Information Statement (AIS) and Taxpayer Information Summary (TIS)": "सालाना सूचना विवरण (AIS) और करदाता सूचना सारांश (TIS)",
    "Form 26AS, the annual tax statement": "Form 26AS, सालाना कर विवरण",
    "Interest certificates for savings accounts, FDs and RDs": "बचत खाते, FD और RD के ब्याज प्रमाणपत्र",
    "From net banking or your branch, for April 2026 to March 2027, and the passbook for post office schemes. Banks that deducted TDS also give a TDS certificate (the old Form 16A). Compare them with the AIS, which can miss some interest.":
        "नेट बैंकिंग या अपनी शाखा से, अप्रैल 2026 से मार्च 2027 के लिए, और डाकघर योजनाओं के लिए पासबुक। जिन बैंकों ने TDS काटा वे TDS प्रमाणपत्र "
        "(पुराना Form 16A) भी देते हैं। इन्हें AIS से मिलाएँ, जिसमें कुछ ब्याज छूट सकता है।",
    "Rent receipts and the rent agreement": "किराये की रसीदें और किरायानामा",
    "For HRA, or the 80GG deduction if you get no HRA, in the old regime. Your landlord’s PAN is needed if the rent is over ₹1 lakh a year.":
        "पुरानी व्यवस्था में HRA के लिए, या HRA न मिले तो 80GG कटौती के लिए। किराया साल में ₹1 लाख से ज़्यादा हो तो मकान-मालिक का PAN चाहिए।",
    "Proofs for 80C, 80D and NPS": "80C, 80D और NPS के सबूत",
    "Life and health insurance premium receipts, the PPF passbook, ELSS statements, children’s tuition fee receipts and your NPS statement. Only what isn’t already in Form 130 needs adding in the return.":
        "जीवन और स्वास्थ्य बीमा प्रीमियम की रसीदें, PPF पासबुक, ELSS स्टेटमेंट, बच्चों की ट्यूशन फ़ीस की रसीदें और आपका NPS स्टेटमेंट। रिटर्न में सिर्फ़ "
        "वही जोड़ना है जो Form 130 में पहले से नहीं।",
    "Home-loan interest certificate": "होम लोन ब्याज प्रमाणपत्र",
    "From your lender’s website or app: it splits the year’s interest and principal. For a home you live in the interest counts only in the old regime; for a let-out home it counts in both.":
        "क़र्ज़ देने वाले की वेबसाइट या ऐप से: इसमें साल का ब्याज और मूलधन अलग-अलग होता है। जिस घर में आप रहते हैं उसका ब्याज सिर्फ़ पुरानी व्यवस्था में "
        "गिना जाता है; किराये पर दिए घर का दोनों में।",
    "Donation certificates from each charity": "हर संस्था से दान का प्रमाणपत्र",
    "The charity issues one after the year ends (Form 114, once called Form 10BE). Check that your PAN is on it. Cash donations over ₹2,000 don’t count.":
        "साल ख़त्म होने के बाद संस्था देती है (Form 114, पहले Form 10BE)। जाँचें कि उस पर आपका PAN है। ₹2,000 से ज़्यादा नक़द दान नहीं गिना जाता।",
    "Capital gains statements": "पूँजीगत लाभ के स्टेटमेंट",
    "Your broker’s capital gains report for April 2026 to March 2027; one consolidated statement for all your mutual funds from CAMS or KFintech; for property, the sale and purchase deeds and bills for improvements; for crypto, each exchange’s tax report.":
        "अप्रैल 2026 से मार्च 2027 की आपके ब्रोकर की पूँजीगत लाभ रिपोर्ट; सारे म्यूचुअल फ़ंड का CAMS या KFintech से एक संयुक्त स्टेटमेंट; संपत्ति के लिए "
        "बिक्री और ख़रीद के दस्तावेज़ और सुधार के बिल; क्रिप्टो के लिए हर एक्सचेंज की कर रिपोर्ट।",
    "Rent received and property tax paid": "मिला किराया और भरा संपत्ति कर",
    "The rent agreement and the bank entries for the rent, and the receipts for municipal tax you paid during the year.":
        "किरायानामा और किराये की बैंक प्रविष्टियाँ, और साल में भरे नगरपालिका कर की रसीदें।",
    "Business or freelance records": "कारोबार या फ़्रीलांस का हिसाब",
    "Invoices, receipts for expenses, bank statements and, if you’re registered, your GST returns. Check the TDS on your fees appears in Form 26AS.":
        "बिल, ख़र्चों की रसीदें, बैंक स्टेटमेंट और, पंजीकृत हों तो, आपके GST रिटर्न। जाँचें कि आपकी फ़ीस पर कटा TDS Form 26AS में दिखता है।",
    "Statements for everything you hold abroad": "विदेश में रखी हर चीज़ के स्टेटमेंट",
    "For each foreign bank or broker account and RSU holding: the peak and closing value and the income, for the calendar year the form asks for (so far January to December). RSU vest and sale records come from your stock plan site. To claim credit for foreign tax, file the foreign tax credit form (Form 67 under the old rules) before your return.":
        "हर विदेशी बैंक या ब्रोकर खाते और RSU के लिए: सबसे ऊँचा और साल के अंत का मूल्य, और आय, उस कैलेंडर वर्ष के लिए जो फ़ॉर्म माँगता है (अब तक जनवरी "
        "से दिसंबर)। RSU मिलने और बिक्री के रिकॉर्ड आपकी स्टॉक प्लान साइट से मिलते हैं। विदेशी कर का क्रेडिट लेने के लिए रिटर्न से पहले विदेशी कर क्रेडिट "
        "फ़ॉर्म भरें (पुराने नियमों में Form 67)।",
    "Last year’s return": "पिछले साल का रिटर्न",
    "The acknowledgement and computation, for any losses you carry forward and to compare this year’s figures.":
        "पावती और हिसाब, आगे ले जाए गए घाटों के लिए और इस साल के आँकड़ों से मिलाने के लिए।",
    "PAN linked to Aadhaar, with your mobile number on Aadhaar": "आधार से जुड़ा PAN, और आधार पर आपका मोबाइल नंबर",
    "Check your AIS and flag mistakes": "अपना AIS जाँचें और ग़लतियाँ बताएँ",
    "Go through every entry. If one is wrong, counted twice or not yours, give feedback on it with the “Optional” button in the AIS. Income in the AIS that’s missing from your return can bring a notice.":
        "हर प्रविष्टि देखें। कोई ग़लत हो, दो बार गिनी गई हो या आपकी न हो, तो AIS में “Optional” बटन से उस पर फ़ीडबैक दें। AIS की जो आय रिटर्न में छूट "
        "जाए, उससे नोटिस आ सकता है।",
    "Match your TDS": "अपना TDS मिलाएँ",
    "The TDS in Form 130 and your certificates should appear in Form 26AS. If some is missing, the deductor usually has your PAN wrong: ask them to correct their TDS return. The January to March TDS shows up only after 31 May.":
        "Form 130 और आपके प्रमाणपत्रों का TDS Form 26AS में दिखना चाहिए। कुछ न दिखे तो अक्सर काटने वाले के पास आपका PAN ग़लत होता है: उनसे अपना TDS "
        "रिटर्न ठीक करवाएँ। जनवरी से मार्च का TDS 31 मई के बाद ही दिखता है।",
    "The TDS in your certificates should appear in Form 26AS. If some is missing, the deductor usually has your PAN wrong: ask them to correct their TDS return. The January to March TDS shows up only after 31 May.":
        "आपके प्रमाणपत्रों का TDS Form 26AS में दिखना चाहिए। कुछ न दिखे तो अक्सर काटने वाले के पास आपका PAN ग़लत होता है: उनसे अपना TDS रिटर्न ठीक "
        "करवाएँ। जनवरी से मार्च का TDS 31 मई के बाद ही दिखता है।",
    "Choose your regime": "अपनी व्यवस्था चुनें", "Pre-validate your bank account": "अपना बैंक खाता पहले से सत्यापित करें",
    "Pay any tax due before you file": "रिटर्न से पहले बाक़ी कर भरें",
    "If your tax is more than your TDS and advance tax, pay the rest through e-Pay Tax on the portal as self-assessment tax for tax year 2026-27, then enter the challan in your return. Filing with tax still unpaid can make the return defective and adds interest.":
        "आपका कर TDS और अग्रिम कर से ज़्यादा हो तो बाक़ी रकम पोर्टल पर e-Pay Tax से कर वर्ष 2026-27 के स्व-आकलन कर के रूप में भरें, फिर चालान रिटर्न "
        "में डालें। कर बाक़ी रहते रिटर्न भरने से रिटर्न में कमी (defective) मानी जा सकती है और ब्याज जुड़ता है।",
    "File by 31 July 2027": "31 जुलाई 2027 तक रिटर्न भरें", "File by 31 August 2027": "31 अगस्त 2027 तक रिटर्न भरें",
    "File by 31 October 2027 with a tax audit, or late by 31 December 2027": "कर ऑडिट हो तो 31 अक्टूबर 2027 तक, या देर से 31 दिसंबर 2027 तक भरें",
    "File a late return by 31 December 2027": "देर से भरा रिटर्न 31 दिसंबर 2027 तक भरें",
    "E-verify within 30 days": "30 दिन के भीतर ई-सत्यापन करें",
    "Use an Aadhaar OTP, net banking, or an EVC from your pre-validated bank or demat account, or post the signed ITR-V to the CPC in Bengaluru so it arrives within 30 days. Verify late and the return counts as filed on the day you verify; never verify it and it doesn’t count at all.":
        "आधार OTP, नेट बैंकिंग, या पहले से सत्यापित बैंक या डीमैट खाते के EVC का इस्तेमाल करें, या हस्ताक्षर किया ITR-V बेंगलुरु के CPC को डाक से भेजें ताकि "
        "30 दिन के भीतर पहुँचे। देर से सत्यापन करें तो रिटर्न सत्यापन के दिन भरा माना जाता है; कभी सत्यापन न करें तो वह गिना ही नहीं जाता।",
    "Watch for the intimation and your refund": "सूचना (intimation) और अपने रिफंड पर नज़र रखें",
    "After processing, the department emails an intimation (under section 143(1), now 270). If it proposes a change, you have 30 days to reply. Track any refund on the portal.":
        "प्रोसेसिंग के बाद विभाग सूचना ईमेल करता है (धारा 143(1), अब 270 के तहत)। उसमें कोई बदलाव प्रस्तावित हो तो जवाब के लिए 30 दिन हैं। रिफंड पोर्टल पर देखते रहें।",
    "Keep your proofs": "अपने सबूत रखें",
    "Returns go in without attachments, so keep the receipts, certificates and statements in case the department asks for them.":
        "रिटर्न बिना काग़ज़ों के जाता है, इसलिए रसीदें, प्रमाणपत्र और स्टेटमेंट रखें, अगर विभाग माँगे।",
    "Documents to gather": "जुटाने वाले काग़ज़", "Steps, in order": "क़दम, क्रम से", "Clear the ticks": "निशान हटाएँ",
    "Tick them off as you go: the ticks stay in this browser. Print it or save it as a PDF from the link below.":
        "जैसे-जैसे करें, निशान लगाते जाएँ: निशान इसी ब्राउज़र में रहते हैं। नीचे के लिंक से प्रिंट करें या PDF में सहेजें।",
    "Form 16 became Form 130 and Form 26AS became Form 168 under the Income-tax Rules, 2026, though the portal still uses the old names in places.":
        "आयकर नियम, 2026 के तहत Form 16 अब Form 130 और Form 26AS अब Form 168 है, हालाँकि पोर्टल कई जगह अब भी पुराने नाम इस्तेमाल करता है।",
    "Portal menu names were checked on 8 December 2026 and change from time to time.": "पोर्टल के मेन्यू के नाम 8 दिसंबर 2026 को जाँचे गए थे और समय-समय पर बदलते हैं।",
    "Done": "हो गया", "Item": "मद", "Where to get it, or how": "कहाँ से या कैसे मिलेगा",
    "old vs new regime calculator": "पुरानी बनाम नई व्यवस्था कैलकुलेटर", "Find your ITR form": "अपना ITR फ़ॉर्म खोजें",
    "Check with the two-employers calculator": "दो नियोक्ता कैलकुलेटर से जाँचें", "e-filing portal": "ई-फ़ाइलिंग पोर्टल",
}

_REG_BIZ = ("With business income the new regime applies unless you choose the old regime in a return filed by the due date "
            r"\(Form 10-IEA under the old rules; the choice is now made in the return itself\), and you can come back to the new regime only once\. ")
_REG_NO = r"With no business income you choose in the return itself, filed by the due date; a late return is taxed in the new regime\. "
_FILE = r"On the portal: e-File, then Income Tax Returns, then File Income Tax Return, choosing tax year 2026-27\. "
_FILE_HI = "पोर्टल पर: e-File, फिर Income Tax Returns, फिर File Income Tax Return, कर वर्ष 2026-27 चुनकर। "
_ITR = r" Not sure which form\? " + LNK + r"Find your ITR form</a>\.$"
_ITR_HI = " कौन सा फ़ॉर्म, पक्का नहीं? $1अपना ITR फ़ॉर्म खोजें</a>।"

P = [
    # pre-filing-checklist (static/t/fguide-lib.js F.list)
    (r"^On the " + LNK + r"e-filing portal</a>: log in and open AIS \(also under e-File, Income Tax Return, View AIS\)\. It lists the salary, interest, dividends, share and property sales and TDS reported against your PAN; the TIS adds them up by category\.$",
     "$1ई-फ़ाइलिंग पोर्टल</a> पर: लॉग इन करके AIS खोलें (e-File, Income Tax Return, View AIS में भी)। इसमें आपके PAN पर दर्ज वेतन, ब्याज, लाभांश, "
     "शेयर और संपत्ति की बिक्री और TDS होते हैं; TIS इन्हें श्रेणी के हिसाब से जोड़ता है।"),
    (r"^On the " + LNK + r"e-filing portal</a>: e-File, then Income Tax Returns, then View Form 26AS \(for years up to 2025-26\) or View ATS from tax year 2026-27, where it is numbered Form 168\. It shows the TDS and TCS against your PAN and the tax you paid yourself\.$",
     "$1ई-फ़ाइलिंग पोर्टल</a> पर: e-File, फिर Income Tax Returns, फिर View Form 26AS (2025-26 तक के सालों के लिए) या कर वर्ष 2026-27 से View ATS, "
     "जहाँ इसका नंबर Form 168 है। इसमें आपके PAN पर TDS और TCS, और आपका ख़ुद भरा कर दिखता है।"),
    (r"^Check the link status on the " + LNK + r"e-filing portal</a> without logging in, and that Aadhaar has your current mobile number: the easiest way to verify your return is an OTP sent to it\.$",
     "$1ई-फ़ाइलिंग पोर्टल</a> पर बिना लॉग इन किए जुड़ाव की स्थिति देखें, और जाँचें कि आधार पर आपका मौजूदा मोबाइल नंबर है: रिटर्न सत्यापित करने का "
     "सबसे आसान तरीक़ा उस पर आया OTP है।"),
    (r"^On the " + LNK + r"e-filing portal</a>: My Profile, then My Bank Account\. Only a validated account can be named for a refund, so do it before you file\. A validated account can also generate an EVC to verify your return\.$",
     "$1ई-फ़ाइलिंग पोर्टल</a> पर: My Profile, फिर My Bank Account। रिफंड के लिए सिर्फ़ सत्यापित खाता दिया जा सकता है, इसलिए रिटर्न से पहले यह कर लें। "
     "सत्यापित खाते से रिटर्न सत्यापित करने के लिए EVC भी बनता है।"),
    (r"^" + _REG_BIZ + r"Work out your tax both ways with the " + LNK + r"old vs new regime calculator</a>\.$",
     "कारोबार की आय हो तो नई व्यवस्था लागू होती है, जब तक आप अंतिम तारीख़ तक भरे रिटर्न में पुरानी व्यवस्था न चुनें (पुराने नियमों में Form 10-IEA; अब "
     "यह चुनाव रिटर्न में ही होता है), और नई व्यवस्था में सिर्फ़ एक बार लौट सकते हैं। $1पुरानी बनाम नई व्यवस्था कैलकुलेटर</a> से दोनों तरह अपना कर निकालें।"),
    (r"^" + _REG_NO + r"Work out your tax both ways with the " + LNK + r"old vs new regime calculator</a>\.$",
     "कारोबार की आय न हो तो चुनाव रिटर्न में ही होता है, अंतिम तारीख़ तक भरे रिटर्न में; देर से भरे रिटर्न पर नई व्यवस्था से कर लगता है। $1पुरानी बनाम नई "
     "व्यवस्था कैलकुलेटर</a> से दोनों तरह अपना कर निकालें।"),
    (r"^" + _FILE + r"It is due on 31 July 2027\. A late return is possible until 31 December 2027, with a fee\." + _ITR,
     _FILE_HI + "अंतिम तारीख़ 31 जुलाई 2027 है। देर से भरा रिटर्न 31 दिसंबर 2027 तक फ़ीस के साथ भरा जा सकता है।" + _ITR_HI),
    (r"^" + _FILE + r"With business income it is due on 31 August 2027, or 31 October 2027 if your accounts need a tax audit\. A late return is possible until 31 December 2027, with a fee\." + _ITR,
     _FILE_HI + "कारोबार की आय हो तो अंतिम तारीख़ 31 अगस्त 2027 है, या हिसाब का कर ऑडिट ज़रूरी हो तो 31 अक्टूबर 2027। देर से भरा रिटर्न 31 दिसंबर 2027 "
     "तक फ़ीस के साथ भरा जा सकता है।" + _ITR_HI),
    (r"^" + _FILE + r"The 31 August 2027 due date has passed; it is 31 October 2027 if your accounts need a tax audit\. Otherwise you can still file a late return until 31 December 2027, with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh\." + _ITR,
     _FILE_HI + "31 अगस्त 2027 की अंतिम तारीख़ निकल गई; हिसाब का कर ऑडिट ज़रूरी हो तो यह 31 अक्टूबर 2027 है। नहीं तो देर से भरा रिटर्न 31 दिसंबर 2027 तक "
     "₹1,000 की फ़ीस के साथ, या आय ₹5 लाख से ज़्यादा हो तो ₹5,000 के साथ, भर सकते हैं।" + _ITR_HI),
    (r"^" + _FILE + r"The due date has passed\. You can still file a late return until 31 December 2027, with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh\." + _ITR,
     _FILE_HI + "अंतिम तारीख़ निकल गई। देर से भरा रिटर्न 31 दिसंबर 2027 तक ₹1,000 की फ़ीस के साथ, या आय ₹5 लाख से ज़्यादा हो तो ₹5,000 के साथ, भर सकते हैं।"
     + _ITR_HI),
    (r"^<b>In the new regime</b> rent, 80C, 80D and donations don’t cut your tax, so you don’t need those proofs unless you choose the old regime\. Compare first with the "
     + LNK + r"old vs new regime calculator</a>\.$",
     "<b>नई व्यवस्था में</b> किराया, 80C, 80D और दान से आपका कर नहीं घटता, इसलिए पुरानी व्यवस्था न चुनें तो इनके सबूतों की ज़रूरत नहीं। पहले $1पुरानी बनाम "
     "नई व्यवस्था कैलकुलेटर</a> से तुलना करें।"),
    (r"^<b>Two employers, two Form 130s\.</b> Each may have allowed the standard deduction and the lower slabs on its own part of your pay, so too little tax is often deducted: expect to pay some before you file\. "
     + LNK + r"Check with the two-employers calculator</a>\.$",
     "<b>दो नियोक्ता, दो Form 130।</b> हो सकता है दोनों ने आपके वेतन के अपने हिस्से पर मानक कटौती और नीचे के स्लैब दे दिए हों, इसलिए अक्सर कम कर कटता है: "
     "रिटर्न से पहले कुछ भरने की उम्मीद रखें। $1दो नियोक्ता कैलकुलेटर से जाँचें</a>।"),
    (r"^<b>Assets abroad:</b> as a resident you list every foreign account and holding in Schedule FA, even one that earned nothing\. Leaving one out can bring a penalty under the black money law\.$",
     "<b>विदेश में संपत्ति:</b> निवासी के रूप में आपको हर विदेशी खाता और होल्डिंग Schedule FA में बतानी होती है, उस पर कुछ न कमाया हो तब भी। एक भी छोड़ने पर "
     "काले धन क़ानून के तहत जुर्माना आ सकता है।"),
    (r"^<b>Not sure of your regime\?</b> Gather the old-regime proofs anyway: you can decide when you file, as long as you have no business income and file on time\.$",
     "<b>व्यवस्था पक्की नहीं?</b> पुरानी व्यवस्था के सबूत फिर भी जुटा लें: कारोबार की आय न हो और समय पर भरें, तो रिटर्न भरते समय तय कर सकते हैं।"),
    (r"^Your checklist: " + EM + r"(\d+) documents" + EM2 + r" and (\d+) steps$", "आपकी जाँच-सूची: $1$2 काग़ज़$3 और $4 क़दम"),
    (r"^(\d+) of (\d+) done$", "$2 में से $1 हो गए"),
    (r"^(\d{1,2})\. (Check your AIS and flag mistakes|Match your TDS|Choose your regime|Pre-validate your bank account|Pay any tax due before you file"
     r"|File (?:by|a late return by) [^<]+|E-verify within 30 days|Watch for the intimation and your refund|Keep your proofs)$", "$1. $2"),
    (r"^My checklist for filing my tax year 2026-27 return: (\d+) documents and (\d+) steps\.$",
     "कर वर्ष 2026-27 का रिटर्न भरने के लिए मेरी जाँच-सूची: $1 काग़ज़ और $2 क़दम।"),
]


def _plain(pats):
    """Tag-less copies of the patterns with a link (Copy result and WhatsApp strip the tags): the link's group stays,
    empty, so the template's numbers still fit."""
    out = []
    for rx, tpl in pats:
        if LNK in rx:
            out.append((rx.replace(LNK, "()").replace("</a>", ""), tpl.replace("</a>", "")))
    return out

E.update({"Documents:": "काग़ज़:", "Steps:": "क़दम:", "My pre-filing checklist for tax year 2026-27": "कर वर्ष 2026-27 के लिए मेरी रिटर्न से पहले की जाँच-सूची"})
P += _plain(P) + [
    (r"^\[ \] (\d{1,2})\. ([^:<\n]+?): ([^<\n]+)$", "[ ] $1. $2: $3"),
    (r"^\[ \] ([^:<\n]+?): ([^<\n]+)$", "[ ] $1: $2"),
]
