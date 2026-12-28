"""Sanskrit page sa/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.sa.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="अग्रिमकरगणकम्",
    title=f"अग्रिमकरगणकं संस्कृते, {Y} | {C.SITE_NAME}",
    desc="वार्षिककरं लिखतु पश्यतु च अग्रिमकरस्य (advance tax) प्रत्येकः किस्तः कदा कियान् च देयः, विलम्बे 234C व्याजः कियान् भविष्यति च।",
    blurb="अग्रिमकरस्य प्रत्येकः किस्तः, तस्य तिथिः, विलम्बे व्याजः च।",
    h1="अग्रिमकरगणकम्",
    lede="वार्षिकं स्वकरं लिखतु, अथवा आयात् गणयतु, पश्यतु च अग्रिमकरस्य प्रत्येकः किस्तः कदा कियान् च देयः, अद्यावधि भुगतानं कियत्, विलम्बे व्याजः कियान् भविष्यति च।",
    small="कल्पितं यत् वार्षिककरस्य भवतः अनुमानं सम्यक्; आयः परिवर्तते चेत् पुनः गणयतु अग्रिमकिस्तं च परिवर्तयतु। " + SHORT,
    secs=[("किस्ताः तिथयः च", [
        "येषां TDS TCS च अनन्तरं वार्षिकः करः ₹10,000 तदधिकः वा भवति, तैः अग्रिमकरः देयः।",
        "किस्ताः 15 जून (15%), 15 सितंबर (45%), 15 दिसंबर (75%), 15 मार्च (100%) च पर्यन्तम्।",
        "60 वर्षाणि तदधिकं वा वयस्कैः निवासिभिः, येषां व्यापारिकः आयः नास्ति, अग्रिमकरः न देयः।",
        "अनुमानितायवन्तः (presumptive) सम्पूर्णम् अग्रिमकरं 15 मार्च पर्यन्तम् एकवारं दातुं शक्नुवन्ति।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "आयकरस्य ई-फाइलिंग-पोर्टल इत्यत्र ई-पे टैक्स (e-Pay Tax) उद्घाटयतु।",
    "Pay, then keep the challan: you enter it in your return.":
        "ददातु, ततः चालानं रक्षतु: तत् विवरणपत्रे लेखनीयम्।",
    "300, self-assessment tax":
        "300, स्वमूल्याङ्कनकरः (self-assessment tax)",
    "100, advance tax":
        "100, अग्रिमकरः (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 कथं दातव्यम्"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "चालान ITNS 280N, करवर्षं $1, माइनर हेड (minor head) $2 च चिनोतु।"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "चालान ITNS 280N, करवर्षं $1, माइनर हेड (minor head) $2 च चिनोतु। व्याजं $3 योजयतु: आहत्य $4।"),
]
