"""Nepali page hi/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ne.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 मार्चअघि कर बचत",
    title=f"31 मार्चअघि 80C र कर बचत, नेपालीमा | {C.SITE_NAME}",
    desc="हेर्नुहोस् कि 80C, 80D र NPS मा अझै कति ठाउँ बाँकी छ, नभर्दा कति कर जान्छ, र भर्नु पुरानो व्यवस्थामा फाइदाजनक छ कि छैन।",
    blurb="80C, 80D र NPS मा बाँकी ठाउँ, र नभर्दा करमा घाटा।",
    h1="31 मार्चअघिको कर बचत (80C सहित)",
    lede=f"कर वर्ष {Y} का लागि पहिल्यै लगाइसकेको रकम हाल्नुहोस्। यो पेजले हरेक सीमामा बाँकी ठाउँ, हरेक खाली ठाउँबाट करमा घाटा, र यी भर्दा पुरानो व्यवस्था साँच्चै फाइदामा आउँछ कि आउँदैन देखाउँछ।",
    small=f"तलबको आय भएका बासिन्दा व्यक्तिका लागि, कर वर्ष {Y}। गन्ती तपाईंको डिभाइसको मितिबाट हुन्छ। " + SHORT,
    secs=[("ध्यान दिनुहोस्", [
        "80C को सीमा ₹1.5 लाख हो र यसमा EPF, PPF, ELSS, जीवन बीमा, बालबालिकाको ट्युसन शुल्क र घर ऋणको साँवा गनिन्छन्। 80D र NPS को ठाउँ छुट्टै छ।",
        "यी सबै कटौती पुरानो व्यवस्थामा मात्र पाइन्छन्। नयाँ व्यवस्था सस्तो छ भने कर बचाउन मात्र लगानी गर्नुको कुनै फाइदा छैन।",
        "कर बचाउन मात्र यस्तो लगानी नगर्नुहोस् जसको लक-इन तपाईं सहन सक्नुहुन्न।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, घर ऋण, स्वास्थ्य प्रिमियम, NPS, उमेर। यीमध्ये कुनैले पनि उत्तर बदल्न सक्छ",
})
