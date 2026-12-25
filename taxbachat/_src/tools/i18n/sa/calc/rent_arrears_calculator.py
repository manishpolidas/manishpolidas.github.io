"""Sanskrit page sa/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="अवशिष्टभाटके करः".format(P=_P, K=_K),
    title="अवशिष्टभाटककरगणकम् (धारा 23, पुरातना 25A), संस्कृते".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="भाटकदातुः पुरातनम् अवशिष्टभाटकम् अप्राप्तभाटकं वा पुनः प्राप्तम्? साक्षात् {P} कर्तनानन्तरं करयोग्यः {K} भागः उभयोः व्यवस्थयोः अतिरिक्तः करः च पश्यतु।".format(P=_P, K=_K),
    blurb="पुरातनम् अवशिष्टम् अप्राप्तं वा भाटकं प्राप्तम्? {P} न्यूनीकृत्य करयोग्यं भागं प्रत्येकव्यवस्थायाम् अतिरिक्तं करं च पश्यतु।".format(P=_P, K=_K),
    h1="अवशिष्टभाटककरगणकम्".format(P=_P, K=_K),
    lede="ये गृहस्वामिनः पुरातनं भाटकं विलम्बेन प्राप्नुवन्ति तेभ्यः: भाटकवृद्धेः विवादस्य वा अनन्तरम् अवशिष्टम्, अथवा अप्राप्तम् इति मत्वा त्यक्तं पश्चात् प्राप्तं च भाटकम्। राशिं स्वस्य अन्यम् आयं च लिखतु, कियति करः भविष्यति प्रत्येकव्यवस्थायां कियान् अतिरिक्तः करः इति च पश्यतु।".format(P=_P, K=_K),
    small="यस्मिन् करवर्षे धनं प्राप्तं तस्मिन् एव वर्षे अस्मिन् राशौ करः भवति, गृहसम्पत्तेः आयरूपेण, साक्षात् {P} कर्तनानन्तरम् (धारा 23)। अतिरिक्तः करः अनेन राशिना सह विना च भवतः करस्य अन्तरम्, छूटः (rebate), अधिभारः, उपकरः (cess) च सहितम्।".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("गणना कथम्", [
            "अवशिष्टभाटकम्, अथवा पश्चात् प्राप्तम् अप्राप्तभाटकम्, यस्मिन् करवर्षे धनं प्राप्तं तस्य वर्षस्य आयः, न तु यस्य वर्षस्य भाटकम् (आयकर-अधिनियमः, 2025 धारा 23(1), पुरातना 25A)।".format(P=_P, K=_K),
            "किमपि देयकं विना {P} न्यूनीक्रियते (धारा 23(3)); अन्यत् किमपि न न्यूनीक्रियते, न ऋणव्याजः, न नगरपालिकाकरः। शेषे {K} भागे भवतः स्लैब-दरैः करः।".format(P=_P, K=_K),
            "सम्पत्तिः इदानीं भवतः न चेदपि करः भवतः एव (धारा 23(2))। {P} कर्तनं नूतनव्यवस्थायाम् अपि लभ्यते: धारा 202(2) तत् न निवारयति।".format(P=_P, K=_K),
        ]),
        ("एतत् परीक्षताम्", [
            "अप्राप्तं भाटकं तस्य वर्षस्य आयात् तदा एव बहिः तिष्ठति यदा आयकर-नियमाः, 2026 इत्यस्य नियमः 21 इत्यस्य नियमाः पूर्णाः: सत्यं भाटकसम्बन्धः, भाटकदाता गृहं त्यक्तवान् अथवा तं निष्कासयितुं प्रयत्नः कृतः, प्रापणाय विधिकार्यं कृतम् अथवा तत् निष्फलम्। तदा एव करितं भाटकं पुनः न गणयतु।".format(P=_P, K=_K),
            "एतं राशिं प्रत्यावेदनस्य Schedule HP मध्ये दर्शयतु, भाटकदातुः भुगतानपत्राणि न्यायालयस्य सन्धेः वा पत्राणि च रक्षतु।".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "विलम्बेन प्राप्तं भाटकम्",
    "Arrears of rent received":
        "प्राप्तम् अवशिष्टभाटकम्",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "पूर्वकालस्य भाटकं यत् भाटकदाता विलम्बेन दत्तवान्, यथा भाटकवृद्धेः अनन्तरम् अवशिष्टम्",
    "Unpaid rent recovered":
        "प्राप्तम् अप्राप्तभाटकम्",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "यत् भाटकं पूर्ववर्षस्य आयात् अप्राप्तम् इति मत्वा त्यक्तम् इदानीं पुनः प्राप्तं च",
    "Do you still own the property?":
        "किं सम्पत्तिः अद्यापि भवतः?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "विक्रीता उपहाररूपेण दत्ता वा? तथापि अस्मिन् राशौ करः भवतः एव।",
    "Tax on rent received late":
        "विलम्बेन प्राप्ते भाटके करः",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "करं द्रष्टुं प्राप्तम् अवशिष्टम् अप्राप्तं वा भाटकं लिखतु।",
    "Tax on this year’s rent":
        "अस्य वर्षस्य भाटके करः",
    "With this rent, your tax for the year is the same in both regimes.":
        "अनेन भाटकेन सह, वर्षस्य भवतः करः उभयोः व्यवस्थयोः समानः।",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "सम्पत्तिः इदानीं भवतः नास्ति, तथापि अयं राशिः भवतः एव आयः (धारा 23(2))।",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "अस्मात् राशेः अन्यत् किमपि न न्यूनीक्रियते: न ऋणव्याजः, न नगरपालिकाकरः।",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "अप्राप्तभाटकम् अत्र तदा एव गणयतु यदि तत् नियमः 21 अनुसारं पूर्ववर्षस्य आयात् बहिः स्थापितम्। यदि तदा एव तस्मिन् करः जातः, पुनः न गणयतु।",
    "Received":
        "प्राप्तम्",
    "Arrears and unpaid rent recovered":
        "अवशिष्टम् प्राप्तम् अप्राप्तभाटकं च",
    "Section 23(3), no bills needed":
        "धारा 23(3), देयकं न आवश्यकम्",
    "Taxed as income from house property":
        "गृहसम्पत्तेः आयरूपेण करयोग्यम्",
    "Extra tax, new regime":
        "अतिरिक्तः करः, नूतनव्यवस्था",
    "Extra tax, old regime":
        "अतिरिक्तः करः, पुरातनव्यवस्था",
    "Without this rent":
        "अनेन भाटकेन विना",
    "With this rent":
        "अनेन भाटकेन सह",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 न्यूनीकरणम्"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "गृहसम्पत्तेः आयरूपेण करयोग्यम्: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "करवर्षे $2 $1 प्राप्तम्, $3 न्यूनीकृत्य (धारा 23(3))। अतिरिक्तः करः: नूतनव्यवस्थायां $4, पुरातनव्यवस्थायां $5।"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "अनेन भाटकेन सह, वर्षस्य भवतः करः नूतनव्यवस्थायां $1 न्यूनः।"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "अनेन भाटकेन सह, वर्षस्य भवतः करः पुरातनव्यवस्थायां $1 न्यूनः।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "आयकर-अधिनियमः, 2025 धारा 23 अस्मिन् राशौ यस्मिन् करवर्षे प्राप्तः तस्मिन् करं स्थापयति, गृहसम्पत्तेः आयरूपेण, साक्षात् $1 कर्तनानन्तरम्।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "आयकर-अधिनियमः, 2025 धारा 23 अस्मिन् राशौ यस्मिन् करवर्षे प्राप्तः तस्मिन् करं स्थापयति, गृहसम्पत्तेः आयरूपेण, साक्षात् $1 कर्तनानन्तरम्। 2026-27 पूर्वस्य करवर्षस्य कृते अयम् एव नियमः आयकर-अधिनियमः, 1961 धारा 25A मध्ये अस्ति।"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "करवर्षस्य $1 भवतः आये योजितम्"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "अनेन सह करः $1, विना $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "विलम्बेन प्राप्तं भाटकं $1, करवर्षम् $2: $4 न्यूनीकृत्य $3 मध्ये करः। अतिरिक्तः करः $5 (नूतनव्यवस्था), $6 (पुरातनव्यवस्था)।"),
]
