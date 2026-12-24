"""Hindi break page hi/presumptive-tax-for-professionals/ (chunk breaks_business_1).

This file also holds build(), the helper the other break pages of this chunk import, and COMMON, the words every break
page shows (the headings, the side boxes, the question list, the names of related breaks and calculators). Entries
are written as English -> Hindi; build() turns each one with a ₹ amount or a date in it into a P pattern that captures
the amount or date from the English, so no figure is typed into the Hindi: the Hindi's "₹3" or "31 अगस्त 2027" only
says where the captured figure goes. Entries without figures go into E."""
import re

from tools.i18n.rx import MONTHS

_HI_MONTHS = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]
_AMT = r"₹\d+(?:,\d{2,3})*(?:\.\d+)?"
_DATE = r"\d{1,2} (?:" + "|".join(MONTHS) + r") \d{4}"
_FIG = re.compile("(" + _DATE + "|" + _AMT + ")")
_HI_FIG = re.compile(r"(\d{1,2} (?:" + "|".join(_HI_MONTHS) + r") \d{4}|" + _AMT + ")")


def _esc(s):
    return re.sub(r"([.^$*+?{}\[\]|()\\/])", r"\\\1", s)


def _en(fig):
    for en, hi in zip(MONTHS, _HI_MONTHS):
        fig = fig.replace(hi, en)
    return fig


def nb(name):
    """A break's name as the page's <h1> writes it (build.py nw(): the last two words joined by a no-break space)."""
    a, _, b = name.rpartition(" ")
    return f"{a}\xa0{b}" if a else name


def build(pairs, names=None):
    """(E, W, P) from {English: Hindi}. names: {English break name: Hindi}, added as they are and in their <h1> form."""
    pairs = dict(pairs)
    for en, hi in (names or {}).items():
        pairs[en] = hi
        pairs[nb(en)] = hi
    E, P = {}, []
    for en, hi in pairs.items():
        parts = _FIG.split(en)
        if len(parts) == 1:
            E[en] = hi
            continue
        figs = parts[1::2]
        rx = "^" + "".join(_esc(x) if i % 2 == 0 else "(" + (_DATE if x[0] != "₹" else _AMT) + ")"
                           for i, x in enumerate(parts)) + "$"

        def put(m):
            f = _en(m.group(1))
            assert f in figs, (en, hi, f)
            return "$" + str(figs.index(f) + 1)

        tpl = _HI_FIG.sub(put, hi)
        assert len(figs) <= 9 and not re.search(r"\d{1,2} (?:" + "|".join(MONTHS) + ")", tpl), (en, tpl)
        P.append((rx, tpl))
    return E, {}, P


def law(old, new, old_s="section", new_s="section"):
    """The "Where is it in the law?" answer and the two section labels in the data sheet."""
    def hi(s):
        return s.replace(" and ", " और ")
    lab = {"section": "धारा", "sections": "धाराएँ"}
    return {
        f"Under the Income-tax Act, 1961 it was {old_s} {old}. Under the Income-tax Act, 2025, which applies from 1 April 2026, it is {new_s} {new}.":
            f"आयकर अधिनियम, 1961 में यह {lab[old_s]} {hi(old)} थी। आयकर अधिनियम, 2025 में, जो 1 अप्रैल 2026 से लागू है, यह {lab[new_s]} {hi(new)} है।",
        f"{old_s.capitalize()} {old}": f"{lab[old_s]} {hi(old)}",
        f"{new_s.capitalize()} {new}": f"{lab[new_s]} {hi(new)}",
    }


# The ITR-4 conditions, written out the same way on the three presumptive pages.
ITR4_EN = ("in ITR-4, if you are resident (not RNOR), your total income is up to ₹50 lakh and none of these apply: you are a company "
           "director, held unlisted shares, have foreign assets or income, short-term capital gains (or long-term gains under "
           "section 198, old 112A, above ₹1.25 lakh), more than two house properties, farming income over ₹5,000, a loss to carry "
           "forward, deferred ESOP tax, or special-rate income; otherwise ITR-3")
ITR4_HI = ("ITR-4 में, अगर आप निवासी हैं (RNOR नहीं), आपकी कुल आय ₹50 लाख तक है और इनमें से कुछ लागू नहीं होता: आप किसी कंपनी के "
           "निदेशक हैं, आपके पास असूचीबद्ध शेयर रहे, विदेशी संपत्ति या आय है, अल्पकालिक पूँजीगत लाभ है (या धारा 198, पुरानी 112A, में "
           "₹1.25 लाख से ऊपर दीर्घकालिक लाभ), दो से ज़्यादा मकान, ₹5,000 से ज़्यादा खेती की आय, आगे ले जाने वाला घाटा, टाला हुआ ESOP "
           "कर, या विशेष दर वाली आय; वरना ITR-3")

# Shared by every break page (the page's frame, written by build.py build_break()).
COMMON = {
    # data sheet
    "Most it saves": "ज़्यादा से ज़्यादा बचत", "Most it saves, a year": "ज़्यादा से ज़्यादा बचत, साल में",
    "Depends": "निर्भर है", "on your own numbers.": "आपके अपने आँकड़ों पर।",
    "Kind": "किस्म", "Done by": "कौन करता है", "Deadline": "अंतिम तारीख़", "For": "किसके लिए", "Check it at": "यहाँ जाँचें",
    "Works in both regimes": "दोनों व्यवस्थाओं में चलती है", "Old regime only": "सिर्फ़ पुरानी व्यवस्था में",
    "Old regime only.": "सिर्फ़ पुरानी व्यवस्था में।", "New regime only": "सिर्फ़ नई व्यवस्था में",
    "Changed for 2026-27": "2026-27 के लिए बदला", "Changed for 2026-27.": "2026-27 के लिए बदला।",
    "None of its own": "इसकी अपनी कोई नहीं",
    "Income-tax e-filing portal": "आयकर ई-फ़ाइलिंग पोर्टल", "Income Tax Department": "आयकर विभाग",
    "Timing": "समय", "Structure": "ढाँचा", "Saves interest or a penalty": "ब्याज या जुर्माना बचाती है",
    "Claim it in the old regime": "पुरानी व्यवस्था में माँगें",
    "Self-employed, Startup founder": "स्वरोज़गार, स्टार्टअप संस्थापक",
    "By 31 Mar": "31 मार्च तक", "By 31 Aug": "31 अगस्त तक", "By 15 Mar": "15 मार्च तक",
    "Add 31 Mar to my calendar": "31 मार्च मेरे कैलेंडर में जोड़ें", "Add 31 Aug to my calendar": "31 अगस्त मेरे कैलेंडर में जोड़ें",
    "Add 15 Mar to my calendar": "15 मार्च मेरे कैलेंडर में जोड़ें",
    # sections
    "How to do it": "कैसे करें", "What you need": "क्या चाहिए", "Watch out for": "ध्यान रखें", "Sources": "स्रोत",
    "Questions": "सवाल", "Related breaks": "मिलती-जुलती छूटें", "Work out your own figure:": "अपना आँकड़ा निकालें:",
    "Related tools:": "मिलते-जुलते टूल:",
    "Last checked against these on 8 December 2026.": "इन स्रोतों से आख़िरी बार 8 दिसंबर 2026 को मिलाया गया।",
    # questions
    "How much can it save in 2026-27?": "2026-27 में इससे कितना बच सकता है?",
    "It depends on your numbers.": "यह आपके आँकड़ों पर निर्भर है।",
    "What is the deadline?": "अंतिम तारीख़ क्या है?",
    "Does it work in the new regime?": "क्या यह नई व्यवस्था में चलती है?",
    "Yes. It works in both the old and the new regime.": "हाँ। यह पुरानी और नई, दोनों व्यवस्थाओं में चलती है।",
    "No. It only works if you choose the old regime for the year.": "नहीं। यह तभी चलती है जब आप उस साल पुरानी व्यवस्था चुनें।",
    "What changed for 2026-27?": "2026-27 के लिए क्या बदला?",
    "Who is it for?": "यह किसके लिए है?", "Who does it?": "इसे कौन करता है?", "Where is it in the law?": "क़ानून में यह कहाँ है?",
    "The self-employed and business owners.": "स्वरोज़गार वाले और कारोबार के मालिक।",
    "The self-employed and business owners and startup founders.": "स्वरोज़गार वाले, कारोबार के मालिक और स्टार्टअप संस्थापक।",
    "You do, on your own return or with your own accounts.": "आप ख़ुद, अपने रिटर्न में या अपने खातों के साथ।",
    "Usually a chartered accountant, though you can do it yourself.": "आम तौर पर चार्टर्ड अकाउंटेंट (CA), हालाँकि आप ख़ुद भी कर सकते हैं।",
    "None of its own. You claim it in your return for 2026-27, due 31 July 2027 for most salaried people.":
        "इसकी अपनी कोई अंतिम तारीख़ नहीं। आप इसे 2026-27 के अपने रिटर्न में माँगते हैं, जिसकी अंतिम तारीख़ ज़्यादातर वेतन वालों के लिए 31 जुलाई 2027 है।",
    "For tax year 2026-27: what it is worth depends on your numbers, and you can act on it any time in the year.":
        "कर वर्ष 2026-27 के लिए: इसका फ़ायदा आपके आँकड़ों पर निर्भर है, और आप साल में कभी भी इस पर क़दम उठा सकते हैं।",
    "For tax year 2026-27: what it is worth depends on your numbers, and you claim it in a return filed by 31 August 2027.":
        "कर वर्ष 2026-27 के लिए: इसका फ़ायदा आपके आँकड़ों पर निर्भर है, और आप इसे 31 अगस्त 2027 तक भरे रिटर्न में माँगते हैं।",
    "For tax year 2026-27: what it is worth depends on your numbers, and the deadline is 31 March 2027.":
        "कर वर्ष 2026-27 के लिए: इसका फ़ायदा आपके आँकड़ों पर निर्भर है, और अंतिम तारीख़ 31 मार्च 2027 है।",
    "For tax year 2026-27: what it is worth depends on your numbers, and the deadline is 15 March 2027.":
        "कर वर्ष 2026-27 के लिए: इसका फ़ायदा आपके आँकड़ों पर निर्भर है, और अंतिम तारीख़ 15 मार्च 2027 है।",
    "For tax year 2026-27: worth up to ₹93,600 a year, and you can act on it any time in the year.":
        "कर वर्ष 2026-27 के लिए: साल में ₹93,600 तक का फ़ायदा, और आप साल में कभी भी इस पर क़दम उठा सकते हैं।",
    "Claim it in your return for tax year 2026-27, due 31 August 2027 with business or professional income and no audit (31 October 2027 with an audit).":
        "इसे कर वर्ष 2026-27 के अपने रिटर्न में माँगें, जिसकी अंतिम तारीख़ कारोबार या पेशे की आय और बिना ऑडिट के 31 अगस्त 2027 है (ऑडिट हो तो 31 अक्टूबर 2027)।",
    "Tax year 2026-27 ended on 31 March 2027. The same steps apply for 2027-28, by 31 March 2028.":
        "कर वर्ष 2026-27, 31 मार्च 2027 को ख़त्म हो गया। 2027-28 के लिए भी यही क़दम हैं, 31 मार्च 2028 तक।",
    "31 March 2027, the last day of tax year 2026-27. What you pay or invest after it counts for next year.":
        "31 मार्च 2027, कर वर्ष 2026-27 का आख़िरी दिन। इसके बाद जो भरें या निवेश करें, वह अगले साल में गिना जाता है।",
    "31 March 2027, the last day of tax year 2026-27, has passed. The same steps apply for 2027-28, by 31 March 2028.":
        "31 मार्च 2027, कर वर्ष 2026-27 का आख़िरी दिन, निकल चुका है। 2027-28 के लिए भी यही क़दम हैं, 31 मार्च 2028 तक।",
    # the 2026-27 change shared by the presumptive and business pages
    "The return for business or professional income that needs no audit is now due 31 August, a month later than the 31 July for salaried people. The three presumptive schemes (44AD, 44ADA, 44AE) are also now one section, 58.":
        "कारोबार या पेशे की आय वाला रिटर्न, जिसमें ऑडिट ज़रूरी नहीं, अब 31 अगस्त तक भरना है, वेतन वालों की 31 जुलाई से एक महीना बाद। तीनों अनुमानित कर योजनाएँ (44AD, 44ADA, 44AE) भी अब एक ही धारा, 58, में हैं।",
    # side boxes
    "Have your agent do it": "अपने AI सहायक से करवाएँ",
    "Claude, ChatGPT or your own assistant checks it against your ITR and Form 130, takes you through each step and writes what you need to send.":
        "Claude, ChatGPT या आपका अपना सहायक इसे आपके ITR और Form 130 से मिलाता है, हर क़दम पर साथ चलता है और जो भेजना है वह लिख देता है।",
    "Copy the prompt": "प्रॉम्प्ट कॉपी करें", "Open in Claude": "Claude में खोलें", "Open in ChatGPT": "ChatGPT में खोलें",
    "Or": "या", "copy its rules as Markdown": "इसके नियम Markdown में कॉपी करें", ", or": ", या", "open them": "उन्हें खोलें",
    "for an agent that reads links.": "ऐसे सहायक के लिए जो लिंक पढ़ता है।",
    "Keep track of it": "इसका ध्यान रखें", "Save to my list": "मेरी सूची में सहेजें",
    "Save it to a list in this browser. No sign-up.": "इसे इसी ब्राउज़र में एक सूची में सहेजें। साइन-अप की ज़रूरत नहीं।",
    "Save it to a list in this browser and add its deadline to your calendar. No sign-up.":
        "इसे इसी ब्राउज़र में एक सूची में सहेजें और इसकी अंतिम तारीख़ अपने कैलेंडर में जोड़ें। साइन-अप की ज़रूरत नहीं।",
    "Report a mistake": "ग़लती बताएँ",
    "Something wrong or out of date? Open an issue on GitHub with what you found and a link to the rule. Issues are public.":
        "कुछ ग़लत या पुराना है? GitHub पर एक issue खोलें, जिसमें लिखें कि क्या मिला और नियम का लिंक दें। Issues सार्वजनिक होते हैं।",
    "Report it on GitHub": "GitHub पर बताएँ",
    # written in the browser (static/mylist.js, static/site.js) on a break page
    "Where are you with this break?": "इस छूट के साथ आप कहाँ तक पहुँचे?",
    "Applied": "ले ली", "Not applicable": "लागू नहीं", "Interested": "दिलचस्पी है",
    "Saved to my list": "मेरी सूची में सहेजी गई", "Copied": "कॉपी हो गया", "Copy didn’t work here": "यहाँ कॉपी नहीं हो पाया",
    "Checked against the law on 8 December 2026. Information, not advice.": "8 दिसंबर 2026 को क़ानून से मिलाया गया। यह जानकारी है, सलाह नहीं।",
    # the CA box
    "Doing it with a CA?": "CA के साथ कर रहे हैं?",
    "Three questions to ask anyone you talk to:": "जिससे भी बात करें, उससे ये तीन सवाल पूछें:",
    "What is the fee, all in, in rupees?": "सब मिलाकर फ़ीस कितने रुपये है?",
    "For this and for filing your return, with GST on the fee.": "इस काम और रिटर्न भरने के लिए, फ़ीस पर GST समेत।",
    "What do you need from me, and by when?": "आपको मुझसे क्या चाहिए, और कब तक?",
    "So nothing is late for the deadline above.": "ताकि ऊपर दी अंतिम तारीख़ के लिए कुछ देर न हो।",
    "Who answers if a notice comes?": "नोटिस आया तो जवाब कौन देगा?",
    "Ask whether replying to an income-tax notice is included, and what it costs if not.":
        "पूछें कि आयकर नोटिस का जवाब देना इसमें शामिल है या नहीं, और नहीं तो उसका ख़र्च कितना है।",
    "You can check that a CA is a member on the ICAI website, icai.org.": "CA सदस्य है या नहीं, यह आप ICAI की वेबसाइट icai.org पर देख सकते हैं।",
    # calculators and tools linked from these pages
    "Work out your presumptive income": "अपनी अनुमानित आय निकालें",
    "Business expense calculator": "कारोबारी ख़र्च कैलकुलेटर", "Freelancer tax calculator": "फ़्रीलांसर कर कैलकुलेटर",
    "Presumptive tax calculator": "अनुमानित कर कैलकुलेटर", "Advance tax calculator": "अग्रिम कर कैलकुलेटर",
    "Freelancer rate calculator": "फ़्रीलांसर रेट कैलकुलेटर", "Tax audit checker": "कर ऑडिट जाँच",
    "Freelancer and small business tax set-aside planner": "फ़्रीलांसर और छोटे कारोबार के लिए कर अलग रखने की योजना",
    "MSME payment tracker (43B(h))": "MSME भुगतान ट्रैकर (43B(h))", "Advance tax payment log": "अग्रिम कर भुगतान रजिस्टर",
    "Car loan tax calculator": "कार लोन कर कैलकुलेटर", "Deduction checker": "कटौती जाँच",
    "Vehicle loan prepayment calculator": "वाहन लोन पहले चुकाने का कैलकुलेटर",
    "Vehicle loan balance transfer calculator": "वाहन लोन बैलेंस ट्रांसफ़र कैलकुलेटर",
    "Vehicle loan offer comparison": "वाहन लोन ऑफ़र की तुलना",
    "Buy, lease or pay cash for a vehicle": "गाड़ी ख़रीदें, लीज़ पर लें या नक़द दें",
    "EV against petrol, diesel and CNG cost": "EV बनाम पेट्रोल, डीज़ल और CNG का ख़र्च",
    "Vehicle total cost of ownership": "गाड़ी का कुल ख़र्च",
    "Sole proprietor, firm or company: tax compared": "अकेला मालिक, फ़र्म या कंपनी: कर की तुलना",
    # sources shared by several pages
    "Section 58 of the Income-tax Act, 2025 (Income Tax Department)": "आयकर अधिनियम, 2025 की धारा 58 (आयकर विभाग)",
    "Which return for business and profession: ITR-4 and its bars, Note 1 (e-filing portal)":
        "कारोबार और पेशे के लिए कौन सा रिटर्न: ITR-4 और उसकी रोकें, नोट 1 (ई-फ़ाइलिंग पोर्टल)",
    "ITR-4 (Sugam) FAQs: who can’t use ITR-4 (e-filing portal)": "ITR-4 (सुगम) FAQs: कौन ITR-4 नहीं भर सकता (ई-फ़ाइलिंग पोर्टल)",
    "Finance Bill, 2026 Memorandum: new return due dates for business and professional income with no audit (Ministry of Finance)":
        "वित्त विधेयक, 2026 का ज्ञापन: बिना ऑडिट वाली कारोबार और पेशे की आय के रिटर्न की नई अंतिम तारीख़ें (वित्त मंत्रालय)",
    "FAQs on presumptive taxation (Income Tax Department)": "अनुमानित कर पर FAQs (आयकर विभाग)",
    "Income-tax Act, 2025, as amended by the Finance Act, 2026 (Income Tax Department)":
        "आयकर अधिनियम, 2025, वित्त अधिनियम, 2026 से संशोधित (आयकर विभाग)",
    "Income-tax Act, 2025, as amended by the Finance Act, 2026: sections 28 to 34 (Income Tax Department)":
        "आयकर अधिनियम, 2025, वित्त अधिनियम, 2026 से संशोधित: धाराएँ 28 से 34 (आयकर विभाग)",
}

# Break names shown on these pages (as a page's own name, in "Related breaks" and in the menu of a topic).
NAMES = {
    "Presumptive tax for professionals": "पेशेवरों के लिए अनुमानित कर (presumptive tax)",
    "Presumptive tax for a small business": "छोटे कारोबार के लिए अनुमानित कर (presumptive tax)",
    "Presumptive tax for goods vehicle owners": "माल गाड़ियों के मालिकों के लिए अनुमानित कर",
    "Business expenses come off business income": "कारोबारी ख़र्च कारोबार की आय से घटते हैं",
    "Depreciation, and buying before October": "मूल्यह्रास (depreciation), और अक्टूबर से पहले ख़रीदना",
    "One advance tax payment by 15 March on presumptive tax": "अनुमानित कर पर 15 मार्च तक अग्रिम कर की एक ही किस्त",
    "Pay small suppliers within 45 days": "छोटे सप्लायरों को 45 दिन के अंदर भुगतान करें",
    "Keep within the cash limits": "नक़द की सीमाओं में रहें",
    "Extra 30% for hiring new employees": "नए कर्मचारी रखने पर 30% अतिरिक्त कटौती",
    "Pay family a fair salary for real work": "असली काम के लिए परिवार को उचित वेतन दें",
    "Home office costs for freelancers": "फ़्रीलांसरों के लिए घर के दफ़्तर का ख़र्च",
    "Authors’ royalty up to ₹3 lakh": "लेखकों की ₹3 लाख तक की रॉयल्टी",
    "Patent royalty up to ₹3 lakh": "₹3 लाख तक की पेटेंट रॉयल्टी",
    "Extra 20% depreciation on new machinery for manufacturers": "निर्माताओं के लिए नई मशीनरी पर 20% अतिरिक्त मूल्यह्रास",
    "Write off debts you can’t recover": "जो उधारी वसूल न हो, उसे बट्टे खाते में डालें",
    "Pay taxes, staff bonus and bank interest before you file": "रिटर्न भरने से पहले कर, कर्मचारियों का बोनस और बैंक ब्याज चुकाएँ",
    "Your own research spending, equipment included, in full": "अपने शोध का पूरा ख़र्च, उपकरण समेत",
    "Donations for research from a business": "कारोबार की ओर से शोध के लिए दान",
    "Costs of setting up a business, written off over five years": "कारोबार शुरू करने का ख़र्च, पाँच साल में घटाया जाता है",
    "Full deduction of capital spending for cold chains, warehouses, hotels and other listed businesses":
        "कोल्ड चेन, गोदाम, होटल और दूसरे सूचीबद्ध कारोबारों के पूँजीगत ख़र्च की पूरी कटौती",
    "Full deduction of capital spending for cold chains": "कोल्ड चेन के पूँजीगत ख़र्च की पूरी कटौती",
    "A house you use for your own business or profession isn’t taxed as house property":
        "जिस घर को आप अपने कारोबार या पेशे में इस्तेमाल करते हैं, उस पर मकान की आय का कर नहीं लगता",
    "Five tax-free years for a biodegradable waste business": "जैविक रूप से सड़ने वाले कचरे के कारोबार के लिए पाँच कर-मुक्त साल",
    "Royalty from an Indian patent taxed at 10%": "भारतीय पेटेंट की रॉयल्टी पर 10% कर",
    "A business deducts what it spends training farmers": "कारोबार किसानों के प्रशिक्षण का ख़र्च घटा सकता है",
    "Donations to registered charities": "पंजीकृत धर्मार्थ संस्थाओं को दान",
    "100% for PM CARES and other national relief funds": "PM CARES और दूसरे राष्ट्रीय राहत कोषों के लिए 100%",
    "Donations to political parties": "राजनीतिक दलों को दान",
    "Donations for scientific and social science research": "वैज्ञानिक और सामाजिक विज्ञान शोध के लिए दान",
}

# Titles and the like built around a name ("<name>: what it saves in 2026-27", "<name> | TaxBachat").
FRAME = [
    (r"^(.+): what it saves in (\d{4}-\d{2})$", "$1: $2 में कितनी बचत"),
    (r"^(.+) \| TaxBachat$", "$1 | TaxBachat"),
    (r"^Your status for (.+)$", "$1 के लिए आपकी स्थिति"),
    (r"^Last checked against these on (" + _DATE + r")\.$", "इन स्रोतों से आख़िरी बार $1 को मिलाया गया।"),
    (r"^Checked against the law on (" + _DATE + r")\. Information, not advice\.$", "$1 को क़ानून से मिलाया गया। यह जानकारी है, सलाह नहीं।"),
    (r"^(.+), before surcharge\. Number (\d+) of the (\d+) with a figure\.$", "$1, अधिभार (surcharge) से पहले। आँकड़े वाली $3 छूटों में नंबर $2।"),
]

PAGE = {
    "Under section 44ADA (now section 58), a resident professional in a listed field, or a firm that isn’t an LLP, declares 50% of gross receipts as profit, or more if they really earned more, and skips books of account and the tax audit. It works in both regimes.":
        "धारा 44ADA (अब धारा 58) में, किसी सूचीबद्ध पेशे का निवासी पेशेवर, या ऐसी फ़र्म जो LLP नहीं है, कुल प्राप्तियों का 50% मुनाफ़ा घोषित करती है, या असल में ज़्यादा कमाया हो तो ज़्यादा, और उसे खाते-बही और कर ऑडिट (tax audit) की ज़रूरत नहीं पड़ती। यह दोनों व्यवस्थाओं में चलता है।",
    "Check you’re in a listed profession": "देखें कि आपका पेशा सूची में है",
    "Medical, legal, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology and company secretaries, plus a few others the tax department notifies.":
        "चिकित्सा, क़ानून, इंजीनियरिंग, आर्किटेक्चर, अकाउंटेंसी, तकनीकी सलाह, इंटीरियर डेकोरेशन, सूचना प्रौद्योगिकी (IT) और कंपनी सचिव, और कुछ दूसरे पेशे जिन्हें आयकर विभाग अधिसूचित करता है।",
    "Check your receipts": "अपनी प्राप्तियाँ देखें",
    "Total receipts for the year must be ₹75 lakh or less if no more than 5% came in cash, or ₹50 lakh or less otherwise. A cheque that isn’t account payee counts as cash.":
        "साल की कुल प्राप्तियाँ ₹75 लाख या कम होनी चाहिए अगर 5% से ज़्यादा नक़द में नहीं आया, वरना ₹50 लाख या कम। जो चेक अकाउंट-पेयी नहीं है, वह नक़द गिना जाता है।",
    "Declare at least 50% as profit": "कम से कम 50% मुनाफ़ा घोषित करें",
    "Show half your receipts as profit, or more if you earned more, and file by 31 August 2027 in ITR-4, if you are resident (not RNOR), your total income is up to ₹50 lakh and none of these apply: you are a company director, held unlisted shares, have foreign assets or income, short-term capital gains (or long-term gains under section 198, old 112A, above ₹1.25 lakh), more than two house properties, farming income over ₹5,000, a loss to carry forward, deferred ESOP tax, or special-rate income; otherwise ITR-3. No books or audit are needed.":
        "अपनी प्राप्तियों का आधा मुनाफ़ा दिखाएँ, या ज़्यादा कमाया हो तो ज़्यादा, और 31 अगस्त 2027 तक ITR-4 में रिटर्न भरें, अगर आप निवासी हैं (RNOR नहीं), आपकी कुल आय ₹50 लाख तक है और इनमें से कुछ लागू नहीं होता: आप किसी कंपनी के निदेशक हैं, आपके पास असूचीबद्ध शेयर रहे, विदेशी संपत्ति या आय है, अल्पकालिक पूँजीगत लाभ है (या धारा 198, पुरानी 112A, में ₹1.25 लाख से ऊपर दीर्घकालिक लाभ), दो से ज़्यादा मकान, ₹5,000 से ज़्यादा खेती की आय, आगे ले जाने वाला घाटा, टाला हुआ ESOP कर, या विशेष दर वाली आय; वरना ITR-3। खाते-बही या ऑडिट की ज़रूरत नहीं।",
    "Pay advance tax by 15 March": "15 मार्च तक अग्रिम कर भरें",
    "On presumptive tax you can pay the whole year’s advance tax in one instalment by 15 March.":
        "अनुमानित कर में आप पूरे साल का अग्रिम कर 15 मार्च तक एक ही किस्त में भर सकते हैं।",
    "Total professional receipts for the year, and how much came in cash": "साल की पेशे से कुल प्राप्तियाँ, और उनमें से कितना नक़द आया",
    "Form 168, the annual information statement that replaces the AIS from 2026-27, to match the TDS your clients deducted":
        "Form 168, वार्षिक सूचना विवरण जो 2026-27 से AIS की जगह लेता है, ताकि ग्राहकों का काटा TDS मिलाया जा सके",
    "Declare under 50% with income above the basic exemption and you need books and a tax audit.":
        "50% से कम घोषित करें और आय मूल छूट से ऊपर हो, तो खाते-बही और कर ऑडिट ज़रूरी है।",
    "If your work isn’t a listed profession, ask a CA whether presumptive tax for a business (the old 44AD) or regular books fit instead.":
        "अगर आपका काम सूचीबद्ध पेशा नहीं है, तो CA से पूछें कि कारोबार वाला अनुमानित कर (पुरानी 44AD) या नियमित खाते-बही आपके लिए ठीक हैं या नहीं।",
    "Tax payments FAQs: advance tax and Form 168 (e-filing portal)": "कर भुगतान FAQs: अग्रिम कर और Form 168 (ई-फ़ाइलिंग पोर्टल)",
    "Last checked against these on 17 December 2026.": "इन स्रोतों से आख़िरी बार 17 दिसंबर 2026 को मिलाया गया।",
    "Doctors, lawyers, engineers and other listed professionals with receipts up to ₹75 lakh (₹50 lakh if over 5% in cash) can declare half as profit, with no books.":
        "₹75 लाख तक की प्राप्तियों (5% से ज़्यादा नक़द हो तो ₹50 लाख) वाले डॉक्टर, वकील, इंजीनियर और दूसरे सूचीबद्ध पेशेवर आधा हिस्सा मुनाफ़ा घोषित कर सकते हैं, बिना खाते-बही के।",
}
PAGE.update(law("44ADA", "58"))

E, W, P = build({**COMMON, **PAGE}, NAMES)
W.update({"Mar": "मार्च", "Aug": "अगस्त"})
P = P + FRAME
