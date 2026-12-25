"""Malayalam page ml/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.ml.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യം"   # stamp duty value

PAGE = dict(
    name="വസ്തു വാങ്ങുമ്പോഴുള്ള TDS",
    title=f"വസ്തു വാങ്ങുമ്പോഴുള്ള TDS കാൽക്കുലേറ്റർ (വാങ്ങുന്നയാൾക്ക്), മലയാളത്തിൽ | {C.SITE_NAME}",
    desc="റസിഡന്റിൽ നിന്ന് വീട്, ഫ്ലാറ്റ് അല്ലെങ്കിൽ പ്ലോട്ട് വാങ്ങുകയാണോ? ഓരോ ഗഡുവിനും 1% TDS, ഓരോ വാങ്ങുന്നയാളുടെയും വിഹിതം, വിൽക്കുന്നയാൾക്ക് ലഭിക്കുന്ന തുക, Form 141-ന്റെ അവസാന തീയതി എന്നിവ കാണുക.",
    blurb="റസിഡന്റിൽ നിന്ന് വസ്തു വാങ്ങുകയാണോ? ഓരോ ഗഡുവിനും 1% TDS, ഓരോ വാങ്ങുന്നയാളുടെയും വിഹിതം, വിൽക്കുന്നയാൾക്ക് ലഭിക്കുന്ന തുക, Form 141-ന്റെ അവസാന തീയതികൾ.",
    h1="വസ്തു വാങ്ങുമ്പോഴുള്ള TDS കാൽക്കുലേറ്റർ: വാങ്ങുന്നയാൾക്കുള്ള 1% TDS",
    lede=f"ഒരു റസിഡന്റിൽ നിന്ന് വീട്, ഫ്ലാറ്റ് അല്ലെങ്കിൽ പ്ലോട്ട് വാങ്ങുകയും വിലയോ {_SDV}-മോ ₹50 ലക്ഷമോ അതിൽ കൂടുതലോ ആകുകയും ചെയ്താൽ, വിൽക്കുന്നയാൾക്ക് " "പണം നൽകുന്നതിന് മുമ്പ് രണ്ടിൽ കൂടുതലുള്ളതിന്റെ 1% നിങ്ങൾ പിടിക്കണം. വില, വാങ്ങുന്നവർ, വിൽക്കുന്നവർ, ഓരോ പേയ്മെന്റും നൽകി, TDS, " "വിൽക്കുന്നയാൾക്ക് ലഭിക്കുന്ന തുക, അടയ്ക്കേണ്ട അവസാന തീയതി എന്നിവ കാണുക.",
    small=f"നികുതി വർഷം {Y}, റസിഡന്റ് വിൽപ്പനക്കാരനിൽ നിന്ന് വീട്, ഫ്ലാറ്റ് അല്ലെങ്കിൽ കാർഷികേതര ഭൂമി വാങ്ങൽ. വൈകി പിടിക്കുന്നതിനോ അടയ്ക്കുന്നതിനോ ഉള്ള പലിശയും ഫീസും ഇവിടെ " "കണക്കാക്കുന്നില്ല. " + SHORT,
    secs=[("കണക്ക് എങ്ങനെ", [
        f"<b>വിലയും {_SDV}-വും പരിശോധിക്കുക.</b> വിലയോ {_SDV}-മോ ₹50 ലക്ഷമോ അതിൽ കൂടുതലോ ആണെങ്കിൽ TDS ബാധകം; അത് രണ്ടിൽ കൂടുതലുള്ളതിന്റെ " "1% ആണ്, മുഴുവൻ തുകയിലും, ₹50 ലക്ഷത്തിന് മുകളിലുള്ള ഭാഗത്ത് മാത്രമല്ല. ആദായനികുതി നിയമം, 2025-ലെ സെക്ഷൻ 393(1), പട്ടിക " "(Table) item 3(i) (പഴയ സെക്ഷൻ 194IA), അതിന്റെ Note 3; Finance Act, 2026-ലെ സെക്ഷൻ 84(a) ഈ Note 1 ഏപ്രിൽ 2026 മുതൽ item " "3(i)-ന് ബാധകമാക്കുന്നു. ഗ്രാമീണ മേഖലയിലെ കാർഷിക ഭൂമിക്ക് ബാധകമല്ല; വിൽക്കുന്നയാൾ നോൺ-റസിഡന്റ് ആണെങ്കിലും ഇല്ല.",
        f"<b>ഓരോ പേയ്മെന്റിനും നിരക്ക് ബാധകമാക്കുക.</b> ഓരോ ഗഡുവിന്റെയും 1%, ടോക്കണും അഡ്വാൻസും ഉൾപ്പെടെ. {_SDV} കൂടുതലുള്ളിടത്ത്, ഓരോ പേയ്മെന്റിന്റെയും TDS " f"അതനുസരിച്ച് കൂടും: {_SDV}-ൽ ആ പേയ്മെന്റിന്റെ വിഹിതം. ഒരു വിൽക്കുന്നയാൾക്ക് PAN ഇല്ലെങ്കിലോ പ്രവർത്തനരഹിതമാണെങ്കിലോ (inoperative), ആ വിൽക്കുന്നയാളുടെ " "വിഹിതത്തിന് 20% (സെക്ഷൻ 397).",
        "<b>വിഭജിക്കുക.</b> ഓരോ വാങ്ങുന്നയാളും സ്വന്തം വിഹിതത്തിൽ TDS പിടിക്കുന്നു; ഓരോ വിൽക്കുന്നയാളുടെയും വിഹിതത്തിൽ PAN വെവ്വേറെ പരിശോധിക്കും.",
        "<b>അടയ്ക്കുക.</b> പിടിച്ച മാസം അവസാനിച്ച് 30 ദിവസത്തിനുള്ളിൽ, ഇ-ഫയലിംഗ് പോർട്ടലിൽ Form 141 ചലാൻ-കം-സ്റ്റേറ്റ്മെന്റ് വഴി. TAN ആവശ്യമില്ല. വിൽക്കുന്നയാൾക്ക് TDS സർട്ടിഫിക്കറ്റ് TRACES പോർട്ടലിൽ നിന്ന് ഡൗൺലോഡ് ചെയ്യാം (Form 141 FAQs 11, 22)."]),
          ("ഉദാഹരണം", [
        "₹75 ലക്ഷം, ₹25 ലക്ഷത്തിന്റെ മൂന്ന് ഗഡുക്കളായി. വില ₹50 ലക്ഷത്തിന് മുകളിലാണ്, അതിനാൽ ഓരോ ഗഡുവിനും 1%: ₹25,000 പിടിച്ച് വിൽക്കുന്നയാൾക്ക് ₹24,75,000 നൽകി, ആകെ ₹75,000 TDS. തുല്യ വിഹിതമുള്ള രണ്ട് വാങ്ങുന്നവരുണ്ടെങ്കിൽ ഓരോ ഗഡുവിൽ നിന്നും ഓരോരുത്തരും ₹12,500 പിടിക്കും."]),
          ("പ്രത്യേക സാഹചര്യങ്ങൾ", [
        f"<b>വില ₹49 ലക്ഷം, {_SDV} ₹52 ലക്ഷം.</b> {_SDV} ₹50 ലക്ഷമോ അതിൽ കൂടുതലോ ആണ്, അതിനാൽ TDS ബാധകം: ₹52 ലക്ഷത്തിന്റെ 1%, ₹52,000, " "₹49 ലക്ഷത്തിൽ നിന്ന് ₹52,000 കുറച്ചാണ് വിൽക്കുന്നയാൾക്ക് നൽകുന്നതെങ്കിലും.",
        f"<b>വില ₹60 ലക്ഷം, {_SDV} ₹55 ലക്ഷം.</b> വിലയാണ് കൂടുതൽ, അതിനാൽ TDS ₹60 ലക്ഷത്തിന്റെ 1%, ₹60,000.",
        "<b>ഓരോ വാങ്ങുന്നയാളുടെയും വിഹിതം ₹50 ലക്ഷത്തിൽ താഴെ, പക്ഷേ ആകെ അതിൽ കൂടുതൽ.</b> എല്ലാ വാങ്ങുന്നവരും എല്ലാ വിൽക്കുന്നവർക്കും ചേർന്ന് നൽകുന്ന ആകെ തുകയിലാണ് പരിധി നോക്കുന്നത് (Note 1), അതിനാൽ ഓരോ വാങ്ങുന്നയാളും സ്വന്തം വിഹിതത്തിൽ TDS പിടിക്കും.",
        "<b>നോൺ-റസിഡന്റ് (NRI) വിൽക്കുന്നയാൾ.</b> വേറെ നിയമം, മൂലധന നേട്ട നിരക്കിൽ: <a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI വസ്തു TDS കാൽക്കുലേറ്റർ</a> (ഇംഗ്ലീഷിൽ) കാണുക.",
        "<b>ഗ്രാമീണ മേഖലയിലെ കാർഷിക ഭൂമിക്ക്</b> ഈ TDS ബാധകമല്ല.",
        "വൈകി പിടിക്കുന്നതിനോ അടയ്ക്കുന്നതിനോ ഉള്ള പലിശയും ലേറ്റ് ഫീസും ഇവിടെ കണക്കാക്കുന്നില്ല; പഴയ നിരക്കുകൾ മാസം 1%, 1.5% ആയിരുന്നു, നിലവിലെ നിയമങ്ങൾ പരിശോധിക്കുക."]),
          ("ചോദ്യങ്ങൾ", [
        "<b>TAN വേണോ?</b> വേണ്ട. വ്യക്തികൾ ഇ-ഫയലിംഗ് പോർട്ടലിൽ Form 141 ചലാൻ-കം-സ്റ്റേറ്റ്മെന്റ് ഫയൽ ചെയ്യുന്നു.",
        "<b>TDS-ന്റെ ഭാരം ആർക്കാണ്?</b> വിൽക്കുന്നയാൾക്ക്. നിങ്ങൾ വിലയിൽ നിന്ന് TDS കുറച്ച് നൽകുന്നു, അയാൾ സ്വന്തം റിട്ടേണിൽ TDS ക്ലെയിം ചെയ്യുന്നു.",
        f"<b>TDS {_SDV}-ലാണോ വിലയിലാണോ?</b> കൂടുതലുള്ളതിൽ (സെക്ഷൻ 393(1) Table item 3(i), Note 3). {_SDV} നൽകുക, " "ഈ കാൽക്കുലേറ്റർ കൂടുതലുള്ള തുക എടുക്കും."])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "ഓരോ പേയ്മെന്റിന്റെയും 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN ഇല്ലാത്ത വിൽക്കുന്നയാൾക്ക് 20%, ബാക്കിക്ക് 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "വസ്തു",
    "Price you pay, in all": "നിങ്ങൾ നൽകുന്ന ആകെ വില", "As in the agreement": "കരാറിലുള്ളതുപോലെ",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "രജിസ്ട്രേഷൻ രേഖകളിൽ നിന്നുള്ള സംസ്ഥാനത്തിന്റെ മൂല്യം. ഇത് വിലയേക്കാൾ കൂടുതലാണെങ്കിൽ TDS ഇതിലാണ്. ശൂന്യമെങ്കിൽ: വില തന്നെ",
    "What is it?": "ഇത് എന്താണ്?", "House, flat, shop or plot": "വീട്, ഫ്ലാറ്റ്, കട അല്ലെങ്കിൽ പ്ലോട്ട്",
    "Agricultural land in a rural area": "ഗ്രാമീണ മേഖലയിലെ കാർഷിക ഭൂമി",
    "Is the seller a resident?": "വിൽക്കുന്നയാൾ റസിഡന്റ് ആണോ?", "Resident in India": "ഇന്ത്യയിൽ റസിഡന്റ്", "Non-resident (NRI)": "നോൺ-റസിഡന്റ് (NRI)",
    "Sellers": "വിൽക്കുന്നവർ", "Seller": "വിൽക്കുന്നയാൾ", "Add a seller": "ഒരു വിൽക്കുന്നയാളെ ചേർക്കുക",
    "Share of the price (%)": "വിലയിലെ വിഹിതം (%)", "Blank: shared equally": "ശൂന്യമെങ്കിൽ: തുല്യമായി",
    "Valid PAN": "സാധുവായ PAN", "No PAN or inoperative": "PAN ഇല്ല അല്ലെങ്കിൽ പ്രവർത്തനരഹിതം",
    "Buyers (you and co-buyers)": "വാങ്ങുന്നവർ (നിങ്ങളും സഹ വാങ്ങുന്നവരും)", "Buyer": "വാങ്ങുന്നയാൾ", "Add a buyer": "ഒരു വാങ്ങുന്നയാളെ ചേർക്കുക",
    "Payments (instalments)": "പേയ്മെന്റുകൾ (ഗഡുക്കൾ)", "Payment": "പേയ്മെന്റ്", "Add a payment": "ഒരു പേയ്മെന്റ് ചേർക്കുക",
    "Date": "തീയതി", "Amount": "തുക",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "ടോക്കൺ, അഡ്വാൻസ്, ഓരോ ഗഡുവും. ശൂന്യമെങ്കിൽ: മുഴുവൻ വിലയും തീയതിയില്ലാതെ ഒറ്റത്തവണയായി നൽകുന്നു.",
    f"Property TDS, tax year {Y}": f"വസ്തു TDS, നികുതി വർഷം {Y}",
    "Enter the price to see the TDS.": "TDS കാണാൻ വില നൽകുക.",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "നിങ്ങൾ നൽകുന്ന വില നൽകുക.",
    "No TDS on agricultural land in a rural area": "ഗ്രാമീണ മേഖലയിലെ കാർഷിക ഭൂമിക്ക് TDS ഇല്ല",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "ഈ TDS വീടുകൾ, ഫ്ലാറ്റുകൾ, കടകൾ, മറ്റ് ഭൂമി എന്നിവയ്ക്കാണ്. നിയമത്തിലെ നിർവചനപ്രകാരം ഭൂമി ഗ്രാമീണ കാർഷിക ഭൂമിയാണോ എന്ന് പരിശോധിക്കുക.",
    "An NRI seller is a different rule": "NRI വിൽക്കുന്നയാൾക്ക് വേറെ നിയമമാണ്",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% അല്ല, മൂലധന നേട്ട നിരക്കിൽ പിടിക്കുക. NRI വസ്തു TDS കാൽക്കുലേറ്റർ കാണുക.",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS ഇല്ല: വിലയും {_SDV}-വും ₹50 ലക്ഷത്തിൽ താഴെയാണ്",
    "No TDS: the price is under ₹50 lakh": "TDS ഇല്ല: വില ₹50 ലക്ഷത്തിൽ താഴെയാണ്",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"വിലയോ {_SDV}-മോ ₹50 ലക്ഷമോ അതിൽ കൂടുതലോ ആണെങ്കിൽ TDS ബാധകം, രണ്ടിൽ കൂടുതലുള്ളതിന്റെ 1%.",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "ആദായനികുതി നിയമം, 2025-ലെ സെക്ഷൻ 393(1) Table item 3(i), അതിന്റെ Note 3 (പഴയ 194IA). വിവരം മാത്രം, ഉപദേശമല്ല.",
    "Information, not advice.": "വിവരം മാത്രം, ഉപദേശമല്ല.",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "ഓരോ വാങ്ങുന്നയാളുടെയും വിഹിതം ₹50 ലക്ഷത്തിൽ താഴെയാണ്, പക്ഷേ മുഴുവൻ വില അങ്ങനെയല്ല. എല്ലാ വാങ്ങുന്നവരും എല്ലാ വിൽക്കുന്നവർക്കും ചേർന്ന് നൽകുന്നതിലാണ് പരിധി നോക്കുന്നത് (Table item 3-ന്റെ Note 1), അതിനാൽ ഓരോ വാങ്ങുന്നയാളും പിടിക്കണം.",
    # the payments table
    "Paid to seller": "വിൽക്കുന്നയാൾക്ക് നൽകിയത്", "Form 141 due": "Form 141 അവസാന തീയതി", "Add the date": "തീയതി ചേർക്കുക",
    "Total": "ആകെ",
    # result rows and working
    "Price": "വില", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS ഇതിലാണ് കണക്കാക്കിയത്)",
    "TDS rate": "TDS നിരക്ക്", "1% (20% for a seller with no PAN)": "1% (PAN ഇല്ലാത്ത വിൽക്കുന്നയാൾക്ക് 20%)",
    "Total TDS": "ആകെ TDS", "Net paid to seller": "വിൽക്കുന്നയാൾക്ക് ലഭിക്കുന്ന അറ്റ തുക",
    "Test": "പരിശോധന",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"വിലയോ {_SDV}-മോ ₹50 ലക്ഷമോ അതിൽ കൂടുതലോ; TDS കൂടുതലുള്ളതിൽ, അതായത് {_SDV}-ൽ",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"വിലയോ {_SDV}-മോ ₹50 ലക്ഷമോ അതിൽ കൂടുതലോ; TDS കൂടുതലുള്ളതിൽ, അതായത് വിലയിൽ",
    "Rate": "നിരക്ക്", "1%, 20% where the seller gave no PAN (section 397)": "1%, വിൽക്കുന്നയാൾ PAN നൽകാത്തിടത്ത് 20% (സെക്ഷൻ 397)",
    "Section 393(1) item 3(i)": "സെക്ഷൻ 393(1) item 3(i)",
    "Each payment, each seller’s share": "ഓരോ പേയ്മെന്റിലും, ഓരോ വിൽക്കുന്നയാളുടെയും വിഹിതം",
    # what to do (hint)
    "What to do.": "ചെയ്യേണ്ടത്.",
    "Get each seller’s PAN before the first payment.": "ആദ്യ പേയ്മെന്റിന് മുമ്പ് ഓരോ വിൽക്കുന്നയാളുടെയും PAN വാങ്ങുക.",
    "Deduct from every payment, the token and advances too.": "ടോക്കണും അഡ്വാൻസും ഉൾപ്പെടെ ഓരോ പേയ്മെന്റിൽ നിന്നും പിടിക്കുക.",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "പിടിച്ച മാസം അവസാനിച്ച് 30 ദിവസത്തിനുള്ളിൽ ഇ-ഫയലിംഗ് പോർട്ടലിലെ Form 141 ചലാൻ-കം-സ്റ്റേറ്റ്മെന്റ് വഴി TDS അടയ്ക്കുക. TAN ആവശ്യമില്ല.",
    "Give the seller the certificate from the portal.": "പോർട്ടലിൽ നിന്നുള്ള സർട്ടിഫിക്കറ്റ് വിൽക്കുന്നയാൾക്ക് നൽകുക.",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>ചെയ്യേണ്ടത്.</b><ol><li>ആദ്യ പേയ്മെന്റിന് മുമ്പ് ഓരോ വിൽക്കുന്നയാളുടെയും PAN വാങ്ങുക.</li><li>ടോക്കണും അഡ്വാൻസും ഉൾപ്പെടെ ഓരോ പേയ്മെന്റിൽ നിന്നും പിടിക്കുക.</li><li>പിടിച്ച മാസം അവസാനിച്ച് 30 ദിവസത്തിനുള്ളിൽ ഇ-ഫയലിംഗ് പോർട്ടലിലെ Form 141 ചലാൻ-കം-സ്റ്റേറ്റ്മെന്റ് വഴി TDS അടയ്ക്കുക. TAN ആവശ്യമില്ല.</li><li>പോർട്ടലിൽ നിന്നുള്ള സർട്ടിഫിക്കറ്റ് വിൽക്കുന്നയാൾക്ക് നൽകുക.</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "വിഹിതങ്ങൾ 100% ആകുന്നില്ല: അവ 100%-ലേക്ക് ക്രമീകരിച്ചു.",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV}-ൽ കണക്കാക്കിയ TDS ഒരു പേയ്മെന്റിനേക്കാൾ കൂടുതലാണ്, അതിനാൽ അത് മുഴുവൻ പേയ്മെന്റായി കാണിക്കുന്നു: നിങ്ങൾ നൽകിയ {_SDV} പരിശോധിക്കുക.",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141-ന്റെ അവസാന തീയതികൾ കാണാൻ ഓരോ പേയ്മെന്റിന്റെയും തീയതി ചേർക്കുക.",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "വൈകി പിടിക്കുന്നതിനോ അടയ്ക്കുന്നതിനോ ഉള്ള പലിശയും ഫീസും ഇവിടെ കണക്കാക്കുന്നില്ല. വിവരം മാത്രം, ഉപദേശമല്ല.",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     "1% അല്ല, മൂലധന നേട്ട നിരക്കിൽ പിടിക്കുക. <a href=\"../nri-property-tds-calculator/\">NRI വസ്തു TDS കാൽക്കുലേറ്റർ</a> കാണുക."),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "വാങ്ങുന്നയാൾ $1 TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "വാങ്ങുന്നയാൾ $1 TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "വിൽക്കുന്നയാൾ $1-ന് ലഭിക്കുന്നത് ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "ആകെ TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"ആകെ $2 വരുന്ന $1 പേയ്മെന്റുകൾ: വിൽക്കുന്നയാൾക്ക് $3 ലഭിക്കും. $4, {_SDV}-ലേക്ക് ആനുപാതികമായി കൂട്ടിയത്."),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "ആകെ $2 വരുന്ന $1 പേയ്മെന്റുകൾ: വിൽക്കുന്നയാൾക്ക് $3 ലഭിക്കും. $4."),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, വിലയേക്കാൾ കൂടുതലാണ്, അതിനാൽ TDS {_SDV}-ന്റെ 1% ആണ്: ഓരോ പേയ്മെന്റിലും $2-ൽ അതിന്റെ വിഹിതം. വിൽക്കുന്നയാൾക്ക് ഇപ്പോഴും വിലയിൽ നിന്ന് ഈ TDS കുറച്ച തുക ലഭിക്കും."),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "പേയ്മെന്റുകളുടെ ആകെത്തുക $1 ആണ്, വിലയായ $2 അല്ല: പരിശോധിക്കുക."),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"വസ്തു TDS: $2 വിലയിൽ ({_SDV} $3) $1. വിൽക്കുന്നയാൾക്ക് $4 ലഭിക്കും."),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "വസ്തു TDS: $2 വിലയിൽ $1. വിൽക്കുന്നയാൾക്ക് $3 ലഭിക്കും."),
]
