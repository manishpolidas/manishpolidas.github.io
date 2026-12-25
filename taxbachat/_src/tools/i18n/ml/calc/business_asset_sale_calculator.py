"""ml page ml/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='ബിസിനസ് ആസ്തി വിൽപ്പനയും തേയ്മാനവും',
    title='ബിസിനസ് ആസ്തി വിൽപ്പന: തേയ്മാനം, അവസാന മൂല്യം, ഹ്രസ്വകാല നേട്ടം' + " | " + C.SITE_NAME,
    desc='ബിസിനസ് ആസ്തി ബ്ലോക്കിൽ 2026-27-ലെ തേയ്മാനം, വർഷാവസാന എഴുതിയ മൂല്യം, വിൽപ്പനയിലെ ഹ്രസ്വകാല മൂലധന നേട്ടം, വകുപ്പ് 74 പ്രകാരം.',
    blurb='ബിസിനസിൽ ഉപയോഗിച്ച യന്ത്രം, കാർ അല്ലെങ്കിൽ കമ്പ്യൂട്ടർ വിൽക്കുമ്പോൾ വർഷത്തെ തേയ്മാനം, ബ്ലോക്കിന്റെ അവസാന മൂല്യം, ഹ്രസ്വകാല നേട്ടം.',
    h1='ബിസിനസ് ആസ്തി വിൽപ്പനയും തേയ്മാനവും',
    lede='വർഷാരംഭത്തിലെ ബ്ലോക്കിന്റെ മൂല്യം, നിങ്ങൾ വാങ്ങിയതും എപ്പോൾ മുതൽ ഉപയോഗിക്കുന്നുവെന്നതും, വിറ്റതും നൽകുക. വർഷത്തെ തേയ്മാനം, അടുത്ത വർഷത്തേക്ക് പോകുന്ന മൂല്യം, വിൽപ്പനയിലെ ഹ്രസ്വകാല മൂലധന നേട്ടമോ നഷ്ടമോ കാണാം.',
    small='ഒരു ബ്ലോക്ക്, നികുതി വർഷം 2026-27, സാധാരണ തേയ്മാനം മാത്രം (അധിക തേയ്മാനം ഇല്ല), ആസ്തി ബിസിനസിന് മാത്രം ഉപയോഗിച്ചത്, ബിസിനസ് കണക്കുപുസ്തകങ്ങളിൽ നടക്കുന്നു, അനുമാന നികുതി (presumptive tax)-യിൽ അല്ല. തേയ്മാനം വർഷത്തെ ലാഭം വരെ മാത്രം (വകുപ്പ് 33(11)).' + ' ' + SHORT,
    secs=[
        ('ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു', [
            'ഒരേ തരം ആസ്തികൾ ചേർന്ന് ഒരു ബ്ലോക്ക്, അതിന്റെ എഴുതിയ മൂല്യത്തിൽ അതിന്റെ നിരക്കിൽ തേയ്മാനം കിട്ടും (വകുപ്പ് 33(3), ചട്ടം 25, Appendix I). വർഷത്തിൽ വാങ്ങി {d} ദിവസത്തിൽ കുറവ് ഉപയോഗിച്ച ആസ്തിക്ക് ആ വർഷം പകുതി നിരക്ക് (വകുപ്പ് 33(4)).'.format(d=_R['halfDays']),
            'വിൽപ്പന വില, ആക്രി മൂല്യം ഉൾപ്പെടെ, ബ്ലോക്കിന്റെ മൂല്യത്തിൽ നിന്ന് കുറയ്ക്കും, പക്ഷേ പൂജ്യത്തിന് താഴെയല്ല (വകുപ്പ് 41(1)(c)). ഞങ്ങൾ അത് ആദ്യം മുഴുവൻ നിരക്കിലെ മൂല്യത്തിൽ നിന്നും, പിന്നെ പകുതി നിരക്കിലെ ആസ്തികളിൽ നിന്നും കുറയ്ക്കുന്നു, റിട്ടേണിലെ തേയ്മാന പട്ടികയിൽ ചെയ്തുവന്നതുപോലെ; നിങ്ങളുടെ നികുതി ഉപദേഷ്ടാവുമായി പരിശോധിക്കുക.',
            'വിൽപ്പന വില പ്രാരംഭ മൂല്യം, വർഷത്തിൽ വാങ്ങിയ ആസ്തികൾ, വിൽപ്പന ചെലവുകൾ ചേർന്നതിനേക്കാൾ കൂടുതലാണെങ്കിൽ, കൂടുതലുള്ളത് ഹ്രസ്വകാല മൂലധന നേട്ടമാണ്, ആസ്തികൾ എത്ര കാലം കൈവശം വച്ചാലും (വകുപ്പ് 74(2)).',
            'ബ്ലോക്കിലെ എല്ലാ ആസ്തികളും വിറ്റാൽ ആ വർഷം തേയ്മാനമില്ല: വിൽപ്പന വിലയിൽ നിന്ന് വിൽപ്പന ചെലവുകൾ, പ്രാരംഭ മൂല്യം, വർഷത്തെ വാങ്ങലുകൾ കുറച്ചത് ഹ്രസ്വകാല മൂലധന നേട്ടമോ നഷ്ടമോ ആണ് (വകുപ്പ് 74(3)).',
        ]),
        ('ചോദ്യങ്ങൾ', [
            'പത്ത് വർഷം പഴയ യന്ത്രം എന്തുകൊണ്ട് ഹ്രസ്വകാല ആസ്തി? വകുപ്പ് 74 തേയ്മാനം കിട്ടിയ ആസ്തികളുടെ ബ്ലോക്കിലെ എല്ലാ നേട്ടവും ഹ്രസ്വകാലമായി കണക്കാക്കുന്നു, അതിനാൽ ദീർഘകാല നിരക്കില്ല.',
            'വിൽപ്പന ചെലവുകൾ ബ്ലോക്കിന്റെ മൂല്യം കുറയ്ക്കുമോ? ഇല്ല. ബ്ലോക്കിൽ നിന്ന് വിൽപ്പന വില മാത്രമേ കുറയ്ക്കൂ (വകുപ്പ് 41(1)(c)); ചെലവുകൾ നേട്ടം കണക്കാക്കുമ്പോൾ മാത്രം (വകുപ്പ് 74(2)(a)).',
            'നിർമ്മാതാക്കൾക്ക് പുതിയ യന്ത്രങ്ങളിൽ കിട്ടുന്ന അധിക തേയ്മാനം (വകുപ്പ് 33(8)) ഇവിടെ ഉൾപ്പെടുത്തിയിട്ടില്ല.',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'ആസ്തികളുടെ ബ്ലോക്ക് (block of assets)',
    'Kind of asset (its depreciation rate)':
        'ആസ്തിയുടെ തരം (അതിന്റെ തേയ്മാന നിരക്ക്)',
    'Machinery and plant, general (15%)':
        'യന്ത്രങ്ങളും പ്ലാന്റും, പൊതുവായത് (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'റബ്ബർ, പ്ലാസ്റ്റിക് ഉൽപ്പന്ന ഫാക്ടറികളിലെ അച്ചുകൾ (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'മലിനീകരണ നിയന്ത്രണ, ഊർജ്ജ ലാഭ അല്ലെങ്കിൽ പുനരുപയോഗ ഊർജ്ജ പ്ലാന്റ് (40%)',
    'Computers and computer software (40%)':
        'കമ്പ്യൂട്ടറുകളും കമ്പ്യൂട്ടർ സോഫ്റ്റ്\u200cവെയറും (40%)',
    'Motor cars not run on hire (15%)':
        'വാടകയ്ക്ക് ഓടാത്ത മോട്ടോർ കാറുകൾ (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'വാടകയ്ക്ക് ഓടുന്ന ബസുകൾ, ലോറികൾ, ടാക്സികൾ (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'പ്രധാനമായും താമസത്തിനല്ലാത്ത കെട്ടിടങ്ങൾ, ഉദാ. ഫാക്ടറി, ഹോട്ടൽ അല്ലെങ്കിൽ ഗോഡൗൺ (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'പ്രധാനമായും താമസ കെട്ടിടങ്ങൾ, ഹോട്ടലുകളോ ബോർഡിംഗ് ഹൗസുകളോ അല്ല (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'പൂർണ്ണമായും താൽക്കാലിക നിർമ്മിതികൾ, ഉദാ. തടിയിലുള്ളവ (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'ഫർണിച്ചറും ഫിറ്റിംഗുകളും, വൈദ്യുത ഫിറ്റിംഗുകൾ ഉൾപ്പെടെ (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'നോ-ഹൗ, പേറ്റന്റുകൾ, പകർപ്പവകാശങ്ങൾ, ട്രേഡ്മാർക്കുകൾ, ലൈസൻസുകൾ, ഫ്രാഞ്ചൈസികൾ (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'നിരക്കുകൾ ആദായനികുതി ചട്ടങ്ങൾ, 2026-ലെ അനുബന്ധം I (Appendix I)-ൽ നിന്ന്',
    'Written-down value on 1 April 2026':
        '1 ഏപ്രിൽ 2026-ലെ എഴുതിയ മൂല്യം (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'വർഷാരംഭത്തിൽ ബ്ലോക്കിന്റെ മൂല്യം: കഴിഞ്ഞ വർഷത്തെ അവസാന മൂല്യം, അതിന്റെ തേയ്മാനത്തിന് ശേഷം',
    'Bought during the year':
        'വർഷത്തിൽ വാങ്ങിയവ',
    'First asset bought: cost':
        'ആദ്യം വാങ്ങിയ ആസ്തി: വില',
    'What it cost, with freight and installation':
        'അതിന്റെ വില, കടത്തുകൂലിയും സ്ഥാപിക്കൽ ചെലവും ഉൾപ്പെടെ',
    'Date it was first put to use':
        'ആദ്യമായി ഉപയോഗം തുടങ്ങിയ തീയതി',
    'Between 1 April 2026 and 31 March 2027':
        '1 ഏപ്രിൽ 2026-നും 31 മാർച്ച് 2027-നും ഇടയിൽ',
    'Second asset bought: cost':
        'രണ്ടാമത് വാങ്ങിയ ആസ്തി: വില',
    'Leave blank if none':
        'ഇല്ലെങ്കിൽ ഒഴിച്ചിടുക',
    'Date the second asset was first put to use':
        'രണ്ടാമത്തെ ആസ്തി ആദ്യമായി ഉപയോഗം തുടങ്ങിയ തീയതി',
    'Sold during the year':
        'വർഷത്തിൽ വിറ്റവ',
    'Sale price':
        'വിൽപ്പന വില',
    'What you got for the assets of this block you sold, with any scrap value':
        'ഈ ബ്ലോക്കിൽ വിറ്റ ആസ്തികൾക്ക് കിട്ടിയ തുക, ആക്രി മൂല്യം ഉൾപ്പെടെ',
    'Selling expenses':
        'വിൽപ്പന ചെലവുകൾ',
    'Brokerage, transport and other costs of the sale only':
        'ബ്രോക്കറേജ്, ഗതാഗതം, വിൽപ്പനയ്ക്ക് മാത്രമുള്ള മറ്റ് ചെലവുകൾ',
    'Is anything left in the block after the sale?':
        'വിൽപ്പനയ്ക്ക് ശേഷം ബ്ലോക്കിൽ എന്തെങ്കിലും ബാക്കിയുണ്ടോ?',
    'Yes, some assets remain':
        'ഉണ്ട്, ചില ആസ്തികൾ ബാക്കിയുണ്ട്',
    'No, all were sold':
        'ഇല്ല, എല്ലാം വിറ്റു',
    'Your block of assets':
        'നിങ്ങളുടെ ആസ്തി ബ്ലോക്ക്',
    'Enter the block’s value, an asset you bought or a sale.':
        'ബ്ലോക്കിന്റെ മൂല്യം, വാങ്ങിയ ആസ്തി അല്ലെങ്കിൽ വിൽപ്പന നൽകുക.',
    'Tax saved on new machinery':
        'പുതിയ യന്ത്രങ്ങളിൽ നികുതി ലാഭം',
    'Business expense calculator':
        'ബിസിനസ് ചെലവ് കാൽക്കുലേറ്റർ',
    'Work out your advance tax':
        'നിങ്ങളുടെ മുൻകൂർ നികുതി കണക്കാക്കുക',
    'Enter the date each asset you bought was first put to use.':
        'വാങ്ങിയ ഓരോ ആസ്തിയും ആദ്യമായി ഉപയോഗിച്ച തീയതി നൽകുക.',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'ഇത് നികുതി വർഷം 2026-27-ന്റെ കണക്കാണ്: 1 ഏപ്രിൽ 2026 മുതൽ 31 മാർച്ച് 2027 വരെയുള്ള തീയതികൾ നൽകുക.',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ബ്ലോക്കിലെ എല്ലാ ആസ്തികളും വിറ്റു: വിൽപ്പന വിലയിൽ നിന്ന് ചെലവുകളും ബ്ലോക്കിന്റെ മൂല്യവും കുറച്ചത് ഹ്രസ്വകാല നേട്ടമാണ്, ഈ വർഷം തേയ്മാനമില്ല (വകുപ്പ് 74(3)).',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'വിൽപ്പന വില ബ്ലോക്കിന്റെ മൂല്യവും വിൽപ്പന ചെലവുകളും ചേർന്നതിനേക്കാൾ കൂടുതലാണ്: കൂടുതലുള്ളത് ഹ്രസ്വകാല നേട്ടമാണ്, ആസ്തികൾ എത്ര കാലം കൈവശം വച്ചാലും (വകുപ്പ് 74(2)).',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ബ്ലോക്കിലെ എല്ലാ ആസ്തികളും അതിന്റെ മൂല്യത്തിനും ചെലവുകൾക്കും താഴെ വിറ്റു: വ്യത്യാസം ഹ്രസ്വകാല നഷ്ടമാണ്, ഈ വർഷം തേയ്മാനമില്ല (വകുപ്പ് 74(3)).',
    'No gain or loss: the block ends':
        'നേട്ടവുമില്ല, നഷ്ടവുമില്ല: ബ്ലോക്ക് അവസാനിച്ചു',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ബ്ലോക്കിലെ എല്ലാ ആസ്തികളും കൃത്യം അതിന്റെ മൂല്യത്തിനും ചെലവുകൾക്കും തുല്യമായി വിറ്റു, അതിനാൽ ഈ വർഷം തേയ്മാനമില്ല (വകുപ്പ് 74(3)).',
    'No depreciation and no gain for 2026-27':
        '2026-27-ൽ തേയ്മാനവുമില്ല, നേട്ടവുമില്ല',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'വിൽപ്പന വില ബ്ലോക്കിന്റെ മൂല്യം മുഴുവൻ തീർത്തു, പക്ഷേ ബ്ലോക്കിന്റെ മൂല്യവും വിൽപ്പന ചെലവുകളും ചേർന്നതിനെ കടന്നില്ല.',
    'Rate for this block':
        'ഈ ബ്ലോക്കിന്റെ നിരക്ക്',
    'Depreciation for 2026-27':
        '2026-27-ലെ തേയ്മാനം',
    'Written-down value on 31 March 2027':
        '31 മാർച്ച് 2027-ലെ എഴുതിയ മൂല്യം (WDV)',
    'Short-term capital gain':
        'ഹ്രസ്വകാല മൂലധന നേട്ടം',
    'Short-term capital loss':
        'ഹ്രസ്വകാല മൂലധന നഷ്ടം',
    'As you entered':
        'നിങ്ങൾ നൽകിയതുപോലെ',
    'First asset bought':
        'ആദ്യം വാങ്ങിയ ആസ്തി',
    'Second asset bought':
        'രണ്ടാമത് വാങ്ങിയ ആസ്തി',
    'Less: sale price':
        'കുറയ്ക്കുക: വിൽപ്പന വില',
    'Section 41(1)(c)':
        'വകുപ്പ് 41(1)(c)',
    'Depreciation at the full rate':
        'മുഴുവൻ നിരക്കിൽ തേയ്മാനം',
    'Depreciation at half the rate':
        'പകുതി നിരക്കിൽ തേയ്മാനം',
    'Less: selling expenses':
        'കുറയ്ക്കുക: വിൽപ്പന ചെലവുകൾ',
    'Section 74(2)(a)':
        'വകുപ്പ് 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'കുറയ്ക്കുക: വാങ്ങിയ ആസ്തികൾ ഉൾപ്പെടെ ബ്ലോക്കിന്റെ മൂല്യം',
    'Section 74(3)(a)':
        'വകുപ്പ് 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'വകുപ്പ് 74(2)(b), (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'തേയ്മാനം വർഷത്തെ ബിസിനസ് ലാഭം വരെ മാത്രമേ ക്ലെയിം ചെയ്യാനാകൂ; ബാക്കി അടുത്ത വർഷങ്ങളിലേക്ക് പോകും (വകുപ്പ് 33(11)).',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ബ്ലോക്ക് പൂജ്യം മൂല്യത്തിൽ തുടരും: ഈ തരം ആസ്തികൾ വീണ്ടും വാങ്ങുമ്പോൾ മാത്രമേ അതിന് വീണ്ടും തേയ്മാനം കിട്ടൂ.',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'തേയ്മാനം കിട്ടിയ ആസ്തികളുടെ ബ്ലോക്കിലെ നേട്ടം എപ്പോഴും ഹ്രസ്വകാലമാണ്, ആസ്തികൾ എത്ര കാലം കൈവശം വച്ചാലും, അതിനാൽ ദീർഘകാല നിരക്കില്ല (വകുപ്പ് 74(2), (3)).',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'വിൽപ്പന ചെലവുകൾ ബ്ലോക്കിന്റെ മൂല്യം കുറയ്ക്കുന്നില്ല; നേട്ടമുള്ളപ്പോൾ മാത്രമേ അവ കണക്കിലെടുക്കൂ (വകുപ്പ് 74(2)(a)).',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27-ലെ തേയ്മാനം: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 മാർച്ച് 2027-ൽ ബ്ലോക്കിന്റെ മൂല്യം $1, അടുത്ത വർഷം ഇവിടെ നിന്ന് തുടങ്ങും.'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ഹ്രസ്വകാല മൂലധന നേട്ടം: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ഹ്രസ്വകാല മൂലധന നഷ്ടം: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 ദിവസം ഉപയോഗം: പകുതി നിരക്ക്'),
    ('^(\\d+) days in use: full rate$',
     '$1 ദിവസം ഉപയോഗം: മുഴുവൻ നിരക്ക്'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'വിൽപ്പന വില ആദ്യം മുഴുവൻ നിരക്കിലെ മൂല്യത്തിൽ നിന്നും, പിന്നെ $1 ദിവസത്തിൽ കുറവ് ഉപയോഗിച്ച ആസ്തികളിൽ നിന്നും കുറച്ചു, റിട്ടേണിലെ തേയ്മാന പട്ടികയിൽ ചെയ്തുവന്നതുപോലെ.'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
