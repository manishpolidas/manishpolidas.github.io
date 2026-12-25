"""Hindi page hi/tds-reconciliation/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/documents.py (the form), static/t/doc-recon.js and static/t/doc-parse.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, LNK

PAGE = dict(
    name="TDS मिलान",
    title=f"TDS मिलान: Form 16, Form 26AS और AIS, हिन्दी में | {C.SITE_NAME}",
    desc="जो आप रिटर्न में बताएँगे उसे Form 16, Form 26AS और AIS से मिलाएँ: लेने लायक TDS, न बताई आय, और हर अंतर पर क्या करना है।",
    blurb="Form 16, Form 26AS और AIS से मिलान: लेने लायक TDS, न बताई आय, और हर अंतर पर क्या करें।",
    h1="TDS मिलान: Form 16, Form 26AS और AIS",
    lede="अपने Form 16 या Form 130, Form 26AS और AIS से हर कटौतीकर्ता (deductor) की एक लाइन लिखें या चिपकाएँ। आपको दिखेगा कि 26AS का कौन सा "
         "TDS आपने नहीं लिया, AIS की कौन सी आय आपने नहीं बताई, हर कटौतीकर्ता का अंतर, और उसके बारे में क्या करना है।",
    small="यह हर कटौतीकर्ता के कुल को मिलाता है, TAN से, या TAN न हो तो नाम से। एक रुपये के अंतर को अंतर नहीं मानता। AIS शेयरों की बिक्री रकम दिखाता है, "
          "आपका लाभ नहीं, और कुल वेतन दिखाता है; इसलिए वे लाइनें जाँचने के लिए दिखाई जाती हैं, छूटी आय नहीं गिनी जातीं। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "<b>तीनों सूचियाँ जुटाएँ:</b> नियोक्ता से Form 16 या Form 130; ई-फ़ाइलिंग पोर्टल पर लॉग इन करके Form 26AS (कर वर्ष 2026-27 से Form 168) और AIS।",
        "<b>हर कटौतीकर्ता की एक लाइन:</b> कटौतीकर्ता वह है जिसने आपको पैसे दिए और कर काटा: नियोक्ता, बैंक, डिविडेंड देने वाली कंपनी, किरायेदार। "
        "TAN (या नाम), section (वेतन 192, ब्याज 194A, डिविडेंड 194; अब sections 392 और 393), आपको दी गई रकम और TDS लिखें।",
        "<b>अंतर पढ़ें:</b> हर कटौतीकर्ता सूचियों में मिलाया जाता है। लेने लायक TDS, बताने वाली आय, और हर अंतर का अगला क़दम दिखता है।",
        "<b>रिटर्न से पहले ठीक करें:</b> क्रेडिट लें, आय बताएँ या AIS में फ़ीडबैक दें, और जहाँ TDS नहीं दिखता वहाँ कटौतीकर्ता से उनका रिटर्न सुधारने को कहें।"]),
          ("हर अंतर पर क्या करें", [
        "<b>26AS में TDS, आपकी सूची में नहीं:</b> जिस आय से कटा वह छूट गई; आय जोड़ें और TDS लें।",
        "<b>AIS में आय, आपकी सूची में नहीं:</b> ब्याज, डिविडेंड, किराया या बिक्री जो आपने नहीं बताई; बताएँ, ग़लत हो तो AIS में उस प्रविष्टि पर फ़ीडबैक दें।",
        "<b>आपकी सूची में TDS, 26AS में नहीं:</b> कटौतीकर्ता ने देर से रिटर्न भरा या ग़लत PAN लिखा; उनसे सुधार कराएँ, और सिर्फ़ उतना लें जितना 26AS दिखाता है।",
        "<b>रकम अलग:</b> समय का अंतर, ग़लत आँकड़ा या साल का हिस्सा; जो आँकड़ा साबित कर सकें वह लें और सबूत रखें।"]),
          ("सवाल", [
        "<b>क्या यहाँ AIS की JSON फ़ाइल पढ़ सकते हैं?</b> नहीं। वह पासवर्ड से सुरक्षित है। पोर्टल के पन्ने या CSV से पंक्तियाँ कॉपी करें, या AIS मिलान वाला पन्ना इस्तेमाल करें।",
        "<b>AIS में Form 16 से ज़्यादा वेतन क्यों?</b> AIS नियोक्ता की बताई कुल रकम दिखाता है; Form 16 छूट वाले भत्ते और मानक कटौती घटाता है। उतना अंतर सामान्य है।",
        "<b>क्या AIS की हर चीज़ बतानी है?</b> आपको अपनी सारी कर योग्य आय बतानी है। AIS में जो आय रिटर्न में न हो, उस पर अंतर का नोटिस आ सकता है।"])])

W = {}

E = {
    "Three lists, one line for each deductor": "तीन सूचियाँ, हर कटौतीकर्ता की एक लाइन",
    "Paste from the portal or a spreadsheet, or type. Any gaps or commas are fine: the reader looks for the TAN, the section and the first two amounts on each line. Nothing is uploaded, saved or put in a share link.": "पोर्टल या स्प्रेडशीट से चिपकाएँ, या लिखें। खाली जगह या कॉमा कुछ भी चलेगा: रीडर हर लाइन में TAN, section और पहली दो रकमें ढूँढता है। कुछ भी अपलोड, सहेजा या शेयर लिंक में नहीं डाला जाता।",
    "1. What you will declare": "1. जो आप रिटर्न में बताएँगे",
    "Your Form 16 or Form 130 employer, and the interest, dividend and rent you know of. Each line: TAN or name, section, amount paid to you, TDS": "आपके Form 16 या Form 130 वाला नियोक्ता, और जो ब्याज, डिविडेंड और किराया आपको पता है। हर लाइन: TAN या नाम, section, आपको दी गई रकम, TDS",
    "2. Form 26AS (Form 168 from tax year 2026-27)": "2. Form 26AS (कर वर्ष 2026-27 से Form 168)",
    "From the annual tax statement on the e-filing portal. Copy each deductor’s total line: name, TAN, amount paid, TDS": "ई-फ़ाइलिंग पोर्टल के वार्षिक कर विवरण से। हर कटौतीकर्ता की कुल वाली लाइन कॉपी करें: नाम, TAN, दी गई रकम, TDS",
    "From the Annual Information Statement: the information source, the section or code, the amount and the TDS. You can paste rows from the CSV you download": "वार्षिक सूचना विवरण (AIS) से: जानकारी का स्रोत, section या कोड, रकम और TDS। डाउनलोड की CSV से पंक्तियाँ चिपका सकते हैं",
    "Fill the three lists with a made-up example": "तीनों सूचियाँ काल्पनिक उदाहरण से भरें",
    "Your reconciliation": "आपका मिलान",
}

P = [
]

# ---- what static/t/doc-recon.js and TB.doc.reconcile (static/t/doc-parse.js) write
W.update({
    "interest": "ब्याज", "interest on securities": "प्रतिभूतियों पर ब्याज", "dividend": "डिविडेंड", "rent": "किराया",
    "sale of property": "संपत्ति की बिक्री", "fees, commission or contract payment": "फ़ीस, कमीशन या ठेके का भुगतान",
    "cash withdrawal": "नक़द निकासी", "crypto transfer": "क्रिप्टो ट्रांसफ़र", "insurance payout or commission": "बीमा भुगतान या कमीशन",
    "winnings": "इनाम", "sale of shares or units": "शेयरों या यूनिटों की बिक्री", "salary": "वेतन",
    "your list": "आपकी सूची", "the AIS": "AIS",
})
_DECL = {
    "Add it as salary. Your Form 16 or Form 130 from this employer should match; if it doesn’t, ask the employer.":
        "इसे वेतन के रूप में जोड़ें। इस नियोक्ता का आपका Form 16 या Form 130 इससे मेल खाना चाहिए; न खाए तो नियोक्ता से पूछें।",
    "Add it under income from other sources (interest). Interest on a savings account may get the ₹10,000 deduction (₹50,000 for seniors on all deposits).":
        "इसे अन्य स्रोतों की आय (ब्याज) में जोड़ें। बचत खाते के ब्याज पर ₹10,000 की कटौती मिल सकती है (वरिष्ठ नागरिकों को सभी जमा पर ₹50,000)।",
    "Add it under income from other sources (dividends). It is taxed at your slab rate; TDS, if any, is credited.":
        "इसे अन्य स्रोतों की आय (डिविडेंड) में जोड़ें। इस पर आपकी स्लैब दर से कर लगता है; कटा TDS क्रेडिट होता है।",
    "Add it as income from house property: rent less municipal tax, then 30% off, then home-loan interest.":
        "इसे मकान संपत्ति की आय के रूप में जोड़ें: किराये में से नगरपालिका कर, फिर 30%, फिर होम लोन का ब्याज घटाकर।",
    "A sale of property is a capital gain. Work out the gain from the sale and purchase deeds and report it, not the sale price.":
        "संपत्ति की बिक्री पूँजीगत लाभ है। बिक्री और ख़रीद के दस्तावेज़ों से लाभ निकालें और वही बताएँ, बिक्री का दाम नहीं।",
    "Add it as business or professional income, or as income from other sources if it isn’t from your work, after your expenses.":
        "इसे अपने ख़र्च घटाकर कारोबार या पेशे की आय के रूप में जोड़ें, या आपके काम से न हो तो अन्य स्रोतों की आय के रूप में।",
    "TDS on a cash withdrawal is credit against your tax. Cash withdrawn isn’t income by itself; claim the TDS.":
        "नक़द निकासी पर कटा TDS आपके कर के सामने क्रेडिट है। निकाला गया नक़द अपने आप में आय नहीं; TDS ले लें।",
    "Crypto is taxed at 30% with no deductions except the cost. Report it in the virtual digital assets schedule.":
        "क्रिप्टो पर लागत के सिवा बिना कटौती के 30% कर लगता है। इसे वर्चुअल डिजिटल संपत्ति वाले शेड्यूल में बताएँ।",
    "Check whether the payout is taxable (maturity of a policy above the premium limits, or commission). Report what is.":
        "जाँचें कि भुगतान कर योग्य है या नहीं (प्रीमियम सीमा से ऊपर वाली पॉलिसी की परिपक्वता, या कमीशन)। जो है उसे बताएँ।",
    "Winnings are taxed at 30% without deductions. Report them.": "इनाम पर बिना कटौती के 30% कर लगता है। इन्हें बताएँ।",
    "AIS shows the sale value, not your gain. Report the gain from your broker’s capital gains statement, not the amount sold.":
        "AIS बिक्री मूल्य दिखाता है, आपका लाभ नहीं। ब्रोकर के पूँजीगत लाभ स्टेटमेंट से लाभ बताएँ, बिक्री की रकम नहीं।",
    "Find out what it is. If it is yours and taxable, declare it. If it isn’t yours or is wrong, give feedback in the AIS.":
        "पता करें कि यह क्या है। आपकी और कर योग्य हो तो बताएँ। आपकी न हो या ग़लत हो तो AIS में फ़ीडबैक दें।",
}
E.update(_DECL)
E.update({
    "Add a line to your list and a line to Form 26AS or the AIS.": "अपनी सूची में एक लाइन और Form 26AS या AIS में एक लाइन जोड़ें।",
    "Add at least one line to Form 26AS or the AIS to compare with your list.": "अपनी सूची से मिलाने के लिए Form 26AS या AIS में कम से कम एक लाइन जोड़ें।",
    "The three lists <em>agree</em>": "तीनों सूचियाँ <em>मेल खाती हैं</em>", "The three lists agree": "तीनों सूचियाँ मेल खाती हैं",
    "Claim": "लें", "Declare": "बताएँ", "Chase": "पीछे लगें", "Check": "जाँचें", "Note": "ध्यान दें",
    "TDS you can claim now (the lower of your list and Form 26AS, by deductor)": "अभी लेने लायक TDS (हर कटौतीकर्ता के लिए आपकी सूची और Form 26AS में से कम)",
    "More TDS in Form 26AS than in your list: claim it": "आपकी सूची से ज़्यादा TDS Form 26AS में: इसे लें",
    "TDS in your list that Form 26AS doesn’t show: ask the deductor": "आपकी सूची का TDS जो Form 26AS में नहीं दिखता: कटौतीकर्ता से पूछें",
    "Income in the AIS that your list doesn’t have": "AIS की आय जो आपकी सूची में नहीं",
    "Total TDS in your list": "आपकी सूची में कुल TDS", "Total TDS in Form 26AS": "Form 26AS में कुल TDS", "Total TDS in the AIS": "AIS में कुल TDS",
    "(no name)": "(नाम नहीं)", "Unnamed deductor": "बिना नाम का कटौतीकर्ता", "Everything matches.": "सब कुछ मेल खाता है।",
    "What to do, deductor by deductor": "हर कटौतीकर्ता के लिए क्या करें", "Next": "आगे",
    "Your list": "आपकी सूची", "Income": "आय", "Deductor": "कटौतीकर्ता",
    "Your list: paid": "आपकी सूची: दी गई रकम", "Your list: TDS": "आपकी सूची: TDS", "26AS: TDS": "26AS: TDS", "AIS: paid": "AIS: दी गई रकम", "AIS: TDS": "AIS: TDS",
    "TDS columns above compare totals by deductor. ₹1 is treated as no difference.": "ऊपर के TDS कॉलम हर कटौतीकर्ता के कुल को मिलाते हैं। ₹1 को अंतर नहीं माना जाता।",
    "Salary in the AIS is before exempt allowances and the standard deduction, so it is higher than the taxable salary on your Form 16.":
        "AIS में वेतन छूट वाले भत्तों और मानक कटौती से पहले का है, इसलिए यह आपके Form 16 के कर योग्य वेतन से ज़्यादा होता है।",
    "Match your Form 16, Form 26AS and AIS to find missed TDS and undeclared income, without uploading anything.":
        "अपना Form 16, Form 26AS और AIS मिलाएँ और छूटा TDS और न बताई आय ढूँढें, कुछ भी अपलोड किए बिना।",
    "In your list but not in AIS or Form 26AS. Declare it if it’s real income, and keep your proof.": "आपकी सूची में है पर AIS या Form 26AS में नहीं। असली आय हो तो बताएँ, और सबूत रखें।",
    "Check AIS and Form 26AS before you file": "रिटर्न से पहले AIS और Form 26AS जाँचें", "Claim a TDS refund": "TDS रिफ़ंड लें",
    "Reply to a mismatch notice": "अंतर (mismatch) के नोटिस का जवाब दें",
    "Reply within 30 days when the department proposes an adjustment": "विभाग समायोजन प्रस्तावित करे तो 30 दिनों में जवाब दें",
})
P += [
    (r"^<em>1 deductor</em> to sort out before you file$", "रिटर्न से पहले <em>1 कटौतीकर्ता</em> का मामला सुलझाना है"),
    (r"^1 deductor to sort out before you file$", "रिटर्न से पहले 1 कटौतीकर्ता का मामला सुलझाना है"),
    (r"^<em>(\d+) deductors</em> to sort out before you file$", "रिटर्न से पहले <em>$1 कटौतीकर्ताओं</em> का मामला सुलझाना है"),
    (r"^(\d+) deductors to sort out before you file$", "रिटर्न से पहले $1 कटौतीकर्ताओं का मामला सुलझाना है"),
    (r"^Nothing to fix; <em>(\d+) notes?</em> to read$", "ठीक करने को कुछ नहीं; पढ़ने के लिए <em>$1 बातें</em>"),
    (r"^Nothing to fix; (\d+) notes? to read$", "ठीक करने को कुछ नहीं; पढ़ने के लिए $1 बातें"),
    (r"^You can claim " + A + r" of TDS now, and Form 26AS has " + A + r" more than your list\. The AIS shows " + A + r" of income that your list doesn’t\.$",
     "आप अभी $1 TDS ले सकते हैं, और Form 26AS में आपकी सूची से $2 ज़्यादा है। AIS $3 की ऐसी आय दिखाता है जो आपकी सूची में नहीं।"),
    (r"^You can claim " + A + r" of TDS now, and Form 26AS has " + A + r" more than your list\.$",
     "आप अभी $1 TDS ले सकते हैं, और Form 26AS में आपकी सूची से $2 ज़्यादा है।"),
    (r"^You can claim " + A + r" of TDS now\. The AIS shows " + A + r" of income that your list doesn’t\.$",
     "आप अभी $1 TDS ले सकते हैं। AIS $2 की ऐसी आय दिखाता है जो आपकी सूची में नहीं।"),
    (r"^You can claim " + A + r" of TDS now\.$", "आप अभी $1 TDS ले सकते हैं।"),
    (r"^" + A + r" of TDS is in Form 26AS beyond the " + A + r" in your list\. Claim it, and declare the income it was cut from\.$",
     "Form 26AS में आपकी सूची के $2 से ज़्यादा $1 TDS है। इसे लें, और जिस आय से यह कटा वह बताएँ।"),
    (r"^" + A + r" of TDS is in Form 26AS but not in your list\. Claim it, and declare the income it was cut from: this deductor isn’t in your plan\.$",
     "Form 26AS में $1 TDS है पर आपकी सूची में नहीं। इसे लें, और जिस आय से यह कटा वह बताएँ: यह कटौतीकर्ता आपकी सूची में नहीं है।"),
    (r"^" + A + r" of TDS is in Form 26AS but not in your list\. Claim it, and declare the income it was cut from\.$",
     "Form 26AS में $1 TDS है पर आपकी सूची में नहीं। इसे लें, और जिस आय से यह कटा वह बताएँ।"),
    (r"^Your list has " + A + r" of TDS but Form 26AS shows " + A + r"\. Claim only what 26AS shows \(" + A + r"\)\. Ask the deductor to correct their TDS return for the other " + A + r"\.$",
     "आपकी सूची में $1 TDS है पर Form 26AS $2 दिखाता है। सिर्फ़ उतना लें जितना 26AS दिखाता है ($3)। बाक़ी $4 के लिए कटौतीकर्ता से उनका TDS रिटर्न सुधारने को कहें।"),
    (r"^TDS of " + A + r" is in your list but not in Form 26AS\. You can’t claim it until it shows there\. Ask the deductor to file or correct their TDS return \(often the PAN was wrong\), and check Form 26AS again in a few weeks\.$",
     "$1 का TDS आपकी सूची में है पर Form 26AS में नहीं। वहाँ दिखने तक आप इसे नहीं ले सकते। कटौतीकर्ता से उनका TDS रिटर्न भरने या सुधारने को कहें (अक्सर PAN ग़लत होता है), और कुछ हफ़्तों बाद Form 26AS फिर देखें।"),
    (r"^AIS shows " + A + r" from sales of shares, units or property, and your list has nothing\. (.+)$",
     "AIS शेयरों, यूनिटों या संपत्ति की बिक्री से $1 दिखाता है, और आपकी सूची में कुछ नहीं। $2"),
    (r"^AIS shows " + A + r" of ([a-z][a-z ,]+) that your list doesn’t have\. (.+) If it is wrong or not yours, give feedback on it in the AIS\.$",
     "AIS में $2: $1, जो आपकी सूची में नहीं। $3 ग़लत हो या आपकी न हो तो AIS में उस पर फ़ीडबैक दें।"),
    (r"^AIS shows " + A + r" that your list doesn’t have\. (.+) If it is wrong or not yours, give feedback on it in the AIS\.$",
     "AIS $1 दिखाता है जो आपकी सूची में नहीं। $2 ग़लत हो या आपकी न हो तो AIS में उस पर फ़ीडबैक दें।"),
    (r"^AIS shows " + A + r" as the value sold\. Check your capital gains statement: the gain you report is the sale value less the cost, not " + A + r"\.$",
     "AIS $1 को बिक्री मूल्य दिखाता है। अपना पूँजीगत लाभ स्टेटमेंट देखें: आप जो लाभ बताते हैं वह बिक्री मूल्य में से लागत घटाकर है, $2 नहीं।"),
    (r"^AIS shows " + A + r" of salary and your list has " + A + r"\. Salary in AIS is before exempt allowances and the standard deduction, so a gap equal to those is normal\. If it isn’t explained by them, ask the employer\.$",
     "AIS $1 वेतन दिखाता है और आपकी सूची में $2 है। AIS में वेतन छूट वाले भत्तों और मानक कटौती से पहले का है, इसलिए उतना अंतर सामान्य है। उनसे समझ न आए तो नियोक्ता से पूछें।"),
    (r"^AIS shows " + A + r" but your list has " + A + r": " + A + r" short\. Declare the rest, or give feedback in the AIS if the figure is wrong\. (.+)$",
     "AIS $1 दिखाता है पर आपकी सूची में $2 है: $3 कम। बाक़ी बताएँ, या आँकड़ा ग़लत हो तो AIS में फ़ीडबैक दें। $4"),
    (r"^Your list has " + A + r", more than the " + A + r" in AIS\. That is fine if yours is right \(AIS can lag\), but keep the proof\.$",
     "आपकी सूची में $1 है, AIS के $2 से ज़्यादा। आपका सही हो तो ठीक है (AIS पीछे रह सकता है), पर सबूत रखें।"),
    (r"^AIS shows TDS of " + A + r" and Form 26AS shows " + A + r"\. Claim what 26AS shows, and wait for the two to agree or ask the deductor\.$",
     "AIS $1 TDS दिखाता है और Form 26AS $2। जितना 26AS दिखाता है उतना लें, और दोनों के मेल खाने का इंतज़ार करें या कटौतीकर्ता से पूछें।"),
    (r"^If the department already sent you a notice: " + LNK + r"(.+)(</a>)$", "अगर विभाग ने पहले ही नोटिस भेजा है: $1$2$3"),
    (r"^Lines left out because no amount was found: (.+)\.$", "रकम न मिलने से छोड़ी गई लाइनें: $1।"),
    (r"^(your list|Form 26AS|the AIS): (\d+) lines? with no amount$", "$1: बिना रकम की $2 लाइनें"),
    (r"^(your list|Form 26AS|the AIS): (\d+) lines? with no amount; (.+)$", "$1: बिना रकम की $2 लाइनें; $3"),
]

P += [  # "Copy result": "label: value" lines whose label has a colon of its own
    (r"^(More TDS in Form 26AS than in your list: claim it|TDS in your list that Form 26AS doesn’t show: ask the deductor): (.+)$", "$1: $2"),
]
