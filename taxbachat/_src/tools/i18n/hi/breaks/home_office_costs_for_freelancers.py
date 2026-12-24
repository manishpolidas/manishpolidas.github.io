"""Hindi break page hi/home-office-costs-for-freelancers/ (chunk breaks_business_1). The words every break page shares,
and build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "Working from home and keeping regular books? The work share of rent, electricity, internet and phone, and depreciation on your laptop, comes off your freelance income.":
        "घर से काम करते हैं और नियमित खाते-बही रखते हैं? किराये, बिजली, इंटरनेट और फ़ोन का काम वाला हिस्सा, और लैपटॉप का मूल्यह्रास (depreciation), आपकी फ़्रीलांस आय से घटता है।",
    "Working from home with regular books? The work share of rent, electricity, internet and phone, and laptop depreciation, comes off your freelance income.":
        "घर से काम और नियमित खाते-बही? किराये, बिजली, इंटरनेट और फ़ोन का काम वाला हिस्सा, और लैपटॉप का मूल्यह्रास, आपकी फ़्रीलांस आय से घटता है।",
    "Measure the work share": "काम वाला हिस्सा नापें",
    "A room used only for work, or a fair share of floor area and hours.": "सिर्फ़ काम के लिए इस्तेमाल होने वाला कमरा, या जगह और घंटों के हिसाब से उचित हिस्सा।",
    "Collect the bills": "बिल इकट्ठा करें",
    "Rent receipts, electricity and internet bills, and the invoices for your laptop and equipment.":
        "किराये की रसीदें, बिजली और इंटरनेट के बिल, और लैपटॉप व उपकरणों के इनवॉइस।",
    "Claim it in ITR-3": "इसे ITR-3 में माँगें",
    "Show income and expenses in a profit and loss account instead of using presumptive tax.":
        "अनुमानित कर के बजाय आय और ख़र्च को लाभ-हानि खाते (profit and loss account) में दिखाएँ।",
    "Bills and rent receipts": "बिल और किराये की रसीदें",
    "A simple note of how the space and devices are used": "जगह और उपकरण कैसे इस्तेमाल होते हैं, इसका एक सादा नोट",
    "You can’t claim these and use presumptive tax (section 58, the old 44ADA) in the same year.":
        "एक ही साल में आप ये ख़र्च भी माँगें और अनुमानित कर (धारा 58, पुरानी 44ADA) भी लें, ऐसा नहीं हो सकता।",
    "If you also get HRA from a job for the same rent, don’t claim that rent twice.":
        "अगर उसी किराये पर नौकरी से HRA भी मिलता है, तो वह किराया दो बार न माँगें।",
}
PAGE.update(law("30-37", "28-34"))

E, W, P = build(PAGE)
