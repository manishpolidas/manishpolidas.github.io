"""Hindi break page hi/patent-royalty/ (chunk breaks_business_1). The words every break page shares, and build(), are
in presumptive_tax_for_professionals.py; the worked figure is in royalty_for_authors.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law
from tools.i18n.hi.breaks.royalty_for_authors import SUM_EN, SUM_HI

PAGE = {
    "A resident individual who holds an Indian patent as its inventor can deduct up to ₹3 lakh a year of royalty from it, in the old regime.":
        "जो निवासी व्यक्ति आविष्कारक के रूप में भारतीय पेटेंट रखता है, वह उसकी रॉयल्टी में से साल में ₹3 लाख तक घटा सकता है, पुरानी व्यवस्था में।",
    "on ₹3 lakh of patent royalty, at the 30% slab plus 4% cess": "₹3 लाख की पेटेंट रॉयल्टी पर, 30% स्लैब और 4% उपकर (cess) के हिसाब से",
    "Hold the patent yourself": "पेटेंट आपके अपने नाम हो",
    "You must be the true and first inventor (joint inventors count), with the patent registered under the Patents Act, 1970 on or after 1 April 2003.":
        "आपको असली और पहला आविष्कारक होना चाहिए (संयुक्त आविष्कारक भी गिने जाते हैं), और पेटेंट Patents Act, 1970 में 1 अप्रैल 2003 को या उसके बाद पंजीकृत होना चाहिए।",
    "Get the payer’s certificate": "भुगतान करने वाले का प्रमाणपत्र लें",
    "Form 37 (the old Form 10CCE), the licensee’s certificate of royalty paid.": "Form 37 (पुराना Form 10CCE), लाइसेंस लेने वाले का चुकाई गई रॉयल्टी का प्रमाणपत्र।",
    "Up to ₹3 lakh of royalty a year comes off your income.": "साल में ₹3 लाख तक की रॉयल्टी आपकी आय से घटती है।",
    "The patent registration": "पेटेंट का पंजीकरण",
    "Licence agreement and royalty statements": "लाइसेंस समझौता और रॉयल्टी के विवरण",
    "Royalty from abroad counts only if brought into India within six months of the year’s end.":
        "विदेश से मिली रॉयल्टी तभी गिनी जाती है जब वह साल ख़त्म होने के छह महीने के अंदर भारत लाई जाए।",
    "Section 152 of the Income-tax Act, 2025 (Income Tax Department)": "आयकर अधिनियम, 2025 की धारा 152 (आयकर विभाग)",
    "Up to ₹93,600 a year on ₹3 lakh of patent royalty, at the 30% slab plus 4% cess. " + SUM_EN:
        "₹3 लाख की पेटेंट रॉयल्टी पर साल में ₹93,600 तक, 30% स्लैब और 4% उपकर (cess) के हिसाब से। " + SUM_HI,
}
PAGE.update(law("80RRB", "152"))

E, W, P = build(PAGE)
