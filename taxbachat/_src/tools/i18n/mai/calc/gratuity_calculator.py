"""Maithili page mai/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.mai.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "अहाँक नियोक्ता TDS अलग तरहेँ काटि सकैत छथि।"

PAGE = dict(
    name="ग्रेच्युटी कैलकुलेटर",
    title=f"ग्रेच्युटी कैलकुलेटर मैथिलीमे, {Y} | {C.SITE_NAME}",
    desc="नोकरी शुरू करबाक तारीख, अंतिम कार्य-दिवस आ दरमाहा भरू: अहाँक ग्रेच्युटी कतेक बनैत अछि, ओहिमेसँ कतेक कर-मुक्त अछि आ बाँकी पर कतेक कर लागत।",
    blurb="नोकरी छोड़ला पर भेटय बला ग्रेच्युटी, ओकर कर-मुक्त भाग आ बाँकी पर कर।",
    h1="ग्रेच्युटी कैलकुलेटर",
    lede="नोकरी शुरू करबाक तारीख, अंतिम कार्य-दिवस आ दरमाहा भरू, आ देखू जे अहाँक ग्रेच्युटी कतेक होबाक चाही, अहाँ एकर हकदार भेलहुँ वा नहि, एहिमेसँ कतेक कर-मुक्त अछि आ बाँकी पर कतेक कर लागत।",
    small=f"कर {Y} क अछि, आ ग्रेच्युटीक करयोग्य भाग अहाँक भरल दरमाहाक ऊपर दरमाहा मानि क' जोड़ल गेल अछि। कर-मुक्त सीमा मूल दरमाहा आ महँगी भत्ता (DA) सँ निकलैत अछि। कानूनी रकम श्रम संहिता (labour codes) क मजदूरीसँ निकलैत अछि, जे बेसी भ' सकैत अछि। " + SHORT,
    secs=[("ग्रेच्युटी कोना निकलैत अछि", [
        "नोकरी शुरू करबाक तारीखसँ अंतिम कार्य-दिवस धरिक सेवा गनू। छह माससँ बेसीक अधूरा साल पूरा साल गनल जाइत अछि; छह मास वा कम छोड़ि देल जाइत अछि।",
        "अंतिम मासक मजदूरी: मूल दरमाहा आ महँगी भत्ता (DA)। श्रम संहितामे, जँ बाँकी भत्ता (HRA, विशेष भत्ता आदि) कुल दरमाहाक आधासँ बेसी हो, तँ बेसी भाग मजदूरीमे वापस जोड़ल जाइत अछि, जाहिसँ मजदूरी कुल दरमाहाक 50% सँ कम नहि हो।",
        "सूत्र: प्रत्येक साल लेल 15 दिनक मजदूरी, माने मासक मजदूरी × 15 ÷ 26 × सेवाक साल। मासमे 26 कार्य-दिवस मानल जाइत अछि।",
        "कानूनी अधिकतम सीमा ₹20 लाख अछि। नियोक्ता अपन मर्जीसँ बेसी द' सकैत छथि, मुदा पूरा करियरमे ₹20 लाखसँ ऊपर कोनो कर-छूट नहि।"]),
          ("के हकदार छथि", [
        "बेसीतर लोकक लेल लगातार पाँच सालक सेवा, जखन अहाँ इस्तीफा दी, सेवानिवृत्त होइ वा नोकरीसँ निकालल जाइ।",
        "तय अवधि (fixed-term) क कर्मचारी एक सालक बाद हकदार छथि: सामाजिक सुरक्षा संहिता, 2020 (21 नवम्बर 2025 सँ लागू) हुनका कयल सेवाक अनुपातमे ग्रेच्युटी दैत अछि।",
        "मृत्यु वा अपंगता पर कोनो न्यूनतम सेवा नहि: ग्रेच्युटी अहाँकेँ वा अहाँक नामित व्यक्ति (nominee) केँ भेटैत अछि।",
        "गंभीर दुराचारक लेल बर्खास्तगी पर ग्रेच्युटी घटाओल वा रोकल जा सकैत अछि। ई कानूनी प्रश्न अछि; कोनो वकीलसँ पूछू।"]),
          ("कर कोना लगैत अछि", [
        "सरकारी कर्मचारी: पूरा ग्रेच्युटी कर-मुक्त।",
        "ग्रेच्युटी कानूनक दायरामे आबय बला निजी नियोक्ता: एहि तीनूमे सबसँ कम कर-मुक्त अछि: ₹20 लाख (पूरा करियरमे), 15 ÷ 26 × अंतिम मासक मूल दरमाहा आ DA × साल, आ जे अहाँकेँ भेटल।",
        "दायरासँ बाहरक निजी नियोक्ता: ₹20 लाख, पछिला 10 मासक औसत मूल दरमाहा आ DA क आधा × पूरा कयल साल, आ जे भेटल, एहिमे सबसँ कम।",
        "कर-मुक्त भाग आयकर अधिनियम, 2025 क धारा 19 (पुरान धारा 10(10)) मे दुनू व्यवस्थामे दरमाहासँ घटैत अछि। बाँकी अहाँक स्लैब दर पर दरमाहा जकाँ करयोग्य अछि। नोकरीक दौरान भेटल ग्रेच्युटी पूरा करयोग्य अछि।"])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "अहाँक नोकरी",
    "Who is your employer": "अहाँक नियोक्ता के छथि",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "दोकान, कारखाना, खदान, बगान, बंदरगाह, रेलवे आ 10 वा बेसी कर्मचारी बला बेसीतर प्रतिष्ठान एकर दायरामे अछि। पक्का नहि हो तँ पहिल विकल्प चुनू।",
    "A private employer covered by the gratuity law": "ग्रेच्युटी कानूनक दायरामे आबय बला निजी नियोक्ता",
    "A private employer not covered by it": "एहि कानूनक दायरासँ बाहरक निजी नियोक्ता",
    "Government (central, state or local body)": "सरकारी (केंद्र, राज्य वा स्थानीय निकाय)",
    "How your service ends": "अहाँक सेवा कोना समाप्त होइत अछि",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "जँ अहाँ एखन नोकरीमे छी, तँ मात्र भेटल ग्रेच्युटी भरबाक अछि, “अहाँकेँ असलमे कतेक भेटल” क नीचाँ।",
    "Resignation, retirement or termination": "इस्तीफा, सेवानिवृत्ति वा नोकरीसँ निकालल जायब",
    "A fixed-term contract ends": "तय अवधि (fixed-term) क अनुबंध समाप्त होयब",
    "Death or disablement": "मृत्यु वा अपंगता",
    "Still working (paid during the job)": "एखन नोकरीमे (नोकरीक दौरान भेटल)",
    "Date you joined": "नोकरी शुरू करबाक तारीख",
    "Your last working day": "अहाँक अंतिम कार्य-दिवस",
    "The gratuity runs to the end of this day": "ग्रेच्युटी एहि दिनक अंत धरि गनल जाइत अछि",
    "Your pay each month": "अहाँक मासक दरमाहा",
    "Per month, in the last month you were paid": "मासक, जाहि अंतिम मासक दरमाहा भेटल",
    "Dearness allowance": "महँगी भत्ता (DA)",
    "Per month, if your pay has it": "मासक, जँ अहाँक दरमाहामे अछि",
    "Total monthly pay, all allowances included": "मासक कुल दरमाहा, सभ भत्ता मिला क'",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "मूल दरमाहा, DA, HRA, विशेष भत्ता, नियोक्ताक PF आ बाँकी सभ, कोनो कटौतीसँ पहिने। नीचाँक 50% नियमक लेल।",
    "Apply the 50% rule of the labour codes": "श्रम संहिता (labour codes) क 50% नियम लागू करू",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "संहितामे ग्रेच्युटी निकालैत काल मूल दरमाहा आ DA अहाँक कुल दरमाहाक कमसँ कम आधा होबाक चाही। मात्र मूल दरमाहा आ DA लेबाक लेल निशान हटाउ।",
    "Average monthly basic and DA of the last 10 months": "पछिला 10 मासक औसत मासिक मूल दरमाहा आ DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "मात्र कानूनक दायरासँ बाहरक नियोक्ता लेल। एहि मासक मूल दरमाहा आ DA लेबाक लेल खाली छोड़ू।",
    "What you actually received, and earlier gratuity": "अहाँकेँ असलमे कतेक भेटल, आ पहिनेक ग्रेच्युटी",
    "Gratuity your employer paid or offered": "नियोक्ताक देल वा प्रस्तावित ग्रेच्युटी",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "एतय निकलल रकम लेबाक लेल खाली छोड़ू। सरकारी कर्मचारी एकरा अवश्य भरथि।",
    "Gratuity already treated as tax-free earlier in your career": "करियरमे पहिने कर-मुक्त मानल जा चुकल ग्रेच्युटी",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "पहिनेक नियोक्ता सभसँ। ₹20 लाखक सीमा पूरा करियर लेल अछि।",
    "Your tax this year": "एहि साल अहाँक कर",
    "Your other salary this year": "एहि साल अहाँक बाँकी दरमाहा",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "एहि कर वर्षमे सभ नियोक्तासँ कुल दरमाहा, मानक कटौतीसँ पहिने, ग्रेच्युटी छोड़ि क'। जाहि मास सभमे अहाँ काज क' चुकल छी ओकर दरमाहा सेहो जोड़ू।",
    "Over 60 or 80 changes the old regime only": "60 वा 80 सँ ऊपरक उमेर मात्र पुरान व्यवस्थाक कर बदलैत अछि",
    "Other income and deductions": "आन आय आ कटौती",
    "Interest, rent after 30%, and so on": "सूद, 30% घटेलाक बाद भाड़ा, आदि",
    "Deductions in the old regime": "पुरान व्यवस्थामे कटौती",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D आ बाँकी; नव व्यवस्थामे ई नहि गनल जाइत अछि",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D आ बाँकी (आब धारा 123 सँ 154); नव व्यवस्थामे ई नहि गनल जाइत अछि",  # R62 section numbers: add-only
    "Work out your full and final settlement": "अपन फुल एंड फाइनल सेटलमेंट (नोकरी छोड़ला पर अंतिम हिसाब) निकालू",
    "Leave encashment calculator": "छुट्टी नगदीकरण (leave encashment) कैलकुलेटर",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "ग्रेच्युटी देखबाक लेल नोकरी शुरू करबाक तारीख आ अंतिम दिन भरू।",
    "Enter the date you joined and your last working day.": "नोकरी शुरू करबाक तारीख आ अंतिम कार्य-दिवस भरू।",
    "Now enter your last working day to see your gratuity.": "आब ग्रेच्युटी देखबाक लेल अपन अंतिम कार्य-दिवस भरू।",
    "Your last working day must be on or after the day you joined.": "अंतिम कार्य-दिवस नोकरी शुरू करबाक दिन वा ओकर बादक होबाक चाही।",
    "Enter your monthly basic pay.": "अपन मासिक मूल दरमाहा भरू।",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "नोकरीक दौरान भेटल ग्रेच्युटी “अहाँकेँ असलमे कतेक भेटल” क नीचाँ भरू।",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "अहाँकेँ भेटल ग्रेच्युटी भरू। सरकारी ग्रेच्युटी अहाँक सेवा नियमसँ तय होइत अछि, तेँ ई पन्ना ओकरा नहि निकालि सकैत अछि।",
    "Gratuity paid": "भेटल ग्रेच्युटी", "Gratuity received": "भेटल ग्रेच्युटी",
    "Tax-free": "कर-मुक्त", "Taxable": "करयोग्य", "Extra tax this year": "एहि सालक अतिरिक्त कर", "You keep": "अहाँक हाथमे",
    "Your service": "अहाँक सेवा", "Years counted": "गनल गेल साल",
    "A part year over six months counts as a full year": "छह माससँ बेसीक अधूरा साल पूरा साल गनल जाइत अछि",
    "Completed years only": "मात्र पूरा कयल साल",
    "Monthly wages": "मासक मजदूरी (wages)", "Average monthly salary": "औसत मासिक दरमाहा",
    "Last 10 months’ basic and DA": "पछिला 10 मासक मूल दरमाहा आ DA",
    "Gratuity by the formula": "सूत्रसँ ग्रेच्युटी",
    "Ceiling": "अधिकतम सीमा", "The legal ceiling is ₹20 lakh": "कानूनी अधिकतम सीमा ₹20 लाख अछि",
    "You have not qualified yet": "अहाँ एखन हकदार नहि भेलहुँ",
    "As above": "ऊपर जकाँ", "The amount you entered": "अहाँक भरल रकम", "As you entered it": "जेना अहाँ भरलहुँ",
    "Limit for tax-free": "कर-मुक्तक सीमा", "₹20 lakh over your career": "पूरा करियरमे ₹20 लाख",
    "Tax-free formula amount": "कर-मुक्त सूत्रक रकम",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × मूल दरमाहा आ DA × साल",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × औसत दरमाहा × पूरा कयल साल",
    "Tax-free part": "कर-मुक्त भाग",
    "The least of the limit, the formula amount and the amount paid": "सीमा, सूत्रक रकम आ भेटल रकममे सबसँ कम",
    "Taxable part": "करयोग्य भाग", "Added to your salary": "अहाँक दरमाहामे जुड़ैत अछि",
    "Extra tax": "अतिरिक्त कर",
    "Tax with the gratuity less tax without it, cess included": "ग्रेच्युटीक संग कर घटाउ ओकर बिना कर, उपकर (cess) सहित",
    "Your gratuity": "अहाँक ग्रेच्युटी", "Tax-free part plus taxable part": "कर-मुक्त भाग जोड़ू करयोग्य भाग",
    "No gratuity is due yet": "एखन कोनो ग्रेच्युटी देय नहि",
    "Government employees pay no tax on gratuity, under both regimes.": "सरकारी कर्मचारी ग्रेच्युटी पर कोनो व्यवस्थामे कोनो कर नहि दैत छथि।",
    "Tax on it": "एहि पर कर", "All of it for government staff": "सरकारी कर्मचारी लेल पूरा",
    "None while you are still in the job": "नोकरीक दौरान किछु नहि", "All of it, added to your salary": "पूरा, अहाँक दरमाहामे जुड़ैत अछि",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“नोकरीक दौरान भेटल ग्रेच्युटी पर कर लगैत अछि।” तेँ पूरा रकम पर दरमाहा जकाँ कर लगैत अछि।",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>एखन नोकरीमे।</b> पाँच सालक सेवाक शर्त, 15 दिनक सूत्र आ ₹20 लाखक सीमा नोकरी छोड़ला पर भेटल ग्रेच्युटी पर लागू होइत अछि, तेँ एतय एकर उपयोग नहि भेल।",
    "Still in the job.": "एखन नोकरीमे।",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "पाँच सालक सेवाक शर्त, 15 दिनक सूत्र आ ₹20 लाखक सीमा नोकरी छोड़ला पर भेटल ग्रेच्युटी पर लागू होइत अछि, तेँ एतय एकर उपयोग नहि भेल।",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>तय अवधिक अनुबंध।</b> सामाजिक सुरक्षा संहितामे ग्रेच्युटी एक सालक बाद देय अछि, अहाँक सेवाक अनुपातमे।",
    "Fixed-term contract.": "तय अवधिक अनुबंध।",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "सामाजिक सुरक्षा संहितामे ग्रेच्युटी एक सालक बाद देय अछि, अहाँक सेवाक अनुपातमे।",
    "The 50% rule.": "50% नियम।", "Ceiling.": "अधिकतम सीमा।",
    "less than a day": "एक दिनसँ कम",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 साल"),
    (r"^(\d+) days?$", "$1 दिन"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 सँ $2 धरि, अंतिम दिन मिला क'"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "मासक मजदूरी × 15 ÷ 26 × $1 साल"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "औसत मासिक दरमाहा × 15 ÷ 30 × $1 पूरा कयल साल"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "मूल दरमाहा आ DA $1 अहाँक कुल दरमाहाक आधासँ कम अछि, तेँ मजदूरी $2 क 50% अछि"),
    (r"^You need (\d+) years of service for this kind of exit$", "एहि तरहेँ सेवा समाप्त भेला पर $1 सालक सेवा चाही"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "पूरा करियरमे ₹20 लाख, घटाउ पहिने उपयोग भेल $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "अहाँक ग्रेच्युटी: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "एहि ग्रेच्युटीक पूरा $1$2$3 पर कर लागत"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "अहाँक $1$2$3 क ग्रेच्युटी पूरा कर-मुक्त अछि"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "नोकरीक दौरान भेटल ग्रेच्युटीक कोनो भाग कर-मुक्त नहि। ई अहाँक दरमाहामे जुड़ैत अछि, आ एहि पर लगभग $1 कर लगैत अछि।"),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 कर-मुक्त अछि आ $2 पर कर लागत, लगभग $3। गनल गेल सेवा: $4।"),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "पूरा कर-मुक्त अछि। गनल गेल सेवा: $1।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "अहाँक सेवा $1 क अछि, आ एहि तरहेँ सेवा समाप्त भेला पर $2 साल चाही। अंतिम दिन धरि सूत्रसँ $3 बनैत। अहाँ लगीच छी; HR सँ पूछू जे की ओ अहाँक सेवा पाँच साल गनैत छथि।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "अहाँक सेवा $1 क अछि, आ एहि तरहेँ सेवा समाप्त भेला पर $2 साल चाही। अंतिम दिन धरि सूत्रसँ $3 बनैत।"),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "कर, करयोग्य भागक संग आ ओकर बिना अहाँक $1 क करक अंतर अछि, $2 व्यवस्थाक दर पर। " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "कर, एकर संग आ एकर बिना अहाँक $1 क करक अंतर अछि, $2 व्यवस्थाक दर पर। " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% नियम।</b> अहाँक मूल दरमाहा आ DA कुल दरमाहाक आधासँ कम अछि, तेँ श्रम संहिता अहाँक मजदूरी बढ़ा क' $1 क' दैत अछि। कर-मुक्त भाग तैयो मात्र मूल दरमाहा आ DA ($2) सँ गनल जाइत अछि, तेँ ग्रेच्युटीक $3 करयोग्य अछि।"),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "अहाँक मूल दरमाहा आ DA कुल दरमाहाक आधासँ कम अछि, तेँ श्रम संहिता अहाँक मजदूरी बढ़ा क' $1 क' दैत अछि। कर-मुक्त भाग तैयो मात्र मूल दरमाहा आ DA ($2) सँ गनल जाइत अछि, तेँ ग्रेच्युटीक $3 करयोग्य अछि।"),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>अधिकतम सीमा।</b> सूत्रसँ $1 बनैत अछि, मुदा कानूनमे ग्रेच्युटी ₹20 लाख धरि सीमित अछि। नियोक्ता एहिसँ ऊपर जे देथि से हुनकर मर्जी अछि, आ ओहि पर कर लगैत अछि।"),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "सूत्रसँ $1 बनैत अछि, मुदा कानूनमे ग्रेच्युटी ₹20 लाख धरि सीमित अछि। नियोक्ता एहिसँ ऊपर जे देथि से हुनकर मर्जी अछि, आ ओहि पर कर लगैत अछि।"),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "हमर ग्रेच्युटी $1 बनैत अछि, जाहिमेसँ $2 कर-मुक्त अछि।"),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "नोकरीक दौरान भेटल हमर ग्रेच्युटी $1 अछि, पूरा करयोग्य।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>एक सालसँ कमक बात तय नहि अछि।</b> तय अवधि पूरा भेला पर धारा 53 पाँच सालक शर्त हटबैत अछि आ एक सालक कोनो न्यूनतम नहि बतबैत अछि। मुदा सरकारी प्रेस नोट कहैत अछि जे ग्रेच्युटी “एक सालक लगातार सेवाक बाद” शुरू होइत अछि। नियोक्ता मना क' सकैत छथि; हुनकासँ कारण लिखित मे माँगू।",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "ई ओहि लिखित अनुबंधक लेल अछि जे अपन अंतिम तारीख धरि चलल। अहाँ पहिनहि इस्तीफा देने होइ, तँ पाँच सालक शर्त तैयो लागि सकैत अछि।",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "संहिता साफ नहि बतबैत अछि जे अधूरा साल कोना गनी, तेँ एकरा अनुमान मानू। एहि पन्ना पर देखाओल कर मुख्य नतीजा पर अछि, एहि आँकड़ा पर नहि।",
    "Contract ended, death, still working, government job":
        "अनुबंध समाप्त, मृत्यु, एखन नोकरीमे, सरकारी नोकरी",
    "DA and total pay. Can raise your gratuity":
        "DA आ कुल दरमाहा। एहिसँ अहाँक ग्रेच्युटी बढ़ि सकैत अछि",
    "Salary, regime and age":
        "दरमाहा, व्यवस्था आ उमेर",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "एक सालसँ कमक बात तय नहि अछि। तय अवधि पूरा भेला पर धारा 53 पाँच सालक शर्त हटबैत अछि आ एक सालक कोनो न्यूनतम नहि बतबैत अछि। मुदा सरकारी प्रेस नोट कहैत अछि जे ग्रेच्युटी “एक सालक लगातार सेवाक बाद” शुरू होइत अछि। नियोक्ता मना क' सकैत छथि; हुनकासँ कारण लिखित मे माँगू।",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "सेवाक ठीक-ठीक समयसँ: लगभग $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "सामाजिक सुरक्षा संहिता, 2020 कहैत अछि जे तय अवधिक अनुबंधक ग्रेच्युटी “आनुपातिक आधार पर” देल जाइत अछि: जतेक समय अहाँ काज कयलहुँ, ओही हिसाबसँ। ठीक $1 गनला पर: $2 × 15 ÷ 26 × $3 साल = $4$5।"),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "कर्मचारीक मृत्यु भेल हो, तँ सामाजिक सुरक्षा संहिता, 2020 कहैत अछि जे ग्रेच्युटी “आनुपातिक आधार पर” देल जाइत अछि: जतेक समय काज कयलनि, ओही हिसाबसँ। अपंगता लेल ओ एहन नहि कहैत अछि। ठीक $1 गनला पर: $2 × 15 ÷ 26 × $3 साल = $4$5।"),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", जे $1 क अधिकतम सीमा धरि सीमित अछि"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "एहि पन्नाक मुख्य नतीजा $1 देखबैत अछि, किएक तँ ओ मात्र पूरा साल गनैत अछि।"),
]
