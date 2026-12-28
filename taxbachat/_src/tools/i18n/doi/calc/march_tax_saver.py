"""Dogri page doi/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.doi.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 मार्च शा पैह्लें टैक्स बचत",
    title=f"31 मार्च शा पैह्लें 80C ते टैक्स बचत, डोगरी च | {C.SITE_NAME}",
    desc="दिक्खो जे 80C, 80D ते NPS च अजें किन्नी गुंजाइश बची ऐ, नेईं भरने थमां किन्ना करी जंदा ऐ, ते भरना परानी व्यवस्था च फायदेमंद ऐ जां नेईं।",
    blurb="80C, 80D ते NPS च बची गुंजाइश, ते नेईं भरने थमां टैक्स दा नुकसान।",
    h1="31 मार्च शा पैह्लें दी टैक्स बचत (80C समेत)",
    lede=f"टैक्स साल {Y} आस्तै जेह्ड़ा पैह्लें गै लाई चुके न ओह् पाओ। एह् सफा हर सीमा च बची गुंजाइश, हर खाल्ली थाह्र थमां टैक्स दा नुकसान, ते एह् दसदा ऐ जे इनेंगी भरने थमां परानी व्यवस्था वाकई फायदे च औंदी ऐ जां नेईं।",
    small=f"तनखाह दी आमदनी आह्ले निवासी व्यक्ति आस्तै, टैक्स साल {Y}। गिनदी तुंदे डिवाइस दी तरीक थमां होंदी ऐ। " + SHORT,
    secs=[("ध्यान रक्खो", [
        "80C दी सीमा ₹1.5 लाख ऐ ते उस च EPF, PPF, ELSS, जीवन बीमा, बच्चें दी ट्यूशन फीस ते होम लोन दी मूल राशि गिनी जंदी न। 80D ते NPS दी गुंजाइश बक्खरा ऐ।",
        "एह् सारी कटौतियां सिर्फ परानी व्यवस्था च मिलदी न। नमीं व्यवस्था सस्ती होऐ तां सिर्फ टैक्स बचाने आस्तै निवेश करने दा कोई फायदा नेईं।",
        "सिर्फ टैक्स आस्तै ऐसा निवेश नेईं करो जिसदी लॉक-इनें तुस झेल नेईं सकन।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, होम लोन, हेल्थ प्रीमियम, NPS, उमर। इंदे चा कोई बी जवाब बदली सकदा ऐ",
})
