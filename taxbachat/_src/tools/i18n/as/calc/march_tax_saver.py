"""Assamese page as/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from ..ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 মাৰ্চৰ আগতে কৰ সঞ্চয়",
    title=f"31 মাৰ্চৰ আগতে 80C আৰু কৰ সঞ্চয়, অসমীয়াত | {C.SITE_NAME}",
    desc="চাওক 80C, 80D আৰু NPS ত এতিয়াও কিমান সুবিধা বাকী আছে, নিদিলে কিমান কৰ যায়, আৰু পূৰণ কৰাটো পুৰণি ব্যৱস্থাত লাভজনক নে নহয়।",
    blurb="80C, 80D আৰু NPS ত বাকী থকা সুবিধা, আৰু নিদিলে কৰৰ লোকচান।",
    h1="31 মাৰ্চৰ আগৰ কৰ সঞ্চয় (80C সহ)",
    lede=f"কৰ বৰ্ষ {Y} ৰ বাবে ইতিমধ্যে যি বিনিয়োগ কৰিছে সেয়া দিয়ক। এই পৃষ্ঠাই প্ৰতিটো সীমাত বাকী থকা সুবিধা, প্ৰতিটো খালী ঠাইৰ বাবে কৰৰ লোকচান, আৰু এইবোৰ পূৰণ কৰিলে পুৰণি ব্যৱস্থা সঁচাকৈ লাভজনক হয় নে নহয় দেখুৱায়।",
    small=f"দৰমহাৰ আয় থকা নিবাসী ব্যক্তিৰ বাবে, কৰ বৰ্ষ {Y}। দিনৰ গণনা আপোনাৰ ডিভাইচৰ তাৰিখৰ পৰা হয়। " + SHORT,
    secs=[("মনত ৰাখক", [
        "80C ৰ সীমা ₹1.5 লাখ আৰু ইয়াত EPF, PPF, ELSS, জীৱন বীমা, ল’ৰা-ছোৱালীৰ টিউচন মাচুল আৰু গৃহ ঋণৰ মূল ধন গণনা হয়। 80D আৰু NPS ৰ সুবিধা সুকীয়া।",
        "এই সকলোবোৰ কৰ্তন কেৱল পুৰণি ব্যৱস্থাতহে পোৱা যায়। নতুন ব্যৱস্থা সস্তা হ’লে কেৱল কৰ বচাবলৈ বিনিয়োগ কৰাৰ কোনো লাভ নাই।",
        "কেৱল কৰৰ বাবে এনে বিনিয়োগ নকৰিব যাৰ লক-ইন আপুনি সহিব নোৱাৰে।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, গৃহঋণ, স্বাস্থ্য প্ৰিমিয়াম, NPS, বয়স। ইয়াৰ যিকোনো এটাই উত্তৰ সলাব পাৰে",
})
