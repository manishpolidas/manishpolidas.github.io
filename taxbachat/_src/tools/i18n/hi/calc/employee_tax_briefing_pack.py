"""Hindi page hi/employee-tax-briefing-pack/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pro_tools.py brief() (the form, and the tax calendar dates it carries as data),
static/t/pt-brief.js (the briefing)."""
import config as C

from tools.i18n.rx import A, D, LNK

PAGE = dict(
    name="कर्मचारियों के लिए कर जानकारी पुस्तिका (HR के लिए)",
    title=f"कर्मचारियों के लिए कर जानकारी पुस्तिका, HR के लिए, हिन्दी में | {C.SITE_NAME}",
    desc="कंपनी की बुनियादी बातें डालें और कर्मचारियों के लिए छापने लायक पुस्तिका पाएँ: दोनों व्यवस्थाएँ, कब क्या जमा करना है, काग़ज़ और तारीख़ें।",
    blurb="कंपनी की बुनियादी बातें डालें और 3 से 4 पन्नों की पुस्तिका छापें: पुरानी बनाम नई व्यवस्था, कब क्या जमा करना है, काग़ज़, तारीख़ें।",
    h1="कर्मचारियों के लिए कर जानकारी पुस्तिका",
    lede="बताएँ कि आपकी कंपनी क्या देती है और सबूत जमा करने की तारीख़ें क्या हैं। आपको कर्मचारियों के लिए छापने लायक पुस्तिका "
         "मिलती है: दोनों कर व्यवस्थाएँ सरल शब्दों में, उदाहरण, कब क्या जमा करना है, काग़ज़ों की सूची और ज़रूरी तारीख़ें। किसी "
         "कर्मचारी का कोई ब्योरा नहीं चाहिए।",
    small="उदाहरण 60 साल से कम उम्र के निवासी के लिए हैं जिसकी आय सिर्फ़ वेतन है, कर वर्ष 2026-27। ये सिर्फ़ उदाहरण हैं, किसी एक "
          "कर्मचारी का आँकड़ा नहीं। यह जानकारी है, सलाह नहीं। पुस्तिका नियमों को आम तौर पर समझाती है; हर कर्मचारी का कर उसकी "
          "अपनी आय पर निर्भर है।",
    secs=[
        ("इसे कैसे इस्तेमाल करें", [
            "<b>बुनियादी बातें भरें।</b> कंपनी का नाम, घोषणा और सबूत की तारीख़ें, और आपका पेरोल क्या देता है।",
            "<b>प्रिंट करें या PDF में सहेजें।</b> Print बटन दबाएँ। पुस्तिका A4 पर छपती है, बाकी पन्ना छोड़कर।",
            "<b>बाँट दें।</b> निवेश घोषणा की खिड़की के साथ भेजें। जहाँ आपकी नीति अलग हो, ऊपर अपनी बात जोड़ें।"]),
        ("इसमें क्या है", [
            "पुरानी और नई व्यवस्था सरल शब्दों में, और तीन वेतन पर दोनों में कर, जो पुरानी बनाम नई व्यवस्था कैलकुलेटर के हिसाब से "
            "निकलता है।",
            "हर वेतन पर पुरानी व्यवस्था को नई से सस्ता होने के लिए कितनी कटौतियाँ और छूटें चाहिए।",
            "कौन सी घोषणाएँ करनी हैं, कौन से सबूत देने हैं, और कब तक।",
            "काग़ज़ों की सूची, कर की ज़रूरी तारीख़ें और इस साइट के मुफ़्त टूल।"]),
    ])

_WHEN = r"(<b>\d{1,2} \w+ \d{4}</b>|the date HR announces)"

W = {"the date HR announces": "HR की घोषित तारीख़", "your company": "आपकी कंपनी", "your employer": "आपका नियोक्ता",
     "our company": "हमारी कंपनी"}

E = {
    # the form (tools/pro_tools.py brief)
    "Your company": "आपकी कंपनी", "Company name": "कंपनी का नाम", "Printed at the top": "सबसे ऊपर छपता है",
    "Who employees should ask": "कर्मचारी किससे पूछें", "A team name or email, as you want it printed": "टीम का नाम या ईमेल, जैसा छपवाना चाहें",
    "Dates": "तारीख़ें", "Declare regime and investments by": "व्यवस्था और निवेश की घोषणा की अंतिम तारीख़",
    "Leave blank to say “as HR announces”": "खाली छोड़ें तो “जैसा HR बताए” लिखा जाएगा",
    "Submit proofs by": "सबूत जमा करने की अंतिम तारीख़",
    "The last date for proofs; leave blank to say “as HR announces”": "सबूतों की आख़िरी तारीख़; खाली छोड़ें तो “जैसा HR बताए” लिखा जाएगा",
    "What your company offers": "आपकी कंपनी क्या देती है", "Employer NPS contribution": "नियोक्ता का NPS योगदान",
    "Meal card or meal vouchers": "मील कार्ड या भोजन वाउचर", "Car lease through salary": "वेतन से कार लीज़",
    "Briefing for employees": "कर्मचारियों के लिए पुस्तिका",
    # the briefing (static/t/pt-brief.js)
    "your income tax briefing": "आपकी आयकर जानकारी पुस्तिका",
    "Old regime and new regime, in plain words": "पुरानी व्यवस्था और नई व्यवस्था, सरल शब्दों में",
    "New regime (the default)": "नई व्यवस्था (डिफ़ॉल्ट)",
    "Tax rates": "कर की दरें",
    "Lower. Nothing up to ₹4 lakh, then 5% steps every ₹4 lakh to 30% above ₹24 lakh.":
        "कम। ₹4 लाख तक कुछ नहीं, फिर हर ₹4 लाख पर 5% बढ़कर ₹24 लाख से ऊपर 30%।",
    "Higher. Nothing up to ₹2.5 lakh, then 5%, 20% and 30%.": "ज़्यादा। ₹2.5 लाख तक कुछ नहीं, फिर 5%, 20% और 30%।",
    "Tax-free income": "कर-मुक्त आय",
    "No tax if your taxable income is ₹12 lakh or less. For a salary, that is ₹12.75 lakh after the ₹75,000 standard deduction.":
        "कर योग्य आय ₹12 लाख या कम हो तो कोई कर नहीं। वेतन के लिए, ₹75,000 की मानक कटौती के बाद यह ₹12.75 लाख है।",
    "Rebate only up to ₹5 lakh of taxable income.": "छूट (rebate) सिर्फ़ ₹5 लाख तक की कर योग्य आय पर।",
    "Deductions and exemptions": "कटौतियाँ और छूटें",
    "Almost none. Employer NPS (up to 14% of basic pay) still counts.": "लगभग कुछ नहीं। नियोक्ता का NPS (मूल वेतन के 14% तक) फिर भी गिना जाता है।",
    "Almost none. Employer NPS (up to 14% of basic pay) still counts, and so do meal cards.":
        "लगभग कुछ नहीं। नियोक्ता का NPS (मूल वेतन के 14% तक) फिर भी गिना जाता है, और मील कार्ड भी।",
    "HRA, LTA, 80C (₹1.5 lakh), 80D, your own NPS (₹50,000 more), home loan interest (₹2 lakh), and more.":
        "HRA, LTA, 80C (₹1.5 लाख), 80D, आपका अपना NPS (₹50,000 और), गृह ऋण का ब्याज (₹2 लाख), और भी।",
    "Paperwork": "काग़ज़ी काम", "Little. Nothing to prove.": "कम। कुछ साबित नहीं करना।",
    "Proofs for everything you claim.": "जो भी माँगें, उसका सबूत।",
    "Best for": "किसके लिए अच्छी", "Most people, especially with few investments.": "ज़्यादातर लोग, ख़ासकर जिनके निवेश कम हैं।",
    "People with big HRA, a home loan and full 80C, 80D and NPS.": "जिनका HRA बड़ा है, गृह ऋण है और 80C, 80D और NPS पूरे भरे हैं।",
    "Your choice at work only decides how much <b>TDS</b> (tax cut from your salary) is deducted. When you file your return you can choose again if you have no business income, and any extra TDS comes back as a refund.":
        "दफ़्तर में आपका चुनाव सिर्फ़ यह तय करता है कि कितना <b>TDS</b> (वेतन से कटने वाला कर) कटेगा। कोई कारोबारी आय न हो तो रिटर्न "
        "भरते समय आप फिर से चुन सकते हैं, और ज़्यादा कटा TDS रिफंड में वापस आता है।",
    "Three examples": "तीन उदाहरण",
    "These are for someone under 60 whose only income is salary. “Old regime with ₹1.75 lakh” means ₹1,50,000 under 80C and ₹25,000 under 80D, with no HRA or home loan. The last column is how much of deductions and exemptions, on top of the standard deduction, the old regime needs before it costs no more than the new one.":
        "ये 60 साल से कम उम्र के व्यक्ति के लिए हैं जिसकी आय सिर्फ़ वेतन है। “₹1.75 लाख के साथ पुरानी व्यवस्था” का मतलब 80C में "
        "₹1,50,000 और 80D में ₹25,000, बिना HRA या गृह ऋण के। आख़िरी कॉलम बताता है कि मानक कटौती के ऊपर कितनी कटौतियाँ और छूटें "
        "हों तो पुरानी व्यवस्था नई से महँगी नहीं रहती।",
    "New regime tax": "नई व्यवस्था में कर", "Old regime tax, ₹1.75 lakh claimed": "पुरानी व्यवस्था में कर, ₹1.75 लाख माँगने पर",
    "Old regime needs about": "पुरानी व्यवस्था को लगभग चाहिए",
    "What to declare, and by when": "क्या घोषित करना है, और कब तक",
    "<b>Declare what you plan to claim</b> in the declaration form (Form 124, which replaced Form 12BB): rent and landlord details, investments, insurance, home loan interest. Payroll uses it to spread your tax over twelve months.":
        "<b>जो माँगना चाहते हैं उसकी घोषणा करें</b> घोषणा फ़ॉर्म में (Form 124, जिसने Form 12BB की जगह ली): किराया और मकान-मालिक का "
        "ब्योरा, निवेश, बीमा, गृह ऋण का ब्याज। पेरोल इससे आपका कर बारह महीनों में बाँटता है।",
    "<b>Check your Form 130</b> (the new name for Form 16) after the year ends, against the AIS and Form 26AS on the e-filing portal, before you file your return.":
        "<b>साल ख़त्म होने के बाद अपना Form 130 जाँचें</b> (Form 16 का नया नाम), ई-फ़ाइलिंग पोर्टल पर AIS और Form 26AS से मिलाकर, "
        "रिटर्न भरने से पहले।",
    "<b>Meal card.</b> Meal vouchers usable only at places that sell food are tax-free up to ₹200 a meal, in both regimes. Opt in with payroll and use the card only for food.":
        "<b>मील कार्ड।</b> सिर्फ़ खाना बेचने वाली जगहों पर चलने वाले भोजन वाउचर ₹200 प्रति भोजन तक कर-मुक्त हैं, दोनों व्यवस्थाओं में। "
        "पेरोल से इसे चुनें और कार्ड सिर्फ़ खाने के लिए इस्तेमाल करें।",
    "<b>LTA.</b> The fare for trips within India while on leave, for you and your family, is tax-free twice in each four-year block, in the old regime only. Keep tickets and boarding passes and hand them in with your proofs.":
        "<b>LTA।</b> छुट्टी पर भारत के भीतर यात्रा का किराया, आपका और परिवार का, हर चार साल के खंड में दो बार कर-मुक्त है, सिर्फ़ "
        "पुरानी व्यवस्था में। टिकट और बोर्डिंग पास रखें और सबूतों के साथ जमा करें।",
    "Ask HR which benefits your salary structure offers, such as employer NPS, meal cards, LTA or a car lease.":
        "HR से पूछें कि आपके वेतन ढाँचे में कौन से लाभ हैं, जैसे नियोक्ता का NPS, मील कार्ड, LTA या कार लीज़।",
    "Documents checklist": "काग़ज़ों की सूची",
    "PAN and Aadhaar, with PAN linked to Aadhaar": "PAN और आधार, PAN आधार से जुड़ा हुआ",
    "Rent agreement and rent receipts, or bank records of rent paid; landlord’s PAN if rent is above ₹1 lakh a year (old regime, if you claim HRA)":
        "किराये का अनुबंध और किराये की रसीदें, या भरे किराये का बैंक रिकॉर्ड; किराया साल में ₹1 लाख से ऊपर हो तो मकान-मालिक का PAN "
        "(पुरानी व्यवस्था, अगर HRA माँगते हैं)",
    "80C payments: PF, PPF, ELSS, life insurance premium, tuition fees, tax-saver FD (old regime)":
        "80C के भुगतान: PF, PPF, ELSS, जीवन बीमा प्रीमियम, ट्यूशन फ़ीस, टैक्स-सेवर FD (पुरानी व्यवस्था)",
    "Health insurance premium receipts for you, your family and parents (80D, old regime)":
        "आपके, परिवार के और माता-पिता के स्वास्थ्य बीमा प्रीमियम की रसीदें (80D, पुरानी व्यवस्था)",
    "Home loan interest certificate from the lender (old regime)": "ऋणदाता से गृह ऋण ब्याज का प्रमाणपत्र (पुरानी व्यवस्था)",
    "NPS contribution statement for your own extra ₹50,000 (old regime)": "अपने अतिरिक्त ₹50,000 के लिए NPS योगदान का विवरण (पुरानी व्यवस्था)",
    "LTA: tickets, boarding passes or fare invoices for the trip": "LTA: यात्रा के टिकट, बोर्डिंग पास या किराये के बिल",
    "If you joined mid-year: salary and TDS details from your previous employer": "साल के बीच में जुड़े हों तो: पिछले नियोक्ता से वेतन और TDS का ब्योरा",
    "Donation receipts and education loan interest certificate, if you claim them (old regime)":
        "दान की रसीदें और शिक्षा ऋण के ब्याज का प्रमाणपत्र, अगर इन्हें माँगते हैं (पुरानी व्यवस्था)",
    "Key dates": "ज़रूरी तारीख़ें", "Date": "तारीख़", "What": "क्या",
    "Free tools to check your own numbers": "अपने आँकड़े जाँचने के मुफ़्त टूल",
    "HRA calculator": "HRA कैलकुलेटर", "In-hand salary calculator": "हाथ में आने वाला वेतन कैलकुलेटर",
    "Form 130 (Form 16) reader": "Form 130 (Form 16) रीडर",
    "Press Print, then choose Save as PDF or print on A4. Check the dates and wording first.":
        "Print दबाएँ, फिर Save as PDF चुनें या A4 पर छापें। पहले तारीख़ें और शब्द जाँच लें।",
    # the tax calendar dates the briefing lists (tools/pro_tools.py deadline_data)
    "First advance tax instalment, 15%": "अग्रिम कर की पहली किस्त, 15%",
    "Return for 2025-26 (ITR-1 and ITR-2) was due": "2025-26 का रिटर्न (ITR-1 और ITR-2) देय था",
    "Second advance tax instalment, 45% in all": "अग्रिम कर की दूसरी किस्त, कुल 45%",
    "Third advance tax instalment, 75% in all": "अग्रिम कर की तीसरी किस्त, कुल 75%",
    "Last day to declare foreign assets under FAST-DS 2026": "FAST-DS 2026 के तहत विदेशी संपत्ति घोषित करने का आख़िरी दिन",
    "Last advance tax instalment, 100%": "अग्रिम कर की आख़िरी किस्त, 100%",
    "Last day to invest for 80C, 80D, NPS and the other deductions": "80C, 80D, NPS और दूसरी कटौतियों के लिए निवेश का आख़िरी दिन",
    "First advance tax instalment for 2027-28, 15%": "2027-28 के लिए अग्रिम कर की पहली किस्त, 15%",
    "File your return for tax year 2026-27 (salary, investments, no business)": "कर वर्ष 2026-27 का रिटर्न भरें (वेतन, निवेश, कारोबार नहीं)",
    "Second advance tax instalment for 2027-28, 45% in all": "2027-28 के लिए अग्रिम कर की दूसरी किस्त, कुल 45%",
    "Third advance tax instalment for 2027-28, 75% in all": "2027-28 के लिए अग्रिम कर की तीसरी किस्त, कुल 75%",
}

P = [
    # Copy result: the text, then the year and the link (static/tools.js)
    (r"^Worked on tax year (\d{4}-\d{2})\. (\S+)$", "कर वर्ष $1 के हिसाब से। $2"),
    (r"^(.+): your income tax briefing$", "$1: आपकी आयकर जानकारी पुस्तिका"),
    (r"^Tax year 2026-27 \(1 April 2026 to 31 March 2027, returns filed in 2027\)\. Questions: (.+)\.$",
     "कर वर्ष 2026-27 (1 अप्रैल 2026 से 31 मार्च 2027, रिटर्न 2027 में भरे जाते हैं)। सवाल: $1।"),
    (r"^Tax year 2026-27 \(1 April 2026 to 31 March 2027, returns filed in 2027\)\.$",
     "कर वर्ष 2026-27 (1 अप्रैल 2026 से 31 मार्च 2027, रिटर्न 2027 में भरे जाते हैं)।"),
    (r"^<b>" + D + r"</b>$", "<b>$1</b>"),
    (r"^<b>The short version\.</b> You can have your tax worked out in the <b>new regime</b> or the <b>old regime</b>\. If you tell payroll nothing, you are in the new regime\. Tell payroll your choice and your declarations by "
     + _WHEN + r", and hand in proofs by " + _WHEN + r"\. Miss the proofs and payroll cuts more tax from the last salaries of the year\.$",
     "<b>छोटे में।</b> आपका कर <b>नई व्यवस्था</b> में या <b>पुरानी व्यवस्था</b> में निकाला जा सकता है। पेरोल को कुछ न बताएँ तो आप नई "
     "व्यवस्था में हैं। अपना चुनाव और घोषणाएँ $1 तक पेरोल को बताएँ, और सबूत $2 तक जमा करें। सबूत छूटे तो पेरोल साल के आख़िरी "
     "वेतन से ज़्यादा कर काटता है।"),
    (r"^Rule of thumb: if your claims are well below the last column, the new regime costs you less\. Work out your own numbers with the "
     + LNK + r"old vs new regime calculator(</a>)\.$",
     "मोटा नियम: आपके दावे आख़िरी कॉलम से काफ़ी कम हों तो नई व्यवस्था सस्ती पड़ती है। अपने आँकड़े $1पुरानी बनाम नई व्यवस्था कैलकुलेटर$2 से निकालें।"),
    (r"^<b>Choose your regime, by " + _WHEN + r"\.</b> Tell payroll through the employee portal\. You can change your mind for the next year\.$",
     "<b>$1 तक अपनी व्यवस्था चुनें।</b> कर्मचारी पोर्टल से पेरोल को बताएँ। अगले साल के लिए आप अपना फ़ैसला बदल सकते हैं।"),
    (r"^<b>Hand in proofs by " + _WHEN + r"\.</b> Without proof, a claim is dropped and the tax is recovered from the last salaries\.$",
     "<b>सबूत $1 तक जमा करें।</b> सबूत के बिना दावा हटा दिया जाता है और कर आख़िरी वेतन से वसूला जाता है।"),
    (r"^<b>Employer NPS\.</b> What your employer pays into your NPS comes off your taxable income up to 14% of basic pay and DA in the new regime, and 10% in the old \(14% for government staff\)\. Decide the amount with payroll early in the year\. The money is locked in until retirement\. "
     + LNK + r"Employer NPS calculator(</a>)\.$",
     "<b>नियोक्ता का NPS।</b> नियोक्ता आपके NPS में जो डालता है, वह नई व्यवस्था में मूल वेतन और DA के 14% तक, और पुरानी में 10% तक "
     "(सरकारी कर्मचारियों के लिए 14%) आपकी कर योग्य आय से घटता है। रकम साल की शुरुआत में पेरोल के साथ तय करें। पैसा रिटायरमेंट तक बंद "
     "रहता है। $1नियोक्ता NPS कैलकुलेटर$2।"),
    (r"^<b>Car lease through salary\.</b> You are taxed on a fixed perquisite value set by the rules, not on the lease rental\. Ask payroll how it is shown on your payslip\. "
     + LNK + r"Company car perquisite calculator(</a>)\.$",
     "<b>वेतन से कार लीज़।</b> आप पर कर नियमों में तय अनुलाभ (perquisite) मूल्य पर लगता है, लीज़ किराये पर नहीं। पेरोल से पूछें कि यह "
     "आपकी वेतन पर्ची पर कैसे दिखता है। $1कंपनी कार अनुलाभ कैलकुलेटर$2।"),
    (r"^<b>What (.+) offers</b>$", "<b>$1 क्या देती है</b>"),
    (r"^Choose your regime and make your declarations \(set by (.+)\)$", "अपनी व्यवस्था चुनें और घोषणाएँ करें ($1 की तय तारीख़)"),
    (r"^Last day to submit proofs to payroll \(set by (.+)\)$", "पेरोल को सबूत जमा करने का आख़िरी दिन ($1 की तय तारीख़)"),
    (r"^Government dates are from the " + LNK + r"TaxBachat tax calendar(</a>), which is updated when dates change\.$",
     "सरकारी तारीख़ें $1TaxBachat कर कैलेंडर$2 से हैं, जो तारीख़ें बदलने पर अपडेट होता है।"),
    (r"^Information, not advice\. This briefing explains the rules for tax year 2026-27 in general terms\. Your tax depends on your own income and the proofs you give, so check with HR, the Income Tax Department or a chartered accountant before you decide\. The examples are illustrations, not a figure for any one person\. Made with the free tools at (\S+)\. No employee data was used\.$",
     "यह जानकारी है, सलाह नहीं। यह पुस्तिका कर वर्ष 2026-27 के नियम आम तौर पर समझाती है। आपका कर आपकी अपनी आय और आपके दिए सबूतों पर "
     "निर्भर है, इसलिए फ़ैसले से पहले HR, आयकर विभाग या चार्टर्ड अकाउंटेंट से जाँच लें। उदाहरण सिर्फ़ उदाहरण हैं, किसी एक व्यक्ति का आँकड़ा "
     "नहीं। https://$1 के मुफ़्त टूल से बनाई गई। किसी कर्मचारी का ब्योरा इस्तेमाल नहीं हुआ।"),
    (r"^Your briefing is ready: (.+)$", "आपकी पुस्तिका तैयार है: $1"),
    (r"^Employee tax briefing for (.+), tax year 2026-27\.$", "$1 के लिए कर्मचारी कर पुस्तिका, कर वर्ष 2026-27।"),
]

# Keys another Hindi page already translates: its wording is kept.
for _k in ("New regime tax",):
    E.pop(_k, None)
