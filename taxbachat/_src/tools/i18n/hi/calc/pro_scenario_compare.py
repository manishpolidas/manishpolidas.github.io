"""Hindi page hi/pro-scenario-compare/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pro_scenarios.py (the form), static/t/pro-scenarios-page.js with t/pro-scenarios.js,
t/pro-common.js. The steps bar and the shared pay fields are in pro_life_events_plan.PRO_E.
Scenario names are what the reader types; the four example names and "Scenario 1".."Scenario 3" are translated."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR
S = r"([+−]₹[\d,]+|No change)"          # a signed change, as the page writes it
_TAXL = (r"(Salary|Standard deduction|Deductions|Income taxed at slab rates|Total income|Tax at slab rates|Rebate|Total tax|"
         r"Health and education cess, 4%|Marginal relief on surcharge|Other income taxed at slab rates|Income from house property|"
         r"Tax at special rates|Surcharge, \d+%|Loss from house property, up to ₹2 lakh|Loss from house property: not allowed in the new regime)")
_WHAT = (r"((?:Regime|City|Increment|Job switch|New employer’s package|Yearly package|Extra bonus|Employer NPS|Meal card|LTA|Car lease|Rent|"
         r"Home-loan|Other 80C|Health premium|Your own NPS|Months with|Spouse’s)[^;]*)")

PAGE = dict(
    name="अपनी कर योजना की स्थितियों की तुलना",
    title=f"कर योजना की स्थितियों की साथ-साथ तुलना, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="नई नौकरी, घर, पुरानी व्यवस्था की कटौतियाँ या बड़े शहर जाना आज के साथ रखें और कर, हाथ में बचत, बंद पैसा और तीन साल की तुलना करें।",
    blurb="आज के साथ तीन तक ‘अगर ऐसा हो’ स्थितियाँ: दोनों व्यवस्थाओं में कर, महीने में हाथ में बचत, बंद पैसा, तीन साल और हर फ़र्क़ की वजह।",
    h1="अपनी कर योजना की स्थितियों की तुलना",
    lede="वेतनभोगियों के लिए योजना का औज़ार। आज के वेतन और दावों से शुरू करें, तीन तक स्थितियों में कुछ चीज़ें बदलें, और साथ-साथ देखें: दोनों व्यवस्थाओं में कर, "
         "हर महीने ख़र्च के लिए कितना बचता है, कितना बंद रहता है, और अगले तीन साल। कोई एक चुनें तो उसके बदलाव आपकी योजना में जुड़ जाते हैं।",
    small="यह जानकारी है, सलाह नहीं। यह आपकी डाली जानकारी और इस साइट के अपने आँकड़ों पर बनी योजना है। आगे के साल आज के स्लैब और सीमाएँ मानते हैं। हर आँकड़ा आयकर "
          "विभाग के पोर्टल से मिलाएँ और कुछ करने से पहले किसी चार्टर्ड अकाउंटेंट से मिलें। " + SHORT,
    secs=[("इसे कैसे पढ़ें", [
        "हर कॉलम ‘आज’ से शुरू होता है और सिर्फ़ वही बदलता है जो आपने लिखा।",
        "‘ख़र्च के लिए बचा’ वह है जो वेतन में से कर, आपके अपने 80C, NPS और ऋण के मूलधन, स्वास्थ्य प्रीमियम, किराया और ऋण का ब्याज निकालकर बचता है, और डाला हो तो पति/पत्नी "
        "का कर के बाद का वेतन जोड़कर।",
        "‘बंद पैसा’ नियोक्ता और आपका PF, नियोक्ता NPS, आपका अपना 80C और NPS का पैसा और ऋण का मूलधन है: यह आपका है, पर अभी ख़र्च के लिए नहीं। कुल संपत्ति इन दोनों का जोड़ है। "
        "कोई स्थिति एक में जीत और दूसरे में हार सकती है, और पन्ना यह बताता है।",
        "‘यह स्थिति चुनें’ उसे इसी ब्राउज़र में सहेजता है, और ‘आज’ से उस तक ले जाने वाले बदलाव आपकी पूरी रिपोर्ट में क़दम बनकर जाते हैं।"]),
          ("यह पन्ना कौन से नियम लगाता है", [
        "व्यवस्थाएँ: स्लैब, छूट (rebate) और मानक कटौती दिखाए गए साल के लिए इस साइट के अपने आँकड़ों से हैं। पुरानी व्यवस्था: HRA, LTA, 80C, 80D, 80CCD(1B) (अब धारा 123, "
        "126 और 124) और ₹2 लाख तक गृह ऋण का ब्याज।",
        "नौकरी बदलना: साल में दो नियोक्ता हों तो एक ही मानक कटौती मिलती है, कुल वेतन पर एक बार। हर नियोक्ता दूसरे का वेतन जाने बिना TDS काटता है, इसलिए अंतिम कर रिटर्न में "
        "निकलता है (आम नियम; दोनों नियोक्ताओं की वेतन पर्चियाँ और Form 16 देखें)।",
        "नियोक्ता NPS: मूल वेतन के 14% (नई व्यवस्था) या 10% (पुरानी) तक घटता है, नियोक्ता PF और NPS मिलकर ₹7.5 लाख के भीतर (नियोक्ता से पक्का करें)।",
        "मील कार्ड और कार लीज़: मील का मूल्य ₹200 प्रति मील, महीने में 22 दिन; कार लीज़ पर तय मासिक मूल्य पर कर। (इस साइट के वेतन ढाँचे वाले पन्नों से; जो आँकड़े स्रोत "
        "पर पक्के नहीं हुए, वे वहाँ चिह्नित हैं।)",
        "नौकरी बदलने के बाद का नया पैकेज: आज के पैकेज जैसा ढाँचा माना गया है, बिना मील कार्ड, LTA, कार लीज़ या नियोक्ता NPS के। पैकेज लिखकर और बदलाव करके इसे बदलें।"]),
          ("सवाल", [
        "क्या मेरा डेटा कहीं भेजा जाता है? नहीं। गणना आपके ब्राउज़र में होती है और आँकड़े सिर्फ़ इसी ब्राउज़र में रहते हैं। शेयर लिंक के पते में आपके लिखे आँकड़े होते हैं, "
        "इसलिए उसे सिर्फ़ उसी को भेजें जिसे आप ये दिखाना चाहें।",
        "ज़्यादा बचत करने पर ‘ख़र्च के लिए बचा’ कम क्यों होता है? क्योंकि अपने निवेश या ऋण के मूलधन में डाला पैसा अब ख़र्च के लिए नहीं है। वह ‘बंद पैसा’ में दिखता है, "
        "और कुल संपत्ति वाली पंक्ति दोनों गिनती है।"])])

W = {
    "old": "पुरानी", "new": "नई", "the cheaper one": "जो सस्ती हो", "elsewhere": "बाक़ी जगह", "one of the 8 big cities": "8 बड़े शहरों में से एक",
    "unchanged": "नहीं बदला", "No change": "कोई बदलाव नहीं", "Today": "आज",
    "Yearly package": "साल का पैकेज", "Extra bonus": "अतिरिक्त बोनस", "Employer NPS": "नियोक्ता NPS", "Meal card": "मील कार्ड", "Car lease": "कार लीज़",
    "Rent": "किराया", "Home-loan interest": "गृह ऋण का ब्याज", "Home-loan principal": "गृह ऋण का मूलधन", "Other 80C": "दूसरा 80C",
    "Health premium (you and family)": "स्वास्थ्य प्रीमियम (आप और परिवार)", "Your own NPS": "आपका अपना NPS",
    "Months with the current employer": "मौजूदा नियोक्ता के साथ महीने", "Spouse’s salary": "पति/पत्नी का वेतन",
    "Increment": "बढ़ोतरी", "LTA": "LTA",
}

E = {
    # the form (tools/pro_scenarios.py)
    "Today: your pay, a year": "आज: आपका साल का वेतन",
    "Cash pay = package less employer PF, gratuity, employer NPS, car lease and your own PF, then less tax.":
        "नक़द वेतन = पैकेज घटा नियोक्ता PF, ग्रेच्युटी, नियोक्ता NPS, कार लीज़ और आपका अपना PF, फिर घटा कर।",
    "Blank: half of the package": "खाली: पैकेज का आधा", "Part of the package": "पैकेज का हिस्सा", "Meal card": "मील कार्ड",
    "Phone and internet reimbursement": "फ़ोन और इंटरनेट की प्रतिपूर्ति", "Car lease": "कार लीज़",
    "Today: where you live and what you claim": "आज: आप कहाँ रहते हैं और क्या माँगते हैं",
    "Home-loan interest a year: your share": "साल का गृह ऋण ब्याज: आपका हिस्सा", "Only the part you claim": "सिर्फ़ वह हिस्सा जो आप माँगते हैं",
    "Home-loan principal a year: your share": "साल का गृह ऋण मूलधन: आपका हिस्सा", "Spouse’s salary a year": "पति/पत्नी का साल का वेतन",
    "Blank or 0 if none": "न हो तो खाली या 0", "Start from an example": "किसी उदाहरण से शुरू करें",
    "An example fills the next empty scenario with round, made-up figures. Change them to yours.": "उदाहरण अगली ख़ाली स्थिति को गोल, काल्पनिक आँकड़ों से भरता है। इन्हें अपने आँकड़ों से बदलें।",
    "Take the new job offer": "नई नौकरी का ऑफ़र लें", "Buy a home": "घर ख़रीदें", "Max out old-regime deductions": "पुरानी व्यवस्था की कटौतियाँ पूरी भरें",
    "Move to a metro": "बड़े शहर जाएँ", "Type only what changes. Whatever you leave blank stays as Today.": "सिर्फ़ वही लिखें जो बदलता है। जो खाली छोड़ेंगे, वह ‘आज’ जैसा रहेगा।",
    "Use this scenario": "यह स्थिति इस्तेमाल करें", "Tick it to show this column": "यह कॉलम दिखाने के लिए चुनें", "Name": "नाम",
    "Kept in this browser; not put in a share link": "इसी ब्राउज़र में रहता है; शेयर लिंक में नहीं जाता", "Yearly package (CTC)": "साल का पैकेज (CTC)",
    "Blank means the same as Today.": "खाली का मतलब ‘आज’ जैसा।", "Increment on the package, %": "पैकेज पर बढ़ोतरी, %", "Applied to the package above": "ऊपर वाले पैकेज पर",
    "Extra bonus on top of the package": "पैकेज के ऊपर अतिरिक्त बोनस", "As Today": "आज जैसा", "same as Today": "आज जैसा",
    "Employer NPS a year": "साल का नियोक्ता NPS", "Salary structure: part of the package": "वेतन ढाँचा: पैकेज का हिस्सा", "Meal card a year": "साल का मील कार्ड",
    "LTA a year": "साल का LTA", "Old regime; taken as claimed against tickets": "पुरानी व्यवस्था; टिकटों के सामने माँगा माना गया", "Car lease a year": "साल की कार लीज़",
    "Taxed at a flat monthly value; see the notes": "तय मासिक मूल्य पर कर; नोट देखें", "Rent a year": "साल का किराया", "Other 80C a year": "साल का दूसरा 80C",
    "PPF, ELSS, life insurance; not your PF": "PPF, ELSS, जीवन बीमा; आपका PF नहीं", "Health premium: you and family": "स्वास्थ्य प्रीमियम: आप और परिवार",
    "Job switch: months with today’s employer": "नौकरी बदलना: आज के नियोक्ता के साथ महीने", "1 to 11, counted from April. Blank: no switch": "1 से 11, अप्रैल से गिनकर। खाली: नौकरी नहीं बदली",
    "Job switch: new employer’s yearly package": "नौकरी बदलना: नए नियोक्ता का साल का पैकेज", "Blank: the same package": "खाली: वही पैकेज",
    "Three years ahead": "तीन साल आगे", "The later years assume today’s slabs, limits and rebate. Budgets change them.": "आगे के साल आज के स्लैब, सीमाएँ और छूट मानते हैं। बजट इन्हें बदलते हैं।",
    "Used for the next two years; blank means 8": "अगले दो साल के लिए; खाली का मतलब 8", "Your scenarios side by side": "आपकी स्थितियाँ साथ-साथ",
    "Enter your pay to see your scenarios.": "अपनी स्थितियाँ देखने के लिए अपना वेतन डालें।", "Today": "आज",
    # results (static/t/pro-scenarios-page.js, t/pro-scenarios.js)
    "Side by side": "साथ-साथ", "Side by side (scrollable)": "साथ-साथ (स्क्रॉल करें)", "Per year unless stated": "जब तक न लिखा हो, साल का",
    "Gross pay (package and bonus)": "कुल वेतन (पैकेज और बोनस)", "Taxable income (regime used)": "कर योग्य आय (लगाई गई व्यवस्था)",
    "Tax in the new regime": "नई व्यवस्था में कर", "Tax in the old regime": "पुरानी व्यवस्था में कर", "Cheaper regime": "सस्ती व्यवस्था",
    "Tax you pay (regime used)": "आपका कर (लगाई गई व्यवस्था)", "Left to spend a month": "महीने में ख़र्च के लिए बचा",
    "Left to spend a month, with spouse’s pay": "महीने में ख़र्च के लिए बचा, पति/पत्नी के वेतन समेत",
    "Money locked in (PF, NPS, 80C, loan principal)": "बंद पैसा (PF, NPS, 80C, ऋण का मूलधन)", "Total wealth: left to spend plus locked in": "कुल संपत्ति: ख़र्च के लिए बचा और बंद पैसा",
    "Tax over three years": "तीन साल का कर", "Total wealth over three years": "तीन साल की कुल संपत्ति",
    "Tax vs Today (minus is less tax)": "आज के मुक़ाबले कर (माइनस मतलब कम कर)", "Left to spend a month vs Today": "आज के मुक़ाबले महीने में ख़र्च के लिए बचा",
    "Total wealth vs Today, a year": "आज के मुक़ाबले कुल संपत्ति, साल की", "Tax over three years vs Today": "आज के मुक़ाबले तीन साल का कर",
    "No change": "कोई बदलाव नहीं", "Choose this scenario": "यह स्थिति चुनें", "Chosen: saved to your plan": "चुनी गई: आपकी योजना में सहेजी", "Clear my choice": "मेरा चुनाव हटाएँ",
    "Old": "पुरानी", "New": "नई", "What drives each difference": "हर फ़र्क़ की वजह", "This year and the next two": "यह साल और अगले दो",
    "This year and the next two (scrollable)": "यह साल और अगले दो (स्क्रॉल करें)", "How each column is worked out": "हर कॉलम कैसे निकाला गया",
    "Total tax": "कुल कर", "Tax year": "कर वर्ष", "Today: left to spend a year": "आज: साल में ख़र्च के लिए बचा", "Today: locked in": "आज: बंद पैसा",
    "Add a scenario to compare.": "तुलना के लिए कोई स्थिति जोड़ें।",
    "<p class=\"sc-n\">Only Today so far. Add a scenario below, or start from one of the examples, to see the two side by side.</p>":
        "<p class=\"sc-n\">अभी सिर्फ़ ‘आज’ है। दोनों को साथ-साथ देखने के लिए नीचे कोई स्थिति जोड़ें, या किसी उदाहरण से शुरू करें।</p>",
    "Only Today so far. Add a scenario below, or start from one of the examples, to see the two side by side.":
        "अभी सिर्फ़ ‘आज’ है। दोनों को साथ-साथ देखने के लिए नीचे कोई स्थिति जोड़ें, या किसी उदाहरण से शुरू करें।",
    "No lever differs from Today yet, so the two match.": "अभी कोई बदलाव ‘आज’ से अलग नहीं, इसलिए दोनों बराबर हैं।",
    "Information, not advice. A shared link holds the figures you typed (pay, rent, loan, deductions) in its address, so anyone you send it to sees them. Scenario names are not in the link.":
        "यह जानकारी है, सलाह नहीं। शेयर लिंक के पते में आपके लिखे आँकड़े (वेतन, किराया, ऋण, कटौतियाँ) होते हैं, इसलिए जिसे भेजेंगे वह इन्हें देखेगा। स्थितियों के नाम लिंक में नहीं जाते।",
    "No package typed for the new employer, so the same package is used after the switch.": "नए नियोक्ता का पैकेज नहीं लिखा, इसलिए नौकरी बदलने के बाद भी वही पैकेज लिया गया।",
    "A new employer’s package is typed but no switch month, so it is not used.": "नए नियोक्ता का पैकेज लिखा है पर बदलने का महीना नहीं, इसलिए वह इस्तेमाल नहीं हुआ।",
    "The new employer’s package keeps the shape of today’s (basic, HRA, PF and gratuity in the same proportions); meal card, LTA, car lease and employer NPS are taken as staying with today’s employer.":
        "नए नियोक्ता का पैकेज आज के पैकेज जैसे ढाँचे में माना गया है (मूल वेतन, HRA, PF और ग्रेच्युटी उसी अनुपात में); मील कार्ड, LTA, कार लीज़ और नियोक्ता NPS आज के नियोक्ता के पास ही रहते माने गए हैं।",
    "Pay: package, bonus or increment": "वेतन: पैकेज, बोनस या बढ़ोतरी", "Regime": "व्यवस्था",
    "Salary structure: employer NPS, meal card, LTA, car lease": "वेतन ढाँचा: नियोक्ता NPS, मील कार्ड, LTA, कार लीज़", "Rent and city": "किराया और शहर",
    "Home loan": "गृह ऋण", "80C, health cover (80D) and your own NPS": "80C, स्वास्थ्य बीमा (80D) और आपका अपना NPS", "Job switch": "नौकरी बदलना",
    "Spouse income": "पति/पत्नी की आय", "Scenarios compared; none chosen yet.": "स्थितियों की तुलना हुई; अभी कोई नहीं चुनी गई।",
    "Offer or increment letter; The revised pay structure from HR": "ऑफ़र या बढ़ोतरी का पत्र; HR से नया वेतन ढाँचा",
    "Your written regime choice to your employer’s payroll (the return can change it later, with conditions)": "नियोक्ता के पेरोल को व्यवस्था का लिखित चुनाव (रिटर्न में बाद में शर्तों के साथ बदल सकता है)",
    "A written request to HR for the revised structure; Meal-card, LTA travel proofs and lease papers, as your employer asks": "नए ढाँचे के लिए HR को लिखित अनुरोध; नियोक्ता के कहे अनुसार मील कार्ड, LTA यात्रा के सबूत और लीज़ के काग़ज़",
    "Rent agreement and rent receipts; Landlord’s PAN where your employer asks for it": "किराया समझौता और रसीदें; नियोक्ता माँगे तो मकान मालिक का PAN",
    "Lender’s interest and principal certificate; Ownership or possession papers": "ऋणदाता का ब्याज और मूलधन प्रमाणपत्र; मालिकाना हक़ या क़ब्ज़े के काग़ज़",
    "Receipts and certificates for each investment and premium; Proof of payment by bank, card or UPI": "हर निवेश और प्रीमियम की रसीदें और प्रमाणपत्र; बैंक, कार्ड या UPI से भुगतान का सबूत",
    "Relieving letter, offer letter and the first employer’s salary and TDS details; Give the new employer’s payroll the pay already drawn this year":
        "रिलीविंग लेटर, ऑफ़र लेटर और पहले नियोक्ता के वेतन और TDS का ब्योरा; नए नियोक्ता के पेरोल को इस साल पहले मिला वेतन बताएँ",
    "Your spouse’s income proof": "पति/पत्नी की आय का सबूत",
}

P = [
    (r"^Scenario ([123])$", "स्थिति $1"),
    (r"^(.+) \(chosen\)$", "$1 (चुनी गई)"),
    (r"^Best for what you keep each month: <em>(.+?)</em>; best for total wealth: <em>(.+?)</em>$",
     "हर महीने हाथ में बचत के लिए सबसे अच्छी: <em>$1</em>; कुल संपत्ति के लिए सबसे अच्छी: <em>$2</em>"),
    (r"^Best for what you keep each month: (.+?); best for total wealth: (.+)$", "हर महीने हाथ में बचत के लिए सबसे अच्छी: $1; कुल संपत्ति के लिए सबसे अच्छी: $2"),
    (r"^Today: tax <em>" + A + r"</em> a year$", "आज: कर <em>$1</em> सालाना"), (r"^Today: tax " + A + r" a year$", "आज: कर $1 सालाना"),
    (r"^Today tax " + A + r" a year; (\d+) scenarios? compared\.$", "आज कर $1 सालाना; $2 स्थितियों की तुलना हुई।"),
    (r"^" + A + r" \((old|new), by choice\)$", "$1 ($2, आपकी पसंद से)"),
    (r"^" + A + r" \((old|new)\)$", "$1 ($2)"),
    (r"^" + A + r" \(most\)$", "$1 (सबसे ज़्यादा)"),
    (r"^<span class=\"sc-best\">" + A + r" \(most\)</span>$", "<span class=\"sc-best\">$1 (सबसे ज़्यादा)</span>"),
    (r"^(\d{4}-\d\d) \(new employer for the whole year\)$", "$1 (पूरे साल नया नियोक्ता)"),
    (r"^<b>Different winners\.</b> “(.+?)” leaves the most to spend each month; “(.+?)” leaves you with the most in total once what is locked in \(PF, NPS, loan principal, investments\) is counted\. Which matters more depends on whether you need the cash now\.$",
     "<b>अलग-अलग विजेता।</b> “$1” में हर महीने ख़र्च के लिए सबसे ज़्यादा बचता है; “$2” में बंद पैसा (PF, NPS, ऋण का मूलधन, निवेश) गिनने पर कुल सबसे ज़्यादा बचता है। "
     "कौन ज़्यादा मायने रखता है, यह इस पर निर्भर है कि आपको अभी नक़द चाहिए या नहीं।"),
    (r"^“(.+?)” is best both for what you keep to spend each month and for total wealth\.$", "“$1” हर महीने ख़र्च के लिए बचत और कुल संपत्ति, दोनों में सबसे अच्छी है।"),
    (r"^(.+): what drives the difference$", "$1: फ़र्क़ की वजह"),
    (r"^(.+): how this is worked out$", "$1: यह कैसे निकाला गया"),
    (r"^<b>(.+?)</b>: (.+)\. On its own: tax (unchanged|down " + A + r"|up " + A + r"), left to spend " + S + r" a month, total wealth " + S + r" a year\.$",
     "<b>$1</b>: $2। अकेले: कर $3, महीने में ख़र्च के लिए बचा $6, कुल संपत्ति $7 सालाना।"),
    (r"^<b>(.+?)</b>: \. On its own: tax (unchanged|down " + A + r"|up " + A + r"), left to spend " + S + r" a month, total wealth " + S + r" a year\.$",
     "<b>$1</b>: अकेले: कर $2, महीने में ख़र्च के लिए बचा $5, कुल संपत्ति $6 सालाना।"),
    (r"^(No package typed for the new employer, so the same package is used after the switch\.) (The new employer’s package keeps .+)$", "$1 $2"),
    (r"^down " + A + r"$", "$1 कम"), (r"^up " + A + r"$", "$1 ज़्यादा"),
    (r"^" + _WHAT + r"; (.+)$", "$1; $2"),
    (r"^Regime: (the cheaper one|old|new) to (the cheaper one|old|new)$", "व्यवस्था: $1 से $2"),
    (r"^City: (elsewhere|one of the 8 big cities) to (elsewhere|one of the 8 big cities)$", "शहर: $1 से $2"),
    (r"^Increment of ([\d.]+)%$", "$1% की बढ़ोतरी"),
    (r"^Job switch after (\d+) months? of the year$", "साल के $1 महीने बाद नौकरी बदलना"),
    (r"^New employer’s package " + A + r"$", "नए नियोक्ता का पैकेज $1"),
    (r"^(Yearly package|Increment|Extra bonus|Employer NPS|Meal card|LTA|Car lease|Rent|Home-loan interest|Home-loan principal|Other 80C|Health premium \(you and family\)|Your own NPS|Months with the current employer|Spouse’s salary): "
     + A + r" to " + A + r"$", "$1: $2 से $3"),
    (r"^The changes act on each other too: together they add " + S + r" to total wealth beyond the sum of the parts\.$",
     "बदलाव एक-दूसरे पर भी असर डालते हैं: मिलकर ये हिस्सों के जोड़ से ऊपर कुल संपत्ति में $1 जोड़ते हैं।"),
    (r"^Pay grows ([\d.]+)% a year in every column \(change it under “Three years ahead”\)\. Later years assume today’s slabs, limits and rebate, the same investments, rent and loan, and, after a job switch, the new employer’s package for the whole year\. Budgets change these\.$",
     "हर कॉलम में वेतन साल में $1% बढ़ता है (इसे “तीन साल आगे” में बदलें)। आगे के साल आज के स्लैब, सीमाएँ और छूट, वही निवेश, किराया और ऋण, और नौकरी बदलने के बाद पूरे साल नए "
     "नियोक्ता का पैकेज मानते हैं। बजट इन्हें बदलते हैं।"),
    # how each column is worked out
    (r"^Package " + A + r"( plus extra bonus " + A + r")?(, paid by two employers this year; the standard deduction is taken once on the combined salary)?$", "$0"),
    (r"^Employer PF " + A + r" and gratuity " + A + r" are in the package but not paid out; salary taxed before the standard deduction and any HRA or LTA: " + A + r"$",
     "नियोक्ता PF $1 और ग्रेच्युटी $2 पैकेज में हैं पर मिलते नहीं; मानक कटौती और किसी HRA या LTA से पहले कर योग्य वेतन: $3"),
    (r"^Standard deduction " + A + r" \(new regime: HRA, 80C, 80D and loan interest do not count\)(, employer NPS deduction " + A + r")?$", "$0"),
    (r"^Standard deduction " + A + r" \(old regime\), HRA exemption " + A + r", 80C " + A + r", 80D " + A + r", own NPS " + A + r", home-loan interest " + A + r"(, employer NPS deduction " + A + r")?$", "$0"),
    (r"^Taxable income " + A + r"; tax " + A + r" in the new regime and " + A + r" in the old; used: (old|new) regime, " + A + r"$",
     "कर योग्य आय $1; नई व्यवस्था में कर $2 और पुरानी में $3; लगाई गई: $4 व्यवस्था, $5"),
    (r"^Taxable income " + A + r"; tax " + A + r" in the new regime and " + A + r" in the old; used: (old|new) regime, " + A + r" \(you chose it; the (old|new) regime would cost " + A + r" less\)$",
     "कर योग्य आय $1; नई व्यवस्था में कर $2 और पुरानी में $3; लगाई गई: $4 व्यवस्था, $5 (आपने चुनी; $6 व्यवस्था में $7 कम लगता)"),
    (r"^In hand after tax " + A + r" = package and bonus less gratuity, employer PF, employer NPS " + A + r", car lease " + A + r", your own PF " + A + r" and tax$",
     "कर के बाद हाथ में $1 = पैकेज और बोनस घटा ग्रेच्युटी, नियोक्ता PF, नियोक्ता NPS $2, कार लीज़ $3, आपका अपना PF $4 और कर"),
    (r"^Left to spend " + A + r" = in hand less your own 80C, NPS and loan principal " + A + r", health premiums " + A + r", rent and loan interest " + A + r"(?:, plus your spouse’s salary after tax " + A + r")?; that is " + A + r" a month$", "$0"),
    (r"^Locked in " + A + r" = employer PF " + A + r" \+ your PF " + A + r" \+ employer NPS " + A + r" \+ your own 80C, NPS and loan principal " + A + r"; gratuity is not counted$",
     "बंद पैसा $1 = नियोक्ता PF $2 + आपका PF $3 + नियोक्ता NPS $4 + आपका अपना 80C, NPS और ऋण का मूलधन $5; ग्रेच्युटी नहीं गिनी गई"),
    (r"^Tax computation, (old|new) regime$", "कर की गणना, $1 व्यवस्था"),
    (r"^" + _TAXL + r": " + A + r"$", "$1: $2"),
    (r"^Today: tax in the (old|new) regime$", "आज: $1 व्यवस्था में कर"),
    (r"^I compared (\d+) tax plan scenarios? against today's\. Tax today: " + A + r" a year\.$", "मैंने आज की तुलना में $1 कर योजना स्थितियाँ देखीं। आज का कर: $2 सालाना।"),
    (r"^(.+) \(to reach “(.+)”\)$", "$1 (“$2” तक पहुँचने के लिए)"),
    (r"^(.+)\. On its own this changes your tax this year by (a saving of|an extra) " + A + r" and what you keep to spend plus what is locked in by ([+-])" + A + r"\.$",
     "$1। अकेले यह इस साल आपका कर $3 $2 बदलता है, और ख़र्च के लिए बचा व बंद पैसा मिलाकर $4$5।"),
    (r"^Moving from Today to “(.+)” changes your tax this year by (a saving of|an extra) " + A + r"; what you keep to spend each month changes by ([+-])" + A + r"\.$",
     "‘आज’ से “$1” पर जाने से इस साल आपका कर $3 $2 बदलता है; हर महीने ख़र्च के लिए बचा $4$5 बदलता है।"),
]
W.update({"a saving of": "की बचत से", "an extra": "बढ़कर"})

# Rows with optional parts: one entry for each form the page writes.
_LEFT = "ख़र्च के लिए बचा $1 = हाथ में घटा आपका अपना 80C, NPS और ऋण का मूलधन $2, स्वास्थ्य प्रीमियम $3, किराया और ऋण का ब्याज $4"
_PKG = r"^Package " + A
_TWO = r", paid by two employers this year; the standard deduction is taken once on the combined salary"
_TWO_HI = ", इस साल दो नियोक्ताओं से; मानक कटौती कुल वेतन पर एक बार"
_SDN = r"^Standard deduction " + A + r" \(new regime: HRA, 80C, 80D and loan interest do not count\)"
_SDN_HI = "मानक कटौती $1 (नई व्यवस्था: HRA, 80C, 80D और ऋण का ब्याज नहीं गिने जाते)"
_SDO = (r"^Standard deduction " + A + r" \(old regime\), HRA exemption " + A + r", 80C " + A + r", 80D " + A + r", own NPS " + A + r", home-loan interest " + A)
_SDO_HI = "मानक कटौती $1 (पुरानी व्यवस्था), HRA छूट $2, 80C $3, 80D $4, अपना NPS $5, गृह ऋण का ब्याज $6"
_ENPS = r", employer NPS deduction " + A
P = [p for p in P if p[1] != "$0"] + [
    (_PKG + r" plus extra bonus " + A + _TWO + r"$", "पैकेज $1 और अतिरिक्त बोनस $2" + _TWO_HI),
    (_PKG + r" plus extra bonus " + A + r"$", "पैकेज $1 और अतिरिक्त बोनस $2"),
    (_PKG + _TWO + r"$", "पैकेज $1" + _TWO_HI), (_PKG + r"$", "पैकेज $1"),
    (_SDN + _ENPS + r"$", _SDN_HI + ", नियोक्ता NPS कटौती $2"), (_SDN + r"$", _SDN_HI),
    (_SDO + _ENPS + r"$", _SDO_HI + ", नियोक्ता NPS कटौती $7"), (_SDO + r"$", _SDO_HI),
    (r"^Left to spend " + A + r" = in hand less your own 80C, NPS and loan principal " + A + r", health premiums " + A + r", rent and loan interest " + A
     + r", plus your spouse’s salary after tax " + A + r"; that is " + A + r" a month$", _LEFT + ", और पति/पत्नी का कर के बाद वेतन $5; यानी महीने का $6"),
    (r"^Left to spend " + A + r" = in hand less your own 80C, NPS and loan principal " + A + r", health premiums " + A + r", rent and loan interest " + A
     + r"; that is " + A + r" a month$", _LEFT + "; यानी महीने का $5"),
]
