"""Malayalam page ml/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.ml.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>പാരമ്പര്യമായോ സമ്മാനമായോ ലഭിച്ചത്.</b> മുൻ ഉടമ നൽകിയ വിലയാണ് നിങ്ങളുടെ ചെലവ്, അവർ കൈവശം വച്ച കാലവും നിങ്ങളുടേതായി കണക്കാക്കും (ആദായനികുതി നിയമം, 2025, സെക്ഷൻ 73(1), പട്ടിക ക്രമം 1; സെക്ഷൻ 2(101)(c), 90(9)-(10); പഴയ സെക്ഷൻ 49(1), 2(42A)). 31 ജനുവരി 2018 നിയമം മുൻ ഉടമ വാങ്ങിയ തീയതി അനുസരിച്ചാണ് ബാധകമാകുന്നത്.")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on hi/<slug>/ only advance-tax-calculator has a Malayalam page, so the other two go up a level.
_NEXT_HI = ("<b>അടുത്തതായി:</b> <a href=\"../advance-tax-calculator/\">നേട്ടത്തിന് മുൻകൂർ നികുതി ബാധകമായേക്കാം</a> · <a hreflang=\"en-IN\" href=\"../../which-itr-form/\">ഏത് ITR ഫോം? (ഹ്രസ്വകാല നേട്ടമോ ₹1.25 ലക്ഷത്തിന് മുകളിലുള്ള ദീർഘകാല നേട്ടമോ ഉണ്ടെങ്കിൽ സാധാരണ ITR-2)</a> · <a hreflang=\"en-IN\" href=\"../../capital-gains-statement-analyser/\">ബ്രോക്കർ സ്റ്റേറ്റ്മെന്റ് ഉണ്ടോ?</a>")

PAGE = dict(
    name="ഓഹരി മൂലധന നേട്ട (capital gains) കാൽക്കുലേറ്റർ",
    title=f"ഓഹരി മൂലധന നേട്ട കാൽക്കുലേറ്റർ: STCG, LTCG, ₹1.25 ലക്ഷം ഇളവ്, മലയാളത്തിൽ, {Y} | {C.SITE_NAME}",
    desc="വിറ്റ ഓഹരികൾ നൽകുക: ഓരോ വിൽപ്പനയിലെയും നേട്ടമോ നഷ്ടമോ, ഹ്രസ്വകാലമോ ദീർഘകാലമോ, ₹1.25 ലക്ഷം നികുതിയില്ലാത്ത പരിധി, 2018-ലെ ചെലവ് നിയമം, നിങ്ങളുടെ മറ്റ് വരുമാനത്തിന് മുകളിൽ വരുന്ന നികുതി.",
    blurb="വിറ്റ ഓഹരികളിലെ നേട്ടമോ നഷ്ടമോ, ഹ്രസ്വകാലമോ ദീർഘകാലമോ, ₹1.25 ലക്ഷം ഇളവും നികുതിയും.",
    h1="ഓഹരി മൂലധന നേട്ട (capital gains) കാൽക്കുലേറ്റർ",
    lede="നിങ്ങൾ വിറ്റ ഓഹരികൾ നൽകുക: എപ്പോൾ വാങ്ങി, എപ്പോൾ വിറ്റു, എത്രയെണ്ണം, രണ്ട് വിലകളും. ഓരോ വിൽപ്പനയിലെയും നേട്ടമോ നഷ്ടമോ, അത് ഹ്രസ്വകാലമോ ദീർഘകാലമോ, അതിൽ എത്ര ഭാഗം നികുതിയില്ലാത്തതാണ്, മറ്റ് വരുമാനത്തിന് മുകളിൽ അതിന് എത്ര നികുതി വരും എന്നിവ ലഭിക്കും.",
    small="ഓഹരികൾ STT അടച്ച് ഇന്ത്യൻ എക്സ്ചേഞ്ചിൽ വിറ്റതാണെന്നും, നിങ്ങൾ ട്രേഡറായല്ല നിക്ഷേപകനായാണ് അവ കൈവശം വയ്ക്കുന്നതെന്നും, എല്ലാ വിൽപ്പനയും ഒരേ നികുതി വർഷത്തിലാണെന്നും കണക്കാക്കുന്നു. നിരക്കുകൾ 23 ജൂലൈ 2024 മുതലുള്ള വിൽപ്പനയ്ക്കുള്ളതാണ്. " + SHORT,
    secs=[("ഓഹരികളുടെ നികുതി എങ്ങനെ കണക്കാക്കുന്നു", [
        "നേട്ടം: വിൽപ്പന തുക, കുറയ്ക്കുക വിൽക്കുമ്പോഴുള്ള ബ്രോക്കറേജും മറ്റ് ചാർജുകളും, കുറയ്ക്കുക ഓഹരികളുടെ ചെലവ് (വാങ്ങുമ്പോഴുള്ള ചാർജുകൾ ഉൾപ്പെടെ). STT കുറയ്ക്കില്ല.",
        "എത്ര മാസം കൈവശം വച്ചു: ലിസ്റ്റഡ് (listed) ഓഹരികൾ 12 മാസത്തിൽ കൂടുതൽ വച്ചാൽ ദീർഘകാലം, ലിസ്റ്റ് ചെയ്യാത്തവ (unlisted) 24 മാസത്തിൽ കൂടുതൽ. കാലയളവിന്റെ കൃത്യം അവസാന ദിവസത്തെ വിൽപ്പന ഇപ്പോഴും ഹ്രസ്വകാലമാണ്.",
        "2018 നിയമം: 1 ഫെബ്രുവരി 2018-ന് മുമ്പ് വാങ്ങിയ ലിസ്റ്റഡ് ഓഹരികളുടെ ചെലവ്, നിങ്ങൾ നൽകിയ വിലയും (31 ജനുവരി 2018-ലെ വിലയും വിൽപ്പന വിലയും തമ്മിൽ കുറഞ്ഞതും) തമ്മിൽ കൂടുതലുള്ളതായി കണക്കാക്കും.",
        "നഷ്ടം തട്ടിക്കിഴിക്കൽ: ഹ്രസ്വകാല നഷ്ടം ഏത് നേട്ടത്തിൽ നിന്നും കുറയ്ക്കാം, ദീർഘകാല നഷ്ടം ദീർഘകാല നേട്ടത്തിൽ നിന്ന് മാത്രം. ബാക്കി നഷ്ടം റിട്ടേൺ സമയത്ത് ഫയൽ ചെയ്താൽ 8 വർഷം മുന്നോട്ട് കൊണ്ടുപോകാം.",
        "₹1.25 ലക്ഷം ഇളവ്: ലിസ്റ്റഡ് ഓഹരികളുടെയും ഇക്വിറ്റി ഫണ്ടുകളുടെയും ദീർഘകാല നേട്ടത്തിന്റെ ആദ്യ ₹1,25,000 ഓരോ വർഷവും നികുതിയില്ലാത്തതാണ്. വർഷത്തിലെ എല്ലാ വിൽപ്പനയ്ക്കും ഫണ്ടുകൾക്കും ചേർന്ന് ഒറ്റ പരിധിയാണിത്.",
        "നികുതി: ലിസ്റ്റഡ് ഓഹരികളുടെ ഹ്രസ്വകാല നേട്ടം 20%, ദീർഘകാലം 12.5%. ലിസ്റ്റ് ചെയ്യാത്ത ഓഹരികളുടെ ഹ്രസ്വകാല നേട്ടം വരുമാനത്തോട് ചേർത്ത് സ്ലാബ് നിരക്കിൽ. പിന്നെ സർചാർജ് (surcharge), ഈ നേട്ടങ്ങൾക്ക് 15% വരെ പരിമിതം, 4% സെസ് (cess)."]),
          ("ശ്രദ്ധിക്കുക", [
        "₹1.25 ലക്ഷം, 2018 നിയമം, സർചാർജിന്റെ 15% പരിധി എന്നിവ പഴയതും പുതിയതുമായ രണ്ട് രീതികളിലും ഒന്നുതന്നെ. പുതിയ രീതിയിൽ 87A റിബേറ്റ് (rebate) ഈ നേട്ടങ്ങളുടെ നികുതി കുറയ്ക്കില്ല.",
        "റസിഡന്റിന്റെ മറ്റ് വരുമാനം അടിസ്ഥാന ഇളവ് പരിധിയിൽ താഴെയാണെങ്കിൽ, ബാക്കി ഭാഗം ആദ്യം നേട്ടത്തിൽ നിന്ന് കുറയ്ക്കും.",
        "ഡീമാറ്റ് അക്കൗണ്ടിലെ ഓഹരികൾ വാങ്ങിയ ക്രമത്തിൽ തന്നെ വിറ്റതായി കണക്കാക്കും (ആദ്യം വന്നത് ആദ്യം പോകും). പല ദിവസങ്ങളിൽ വാങ്ങിയതാണെങ്കിൽ ഓരോ ബാച്ചിനും പ്രത്യേക വരി നൽകുക.",
        "പാരമ്പര്യമായോ സമ്മാനമായോ ലഭിച്ച ഓഹരികൾ: മുൻ ഉടമയുടെ ചെലവും അവർ കൈവശം വച്ച കാലവും നിങ്ങളുടേതായി കണക്കാക്കും.",
        "ഇൻട്രാഡേ, F&O ഇടപാടുകൾ ബിസിനസ് വരുമാനമാണ്, മൂലധന നേട്ടമല്ല. 2026-27 മുതൽ കമ്പനിയുടെ ബൈബാക്കും (buyback) മൂലധന നേട്ടമാണ്: അത് ബൈബാക്ക് വിലയിലുള്ള വിൽപ്പനയായി നൽകുക."])])

W = {
    "Jan": "ജനു", "Feb": "ഫെബ്രു", "Mar": "മാർ", "Apr": "ഏപ്രി", "Jun": "ജൂൺ", "Jul": "ജൂലൈ", "Aug": "ഓഗ",
    "Sep": "സെപ്", "Oct": "ഒക്ടോ", "Nov": "നവം", "Dec": "ഡിസം",
    "the purchase date": "വാങ്ങിയ തീയതി", "the sale date": "വിറ്റ തീയതി", "the quantity": "എണ്ണം",
    "the buy price": "വാങ്ങിയ വില", "the sell price": "വിറ്റ വില",
    "long-term, 12.5% over ₹1.25 lakh": "ദീർഘകാലം, ₹1.25 ലക്ഷത്തിന് മുകളിൽ 12.5%", "short-term, 20%": "ഹ്രസ്വകാലം, 20%",
    "long-term, 12.5%": "ദീർഘകാലം, 12.5%", "short-term, slab rate": "ഹ്രസ്വകാലം, സ്ലാബ് നിരക്ക്",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "അവ ലഭിച്ച വിധം",
    "Did you buy the shares you sold, or inherit them?": "വിറ്റ ഓഹരികൾ നിങ്ങൾ വാങ്ങിയതാണോ, പാരമ്പര്യമായി ലഭിച്ചതാണോ?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>വാങ്ങിയത്</b>: നിങ്ങൾ വാങ്ങിയ തീയതിയും വിലയും നൽകുക. <b>പാരമ്പര്യമായോ സമ്മാനമായോ വിൽപ്പത്രം വഴിയോ ലഭിച്ചത്</b>: മുൻ ഉടമ വാങ്ങിയ തീയതിയും ചെലവും നൽകുക, അവരുടെ കൈവശ കാലവും ചെലവും നിങ്ങളുടേതായി കണക്കാക്കും.",
    "Bought them": "വാങ്ങിയത്", "Inherited, or got by gift or will": "പാരമ്പര്യമായോ സമ്മാനമായോ വിൽപ്പത്രം വഴിയോ ലഭിച്ചത്",
    "Your sales": "നിങ്ങളുടെ വിൽപ്പനകൾ", "Sale": "വിൽപ്പന",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "വിറ്റ ഓരോ വാങ്ങലിനും ഒരു വരി. വ്യത്യസ്ത ദിവസങ്ങളിൽ വാങ്ങിയ ഓഹരികൾ വിറ്റോ? ഓരോ ദിവസത്തിനും ഒരു വരി ചേർക്കുക.",
    "Share name": "ഓഹരിയുടെ പേര്", "Optional, to tell the sales apart": "നിർബന്ധമില്ല, വിൽപ്പനകൾ തിരിച്ചറിയാൻ",
    "Kind of share": "ഓഹരിയുടെ തരം", "Listed share, bought and sold on an exchange": "ലിസ്റ്റഡ് ഓഹരി, എക്സ്ചേഞ്ചിൽ വാങ്ങിയതും വിറ്റതും",
    "Listed share, STT not paid when you bought it": "ലിസ്റ്റഡ് ഓഹരി, വാങ്ങുമ്പോൾ STT അടച്ചിട്ടില്ല", "Unlisted share": "ലിസ്റ്റ് ചെയ്യാത്ത ഓഹരി",
    "Bought on": "വാങ്ങിയത്", "Sold on": "വിറ്റത്", "Quantity": "എണ്ണം", "Number of shares sold": "വിറ്റ ഓഹരികളുടെ എണ്ണം",
    "Buy price a share": "ഒരു ഓഹരിയുടെ വാങ്ങൽ വില", "₹, without charges. 0 for bonus shares.": "₹, ചാർജുകൾ ഇല്ലാതെ. ബോണസ് ഓഹരികൾക്ക് 0.",
    "Sell price a share": "ഒരു ഓഹരിയുടെ വിൽപ്പന വില", "₹, without charges": "₹, ചാർജുകൾ ഇല്ലാതെ",
    "Charges and the 2018 price": "ചാർജുകളും 2018-ലെ വിലയും",
    "Charges when buying": "വാങ്ങുമ്പോഴുള്ള ചാർജുകൾ", "Brokerage, stamp duty, GST on them. Leave out STT.": "ബ്രോക്കറേജ്, സ്റ്റാമ്പ് ഡ്യൂട്ടി, അവയിലെ GST. STT ഒഴിവാക്കുക.",
    "Charges when selling": "വിൽക്കുമ്പോഴുള്ള ചാർജുകൾ", "Brokerage, DP charges, GST on them. Leave out STT.": "ബ്രോക്കറേജ്, DP ചാർജുകൾ, അവയിലെ GST. STT ഒഴിവാക്കുക.",
    "Price on 31 January 2018 a share": "31 ജനുവരി 2018-ലെ ഒരു ഓഹരിയുടെ വില",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "1 ഫെബ്രുവരി 2018-ന് മുമ്പ് വാങ്ങിയ ലിസ്റ്റഡ് ഓഹരികൾക്ക് മാത്രം: അന്നത്തെ ഏറ്റവും ഉയർന്ന വില",
    "Add another sale": "മറ്റൊരു വിൽപ്പന ചേർക്കുക",
    "Your income": "നിങ്ങളുടെ വരുമാനം", "Your other taxable income this year": "ഈ വർഷത്തെ നിങ്ങളുടെ മറ്റ് നികുതി ബാധകമായ വരുമാനം",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "ശമ്പളം, പലിശ, വാടക തുടങ്ങിയവ കിഴിവുകൾക്ക് ശേഷം, ഈ നേട്ടങ്ങൾ ഇല്ലാതെ. ഇല്ലെങ്കിൽ 0.",
    "Tax regime": "നികുതി രീതി",     "Where you live for tax": "നികുതി ആവശ്യത്തിന് നിങ്ങളുടെ താമസ പദവി",
    "The rest of your year": "നിങ്ങളുടെ വർഷത്തിലെ ബാക്കി",
    "Other long-term gains on listed shares and equity funds this year": "ഈ വർഷം ലിസ്റ്റഡ് ഓഹരികളിലും ഇക്വിറ്റി ഫണ്ടുകളിലും മറ്റ് ദീർഘകാല നേട്ടങ്ങൾ",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "മറ്റിടങ്ങളിൽ വിറ്റത്. ₹1.25 ലക്ഷം നികുതിയില്ലാത്ത പരിധി എല്ലാറ്റിനും ചേർന്നാണ്.",
    "Other short-term gains on listed shares and equity funds this year": "ഈ വർഷം ലിസ്റ്റഡ് ഓഹരികളിലും ഇക്വിറ്റി ഫണ്ടുകളിലും മറ്റ് ഹ്രസ്വകാല നേട്ടങ്ങൾ",
    "Taxed at 20%": "20% നികുതി",
    "Long-term capital losses brought forward": "മുന്നോട്ട് കൊണ്ടുവന്ന ദീർഘകാല മൂലധന നഷ്ടം",
    "From returns for the last 8 years, filed on time": "കഴിഞ്ഞ 8 വർഷത്തെ, സമയത്ത് ഫയൽ ചെയ്ത റിട്ടേണുകളിൽ നിന്ന്",
    "Short-term capital losses brought forward": "മുന്നോട്ട് കൊണ്ടുവന്ന ഹ്രസ്വകാല മൂലധന നഷ്ടം",
    "Can meet any capital gain": "ഏത് മൂലധന നേട്ടത്തിൽ നിന്നും കുറയ്ക്കാം",
    "Previous owner’s purchase date": "മുൻ ഉടമ വാങ്ങിയ തീയതി", "Previous owner’s cost a share": "മുൻ ഉടമയുടെ ഒരു ഓഹരിയുടെ ചെലവ്",
    "Previous owner’s charges when buying": "മുൻ ഉടമ വാങ്ങുമ്പോഴുള്ള ചാർജുകൾ",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "നേട്ടവും നികുതിയും കാണാൻ ഒരു വിൽപ്പന ചേർക്കുക.",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "ഒരു വിൽപ്പന ചേർക്കുക: വാങ്ങിയതും വിറ്റതുമായ തീയതികൾ, എണ്ണം, രണ്ട് വിലകൾ.",
    "No tax": "നികുതിയില്ല", "<em>No tax</em> on these sales": "ഈ വിൽപ്പനകൾക്ക് <em>നികുതിയില്ല</em>",
    "Losses cancel the gains.": "നഷ്ടങ്ങൾ നേട്ടങ്ങളെ ഇല്ലാതാക്കുന്നു.",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "നേട്ടങ്ങൾ ലിസ്റ്റഡ് ഓഹരികളിലും ഇക്വിറ്റി ഫണ്ടുകളിലുമുള്ള ദീർഘകാല നേട്ടങ്ങളാണ്, വർഷം നികുതിയില്ലാത്ത ₹1.25 ലക്ഷത്തിനുള്ളിൽ.",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "നിങ്ങളുടെ മറ്റ് വരുമാനം കുറവായതിനാൽ ഉപയോഗിക്കാത്ത അടിസ്ഥാന ഇളവോ റിബേറ്റോ നികുതി ഉൾക്കൊള്ളുന്നു.",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "ലിസ്റ്റഡ് ഓഹരികളിലും ഇക്വിറ്റി ഫണ്ടുകളിലുമുള്ള നിങ്ങളുടെ ദീർഘകാല നേട്ടങ്ങൾ ₹1.25 ലക്ഷം എന്ന സൗജന്യ പരിധിക്കുള്ളിലാണ്.",
    "Held": "കൈവശം വച്ചത്", "Taxed as": "നികുതി ചുമത്തുന്നത്", "Cost": "ചെലവ്", "Sale value less charges": "ചാർജുകൾ കഴിച്ചുള്ള വിൽപ്പന മൂല്യം", "Gain or loss": "നേട്ടം അല്ലെങ്കിൽ നഷ്ടം",
    "Short-term, listed shares (20%)": "ഹ്രസ്വകാലം, ലിസ്റ്റഡ് ഓഹരികൾ (20%)", "Short-term, unlisted shares (your slab rate)": "ഹ്രസ്വകാലം, ലിസ്റ്റ് ചെയ്യാത്ത ഓഹരികൾ (നിങ്ങളുടെ സ്ലാബ് നിരക്ക്)",
    "Long-term, listed shares": "ദീർഘകാലം, ലിസ്റ്റഡ് ഓഹരികൾ", "Long-term, unlisted shares (12.5%)": "ദീർഘകാലം, ലിസ്റ്റ് ചെയ്യാത്ത ഓഹരികൾ (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "ദീർഘകാലം, ₹1.25 ലക്ഷത്തിന് മുകളിൽ 12.5%", "Short-term, 20%": "ഹ്രസ്വകാലം, 20%",
    "Long-term, 12.5%": "ദീർഘകാലം, 12.5%", "Short-term, slab rate": "ഹ്രസ്വകാലം, സ്ലാബ് നിരക്ക്",
    "Of which tax-free, up to ₹1.25 lakh a year": "അതിൽ നികുതിയില്ലാത്തത്, വർഷം ₹1.25 ലക്ഷം വരെ",
    "Your tax with these gains": "ഈ നേട്ടങ്ങളോടെ നിങ്ങളുടെ നികുതി", "Your tax without them": "ഇവയില്ലാതെ നിങ്ങളുടെ നികുതി", "Extra tax": "അധിക നികുതി",
    "Next steps:": "അടുത്ത ഘട്ടങ്ങൾ:", "Gains can mean advance tax": "നേട്ടങ്ങൾക്ക് മുൻകൂർ നികുതി ബാധകമായേക്കാം",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "ഏത് ITR ഫോം? (ഹ്രസ്വകാല നേട്ടമോ ₹1.25 ലക്ഷത്തിന് മുകളിലുള്ള ദീർഘകാല നേട്ടമോ ഉണ്ടെങ്കിൽ സാധാരണ ITR-2)",
    "Got a broker statement?": "ബ്രോക്കർ സ്റ്റേറ്റ്മെന്റ് ഉണ്ടോ?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "പാരമ്പര്യമായോ സമ്മാനമായോ ലഭിച്ചത്.", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“ചാർജുകളും 2018-ലെ വിലയും” എന്നതിൽ 31 ജനുവരി 2018-ലെ ഏറ്റവും ഉയർന്ന വില ചേർക്കുക; നിങ്ങളുടെ ചെലവ് കൂടിയേക്കാം, അത് നേട്ടം കുറയ്ക്കും.",
    "Other gains you entered": "നിങ്ങൾ നൽകിയ മറ്റ് നേട്ടങ്ങൾ", "Losses set off": "തട്ടിക്കിഴിച്ച നഷ്ടങ്ങൾ",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "ഹ്രസ്വകാല നഷ്ടം ഏത് നേട്ടത്തിൽ നിന്നും, ദീർഘകാല നഷ്ടം ദീർഘകാല നേട്ടത്തിൽ നിന്ന് മാത്രം. മുന്നോട്ട് കൊണ്ടുവന്ന നഷ്ടങ്ങൾക്കും ഇതേ നിയമം.",
    "Tax-free long-term gains on listed shares and equity funds": "ലിസ്റ്റഡ് ഓഹരികളിലും ഇക്വിറ്റി ഫണ്ടുകളിലും നികുതിയില്ലാത്ത ദീർഘകാല നേട്ടം",
    "Tax on your income and these gains": "നിങ്ങളുടെ വരുമാനത്തിനും ഈ നേട്ടങ്ങൾക്കുമുള്ള നികുതി",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "സ്ലാബുകൾ, പ്രത്യേക നിരക്കുകൾ, റിബേറ്റ്, സർചാർജ്, സെസ്, സ്ലാബ് കാൽക്കുലേറ്ററിലെ അതേ സംവിധാനം ഉപയോഗിച്ച് കണക്കാക്കിയത്",
    "Less tax without them": "കുറയ്ക്കുക: ഇവയില്ലാതെയുള്ള നികുതി", "Your other income, and any other gains you entered": "നിങ്ങളുടെ മറ്റ് വരുമാനവും നിങ്ങൾ നൽകിയ മറ്റ് നേട്ടങ്ങളും",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (സെക്യൂരിറ്റീസ് ട്രാൻസാക്ഷൻ ടാക്സ്) നേട്ടത്തിൽ നിന്ന് കുറയ്ക്കില്ല. ഹ്രസ്വകാല നേട്ടത്തിന് വിൽപ്പനയിൽ STT വേണം; ലിസ്റ്റഡ് ഓഹരികളിലെ ദീർഘകാല നേട്ടത്തിന് വാങ്ങുമ്പോഴും വേണം, സർക്കാർ വിജ്ഞാപനം ചെയ്ത ഒഴിവാക്കലുകളോടെ. നിരക്കുകൾ 23 ജൂലൈ 2024 മുതലുള്ള വിൽപ്പനയ്ക്കാണ്.",
    "Bought": "വാങ്ങിയത്", "Sold": "വിറ്റത്",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "വിൽപ്പന $1"),
    (r"^Trade (\d+)$", "ഇടപാട് $1"),
    (r"^Table: (.+) \(scrollable\)$", "പട്ടിക: $1 (സ്ക്രോൾ ചെയ്യാം)"),
    (r"^1 month$", "1 മാസം"),
    (r"^(\d+) months?$", "$1 മാസം"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1, $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1, $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "വിൽപ്പന $1 ഇതുവരെ കണക്കാക്കിയിട്ടില്ല: $2 ചേർക്കുക."),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "വിൽപ്പന $1: വിറ്റ തീയതി വാങ്ങിയ തീയതിക്ക് മുമ്പാണ്. രണ്ട് തീയതികളും പരിശോധിക്കുക."),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "വിൽപ്പന $1, ഇന്നത്തെ മൂലധന നേട്ട നിരക്കുകൾ തുടങ്ങിയ 23 ജൂലൈ 2024-ന് മുമ്പാണ്. ആ തീയതിയിലോ അതിന് ശേഷമോ ഉള്ള വിൽപ്പനകൾക്കാണ് ഈ കാൽക്കുലേറ്റർ."),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "നിങ്ങളുടെ വിൽപ്പനകൾ വ്യത്യസ്ത നികുതി വർഷങ്ങളിലാണ് ($1). ഓരോ വർഷത്തിനും സ്വന്തം ₹1.25 ലക്ഷം ഇളവും സ്ലാബുകളുമുണ്ട്, അതിനാൽ ഒരു സമയം ഒരു വർഷത്തെ വിൽപ്പനകൾ നൽകുക."),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "ഈ വിൽപ്പനകൾക്കുള്ള നികുതി: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> നഷ്ടം, അതിനാൽ നികുതിയില്ല"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "ഇത് നിങ്ങൾ നേടിയ $2-ന്റെ $1 ആണ്."),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "അവസാന തീയതിക്കകം റിട്ടേൺ ഫയൽ ചെയ്താൽ $1 നഷ്ടം 8 വർഷം മുന്നോട്ട് കൊണ്ടുപോകാം."),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "ഈ വിൽപ്പന നികുതി വർഷം $1-ന് ശേഷമാണ്; കണക്കുകൾ $2-ലെ സ്ലാബുകൾ ഉപയോഗിക്കുന്നു."),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>വിൽപ്പന $1, 1 ഫെബ്രുവരി 2018-ന് മുമ്പ് വാങ്ങിയതാണ്.</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "വിൽപ്പന $1, 1 ഫെബ്രുവരി 2018-ന് മുമ്പ് വാങ്ങിയതാണ്."),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>വിൽപ്പന $1:</b> $2"),
    (r"^Sale (\d+):$", "വിൽപ്പന $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 ജനുവരി 2018-ലെ മൂല്യം കാരണം ചെലവ് $1-ൽ നിന്ന് $2 ആയി ഉയർത്തി."),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>വിൽപ്പന $1 ദീർഘകാലമാകാൻ $2 ദിവസം കുറവാണ്.</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "വിൽപ്പന $1 ദീർഘകാലമാകാൻ $2 ദിവസം കുറവാണ്."),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1-നോ അതിന് ശേഷമോ വിറ്റിരുന്നെങ്കിൽ നേട്ടത്തിന് 20%-ന് പകരം 12.5% നികുതി ആകുമായിരുന്നു."),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; ചെലവ് $2. കൈവശം വച്ചത് $3: $4."),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 വിൽപ്പന$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 ചാർജുകൾ = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", $1 ചാർജുകൾ കുറച്ച്"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 ജനുവരി 2018-ന് $1 ആയി ഉയർത്തി"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "ദീർഘകാലം $1, ഹ്രസ്വകാലം $2. ഇവ ഒരേ പരിധികളിലേക്കാണ് കണക്കാക്കുന്നത്."),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "വർഷത്തെ ആദ്യ $1 (ആദായനികുതി നിയമം, 2025-ലെ സെക്ഷൻ 198; മുമ്പ് 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1-ലെ എന്റെ ഓഹരി വിൽപ്പനയുടെ നികുതി: $3 നേട്ടത്തിന് $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "ലിസ്റ്റഡ് ആയി കണക്കാക്കി",
    "Regime and residence":
        "രീതിയും താമസവും",
    "New, resident":
        "പുതിയത്, റസിഡന്റ്",
    "Inherited, a gift?":
        "പാരമ്പര്യമായി കിട്ടിയതോ സമ്മാനമോ?",
})
