"""Hindi page hi/regime-breakeven-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/quick_wins.py (the form), static/t/qw-breakeven.js with t/qw-common.js. The figures in
PAGE are the English page's, as worked there."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A

LK = r"(−?₹[\d,.]+(?: lakh| crore)?)"   # T.lakh(): ₹18 lakh

Y = C.TAX_YEAR

PAGE = dict(
    name="पुरानी बनाम नई व्यवस्था: ब्रेकईवन",
    title=f"पुरानी बनाम नई कर व्यवस्था का ब्रेकईवन, {Y} | {C.SITE_NAME}",
    desc="अपना वेतन डालें और देखें कि पुरानी व्यवस्था में कितनी कटौतियाँ हों तो वह नई व्यवस्था से सस्ती पड़ेगी, और वहाँ तक कैसे पहुँचें।",
    blurb="एक आँकड़ा जिसे पार करना है: पुरानी व्यवस्था में कितनी कटौतियाँ हों तो वह नई से सस्ती पड़े।",
    h1=f"पुरानी बनाम नई व्यवस्था का ब्रेकईवन, {Y}",
    lede="अपना वेतन डालें। पन्ना मानक कटौती के अलावा पुरानी व्यवस्था की वे कुल कटौतियाँ निकालता है जिन पर दोनों व्यवस्थाओं में कर बराबर "
         "होता है, और दिखाता है कि एक आम व्यक्ति वहाँ तक कैसे पहुँच सकता है।",
    small=f"वेतन ही जिसकी अकेली आय है, ऐसा निवासी व्यक्ति, कर वर्ष {Y}। HRA मूल वेतन का पूरा 50% या 40% माना गया है। दूसरी आय, "
          "पूँजीगत लाभ और दूसरी कटौतियाँ (शिक्षा ऋण, दान) शामिल नहीं हैं। " + SHORT,
    secs=[("संक्षेप में", [
        "60 से कम उम्र के वेतनभोगी निवासी के लिए, बिना किराए और बिना नियोक्ता के NPS के: ₹12.75 लाख तक के वेतन पर नई व्यवस्था में कोई कर नहीं, "
        "इसलिए कोई ब्रेकईवन नहीं।",
        "₹15 लाख पर पुरानी व्यवस्था को मानक कटौती के अलावा ₹5,43,748 की कटौतियाँ चाहिए; ₹18 लाख पर ₹6,41,666; ₹20 लाख पर ₹7,08,332; "
        "और ₹25 लाख से ऊपर लगभग ₹8 लाख।",
        "आम 80C और 80D (अब धारा 123 और 126) मिलाकर ₹1,75,000 होते हैं, इसलिए इन वेतनों पर ज़्यादातर लोगों के लिए नई व्यवस्था बेहतर है, "
        "जब तक HRA, होम लोन और NPS भी न हों।"]),
          ("ब्रेकईवन कैसे निकलता है", [
        "नई व्यवस्था में दरें कम हैं और ₹75,000 की मानक कटौती है, पर लगभग कोई और कटौती नहीं। पुरानी व्यवस्था में दरें ज़्यादा हैं और ₹50,000 की "
        "मानक कटौती है, पर 80C, 80D, HRA, होम लोन का ब्याज और बाक़ी घटा सकते हैं।",
        "पन्ना नई व्यवस्था का कर निकालता है, फिर पुरानी व्यवस्था की कटौतियाँ धीरे-धीरे (bisection से) बढ़ाता है जब तक पुरानी व्यवस्था का कर "
        "उसी आँकड़े पर न आ जाए। वही कटौती आपका ब्रेकईवन है। दोनों तरफ़ एक ही कर इंजन: छूट (rebate), अधिभार, सीमांत राहत और 4% सेस।",
        "अगर नई व्यवस्था में कर शून्य है (कर योग्य आय ₹12 लाख तक, वेतन ₹12.75 लाख तक), तो पार करने को कुछ नहीं: आप कुछ भी दावा करें, नई व्यवस्था जीतती है।"]),
          ("ब्रेकईवन में क्या गिना जाता है", [
        "HRA छूट (HRA, मूल वेतन के 10% से ऊपर का किराया, और मूल वेतन का 50% या 40%, इनमें सबसे कम): किराए पर निर्भर।",
        "80C, अब धारा 123: ₹1,50,000 तक।",
        "आपके लिए 80D: ₹25,000, या 60 या ज़्यादा उम्र पर ₹50,000। माता-पिता के लिए 80D: ₹25,000, या किसी के 60 या ज़्यादा होने पर ₹50,000।",
        "आपका अपना NPS, 80CCD(1B), अब 124: ₹50,000। नियोक्ता का NPS, 80CCD(2), अब 124: पुरानी व्यवस्था में मूल वेतन का 10%, नई में 14%।",
        "अपने रहने वाले मकान के होम लोन का ब्याज, धारा 24(b), अब 22: ₹2,00,000 तक।"]),
          ("सवाल", [
        "क्या मेरे वेतन पर सबका ब्रेकईवन एक जैसा है? नहीं। यह आपकी उम्र और नियोक्ता के NPS पर निर्भर है। अपने आँकड़े के लिए फ़ॉर्म भरें।",
        "क्या वहाँ तक पहुँचने के लिए बीमा ख़रीदूँ या पैसा बंद करूँ? नहीं। सिर्फ़ वही गिनें जो आप वैसे भी देते: EPF, किराया, होम लोन, ज़रूरी "
        "स्वास्थ्य बीमा। हर कटौती आपसे उतना पैसा माँगती है।",
        "मेरा वेतन ₹12 लाख है। ब्रेकईवन क्यों नहीं? उस वेतन पर नई व्यवस्था की कर योग्य आय ₹11.25 लाख है, ₹12 लाख की छूट सीमा के अंदर, इसलिए "
        "नई व्यवस्था में कर शून्य है।"])])

W = {
    " with your HRA and employer NPS": " और आपके HRA व नियोक्ता के NPS",
}

E = {
    # regime-breakeven-finder: the form (tools/quick_wins.py)
    "Before any deduction, from your payslip or Form 130 (Form 16)": "किसी भी कटौती से पहले, आपकी सैलरी स्लिप या Form 130 (Form 16) से",
    "Seniors get a higher old-regime exemption and a ₹50,000 health limit": "वरिष्ठ नागरिकों को पुरानी व्यवस्था में ज़्यादा छूट और ₹50,000 की स्वास्थ्य सीमा मिलती है",
    "80 or more": "80 या ज़्यादा",
    "Rent, basic pay and employer NPS": "किराया, मूल वेतन और नियोक्ता का NPS",
    "Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad: 50% of basic; elsewhere 40%":
        "मुंबई, दिल्ली, कोलकाता, चेन्नई, बेंगलुरु, हैदराबाद, पुणे, अहमदाबाद: मूल वेतन का 50%; बाक़ी जगह 40%",
    "Monthly rent": "महीने का किराया", "Leave blank if you do not pay rent": "किराया नहीं देते तो ख़ाली छोड़ें",
    "Basic pay as a share of salary, %": "वेतन में मूल वेतन का हिस्सा, %", "Usually 40 to 50": "आमतौर पर 40 से 50",
    "Employer NPS a year": "साल का नियोक्ता का NPS",
    "Your employer’s own contribution to your NPS, if any": "आपके NPS में नियोक्ता का अपना योगदान, अगर हो",
    "Lifts the parents’ health limit to ₹50,000": "माता-पिता की स्वास्थ्य सीमा ₹50,000 हो जाती है",
    # the result (static/t/qw-breakeven.js)
    "Gross salary": "कुल वेतन", "New-regime tax": "नई व्यवस्था का कर", "Old-regime deductions needed": "पुरानी व्यवस्था में ज़रूरी कटौतियाँ",
    "Verdict": "नतीजा", "None: no tax in the new regime": "कोई नहीं: नई व्यवस्था में कर नहीं", "New regime": "नई व्यवस्था",
    "Old can win with 80C and 80D": "80C और 80D से पुरानी जीत सकती है", "Old needs NPS and a home loan too": "पुरानी को NPS और होम लोन भी चाहिए",
    "Enter your gross salary for the year to find your breakeven.": "अपना ब्रेकईवन जानने के लिए साल का कुल वेतन डालें।",
    "Enter your gross salary for the whole year, not a month.": "पूरे साल का कुल वेतन डालें, एक महीने का नहीं।",
    "Breakeven by salary": "वेतन के हिसाब से ब्रेकईवन",
    "For your age band, with no rent and no employer NPS.": "आपकी उम्र के वर्ग के लिए, बिना किराए और बिना नियोक्ता के NPS के।",
    "The new regime wins: <em>no tax</em> to beat": "नई व्यवस्था जीतती है: पार करने को <em>कोई कर नहीं</em>",
    "The new regime wins: no tax to beat": "नई व्यवस्था जीतती है: पार करने को कोई कर नहीं",
    "No breakeven.": "कोई ब्रेकईवन नहीं।",
    "A resident with taxable income up to ₹12 lakh pays nothing in the new regime (a salary up to ₹12.75 lakh, after the ₹75,000 standard deduction). The old regime cannot do better than nil.":
        "₹12 लाख तक की कर योग्य आय वाला निवासी नई व्यवस्था में कुछ नहीं देता (₹75,000 की मानक कटौती के बाद ₹12.75 लाख तक का वेतन)। पुरानी व्यवस्था शून्य से बेहतर नहीं हो सकती।",
    "At my salary the new regime has no tax, so the old regime cannot beat it. Check yours:":
        "मेरे वेतन पर नई व्यवस्था में कोई कर नहीं, इसलिए पुरानी व्यवस्था उसे नहीं हरा सकती। अपना देखें:",
    "HRA exemption": "HRA छूट", "Enter your rent to include this": "इसे जोड़ने के लिए अपना किराया डालें",
    "80C (section 123 of the 2025 Act)": "80C (2025 अधिनियम की धारा 123)",
    "EPF, PPF, ELSS, tax-saver FD, life insurance": "EPF, PPF, ELSS, टैक्स-सेवर FD, जीवन बीमा",
    "80D health insurance for you": "आपके लिए 80D स्वास्थ्य बीमा", "Senior citizen limit": "वरिष्ठ नागरिक की सीमा",
    "₹50,000 if you are 60 or older": "60 या ज़्यादा उम्र पर ₹50,000",
    "Employer NPS, 80CCD(2)": "नियोक्ता का NPS, 80CCD(2)",
    "Capped at 10% of basic in the old regime": "पुरानी व्यवस्था में मूल वेतन के 10% तक",
    "Only if your employer pays into NPS": "सिर्फ़ अगर नियोक्ता NPS में पैसा डालता है",
    "NPS you pay yourself, 80CCD(1B)": "आपका अपना NPS, 80CCD(1B)", "On top of 80C": "80C के ऊपर",
    "80D health insurance for parents": "माता-पिता के लिए 80D स्वास्थ्य बीमा",
    "A parent is 60 or older": "माता-पिता में कोई 60 या ज़्यादा का है", "₹50,000 if a parent is 60 or older": "माता-पिता में कोई 60 या ज़्यादा का हो तो ₹50,000",
    "Home-loan interest, section 24(b)": "होम लोन का ब्याज, धारा 24(b)",
    "Self-occupied house, only if you have a loan": "अपने रहने वाला मकान, सिर्फ़ अगर लोन हो",
    "The old regime is already cheaper or equal with no deductions at all.": "बिना किसी कटौती के भी पुरानी व्यवस्था पहले से सस्ती या बराबर है।",
    "The old regime is already <em>cheaper</em>": "पुरानी व्यवस्था पहले से <em>सस्ती</em> है",
    "The old regime is already cheaper": "पुरानी व्यवस्था पहले से सस्ती है",
    "How you could reach it": "आप वहाँ तक कैसे पहुँच सकते हैं",
    "Where it can come from": "यह कहाँ से आ सकता है", "Most you can claim": "ज़्यादा से ज़्यादा दावा", "Running total": "जुड़ता कुल",
    "Breakeven": "ब्रेकईवन", "Make a share card": "साझा करने का कार्ड बनाएँ",
    "Is this you?": "क्या यह आप हैं?", "New regime tax": "नई व्यवस्था का कर", "New regime tax (with employer NPS)": "नई व्यवस्था का कर (नियोक्ता के NPS के साथ)",
    "Old-regime deductions that match it": "उसके बराबर लाने वाली पुरानी व्यवस्था की कटौतियाँ",
    "Found by bisection, with the ₹50,000 old standard deduction": "bisection से निकाली, पुरानी ₹50,000 की मानक कटौती के साथ",
    "Old-regime tax at that point": "उस बिंदु पर पुरानी व्यवस्था का कर",
    "₹75,000 standard deduction, rebate, cess": "₹75,000 की मानक कटौती, छूट (rebate), सेस",
    "Item": "मद",
    "My old vs new regime breakeven": "मेरा पुरानी बनाम नई व्यवस्था का ब्रेकईवन",
    "of deductions before the old regime beats the new one": "की कटौतियाँ, तब जाकर पुरानी व्यवस्था नई को हराती है",
    "Old vs new regime": "पुरानी बनाम नई व्यवस्था",
    "wins for me at every realistic level of deductions": "कटौतियों के हर असली स्तर पर मेरे लिए जीतती है",
    "Table (scrollable)": "तालिका (स्क्रॉल करें)",
}

P = [
    (r"^At " + A + r" your new-regime tax is nil, so no deduction can make the old regime cheaper\.$",
     "$1 पर आपका नई व्यवस्था का कर शून्य है, इसलिए कोई कटौती पुरानी व्यवस्था को सस्ता नहीं बना सकती।"),
    (r"^Least of HRA, rent over 10% of basic, and (50%|40%) of basic$", "HRA, मूल वेतन के 10% से ऊपर का किराया, और मूल वेतन का $1, इनमें सबसे कम"),
    (r"^Even if you claimed every item below \(" + A + r"\), the old regime would cost more\. The new regime wins at every deduction level the law allows\.$",
     "नीचे की हर मद का दावा करें ($1) तब भी पुरानी व्यवस्था महँगी पड़ेगी। क़ानून जितनी कटौतियाँ देता है, उनके हर स्तर पर नई व्यवस्था जीतती है।"),
    (r"^The usual 80C and 80D \(" + A + r"\) already gets you past the breakeven\.$", "आम 80C और 80D ($1) से ही आप ब्रेकईवन के पार हैं।"),
    (r"^The usual 80C and 80D with your HRA and employer NPS \(" + A + r"\) already gets you past the breakeven\.$",
     "आपके HRA और नियोक्ता के NPS के साथ आम 80C और 80D ($1) से ही आप ब्रेकईवन के पार हैं।"),
    (r"^You need " + A + r" more than the usual 80C and 80D( with your HRA and employer NPS|) \(" + A + r"\)\.$",
     "आपको आम 80C और 80D$2 ($3) से $1 ज़्यादा चाहिए।"),
    (r"^You need " + A + r" more than the usual 80C and 80D( with your HRA and employer NPS|) \(" + A + r"\)\. You get there once you add: (.+)\.$",
     "आपको आम 80C और 80D$2 ($3) से $1 ज़्यादा चाहिए। वहाँ तक आप यह जोड़कर पहुँचते हैं: $4।"),
    (r"^The old regime wins only above <em>" + A + r"</em> of deductions$", "पुरानी व्यवस्था सिर्फ़ <em>$1</em> से ज़्यादा कटौतियों पर जीतती है"),
    (r"^The old regime wins only above " + A + r" of deductions$", "पुरानी व्यवस्था सिर्फ़ $1 से ज़्यादा कटौतियों पर जीतती है"),
    (r"^Old regime needs <em>" + A + r"</em> of deductions: more than you can claim$", "पुरानी व्यवस्था को <em>$1</em> की कटौतियाँ चाहिए: जितना आप दावा कर सकते हैं उससे ज़्यादा"),
    (r"^Old regime needs " + A + r" of deductions: more than you can claim$", "पुरानी व्यवस्था को $1 की कटौतियाँ चाहिए: जितना आप दावा कर सकते हैं उससे ज़्यादा"),
    (r"^Old regime tax at " + A + r" of deductions$", "$1 की कटौतियों पर पुरानी व्यवस्था का कर"),
    (r"^ ?If what you can really claim adds up to less than " + A + r", the new regime costs you less\. Do not buy anything only for the tax\.$",
     " अगर आप असल में जितना दावा कर सकते हैं वह $1 से कम है, तो नई व्यवस्था सस्ती है। सिर्फ़ कर के लिए कुछ न ख़रीदें।"),
    (r"^₹75,000 standard deduction, rebate, cess, employer NPS " + A + r"$", "₹75,000 की मानक कटौती, छूट (rebate), सेस, नियोक्ता का NPS $1"),
    (r"^Tax comes from the same engine as the slab calculator \(rebate, surcharge, marginal relief, cess\)\. HRA assumes your HRA is the full (50%|40%) of basic\. Old-regime deductions beyond these \(80E education loan, 80G donations\) lower the breakeven further\.$",
     "कर उसी इंजन से आता है जो स्लैब कैलकुलेटर में है (छूट, अधिभार, सीमांत राहत, सेस)। HRA में माना गया है कि आपका HRA मूल वेतन का पूरा $1 है। इनके अलावा पुरानी व्यवस्था की कटौतियाँ (80E शिक्षा ऋण, 80G दान) ब्रेकईवन और घटाती हैं।"),
    (r"^At a salary of " + LK + r", the old regime beats the new only if I claim " + A + r" in deductions\. Check yours:$",
     "$1 के वेतन पर पुरानी व्यवस्था नई को तभी हराती है जब मैं $2 की कटौतियों का दावा करूँ। अपना देखें:"),
]
