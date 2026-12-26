"""Dogri page doi/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='लॉक-इन त्रोड़ने पर टैक्स',
    title='जल्दी बेचेआ जां बंद कीता? लॉक-इन त्रोड़ने पर टैक्स (Schedule XV), डोगरी च' + " | " + C.SITE_NAME,
    desc="घर {H} ब'रें दे अंदर बेचेआ, पॉलिसी बंद कीती, SCSS जां डाकघर जमा जल्दी त्रोड़ी? आमदनी च फ्ही जुड़ने आह्\u200cली कटौती, अतिरिक्त टैक्स ते सुरक्षत तरीक दिक्खो।".format(**_F),
    blurb="घर, पॉलिसी जां जमा जल्दी त्रोड़ी? कि'न्ना फ्ही टैक्स च औंदा ऐ, अतिरिक्त टैक्स ते सुरक्षत तरीक दिक्खो।",
    h1='जल्दी बेचेआ जां बंद कीता? केह् फ्ही टैक्स च औंदा ऐ',
    lede="परानी व्यवस्था दियां किश टैक्स बचतां शर्तें कन्नै औंदियां न: घर बड़ा जल्दी बेचो, पॉलिसी बंद करो जां जमा त्रोड़ो, तां लैती दी कटौती आमदनी बनियै परतोई औंदी ऐ। तुसें केह् कीता ओह् चुनो, तरीकां ते रकमां भरो, ते दिक्खो कि'न्ना फ्ही जुड़दा ऐ, हर व्यवस्था च अतिरिक्त टैक्स, ते केह्ड़ी तरीक थमां एह् सुरक्षत होंदा।",
    small="कटौती जां छूट उस टैक्स ब'रे दी आमदनी बनियै परतोंदी ऐ जिस च तुसें बेचेआ, बंद कीता जां पैसे कड्ढे (Schedule XV, पैरा 4 ते 5; धारा 82 ते 86)। अतिरिक्त टैक्स उस ब'रे इस रकम कन्नै ते इसदे बगैर तुंदे टैक्स दा फर्क ऐ, छूट (rebate), सरचार्ज ते सैस समेत।" + " " + SHORT,
    secs=[
        ("हिसाब कि'यां होंदा ऐ", [
            "जेह्ड़ा परतोंदा ऐ ओह् उस टैक्स ब'रे दी आमदनी ऐ जिस च तुसें बेचेआ, बंद कीता जां पैसे कड्ढे (आमदन टैक्स अधिनियम, 2025 दी Schedule XV, पैरा 4 ते 5)। कब्जा मिलने आह्\u200cले टैक्स ब'रे दे अंत थमां {H} ब'रे पूरे होने शा पैह्\u200cलें घर बेचो तां उस पर लैती दी धारा 123 (परानी 80C) दी हर कटौती परतोंदी ऐ।".format(**_F),
            "जीवन बीमा पॉलिसी: शुरू थमां {L} ब'रें दे अंदर बंद (इक्कै प्रीमियम) जां {L} ब'रें दे प्रीमियम भरने शा पैह्\u200cलें। UTI जां LIC Mutual Fund दा ULIP: {U} ब'रें दे योगदान शा पैह्\u200cलें। मंजूर eligible issue दे शेयर: {S} ब'रें दे अंदर बेचे। SCSS जां पंज ब'रें दी डाकघर जमा: {D} ब'रें शा पैह्\u200cलें कड्ढे दे पैसें पर टैक्स, पैह्\u200cलें टैक्स लग्गे दा ब्याज घटाइयै। बीमा कंपनी दी पैंशन योजना (परानी 80CCC): जेह्ड़ा बी मिलै, सारे पर टैक्स।".format(**_F),
            "धारा 82 जां 86 दी छूट कन्नै खरीदे दा नमां घर {G} ब'रें दे अंदर बेचेआ: छूट पूंजीगत लाह् बनियै परतोंदी ऐ। अतिरिक्त टैक्स हर व्यवस्था च इस रकम कन्नै ते इसदे बगैर तुंदे टैक्स दा फर्क ऐ।".format(**_F),
        ]),
        ('ध्यान रक्खो', [
            'एह् कटौतियां सिर्फ परानी व्यवस्था च मिलदियां न (धारा 202(2))। जेकर तुसें कदें कटौती नेईं लैती तां किश नेईं परतोंदा। अधिनियम एह् नेईं आखदा जे नमीं व्यवस्था च एह् रकम छुट्टी जंदी ऐ, इस करी दोऐ व्यवस्थां दस्सियां गेदियां न।',
            "बीमा कंपनी दा ULIP, Schedule XV च जीवन बीमा पॉलिसी ऐ, इस करी लिखत {L} ब'रें आह्\u200cले नियम पासै इशारा करदी ऐ; अपनी बीमा कंपनी जां टैक्स माह्\u200cर कोला पुच्छी लैओ।".format(**_F),
            "घर बेचने पर होम लोन दा ब्याज बापस नेईं लैता जंदा। 2026-27 शा पैह्\u200cलें दे टैक्स ब'रें आस्तै एह्\u200cऐ नियम आमदन टैक्स अधिनियम, 1961 च हे।",
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'तुसें केह् बेचेआ, बंद कीता जां कड्ढेआ',
    'What was it?':
        'ओह् केह् हा?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'होम लोन कन्नै लैता दा घर (मूल रकम जां स्टांप ड्यूटी दी कटौती लैती)',
    'Life insurance policy, regular premiums':
        'जीवन बीमा पॉलिसी, नियमत प्रीमियम',
    'Life insurance policy, single premium':
        'जीवन बीमा पॉलिसी, इक्कै प्रीमियम',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 योजना) जां LIC Mutual Fund दा ULIP',
    'Shares or debentures of an approved eligible issue':
        'मंजूर eligible issue दे शेयर जां डिबैंचर',
    'Senior Citizens’ Savings Scheme deposit':
        'सीनियर सिटीजन बचत योजना (SCSS) दी जमा',
    'Five-year post office time deposit':
        "पंज ब'रें दी डाकघर मियादी जमा",
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC जां होर बीमा कंपनी दी पैंशन योजना (परानी 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'घर दी बिक्री पर टैक्स बचाने आस्तै खरीदे दा नमां घर (धारा 82)',
    'New house bought to save tax on another sale (section 86)':
        'होर बिक्री पर टैक्स बचाने आस्तै खरीदे दा नमां घर (धारा 86)',
    'Start date':
        'शुरू दी तरीक',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'घर: जिस दिन कब्जा मिलेआ। पॉलिसी, योजना जां जमा: जिस दिन शुरू होई। शेयर: जिस दिन रजिस्टर च तुंदा नां चढ़ेआ। नमां घर: जिस दिन खरीदेआ जां बनियै पूरा होआ।',
    'Date you sold, stopped or withdrew':
        'बेचने, बंद करने जां कड्ढने दी तरीक',
    'Leave it blank to see what happens if you do it today.':
        'खाल्ली छोड़ो तां दिक्खग जे अज्ज करो तां केह् होग।',
    'Years of premiums paid':
        "कि'न्ने ब'रें दे प्रीमियम भरे",
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        "नियमत प्रीमियम आह्\u200cली जीवन बीमा पॉलिसी जां ULIP: तुसें कि'न्ने ब'रें दे प्रीमियम भरे दे न",
    'The money':
        'रकमां',
    'Deduction or exemption you claimed on it':
        'इस पर लैती दी कटौती जां छूट',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        "घर, पॉलिसी, ULIP जां शेयर: ब'रें च धारा 123 (परानी 80C) तैह्\u200cत लैती दी कुल कटौती। नमां घर: ओह् पूंजीगत लाह् जिस पर टैक्स नेईं भरेआ।",
    'Amount you received or withdrew':
        'मिली दी जां कड्ढी दी रकम',
    'Deposit or pension plan: what you got, interest included':
        'जमा जां पैंशन योजना: जेह्ड़ा मिलेआ, ब्याज समेत',
    'Interest already taxed in earlier years':
        "पिछले ब'रें च टैक्स लग्गे दा ब्याज",
    'Deposit: interest you showed in earlier returns':
        'जमा: पिछली रिटर्नें च दस्सेआ ब्याज',
    'Did you claim the deduction on what you put in?':
        'केह् तुसें जमा कीती दी रकम पर कटौती लैती ही?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'जमा जां पैंशन योजना: परानी व्यवस्था च धारा 123 (परानी 80C जां 80CCC) दी कटौती',
    'Your other income that year':
        "उस ब'रे तुंदी होर आमदनी",
    'What is taxed back':
        'केह् फ्ही टैक्स च औंदा ऐ',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'तुसें केह् बेचेआ, बंद कीता जां कड्ढेआ ओह् चुनो, ते उसदी शुरू दी तरीक भरो।',
    'When each tax saver unlocks':
        'हर टैक्स बचत कदूं खुलदी ऐ',
    'SCSS interest and tax':
        'SCSS दा ब्याज ते टैक्स',
    'The rules did not load. Reload the page.':
        'नियम लोड नेईं होए। सफा फ्ही खोह्\u200cल्लो।',
    'Enter the start date.':
        'शुरू दी तरीक भरो।',
    'The date you sold, stopped or withdrew is before the start date.':
        'बेचने, बंद करने जां कड्ढने दी तरीक शुरू दी तरीक शा पैह्\u200cलें दी ऐ।',
    'Enter the deduction or exemption you claimed on it.':
        'इस पर लैती दी कटौती जां छूट भरो।',
    'Enter the amount you received or withdrew.':
        'मिली दी जां कड्ढी दी रकम भरो।',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'बिक्री जां निकासी दी तरीक नेईं भरी, इस करी अज्जै दी तरीक लैती गेई ऐ।',
    'Amount you received':
        'मिली दी रकम',
    'Less interest already taxed':
        'घटाओ: पैह्\u200cलें टैक्स लग्गे दा ब्याज',
    'Deduction or exemption you claimed':
        'लैती दी कटौती जां छूट',
    'Safe date':
        'सुरक्षत तरीक',
    'Safe after':
        'सुरक्षत, इसदे बाद',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        "इस योजना दी कोई सुरक्षत तरीक नेईं: इस थमां जेह्ड़ा बी मिलै, सरैंडर पर जां पैंशन दे रूप च, उस पर उसै ब'रे टैक्स लगदा ऐ जिस च मिलेआ।",
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'किश फ्ही टैक्स च नेईं औंदा: तुसें जमा कीती दी रकम पर कोई कटौती नेईं लैती।',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'किश फ्ही टैक्स च नेईं औंदा: पैह्\u200cलें टैक्स लग्गे दा ब्याज इस रकम दे बराबर जां बद्ध ऐ।',
    'Nothing is taxed back: you are past the safe date.':
        'किश फ्ही टैक्स च नेईं औंदा: तुस सुरक्षत तरीक पार करी चुके ओ।',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        "ब्याज पर हर ब'रे आंगर टैक्स लगदा ऐ; सिर्फ मियाद शा पैह्\u200cलें दी निकासी पर इयां टैक्स लगदा ऐ।",
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'सिर्फ मूल रकम ते स्टांप ड्यूटी ते रजिस्ट्रेशन, जिंदे पर तुसें धारा 123 (परानी 80C) तैह्\u200cत कटौती लैती, परतोंदे न। होम लोन दा ब्याज नेईं परतोंदा।',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'एह् नियम UTI ते LIC Mutual Fund दियें योजनाएं आस्तै लिखे दा ऐ। बीमा कंपनी दा ULIP अधिनियम च जीवन बीमा पॉलिसी ऐ: दिक्खी लैओ तुंदी योजना पर केह्ड़ा नियम लगदा ऐ।',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        "त्रै ब'रे उस दिन थमां गिने जंदे न जिस दिन मैंबरें जां डिबैंचर-धारकें दे रजिस्टर च तुंदा नां चढ़ेआ।",
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'जमा करने आह्\u200cले दी मौत पर नामजद जां कनूनी वारस गी मिली दी रकम पर इयां टैक्स नेईं लगदा, सिवाए उस ब्याज दे जिस पर पैह्\u200cलें टैक्स नेईं लग्गा।',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'धारा 82 छूट दी रकम नमें घर दी लागत चा घटाई दिंदी ऐ, इस करी उस पर तुंदा लाह् उन्ना बधी जंदा ऐ। घाटे च बेचो तां घाटा उन्ना घटी जंदा ऐ।',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        "अधिनियम इसी उस ब'रे दी आमदनी मनदा ऐ जिस च तुसें बेचेआ, बंद कीता जां कड्ढेआ। ओह् एह् नेईं आखदा जे नमीं व्यवस्था च एह् छुट्टी जंदी ऐ, इस करी दोऐ व्यवस्थां दस्सियां गेदियां न।",
    'Added to your capital gains':
        'तुंदे पूंजीगत लाह् च जुड़ेआ',
    'Added back to your income':
        'तुंदी आमदनी च फ्ही जुड़ेआ',
    'Without it':
        'इसदे बगैर',
    'With it':
        'इसदे कन्नै',
}

P = [
    (r"^(\d+) years of premiums$",
     "$1 ब'रें दे प्रीमियम"),
    (r"^Safe from " + D + r"\.$",
     '$1 थमां सुरक्षत।'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     "$1 ब'रें दे प्रीमियम भरने दे बाद सुरक्षत। हुनै तगर भरे दे ब'रे: $2।"),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'तुंदे पूंजीगत लाह् च जुड़ेआ: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'तुंदी आमदनी च फ्ही जुड़ेआ: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "टैक्स ब'रा $1। अतिरिक्त टैक्स: नमीं व्यवस्था च $2, परानी व्यवस्था च $3।"),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'तुसें नमां घर $1 म्हीने जां घट्ट रक्खेआ, इस करी लाह् थोड़े चिरे दा ऐ ते उस पर स्लैब दरें कन्नै टैक्स लगदा ऐ।'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'तुसें नमां घर $1 म्हीनें शा बद्ध रक्खेआ, इस करी लाह् लम्मे चिरे दा ऐ, $2 पर टैक्स।'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     "धारा 86(7) छूट दी रकम पर नमां घर बेचने आह्\u200cले ब'रे दे लम्मे चिरे दे पूंजीगत लाह् दे रूप च $1 पर टैक्स लांदी ऐ।"),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     "टैक्स दा हिसाब $1 दियें दरें कन्नै; टैक्स ब'रे $2 दियां दरां इस साइट पर नेईं न।"),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     "$1 शा पैह्\u200cलें दे टैक्स ब'रें आस्तै एह्\u200cऐ नियम आमदन टैक्स अधिनियम, $2 च हे।"),
    (r"^Safe date: " + D + r"$",
     'सुरक्षत तरीक: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     "सुरक्षत, इसदे बाद: $1 ब'रें दे प्रीमियम"),
]
