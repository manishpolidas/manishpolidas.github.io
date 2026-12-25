"""Sanskrit page sa/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.sa.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "प्रायः एवं भवति; भवतः नियोक्तुः वेतनपत्रकं (payroll) भिन्नं भवितुम् अर्हति।"

PAGE = dict(
    name="अवशिष्टवर्षस्य TDS",
    title=f"अवशिष्टवर्षस्य TDS: जनवरीतः मार्चपर्यन्तं वेतनपत्राणि, संस्कृते | {C.SITE_NAME}",
    desc="वार्षिककरम् अद्यावधि कर्तितं TDS च लिखतु: मार्चपर्यन्तम् अवशिष्टेषु मासेषु प्रतिमासं वेतनात् कियत् TDS कर्त्यते, किं भवान् पूर्वम् एव अधिकं दत्तवान् इति च।",
    blurb="मार्चपर्यन्तम् अवशिष्टेषु मासेषु भवतः वेतनपत्रात् प्रतिमासं कियत् TDS कर्त्यते।",
    h1="अवशिष्टवर्षस्य TDS",
    lede="वार्षिकं स्वकरं नियोक्त्रा अद्यावधि कर्तितं TDS च लिखतु। पश्यतु वेतनात् अधुना अपि कियान् करः कर्तनीयः, मार्चपर्यन्तं प्रतिमासं "
         "तत् कियत् भवति, किं भवान् पूर्वम् एव आवश्यकतायाः अधिकं दत्तवान् इति च।",
    small=f"एकस्मात् नियोक्तुः वेतनं प्राप्नुवते निवासिने, करवर्षम् {Y}। अवशिष्टः करः अवशिष्टेषु मासेषु समं विभक्तः, निकटतमरूप्यकपर्यन्तम्, "
          "अवशिष्टाः एकौ द्वौ वा रूप्यकौ अन्तिममासे गच्छतः। प्रायः एवम् एव भवति; भवतः नियोक्तुः वेतनपत्रकं (payroll) भिन्नं भवितुम् अर्हति, "
          "यथा बोनस, विलम्बेन दत्ता घोषणा, अस्वीकृतानि प्रमाणानि वा अनन्तरम्। " + SHORT,
    secs=[("एतत् कथं कार्यं करोति", [
        "नियोक्ता वेतनदानसमये TDS कर्तयति (आयकर-अधिनियम, 2025 इत्यस्य धारा 392(1)), वर्षस्य अनुमानितम् आयं, कर्तनानि, व्यवस्थां च आधृत्य।",
        "प्रतिमासं वेतनपत्रकं सम्पूर्णवर्षस्य करं गणयति, अद्यावधि कर्तितं TDS न्यूनीकरोति, अवशिष्टं च अवशिष्टमासैः विभजति। इदं पृष्ठं भवतः अङ्कैः एतत् एव करोति।",
        "अयं मासः अपि गण्यते: जनवरी-मासे 3 मासाः अवशिष्यन्ते (जनवरी, फरवरी, मार्च), फरवरी-मासे 2, मार्च-मासे 1। अप्रैलतः दिसंबरपर्यन्तम्, "
        "मार्चपर्यन्तं मासाः, अयं मासः सहितः: अप्रैल-मासे 12, दिसंबर-मासे 4। तिथिः भारतस्य मन्यते।",
        "अद्यावधि TDS वार्षिककरात् अधिकं चेत् वेतनपत्रकं प्रायः अन्यत् किमपि न कर्तयति। अधिकं कर्तितं धनं विवरणपत्रपूरणे प्रतिदानरूपेण प्रत्यागच्छति।",
        "कोऽपि मासः न अवशिष्टः चेत् अवशिष्टः करः अस्य वर्षस्य वेतनात् कर्तितुं न शक्यते: विवरणपत्रपूरणात् पूर्वं तं स्वयं ददातु।"])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "एते अङ्काः लिङ्केन आगताः, अतः न रक्षिताः, भवतः स्वकीयाः रक्षिताः अङ्काः यथावत् सन्ति।",
    "Keep these": "एतान् रक्षतु",
    "March": "मार्च", "Information, not advice.": "इयं सूचना अस्ति, परामर्शः न।",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "भवतः करः TDS च",
    "Tax for the year, estimated": "वार्षिकः करः, अनुमानितः",
    "TDS deducted so far": "अद्यावधि कर्तितं TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "अप्रैलतः स्ववेतनपत्राणां (payslips) TDS योजयतु, अथवा स्वपूर्ववेतनपत्रात् पठतु",
    "Months left, this month included": "अवशिष्टमासाः, अयं मासः सहितः",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "रिक्तं त्यजति चेत् गणना भारतस्य अद्यतनतिथ्या भवति: जनवरी-मासे 3, फरवरी-मासे 2, मार्च-मासे 1; अप्रैलतः दिसंबरपर्यन्तं, मार्चपर्यन्तं मासाः, अयं मासः सहितः",
    "Your TDS to March": "मार्चपर्यन्तं भवतः TDS",
    "Enter your tax for the year to see the months left.": "अवशिष्टमासानां गणनां द्रष्टुं वार्षिकं स्वकरं लिखतु।",
    "Check your figures": "स्वाङ्कान् परीक्षताम्",
    "The tax for the year and the TDS so far can’t be below zero.": "वार्षिकः करः अद्यावधि TDS च शून्यात् न्यूनौ भवितुं न अर्हतः।",
    "Check the months left": "अवशिष्टमासान् परीक्षताम्",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "अवशिष्टमासाः 0 तः 12 पर्यन्तं पूर्णसङ्ख्या भवेत्। भारतस्य अद्यतनतिथ्या गणयितुम् एतत् रिक्तं त्यजतु।",
    "No months are left in this tax year": "अस्मिन् करवर्षे कोऽपि मासः न अवशिष्टः",
    "The TDS so far matches the tax for the year.": "अद्यावधि TDS वार्षिककरेण यथावत् समम्।",
    "No more TDS is needed": "अधिकस्य TDS आवश्यकता नास्ति", "Nothing to deduct": "कर्तनीयं किमपि नास्ति",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "यदि नियोक्तुः गणनानुसारं वार्षिकः करः अधिकः तर्हि सः तथापि TDS कर्तयितुं शक्नोति। एतत् अधिकं प्रतीयते चेत् वेतनपत्रकविभागात् तस्य गणनां याचताम्।",
    "Tax for the year": "वार्षिकः करः", "Paid over the tax for the year": "वार्षिककरात् अधिकं दत्तम्",
    "Tax left": "अवशिष्टः करः", "Months left": "अवशिष्टमासाः", "TDS each month from now": "इतः प्रतिमासं TDS",
    "In March, with the rupees left over": "मार्च-मासे, अवशिष्टरूप्यकैः सह", "Average a month so far": "अद्यावधि मासिकी सरासरी",
    "Refund when you file, on these figures": "विवरणपत्रपूरणे प्रतिदानम्, एतेषु अङ्केषु",
    "As you entered": "यथा भवता लिखितम्", "Less TDS so far": "न्यूनम्: अद्यावधि TDS", "Paid over": "अधिकं दत्तम्",
    "TDS so far minus the tax for the year": "अद्यावधि TDS न्यूनं वार्षिकः करः",
    "Tax for the year minus TDS so far": "वार्षिकः करः न्यूनम् अद्यावधि TDS",
    "Each month": "प्रतिमासम्", "Average so far": "अद्यावधि सरासरी", "Each month from now": "इतः प्रतिमासम्",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "इयं सूचना अस्ति, परामर्शः न। समविभाजनं वेतनपत्रकस्य सामान्यः उपायः; भवतः नियोक्ता अन्तिमं TDS स्वाभिलेखान्, स्वीकृतप्रमाणानि, कञ्चित् बोनस च आधृत्य गणयति।",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "अवशिष्टमासाः, अयं मासः सहितः: जनवरी-मासे 3, फरवरी-मासे 2, मार्च-मासे 1; अप्रैलतः दिसंबरपर्यन्तं, मार्चपर्यन्तं मासाः। निकटतमरूप्यकपर्यन्तं पूर्णाङ्कितम्; यत् अवशिष्यते तत् अन्तिममासे गच्छति।",
    "I worked out my TDS for the rest of the year.": "मया अवशिष्टवर्षस्य स्वकीयं TDS गणितम्।",
    "Cut the tax before 31 March": "31 मार्च तः पूर्वं करं न्यूनीकरोतु",
    "Check your declaration and proofs": "स्वघोषणां प्रमाणानि च परीक्षताम्",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 तः मार्चपर्यन्तम्"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "करवर्षस्य $1 भवतः सम्पूर्णः करः, उपकरेण (cess) सह"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "वार्षिकं स्वकरं न जानाति? तं $1आयकरगणके$2 गणयतु ततः अत्र प्रत्यागच्छतु।"),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 करः अधुना अपि अवशिष्टः। एषः अधुना अस्य वर्षस्य वेतनात् कर्तितुं न शक्यते: विवरणपत्रपूरणात् पूर्वं तं स्वयं ददातु।"),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "भवता वार्षिककरात् $1 अधिकं दत्तम्। एतत् विवरणपत्रपूरणे प्रतिदानरूपेण प्रत्यागच्छति।"),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "अधिकं TDS न: भवान् <em>$1</em> अधिकं दत्तवान्"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "अद्यावधि TDS वार्षिककरात् अधिकम्, अतः वेतनपत्रकं प्रायः $1 पर्यन्तं अन्यत् किमपि न कर्तयति। अधिकं कर्तितं $2 विवरणपत्रपूरणे प्रतिदानरूपेण प्रत्यागच्छति। " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "अद्यावधि TDS वार्षिककरं पूर्वम् एव पूरयति, अतः वेतनपत्रकं प्रायः $1 पर्यन्तं किमपि न कर्तयति। " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "वार्षिकः करः नास्ति, अतः $1 पर्यन्तं कर्तनीयं TDS नास्ति।"),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 पर्यन्तं प्रतिमासं प्रायः <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "मार्च-मासे प्रायः <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "अवशिष्टः करः $1, $2 मध्ये समं विभक्तः, मार्च-मासे $3। " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "अवशिष्टः करः $1, $2 मध्ये समं विभक्तः। " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>पूर्वस्मात् अधिकम्:</b> अद्यावधि भवतः मासिकसरासर्याः $2 तः प्रतिमासं $1 अधिकम् ($4 मध्ये $3)।"),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>पूर्वस्मात् न्यूनम्:</b> अद्यावधि भवतः मासिकसरासर्याः $2 तः प्रतिमासं $1 न्यूनम् ($4 मध्ये $3)।"),
    (r"^The same as your average so far of " + A + r" a month\.$", "अद्यावधि भवतः मासिकसरासर्याः $1 समम्।"),
    (r"^" + _N + r" as you entered$", "$1, यथा भवता लिखितम्"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "भारतस्य अद्यतनतिथेः ($2) $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, निकटतमरूप्यकपर्यन्तं पूर्णाङ्कितम्"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 पर्यन्तं मम TDS: प्रतिमासं प्रायः $2।"),
]
