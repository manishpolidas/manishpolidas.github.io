"""Hindi page hi/special-allowances-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator
writes. Sources of the English: tools/special_allowances.py (the form), static/t/sallow.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="विशेष भत्ते: कितना कर-मुक्त",
    title=f"विशेष भत्ते: कितना कर-मुक्त है, {Y} | {C.SITE_NAME}",
    desc="दूर-दराज़, फ़ील्ड एरिया, ऊँचाई, द्वीप, सियाचिन, रनिंग, भूमिगत, हेल्पर और रिसर्च भत्ते: कितना कर-मुक्त है और इससे कितना कर बचता है।",
    blurb="दूर-दराज़, फ़ील्ड एरिया, ऊँचाई, द्वीप, सियाचिन, रनिंग, भूमिगत, हेल्पर और रिसर्च भत्ते: कर-मुक्त हिस्सा और बचा कर।",
    h1="विशेष भत्ते: कितना कर-मुक्त है",
    lede="अपनी सैलरी स्लिप का हर भत्ता चुनें और लिखें कि महीने में कितना मिलता है। आप देखेंगे कि आयकर नियम, 2026 के नियम 280 के तहत "
         "कितना कर-मुक्त है, कितने पर कर लगता है, और इससे आपके कर पर क्या असर होता है। ये छूटें सिर्फ़ पुरानी व्यवस्था में हैं।",
    small="मान लिया गया है कि हर भत्ता आपके डाले हर महीने एक जैसा है और आपकी तैनाती उसी जगह है जिसका नाम श्रेणी में है। नियम 280 की "
          "जगहों की सूचियाँ लंबी हैं: अपनी जगह वहाँ की तालिका में जाँचें। " + SHORT,
    secs=[("यह कैसे निकलता है", [
        "नियम 280 में भत्ता ढूँढें: आयकर नियम, 2026 का नियम 280(2) हर भत्ता, उसकी जगहें और कर-मुक्त अधिकतम रकम बताता है। आपकी स्लिप पर नाम अलग "
        "हो सकता है: नियम “चाहे जिस नाम से” दिए भत्ते पर लागू है।",
        "सीमा हर महीने लगती है: तय सीमा (₹7,000, ₹13,500, ₹42,500 वग़ैरह) की तुलना हर महीने मिली रकम से होती है। द्वीप ड्यूटी और भूमिगत भत्ते "
        "की सीमा महीने के मूल वेतन का एक हिस्सा है। रनिंग भत्ता मिली रकम का 70%, महीने में ₹25,000 तक।",
        "हेल्पर और रिसर्च भत्ते: सिर्फ़ उतने तक कर-मुक्त जितना आप हेल्पर पर या शैक्षिक और शोध काम पर असल में ख़र्च करें, और भत्ते से ज़्यादा कभी नहीं।",
        "बाक़ी वेतन है: सीमा से ऊपर की रकम बाक़ी वेतन के साथ कर योग्य है।",
        "सिर्फ़ पुरानी व्यवस्था: नियम 280(3): नई व्यवस्था में सिर्फ़ नियम 280(1)(a) से (d) के यात्रा, तबादला, दैनिक और वाहन भत्ते और विकलांग "
        "कर्मचारियों का परिवहन भत्ता कर-मुक्त रहते हैं। यहाँ का कोई भत्ता नहीं।"]),
          ("2026-27 की सीमाएँ", [
        "दूर-दराज़ इलाक़ा (विशेष प्रतिपूरक भत्ता): कठिन जगह I: ₹7,000 महीना; कठिन जगह II: ₹4,500 महीना; कठिन जगह III: ₹1,500 महीना।",
        "प्रतिपूरक फ़ील्ड एरिया भत्ता: ₹13,500 महीना; संशोधित फ़ील्ड एरिया भत्ता: ₹8,000 महीना।",
        "परिवहन कर्मचारियों का रनिंग भत्ता (जिन्हें दैनिक भत्ता नहीं मिलता): 70%, ₹25,000 महीने तक।",
        "सशस्त्र बल: काउंटर-इंसर्जेंसी भत्ता ₹22,000; ऊँचाई भत्ता ₹4,500, ₹7,000 या ₹30,000; अत्यधिक सक्रिय फ़ील्ड एरिया भत्ता ₹22,000; "
        "द्वीप (ड्यूटी) भत्ता मूल वेतन का 10%, 16% या 20%; सियाचिन भत्ता ₹42,500 महीना।",
        "खदानों में भूमिगत भत्ता: मूल वेतन का 15%।",
        "हेल्पर भत्ता (नियम 280(1)(e)) और शैक्षिक, शोध और प्रशिक्षण भत्ता (नियम 280(1)(f)): जितना असल में ख़र्च करें।"]),
          ("ध्यान रखने वाले नियम", [
        "दूर-दराज़ या फ़ील्ड एरिया, दोनों नहीं: दूर-दराज़ की सीमाएँ (क्रम 1 से 3) तभी लगती हैं जब आप फ़ील्ड एरिया, संशोधित फ़ील्ड एरिया या "
        "काउंटर-इंसर्जेंसी की छूट (क्रम 4, 5 या 9) न लें। दोनों डालें तो कैलकुलेटर ज़्यादा फ़ायदे वाला रखता है।",
        "रनिंग भत्ता: सिर्फ़ परिवहन व्यवस्था के उन कर्मचारियों के लिए जिन्हें यात्राओं का दैनिक भत्ता नहीं मिलता।",
        "सिर्फ़ वहाँ तैनाती के महीने गिने जाते हैं। जगह बदली हो तो हर तैनाती की अलग पंक्ति बनाएँ।",
        "नियोक्ता ने नई व्यवस्था लगाई हो और पुरानी सस्ती पड़े, तो रिटर्न में पुरानी व्यवस्था चुनें; ज़्यादा कटा कर रिफ़ंड में लौटता है।",
        "स्लिप पर “special allowance” लिखा होने से वह कर-मुक्त नहीं होता। आम विशेष भत्ता वेतन है; सिर्फ़ नियम 280 में नाम वाले भत्ते, उसी काम "
        "और जगह के लिए, सीमा तक कर-मुक्त हैं।"])])

# The allowances of tools/special_allowances.py: the name (before the colon in the option, the label the result uses)
# and the limit after it.
_T = [
    ("Remote area band I", "दूर-दराज़ इलाक़ा श्रेणी I", "₹7,000 a month (Sl. No. 1)", "₹7,000 महीना (क्रम सं. 1)"),
    ("Remote area band II", "दूर-दराज़ इलाक़ा श्रेणी II", "₹4,500 a month (Sl. No. 2)", "₹4,500 महीना (क्रम सं. 2)"),
    ("Remote area band III", "दूर-दराज़ इलाक़ा श्रेणी III", "₹1,500 a month (Sl. No. 3)", "₹1,500 महीना (क्रम सं. 3)"),
    ("Compensatory field area", "प्रतिपूरक फ़ील्ड एरिया", "₹13,500 a month (Sl. No. 4)", "₹13,500 महीना (क्रम सं. 4)"),
    ("Compensatory modified field area", "प्रतिपूरक संशोधित फ़ील्ड एरिया", "₹8,000 a month (Sl. No. 5)", "₹8,000 महीना (क्रम सं. 5)"),
    ("Counter-insurgency", "काउंटर-इंसर्जेंसी", "₹22,000 a month (Sl. No. 9)", "₹22,000 महीना (क्रम सं. 9)"),
    ("Highly active field area", "अत्यधिक सक्रिय फ़ील्ड एरिया", "₹22,000 a month (Sl. No. 13)", "₹22,000 महीना (क्रम सं. 13)"),
    ("High altitude, 9,000 to 15,000 feet (or lower, uncongenial climate)", "ऊँचाई, 9,000 से 15,000 फ़ीट (या कम, प्रतिकूल मौसम)",
     "₹4,500 a month (Sl. No. 11(a))", "₹4,500 महीना (क्रम सं. 11(a))"),
    ("High altitude, above 15,000 feet", "ऊँचाई, 15,000 फ़ीट से ऊपर", "₹7,000 a month (Sl. No. 11(b))", "₹7,000 महीना (क्रम सं. 11(b))"),
    ("High altitude, anywhere in J&K, Ladakh, Sikkim or Uttarakhand", "ऊँचाई, जम्मू-कश्मीर, लद्दाख, सिक्किम या उत्तराखंड में कहीं भी",
     "₹30,000 a month (Sl. No. 11(c))", "₹30,000 महीना (क्रम सं. 11(c))"),
    ("Island duty, around Port Blair, Kavaratti and Agatti", "द्वीप ड्यूटी, पोर्ट ब्लेयर, कवरत्ती और अगत्ती के आसपास",
     "10% of basic pay (Sl. No. 14(a))", "मूल वेतन का 10% (क्रम सं. 14(a))"),
    ("Island duty, difficult areas", "द्वीप ड्यूटी, कठिन इलाक़े", "16% of basic pay (Sl. No. 14(b))", "मूल वेतन का 16% (क्रम सं. 14(b))"),
    ("Island duty, more difficult areas", "द्वीप ड्यूटी, ज़्यादा कठिन इलाक़े", "20% of basic pay (Sl. No. 14(c))", "मूल वेतन का 20% (क्रम सं. 14(c))"),
    ("Siachen", "सियाचिन", "₹42,500 a month (Sl. No. 15)", "₹42,500 महीना (क्रम सं. 15)"),
    ("Running allowance, transport staff", "रनिंग भत्ता, परिवहन कर्मचारी", "70%, up to ₹25,000 a month (Sl. No. 6)", "70%, ₹25,000 महीने तक (क्रम सं. 6)"),
    ("Underground allowance, miners", "भूमिगत भत्ता, खनिक", "15% of basic pay (Sl. No. 12)", "मूल वेतन का 15% (क्रम सं. 12)"),
    ("Helper allowance", "हेल्पर भत्ता", "what you spend on the helper (rule 280(1)(e))", "हेल्पर पर जितना ख़र्च करें (नियम 280(1)(e))"),
    ("Academic and research allowance", "शैक्षिक और शोध भत्ता", "what you spend (rule 280(1)(f))", "जितना ख़र्च करें (नियम 280(1)(f))"),
]

W = {en.lower(): hi for en, hi, _, _ in _T}
W.update({"field-area": "फ़ील्ड एरिया", "remote-area": "दूर-दराज़"})

E = {
    # special-allowances-calculator: the form (tools/special_allowances.py)
    "Regime you use for tax year 2026-27": "कर वर्ष 2026-27 के लिए आपकी व्यवस्था",
    "In the new regime none of these allowances is tax-free (rule 280(3))": "नई व्यवस्था में इनमें से कोई भत्ता कर-मुक्त नहीं (नियम 280(3))",
    "Each allowance": "हर भत्ता",
    "One row for each allowance, or for each posting if the place changed during the year.": "हर भत्ते की एक पंक्ति, या साल में जगह बदली हो तो हर तैनाती की एक।",
    "Which allowance": "कौन-सा भत्ता",
    "Find the name on your payslip; the place decides the band": "अपनी सैलरी स्लिप पर नाम देखें; श्रेणी जगह से तय होती है",
    "Amount a month": "महीने की रकम", "What you get each month": "हर महीने जितना मिलता है",
    "Months you got it this year; blank is 12": "इस साल कितने महीने मिला; ख़ाली हो तो 12",
    "I also get a daily allowance for these journeys": "मुझे इन यात्राओं का दैनिक भत्ता भी मिलता है",
    "Then none of the running allowance is tax-free": "तब रनिंग भत्ते का कोई हिस्सा कर-मुक्त नहीं",
    "What you spent on it this year": "इस साल इस पर आपने कितना ख़र्च किया",
    "On the helper, or on books, journals, courses and research, with bills": "हेल्पर पर, या किताबों, पत्रिकाओं, कोर्स और शोध पर, बिलों के साथ",
    "Add another allowance": "एक और भत्ता जोड़ें", "Basic pay a month": "महीने का मूल वेतन",
    "Needed for island duty (10% to 20%) and underground (15%)": "द्वीप ड्यूटी (10% से 20%) और भूमिगत (15%) के लिए ज़रूरी",
    "Including these allowances; to work out the tax. Blank to skip": "इन भत्तों समेत; कर निकालने के लिए। छोड़ना हो तो ख़ाली रखें",
    "80C, 80D, NPS (now sections 123 to 126), HRA, home-loan interest and the like": "80C, 80D, NPS (अब धारा 123 से 126), HRA, होम लोन का ब्याज वग़ैरह",
    "Decode the rest of your payslip": "अपनी बाक़ी सैलरी स्लिप समझें",
    "House rent allowance: what is exempt": "मकान किराया भत्ता: कितना छूट में",
    "Allowance": "भत्ता",
    # the result (static/t/sallow.js)
    "An allowance can’t be negative.": "भत्ता ऋणात्मक नहीं हो सकता।",
    "Pick an allowance and type what you get a month.": "एक भत्ता चुनें और लिखें कि महीने में कितना मिलता है।",
    "Nothing: you also get a daily allowance for the journeys": "कुछ नहीं: आपको यात्राओं का दैनिक भत्ता भी मिलता है",
    "Not claimed: rule 280 allows remote-area or field-area, not both": "दावा नहीं: नियम 280 दूर-दराज़ या फ़ील्ड एरिया में से एक देता है, दोनों नहीं",
    "Your gross salary is less than these allowances. Gross salary includes them: check the figures.": "आपका कुल वेतन इन भत्तों से कम है। कुल वेतन में ये शामिल होते हैं: आँकड़े जाँचें।",
    "Remote area or field area, not both.": "दूर-दराज़ या फ़ील्ड एरिया, दोनों नहीं।",
    "Running allowance with a daily allowance.": "दैनिक भत्ते के साथ रनिंग भत्ता।",
    "Sl. No. 6 covers only staff who get no daily allowance for the journeys, so all of it is taxed.": "क्रम सं. 6 सिर्फ़ उन कर्मचारियों के लिए है जिन्हें यात्राओं का दैनिक भत्ता नहीं मिलता, इसलिए पूरे पर कर लगता है।",
    "Enter what you spent.": "आपने कितना ख़र्च किया, वह डालें।",
    "A helper or research allowance is tax-free only to the extent you spend it on that purpose; with nothing spent, all of it is taxed.": "हेल्पर या शोध भत्ता सिर्फ़ उतना कर-मुक्त है जितना आप उसी काम पर ख़र्च करें; कुछ ख़र्च न हो तो पूरे पर कर लगता है।",
    "New regime.": "नई व्यवस्था।",
    "You can choose the old regime in your return, filed by the due date, even if your employer used the new one.": "नियोक्ता ने नई व्यवस्था लगाई हो तब भी, समय पर भरे रिटर्न में आप पुरानी व्यवस्था चुन सकते हैं।",
    "New regime": "नई व्यवस्था", "Rule 280(3): none of these allowances is tax-free": "नियम 280(3): इनमें से कोई भत्ता कर-मुक्त नहीं",
    "Taxed as salary": "वेतन के रूप में कर योग्य", "Old regime tax without the exemption": "छूट के बिना पुरानी व्यवस्था का कर",
    "Old regime tax with it": "इसके साथ पुरानी व्यवस्था का कर", "New regime tax": "नई व्यवस्था का कर",
    "Allowances taxed in full": "भत्तों पर पूरा कर", "Tax-free": "कर-मुक्त", "Added up": "जोड़कर",
    "Received": "मिला", "Tax-free (old)": "कर-मुक्त (पुरानी)", "Taxed": "कर योग्य", "Total": "कुल",
    "Allowances received": "मिले भत्ते", "Tax saved in the old regime": "पुरानी व्यवस्था में बचा कर",
    "Limits from rule 280(2) of the Income-tax Rules, 2026 and its Table, and rule 280(1)(e) and (f) for helper and research allowances. The place lists are long: check your posting in the rule.":
        "सीमाएँ आयकर नियम, 2026 के नियम 280(2) और उसकी तालिका से, और हेल्पर और शोध भत्तों के लिए नियम 280(1)(e) और (f) से। जगहों की सूचियाँ लंबी हैं: अपनी तैनाती नियम में जाँचें।",
    "Only the months you were posted there count. Anything above the limit is taxed with your salary.": "सिर्फ़ वहाँ तैनाती के महीने गिने जाते हैं। सीमा से ऊपर की रकम पर वेतन के साथ कर लगता है।",
    "Old regime only.": "सिर्फ़ पुरानी व्यवस्था।", "All of it is tax-free.": "पूरा कर-मुक्त है।",
    "Allowance,Rule 280,Received,Tax-free (old regime),Taxed": "भत्ता,नियम 280,मिला,कर-मुक्त (पुरानी व्यवस्था),कर योग्य",
    "Table (scrollable)": "तालिका (स्क्रॉल करें)",
    "Not understood: type a number like 12,00,000 or 12 lakh. Minus signs are not accepted here.": "समझ नहीं आया: 12,00,000 या 12 lakh जैसी संख्या लिखें। यहाँ ऋण चिह्न (minus) नहीं चलता।",
    "Not understood: type a number like 12,00,000 or 12 lakh.": "समझ नहीं आया: 12,00,000 या 12 lakh जैसी संख्या लिखें।",
}
for _en, _hi, _en2, _hi2 in _T:
    E[_en] = _hi
    E[f"{_en}: {_en2}"] = f"{_hi}: {_hi2}"

P = [
    (r"^Sl\. No\. (\d+(?:\([a-c]\))?)$", "क्रम सं. $1"),
    (r"^rule 280\(1\)\(([ef])\)$", "नियम 280(1)($1)"),
    (r"^(\d+)\. (.+?) \((Sl\. No\. \d+(?:\([a-c]\))?|rule 280\(1\)\([ef]\))\)$", "$1. $2 ($3)"),
    (r"^Months for (?!the )(.+) should be from 1 to 12\.$", "$1 के महीने 1 से 12 के बीच होने चाहिए।"),
    (r"^Enter your basic pay a month: the (.+) limit is (\d+)% of it\.$", "अपना महीने का मूल वेतन डालें: $1 की सीमा उसका $2% है।"),
    (r"^Least of the allowance " + A + r" and what you spent " + A + r"$", "भत्ता $1 और आपका ख़र्च $2, इनमें कम"),
    (r"^(\d+)% of basic pay " + A + r" = " + A + r" a month(, for 12 months|, for [\d.]+ months)$", "मूल वेतन $2 का $1% = $3 महीना$4"),
    (r"^(\d+)% of " + A + r", up to " + A + r" a month(, for 12 months|, for [\d.]+ months)$", "$2 का $1%, $3 महीने तक$4"),
    (r"^Up to " + A + r" a month(, for 12 months|, for [\d.]+ months)$", "$1 महीने तक$2"),
    (r"^, for ([\d.]+) months?$", ", $1 महीनों के लिए"),
    (r"^Tax-free in the new regime: <em>" + A + r"</em>$", "नई व्यवस्था में कर-मुक्त: <em>$1</em>"),
    (r"^Tax-free in the new regime: " + A + r"$", "नई व्यवस्था में कर-मुक्त: $1"),
    (r"^Tax-free: <em>" + A + r"</em> a year$", "कर-मुक्त: साल में <em>$1</em>"),
    (r"^Tax-free: " + A + r" a year$", "कर-मुक्त: साल में $1"),
    (r"^Rule 280\(3\) taxes all " + A + r" of these allowances in the new regime\. In the old regime " + A + r" would be tax-free\.(.*)$",
     "नियम 280(3) नई व्यवस्था में इन भत्तों के पूरे $1 पर कर लगाता है। पुरानी व्यवस्था में $2 कर-मुक्त होते। $3"),
    (r"^" + A + r" of your " + A + r" is taxed as salary\. Old regime only\.(.*)$", "आपके $2 में से $1 पर वेतन की तरह कर लगता है। सिर्फ़ पुरानी व्यवस्था। $3"),
    (r"^All of it is tax-free\. Old regime only\.(.*)$", "पूरा कर-मुक्त है। सिर्फ़ पुरानी व्यवस्था। $1"),
    (r"^It cuts your old-regime tax by " + A + r"\. (Old regime with it: .+)$", "इससे पुरानी व्यवस्था में आपका कर $1 घटता है। $2"),
    (r"^Old regime with it: " + A + r"; new regime: " + A + r"\. The (old|new) regime is cheaper by " + A + r"\.$",
     "इसके साथ पुरानी व्यवस्था: $1; नई व्यवस्था: $2। $3 व्यवस्था $4 सस्ती है।"),
    (r"^Old regime with it: " + A + r"; new regime: " + A + r"\. The (old|new) regime is cheaper\.$",
     "इसके साथ पुरानी व्यवस्था: $1; नई व्यवस्था: $2। $3 व्यवस्था सस्ती है।"),
    (r"^Add your gross salary to see the tax it saves\.$", "इससे कितना कर बचता है, यह देखने के लिए अपना कुल वेतन डालें।"),
    (r"^ ?Rule 280 lets the remote-area limits \(Sl\. Nos\. 1 to 3\) apply only when the field area, modified field area or counter-insurgency exemption \(Sl\. Nos\. 4, 5 or 9\) is not claimed, so the (remote-area|field-area) one, which gives more, is kept\. If they were for different postings in different months, ask your pay office or a CA\.$",
     " नियम 280 दूर-दराज़ की सीमाएँ (क्रम सं. 1 से 3) तभी लागू करता है जब फ़ील्ड एरिया, संशोधित फ़ील्ड एरिया या काउंटर-इंसर्जेंसी की छूट (क्रम सं. 4, 5 या 9) न ली गई हो, इसलिए $1 वाली, जो ज़्यादा देती है, रखी गई है। अगर ये अलग-अलग महीनों की अलग तैनातियों के थे, तो अपने वेतन कार्यालय या किसी CA से पूछें।"),
    (r"^Allowances " + A + r" minus the tax-free part$", "भत्ते $1 घटा कर-मुक्त हिस्सा"),
    (r"^In the new regime none of my special allowances is tax-free; in the old regime " + A + r" would be\.$",
     "नई व्यवस्था में मेरा कोई विशेष भत्ता कर-मुक्त नहीं; पुरानी व्यवस्था में $1 होता।"),
    (r"^Tax-free special allowances for 2026-27: " + A + r" a year\.$", "2026-27 के लिए कर-मुक्त विशेष भत्ते: साल में $1।"),
]
