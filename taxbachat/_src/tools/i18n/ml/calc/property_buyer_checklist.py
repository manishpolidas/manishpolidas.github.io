"""ml page ml/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='വസ്തു വാങ്ങുന്നയാളുടെ നികുതി ചെക്ക്\u200cലിസ്റ്റ്',
    title='വീട് വാങ്ങുമ്പോൾ നികുതി ചെക്ക്\u200cലിസ്റ്റ്: TDS, സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം, പണം' + " | " + C.SITE_NAME,
    desc='വീട്, ഫ്ലാറ്റ് അല്ലെങ്കിൽ പ്ലോട്ട് വാങ്ങുകയാണോ? പിടിക്കേണ്ട TDS, അടയ്ക്കേണ്ട തീയതി, മൂല്യ വ്യത്യാസം, പണ പരിധി, NRI വിൽപ്പനക്കാരന്റെ നിയമം.',
    blurb='വീടോ പ്ലോട്ടോ വാങ്ങുകയാണോ: പിടിക്കേണ്ട TDS, അടയ്ക്കേണ്ട തീയതി, സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യ വ്യത്യാസം, പണ പരിധി, NRI വിൽപ്പനക്കാരന്റെ നിയമം.',
    h1='വസ്തു വാങ്ങുന്നയാളുടെ നികുതി ചെക്ക്\u200cലിസ്റ്റ്',
    lede='വീട്, ഫ്ലാറ്റ് അല്ലെങ്കിൽ പ്ലോട്ട് വാങ്ങുകയാണോ? വില, സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം, പണം നൽകുന്ന തീയതി എന്നിവ നൽകുക. എത്ര TDS പിടിക്കണം, എപ്പോഴേക്ക് അടയ്ക്കണം, മൂല്യ വ്യത്യാസം നിങ്ങളുടെ വരുമാനമാണോ, പണമായി നൽകാമോ, വിൽപ്പനക്കാരൻ പ്രവാസിയാണെങ്കിൽ എന്ത് മാറും എന്നിവ കാണാം.',
    small='1 ഏപ്രിൽ 2026 മുതൽ മറ്റൊരു വ്യക്തിയിൽ നിന്ന് ഭൂമിയോ കെട്ടിടമോ (കൃഷിഭൂമി അല്ല) വാങ്ങുന്ന വ്യക്തിക്ക്. TDS, വ്യത്യാസം, പണ നിയമം എന്നിവ ഈ സൈറ്റിലെ വസ്തു TDS, NRI വസ്തു TDS, സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യ വ്യത്യാസം, പണ നിയമ കാൽക്കുലേറ്ററുകൾ കൊണ്ട് കണക്കാക്കുന്നു.' + ' ' + SHORT,
    secs=[
        ('ചെക്ക്\u200cലിസ്റ്റ് എങ്ങനെ തയ്യാറാകുന്നു', [
            'ആദ്യം വിൽപ്പനക്കാരന്റെ PAN വാങ്ങുക. PAN ഇല്ലെങ്കിൽ TDS കുറഞ്ഞത് 20% (വകുപ്പ് 397(2)). ഇന്ത്യയിൽ താമസക്കാരനായ വിൽപ്പനക്കാരൻ: വിലയോ സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യമോ, ഏതാണോ കൂടുതൽ അതിന്റെ 1%, ഇവയിലൊന്ന് ₹50 ലക്ഷമോ അതിലധികമോ ആണെങ്കിൽ (വകുപ്പ് 393(1), പട്ടിക ക്രമം 3(i), പഴയ 194-IA; Note 3, ധനകാര്യ നിയമം, 2026 പ്രകാരം മാറ്റിയത്).',
            'പിടിച്ച മാസം അവസാനിച്ച് മുപ്പത് ദിവസത്തിനകം ഇ-ഫയലിംഗ് പോർട്ടലിൽ Form 141 വഴി TDS അടയ്ക്കുക (നിയമം 218(3)); അതിനുശേഷം പതിനഞ്ച് ദിവസത്തിനകം വിൽപ്പനക്കാരന് Form 132 നൽകുക. TAN വേണ്ട. പ്രവാസി വിൽപ്പനക്കാരൻ: മുഴുവൻ വിലയിലും മൂലധന നേട്ട നിരക്ക്, സർചാർജും സെസ്സും ചേർത്ത്, ₹50 ലക്ഷം പരിധിയില്ല (വകുപ്പ് 393(2), പഴയ 195).',
        ]),
        ('സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യ വ്യത്യാസവും പണവും', [
            'സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം വിലയേക്കാൾ, ₹50,000-ഉം വിലയുടെ 10%-ഉം ഇവയിൽ കൂടുതലുള്ളതിനേക്കാൾ അധികമാണെങ്കിൽ, മുഴുവൻ വ്യത്യാസവും നിങ്ങളുടെ മറ്റ് സ്രോതസ്സുകളിൽ നിന്നുള്ള വരുമാനമാണ് (വകുപ്പ് 92(2)(m), പഴയ 56(2)(x)). ബന്ധുവിൽ നിന്ന് വാങ്ങിയാൽ ഈ നിയമം ബാധകമല്ല.',
            'വിൽപ്പനക്കാരൻ ഒരു വസ്തുവിനായി ₹20,000-ഓ അതിലധികമോ പണമായി വാങ്ങരുത്, അഡ്വാൻസും ഉൾപ്പെടെ (വകുപ്പ് 185; വകുപ്പ് 189(c)-ൽ “specified sum”); അല്ലെങ്കിൽ അത്രയും തുക പിഴ വരാം (വകുപ്പ് 450). അക്കൗണ്ട് പേയീ ചെക്ക്, ഡ്രാഫ്റ്റ് അല്ലെങ്കിൽ ബാങ്ക് ട്രാൻസ്ഫർ വഴി നൽകുക.',
        ]),
        ('ഉദാഹരണം', [
            'ആശ ഒരു താമസക്കാരനിൽ നിന്ന് ₹80,00,000-ന് ഫ്ലാറ്റ് വാങ്ങി 20 ഓഗസ്റ്റ് 2026-ന് രജിസ്റ്റർ ചെയ്യുന്നു. സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം ₹92,00,000. TDS കൂടിയ തുകയുടെ 1%: ₹92,000; വിൽപ്പനക്കാരന് ₹79,08,000. Form 141 വഴി 30 സെപ്റ്റംബർ 2026-നകം അടയ്ക്കൽ, Form 132 15 ഒക്ടോബർ 2026-നകം. വ്യത്യാസം ₹12,00,000, ₹8,00,000-ൽ കൂടുതൽ: ഇത് 2026-27-ൽ അവരുടെ വരുമാനം.',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'ഇടപാട്',
    'The seller is':
        'വിൽപ്പനക്കാരൻ',
    'Resident in India':
        'ഇന്ത്യയിൽ താമസക്കാരൻ',
    'Non-resident (NRI)':
        'പ്രവാസി (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'നികുതിയുടെ കണക്കിൽ, പൗരത്വമല്ല. വിൽപ്പനക്കാരൻ പ്രവാസിയെങ്കിൽ TDS വേറെ',
    'Price you pay':
        'നിങ്ങൾ നൽകുന്ന വില',
    'All of it: the token, the advances and the rest':
        'മുഴുവൻ: ടോക്കൺ, അഡ്വാൻസുകൾ, ബാക്കി',
    'Stamp duty value':
        'സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'രജിസ്ട്രാർ എടുക്കുന്ന ന്യായവില. വിലയ്ക്ക് തുല്യമെങ്കിൽ ഒഴിച്ചിടുക',
    'Date you pay':
        'പണം നൽകുന്ന തീയതി',
    'The registration date, or the day you pay most of the price':
        'രജിസ്ട്രേഷൻ തീയതി, അല്ലെങ്കിൽ വിലയുടെ ഭൂരിഭാഗം നൽകുന്ന ദിവസം',
    'The seller has not given me a PAN':
        'വിൽപ്പനക്കാരൻ എനിക്ക് PAN തന്നിട്ടില്ല',
    'Paid in cash':
        'പണമായി നൽകിയത്',
    'Any part of the price, the token or an advance, in cash':
        'വില, ടോക്കൺ അല്ലെങ്കിൽ അഡ്വാൻസിന്റെ ഏതു ഭാഗവും, പണമായി',
    'Agreement signed before registration':
        'രജിസ്ട്രേഷന് മുൻപ് ഒപ്പിട്ട കരാർ',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'വില നിശ്ചയിച്ച കരാർ രജിസ്ട്രേഷനേക്കാൾ മുൻപുള്ള തീയതിയിൽ ഒപ്പിട്ടു',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'വിലയുടെ ഒരു ഭാഗം കരാർ തീയതിയിലോ മുൻപോ അക്കൗണ്ട് പേയീ ചെക്ക്, ഡ്രാഫ്റ്റ് അല്ലെങ്കിൽ ബാങ്ക് ട്രാൻസ്ഫർ വഴി നൽകി',
    'Stamp duty value on the agreement date':
        'കരാർ തീയതിയിലെ സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം',
    'Used instead of the value above when both boxes are ticked':
        'രണ്ട് ബോക്സിലും ടിക്ക് ഉണ്ടെങ്കിൽ മുകളിലെ മൂല്യത്തിന് പകരം ഇത് എടുക്കും',
    'You and the seller':
        'നിങ്ങളും വിൽപ്പനക്കാരനും',
    'I am buying from a relative':
        'ഞാൻ ഒരു ബന്ധുവിൽ നിന്നാണ് വാങ്ങുന്നത്',
    'Your other taxable income this year':
        'ഈ വർഷത്തെ നിങ്ങളുടെ മറ്റ് നികുതി വിധേയ വരുമാനം',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'കിഴിവുകൾക്ക് ശേഷം. സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യ വ്യത്യാസത്തിന്മേലുള്ള നികുതി കണക്കാക്കാൻ മാത്രം',
    'A non-resident seller has owned it':
        'പ്രവാസി വിൽപ്പനക്കാരന്റെ കൈവശം ഇത് എത്ര കാലമായി',
    'More than 24 months':
        '24 മാസത്തിലധികം',
    '24 months or less':
        '24 മാസമോ കുറവോ',
    'Your purchase':
        'നിങ്ങളുടെ വാങ്ങൽ',
    'Enter the price you pay to see your checklist.':
        'നിങ്ങളുടെ ചെക്ക്\u200cലിസ്റ്റ് കാണാൻ നിങ്ങൾ നൽകുന്ന വില നൽകുക.',
    'TDS on each payment, with joint buyers or sellers':
        'ഓരോ പേയ്\u200cമെന്റിലും TDS, കൂട്ടു വാങ്ങുന്നവരോ വിൽപ്പനക്കാരോ ഉൾപ്പെടെ',
    'Check the date you pay.':
        'പണം നൽകുന്ന തീയതി പരിശോധിക്കുക.',
    'Seller':
        'വിൽപ്പനക്കാരൻ',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'വിൽപ്പനക്കാരൻ PAN തന്നിട്ടില്ല: നിയമം 217-ലെ വിവരങ്ങൾ നൽകിയില്ലെങ്കിൽ ഉയർന്ന നിരക്ക് വരാം. അവ രേഖാമൂലം ചോദിക്കുക.',
    'Check the seller’s PAN before the first payment.':
        'ആദ്യ പേയ്\u200cമെന്റിന് മുൻപ് വിൽപ്പനക്കാരന്റെ PAN പരിശോധിക്കുക.',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യത്തിന്മേലാണ്, കാരണം അത് വിലയേക്കാൾ കൂടുതലാണ്.',
    'TDS rate':
        'TDS നിരക്ക്',
    'TDS to deduct':
        'പിടിക്കേണ്ട TDS',
    'You pay the seller':
        'നിങ്ങൾ വിൽപ്പനക്കാരന് നൽകുന്നത്',
    'Deposit the TDS by':
        'TDS അടയ്ക്കേണ്ട അവസാന തീയതി',
    'Give the seller Form 132 by':
        'വിൽപ്പനക്കാരന് Form 132 നൽകേണ്ട അവസാന തീയതി',
    'File Form 144 by':
        'Form 144 ഫയൽ ചെയ്യേണ്ട അവസാന തീയതി',
    'Give the seller Form 131 by':
        'വിൽപ്പനക്കാരന് Form 131 നൽകേണ്ട അവസാന തീയതി',
    'Enter the date you pay to see the deposit dates.':
        'അടയ്ക്കേണ്ട തീയതികൾ കാണാൻ പണം നൽകുന്ന തീയതി നൽകുക.',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'ബന്ധുവിൽ നിന്നുള്ള വാങ്ങൽ: സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യ വ്യത്യാസം നിങ്ങളുടെ വരുമാനമല്ല (വകുപ്പ് 92(3)).',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'രജിസ്ട്രാറോട് സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം ചോദിക്കുക: അത് വിലയേക്കാൾ പരിധിയിലധികം കൂടുതലാണെങ്കിൽ, വ്യത്യാസം നിങ്ങളുടെ വരുമാനമാണ്.',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'കരാർ തീയതിയിലെ സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം എടുത്തു: കരാർ നേരത്തെ ഒപ്പിട്ടു, ഒരു ഭാഗം ബാങ്ക് വഴി നൽകി.',
    'The stamp duty value is not above the price: no income to declare.':
        'സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം വിലയേക്കാൾ കൂടുതലല്ല: കാണിക്കേണ്ട വരുമാനമില്ല.',
    'Stamp duty value above the price':
        'വിലയേക്കാൾ കൂടുതലുള്ള സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം',
    'Limit for the gap':
        'വ്യത്യാസത്തിന്റെ പരിധി',
    'Income to declare':
        'കാണിക്കേണ്ട വരുമാനം',
    'Estimated extra tax, with cess':
        'കണക്കാക്കിയ അധിക നികുതി, സെസ് ഉൾപ്പെടെ',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'അധിക നികുതി, നിങ്ങൾ നൽകിയ മറ്റ് വരുമാനത്തിൽ നിന്ന് സ്ലാബ് നിരക്കുകളിൽ കണക്കാക്കിയ ഏകദേശ തുകയാണ്.',
    'Cash limit (section 185)':
        'പണ പരിധി (വകുപ്പ് 185)',
    'The cash is more than the price: check the figures.':
        'പണം വിലയേക്കാൾ കൂടുതലാണ്: തുകകൾ പരിശോധിക്കുക.',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'ഓരോ പേയ്\u200cമെന്റിൽ നിന്നും TDS പിടിക്കും. മുകളിലെ തീയതികൾ നിങ്ങൾ നൽകിയ തീയതിയിലെ പേയ്\u200cമെന്റിനുള്ളതാണ്; മറ്റൊരു മാസം നൽകിയ ടോക്കണിനോ ഗഡുവിനോ സ്വന്തം തീയതികളുണ്ട്.',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'വിൽപ്പനക്കാരൻ വിൽപ്പനയ്ക്ക് മുൻപ് കുറഞ്ഞ കിഴിവ് സർട്ടിഫിക്കറ്റ് (Form 128) വാങ്ങിയാൽ ഈ TDS കുറയാം.',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'തുകകൾ ഈ സൈറ്റിലെ TDS, സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം, പണ നിയമ കാൽക്കുലേറ്ററുകൾ കൊണ്ട് കണക്കാക്കിയതാണ്. ഇത് വിവരമാണ്, ഉപദേശമല്ല.',
    'Your checklist':
        'നിങ്ങളുടെ ചെക്ക്\u200cലിസ്റ്റ്',
    'Download calendar file (.ics)':
        'കലണ്ടർ ഫയൽ (.ics) ഡൗൺലോഡ് ചെയ്യുക',
    'No TDS to deduct':
        'പിടിക്കേണ്ട TDS ഇല്ല',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'പിടിക്കേണ്ട TDS: $1$2$3, $4-നകം അടയ്ക്കുക'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'പിടിക്കേണ്ട TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'നിങ്ങൾ വിൽപ്പനക്കാരന് $1 നൽകുന്നു.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'നിങ്ങൾ വിൽപ്പനക്കാരന് $1 നൽകുന്നു. ഒരു കാര്യത്തിൽ കൂടി നടപടി വേണം: ചെക്ക്\u200cലിസ്റ്റ് കാണുക.'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'നിങ്ങൾ വിൽപ്പനക്കാരന് $1 നൽകുന്നു. രണ്ട് കാര്യങ്ങളിൽ കൂടി നടപടി വേണം: ചെക്ക്\u200cലിസ്റ്റ് കാണുക.'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ഈ ചെക്ക്\u200cലിസ്റ്റ് ആദായനികുതി നിയമം, 2025 പ്രകാരം $1 മുതലുള്ള പേയ്\u200cമെന്റുകൾക്കാണ്.'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'വിൽപ്പനക്കാരൻ PAN തന്നിട്ടില്ല, അതിനാൽ TDS $1 (വകുപ്പ് 397(2)). പണം നൽകും മുൻപ് PAN ചോദിക്കുക.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'നിങ്ങൾ നൽകുന്നതിൽ നിന്ന് $1 TDS ആയി പിടിക്കുക, ടോക്കണും അഡ്വാൻസുകളും ഉൾപ്പെടെ.'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'TDS ഇല്ല: വിലയും സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യവും $1-ൽ താഴെയാണ്.'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS ആയി പിടിക്കുക (മുഴുവൻ വിലയുടെ $2): വിൽപ്പനക്കാരൻ പ്രവാസിയാണ്, അതിനാൽ $3 അല്ല, മൂലധന നേട്ട നിരക്ക് ബാധകം.'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ഇ-ഫയലിംഗ് പോർട്ടലിൽ Form 141 (Schedule E) വഴി $1-നകം TDS അടയ്ക്കുക.'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ഇ-ഫയലിംഗ് പോർട്ടലിൽ Form 141 വഴി $1-നകം TDS അടയ്ക്കുക. TAN വേണ്ട.'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1-നകം വിൽപ്പനക്കാരന് Form 132 നൽകുക.'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN എടുത്ത്, $1-നകം TDS അടച്ച്, $2-നകം Form 144 ഫയൽ ചെയ്യുക.'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1-നകം വിൽപ്പനക്കാരന് Form 131 നൽകുക.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം വിലയേക്കാൾ $1 കൂടുതൽ, $2 പരിധിയേക്കാൾ അധികം: $4-ലെ റിട്ടേണിൽ $3 മറ്റ് സ്രോതസ്സുകളിൽ നിന്നുള്ള വരുമാനമായി കാണിക്കുക (വകുപ്പ് 92(2)(m)).'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'വിൽക്കുമ്പോൾ നിങ്ങളുടെ ചെലവ് സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യമാണ്, $1.'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'റിട്ടേൺ അവസാന തീയതി $1: വ്യത്യാസം മറ്റ് സ്രോതസ്സുകളിൽ നിന്നുള്ള വരുമാനമായി കാണിക്കുക.'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം വിലയേക്കാൾ $1 കൂടുതൽ, $2 പരിധിക്കുള്ളിൽ: കാണിക്കേണ്ട വരുമാനമില്ല.'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 പണം, $2-ൽ താഴെ (വകുപ്പ് 185). ബാക്കി അക്കൗണ്ട് പേയീ ചെക്ക്, ഡ്രാഫ്റ്റ് അല്ലെങ്കിൽ ബാങ്ക് ട്രാൻസ്ഫർ വഴി നൽകുക.'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 പണമായി അനുവദനീയമല്ല: വിൽപ്പനക്കാരൻ ഒരു വസ്തുവിനായി $2-ഓ അതിലധികമോ പണമായി വാങ്ങരുത്, അഡ്വാൻസും ഉൾപ്പെടെ (വകുപ്പ് 185). അക്കൗണ്ട് പേയീ ചെക്ക്, ഡ്രാഫ്റ്റ് അല്ലെങ്കിൽ ബാങ്ക് ട്രാൻസ്ഫർ വഴി നൽകുക.'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'അക്കൗണ്ട് പേയീ ചെക്ക്, ഡ്രാഫ്റ്റ് അല്ലെങ്കിൽ ബാങ്ക് ട്രാൻസ്ഫർ വഴി നൽകുക: വിൽപ്പനക്കാരൻ ഒരു വസ്തുവിനായി $1-ഓ അതിലധികമോ പണമായി വാങ്ങരുത് (വകുപ്പ് 185).'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
