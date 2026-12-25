

# ==== Manipuri: the text that "Copy result" and "Share on WhatsApp" send (tools.js text0(), each calculator's share) ====
# The copied text has no tags, so every pattern and entry with <em> also gets a twin without it (__init__.py _plain_p()).
from tools.i18n.rx import EM, EM2  # noqa: E402
P[:0] = [
    (r"^Worked on tax year (\d{4}-\d{2})\. (\S+)$", R("Teks chahi $1~gi hisaab. $2")),
    (r"^Worked on tax year (\d{4}-\d{2})\.$", R("Teks chahi $1~gi hisaab.")),
    (r"^My income tax for (\d{4}-\d{2}): " + A + r" in the (new|old) regime, " + A + r" less than the other\.$",
     R("$1~gidamak eigi inkam teks: $3 rejimda $2, atoppa adudagi $4 hanthana.")),
    (r"^My income tax for (\d{4}-\d{2}): " + A + r"\.$", R("$1~gidamak eigi inkam teks: $2.")),
    (r"^My income tax for (\d{4}-\d{2}) in the (new|old) regime: " + A + r"\.$", R("$1~gidamak eigi inkam teks, $2 rejimda: $3.")),
    (r"^My income tax for (\d{4}-\d{2}): " + A + r" to pay\.$", R("$1~gidamak eigi inkam teks: $2 pinaba lemli.")),
    (r"^My income tax for (\d{4}-\d{2}): nothing to pay or get back\.$", R("$1~gidamak eigi inkam teks: pinaba nattraga hanna phangba amata leite.")),
    (r"^My estimated income tax refund for (\d{4}-\d{2}): " + A + r"\.$", R("$1~gidamak eigi khanba inkam teks riphand: $2.")),
    (r"^My tax-free HRA for (\d{4}-\d{2}): " + A + r" a year\.$", R("$1~gidamak eigi teks leitaba HRA: chahi amada $2.")),
    (r"^My in-hand salary on a CTC of " + A + r": about " + A + r" a month\.$",
     R("CTC $1~da eigi khutta phangba selaari: thaa amada $2 khara.")),
    (r"^I can still save " + A + r" in tax before 31 March with the old regime\. Check yours:$",
     R("Ariba rejimda 31 maarchki mamangda eina houjiksu teks $1 hanthahanba yaai. Nahaakki yengsinbiyu:")),
    (r"^(.+): my advance tax for (\d{4}-\d{2})\.$", R("$1: $2~gidamak eigi edbhaans teks.")),
    (r"^Tax on these sales: " + EM + A + EM2 + r"$", R("Yonba asisinggi teks: $1$2$3")),
    (r"^A net capital loss of " + EM + A + EM2 + r"$", R("Net kyaapital mangba: $1$2$3")),
    (r"^No more TDS: you are " + EM + A + EM2 + r" over$", R("Henna TDS leite: nahaakna $1$2$3 henna pikhre")),
    (r"^Tax year " + EM + r"(\d{4}-\d{2})" + EM2 + r", under the Income-tax Act, 2025$", R("Teks chahi $1$2$3, «Income-tax Act, 2025»~gi makhada")),
    (r"^Financial year (\d{4}-\d{2}): " + EM + r"assessment year (\d{4}-\d{2})" + EM2 + r", under the Income-tax Act, 1961$",
     R("Phainaans chahi $1: $2asesment chahi $3$4, «Income-tax Act, 1961»~gi makhada")),
    # the print sheet (site.js TB.printSummary) and the year picker, which the shared scripts write in English
    (r"^Printed on " + D + r"$", R("Print toukhiba tarik: $1")),
    (r"^Information, not advice\. Not an official computation or form\. Made with TaxBachat on " + D + r"; figures for tax year (\d{4}-\d{2})\.$",
     R("Paojel khak oire, paotak natte. Masi sarkaargi hisaab nattraga phom natte. TaxBachat~na $1~da semkhiba; masingsing teks chahi $2~gidamakni.")),
    (r"^Information, not advice\. Not an official computation or form\. Made with TaxBachat on " + D + r"\.$",
     R("Paojel khak oire, paotak natte. Masi sarkaargi hisaab nattraga phom natte. TaxBachat~na $1~da semkhiba.")),
    (r"^(\d{4}-\d{2}) \(file now\)$", R("$1 (houjik ritarn phaail toubiyu)")),
    # a "label: value" line whose label itself has a colon (the first ": " is not the label's end)
    (r"^((?:PPF|Sukanya): [^:]+): (.+)$", "$1: $2"),
    (r"^(Your co-owner’s share: (?:interest|principal)): (.+)$", "$1: $2"),
]
# ==== end Manipuri copy and WhatsApp text ====
