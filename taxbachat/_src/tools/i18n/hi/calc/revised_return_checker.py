"""Hindi page hi/revised-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/returns.py (the revised return checker's form), static/t/ret-revised.js with t/ret-core.js
(TB.ret.checker)."""
from tools.i18n.hi.calc.vehicle_loan_emi_calculator import untag
from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import D

_Y = r"(20\d\d-\d\d|2020-21 or earlier)"
_REVTXT = r"if you filed a return, it may open only after the revised window closes on " + D + r": check the portal"
_REVTXT_HI = "अगर आपने रिटर्न भरा है, तो यह शायद संशोधन का समय $N को ख़त्म होने के बाद ही खुले: पोर्टल पर जाँचें"

PAGE = dict(
    name="संशोधित रिटर्न जाँच",
    title="संशोधित रिटर्न (revised return) जाँच | TaxBachat",
    desc="भरे हुए रिटर्न में ग़लती मिली? देखें कि उसे संशोधित करें, अद्यतन रिटर्न भरें, सुधार (rectification) माँगें या नोटिस का जवाब दें, और किस तारीख़ तक।",
    blurb="भरे रिटर्न में ग़लती मिली? देखें कि संशोधित करें, अद्यतन रिटर्न भरें, सुधार माँगें या नोटिस का जवाब दें, आपके साल की आख़िरी तारीख़ के साथ।",
    h1="संशोधित रिटर्न जाँच",
    lede="रिटर्न भरने के बाद ग़लती दिखी? बताएँ कि क्या ग़लत हुआ और आपका रिटर्न किस हाल में है। आपको सही रास्ता, आपके कर वर्ष के लिए उसकी आख़िरी तारीख़, "
         "वह क्या सुधार सकता है और क्या नहीं, और क़दम दिखेंगे।",
    small="यह आम मामलों की गाइड है, आपके मामले पर फ़ैसला नहीं। जिस साल का निर्धारण (assessment), तलाशी या सर्वे चल रहा हो, उसके अपने नियम हैं। " + SHORT,
    secs=[("कर वर्ष के हिसाब से आख़िरी तारीख़ें", [
        "2025-26: विलंबित रिटर्न 31 दिसंबर 2026 तक; संशोधित रिटर्न 31 मार्च 2027 तक (31 दिसंबर 2026 के बाद फ़ीस); अद्यतन रिटर्न 31 दिसंबर 2026 के बाद, "
        "31 मार्च 2031 तक।",
        "2026-27: विलंबित रिटर्न 31 दिसंबर 2027 तक; संशोधित रिटर्न 31 मार्च 2028 तक (31 दिसंबर 2027 के बाद फ़ीस); अद्यतन रिटर्न 31 दिसंबर 2027 के बाद, "
        "31 मार्च 2032 तक।",
        "2024-25, 2023-24, 2022-23 और 2021-22: विलंबित और संशोधित रिटर्न बंद; अद्यतन रिटर्न क्रमशः 31 मार्च 2030, 2029, 2028 और 2027 तक।",
        "कर वर्ष ख़त्म होने के नौ महीने (31 दिसंबर) के बाद संशोधित रिटर्न पर फ़ीस लगती है: कुल आय ₹5 लाख या कम हो तो ₹1,000, उससे ऊपर ₹5,000 (अधिनियम की धारा 428(b); "
        "2025-26 के लिए 1961 के अधिनियम की धारा 234I)। निर्धारण पूरा हो जाने पर संशोधित रिटर्न नहीं भरा जा सकता।",
        "अद्यतन रिटर्न का पहला 25% वाला दायरा “धारा 263(4) या (5) का समय ख़त्म होने के बाद” शुरू होता है (धारा 267(5)(a); 2025-26 के लिए 1961 के अधिनियम की धारा 140B(3))। "
        "2025-26 से संशोधन का समय विलंबित रिटर्न से तीन महीने ज़्यादा चलता है, इसलिए भरे हुए रिटर्न पर अद्यतन रिटर्न शायद उसके बाद ही खुले। यह यहाँ तय नहीं है: "
        "ई-फ़ाइलिंग पोर्टल देखें। जब तक संशोधन का समय खुला है, संशोधित करने पर कोई अतिरिक्त कर नहीं लगता।"]),
          ("कौन सा रास्ता क्या सुधारता है", [
        "संशोधित रिटर्न (धारा 263(5), 1961 के अधिनियम में 139(5)): आपने रिटर्न भरा और कोई चूक या ग़लत बात मिली: आय, कटौती, TDS क्रेडिट, कोई विवरण।",
        "विलंबित रिटर्न (263(4), 139(4)): आपने तय तारीख़ तक रिटर्न नहीं भरा।",
        "अद्यतन रिटर्न (263(6), 139(8A)): संशोधन का समय ख़त्म हो चुका है और सुधार से कर बढ़ता है।",
        "सुधार (rectification) (154, अब 287): ग़लती विभाग की प्रोसेसिंग में हुई: आपका रिटर्न सही था।",
        "नोटिस का जवाब: विभाग ने आपसे कुछ पूछा है: उसकी तारीख़ तक जवाब दें।"]),
          ("आम ग़लतियाँ", [
        "संशोधित की जगह नया रिटर्न भर देना। “revised return” चुनें और मूल रिटर्न का पावती नंबर (acknowledgement number) और तारीख़ दें।",
        "संशोधित रिटर्न ई-वेरिफ़ाई करना भूल जाना। वेरिफ़ाई होने तक, 30 दिन के अंदर, वह गिना नहीं जाता।",
        "31 दिसंबर के बाद तक रुकना, जब फ़ीस शुरू हो जाती है, जबकि पहले संशोधित कर सकते हैं।",
        "नए दावे के लिए सुधार (rectification) इस्तेमाल करना। यह विभाग की ग़लतियाँ सुधारता है, आपकी नहीं।",
        "दोषपूर्ण रिटर्न (defective return) के नोटिस को अनदेखा करना। इसका जवाब 15 दिन में देना होता है।"]),
          ("सवाल", [
        "क्या संशोधित रिटर्न में व्यवस्था (regime) बदल सकते हैं? संशोधित रिटर्न मूल की जगह लेता है, इसलिए उसमें किया चुनाव ही गिना जाता है, पर नई व्यवस्था से बाहर निकलने "
        "के नियम इस पर निर्भर हैं कि आपकी कारोबारी आय है या नहीं। बदलने से पहले चार्टर्ड अकाउंटेंट से पूछें।",
        "कितनी बार संशोधित कर सकते हैं? समय के अंदर जितनी बार चाहें। हर नया पिछले की जगह लेता है।",
        "मैं कोई घाटा दिखाना भूल गया। क्या संशोधन मदद करेगा? समय पर भरा संशोधित रिटर्न उसे दिखा सकता है।",
        "मैंने देर से भरा था। क्या संशोधित कर सकता हूँ? हाँ। विलंबित रिटर्न भी उसी समय के अंदर संशोधित हो सकता है।",
        "अगर विभाग मेरा रिटर्न प्रोसेस कर चुका है तो? समय खुला हो और निर्धारण पूरा न हुआ हो, तो आप फिर भी संशोधित कर सकते हैं। तब संशोधित रिटर्न प्रोसेस होने पर सूचना (intimation) बदल जाती है।"])])

W = {}

E = {
    # the form (tools/returns.py)
    "Your return": "आपका रिटर्न", "2020-21 or earlier": "2020-21 या उससे पहले", "Where your return stands": "आपका रिटर्न किस हाल में है",
    "Filed on time": "समय पर भरा", "Filed late": "देर से भरा", "Not filed": "नहीं भरा",
    "What needs fixing": "क्या सुधारना है", "Missed deduction": "छूटी कटौती", "Income left out": "छूटी आय", "A detail only": "सिर्फ़ कोई विवरण",
    "Has the department written to you?": "क्या विभाग ने आपको लिखा है?", "Yes, intimation differs": "हाँ, सूचना (intimation) रिटर्न से अलग है",
    "Yes, defective return": "हाँ, दोषपूर्ण रिटर्न (defective)", "Yes, scrutiny notice": "हाँ, जाँच (scrutiny) का नोटिस",
    "Yes, income escaped": "हाँ, आय छूटने (income escaped) का नोटिस", "Check as on": "इस तारीख़ पर जाँचें", "Blank is today": "खाली छोड़ें तो आज",
    "Your result": "आपका नतीजा",
    # what TB.ret.checker (static/t/ret-core.js) writes: the table
    "Route": "रास्ता", "What it can fix": "क्या सुधार सकता है", "What it can’t": "क्या नहीं",
    "Revised return": "संशोधित रिटर्न", "Belated return": "विलंबित रिटर्न", "Updated return (ITR-U)": "अद्यतन रिटर्न (ITR-U)",
    "Any mistake or omission in a return you filed: income, deductions, TDS credits, details": "भरे हुए रिटर्न की कोई भी ग़लती या चूक: आय, कटौतियाँ, TDS क्रेडिट, विवरण",
    "A year with no return; a year after the deadline": "जिस साल का रिटर्न नहीं भरा; आख़िरी तारीख़ के बाद का साल",
    "A year with no return filed": "जिस साल का रिटर्न नहीं भरा गया", "Anything once the date has passed": "तारीख़ निकल जाने के बाद कुछ भी",
    "₹1,000 or ₹5,000 fee, interest 1% a month": "₹1,000 या ₹5,000 फ़ीस, 1% महीने का ब्याज",
    "Income left out; any error that raises your tax": "छूटी आय; ऐसी कोई भी ग़लती जिससे आपका कर बढ़े",
    "A lower tax, a bigger refund or a loss; a year under assessment, search or survey": "कम कर, बड़ा रिफ़ंड या घाटा; जिस साल का निर्धारण, तलाशी या सर्वे चल रहा हो",
    "25% to 70% extra tax on tax plus interest": "कर और ब्याज पर 25% से 70% अतिरिक्त कर",
    "Rectification of an intimation (section 154, now 287)": "सूचना (intimation) का सुधार (धारा 154, अब 287)",
    "A mistake in the department’s processing: a TDS credit missed, a deduction you claimed left out": "विभाग की प्रोसेसिंग में ग़लती: TDS क्रेडिट छूटा, आपकी माँगी कटौती छोड़ दी गई",
    "New claims you didn’t make in the return; income you left out": "नए दावे जो रिटर्न में नहीं किए; आपकी छोड़ी आय",
    "On the e-filing portal after you get the intimation; limits are in the Act (check)": "सूचना मिलने के बाद ई-फ़ाइलिंग पोर्टल पर; समय-सीमा अधिनियम में है (जाँचें)",
    "Free": "मुफ़्त", "Reply to a notice or intimation": "नोटिस या सूचना का जवाब", "Differences the department points out": "विभाग के बताए अंतर",
    "A different return: it is a reply, not a new return (except an updated return when a section 280 notice allows it)":
        "अलग रिटर्न: यह जवाब है, नया रिटर्न नहीं (सिवाय अद्यतन रिटर्न के, जब धारा 280 का नोटिस इसकी अनुमति दे)",
    "The date in the notice: 30 days for an adjustment proposal, 15 days for a defective return": "नोटिस में दी तारीख़: समायोजन (adjustment) के प्रस्ताव पर 30 दिन, दोषपूर्ण रिटर्न पर 15 दिन",
    "Free; tax and interest if you agree": "मुफ़्त; सहमत हों तो कर और ब्याज",
    "₹1,000 if income is ₹5 lakh or less, otherwise ₹5,000": "आय ₹5 लाख या कम हो तो ₹1,000, वरना ₹5,000",
    # the verdicts and notes with no figures
    "File an updated return": "अद्यतन रिटर्न भरें", "Revise the return: the intimation is based on a return that can still be corrected":
        "रिटर्न संशोधित करें: सूचना ऐसे रिटर्न पर आधारित है जो अभी सुधारा जा सकता है",
    "File an updated return for the income left out": "छूटी आय के लिए अद्यतन रिटर्न भरें",
    "Ask for rectification: the intimation differs from your return": "सुधार (rectification) माँगें: सूचना आपके रिटर्न से अलग है",
    "Revise the return": "रिटर्न संशोधित करें",
    "The revised window has closed. An updated return lets you declare the income with 25% to 70% extra tax on the tax and interest.":
        "संशोधन का समय ख़त्म हो चुका है। अद्यतन रिटर्न से आप वह आय कर और ब्याज पर 25% से 70% अतिरिक्त कर के साथ बता सकते हैं।",
    "Check the dates in the table below.": "नीचे की तालिका में तारीख़ें देखें।",
    "Details that don’t change tax, such as a wrong schedule, bank account or personal detail, can be corrected by revising. A bank account for the refund is added in your profile, not through the return.":
        "जो विवरण कर नहीं बदलते, जैसे ग़लत शेड्यूल, बैंक खाता या निजी विवरण, उन्हें संशोधन से सुधारा जा सकता है। रिफ़ंड का बैंक खाता आपकी प्रोफ़ाइल में जुड़ता है, रिटर्न से नहीं।",
    "Some details (bank account, address, contact) can be changed in your profile on the portal without any return.":
        "कुछ विवरण (बैंक खाता, पता, संपर्क) पोर्टल पर आपकी प्रोफ़ाइल में बिना किसी रिटर्न के बदले जा सकते हैं।",
    "The revised window has closed, and an updated return can’t reduce tax or raise a refund. If a department order is wrong, ask for rectification (section 154, now 287), or ask a chartered accountant about a revision application to the Commissioner (section 264 of the 1961 Act, which has its own time limit).":
        "संशोधन का समय ख़त्म हो चुका है, और अद्यतन रिटर्न कर नहीं घटा सकता या रिफ़ंड नहीं बढ़ा सकता। विभाग का कोई आदेश ग़लत हो तो सुधार (धारा 154, अब 287) माँगें, या कमिश्नर "
        "को पुनरीक्षण (revision) आवेदन के बारे में चार्टर्ड अकाउंटेंट से पूछें (1961 के अधिनियम की धारा 264, जिसकी अपनी समय-सीमा है)।",
    "For a section 280 notice (section 148 in the 1961 Act), the Finance Act, 2026 lets you file an updated return within the period the notice specifies, with 10% more additional tax. It does not end the reassessment. Take a chartered accountant’s advice.":
        "धारा 280 के नोटिस (1961 के अधिनियम में धारा 148) पर वित्त अधिनियम, 2026 आपको नोटिस में दी अवधि के अंदर अद्यतन रिटर्न भरने देता है, 10% और अतिरिक्त कर के साथ। "
        "इससे पुनर्निर्धारण (reassessment) ख़त्म नहीं होता। चार्टर्ड अकाउंटेंट की सलाह लें।",
    "Once a return is under assessment, an updated return is not allowed, and a revised return is possible only before the assessment is complete. Answer the notice by its date with proof.":
        "रिटर्न का निर्धारण चल रहा हो तो अद्यतन रिटर्न की अनुमति नहीं है, और संशोधित रिटर्न सिर्फ़ निर्धारण पूरा होने से पहले हो सकता है। नोटिस का जवाब उसकी तारीख़ तक सबूत के साथ दें।",
    "Dates for tax year 2025-26 follow the Finance Act, 2026 (revised returns until 31 March 2027); tax year 2026-27 returns follow the Income-tax Act, 2025, section 263 (revised returns within twelve months of the year end). Not for a return where an assessment is under way: speak to a chartered accountant.":
        "कर वर्ष 2025-26 की तारीख़ें वित्त अधिनियम, 2026 के अनुसार हैं (संशोधित रिटर्न 31 मार्च 2027 तक); कर वर्ष 2026-27 के रिटर्न आयकर अधिनियम, 2025 की धारा 263 के "
        "अनुसार (संशोधित रिटर्न साल ख़त्म होने के बारह महीने के अंदर)। जिस रिटर्न का निर्धारण चल रहा हो उसके लिए नहीं: चार्टर्ड अकाउंटेंट से बात करें।",
    "Before any of this, check that the return was e-verified: an unverified return is treated as not filed.":
        "इन सबसे पहले जाँचें कि रिटर्न ई-वेरिफ़ाई हुआ था: बिना वेरिफ़ाई का रिटर्न न भरा माना जाता है।",
    "Tax year 2026-27 ends on 31 March 2027, so a return for it cannot be filed until 1 April 2027. These are the dates that will apply.":
        "कर वर्ष 2026-27, 31 मार्च 2027 को ख़त्म होता है, इसलिए उसका रिटर्न 1 अप्रैल 2027 से पहले नहीं भरा जा सकता। ये वे तारीख़ें हैं जो तब लागू होंगी।",
    # the steps
    "Open the notice": "नोटिस खोलें", "On the e-filing portal, under Pending Actions, e-Proceedings or Worklist": "ई-फ़ाइलिंग पोर्टल पर, Pending Actions, e-Proceedings या Worklist में",
    "Correct what it names": "उसमें बताई बात सुधारें", "Upload the corrected return from the same page; don’t file a fresh one": "उसी पन्ने से सुधरा रिटर्न अपलोड करें; नया रिटर्न न भरें",
    "Verify it": "वेरिफ़ाई करें", "E-verify within 30 days of filing": "भरने के 30 दिन के अंदर ई-वेरिफ़ाई करें",
    "Read the notice and its date": "नोटिस और उसकी तारीख़ पढ़ें", "Note the date by which the return or reply is due": "वह तारीख़ नोट करें जिस तक रिटर्न या जवाब देना है",
    "Choose the route": "रास्ता चुनें", "A reply with a return in answer to the notice, or an updated return with the extra 10% (the Finance Act, 2026)":
        "नोटिस के जवाब में रिटर्न के साथ जवाब, या अतिरिक्त 10% के साथ अद्यतन रिटर्न (वित्त अधिनियम, 2026)",
    "Pay and file": "भुगतान करें और भरें", "Pay tax, interest and extra tax first, then file and verify": "पहले कर, ब्याज और अतिरिक्त कर भरें, फिर रिटर्न भरें और वेरिफ़ाई करें",
    "Read what is asked": "क्या पूछा गया है, पढ़ें", "Notices under sections 143(2) and 142(1) name the date and the points": "धारा 143(2) और 142(1) के नोटिस में तारीख़ और मुद्दे लिखे होते हैं",
    "Reply on the portal": "पोर्टल पर जवाब दें", "Upload documents under e-Proceedings; ask for time in writing if you need it": "e-Proceedings में दस्तावेज़ अपलोड करें; ज़रूरत हो तो लिखकर समय माँगें",
    "Keep the acknowledgement": "पावती (acknowledgement) संभालकर रखें", "Take advice if tax is likely to rise": "कर बढ़ने की संभावना हो तो सलाह लें",
    "Compare the intimation with your return": "सूचना को अपने रिटर्न से मिलाएँ", "Look at the figures the department changed and its reasons": "विभाग ने जो आँकड़े बदले और उनकी वजहें देखें",
    "Choose Disagree or request rectification": "Disagree चुनें या सुधार माँगें",
    "On the portal under Pending Actions, e-Proceedings (Disagree) or Services, Rectification": "पोर्टल पर Pending Actions, e-Proceedings (Disagree) या Services, Rectification में",
    "Attach proof": "सबूत लगाएँ", "Form 16 / 130, Form 26AS or AIS, challans, certificates": "Form 16 / 130, Form 26AS या AIS, चालान, प्रमाणपत्र",
    "Find the mistake": "ग़लती ढूँढें", "Compare your return with the AIS and Form 26AS": "अपने रिटर्न को AIS और Form 26AS से मिलाएँ",
    "Choose Revised return": "Revised return चुनें",
    "On the portal: e-File, Income Tax Returns, File Income Tax Return; give the acknowledgement number and date of the original":
        "पोर्टल पर: e-File, Income Tax Returns, File Income Tax Return; मूल रिटर्न का पावती नंबर और तारीख़ दें",
    "Pay any extra tax and fee": "कोई अतिरिक्त कर और फ़ीस भरें", "Through e-Pay Tax first, with the challan details in the return": "पहले e-Pay Tax से, और रिटर्न में चालान का विवरण दें",
    "Verify within 30 days": "30 दिन के अंदर वेरिफ़ाई करें", "E-verify; the revised return replaces the original": "ई-वेरिफ़ाई करें; संशोधित रिटर्न मूल की जगह लेता है",
    "Work out the extra tax": "अतिरिक्त कर निकालें", "Use the updated return calculator for tax, interest and the 25% to 70%": "कर, ब्याज और 25% से 70% के लिए अद्यतन रिटर्न कैलकुलेटर इस्तेमाल करें",
    "Pay first": "पहले भुगतान करें", "Pay tax, interest and extra tax through e-Pay Tax": "कर, ब्याज और अतिरिक्त कर e-Pay Tax से भरें",
    "File the ITR-U": "ITR-U भरें", "Choose Updated return, give the reason, the challan and the income": "Updated return चुनें, वजह, चालान और आय बताएँ",
    "E-verify, or it does not count": "ई-वेरिफ़ाई करें, वरना वह नहीं गिना जाता",
    "Pay fee, tax and interest": "फ़ीस, कर और ब्याज भरें", "Through e-Pay Tax": "e-Pay Tax से", "File the return": "रिटर्न भरें",
    "Choose the return under the belated section": "विलंबित (belated) धारा के तहत रिटर्न चुनें", "E-verify": "ई-वेरिफ़ाई करें",
    "Don’t file anything new yet": "अभी कुछ नया न भरें", "Read the department’s letter or the portal order": "विभाग का पत्र या पोर्टल का आदेश पढ़ें",
    "Ask a chartered accountant": "चार्टर्ड अकाउंटेंट से पूछें", "If tax or interest is at stake": "अगर कर या ब्याज दाँव पर हो",
}

P = [
    (r"^Last date for " + _Y + r"$", "$1 के लिए आख़िरी तारीख़"),
    (r"^<b class=\"ok\">Open</b> until " + D + r"$", "<b class=\"ok\">खुला</b> $1 तक"),
    (r"^<span class=\"bad\">Closed</span> since " + D + r"$", "<span class=\"bad\">बंद</span> $1 से"),
    (r"^<b class=\"ok\">Open</b> for a year with no return \(" + _REVTXT + r"\) until " + D + r"$",
     "<b class=\"ok\">खुला</b>, जिस साल का रिटर्न नहीं भरा उसके लिए (" + _REVTXT_HI.replace("$N", "$1") + ") $2 तक"),
    (r"^Not yet: starts after " + D + r" \(" + _REVTXT + r"\)$", "अभी नहीं: $1 के बाद शुरू होगा (" + _REVTXT_HI.replace("$N", "$2") + ")"),
    (r"^Not yet: starts after " + D + r"$", "अभी नहीं: $1 के बाद शुरू होगा"),
    (r"^None until " + D + r"; ₹1,000 or ₹5,000 after$", "$1 तक कोई नहीं; उसके बाद ₹1,000 या ₹5,000"),
    # the verdicts
    (r"^Reply to the defective return notice <em>within 15 days</em>$", "दोषपूर्ण रिटर्न के नोटिस का जवाब <em>15 दिन के अंदर</em> दें"),
    (r"^Reply to the notice; an updated return may be allowed <em>within the time it gives</em>$", "नोटिस का जवाब दें; <em>उसमें दिए समय के अंदर</em> अद्यतन रिटर्न की अनुमति हो सकती है"),
    (r"^Reply to the notice: <em>no new return</em> while the department is examining it$", "नोटिस का जवाब दें: विभाग जाँच कर रहा है तब तक <em>कोई नया रिटर्न नहीं</em>"),
    (r"^File a belated return <em>by " + D + r"</em>$", "<em>$1 तक</em> विलंबित रिटर्न भरें"),
    (r"^File an updated return: <em>no belated return is possible</em>$", "अद्यतन रिटर्न भरें: <em>विलंबित रिटर्न अब संभव नहीं</em>"),
    (r"^File a revised return <em>by " + D + r"</em>$", "<em>$1 तक</em> संशोधित रिटर्न भरें"),
    (r"^File a revised return <em>by " + D + r"</em>: it adds the income at no extra tax$", "<em>$1 तक</em> संशोधित रिटर्न भरें: इससे आय बिना अतिरिक्त कर के जुड़ जाती है"),
    (r"^<em>No return route is open</em> to lower your tax for " + _Y + r"$", "$1 के लिए आपका कर घटाने का <em>कोई रिटर्न वाला रास्ता खुला नहीं है</em>"),
    (r"^File an updated return <em>by " + D + r"</em>$", "<em>$1 तक</em> अद्यतन रिटर्न भरें"),
    (r"^The updated return window is <em>closed or not open yet</em>$", "अद्यतन रिटर्न का समय <em>बंद है या अभी खुला नहीं</em>"),
    (r"^A revised return can fix it <em>until " + D + r"</em>$", "संशोधित रिटर्न से <em>$1 तक</em> सुधार हो सकता है"),
    (r"^<em>Check the portal</em>: a revised return is closed for " + _Y + r"$", "<em>पोर्टल देखें</em>: $1 के लिए संशोधित रिटर्न बंद है"),
    # the sub-lines
    (r"^A notice that your return is defective asks you to fix the defect on the portal within 15 days \(you can ask for more time\)\. If you miss it, the return can be treated as never filed, and a belated return is still open until " + D + r"\.$",
     "रिटर्न दोषपूर्ण होने का नोटिस कहता है कि 15 दिन के अंदर (और समय माँग सकते हैं) पोर्टल पर कमी सुधारें। चूक गए तो रिटर्न कभी न भरा माना जा सकता है, और विलंबित रिटर्न अभी $1 तक खुला है।"),
    (r"^A notice that your return is defective asks you to fix the defect on the portal within 15 days \(you can ask for more time\)\. If you miss it, the return can be treated as never filed, and the belated window for " + _Y + r" has passed\.$",
     "रिटर्न दोषपूर्ण होने का नोटिस कहता है कि 15 दिन के अंदर (और समय माँग सकते हैं) पोर्टल पर कमी सुधारें। चूक गए तो रिटर्न कभी न भरा माना जा सकता है, और $1 के लिए विलंबित रिटर्न का समय बीत चुका है।"),
    (r"^Revising costs no extra tax, only the fee after " + D + r"\. An updated return is for when the revised window has closed\.$",
     "संशोधित करने पर कोई अतिरिक्त कर नहीं, सिर्फ़ $1 के बाद फ़ीस। अद्यतन रिटर्न तब के लिए है जब संशोधन का समय ख़त्म हो चुका हो।"),
    (r"^The revised return window for " + _Y + r" has closed\. An updated return costs extra tax: see the calculator\.$",
     "$1 के लिए संशोधित रिटर्न का समय ख़त्म हो चुका है। अद्यतन रिटर्न पर अतिरिक्त कर लगता है: कैलकुलेटर देखें।"),
    (r"^If the department made the mistake \(for example it ignored a TDS credit or a deduction you claimed correctly\), ask for rectification of the intimation, section 154 and now 287\. If your return was wrong, revise it before " + D + r" instead\.$",
     "अगर ग़लती विभाग की है (जैसे उसने TDS क्रेडिट या आपकी सही माँगी कटौती छोड़ दी), तो सूचना का सुधार (rectification) माँगें, धारा 154 और अब 287। अगर आपका रिटर्न ग़लत था, तो इसके बजाय $1 से पहले उसे संशोधित करें।"),
    (r"^If the department made the mistake \(for example it ignored a TDS credit or a deduction you claimed correctly\), ask for rectification of the intimation, section 154 and now 287\. If your return was wrong, the revised window for " + _Y + r" has closed\.$",
     "अगर ग़लती विभाग की है (जैसे उसने TDS क्रेडिट या आपकी सही माँगी कटौती छोड़ दी), तो सूचना का सुधार (rectification) माँगें, धारा 154 और अब 287। अगर आपका रिटर्न ग़लत था, तो $1 के लिए संशोधन का समय ख़त्म हो चुका है।"),
    (r"^A belated return costs a late fee and 1% a month on unpaid tax, and loses the old regime and loss carry-forward\. After " + D + r" only an updated return is left\.$",
     "विलंबित रिटर्न पर लेट फ़ीस और बिना चुकाए कर पर 1% महीना लगता है, और पुरानी व्यवस्था व घाटा आगे ले जाने का हक़ छिन जाता है। $1 के बाद सिर्फ़ अद्यतन रिटर्न बचता है।"),
    (r"^The belated window for " + _Y + r" closed on " + D + r"\. An updated return is the way to file, with extra tax of 25% to 70% \(and it must show tax payable: it cannot be a return of loss or a refund claim\)\.$",
     "$1 के लिए विलंबित रिटर्न का समय $2 को ख़त्म हुआ। अब अद्यतन रिटर्न ही रास्ता है, 25% से 70% अतिरिक्त कर के साथ (और उसमें देय कर दिखना चाहिए: वह घाटे का रिटर्न या रिफ़ंड का दावा नहीं हो सकता)।"),
    (r"^A revised return can claim a missed deduction, correct a figure or add a TDS credit\. It replaces the original, and since " + D + r" it carries a ₹1,000 or ₹5,000 fee\.$",
     "संशोधित रिटर्न से छूटी कटौती माँग सकते हैं, कोई आँकड़ा सुधार सकते हैं या TDS क्रेडिट जोड़ सकते हैं। यह मूल रिटर्न की जगह लेता है, और $1 के बाद से इस पर ₹1,000 या ₹5,000 फ़ीस लगती है।"),
    (r"^A revised return can claim a missed deduction, correct a figure or add a TDS credit\. It replaces the original\. After " + D + r" it carries a ₹1,000 or ₹5,000 fee\.$",
     "संशोधित रिटर्न से छूटी कटौती माँग सकते हैं, कोई आँकड़ा सुधार सकते हैं या TDS क्रेडिट जोड़ सकते हैं। यह मूल रिटर्न की जगह लेता है। $1 के बाद इस पर ₹1,000 या ₹5,000 फ़ीस लगती है।"),
    (r"^Revising is cheaper than an updated return: you pay the tax and interest and the ₹1,000 or ₹5,000 fee\.$",
     "संशोधित करना अद्यतन रिटर्न से सस्ता है: आप कर, ब्याज और ₹1,000 या ₹5,000 फ़ीस देते हैं।"),
    (r"^Revising is cheaper than an updated return: you pay the tax and interest, with a fee only after " + D + r"\.$",
     "संशोधित करना अद्यतन रिटर्न से सस्ता है: आप कर और ब्याज देते हैं, फ़ीस सिर्फ़ $1 के बाद।"),
    (r"^An updated return’s first band \(25%\) starts “after the expiry of the time available” for a belated or revised return \(section 267\(5\)\(a\) of the Act; section 140B\(3\) of the 1961 Act for 2025-26\)\. For a return you filed, the revised window now runs to " + D + r", so whether an updated return can be filed before then is not settled here\. Until then, revise: it costs no extra tax\.$",
     "अद्यतन रिटर्न का पहला दायरा (25%) विलंबित या संशोधित रिटर्न के “समय ख़त्म होने के बाद” शुरू होता है (अधिनियम की धारा 267(5)(a); 2025-26 के लिए 1961 के अधिनियम की धारा 140B(3))। "
     "भरे हुए रिटर्न के लिए संशोधन का समय अब $1 तक है, इसलिए उससे पहले अद्यतन रिटर्न भरा जा सकता है या नहीं, यह यहाँ तय नहीं है। तब तक संशोधित करें: इस पर कोई अतिरिक्त कर नहीं।"),
    (r"^Which fix for my " + _Y + r" return\? ([^<]+)$", "मेरे $1 के रिटर्न के लिए कौन सा सुधार? $2"),
]
P = untag(P)
