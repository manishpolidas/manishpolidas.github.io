"""Hindi break page hi/capital-spending-of-specified-businesses/ (chunk breaks_business_1). The words every break page
shares, and build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "A new cold chain, farm-produce or sugar warehouse, two-star-plus hotel, 100-bed hospital, notified affordable housing project, bee-keeping or other listed business deducts all its capital spending except land, goodwill and financial instruments in the year spent, in the old regime.":
        "नई कोल्ड चेन, कृषि उपज या चीनी का गोदाम, दो सितारा या उससे ऊपर का होटल, 100 बिस्तर का अस्पताल, अधिसूचित किफ़ायती आवास प्रोजेक्ट, मधुमक्खी पालन या कोई दूसरा सूचीबद्ध कारोबार ज़मीन, गुडविल और वित्तीय साधनों को छोड़कर अपना सारा पूँजीगत ख़र्च उसी साल घटाता है जिस साल ख़र्च हो, पुरानी व्यवस्था में।",
    "A new cold chain, warehouse, hotel, hospital, affordable housing project or other listed business deducts its capital spending, except land, in the year spent.":
        "नई कोल्ड चेन, गोदाम, होटल, अस्पताल, किफ़ायती आवास प्रोजेक्ट या कोई दूसरा सूचीबद्ध कारोबार ज़मीन को छोड़कर अपना पूँजीगत ख़र्च उसी साल घटाता है जिस साल ख़र्च हो।",
    "Work out your tax saved by the section 46 write-off": "धारा 46 की कटौती से बचा अपना कर निकालें",
    "Self-employed, Farmer": "स्वरोज़गार, किसान",
    "Check the business is on the list": "देखें कि कारोबार सूची में है",
    "Setting up and running a cold chain facility, a warehouse for agricultural produce or for sugar, or an inland container depot or container freight station; building and running a hotel of two stars or more or a hospital with at least 100 beds; developing a notified slum redevelopment or affordable housing project; fertiliser production; bee-keeping and production of honey and beeswax; and certain pipelines, a notified semiconductor wafer fab and new infrastructure facilities.":
        "कोल्ड चेन सुविधा, कृषि उपज या चीनी का गोदाम, या अंतर्देशीय कंटेनर डिपो या कंटेनर फ़्रेट स्टेशन लगाना और चलाना; दो सितारा या उससे ऊपर का होटल या कम से कम 100 बिस्तर का अस्पताल बनाना और चलाना; अधिसूचित झुग्गी पुनर्विकास या किफ़ायती आवास प्रोजेक्ट बनाना; खाद का उत्पादन; मधुमक्खी पालन और शहद व मोम का उत्पादन; और कुछ पाइपलाइनें, अधिसूचित सेमीकंडक्टर वेफ़र फ़ैब और नई बुनियादी ढाँचा सुविधाएँ।",
    "Check it is genuinely new": "देखें कि यह सच में नया है",
    "It must not be formed by splitting up or reconstructing an existing business, or with plant and machinery used before for any purpose, though old machinery worth up to 20% of the total is allowed, and so is imported machinery never used in India or depreciated by anyone here.":
        "यह किसी मौजूदा कारोबार को तोड़कर या फिर से गढ़कर, या पहले किसी काम में इस्तेमाल हुए प्लांट और मशीनरी से नहीं बना होना चाहिए, हालाँकि कुल के 20% तक की पुरानी मशीनरी चल जाती है, और ऐसी आयातित मशीनरी भी जो भारत में कभी इस्तेमाल नहीं हुई और जिस पर यहाँ किसी ने मूल्यह्रास नहीं लिया।",
    "Pay by bank and leave out land": "बैंक से भुगतान करें और ज़मीन को बाहर रखें",
    "Spending on land, goodwill or financial instruments doesn’t count, and nor does any payment to one person in a day above ₹10,000 that isn’t by bank or an online mode.":
        "ज़मीन, गुडविल या वित्तीय साधनों पर ख़र्च नहीं गिना जाता, और न ही एक व्यक्ति को एक दिन में ₹10,000 से ऊपर का ऐसा भुगतान जो बैंक या ऑनलाइन तरीक़े से न हो।",
    "Claim it in the year you spend it": "इसे उसी साल माँगें जिस साल ख़र्च करें",
    "Capital spent before the business starts, and capitalised in the books on the day it starts, is deducted in the year it starts. Claim it in an old-regime return.":
        "कारोबार शुरू होने से पहले लगी पूँजी, जो शुरू होने के दिन खातों में पूँजी के रूप में दर्ज हो, शुरू होने वाले साल में घटती है। इसे पुरानी व्यवस्था वाले रिटर्न में माँगें।",
    "Invoices and bank proof for each capital item": "हर पूँजीगत चीज़ के इनवॉइस और बैंक का सबूत",
    "The date the business began operating, and approvals such as the star classification or the housing scheme notification":
        "कारोबार चालू होने की तारीख़, और मंज़ूरियाँ, जैसे होटल की सितारा श्रेणी या आवास योजना की अधिसूचना",
    "Old regime only. Once claimed, the asset gets no depreciation, and the business can’t also claim a profit-linked deduction.":
        "सिर्फ़ पुरानी व्यवस्था में। एक बार माँग लिया, तो उस संपत्ति पर मूल्यह्रास नहीं मिलता, और कारोबार मुनाफ़े से जुड़ी कटौती भी नहीं ले सकता।",
    "The assets must be used only for this business for eight years; used for anything else, the deduction less normal depreciation is taxed as business income that year.":
        "संपत्तियाँ आठ साल तक सिर्फ़ इसी कारोबार में इस्तेमाल होनी चाहिए; किसी और काम में लगीं, तो कटौती में से सामान्य मूल्यह्रास घटाकर बची रकम उस साल कारोबार की आय मानकर कर योग्य होती है।",
    "A loss from such a business can be set off only against the profit of another business on the list, though it carries forward without a time limit.":
        "ऐसे कारोबार का घाटा सिर्फ़ सूची के किसी दूसरे कारोबार के मुनाफ़े से ही घटाया जा सकता है, हालाँकि वह बिना समय सीमा के आगे ले जाया जा सकता है।",
    "Income-tax Act, 2025: section 46, capital expenditure of specified business; section 114, its losses; section 202(2)(a)(x) leaves it out of the new regime":
        "आयकर अधिनियम, 2025: धारा 46, तय कारोबार का पूँजीगत ख़र्च; धारा 114, उसके घाटे; धारा 202(2)(a)(x) इसे नई व्यवस्था से बाहर रखती है",
    "The self-employed and business owners and farmers.": "स्वरोज़गार वाले, कारोबार के मालिक और किसान।",
}
PAGE.update(law("35AD", "46"))

E, W, P = build(PAGE)
