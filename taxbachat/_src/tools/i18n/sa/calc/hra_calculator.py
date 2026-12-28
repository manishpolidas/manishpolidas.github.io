"""Sanskrit page sa/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.sa.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA गणकम्",
    title=f"HRA गणकं संस्कृते, {Y} | {C.SITE_NAME}",
    desc="गृहभाटकभत्तस्य (HRA) करमुक्तं भागं गणयतु: तिसृषु सीमासु या न्यूनतमा, पुरातन-नूतनव्यवस्थयोः तस्य प्रभावः च।",
    blurb="गृहभाटकभत्तस्य (HRA) करमुक्तः भागः, तेन कियान् करः रक्ष्यते च।",
    h1="HRA गणकम्",
    lede="मूलवेतनं, HRA, भाटकं च लिखतु, पश्यतु च भवतः गृहभाटकभत्तस्य कियान् भागः करमुक्तः, पुरातनव्यवस्थायां तेन कियान् करः रक्ष्यते च।",
    small="कल्पितं यत् वेतनं, HRA, भाटकं च भवता दत्तेषु मासेषु समं विभक्तानि, भवान् च निवासी। " + SHORT,
    secs=[("तिस्रः सीमाः", [
        "करमुक्तं HRA एतासु तिसृषु न्यूनतमं भवति: भवता प्राप्तं HRA; भाटकं न्यूनं मूलवेतन-DA इत्यस्य 10%; मूलवेतन-DA इत्यस्य 50% (मुम्बई, दिल्ली, कोलकाता, चेन्नई, बेङ्गलूरु, हैदराबाद, पुणे, अहमदाबाद इत्यत्र) अथवा 40% (अन्यत्र)।",
        "HRA इत्यस्य इयं करमुक्तिः केवलं पुरातनव्यवस्थायां प्राप्यते।",
        "वर्षे ₹1 लक्षात् अधिकं भाटकं चेत् नियोक्त्रे गृहस्वामिनः PAN देयम्।",
        "भाटकसन्धिपत्रं (rent agreement) भाटकपत्राणि वित्तकोषाभिलेखाः वा रक्षतु।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "पुरातनां नूतनां च व्यवस्थां तोलयतु",
    "Needs your gross salary":
        "भवतः सकलवेतनम् आवश्यकम्",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, परिवर्तितं वर्षस्य कस्यचित् भागस्य वा भाटकं, गृहस्वामी कः इति च, प्रमाणसूच्यै",
})
