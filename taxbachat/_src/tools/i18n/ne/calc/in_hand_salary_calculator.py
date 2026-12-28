"""Nepali page hi/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ne.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="हातमा आउने तलब",
    title=f"इन-ह्यान्ड तलब क्याल्कुलेटर नेपालीमा, {Y} | {C.SITE_NAME}",
    desc="वार्षिक CTC हाल्नुहोस् र हेर्नुहोस् कि PF, पेसागत कर र आयकर कटेपछि हरेक महिना बैंक खातामा कति आउँछ, दुवै कर व्यवस्थामा।",
    blurb="वार्षिक CTC बाट हरेक महिना हातमा आउने तलब, दुवै कर व्यवस्थामा।",
    h1="इन-ह्यान्ड तलब क्याल्कुलेटर",
    lede="आफ्नो वार्षिक CTC हाल्नुहोस्, र हेर्नुहोस् कि PF, पेसागत कर र आयकर कटेपछि हरेक महिना तपाईंको बैंक खातामा कति आउँछ, नयाँ र पुरानो, दुवै व्यवस्थामा।",
    small="तपाईंको कर वर्षको करलाई 12 महिनामा बराबर बाँडेर निकालिएको हो, निश्चित तलबमा मात्र। तपाईं बासिन्दा हुनुहुन्छ, 60 भन्दा कम उमेरको हुनुहुन्छ, र यो जागिरबाहेक कुनै आय छैन भन्ने मानिएको छ। " + SHORT,
    secs=[("यो कसरी काम गर्छ", [
        "CTC भनेको कम्पनीले वर्षभरिमा तपाईंमाथि खर्च गर्ने कुल रकम हो। यसमा रोजगारदाताको PF र ग्र्याच्युटी पनि हुन सक्छ, जुन तपाईंको हातमा आउँदैन।",
        "निश्चित तलबबाट तपाईंको आफ्नै PF, पेसागत कर र आयकर (TDS) घट्छ, र बाँकी रहेको महिनाको इन-ह्यान्ड तलब हो।",
        "परिवर्तनशील तलब (बोनस, इन्सेन्टिभ) महिनाको अङ्कमा गनिँदैन; त्यो पाएपछि माथिबाट थपिन्छ।",
        "अन्तिम कुरा तपाईंको तलब पर्ची (payslip) कै हो: रोजगारदाताले केही महिनामा बढी TDS काट्न सक्छन्।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "परिवर्तनशील तलब, मूल तलब, PF, भाडा वा पुरानो व्यवस्था। यीमध्ये कुनै लागू भए खोल्नुहोस्",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "मेरो तलब पर्ची (payslip) सँग मिलाउनुहोस्",
})
