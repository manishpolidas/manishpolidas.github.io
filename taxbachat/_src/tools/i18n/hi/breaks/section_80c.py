"""Hindi break page hi/section-80c/ (data/savings.py), and what every page of the savings chunk shares: the helper
Book (each page file of this chunk builds its E, W, P with it) and the words build.py's build_break() puts around a
break page (facts, headings, questions, the side panel, the year-end and deadline lines, what mylist.js and site.js
write). Figures are never typed into a pattern: Book.t() turns each number of the English sentence into a capture,
so the Hindi gets whatever figure the English page has."""
import re

_NUM = re.compile(r"(?<![A-Za-z\d])\d+(?:,\d+)*(?:\.\d+)?(?![A-Za-z\d])")
_CAP = r"(\d+(?:,\d+)*(?:\.\d+)?)"
_SPECIAL = set(".^$*+?{}[]|()\\/")


def _esc(s):
    return "".join("\\" + c if c in _SPECIAL else c for c in s)


def nw(t):
    """As build.py nw(): the last two words kept on one line (a no-break space) when the last word is short."""
    i = t.rfind(" ")
    return t if i < 0 or len(t) - i > 12 else t[:i] + "\u00a0" + t[i + 1:]


class Book:
    """E, W, P for one page. t(en, hi): an exact entry when en has no number, else a pattern whose captures are en's
    numbers (a repeated number is a back-reference); each number in hi must be one of en's and becomes its $n (one
    that is part of a word in en, such as the 5 of "5th", is left as it is)."""

    def __init__(self):
        self.E, self.W, self.P = {}, {}, []

    def t(self, en, hi):
        toks = list(_NUM.finditer(en))
        if not toks:
            self.E[en] = hi
            return
        vals, rx, pos = [], "^", 0
        for m in toks:
            rx += _esc(en[pos:m.start()])
            v = m.group(0)
            if v in vals:
                rx += "\\%d" % (vals.index(v) + 1)
            else:
                vals.append(v)
                rx += _CAP
            pos = m.end()
        rx += _esc(en[pos:]) + "$"
        assert len(vals) <= 9, en

        def sub(m):
            if m.group(0) not in vals and re.search(r"(?<![\d,.])" + re.escape(m.group(0)) + r"(?![\d,.])", en):
                return m.group(0)  # part of a word in the English ("5th", "10(11A)"): it stays as it is
            if m.group(0) not in vals:
                raise ValueError(f"{m.group(0)!r} is not in the English: {en}")
            return "$%d" % (vals.index(m.group(0)) + 1)

        self.P.append((rx, _NUM.sub(sub, hi)))

    def name(self, en, hi):
        """A break's name, also as its <h1> (build.py nw())."""
        self.t(en, hi)
        if nw(en) != en:
            self.t(nw(en), nw(hi))

    def who(self, en):
        """The "For" fact: a list of build.py's WHO labels."""
        self.E[en] = ", ".join(WHO[x] for x in en.split(", "))

    def rx(self, regex, tpl):
        self.P.append((regex, tpl))

    def all(self, d):
        for k, v in d.items():
            self.t(k, v)

    def names(self, d):
        for k, v in d.items():
            self.name(k, v)


WHO = {"Salaried": "वेतनभोगी", "Government job": "सरकारी नौकरी", "Self-employed": "स्वरोज़गार", "Parent": "माता-पिता",
       "Home loan": "गृह ऋण", "Investor": "निवेशक", "Senior citizen": "वरिष्ठ नागरिक"}
_DATE = r"(\d+ [A-Z][a-z]+ \d{4})"
_YEAR = r"(\d{4}-\d\d)"
_MON = {"Jan": "जनवरी", "Feb": "फ़रवरी", "Mar": "मार्च", "Apr": "अप्रैल", "May": "मई", "Jun": "जून", "Jul": "जुलाई",
        "Aug": "अगस्त", "Sep": "सितंबर", "Oct": "अक्टूबर", "Nov": "नवंबर", "Dec": "दिसंबर"}

_ = Book()

# ---- shared by every break page (build.py build_break, facts, ask_box, dl_answer_html, year_end_note)
_.rx(r"^(.+): what it saves in " + _YEAR + r" \| TaxBachat$", "$1: $2 में कितनी बचत | TaxBachat")
_.rx(r"^(.+): what it saves in " + _YEAR + r"$", "$1: $2 में कितनी बचत")
_.rx(r"^(.+) \| TaxBachat$", "$1 | TaxBachat")
_.rx(r"^(.+), at the (\d+)% slab plus (\d+)% cess, before surcharge\. Number (\d+) of the (\d+) with a figure\.$",
     "$1, $2% स्लैब और $3% उपकर (cess) पर, अधिभार (surcharge) से पहले। आँकड़े वाली $5 छूटों में यह $4वें नंबर पर है।")
_.rx(r"^Up to (₹[\d,]+) a year (.+), at the (\d+)% slab plus (\d+)% cess\. The sum: (₹[\d,]+ × [\d.]+%), the \3% slab "
     r"plus \4% cess = \1\. In the (\d+)% slab it would be (₹[\d,]+), and in the (\d+)% slab (₹[\d,]+), or nothing if the "
     r"rebate already clears your tax\. What it saves you depends on your income and the rest of your return\.$",
     "साल में $1 तक: $2, $3% स्लैब और $4% उपकर पर। हिसाब: $5, यानी $3% स्लैब और $4% उपकर = $1। $6% स्लैब में यह $7 होता, "
     "और $8% स्लैब में $9, या कुछ भी नहीं, अगर छूट (rebate) से आपका टैक्स पहले ही शून्य हो जाता है। असल बचत आपकी आय और "
     "रिटर्न की बाक़ी बातों पर निर्भर है।")
_.rx(r"^For tax year " + _YEAR + r": (.+), and (.+)\.$", "कर वर्ष $1 के लिए: $2, और $3।")
_.rx(r"^worth up to (₹[\d,]+) a year$", "साल में $1 तक का फ़ायदा")
_.rx(r"^the deadline is " + _DATE + r"$", "अंतिम तारीख़ $1 है")
_.W.update({
    "you can act on it any time in the year": "साल में कभी भी इस पर क़दम उठा सकते हैं",
    "it saves tax later rather than this year": "यह इस साल नहीं, बाद में टैक्स बचाता है",
    "what it is worth depends on your numbers": "इसका फ़ायदा आपके आँकड़ों पर निर्भर है",
    "it comes with a sale, a job change or retirement": "यह किसी बिक्री, नौकरी बदलने या रिटायरमेंट के साथ आता है",
})
_.rx(r"^Tax year " + _YEAR + r" ended on " + _DATE + r"\. The same steps apply for " + _YEAR + r", by " + _DATE + r"\.$",
     "कर वर्ष $1, $2 को ख़त्म हो गया। $3 के लिए भी यही क़दम हैं, $4 तक।")
_.rx(r"^" + _DATE + r", the last day of tax year " + _YEAR + r"\. What you pay or invest after it counts for next year\.$",
     "$1, कर वर्ष $2 का आख़िरी दिन। इसके बाद जो भरें या निवेश करें, वह अगले साल में गिना जाता है।")
_.rx(r"^" + _DATE + r", the last day of tax year " + _YEAR + r", has passed\. The same steps apply for " + _YEAR + r", by "
     + _DATE + r"\.$", "$1, यानी कर वर्ष $2 का आख़िरी दिन, बीत चुका है। $3 के लिए भी यही क़दम हैं, $4 तक।")
_.rx(r"^None of its own\. You claim it in your return for " + _YEAR + r", due " + _DATE + r" for most salaried people\.$",
     "इसकी अपनी कोई तारीख़ नहीं। आप इसे $1 के अपने रिटर्न में लेते हैं, जिसकी अंतिम तारीख़ ज़्यादातर वेतनभोगियों के लिए $2 है।")
_.rx(r"^Last checked against these on " + _DATE + r"\.$", "इन स्रोतों से आख़िरी बार $1 को मिलाया गया।")
_.rx(r"^Checked against the law on " + _DATE + r"\. Information, not advice\.$",
     "क़ानून से $1 को मिलाया गया। यह जानकारी है, सलाह नहीं।")
_.rx(r"^How much can it save in " + _YEAR + r"\?$", "$1 में इससे कितनी बचत हो सकती है?")
_.rx(r"^Under the Income-tax Act, 1961 it was (.+)\. Under the Income-tax Act, 2025, which applies from " + _DATE
     + r", it is (.+)\.$", "आयकर अधिनियम, 1961 में: $1। आयकर अधिनियम, 2025 में (जो $2 से लागू है): $3।")
_.rx(r"^Under the Income-tax Act, 2025, which applies from " + _DATE + r", it is (.+)\.$",
     "आयकर अधिनियम, 2025 में (जो $1 से लागू है): $2।")
_.rx(r"^By (\d+) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)$", "$1 $2 तक")
_.rx(r"^Add (\d+) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) to my calendar$", "$1 $2 को अपने कैलेंडर में जोड़ें")
_.W.update(_MON)
_.rx(r"^(\d+) days left$", "$1 दिन बाकी")
_.E.update({
    "1 day left": "1 दिन बाकी", "Today is the last day": "आज आख़िरी दिन है", "Closed for this year": "इस साल के लिए बंद",
    "Old regime only": "सिर्फ़ पुरानी व्यवस्था", "Works in both regimes": "दोनों व्यवस्थाओं में",
    "New regime only": "सिर्फ़ नई व्यवस्था", "Old regime only.": "सिर्फ़ पुरानी व्यवस्था।",
    "Most it saves, a year": "साल में ज़्यादा से ज़्यादा बचत", "Most it saves": "ज़्यादा से ज़्यादा बचत",
    "on your own numbers.": "आपके अपने आँकड़ों पर।",
    "Kind": "किस तरह की", "Done by": "कौन करता है", "Deadline": "अंतिम तारीख़", "For": "किसके लिए",
    "Check it at": "यहाँ जाँचें", "Regime": "व्यवस्था",
    "Tax-free later": "बाद में टैक्स-फ़्री", "Tax-free income": "टैक्स-फ़्री आय", "Depends": "निर्भर है",
    "None of its own": "अपनी कोई नहीं", "Any time": "कभी भी", "Ended": "ख़त्म",
    "How to do it": "कैसे करें", "What you need": "क्या चाहिए", "Watch out for": "ध्यान रखें", "Sources": "स्रोत",
    "Questions": "सवाल", "Related breaks": "मिलती-जुलती छूटें",
    "Work out your own figure:": "अपना आँकड़ा निकालें:", "Related tools:": "जुड़े हुए टूल:",
    "What is the deadline?": "अंतिम तारीख़ क्या है?", "Does it work in the new regime?": "क्या यह नई व्यवस्था में मिलता है?",
    "Who is it for?": "यह किसके लिए है?", "Who does it?": "इसे कौन करता है?", "Where is it in the law?": "क़ानून में यह कहाँ है?",
    "Yes. It works in both the old and the new regime.": "हाँ। यह पुरानी और नई, दोनों व्यवस्थाओं में मिलता है।",
    "No. It only works if you choose the old regime for the year.": "नहीं। यह तभी मिलता है जब आप उस साल पुरानी व्यवस्था चुनें।",
    "Yes, and only there: it does not apply in the old regime.": "हाँ, और सिर्फ़ वहीं: पुरानी व्यवस्था में यह लागू नहीं होता।",
    "You do, on your own return or with your own accounts.": "आप ख़ुद, अपने रिटर्न में या अपने खातों से।",
    "Your employer, through payroll; you ask HR or declare it.": "आपका नियोक्ता, पेरोल के ज़रिए; आप HR से कहते हैं या इसकी घोषणा करते हैं।",
    "It depends on your numbers.": "यह आपके आँकड़ों पर निर्भर है।",
    "It has no calendar date: it comes with a sale, a job change or retirement. Where there is a time limit, the steps say how long you have.":
        "इसकी कोई तय तारीख़ नहीं: यह किसी बिक्री, नौकरी बदलने या रिटायरमेंट के साथ आता है। जहाँ समय-सीमा है, वहाँ ऊपर के क़दम बताते हैं कि आपके पास कितना समय है।",
    "Asking HR or payroll?": "HR या पेरोल से पूछ रहे हैं?",
    "Three questions to ask before the year ends:": "साल ख़त्म होने से पहले पूछने के तीन सवाल:",
    "Is it in our salary structure, and can I opt in?": "क्या यह हमारे वेतन ढाँचे में है, और क्या मैं इसे चुन सकता हूँ?",
    "Some perks need the company to offer them first.": "कुछ सुविधाएँ तभी मिलती हैं जब कंपनी पहले उन्हें दे।",
    "When is the proof window, and what proof do you need?": "सबूत कब तक देने हैं, और कौन-से सबूत चाहिए?",
    "Usually January to March; miss it and you claim it in your return instead.": "आम तौर पर जनवरी से मार्च; चूक जाएँ तो रिटर्न में दावा करें।",
    "Will it show on my Form 130?": "क्या यह मेरे Form 130 में दिखेगा?",
    "That is the old Form 16; your return should match it.": "यह पुराना Form 16 है; आपका रिटर्न इससे मेल खाना चाहिए।",
    "Have your agent do it": "अपने AI एजेंट से करवाएँ",
    "Claude, ChatGPT or your own assistant checks it against your ITR and Form 130, takes you through each step and writes what you need to send.":
        "Claude, ChatGPT या आपका अपना असिस्टेंट इसे आपके ITR और Form 130 से मिलाता है, हर क़दम पर साथ चलता है और जो भेजना है वह लिख देता है।",
    "Copy the prompt": "प्रॉम्प्ट कॉपी करें", "Open in Claude": "Claude में खोलें", "Open in ChatGPT": "ChatGPT में खोलें",
    "Or": "या", ", or": ", या", "copy its rules as Markdown": "इसके नियम Markdown में कॉपी करें", "open them": "उन्हें खोलें",
    "for an agent that reads links.": "उस एजेंट के लिए जो लिंक पढ़ता है।",
    "Keep track of it": "इसका ध्यान रखें",
    "Save it to a list in this browser and add its deadline to your calendar. No sign-up.":
        "इसे इसी ब्राउज़र की सूची में सहेजें और इसकी अंतिम तारीख़ अपने कैलेंडर में जोड़ें। साइन-अप की ज़रूरत नहीं।",
    "Save it to a list in this browser. No sign-up.": "इसे इसी ब्राउज़र की सूची में सहेजें। साइन-अप की ज़रूरत नहीं।",
    "Save to my list": "मेरी सूची में सहेजें", "Saved to my list": "मेरी सूची में सहेजा गया",
    "Share on WhatsApp": "WhatsApp पर भेजें",
    "Report a mistake": "ग़लती बताएँ",
    "Something wrong or out of date? Open an issue on GitHub with what you found and a link to the rule. Issues are public.":
        "कुछ ग़लत या पुराना लगा? GitHub पर एक issue खोलें: आपको क्या मिला, और नियम का लिंक। Issues सबको दिखते हैं।",
    "Report it on GitHub": "GitHub पर बताएँ",
    "Where are you with this break?": "इस छूट में आप कहाँ तक पहुँचे?",
    "Applied": "ले लिया", "Not applicable": "लागू नहीं", "Interested": "दिलचस्पी है",
    "Your PRAN": "आपका PRAN", "Check you qualify": "देखें कि आप योग्य हैं",
    "Copied": "कॉपी हो गया", "Copy didn’t work here": "यहाँ कॉपी नहीं हो पाया",
    # source names (config.SOURCES) and reference titles that several pages share
    "Income-tax e-filing portal": "आयकर ई-फ़ाइलिंग पोर्टल", "National Savings Institute": "राष्ट्रीय बचत संस्थान (NSI)",
    "Reserve Bank of India": "भारतीय रिज़र्व बैंक", "Income Tax Department": "आयकर विभाग",
    "e-Filing portal: help on income tax returns": "ई-फ़ाइलिंग पोर्टल: आयकर रिटर्न पर मदद",
    "National Savings Institute: small savings schemes": "राष्ट्रीय बचत संस्थान: छोटी बचत योजनाएँ",
    "National Savings Institute: interest rates": "राष्ट्रीय बचत संस्थान: ब्याज दरें",
    "PFRDA: National Pension System": "PFRDA: राष्ट्रीय पेंशन प्रणाली (NPS)",
    "EPFO: member services": "EPFO: सदस्य सेवाएँ",
    "Income-tax Act, 2025: section 123 (deductions for life insurance, provident fund and similar)":
        "आयकर अधिनियम, 2025: धारा 123 (जीवन बीमा, भविष्य निधि और ऐसी ही कटौतियाँ)",
    "Income-tax Act, 2025: Schedule XV (payments that qualify under section 123)":
        "आयकर अधिनियम, 2025: Schedule XV (धारा 123 में गिने जाने वाले भुगतान)",
    "Income-tax Act, 2025: section 124 (NPS contributions)": "आयकर अधिनियम, 2025: धारा 124 (NPS में योगदान)",
    # the law sentence's pieces and the facts' section lines (several pages)
    "section 80C": "धारा 80C", "section 123": "धारा 123", "section 124": "धारा 124", "section 80CCC": "धारा 80CCC",
    "section 80CCD(1B)": "धारा 80CCD(1B)", "section 80CCD(4)": "धारा 80CCD(4)",
    "Section 80C": "धारा 80C", "Section 123": "धारा 123", "Section 124": "धारा 124", "Section 80CCC": "धारा 80CCC",
    "Section 80CCD(1B)": "धारा 80CCD(1B)", "Section 80CCD(4)": "धारा 80CCD(4)",
    "Section 11 and Schedule II": "धारा 11 और Schedule II", "section 11 and Schedule II": "धारा 11 और Schedule II",
    "It shares the ₹1.5 lakh 80C limit with everything else.": "यह ₹1.5 लाख की 80C सीमा बाक़ी सब के साथ बाँटता है।",
    "The 80C part is old regime only.": "80C वाला हिस्सा सिर्फ़ पुरानी व्यवस्था में है।",
    # the "Who is it for?" answers
    "Parents.": "माता-पिता।", "Salaried people.": "वेतनभोगी लोग।", "Government employees.": "सरकारी कर्मचारी।",
    "Senior citizens.": "वरिष्ठ नागरिक।",
    "Salaried people and government employees.": "वेतनभोगी लोग और सरकारी कर्मचारी।",
    "Salaried people and senior citizens.": "वेतनभोगी लोग और वरिष्ठ नागरिक।",
    "Salaried people, government employees and the self-employed and business owners.":
        "वेतनभोगी लोग, सरकारी कर्मचारी, और स्वरोज़गार वाले व कारोबारी।",
    "Salaried people, government employees and senior citizens.": "वेतनभोगी लोग, सरकारी कर्मचारी और वरिष्ठ नागरिक।",
    "Salaried people, government employees, senior citizens and parents.":
        "वेतनभोगी लोग, सरकारी कर्मचारी, वरिष्ठ नागरिक और माता-पिता।",
    "Salaried people, investors and senior citizens.": "वेतनभोगी लोग, निवेशक और वरिष्ठ नागरिक।",
    "Salaried people, senior citizens and investors.": "वेतनभोगी लोग, वरिष्ठ नागरिक और निवेशक।",
    "Salaried people, the self-employed and business owners and senior citizens.":
        "वेतनभोगी लोग, स्वरोज़गार वाले व कारोबारी, और वरिष्ठ नागरिक।",
    "Salaried people, the self-employed and business owners, investors and parents.":
        "वेतनभोगी लोग, स्वरोज़गार वाले व कारोबारी, निवेशक और माता-पिता।",
    "Salaried people, investors and the self-employed and business owners.":
        "वेतनभोगी लोग, निवेशक, और स्वरोज़गार वाले व कारोबारी।",
    "Salaried people, parents and the self-employed and business owners.":
        "वेतनभोगी लोग, माता-पिता, और स्वरोज़गार वाले व कारोबारी।",
    "Homeowners and home-loan borrowers and salaried people.": "घर के मालिक व गृह ऋण लेने वाले, और वेतनभोगी लोग।",
    "Senior citizens and homeowners and home-loan borrowers.": "वरिष्ठ नागरिक, और घर के मालिक व गृह ऋण लेने वाले।",
    "Salaried people, government employees, the self-employed and business owners, parents and homeowners and home-loan borrowers.":
        "वेतनभोगी लोग, सरकारी कर्मचारी, स्वरोज़गार वाले व कारोबारी, माता-पिता, और घर के मालिक व गृह ऋण लेने वाले।",
    # calculators and tools these pages link to
    "PPF and Sukanya keep-alive checker": "PPF और सुकन्या खाता चालू रखें", "NPS Vatsalya calculator": "NPS वात्सल्य कैलकुलेटर",
    "NSC calculator": "NSC कैलकुलेटर", "Tax-saver lock-in and maturity tracker": "टैक्स-सेवर लॉक-इन और परिपक्वता ट्रैकर",
    "Tax-saving plan": "टैक्स बचत की योजना", "Life insurance cover calculator": "जीवन बीमा कवर कैलकुलेटर",
    "Retirement corpus calculator": "रिटायरमेंट कोष कैलकुलेटर", "EPF withdrawal tax calculator": "EPF निकासी टैक्स कैलकुलेटर",
    "EPF calculator": "EPF कैलकुलेटर", "Employer NPS calculator": "नियोक्ता NPS कैलकुलेटर", "NPS calculator": "NPS कैलकुलेटर",
    "TDS for the rest of the year": "साल के बाक़ी महीनों का TDS", "Atal Pension Yojana calculator": "अटल पेंशन योजना कैलकुलेटर",
    "SIP calculator with step-up and tax": "स्टेप-अप और टैक्स के साथ SIP कैलकुलेटर", "ELSS calculator": "ELSS कैलकुलेटर",
    "FD vs debt fund vs arbitrage fund calculator": "FD बनाम डेट फ़ंड बनाम आर्बिट्राज फ़ंड कैलकुलेटर",
    "Deduction checker": "कटौती जाँचें", "Education cost planner": "पढ़ाई के ख़र्च की योजना", "EMI calculator": "EMI कैलकुलेटर",
    "Home loan prepayment calculator": "गृह ऋण प्रीपेमेंट कैलकुलेटर", "Rent vs buy calculator": "किराया बनाम ख़रीद कैलकुलेटर",
    "SCSS calculator": "SCSS कैलकुलेटर", "Payslip checker": "सैलरी स्लिप जाँचें", "Two employers tax calculator": "दो नियोक्ता टैक्स कैलकुलेटर",
    "Last-minute tax saver before 31 March": "31 मार्च से पहले आख़िरी समय की टैक्स बचत",
    "Is my life insurance payout taxable?": "क्या मेरे जीवन बीमा की रकम पर टैक्स लगेगा?",
})
# names of the breaks these pages list under "Related breaks", and of this chunk's own pages
_.names({
    "Section 80C, up to ₹1.5 lakh": "धारा 80C, ₹1.5 लाख तक",
    "Public Provident Fund (PPF)": "पब्लिक प्रॉविडेंट फ़ंड (PPF)",
    "ELSS tax-saving mutual funds": "ELSS टैक्स बचत म्यूचुअल फ़ंड",
    "Sukanya Samriddhi for a daughter": "बेटी के लिए सुकन्या समृद्धि",
    "National Savings Certificate (NSC)": "राष्ट्रीय बचत पत्र (NSC)",
    "Five-year tax-saver fixed deposit": "पाँच साल की टैक्स-सेवर FD",
    "Life insurance premiums": "जीवन बीमा प्रीमियम",
    "Children’s tuition fees": "बच्चों की ट्यूशन फ़ीस",
    "Home-loan principal, stamp duty and registration": "गृह ऋण का मूलधन, स्टांप ड्यूटी और रजिस्ट्री",
    "Senior Citizens’ Savings Scheme (SCSS)": "वरिष्ठ नागरिक बचत योजना (SCSS)",
    "EPF and voluntary PF (VPF)": "EPF और स्वैच्छिक PF (VPF)",
    "NPS: an extra ₹50,000 over 80C": "NPS: 80C के ऊपर ₹50,000 और",
    "NPS Vatsalya for your children": "बच्चों के लिए NPS वात्सल्य",
    "NPS lump sum at retirement": "रिटायरमेंट पर NPS की एकमुश्त रकम",
    "NPS partial withdrawal": "NPS से आंशिक निकासी",
    "EPF withdrawal after five years": "पाँच साल बाद EPF निकासी",
    "Move your EPF when you change jobs": "नौकरी बदलने पर अपना EPF ट्रांसफ़र करें",
    "Reverse mortgage for seniors": "वरिष्ठ नागरिकों के लिए रिवर्स मॉर्गेज",
    "Superannuation fund payouts at retirement or on death": "रिटायरमेंट या मृत्यु पर सुपरएनुएशन फ़ंड की रकम",
    "Unified Pension Scheme lump sums at retirement": "रिटायरमेंट पर यूनिफ़ाइड पेंशन स्कीम की एकमुश्त रकम",
    "NPS paid to a nominee on the subscriber’s death": "सब्सक्राइबर की मृत्यु पर नॉमिनी को मिला NPS",
    "General Provident Fund (GPF) for government staff": "सरकारी कर्मचारियों का सामान्य भविष्य निधि (GPF)",
    "NPS Tier II Tax Saver for central government staff": "केंद्रीय सरकारी कर्मचारियों के लिए NPS Tier II टैक्स सेवर",
    "Pension plans from LIC and other insurers (old 80CCC)": "LIC और दूसरे बीमाकर्ताओं के पेंशन प्लान (पुराना 80CCC)",
    "Your employer’s EPF contribution": "आपके नियोक्ता का EPF योगदान",
    "A joint home loan doubles the limits": "साझा गृह ऋण से सीमाएँ दोगुनी",
    "Home loan interest on the home you live in": "जिस घर में आप रहते हैं, उसके गृह ऋण का ब्याज",
    "Home loan interest on a loan from family or friends": "परिवार या दोस्तों से लिए ऋण का ब्याज",
    "₹50,000 of deposit interest for seniors": "वरिष्ठ नागरिकों के लिए जमा ब्याज पर ₹50,000",
    "Higher tax-free limit for seniors in the old regime": "पुरानी व्यवस्था में वरिष्ठ नागरिकों की ऊँची टैक्स-फ़्री सीमा",
    "No return at 75 with only pension and bank interest": "75 की उम्र पर सिर्फ़ पेंशन और बैंक ब्याज हो तो रिटर्न नहीं",
    "No advance tax for seniors without business income": "कारोबारी आय न हो तो वरिष्ठ नागरिकों पर अग्रिम कर नहीं",
    "No TDS on a senior’s interest up to ₹1 lakh": "वरिष्ठ नागरिक के ₹1 लाख तक के ब्याज पर TDS नहीं",
    "Free schooling for your children through your employer": "नियोक्ता के ज़रिए बच्चों की मुफ़्त पढ़ाई",
    "₹1,500 off each child’s income clubbed with yours": "आपकी आय में जुड़ी हर बच्चे की आय से ₹1,500 कम",
    "Gifting money to grown-up children": "बड़े हो चुके बच्चों को पैसे तोहफ़े में देना",
})
_.all({
    # the basis of the dial and the answer to "How much can it save?" (data/savings.py basis)
    "on ₹1,50,000 under 80C (a shared limit), in the old regime": "₹1,50,000 पर, 80C के तहत (साझा सीमा), पुरानी व्यवस्था में",
    "on ₹1,50,000, under 80C (a shared limit)": "₹1,50,000 पर, 80C के तहत (साझा सीमा)",
    "on ₹1,50,000, the 80C limit": "₹1,50,000 पर, यानी 80C की पूरी सीमा",
    "on ₹50,000, over and above 80C (its own limit, not shared with 80C)":
        "₹50,000 पर, 80C के ऊपर (इसकी अपनी सीमा, 80C के साथ साझा नहीं)",
    "on ₹50,000, shared with your own NPS": "₹50,000 पर, आपके अपने NPS के साथ साझा",
})

# ---- section-80c
_.who("Salaried, Government job, Self-employed, Parent, Home loan")
_.all({
    "In the old regime, up to ₹1.5 lakh a year put into PPF, ELSS, EPF, life cover, tuition fees, home-loan principal and similar comes off your taxable income.":
        "पुरानी व्यवस्था में PPF, ELSS, EPF, जीवन बीमा, ट्यूशन फ़ीस, गृह ऋण के मूलधन और ऐसी ही चीज़ों में साल में ₹1.5 लाख तक लगाया पैसा आपकी कर-योग्य आय से घट जाता है।",
    "In the old regime, up to ₹1.5 lakh a year put into PPF, ELSS, EPF, life cover, children’s tuition fees, home-loan principal and similar comes off your taxable income.":
        "पुरानी व्यवस्था में PPF, ELSS, EPF, जीवन बीमा, बच्चों की ट्यूशन फ़ीस, गृह ऋण के मूलधन और ऐसी ही चीज़ों में साल में ₹1.5 लाख तक लगाया पैसा आपकी कर-योग्य आय से घट जाता है।",
    "Section 80C is the best-known deduction in India: one ₹1.5 lakh limit shared by a long list of savings and payments. It works only in the old regime. From tax year 2026-27 it is section 123 of the Income-tax Act, 2025, with the list in Schedule XV, and the ₹1.5 lakh limit is unchanged.":
        "धारा 80C भारत की सबसे जानी-मानी कटौती है: बचत और भुगतानों की लंबी सूची के लिए ₹1.5 लाख की एक ही सीमा। यह सिर्फ़ पुरानी व्यवस्था में मिलती है। कर वर्ष 2026-27 से यह आयकर अधिनियम, 2025 की धारा 123 है, सूची Schedule XV में है, और ₹1.5 लाख की सीमा नहीं बदली।",
    "Work out your 80C tax-saving plan": "अपनी 80C टैक्स बचत की योजना बनाएँ",
    "Add up what already counts": "जो पहले से गिना जा रहा है, उसे जोड़ें",
    "Your EPF contribution, life insurance premiums, children’s tuition fees and home-loan principal may fill much of the ₹1.5 lakh already.":
        "आपका EPF योगदान, जीवन बीमा प्रीमियम, बच्चों की ट्यूशन फ़ीस और गृह ऋण का मूलधन शायद ₹1.5 लाख का बड़ा हिस्सा पहले ही भर दें।",
    "Fill the gap by 31 March": "31 मार्च तक बाक़ी कमी पूरी करें",
    "PPF, ELSS, a tax-saver FD, NSC or Sukanya Samriddhi can top up what is left. Only money paid within the tax year counts.":
        "जो बचा है उसे PPF, ELSS, टैक्स-सेवर FD, NSC या सुकन्या समृद्धि से भरा जा सकता है। सिर्फ़ उसी कर वर्ष में भरा पैसा गिना जाता है।",
    "Give the proofs to your employer": "सबूत अपने नियोक्ता को दें",
    "Usually January to March, so less TDS is cut from your last few salaries.":
        "आम तौर पर जनवरी से मार्च के बीच, ताकि आख़िरी कुछ महीनों की सैलरी से कम TDS कटे।",
    "Or claim it in your return": "या रिटर्न में दावा करें",
    "Missed the office deadline? Choose the old regime in your ITR, filed by 31 July, and claim it there.":
        "दफ़्तर की तारीख़ निकल गई? 31 जुलाई तक भरे ITR में पुरानी व्यवस्था चुनें और वहीं दावा करें।",
    "Receipts or statements for each payment": "हर भुगतान की रसीद या स्टेटमेंट",
    "Form 130 (formerly Form 16), to see what payroll already counted": "Form 130 (पहले Form 16), यह देखने के लिए कि पेरोल ने पहले से क्या गिना है",
    "Old regime only: the new regime has no 80C.": "सिर्फ़ पुरानी व्यवस्था: नई व्यवस्था में 80C नहीं है।",
    "₹1.5 lakh is one limit for everything on the list, your own NPS contributions under 80CCD(1) (now section 124) and pension plans under 80CCC included.":
        "₹1.5 लाख सूची की हर चीज़ की एक ही सीमा है, जिसमें 80CCD(1) (अब धारा 124) के तहत आपका अपना NPS योगदान और 80CCC के तहत पेंशन प्लान भी शामिल हैं।",
})

E, W, P = _.E, _.W, _.P
