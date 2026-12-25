"""Hindi: break page agricultural-extension-project/ (section 35CCC, now 47(1)(a)).

This file (chunk breaks_business_2) also holds what every break page of the chunk shares: pairs() (an (English, Hindi)
list to E and P, so amounts, rates and dates come from the English text) and the words around a break page (the
facts, the CA box, the questions, the agent and report boxes, the related breaks). The other pages of the chunk
import pairs() from here; their shared words are in this file's E, W and P, which the engine merges into one table."""
import re

from tools.i18n.rx import D, MONTHS

# ---- pairs(): (English, Hindi) -> E and P
# A ₹ amount (with lakh or crore), a rate or a date in the English is captured, and the Hindi writes the same English
# figure where it goes; pairs() turns it into $n, so the figure on the page is always the English page's (the engine
# translates a captured "₹3 lakh" or "31 July 2027" through the shared patterns).
_DATE = r"\d{1,2} (?:" + "|".join(MONTHS) + r") \d{4}"
_FIG = re.compile(r"(" + _DATE + r"|−?₹[\d,.]*\d(?: lakh| crore)?|\d+(?:\.\d+)?%)")
_SPECIAL = re.compile(r"([.^$*+?{}\[\]|()\\/])")


def _esc(s):
    return _SPECIAL.sub(r"\\\1", s)


def _grp(tok):
    if re.fullmatch(_DATE, tok):
        return D
    if tok.endswith("%"):
        return r"([\d.]+%)"
    return r"(−?₹[\d,.]+(?: lakh| crore)?)"


def pairs(rows):
    """(E, P) from [(English, Hindi)]: a text with no figure goes into E; one with figures becomes an anchored P."""
    E, P = {}, []
    for en, hi in rows:
        toks = _FIG.findall(en)
        if not toks:
            E[en] = hi
            continue
        rx = "^" + "".join(_grp(x) if i % 2 else _esc(x) for i, x in enumerate(_FIG.split(en))) + "$"
        tpl = hi
        for n, tok in sorted(enumerate(toks, 1), key=lambda t: -len(t[1])):
            assert tok in tpl, (en, tok)
            tpl = tpl.replace(tok, f"\x00{n}\x00", 1)
        assert not _FIG.search(re.sub(r"\x00\d+\x00", "", tpl)), (en, tpl)  # every figure in the Hindi is the English one
        P.append((rx, re.sub(r"\x00(\d+)\x00", r"$\1", tpl)))
    return E, P


def title(en, hi, short=None):
    """A break's name: as the h1 (last space a no-break space), the crumb, the related list and the <title>
    (" | TaxBachat"; short, the <title> cut to fit, when given)."""
    i = en.rfind(" ")
    rows = [(en, hi), (en[:i] + "\u00a0" + en[i + 1:], hi), (en + " | TaxBachat", hi + " | TaxBachat")]
    if short:
        rows.append(short)
    return rows


# ---- who a break is for (build.py who_sentence() and the "For" fact), from config.WHO
WHO = {  # label, the plural in a sentence
    "Salaried": ("वेतनभोगी", "salaried people", "वेतनभोगी"),
    "Government job": ("सरकारी नौकरी", "government employees", "सरकारी कर्मचारी"),
    "Self-employed": ("स्वरोज़गार", "the self-employed and business owners", "स्वरोज़गार वाले और व्यवसायी"),
    "Startup founder": ("स्टार्टअप संस्थापक", "startup founders", "स्टार्टअप संस्थापक"),
    "ESOPs or RSUs": ("ESOP या RSU", "people with ESOPs or RSUs", "ESOP या RSU वाले लोग"),
    "Investor": ("निवेशक", "investors", "निवेशक"),
    "Trader": ("ट्रेडर", "traders", "ट्रेडर"),
    "High earner": ("ऊँची आय वाले", "high earners", "ऊँची आय वाले"),
    "Home loan": ("गृह ऋण", "homeowners and home-loan borrowers", "मकान-मालिक और गृह ऋण लेने वाले"),
    "Paying rent": ("किराया देने वाले", "people paying rent", "किराया देने वाले"),
    "Landlord": ("मकान-मालिक", "landlords", "मकान-मालिक"),
    "Parent": ("माता-पिता", "parents", "माता-पिता"),
    "Supporting parents": ("माता-पिता का सहारा", "people supporting their parents", "माता-पिता का सहारा बनने वाले"),
    "I donate": ("दान देने वाले", "people who donate", "दान देने वाले"),
    "Senior citizen": ("वरिष्ठ नागरिक", "senior citizens", "वरिष्ठ नागरिक"),
    "NRI": ("NRI", "NRIs and returning Indians", "NRI और भारत लौटे भारतीय"),
    "Farmer": ("किसान", "farmers", "किसान"),
    "Disability": ("दिव्यांगता", "people with a disability or caring for someone with one", "दिव्यांग लोग या उनकी देखभाल करने वाले"),
    "First job": ("पहली नौकरी", "students and first-jobbers", "छात्र और पहली नौकरी वाले"),
    "Armed forces": ("सशस्त्र बल", "the armed forces and Agniveers", "सशस्त्र बल और अग्निवीर"),
}
_LBL = "(" + "|".join(_esc(k) for k in sorted(WHO, key=len, reverse=True)) + ")"
_PL = [v[1] for v in WHO.values()]
_CAP = "(" + "|".join(_esc(p[0].upper() + p[1:]) for p in sorted(_PL, key=len, reverse=True)) + ")"
_LOW = "(" + "|".join(_esc(p) for p in sorted(_PL, key=len, reverse=True)) + ")"

W = {k: v[0] for k, v in WHO.items()}
W.update({v[1]: v[2] for v in WHO.values()})
W.update({v[1][0].upper() + v[1][1:]: v[2] for v in WHO.values()})
W.update(dict(zip(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                  ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"])))
W.update({"section": "धारा", "sections": "धाराएँ", "Section": "धारा", "Sections": "धाराएँ"})
_SM = "(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
_SEC = r"(\d[\w().-]*)"

SHARED_P = [
    # build.py's <title> for a break, before seo.fit_title() fits it
    (r"^(.+): what it saves in (\d{4}-\d{2}) \| TaxBachat$", "$1 ($2) | TaxBachat"),
    (r"^" + _LBL + r", " + _LBL + r"$", "$1, $2"),
    (r"^" + _LBL + r", " + _LBL + r", " + _LBL + r"$", "$1, $2, $3"),
    (r"^" + _LBL + r", " + _LBL + r", " + _LBL + r", " + _LBL + r"$", "$1, $2, $3, $4"),
    (r"^" + _CAP + r"\.$", "$1।"),
    (r"^" + _CAP + r" and " + _LOW + r"\.$", "$1 और $2।"),
    (r"^" + _CAP + r", " + _LOW + r" and " + _LOW + r"\.$", "$1, $2 और $3।"),
    (r"^" + _CAP + r", " + _LOW + r", " + _LOW + r" and " + _LOW + r"\.$", "$1, $2, $3 और $4।"),
    (r"^Section " + _SEC + r"$", "धारा $1"),
    (r"^Sections " + _SEC + r" and " + _SEC + r"$", "धाराएँ $1 और $2"),
    (r"^" + _SEC + r" and " + _SEC + r"$", "$1 और $2"),
    (r"^Under the Income-tax Act, 1961 it was (sections?) (.+?)\. Under the Income-tax Act, 2025, which applies from "
     + D + r", it is (sections?) (.+)\.$",
     "आयकर अधिनियम, 1961 में यह $1 $2 में थी। आयकर अधिनियम, 2025 में, जो $3 से लागू है, यह $4 $5 में है।"),
    (r"^Checked against the law on " + D + r"\. Information, not advice\.$", "$1 को क़ानून से मिलाया गया। यह जानकारी है, सलाह नहीं।"),
    (r"^Last checked against these on " + D + r"\.$", "इन स्रोतों से आख़िरी बार $1 को मिलाया गया।"),
    (r"^Add (\d{1,2}) " + _SM + r" to my calendar$", "$1 $2 मेरे कैलेंडर में जोड़ें"),
    (r"^By (\d{1,2}) " + _SM + r"$", "$1 $2 तक"),
    (r"^, or (<a [^>]+>)open them(</a>) for an agent that reads links\.$", ", या लिंक पढ़ने वाले एजेंट के लिए $1इन्हें खोलें$2।"),
    (r"^(\d+) days left$", "$1 दिन बाकी"),
]

COMMON = [
    # the facts plate
    ("Most it saves", "ज़्यादा से ज़्यादा बचत"), ("Depends", "निर्भर है"), ("on your own numbers.", "आपके अपने आँकड़ों पर।"),
    ("Kind", "प्रकार"), ("Done by", "कौन करता है"), ("Deadline", "अंतिम तारीख़"), ("For", "किसके लिए"),
    ("Check it at", "यहाँ जाँचें"), ("A CA", "कोई CA"), ("None of its own", "अपनी कोई नहीं"), ("The law", "क़ानून"),
    ("Old regime only", "सिर्फ़ पुरानी व्यवस्था"), ("Old regime only.", "सिर्फ़ पुरानी व्यवस्था में।"),
    ("Works in both regimes", "दोनों व्यवस्थाओं में चलती है"),
    ("Changed for 2026-27", "2026-27 के लिए बदली"), ("Changed for 2026-27.", "2026-27 के लिए बदली।"),
    ("What changed for 2026-27?", "2026-27 के लिए क्या बदला?"),
    ("Tax-free income", "कर-मुक्त आय"), ("Lower rate", "कम दर"), ("Timing", "समय का फ़ायदा"),
    ("Saves interest or a penalty", "ब्याज या जुर्माना बचाती है"), ("Structure", "ढाँचा"), ("Tax later", "कर बाद में"),
    ("Rebate or relief", "रियायत या राहत"), ("Lower rate of GST", "GST की कम दर"),
    ("Credit or relief under GST", "GST में क्रेडिट या राहत"), ("Relief under GST", "GST में राहत"),
    ("Income Tax Department", "आयकर विभाग"), ("GST portal", "GST पोर्टल"),
    ("Income-tax e-filing portal", "आयकर ई-फ़ाइलिंग पोर्टल"), ("Startup India", "स्टार्टअप इंडिया (Startup India)"),
    ("Section 56(2)(viib), now omitted", "धारा 56(2)(viib), अब हटा दी गई"), ("Not carried over", "आगे नहीं लाई गई"),
    ("11 and Schedule III", "11 और अनुसूची III"), ("Section 11 and Schedule III", "धारा 11 और अनुसूची III"),
    # the answer under the lede
    ("For tax year 2026-27: what it is worth depends on your numbers, and you can act on it any time in the year.",
     "कर वर्ष 2026-27 के लिए: इसका फ़ायदा आपके आँकड़ों पर निर्भर है, और आप साल में कभी भी इस पर क़दम उठा सकते हैं।"),
    ("For tax year 2026-27: what it is worth depends on your numbers, and it comes with a sale, a job change or retirement.",
     "कर वर्ष 2026-27 के लिए: इसका फ़ायदा आपके आँकड़ों पर निर्भर है, और यह किसी बिक्री, नौकरी बदलने या रिटायरमेंट के साथ आती है।"),
    ("For tax year 2026-27: what it is worth depends on your numbers, and you claim it in a return filed by 31 July 2027.",
     "कर वर्ष 2026-27 के लिए: इसका फ़ायदा आपके आँकड़ों पर निर्भर है, और आप इसका दावा 31 July 2027 तक भरे गए रिटर्न में करते हैं।"),
    ("For tax year 2026-27: what it is worth depends on your numbers, and the deadline is 31 March 2027.",
     "कर वर्ष 2026-27 के लिए: इसका फ़ायदा आपके आँकड़ों पर निर्भर है, और अंतिम तारीख़ 31 March 2027 है।"),
    ("Tax year 2026-27 ended on 31 March 2027. The same steps apply for 2027-28, by 31 March 2028.",
     "कर वर्ष 2026-27, 31 March 2027 को ख़त्म हो गया। 2027-28 के लिए भी यही क़दम लागू हैं, 31 March 2028 तक।"),
    # steps, the CA box
    ("How to do it", "कैसे करें"), ("Related tools:", "जुड़े टूल:"), ("Work out your own figure:", "अपना आँकड़ा निकालें:"),
    ("Doing it with a CA?", "CA की मदद से कर रहे हैं?"),
    ("Three questions to ask anyone you talk to:", "जिससे भी बात करें, उससे ये तीन सवाल पूछें:"),
    ("What is the fee, all in, in rupees?", "सब मिलाकर फ़ीस कितने रुपये है?"),
    ("For this and for filing your return, with GST on the fee.", "इस काम और आपका रिटर्न भरने, दोनों के लिए, फ़ीस पर GST समेत।"),
    ("What do you need from me, and by when?", "आपको मुझसे क्या चाहिए, और कब तक?"),
    ("So nothing is late for the deadline above.", "ताकि ऊपर दी गई अंतिम तारीख़ के लिए कुछ भी देर से न हो।"),
    ("Who answers if a notice comes?", "नोटिस आए तो जवाब कौन देगा?"),
    ("Ask whether replying to an income-tax notice is included, and what it costs if not.",
     "पूछें कि आयकर नोटिस का जवाब देना इसमें शामिल है या नहीं, और न हो तो उसका ख़र्च कितना है।"),
    ("You can check that a CA is a member on the ICAI website, icai.org.",
     "कोई CA, ICAI का सदस्य है या नहीं, यह आप ICAI की वेबसाइट icai.org पर जाँच सकते हैं।"),
    ("Claim it in an old-regime return", "पुरानी व्यवस्था वाले रिटर्न में दावा करें"),
    ("Deposit what’s unspent before filing", "रिटर्न भरने से पहले बचा पैसा जमा करें"),
    ("In a Capital Gains Account Scheme account by your return’s due date.",
     "अपने रिटर्न की नियत तारीख़ तक कैपिटल गेन्स अकाउंट स्कीम (Capital Gains Account Scheme) के खाते में।"),
    # what you need, watch out, sources
    ("What you need", "क्या चाहिए"), ("Watch out for", "इन बातों का ध्यान रखें"), ("Sources", "स्रोत"),
    ("The partnership deed", "साझेदारी का दस्तावेज़ (partnership deed)"),
    # questions
    ("Questions", "सवाल"), ("How much can it save in 2026-27?", "2026-27 में इससे कितनी बचत हो सकती है?"),
    ("It depends on your numbers.", "यह आपके आँकड़ों पर निर्भर है।"), ("What is the deadline?", "अंतिम तारीख़ क्या है?"),
    ("None of its own. You claim it in your return for 2026-27, due 31 July 2027 for most salaried people.",
     "इसकी अपनी कोई तारीख़ नहीं। आप इसका दावा 2026-27 के अपने रिटर्न में करते हैं, जिसकी नियत तारीख़ ज़्यादातर वेतनभोगियों के लिए 31 July 2027 है।"),
    ("Claim it in your return for tax year 2026-27, due 31 July 2027 (31 August 2027 with business income and no audit, 31 October 2027 with an audit).",
     "इसका दावा कर वर्ष 2026-27 के अपने रिटर्न में करें, जिसकी नियत तारीख़ 31 July 2027 है (व्यवसाय की आय हो और ऑडिट न हो तो 31 August 2027, ऑडिट हो तो 31 October 2027)।"),
    ("None of its own. It applies to each registration and return under GST: see the GST due dates tool for filing dates.",
     "इसकी अपनी कोई तारीख़ नहीं। यह GST के हर पंजीकरण और रिटर्न पर लागू है: रिटर्न की तारीख़ों के लिए GST नियत तारीख़ों वाला टूल देखें।"),
    ("It has no calendar date: it comes with a sale, a job change or retirement. Where there is a time limit, the steps say how long you have.",
     "इसकी कोई तय तारीख़ नहीं है: यह किसी बिक्री, नौकरी बदलने या रिटायरमेंट के साथ आती है। जहाँ समय-सीमा है, वहाँ क़दमों में लिखा है कि आपके पास कितना समय है।"),
    ("31 March 2027, the end of the financial year 2026-27, when turnover and eligibility are looked at. Check the exact test with your CA or the GST portal.",
     "31 March 2027, वित्त वर्ष 2026-27 का आख़िरी दिन, जब टर्नओवर और पात्रता देखी जाती है। सटीक शर्त अपने CA या GST पोर्टल से जाँचें।"),
    ("Tax year 2026-27 ended on 31 March 2027, when turnover and eligibility were looked at; for 2027-28 the date is 31 March 2028. Check the exact test with your CA or the GST portal.",
     "कर वर्ष 2026-27, 31 March 2027 को ख़त्म हुआ, जब टर्नओवर और पात्रता देखी गई; 2027-28 के लिए तारीख़ 31 March 2028 है। सटीक शर्त अपने CA या GST पोर्टल से जाँचें।"),
    ("Does it work in the new regime?", "क्या यह नई व्यवस्था में चलती है?"),
    ("Yes. It works in both the old and the new regime.", "हाँ। यह पुरानी और नई, दोनों व्यवस्थाओं में चलती है।"),
    ("No. It only works if you choose the old regime for the year.", "नहीं। यह तभी चलती है जब आप उस साल के लिए पुरानी व्यवस्था चुनें।"),
    ("Who is it for?", "यह किसके लिए है?"), ("Who does it?", "इसे कौन करता है?"),
    ("Usually a chartered accountant, though you can do it yourself.", "आम तौर पर चार्टर्ड अकाउंटेंट, हालाँकि आप ख़ुद भी कर सकते हैं।"),
    ("You do, on your own return or with your own accounts.", "आप ख़ुद, अपने रिटर्न में या अपने हिसाब-किताब के साथ।"),
    ("Where is it in the law?", "क़ानून में यह कहाँ है?"),
    ("Related breaks", "मिलती-जुलती छूटें"),
    # the side: agent, keep track, report
    ("Have your agent do it", "अपने AI एजेंट से करवाएँ"),
    ("Claude, ChatGPT or your own assistant checks it against your ITR and Form 130, takes you through each step and writes what you need to send.",
     "Claude, ChatGPT या आपका अपना असिस्टेंट इसे आपके ITR और फ़ॉर्म 130 से मिलाता है, हर क़दम पर आपके साथ चलता है और जो भेजना है वह लिख देता है।"),
    ("Copy the prompt", "प्रॉम्प्ट कॉपी करें"), ("Open in Claude", "Claude में खोलें"), ("Open in ChatGPT", "ChatGPT में खोलें"),
    ("Or", "या"), ("copy its rules as Markdown", "इसके नियम Markdown में कॉपी करें"),
    ("Copied", "कॉपी हो गया"), ("Copy didn’t work here", "यहाँ कॉपी नहीं हो पाया"),
    ("Keep track of it", "इस पर नज़र रखें"),
    ("Save it to a list in this browser. No sign-up.", "इसे इसी ब्राउज़र की एक सूची में सहेजें। साइन-अप की ज़रूरत नहीं।"),
    ("Save it to a list in this browser and add its deadline to your calendar. No sign-up.",
     "इसे इसी ब्राउज़र की एक सूची में सहेजें और इसकी अंतिम तारीख़ अपने कैलेंडर में जोड़ें। साइन-अप की ज़रूरत नहीं।"),
    ("Save to my list", "मेरी सूची में सहेजें"), ("Saved to my list", "मेरी सूची में सहेजी गई"),
    ("Report a mistake", "ग़लती बताएँ"),
    ("Something wrong or out of date? Open an issue on GitHub with what you found and a link to the rule. Issues are public.",
     "कुछ ग़लत या पुराना लगा? GitHub पर एक issue खोलें: क्या मिला, और नियम का लिंक। Issues सबको दिखते हैं।"),
    ("Report it on GitHub", "GitHub पर बताएँ"),
    ("1 day left", "1 दिन बाकी"), ("Today is the last day", "आज आख़िरी दिन है"), ("Closed for this year", "इस साल के लिए बंद"),
    # calculators and guides the pages link to
    ("Business expense calculator", "व्यवसाय ख़र्च कैलकुलेटर"), ("Presumptive tax calculator", "अनुमानित कर कैलकुलेटर"),
    ("Income tax calculator", "आयकर कैलकुलेटर"), ("Advance tax calculator", "अग्रिम कर कैलकुलेटर"),
    ("Capital gains exemption calculator", "पूँजीगत लाभ छूट कैलकुलेटर"),
    ("Property capital gains calculator", "संपत्ति पर पूँजीगत लाभ कैलकुलेटर"),
    ("Income heads finder", "आय के मद खोजें"), ("Tax audit checker", "टैक्स ऑडिट जाँच"),
    ("Which ITR form should I file?", "मुझे कौन-सा ITR फ़ॉर्म भरना चाहिए?"),
    ("Sole proprietor, firm or company: tax compared", "एकल स्वामी, फ़र्म या कंपनी: कर की तुलना"),
    ("GST due dates 2026-27", "GST की नियत तारीख़ें 2026-27"),
    ("E-invoice and e-way bill checker", "ई-इनवॉइस और ई-वे बिल जाँच"),
    ("GST input tax credit and cash to pay calculator", "GST इनपुट टैक्स क्रेडिट और नक़द भुगतान कैलकुलेटर"),
    ("GST composition scheme calculator", "GST कंपोज़िशन स्कीम कैलकुलेटर"), ("ESOP tax calculator", "ESOP कर कैलकुलेटर"),
    ("GST export checker", "GST निर्यात जाँच"), ("GST calculator", "GST कैलकुलेटर"),
    ("GST registration checker", "GST पंजीकरण जाँच"), ("GST registration", "GST पंजीकरण"),
    ("IT employee tax planner", "IT कर्मचारी कर योजनाकार"), ("DTAA benefit checker", "DTAA लाभ जाँच"),
    ("Foreign tax credit calculator", "विदेशी कर क्रेडिट कैलकुलेटर"),
    ("Selling property", "संपत्ति बेचना"),
    # names of related breaks
    ("Patent royalty up to ₹3 lakh", "₹3 lakh तक की पेटेंट रॉयल्टी"),
    ("Authors’ royalty up to ₹3 lakh", "₹3 lakh तक की लेखक रॉयल्टी"),
    ("A house you use for your own business or profession isn’t taxed as house property",
     "अपने व्यवसाय या पेशे में इस्तेमाल होने वाले मकान पर मकान-संपत्ति का कर नहीं"),
    ("Presumptive tax for professionals", "पेशेवरों के लिए अनुमानित कर (presumptive tax)"),
    ("Presumptive tax for a small business", "छोटे व्यवसाय के लिए अनुमानित कर (presumptive tax)"),
    ("Presumptive tax for goods vehicle owners", "मालवाहक गाड़ी के मालिकों के लिए अनुमानित कर (presumptive tax)"),
    ("Sell shares, gold or land and put the money into a house", "शेयर, सोना या ज़मीन बेचें और पैसा मकान में लगाएँ"),
    ("Sell a house and put the gain into another", "मकान बेचें और लाभ दूसरे मकान में लगाएँ"),
    ("No tax up to ₹12 lakh (87A rebate, new regime)", "₹12 lakh तक कोई कर नहीं (87A छूट, नई व्यवस्था)"),
    ("Hold ESOP and RSU shares for long-term rates", "दीर्घकालिक दर के लिए ESOP और RSU शेयर रखे रहें"),
    ("Indexation or 12.5% on land and buildings bought before 23 July 2024",
     "23 July 2024 से पहले ख़रीदी ज़मीन और इमारतों पर इंडेक्सेशन या 12.5%"),
    ("Park unspent gains in a Capital Gains Account", "बिना लगाया लाभ कैपिटल गेन्स अकाउंट में रखें"),
    ("Put up to ₹50 lakh of property gains into 54EC bonds", "संपत्ति के ₹50 lakh तक के लाभ 54EC बॉन्ड में लगाएँ"),
    ("Costs of setting up a business, written off over five years", "व्यवसाय शुरू करने का ख़र्च, पाँच साल में घटाया जाता है"),
    ("Full deduction of capital spending for cold chains, warehouses, hotels and other listed businesses",
     "कोल्ड चेन, गोदाम, होटल और दूसरे तय व्यवसायों के पूँजीगत ख़र्च की पूरी कटौती"),
    ("Your own research spending, equipment included, in full", "अपने शोध का ख़र्च, उपकरण समेत, पूरा"),
    ("Extra 30% for hiring new employees", "नए कर्मचारी रखने पर 30% अतिरिक्त कटौती"),
    ("Treaty relief and credit for foreign tax", "संधि (DTAA) से राहत और विदेशी कर का क्रेडिट"),
]
# the chunk's own breaks, as named in each other's related lists
NAMES = (
    title("Five tax-free years for a biodegradable waste business", "जैविक कचरे के व्यवसाय के लिए पाँच कर-मुक्त साल")
    + title("Factory land taken by the government: rebuild within 3 years", "सरकार ने फ़ैक्टरी की ज़मीन ली: 3 साल में फिर से बसाएँ")
    + title("Move a factory out of a city, or into an SEZ, without tax on the gain", "फ़ैक्टरी शहर से बाहर या SEZ में ले जाएँ, लाभ पर कर के बिना",
            ("Move a factory out of a city, or into an SEZ, without tax", "फ़ैक्टरी शहर से बाहर या SEZ में ले जाएँ, बिना कर"))
    + title("A business deducts what it spends training farmers", "किसानों के प्रशिक्षण पर व्यवसाय का ख़र्च कटौती में")
    + title("GST composition scheme", "GST कंपोज़िशन स्कीम")
    + title("Input tax credit on business purchases", "व्यवसाय की ख़रीद पर इनपुट टैक्स क्रेडिट")
    + title("Export services without paying GST, under a LUT", "LUT के तहत बिना GST चुकाए सेवाओं का निर्यात")
    + title("No GST below the registration threshold", "पंजीकरण सीमा से नीचे GST नहीं")
    + title("Credit for foreign tax on RSU and ESPP shares", "RSU और ESPP शेयरों पर विदेशी कर का क्रेडिट")
    + title("No angel tax on startup share premium", "स्टार्टअप के शेयर प्रीमियम पर एंजल टैक्स नहीं")
    + title("Three years of tax-free profit for startups", "स्टार्टअप के लिए तीन साल का कर-मुक्त मुनाफ़ा")
    + title("ESOP tax deferred at eligible startups", "योग्य स्टार्टअप में ESOP का कर बाद में")
)

PAGE = title("A business deducts what it spends training farmers", "किसानों के प्रशिक्षण पर व्यवसाय का ख़र्च कटौती में") + [
    ("A business running a CBDT-notified project to train and guide farmers deducts what it spends on it, except land and buildings, in the old regime.",
     "जो व्यवसाय किसानों के प्रशिक्षण और मार्गदर्शन की CBDT से अधिसूचित परियोजना चलाता है, वह पुरानी व्यवस्था में उस पर हुआ ख़र्च, ज़मीन और इमारतों को छोड़कर, घटा सकता है।"),
    ("Under section 35CCC (now section 47(1)(a)), a business that spends on an agricultural extension project, one for the training, education and guidance of farmers, deducts that spending, except the cost of land or buildings, in the year it is spent. The project needs the prior approval of the Ministry of Agriculture and Farmers Welfare and a CBDT notification, and is for projects expected to cost more than ₹25 lakh. It is not in the new regime.",
     "धारा 35CCC (अब धारा 47(1)(a)) के तहत, जो व्यवसाय कृषि विस्तार परियोजना पर, यानी किसानों के प्रशिक्षण, शिक्षा और मार्गदर्शन की परियोजना पर, ख़र्च करता है, वह उस ख़र्च को, ज़मीन या इमारत की लागत छोड़कर, उसी साल घटा सकता है जिस साल ख़र्च हुआ। परियोजना के लिए कृषि एवं किसान कल्याण मंत्रालय की पहले से मंज़ूरी और CBDT की अधिसूचना चाहिए, और यह उन परियोजनाओं के लिए है जिनकी लागत ₹25 lakh से ज़्यादा होने की उम्मीद हो। यह नई व्यवस्था में नहीं है।"),
    ("A farmers' co-operative? How a society deducts its farm, dairy and marketing profit",
     "किसानों की सहकारी समिति? समिति अपनी खेती, डेयरी और विपणन का मुनाफ़ा कैसे घटाती है"),
    ("Agricultural income: how it changes your tax", "कृषि आय: इससे आपका कर कैसे बदलता है"),
    ("Check the project", "परियोजना जाँचें"),
    ("It must be for the training, education and guidance of farmers, and the spending on it, leaving out land and buildings, must be expected to be more than ₹25,00,000 (rule 37).",
     "यह किसानों के प्रशिक्षण, शिक्षा और मार्गदर्शन के लिए होनी चाहिए, और इस पर ख़र्च, ज़मीन और इमारतें छोड़कर, ₹25,00,000 से ज़्यादा होने की उम्मीद होनी चाहिए (नियम 37)।"),
    ("Get the Ministry’s approval first", "पहले मंत्रालय की मंज़ूरी लें"),
    ("The Ministry of Agriculture and Farmers Welfare must approve the project and the amount to be spent before you start.",
     "शुरू करने से पहले कृषि एवं किसान कल्याण मंत्रालय को परियोजना और ख़र्च होने वाली रक़म को मंज़ूरी देनी होगी।"),
    ("Apply to the CBDT before you start", "शुरू करने से पहले CBDT को आवेदन करें"),
    ("Send Form No. 20 to the Member (IT), CBDT, with the Ministry’s letter, a note on the project and the expected costs and finish date. A notification in Form No. 21 covers the project for up to three tax years, and can be renewed.",
     "फ़ॉर्म नंबर 20, CBDT के सदस्य (IT) को भेजें, साथ में मंत्रालय का पत्र, परियोजना पर एक नोट, और अनुमानित लागत व पूरा होने की तारीख़। फ़ॉर्म नंबर 21 में अधिसूचना परियोजना को तीन कर वर्षों तक कवर करती है, और उसे नया कराया जा सकता है।"),
    ("Keep separate, audited books", "अलग, ऑडिट किए हुए खाते रखें"),
    ("Keep the project’s accounts apart and have an accountant audit them. By the return due date, send the Commissioner the audited accounts, the amount claimed, a note on the project and a certificate from the Ministry that the project is genuine (rule 38).",
     "परियोजना का हिसाब अलग रखें और किसी अकाउंटेंट से उसका ऑडिट करवाएँ। रिटर्न की नियत तारीख़ तक कमिश्नर को ऑडिट किया हिसाब, दावे की रक़म, परियोजना पर एक नोट और मंत्रालय का यह प्रमाणपत्र भेजें कि परियोजना असली है (नियम 38)।"),
    ("Deduct the year’s spending on the project, less what farmers paid you and anything reimbursed to you, as a business expense of that year.",
     "परियोजना पर साल का ख़र्च, किसानों से मिली रक़म और आपको लौटाई गई रक़म घटाकर, उस साल के व्यवसाय ख़र्च के रूप में घटाएँ।"),
    ("The Ministry of Agriculture and Farmers Welfare’s approval letter", "कृषि एवं किसान कल्याण मंत्रालय का मंज़ूरी पत्र"),
    ("The CBDT’s notification of the project (Form No. 21)", "परियोजना की CBDT अधिसूचना (फ़ॉर्म नंबर 21)"),
    ("The project’s audited accounts and the Ministry’s certificate for the year", "परियोजना का ऑडिट किया हिसाब और साल के लिए मंत्रालय का प्रमाणपत्र"),
    ("Old regime only: section 202(2)(a)(xi) leaves it out of the new regime. A company or co-operative society that opts for one of the lower optional rates loses it too (section 205(1)(d)).",
     "सिर्फ़ पुरानी व्यवस्था: धारा 202(2)(a)(xi) इसे नई व्यवस्था से बाहर रखती है। जो कंपनी या सहकारी समिति कम वैकल्पिक दरों में से कोई चुनती है, वह भी इसे खो देती है (धारा 205(1)(d))।"),
    ("The same spending can’t be deducted again under any other section, in that year or any other (section 47(2)).",
     "यही ख़र्च किसी दूसरी धारा में, उस साल या किसी और साल, दोबारा नहीं घटाया जा सकता (धारा 47(2))।"),
    ("You can’t charge farmers more than the notification allows or take any other benefit from the project; if you do, the CBDT can cancel the notification.",
     "आप किसानों से अधिसूचना में तय रक़म से ज़्यादा नहीं ले सकते और परियोजना से कोई और फ़ायदा नहीं ले सकते; ऐसा किया तो CBDT अधिसूचना रद्द कर सकता है।"),
    ("We could not find a public list of projects the CBDT has notified under the new section; ask the CBDT or your CA whether yours is.",
     "नई धारा में CBDT की अधिसूचित परियोजनाओं की कोई सार्वजनिक सूची हमें नहीं मिली; CBDT या अपने CA से पूछें कि आपकी परियोजना उसमें है या नहीं।"),
    ("Income-tax Act, 2025: section 47(1)(a) and (2), agricultural extension project (Gazette page 80); section 202(2)(a)(xi), not in the new regime (Gazette page 227); section 205(1)(d) (Gazette page 230)",
     "आयकर अधिनियम, 2025: धारा 47(1)(a) और (2), कृषि विस्तार परियोजना (राजपत्र पृष्ठ 80); धारा 202(2)(a)(xi), नई व्यवस्था में नहीं (राजपत्र पृष्ठ 227); धारा 205(1)(d) (राजपत्र पृष्ठ 230)"),
    ("Income-tax Rules, 2026, rules 37 and 38: approval and conditions for agricultural extension projects, Forms No. 20 and 21 (PDF, e-filing portal)",
     "आयकर नियम, 2026, नियम 37 और 38: कृषि विस्तार परियोजनाओं की मंज़ूरी और शर्तें, फ़ॉर्म नंबर 20 और 21 (PDF, ई-फ़ाइलिंग पोर्टल)"),
]

E, P = pairs(COMMON + NAMES + PAGE)
P = P + SHARED_P
