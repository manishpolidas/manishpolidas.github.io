"""Hindi break page hi/depreciation-and-the-180-day-rule/ (chunk breaks_business_1). The words every break page shares,
and build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "Laptops, machinery, furniture and vehicles are written off over years; one used for under 180 days in the year gets half the rate, so an asset in use by early October gets a full year’s depreciation.":
        "लैपटॉप, मशीनरी, फ़र्नीचर और गाड़ियाँ कई सालों में घटाई जाती हैं; साल में 180 दिन से कम इस्तेमाल हुई चीज़ को आधी दर मिलती है, इसलिए अक्टूबर की शुरुआत तक इस्तेमाल में आई चीज़ को पूरे साल का मूल्यह्रास (depreciation) मिलता है।",
    "Laptops, machinery, furniture and vehicles are written off over years; one used for under 180 days in the year gets half the rate.":
        "लैपटॉप, मशीनरी, फ़र्नीचर और गाड़ियाँ कई सालों में घटाई जाती हैं; साल में 180 दिन से कम इस्तेमाल हुई चीज़ को आधी दर मिलती है।",
    "Know the rates": "दरें जानें",
    "Computers and software 40%, most plant and machinery 15%, cars 15%, furniture 10%, each on the written-down value of its block.":
        "कंप्यूटर और सॉफ़्टवेयर 40%, ज़्यादातर प्लांट और मशीनरी 15%, कारें 15%, फ़र्नीचर 10%, हर एक अपने ब्लॉक के घटे हुए मूल्य (written-down value) पर।",
    "Mind the 180 days": "180 दिन का ध्यान रखें",
    "An asset put to use for fewer than 180 days in the year gets half the rate that year; the rest comes in later years.":
        "साल में 180 दिन से कम इस्तेमाल हुई संपत्ति को उस साल आधी दर मिलती है; बाक़ी अगले सालों में मिलता है।",
    "Buy before 31 March if you need it anyway": "ज़रूरत हो ही, तो 31 मार्च से पहले ख़रीदें",
    "Even at half the rate, an asset bought and put to use by 31 March is depreciated this year instead of next.":
        "आधी दर पर ही सही, 31 मार्च तक ख़रीदी और इस्तेमाल में लाई गई संपत्ति का मूल्यह्रास अगले साल के बजाय इसी साल मिलता है।",
    "Keep the invoice and the date it was put to use": "इनवॉइस और इस्तेमाल शुरू होने की तारीख़ रखें",
    "Depreciation needs the asset in use, not just bought.": "मूल्यह्रास के लिए संपत्ति इस्तेमाल में होनी चाहिए, सिर्फ़ ख़रीदी हुई नहीं।",
    "Purchase invoices and the date each asset was put to use": "ख़रीद के इनवॉइस और हर संपत्ति के इस्तेमाल शुरू होने की तारीख़",
    "On presumptive tax (section 58, the old 44AD and 44ADA) there is no separate depreciation; it’s built into the deemed profit.":
        "अनुमानित कर (धारा 58, पुरानी 44AD और 44ADA) में अलग से मूल्यह्रास नहीं मिलता; वह माने गए मुनाफ़े में पहले से शामिल है।",
    "Pay over ₹10,000 in cash for an asset and that payment is left out of its cost.":
        "किसी संपत्ति के लिए ₹10,000 से ज़्यादा नक़द दिया, तो वह भुगतान उसकी लागत में नहीं गिना जाता।",
    "Section 33 of the Income-tax Act, 2025: depreciation (Income Tax Department)": "आयकर अधिनियम, 2025 की धारा 33: मूल्यह्रास (आयकर विभाग)",
}
PAGE.update(law("32", "33"))

E, W, P = build(PAGE, {"Depreciation, and buying before October": "मूल्यह्रास (depreciation), और अक्टूबर से पहले ख़रीदना"})
