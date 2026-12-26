"""Maithili page mai/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='लॉक-इन तोड़ला पर कर',
    title='जल्दी बेचलहुँ वा बंद कयलहुँ? लॉक-इन तोड़ला पर कर (Schedule XV), मैथिलीमे' + " | " + C.SITE_NAME,
    desc='घर {H} बरखक भीतर बेचलहुँ, पॉलिसी बंद कयलहुँ, SCSS वा डाकघरक जमा जल्दी तोड़लहुँ? आयमे फेर जुड़ैत कटौती, अतिरिक्त कर आ सुरक्षित तारीख देखू।'.format(**_F),
    blurb='घर, पॉलिसी वा जमा जल्दी तोड़लहुँ? कतेक फेर करमे अबैत अछि, अतिरिक्त कर आ सुरक्षित तारीख देखू।',
    h1='जल्दी बेचलहुँ वा बंद कयलहुँ? की फेर करमे अबैत अछि',
    lede='पुरान व्यवस्थाक किछु कर बचत शर्तक संग अबैत अछि: घर बहुत जल्दी बेचू, पॉलिसी बंद करू वा जमा तोड़ू, तँ लेल कटौती आय बनि घुरि अबैत अछि। अहाँ की कयलहुँ से चुनू, तारीख आ रकम भरू, आ देखू कतेक फेर जुड़ैत अछि, सभ व्यवस्थामे अतिरिक्त कर, आ कोन तारीखसँ ई सुरक्षित होइत।',
    small='कटौती वा छूट ओहि कर वर्षक आय बनि घुरैत अछि जाहिमे अहाँ बेचलहुँ, बंद कयलहुँ वा पाइ निकाललहुँ (Schedule XV, पैराग्राफ 4 आ 5; धारा 82 आ 86)। अतिरिक्त कर ओहि बरख एहि रकमक संग आ बिना अहाँक करक अंतर अछि, छूट (rebate), अधिभार आ सेस सहित।' + " " + SHORT,
    secs=[
        ('हिसाब कोना होइत अछि', [
            'जे घुरैत अछि से ओहि कर वर्षक आय अछि जाहिमे अहाँ बेचलहुँ, बंद कयलहुँ वा पाइ निकाललहुँ (आयकर अधिनियम, 2025 क Schedule XV, पैराग्राफ 4 आ 5)। कब्जा भेटबाक कर वर्षक अंतसँ {H} बरख पूरा होबासँ पहिने घर बेचलहुँ तँ ओहि पर लेल धारा 123 (पुरान 80C) क सभ कटौती घुरैत अछि।'.format(**_F),
            'जीवन बीमा पॉलिसी: शुरूसँ {L} बरखक भीतर बंद (एकल प्रीमियम) वा {L} बरखक प्रीमियम भरबासँ पहिने। UTI वा LIC Mutual Fund क ULIP: {U} बरखक योगदानसँ पहिने। मान्य eligible issue क शेयर: {S} बरखक भीतर बेचल। SCSS वा पाँच बरखक डाकघर जमा: {D} बरखसँ पहिने निकालल पाइ पर कर, पहिने कर लागल ब्याज घटा कऽ। बीमा कंपनीक पेंशन योजना (पुरान 80CCC): जे भेटय सभ पर कर।'.format(**_F),
            'धारा 82 वा 86 क छूटसँ कीनल नव घर {G} बरखक भीतर बेचल: छूट पूँजीगत लाभ बनि घुरैत अछि। अतिरिक्त कर सभ व्यवस्थामे एहि रकमक संग आ बिना अहाँक करक अंतर अछि।'.format(**_F),
        ]),
        ('ध्यान राखू', [
            'ई कटौती सभ मात्र पुरान व्यवस्थामे भेटैत अछि (धारा 202(2))। जँ अहाँ कहियो कटौती नहि लेलहुँ तँ किछु नहि घुरैत अछि। अधिनियम ई नहि कहैत अछि जे नव व्यवस्थामे ई रकम छूटि जाइत अछि, तेँ दुनू व्यवस्था देखाओल गेल अछि।',
            'बीमा कंपनीक ULIP, Schedule XV मे जीवन बीमा पॉलिसी अछि, तेँ पाठ {L} बरखक नियम दिस इशारा करैत अछि; अपन बीमा कंपनी वा कर सलाहकारसँ पुछि लिअ।'.format(**_F),
            'घर बेचला पर होम लोनक ब्याज वापस नहि लेल जाइत अछि। 2026-27 सँ पहिलुक कर वर्ष लेल यैह नियम आयकर अधिनियम, 1961 मे छल।',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'अहाँ की बेचलहुँ, बंद कयलहुँ वा निकाललहुँ',
    'What was it?':
        'ओ की छल?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'होम लोनसँ लेल घर (मूलधन वा स्टाम्प ड्यूटीक कटौती लेल)',
    'Life insurance policy, regular premiums':
        'जीवन बीमा पॉलिसी, नियमित प्रीमियम',
    'Life insurance policy, single premium':
        'जीवन बीमा पॉलिसी, एकल प्रीमियम',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 योजना) वा LIC Mutual Fund क ULIP',
    'Shares or debentures of an approved eligible issue':
        'मान्य eligible issue क शेयर वा डिबेंचर',
    'Senior Citizens’ Savings Scheme deposit':
        'वरिष्ठ नागरिक बचत योजना (SCSS) क जमा',
    'Five-year post office time deposit':
        'पाँच बरखक डाकघर सावधि जमा',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC वा आन बीमा कंपनीक पेंशन योजना (पुरान 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'घरक बिक्री पर कर बचयबा लेल कीनल नव घर (धारा 82)',
    'New house bought to save tax on another sale (section 86)':
        'आन बिक्री पर कर बचयबा लेल कीनल नव घर (धारा 86)',
    'Start date':
        'शुरूक तारीख',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'घर: जाहि दिन कब्जा भेटल। पॉलिसी, योजना वा जमा: जाहि दिन शुरू भेल। शेयर: जाहि दिन रजिस्टरमे अहाँक नाम चढ़ल। नव घर: जाहि दिन कीनल वा बनि कऽ पूरा भेल।',
    'Date you sold, stopped or withdrew':
        'बेचबा, बंद करबा वा निकालबाक तारीख',
    'Leave it blank to see what happens if you do it today.':
        'खाली छोड़ू तँ देखाओत जे आइ करी तँ की होयत।',
    'Years of premiums paid':
        'कतेक बरखक प्रीमियम भरलहुँ',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'नियमित प्रीमियम बला जीवन बीमा पॉलिसी वा ULIP: अहाँ कतेक बरखक प्रीमियम भरने छी',
    'The money':
        'रकम',
    'Deduction or exemption you claimed on it':
        'एहि पर लेल कटौती वा छूट',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'घर, पॉलिसी, ULIP वा शेयर: बरख सभमे धारा 123 (पुरान 80C) क तहत लेल कुल कटौती। नव घर: ओ पूँजीगत लाभ जाहि पर कर नहि भरलहुँ।',
    'Amount you received or withdrew':
        'भेटल वा निकालल रकम',
    'Deposit or pension plan: what you got, interest included':
        'जमा वा पेंशन योजना: जे भेटल, ब्याज सहित',
    'Interest already taxed in earlier years':
        'पछिला बरख सभमे कर लागल ब्याज',
    'Deposit: interest you showed in earlier returns':
        'जमा: पछिला रिटर्नमे देखाओल ब्याज',
    'Did you claim the deduction on what you put in?':
        'की अहाँ जमा कयल रकम पर कटौती लेने छलहुँ?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'जमा वा पेंशन योजना: पुरान व्यवस्थामे धारा 123 (पुरान 80C वा 80CCC) क कटौती',
    'Your other income that year':
        'ओहि बरख अहाँक आन आय',
    'What is taxed back':
        'की फेर करमे अबैत अछि',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'अहाँ की बेचलहुँ, बंद कयलहुँ वा निकाललहुँ से चुनू, आ ओकर शुरूक तारीख भरू।',
    'When each tax saver unlocks':
        'सभ कर बचत कहिया खुजैत अछि',
    'SCSS interest and tax':
        'SCSS क ब्याज आ कर',
    'The rules did not load. Reload the page.':
        'नियम लोड नहि भेल। पन्ना फेरसँ खोलू।',
    'Enter the start date.':
        'शुरूक तारीख भरू।',
    'The date you sold, stopped or withdrew is before the start date.':
        'बेचबा, बंद करबा वा निकालबाक तारीख शुरूक तारीखसँ पहिलुक अछि।',
    'Enter the deduction or exemption you claimed on it.':
        'एहि पर लेल कटौती वा छूट भरू।',
    'Enter the amount you received or withdrew.':
        'भेटल वा निकालल रकम भरू।',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'बिक्री वा निकासीक तारीख नहि भरल गेल, तेँ आजुक तारीख लेल गेल अछि।',
    'Amount you received':
        'भेटल रकम',
    'Less interest already taxed':
        'घटाउ: पहिने कर लागल ब्याज',
    'Deduction or exemption you claimed':
        'लेल कटौती वा छूट',
    'Safe date':
        'सुरक्षित तारीख',
    'Safe after':
        'सुरक्षित, एकर बाद',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'एहि योजनाक कोनो सुरक्षित तारीख नहि अछि: एहिसँ जे भेटय, सरेंडर पर वा पेंशनक रूपमे, ओहि पर ओही बरख कर लगैत अछि जाहिमे भेटल।',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'किछु फेर करमे नहि अबैत अछि: अहाँ जमा कयल रकम पर कोनो कटौती नहि लेलहुँ।',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'किछु फेर करमे नहि अबैत अछि: पहिने कर लागल ब्याज एहि रकमक बराबर वा बेसी अछि।',
    'Nothing is taxed back: you are past the safe date.':
        'किछु फेर करमे नहि अबैत अछि: अहाँ सुरक्षित तारीख पार कऽ चुकल छी।',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'ब्याज पर सभ बरख जकाँ कर लगैत अछि; मात्र समयसँ पहिलुक निकासी पर एहि तरहें कर लगैत अछि।',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'मात्र मूलधन आ स्टाम्प ड्यूटी व रजिस्ट्रेशन, जाहि पर अहाँ धारा 123 (पुरान 80C) क तहत कटौती लेलहुँ, घुरैत अछि। होम लोनक ब्याज नहि घुरैत अछि।',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'ई नियम UTI आ LIC Mutual Fund क योजना सभ लेल लिखल अछि। बीमा कंपनीक ULIP अधिनियममे जीवन बीमा पॉलिसी अछि: देखि लिअ अहाँक योजना पर कोन नियम लगैत अछि।',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'तीन बरख ओहि दिनसँ गनल जाइत अछि जाहि दिन सदस्य वा डिबेंचर-धारकक रजिस्टरमे अहाँक नाम चढ़ल।',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'जमाकर्ताक मृत्यु पर नामित वा कानूनी वारिसकेँ भेटल रकम पर एहि तरहें कर नहि लगैत अछि, सिवाय ओहि ब्याजक जाहि पर पहिने कर नहि लागल।',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'धारा 82 छूटक रकम नव घरक लागतसँ घटा दैत अछि, तेँ ओहि पर अहाँक लाभ ओतबे बढ़ि जाइत अछि। घाटामे बेचू तँ घाटा ओतबे घटि जाइत अछि।',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'अधिनियम एकरा ओहि बरखक आय मानैत अछि जाहिमे अहाँ बेचलहुँ, बंद कयलहुँ वा निकाललहुँ। ओ ई नहि कहैत अछि जे नव व्यवस्थामे ई छूटि जाइत अछि, तेँ दुनू व्यवस्था देखाओल गेल अछि।',
    'Added to your capital gains':
        'अहाँक पूँजीगत लाभमे जुड़ल',
    'Added back to your income':
        'अहाँक आयमे फेर जुड़ल',
    'Without it':
        'एकरा बिना',
    'With it':
        'एकरा संग',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 बरखक प्रीमियम'),
    (r"^Safe from " + D + r"\.$",
     '$1 सँ सुरक्षित।'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 बरखक प्रीमियम भरलाक बाद सुरक्षित। एखन धरि भरल बरख: $2।'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'अहाँक पूँजीगत लाभमे जुड़ल: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'अहाँक आयमे फेर जुड़ल: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'कर वर्ष $1। अतिरिक्त कर: नव व्यवस्थामे $2, पुरान व्यवस्थामे $3।'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'अहाँ नव घर $1 मास वा ओहिसँ कम रखलहुँ, तेँ लाभ अल्पकालिक अछि आ ओहि पर स्लैब दरसँ कर लगैत अछि।'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'अहाँ नव घर $1 माससँ बेसी रखलहुँ, तेँ लाभ दीर्घकालिक अछि, $2 पर कर।'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'धारा 86(7) छूटक रकम पर नव घर बेचबाक बरखक दीर्घकालिक पूँजीगत लाभक रूपमे $1 पर कर लगबैत अछि।'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'करक हिसाब $1 क दरसँ; कर वर्ष $2 क दर एहि साइट पर नहि अछि।'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 सँ पहिलुक कर वर्ष लेल यैह नियम आयकर अधिनियम, $2 मे छल।'),
    (r"^Safe date: " + D + r"$",
     'सुरक्षित तारीख: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'सुरक्षित, एकर बाद: $1 बरखक प्रीमियम'),
]
