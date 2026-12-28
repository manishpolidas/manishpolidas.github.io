"""Nepali page hi/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.ne.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "तपाईंको रोजगारदाताले TDS फरक तरिकाले काट्न सक्छ।"

PAGE = dict(
    name="ग्र्याच्युटी क्याल्कुलेटर",
    title=f"ग्र्याच्युटी क्याल्कुलेटर नेपालीमा, {Y} | {C.SITE_NAME}",
    desc="जागिर सुरु गरेको मिति, अन्तिम कार्य-दिन र तलब हाल्नुहोस्: तपाईंको ग्र्याच्युटी कति बन्छ, त्यसमध्ये कति करमुक्त छ र बाँकीमा कति कर लाग्छ।",
    blurb="जागिर छोड्दा पाइने ग्र्याच्युटी, त्यसको करमुक्त भाग र बाँकीमा कर।",
    h1="ग्र्याच्युटी क्याल्कुलेटर",
    lede="जागिर सुरु गरेको मिति, अन्तिम कार्य-दिन र तलब हाल्नुहोस्, र हेर्नुहोस् कि तपाईंको ग्र्याच्युटी कति हुनुपर्छ, तपाईं यसको हकदार हुनुभयो "
         "कि भएन, यसमध्ये कति करमुक्त छ र बाँकीमा कति कर लाग्छ।",
    small=f"कर {Y} को हो, र ग्र्याच्युटीको करयोग्य भाग तपाईंले हालेको तलबमाथि तलब मानेर जोडिएको छ। करमुक्त सीमा मूल तलब र "
          "महँगी भत्ता (DA) बाट निस्कन्छ। कानुनी रकम श्रम संहिता (labour codes) को ज्यालाबाट निस्कन्छ, जुन बढी हुन सक्छ। " + SHORT,
    secs=[("ग्र्याच्युटी कसरी निकालिन्छ", [
        "जागिर सुरु गरेको मितिदेखि अन्तिम कार्य-दिनसम्मको सेवा गन्नुहोस्। छ महिनाभन्दा बढीको अधुरो वर्ष पूरा वर्ष गनिन्छ; छ महिना वा कम छोडिन्छ।",
        "अन्तिम महिनाको ज्याला: मूल तलब र महँगी भत्ता (DA)। श्रम संहितामा, बाँकी भत्ता (HRA, विशेष भत्ता आदि) कुल तलबको आधाभन्दा "
        "बढी भए, बढी भाग ज्यालामा फिर्ता जोडिन्छ, ताकि ज्याला कुल तलबको 50% भन्दा कम नहोस्।",
        "सूत्र: हरेक वर्षका लागि 15 दिनको ज्याला, अर्थात् महिनाको ज्याला × 15 ÷ 26 × सेवाका वर्ष। 26 भनेको महिनाका कार्य-दिन हुन्।",
        "कानुनी अधिकतम सीमा ₹20 लाख हो। रोजगारदाताले आफ्नो इच्छाले बढी दिन सक्छ, तर पूरा करियरमा ₹20 लाखभन्दा माथि कुनै कर छुट छैन।"]),
          ("को हकदार हुन्छ", [
        "धेरैजसो मानिसका लागि लगातार पाँच वर्षको सेवा, जब तपाईं राजीनामा दिनुहुन्छ, अवकाश लिनुहुन्छ वा जागिरबाट निकालिनुहुन्छ।",
        "निश्चित अवधि (fixed-term) का कर्मचारी एक वर्षपछि हकदार हुन्छन्: सामाजिक सुरक्षा संहिता, 2020 (21 नोभेम्बर 2025 देखि लागू) ले उनीहरूलाई गरेको सेवाको अनुपातमा ग्र्याच्युटी दिन्छ।",
        "मृत्यु वा अपाङ्गतामा कुनै न्यूनतम सेवा चाहिँदैन: ग्र्याच्युटी तपाईं वा तपाईंको मनोनीत व्यक्ति (nominee) ले पाउँछ।",
        "गम्भीर दुराचारका लागि बर्खास्त गरिँदा ग्र्याच्युटी घटाउन वा रोक्न सकिन्छ। यो कानुनी प्रश्न हो; कुनै वकिललाई सोध्नुहोस्।"]),
          ("कर कसरी लाग्छ", [
        "सरकारी कर्मचारी: पूरै ग्र्याच्युटी करमुक्त।",
        "ग्र्याच्युटी कानुनको दायरामा पर्ने निजी रोजगारदाता: यी तीनमध्ये सबैभन्दा कम करमुक्त हुन्छ: ₹20 लाख (पूरा करियरमा), 15 ÷ 26 × अन्तिम महिनाको मूल तलब र DA × वर्ष, र तपाईंले पाएको रकम।",
        "दायराबाहिरको निजी रोजगारदाता: ₹20 लाख, पछिल्ला 10 महिनाको औसत मूल तलब र DA को आधा × पूरा गरेका वर्ष, र पाएको रकम, यीमध्ये सबैभन्दा कम।",
        "करमुक्त भाग आयकर ऐन, 2025 को धारा 19 (पुरानो धारा 10(10)) अन्तर्गत दुवै व्यवस्थामा तलबबाट घट्छ। बाँकी तपाईंको स्ल्याब दरमा तलबजस्तै करयोग्य हुन्छ। "
        "जागिरकै बेला पाएको ग्र्याच्युटी पूरै करयोग्य हुन्छ।"])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "तपाईंको जागिर",
    "Who is your employer": "तपाईंको रोजगारदाता को हो",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "पसल, कारखाना, खानी, बगान, बन्दरगाह, रेलवे र 10 वा बढी कर्मचारी भएका धेरैजसो प्रतिष्ठान यसको दायरामा पर्छन्। पक्का छैन भने पहिलो विकल्प छान्नुहोस्।",
    "A private employer covered by the gratuity law": "ग्र्याच्युटी कानुनको दायरामा पर्ने निजी रोजगारदाता",
    "A private employer not covered by it": "यो कानुनको दायराबाहिरको निजी रोजगारदाता",
    "Government (central, state or local body)": "सरकारी (केन्द्र, राज्य वा स्थानीय निकाय)",
    "How your service ends": "तपाईंको सेवा कसरी सकिन्छ",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "तपाईं अहिले जागिरमै हुनुहुन्छ भने, “तपाईंले वास्तवमा कति पाउनुभयो” मुनि पाएको ग्र्याच्युटी मात्र हाल्नुपर्छ।",
    "Resignation, retirement or termination": "राजीनामा, अवकाश वा जागिरबाट निकालिनु",
    "A fixed-term contract ends": "निश्चित अवधि (fixed-term) को सम्झौता सकिनु",
    "Death or disablement": "मृत्यु वा अपाङ्गता",
    "Still working (paid during the job)": "अहिले जागिरमै (जागिरकै बेला पाएको)",
    "Date you joined": "जागिर सुरु गरेको मिति",
    "Your last working day": "तपाईंको अन्तिम कार्य-दिन",
    "The gratuity runs to the end of this day": "ग्र्याच्युटी यो दिनको अन्त्यसम्म गनिन्छ",
    "Your pay each month": "तपाईंको महिनाको तलब",
    "Per month, in the last month you were paid": "महिनाको, तलब पाएको अन्तिम महिनाको",
    "Dearness allowance": "महँगी भत्ता (DA)",
    "Per month, if your pay has it": "महिनाको, तपाईंको तलबमा छ भने",
    "Total monthly pay, all allowances included": "महिनाको कुल तलब, सबै भत्ता मिलाएर",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "मूल तलब, DA, HRA, विशेष भत्ता, रोजगारदाताको PF र बाँकी सबै, कुनै कटौतीअघि। तलको 50% नियमका लागि।",
    "Apply the 50% rule of the labour codes": "श्रम संहिता (labour codes) को 50% नियम लागू गर्नुहोस्",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "संहितामा ग्र्याच्युटी निकाल्दा मूल तलब र DA तपाईंको कुल तलबको कम्तीमा आधा हुनुपर्छ। मूल तलब र DA मात्र लिन चिन्ह हटाउनुहोस्।",
    "Average monthly basic and DA of the last 10 months": "पछिल्ला 10 महिनाको औसत मासिक मूल तलब र DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "कानुनको दायराबाहिरका रोजगारदाताका लागि मात्र। यो महिनाको मूल तलब र DA लिन खाली छोड्नुहोस्।",
    "What you actually received, and earlier gratuity": "तपाईंले वास्तवमा कति पाउनुभयो, र पहिलेको ग्र्याच्युटी",
    "Gratuity your employer paid or offered": "रोजगारदाताले दिएको वा प्रस्ताव गरेको ग्र्याच्युटी",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "यहाँ निस्केको रकम लिन खाली छोड्नुहोस्। सरकारी कर्मचारीले यो अवश्य हाल्नुपर्छ।",
    "Gratuity already treated as tax-free earlier in your career": "करियरमा पहिले करमुक्त मानिसकिएको ग्र्याच्युटी",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "पहिलेका रोजगारदाताबाट। ₹20 लाखको सीमा पूरा करियरका लागि हो।",
    "Your tax this year": "यस वर्ष तपाईंको कर",
    "Your other salary this year": "यस वर्ष तपाईंको बाँकी तलब",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "यो कर वर्षमा सबै रोजगारदाताबाट कुल तलब, मानक कटौतीअघि, ग्र्याच्युटीबाहेक। काम गरिसकेका महिनाको तलब पनि जोड्नुहोस्।",
    "Over 60 or 80 changes the old regime only": "60 वा 80 भन्दा माथिको उमेरले पुरानो व्यवस्थाको कर मात्र बदल्छ",
    "Other income and deductions": "अन्य आय र कटौतीहरू",
    "Interest, rent after 30%, and so on": "ब्याज, 30% घटाएपछिको भाडा, आदि",
    "Deductions in the old regime": "पुरानो व्यवस्थामा कटौतीहरू",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D र बाँकी; नयाँ व्यवस्थामा यी गनिँदैनन्",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D र बाँकी (अब धारा 123 देखि 154); नयाँ व्यवस्थामा यी गनिँदैनन्",  # R62 section numbers: add-only
    "Work out your full and final settlement": "आफ्नो फुल एन्ड फाइनल सेटलमेन्ट (जागिर छोड्दाको अन्तिम हिसाब) निकाल्नुहोस्",
    "Leave encashment calculator": "बिदा नगदीकरण (leave encashment) क्याल्कुलेटर",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "ग्र्याच्युटी हेर्न जागिर सुरु गरेको मिति र अन्तिम दिन हाल्नुहोस्।",
    "Enter the date you joined and your last working day.": "जागिर सुरु गरेको मिति र अन्तिम कार्य-दिन हाल्नुहोस्।",
    "Now enter your last working day to see your gratuity.": "अब ग्र्याच्युटी हेर्न आफ्नो अन्तिम कार्य-दिन हाल्नुहोस्।",
    "Your last working day must be on or after the day you joined.": "अन्तिम कार्य-दिन जागिर सुरु गरेको दिन वा त्यसपछिको हुनुपर्छ।",
    "Enter your monthly basic pay.": "आफ्नो मासिक मूल तलब हाल्नुहोस्।",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "जागिरकै बेला पाएको ग्र्याच्युटी “तपाईंले वास्तवमा कति पाउनुभयो” मुनि हाल्नुहोस्।",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "तपाईंले पाएको ग्र्याच्युटी हाल्नुहोस्। सरकारी ग्र्याच्युटी तपाईंको सेवा नियमले तय गर्छ, त्यसैले यो पेजले त्यसलाई निकाल्न सक्दैन।",
    "Gratuity paid": "पाएको ग्र्याच्युटी", "Gratuity received": "पाएको ग्र्याच्युटी",
    "Tax-free": "करमुक्त", "Taxable": "करयोग्य", "Extra tax this year": "यस वर्षको थप कर", "You keep": "तपाईंको हातमा",
    "Your service": "तपाईंको सेवा", "Years counted": "गनिएका वर्ष",
    "A part year over six months counts as a full year": "छ महिनाभन्दा बढीको अधुरो वर्ष पूरा वर्ष गनिन्छ",
    "Completed years only": "पूरा गरेका वर्ष मात्र",
    "Monthly wages": "महिनाको ज्याला (wages)", "Average monthly salary": "औसत मासिक तलब",
    "Last 10 months’ basic and DA": "पछिल्ला 10 महिनाको मूल तलब र DA",
    "Gratuity by the formula": "सूत्रबाट ग्र्याच्युटी",
    "Ceiling": "अधिकतम सीमा", "The legal ceiling is ₹20 lakh": "कानुनी अधिकतम सीमा ₹20 लाख हो",
    "You have not qualified yet": "तपाईं अझै हकदार हुनुभएको छैन",
    "As above": "माथि जस्तै", "The amount you entered": "तपाईंले हालेको रकम", "As you entered it": "तपाईंले हालेअनुसार",
    "Limit for tax-free": "करमुक्तको सीमा", "₹20 lakh over your career": "पूरा करियरमा ₹20 लाख",
    "Tax-free formula amount": "करमुक्त सूत्रको रकम",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × मूल तलब र DA × वर्ष",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × औसत तलब × पूरा गरेका वर्ष",
    "Tax-free part": "करमुक्त भाग",
    "The least of the limit, the formula amount and the amount paid": "सीमा, सूत्रको रकम र पाएको रकममध्ये सबैभन्दा कम",
    "Taxable part": "करयोग्य भाग", "Added to your salary": "तपाईंको तलबमा जोडिन्छ",
    "Extra tax": "थप कर",
    "Tax with the gratuity less tax without it, cess included": "ग्र्याच्युटीसहितको कर घटाउ त्यसबिनाको कर, उपकर (cess) सहित",
    "Your gratuity": "तपाईंको ग्र्याच्युटी", "Tax-free part plus taxable part": "करमुक्त भाग जोड करयोग्य भाग",
    "No gratuity is due yet": "अहिले कुनै ग्र्याच्युटी तिर्नुपर्ने छैन",
    "Government employees pay no tax on gratuity, under both regimes.": "सरकारी कर्मचारीले ग्र्याच्युटीमा कुनै पनि व्यवस्थामा कर तिर्दैनन्।",
    "Tax on it": "यसमा कर", "All of it for government staff": "सरकारी कर्मचारीका लागि पूरै",
    "None while you are still in the job": "जागिरकै बेला केही होइन", "All of it, added to your salary": "पूरै, तपाईंको तलबमा जोडिन्छ",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“जागिरकै बेला पाएको ग्र्याच्युटीमा कर लाग्छ।” त्यसैले पूरै रकममा तलबजस्तै कर लाग्छ।",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>अहिले जागिरमै।</b> पाँच वर्ष सेवाको सर्त, 15 दिनको सूत्र र ₹20 लाखको सीमा जागिर छोड्दा पाएको ग्र्याच्युटीमा लागू हुन्छन्, त्यसैले यहाँ यिनको प्रयोग भएन।",
    "Still in the job.": "अहिले जागिरमै।",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "पाँच वर्ष सेवाको सर्त, 15 दिनको सूत्र र ₹20 लाखको सीमा जागिर छोड्दा पाएको ग्र्याच्युटीमा लागू हुन्छन्, त्यसैले यहाँ यिनको प्रयोग भएन।",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>निश्चित अवधिको सम्झौता।</b> सामाजिक सुरक्षा संहितामा ग्र्याच्युटी एक वर्षपछि तिर्नुपर्छ, तपाईंको सेवाको अनुपातमा।",
    "Fixed-term contract.": "निश्चित अवधिको सम्झौता।",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "सामाजिक सुरक्षा संहितामा ग्र्याच्युटी एक वर्षपछि तिर्नुपर्छ, तपाईंको सेवाको अनुपातमा।",
    "The 50% rule.": "50% नियम।", "Ceiling.": "अधिकतम सीमा।",
    "less than a day": "एक दिनभन्दा कम",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 वर्ष"),
    (r"^(\d+) days?$", "$1 दिन"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 देखि $2 सम्म, अन्तिम दिन मिलाएर"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "महिनाको ज्याला × 15 ÷ 26 × $1 वर्ष"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "औसत मासिक तलब × 15 ÷ 30 × $1 पूरा गरेका वर्ष"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "मूल तलब र DA $1 तपाईंको कुल तलबको आधाभन्दा कम छ, त्यसैले ज्याला $2 को 50% हो"),
    (r"^You need (\d+) years of service for this kind of exit$", "यसरी सेवा सकिँदा $1 वर्षको सेवा चाहिन्छ"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "पूरा करियरमा ₹20 लाख, घटाउ पहिले प्रयोग भएको $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "तपाईंको ग्र्याच्युटी: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "यो ग्र्याच्युटीको पूरै $1$2$3 मा कर लाग्छ"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "तपाईंको $1$2$3 को ग्र्याच्युटी पूरै करमुक्त छ"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "जागिरकै बेला पाएको ग्र्याच्युटीको कुनै भाग करमुक्त हुँदैन। यो तपाईंको तलबमा जोडिन्छ, र यसमा करिब $1 कर लाग्छ।"),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 करमुक्त छ र $2 मा कर लाग्छ, करिब $3। गनिएको सेवा: $4।"),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "पूरै करमुक्त छ। गनिएको सेवा: $1।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "तपाईंको सेवा $1 को छ, र यसरी सेवा सकिँदा $2 वर्ष चाहिन्छ। अन्तिम दिनसम्म सूत्रबाट $3 बन्थ्यो। तपाईं नजिक हुनुहुन्छ; HR लाई सोध्नुहोस् कि उनीहरू तपाईंको सेवा पाँच वर्ष गन्छन् कि गन्दैनन्।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "तपाईंको सेवा $1 को छ, र यसरी सेवा सकिँदा $2 वर्ष चाहिन्छ। अन्तिम दिनसम्म सूत्रबाट $3 बन्थ्यो।"),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "कर भनेको करयोग्य भागसहित र त्यसबिना तपाईंको $1 को करको फरक हो, $2 व्यवस्थाका दरमा। " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "कर भनेको यससहित र यसबिना तपाईंको $1 को करको फरक हो, $2 व्यवस्थाका दरमा। " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% नियम।</b> तपाईंको मूल तलब र DA कुल तलबको आधाभन्दा कम छ, त्यसैले श्रम संहिताले तपाईंको ज्याला बढाएर $1 बनाउँछ। "
     "करमुक्त भाग भने मूल तलब र DA ($2) बाट मात्र गनिन्छ, त्यसैले ग्र्याच्युटीको $3 करयोग्य छ।"),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "तपाईंको मूल तलब र DA कुल तलबको आधाभन्दा कम छ, त्यसैले श्रम संहिताले तपाईंको ज्याला बढाएर $1 बनाउँछ। "
     "करमुक्त भाग भने मूल तलब र DA ($2) बाट मात्र गनिन्छ, त्यसैले ग्र्याच्युटीको $3 करयोग्य छ।"),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>अधिकतम सीमा।</b> सूत्रबाट $1 बन्छ, तर कानुनमा ग्र्याच्युटी ₹20 लाखसम्म सीमित छ। रोजगारदाताले योभन्दा माथि जे दिन्छ त्यो उसको इच्छा हो, र त्यसमा कर लाग्छ।"),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "सूत्रबाट $1 बन्छ, तर कानुनमा ग्र्याच्युटी ₹20 लाखसम्म सीमित छ। रोजगारदाताले योभन्दा माथि जे दिन्छ त्यो उसको इच्छा हो, र त्यसमा कर लाग्छ।"),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "मेरो ग्र्याच्युटी $1 बन्छ, जसमध्ये $2 करमुक्त छ।"),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "जागिरकै बेला पाएको मेरो ग्र्याच्युटी $1 हो, पूरै करयोग्य।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>एक वर्षभन्दा कमको कुरा टुङ्गिएको छैन।</b> निश्चित अवधि सकिँदा धारा 53 ले पाँच वर्षको शर्त हटाउँछ र एक वर्षको न्यूनतम सीमा भन्दैन। तर सरकारी प्रेस नोटले ग्र्याच्युटी “एक वर्षको निरन्तर सेवापछि” सुरु हुन्छ भन्छन्। रोजगारदाताले नदिन सक्छ; कारण लिखितमा माग्नुहोस्।",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "यो आफ्नो अन्तिम मितिसम्म चलेको लिखित सम्झौताका लागि हो। तपाईंले पहिल्यै राजीनामा दिनुभएको भए, पाँच वर्षको शर्त अझै लाग्न सक्छ।",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "अधुरो वर्ष कसरी गन्ने संहिताले स्पष्ट भन्दैन, त्यसैले यसलाई अनुमान मान्नुहोस्। यस पृष्ठमा देखाइएको कर मुख्य नतिजामा हो, यस अङ्कमा होइन।",
    "Contract ended, death, still working, government job":
        "सम्झौता सकियो, मृत्यु, अहिले जागिरमै, सरकारी जागिर",
    "DA and total pay. Can raise your gratuity":
        "DA र कुल तलब। यसले ग्र्याच्युटी बढाउन सक्छ",
    "Salary, regime and age":
        "तलब, व्यवस्था र उमेर",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "एक वर्षभन्दा कमको कुरा टुङ्गिएको छैन। निश्चित अवधि सकिँदा धारा 53 ले पाँच वर्षको शर्त हटाउँछ र एक वर्षको न्यूनतम सीमा भन्दैन। तर सरकारी प्रेस नोटले ग्र्याच्युटी “एक वर्षको निरन्तर सेवापछि” सुरु हुन्छ भन्छन्। रोजगारदाताले नदिन सक्छ; कारण लिखितमा माग्नुहोस्।",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "सेवाको ठीक समयअनुसार: लगभग $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "सामाजिक सुरक्षा संहिता, 2020 ले निश्चित अवधिको सम्झौताको ग्र्याच्युटी “समानुपातिक आधारमा” दिइन्छ भन्छ: तपाईंले काम गरेको समयको अनुपातमा। ठीक $1 गन्दा: $2 × 15 ÷ 26 × $3 वर्ष = $4$5।"),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "कर्मचारीको मृत्यु भएको भए, सामाजिक सुरक्षा संहिता, 2020 ले ग्र्याच्युटी “समानुपातिक आधारमा” दिइन्छ भन्छ: काम गरेको समयको अनुपातमा। अपाङ्गताका लागि यसले यस्तो भन्दैन। ठीक $1 गन्दा: $2 × 15 ÷ 26 × $3 वर्ष = $4$5।"),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", जुन $1 को अधिकतम सीमासम्म सीमित छ"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "यस पृष्ठको मुख्य नतिजाले $1 देखाउँछ, किनभने त्यसले पूरा वर्ष मात्र गन्छ।"),
]
