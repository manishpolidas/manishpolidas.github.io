"""Maithili page mai/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.mai.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 मार्चसँ पहिने कर बचत",
    title=f"31 मार्चसँ पहिने 80C आ कर बचत, मैथिलीमे | {C.SITE_NAME}",
    desc="देखू जे 80C, 80D आ NPS मे एखन कतेक गुंजाइश बाँचल अछि, नहि भरलासँ कतेक कर जाइत अछि, आ भरब पुरान व्यवस्थामे फायदाक अछि वा नहि।",
    blurb="80C, 80D आ NPS मे बाँचल गुंजाइश, आ नहि भरलासँ करक नोकसान।",
    h1="31 मार्चसँ पहिनेक कर बचत (80C सहित)",
    lede=f"कर वर्ष {Y} लेल जे पहिनहि लगा चुकल छी से भरू। ई पन्ना प्रत्येक सीमामे बाँचल गुंजाइश, प्रत्येक खाली जगहसँ करक नोकसान, आ ई देखबैत अछि जे एकरा भरलासँ पुरान व्यवस्था सत्ते फायदामे अबैत अछि वा नहि।",
    small=f"दरमाहाक आय बला निवासी व्यक्ति लेल, कर वर्ष {Y}। गिनती अहाँक डिवाइसक तारीखसँ होइत अछि। " + SHORT,
    secs=[("ध्यान राखू", [
        "80C क सीमा ₹1.5 लाख अछि आ ओहिमे EPF, PPF, ELSS, जीवन बीमा, बच्चा सभक ट्यूशन फीस आ गृह ऋणक मूल राशि गनल जाइत अछि। 80D आ NPS क गुंजाइश अलग अछि।",
        "ई सभ कटौती मात्र पुरान व्यवस्थामे भेटैत अछि। नव व्यवस्था सस्त हो तँ मात्र कर बचेबाक लेल निवेश करबाक कोनो फायदा नहि।",
        "मात्र करक लेल एहन निवेश नहि करू जकर लॉक-इन अहाँ नहि सहि सकी।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, होम लोन, हेल्थ प्रीमियम, NPS, उमेर। एहिमे सँ कोनो उत्तर बदलि सकैत अछि",
})
