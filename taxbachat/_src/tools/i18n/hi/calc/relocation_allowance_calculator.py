"""Hindi page hi/relocation-allowance-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator
writes. Sources of the English: tools/salary_extra.py (rform), static/t/sx-reloc.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR

PAGE = dict(
    name="रीलोकेशन भत्ता कैलकुलेटर",
    title=f"रीलोकेशन (तबादला) भत्ता कैलकुलेटर हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="तबादले या रीलोकेशन पैकेज का कौन-सा हिस्सा कर-मुक्त है और किस पर कर लगेगा, अतिरिक्त कर कितना है, और जल्दी छोड़ने पर क्या लौटाना पड़ सकता है।",
    blurb="तबादले या रीलोकेशन पैकेज के कौन-से हिस्से कर-मुक्त हैं और किन पर कर लगता है, अतिरिक्त कर, और जल्दी नौकरी छोड़ने पर क्या रखें।",
    h1="रीलोकेशन भत्ता कैलकुलेटर",
    lede=f"अपने रीलोकेशन या तबादले (transfer) के पैकेज के हिस्से डालें। हर हिस्सा कर-मुक्त या कर योग्य दिखेगा, वजह और नियम के साथ, और आप देखेंगे कि {Y} में इससे कितना अतिरिक्त कर बनता है।",
    small="रकमें इसी कर वर्ष में मिली मानी गई हैं, निवासी के लिए, आपके कुल वेतन के साथ और कोई दूसरा बदलाव नहीं। तबादला वह है जो नियोक्ता आपकी मौजूदा नौकरी में करवाता है; "
          "नई नौकरी के लिए जगह बदलना सावधानी से कर योग्य माना गया है। कर, कर योग्य हिस्से के साथ और उसके बिना, दोनों तरह निकाला गया है। " + SHORT,
    secs=[("हर हिस्से पर कर कैसे लगता है", [
        "किराया-भाड़ा, सामान ढुलाई और रास्ते का बीमा: तबादले पर, जितना असल में ख़र्च हुआ उतना कर-मुक्त (आयकर अधिनियम, 2025 की अनुसूची III और नियम 280; पहले धारा 10(14) और नियम 2BB)। नई व्यवस्था में भी।",
        "पहुँचने पर होटल: तबादले पर 15 दिन या कम हो तो कर-मुक्त; उससे ज़्यादा हो तो पूरे ठहराव का मूल्य लगता है (नियम 15)।",
        "एकमुश्त भत्ता (lump sum): कर योग्य, सिवाय उसके जो आपने स्थानांतरण पर ख़र्च किया और जिसके बिल हैं।",
        "ब्रोकरेज कर योग्य है (अनुलाभ, perquisite); किराए की जमा राशि पर सिर्फ़ काल्पनिक ब्याज कर योग्य है; जॉइनिंग बोनस वेतन है, पूरा कर योग्य।"]),
          ("जल्दी छोड़ने पर वापसी (clawback)", [
        "जॉइनिंग और रीलोकेशन बोनस में अक्सर शर्त होती है: तय महीनों से पहले छोड़ें तो पूरा या कुछ हिस्सा लौटाना पड़ता है।",
        "उसी कर वर्ष में लौटाएँ तो नियोक्ता आपका वेतन और TDS घटा सकता है। कैलकुलेटर में लौटाई रकम डालकर बचा कर देखें।",
        "बाद के साल में लौटाएँ तो कर वापस देने का कोई सीधा प्रावधान नहीं। रसीद रखें और कुछ भी दावा करने से पहले चार्टर्ड अकाउंटेंट से पूछें।"])])

W = {}

_MOVE_TAX = "कर योग्य। नई नौकरी के लिए जगह बदलना तबादला नहीं है, इसलिए तबादले की छूट शायद न मिले; कुछ नियोक्ता फिर भी इसे छूट में मानते हैं, इसलिए payroll से पूछें।"
E = {
    # relocation-allowance-calculator: the form (tools/salary_extra.py rform)
    "Your move": "आपका स्थानांतरण",
    "What kind of move": "किस तरह का स्थानांतरण",
    "The tax-free rules are written for transfers": "कर-मुक्त नियम तबादलों (transfer) के लिए बने हैं",
    "My employer transferred me": "नियोक्ता ने मेरा तबादला किया",
    "Moving for a new job": "नई नौकरी के लिए जगह बदल रहा/रही हूँ",
    "How the costs were paid": "ख़र्च कैसे चुकाए गए",
    "Employer paid directly": "नियोक्ता ने सीधे चुकाए",
    "Reimbursed against bills": "बिलों के बदले वापस मिले",
    "Cash allowance": "नक़द भत्ता",
    "I have bills and tickets for the moving costs": "स्थानांतरण के ख़र्च के बिल और टिकट मेरे पास हैं",
    "Only matters for a cash allowance": "सिर्फ़ नक़द भत्ते में मायने रखता है",
    "Moving costs": "स्थानांतरण के ख़र्च",
    "Travel and fares for you and family": "आपकी और परिवार की यात्रा और किराया-भाड़ा",
    "Flights, trains, taxi to the new city": "नए शहर तक हवाई जहाज़, ट्रेन, टैक्सी",
    "Packing, moving and unpacking goods": "सामान की पैकिंग, ढुलाई और खोलना",
    "Packers and movers, transport": "पैकर्स एंड मूवर्स, ढुलाई",
    "Insurance of goods in transit": "रास्ते में सामान का बीमा",
    "Temporary hotel stay: total cost": "होटल में अस्थायी ठहराव: कुल ख़र्च",
    "Days in the hotel": "होटल में दिन",
    "Other parts of the package": "पैकेज के दूसरे हिस्से",
    "Lump-sum relocation or settling-in allowance": "एकमुश्त रीलोकेशन या सेटलिंग-इन भत्ता",
    "Part of it you spent on the move, with bills": "इसमें से स्थानांतरण पर ख़र्च हिस्सा, बिलों के साथ",
    "Blank means none": "खाली छोड़ें तो शून्य",
    "Brokerage for your new rented home, paid by your employer": "नए किराए के घर की ब्रोकरेज, जो नियोक्ता ने चुकाई",
    "Rent deposit paid by your employer": "नियोक्ता की दी किराए की जमा राशि (deposit)",
    "A deposit you will get back or repay": "ऐसी जमा राशि जो आपको वापस मिलेगी या आप लौटाएँगे",
    "SBI lending rate for the deposit, % a year": "जमा राशि के लिए SBI की लोन दर, % सालाना",
    "Take it from SBI’s site for 1 April 2026. Blank: interest not counted": "1 अप्रैल 2026 की दर SBI की साइट से लें। खाली छोड़ें तो ब्याज नहीं गिना जाएगा",
    "Months the deposit stays with you this tax year": "इस कर वर्ष में जमा राशि कितने महीने आपके पास रहती है",
    "Blank means 12": "खाली छोड़ें तो 12",
    "Joining or relocation bonus paid with it": "साथ में मिला जॉइनिंग या रीलोकेशन बोनस",
    "Of that bonus, the part you repay in the same tax year": "उस बोनस में से जो हिस्सा आप उसी कर वर्ष में लौटाते हैं",
    "For the early-exit case; blank means none": "जल्दी नौकरी छोड़ने की स्थिति के लिए; खाली छोड़ें तो शून्य",
    "For the extra tax": "अतिरिक्त कर के लिए",
    "Your gross salary a year": "आपका सालाना कुल वेतन",
    "Before this package; blank skips the tax": "इस पैकेज से पहले; खाली छोड़ें तो कर नहीं निकाला जाएगा",
    "Old regime deductions": "पुरानी व्यवस्था की कटौतियाँ",
    "80C, 80D and the rest (now sections 123 to 154). Old regime only": "80C, 80D और बाक़ी (अब धारा 123 से 154)। सिर्फ़ पुरानी व्यवस्था में",
    # relocation-allowance-calculator: what static/t/sx-reloc.js writes
    "Enter the parts of your package to see what is taxable.": "अपने पैकेज के हिस्से डालें और देखें कि किस पर कर लगता है।",
    "Enter at least one part of your package: fares, goods, hotel, a lump sum, brokerage, a deposit or a joining bonus.":
        "पैकेज का कम से कम एक हिस्सा डालें: किराया-भाड़ा, सामान, होटल, एकमुश्त रकम, ब्रोकरेज, जमा राशि या जॉइनिंग बोनस।",
    "The part of the lump sum you can show bills for is more than the lump sum. Lower it.": "एकमुश्त रकम का जिस हिस्से के बिल हैं, वह एकमुश्त रकम से ज़्यादा है। उसे कम करें।",
    "You entered a hotel cost: enter the number of days you stayed too.": "आपने होटल का ख़र्च डाला है: कितने दिन ठहरे, यह भी डालें।",
    "Check the days or months: a hotel stay or a deposit year can’t be longer than a year.": "दिन या महीने जाँचें: होटल का ठहराव या जमा राशि का साल एक साल से लंबा नहीं हो सकता।",
    "The bonus you repay is more than the bonus you got. Lower it.": "लौटाया बोनस मिले बोनस से ज़्यादा है। उसे कम करें।",
    "Taxable. A move for a new job is not a transfer, so the transfer exemption may not apply; some employers still treat it as exempt, so ask payroll.": _MOVE_TAX,
    "Tax-free to the extent actually spent, as expenses on transfer (Schedule III, rule 280).": "तबादले के ख़र्च के रूप में, जितना असल में ख़र्च हुआ उतना कर-मुक्त (अनुसूची III, नियम 280)।",
    "Taxable until you show bills: the exemption covers only what you actually spent.": "जब तक बिल न दिखाएँ, कर योग्य: छूट सिर्फ़ असल ख़र्च पर है।",
    "Packing and moving goods": "सामान की पैकिंग और ढुलाई",
    "Part of the cost of moving goods, so tax-free with the bill. Payroll practice varies: confirm with your employer.":
        "सामान ढुलाई के ख़र्च का हिस्सा, इसलिए बिल के साथ कर-मुक्त। payroll का तरीक़ा अलग-अलग होता है: नियोक्ता से पुष्टि करें।",
    "Tax-free: hotel accommodation on transfer for up to 15 days in all is not valued as a perquisite (rule 15).":
        "कर-मुक्त: तबादले पर कुल 15 दिन तक का होटल ठहराव अनुलाभ (perquisite) नहीं गिना जाता (नियम 15)।",
    "Taxable as salary.": "वेतन की तरह कर योग्य।",
    "Taxable as salary: an allowance with no bills for the move is not exempt.": "वेतन की तरह कर योग्य: स्थानांतरण के बिलों के बिना भत्ते पर छूट नहीं।",
    "Brokerage paid for you": "आपके लिए चुकाई ब्रोकरेज",
    "Taxable: your employer is meeting a personal bill of yours (perquisite).": "कर योग्य: नियोक्ता आपका निजी बिल चुका रहा है (अनुलाभ)।",
    "Rent deposit paid for you": "आपके लिए दी किराए की जमा राशि",
    "Not taxed: interest-free loans from your employer of ₹2 lakh or less in all are not valued (rule 15). Count any other loan from your employer towards the ₹2 lakh.":
        "कर नहीं: नियोक्ता से कुल ₹2 लाख या कम के बिना ब्याज लोन का मूल्य नहीं गिना जाता (नियम 15)। नियोक्ता से लिया कोई और लोन भी इन ₹2 लाख में गिनें।",
    "Interest-free loan: the taxable part is notional interest at the SBI rate. Enter that rate to count it.":
        "बिना ब्याज का लोन: कर योग्य हिस्सा SBI दर पर काल्पनिक ब्याज है। उसे गिनने के लिए वह दर डालें।",
    "Joining or relocation bonus": "जॉइनिंग या रीलोकेशन बोनस",
    "Taxable as salary, however it is paid.": "वेतन की तरह कर योग्य, चाहे जैसे भी मिले।",
    "Your package": "आपका पैकेज", "All items added": "सारी चीज़ें जोड़कर",
    "Items exempt under the transfer rules or not valued": "तबादले के नियमों में छूट वाली या जिनका मूल्य नहीं गिना जाता",
    "Added to your salary for the year": "साल के वेतन में जुड़ता है",
    "Tax on salary alone": "सिर्फ़ वेतन पर कर", "Tax with the taxable part": "कर योग्य हिस्से के साथ कर",
    "Difference, cess included": "अंतर, उपकर (cess) समेत",
    "The taxable amount falls by the bonus repaid": "कर योग्य रकम लौटाए बोनस जितनी घटती है",
    "Papers to keep": "रखने वाले काग़ज़",
    "Offer or transfer letter and the relocation policy, which show whether it is a transfer.": "ऑफ़र या तबादले का पत्र और रीलोकेशन पॉलिसी, जिनसे पता चले कि यह तबादला है या नहीं।",
    "Original bills and tickets, with dates and the old and new city.": "असली बिल और टिकट, तारीख़ों और पुराने और नए शहर के साथ।",
    "Packers and movers invoice and the transit insurance policy.": "पैकर्स एंड मूवर्स का बिल और रास्ते के बीमे की पॉलिसी।",
    "Hotel invoices and the check-in and check-out dates.": "होटल के बिल और चेक-इन और चेक-आउट की तारीख़ें।",
    "Rent agreement and brokerage receipt, if your employer paid them.": "किरायानामा और ब्रोकरेज की रसीद, अगर नियोक्ता ने चुकाए।",
    "Your claim form, and the Form 130 or payslip line that shows what payroll treated as taxable.": "आपका दावा फ़ॉर्म, और Form 130 या वेतन पर्ची की वह पंक्ति जिसमें दिखे कि payroll ने क्या कर योग्य माना।",
    "The bonus repayment clause, and the bank record and receipt if you repay it.": "बोनस लौटाने की शर्त, और लौटाने पर बैंक रिकॉर्ड और रसीद।",
    "If you leave early and repay the bonus": "अगर आप जल्दी छोड़ें और बोनस लौटाएँ",
    "Tax was deducted when the bonus was paid. If you repay it in the same tax year, your employer can adjust your salary and TDS. If you repay it in a later year, the law has no simple provision to take that tax back, so keep the receipt and ask a chartered accountant before you claim anything. Check whether your agreement asks for the gross or the after-tax amount.":
        "बोनस मिलते समय कर कट गया था। अगर आप उसे उसी कर वर्ष में लौटाते हैं, तो नियोक्ता आपके वेतन और TDS में समायोजन कर सकता है। बाद के साल में लौटाएँ, तो क़ानून में "
        "वह कर वापस पाने का कोई सीधा प्रावधान नहीं, इसलिए रसीद रखें और कुछ भी दावा करने से पहले चार्टर्ड अकाउंटेंट से पूछें। देखें कि आपका अनुबंध कुल रकम माँगता है या कर के बाद की।",
    "<b>New job, not a transfer.</b> The tax-free rules are written for employees transferred by an employer. For a move on joining, this page counts the moving costs as taxable, the cautious reading. Many employers still pay them tax-free: ask payroll on what basis.":
        "<b>नई नौकरी, तबादला नहीं।</b> कर-मुक्त नियम उन कर्मचारियों के लिए हैं जिनका नियोक्ता तबादला करता है। नौकरी जॉइन करने पर जगह बदलने में यह पन्ना सावधानी के तौर पर "
        "स्थानांतरण के ख़र्च को कर योग्य गिनता है। कई नियोक्ता फिर भी इन्हें कर-मुक्त देते हैं: payroll से पूछें कि किस आधार पर।",
    "New job, not a transfer.": "नई नौकरी, तबादला नहीं।",
    "The tax-free rules are written for employees transferred by an employer. For a move on joining, this page counts the moving costs as taxable, the cautious reading. Many employers still pay them tax-free: ask payroll on what basis.":
        "कर-मुक्त नियम उन कर्मचारियों के लिए हैं जिनका नियोक्ता तबादला करता है। नौकरी जॉइन करने पर जगह बदलने में यह पन्ना सावधानी के तौर पर "
        "स्थानांतरण के ख़र्च को कर योग्य गिनता है। कई नियोक्ता फिर भी इन्हें कर-मुक्त देते हैं: payroll से पूछें कि किस आधार पर।",
    "<b>No bills yet.</b> An allowance you can’t back with bills is taxed. Keep the bills, and your employer or your return can treat what you spent as exempt.":
        "<b>अभी बिल नहीं।</b> जिस भत्ते के बिल नहीं, उस पर कर लगता है। बिल रखें, ताकि नियोक्ता या आपका रिटर्न ख़र्च की गई रकम को छूट में गिन सके।",
    "No bills yet.": "अभी बिल नहीं।",
    "An allowance you can’t back with bills is taxed. Keep the bills, and your employer or your return can treat what you spent as exempt.":
        "जिस भत्ते के बिल नहीं, उस पर कर लगता है। बिल रखें, ताकि नियोक्ता या आपका रिटर्न ख़र्च की गई रकम को छूट में गिन सके।",
    "<b>Hotel over 15 days.</b> The 15-day relief is lost for the whole stay, not just the days after day 15.":
        "<b>होटल 15 दिन से ज़्यादा।</b> 15 दिन की छूट पूरे ठहराव के लिए चली जाती है, सिर्फ़ 15वें दिन के बाद के दिनों के लिए नहीं।",
    "Hotel over 15 days.": "होटल 15 दिन से ज़्यादा।",
    "The 15-day relief is lost for the whole stay, not just the days after day 15.": "15 दिन की छूट पूरे ठहराव के लिए चली जाती है, सिर्फ़ 15वें दिन के बाद के दिनों के लिए नहीं।",
    "It adds no tax at your income.": "आपकी आय पर इससे कोई कर नहीं बढ़ता।",
    "Enter your gross salary to see the extra tax.": "अतिरिक्त कर देखने के लिए अपना कुल वेतन डालें।",
    "Item": "मद", "Amount": "रकम", "Why": "क्यों", "Total": "कुल",
    "Rule numbers are from the Income-tax Rules, 2026 as listed under sources; the hotel valuation and the 15-day relief should be checked against the notified text. See a chartered accountant for a large package or a mix of direct and cash payments.":
        "नियमों की संख्याएँ स्रोतों में दिए आयकर नियम, 2026 से हैं; होटल का मूल्यांकन और 15 दिन की छूट अधिसूचित पाठ से मिलाकर देखनी चाहिए। बड़े पैकेज के लिए, "
        "या सीधे और नक़द भुगतान के मेल के लिए, चार्टर्ड अकाउंटेंट से मिलें।",
}

P = [
    # relocation-allowance-calculator: what static/t/sx-reloc.js writes
    (r"^Your relocation package, (\d{4}-\d{2})$", "आपका रीलोकेशन पैकेज, $1"),
    (r"^Temporary hotel stay, (\d+(?:\.\d+)?) days?$", "होटल में अस्थायी ठहराव, $1 दिन"),
    (r"^Taxable at the lower of the hotel bill and ([\d.]+%) of salary for the days \(rule 15\); the 15-day relief is for a transfer\.( Enter your salary for the [\d.]+% test; until then the full bill is counted\.)?$",
     "होटल के बिल और उन दिनों के वेतन के $1 में जो कम हो, उस पर कर योग्य (नियम 15); 15 दिन की छूट तबादले के लिए है।$2"),
    (r"^Over 15 days, so the whole stay is valued: the lower of the hotel bill and ([\d.]+%) of salary for the days \(rule 15\)\.( Enter your salary for the [\d.]+% test; until then the full bill is counted\.)?$",
     "15 दिन से ज़्यादा, इसलिए पूरे ठहराव का मूल्य लगता है: होटल के बिल और उन दिनों के वेतन के $1 में जो कम हो (नियम 15)।$2"),
    (r"^Enter your salary for the ([\d.]+%) test; until then the full bill is counted\.$", " $1 की जाँच के लिए अपना वेतन डालें; तब तक पूरा बिल गिना गया है।"),
    (r"^Tax-free up to the " + A + r" you spent on the move and can show bills for; the rest is salary\.$",
     "स्थानांतरण पर ख़र्च किए और बिल से साबित $1 तक कर-मुक्त; बाक़ी वेतन है।"),
    (r"^A deposit you will get back or repay is an interest-free loan: the notional interest at the SBI rate \(([\d.]+%) for (\d+(?:\.\d+)?) months\) is taxed, not the deposit\.$",
     "जो जमा राशि वापस मिलेगी या लौटानी है, वह बिना ब्याज का लोन है: कर SBI दर पर काल्पनिक ब्याज ($2 महीने के लिए $1) पर लगता है, जमा राशि पर नहीं।"),
    (r"^Gross salary " + A + r" in the (new|old) regime$", "कुल वेतन $1, $2 व्यवस्था में"),
    (r"^Salary plus " + A + r"$", "वेतन जोड़ $1"),
    (r"^Tax saved if you repay " + A + r" in the same tax year$", "उसी कर वर्ष में $1 लौटाने पर बचा कर"),
    (r"^Tax was deducted when the bonus was paid\. If you repay it in the same tax year, your employer can adjust your salary and TDS: that is worth about " + A
     + r" here\. If you repay it in a later year, the law has no simple provision to take that tax back, so keep the receipt and ask a chartered accountant before you claim anything\. Check whether your agreement asks for the gross or the after-tax amount\.$",
     "बोनस मिलते समय कर कट गया था। अगर आप उसे उसी कर वर्ष में लौटाते हैं, तो नियोक्ता आपके वेतन और TDS में समायोजन कर सकता है: यहाँ इसकी क़ीमत लगभग $1 है। बाद के साल में लौटाएँ, तो क़ानून में "
     "वह कर वापस पाने का कोई सीधा प्रावधान नहीं, इसलिए रसीद रखें और कुछ भी दावा करने से पहले चार्टर्ड अकाउंटेंट से पूछें। देखें कि आपका अनुबंध कुल रकम माँगता है या कर के बाद की।"),
    (r"^" + _EM + A + _EM2 + r" of your " + A + r" package is taxable$", "आपके $4 के पैकेज में से $1$2$3 कर योग्य है"),
    (r"^All of your " + _EM + A + _EM2 + r" package is tax-free$", "आपका पूरा $1$2$3 का पैकेज कर-मुक्त है"),
    (r"^That adds about " + A + r" to your tax for the year, cess included\. Tax-free: " + A + r"\.$", "इससे साल का आपका कर लगभग $1 बढ़ता है, उपकर (cess) समेत। कर-मुक्त: $2।"),
    (r"^It adds no tax at your income\. Tax-free: " + A + r"\.$", "आपकी आय पर इससे कोई कर नहीं बढ़ता। कर-मुक्त: $1।"),
    (r"^Enter your gross salary to see the extra tax\. Tax-free: " + A + r"\.$", "अतिरिक्त कर देखने के लिए अपना कुल वेतन डालें। कर-मुक्त: $1।"),
    (r"^My relocation package: " + A + r" taxable, " + A + r" tax-free\.$", "मेरा रीलोकेशन पैकेज: $1 कर योग्य, $2 कर-मुक्त।"),
]
