"""Maithili page mai/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="बकाया भाड़ा पर कर".format(P=_P, K=_K),
    title="बकाया भाड़ा पर कर कैलकुलेटर (धारा 23, पुरान 25A), मैथिलीमे".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="भाड़ादारसँ पुरान बकाया भाड़ा वा डूबल भाड़ा घुरि कऽ भेटल? सोझ {P} कटौतीक बाद करयोग्य {K} भाग आ दुनू व्यवस्थामे अतिरिक्त कर देखू।".format(P=_P, K=_K),
    blurb="पुरान बकाया वा डूबल भाड़ा घुरि कऽ भेटल? {P} घटा कऽ करयोग्य भाग आ प्रत्येक व्यवस्थामे अतिरिक्त कर देखू।".format(P=_P, K=_K),
    h1="बकाया भाड़ा पर कर कैलकुलेटर".format(P=_P, K=_K),
    lede="ओहि मकान मालिक लेल जिनका पुरान भाड़ा देरीसँ भेटैत छनि: भाड़ा बढ़ला वा झगड़ाक बादक बकाया, वा जे भाड़ा डूबल मानि छोड़ि देने रही आ बादमे वसूल भेल। रकम आ अपन आन आय भरू, आ देखू जे कतेक पर कर लागत आ प्रत्येक व्यवस्थामे कतेक अतिरिक्त कर बनत।".format(P=_P, K=_K),
    small="जाहि कर वर्षमे पाइ भेटल ओही वर्षमे एहि रकम पर कर लगैत अछि, गृह संपत्तिसँ आयक रूपमे, सोझ {P} कटौतीक बाद (धारा 23)। अतिरिक्त कर एहि रकमक संग आ बिना अहाँक करक अंतर अछि, छूट (rebate), अधिभार आ सेस सहित।".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("हिसाब कोना होइत अछि", [
            "बकाया भाड़ा, वा बादमे वसूल भेल डूबल भाड़ा, ओहि कर वर्षक आय अछि जाहिमे पाइ भेटल, ओहि वर्षक नहि जकर भाड़ा छल (आयकर अधिनियम, 2025 क धारा 23(1), पुरान 25A)।".format(P=_P, K=_K),
            "बिना कोनो बिलक {P} घटैत अछि (धारा 23(3)); आर किछु नहि घटैत अछि, ने ऋणक सूद, ने नगरपालिका कर। बाँकी {K} पर अहाँक स्लैब दरसँ कर लगैत अछि।".format(P=_P, K=_K),
            "संपत्ति आब अहाँक नहि हो तैयो कर अहीं पर अछि (धारा 23(2))। {P} कटौती नव व्यवस्थामे सेहो भेटैत अछि: धारा 202(2) एकरा नहि हटबैत अछि।".format(P=_P, K=_K),
        ]),
        ("ई जाँचू", [
            "नहि भेटल भाड़ा ओहि वर्षक आयसँ तखने बाहर रहैत अछि जखन आयकर नियम, 2026 क नियम 21 क शर्त पूरा हो: सत्त भाड़ादारी, भाड़ादार घर छोड़ि देने हो वा ओकरा हटेबाक डेग उठाओल गेल हो, आ वसूली लेल कानूनी डेग उठाओल गेल हो वा बेकार हो। जाहि भाड़ा पर तखने कर लागि चुकल, ओकरा फेर नहि गनू।".format(P=_P, K=_K),
            "ई रकम अपन रिटर्नक Schedule HP मे देखाउ, आ भाड़ादारक भुगतानक रिकॉर्ड आ कोर्ट वा समझौताक कागज राखू।".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "देरीसँ भेटल भाड़ा",
    "Arrears of rent received":
        "भेटल बकाया भाड़ा",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "पछिला अवधिक भाड़ा जे भाड़ादार देरीसँ देलक, जेना भाड़ा बढ़लाक बादक बकाया",
    "Unpaid rent recovered":
        "वसूल भेल डूबल भाड़ा",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "ओ भाड़ा जे कोनो पछिला वर्षक आयसँ डूबल मानि छोड़ने रही आ आब घुरि कऽ भेटल",
    "Do you still own the property?":
        "की संपत्ति एखनो अहाँक अछि?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "बेचि देलहुँ वा उपहारमे दऽ देलहुँ? तैयो एहि रकम पर कर अहीं पर लागत।",
    "Tax on rent received late":
        "देरीसँ भेटल भाड़ा पर कर",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "कर देखबाक लेल भेटल बकाया वा डूबल भाड़ा भरू।",
    "Tax on this year’s rent":
        "एहि सालक भाड़ा पर कर",
    "With this rent, your tax for the year is the same in both regimes.":
        "एहि भाड़ाक संग, सालक अहाँक कर दुनू व्यवस्थामे बराबर अछि।",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "संपत्ति आब अहाँक नहि अछि, तैयो ई रकम अहींक आय अछि (धारा 23(2))।",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "एहि रकमसँ आर किछु नहि घटैत अछि: ने ऋणक सूद, ने नगरपालिका कर।",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "डूबल भाड़ा एतय तखने गनू जखन ओ नियम 21 क अंतर्गत कोनो पछिला वर्षक आयसँ बाहर राखल गेल हो। जँ तखने ओहि पर कर लागि चुकल छल, तँ फेर नहि गनू।",
    "Received":
        "भेटल",
    "Arrears and unpaid rent recovered":
        "बकाया आ वसूल भेल डूबल भाड़ा",
    "Section 23(3), no bills needed":
        "धारा 23(3), बिलक आवश्यकता नहि",
    "Taxed as income from house property":
        "गृह संपत्तिसँ आयक रूपमे करयोग्य",
    "Extra tax, new regime":
        "अतिरिक्त कर, नव व्यवस्था",
    "Extra tax, old regime":
        "अतिरिक्त कर, पुरान व्यवस्था",
    "Without this rent":
        "एहि भाड़ाक बिना",
    "With this rent":
        "एहि भाड़ाक संग",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 घटाउ"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "गृह संपत्तिसँ आयक रूपमे करयोग्य: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "कर वर्ष $2 मे $1 भेटल, $3 घटा कऽ (धारा 23(3))। अतिरिक्त कर: नव व्यवस्थामे $4, पुरान व्यवस्थामे $5।"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "एहि भाड़ाक संग, सालक अहाँक कर नव व्यवस्थामे $1 कम अछि।"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "एहि भाड़ाक संग, सालक अहाँक कर पुरान व्यवस्थामे $1 कम अछि।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "आयकर अधिनियम, 2025 क धारा 23 एहि रकम पर ओहि कर वर्षमे कर लगबैत अछि जाहिमे ई भेटल, गृह संपत्तिसँ आयक रूपमे, सोझ $1 कटौतीक बाद।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "आयकर अधिनियम, 2025 क धारा 23 एहि रकम पर ओहि कर वर्षमे कर लगबैत अछि जाहिमे ई भेटल, गृह संपत्तिसँ आयक रूपमे, सोझ $1 कटौतीक बाद। 2026-27 सँ पहिलुक कर वर्ष लेल यैह नियम आयकर अधिनियम, 1961 क धारा 25A मे अछि।"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "कर वर्ष $1 क अहाँक आयमे जोड़ल गेल"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "एकर संग कर $1, बिना $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "देरीसँ भेटल भाड़ा $1, कर वर्ष $2: $4 घटा कऽ $3 पर कर। अतिरिक्त कर $5 (नव व्यवस्था), $6 (पुरान व्यवस्था)।"),
]
