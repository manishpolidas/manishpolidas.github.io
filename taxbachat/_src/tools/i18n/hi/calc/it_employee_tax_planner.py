"""Hindi page hi/it-employee-tax-planner/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/salary_extra.py (pform), static/t/sx-itplan.js. Amounts in PAGE come from static/tax.js."""
import config as C
import taxjs

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE

Y = C.TAX_YEAR
_CAP = taxjs.rupees(taxjs.F.L["retireCap"]).replace("lakh", "लाख")   # ₹7.5 लाख

PAGE = dict(
    name="IT कर्मचारी कर योजना",
    title=f"IT कर्मचारी कर योजना हिन्दी में: वेतन, बोनस, RSU और ESOP पर कर, {Y} | {C.SITE_NAME}",
    desc="तय वेतन, बोनस, RSU, ESOP, PF, NPS, HRA और होम लोन एक जगह: दोनों व्यवस्थाओं में कर, हर महीने का TDS और अगले क़दम।",
    blurb="तय वेतन, बोनस, RSU, ESOP, PF, NPS, HRA और होम लोन एक जगह: दोनों व्यवस्थाओं में कर, महीने का TDS और बचत के हिसाब से अगले क़दम।",
    h1="IT कर्मचारी कर योजना",
    lede="बोनस और स्टॉक वाले वेतनभोगी टेक कर्मचारियों के लिए। साल का वेतन और अपनी कटौतियाँ डालें, और दोनों व्यवस्थाओं में कर, "
         "अपेक्षित TDS, स्टॉक से कितना बढ़ता है और आगे क्या करें, यह देखें।",
    small=f"कर वर्ष {Y}, निवासी; RSU और ESOP का मूल्य जिस साल मिला (vest) या ख़रीदा (exercise), उसी साल वेतन की तरह कर योग्य। नियोक्ता का PF, NPS और "
          f"सुपरएनुएशन {_CAP} से ऊपर अनुलाभ (perquisite) की तरह कर योग्य (अतिरिक्त पर ब्याज छोड़ा गया है)। होम लोन ब्याज अपने रहने वाले घर का है, "
          "सिर्फ़ पुरानी व्यवस्था में। बाद में शेयर बेचने पर पूंजीगत लाभ शामिल नहीं। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "वेतन जोड़ें: तय वेतन, बोनस, vest के दिन RSU का मूल्य और ESOP का अनुलाभ, सब वेतन हैं।",
        "दोनों व्यवस्थाएँ: नई व्यवस्था में मानक कटौती और नियोक्ता के NPS की कटौती; पुरानी में इसके अलावा HRA छूट, 80C, 80D (अब धारा 123 और 126) और होम लोन ब्याज।",
        "TDS का अनुमान: नियोक्ता तय वेतन का कर महीनों में बाँटता है, और बोनस, vest या exercise के महीने में अतिरिक्त कर काटता है।",
        "अगले क़दम आपके अपने आँकड़ों पर, सस्ती व्यवस्था में, बचत के हिसाब से क्रम में दिखते हैं।"]),
          (f"{_CAP} की सीमा", [
        f"नियोक्ता EPF, NPS और सुपरएनुएशन में मिलाकर जो डालता है, वह साल में {_CAP} तक ही कर-मुक्त है। उससे ऊपर की रकम, और उस पर ब्याज या रिटर्न, अनुलाभ की तरह कर योग्य है।",
        "RSU को grant के मूल्य पर न गिनें: कर vest के दिन के बाज़ार मूल्य पर लगता है।",
        "नई व्यवस्था में HRA छूट नहीं है। अप्रैल में चुनी व्यवस्था बोनस और vest के बाद दोबारा जाँचें; रिटर्न भरते समय बदल सकते हैं।"])])

W = {}

E = {
    # it-employee-tax-planner: the form (tools/salary_extra.py pform)
    "Fixed pay a year": "साल का तय वेतन",
    "Gross salary before bonus and stock, with your employer’s NPS inside it": "बोनस और स्टॉक से पहले का कुल वेतन, नियोक्ता के NPS समेत",
    "Variable bonus": "परिवर्तनशील बोनस",
    "What you expect to be paid": "जितना मिलने की उम्मीद है",
    "RSUs vesting: value at vest": "मिलने (vest) वाले RSU: vest के दिन का मूल्य",
    "Share price on each vest date times shares": "हर vest की तारीख़ पर शेयर का भाव × शेयरों की संख्या",
    "ESOP exercise perquisite": "ESOP exercise का अनुलाभ (perquisite)",
    "Market value at exercise less the price you paid": "exercise के दिन का बाज़ार मूल्य, घटा आपकी चुकाई क़ीमत",
    "Provident fund and NPS": "भविष्य निधि (PF) और NPS",
    "Blank means 40% of fixed pay": "खाली छोड़ें तो तय वेतन का 40%",
    "Your PF a year": "साल का आपका PF",
    "Employee share": "कर्मचारी का हिस्सा",
    "Employer’s PF a year": "साल का नियोक्ता का PF",
    "Employer’s NPS a year": "साल का नियोक्ता का NPS",
    "Rent and home loan": "किराया और होम लोन",
    "Where you rent": "आप कहाँ किराए पर रहते हैं",
    "Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad: 50% of basic; elsewhere 40%":
        "मुंबई, दिल्ली, कोलकाता, चेन्नई, बेंगलुरु, हैदराबाद, पुणे, अहमदाबाद: मूल वेतन का 50%; बाक़ी जगह 40%",
    "Home-loan interest a year": "साल का होम लोन ब्याज",
    "Home you live in": "जिस घर में आप रहते हैं",
    "Deductions and other income": "कटौतियाँ और दूसरी आय",
    "Other 80C investments": "80C के दूसरे निवेश",
    "PPF, ELSS, life insurance, children’s tuition: not your PF": "PPF, ELSS, जीवन बीमा, बच्चों की ट्यूशन फ़ीस: आपका PF नहीं",
    "Health insurance premiums (80D): you and family": "स्वास्थ्य बीमा प्रीमियम (80D): आप और परिवार",
    "Counted up to ₹25,000 (₹50,000 if you are 60 or older)": "₹25,000 तक गिना जाता है (आप 60 या ज़्यादा के हों तो ₹50,000)",
    "Health insurance premiums (80D): your parents": "स्वास्थ्य बीमा प्रीमियम (80D): आपके माता-पिता",
    "Counted up to ₹25,000 (₹50,000 if a parent is 60 or older)": "₹25,000 तक गिना जाता है (माता-पिता में कोई 60 या ज़्यादा के हों तो ₹50,000)",
    "Interest, rent after 30%, at slab rates": "ब्याज, 30% घटाने के बाद किराया; स्लैब दरों पर",
    # it-employee-tax-planner: what static/t/sx-itplan.js writes
    "Enter your fixed pay to see your plan.": "अपनी योजना देखने के लिए अपना तय वेतन डालें।",
    "Enter your fixed pay for the year (gross salary before bonus and stock) to start.": "शुरू करने के लिए साल का तय वेतन (बोनस और स्टॉक से पहले का कुल वेतन) डालें।",
    "Your basic pay is more than your fixed pay. Basic pay is part of fixed pay: check the figures.": "आपका मूल वेतन तय वेतन से ज़्यादा है। मूल वेतन तय वेतन का हिस्सा है: आँकड़े जाँचें।",
    "Your HRA is more than your fixed pay. Check the figures.": "आपका HRA तय वेतन से ज़्यादा है। आँकड़े जाँचें।",
    "Your provident fund is more than your fixed pay. Enter a year’s total, not a lifetime balance.": "आपका PF तय वेतन से ज़्यादा है। साल भर का जोड़ डालें, पूरी जमा राशि नहीं।",
    "Tax a month, evenly": "हर महीने का कर, बराबर बाँटकर",
    "Fixed pay": "तय वेतन", "Gross salary before bonus and stock": "बोनस और स्टॉक से पहले का कुल वेतन",
    "Taxed as salary": "वेतन की तरह कर योग्य",
    "RSU vests": "RSU का मिलना (vest)", "Market value on the vest dates, taxed as salary": "vest की तारीख़ों पर बाज़ार मूल्य, वेतन की तरह कर योग्य",
    "Market value on exercise less the price you paid, taxed as salary": "exercise पर बाज़ार मूल्य, घटा आपकी चुकाई क़ीमत; वेतन की तरह कर योग्य",
    "Employer PF and NPS above ₹7.5 lakh": "₹7.5 लाख से ऊपर नियोक्ता का PF और NPS",
    "Taxed as a perk; the interest on the excess is not counted here": "अनुलाभ (perk) की तरह कर योग्य; अतिरिक्त पर ब्याज यहाँ नहीं गिना गया",
    "Total salary": "कुल वेतन", "Before the standard deduction": "मानक कटौती से पहले",
    "Less HRA exemption": "घटाएँ: HRA छूट",
    "TDS is an estimate: your employer works from the declarations you gave and may spread the extra tax differently. Stock TDS is usually taken by selling shares at vest.":
        "TDS एक अनुमान है: नियोक्ता आपकी दी घोषणाओं से हिसाब लगाता है और अतिरिक्त कर अलग तरह से बाँट सकता है। स्टॉक का TDS आम तौर पर vest पर शेयर बेचकर लिया जाता है।",
    "Employer PF, NPS and superannuation above ₹7.5 lakh a year are taxed as a perk, with tax on the returns on the excess; the returns are left out here.":
        "साल में ₹7.5 लाख से ऊपर नियोक्ता का PF, NPS और सुपरएनुएशन अनुलाभ की तरह कर योग्य है, और अतिरिक्त रकम के रिटर्न पर भी कर लगता है; वह रिटर्न यहाँ छोड़ा गया है।",
    "TDS a month on fixed pay": "तय वेतन पर हर महीने TDS",
    "Extra tax on the bonus": "बोनस पर अतिरिक्त कर", "Extra tax on RSU vests": "RSU vest पर अतिरिक्त कर",
    "Extra tax on the ESOP exercise": "ESOP exercise पर अतिरिक्त कर",
    "Employer PF and NPS against the ₹7.5 lakh cap": "₹7.5 लाख की सीमा के मुक़ाबले नियोक्ता का PF और NPS",
    "Above the cap, taxed": "सीमा से ऊपर, कर योग्य", "Room under the cap": "सीमा में बची जगह",
    "Next steps, biggest saving first": "अगले क़दम, सबसे बड़ी बचत पहले",
    "Check.": "जाँचें।", "or": "या",
    "Over the ₹7.5 lakh cap.": "₹7.5 लाख की सीमा से ऊपर।",
    "Home loan? Interest up to ₹2 lakh on a home you live in comes off income in the old regime.": "होम लोन है? पुरानी व्यवस्था में, जिस घर में आप रहते हैं उसके ₹2 लाख तक के ब्याज की कटौती मिलती है।",
    "Your rent, home-loan interest and 80C/80D amounts don’t count in the new regime. They would need to add up to more than the gap shown above to make the old regime win.":
        "नई व्यवस्था में आपका किराया, होम लोन ब्याज और 80C/80D की रकम नहीं गिनी जातीं। पुरानी व्यवस्था तभी जीतेगी जब ये मिलकर ऊपर दिखाए अंतर से ज़्यादा हों।",
    "You get HRA but typed no rent. If you pay rent, give payroll the receipts and the landlord’s PAN; the saving is the most it could be.":
        "आपको HRA मिलता है पर आपने किराया नहीं डाला। किराया देते हैं तो payroll को रसीदें और मकान-मालिक का PAN दें; यह बचत ज़्यादा से ज़्यादा जितनी हो सकती है, उतनी है।",
    "Check the home-loan interest limit and whether you can claim the principal in 80C.": "होम लोन ब्याज की सीमा जाँचें, और देखें कि मूलधन 80C में माँग सकते हैं या नहीं।",
    "Employer NPS calculator": "नियोक्ता NPS कैलकुलेटर", "salary structure optimiser": "वेतन ढाँचा ऑप्टिमाइज़र",
    "Missing tax benefits": "छूटे हुए कर लाभ", "Health insurance 80D calculator": "स्वास्थ्य बीमा 80D कैलकुलेटर",
    "NPS calculator": "NPS कैलकुलेटर", "HRA calculator": "HRA कैलकुलेटर", "Home loan tax calculator": "होम लोन कर कैलकुलेटर",
    "RSU tax calculator": "RSU कर कैलकुलेटर", "ESOP tax calculator": "ESOP कर कैलकुलेटर", "Bonus tax calculator": "बोनस कर कैलकुलेटर",
}

P = [
    # it-employee-tax-planner: what static/t/sx-itplan.js writes
    (r"^Your pay for (\d{4}-\d{2})$", "$1 के लिए आपका वेतन"),
    (r"^Your tax plan, (\d{4}-\d{2})$", "आपकी कर योजना, $1"),
    (r"^Least of HRA, rent over 10% of basic, and (\d+%) of basic$", "HRA, मूल वेतन के 10% से ऊपर का किराया, और मूल वेतन का $1, इनमें सबसे कम"),
    (r"^Total tax in the (new regime|old regime)$", "$1 में कुल कर"),
    (r"^Tax in the (new regime|old regime)$", "$1 में कर"),
    (r"^You left basic pay blank, so it is taken as 40% of fixed pay \(" + A + r"\) for HRA and the NPS limit\. Type the figure from your payslip\.$",
     "आपने मूल वेतन खाली छोड़ा, इसलिए HRA और NPS की सीमा के लिए इसे तय वेतन का 40% ($1) माना गया है। वेतन पर्ची से असली आँकड़ा डालें।"),
    (r"^The (new regime|old regime) is cheaper by " + _EM + A + _EM2 + r"$", "$1 $2$3$4 सस्ती है"),
    (r"^Both regimes cost the same: " + _EM + A + _EM2 + r"$", "दोनों व्यवस्थाओं में कर बराबर है: $1$2$3"),
    (r"^Your tax for (\d{4}-\d{2}) is " + A + r" in the (new regime|old regime) against " + A + r" in the (new regime|old regime)\. Your employer should deduct about " + A
     + r" a month on fixed pay, plus " + A + r" at the bonus, vest and exercise\.$",
     "$1 के लिए आपका कर $3 में $2 है, जबकि $5 में $4। नियोक्ता को तय वेतन पर हर महीने लगभग $6 काटना चाहिए, और बोनस, vest और exercise के समय $7 और।"),
    (r"^Your tax for (\d{4}-\d{2}) is " + A + r" in the (new regime|old regime) against " + A + r" in the (new regime|old regime)\. Your employer should deduct about " + A + r" a month on fixed pay\.$",
     "$1 के लिए आपका कर $3 में $2 है, जबकि $5 में $4। नियोक्ता को तय वेतन पर हर महीने लगभग $6 काटना चाहिए।"),
    (r"^Your tax for (\d{4}-\d{2}) is " + A + r" in the (new regime|old regime)\. Your employer should deduct about " + A + r" a month on fixed pay, plus " + A + r" at the bonus, vest and exercise\.$",
     "$1 के लिए आपका कर $3 में $2 है। नियोक्ता को तय वेतन पर हर महीने लगभग $4 काटना चाहिए, और बोनस, vest और exercise के समय $5 और।"),
    (r"^Your tax for (\d{4}-\d{2}) is " + A + r" in the (new regime|old regime)\. Your employer should deduct about " + A + r" a month on fixed pay\.$",
     "$1 के लिए आपका कर $3 में $2 है। नियोक्ता को तय वेतन पर हर महीने लगभग $4 काटना चाहिए।"),
    (r"^Saves " + A + r"\.$", "$1 की बचत।"),
    (r"^Tell payroll to use the (new regime|old regime) this year\. It saves " + A + r" over the (new regime|old regime)\.$",
     "payroll से कहें कि इस साल $1 लागू करे। इससे $3 के मुक़ाबले $2 बचते हैं।"),
    (r"^Ask your employer to pay " + A + r" more into NPS, up to " + RATE + r" of basic pay\. The contribution comes out of your take-home, so the saving is tax only\.$",
     "नियोक्ता से NPS में $1 और डालने को कहें, मूल वेतन के $2 तक। यह योगदान आपके इन-हैंड वेतन से जाता है, इसलिए बचत सिर्फ़ कर की है।"),
    (r"^Put " + A + r" more into 80C \(PPF, ELSS, life insurance premium, tuition fees\)\. Your PF already uses " + A + r" of the " + A + r" limit\.$",
     "80C में $1 और डालें (PPF, ELSS, जीवन बीमा प्रीमियम, ट्यूशन फ़ीस)। $3 की सीमा में से $2 आपका PF पहले ही इस्तेमाल कर रहा है।"),
    (r"^Buy or top up health insurance: premiums up to " + A + r" for you and family \(80D\) are deductible; parents’ premiums have their own limit\.$",
     "स्वास्थ्य बीमा लें या बढ़ाएँ: आपके और परिवार के $1 तक के प्रीमियम की कटौती मिलती है (80D); माता-पिता के प्रीमियम की अलग सीमा है।"),
    (r"^Add " + A + r" of your own NPS contribution \(80CCD\(1B\)\): old regime only, over and above 80C\.$",
     "अपनी तरफ़ से NPS में $1 डालें (80CCD(1B)): सिर्फ़ पुरानी व्यवस्था में, 80C के ऊपर।"),
    (r"^Your RSUs add " + A + r" of tax\. Check the value at vest, the shares your employer sells for TDS, and any foreign tax\.$",
     "आपके RSU से $1 कर बढ़ता है। vest के दिन का मूल्य, TDS के लिए नियोक्ता के बेचे शेयर, और कोई विदेशी कर, ये सब जाँचें।"),
    (r"^Your ESOP exercise adds " + A + r" of tax\. Time the exercise across years if you can: the perquisite is taxed like salary\.$",
     "आपके ESOP exercise से $1 कर बढ़ता है। हो सके तो exercise अलग-अलग सालों में करें: अनुलाभ पर वेतन की तरह कर लगता है।"),
    (r"^Your bonus adds " + A + r" of tax\. See the TDS in the bonus month\.$", "आपके बोनस से $1 कर बढ़ता है। बोनस वाले महीने का TDS देखें।"),
    (r"^<b>Over the ₹7\.5 lakh cap\.</b> Your employer puts " + A + r" into PF and NPS; " + A + r" is taxed as a perk\.$",
     "<b>₹7.5 लाख की सीमा से ऊपर।</b> नियोक्ता PF और NPS में $1 डालता है; $2 पर अनुलाभ की तरह कर लगता है।"),
    (r"^Your employer puts " + A + r" into PF and NPS; " + A + r" is taxed as a perk\.$", "नियोक्ता PF और NPS में $1 डालता है; $2 पर अनुलाभ की तरह कर लगता है।"),
    (r"^My tax for (\d{4}-\d{2}): " + A + r" in the (new regime|old regime)\.$", "$1 के लिए मेरा कर: $3 में $2।"),
]
