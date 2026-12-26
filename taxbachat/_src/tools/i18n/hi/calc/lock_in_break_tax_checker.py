"""Hindi page hi/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='लॉक-इन तोड़ने पर कर',
    title='जल्दी बेचा या बंद किया? लॉक-इन तोड़ने पर कर (Schedule XV), हिन्दी में' + " | " + C.SITE_NAME,
    desc='घर {H} साल के भीतर बेचा, पॉलिसी बंद की, SCSS या डाकघर जमा जल्दी तोड़ी? देखें कितनी कटौती आय में वापस जुड़ती है, कितना अतिरिक्त कर बनता है और सुरक्षित तारीख।'.format(**_F),
    blurb='घर, पॉलिसी या जमा जल्दी तोड़ी? देखें कितना वापस कर में आता है, अतिरिक्त कर और सुरक्षित तारीख।',
    h1='जल्दी बेचा या बंद किया? क्या वापस कर में आता है',
    lede='पुरानी व्यवस्था की कुछ कर बचत शर्तों के साथ आती है: घर बहुत जल्दी बेचें, पॉलिसी बंद करें या जमा तोड़ें, तो ली गई कटौती आय बनकर लौट आती है। आपने क्या किया वह चुनें, तारीखें और रकम डालें, और देखें कितना वापस जुड़ता है, हर व्यवस्था में अतिरिक्त कर और किस तारीख से यह सुरक्षित होता।',
    small='कटौती या छूट उस कर वर्ष की आय बनकर लौटती है जिसमें आपने बेचा, बंद किया या पैसा निकाला (Schedule XV, पैराग्राफ 4 और 5; धारा 82 और 86)। अतिरिक्त कर उस साल के आपके कर का अंतर है, इस रकम के साथ और बिना, छूट (rebate), अधिभार और सेस समेत।' + " " + SHORT,
    secs=[
        ('हिसाब कैसे होता है', [
            'जो लौटता है वह उस कर वर्ष की आय है जिसमें आपने बेचा, बंद किया या पैसा निकाला (आयकर अधिनियम, 2025 की Schedule XV, पैराग्राफ 4 और 5)। घर पर ली गई धारा 123 (पुरानी 80C) की हर कटौती लौटती है, अगर आप कब्ज़ा मिलने वाले कर वर्ष के अंत से {H} साल पूरे होने से पहले घर बेचें।'.format(**_F),
            'जीवन बीमा पॉलिसी: शुरुआत से {L} साल के भीतर बंद (एकल प्रीमियम) या {L} साल के प्रीमियम भरने से पहले। UTI या LIC Mutual Fund का ULIP: {U} साल के योगदान से पहले। मंज़ूर eligible issue के शेयर: {S} साल के भीतर बेचे। SCSS या पाँच साल की डाकघर जमा: {D} साल से पहले निकाले पैसे पर कर, पहले कर लग चुके ब्याज को घटाकर। बीमा कंपनी की पेंशन योजना (पुरानी 80CCC): जो भी मिले, सब पर कर।'.format(**_F),
            'धारा 82 या 86 की छूट से खरीदा नया घर {G} साल के भीतर बेचा: छूट पूँजीगत लाभ बनकर लौटती है। अतिरिक्त कर, हर व्यवस्था में, इस रकम के साथ और बिना आपके कर का अंतर है।'.format(**_F),
        ]),
        ('ध्यान रखें', [
            'ये कटौतियाँ सिर्फ़ पुरानी व्यवस्था में मिलती हैं (धारा 202(2))। अगर आपने कभी कटौती नहीं ली, तो कुछ नहीं लौटता। अधिनियम यह नहीं कहता कि नई व्यवस्था में यह रकम छूट जाती है, इसलिए दोनों व्यवस्थाएँ दिखाई गई हैं।',
            'बीमा कंपनी का ULIP, Schedule XV में जीवन बीमा पॉलिसी है, इसलिए पाठ {L} साल वाले नियम की ओर इशारा करता है; अपनी बीमा कंपनी या कर सलाहकार से पूछ लें।'.format(**_F),
            'घर बेचने पर होम लोन का ब्याज वापस नहीं लिया जाता। 2026-27 से पहले के कर वर्ष के लिए यही नियम आयकर अधिनियम, 1961 में थे।',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'आपने क्या बेचा, बंद किया या निकाला',
    'What was it?':
        'वह क्या था?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'होम लोन से लिया घर (मूलधन या स्टाम्प ड्यूटी की कटौती ली)',
    'Life insurance policy, regular premiums':
        'जीवन बीमा पॉलिसी, नियमित प्रीमियम',
    'Life insurance policy, single premium':
        'जीवन बीमा पॉलिसी, एकल प्रीमियम',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 योजना) या LIC Mutual Fund का ULIP',
    'Shares or debentures of an approved eligible issue':
        'मंज़ूर eligible issue के शेयर या डिबेंचर',
    'Senior Citizens’ Savings Scheme deposit':
        'वरिष्ठ नागरिक बचत योजना (SCSS) की जमा',
    'Five-year post office time deposit':
        'पाँच साल की डाकघर सावधि जमा',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC या दूसरी बीमा कंपनी की पेंशन योजना (पुरानी 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'घर की बिक्री पर कर बचाने के लिए खरीदा नया घर (धारा 82)',
    'New house bought to save tax on another sale (section 86)':
        'किसी और बिक्री पर कर बचाने के लिए खरीदा नया घर (धारा 86)',
    'Start date':
        'शुरुआत की तारीख',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'घर: जिस दिन कब्ज़ा मिला। पॉलिसी, योजना या जमा: जिस दिन शुरू हुई। शेयर: जिस दिन रजिस्टर में आपका नाम चढ़ा। नया घर: जिस दिन ख़रीदा या बनकर पूरा हुआ।',
    'Date you sold, stopped or withdrew':
        'बेचने, बंद करने या निकालने की तारीख',
    'Leave it blank to see what happens if you do it today.':
        'ख़ाली छोड़ें तो दिखेगा कि आज ऐसा करें तो क्या होगा।',
    'Years of premiums paid':
        'कितने साल के प्रीमियम भरे',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'नियमित प्रीमियम वाली जीवन बीमा पॉलिसी या ULIP: आपने कितने साल के प्रीमियम भरे हैं',
    'The money':
        'रकम',
    'Deduction or exemption you claimed on it':
        'इस पर ली गई कटौती या छूट',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'घर, पॉलिसी, ULIP या शेयर: सालों में धारा 123 (पुरानी 80C) के तहत ली गई कुल कटौती। नया घर: वह पूँजीगत लाभ जिस पर कर नहीं भरा।',
    'Amount you received or withdrew':
        'मिली या निकाली गई रकम',
    'Deposit or pension plan: what you got, interest included':
        'जमा या पेंशन योजना: जो मिला, ब्याज समेत',
    'Interest already taxed in earlier years':
        'पिछले सालों में कर लग चुका ब्याज',
    'Deposit: interest you showed in earlier returns':
        'जमा: वह ब्याज जो आपने पिछले रिटर्न में दिखाया',
    'Did you claim the deduction on what you put in?':
        'क्या आपने जमा की गई रकम पर कटौती ली थी?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'जमा या पेंशन योजना: पुरानी व्यवस्था में धारा 123 (पुरानी 80C या 80CCC) की कटौती',
    'Your other income that year':
        'उस साल आपकी दूसरी आय',
    'What is taxed back':
        'क्या वापस कर में आता है',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'आपने क्या बेचा, बंद किया या निकाला वह चुनें, और उसकी शुरुआत की तारीख डालें।',
    'When each tax saver unlocks':
        'हर कर बचत कब खुलती है',
    'SCSS interest and tax':
        'SCSS का ब्याज और कर',
    'The rules did not load. Reload the page.':
        'नियम लोड नहीं हुए। पेज दोबारा खोलें।',
    'Enter the start date.':
        'शुरुआत की तारीख डालें।',
    'The date you sold, stopped or withdrew is before the start date.':
        'बेचने, बंद करने या निकालने की तारीख शुरुआत की तारीख से पहले की है।',
    'Enter the deduction or exemption you claimed on it.':
        'इस पर ली गई कटौती या छूट डालें।',
    'Enter the amount you received or withdrew.':
        'मिली या निकाली गई रकम डालें।',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'बिक्री या निकासी की तारीख नहीं डाली, इसलिए आज की तारीख ली गई है।',
    'Amount you received':
        'मिली रकम',
    'Less interest already taxed':
        'घटाएँ: पहले कर लग चुका ब्याज',
    'Deduction or exemption you claimed':
        'ली गई कटौती या छूट',
    'Safe date':
        'सुरक्षित तारीख',
    'Safe after':
        'सुरक्षित, इसके बाद',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'इस योजना की कोई सुरक्षित तारीख नहीं है: इससे जो भी मिले, सरेंडर पर या पेंशन के रूप में, उस पर उसी साल कर लगता है जिसमें मिला।',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'कुछ वापस कर में नहीं आता: आपने जमा की गई रकम पर कोई कटौती नहीं ली।',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'कुछ वापस कर में नहीं आता: पहले कर लग चुका ब्याज इस रकम से ज़्यादा या बराबर है।',
    'Nothing is taxed back: you are past the safe date.':
        'कुछ वापस कर में नहीं आता: आप सुरक्षित तारीख पार कर चुके हैं।',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'ब्याज पर हर साल की तरह कर लगता है; सिर्फ़ समय से पहले की निकासी पर इस तरह कर लगता है।',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'सिर्फ़ मूलधन और स्टाम्प ड्यूटी व रजिस्ट्रेशन, जिन पर आपने धारा 123 (पुरानी 80C) के तहत कटौती ली, लौटते हैं। होम लोन का ब्याज नहीं लौटता।',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'यह नियम UTI और LIC Mutual Fund की योजनाओं के लिए लिखा है। बीमा कंपनी का ULIP अधिनियम में जीवन बीमा पॉलिसी है: देख लें कि आपकी योजना पर कौन-सा नियम लगता है।',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'तीन साल उस दिन से गिने जाते हैं जिस दिन सदस्यों या डिबेंचर-धारकों के रजिस्टर में आपका नाम चढ़ा।',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'जमाकर्ता की मृत्यु पर नामिती या क़ानूनी वारिस को मिली रकम पर इस तरह कर नहीं लगता, सिवाय उस ब्याज के जिस पर पहले कर नहीं लगा।',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'धारा 82 छूट की रकम नए घर की लागत से घटा देती है, इसलिए उस पर आपका लाभ उतना बढ़ जाता है। घाटे में बेचें तो घाटा उतना घट जाता है।',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'अधिनियम इसे उस साल की आय मानता है जिसमें आपने बेचा, बंद किया या निकाला। वह यह नहीं कहता कि नई व्यवस्था में यह छूट जाती है, इसलिए दोनों व्यवस्थाएँ दिखाई गई हैं।',
    'Added to your capital gains':
        'आपके पूँजीगत लाभ में जुड़ा',
    'Added back to your income':
        'आपकी आय में वापस जुड़ा',
    'Without it':
        'इसके बिना',
    'With it':
        'इसके साथ',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 साल के प्रीमियम'),
    (r"^Safe from " + D + r"\.$",
     '$1 से सुरक्षित।'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 साल के प्रीमियम भरने के बाद सुरक्षित। अब तक भरे साल: $2।'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'आपके पूँजीगत लाभ में जुड़ा: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'आपकी आय में वापस जुड़ा: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'कर वर्ष $1। अतिरिक्त कर: नई व्यवस्था में $2, पुरानी व्यवस्था में $3।'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'आपने नया घर $1 महीने या उससे कम रखा, इसलिए लाभ अल्पकालिक है और उस पर स्लैब दरों से कर लगता है।'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'आपने नया घर $1 महीने से ज़्यादा रखा, इसलिए लाभ दीर्घकालिक है, $2 पर कर।'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'धारा 86(7) छूट की रकम पर नया घर बेचने वाले साल के दीर्घकालिक पूँजीगत लाभ के रूप में $1 पर कर लगाती है।'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'कर का हिसाब $1 की दरों से; कर वर्ष $2 की दरें इस साइट पर नहीं हैं।'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 से पहले के कर वर्ष के लिए यही नियम आयकर अधिनियम, $2 में थे।'),
    (r"^Safe date: " + D + r"$",
     'सुरक्षित तारीख: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'सुरक्षित, इसके बाद: $1 साल के प्रीमियम'),
]
