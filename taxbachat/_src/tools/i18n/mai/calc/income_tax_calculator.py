"""Maithili page mai/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mai.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="आयकर कैलकुलेटर",
    title=f"आयकर कैलकुलेटर मैथिलीमे, {Y} | {C.SITE_NAME}",
    desc="दरमाहा आ आन आय भरू: पुरान आ नव, दुनू व्यवस्थामे अहाँक कर, कोन सस्त अछि आ TDS क बाद कतेक भरब बाँकी अछि।",
    blurb="सभ तरहक आयसँ दुनू व्यवस्थामे अहाँक कर, आ एखन कतेक भरब बाँकी अछि।",
    h1="आयकर कैलकुलेटर",
    lede="अपन दरमाहा आ बाँकी आय भरू, आ सालक कर नव आ पुरान व्यवस्थामे संग-संग देखू: कोन सस्त अछि, किएक, आ TDS क बाद एखन कतेक भरब बाँकी अछि। 2023-24 सँ 2026-27 धरिक लेल।",
    small="एक व्यक्ति लेल, पूरा सालक आँकड़ाक संग। पूँजीगत लाभ एहि सालक घाटाक बादक अछि। देरीसँ भरबाक सूद, आगाँ ल' जाओल घाटा आ खेतीक आय शामिल नहि अछि। " + SHORT,
    secs=[("ई कोना काज करैत अछि", [
        "अहाँक भरल आँकड़ासँ कर दुनू व्यवस्थामे अलग-अलग निकलैत अछि, आ जाहिमे कम हो से सबसँ ऊपर देखाइत अछि।",
        "नव व्यवस्थामे ₹75,000 क मानक कटौती आ ₹12 लाख धरिक करयोग्य आय पर छूट (rebate) भेटैत अछि; HRA आ 80C सन बेसीतर कटौती नहि भेटैत अछि।",
        "पुरान व्यवस्थामे HRA, 80C, 80D आ गृह ऋणक सूद सन कटौती भेटैत अछि।",
        "नीचाँक हिसाबमे प्रत्येक डेग देखाइत अछि, जाहिसँ अहाँ अपन Form 16 सँ मिलान क' सकी।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "जँ नियोक्ता एकरा 12 मासमे बाँटथि, तँ प्रति मास लगभग एतेक TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "जँ नियोक्ता एकरा 12 मासमे बाँटथि, तँ प्रति मास लगभग एतेक TDS (आ अहाँ हुनका बतौने छी जे अहाँकेँ पुरान व्यवस्था चाही)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "जँ अहाँक उमेर 60 वा बेसी अछि, अहाँ अनिवासी छी, वा कोनो आन साल चाही, तँ खोलू",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "अपन शेयर बिक्रीसँ निकालू",
    "Use this in the income tax calculator":
        "एकरा आयकर कैलकुलेटरमे प्रयोग करू",
    "Filled in from the other calculator.":
        "दोसर कैलकुलेटरसँ भरल गेल।",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "एहि खानामे पहिनेसँ एक आँकड़ा छल, तेँ हम ओकरा रहय देलहुँ। ई लाभ अपने जोड़ू:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 घुरि पाबय लेल $1 धरि रिटर्न भरू।"),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "आब आर किछु नहि भरबाक अछि। $1 धरि रिटर्न भरू।"),
]
