"""Is there GST on this rent, and who pays it? (round 94 F37, English only). Script: static/t/shop-rent-gst.js. Tests: tests/shop_rent_gst.json.

Read on 27 December 2026:
  Circular 245/02/2025-GST, 28 January 2025 (cbic-gst.gov.in/pdf/Circular-55thGSTC-Services.pdf), para 8.2: Notification 09/2024-CTR "effective from 10.10.2024 by inserting an entry at Sr. No. 5AB
    ... payment of GST on reverse charge basis on renting of immovable property other than residential dwelling (commercial property) by unregistered person to registered person"; 8.4: composition
    taxpayers excluded, "notified vide notification No. 07/2025-CT(Rate) dated 16.01.2025"; 8.5: 10.10.2024 to 15.01.2025 "regularized ... on 'as is where is' basis".
  Notification 05/2022-Central Tax (Rate) (cbic-gst.gov.in/pdf/central-tax-rate/05_2022-ctr-eng.pdf), entry 5AA from 18 July 2022: "renting of residential dwelling to a registered person", supplier
    "Any person", recipient "Any registered person".
  CBIC table of GST rates on services (last updated 5 August 2025): Heading 9972(iii) "Real estate services other than (i) and (ii) above" 9 + 9 = 18; nil for "renting of residential dwelling for use as
    residence except where the residential dwelling is rented to a registered person", still nil for a proprietor renting "in his personal capacity for use as his own residence"; nil for the precincts of a
    religious place owned by a registered trust, except "shops or other spaces for business or commerce where charges are ten thousand rupees or more per month".
  GST Council press notes: 54th (PIB 2053233), 55th (CBIC PDF), 56th (PIB 2163555), 57th (PIB 2320934): nothing later on rent of property.
  CGST Act as on 1 November 2026 (India Code): 2(31) a deposit is not payment unless applied as such; 2(82) output tax leaves out reverse charge tax, so 49(4) credit cannot pay it; 10(4) a composition
    dealer "shall not collect any tax from the recipient"; 22(1) limit; 31(3)(f), (g) own invoice and payment voucher; 32(1). State limits are G.LIM in static/t/gstb-lib.js.
NOT read: Notifications 09/2024 and 07/2025-CTR themselves (the circular quotes them); Notification 5/2017-Central Tax (whether a landlord whose only supplies are taxed in the tenant's hands may stay
unregistered): the page hedges it. Government, local authority, SEZ and foreign landlords are left out."""
from tools.gst_basics import GROUPS
from tools.society_gst import ACT, C54, C55, C56, C57, RATES

SLUG = "shop-rent-gst-checker"
VERIFIED = "2026-12-27"

# GST rate on rent in percent; monthly shop rent from which a religious trust's precinct loses the exemption (rupees); rounding allowance
RULE = dict(rate=18, shrine=10000, tol=1)

C245 = ("CBIC: Circular 245/02/2025-GST, 28 January 2025, paragraph 8: rent of commercial property and reverse charge", "https://cbic-gst.gov.in/pdf/Circular-55thGSTC-Services.pdf")
N05 = ("CBIC: Notification 05/2022-Central Tax (Rate): a home let to a registered person, from 18 July 2022", "https://cbic-gst.gov.in/pdf/central-tax-rate/05_2022-ctr-eng.pdf")

CSS = ".sr-l{margin:6px 0 0;padding-inline-start:20px}.sr-l li{margin:4px 0}.tt.sr-t th,.tt.sr-t td{text-align:start;white-space:normal}"


def tools(ui):
    fld, sel = ui.fld, ui.sel
    rate = RULE["rate"]
    states = [("", "Most states")] + sorted(ui.C.STATES.items(), key=lambda x: x[1])
    form = (ui.fs("The rent",
                  fld("rent", "Rent per month", "Before GST", "50,000", dec=True)
                  + sel("use", "What is rented?", [
                      ("shop", "Shop, office, godown or other business space"), ("live", "House or flat, to live in"),
                      ("mix", "House or flat, used for a business"), ("shrine", "Shop on the grounds of a temple or other religious place")]))
            + ui.fs("The two sides",
                    sel("land", "Landlord’s GST registration", [("no", "Not registered"), ("reg", "Registered, normal"), ("comp", "Registered, composition scheme")])
                    + sel("ten", "Tenant’s GST registration", [("no", "Not registered"), ("reg", "Registered, normal"), ("comp", "Registered, composition scheme")])
                    + sel("self", "If it is a home, who is it for?", [("me", "The tenant, to live in personally"), ("biz", "The tenant’s business, such as staff housing")]))
            + ui.opt("More details",
                     fld("turn", "Landlord’s total yearly turnover", "All rent and business sales in India under the same PAN. Not salary", "12,00,000")
                     + sel("state", "State", states)
                     + fld("gst", "GST the landlord added, per month", "To check the bill. Leave blank if none", "0", dec=True)))
    return [dict(
        slug=SLUG, group="business", order=47, who=["biz", "tenant", "home"],
        name="Shop rent GST checker",
        title="GST on shop rent: who pays, landlord or tenant?",
        blurb="See if GST is due on shop, office or house rent, how much, and whether the landlord or the tenant pays it.",
        keywords=["gst on shop rent", "gst on commercial rent", "reverse charge on rent", "rcm on rent", "office rent gst", "unregistered landlord gst", "composition dealer rent gst",
                  "gst on house rent", "who pays gst on rent", "godown rent gst"],
        h1="Is there GST on this rent, and who pays it?",
        desc="Renting a shop, office or house? Answer a few questions to see if GST is due on the rent, how much it is, and whether the landlord or tenant pays it.",
        lede=f"GST on business rent is {rate}%. Who pays depends on who is registered for GST. If neither side is registered, no GST is added.",
        form=form, script="t/shop-rent-gst.js", scripts=("t/gstb-lib.js",), css=CSS, data=dict(RULE, groups=GROUPS),
        example={"rent": "50000", "use": "shop", "land": "no", "ten": "reg", "turn": "1200000"},
        empty="Enter the monthly rent.",
        out_title="GST on this rent",
        next=[("gst-registration-checker", "Do you need to register for GST?", "en"),
              ("rent-tds-calculator", "Income tax to cut from the rent (TDS)", "en"),
              ("rental-income-tax-calculator", "Landlord: income tax on the rent", "en"),
              ("society-maintenance-gst-checker", "GST on society maintenance", "en"),
              ("gst-notice-explainer", "Got a GST notice? See what it means", "en")],
        assume="A private landlord in India, with the property in the state where they are or would be registered. Not for a government or local authority landlord, a landlord abroad, a special economic zone, hotels or hostels.",
        small="Information, not advice. Not connected with the GST department.",
        sections=[
            ("A worked example", "<p>Imran rents a shop for ₹50,000 a month. He is registered for GST. His landlord is not, and earns ₹12,00,000 a year in all.</p>" + ui.bullets([
                "He pays the landlord ₹50,000. The landlord adds no GST.",
                f"He pays {rate}% of ₹50,000 = <b>₹9,000</b> to the government himself, with his own GST return. This is called reverse charge.",
                "He pays it in cash, not from GST credit. He can usually claim it back as credit after that.",
                "If Imran were not registered, no one would pay GST on this rent."])),
            ("Who pays on a shop or office?", ui.table(["Landlord", "Tenant", "GST"], [
                ["Registered, normal", "Anyone", f"Landlord adds {rate}% to the bill"],
                ["Not registered", "Registered, normal", f"Tenant pays {rate}% to the government"],
                ["Not registered", "Registered, composition scheme", "None, since 16 January 2025"],
                ["Not registered", "Not registered", "None"],
                ["Registered, composition scheme", "Anyone", "Landlord cannot add GST"]], "sr-t")),
            ("What about a house?", ui.bullets([
                "Let to someone who is not registered, to live in: no GST, even if the landlord is registered.",
                "Let to a registered business owner who lives there personally, on their own account: no GST.",
                f"Let to a registered business, such as for staff: the tenant pays {rate}% to the government. This has been so since 18 July 2022."])),
            ("When must the landlord register?", "<p>In most states, when total yearly turnover is more than ₹20 lakh. In Manipur, Mizoram, Nagaland and Tripura this page uses ₹10 lakh. Count all rent, "
             "even house rent with no GST, and any other business sales under the same PAN. After that the landlord adds GST to business rent.</p>"
             "<p>One point we could not confirm: a landlord whose tenants all pay the GST themselves may not have to register. Ask a GST professional before relying on it.</p>"),
            ("If the tenant pays: what to do each month", ui.steps([
                ("Pay the landlord the rent only", "Do not pay GST to a landlord who is not registered."),
                ("Make your own bill and voucher", "The law asks a registered tenant to make an invoice for this rent and a payment voucher."),
                ("Pay the GST in cash", "Show it as reverse charge in your GST return. GST credit cannot be used for it."),
                ("Claim credit", "If the shop is for your taxable business, you can usually claim it as credit.")])),
            ("Questions", ui.faq([
                ("Is there GST on the security deposit?", "Not while it is only a deposit to be given back. If the landlord keeps it as rent, it is treated as payment at that point."),
                ("Is GST the same as TDS on rent?", "No. TDS is income tax cut from the landlord’s rent. GST is a separate tax on top. Both can apply to the same shop."),
                ("My landlord is not registered but adds GST. Must I pay it?", "Someone who is not registered is not allowed to collect GST. Ask for their GST number."),
                ("When did reverse charge on shop rent begin?", "On 10 October 2024. For composition dealers it was dropped from 16 January 2025, and the months in between were settled “as is where is”: the government accepted what had been done."),
                ("What about a shop on temple grounds?", "If the place is open to the public and owned by a registered religious or charitable trust, a shop let for less than ₹10,000 a month has no GST. From ₹10,000 the usual rules apply."),
                ("Did the 2025 or 2026 GST changes touch rent?", "The notes of the GST Council’s 56th and 57th meetings do not list any change for rent of property. The rate table we read was last updated on 5 August 2025."),
                ("Can I put GST in the rent agreement?", "Yes. Write if the rent is before or after GST, and who pays if either side registers later."),
            ])),
        ],
        sources=[C245, N05, RATES, ACT, C54, C55, C56, C57], verified=VERIFIED,
    )]
