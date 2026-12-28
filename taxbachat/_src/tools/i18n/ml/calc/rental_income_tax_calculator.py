"""Malayalam page ml/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.ml.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="വാടക വരുമാന നികുതി കാൽക്കുലേറ്റർ",
    title=f"വാടക വരുമാന നികുതി കാൽക്കുലേറ്റർ: 30% കിഴിവ്, പലിശ, TDS, മലയാളത്തിൽ, {Y} | {C.SITE_NAME}",
    desc="വാടകയ്ക്ക് കൊടുത്ത വീടിന്റെ വാടകയും ചെലവുകളും നൽകുക: വീട്ടിൽ നിന്നുള്ള വരുമാനം അല്ലെങ്കിൽ നഷ്ടം, 30% കിഴിവ്, വസ്തു നികുതി, വായ്പ പലിശ, വാടകക്കാരന്റെ TDS, രണ്ട് രീതികളിലുമുള്ള നികുതി.",
    blurb="വാടകയ്ക്ക് കൊടുത്ത വീടിന്റെ നികുതി: 30% കിഴിവ്, വസ്തു നികുതി, വായ്പ പലിശ, നഷ്ടം, സഹ ഉടമ, TDS, രണ്ട് രീതികളിലും.",
    h1="വാടക വരുമാന നികുതി കാൽക്കുലേറ്റർ",
    lede="വാടകയ്ക്ക് കൊടുത്ത വീടിന്റെ വാടകയും അതിനുള്ള നിങ്ങളുടെ ചെലവുകളും നൽകുക. വീട്ടുവസ്തുവിൽ നിന്നുള്ള വരുമാനമോ നഷ്ടമോ, നഷ്ടത്തിൽ എത്ര ഭാഗം ഇപ്പോൾ ഉപയോഗപ്പെടും, വാടകക്കാരൻ എത്ര TDS പിടിച്ചേക്കാം, പഴയ-പുതിയ രീതികളിലെ നിങ്ങളുടെ നികുതി എന്നിവ ലഭിക്കും.",
    small="വാടക വീട്ടുവസ്തു വരുമാനമായി കണക്കാക്കിയിരിക്കുന്നു. വീട് താമസത്തിനുള്ളതാണെന്നും, കുറഞ്ഞ മാസങ്ങൾ നൽകാത്തിടത്തോളം നികുതി വർഷം മുഴുവൻ വാടകയ്ക്കായിരുന്നുവെന്നും, വീട് നിങ്ങളുടേതാണെന്നും, 2% അല്ലെങ്കിൽ 10% TDS വാടകക്കാരന്റെ തരം അനുസരിച്ചാണെന്നും കണക്കാക്കുന്നു. വിദേശത്ത് അടച്ച പലിശ, വീടിന്റെ ബിസിനസ് ഉപയോഗം, സാധനമായുള്ള വാടക എന്നിവ ഉൾപ്പെടുത്തിയിട്ടില്ല. " + SHORT,
    secs=[("ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു", [
        "വാർഷിക മൂല്യം (annual value): വീടിന് ലഭിക്കാവുന്ന വാടകയും നിങ്ങൾക്ക് ലഭിക്കുന്ന വാടകയും തമ്മിൽ കൂടുതലുള്ളത്. വർഷത്തിന്റെ ഒരു ഭാഗം വീട് ഒഴിഞ്ഞുകിടക്കുകയും ലഭിക്കാവുന്നതിനേക്കാൾ വാടക കുറയുകയും ചെയ്താൽ, ലഭിച്ച വാടക.",
        "വസ്തു നികുതി കുറയ്ക്കുക: വർഷം നിങ്ങൾ അടച്ച മുനിസിപ്പൽ നികുതി കുറയ്ക്കും. വാടകക്കാരൻ അടച്ച നികുതിയല്ല.",
        "30% കുറയ്ക്കുക: ബാക്കിയുള്ളതിന്റെ 30%, അറ്റകുറ്റപ്പണിക്കും പരിപാലനത്തിനും. ബില്ലുകൾ ആവശ്യമില്ല.",
        "പലിശ കുറയ്ക്കുക: വീടിന്റെ വായ്പയുടെ മുഴുവൻ പലിശ, പരിധിയില്ല. വീട് പൂർത്തിയാകുന്നതിന് മുമ്പുള്ള പലിശ അഞ്ച് ഭാഗങ്ങളായി വരും.",
        "ബാക്കിക്ക് നികുതി: ലാഭം നിങ്ങളുടെ മറ്റ് വരുമാനത്തോട് ചേരും. നഷ്ടം പഴയ രീതിയിൽ ₹2 ലക്ഷം വരെ കുറയ്ക്കും, പുതിയതിൽ ഒട്ടും ഇല്ല."]),
          ("ശ്രദ്ധിക്കുക", [
        "അറ്റകുറ്റപ്പണി, വാടക പിരിക്കൽ, പരിപാലനം എന്നിവയുടെ എല്ലാ ചെലവും 30%-ൽ തന്നെ ഉൾപ്പെടുന്നു; അറ്റകുറ്റപ്പണി വേറെ കുറയ്ക്കരുത്.",
        "TDS പിടിച്ചിട്ടുണ്ടെങ്കിലും മുഴുവൻ വാടകയും കാണിക്കുക, തുടർന്ന് Form 26AS-ൽ നിന്ന് TDS ക്രെഡിറ്റ് എടുക്കുക.",
        "വ്യക്തിയോ HUF-ഓ ആയ വാടകക്കാരൻ വാടക മാസം ₹50,000-ൽ കൂടുതലാണെങ്കിൽ 2% പിടിക്കും; കമ്പനിയോ സ്ഥാപനമോ കെട്ടിടത്തിന് 10% (സെക്ഷൻ 393).",
        "പുതിയ രീതിയിൽ വാടക വീടിന്റെ നഷ്ടം നിങ്ങളുടെ ശമ്പള നികുതി കുറയ്ക്കില്ല, അത് എന്നേക്കുമായി നഷ്ടമാകും. നഷ്ടം വലുതാണെങ്കിൽ രണ്ട് രീതികളും താരതമ്യം ചെയ്യുക.",
        "ഡീഡിൽ വിഹിതങ്ങൾ എഴുതിയിട്ടുണ്ടെങ്കിൽ, ഓരോരുത്തരും സ്വന്തം പണത്തിൽ നിന്ന് അടച്ചിട്ടുണ്ടെങ്കിൽ, സഹ ഉടമകൾ ഓരോരുത്തരും സ്വന്തം വിഹിതം കാണിക്കും."])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "വാടക", "Rent you get each month": "ഓരോ മാസവും ലഭിക്കുന്ന വാടക", "From your tenant, before any TDS they cut": "വാടകക്കാരനിൽ നിന്ന്, അവർ പിടിക്കുന്ന TDS-ന് മുമ്പ്",
    "Months the home was let out": "വീട് വാടകയ്ക്ക് കൊടുത്ത മാസങ്ങൾ",
    "Blank means all 12. Fewer means it stood empty for part of the year": "ശൂന്യമെങ്കിൽ 12-ഉം. കുറവാണെങ്കിൽ വർഷത്തിന്റെ ഒരു ഭാഗം ഒഴിഞ്ഞുകിടന്നു",
    "Rent it could fetch each month": "ഓരോ മാസവും ലഭിക്കാവുന്ന വാടക",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "നിങ്ങൾക്ക് ലഭിക്കുന്ന വാടകയേക്കാൾ കൂടുതലാണെങ്കിൽ മാത്രം, ഉദാഹരണത്തിന് വിപണിയേക്കാൾ കുറഞ്ഞ വാടക. ശൂന്യമെങ്കിൽ: നിങ്ങൾക്ക് ലഭിക്കുന്ന വാടക",
    "Rent you could not recover this year": "ഈ വർഷം പിരിച്ചെടുക്കാൻ കഴിയാത്ത വാടക",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "വാടകക്കാരൻ ഒരിക്കലും അടയ്ക്കാത്ത, നിങ്ങൾ പിരിക്കാൻ ശ്രമിച്ച വാടക. താഴെയുള്ള നിയമങ്ങൾ കാണുക",
    "Your share of the home, %": "വീട്ടിൽ നിങ്ങളുടെ വിഹിതം, %",
    "Co-owners each report their own share. Blank means you own all of it": "സഹ ഉടമകൾ ഓരോരുത്തരും സ്വന്തം വിഹിതം കാണിക്കും. ശൂന്യമെങ്കിൽ മുഴുവനും നിങ്ങളുടേത്",
    "What you pay": "നിങ്ങൾ അടയ്ക്കുന്നത്", "Property tax you paid this year": "ഈ വർഷം നിങ്ങൾ അടച്ച വസ്തു നികുതി",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "മുനിസിപ്പാലിറ്റിക്കുള്ള നികുതി, ഏത് വർഷത്തേതായാലും ഈ നികുതി വർഷം നിങ്ങൾ അടച്ചത്",
    "Home-loan interest for the year": "വർഷത്തെ ഭവന വായ്പ പലിശ",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "മുഴുവൻ വീടിനും; നിങ്ങളുടെ വിഹിതം കണക്കാക്കി തരും. വാടക വീടിന് പരിധിയില്ല",
    "Interest paid before the home was finished": "വീട് പൂർത്തിയാകുന്നതിന് മുമ്പ് അടച്ച പലിശ",
    "Home finished this year: part 1 of 5": "വീട് ഈ വർഷം പൂർത്തിയായി: 5-ൽ 1-ാം ഭാഗം", "Finished last year: part 2 of 5": "കഴിഞ്ഞ വർഷം പൂർത്തിയായി: 5-ൽ 2-ാം ഭാഗം",
    "Finished 2 years ago: part 3 of 5": "2 വർഷം മുമ്പ് പൂർത്തിയായി: 5-ൽ 3-ാം ഭാഗം", "Finished 3 years ago: part 4 of 5": "3 വർഷം മുമ്പ് പൂർത്തിയായി: 5-ൽ 4-ാം ഭാഗം",
    "Finished 4 years ago: part 5 of 5": "4 വർഷം മുമ്പ് പൂർത്തിയായി: 5-ൽ 5-ാം ഭാഗം",
    "It is claimed in five equal parts from the year the home is finished": "വീട് പൂർത്തിയായ വർഷം മുതൽ അഞ്ച് തുല്യ ഭാഗങ്ങളായി ക്ലെയിം ചെയ്യുന്നു",
    "Total interest paid before it was finished": "പൂർത്തിയാകുന്നതിന് മുമ്പ് അടച്ച ആകെ പലിശ", "All of it, from your lender’s certificates": "മുഴുവനും, വായ്പ നൽകിയവരുടെ സർട്ടിഫിക്കറ്റുകളിൽ നിന്ന്",
    "House property loss brought forward": "മുന്നോട്ട് കൊണ്ടുവന്ന വീട്ടുവസ്തു നഷ്ടം",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "മുൻ നികുതി വർഷങ്ങളിൽ നിന്ന്, 8 വർഷം വരെ പിന്നോട്ട്; ആദ്യം ഈ വർഷത്തെ വാടകയിൽ നിന്ന് ഉപയോഗിക്കും",
    "Your tenant": "നിങ്ങളുടെ വാടകക്കാരൻ", "Who pays you rent": "ആരാണ് നിങ്ങൾക്ക് വാടക നൽകുന്നത്", "An individual or HUF": "ഒരു വ്യക്തി അല്ലെങ്കിൽ HUF",
    "A company, firm or audited business": "ഒരു കമ്പനി, സ്ഥാപനം അല്ലെങ്കിൽ ഓഡിറ്റ് ചെയ്ത ബിസിനസ്", "Decides the TDS rate, if any": "TDS നിരക്ക് ഉണ്ടെങ്കിൽ അത് നിശ്ചയിക്കുന്നു",
    "Your other income, to work out the tax": "നികുതി കണക്കാക്കാൻ നിങ്ങളുടെ മറ്റ് വരുമാനം", "Other income a year": "വർഷത്തെ മറ്റ് വരുമാനം",
    "Old-regime deductions": "പഴയ രീതിയിലെ കിഴിവുകൾ",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS തുടങ്ങിയവ, പഴയ രീതിക്ക് മാത്രം",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS തുടങ്ങിയവ (ഇപ്പോൾ സെക്ഷൻ 123 മുതൽ 154 വരെ), പഴയ രീതിക്ക് മാത്രം",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "ഓരോ മാസവും ലഭിക്കുന്ന വാടക നൽകുക.",
    "Your share should be more than 0% and at most 100%.": "നിങ്ങളുടെ വിഹിതം 0%-ൽ കൂടുതലും പരമാവധി 100%-ഉം ആയിരിക്കണം.",
    "Months let out should be between 0 and 12.": "വാടകയ്ക്ക് കൊടുത്ത മാസങ്ങൾ 0-നും 12-നും ഇടയിലായിരിക്കണം.",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "വീട്ടിൽ നിന്നുള്ള വരുമാനം കാണാൻ ലഭിക്കുന്ന മാസ വാടകയോ, അടയ്ക്കുന്ന പലിശയും വസ്തു നികുതിയുമോ നൽകുക.",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "പിരിച്ചെടുക്കാൻ കഴിയാത്ത വാടക, വാടകയ്ക്ക് കൊടുത്ത മാസങ്ങളിലെ വാടകയേക്കാൾ കൂടുതലാണ്. രണ്ട് കണക്കുകളും പരിശോധിക്കുക.",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "പുതിയ രീതിയിൽ നഷ്ടത്തിന് മറ്റ് വരുമാനം കുറയ്ക്കാനാവില്ല, അതിനാൽ അവിടെ നികുതിക്ക് മാറ്റമില്ല.",
    "Vacancy relief.": "ഒഴിവുകാല ആശ്വാസം (vacancy relief).", "The annual value is the higher figure.": "വാർഷിക മൂല്യം കൂടുതലുള്ള തുകയാണ്.",
    "Your tenant should cut tax.": "നിങ്ങളുടെ വാടകക്കാരൻ നികുതി പിടിക്കണം.",
    "Annual value": "വാർഷിക മൂല്യം", "Annual value, your share": "വാർഷിക മൂല്യം, നിങ്ങളുടെ വിഹിതം",
    "Less property tax you paid": "കുറയ്ക്കുക: നിങ്ങൾ അടച്ച വസ്തു നികുതി", "Less 30% standard deduction": "കുറയ്ക്കുക: 30% സ്റ്റാൻഡേർഡ് ഡിഡക്ഷൻ",
    "Less home-loan interest": "കുറയ്ക്കുക: ഭവന വായ്പ പലിശ", "Less loss brought forward": "കുറയ്ക്കുക: മുന്നോട്ട് കൊണ്ടുവന്ന നഷ്ടം",
    "Loss from house property": "വീട്ടുവസ്തുവിൽ നിന്നുള്ള നഷ്ടം", "Income or loss from house property": "വീട്ടുവസ്തുവിൽ നിന്നുള്ള വരുമാനം അല്ലെങ്കിൽ നഷ്ടം",
    "Carried forward, old regime": "മുന്നോട്ട് കൊണ്ടുപോയത്, പഴയ രീതി",
    "Earlier loss still to carry forward": "ഇനിയും മുന്നോട്ട് കൊണ്ടുപോകാനുള്ള മുൻ നഷ്ടം", "New regime tax": "പുതിയ രീതിയിലെ നികുതി",
    "TDS your tenant may cut": "വാടകക്കാരൻ പിടിച്ചേക്കാവുന്ന TDS",
    "Rent for the year": "വർഷത്തെ വാടക", "Less rent you couldn’t recover": "കുറയ്ക്കുക: പിരിച്ചെടുക്കാൻ കഴിയാത്ത വാടക",
    "Left out if the tenant defaulted and you took the steps the rules ask": "വാടകക്കാരൻ മുടക്കം വരുത്തുകയും ചട്ടങ്ങൾ ആവശ്യപ്പെടുന്ന നടപടികൾ നിങ്ങൾ എടുക്കുകയും ചെയ്താൽ ഒഴിവാക്കും",
    "Rent it could fetch": "ലഭിക്കാവുന്ന വാടക",
    "Empty part of the year and the rent is lower, so the rent received": "വർഷത്തിന്റെ ഒരു ഭാഗം ഒഴിഞ്ഞുകിടന്നു, വാടക കുറവാണ്, അതിനാൽ ലഭിച്ച വാടക",
    "The higher of the rent it could fetch and the rent received": "ലഭിക്കാവുന്ന വാടകയും ലഭിച്ച വാടകയും തമ്മിൽ കൂടുതലുള്ളത്",
    "Your share": "നിങ്ങളുടെ വിഹിതം", "Less property tax paid": "കുറയ്ക്കുക: അടച്ച വസ്തു നികുതി",
    "Tax you paid to the local body in the year": "വർഷം തദ്ദേശ സ്ഥാപനത്തിന് നിങ്ങൾ അടച്ച നികുതി",
    "Tax you paid to the local body in the year, your share": "വർഷം തദ്ദേശ സ്ഥാപനത്തിന് നിങ്ങൾ അടച്ച നികുതി, നിങ്ങളുടെ വിഹിതം",
    "Net annual value": "അറ്റ വാർഷിക മൂല്യം", "Less 30%": "കുറയ്ക്കുക: 30%", "A flat allowance for repairs; no bills needed": "അറ്റകുറ്റപ്പണിക്കുള്ള നിശ്ചിത അലവൻസ്; ബില്ലുകൾ ആവശ്യമില്ല",
    "Less interest": "കുറയ്ക്കുക: പലിശ", "In full for a let-out home": "വാടക വീടിന് മുഴുവനായി", "In full for a let-out home, your share": "വാടക വീടിന് മുഴുവനായി, നിങ്ങളുടെ വിഹിതം",
    "Less pre-construction interest": "കുറയ്ക്കുക: നിർമ്മാണ കാലത്തെ പലിശ",
    "Set off against house property income only": "വീട്ടുവസ്തു വരുമാനത്തിൽ നിന്ന് മാത്രം തട്ടിക്കിഴിക്കും", "A minus sign is a loss": "മൈനസ് ചിഹ്നം നഷ്ടത്തെ സൂചിപ്പിക്കുന്നു",
    "Set off this year, old regime": "ഈ വർഷം തട്ടിക്കിഴിച്ചത്, പഴയ രീതി", "Up to ₹2 lakh against other income (section 109)": "മറ്റ് വരുമാനത്തിൽ നിന്ന് ₹2 ലക്ഷം വരെ (സെക്ഷൻ 109)",
    "Carried forward": "മുന്നോട്ട് കൊണ്ടുപോയത്", "Up to 8 years, against house property income (section 110)": "8 വർഷം വരെ, വീട്ടുവസ്തു വരുമാനത്തിൽ നിന്ന് (സെക്ഷൻ 110)",
    "Old regime tax without the house": "വീടില്ലാതെ പഴയ രീതിയിലെ നികുതി", "New regime tax without the house": "വീടില്ലാതെ പുതിയ രീതിയിലെ നികുതി",
    "A loss can’t reduce other income": "നഷ്ടത്തിന് മറ്റ് വരുമാനം കുറയ്ക്കാനാവില്ല",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "നിങ്ങൾ സ്വന്തമായുള്ള കടയിൽ നിന്നോ ഓഫീസിൽ നിന്നോ ഉള്ള വാടകയും വീട്ടുവസ്തു വരുമാനമാണ്, നിങ്ങൾ തന്നെ അവിടെ ബിസിനസ് നടത്തുന്നില്ലെങ്കിൽ.",
    "To use the old regime a salaried person must file by the due date.":
        "പഴയ രീതി ഉപയോഗിക്കാൻ ശമ്പളക്കാർ അവസാന തീയതിക്കകം ഫയൽ ചെയ്യണം.",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "ഡീഡിൽ വിഹിതങ്ങൾ കാണിക്കുകയും ഓരോരുത്തരും സ്വന്തം പണത്തിൽ നിന്ന് അടയ്ക്കുകയും ചെയ്തിട്ടുണ്ടെങ്കിൽ സഹ ഉടമകൾ ഓരോരുത്തരും സ്വന്തം വിഹിതം കാണിക്കും.",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS മുൻകൂട്ടി അടച്ച നികുതിയാണ്: ഇത് നിങ്ങളുടെ നികുതിയിൽ ക്രെഡിറ്റായി കണക്കാക്കും, Form 26AS-ലും AIS-ലും കാണിക്കും. ഇത് മുഴുവൻ വാടകയിലും പിടിക്കുന്നതിനാൽ സഹ ഉടമകളുണ്ടെങ്കിൽ നിങ്ങൾക്കിടയിൽ വിഭജിക്കും.",
    "Old regime": "പഴയ രീതി", "New regime": "പുതിയ രീതി", "House saves": "വീട് ലാഭിക്കുന്നത്", "House adds": "വീട് കൂട്ടുന്നത്",
    "Loss set off": "തട്ടിക്കിഴിച്ച നഷ്ടം", "Loss used": "ഉപയോഗിച്ച നഷ്ടം",
    "Item": "ഇനം", "Amount": "തുക", "Property tax": "വസ്തു നികുതി", "30% deduction": "30% കിഴിവ്", "Annual value (your share)": "വാർഷിക മൂല്യം (നിങ്ങളുടെ വിഹിതം)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "ഈ വീട്ടിൽ നിന്നുള്ള നിങ്ങളുടെ വരുമാനം: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "ഈ വീട്ടിൽ നിന്നുള്ള നിങ്ങളുടെ നഷ്ടം: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "ഈ വീടിന് നികുതി ഒന്നുമില്ല: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "ഇത് കൂട്ടുന്ന നികുതി കാണാൻ നിങ്ങളുടെ ശമ്പളമോ മറ്റ് വരുമാനമോ ചേർക്കുക. 30% കിഴിവിനും പലിശയ്ക്കും ശേഷം വീട് $1 കാണിക്കുന്നു."),
    (r"^a loss of " + A + r"$", "$1 നഷ്ടം"),
    (r"^income of " + A + r"$", "$1 വരുമാനം"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "നഷ്ടത്തിൽ ₹2 ലക്ഷം വരെ മറ്റ് വരുമാനത്തിൽ നിന്ന് കുറയ്ക്കുന്നതിനാൽ ഇത് പഴയ രീതിയിൽ നിങ്ങളുടെ നികുതി $1 കുറയ്ക്കുന്നു."),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "ഇത് പഴയ രീതിയിൽ നിങ്ങളുടെ നികുതി കുറയ്ക്കുന്നില്ല, നഷ്ടത്തോടെയും അല്ലാതെയും അത് $1 ആണ്."),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "ഇത് നിങ്ങളുടെ നികുതിയിൽ പഴയ രീതിയിൽ $1-ഉം പുതിയതിൽ $2-ഉം കൂട്ടുന്നു."),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 രീതിയിൽ നിങ്ങൾ ആകെ $1 അടയ്ക്കണം$3."),
    (r"^, " + A + r" less than in the other$", ", മറ്റേതിനേക്കാൾ $1 കുറവ്"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 നഷ്ടം.</b> പഴയ രീതി: ഈ വർഷം $2 മറ്റ് വരുമാനത്തിൽ നിന്ന് കുറയ്ക്കും$3. പുതിയ രീതി: ഇതൊന്നും മറ്റ് വരുമാനം കുറയ്ക്കില്ല, നിയമം ഇത് ഉപയോഗിച്ചതായി കണക്കാക്കുന്നു, അതിനാൽ ഒന്നും മുന്നോട്ട് കൊണ്ടുപോകില്ലെന്ന് കരുതുക."),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", ", $1 വീട്ടുവസ്തു വരുമാനത്തിൽ നിന്ന് മാത്രമായി 8 വർഷം മുന്നോട്ട് കൊണ്ടുപോകും"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", "$1 വീട്ടുവസ്തു വരുമാനത്തിൽ നിന്ന് മാത്രമായി 8 വർഷം മുന്നോട്ട് കൊണ്ടുപോകും"),
    (r"^A loss of " + A + r"\.$", "$1 നഷ്ടം."),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>ഒഴിവുകാല ആശ്വാസം (vacancy relief).</b> വീട് $1 മാസം ഒഴിഞ്ഞുകിടന്നു, വാടക ലഭിക്കാവുന്നതിനേക്കാൾ കുറഞ്ഞു, അതിനാൽ വാർഷിക മൂല്യം ലഭിക്കാവുന്ന $3 അല്ല, നിങ്ങൾക്ക് ലഭിച്ച $2 ആണ്."),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>വാർഷിക മൂല്യം കൂടുതലുള്ള തുകയാണ്.</b> വീടിന് $1 ലഭിക്കാമായിരുന്നു, നിങ്ങൾക്ക് ലഭിച്ച $2-നേക്കാൾ കൂടുതൽ; വർഷത്തിന്റെ ഒരു ഭാഗം വീട് ഒഴിഞ്ഞുകിടന്നാൽ മാത്രമേ ഒഴിവുകാല ആശ്വാസം ബാധകമാകൂ."),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>നിങ്ങളുടെ വാടകക്കാരൻ നികുതി പിടിക്കണം.</b> മാസം ₹50,000-ന് മുകളിലുള്ള വാടക: $2 നിരക്കിൽ ഏകദേശം $1, ഇത് നിങ്ങൾ റിട്ടേണിൽ ക്രെഡിറ്റായി ക്ലെയിം ചെയ്യും."),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "മാസം ₹50,000-ന് മുകളിലുള്ള വാടക: $2 നിരക്കിൽ ഏകദേശം $1, ഇത് നിങ്ങൾ റിട്ടേണിൽ ക്രെഡിറ്റായി ക്ലെയിം ചെയ്യും."),
    (r"^Less pre-construction interest, part (\d) of 5$", "കുറയ്ക്കുക: നിർമ്മാണ കാലത്തെ പലിശ, 5-ൽ $1-ാം ഭാഗം"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 മാസം"),
    (r"^([\d.]+%) of the annual value$", "വാർഷിക മൂല്യത്തിന്റെ $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; വാടക മാസം ₹50,000-ൽ കൂടുതലാണ്"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% കിഴിവിനും പലിശയ്ക്കും ശേഷം ഈ വർഷം വാടകയ്ക്ക് കൊടുത്ത വീട്ടിൽ നിന്നുള്ള എന്റെ വരുമാനം $1 ആണ്."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "വൈകി ഫയൽ ചെയ്തതുകൊണ്ട് മാത്രം വീടിന്റെ നഷ്ടം റദ്ദാകില്ല (വകുപ്പ് 121-ൽ അത് പറയുന്നില്ല). എന്നാൽ വൈകി ഫയൽ ചെയ്യുന്ന ശമ്പളക്കാരന് പുതിയ രീതിയിലാണ് നികുതി; അവിടെ നഷ്ടം മുന്നോട്ട് കൊണ്ടുപോകില്ലെന്ന് ഈ പേജ് കണക്കാക്കുന്നു.",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>മുൻ നഷ്ടം എവിടെ നിന്ന് വന്നെന്ന് നോക്കുക.</b> നിങ്ങൾ താമസിക്കുന്ന വീടിന്റെ വായ്പാപ്പലിശയിൽ നിന്നുള്ള നഷ്ടം പുതിയ രീതി അനുവദിക്കുന്നില്ല (വകുപ്പ് 202(2)(b)). നിങ്ങളുടേത് അങ്ങനെയെങ്കിൽ, പുതിയ രീതിയിലെ നികുതി ഇവിടെ കാണിക്കുന്നതിനേക്കാൾ കൂടുതലായിരിക്കും.",
    "Empty months, co-owners or unpaid rent":
        "ഒഴിഞ്ഞ മാസങ്ങൾ, സഹ ഉടമകൾ അല്ലെങ്കിൽ കിട്ടാത്ത വാടക",
    "Also a rent below the market":
        "വിപണിയേക്കാൾ കുറഞ്ഞ വാടകയും",
    "Earlier interest or loss":
        "മുൻ പലിശ അല്ലെങ്കിൽ നഷ്ടം",
    "Before it was finished":
        "വീട് പൂർത്തിയാകുന്നതിന് മുമ്പുള്ളത്",
    "Matters above ₹50,000 a month":
        "മാസം ₹50,000-ന് മുകളിലെങ്കിൽ പ്രധാനം",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "മുൻ നഷ്ടം എവിടെ നിന്ന് വന്നെന്ന് നോക്കുക. നിങ്ങൾ താമസിക്കുന്ന വീടിന്റെ വായ്പാപ്പലിശയിൽ നിന്നുള്ള നഷ്ടം പുതിയ രീതി അനുവദിക്കുന്നില്ല (വകുപ്പ് 202(2)(b)). നിങ്ങളുടേത് അങ്ങനെയെങ്കിൽ, പുതിയ രീതിയിലെ നികുതി ഇവിടെ കാണിക്കുന്നതിനേക്കാൾ കൂടുതലായിരിക്കും.",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>മറ്റൊരു വ്യാഖ്യാനം.</b> വാടക “അങ്ങനെ ഒഴിഞ്ഞുകിടന്നതുകൊണ്ട്” കുറഞ്ഞാലാണ് വകുപ്പ് 21(2) ഈ ആശ്വാസം നൽകുന്നത്. ഒഴിഞ്ഞ മാസങ്ങൾ ഇല്ലെങ്കിലും നിങ്ങളുടെ വാടക $1-ൽ താഴെയാകുമായിരുന്നു, അതിനാൽ ഒഴിഞ്ഞുകിടന്നതല്ല കാരണമെന്ന് ഉദ്യോഗസ്ഥൻ പറഞ്ഞ് $2 വാർഷിക മൂല്യമായി എടുക്കാം. ഈ പേജ് നിങ്ങൾക്ക് ലഭിച്ച വാടക ഉപയോഗിക്കുന്നു; $3ഒഴിഞ്ഞുകിടന്നതും കിട്ടാത്തതുമായ വാടകയുടെ പരിശോധന</a> രണ്ടും കാണിക്കുന്നു."),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "മറ്റൊരു വ്യാഖ്യാനം. വാടക “അങ്ങനെ ഒഴിഞ്ഞുകിടന്നതുകൊണ്ട്” കുറഞ്ഞാലാണ് വകുപ്പ് 21(2) ഈ ആശ്വാസം നൽകുന്നത്. ഒഴിഞ്ഞ മാസങ്ങൾ ഇല്ലെങ്കിലും നിങ്ങളുടെ വാടക $1-ൽ താഴെയാകുമായിരുന്നു, അതിനാൽ ഒഴിഞ്ഞുകിടന്നതല്ല കാരണമെന്ന് ഉദ്യോഗസ്ഥൻ പറഞ്ഞ് $2 വാർഷിക മൂല്യമായി എടുക്കാം. ഈ പേജ് നിങ്ങൾക്ക് ലഭിച്ച വാടക ഉപയോഗിക്കുന്നു; ഒഴിഞ്ഞുകിടന്നതും കിട്ടാത്തതുമായ വാടകയുടെ പരിശോധന രണ്ടും കാണിക്കുന്നു."),
]
