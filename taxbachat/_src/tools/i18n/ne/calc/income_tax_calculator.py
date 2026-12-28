"""Nepali page hi/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ne.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="आयकर क्याल्कुलेटर",
    title=f"आयकर क्याल्कुलेटर नेपालीमा, {Y} | {C.SITE_NAME}",
    desc="तलब र अन्य आय हाल्नुहोस्: पुरानो र नयाँ, दुवै व्यवस्थामा तपाईंको कर, कुन सस्तो छ र TDS पछि कति तिर्न बाँकी छ।",
    blurb="हर किसिमको आयबाट दुवै व्यवस्थामा तपाईंको कर, र अझै कति तिर्न बाँकी छ।",
    h1="आयकर क्याल्कुलेटर",
    lede="आफ्नो तलब र अन्य आय हाल्नुहोस्, र वर्षको कर नयाँ र पुरानो व्यवस्थामा सँगसँगै हेर्नुहोस्: कुन सस्तो छ, किन, र TDS पछि अझै कति तिर्न बाँकी छ। 2023-24 देखि 2026-27 सम्मका लागि।",
    small="एक व्यक्तिका लागि, पूरा वर्षका अङ्कसहित। पुँजीगत लाभ यस वर्षको घाटापछिका हुन्। ढिलो तिर्दाको ब्याज, अगाडि सारिएका घाटा र खेतीको आय समावेश छैनन्। " + SHORT,
    secs=[("यो कसरी काम गर्छ", [
        "तपाईंले हालेका अङ्कबाट कर दुवै व्यवस्थामा छुट्टाछुट्टै निकालिन्छ, र जसमा कम हुन्छ त्यो सबैभन्दा माथि देखिन्छ।",
        "नयाँ व्यवस्थामा ₹75,000 को मानक कटौती र ₹12 लाखसम्मको करयोग्य आयमा छुट (rebate) पाइन्छ; HRA र 80C जस्ता धेरैजसो कटौती पाइँदैनन्।",
        "पुरानो व्यवस्थामा HRA, 80C, 80D र घर ऋणको ब्याज जस्ता कटौती पाइन्छन्।",
        "तलको हिसाबमा हरेक चरण देखिन्छ, ताकि तपाईं आफ्नो Form 16 सँग मिलाउन सक्नुहुन्छ।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "रोजगारदाताले 12 महिनामा बाँडे, हरेक महिना लगभग यति TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "रोजगारदाताले 12 महिनामा बाँडे, हरेक महिना लगभग यति TDS (र तपाईंले उनलाई पुरानो व्यवस्था चाहिन्छ भनेर जानकारी दिनुभएको छ)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "तपाईंको उमेर 60 वा बढी भए, तपाईं गैर-बासिन्दा भए, वा अर्को वर्ष चाहिए खोल्नुहोस्",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "आफ्नो सेयर बिक्रीबाट निकाल्नुहोस्",
    "Use this in the income tax calculator":
        "यसलाई आयकर क्याल्कुलेटरमा प्रयोग गर्नुहोस्",
    "Filled in from the other calculator.":
        "अर्को क्याल्कुलेटरबाट भरिएको हो।",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "यो कोठामा पहिल्यै एउटा अङ्क थियो, त्यसैले हामीले त्यसलाई रहन दियौँ। यो लाभ आफैँ जोड्नुहोस्:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 फिर्ता पाउन $1 सम्म रिटर्न भर्नुहोस्।"),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "अब तिर्न केही बाँकी छैन। $1 सम्म रिटर्न भर्नुहोस्।"),
]
