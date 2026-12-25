"""Malayalam page ml/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.ml.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ക്രിപ്റ്റോ നികുതി കാൽക്കുലേറ്റർ",
    title=f"ക്രിപ്റ്റോ നികുതി കാൽക്കുലേറ്റർ: 30% നികുതി, 1% TDS, മലയാളത്തിൽ, {Y} | {C.SITE_NAME}",
    desc="ക്രിപ്റ്റോ വിൽപ്പനകൾ നൽകുക: ഓരോ നേട്ടത്തിനും 30% നികുതി, ചെലവ് മാത്രം കുറയ്ക്കും, നഷ്ടം തട്ടിക്കിഴിക്കില്ല, 1% TDS ക്രെഡിറ്റ്, സ്റ്റേക്കിംഗ്, മൈനിംഗ്, എയർഡ്രോപ്പ്, സമ്മാനങ്ങൾ.",
    blurb="ഓരോ ക്രിപ്റ്റോ നേട്ടത്തിനും 30%, നഷ്ടം തട്ടിക്കിഴിക്കില്ല, 1% TDS ക്രെഡിറ്റ്, സ്റ്റേക്കിംഗും സമ്മാനങ്ങളും.",
    h1="ക്രിപ്റ്റോ നികുതി കാൽക്കുലേറ്റർ",
    lede="ക്രിപ്റ്റോയുടെയും മറ്റ് വെർച്വൽ ഡിജിറ്റൽ ആസ്തികളുടെയും (VDA) നേട്ടത്തിന് നേരിട്ട് 30% നികുതി, വാങ്ങൽ ചെലവ് മാത്രം കുറയ്ക്കും. ഒരു കോയിനിലെ നഷ്ടം മറ്റൊരു കോയിനിലെ നേട്ടത്തിൽ നിന്നോ മറ്റ് വരുമാനത്തിൽ നിന്നോ കുറയ്ക്കാനാവില്ല. നിങ്ങളുടെ വിൽപ്പനകൾ നൽകി, എത്ര നികുതി വരും, ഏത് നഷ്ടം പാഴാകും, എത്ര TDS ക്രെഡിറ്റ് ലഭിക്കും എന്നിവ കാണുക.",
    small="ക്രിപ്റ്റോ നിക്ഷേപമായി കാണുന്ന ഒരു റസിഡന്റ് വ്യക്തിക്ക് (നേട്ടത്തിന് 30%). സ്റ്റേക്കിംഗ്, മൈനിംഗ്, എയർഡ്രോപ്പ് എന്നിവ ലഭിച്ച ദിവസത്തെ വിലയിൽ സ്ലാബ് നിരക്കിലുള്ള വരുമാനമായി കണക്കാക്കിയിരിക്കുന്നു; നിയമത്തിൽ ഇതിന് പ്രത്യേക നിയമമില്ല, ഒരു CA മൈനിംഗ് ബിസിനസ് വരുമാനമായി കണക്കാക്കിയേക്കാം. 1% TDS മൊത്തം വിൽപ്പനയിൽ കണക്കാക്കിയതാണ്; എക്സ്ചേഞ്ചുകൾ ഓരോ ഇടപാടിലും വെവ്വേറെ പിടിക്കും. " + SHORT,
    secs=[("ക്രിപ്റ്റോയ്ക്ക് നികുതി എങ്ങനെ", [
        "നേട്ടത്തിന് 30%: വെർച്വൽ ഡിജിറ്റൽ ആസ്തി വിൽക്കുന്നതിൽ നിന്നുള്ള വരുമാനത്തിന് 30% നികുതി (സെക്ഷൻ 115BBH, പുതിയ നിയമത്തിലും), കൂടാതെ 4% സെസ് (cess), ബാധകമെങ്കിൽ സർചാർജ് (surcharge). ഇത് സ്ലാബിൽ ചേരില്ല, അതിനാൽ ₹12 ലക്ഷം വരെയുള്ള റിബേറ്റ് (rebate) ഇതിന് ബാധകമല്ല.",
        "ചെലവ് മാത്രം കുറയ്ക്കും: നേട്ടം = ലഭിച്ചത് കുറയ്ക്കുക നൽകിയത്, വാങ്ങൽ ഫീസ് ചെലവിൽ ഉൾപ്പെടും. വിൽക്കുമ്പോഴുള്ള എക്സ്ചേഞ്ച് ഫീസ്, ഗ്യാസ് ഫീസ്, ഇന്റർനെറ്റ്, വൈദ്യുതി എന്നിവ കുറയ്ക്കില്ല.",
        "നഷ്ടം പാഴാകും: ഒരു ഇടപാടിലെ നഷ്ടം മറ്റൊരു വരുമാനത്തിൽ നിന്നും, മറ്റൊരു ക്രിപ്റ്റോയുടെ നേട്ടത്തിൽ നിന്നുപോലും കുറയ്ക്കാനാവില്ല, മുന്നോട്ട് കൊണ്ടുപോകാനുമാവില്ല. ഓരോ വിൽപ്പനയും വെവ്വേറെയാണ്.",
        "വിൽപ്പനയിൽ 1% TDS: എക്സ്ചേഞ്ചോ, നേരിട്ടുള്ള ഇടപാടിൽ വാങ്ങുന്നയാളോ, വിൽപ്പന തുകയുടെ 1% പിടിക്കും (സെക്ഷൻ 194S, ഇപ്പോൾ 393(1)). ഇത് ക്രെഡിറ്റാണ്, പ്രത്യേക നികുതിയല്ല: ഇത് നിങ്ങളുടെ നികുതിയിൽ നിന്ന് കുറയ്ക്കും അല്ലെങ്കിൽ റീഫണ്ട് ലഭിക്കും.",
        "Schedule VDA-യിൽ കാണിക്കുക: ITR-2 അല്ലെങ്കിൽ ITR-3 ഫയൽ ചെയ്യുക. ഓരോ വിൽപ്പനയുടെയും തീയതികൾ, ചെലവ്, വിൽപ്പന തുക, വരുമാനം എന്നിവ നൽകണം. ITR-1, ITR-4 എന്നിവ പറ്റില്ല."]),
          ("സ്റ്റേക്കിംഗ്, മൈനിംഗ്, എയർഡ്രോപ്പ്, സമ്മാനങ്ങൾ", [
        "സ്റ്റേക്കിംഗ്, മൈനിംഗ്, എയർഡ്രോപ്പ്: ഇവയ്ക്ക് പ്രത്യേക നിയമമില്ല. ലഭിച്ച ദിവസത്തെ വില സ്ലാബ് നിരക്കിലുള്ള വരുമാനമാണെന്നും, പിന്നീട് വിൽക്കുമ്പോൾ അതുതന്നെ നിങ്ങളുടെ ചെലവാകുമെന്നുമാണ് പൊതു അഭിപ്രായം. തുക വലുതാണെങ്കിൽ CA-യോട് ചോദിക്കുക.",
        "ക്രിപ്റ്റോ സമ്മാനങ്ങൾ: ബന്ധുക്കളിൽ നിന്നുള്ള സമ്മാനങ്ങൾക്ക് നികുതിയില്ല. മറ്റാരിൽ നിന്നെങ്കിലും ലഭിച്ച ക്രിപ്റ്റോ മറ്റ് വസ്തുവായി (ആഭരണങ്ങളോ ഓഹരികളോ പോലെ) കണക്കാക്കും: വർഷം ഇവയുടെ ആകെ ₹50,000 കടന്നാൽ മുഴുവനും സ്ലാബ് നിരക്കിൽ നികുതി ബാധകം. പണമായുള്ള സമ്മാനങ്ങൾക്ക് സ്വന്തം ₹50,000 പരിധിയുണ്ട്.",
        "ഒരു കോയിൻ മറ്റൊന്നുമായി മാറ്റുന്നത് ആ ദിവസത്തെ വിലയിൽ ആദ്യ കോയിന്റെ വിൽപ്പനയാണ്.",
        "₹50,000 TDS പരിധി ഒരു ഇളവല്ല: അതിന് മുകളിലാണ് എക്സ്ചേഞ്ച് 1% പിടിക്കാൻ തുടങ്ങുന്നത്. ഒരു ദിവസമോ പത്ത് വർഷമോ കൈവശം വച്ചാലും നേട്ടത്തിന്റെ ആദ്യ രൂപ മുതൽ 30% നികുതിയുണ്ട്."])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "വിറ്റതോ മറ്റൊരു കോയിനുമായി മാറ്റിയതോ ആയ ഓരോ ആസ്തിക്കും ഒരു വരി.",
    "Add a sale": "ഒരു വിൽപ്പന ചേർക്കുക", "Asset": "ആസ്തി", "Bitcoin, an NFT or a token. Only for your own reference": "Bitcoin, ഒരു NFT അല്ലെങ്കിൽ ടോക്കൺ. നിങ്ങളുടെ സ്വന്തം റഫറൻസിന് മാത്രം",
    "Bought for": "വാങ്ങിയ വില", "What you paid for what you sold": "വിറ്റതിന് നിങ്ങൾ നൽകിയത്",
    "Sold for": "വിറ്റ വില", "What you got, before the fee": "ഫീസിന് മുമ്പ് നിങ്ങൾക്ക് ലഭിച്ചത്",
    "Fee when buying": "വാങ്ങുമ്പോഴുള്ള ഫീസ്", "Counts as part of the cost": "ചെലവിന്റെ ഭാഗമായി കണക്കാക്കും",
    "Fee when selling": "വിൽക്കുമ്പോഴുള്ള ഫീസ്", "Not deductible: shown so you can see it is left out": "കുറയ്ക്കാനാവില്ല: ഒഴിവാക്കിയതാണെന്ന് കാണാൻ കാണിക്കുന്നു",
    "Staking, mining, airdrops and gifts": "സ്റ്റേക്കിംഗ്, മൈനിംഗ്, എയർഡ്രോപ്പ്, സമ്മാനങ്ങൾ",
    "Staking, mining and airdrop income": "സ്റ്റേക്കിംഗ്, മൈനിംഗ്, എയർഡ്രോപ്പ് വരുമാനം",
    "The value in rupees on the day you got each reward, added up": "ഓരോ റിവാർഡും ലഭിച്ച ദിവസത്തെ രൂപയിലുള്ള മൂല്യം, കൂട്ടിയത്",
    "Gifts of crypto from people who are not relatives": "ബന്ധുക്കളല്ലാത്തവരിൽ നിന്നുള്ള ക്രിപ്റ്റോ സമ്മാനങ്ങൾ",
    "The value on the day, added up. Gifts from relatives are not taxed": "ആ ദിവസത്തെ മൂല്യം, കൂട്ടിയത്. ബന്ധുക്കളിൽ നിന്നുള്ള സമ്മാനങ്ങൾക്ക് നികുതിയില്ല",
    "Only if you have them": "ഉണ്ടെങ്കിൽ മാത്രം", "TDS already deducted": "ഇതിനകം പിടിച്ച TDS",
    "TDS limit that applies to you": "നിങ്ങൾക്ക് ബാധകമായ TDS പരിധി", "₹50,000 a year (most people)": "വർഷം ₹50,000 (മിക്കവർക്കും)", "₹10,000 a year": "വർഷം ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "ബിസിനസ് വരുമാനമില്ലാത്ത, അല്ലെങ്കിൽ ₹1 കോടി വരെ ബിസിനസ് വിറ്റുവരവുള്ള (പ്രൊഫഷൻ ₹50 ലക്ഷം) വ്യക്തികൾക്കും HUF-കൾക്കും ₹50,000; മറ്റുള്ളവർക്ക് ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS-ലോ AIS-ലോ കാണിക്കുന്ന TDS", "Blank: 1% of your sales is estimated": "ശൂന്യമെങ്കിൽ: വിൽപ്പനയുടെ 1% കണക്കാക്കും",
    "Your other income": "നിങ്ങളുടെ മറ്റ് വരുമാനം", "For the year, before the standard deduction. Blank if none": "വർഷത്തേക്ക്, സ്റ്റാൻഡേർഡ് ഡിഡക്ഷന് മുമ്പ്. ഇല്ലെങ്കിൽ ശൂന്യം",
    "Interest, rent after its 30% deduction, business profit": "പലിശ, 30% കിഴിവിന് ശേഷമുള്ള വാടക, ബിസിനസ് ലാഭം",
    "Your regime": "നിങ്ങളുടെ നികുതി രീതി", "60 and 80 change the old regime only": "60, 80 വയസ്സുകൾ പഴയ രീതിയെ മാത്രം മാറ്റും",
    "Deductions in the old regime": "പഴയ രീതിയിലെ കിഴിവുകൾ", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D തുടങ്ങിയവ. പുതിയ രീതിയിൽ കണക്കാക്കില്ല", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D തുടങ്ങിയവ (ഇപ്പോൾ സെക്ഷൻ 123 മുതൽ 154 വരെ). പുതിയ രീതിയിൽ കണക്കാക്കില്ല",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "നിങ്ങളുടെ നേട്ടങ്ങൾക്ക് ബാധകമായ നികുതി നിരക്ക് കണ്ടെത്താൻ ഉപയോഗിക്കുന്നു. നിങ്ങൾ ഇന്ത്യയിൽ റസിഡന്റ് ആണെന്ന് കണക്കാക്കുന്നു.",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "നികുതി കാണാൻ നിങ്ങളുടെ ക്രിപ്റ്റോ വിൽപ്പനകൾ ചേർക്കുക.",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "സമ്മാനമായി ലഭിച്ച ക്രിപ്റ്റോ ആഭരണങ്ങളോ ഓഹരികളോ പോലെ മറ്റ് വസ്തുവായി കണക്കാക്കും: ബന്ധുക്കളല്ലാത്തവരിൽ നിന്ന് വർഷം ₹50,000 അല്ലെങ്കിൽ അതിൽ കുറവിന് നികുതിയില്ല. പണമായുള്ള സമ്മാനങ്ങൾക്ക് സ്വന്തം ₹50,000 പരിധിയുണ്ട്. നികുതി കാണാൻ നിങ്ങളുടെ ഇടപാടുകളോ സ്റ്റേക്കിംഗ്, മൈനിംഗ്, എയർഡ്രോപ്പ് വരുമാനമോ ചേർക്കുക.",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "ഓരോ വിൽപ്പനയും ചേർക്കുക: നിങ്ങൾ നൽകിയതും ലഭിച്ചതും. രണ്ടുമില്ലാത്ത ഇടപാട് ഒന്നും ചേർക്കില്ല. സ്റ്റേക്കിംഗ്, മൈനിംഗ്, എയർഡ്രോപ്പ് വരുമാനവും നൽകാം.",
    "Cost is what you paid. Nothing else is deducted": "നിങ്ങൾ നൽകിയതാണ് ചെലവ്. മറ്റൊന്നും കുറയ്ക്കില്ല",
    "Gains that are taxed": "നികുതി ബാധകമായ നേട്ടങ്ങൾ", "Every trade that made money, added up. A trade that lost counts as nil": "ലാഭമുണ്ടാക്കിയ എല്ലാ ഇടപാടുകളും കൂട്ടിയത്. നഷ്ടമുണ്ടായ ഇടപാട് പൂജ്യമായി കണക്കാക്കും",
    "Losses ignored": "അവഗണിച്ച നഷ്ടങ്ങൾ", "They can’t be set off against any gain or carried forward": "ഇവ ഒരു നേട്ടത്തിൽ നിന്നും കുറയ്ക്കാനോ മുന്നോട്ട് കൊണ്ടുപോകാനോ കഴിയില്ല",
    "Tax on the gains at 30%": "നേട്ടങ്ങൾക്ക് 30% നികുതി", "Flat rate, no slab, no exemption, no rebate": "ഒറ്റ നിരക്ക്, സ്ലാബില്ല, ഇളവില്ല, റിബേറ്റില്ല",
    "Tax on staking, mining, airdrops and gifts": "സ്റ്റേക്കിംഗ്, മൈനിംഗ്, എയർഡ്രോപ്പ്, സമ്മാനങ്ങൾ എന്നിവയ്ക്കുള്ള നികുതി",
    "Added to your other income and taxed at your slab rate": "മറ്റ് വരുമാനത്തോട് ചേർത്ത് നിങ്ങളുടെ സ്ലാബ് നിരക്കിൽ നികുതി",
    "Total extra tax": "ആകെ അധിക നികുതി",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "ക്രിപ്റ്റോയോടെയുള്ള നികുതിയിൽ നിന്ന് അതില്ലാത്ത നികുതി കുറച്ചത് (സർചാർജും 4% സെസും ഉൾപ്പെടെ)",
    "Less TDS deducted (from your statement)": "കുറയ്ക്കുക: പിടിച്ച TDS (നിങ്ങളുടെ സ്റ്റേറ്റ്മെന്റിൽ നിന്ന്)", "Less 1% TDS (estimated)": "കുറയ്ക്കുക: 1% TDS (കണക്കാക്കിയത്)",
    "As shown in Form 26AS or your AIS": "Form 26AS-ലോ AIS-ലോ കാണിക്കുന്നതുപോലെ", "Refund due": "ലഭിക്കാനുള്ള റീഫണ്ട്",
    "Losses don’t offset gains.": "നഷ്ടങ്ങൾ നേട്ടങ്ങളെ തട്ടിക്കിഴിക്കില്ല.", "No tax, and no relief.": "നികുതിയില്ല, ആശ്വാസവുമില്ല.",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>നികുതിയില്ല, ആശ്വാസവുമില്ല.</b> ക്രിപ്റ്റോ നഷ്ടം ശമ്പളം, ഓഹരികൾ, മറ്റ് ക്രിപ്റ്റോ എന്നിവയിൽ നിന്ന് കുറയ്ക്കാനാവില്ല, മുന്നോട്ട് കൊണ്ടുപോകാനുമാവില്ല.",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "ക്രിപ്റ്റോ നഷ്ടം ശമ്പളം, ഓഹരികൾ, മറ്റ് ക്രിപ്റ്റോ എന്നിവയിൽ നിന്ന് കുറയ്ക്കാനാവില്ല, മുന്നോട്ട് കൊണ്ടുപോകാനുമാവില്ല.",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "വിൽക്കുമ്പോൾ നിങ്ങൾ നൽകിയ ഫീസ് കുറയ്ക്കില്ല: വാങ്ങൽ ചെലവ് മാത്രമേ കണക്കാക്കൂ. TDS-ഉം 30%-ഉം വിൽപ്പന മൂല്യത്തിലും നേട്ടത്തിലുമാണ്.",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "ഇടപാട് കൈകാര്യം ചെയ്യുന്ന എക്സ്ചേഞ്ച് 1% TDS പിടിച്ച് Form 26AS-ലും AIS-ലും കാണിക്കും. അവിടത്തെ തുക ഉപയോഗിക്കുക; ഓരോ ഇടപാടിലും വെവ്വേറെ പിടിക്കാം, അതിനാൽ മുകളിലെ കണക്ക് ഏകദേശമാണ്.",
    "No tax on your crypto this year": "ഈ വർഷം നിങ്ങളുടെ ക്രിപ്റ്റോയ്ക്ക് നികുതിയില്ല", "Taxed at your slab rate, not 30%.": "30% അല്ല, നിങ്ങളുടെ സ്ലാബ് നിരക്കിൽ നികുതി.",
    "Advance tax on the gain": "നേട്ടത്തിന്മേലുള്ള മുൻകൂർ നികുതി", "Which ITR form to file": "ഏത് ITR ഫോം ഫയൽ ചെയ്യണം",
    "Tax on more than one house": "ഒന്നിലധികം വീടുകൾക്കുള്ള നികുതി", "Home loan tax benefit": "ഭവന വായ്പ നികുതി ആനുകൂല്യം",
    "A rate above 100% is not allowed here, so we used 100%.": "100%-ന് മുകളിലുള്ള നിരക്ക് ഇവിടെ അനുവദനീയമല്ല, അതിനാൽ ഞങ്ങൾ 100% ഉപയോഗിച്ചു.",
    "Trade": "ഇടപാട്", "Tax at 30%": "30% നികുതി", "Taxed gains": "നികുതി ബാധകമായ നേട്ടങ്ങൾ",
    "Tax on gains": "നേട്ടങ്ങൾക്കുള്ള നികുതി", "Tax on staking, mining, airdrops, gifts": "സ്റ്റേക്കിംഗ്, മൈനിംഗ്, എയർഡ്രോപ്പ്, സമ്മാനങ്ങൾ എന്നിവയ്ക്കുള്ള നികുതി", "TDS credit": "TDS ക്രെഡിറ്റ്",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: വിറ്റത് $2, കുറയ്ക്കുക ചെലവ് $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "ചെലവ് = നിങ്ങൾ നൽകിയ $1, കൂടാതെ വാങ്ങുമ്പോഴുള്ള ഫീസ് $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "വർഷം വിൽപ്പന $1 കടന്നാൽ, വിറ്റ തുകയുടെ 1%"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>നഷ്ടങ്ങൾ നേട്ടങ്ങളെ തട്ടിക്കിഴിക്കില്ല.</b> മറ്റ് ഇടപാടുകളിൽ $2 നഷ്ടമുണ്ടായിട്ടും നിങ്ങൾ $1 നേട്ടത്തിന് 30% അടയ്ക്കുന്നു. നഷ്ടം തട്ടിക്കിഴിക്കാൻ കഴിഞ്ഞിരുന്നെങ്കിൽ നിങ്ങൾ $3 അടച്ചാൽ മതിയായിരുന്നു; ഈ നിയമം കാരണം നിങ്ങൾക്ക് $4 അധിക ചെലവ്."),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "മറ്റ് ഇടപാടുകളിൽ $2 നഷ്ടമുണ്ടായിട്ടും നിങ്ങൾ $1 നേട്ടത്തിന് 30% അടയ്ക്കുന്നു. നഷ്ടം തട്ടിക്കിഴിക്കാൻ കഴിഞ്ഞിരുന്നെങ്കിൽ നിങ്ങൾ $3 അടച്ചാൽ മതിയായിരുന്നു; ഈ നിയമം കാരണം നിങ്ങൾക്ക് $4 അധിക ചെലവ്."),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "വിൽക്കുമ്പോൾ നിങ്ങൾ നൽകിയ ഫീസ്, ഇവിടെ $1, കുറയ്ക്കില്ല: വാങ്ങൽ ചെലവ് മാത്രമേ കണക്കാക്കൂ. TDS-ഉം 30%-ഉം വിൽപ്പന മൂല്യത്തിലും നേട്ടത്തിലുമാണ്."),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "ബന്ധുക്കളല്ലാത്തവരിൽ നിന്നുള്ള $1 ക്രിപ്റ്റോ സമ്മാനങ്ങൾ വർഷം ₹50,000 അല്ലെങ്കിൽ അതിൽ കുറവാണ്, അതിനാൽ നികുതിയില്ല. ക്രിപ്റ്റോ മറ്റ് വസ്തുവായി കണക്കാക്കും: വർഷം അവരിൽ നിന്ന് ലഭിച്ച ആഭരണങ്ങൾ, ഓഹരികൾ പോലുള്ള സമ്മാനങ്ങളും ഈ ആകെത്തുകയിൽ ചേർക്കുക; പണമായുള്ള സമ്മാനങ്ങൾക്ക് സ്വന്തം ₹50,000 പരിധിയുണ്ട്. ബന്ധുക്കളിൽ നിന്നുള്ള സമ്മാനങ്ങൾക്ക് ഒരിക്കലും നികുതിയില്ല."),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "നിങ്ങളുടെ ക്രിപ്റ്റോ വരുമാനത്തിനുള്ള നികുതി: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "നിങ്ങളുടെ ക്രിപ്റ്റോയ്ക്കുള്ള നികുതി: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 നികുതി ബാധകമായ നേട്ടങ്ങൾക്ക് 30%$2. $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 നികുതി ബാധകമായ നേട്ടങ്ങൾക്ക് 30%$2."),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", കൂടാതെ സ്റ്റേക്കിംഗ്, മൈനിംഗ്, എയർഡ്രോപ്പ്, സമ്മാനങ്ങൾ എന്നിവയുടെ $1 നിങ്ങളുടെ സ്ലാബ് നിരക്കിൽ"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 TDS കഴിഞ്ഞ് നിങ്ങൾ $2 അടയ്ക്കണം."),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 TDS നികുതിയേക്കാൾ കൂടുതലാണ്: $2 റീഫണ്ട് പ്രതീക്ഷിക്കാം."),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1-ലെ എന്റെ ക്രിപ്റ്റോ നികുതി: $2 ($3 നേട്ടത്തിന് 30%)."),
]
