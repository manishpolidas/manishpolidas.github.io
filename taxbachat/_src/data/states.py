# What each state or union territory changes. Income tax is national; states set professional tax,
# stamp duty on property and vehicle road tax, and a few income-tax exemptions apply by region.
# Only facts with consistent support are listed; everything else is "Being researched."
# Row kinds: "Professional tax", "No professional tax", "Stamp duty", "Road tax", "Exemption".
# Optional row fields, as on a break: refs = [(title, url)], the sources the row was checked against; checked =
# "YYYY-MM-DD", when; ends = the last day time-limited text is right (with ended_text for the note shown after it).
# tests/states_audit.py needs all three where they apply; rows still without them are listed, with a reason, in
# tests/states_audit_ok.json.

IGR = "Check the current rate with the state's registration department (IGR) before you buy."


def _pt(state):
    return dict(name="Professional tax",
                line=f"{state} levies professional tax on salaries and professions, at most ₹2,500 a year, the cap the "
                     "Constitution sets; your employer deducts it from your pay.",
                kind="Professional tax", dl="")


def _no_pt(state):
    return dict(name="No professional tax",
                line=f"{state} doesn't levy professional tax, so nothing is taken from your salary for it.",
                kind="No professional tax", dl="")


# The Income-tax Act, 2025 as published in the Gazette; the same source and check date as the matching all-India
# breaks, scheduled-tribe-exemption and sikkim-income-exemption in data/more.py.
ACT_2025 = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
# Professional tax: the state departments tools/pay.py cites for the same slabs, checked against the state's own
# schedule on its VERIFIED date (2026-12-09) where pay.py marks the state ok=1. Gujarat is cited there but not matched.
PT_SRC = {
    "MH": ("Maharashtra Goods and Services Tax Department: professional tax", "https://mahagst.gov.in/"),
    "KA": ("Karnataka Commercial Taxes Department: professional tax", "https://ctax.kar.nic.in/"),
    "WB": ("West Bengal Directorate of Commercial Taxes: professional tax", "https://www.wbcomtax.gov.in/"),
    "GJ": ("Commercial Tax Department, Gujarat: professional tax", "https://commercialtax.gujarat.gov.in/"),
    "TN": ("Greater Chennai Corporation: professional tax", "https://chennaicorporation.gov.in/"),
}
PT_CHECKED = "2026-12-09"


def _st(where):
    return dict(name="Scheduled Tribe income exemption",
                line=f"Members of a Scheduled Tribe living in {where} pay no income tax on income from there, "
                     "or on dividends and interest on securities.",
                kind="Exemption", dl="",
                refs=[("Income-tax Act, 2025: Schedule III, serial 19", ACT_2025)], checked="2026-12-09")


def _hra40(place):
    return f"No city in {place} is one of the eight 50% HRA cities, so the 40%-of-salary limit applies."


PT_NOTE = "Up to ₹2,500 a year here; claim what your pay slips show, in the old regime."
NO_PT_NOTE = "{} has no professional tax, so there is nothing to claim."

S = {
    "AN": dict(
        summary="No professional tax.",
        rows=[dict(name="No professional tax",
                   line="The Andaman and Nicobar Islands don't levy professional tax, so nothing is taken from your "
                        "salary for it.",
                   kind="No professional tax", dl="")],
        notes={"professional-tax-deduction": "The Andaman and Nicobar Islands have no professional tax, so there is "
                                             "nothing to claim.",
               "hra-exemption": _hra40("the Andaman and Nicobar Islands")}),
    "AP": dict(
        summary="Professional tax of up to ₹200 a month on salaries.",
        rows=[dict(name="Professional tax",
                   line="Andhra Pradesh charges professional tax of up to ₹200 a month on salaries, deducted by your "
                        "employer; lower salaries pay less or nothing.",
                   kind="Professional tax", dl="")],
        notes={"professional-tax-deduction": "Up to ₹200 a month here; claim what your pay slips show, in the old regime.",
               "hra-exemption": _hra40("Andhra Pradesh")}),
    "AR": dict(
        summary="Scheduled Tribe members living here pay no income tax on income from the state.",
        rows=[_st("Arunachal Pradesh")],
        notes={"scheduled-tribe-exemption": "Covers Scheduled Tribe members living anywhere in Arunachal Pradesh.",
               "hra-exemption": _hra40("Arunachal Pradesh")}),
    "AS": dict(
        summary="Professional tax applies, and Scheduled Tribe members in the specified tribal areas pay no income "
                "tax on income from there.",
        rows=[_pt("Assam"),
              _st("Assam's specified tribal areas, such as Bodoland, Karbi Anglong and Dima Hasao,")],
        notes={"professional-tax-deduction": PT_NOTE,
               "scheduled-tribe-exemption": "In Assam it covers only the specified tribal areas, such as Bodoland, "
                                            "Karbi Anglong and Dima Hasao.",
               "hra-exemption": _hra40("Assam")}),
    "BR": dict(
        summary="Professional tax of up to ₹2,500 a year.",
        rows=[_pt("Bihar")],
        notes={"professional-tax-deduction": PT_NOTE, "hra-exemption": _hra40("Bihar")}),
    "CH": dict(
        summary="No professional tax, and no road tax on electric vehicles bought and registered in the city.",
        rows=[_no_pt("Chandigarh"),
              dict(name="No road tax on electric vehicles",
                   line="Chandigarh waives road tax and registration fees on electric vehicles bought and registered "
                        "in the city, under its EV policy, which runs to September 2027. The cash subsidy has ended.",
                   kind="Road tax", dl="", ends="2027-09-30",
                   ended_text="Chandigarh's EV policy was due to end in September 2027; check whether it was extended.")],
        notes={"professional-tax-deduction": NO_PT_NOTE.format("Chandigarh"),
               "hra-exemption": "Chandigarh isn't one of the eight 50% HRA cities, so the 40%-of-salary limit applies."}),
    "CT": dict(
        summary="No professional tax since 2011.",
        rows=[dict(name="No professional tax",
                   line="Chhattisgarh exempted everyone from professional tax in 2011, so nothing is taken from your "
                        "salary for it.",
                   kind="No professional tax", dl="")],
        notes={"professional-tax-deduction": "Chhattisgarh exempted everyone from professional tax in 2011, so there "
                                             "is nothing to claim.",
               "hra-exemption": _hra40("Chhattisgarh")}),
    "DH": dict(
        summary="No professional tax.",
        rows=[_no_pt("Dadra and Nagar Haveli and Daman and Diu")],
        notes={"professional-tax-deduction": NO_PT_NOTE.format("Dadra and Nagar Haveli and Daman and Diu"),
               "hra-exemption": _hra40("Dadra and Nagar Haveli and Daman and Diu")}),
    "DL": dict(
        summary="No professional tax, lower stamp duty for women, no road tax on most electric vehicles, and the "
                "50% HRA limit.",
        rows=[_no_pt("Delhi"),
              dict(name="Lower stamp duty for women",
                   line="A home bought in a woman's name pays 4% stamp duty, against 6% for a man. " + IGR,
                   kind="Stamp duty", dl=""),
              dict(name="No road tax on electric vehicles",
                   line="Under its EV Policy 2.0, in force from 1 July 2026 to 31 March 2030, Delhi waives road tax on electric cars costing up to ₹30 lakh; check the current rules with the transport department.",
                   kind="Road tax", dl="", ends="2030-03-31")],
        notes={"professional-tax-deduction": NO_PT_NOTE.format("Delhi"),
               "hra-exemption": "Delhi is one of the eight 50% HRA cities; Noida, Ghaziabad, Gurugram and Faridabad "
                                "aren't."}),
    "GA": dict(
        summary="Check your pay slip: sources disagree on whether Goa levies professional tax.",
        rows=[dict(name="Professional tax: check your pay slip",
                   line="Published guides disagree on whether Goa levies professional tax; some list ₹150 a month "
                        "for pay of ₹15,001 to ₹25,000 and ₹200 above that. Check with Goa's Commercial Taxes "
                        "Department or your employer, and claim only what your pay slips show.",
                   kind="Professional tax", dl="")],
        notes={"professional-tax-deduction": "Not confirmed for Goa; claim only what your pay slips show, in the old "
                                             "regime, at most ₹2,500 a year.",
               "hra-exemption": _hra40("Goa")}),
    "GJ": dict(
        summary="Professional tax of up to ₹200 a month, a reduced road tax on electric vehicles, and Ahmedabad is a 50% HRA city from April 2026.",
        rows=[dict(name="Professional tax",
                   line="Gujarat charges professional tax of up to ₹200 a month on salaries, deducted by your "
                        "employer; lower salaries pay nothing.",
                   kind="Professional tax", dl="", refs=[PT_SRC["GJ"]]),
              dict(name="Reduced road tax on electric vehicles",
                   line="Gujarat charges electric vehicles about 1% road tax, a 5% rebate on the usual rate. News "
                        "reports say it now runs to 31 March 2027; confirm with the RTO before you buy.",
                   kind="Road tax", dl="", ends="2027-03-31")],
        notes={"professional-tax-deduction": "Up to ₹200 a month here; claim what your pay slips show, in the old regime.",
               "hra-exemption": "Ahmedabad is a 50% HRA city from April 2026; elsewhere in Gujarat the limit is 40%."}),
    "HR": dict(
        summary="No professional tax, and women pay less stamp duty on a home.",
        rows=[_no_pt("Haryana"),
              dict(name="Lower stamp duty for women",
                   line="Women buying property pay about 2 percentage points less stamp duty than men, for example "
                        "5% against 7% in urban areas. " + IGR,
                   kind="Stamp duty", dl="")],
        notes={"professional-tax-deduction": NO_PT_NOTE.format("Haryana"),
               "hra-exemption": "Gurugram and Faridabad use the 40% HRA limit; only Delhi itself is a 50% city."}),
    "HP": dict(
        summary="No professional tax.",
        rows=[_no_pt("Himachal Pradesh")],
        notes={"professional-tax-deduction": NO_PT_NOTE.format("Himachal Pradesh"),
               "hra-exemption": _hra40("Himachal Pradesh")}),
    "JK": dict(
        summary="No professional tax.",
        rows=[_no_pt("Jammu and Kashmir")],
        notes={"professional-tax-deduction": NO_PT_NOTE.format("Jammu and Kashmir"),
               "scheduled-tribe-exemption": "Jammu and Kashmir isn't one of the listed areas; of the former state, "
                                            "only Ladakh is covered.",
               "hra-exemption": _hra40("Jammu and Kashmir")}),
    "JH": dict(
        summary="Professional tax of up to ₹2,500 a year.",
        rows=[_pt("Jharkhand")],
        notes={"professional-tax-deduction": PT_NOTE, "hra-exemption": _hra40("Jharkhand")}),
    "KA": dict(
        summary="Professional tax only above ₹25,000 a month, an EV road-tax waiver now for two-wheelers only, and "
                "Bengaluru is a 50% HRA city from April 2026.",
        rows=[dict(name="Professional tax",
                   line="Nil on salaries below ₹25,000 a month from April 2025; above that, ₹200 a month and ₹300 in "
                        "February, ₹2,500 a year.",
                   kind="Professional tax", dl="", refs=[PT_SRC["KA"]], checked=PT_CHECKED),
              dict(name="EV road tax waiver, two-wheelers only",
                   line="From April 2026 Karnataka's road-tax waiver covers electric two-wheelers only; electric cars "
                        "now pay road tax.",
                   kind="Road tax", dl="")],
        notes={"professional-tax-deduction": "Nil below ₹25,000 a month; otherwise ₹2,500 a year, which you claim in "
                                             "the old regime.",
               "hra-exemption": "Bengaluru is a 50% HRA city from April 2026; elsewhere in Karnataka the limit is 40%."}),
    "KL": dict(
        summary="Professional tax, collected half-yearly by local bodies.",
        rows=[dict(name="Professional tax",
                   line="Kerala's panchayats and municipalities collect professional tax half-yearly, at most ₹2,500 "
                        "a year; your employer deducts it from your pay.",
                   kind="Professional tax", dl="")],
        notes={"professional-tax-deduction": PT_NOTE, "hra-exemption": _hra40("Kerala")}),
    "LA": dict(
        summary="Scheduled Tribe members living in Ladakh pay no income tax on income from there.",
        rows=[_st("Ladakh")],
        notes={"scheduled-tribe-exemption": "Covers Scheduled Tribe members living anywhere in Ladakh.",
               "hra-exemption": _hra40("Ladakh")}),
    "LD": dict(
        summary="No professional tax, and the Scheduled Tribe income-tax exemption doesn't extend to Lakshadweep.",
        rows=[_no_pt("Lakshadweep")],
        notes={"professional-tax-deduction": NO_PT_NOTE.format("Lakshadweep"),
               "scheduled-tribe-exemption": "Lakshadweep isn't one of the listed areas, so Scheduled Tribe members "
                                            "here pay income tax as usual.",
               "hra-exemption": _hra40("Lakshadweep")}),
    "MP": dict(
        summary="Professional tax of up to ₹2,500 a year; check the EV road-tax waiver with the RTO.",
        rows=[_pt("Madhya Pradesh"),
              dict(name="EV road tax waiver: check the terms",
                   line="Madhya Pradesh's EV Policy 2025 waives road tax and registration fees for a limited period "
                        "and for some vehicles only; check the current terms with the RTO before you buy.",
                   kind="Road tax", dl="")],
        notes={"professional-tax-deduction": PT_NOTE, "hra-exemption": _hra40("Madhya Pradesh")}),
    "MH": dict(
        summary="Professional tax of ₹2,500 a year, with women earning up to ₹25,000 a month exempt; lower stamp "
                "duty for women; no road tax on electric vehicles until 2030; Mumbai and Pune are 50% HRA cities.",
        rows=[dict(name="Professional tax",
                   line="₹200 a month, and ₹300 in February, on salaries above ₹10,000 a month (₹2,500 a year). Men "
                        "earning ₹7,501 to ₹10,000 pay ₹175 a month; women earning up to ₹25,000 a month pay nothing.",
                   kind="Professional tax", dl="", refs=[PT_SRC["MH"]], checked=PT_CHECKED),
              dict(name="Lower stamp duty for women",
                   line="A woman buying a home in her own name gets a 1 percentage point concession on stamp duty. "
                        + IGR,
                   kind="Stamp duty", dl=""),
              dict(name="No road tax on electric vehicles",
                   line="Maharashtra waives road tax on electric vehicles under its EV policy until 31 March 2030.",
                   kind="Road tax", dl="", ends="2030-03-31")],
        notes={"professional-tax-deduction": "₹2,500 a year for most salaries here; women earning up to ₹25,000 a "
                                             "month pay none.",
               "hra-exemption": "Mumbai and Pune are 50% HRA cities; elsewhere in Maharashtra the limit is 40%."}),
    "MN": dict(
        summary="Professional tax applies, and Scheduled Tribe members living here pay no income tax on income from "
                "the state.",
        rows=[_pt("Manipur"), _st("Manipur")],
        notes={"professional-tax-deduction": PT_NOTE,
               "scheduled-tribe-exemption": "Covers Scheduled Tribe members living anywhere in Manipur.",
               "hra-exemption": _hra40("Manipur")}),
    "ML": dict(
        summary="Professional tax applies, and Scheduled Tribe members in the specified tribal areas pay no income "
                "tax on income from there.",
        rows=[_pt("Meghalaya"),
              _st("Meghalaya's specified tribal areas in the Khasi, Jaintia and Garo Hills")],
        notes={"professional-tax-deduction": PT_NOTE,
               "scheduled-tribe-exemption": "In Meghalaya it covers the specified tribal areas of the Khasi, Jaintia "
                                            "and Garo Hills.",
               "hra-exemption": _hra40("Meghalaya")}),
    "MZ": dict(
        summary="Professional tax applies, and Scheduled Tribe members living here pay no income tax on income from "
                "the state.",
        rows=[_pt("Mizoram"), _st("Mizoram")],
        notes={"professional-tax-deduction": PT_NOTE,
               "scheduled-tribe-exemption": "Covers Scheduled Tribe members living anywhere in Mizoram.",
               "hra-exemption": _hra40("Mizoram")}),
    "NL": dict(
        summary="Professional tax applies, and Scheduled Tribe members living here pay no income tax on income from "
                "the state.",
        rows=[_pt("Nagaland"), _st("Nagaland")],
        notes={"professional-tax-deduction": PT_NOTE,
               "scheduled-tribe-exemption": "Covers Scheduled Tribe members living anywhere in Nagaland.",
               "hra-exemption": _hra40("Nagaland")}),
    "OR": dict(
        summary="No professional tax since April 2026, lower stamp duty for women, and an EV road-tax waiver "
                "with an end date of 31 December 2026.",
        rows=[dict(name="No professional tax",
                   line="Odisha abolished professional tax from 1 April 2026, so nothing is taken from your salary "
                        "for it.",
                   kind="No professional tax", dl=""),
              dict(name="Lower stamp duty for women",
                   line="Women buying property pay 4% stamp duty, against 5% for men; this covers flats too. " + IGR,
                   kind="Stamp duty", dl=""),
              dict(name="Road-tax waiver on electric vehicles",
                   line="The end date of Odisha's road-tax and registration-fee waiver on electric vehicles is "
                        "31 December 2026, for new EVs registered by that day; confirm with the RTO before you buy.",
                   kind="Road tax", dl="dec31", ends="2026-12-31",
                   # Round 61: shown from 1 January 2027 in place of the default "check whether it was extended".
                   ended_text="The waiver was due to end on 31 December 2026; check with the Odisha transport "
                              "department whether it was extended before you count on it.")],
        notes={"professional-tax-deduction": "Odisha abolished professional tax from 1 April 2026, so for 2026-27 "
                                             "there is normally nothing to claim.",
               "hra-exemption": _hra40("Odisha")}),
    "PY": dict(
        summary="Professional tax charged half-yearly by local bodies, and women who live here pay half the usual "
                "stamp duty on a home.",
        rows=[dict(name="Professional tax",
                   line="Charged by your municipality or commune panchayat on half-yearly income: nil below ₹1 lakh, "
                        "then ₹250 to ₹1,250 a half-year, ₹2,500 a year at most.",
                   kind="Professional tax", dl=""),
              dict(name="Lower stamp duty for women",
                   line="Women who live permanently in Puducherry pay half the usual stamp duty on property bought "
                        "in their name. " + IGR,
                   kind="Stamp duty", dl="")],
        notes={"professional-tax-deduction": "Up to ₹1,250 a half-year here, ₹2,500 a year; claim it in the old regime.",
               "hra-exemption": _hra40("Puducherry")}),
    "PB": dict(
        summary="A State Development Tax of up to ₹200 a month, and lower stamp duty for women.",
        rows=[dict(name="State Development Tax",
                   line="Punjab's State Development Tax, of up to ₹200 a month, is a tax on professions and "
                        "employment, so it is claimed like professional tax.",
                   kind="Professional tax", dl=""),
              dict(name="Lower stamp duty for women",
                   line="Women buying property pay about 2 percentage points less stamp duty than men. " + IGR,
                   kind="Stamp duty", dl="")],
        notes={"professional-tax-deduction": "Punjab's State Development Tax counts; claim what your pay slips show, "
                                             "in the old regime.",
               "hra-exemption": _hra40("Punjab")}),
    "RJ": dict(
        summary="No professional tax, and women pay less stamp duty on a home.",
        rows=[_no_pt("Rajasthan"),
              dict(name="Lower stamp duty for women",
                   line="Women buying property pay about 1 percentage point less stamp duty than men. " + IGR,
                   kind="Stamp duty", dl="")],
        notes={"professional-tax-deduction": NO_PT_NOTE.format("Rajasthan"),
               "hra-exemption": _hra40("Rajasthan")}),
    "SK": dict(
        summary="Sikkimese individuals pay no income tax on income from Sikkim; professional tax applies.",
        rows=[dict(name="Sikkimese income is tax-free",
                   line="Sikkimese individuals pay no income tax on income from a source in Sikkim, or on dividends "
                        "and interest on securities.",
                   kind="Exemption", dl="",
                   refs=[("Income-tax Act, 2025: Schedule III, serial 20 and Note 4", ACT_2025)], checked="2026-12-09"),
              _pt("Sikkim")],
        notes={"sikkim-income-exemption": "Applies to Sikkimese individuals, for income from a source in Sikkim.",
               "professional-tax-deduction": PT_NOTE,
               "hra-exemption": _hra40("Sikkim")}),
    "TN": dict(
        summary="Professional tax charged half-yearly, no road tax on electric vehicles until the end of 2027, and "
                "Chennai is a 50% HRA city.",
        rows=[dict(name="Professional tax",
                   line="Charged half-yearly by your local body on half-yearly income, up to ₹1,250 a half-year, "
                        "₹2,500 a year.",
                   kind="Professional tax", dl="", refs=[PT_SRC["TN"]], checked=PT_CHECKED),
              dict(name="No road tax on electric vehicles",
                   line="Tamil Nadu charges no road tax on electric vehicles until 31 December 2027.",
                   kind="Road tax", dl="", ends="2027-12-31")],
        notes={"professional-tax-deduction": "Up to ₹1,250 a half-year here, ₹2,500 a year; claim it in the old regime.",
               "hra-exemption": "Chennai is a 50% HRA city; elsewhere in Tamil Nadu the limit is 40%."}),
    "TG": dict(
        summary="Professional tax of up to ₹200 a month, an EV road-tax waiver with an end date of 31 December 2026, and "
                "Hyderabad is a 50% HRA city from April 2026.",
        rows=[dict(name="Professional tax",
                   line="Telangana charges professional tax of up to ₹200 a month on salaries, deducted by your "
                        "employer; lower salaries pay less or nothing.",
                   kind="Professional tax", dl=""),
              dict(name="Road-tax waiver on electric vehicles",
                   line="The end date of Telangana's road-tax waiver on electric vehicles is 31 December 2026, for new "
                        "EVs registered by that day; confirm with the RTO before you buy.",
                   kind="Road tax", dl="dec31", ends="2026-12-31",
                   # Round 61: shown from 1 January 2027 in place of the default "check whether it was extended".
                   ended_text="The waiver was due to end on 31 December 2026; check with the Telangana transport "
                              "department whether it was extended before you count on it.")],
        notes={"professional-tax-deduction": "Up to ₹200 a month here; claim what your pay slips show, in the old regime.",
               "hra-exemption": "Hyderabad is a 50% HRA city from April 2026; elsewhere in Telangana the limit is 40%."}),
    "TR": dict(
        summary="Professional tax applies, and Scheduled Tribe members living here pay no income tax on income from "
                "the state.",
        rows=[_pt("Tripura"), _st("Tripura")],
        notes={"professional-tax-deduction": PT_NOTE,
               "scheduled-tribe-exemption": "Covers Scheduled Tribe members living anywhere in Tripura.",
               "hra-exemption": _hra40("Tripura")}),
    "UP": dict(
        summary="No professional tax, a stamp duty concession for women, and road-tax relief only for electric "
                "vehicles made in the state.",
        rows=[_no_pt("Uttar Pradesh"),
              dict(name="Lower stamp duty for women",
                   line="Women buyers get a 1 percentage point stamp duty concession, on property up to a set value. "
                        + IGR,
                   kind="Stamp duty", dl=""),
              dict(name="Road tax relief on electric vehicles made in UP",
                   line="Uttar Pradesh waives road tax only on electric vehicles made in the state, until October 2027.",
                   kind="Road tax", dl="", ends="2027-10-31",
                   ended_text="This waiver was due to end in October 2027; check whether it was extended.")],
        notes={"professional-tax-deduction": NO_PT_NOTE.format("Uttar Pradesh"),
               "hra-exemption": "Noida and Ghaziabad use the 40% HRA limit; only Delhi itself is a 50% city."}),
    "UT": dict(
        summary="No professional tax.",
        rows=[_no_pt("Uttarakhand")],
        notes={"professional-tax-deduction": NO_PT_NOTE.format("Uttarakhand"),
               "hra-exemption": _hra40("Uttarakhand")}),
    "WB": dict(
        summary="Professional tax of ₹110 to ₹200 a month above ₹10,000, and Kolkata is a 50% HRA city.",
        rows=[dict(name="Professional tax",
                   line="Nil up to ₹10,000 a month, then ₹110 (to ₹15,000), ₹130 (to ₹25,000), ₹150 (to ₹40,000) and "
                        "₹200 a month above ₹40,000.",
                   kind="Professional tax", dl="", refs=[PT_SRC["WB"]], checked=PT_CHECKED)],
        notes={"professional-tax-deduction": "₹110 to ₹200 a month here, depending on salary; claim it in the old regime.",
               "hra-exemption": "Kolkata is a 50% HRA city; elsewhere in West Bengal the limit is 40%."}),
}

# Monthly professional-tax slabs come from published guides; say so on every row that quotes them.
PT_HEDGE = " Slabs as last published; check the current slabs with your state's department or your employer."
for _v in S.values():
    for _r in _v["rows"]:
        if _r.get("kind") == "Professional tax" and "a month" in _r["line"] and "Check" not in _r["line"]:
            _r["line"] += PT_HEDGE
