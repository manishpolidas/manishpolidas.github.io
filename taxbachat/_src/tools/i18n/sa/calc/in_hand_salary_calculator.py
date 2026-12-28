"""Sanskrit page sa/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.sa.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="हस्ते आगच्छत् वेतनम्",
    title=f"हस्तगतवेतनगणकं (in-hand salary) संस्कृते, {Y} | {C.SITE_NAME}",
    desc="वार्षिकं CTC लिखतु पश्यतु च PF, वृत्तिकरः, आयकरः च कर्तनानन्तरं प्रतिमासं वित्तकोषखाते कियत् आगमिष्यति, उभयोः करव्यवस्थयोः।",
    blurb="वार्षिकात् CTC तः प्रतिमासं हस्ते आगच्छत् वेतनम्, उभयोः करव्यवस्थयोः।",
    h1="हस्तगतवेतनगणकम् (in-hand salary)",
    lede="स्ववार्षिकं CTC लिखतु, पश्यतु च PF, वृत्तिकरः, आयकरः च कर्तनानन्तरं प्रतिमासं भवतः वित्तकोषखाते कियत् आगमिष्यति, नूतन-पुरातनयोः उभयोः व्यवस्थयोः।",
    small="भवतः करः वार्षिककरं 12 मासेषु समं विभज्य गणितः, केवलं नियतवेतने। कल्पितं यत् भवान् निवासी, 60 तः न्यूनवयस्कः, अस्याः सेवायाः अतिरिक्तः आयः नास्ति। " + SHORT,
    secs=[("एतत् कथं कार्यं करोति", [
        "CTC तत् सकलधनं यत् संस्था भवतः कृते वर्षे व्ययीकरोति। अस्मिन् नियोक्तुः PF उपदानं च भवितुम् अर्हतः, ये भवतः हस्ते न आगच्छतः।",
        "नियतवेतनात् भवतः स्वकीयं PF, वृत्तिकरः, आयकरः (TDS) च न्यूनीभवन्ति, यत् अवशिष्यते तत् मासिकं हस्तगतवेतनम्।",
        "परिवर्तनशीलं वेतनम् (बोनस, प्रोत्साहनम्) मासिके अङ्के न गण्यते; तत् प्राप्तौ उपरि आगच्छति।",
        "अन्तिमं प्रमाणं भवतः वेतनपत्रम् (payslip): नियोक्तारः केषुचित् मासेषु अधिकं TDS कर्तयितुं शक्नुवन्ति।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "परिवर्तनशीलवेतनं, मूलवेतनं, PF, भाटकं, पुरातनव्यवस्था वा। एतेषु किमपि प्रवर्तते चेत् उद्घाटयतु",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "मम वेतनपत्रेण (payslip) सह मेलयतु",
})
