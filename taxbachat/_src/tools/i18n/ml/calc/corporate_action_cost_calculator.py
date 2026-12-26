"""ml page ml/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ബോണസ്, റൈറ്റ്സ്, ഡീമെർജർ ചെലവ് കാൽക്കുലേറ്റർ',
    title='ബോണസ് ഓഹരി, റൈറ്റ്സ് ഇഷ്യൂ, ഡീമെർജർ: ചെലവും കൈവശ തീയതിയും' + " | " + C.SITE_NAME,
    desc='ബോണസ് ഇഷ്യൂ, റൈറ്റ്സ് ഇഷ്യൂ അല്ലെങ്കിൽ ഡീമെർജറിനു ശേഷം ഓരോ ലോട്ടിന്റെയും ചെലവും കൈവശ തീയതിയും, 2025 നിയമത്തിലെ വകുപ്പ് 90(6), 73, 2(101) പ്രകാരം.',
    blurb='ബോണസ് ഓഹരി, റൈറ്റ്സ് ഓഹരി അല്ലെങ്കിൽ ഡീമെർജറിൽ നിന്ന് ഓഹരി കിട്ടിയോ? ഓരോ ലോട്ടിന്റെയും ചെലവും കൈവശ തീയതിയും കാണുക.',
    h1='ബോണസ്, റൈറ്റ്സ്, ഡീമെർജർ ചെലവ് കാൽക്കുലേറ്റർ',
    lede='ബോണസ് ഇഷ്യൂ, റൈറ്റ്സ് ഇഷ്യൂ അല്ലെങ്കിൽ ഡീമെർജർ നിങ്ങളുടെ ഓഹരികളെ വെവ്വേറെ ലോട്ടുകളായി തിരിക്കുന്നു, ഓരോന്നിനും സ്വന്തം ചെലവും തീയതിയും. നിങ്ങളുടെ കൈവശമുണ്ടായിരുന്ന ഓഹരികളും കമ്പനിയുടെ വ്യവസ്ഥകളും നൽകുക. ഓരോ ലോട്ടിന്റെയും ചെലവ്, ഒരു ഓഹരിയുടെ ചെലവ്, ഏതു തീയതി മുതൽ കണക്കാക്കുന്നു, എപ്പോൾ ദീർഘകാലമാകുന്നു എന്നിവ കാണാം.',
    small='ഓഹരിയുടെ ഭിന്നസംഖ്യകൾ ഒഴിവാക്കുന്നു. കാണിച്ച തീയതി മുതൽ 12 മാസം (ലിസ്റ്റഡ്) അല്ലെങ്കിൽ 24 മാസം തികഞ്ഞതിന്റെ പിറ്റേന്നു മുതൽ ലോട്ട് ദീർഘകാലമാകുന്നു; അതിനാൽ കൃത്യം വാർഷിക ദിവസം വിൽക്കുന്നത് ഇപ്പോഴും ഹ്രസ്വകാലമാണ്. യഥാർഥ കണക്കുകൾ നിങ്ങളുടെ കോൺട്രാക്റ്റ് നോട്ടും കമ്പനിയുടെ അറിയിപ്പും തീരുമാനിക്കുന്നു. ' + SHORT,
    secs=[
        ('ഓരോ കോർപ്പറേറ്റ് നടപടിയുടെയും നിയമങ്ങൾ', [
            'ബോണസ് ഓഹരികളുടെ ചെലവ് പൂജ്യം; അലോട്ട്മെന്റ് (allotment) തീയതി മുതൽ കണക്കാക്കുന്നു (വകുപ്പ് 90(6)(d), പഴയ 55(2)(aa); വകുപ്പ് 2(101)). യഥാർഥ ഓഹരികൾ അവയുടെ ചെലവും തീയതിയും നിലനിർത്തുന്നു. എടുത്ത റൈറ്റ്സ് ഓഹരികളുടെ ചെലവ് നിങ്ങൾ അടച്ചതുതന്നെ (വകുപ്പ് 90(6)(c)), അലോട്ട്മെന്റ് തീയതി മുതൽ കണക്കാക്കുന്നു. വിറ്റതോ ഉപേക്ഷിച്ചതോ ആയ റൈറ്റ്സ് അവകാശത്തിന്റെ ചെലവ് പൂജ്യം, ഓഫർ തീയതി മുതൽ കണക്കാക്കുന്നു (വകുപ്പ് 90(6)(b)).',
            'ഡീമെർജറിൽ പുതിയ കമ്പനിയുടെ ഓഹരികളുടെ ചെലവ് നിങ്ങളുടെ യഥാർഥ ചെലവിന്റെ A × B ÷ C; ബാക്കി യഥാർഥ ഓഹരികൾക്ക് (വകുപ്പ് 73, പട്ടിക: ക്രമനമ്പർ 14, 15, പഴയ 49(2C), (2D)). B ഡീമെർജറിൽ മാറ്റിയ ആസ്തികളുടെ അറ്റ ബുക്ക് മൂല്യം, C ഡീമെർജറിനു തൊട്ടുമുമ്പ് കമ്പനിയുടെ നെറ്റ് വർത്ത്: അടച്ചുതീർത്ത ഓഹരി മൂലധനവും പൊതു കരുതൽ ധനവും (വകുപ്പ് 73(2)(c)). പുതിയ കമ്പനി ഇന്ത്യൻ കമ്പനിയാണെങ്കിൽ അതിന്റെ ഓഹരികൾ യഥാർഥ ഓഹരികൾ വാങ്ങിയ തീയതി മുതൽ കണക്കാക്കുന്നു (വകുപ്പ് 2(101)).',
        ]),
        ('ഹ്രസ്വകാലമോ ദീർഘകാലമോ', [
            'ഇന്ത്യയിലെ സ്റ്റോക്ക് എക്സ്ചേഞ്ചിൽ ലിസ്റ്റ് ചെയ്ത ഓഹരികൾ 12 മാസത്തിലധികം കൈവശം വച്ചാൽ ദീർഘകാലം; ലിസ്റ്റ് ചെയ്യാത്തതോ വിദേശമോ ആയ ഓഹരികൾ 24 മാസത്തിലധികം (വകുപ്പ് 2(101), പഴയ 2(42A)). ബോണസ്, റൈറ്റ്സ് ഓഹരികളുടെ കണക്ക് അലോട്ട്മെന്റ് തീയതി മുതൽ വേറെ തുടങ്ങുന്നു; യഥാർഥ ഓഹരികൾ ദീർഘകാലമായാലും ഇവ ഹ്രസ്വകാലമാകാം.',
            'ഓഹരി കിട്ടുന്നത് വിൽപ്പനയല്ല. ഞങ്ങളുടെ മനസ്സിലാക്കലിൽ നികുതി വിൽക്കുമ്പോൾ മാത്രം; അപ്പോഴാണ് ഈ ചെലവും തീയതിയും ഉപയോഗിക്കുന്നത്.',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'കോർപ്പറേറ്റ് നടപടി',
    'What did the company do?':
        'കമ്പനി എന്തു ചെയ്തു?',
    'Bonus issue':
        'ബോണസ് ഇഷ്യൂ',
    'Rights issue':
        'റൈറ്റ്സ് ഇഷ്യൂ',
    'Demerger':
        'ഡീമെർജർ',
    'Are the shares listed on a stock exchange in India?':
        'ഓഹരികൾ ഇന്ത്യയിലെ ഏതെങ്കിലും സ്റ്റോക്ക് എക്സ്ചേഞ്ചിൽ ലിസ്റ്റ് ചെയ്തതാണോ?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'ലിസ്റ്റഡ്: 12 മാസത്തിനു ശേഷം ദീർഘകാലം. അല്ലെങ്കിൽ 24 മാസത്തിനു ശേഷം (വകുപ്പ് 2(101))',
    'Your shares before it':
        'അതിനു മുമ്പുള്ള നിങ്ങളുടെ ഓഹരികൾ',
    'Number of shares you held':
        'നിങ്ങളുടെ കൈവശമുണ്ടായിരുന്ന ഓഹരികളുടെ എണ്ണം',
    'Before the bonus, rights or demerger':
        'ബോണസ്, റൈറ്റ്സ് അല്ലെങ്കിൽ ഡീമെർജറിനു മുമ്പ്',
    'What you paid for them, in all':
        'അവയ്ക്ക് ആകെ അടച്ച തുക',
    '₹, with the charges of buying':
        '₹, വാങ്ങൽ ചെലവുകൾ ഉൾപ്പെടെ',
    'Date you bought them':
        'നിങ്ങൾ അവ വാങ്ങിയ തീയതി',
    'Shares bought on different days: one purchase at a time':
        'പല ദിവസങ്ങളിൽ വാങ്ങിയ ഓഹരികൾ: ഒരു സമയം ഒരു വാങ്ങൽ',
    'The company’s terms':
        'കമ്പനിയുടെ വ്യവസ്ഥകൾ',
    'New shares in the ratio':
        'അനുപാതത്തിലെ പുതിയ ഓഹരികൾ',
    'The first number: 1 in a 1:2 ratio':
        'ആദ്യ സംഖ്യ: 1:2 അനുപാതത്തിൽ 1',
    'For every this many shares held':
        'ഓരോ ഇത്ര ഓഹരികൾക്കും',
    'The second number: 2 in a 1:2 ratio':
        'രണ്ടാം സംഖ്യ: 1:2 അനുപാതത്തിൽ 2',
    'Date of allotment':
        'അലോട്ട്മെന്റ് (allotment) തീയതി',
    'For rights you sold, the date of the offer':
        'വിറ്റ റൈറ്റ്സിന് ഓഫർ തീയതി',
    'Did you take the rights shares?':
        'നിങ്ങൾ റൈറ്റ്സ് ഓഹരികൾ എടുത്തോ?',
    'Yes, I paid for them':
        'അതെ, അവയ്ക്ക് പണം അടച്ചു',
    'No, I sold or gave up the right':
        'ഇല്ല, അവകാശം വിറ്റു അല്ലെങ്കിൽ ഉപേക്ഷിച്ചു',
    'Price paid per rights share':
        'ഒരു റൈറ്റ്സ് ഓഹരിക്ക് അടച്ച വില',
    '₹, as in the offer':
        '₹, ഓഫറിലുള്ളതുപോലെ',
    'What did the company publish?':
        'കമ്പനി എന്തു പ്രസിദ്ധീകരിച്ചു?',
    'Net book value and net worth':
        'അറ്റ ബുക്ക് മൂല്യവും നെറ്റ് വർത്തും',
    'A cost split percentage':
        'ചെലവ് വിഭജന ശതമാനം',
    'Net book value of the assets transferred':
        'ഡീമെർജറിൽ മാറ്റിയ ആസ്തികളുടെ അറ്റ ബുക്ക് മൂല്യം (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'കമ്പനി പ്രസിദ്ധീകരിച്ചതുപോലെ, ഏതു യൂണിറ്റിലും, ഉദാ. ₹ കോടി',
    'Net worth of the company before the demerger':
        'ഡീമെർജറിനു മുമ്പ് കമ്പനിയുടെ നെറ്റ് വർത്ത്',
    'Paid-up capital plus general reserves, in the same unit':
        'അടച്ചുതീർത്ത മൂലധനവും പൊതു കരുതൽ ധനവും, അതേ യൂണിറ്റിൽ',
    'Share of the cost for the new company, in %':
        'പുതിയ കമ്പനിയുടെ പങ്കിന്റെ ചെലവ്, %-ൽ',
    'From the company’s note to shareholders':
        'ഓഹരി ഉടമകൾക്കുള്ള കമ്പനിയുടെ കുറിപ്പിൽ നിന്ന്',
    'Enter your shares and the company’s terms to see each lot.':
        'ഓരോ ലോട്ടും കാണാൻ നിങ്ങളുടെ ഓഹരികളും കമ്പനിയുടെ വ്യവസ്ഥകളും നൽകുക.',
    'Your lots':
        'നിങ്ങളുടെ ലോട്ടുകൾ',
    'Short-term or long-term on the sale date':
        'വിൽപ്പന തീയതിയിൽ ഹ്രസ്വകാലമോ ദീർഘകാലമോ',
    'Tax on the shares you sell':
        'വിൽക്കുന്ന ഓഹരികളുടെ നികുതി',
    'Check the dates.':
        'തീയതികൾ പരിശോധിക്കുക.',
    'Enter the number of shares you held and the date you bought them.':
        'നിങ്ങളുടെ കൈവശമുണ്ടായിരുന്ന ഓഹരികളുടെ എണ്ണവും വാങ്ങിയ തീയതിയും നൽകുക.',
    'Enter what you paid for the shares.':
        'ഓഹരികൾക്ക് നിങ്ങൾ അടച്ചത് നൽകുക.',
    'Enter the ratio: new shares for every so many shares held.':
        'അനുപാതം നൽകുക: ഓരോ ഇത്ര ഓഹരികൾക്കും എത്ര പുതിയ ഓഹരികൾ.',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'ഈ അനുപാതത്തിൽ നിങ്ങൾക്ക് ഒരു പുതിയ ഓഹരി പോലും കിട്ടില്ല. അനുപാതവും ഓഹരികളുടെ എണ്ണവും പരിശോധിക്കുക.',
    'Enter the date of the offer.':
        'ഓഫർ തീയതി നൽകുക.',
    'Enter the date of allotment.':
        'അലോട്ട്മെന്റ് തീയതി നൽകുക.',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'അലോട്ട്മെന്റ് തീയതി ഓഹരി വാങ്ങിയ തീയതിക്കു മുമ്പാണ്. രണ്ടു തീയതികളും പരിശോധിക്കുക.',
    'Enter the price you paid per rights share.':
        'ഒരു റൈറ്റ്സ് ഓഹരിക്ക് അടച്ച വില നൽകുക.',
    'Enter the net book value and the net worth the company published.':
        'കമ്പനി പ്രസിദ്ധീകരിച്ച അറ്റ ബുക്ക് മൂല്യവും നെറ്റ് വർത്തും നൽകുക.',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'അറ്റ ബുക്ക് മൂല്യം നെറ്റ് വർത്തിനെക്കാൾ കൂടുതലാണ്: ഇതുമൂലം പുതിയ ഓഹരികളിലേക്ക് നിങ്ങളുടെ മുഴുവൻ ചെലവിലും കൂടുതൽ പോകും. കമ്പനിയുടെ കണക്കുകൾ പരിശോധിക്കുക.',
    'Lot':
        'ലോട്ട്',
    'Shares':
        'ഓഹരികൾ',
    'Cost per share':
        'ഒരു ഓഹരിയുടെ ചെലവ്',
    'Held from':
        'ഏതു തീയതി മുതൽ',
    'Long-term if sold from':
        'ഈ തീയതി മുതൽ വിറ്റാൽ ദീർഘകാലം',
    'Original shares':
        'യഥാർഥ ഓഹരികൾ',
    'Original shares, after the demerger':
        'യഥാർഥ ഓഹരികൾ, ഡീമെർജറിനു ശേഷം',
    'Bonus shares':
        'ബോണസ് ഓഹരികൾ',
    'Rights shares':
        'റൈറ്റ്സ് ഓഹരികൾ',
    'Rights entitlement sold':
        'വിറ്റ റൈറ്റ്സ് അവകാശം',
    'New company’s shares':
        'പുതിയ കമ്പനിയുടെ ഓഹരികൾ',
    'New shares':
        'പുതിയ ഓഹരികൾ',
    'Cost of the bonus shares':
        'ബോണസ് ഓഹരികളുടെ ചെലവ്',
    'Nil (section 90(6)(d))':
        'പൂജ്യം (വകുപ്പ് 90(6)(d))',
    'Cost of the rights shares':
        'റൈറ്റ്സ് ഓഹരികളുടെ ചെലവ്',
    'Cost of the rights entitlement':
        'റൈറ്റ്സ് അവകാശത്തിന്റെ ചെലവ്',
    'Nil (section 90(6)(b))':
        'പൂജ്യം (വകുപ്പ് 90(6)(b))',
    'New company’s share of the cost':
        'പുതിയ കമ്പനിയുടെ പങ്കിന്റെ ചെലവ്',
    'Left with the original shares':
        'യഥാർഥ ഓഹരികൾക്ക് ബാക്കിയുള്ള ചെലവ്',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'റൈറ്റ്സ് അവകാശം 12 മാസ നിയമത്തിന് ലിസ്റ്റഡ് ആയി കണക്കാക്കുമോ എന്ന് ഇവിടെ തീരുമാനിച്ചിട്ടില്ല. മിക്കവയും ഓഫറിനു ശേഷം ഏതാനും ആഴ്ചകൾക്കുള്ളിൽ വിൽക്കപ്പെടുന്നു; അത് എങ്ങനെയായാലും ഹ്രസ്വകാലമാണ്.',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'ഞങ്ങളുടെ മനസ്സിലാക്കലിൽ പുതിയ കമ്പനി ഇന്ത്യൻ കമ്പനിയാണെങ്കിൽ മാത്രമേ അതിന്റെ ഓഹരികൾ നിങ്ങളുടെ വാങ്ങൽ തീയതി നിലനിർത്തൂ (വകുപ്പ് 2(101)). നെറ്റ് വർത്ത് എന്നാൽ ഡീമെർജറിനു തൊട്ടുമുമ്പ് കമ്പനിയുടെ പുസ്തകങ്ങളിലെ അടച്ചുതീർത്ത ഓഹരി മൂലധനവും പൊതു കരുതൽ ധനവും (വകുപ്പ് 73(2)(c)). കമ്പനി പ്രസിദ്ധീകരിച്ച കണക്കുകൾ തന്നെ ഉപയോഗിക്കുക.',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'ഓഹരിയുടെ ഭിന്നസംഖ്യകൾ ഒഴിവാക്കി; കമ്പനികൾ സാധാരണ അവയ്ക്കു പകരം പണം നൽകുന്നു. നിങ്ങളുടെ ഡീമാറ്റ് അക്കൗണ്ടിലെ ഓഹരികളുടെ എണ്ണം പരിശോധിക്കുക.',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 ഫെബ്രുവരി 2018-നു മുമ്പ് വാങ്ങിയ ലിസ്റ്റഡ് ഓഹരികൾക്കോ അതിനു മുമ്പ് അലോട്ട് ചെയ്ത ബോണസ് ഓഹരികൾക്കോ കൂടിയ ചെലവ് എടുക്കാം: 31 ജനുവരി 2018-ലെ വില (വകുപ്പ് 90(7)). ഓഹരി മൂലധന നേട്ട കാൽക്കുലേറ്റർ അത് കണക്കാക്കുന്നു.',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 ഏപ്രിൽ 2001-നു മുമ്പു മുതൽ കൈവശമുള്ള ഓഹരികൾക്ക് ചെലവിനു പകരം 1 ഏപ്രിൽ 2001-ലെ മൂല്യം എടുക്കാം (വകുപ്പ് 90(9)(a)).',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'വിവരം മാത്രം, ഉപദേശമല്ല. യഥാർഥ ചെലവും തീയതികളും കമ്പനിയുടെ അറിയിപ്പും നിങ്ങളുടെ കോൺട്രാക്റ്റ് നോട്ടും തീരുമാനിക്കുന്നു. ഓഹരി കിട്ടുന്നത് വിൽപ്പനയല്ല: ചെലവും തീയതിയും വിൽക്കുമ്പോൾ ഉപയോഗിക്കുന്നു.',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 ബോണസ് ഓഹരികൾ, $4പൂജ്യം$5 ചെലവിൽ'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 റൈറ്റ്സ് ഓഹരികൾ, ചെലവ് $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'വിറ്റ റൈറ്റ്സ് അവകാശം: ചെലവ് $1പൂജ്യം$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'നിങ്ങളുടെ ചെലവിൽ $1$2$3 പുതിയ കമ്പനിയുടെ ഓഹരികളിലേക്ക് പോകുന്നു'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'നിങ്ങളുടെ ബോണസ് ഓഹരികൾ $1 മുതൽ കണക്കാക്കുന്നു, അത് അലോട്ട്മെന്റ് തീയതി (വകുപ്പ് 2(101)). യഥാർഥ ഓഹരികൾ അവയുടെ ചെലവും തീയതിയും നിലനിർത്തുന്നു.'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'നിങ്ങളുടെ റൈറ്റ്സ് ഓഹരികൾ $1 മുതൽ കണക്കാക്കുന്നു, അത് അലോട്ട്മെന്റ് തീയതി (വകുപ്പ് 2(101)). യഥാർഥ ഓഹരികൾ അവയുടെ ചെലവും തീയതിയും നിലനിർത്തുന്നു.'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'അവകാശത്തിനു കിട്ടിയ മുഴുവൻ വില, വിൽപ്പനച്ചെലവ് കുറച്ച്, നേട്ടമാണ്. ഇത് $1 മുതൽ കണക്കാക്കുന്നു, അത് ഓഫർ തീയതി (വകുപ്പ് 2(101)).'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'രണ്ടു ലോട്ടുകളും $1 മുതൽ കണക്കാക്കുന്നു, നിങ്ങൾ യഥാർഥ ഓഹരികൾ വാങ്ങിയ തീയതി (വകുപ്പ് 2(101)). രണ്ടിന്റെയും ചെലവ് ചേർന്നാൽ നിങ്ങൾ അടച്ച $2.'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, മുഴുവൻ ഓഹരികൾ മാത്രം'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (വകുപ്പ് 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (വകുപ്പ് 73, പട്ടിക: ക്രമനമ്പർ 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (വകുപ്പ് 73, പട്ടിക: ക്രമനമ്പർ 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (ക്രമനമ്പർ 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'കമ്പനി നൽകിയ ശതമാനം നൽകുക, $1-നു മുകളിൽ, $2 വരെ.'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ഓഹരികൾ, ചെലവ് $2, $3 മുതൽ'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
