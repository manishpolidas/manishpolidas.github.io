"""Hindi page hi/itr-filing-guide/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/itr_guide.py (the form), static/t/itrg-page.js, static/t/itrg-core.js,
static/t/allow-common.js and static/t/fguide-lib.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, LNK, RS

PAGE = dict(
    name="क्या कहाँ भरें: रिटर्न भरने की गाइड",
    title=f"क्या कहाँ भरें: ITR-1 और ITR-2 की लाइन-दर-लाइन सूची, हिन्दी में | {C.SITE_NAME}",
    desc="आपके आँकड़ों से ITR-1 या ITR-2 की लाइन-दर-लाइन सूची: हर आँकड़ा कहाँ से आया और उसे किससे मिलाना है। यह रिटर्न ख़ुद भरने में मदद है।",
    blurb="आपके आँकड़ों से ITR-1 या ITR-2 की लाइन-दर-लाइन सूची, हर आँकड़े के स्रोत और जाँच के साथ।",
    h1="क्या कहाँ भरें: रिटर्न भरने की गाइड",
    lede="अपने आँकड़े डालें, या पहले इस्तेमाल किए कैलकुलेटर खोलें और यह पन्ना आपके ब्राउज़र में सहेजे आँकड़ों से ख़ुद भर जाएगा। आपको सही फ़ॉर्म "
         "दिखेगा, फिर उसमें भरने वाली लाइनों की सूची: रकम, आँकड़ा कहाँ से आया, और उसे किससे मिलाना है। यह रिटर्न ख़ुद भरने के लिए सूची है, रिटर्न नहीं।",
    small="यह सिर्फ़ आपके डाले आँकड़ों से बनी सूची है। पोर्टल पर फ़ील्ड के नाम, शेड्यूल के नाम और section नंबर अलग हो सकते हैं; हर लाइन उस फ़ॉर्म "
          "पर जाँचें जो आप खोलते हैं। " + SHORT,
    secs=[("इसे कैसे इस्तेमाल करें", [
        "<b>पन्ना भरें:</b> आयकर कैलकुलेटर, HRA और होम लोन के आँकड़े, और Form 16 रीडर में रखा Form 16 इसी ब्राउज़र से पढ़े जाते हैं। कुछ भी कहीं नहीं भेजा जाता।",
        "<b>पोर्टल पर रिटर्न खोलें:</b> वही फ़ॉर्म जो पन्ना बताता है। पक्का न हो तो ITR फ़ॉर्म वाला पन्ना कारण बताता है।",
        "<b>हर लाइन भरते हुए टिक करें:</b> उसे “किससे मिलाएँ” वाले काग़ज़ से मिलाएँ: Form 16 Part B, Form 26AS या AIS।",
        "<b>प्रिंट करें या स्प्रेडशीट में लें:</b> काग़ज़ के लिए Print, शीट के लिए CSV या Excel डाउनलोड। आपके टिक इसी ब्राउज़र में रहते हैं।"]),
          ("हर तरह का आँकड़ा कहाँ जाता है", [
        "पोर्टल के फ़ॉर्म हर साल बदलते हैं, इसलिए इसे नक़्शा मानें, सही नामों का वादा नहीं।",
        "<b>वेतन:</b> ITR-1 में आय के ब्योरे में; ITR-2 में Schedule S। <b>मकान संपत्ति:</b> ITR-1 में दो संपत्तियों तक; ITR-2 में Schedule HP।",
        "<b>पूँजीगत लाभ:</b> ITR-1 में सिर्फ़ सीमा तक शेयरों और इक्विटी फ़ंड का दीर्घकालिक लाभ; ITR-2 में Schedule CG, और सूचीबद्ध शेयरों के लिए Schedule 112A।",
        "<b>अन्य स्रोत:</b> ITR-2 में Schedule OS। <b>कटौतियाँ:</b> ITR-2 में Schedule VI-A। <b>कुल आय और कर:</b> Part B-TI और Part B-TTI। "
        "<b>चुकाया कर:</b> Schedules TDS1, TDS2, TCS और tax paid।"]),
          ("देरी माफ़ (condone) होने के बाद रिटर्न", [
        "रिफ़ंड या आगे ले जाने वाले घाटे वाले रिटर्न की तारीख़ निकल गई? असली कठिनाई में आयकर अधिनियम, 1961 के section 119(2)(b) के तहत देरी माफ़ी (condonation) माँग सकते हैं।",
        "अनुरोध मंज़ूर होने के बाद ही रिटर्न भरें। फ़ाइलिंग प्रकार “u/s 139(9A) - After Condonation of delay u/s 119(2)(b)” चुनें; यह सिर्फ़ ऑफ़लाइन यूटिलिटी से भरा जाता है।",
        "यूटिलिटी में माफ़ी आदेश का Document Identification Number (DIN) और तारीख़ डालें।"]),
          ("यह पन्ना क्या नहीं करता", [
        "यह रिटर्न नहीं है और कुछ भी फ़ाइल नहीं करता। पोर्टल पर फ़ील्ड के नाम यहाँ के सरल शब्दों से अलग हो सकते हैं।",
        "कर वर्ष 2026-27 का कर 2027 में आयकर नियम, 2026 के तहत अधिसूचित फ़ॉर्म पर भरा जाएगा। वे अभी नहीं आए, इसलिए लाइनें सबसे नए फ़ॉर्म (2025-26 की आय) पर चलती हैं।",
        "ITR-3 और ITR-4 (कारोबार और पेशे की आय) इसमें नहीं हैं।"]),
          ("सवाल", [
        "<b>क्या पोर्टल इसमें से कुछ ख़ुद भरता है?</b> अक्सर वेतन, ब्याज, TDS और कुछ लाभ Form 26AS और AIS से पहले से भरे होते हैं। उन्हें यहाँ के आँकड़ों से मिलाएँ; फ़र्क़ हो तो जमा करने से पहले कारण पता करें।",
        "<b>मेरे टिक कहाँ रखे जाते हैं?</b> सिर्फ़ इसी ब्राउज़र में, इसी डिवाइस पर।"])])

W = {}

E = {
    "Regime you will choose": "आप कौन सी व्यवस्था चुनेंगे",
    "Counted for the form choice": "फ़ॉर्म चुनने में गिना जाता है",
    "One": "एक",
    "Two": "दो",
    "Three or more": "तीन या ज़्यादा",
    "How that income is worked out": "वह आय कैसे निकाली जाती है",
    "Presumptive income can go in ITR-4; accounts need ITR-3": "अनुमानित (presumptive) आय ITR-4 में जा सकती है; खाते रखने पर ITR-3",
    "Form 16 (Form 130 from 2026-27) shows it": "Form 16 (2026-27 से Form 130) में दिखता है",
    "Tax-free HRA, old regime only. The": "कर-मुक्त HRA, सिर्फ़ पुरानी व्यवस्था में।",
    "HRA calculator": "HRA कैलकुलेटर",
    "works it out.": "से निकालें।",
    "Leave travel allowance that is tax-free": "कर-मुक्त यात्रा भत्ता (LTA)",
    "Old regime only": "सिर्फ़ पुरानी व्यवस्था",
    "Up to ₹2,500, old regime only": "₹2,500 तक, सिर्फ़ पुरानी व्यवस्था",
    "Part of your gross salary": "आपके कुल वेतन का हिस्सा",
    "Caps employer NPS. Blank: half the salary.": "नियोक्ता के NPS की सीमा तय करता है। ख़ाली: वेतन का आधा।",
    "Interest on the home you live in": "रहने वाले घर (के लोन) का ब्याज",
    "Old regime only, up to ₹2 lakh": "सिर्फ़ पुरानी व्यवस्था, ₹2 lakh तक",
    "Rent from a let-out home": "किराये पर दिए घर का किराया",
    "Municipal tax on it": "उस पर नगरपालिका कर",
    "Interest on the let-out home’s loan": "किराये पर दिए घर के लोन का ब्याज",
    "Interest on deposits and bonds": "जमा और बॉन्ड का ब्याज",
    "Lottery and online-game winnings": "लॉटरी और ऑनलाइन गेम के इनाम",
    "Gains after this year’s losses. The Capital gains statement analyser can total them.": "इस साल के घाटे घटाकर लाभ। पूँजीगत लाभ स्टेटमेंट विश्लेषक इन्हें जोड़ सकता है।",
    "Land or buildings bought before 23 July 2024": "23 जुलाई 2024 से पहले ख़रीदी ज़मीन या इमारत",
    "Other short-term gains taxed at slab rates": "स्लैब दर पर कर वाले अन्य अल्पकालिक लाभ",
    "The last two groups are old regime only, apart from the last line.": "आख़िरी दो समूह सिर्फ़ पुरानी व्यवस्था के हैं, आख़िरी लाइन को छोड़कर।",
    "80C (now 123)": "80C (अब 123)",
    "Your own NPS, 80CCD(1B) (now 124)": "आपका अपना NPS, 80CCD(1B) (अब 124)",
    "Health insurance for you, 80D (now 126)": "आपका स्वास्थ्य बीमा, 80D (अब 126)",
    "Health insurance for parents, 80D": "माता-पिता का स्वास्थ्य बीमा, 80D",
    "Education-loan interest, 80E (now section 129)": "शिक्षा ऋण का ब्याज, 80E (अब section 129)",
    "Donations you can deduct, 80G (now section 133)": "कटौती योग्य दान, 80G (अब section 133)",
    "Tax already paid": "पहले से चुकाया कर",
    "Salary and other income": "वेतन और अन्य आय",
    "Your checklist": "आपकी सूची",
    "From regular accounts (books)": "नियमित खातों (books) से",
    "Presumptive scheme: section 58 (old 44AD, 44ADA or 44AE)": "अनुमानित योजना: section 58 (पुराना 44AD, 44ADA या 44AE)",
}

P = [
]

# ---- what static/t/itrg-core.js (TB.itrg) and static/t/itrg-page.js write
_F16 = "Form 16 (Form 130 from 2026-27), Part B"
_F16_HI = "Form 16 (2026-27 से Form 130), Part B"
E.update({
    # the blocks
    "Salary income": "वेतन की आय", "Deductions (Chapter VI-A)": "कटौतियाँ (Chapter VI-A)", "Total income and tax": "कुल आय और कर", "Tax paid": "चुकाया कर",
    "Schedule S (salary)": "Schedule S (वेतन)", "Schedule HP (house property)": "Schedule HP (मकान संपत्ति)", "Schedule OS (other sources)": "Schedule OS (अन्य स्रोत)",
    "Schedule CG (capital gains)": "Schedule CG (पूँजीगत लाभ)", "Schedule VI-A (deductions)": "Schedule VI-A (कटौतियाँ)",
    "Part B-TI and Part B-TTI (total income and tax)": "Part B-TI और Part B-TTI (कुल आय और कर)",
    "Schedules TDS and TCS, and tax paid": "Schedules TDS और TCS, और चुकाया कर",
    # the lines
    "House rent allowance that is tax-free (section 10(13A), now Schedule III item 11 of the 2025 Act)": "कर-मुक्त मकान किराया भत्ता (section 10(13A), अब 2025 के अधिनियम की Schedule III item 11)",
    "Leave travel allowance that is tax-free (section 10(5), now Schedule III)": "कर-मुक्त यात्रा भत्ता (section 10(5), अब Schedule III)",
    "Other tax-free allowances, such as children’s education (section 10(14), now Schedule III)": "अन्य कर-मुक्त भत्ते, जैसे बच्चों की पढ़ाई (section 10(14), अब Schedule III)",
    "Standard deduction on salary (section 16(ia), now 19)": "वेतन पर मानक कटौती (section 16(ia), अब 19)",
    "Professional tax (section 16(iii), now 19)": "व्यवसाय कर (section 16(iii), अब 19)",
    "Income from salary after these": "इनके बाद वेतन की आय",
    "Home you live in: interest on the home loan (section 24(b), now 22)": "रहने वाला घर: होम लोन का ब्याज (section 24(b), अब 22)",
    "Home you live in: interest on the home loan": "रहने वाला घर: होम लोन का ब्याज",
    "Let-out home: rent received in the year": "किराये पर दिया घर: साल में मिला किराया",
    "Let-out home: municipal tax you paid": "किराये पर दिया घर: चुकाया नगरपालिका कर",
    "Let-out home: standard deduction of 30% of the rent after municipal tax": "किराये पर दिया घर: नगरपालिका कर के बाद किराये पर 30% की मानक कटौती",
    "Let-out home: interest on the loan (section 24(b), now 22)": "किराये पर दिया घर: लोन का ब्याज (section 24(b), अब 22)",
    "Income or loss from house property that goes to the total": "कुल आय में जाने वाली मकान संपत्ति की आय या घाटा",
    "Interest from savings accounts": "बचत खातों का ब्याज", "Interest on deposits, bonds and the like": "जमा, बॉन्ड आदि का ब्याज",
    "Family pension received": "मिली पारिवारिक पेंशन", "Family pension deduction (section 57(iia), now 93)": "पारिवारिक पेंशन की कटौती (section 57(iia), अब 93)",
    "Any other income (gifts, interest on a refund and the like)": "कोई और आय (उपहार, रिफ़ंड पर ब्याज आदि)",
    "Long-term gains on listed shares and equity funds (section 112A, now 198)": "सूचीबद्ध शेयरों और इक्विटी फ़ंड पर दीर्घकालिक लाभ (section 112A, अब 198)",
    "Long-term gains on listed shares and equity funds (section 112A, now 198), in the 112A table": "सूचीबद्ध शेयरों और इक्विटी फ़ंड पर दीर्घकालिक लाभ (section 112A, अब 198), 112A तालिका में",
    "Short-term gains on listed shares and equity funds (section 111A; new number not confirmed here)": "सूचीबद्ध शेयरों और इक्विटी फ़ंड पर अल्पकालिक लाभ (section 111A; नया नंबर यहाँ पक्का नहीं)",
    "Other long-term gains without indexation (section 112, now 197)": "इंडेक्सेशन के बिना अन्य दीर्घकालिक लाभ (section 112, अब 197)",
    "Long-term gains with indexation, for land or buildings bought before 23 July 2024": "इंडेक्सेशन के साथ दीर्घकालिक लाभ, 23 जुलाई 2024 से पहले ख़रीदी ज़मीन या इमारत के लिए",
    "Other short-term gains taxed at your slab rates": "आपकी स्लैब दर पर कर वाले अन्य अल्पकालिक लाभ",
    "Crypto and other virtual digital assets (Schedule VDA)": "क्रिप्टो और अन्य वर्चुअल डिजिटल संपत्ति (Schedule VDA)",
    "80C (now 123): PPF, EPF, ELSS, life cover, tuition fees and the like": "80C (अब 123): PPF, EPF, ELSS, जीवन बीमा, ट्यूशन फ़ीस आदि",
    "Health insurance, 80D (now 126)": "स्वास्थ्य बीमा, 80D (अब 126)", "Education-loan interest, 80E (now 129)": "शिक्षा ऋण का ब्याज, 80E (अब 129)",
    "Donations, 80G (now 133)": "दान, 80G (अब 133)", "Savings interest, 80TTA (now 153)": "बचत ब्याज, 80TTA (अब 153)", "Savings interest, 80TTB (now 153)": "बचत ब्याज, 80TTB (अब 153)",
    "Other old-regime deductions (80DD, 80DDB, 80U, 80GG and the rest)": "पुरानी व्यवस्था की अन्य कटौतियाँ (80DD, 80DDB, 80U, 80GG और बाक़ी)",
    "Employer’s NPS contribution, 80CCD(2) (now 124)": "नियोक्ता का NPS योगदान, 80CCD(2) (अब 124)",
    "Other deductions both regimes allow (80CCH, 80JJAA)": "दोनों व्यवस्थाओं में मिलने वाली अन्य कटौतियाँ (80CCH, 80JJAA)",
    "Total deductions under Chapter VI-A": "Chapter VI-A के तहत कुल कटौतियाँ", "Total income after deductions": "कटौतियों के बाद कुल आय",
    "Tax on slab income": "स्लैब वाली आय पर कर", "Tax on capital gains and other special-rate income": "पूँजीगत लाभ और ख़ास दर वाली अन्य आय पर कर",
    "Rebate (section 87A, now 156)": "छूट (rebate) (section 87A, अब 156)", "Health and education cess, and the total tax": "स्वास्थ्य और शिक्षा सेस, और कुल कर",
    "TDS: tax cut at source, entered deductor by deductor": "TDS: स्रोत पर कटा कर, हर कटौतीकर्ता का अलग",
    "TCS: tax collected at source": "TCS: स्रोत पर वसूला कर", "Advance tax and self-assessment tax paid": "चुकाया अग्रिम कर और स्व-निर्धारण कर",
    "Tax still to pay": "अभी चुकाना बाक़ी कर", "Refund you can expect": "मिलने वाला रिफ़ंड", "Regime to choose in the return": "रिटर्न में चुनने वाली व्यवस्था",
    "Old regime": "पुरानी व्यवस्था", "New regime": "नई व्यवस्था",
    # where a figure came from
    "You typed it on this page": "आपने इस पन्ने पर लिखा", "Worked out here": "यहाँ निकाला गया", "Set by the regime and the year": "व्यवस्था और साल से तय",
    "Added up from the lines above": "ऊपर की लाइनों का जोड़", "Worked out with the tax engine": "कर इंजन से निकाला गया", "Your choice on this page": "इस पन्ने पर आपका चुनाव",
    "Your saved income tax calculator": "आपका सहेजा आयकर कैलकुलेटर", "The Form 16 you kept in this browser": "इस ब्राउज़र में रखा आपका Form 16",
    "Your saved HRA calculator": "आपका सहेजा HRA कैलकुलेटर", "Your saved home-loan calculator": "आपका सहेजा होम लोन कैलकुलेटर", "Your profile": "आपकी प्रोफ़ाइल",
    # what to check it against
    _F16 + ": gross salary. Also the salary in your AIS and Form 26AS.": _F16_HI + ": कुल वेतन। आपके AIS और Form 26AS का वेतन भी।",
    _F16 + ": standard deduction. The portal may fill it for you.": _F16_HI + ": मानक कटौती। पोर्टल इसे ख़ुद भर सकता है।",
    _F16 + ": income chargeable under the head Salaries.": _F16_HI + ": वेतन शीर्ष के तहत कर योग्य आय।",
    _F16 + ": tax on employment.": _F16_HI + ": रोज़गार पर कर।",
    _F16 + ", the exempt allowances table.": _F16_HI + ", छूट वाले भत्तों की तालिका।",
    _F16 + ", the exempt allowances table. The new number of each item is not confirmed on this site: use the portal’s list.":
        _F16_HI + ", छूट वाले भत्तों की तालिका। हर मद का नया नंबर इस साइट पर पक्का नहीं: पोर्टल की सूची देखें।",
    _F16 + ", the exempt allowances table. The new regime allows none: leave it blank.": _F16_HI + ", छूट वाले भत्तों की तालिका। नई व्यवस्था में कोई नहीं मिलता: ख़ाली छोड़ें।",
    _F16 + ", the exempt allowances table. New regime: leave blank.": _F16_HI + ", छूट वाले भत्तों की तालिका। नई व्यवस्था: ख़ाली छोड़ें।",
    _F16 + ", the exempt allowances table. The new number of each item is not confirmed on this site: use the portal’s list. New regime: leave blank.":
        _F16_HI + ", छूट वाले भत्तों की तालिका। हर मद का नया नंबर इस साइट पर पक्का नहीं: पोर्टल की सूची देखें। नई व्यवस्था: ख़ाली छोड़ें।",
    "Bank interest certificates and the AIS and Form 26AS.": "बैंक के ब्याज प्रमाणपत्र, और AIS व Form 26AS।",
    "Worked out from your interest.": "आपके ब्याज से निकाला गया।", "Form 16 shows only what your employer allowed.": "Form 16 सिर्फ़ वही दिखाता है जो नियोक्ता ने माना।",
    "Compare with Part B of Form 16 and the portal’s own tax computation.": "Form 16 के Part B और पोर्टल की अपनी कर गणना से मिलाएँ।",
    "The return computes this itself.": "रिटर्न इसे ख़ुद निकालता है।",
    "The return computes this itself. If your figure differs, find which line differs first.": "रिटर्न इसे ख़ुद निकालता है। आपका आँकड़ा अलग हो तो पहले पता करें कि कौन सी लाइन अलग है।",
    "Form 16 Part A for salary; Form 26AS and the AIS for the rest. Enter each deductor’s TAN and amount.": "वेतन के लिए Form 16 Part A; बाक़ी के लिए Form 26AS और AIS। हर कटौतीकर्ता का TAN और रकम भरें।",
    "Check the bank account you will receive it in is validated on the portal.": "जाँचें कि जिस बैंक खाते में यह आएगा वह पोर्टल पर सत्यापित है।",
    "Your rent receipts and bank credits. Also look for rent in the AIS and Form 26AS.": "आपकी किराये की रसीदें और बैंक में जमा। AIS और Form 26AS में भी किराया देखें।",
    "The property tax receipts.": "संपत्ति कर की रसीदें।", "The form usually works this out for you.": "फ़ॉर्म आम तौर पर इसे ख़ुद निकालता है।",
    "The lender’s interest certificate.": "लोन देने वाले का ब्याज प्रमाणपत्र।",
    "Form 16A from the bank, and the AIS and Form 26AS.": "बैंक से Form 16A, और AIS व Form 26AS।",
    "The AIS and Form 26AS and the company or fund statements.": "AIS और Form 26AS, और कंपनी या फ़ंड के स्टेटमेंट।",
    "The payer’s statement.": "भुगतान करने वाले का स्टेटमेंट।", "The AIS and Form 26AS.": "AIS और Form 26AS।",
    "The payer’s TDS certificate and the AIS and Form 26AS. These are taxed at a flat rate.": "भुगतान करने वाले का TDS प्रमाणपत्र, और AIS व Form 26AS। इन पर सीधी दर से कर लगता है।",
    "The broker’s statement and the AIS and Form 26AS.": "ब्रोकर का स्टेटमेंट, और AIS व Form 26AS।",
    "Sale deed, purchase deed, cost records, the AIS and Form 26AS.": "बिक्री और ख़रीद के दस्तावेज़, लागत के रिकॉर्ड, AIS और Form 26AS।",
    "Sale deed, purchase deed and the cost inflation index table.": "बिक्री और ख़रीद के दस्तावेज़, और लागत मुद्रास्फीति सूचकांक (CII) तालिका।",
    "Statements from the fund house or the registrar, and the AIS and Form 26AS.": "फ़ंड हाउस या रजिस्ट्रार के स्टेटमेंट, और AIS व Form 26AS।",
    "Exchange statements and the AIS and Form 26AS. No loss is set off.": "एक्सचेंज के स्टेटमेंट, और AIS व Form 26AS। कोई घाटा समायोजित नहीं होता।",
    "Your receipts and certificates. Form 16 lists what your employer has seen.": "आपकी रसीदें और प्रमाणपत्र। Form 16 में वही है जो नियोक्ता ने देखा।",
    "The NPS statement.": "NPS स्टेटमेंट।", "Premium receipts.": "प्रीमियम रसीदें।",
    "The charity’s receipts, with its 80G registration number.": "दान लेने वाली संस्था की रसीदें, उसके 80G पंजीकरण नंबर के साथ।",
    "The certificates for each.": "हर एक के प्रमाणपत्र।",
    "Form 16 and the NPS statement. It should already be in your gross salary.": "Form 16 और NPS स्टेटमेंट। यह पहले से आपके कुल वेतन में होना चाहिए।",
    "Form 26AS and the seller’s certificate.": "Form 26AS और बेचने वाले का प्रमाणपत्र।",
    "Your challans (BSR code, date, serial number) and Form 26AS.": "आपके चालान (BSR कोड, तारीख़, क्रम संख्या) और Form 26AS।",
    "Pay it, then enter the challan, before you submit.": "जमा करने से पहले इसे चुकाएँ, फिर चालान भरें।",
    "The new regime allows nothing for it: leave it blank.": "नई व्यवस्था में इसके लिए कुछ नहीं मिलता: ख़ाली छोड़ें।",
    # the page around the list
    "A checklist to help you fill the return yourself. It is not the return.": "रिटर्न ख़ुद भरने में मदद के लिए सूची। यह रिटर्न नहीं है।",
    "Clear ticks": "टिक हटाएँ", "Came from:": "स्रोत:", "Check against:": "किससे मिलाएँ:",
    "Information, not advice. Tick each line as you enter it and compare it with the document named beside it. Your ticks stay in this browser.":
        "यह जानकारी है, सलाह नहीं। हर लाइन भरते हुए टिक करें और उसे पास लिखे काग़ज़ से मिलाएँ। आपके टिक इसी ब्राउज़र में रहते हैं।",
    "Enter your salary and other income, or open the calculators you used before: figures saved in this browser are filled in for you.":
        "अपना वेतन और अन्य आय डालें, या पहले इस्तेमाल किए कैलकुलेटर खोलें: इस ब्राउज़र में सहेजे आँकड़े आपके लिए भर दिए जाते हैं।",
    "This guide covers <em>ITR-1 and ITR-2</em>": "यह गाइड <em>ITR-1 और ITR-2</em> के लिए है", "This guide covers ITR-1 and ITR-2": "यह गाइड ITR-1 और ITR-2 के लिए है",
    "Use the <a href=\"../which-itr-form/\">ITR form finder</a> to check, and ask a chartered accountant for business accounts.":
        "जाँचने के लिए <a href=\"../which-itr-form/\">ITR फ़ॉर्म खोजें</a> इस्तेमाल करें, और कारोबार के खातों के लिए चार्टर्ड अकाउंटेंट से पूछें।",
    "Field names on the e-filing portal may differ from these plain words; the form for tax year 2026-27 may not be out yet, so check each line against the form you open.":
        "ई-फ़ाइलिंग पोर्टल पर फ़ील्ड के नाम इन सरल शब्दों से अलग हो सकते हैं; कर वर्ष 2026-27 का फ़ॉर्म शायद अभी न आया हो, इसलिए हर लाइन उस फ़ॉर्म से मिलाएँ जो आप खोलते हैं।",
})
P += [
    (r"^<b>Came from:</b> (.+?)\. <b>Check against:</b> (.*)$", "<b>स्रोत:</b> $1। <b>किससे मिलाएँ:</b> $2"),
    (r"^The lender’s interest certificate\. The cap is " + RS + r"\.$", "लोन देने वाले का ब्याज प्रमाणपत्र। सीमा $1 है।"),
    (r"^A loss sets off other income up to " + RS + r"\. The form carries the rest forward in an ITR-2\.( Two houses in an ITR-1 is a change in the newer forms: check the form you open, and use ITR-2 if it does not take them\.)?$",
     "घाटा दूसरी आय से $1 तक घटता है। ITR-2 में फ़ॉर्म बाक़ी को आगे ले जाता है।$2"),
    (r"^In the new regime a loss does not set off other income\. The form carries the rest forward in an ITR-2\.( Two houses in an ITR-1 is a change in the newer forms: check the form you open, and use ITR-2 if it does not take them\.)?$",
     "नई व्यवस्था में घाटा दूसरी आय से नहीं घटता। ITR-2 में फ़ॉर्म बाक़ी को आगे ले जाता है।$1"),
    (r"^Two houses in an ITR-1 is a change in the newer forms: check the form you open, and use ITR-2 if it does not take them\.$",
     " ITR-1 में दो घर नए फ़ॉर्म का बदलाव है: जो फ़ॉर्म खोलें उसमें जाँचें, और वह न ले तो ITR-2 भरें।"),
    (r"^A third of it, up to " + A + r"\.$", "इसका एक-तिहाई, $1 तक।"),
    (r"^Your broker’s capital gains statement and the AIS and Form 26AS\. Enter the gain before the " + RS + r" exemption: the form applies it\.$",
     "ब्रोकर का पूँजीगत लाभ स्टेटमेंट, और AIS व Form 26AS। लाभ $1 की छूट से पहले भरें: फ़ॉर्म छूट ख़ुद लगाता है।"),
    (r"^Your own NPS above " + A + r", 80CCD\(1\) \(now 124\), inside the " + RS + r" 80C limit$", "$1 से ऊपर आपका अपना NPS, 80CCD(1) (अब 124), $2 की 80C सीमा के भीतर"),
    (r"^The NPS statement\. What is above " + A + r" counts here, up to 10% of basic pay, after your 80C items\.$",
     "NPS स्टेटमेंट। $1 से ऊपर वाला हिस्सा यहाँ गिना जाता है, मूल वेतन के 10% तक, आपकी 80C मदों के बाद।"),
    (r"^Your own NPS, 80CCD\(1B\) \(now 124\)$", "आपका अपना NPS, 80CCD(1B) (अब 124)"),
    (r"^Tax in this regime " + A + r"; in the other regime " + A + r" \(lower\)\. The portal asks you to choose\.$", "इस व्यवस्था में कर $1; दूसरी व्यवस्था में $2 (कम)। पोर्टल आपसे चुनने को कहता है।"),
    (r"^Tax in this regime " + A + r"; in the other regime " + A + r" \(higher\)\. The portal asks you to choose\.$", "इस व्यवस्था में कर $1; दूसरी व्यवस्था में $2 (ज़्यादा)। पोर्टल आपसे चुनने को कहता है।"),
    (r"^Tax in this regime " + A + r"; in the other regime " + A + r"\. The portal asks you to choose\.$", "इस व्यवस्था में कर $1; दूसरी व्यवस्था में $2। पोर्टल आपसे चुनने को कहता है।"),
    (r"^Fill in <em>(ITR-\d)</em>: (\d+) lines to check$", "<em>$1</em> भरें: जाँचने के लिए $2 लाइनें"),
    (r"^Fill in (ITR-\d): (\d+) lines to check$", "$1 भरें: जाँचने के लिए $2 लाइनें"),
    (r"^(Old|New) regime\. Tax " + A + r" here, " + A + r" in the other regime\.$", "$1 व्यवस्था। यहाँ कर $2, दूसरी व्यवस्था में $3।"),
    (r"^(\d+) of (\d+) lines ticked$", "$2 में से $1 लाइनों पर टिक"),
    (r"^<b>A checklist to help you fill the return yourself\. It is not the return\.</b> Field names on the e-filing portal may differ from these plain words; the form for tax year (\d{4}-\d{2}) may not be out yet, so check each line against the form you open\. (<span id=\"itrg-count\" class=\"itrg-c\">)(.*?)(</span>) (<button [^>]+>)Clear ticks(</button>)$",
     "<b>रिटर्न ख़ुद भरने में मदद के लिए सूची। यह रिटर्न नहीं है।</b> ई-फ़ाइलिंग पोर्टल पर फ़ील्ड के नाम इन सरल शब्दों से अलग हो सकते हैं; कर वर्ष $1 का फ़ॉर्म शायद अभी न आया हो, इसलिए हर लाइन उस फ़ॉर्म से मिलाएँ जो आप खोलते हैं। $2$3$4 $5टिक हटाएँ$6"),
    (r"^What you entered points to (ITR-\d), which has its own schedules for business or professional income\.$",
     "आपके डाले आँकड़े $1 की ओर इशारा करते हैं, जिसमें कारोबार या पेशे की आय के अपने शेड्यूल हैं।"),
    (r"^This checklist covers ITR-1 and ITR-2 only\. What was entered points to (ITR-\d), which has its own schedules for business or professional income\. Use the ITR form finder and ask a chartered accountant\.$",
     "यह सूची सिर्फ़ ITR-1 और ITR-2 के लिए है। डाले गए आँकड़े $1 की ओर इशारा करते हैं, जिसमें कारोबार या पेशे की आय के अपने शेड्यूल हैं। ITR फ़ॉर्म खोजें और चार्टर्ड अकाउंटेंट से पूछें।"),
    (r"^Return checklist, (ITR-\d), (old|new) regime:$", "रिटर्न सूची, $1, $2 व्यवस्था:"),
    (r"^Filled in (\d+) empty fields? from (.+)\.( Also set: .+\.)? Change any of them\.$", "$2 से $1 ख़ाली फ़ील्ड भरे गए।$3 इनमें से कुछ भी बदलें।"),
    (r"^Filled in your choices from (.+)\. Change any of them\.$", "$1 से आपके चुनाव भरे गए। इनमें से कुछ भी बदलें।"),
]
W.update({"Old": "पुरानी", "New": "नई", "old": "पुरानी", "new": "नई",
          "your saved income tax calculator": "आपका सहेजा आयकर कैलकुलेटर", "the Form 16 you kept in this browser": "इस ब्राउज़र में रखा आपका Form 16",
          "your saved HRA calculator": "आपका सहेजा HRA कैलकुलेटर", "your saved home-loan calculator": "आपका सहेजा होम लोन कैलकुलेटर"})

P += [  # "Copy result": "- <line>: <amount>"
    (r"^- (.+): (−?₹[\d,]+|Old regime|New regime)$", "- $1: $2"),
]
