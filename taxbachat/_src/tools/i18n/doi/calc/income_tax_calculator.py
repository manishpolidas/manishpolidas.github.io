"""Dogri page doi/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.doi.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="इन्कम टैक्स कैलकुलेटर",
    title=f"इन्कम टैक्स कैलकुलेटर डोगरी च, {Y} | {C.SITE_NAME}",
    desc="तनखाह ते दूई आमदनी पाओ: परानी ते नमीं, दौनें व्यवस्थाएं च तुंदा टैक्स, केह्ड़ी सस्ती ऐ ते TDS दे बाद किन्ना भरना बाकी ऐ।",
    blurb="हर चाल्ली दी आमदनी थमां दौनें व्यवस्थाएं च तुंदा टैक्स, ते अजें किन्ना भरना बाकी ऐ।",
    h1="इन्कम टैक्स कैलकुलेटर",
    lede="अपनी तनखाह ते बाकी आमदनी पाओ, ते साल दा टैक्स नमीं ते परानी व्यवस्था च कन्नै-कन्नै दिक्खो: केह्ड़ी सस्ती ऐ, कीऽ, ते TDS दे बाद अजें किन्ना भरना बाकी ऐ। 2023-24 थमां 2026-27 तगर आस्तै।",
    small="इक व्यक्ति आस्तै, पूरे साल दे आंकड़ें कन्नै। पूंजीगत लाभ इस साल दे घाटें दे बाद दे न। चिरें भरने दा ब्याज, अग्गें लैते गेदे घाटे ते खेती दी आमदनी शामिल नेईं न। " + SHORT,
    secs=[("एह् कियां कम्म करदा ऐ", [
        "तुंदे पाए आंकड़ें थमां टैक्स दौनें व्यवस्थाएं च बक्खरा-बक्खरा निकलदा ऐ, ते जिस च घट्ट होऐ ओह् सारें शा उप्पर लभदा ऐ।",
        "नमीं व्यवस्था च ₹75,000 दी मानक कटौती ते ₹12 लाख तगर दी टैक्स जोग आमदनी पर छूट (rebate) मिलदी ऐ; HRA ते 80C जनेही मते सारे कटौतियां नेईं मिलदियां।",
        "परानी व्यवस्था च HRA, 80C, 80D ते होम लोन दा ब्याज जनेही कटौतियां मिलदी न।",
        "थल्लै दे हिसाब च हर कदम लभदा ऐ, तां जे तुस अपने Form 16 थमां मिलान करी सकन।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "जेकर नियोक्ता इसगी 12 म्हीनें च बंडै, तां हर म्हीनै लगभग इन्ना TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "जेकर नियोक्ता इसगी 12 म्हीनें च बंडै, तां हर म्हीनै लगभग इन्ना TDS (ते तुसें उ’नेंगी दस्सेआ ऐ जे तुसें गी परानी व्यवस्था चाहिदी ऐ)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "जेकर तुंदी उमर 60 जां बद्ध ऐ, तुस अनिवासी ओ, जां कोई होर साल चाहिदा ऐ, तां खोह्‌लो",
})
