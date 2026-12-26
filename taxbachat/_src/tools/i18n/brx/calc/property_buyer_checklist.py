"""brx page brx/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='सम्पत्ति बायग्रानि खाजना नायसंनाय फारिलाइ',
    title='न बायनाय समाव खाजना नायसंनाय फारिलाइ: TDS, स्टाम्प फि दाम आरो नगद' + " | " + C.SITE_NAME,
    desc='न, फ्लेट एबा प्लट बायदों? खावनो गोनां TDS आरो जमा खालामनाय तारिख, स्टाम्प फि दामनि फारागि, नगदनि सिमा आरो NRI फानग्रानि आइन नाय।',
    blurb='न एबा प्लट बायदों: खावनो गोनां TDS आरो जमा खालामनाय तारिख, स्टाम्प फि दामनि फारागि, नगदनि सिमा आरो NRI फानग्रानि आइन।',
    h1='सम्पत्ति बायग्रानि खाजना नायसंनाय फारिलाइ',
    lede='न, फ्लेट एबा प्लट बायदों? दाम, स्टाम्प फि दाम आरो होनाय तारिख लिर। बबेसे TDS खावनो गोनां आरो माब्लासिम जमा खालामनो गोनां, स्टाम्प फि दामनि फारागिया नोंथांनि आय नामा, नगद हायो नामा, आरो फानग्राया थाग्रा नङा जायोब्ला मा सोलायो, बेखौ नायगोन।',
    small='1 एप्रिल 2026 निफ्राय गुबुन मानसिनिफ्राय हा एबा न-गाहा (आबादनि हा नङा) बायग्रा मानसिनि थाखाय। TDS, फारागि आरो नगदनि आइनखौ बे साइटनि सम्पत्ति TDS, NRI सम्पत्ति TDS, स्टाम्प फि दाम फारागि आरो नगद आइन कैलकुलेटरजों दिहुनो।' + ' ' + SHORT,
    secs=[
        ('फारिलाइआ माबोरै सोरजिजायो', [
            'गिबियावनो फानग्रानि PAN ला। PAN गैयाब्ला TDS खमैबो 20% (दफा 397(2))। थाग्रा फानग्रा: दाम एबा स्टाम्प फि दामनि गेजेराव जेबे बांसिन बेनि 1%, जेब्ला बेनि गेजेराव जायखिजाया ₹50 लाख एबा बांसिन (दफा 393(1), फारिलाइ नम्बर 3(i), गोजाम 194-IA; Note 3, फान्दो आइन, 2026 बादि सोलायनाय)।',
            'खावनाय दान जोबनायनिफ्राय तैबिस्ति सानसिङाव इ-फाइलिं पर्टेलआव Form 141 जों TDS जमा खालाम (आइन 218(3)), आरो बेनि उनाव जिबा सानसिङाव फानग्रानो Form 132 हो। TAN नांगौ नङा। थाग्रा नङा फानग्रा: गासै दामआव केपिटेल गेइननि दर, सारचार्ज आरो सेसजों, ₹50 लाखनि सिमा गैया (दफा 393(2), गोजाम 195)।',
        ]),
        ('स्टाम्प फि दामनि फारागि आरो नगद', [
            'स्टाम्प फि दामआ दामनिख्रुइ, ₹50,000 आरो दामनि 10% नि गेजेराव जेबे बांसिन बेनिख्रुइबो बांसिन जायोब्ला, गासै फारागिया नोंथांनि गुबुन फुंखानिफ्राय आय (दफा 92(2)(m), गोजाम 56(2)(x))। सोनांथिनिफ्राय बायोब्ला बे आइनआ लागो नङा।',
            'फानग्राया सम्पत्तिनि थाखाय ₹20,000 एबा बांसिन नगद लानो हाया, एडभान्सबो (दफा 185; दफा 189(c) आव “specified sum”), नङाब्ला बिखौ बेसेबां जोरिमाना होनो हायो (दफा 450)। एकाउन्ट पेयी चेक, ड्राफ्ट एबा बेंक ट्रान्सफारजों हो।',
        ]),
        ('बिदिन्थि', [
            'आशाया मोनसे थाग्रानिफ्राय ₹80,00,000 आव फ्लेट बायो आरो 20 आगस्ट 2026 आव रेजिस्ट्रि खालामो। स्टाम्प फि दाम ₹92,00,000। TDS बांसिन रांनि 1%: ₹92,000; फानग्रानो ₹79,08,000। Form 141 जों 30 सेप्टेम्बर 2026 सिम जमा, Form 132 15 अक्टोबर 2026 सिम। फारागि ₹12,00,000, ₹8,00,000 निख्रुइ बांसिन: बेयो 2026-27 आव बिनि आय।',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'बेसाद',
    'The seller is':
        'फानग्राया',
    'Resident in India':
        'भारतनि थाग्रा',
    'Non-resident (NRI)':
        'थाग्रा नङा (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'खाजनानि थाखाय, हादोरनि हाबा नङा। फानग्राया थाग्रा नङा जायोब्ला TDS गुबुन',
    'Price you pay':
        'नोंथां होनाय दाम',
    'All of it: the token, the advances and the rest':
        'गासैबो: टकेन, एडभान्स आरो बाकि',
    'Stamp duty value':
        'स्टाम्प फि दाम',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'रेजिस्ट्रारा लानाय सरकारि दाम। दामनि समान जायोब्ला लांदां दोन',
    'Date you pay':
        'होनाय तारिख',
    'The registration date, or the day you pay most of the price':
        'रेजिस्ट्रिनि तारिख, एबा दामनि बांसिन बाहागो होनाय सान',
    'The seller has not given me a PAN':
        'फानग्राया आंनो PAN होआखै',
    'Paid in cash':
        'नगदै होनाय',
    'Any part of the price, the token or an advance, in cash':
        'दाम, टकेन एबा एडभान्सनि जायखिजाया बाहागो, नगदै',
    'Agreement signed before registration':
        'रेजिस्ट्रिनि सिगां जानाय गावजानाय',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'दाम थि खालामनाय गावजानायआ रेजिस्ट्रिनि सिगांनि तारिखआव जाखांदोंमोन',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'दामनि खाबे बाहागो गावजानायनि तारिखआव एबा सिगां एकाउन्ट पेयी चेक, ड्राफ्ट एबा बेंक ट्रान्सफारजों होनाय जादोंमोन',
    'Stamp duty value on the agreement date':
        'गावजानायनि तारिखआव स्टाम्प फि दाम',
    'Used instead of the value above when both boxes are ticked':
        'मोननै बाकसोआवबो टिक दङोब्ला सायनि दामनि सोलायाव बेखौ लायो',
    'You and the seller':
        'नोंथां आरो फानग्रा',
    'I am buying from a relative':
        'आं मोनसे सोनांथिनिफ्राय बायदों',
    'Your other taxable income this year':
        'बे बोसोरआव नोंथांनि गुबुन खाजना गोनां आय',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'खावनायनि उनाव। स्टाम्प फि दामनि फारागियाव खाजनानि सानखानायनि थाखायल',
    'A non-resident seller has owned it':
        'थाग्रा नङा फानग्रानि आव बेयो बबेसे समनिफ्राय दं',
    'More than 24 months':
        '24 दाननिख्रुइ बांसिन',
    '24 months or less':
        '24 दान एबा खम',
    'Your purchase':
        'नोंथांनि बायनाय',
    'Enter the price you pay to see your checklist.':
        'नोंथांनि फारिलाइ नायनो नोंथां होनाय दाम लिर।',
    'TDS on each payment, with joint buyers or sellers':
        'होनाय फ्रोमबोआव TDS, लोगो बायग्रा एबा फानग्राफोरजों',
    'Check the date you pay.':
        'होनाय तारिख नायसं।',
    'Seller':
        'फानग्रा',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'फानग्राया PAN होआखै: आइन 217 नि फोरमायथि होआब्ला बांसिन दर लागो हायो। बेखौ लिरनानै बिना।',
    'Check the seller’s PAN before the first payment.':
        'गिबि होनायनि सिगां फानग्रानि PAN नायसं।',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS आ स्टाम्प फि दामआव, मानोना बेयो दामनिख्रुइ बांसिन।',
    'TDS rate':
        'TDS नि दर',
    'TDS to deduct':
        'खावनो गोनां TDS',
    'You pay the seller':
        'नोंथां फानग्रानो होयो',
    'Deposit the TDS by':
        'TDS जमा खालामनायनि जोबथा तारिख',
    'Give the seller Form 132 by':
        'फानग्रानो Form 132 होनायनि जोबथा तारिख',
    'File Form 144 by':
        'Form 144 दाखिल खालामनायनि जोबथा तारिख',
    'Give the seller Form 131 by':
        'फानग्रानो Form 131 होनायनि जोबथा तारिख',
    'Enter the date you pay to see the deposit dates.':
        'जमा खालामनाय तारिख नायनो होनाय तारिख लिर।',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'सोनांथिनिफ्राय बायनाय: स्टाम्प फि दामनि फारागिया नोंथांनि आय नङा (दफा 92(3))।',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'रेजिस्ट्रारनिफ्राय स्टाम्प फि दाम सोंनो: बेयो दामनिख्रुइ सिमानिख्रुइ बांसिन जायोब्ला, फारागिया नोंथांनि आय।',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'गावजानायनि तारिखनि स्टाम्प फि दाम लानाय जादों: गावजानायआ सिगांनो जादोंमोन आरो खाबे होनाय बेंकजों जादोंमोन।',
    'The stamp duty value is not above the price: no income to declare.':
        'स्टाम्प फि दामआ दामनिख्रुइ बांसिन नङा: दिन्थिनो गोनां आय गैया।',
    'Stamp duty value above the price':
        'दामनिख्रुइ बांसिन स्टाम्प फि दाम',
    'Limit for the gap':
        'फारागिनि सिमा',
    'Income to declare':
        'दिन्थिनो गोनां आय',
    'Estimated extra tax, with cess':
        'सानखानाय बांसिन खाजना, सेसजों',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'बांसिन खाजनाया नोंथां लिरनाय गुबुन आयनिफ्राय स्लेब दरआव सानखानाय।',
    'Cash limit (section 185)':
        'नगदनि सिमा (दफा 185)',
    'The cash is more than the price: check the figures.':
        'नगदआ दामनिख्रुइ बांसिन: अनजिमाफोर नायसं।',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'TDS आ होनाय फ्रोमबोनिफ्राय खावजायो। सायनि तारिखफोरा नोंथां लिरनाय तारिखनि होनायनि थाखाय; गुबुन दानाव होनाय टकेन एबा किस्तिनि गावनि तारिख दं।',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'फानग्राया फाननायनि सिगां खम खावनायनि सार्टिफिकेट (Form 128) लाब्ला बे TDS आ खमनो हायो।',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'अनजिमाफोरखौ बे साइटनि TDS, स्टाम्प फि दाम आरो नगद आइन कैलकुलेटरजों दिहुनदों। बेयो फोरमायथि, बुद्धि नङा।',
    'Your checklist':
        'नोंथांनि फारिलाइ',
    'Download calendar file (.ics)':
        'केलेन्डार फाइल (.ics) डाउनल’ड खालाम',
    'No TDS to deduct':
        'खावनो गोनां TDS गैया',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'खावनो गोनां TDS: $1$2$3, $4 सिम जमा खालाम'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'खावनो गोनां TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'नोंथां फानग्रानो $1 होयो।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'नोंथां फानग्रानो $1 होयो। गुबुन मोनसे मुवाव खामानि नांगौ: फारिलाइ नाय।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'नोंथां फानग्रानो $1 होयो। गुबुन मोननै मुवाव खामानि नांगौ: फारिलाइ नाय।'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'बे फारिलाइया आय खाजना आइन, 2025 बादि $1 निफ्राय जानाय होनायनि थाखाय।'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'फानग्राया PAN होआखै, बेनिखायनो TDS $1 (दफा 397(2))। होनायनि सिगां PAN बिना।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'नोंथां होनायनिफ्राय $1 TDS खाव, टकेन आरो एडभान्सबो लोगोसे।'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'TDS गैया: दाम आरो स्टाम्प फि दाम मोननैबो $1 निख्रुइ खम।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS खाव (गासै दामनि $2): फानग्राया थाग्रा नङा, बेनिखायनो $3 नङा, केपिटेल गेइननि दर लागो।'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'इ-फाइलिं पर्टेलआव Form 141 (Schedule E) जों $1 सिम TDS जमा खालाम।'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'इ-फाइलिं पर्टेलआव Form 141 जों $1 सिम TDS जमा खालाम। TAN नांगौ नङा।'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 सिम फानग्रानो Form 132 हो।'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN ला, $1 सिम TDS जमा खालाम आरो $2 सिम Form 144 दाखिल खालाम।'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 सिम फानग्रानो Form 131 हो।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'स्टाम्प फि दामआ दामनिख्रुइ $1 बांसिन, $2 नि सिमानिख्रुइ बांसिन: $4 नि रिटार्नआव $3 खौ गुबुन फुंखानिफ्राय आय महरै दिन्थि (दफा 92(2)(m))।'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'फाननाय समाव नोंथांनि खरसाया स्टाम्प फि दाम जागोन, $1।'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'रिटार्ननि जोबथा तारिख $1: फारागिखौ गुबुन फुंखानिफ्राय आय महरै दिन्थि।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'स्टाम्प फि दामआ दामनिख्रुइ $1 बांसिन, $2 नि सिमानि सिङाव: दिन्थिनो गोनां आय गैया।'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 नगद, $2 निख्रुइ खम (दफा 185)। बाकिखौ एकाउन्ट पेयी चेक, ड्राफ्ट एबा बेंक ट्रान्सफारजों हो।'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 नगद हाया: फानग्राया सम्पत्तिनि थाखाय $2 एबा बांसिन नगद लानो हाया, एडभान्सबो (दफा 185)। एकाउन्ट पेयी चेक, ड्राफ्ट एबा बेंक ट्रान्सफारजों हो।'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'एकाउन्ट पेयी चेक, ड्राफ्ट एबा बेंक ट्रान्सफारजों हो: फानग्राया सम्पत्तिनि थाखाय $1 एबा बांसिन नगद लानो हाया (दफा 185)।'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
