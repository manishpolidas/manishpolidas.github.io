"""Dogri page doi/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="बकाया कराए पर टैक्स".format(P=_P, K=_K),
    title="बकाया कराए पर टैक्स कैलकुलेटर (धारा 23, परानी 25A), डोगरी च".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="करायेदार कोला परानां बकाया कराया जां डुब्बे दा कराया बापस थ्होआ? सिद्धी {P} कटौती दे बाद टैक्स आह्‌ला {K} हिस्सा ते दौनें व्यवस्थाएं च अतिरिक्त टैक्स दिक्खो।".format(P=_P, K=_K),
    blurb="परानां बकाया जां डुब्बे दा कराया बापस थ्होआ? {P} घटाइयै टैक्स आह्‌ला हिस्सा ते हर व्यवस्था च अतिरिक्त टैक्स दिक्खो।".format(P=_P, K=_K),
    h1="बकाया कराए पर टैक्स कैलकुलेटर".format(P=_P, K=_K),
    lede="उनें मकान मालकें आस्तै जिनेंगी परानां कराया देरी कन्नै थ्होंदा ऐ: कराया बधने जां झगड़े दे बाद दा बकाया, जां डुब्बे दा मन्नियै छोड़ेआ दा ते बाद च वसूल होए दा कराया। रकम ते अपनी दूई आमदनी भरो, ते दिक्खो जे कित्ती रकम पर टैक्स लग्गग ते हर व्यवस्था च कित्ता अतिरिक्त टैक्स बनग।".format(P=_P, K=_K),
    small="जिस टैक्स साल च पैसा थ्होआ उसै साल इस रकम पर टैक्स लगदा ऐ, गृह संपत्ति थमां आमदनी दे रूप च, सिद्धी {P} कटौती दे बाद (धारा 23)। अतिरिक्त टैक्स इस रकम कन्नै ते इसदे बगैर तुंदे टैक्स दा फर्क ऐ, छूट (rebate), सरचार्ज ते सेस समेत।".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("हिसाब किस चाल्ली होंदा ऐ", [
            "बकाया कराया, जां बाद च वसूल होए दा डुब्बे दा कराया, उस टैक्स साल दी आमदनी ऐ जिस च पैसा थ्होआ, उस साल दी नेईं जिसदा कराया हा (आयकर अधिनियम, 2025 दी धारा 23(1), परानी 25A)।".format(P=_P, K=_K),
            "कुसै बिल दे बगैर {P} घटदा ऐ (धारा 23(3)); होर किश नेईं घटदा, नां करजे दा ब्याज, नां नगरपालिका टैक्स। बाकी {K} पर तुंदियें स्लैब दरें कन्नै टैक्स लगदा ऐ।".format(P=_P, K=_K),
            "संपत्ति हून तुंदी नेईं होऐ तां बी टैक्स तुंदे पर गै ऐ (धारा 23(2))। {P} कटौती नमीं व्यवस्था च बी थ्होंदी ऐ: धारा 202(2) इसगी नेईं हटांदी।".format(P=_P, K=_K),
        ]),
        ("एह् जांचो", [
            "नेईं थ्होए दा कराया उस साल दी आमदनी थमां तां गै बाह्‌र रौंह्‌दा ऐ जेकर आयकर नियम, 2026 दे नियम 21 दियां शर्तां पूरियां होन: सच्ची करायेदारी, करायेदार घर छोड़ी चुके दा होऐ जां उसगी कड्ढने दे कदम चुक्के गेदे होन, ते वसूली आस्तै कनूनी कदम चुक्के गेदे होन जां ओह् बेकार होन। जिस कराए पर उसलै टैक्स लग्गी चुके दा, उसगी फ्ही नेईं गिनो।".format(P=_P, K=_K),
            "एह् रकम अपनी रिटर्न दे Schedule HP च दस्सो, ते करायेदार दे भुगतान दे रिकार्ड ते अदालत जां समझौते दे कागज रक्खो।".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "देरी कन्नै थ्होए दा कराया",
    "Arrears of rent received":
        "थ्होए दा बकाया कराया",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "पिछली मुद्दत दा कराया जेह्‌ड़ा करायेदार नै देरी कन्नै दित्ता, जि'यां कराया बधने दे बाद दा बकाया",
    "Unpaid rent recovered":
        "वसूल होए दा डुब्बे दा कराया",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "ओह् कराया जेह्‌ड़ा कुसै पिछले साल दी आमदनी थमां डुब्बे दा मन्नियै छोड़ेआ हा ते हून बापस थ्होआ",
    "Do you still own the property?":
        "केह् संपत्ति अजें बी तुंदी ऐ?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "बेची दित्ती जां तोह्‌फे च देई दित्ती? फ्ही बी इस रकम पर टैक्स तुंदे पर गै लग्गग।",
    "Tax on rent received late":
        "देरी कन्नै थ्होए दे कराए पर टैक्स",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "टैक्स दिक्खने आस्तै थ्होए दा बकाया जां डुब्बे दा कराया भरो।",
    "Tax on this year’s rent":
        "इस साल दे कराए पर टैक्स",
    "With this rent, your tax for the year is the same in both regimes.":
        "इस कराए कन्नै, साल दा तुंदा टैक्स दौनें व्यवस्थाएं च बराबर ऐ।",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "संपत्ति हून तुंदी नेईं, फ्ही बी एह् रकम तुंदी गै आमदनी ऐ (धारा 23(2))।",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "इस रकम चा होर किश नेईं घटदा: नां करजे दा ब्याज, नां नगरपालिका टैक्स।",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "डुब्बे दा कराया इत्थें तां गै गिनो जेकर ओह् नियम 21 तैह्‌त कुसै पिछले साल दी आमदनी थमां बाह्‌र रक्खेआ गेआ हा। जेकर उसलै उस पर टैक्स लग्गी चुके दा हा, तां फ्ही नेईं गिनो।",
    "Received":
        "थ्होआ",
    "Arrears and unpaid rent recovered":
        "बकाया ते वसूल होए दा डुब्बे दा कराया",
    "Section 23(3), no bills needed":
        "धारा 23(3), बिल दी लोड़ नेईं",
    "Taxed as income from house property":
        "गृह संपत्ति थमां आमदनी दे रूप च टैक्स आह्‌ला",
    "Extra tax, new regime":
        "अतिरिक्त टैक्स, नमीं व्यवस्था",
    "Extra tax, old regime":
        "अतिरिक्त टैक्स, परानी व्यवस्था",
    "Without this rent":
        "इस कराए दे बगैर",
    "With this rent":
        "इस कराए कन्नै",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 घटाओ"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "गृह संपत्ति थमां आमदनी दे रूप च टैक्स आह्‌ला: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "टैक्स साल $2 च $1 थ्होए, $3 घटाइयै (धारा 23(3))। अतिरिक्त टैक्स: नमीं व्यवस्था च $4, परानी व्यवस्था च $5।"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "इस कराए कन्नै, साल दा तुंदा टैक्स नमीं व्यवस्था च $1 घट्ट ऐ।"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "इस कराए कन्नै, साल दा तुंदा टैक्स परानी व्यवस्था च $1 घट्ट ऐ।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "आयकर अधिनियम, 2025 दी धारा 23 इस रकम पर उस टैक्स साल च टैक्स लांदी ऐ जिस च एह् थ्होई, गृह संपत्ति थमां आमदनी दे रूप च, सिद्धी $1 कटौती दे बाद।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "आयकर अधिनियम, 2025 दी धारा 23 इस रकम पर उस टैक्स साल च टैक्स लांदी ऐ जिस च एह् थ्होई, गृह संपत्ति थमां आमदनी दे रूप च, सिद्धी $1 कटौती दे बाद। 2026-27 थमां पैह्‌लें दे टैक्स साल आस्तै इयै नियम आयकर अधिनियम, 1961 दी धारा 25A च ऐ।"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "टैक्स साल $1 दी तुंदी आमदनी च जोड़ेआ"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "इसदे कन्नै टैक्स $1, बगैर $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "देरी कन्नै थ्होए दा कराया $1, टैक्स साल $2: $4 घटाइयै $3 पर टैक्स। अतिरिक्त टैक्स $5 (नमीं व्यवस्था), $6 (परानी व्यवस्था)।"),
]
