"""Hindi page hi/epf-withdrawal-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/epf_withdrawal.py (the form), static/t/epf-withdrawal.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM, EM2, LNK, RATE

Y = C.TAX_YEAR

PAGE = dict(
    name="EPF निकासी कर कैलकुलेटर",
    title=f"EPF निकासी पर कर कैलकुलेटर: TDS और कर, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="PF निकालने पर कर लगेगा या नहीं, EPFO कितना TDS काटेगा, उससे कैसे बचें और कर योग्य हिस्से पर कितना अतिरिक्त कर बनेगा, यह देखें।",
    blurb="क्या आपकी PF निकासी कर-मुक्त है? पाँच साल का नियम, कटने वाला TDS, उससे बचने के तरीक़े और कर योग्य हिस्से पर कर।",
    h1="EPF निकासी कर कैलकुलेटर",
    lede="अपनी नौकरी के साल और जितना पैसा निकाल रहे हैं वह डालें। आप देखेंगे कि निकासी कर-मुक्त है या नहीं, कितना TDS कटेगा और क्या उससे बच "
         "सकते हैं, और अतिरिक्त कर का मोटा अंदाज़ा।",
    small="₹50,000 या उससे ज़्यादा की निकासी पर 10% TDS (PAN न हो तो 20%; आयकर अधिनियम, 2025 की धारा 392(7)), जैसा TDS दर खोजक में है। "
          "कर योग्य हिस्से का बँटवारा आम तौर पर लागू तरीक़े से है; किसी CA से पूछ लें। कर साल भर का मोटा अंदाज़ा है, पिछले सालों की दोबारा गणना नहीं। " + SHORT,
    secs=[("यह कैसे निकाला जाता है", [
        "लगातार पाँच साल की नौकरी: अगर आपकी नौकरी कुल पाँच साल या ज़्यादा है, उन पिछली नौकरियों समेत जिनका PF इस खाते में ट्रांसफ़र हुआ, तो पूरी "
        "निकासी दोनों व्यवस्थाओं में कर-मुक्त है और कोई TDS नहीं कटता।",
        "आपके बस से बाहर की वजह: अगर नौकरी बीमारी, नियोक्ता का कारोबार बंद होने या किसी और ऐसी वजह से छूटी जो आपके बस में नहीं थी, तो पाँच साल से "
        "पहले भी निकासी कर-मुक्त रहती है।",
        "वरना कर योग्य हिस्से: आम तौर पर ऐसे माना जाता है: नियोक्ता का हिस्सा और उसका ब्याज वेतन की तरह कर योग्य; आपका अपना हिस्सा सिर्फ़ उतना "
        "जितने पर आपने 80C लिया; आपके हिस्से का ब्याज अन्य आय की तरह। यह बँटवारा यहाँ पक्का नहीं है: किसी CA से पूछें।",
        "TDS: पूरी रक़म ₹50,000 या ज़्यादा हो तो EPFO पूरी रक़म पर 10% TDS काटता है (धारा 392(7)), और PAN रिकॉर्ड में न हो तो 20%। साल का आपका कर "
        "शून्य हो तो Form 121 (पहले 15G या 15H) देकर इसे रोका जा सकता है।"]),
          ("क्या जाँचें", [
        "PF को नए नियोक्ता के खाते में ले जाना ट्रांसफ़र है, निकासी नहीं: न कर, न TDS।",
        "कटा हुआ TDS आपके AIS और Form 26AS में दिखता है। इसे रिटर्न में माँगें: यह आपके कर में गिना जाता है या रिफ़ंड बनकर लौटता है।",
        "क्या आप Form 121 दे सकते हैं? Form 121 जाँचने वाला कैलकुलेटर देखें।",
        "नौकरी छोड़ रहे हैं? बाक़ी बकाये फ़ुल एंड फ़ाइनल सेटलमेंट कैलकुलेटर से निकालें, या PF रखे रहें तो वह कितना बढ़ेगा, EPF कैलकुलेटर से देखें।",
        "पाँच साल से पहले, सख़्ती से देखें तो कर हर पिछले साल के हिसाब से ऐसे निकाला जा सकता है मानो फ़ंड कभी मान्य ही न था। यह पन्ना सिर्फ़ निकासी वाले साल का मोटा अंदाज़ा देता है।"]),
          ("सवाल", [
        "क्या पाँच साल बाद PF निकासी पर कर लगता है? नहीं। लगातार पाँच साल की नौकरी के बाद, ट्रांसफ़र हुए खातों समेत, पूरी रक़म दोनों व्यवस्थाओं में कर-मुक्त है।",
        "क्या छोटी निकासी पर TDS कटता है? रक़म ₹50,000 से कम हो तो नहीं। फिर भी कर योग्य हिस्सा कर योग्य ही है और रिटर्न में दिखाना होता है।",
        "PAN लिंक न हो तो? TDS 10% की जगह 20% कटता है। दावा करने से पहले अपना PAN अपने UAN से लिंक करें।",
        "क्या मेरा डेटा कहीं भेजा जाता है? नहीं। गणना आपके ब्राउज़र में होती है; कुछ भी अपलोड नहीं होता।"])])

W = {
    "Five years of continuous service": "लगातार पाँच साल की नौकरी", "Exit beyond your control": "आपके बस से बाहर की वजह से नौकरी छूटी",
    "Five years or more of continuous service": "लगातार पाँच साल या ज़्यादा की नौकरी",
    "The job ended for a reason beyond your control": "नौकरी आपके बस से बाहर की वजह से छूटी",
}

E = {
    # the form (tools/epf_withdrawal.py)
    "Your service and why you are withdrawing": "आपकी नौकरी और निकासी की वजह",
    "Years of continuous service": "लगातार नौकरी के साल",
    "Count earlier jobs too if their PF was transferred into this account": "पिछली नौकरियाँ भी गिनें, अगर उनका PF इस खाते में ट्रांसफ़र हुआ",
    "Why did the job end?": "नौकरी क्यों छूटी?",
    "A forced exit keeps the withdrawal tax-free even before five years": "मजबूरी में नौकरी छूटे तो पाँच साल से पहले भी निकासी कर-मुक्त रहती है",
    "Job change, resignation or other": "नौकरी बदली, इस्तीफ़ा या कुछ और",
    "Ill-health, employer’s business closed, or another reason beyond your control":
        "बीमारी, नियोक्ता का कारोबार बंद हुआ, या आपके बस से बाहर की कोई और वजह",
    "What you are withdrawing": "आप क्या निकाल रहे हैं",
    "Your own contributions": "आपका अपना योगदान",
    "₹ you put in (employee share, including VPF)": "₹ जो आपने जमा किए (कर्मचारी का हिस्सा, VPF समेत)",
    "Employer’s contributions": "नियोक्ता का योगदान", "Employer's contributions": "नियोक्ता का योगदान",
    "₹ your employer put into EPF (not the pension part)": "₹ जो नियोक्ता ने EPF में डाले (पेंशन वाला हिस्सा नहीं)",
    "Interest (total)": "ब्याज (कुल)",
    "₹ interest in the passbook. Leave the two boxes below blank to split it in the ratio of the shares.":
        "₹ पासबुक में ब्याज। नीचे के दो खाने खाली छोड़ें तो इसे दोनों हिस्सों के अनुपात में बाँटा जाएगा।",
    "Split the interest (optional)": "ब्याज बाँटें (वैकल्पिक)",
    "Interest on your own contributions": "आपके अपने योगदान पर ब्याज", "₹ from the passbook": "₹ पासबुक से",
    "Interest on the employer’s contributions": "नियोक्ता के योगदान पर ब्याज",
    "Your contributions on which you claimed 80C (now section 123)": "आपका वह योगदान जिस पर आपने 80C (अब धारा 123) लिया",
    "₹ claimed as a deduction in earlier years (old regime only). 0 if none or new regime.":
        "₹ जो पिछले सालों में कटौती के रूप में लिया (सिर्फ़ पुरानी व्यवस्था)। न लिया हो या नई व्यवस्था हो तो 0।",
    "TDS details": "TDS का ब्योरा",
    "Is your PAN linked to your UAN?": "क्या आपका PAN आपके UAN से लिंक है?",
    "Did you give Form 121 (earlier 15G or 15H)?": "क्या आपने Form 121 (पहले 15G या 15H) दिया?",
    "Only if your total tax for the year will be nil": "सिर्फ़ तब, जब साल का आपका कुल कर शून्य रहेगा",
    "Your other income this year (for the tax estimate)": "इस साल आपकी दूसरी आय (कर के अंदाज़े के लिए)",
    "₹ gross salary from this and any new job": "₹ इस और किसी नई नौकरी से कुल वेतन",
    "Other taxable income": "दूसरी कर योग्य आय",
    "₹ interest, rent after 30% and the like": "₹ ब्याज, 30% घटाने के बाद किराया वग़ैरह",
    "Tax on your EPF withdrawal": "आपकी EPF निकासी पर कर",
    # results (static/t/epf-withdrawal.js)
    "Enter your years of service and the amount to see the result.": "नतीजा देखने के लिए नौकरी के साल और रक़म डालें।",
    "Enter what you are withdrawing to see the result.": "नतीजा देखने के लिए निकाली जा रही रक़म डालें।",
    "Withdrawal": "निकासी", "Taxable part": "कर योग्य हिस्सा", "TDS that would be cut": "कटने वाला TDS",
    "Extra tax for the year (estimate)": "साल का अतिरिक्त कर (अंदाज़ा)", "Extra tax (estimate)": "अतिरिक्त कर (अंदाज़ा)",
    "Part": "हिस्सा", "Interest on your contributions": "आपके योगदान पर ब्याज",
    "Interest on employer's contributions": "नियोक्ता के योगदान पर ब्याज",
    "Information, not advice. The EPFO's settlement and your Form 26AS decide the real figures.":
        "यह जानकारी है, सलाह नहीं। असली आँकड़े EPFO के भुगतान और आपके Form 26AS से तय होते हैं।",
    "Service": "नौकरी", "Under five years": "पाँच साल से कम",
    "Five years or more (with transferred accounts)": "पाँच साल या ज़्यादा (ट्रांसफ़र हुए खातों समेत)",
    "Taxable as salary": "वेतन की तरह कर योग्य", "Taxable as other income": "अन्य आय की तरह कर योग्य",
    "Employer's share and its interest (as usually applied)": "नियोक्ता का हिस्सा और उसका ब्याज (जैसा आम तौर पर लागू होता है)",
    "Interest on your own share (as usually applied)": "आपके अपने हिस्से का ब्याज (जैसा आम तौर पर लागू होता है)",
    "None: tax-free": "कुछ नहीं: कर-मुक्त", "Extra tax": "अतिरिक्त कर",
    "Five years of continuous service: no TDS": "लगातार पाँच साल की नौकरी: कोई TDS नहीं",
    "Exit beyond your control: no TDS": "आपके बस से बाहर की वजह से नौकरी छूटी: कोई TDS नहीं",
    "Form 121 given: no TDS": "Form 121 दिया: कोई TDS नहीं",
    "Even when it is tax-free, show the withdrawal as exempt income in your return if the form asks for it.":
        "कर-मुक्त होने पर भी, अगर रिटर्न का फ़ॉर्म पूछे तो निकासी को छूट वाली आय के रूप में दिखाएँ।",
    "The split of the taxable part (employer's share and its interest as salary; your own share only up to the 80C you claimed; interest on your own share as other income) is as usually applied. Check with a CA.":
        "कर योग्य हिस्से का बँटवारा (नियोक्ता का हिस्सा और उसका ब्याज वेतन की तरह; आपका अपना हिस्सा सिर्फ़ उतना जितने पर आपने 80C लिया; आपके हिस्से का ब्याज अन्य आय की तरह) "
        "आम तौर पर लागू तरीक़े से है। किसी CA से पूछ लें।",
    "Strictly, tax before five years may be worked out for each earlier year as if the fund had never been recognised. This is a rough estimate for the year of withdrawal only.":
        "सख़्ती से देखें तो पाँच साल से पहले का कर हर पिछले साल के लिए ऐसे निकाला जा सकता है मानो फ़ंड कभी मान्य ही न था। यह सिर्फ़ निकासी वाले साल का मोटा अंदाज़ा है।",
    "<b>Careful:</b> on these figures your tax for the year is not nil, so Form 121 should not be given. A false declaration can be penalised.":
        "<b>सावधान:</b> इन आँकड़ों पर साल का आपका कर शून्य नहीं है, इसलिए Form 121 नहीं देना चाहिए। झूठी घोषणा पर जुर्माना लग सकता है।",
    "Form 121 is usually not accepted without a PAN, so TDS is shown at the higher rate.":
        "PAN के बिना Form 121 आम तौर पर नहीं माना जाता, इसलिए TDS ऊँची दर पर दिखाया गया है।",
    "Tax with the taxable part less tax without it, new regime": "कर योग्य हिस्से के साथ कर घटा उसके बिना कर, नई व्यवस्था",
    "Tax with the taxable part less tax without it, old regime": "कर योग्य हिस्से के साथ कर घटा उसके बिना कर, पुरानी व्यवस्था",
    "Table: Part (scrollable)": "तालिका: हिस्सा (स्क्रॉल करें)",
}

_NO = "TDS नहीं कटेगा अगर "
_WAIT = "आप तब तक रुकते जब तक ट्रांसफ़र हुए खातों समेत आपकी नौकरी पाँच साल की न हो जाए (PF को नए नियोक्ता के यहाँ ले जाना ट्रांसफ़र है, निकासी नहीं)"
P = [
    (r"^Tax-free: " + EM + A + EM2 + r" tax$", "कर-मुक्त: $1$2$3 कर"),
    (r"^TDS: " + EM + A + EM2 + r"$", "कटने वाला TDS: $1$2$3"),
    (r"^(Five years or more of continuous service|The job ended for a reason beyond your control), so the whole " + A + r" is tax-free and no TDS is cut\.$",
     "$1, इसलिए पूरे $2 कर-मुक्त हैं और कोई TDS नहीं कटता।"),
    (r"^Less than five years of service, so part of the withdrawal is taxable \(about " + A + r"\)\. Extra tax for the year: about (<b>|)" + A + r"(</b>|)\.((?: .+)?)$",
     "नौकरी पाँच साल से कम है, इसलिए निकासी का एक हिस्सा (लगभग $1) कर योग्य है। साल का अतिरिक्त कर: लगभग $2$3$4। $5"),
    (r"^ ?(<b>|)The passbook split adds up to " + A + r" and is used here, not the one total of " + A + r"\.(</b>|)$",
     "$1पासबुक के हिस्सों का जोड़ $2 है और यहाँ वही लिया गया है, $3 का एक कुल आँकड़ा नहीं।$4"),
    (r"^Payout is less than " + A + r": no TDS \(TDS applies from " + A + r", section 392\(7\)\)$",
     "रक़म $1 से कम है: कोई TDS नहीं (TDS $2 से लगता है, धारा 392(7))"),
    (r"^" + RATE + r" of the whole payout$", "पूरी रक़म का $1"),
    (r"^" + RATE + r" of the whole payout \(no PAN on record\)$", "पूरी रक़म का $1 (PAN रिकॉर्ड में नहीं)"),
    (r"^No TDS would be cut if the payout were less than " + A + r", or you gave Form 121 \(your tax for the year looks nil; under 60, it also needs these payments to be within the basic exemption limit\), or you waited until your service, with transferred accounts, reached five years \(moving the PF to a new employer is a transfer, not a withdrawal\)\.$",
     _NO + "रक़म $1 से कम होती, या आप Form 121 देते (साल का आपका कर शून्य लगता है; 60 से कम उम्र हो तो यह भी ज़रूरी है कि ये भुगतान मूल छूट सीमा के भीतर हों), या " + _WAIT + "।"),
    (r"^No TDS would be cut if the payout were less than " + A + r", or you waited until your service, with transferred accounts, reached five years \(moving the PF to a new employer is a transfer, not a withdrawal\)\.$",
     _NO + "रक़म $1 से कम होती, या " + _WAIT + "।"),
    (r"^Claim the TDS of " + A + r" in your return: it counts against your tax, and any excess comes back as a refund\. It shows in your AIS and Form 26AS\.$",
     "$1 का TDS अपने रिटर्न में माँगें: यह आपके कर में गिना जाता है, और ज़्यादा कटा हो तो रिफ़ंड बनकर लौटता है। यह आपके AIS और Form 26AS में दिखता है।"),
    (r"^Link your PAN to your UAN before you claim, or TDS is cut at " + RATE + r" instead of " + RATE + r"\.$",
     "दावा करने से पहले अपना PAN अपने UAN से लिंक करें, वरना TDS $2 की जगह $1 कटेगा।"),
    (r"^See the " + LNK + r"Form 121 checker</a>, the " + LNK + r"TDS rate finder</a>, the " + LNK + r"full and final settlement calculator</a> and the " + LNK + r"EPF calculator</a>\.$",
     "$1Form 121 जाँच</a>, $2TDS दर खोजक</a>, $3फ़ुल एंड फ़ाइनल सेटलमेंट कैलकुलेटर</a> और $4EPF कैलकुलेटर</a> भी देखें।"),
    (r"^EPF withdrawal " + A + r": tax-free, no TDS\.$", "EPF निकासी $1: कर-मुक्त, कोई TDS नहीं।"),
    (r"^EPF withdrawal " + A + r": taxable part " + A + r", TDS " + A + r", extra tax about " + A + r"\.$",
     "EPF निकासी $1: कर योग्य हिस्सा $2, TDS $3, अतिरिक्त कर लगभग $4।"),
]
