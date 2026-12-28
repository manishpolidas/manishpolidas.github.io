"""Sanskrit page sa/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.sa.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "भवतः नियोक्ता TDS भिन्नप्रकारेण कर्तयितुं शक्नोति।"

PAGE = dict(
    name="उपदानगणकम् (gratuity)",
    title=f"उपदानगणकं (gratuity) संस्कृते, {Y} | {C.SITE_NAME}",
    desc="सेवारम्भतिथिं, अन्तिमकार्यदिवसं, वेतनं च लिखतु: भवतः उपदानं कियत् भवति, तस्मात् कियत् करमुक्तम्, अवशिष्टे कियान् करः भविष्यति च।",
    blurb="सेवात्यागे प्राप्यमाणम् उपदानं, तस्य करमुक्तः भागः, अवशिष्टे करः च।",
    h1="उपदानगणकम् (gratuity)",
    lede="सेवारम्भतिथिं, अन्तिमकार्यदिवसं, वेतनं च लिखतु, पश्यतु च भवतः उपदानं कियत् भवेत्, भवान् तस्य अधिकारी जातः "
         "न वा, तस्मात् कियत् करमुक्तम्, अवशिष्टे कियान् करः भविष्यति च।",
    small=f"करः {Y} वर्षस्य, उपदानस्य करयोग्यः भागः भवता लिखिते वेतने उपरि वेतनं मत्वा योजितः। करमुक्तसीमा मूलवेतनात् "
          "महार्घभत्तात् (DA) च गण्यते। वैधं धनं श्रमसंहितानां (labour codes) मजदूर्या गण्यते, या अधिका भवितुम् अर्हति। " + SHORT,
    secs=[("उपदानं कथं गण्यते", [
        "सेवारम्भतिथेः अन्तिमकार्यदिवसपर्यन्तं सेवां गणयतु। षण्मासेभ्यः अधिकम् अपूर्णवर्षं पूर्णवर्षं गण्यते; षण्मासाः न्यूनं वा त्यज्यते।",
        "अन्तिममासस्य मजदूरी: मूलवेतनं महार्घभत्तं (DA) च। श्रमसंहितासु, यदि अन्यानि भत्तानि (HRA, विशेषभत्तम् इत्यादि) सकलवेतनस्य अर्धात् "
        "अधिकानि, तर्हि अधिकः भागः मजदूर्यां पुनः योज्यते, येन मजदूरी सकलवेतनस्य 50% तः न्यूना न भवेत्।",
        "सूत्रम्: प्रतिवर्षं 15 दिनानां मजदूरी, अर्थात् मासिकमजदूरी × 15 ÷ 26 × सेवावर्षाणि। 26 मासस्य कार्यदिवसाः।",
        "वैधाधिकतमसीमा ₹20 लक्षम्। नियोक्ता स्वेच्छया अधिकं दातुं शक्नोति, किन्तु सम्पूर्णवृत्तिकाले ₹20 लक्षात् उपरि करमुक्तिः नास्ति।"]),
          ("कः अधिकारी", [
        "अधिकजनानां कृते निरन्तरं पञ्चवर्षाणां सेवा, यदा भवान् त्यागपत्रं ददाति, निवर्तते, सेवातः निष्कास्यते वा।",
        "नियतावधि-(fixed-term)-कर्मचारिणः एकवर्षानन्तरम् अधिकारिणः: सामाजिकसुरक्षासंहिता, 2020 (21 नवंबर 2025 तः प्रवृत्ता) तेभ्यः कृतसेवानुपातेन उपदानं ददाति।",
        "मृत्यौ विकलाङ्गतायां वा न्यूनतमसेवा नास्ति: उपदानं भवते भवतः नामिताय (nominee) वा प्राप्यते।",
        "गम्भीरदुराचाराय सेवातः निष्कासने उपदानं न्यूनीकर्तुं निरोद्धुं वा शक्यते। एषः वैधप्रश्नः; अधिवक्तारं पृच्छतु।"]),
          ("करः कथं भवति", [
        "सर्वकारीयकर्मचारिणः: सम्पूर्णम् उपदानं करमुक्तम्।",
        "उपदानविधेः क्षेत्रे आगतः निजीनियोक्ता: एषु त्रिषु न्यूनतमं करमुक्तम्: ₹20 लक्षम् (सम्पूर्णवृत्तिकाले), 15 ÷ 26 × अन्तिममासस्य मूलवेतनं DA च × वर्षाणि, यत् भवते प्राप्तं च।",
        "क्षेत्रात् बहिः निजीनियोक्ता: ₹20 लक्षम्, गतदशमासानां सरासरीमूलवेतन-DA इत्यस्य अर्धम् × पूर्णवर्षाणि, प्राप्तं च, एषु न्यूनतमम्।",
        "करमुक्तः भागः आयकर-अधिनियम, 2025 इत्यस्य धारा 19 (पुरातनी धारा 10(10)) अनुसारम् उभयोः व्यवस्थयोः वेतनात् न्यूनीभवति। अवशिष्टं भवतः स्लैब-दरैः वेतनवत् करयोग्यम्। "
        "सेवाकाले प्राप्तम् उपदानं सम्पूर्णं करयोग्यम्।"])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "भवतः सेवा",
    "Who is your employer": "भवतः नियोक्ता कः",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "आपणाः, कार्यशालाः, खनयः, उद्यानानि, पत्तनानि, रेलमार्गः, 10 तदधिककर्मचारियुक्ताः अधिकाः प्रतिष्ठानाः च अस्य क्षेत्रे सन्ति। निश्चितं नास्ति चेत् प्रथमं विकल्पं चिनोतु।",
    "A private employer covered by the gratuity law": "उपदानविधेः क्षेत्रे आगतः निजीनियोक्ता",
    "A private employer not covered by it": "अस्य विधेः क्षेत्रात् बहिः निजीनियोक्ता",
    "Government (central, state or local body)": "सर्वकारीयः (केन्द्रं, राज्यं, स्थानीयनिकायः वा)",
    "How your service ends": "भवतः सेवा कथं समाप्यते",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "यदि भवान् अधुना सेवायाम् अस्ति, तर्हि केवलं प्राप्तम् उपदानं लिखतु, “भवता वस्तुतः कियत् प्राप्तम्” इत्यस्य अधः।",
    "Resignation, retirement or termination": "त्यागपत्रं, निवृत्तिः, सेवातः निष्कासनं वा",
    "A fixed-term contract ends": "नियतावधि-(fixed-term)-अनुबन्धस्य समाप्तिः",
    "Death or disablement": "मृत्युः विकलाङ्गता वा",
    "Still working (paid during the job)": "अधुना सेवायाम् (सेवाकाले प्राप्तम्)",
    "Date you joined": "सेवारम्भतिथिः",
    "Your last working day": "भवतः अन्तिमकार्यदिवसः",
    "The gratuity runs to the end of this day": "उपदानम् अस्य दिनस्य अन्तपर्यन्तं गण्यते",
    "Your pay each month": "भवतः मासिकं वेतनम्",
    "Per month, in the last month you were paid": "मासिकम्, यस्य अन्तिममासस्य वेतनं प्राप्तम्",
    "Dearness allowance": "महार्घभत्तम् (DA)",
    "Per month, if your pay has it": "मासिकम्, यदि भवतः वेतने अस्ति",
    "Total monthly pay, all allowances included": "मासिकं सकलवेतनं, सर्वभत्तसहितम्",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "मूलवेतनं, DA, HRA, विशेषभत्तं, नियोक्तुः PF, अन्यत् सर्वं च, कस्मात् अपि कर्तनात् पूर्वम्। अधःस्थ 50% नियमाय।",
    "Apply the 50% rule of the labour codes": "श्रमसंहितानां (labour codes) 50% नियमं प्रयुङ्क्ताम्",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "संहितासु उपदानगणनायां मूलवेतनं DA च भवतः सकलवेतनस्य न्यूनातिन्यूनम् अर्धं भवेताम्। केवलं मूलवेतनं DA च ग्रहीतुं चिह्नम् अपनयतु।",
    "Average monthly basic and DA of the last 10 months": "गतदशमासानां सरासरी मासिकं मूलवेतनं DA च",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "केवलं विधिक्षेत्रात् बहिः नियोक्तृभ्यः। अस्य मासस्य मूलवेतनं DA च ग्रहीतुं रिक्तं त्यजतु।",
    "What you actually received, and earlier gratuity": "भवता वस्तुतः कियत् प्राप्तं, पूर्वतनम् उपदानं च",
    "Gratuity your employer paid or offered": "नियोक्त्रा दत्तं प्रस्तावितं वा उपदानम्",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "अत्र गणितं धनं ग्रहीतुं रिक्तं त्यजतु। सर्वकारीयकर्मचारिणः एतत् अवश्यं लिखन्तु।",
    "Gratuity already treated as tax-free earlier in your career": "वृत्तिकाले पूर्वं करमुक्तं मतम् उपदानम्",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "पूर्वनियोक्तृभ्यः। ₹20 लक्षसीमा सम्पूर्णवृत्तिकालाय।",
    "Your tax this year": "अस्मिन् वर्षे भवतः करः",
    "Your other salary this year": "अस्मिन् वर्षे भवतः अवशिष्टं वेतनम्",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "अस्मिन् करवर्षे सर्वनियोक्तृभ्यः सकलवेतनं, मानककर्तनात् पूर्वम्, उपदानं विहाय। येषु मासेषु भवान् कार्यं कृतवान् तेषां वेतनम् अपि योजयतु।",
    "Over 60 or 80 changes the old regime only": "60 80 वा तः अधिकं वयः केवलं पुरातनव्यवस्थायाः करं परिवर्तयति",
    "Other income and deductions": "अन्यः आयः कर्तनानि च",
    "Interest, rent after 30%, and so on": "व्याजः, 30% न्यूनीकृत्य भाटकम्, इत्यादि",
    "Deductions in the old regime": "पुरातनव्यवस्थायां कर्तनानि",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D अन्यानि च; नूतनव्यवस्थायाम् एतानि न गण्यन्ते",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D अन्यानि च (अधुना धारा 123 तः 154); नूतनव्यवस्थायाम् एतानि न गण्यन्ते",  # R62 section numbers: add-only
    "Work out your full and final settlement": "स्वं पूर्णान्तिमनिपटानं गणयतु",
    "Leave encashment calculator": "अवकाशनगदीकरण-(leave encashment)-गणकम्",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "उपदानं द्रष्टुं सेवारम्भतिथिम् अन्तिमदिनं च लिखतु।",
    "Enter the date you joined and your last working day.": "सेवारम्भतिथिम् अन्तिमकार्यदिवसं च लिखतु।",
    "Now enter your last working day to see your gratuity.": "अधुना उपदानं द्रष्टुं स्वान्तिमकार्यदिवसं लिखतु।",
    "Your last working day must be on or after the day you joined.": "अन्तिमकार्यदिवसः सेवारम्भदिने तदनन्तरं वा भवेत्।",
    "Enter your monthly basic pay.": "स्वमासिकमूलवेतनं लिखतु।",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "सेवाकाले प्राप्तम् उपदानं “भवता वस्तुतः कियत् प्राप्तम्” इत्यस्य अधः लिखतु।",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "भवता प्राप्तम् उपदानं लिखतु। सर्वकारीयम् उपदानं भवतः सेवानियमैः निर्धार्यते, अतः इदं पृष्ठं तत् गणयितुं न शक्नोति।",
    "Gratuity paid": "प्राप्तम् उपदानम्", "Gratuity received": "प्राप्तम् उपदानम्",
    "Tax-free": "करमुक्तम्", "Taxable": "करयोग्यम्", "Extra tax this year": "अस्य वर्षस्य अतिरिक्तः करः", "You keep": "भवतः हस्ते",
    "Your service": "भवतः सेवा", "Years counted": "गणितानि वर्षाणि",
    "A part year over six months counts as a full year": "षण्मासेभ्यः अधिकम् अपूर्णवर्षं पूर्णवर्षं गण्यते",
    "Completed years only": "केवलं पूर्णानि वर्षाणि",
    "Monthly wages": "मासिकमजदूरी (wages)", "Average monthly salary": "सरासरी मासिकं वेतनम्",
    "Last 10 months’ basic and DA": "गतदशमासानां मूलवेतनं DA च",
    "Gratuity by the formula": "सूत्रेण उपदानम्",
    "Ceiling": "अधिकतमसीमा", "The legal ceiling is ₹20 lakh": "वैधाधिकतमसीमा ₹20 लक्षम्",
    "You have not qualified yet": "भवान् अद्यापि अधिकारी न जातः",
    "As above": "उपरिवत्", "The amount you entered": "भवता लिखितं धनम्", "As you entered it": "यथा भवता लिखितम्",
    "Limit for tax-free": "करमुक्तसीमा", "₹20 lakh over your career": "सम्पूर्णवृत्तिकाले ₹20 लक्षम्",
    "Tax-free formula amount": "करमुक्तसूत्रधनम्",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × मूलवेतनं DA च × वर्षाणि",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × सरासरीवेतनम् × पूर्णवर्षाणि",
    "Tax-free part": "करमुक्तः भागः",
    "The least of the limit, the formula amount and the amount paid": "सीमा, सूत्रधनं, प्राप्तधनं च एषु न्यूनतमम्",
    "Taxable part": "करयोग्यः भागः", "Added to your salary": "भवतः वेतने योज्यते",
    "Extra tax": "अतिरिक्तः करः",
    "Tax with the gratuity less tax without it, cess included": "उपदानसहितः करः न्यूनं तद्रहितः करः, उपकर-(cess)-सहितः",
    "Your gratuity": "भवतः उपदानम्", "Tax-free part plus taxable part": "करमुक्तभागः योजयित्वा करयोग्यभागः",
    "No gratuity is due yet": "अधुना किमपि उपदानं देयं नास्ति",
    "Government employees pay no tax on gratuity, under both regimes.": "सर्वकारीयकर्मचारिणः उपदाने कस्याम् अपि व्यवस्थायां करं न ददति।",
    "Tax on it": "अस्मिन् करः", "All of it for government staff": "सर्वकारीयकर्मचारिभ्यः सम्पूर्णम्",
    "None while you are still in the job": "सेवाकाले किमपि न", "All of it, added to your salary": "सम्पूर्णम्, भवतः वेतने योज्यते",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“सेवाकाले प्राप्ते उपदाने करः भवति।” अतः सम्पूर्णे धने वेतनवत् करः भवति।",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>अधुना सेवायाम्।</b> पञ्चवर्षसेवाप्रतिबन्धः, 15 दिनसूत्रं, ₹20 लक्षसीमा च सेवात्यागे प्राप्ते उपदाने प्रवर्तन्ते, अतः अत्र एतेषाम् उपयोगः न कृतः।",
    "Still in the job.": "अधुना सेवायाम्।",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "पञ्चवर्षसेवाप्रतिबन्धः, 15 दिनसूत्रं, ₹20 लक्षसीमा च सेवात्यागे प्राप्ते उपदाने प्रवर्तन्ते, अतः अत्र एतेषाम् उपयोगः न कृतः।",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>नियतावधि-अनुबन्धः।</b> सामाजिकसुरक्षासंहितायाम् उपदानम् एकवर्षानन्तरं देयम्, भवतः सेवानुपातेन।",
    "Fixed-term contract.": "नियतावधि-अनुबन्धः।",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "सामाजिकसुरक्षासंहितायाम् उपदानम् एकवर्षानन्तरं देयम्, भवतः सेवानुपातेन।",
    "The 50% rule.": "50% नियमः।", "Ceiling.": "अधिकतमसीमा।",
    "less than a day": "एकदिनात् न्यूनम्",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 वर्षाणि"),
    (r"^(\d+) days?$", "$1 दिनानि"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 तः $2 पर्यन्तम्, अन्तिमदिनसहितम्"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "मासिकमजदूरी × 15 ÷ 26 × $1 वर्षाणि"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "सरासरी मासिकवेतनम् × 15 ÷ 30 × $1 पूर्णवर्षाणि"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "मूलवेतनं DA च $1 भवतः सकलवेतनस्य अर्धात् न्यूनम्, अतः मजदूरी $2 इत्यस्य 50%"),
    (r"^You need (\d+) years of service for this kind of exit$", "एवं सेवासमाप्तौ $1 वर्षाणां सेवा आवश्यकी"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "सम्पूर्णवृत्तिकाले ₹20 लक्षम्, न्यूनं पूर्वोपयुक्तम् $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "भवतः उपदानम्: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "अस्य उपदानस्य सम्पूर्णे $1$2$3 करः भविष्यति"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "भवतः $1$2$3 उपदानं सम्पूर्णं करमुक्तम्"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "सेवाकाले प्राप्तस्य उपदानस्य कोऽपि भागः करमुक्तः नास्ति। एतत् भवतः वेतने योज्यते, अस्मिन् प्रायः $1 करः भवति।"),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 करमुक्तं $2 इत्यस्मिन् च करः भविष्यति, प्रायः $3। गणिता सेवा: $4।"),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "सम्पूर्णं करमुक्तम्। गणिता सेवा: $1।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "भवतः सेवा $1, एवं सेवासमाप्तौ $2 वर्षाणि आवश्यकानि। अन्तिमदिनपर्यन्तं सूत्रेण $3 भवेत्। भवान् समीपे अस्ति; HR पृच्छतु किं ते भवतः सेवां पञ्चवर्षाणि गणयन्ति।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "भवतः सेवा $1, एवं सेवासमाप्तौ $2 वर्षाणि आवश्यकानि। अन्तिमदिनपर्यन्तं सूत्रेण $3 भवेत्।"),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "करः, करयोग्यभागेन सह तेन विना च भवतः $1 करस्य अन्तरम्, $2-व्यवस्थायाः दरैः। " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "करः, अनेन सह अनेन विना च भवतः $1 करस्य अन्तरम्, $2-व्यवस्थायाः दरैः। " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% नियमः।</b> भवतः मूलवेतनं DA च सकलवेतनस्य अर्धात् न्यूनम्, अतः श्रमसंहिताः भवतः मजदूरीं वर्धयित्वा $1 कुर्वन्ति। "
     "करमुक्तः भागः तथापि केवलं मूलवेतनात् DA तः च ($2) गण्यते, अतः उपदानस्य $3 करयोग्यम्।"),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "भवतः मूलवेतनं DA च सकलवेतनस्य अर्धात् न्यूनम्, अतः श्रमसंहिताः भवतः मजदूरीं वर्धयित्वा $1 कुर्वन्ति। "
     "करमुक्तः भागः तथापि केवलं मूलवेतनात् DA तः च ($2) गण्यते, अतः उपदानस्य $3 करयोग्यम्।"),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>अधिकतमसीमा।</b> सूत्रेण $1 भवति, किन्तु विधौ उपदानं ₹20 लक्षपर्यन्तं सीमितम्। नियोक्ता ततः उपरि यत् ददाति तत् तस्य इच्छा, तस्मिन् करः भवति।"),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "सूत्रेण $1 भवति, किन्तु विधौ उपदानं ₹20 लक्षपर्यन्तं सीमितम्। नियोक्ता ततः उपरि यत् ददाति तत् तस्य इच्छा, तस्मिन् करः भवति।"),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "मम उपदानं $1 भवति, यस्मात् $2 करमुक्तम्।"),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "सेवाकाले प्राप्तं मम उपदानं $1, सम्पूर्णं करयोग्यम्।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>एकवर्षात् न्यूनस्य विषयः न निर्णीतः।</b> नियतावधौ समाप्ते धारा 53 पञ्चवर्षाणां नियमम् अपनयति, एकवर्षस्य न्यूनतमं च न वदति। किन्तु सर्वकारीयाः प्रेस-नोट वदन्ति यत् उपदानम् “एकवर्षस्य निरन्तरसेवायाः अनन्तरम्” आरभते। नियोक्ता निराकर्तुं शक्नोति; कारणं लिखितरूपेण याचतु।",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "एतत् तस्य लिखितानुबन्धस्य कृते यः अन्तिमतिथिपर्यन्तं प्राचलत्। भवता पूर्वमेव त्यागपत्रं दत्तं चेत्, पञ्चवर्षाणां नियमः तथापि प्रवर्तितुं शक्नोति।",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "अपूर्णवर्षं कथं गणनीयम् इति संहिता स्पष्टं न वदति, अतः एतत् अनुमानं मन्यताम्। अस्मिन् पृष्ठे दर्शितः करः मुख्यफले अस्ति, न अस्मिन् अङ्के।",
    "Contract ended, death, still working, government job":
        "अनुबन्धः समाप्तः, मृत्युः, अधुना सेवायाम्, सर्वकारीयसेवा",
    "DA and total pay. Can raise your gratuity":
        "DA सकलवेतनं च। अनेन उपदानं वर्धितुं शक्नोति",
    "Salary, regime and age":
        "वेतनं, व्यवस्था, वयः च",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "एकवर्षात् न्यूनस्य विषयः न निर्णीतः। नियतावधौ समाप्ते धारा 53 पञ्चवर्षाणां नियमम् अपनयति, एकवर्षस्य न्यूनतमं च न वदति। किन्तु सर्वकारीयाः प्रेस-नोट वदन्ति यत् उपदानम् “एकवर्षस्य निरन्तरसेवायाः अनन्तरम्” आरभते। नियोक्ता निराकर्तुं शक्नोति; कारणं लिखितरूपेण याचतु।",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "सेवायाः यथार्थकालेन: प्रायः $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "सामाजिकसुरक्षासंहिता, 2020 वदति यत् नियतावधि-अनुबन्धस्य उपदानम् “आनुपातिकरूपेण” दीयते: भवान् यावन्तं कालं कार्यम् अकरोत् तदनुपातेन। यथार्थतः $1 गणयित्वा: $2 × 15 ÷ 26 × $3 वर्षाणि = $4$5।"),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "कर्मचारी मृतः चेत्, सामाजिकसुरक्षासंहिता, 2020 वदति यत् उपदानम् “आनुपातिकरूपेण” दीयते: यावन्तं कालं कार्यं कृतं तदनुपातेन। विकलाङ्गतायाः विषये सा एवं न वदति। यथार्थतः $1 गणयित्वा: $2 × 15 ÷ 26 × $3 वर्षाणि = $4$5।"),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", यत् $1 इति अधिकतमसीमायां नियन्त्रितम्"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "अस्य पृष्ठस्य मुख्यफलं $1 दर्शयति, यतः तत् केवलं पूर्णवर्षाणि गणयति।"),
]
