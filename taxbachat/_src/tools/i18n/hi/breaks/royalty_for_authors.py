"""Hindi break page hi/royalty-for-authors/ (chunk breaks_business_1). The words every break page shares, and build(),
are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

# The worked figure, shared with patent-royalty (only the kind of royalty differs).
SUM_EN = ("The sum: ₹3,00,000 × 31.2%, the 30% slab plus 4% cess = ₹93,600. In the 20% slab it would be ₹62,400, and in the 5% "
          "slab ₹15,600, or nothing if the rebate already clears your tax. What it saves you depends on your income and the rest "
          "of your return.")
SUM_HI = ("हिसाब: ₹3,00,000 × 31.2%, यानी 30% स्लैब और 4% उपकर (cess) = ₹93,600। 20% स्लैब में यह ₹62,400 होगा, और 5% स्लैब में "
          "₹15,600, या कुछ नहीं अगर छूट (rebate) से आपका कर पहले ही शून्य हो जाता है। असली बचत आपकी आय और आपके बाक़ी रिटर्न पर निर्भर है।")

PAGE = {
    "A resident author can deduct up to ₹3 lakh of royalty from a literary, artistic or scientific book each year, in the old regime.":
        "निवासी लेखक साहित्यिक, कलात्मक या वैज्ञानिक किताब की रॉयल्टी में से हर साल ₹3 लाख तक घटा सकता है, पुरानी व्यवस्था में।",
    "on ₹3 lakh of royalty, at the 30% slab plus 4% cess": "₹3 लाख की रॉयल्टी पर, 30% स्लैब और 4% उपकर (cess) के हिसाब से",
    "Check the book qualifies": "देखें कि किताब योग्य है",
    "Literary, artistic and scientific works count. School textbooks, guides, journals, magazines and similar publications don’t.":
        "साहित्यिक, कलात्मक और वैज्ञानिक रचनाएँ गिनी जाती हैं। स्कूल की पाठ्यपुस्तकें, गाइड, जर्नल, पत्रिकाएँ और ऐसे प्रकाशन नहीं।",
    "Get the publisher’s certificate": "प्रकाशक का प्रमाणपत्र लें",
    "Form 36 (the old Form 10CCD), the certificate of royalty paid.": "Form 36 (पुराना Form 10CCD), चुकाई गई रॉयल्टी का प्रमाणपत्र।",
    "Up to ₹3 lakh of royalty comes off your income each year.": "हर साल ₹3 लाख तक की रॉयल्टी आपकी आय से घटती है।",
    "Royalty statements and the publisher’s certificate in Form 36": "रॉयल्टी के विवरण और Form 36 में प्रकाशक का प्रमाणपत्र",
    "Royalty that isn’t a lump sum counts only up to 15% of the value of books sold in the year.":
        "जो रॉयल्टी एकमुश्त नहीं है, वह साल में बिकी किताबों के मूल्य के 15% तक ही गिनी जाती है।",
    "Royalty from abroad counts only if brought into India within six months of the year’s end.":
        "विदेश से मिली रॉयल्टी तभी गिनी जाती है जब वह साल ख़त्म होने के छह महीने के अंदर भारत लाई जाए।",
    "Section 151 of the Income-tax Act, 2025 (Income Tax Department)": "आयकर अधिनियम, 2025 की धारा 151 (आयकर विभाग)",
    "Up to ₹93,600 a year on ₹3 lakh of royalty, at the 30% slab plus 4% cess. " + SUM_EN:
        "₹3 लाख की रॉयल्टी पर साल में ₹93,600 तक, 30% स्लैब और 4% उपकर (cess) के हिसाब से। " + SUM_HI,
}
PAGE.update(law("80QQB", "151"))

E, W, P = build(PAGE)
