"""Bodo page brx/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.brx.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="आय खाजना कैलकुलेटर",
    title=f"आय खाजना कैलकुलेटर बड़ो रावआव, {Y} | {C.SITE_NAME}",
    desc="दरमाहा आरो गुबुन आय लिर: गोजाम आरो गोदान, मोननै बेबस्थायावबो नोंथांनि खाजना, माबेयाव खम आरो TDS नि उनाव बेसेबां होनो बाकि दं।",
    blurb="गासै रोखोमनि आयनिफ्राय मोननै बेबस्थायाव नोंथांनि खाजना, आरो दासिम बेसेबां होनो बाकि।",
    h1="आय खाजना कैलकुलेटर",
    lede="नोंथांनि दरमाहा आरो गुबुन आय लिर, आरो बोसोरनि खाजनाखौ गोदान आरो गोजाम बेबस्थायाव सरासरि नाय: माबेयाव खम, मानो, आरो TDS नि उनाव दासिम बेसेबां होनो बाकि। 2023-24 निफ्राय 2026-27 सिम।",
    small="मोनसे मानसिनि थाखाय, गोटै बोसोरनि अनजिमाफोरजों। केपिटेल गेइनफोरा बे बोसोरनि लोकसाननि उनावनि। देरि खालामनायनि सुद, सिगांनि बोसोरनिफ्राय लाबोनाय लोकसान आरो आबादनि आय बेयाव हाबाखा। " + SHORT,
    secs=[("बेयो माबोरै हाबा मावो", [
        "नोंथांनि लिरनाय अनजिमाफोरनिफ्राय खाजनाखौ मोननै बेबस्थायाव गुबुन गुबुनै हिसाब खालामो, आरो जेबेयाव खम बेखौ गासैनिख्रुइ सायाव दिन्थियो।",
        "गोदान बेबस्थायाव ₹75,000 नि स्टेन्डार्ड डिडाकसन आरो ₹12 लाख सिम खाजना गोनां आयआव रिबेट (rebate) मोनो; HRA आरो 80C बादि गोबां डिडाकसन मोनाखै।",
        "गोजाम बेबस्थायाव HRA, 80C, 80D आरो न धारनि सुद बादि डिडाकसनफोर मोनो।",
        "गाहायनि हिसाबआव आगान फ्रोमबो दिन्थियो, जाहाते नोंथांनि Form 16 जों रुजु खालामनो हायो।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "हाबा होग्राया बेखौ 12 दानाव रानोब्ला, मोनफ्रोम दानाव एसेबां TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "हाबा होग्राया बेखौ 12 दानाव रानोब्ला, मोनफ्रोम दानाव एसेबां TDS (आरो नोंथाङा गोजाम बेबस्था नागिरो होनना बिथांखौ खोन्थाबाय)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "नोंथांनि बैसोआ 60 एबा बांसिन जाब्ला, नोंथाङा थाग्रा नङा (non-resident) जाब्ला, एबा गुबुन बोसोर नांगौब्ला खुलि",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "नोंथांनि शेयार फाननायनिफ्राय दिहुन",
    "Use this in the income tax calculator":
        "बेखौ आय खाजना कैलकुलेटराव बाहाय",
    "Filled in from the other calculator.":
        "गुबुन कैलकुलेटरनिफ्राय आबुं खालामबाय।",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "बे खोथायाव सिगांनिफ्रायनो मोनसे अनजिमा दंमोन, बेनिखायनो जों बेखौ दोनबाय। बे मुनाफाखौ गावनो दाजाब:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 फिन मोननो थाखाय $1 सिम रिटार्न फाइल खालाम।"),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "आरो मा मा होनो गैया। $1 सिम रिटार्न फाइल खालाम।"),
]
