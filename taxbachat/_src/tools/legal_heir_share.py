"""Who inherits when a Hindu man dies without a will (round 86 D36, English only). Script: static/t/legal-heir.js. Tests: tests/legal_heir.json.

Read on India Code on 27 December 2026: Hindu Succession Act, 1956 (handle 496402, A1956-30.pdf, with Act 39 of 2005 and Act 34 of 2019 merged;
pages are the PDF's):
  2(1) Hindus, Buddhists, Jains, Sikhs and others not Muslim, Christian, Parsi or Jew; 2(2) not Scheduled Tribes unless notified (5).
  5(i) not property governed by the Indian Succession Act, 1925 through section 21 of the Special Marriage Act (7). 6 coparcenary property (7, 8).
  8 "firstly, upon the heirs, being the relatives specified in class I"; "secondly, if there is no heir of class I, then ... class II" (10).
  9 class I "shall take simultaneously and to the exclusion of all other heirs" (10).
  10 Rule 1 "The intestate's widow, or if there are more widows than one, all the widows together, shall take one share." Rule 2 "The surviving
    sons and daughters and the mother of the intestate shall each take one share." Rule 3 "The heirs in the branch of each pre-deceased son or
    each pre-deceased daughter of the intestate shall take between them one share." Rule 4(i) son's branch: "his widow (or widows together) and
    the surviving sons and daughters get equal portions; and the branch of his pre-deceased sons gets the same portion"; (ii) daughter's
    branch: "the surviving sons and daughters get equal portions" (10, 11).
  15, 16 a woman's property: another order, which can turn on where the property came from (11, 12); Kerala adds 15(2)(c).
  20 child in the womb (12). 22 first right to buy (13). 25 murderer, 26 convert's descendants, 27 (13). Schedule, class I and II (16).
Special Marriage Act, 1954 (handle 496400), 21: succession to the property of a person married under it "and to the property of the issue of such
marriage" goes by the Indian Succession Act; 21A: not where both are Hindu, Buddhist, Sikh or Jain (PDF pages 10, 11).
State laws found on India Code, first pages only: Goa Act 23 of 2016 (handle 553729), Sikkim Act 22 of 2008 (handle 596738).
The page stops for: a woman, another personal law, a will, joint or ancestral property, a State with its own law, a death before 9 September 2005
(four kinds of class I heir were added then), more than one widow, a son's widow who remarried, a dead grandchild with a family, no class I heir.
Not read, so hedged or stopped: any court judgment, the Uttarakhand code (not on India Code), law for Daman and Diu, State farm land laws,
Hindu Marriage Act and adoption law, and nominee rules for each kind of asset."""

SLUG = "legal-heir-share-calculator"
VERIFIED = "2026-12-27"

HSA = ("Hindu Succession Act, 1956, as amended in 2005 (India Code): sections 2, 5, 6, 8 to 10, 15, 20, 22, 25, 26 and the Schedule",
       "https://indiacode.gov.in/handle/123456789/496402")
SMA = ("Special Marriage Act, 1954 (India Code): sections 21 and 21A, which succession law applies", "https://indiacode.gov.in/handle/123456789/496400")
GOA = ("Goa Succession, Special Notaries and Inventory Proceeding Act, 2012 (India Code): Goa’s own law", "https://indiacode.gov.in/handle/123456789/553729")
SIK = ("Sikkim Succession Act, 2008 (India Code): Sikkim’s own law", "https://indiacode.gov.in/handle/123456789/596738")

CSS = ".tt.lh-t th,.tt.lh-t td{text-align:start;white-space:normal}.lh-l{margin:6px 0 0;padding-inline-start:20px}.lh-l li{margin:4px 0}"
PICK = ("", "Choose")


def tools(ui):
    fs, sel, fld = ui.fs, ui.sel, ui.fld
    count = lambda *a: fld(*a).replace("<input", "<input data-nowords", 1)   # a number of people, not rupees
    form = (fs("First, does this page fit?",
               sel("who", "Who died?", [PICK, ("man", "A man"), ("woman", "A woman")])
               + sel("law", "His religion or community", [PICK, ("hindu", "Hindu, Buddhist, Jain or Sikh"), ("oth", "Muslim, Christian, Parsi or Jewish"),
                                                          ("st", "A Scheduled Tribe"), ("ns", "Something else, or not sure")])
               + sel("sma", "Was he, or were his parents, married under the Special Marriage Act to someone of another religion?",
                     [PICK, ("no", "No"), ("yes", "Yes"), ("ns", "Not sure")], "This is the law for a registered marriage between two faiths")
               + sel("wil", "Did he leave a will?", [PICK, ("no", "No will"), ("yes", "Yes, for some or all of it"), ("ns", "Not sure")])
               + sel("prop", "What did he leave?", [PICK, ("own", "Only his own"), ("anc", "Some ancestral or joint"), ("ns", "Not sure")],
                     "His own: what he earned or bought. Came from his father, grandfather or a family partition? Choose Not sure")
               + sel("plc", "Does any of these fit him?", [PICK, ("none", "None of these"), ("ucc", "Uttarakhand, or a State with its own civil code"),
                                                          ("goa", "Goa, Daman or Diu"), ("sik", "Sikkim"), ("jk", "J&K or Ladakh, died before 31 October 2019")],
                     "Where he lived or came from, or where the property is")
               + sel("whn", "Did he die on or after 9 September 2005?", [PICK, ("new", "Yes"), ("old", "No, earlier")], "The law changed on that day"))
            + fs("His close family, on the day he died",
                 sel("wif", "His wife", [PICK, ("1", "Living"), ("0", "None living"), ("2", "More than one wife living")], "Living apart still counts as his wife. Divorced does not")
                 + sel("mot", "His mother", [PICK, ("1", "Living"), ("0", "Not living")])
                 + count("son", "Sons living that day", "Include adopted sons, and a baby born later")
                 + count("dau", "Daughters living that day", "Married or not. Include adopted daughters"),
                 note="Count everyone alive on that day, even if they have died since.")
            + ui.rep("kid", "Children who died before him",
                     sel("bt_{i}", "Who died?", [("", "No such child"), ("son", "His son"), ("dau", "His daughter")])
                     + sel("bw_{i}", "If a son: the son’s wife", [PICK, ("1", "Living"), ("0", "None living"), ("re", "Had remarried")], "On the day the father died")
                     + count("bk_{i}", "Their sons and daughters living that day", "His grandchildren through this child")
                     + sel("bg_{i}", "Had any other child of theirs died too, leaving a family?", [PICK, ("no", "No"), ("yes", "Yes")]),
                     label="Child", add="Add another child who died", most=10)
            + fs("The value", fld("amt", "Value of what he left", "Optional. After paying his loans and dues", "60,00,000")))
    return [dict(
        slug=SLUG, group="family", order=73, who=["salaried", "parent", "senior", "home"],
        name="Legal heir share calculator: no will",
        title="Father died without a will: legal heir share calculator",
        blurb="A Hindu, Buddhist, Jain or Sikh man died without a will? See which close relatives inherit and each one’s share.",
        keywords=["legal heir", "father died without will", "who gets property after father's death", "hindu succession act", "class 1 heirs", "class i legal heirs",
                  "daughter share in father's property", "intestate", "inheritance share calculator", "mother share in son's property", "pita ki sampatti me hissa", "widow share"],
        h1="Father died without a will: who gets how much?",
        desc="A Hindu, Buddhist, Jain or Sikh man died without a will? See the share of his wife, mother, sons, daughters and grandchildren in his own property.",
        lede="For a Hindu, Buddhist, Jain or Sikh man who left no will, the law divides his own property among his closest family. Answer a few questions to see each "
             "person’s share. If another law applies, the page stops and says why. See a lawyer before you sign or divide anything.",
        form=form, script="t/legal-heir.js", css=CSS,
        example={"who": "man", "law": "hindu", "sma": "no", "wil": "no", "prop": "own", "plc": "none", "whn": "new", "wif": "1", "mot": "1", "son": "1", "dau": "1",
                 "bt_1": "son", "bw_1": "1", "bk_1": "2", "bg_1": "no", "amt": "6000000"},
        empty="Choose an answer to each question in the first group.",
        out_title="Who gets what",
        related=["inherited-property"],
        next=[("death-in-family-path", "The whole list: what to do after a death, in order", "en"),  # round-90
              ("tax-after-a-death", "His last tax return, step by step"),
              ("inherited-gifted-asset-cost-finder", "Selling what you inherited? Its cost and date", "en"),
              ("unclaimed-money-checklist", "Find old deposits, PF and shares he left", "en"),
              ("death-benefits-to-family-tax-sorter", "Gratuity, PF and insurance paid to the family", "en"),
              ("bank-claim-after-death", "Claim the bank account: papers and dates", "en"),  # round-89 bank-claim-after-death
              ("share-transmission-after-death", "Shares or funds too? Move them to the family", "en"),  # round-93
              ("nomination-planner", "Check the nominees on your own accounts", "en")],  # round-89 nomination-planner
        assume="Covers a man’s own property only, and only his closest family (called class I in the Act). It takes every relative you enter as legally able to inherit.",
        small="Information, not advice, and not a legal heir certificate. A mistake about family or property changes every share. See a lawyer before you act on this.",
        sections=[
            ("How the law divides it", ui.table(["Who", "What they get"], [
                ["His wife", "One part"],
                ["His mother", "One part"],
                ["Each son and each daughter living that day", "One part each. The Act treats sons and daughters alike"],
                ["The family of each child who died before him", "One part, shared by that family"],
                ["Inside a dead son’s family", "His wife and each of his living children get equal pieces"],
                ["Inside a dead daughter’s family", "Each of her living children gets an equal piece. Her husband is not on the list"],
            ], "lh-t") + "<p>This is section 10. These relatives inherit together, and everyone else is left out (section 9).</p>"),
            ("A worked example", "<p>Ramesh leaves ₹60 lakh. His wife, his mother, one son and one daughter are living. Another son died earlier, leaving a wife and two children.</p>"
             "<p>That makes <b>five parts</b> of ₹12 lakh: wife, mother, son, daughter, and the dead son’s family. "
             "That family’s ₹12 lakh is split three ways, so the son’s wife and each of the two children get <b>₹4 lakh</b>.</p>"),
            ("Who does not get a share", ui.bullets([
                "His father, brothers and sisters, if even one person on the list above is there. The father comes first only when nobody on it is.",
                "The husband of a daughter, and the wife of a son who is alive. The son gets that part himself.",
                "Stepchildren. The Act’s list says son and daughter. Ask a lawyer about an adoption without papers, or a child from a marriage that was not valid.",
                "Anyone who murdered him or helped in it (section 25). Children born after their parent left the religion can also lose out (section 26).",
            ])),
            ("When this page stops", ui.table(["If", "Why"], [
                ["He left a will", "The will decides what it covers. Only the rest goes by these rules"],
                ["Some property is ancestral or joint", "His part must be worked out first (section 6). Children may own a part from birth"],
                ["The person was a woman", "The order is different, and can depend on whether the property came from her parents or her husband (section 15)"],
                ["He was Muslim, Christian, Parsi or Jewish", "This Act leaves them out. Other laws apply"],
                ["He belonged to a Scheduled Tribe", "This Act leaves them out unless the Central Government says otherwise. Custom may apply"],
                ["A marriage between two faiths under the Special Marriage Act", "The Indian Succession Act, 1925 applies instead, also to the children of that marriage"],
                ["Goa, Sikkim, or a State with its own code", "The State’s own law may apply. We could not read Uttarakhand’s code on India Code"],
                ["Nobody on the list is living", "The property goes to the next list, which starts with his father (section 8)"],
            ], "lh-t")),
            ("What to do next", ui.steps([
                ("List the family and the property", "Write down everyone alive on the day he died, and every account, house, plot and loan."),
                ("Search for a will", "Ask his bank, his lawyer and close family before you divide anything."),
                ("See a lawyer", "Take the list, the death certificate and the property papers. Ask which certificate each bank or office will need."),
                ("Put any change in writing", "Someone wants to give up or sell a share? Ask the lawyer first. For land, a house or a business, the other heirs on the list have the first right to buy (section 22)."),
            ])),
            ("Questions", ui.faq([
                ("Does a married daughter get a share?", "Yes. The Act says “daughter” and does not ask if she is married. She gets the same part as a son."),
                ("He named one person as nominee. Does that person get it all?", "Not always. A nominee is often only the person the bank pays first. The rules differ for each kind of asset, and we have not checked them here. Ask the bank and a lawyer."),
                ("An heir died after him. What happens?", "Count that person as living. Their share was already theirs, so it goes to their own heirs. That is a separate question."),
                ("Can we divide it differently?", "Families often do, if every adult heir agrees. Is one of them under 18? Ask the lawyer about that first. Have the lawyer draft it, because stamp duty and tax can follow."),
                ("What about farm land?", "Some States have their own rules for farm land. We have not checked them, so ask a local lawyer."),
                ("Is there tax on inheriting?", "Income tax does not treat an inheritance as income. Rent, interest or a later sale can be taxed. The links under the result cover those."),
            ])),
        ],
        sources=[HSA, SMA, GOA, SIK], verified=VERIFIED,
    )]
