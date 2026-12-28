"""Sanskrit page sa/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.sa.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="वरिष्ठनागरिक-करगणकम्",
    title=f"वरिष्ठनागरिक-करगणकं संस्कृते, {Y} | {C.SITE_NAME}",
    desc="60 वर्षाणि तदधिकं वा वयस्केभ्यः: निवृत्तिवेतने, व्याजे, SCSS, भाटके च उभयोः व्यवस्थयोः करः, 80TTB, TDS, अग्रिमकरः, 75 वर्षे विवरणपत्राऽपूरणनियमः च।",
    blurb="60 वर्षाणि तदधिकं च: निवृत्तिवेतने, व्याजे, भाटके च उभयोः व्यवस्थयोः करः, 80TTB सहितः।",
    h1="वरिष्ठनागरिक-करगणकम्",
    lede="स्वनिवृत्तिवेतनं, व्याजं, SCSS, भाटकं च लिखतु। उभयोः व्यवस्थयोः स्वकरं पश्यतु, पुरातन्यां 80TTB द्वारा किं रक्ष्यते, TDS कदा कर्त्यते, "
         "किं 75 वर्षे भवता विवरणपत्रं पूरयितुम् आवश्यकं नास्ति इति च।",
    small=f"कल्पितं यत् {Y} मध्ये कस्मिन् अपि समये भवतः वयः 60 वर्षाणि तदधिकं वा। भाटकं 30% कर्तनानन्तरं दर्शितं, नगरपालिकाकरं विना। "
          "SCSS व्याजः करयोग्यः, 80TTB मध्ये भवतः अन्यनिक्षेपव्याजेन सह तस्याम् एव ₹50,000 एकसीमायां गण्यते। " + SHORT,
    secs=[("एतत् कथं कार्यं करोति", [
        "पूर्वनियोक्तुः प्राप्तं निवृत्तिवेतनं वेतनवत् करयोग्यम्, अतः तस्मिन् मानककर्तनं प्राप्यते: नूतनव्यवस्थायां ₹75,000, पुरातन्यां ₹50,000, "
        "निवृत्तिवेतनात् अधिकं न। वार्षिकी (annuity) पारिवारिकनिवृत्तिवेतनं च वेतनं न।",
        "निक्षेपव्याजः, SCSS व्याजः, भाटकं (30% न्यूनीकृत्य) च स्लैब-दरैः योज्यन्ते।",
        "नूतनव्यवस्था: कस्मिन् अपि वयसि ₹4 लक्षपर्यन्तं शून्यम्, करलाघवं (rebate) च ₹12 लक्षपर्यन्तम् आयं करमुक्तं करोति। पुरातनव्यवस्था: निवासिभ्यः "
        "60 तः ₹3 लक्षपर्यन्तं 80 तः ₹5 लक्षपर्यन्तं च शून्यम्, निक्षेपव्याजस्य ₹50,000 पर्यन्तं 80TTB, भवतः अन्यानि कर्तनानि च।",
        "व्यापारायः नास्ति चेत् भवान् प्रतिवर्षं विवरणपत्रपूरणसमये व्यवस्थां चिनोति।"]),
          ("TDS, अग्रिमकरः, विवरणपत्रं च", [
        "वित्तकोषः, सहकारिवित्तकोषः, डाकघरः वा वरिष्ठनागरिकस्य व्याजे TDS तदा एव कर्तयति यदा तस्मिन् वित्तकोषे व्याजः वर्षे ₹1 लक्षम् अतिक्रामति। वार्षिकः करः शून्यः चेत् "
        "प्रत्येकवित्तकोषाय Form 121 ददातु (एतत् Form 15G 15H च स्थाने आगतम्)।",
        "60 वर्षाणि तदधिकं वा वयस्काः निवासिनः येषां व्यापारस्य वृत्तेः वा आयः नास्ति, अग्रिमकरं न ददति। अवशिष्टं करं विवरणपत्रपूरणात् पूर्वं स्वमूल्याङ्कनकररूपेण (self-assessment tax) ददतु।",
        "75 वर्षाणि तदधिकं वा वयस्काः निवासिनः येषां आयः केवलं निवृत्तिवेतनं निवृत्तिवेतनदातुः वित्तकोषस्य व्याजः च, ते तस्मै वित्तकोषाय Form 125 (पुरातनं Form 12BBA) ददति, "
        "वित्तकोषः च करं कर्तयति। तदा विवरणपत्रपूरणम् आवश्यकं नास्ति; प्रतिदानाय अन्यायः अस्ति चेत् वा पूरयतु।"])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS व्याजसहितम्", "60 to 79": "60 तः 79", "80 or older": "80 तदधिकं वा",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "भवतः विषये", "60 to 79, or 80 and over": "60 तः 79, अथवा 80 तदधिकं च",
    "Only residents get the higher old-regime limit and 80TTB": "पुरातनव्यवस्थायाः उच्चसीमा 80TTB च केवलं निवासिभ्यः प्राप्येते",
    "Your income for the year": "वर्षस्य भवतः आयः",
    "Pension from a former employer": "पूर्वनियोक्तुः निवृत्तिवेतनम्",
    "Taxed as salary; the standard deduction comes off": "वेतनवत् करयोग्यम्; मानककर्तनं न्यूनीभवति",
    "Interest on bank, co-operative bank and post office deposits": "वित्तकोष-सहकारिवित्तकोष-डाकघर-निक्षेपेषु व्याजः",
    "Savings, fixed and recurring deposits": "बचतखातं, सावधि (FD) आवर्ती (RD) च निक्षेपः",
    "Senior Citizens Savings Scheme interest": "वरिष्ठनागरिक-बचत-योजनायाः (SCSS) व्याजः",
    "Taxable; counts for 80TTB with your deposit interest": "करयोग्यः; भवतः निक्षेपव्याजेन सह 80TTB मध्ये गण्यते",
    "Annuity and other income": "वार्षिकी (annuity) अन्यः आयः च",
    "Annuity from an insurer, dividends and the like": "विमासंस्थायाः वार्षिकी, लाभांशः (dividend) इत्यादि",
    "Rent received a year": "वर्षे प्राप्तं भाटकम्", "30% comes off automatically": "30% स्वयमेव न्यूनीभवति",
    "Deductions and other facts": "कर्तनानि अन्यविषयाः च", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB इत्यादि",
    "I have business or professional income": "मम व्यापारस्य वृत्तेः वा आयः अस्ति",
    "No advance tax exemption then": "तदा अग्रिमकरात् मुक्तिः न प्राप्यते",
    "My pension and interest are all with the one bank that pays my pension": "मम निवृत्तिवेतनं सर्वः व्याजः च तस्मिन् एव एकस्मिन् वित्तकोषे यः मम निवृत्तिवेतनं ददाति",
    "For the 75-and-over no-return rule": "75 तदधिकवयसि विवरणपत्राऽपूरणनियमाय",
    "Can you file Form 15H?": "किं भवान् Form 15H दातुं शक्नोति?",
    "Senior Citizens Savings Scheme": "वरिष्ठनागरिक-बचत-योजना (SCSS)",
    "Health insurance deduction (80D)": "आरोग्यविमा-कर्तनम् (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "वर्षस्य स्वनिवृत्तिवेतनं, व्याजं, भाटकं वा लिखतु।",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 मार्च 2027 दिनाङ्के स्ववयः लिखतु। पुरातनव्यवस्थायाः उच्चा करमुक्तसीमा 60 वर्षे आरभते 80 वर्षे पुनः वर्धते च।",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "एतत् गणकं तेभ्यः ये वर्षे कस्मिन् अपि समये 60 तदधिकवयस्काः। न्यूनवयस्काः करदातारः आयकरगणकम् उपयुञ्जताम्।",
    "Check the age: it should be your age in years.": "वयः परीक्षताम्: एतत् वर्षेषु भवतः वयः भवेत्।",
    "Both regimes give the same tax.": "उभयोः व्यवस्थयोः करः समानः।",
    "Non-resident.": "अनिवासी।",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "अनिवासिने न उच्चा करमुक्तसीमा, न 80TTB, न करलाघवम् (rebate), अतः पुरातनव्यवस्थायां करः ₹2.5 लक्षात् उपरि आये आरभते।",
    "80TTB.": "80TTB।", "TDS.": "TDS।", "Form 121.": "Form 121।",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "वर्षस्य भवतः करः शून्यः, अतः व्याजे TDS निरोद्धुं भवान् प्रत्येकवित्तकोषाय Form 121 घोषणां (पुरातनं Form 15H) दातुं शक्नोति।",
    "No advance tax.": "अग्रिमकरः नास्ति।",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "भवान् 60 तदधिकवयस्कः निवासी, भवतः व्यापारायः नास्ति, अतः अवशिष्टं करं विवरणपत्रपूरणात् पूर्वम् एकवारं दातुं शक्नोति।",
    "Advance tax applies.": "अग्रिमकरः प्रवर्तते।",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "व्यापारस्य वृत्तेः वा आये सति वरिष्ठनागरिकमुक्तिः न प्राप्यते, अतः TDS अनन्तरम् अवशिष्टः करः ₹10,000 तदधिकः वा चेत् किस्तैः करं ददातु।",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "अनिवासित्वात्, TDS अनन्तरम् अवशिष्टः करः ₹10,000 तदधिकः वा चेत् किस्तैः करं ददातु।",
    "You may not need to file a return.": "सम्भवतः भवता विवरणपत्रं पूरयितुम् आवश्यकं नास्ति।",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 तदधिकवयसि, यदि केवलं निवृत्तिवेतनं व्याजः च सर्वं च तस्मिन् एव एकस्मिन् वित्तकोषे यः भवतः निवृत्तिवेतनं ददाति, तर्हि भवान् तस्मै वित्तकोषाय Form 125 (एतत् Form 12BBA स्थाने आगतम्) "
        "दातुं शक्नोति वित्तकोषः च भवतः करं कर्तयति। अधिककर्तितकरस्य प्रतिदानम् इच्छति अन्यायः वा अस्ति चेत् तथापि विवरणपत्रं पूरणीयम्।",
    "The no-return rule for age 75 and over does not apply yet.": "75 तदधिकवयसि विवरणपत्राऽपूरणनियमः अधुना न प्रवर्तते।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "अस्य कृते केवलं निवृत्तिवेतनं व्याजः च भवेताम्, व्याजः तस्मात् एव वित्तकोषात् यः भवतः निवृत्तिवेतनं ददाति, भाटकं, SCSS, वार्षिकी इव अन्यः आयः च न।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "अस्य कृते केवलं निवृत्तिवेतनं व्याजः च भवेताम्, व्याजः तस्मात् एव वित्तकोषात् यः भवतः निवृत्तिवेतनं ददाति, भाटकं, SCSS, वार्षिकी इव अन्यः आयः च न। "
        "यदि भवतः निवृत्तिवेतनं व्याजः च एकस्मिन् एव वित्तकोषे स्तः तर्हि कोष्ठे चिह्नं करोतु।",
    "Taxed as salary": "वेतनवत् करयोग्यम्", "Standard deduction on it": "तस्मिन् मानककर्तनम्",
    "Bank, co-operative and post office deposit interest": "वित्तकोष-सहकारिवित्तकोष-डाकघर-निक्षेपाणां व्याजः",
    "SCSS interest": "SCSS व्याजः", "No standard deduction": "मानककर्तनं नास्ति",
    "Rent after the 30% deduction": "30% कर्तनानन्तरं भाटकम्",
    "New regime: income taxed at slab rates": "नूतनव्यवस्था: स्लैब-दरैः करयुक्तः आयः",
    "New regime: tax with cess": "नूतनव्यवस्था: उपकर-(cess)-सहितः करः",
    "Old regime: income before deductions": "पुरातनव्यवस्था: कर्तनात् पूर्वम् आयः",
    "Less 80TTB": "न्यूनम्: 80TTB", "Less other old-regime deductions": "न्यूनम्: पुरातनव्यवस्थायाः अन्यानि कर्तनानि",
    "80C, 80D and the like": "80C, 80D इत्यादि",
    "Old regime: income taxed at slab rates": "पुरातनव्यवस्था: स्लैब-दरैः करयुक्तः आयः",
    "Old regime: tax with cess": "पुरातनव्यवस्था: उपकर-(cess)-सहितः करः", "The cheaper regime": "न्यूनव्यया व्यवस्था",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "व्याजे करः भवति, TDS कर्तितं भवतु न वा; स्वं Form 26AS AIS च परीक्षताम्। भाटकं 30% कर्तनानन्तरं दर्शितं, नगरपालिकाकरं विना; "
        "गृहऋणव्याजकर्तनं पुरातनव्यवस्थायाः कर्तनेषु योजयतु।",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "भवतः करः: $2-व्यवस्थायां <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "भवतः करः: $2-व्यवस्थायां $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "करः नास्ति: $1-व्यवस्थायां <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "करः नास्ति: $1-व्यवस्थायां ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1-व्यवस्था $2 न्यूनव्यया।"),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "वित्तकोष-सहकारिवित्तकोष-डाकघर-निक्षेपाणां भवतः व्याजात् $1 पुरातनव्यवस्थायां न्यूनीकर्तुं शक्यते$2। वार्षिकी अन्यः आयः च न गण्येते।"),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "यदि निक्षेपाणां भवतः सम्पूर्णः व्याजः $1 एकस्मिन् एव वित्तकोषे अस्ति, तर्हि सः वित्तकोषः तस्मिन् 10% TDS ($2) कर्तयति यतः एषः ₹1 लक्षात् अधिकः, यावत् भवान् Form 121 न ददाति। "
     "अनेकवित्तकोषाणां व्याजः प्रत्येकवित्तकोषे पृथक् गण्यते।"),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "यावत् प्रत्येकवित्तकोषे, डाकघरे, सहकारिवित्तकोषे वा व्याजः वर्षे ₹1 लक्षं न्यूनं वा तिष्ठति, तावत् निक्षेपाणां भवतः $1 व्याजे TDS न कर्त्यते।"),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "नूतनव्यवस्थायां $1, पुरातन्यां $2, निवृत्तिवेतनात् अधिकं न"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 पर्यन्तं शून्यम्; करलाघवं (rebate) $2 पर्यन्तम् आयं करमुक्तं करोति"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "निक्षेप-SCSS-व्याजस्य $1 पर्यन्तम्"),
    (r"^Nil up to " + A + r" for your age$", "भवतः वयसः कृते $1 पर्यन्तं शून्यम्"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 वर्षवयसि भवान् $2 इति समूहे अस्ति: पुरातनव्यवस्थायाम् आयस्य प्रथमाः $3 करमुक्ताः।"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 वर्षवयसि भवान् $2 इति समूहे अस्ति: पुरातनव्यवस्थायाम् आयस्य प्रथमाः $3 केवलं निवासिभ्यः करमुक्ताः, अतः अनिवासिनां करः ₹2.5 लक्षात् उपरि आरभते।"),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "वरिष्ठनागरिकरूपेण $1 कृते मम करः: $3-व्यवस्थायां $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, एन्युटी, भाटकं वा",
    "Open if you have any other income":
        "अन्यः आयः अस्ति चेत् उद्घाटयतु",
})
