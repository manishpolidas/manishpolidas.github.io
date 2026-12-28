"""Gujarati page gu/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.gu.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>વારસો કે ભેટ.</b> તમારી કિંમત એ છે જે પાછલા માલિકે ચૂકવી હતી, અને તેમણે રાખ્યાનો સમય તમારો ગણાય છે "
           "(આવકવેરા અધિનિયમ, 2025, કલમ 73(1), કોષ્ટક ક્રમ 1; કલમો 2(101)(c) અને 90(9)-(10); જૂની કલમો 49(1) અને 2(42A)). "
           "31 જાન્યુઆરી 2018નો નિયમ પાછલા માલિકની ખરીદીની તારીખ પરથી લાગુ પડે છે.")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on hi/<slug>/ only advance-tax-calculator has a Hindi page, so the other two go up a level.
_NEXT_HI = ("<b>હવે શું કરવું:</b> <a href=\"../advance-tax-calculator/\">નફા પર એડવાન્સ ટેક્સ લાગી શકે</a> · "
            "<a hreflang=\"en-IN\" href=\"../../which-itr-form/\">કયું ITR ફૉર્મ? (ટૂંકા ગાળાનો નફો, કે ₹1.25 લાખથી ઉપરનો લાંબા ગાળાનો નફો હોય તો સામાન્ય રીતે ITR-2)</a> · "
            "<a hreflang=\"en-IN\" href=\"../../capital-gains-statement-analyser/\">બ્રોકરનું સ્ટેટમેન્ટ છે?</a>")

PAGE = dict(
    name="શેર કેપિટલ ગેઇન (capital gains) કેલ્ક્યુલેટર",
    title=f"શેર કેપિટલ ગેઇન કેલ્ક્યુલેટર: STCG, LTCG, ₹1.25 લાખની છૂટ, ગુજરાતીમાં, {Y} | {C.SITE_NAME}",
    desc="વેચેલા શેર નાખો: દરેક વેચાણ પર નફો કે નુકસાન, ટૂંકા કે લાંબા ગાળાનો, ₹1.25 લાખની ટેક્સ-ફ્રી મર્યાદા, 2018નો કિંમતનો નિયમ "
         "અને તમારી બીજી આવક ઉપર લાગતો ટેક્સ.",
    blurb="વેચેલા શેર પર નફો કે નુકસાન, ટૂંકા કે લાંબા ગાળાનો, ₹1.25 લાખની છૂટ અને ટેક્સ.",
    h1="શેર કેપિટલ ગેઇન (capital gains) કેલ્ક્યુલેટર",
    lede="તમે વેચેલા શેર નાખો: ક્યારે ખરીદ્યા અને ક્યારે વેચ્યા, કેટલા, અને બંને ભાવ. તમને દરેક વેચાણ પર નફો કે નુકસાન મળશે, એ ટૂંકા ગાળાનો છે કે "
         "લાંબા ગાળાનો, તેનો કેટલો ભાગ ટેક્સ-ફ્રી છે, અને તમારી બીજી આવક ઉપર તેના પર કેટલો ટેક્સ લાગે છે.",
    small="ધારી લીધું છે કે શેર ભારતીય એક્સચેન્જ પર STT ભરીને વેચાયા, તમે તેને રોકાણકારની જેમ રાખો છો, ટ્રેડરની જેમ નહીં, અને તમારું બધું "
          "વેચાણ એક જ ટેક્સ વર્ષમાં છે. દર 23 જુલાઈ 2024થી થયેલા વેચાણ માટે છે. " + SHORT,
    secs=[("શેર પર ટેક્સ કેવી રીતે ગણાય છે", [
        "નફો: વેચાણની રકમ, બાદ વેચવાની બ્રોકરેજ અને બીજા ચાર્જ, બાદ શેરની કિંમત (ખરીદીના ચાર્જ સહિત). STT બાદ થતો નથી.",
        "કેટલા મહિના રાખ્યા: લિસ્ટેડ (listed) શેર 12 મહિનાથી વધુ રાખો તો લાંબા ગાળાના, અનલિસ્ટેડ (unlisted) 24 મહિનાથી વધુ. "
        "સમયગાળાના બરાબર છેલ્લા દિવસનું વેચાણ હજી ટૂંકા ગાળાનું છે.",
        "2018નો નિયમ: 1 ફેબ્રુઆરી 2018 પહેલાં ખરીદેલા લિસ્ટેડ શેરની કિંમત, તમે આપેલો ભાવ અને (31 જાન્યુઆરી 2018નો ભાવ અને વેચાણનો ભાવ, એમાંથી ઓછો) "
        "એ બેમાંથી જે વધુ હોય તે ગણાય છે.",
        "નુકસાનનું સરભર: ટૂંકા ગાળાનું નુકસાન કોઈ પણ નફામાંથી બાદ થાય છે, લાંબા ગાળાનું નુકસાન ફક્ત લાંબા ગાળાના નફામાંથી. બાકી નુકસાન 8 વર્ષ આગળ જાય છે, જો રિટર્ન સમયસર ભર્યું હોય.",
        "₹1.25 લાખની છૂટ: લિસ્ટેડ શેર અને ઇક્વિટી ફંડના લાંબા ગાળાના નફાના પહેલા ₹1,25,000 દર વર્ષે ટેક્સ-ફ્રી છે. આખા વર્ષનાં બધાં વેચાણ અને ફંડ માટે આ એક જ મર્યાદા છે.",
        "ટેક્સ: લિસ્ટેડ શેરનો ટૂંકા ગાળાનો નફો 20%, લાંબા ગાળાનો 12.5%. અનલિસ્ટેડ શેરનો ટૂંકા ગાળાનો નફો તમારી આવકમાં ઉમેરાઈને સ્લેબના દરે. "
        "પછી સરચાર્જ (surcharge), આ નફા પર 15% સુધી મર્યાદિત, અને 4% સેસ (cess)."]),
          ("ધ્યાન રાખો", [
        "₹1.25 લાખ, 2018નો નિયમ અને સરચાર્જની 15% મર્યાદા જૂની અને નવી, બંને વ્યવસ્થામાં સરખાં છે. નવી વ્યવસ્થામાં 87Aનું રિબેટ (rebate) "
        "આ નફાનો ટેક્સ ઘટાડતું નથી.",
        "નિવાસીની બીજી આવક બેઝિક મુક્તિ મર્યાદાથી ઓછી હોય, તો બાકીનો ભાગ પહેલાં નફામાંથી બાદ થાય છે.",
        "ડીમેટ ખાતાના શેર એ જ ક્રમમાં વેચાયા ગણાય છે જેમાં ખરીદ્યા હતા (પહેલાં આવ્યું, પહેલાં ગયું). ઘણા દિવસે ખરીદ્યા હોય તો દરેક ખેપની અલગ હરોળ નાખો.",
        "વારસામાં કે ભેટમાં મળેલા શેર: પાછલા માલિકની કિંમત અને તેમણે રાખ્યાનો સમય તમારો ગણાય છે.",
        "ઇન્ટ્રાડે અને F&Oના સોદા ધંધાની આવક છે, કેપિટલ ગેઇન નહીં. 2026-27થી કંપનીનું બાયબેક (buyback) પણ કેપિટલ ગેઇન છે: એને બાયબેકના ભાવે વેચાણ તરીકે નાખો."])])

W = {
    "Jan": "જાન્યુઆરી", "Feb": "ફેબ્રુઆરી", "Mar": "માર્ચ", "Apr": "એપ્રિલ", "Jun": "જૂન", "Jul": "જુલાઈ", "Aug": "ઑગસ્ટ",
    "Sep": "સપ્ટેમ્બર", "Oct": "ઑક્ટોબર", "Nov": "નવેમ્બર", "Dec": "ડિસેમ્બર",
    "the purchase date": "ખરીદીની તારીખ", "the sale date": "વેચાણની તારીખ", "the quantity": "સંખ્યા",
    "the buy price": "ખરીદીનો ભાવ", "the sell price": "વેચાણનો ભાવ",
    "long-term, 12.5% over ₹1.25 lakh": "લાંબા ગાળાનો, ₹1.25 લાખથી ઉપર 12.5%", "short-term, 20%": "ટૂંકા ગાળાનો, 20%",
    "long-term, 12.5%": "લાંબા ગાળાનો, 12.5%", "short-term, slab rate": "ટૂંકા ગાળાનો, સ્લેબ દર",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "તમને એ કેવી રીતે મળ્યા",
    "Did you buy the shares you sold, or inherit them?": "તમે વેચેલા શેર ખરીદ્યા હતા, કે વારસામાં મળ્યા?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>ખરીદ્યા</b>: તમારી પોતાની ખરીદીની તારીખ અને ભાવ નાખો. <b>વારસામાં, કે ભેટ કે વસિયતથી મળ્યા</b>: "
        "પાછલા માલિકની ખરીદીની તારીખ અને કિંમત નાખો, કારણ કે તેમનો રાખ્યાનો સમય અને કિંમત તમારાં ગણાય છે.",
    "Bought them": "ખરીદ્યા", "Inherited, or got by gift or will": "વારસામાં, કે ભેટ કે વસિયતથી મળ્યા",
    "Your sales": "તમારાં વેચાણ", "Sale": "વેચાણ",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "તમે વેચેલી દરેક ખરીદી માટે એક હરોળ. જુદા જુદા દિવસે ખરીદેલા શેર વેચ્યા? દરેક દિવસ માટે હરોળ ઉમેરો.",
    "Share name": "શેરનું નામ", "Optional, to tell the sales apart": "વૈકલ્પિક, વેચાણ અલગ ઓળખવા",
    "Kind of share": "શેરનો પ્રકાર", "Listed share, bought and sold on an exchange": "લિસ્ટેડ શેર, એક્સચેન્જ પર ખરીદેલો અને વેચેલો",
    "Listed share, STT not paid when you bought it": "લિસ્ટેડ શેર, ખરીદતી વખતે STT ભર્યો ન હતો", "Unlisted share": "અનલિસ્ટેડ શેર",
    "Bought on": "ખરીદ્યાની તારીખ", "Sold on": "વેચ્યાની તારીખ", "Quantity": "સંખ્યા", "Number of shares sold": "વેચેલા શેરની સંખ્યા",
    "Buy price a share": "એક શેરનો ખરીદ ભાવ", "₹, without charges. 0 for bonus shares.": "₹, ચાર્જ વિના. બોનસ શેર માટે 0.",
    "Sell price a share": "એક શેરનો વેચાણ ભાવ", "₹, without charges": "₹, ચાર્જ વિના",
    "Charges and the 2018 price": "ચાર્જ અને 2018નો ભાવ",
    "Charges when buying": "ખરીદતી વખતના ચાર્જ", "Brokerage, stamp duty, GST on them. Leave out STT.": "બ્રોકરેજ, સ્ટેમ્પ ડ્યૂટી, તેના પર GST. STT ન ગણો.",
    "Charges when selling": "વેચતી વખતના ચાર્જ", "Brokerage, DP charges, GST on them. Leave out STT.": "બ્રોકરેજ, DP ચાર્જ, તેના પર GST. STT ન ગણો.",
    "Price on 31 January 2018 a share": "31 જાન્યુઆરી 2018ના રોજ એક શેરનો ભાવ",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "ફક્ત 1 ફેબ્રુઆરી 2018 પહેલાં ખરીદેલા લિસ્ટેડ શેર માટે: એ દિવસનો સૌથી ઊંચો ભાવ",
    "Add another sale": "બીજું વેચાણ ઉમેરો",
    "Your income": "તમારી આવક", "Your other taxable income this year": "આ વર્ષની તમારી બીજી કરપાત્ર આવક",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "પગાર, વ્યાજ, ભાડું વગેરે, કપાત પછી, આ નફા વિના. ન હોય તો 0.",
    "Tax regime": "ટેક્સ વ્યવસ્થા",     "Where you live for tax": "ટેક્સ માટે તમે ક્યાંના નિવાસી છો",
    "The rest of your year": "તમારા વર્ષનું બાકીનું",
    "Other long-term gains on listed shares and equity funds this year": "આ વર્ષે લિસ્ટેડ શેર અને ઇક્વિટી ફંડ પર બીજો લાંબા ગાળાનો નફો",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "બીજે વેચેલા. ₹1.25 લાખની ટેક્સ-ફ્રી મર્યાદા એ બધા વચ્ચે વહેંચાય છે.",
    "Other short-term gains on listed shares and equity funds this year": "આ વર્ષે લિસ્ટેડ શેર અને ઇક્વિટી ફંડ પર બીજો ટૂંકા ગાળાનો નફો",
    "Taxed at 20%": "20% ટેક્સ",
    "Long-term capital losses brought forward": "આગળ લાવેલું લાંબા ગાળાનું કેપિટલ નુકસાન",
    "From returns for the last 8 years, filed on time": "છેલ્લાં 8 વર્ષનાં, સમયસર ભરેલાં રિટર્નમાંથી",
    "Short-term capital losses brought forward": "આગળ લાવેલું ટૂંકા ગાળાનું કેપિટલ નુકસાન",
    "Can meet any capital gain": "કોઈ પણ કેપિટલ ગેઇન સામે સરભર થઈ શકે",
    "Previous owner’s purchase date": "પાછલા માલિકની ખરીદીની તારીખ", "Previous owner’s cost a share": "પાછલા માલિકની એક શેરની કિંમત",
    "Previous owner’s charges when buying": "પાછલા માલિકના ખરીદીના ચાર્જ",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "નફો અને ટેક્સ જોવા વેચાણ ઉમેરો.",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "વેચાણ ઉમેરો: ખરીદ્યા અને વેચ્યાની તારીખો, સંખ્યા અને બંને ભાવ.",
    "No tax": "કોઈ ટેક્સ નહીં", "<em>No tax</em> on these sales": "આ વેચાણ પર <em>કોઈ ટેક્સ નહીં</em>",
    "Losses cancel the gains.": "નુકસાન નફાને સરભર કરી દે છે.",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "નફો લિસ્ટેડ શેર અને ઇક્વિટી ફંડનો લાંબા ગાળાનો નફો છે, વર્ષના ટેક્સ-ફ્રી ₹1.25 લાખની અંદર.",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "તમારી બીજી આવક એટલી ઓછી છે કે ન વપરાયેલી બેઝિક મુક્તિ કે રિબેટ ટેક્સ આવરી લે છે.",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "લિસ્ટેડ શેર અને ઇક્વિટી ફંડ પરનો તમારો લાંબા ગાળાનો નફો ₹1.25 લાખની ફ્રી મર્યાદાની અંદર છે.",
    "Held": "રાખ્યા", "Taxed as": "ટેક્સ આ રીતે", "Cost": "કિંમત", "Sale value less charges": "વેચાણ રકમ બાદ ચાર્જ", "Gain or loss": "નફો કે નુકસાન",
    "Short-term, listed shares (20%)": "ટૂંકા ગાળાનો, લિસ્ટેડ શેર (20%)", "Short-term, unlisted shares (your slab rate)": "ટૂંકા ગાળાનો, અનલિસ્ટેડ શેર (તમારો સ્લેબ દર)",
    "Long-term, listed shares": "લાંબા ગાળાનો, લિસ્ટેડ શેર", "Long-term, unlisted shares (12.5%)": "લાંબા ગાળાનો, અનલિસ્ટેડ શેર (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "લાંબા ગાળાનો, ₹1.25 લાખથી ઉપર 12.5%", "Short-term, 20%": "ટૂંકા ગાળાનો, 20%",
    "Long-term, 12.5%": "લાંબા ગાળાનો, 12.5%", "Short-term, slab rate": "ટૂંકા ગાળાનો, સ્લેબ દર",
    "Of which tax-free, up to ₹1.25 lakh a year": "એમાંથી ટેક્સ-ફ્રી, વર્ષે ₹1.25 લાખ સુધી",
    "Your tax with these gains": "આ નફા સાથે તમારો ટેક્સ", "Your tax without them": "એના વિના તમારો ટેક્સ", "Extra tax": "વધારાનો ટેક્સ",
    "Next steps:": "હવે શું કરવું:", "Gains can mean advance tax": "નફા પર એડવાન્સ ટેક્સ લાગી શકે",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "કયું ITR ફૉર્મ? (ટૂંકા ગાળાનો નફો, કે ₹1.25 લાખથી ઉપરનો લાંબા ગાળાનો નફો હોય તો સામાન્ય રીતે ITR-2)",
    "Got a broker statement?": "બ્રોકરનું સ્ટેટમેન્ટ છે?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "વારસો કે ભેટ.", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“ચાર્જ અને 2018નો ભાવ” હેઠળ 31 જાન્યુઆરી 2018નો સૌથી ઊંચો ભાવ નાખો તો તમારી કિંમત વધી શકે, જેનાથી નફો ઘટે.",
    "Other gains you entered": "તમે નાખેલો બીજો નફો", "Losses set off": "સરભર કરેલું નુકસાન",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "ટૂંકા ગાળાનું નુકસાન કોઈ પણ નફા સામે, લાંબા ગાળાનું નુકસાન ફક્ત લાંબા ગાળાના નફા સામે સરભર થાય છે. આગળ લાવેલું નુકસાન પણ એ જ રીતે.",
    "Tax-free long-term gains on listed shares and equity funds": "લિસ્ટેડ શેર અને ઇક્વિટી ફંડનો ટેક્સ-ફ્રી લાંબા ગાળાનો નફો",
    "Tax on your income and these gains": "તમારી આવક અને આ નફા પર ટેક્સ",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "સ્લેબ, ખાસ દર, રિબેટ, સરચાર્જ અને સેસ, સ્લેબ કેલ્ક્યુલેટર જેવી જ રીતે ગણેલા",
    "Less tax without them": "બાદ: એના વિનાનો ટેક્સ", "Your other income, and any other gains you entered": "તમારી બીજી આવક, અને તમે નાખેલો બીજો કોઈ નફો",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (સિક્યોરિટીઝ લેવડદેવડ ટેક્સ) નફામાંથી બાદ થતો નથી. ટૂંકા ગાળાના નફા માટે વેચાણ પર STT જોઈએ; લિસ્ટેડ શેરના લાંબા ગાળાના નફા માટે ખરીદી પર પણ, "
        "સરકારે જાહેર કરેલા અપવાદો સાથે. દર 23 જુલાઈ 2024થી થયેલા વેચાણ માટે છે.",
    "Bought": "ખરીદ્યા", "Sold": "વેચ્યા",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "વેચાણ $1"),
    (r"^Trade (\d+)$", "સોદો $1"),
    (r"^Table: (.+) \(scrollable\)$", "કોષ્ટક: $1 (સ્ક્રોલ કરો)"),
    (r"^1 month$", "1 મહિનો"),
    (r"^(\d+) months?$", "$1 મહિના"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 અને $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 અને $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "વેચાણ $1 હજી ગણ્યું નથી: $2 નાખો."),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "વેચાણ $1: વેચાણની તારીખ ખરીદીની તારીખ પહેલાંની છે. બંને તારીખો ચકાસો."),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "વેચાણ $1 23 જુલાઈ 2024 પહેલાંનું છે, જ્યારે આજના કેપિટલ ગેઇનના દર શરૂ થયા. આ કેલ્ક્યુલેટર એ તારીખે કે પછીના વેચાણ માટે છે."),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "તમારાં વેચાણ જુદાં જુદાં ટેક્સ વર્ષમાં છે ($1). દરેક વર્ષની પોતાની ₹1.25 લાખની છૂટ અને સ્લેબ છે, એટલે એક વખતે એક વર્ષનું વેચાણ નાખો."),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "આ વેચાણ પર ટેક્સ: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em>નું નુકસાન, એટલે કોઈ ટેક્સ નહીં"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "એ તમારા $2ના નફાના $1 છે."),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1નું નુકસાન 8 વર્ષ આગળ જાય છે, જો તમે છેલ્લી તારીખ સુધીમાં રિટર્ન ભરો."),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "આ વેચાણ ટેક્સ વર્ષ $1 પછીનું છે; આંકડા $2ના સ્લેબ પરથી છે."),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>વેચાણ $1 1 ફેબ્રુઆરી 2018 પહેલાં ખરીદેલું હતું.</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "વેચાણ $1 1 ફેબ્રુઆરી 2018 પહેલાં ખરીદેલું હતું."),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>વેચાણ $1:</b> $2"),
    (r"^Sale (\d+):$", "વેચાણ $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 જાન્યુઆરી 2018ના મૂલ્યને કારણે કિંમત $1થી વધીને $2 થઈ છે."),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>વેચાણ $1 લાંબા ગાળાનું થવામાં $2 દિવસ ખૂટે છે.</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "વેચાણ $1 લાંબા ગાળાનું થવામાં $2 દિવસ ખૂટે છે."),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 કે પછી વેચ્યું હોત, તો નફા પર 20%ને બદલે 12.5% ટેક્સ લાગત."),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; કિંમત $2. $3 રાખ્યા: $4."),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 વેચાણ$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 ચાર્જ = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", બાદ $1 ચાર્જ"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 જાન્યુઆરી 2018 માટે વધીને $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "લાંબા ગાળાનો $1, ટૂંકા ગાળાનો $2. એ એ જ મર્યાદામાં ગણાય છે."),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "વર્ષના પહેલા $1 (આવકવેરા અધિનિયમ, 2025ની કલમ 198; પહેલાં 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1માં મારા શેર વેચાણ પર ટેક્સ: $3ના નફા પર $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "લિસ્ટેડ ગણેલું",
    "Regime and residence":
        "વ્યવસ્થા અને નિવાસ",
    "New, resident":
        "નવી, નિવાસી",
    "Inherited, a gift?":
        "વારસામાં મળ્યું, કે ભેટ?",
})
