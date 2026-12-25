"""Santali page sat/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate, days and rounding step in RATES, read here too),
static/t/demand-interest.js. The month-counting words are the same as on this language's TDS late interest page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="ᱴᱮᱠᱥ ᱰᱤᱢᱟᱱᱰ ᱨᱮ ᱥᱩᱫ",
    title="ᱴᱮᱠᱥ ᱰᱤᱢᱟᱱᱰ ᱥᱩᱫ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ (ᱫᱷᱟᱨᱟ 411), ᱥᱟᱱᱛᱟᱲᱤ ᱨᱮ" + " | " + C.SITE_NAME,
    desc=f"ᱰᱤᱢᱟᱱᱰ ᱱᱳᱴᱤᱥ (demand notice) ᱧᱟᱢ ᱠᱮᱫᱟᱢ? ᱮᱢᱟ ᱞᱟᱹᱜᱤᱫ {_N} ᱫᱤᱱ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ, ᱛᱟᱭᱚᱢ ᱪᱟᱸᱫᱚ ᱨᱮ {_R} ᱥᱩᱫ, ᱟᱨ ᱠᱤᱥᱛᱤ ᱥᱮ ᱥᱩᱫ ᱢᱟᱯᱷ ᱛᱤᱥ ᱫᱟᱵᱤ ᱦᱩᱭᱩᱜ, ᱧᱮᱞ ᱢᱮ᱾",
    blurb=f"ᱰᱤᱢᱟᱱᱰ ᱱᱳᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ, ᱛᱟᱭᱚᱢ ᱪᱟᱸᱫᱚ ᱨᱮ {_R} ᱥᱩᱫ, ᱟᱨ ᱠᱤᱥᱛᱤ ᱟᱨ ᱢᱟᱯᱷ ᱨᱮᱭᱟᱜ ᱦᱚᱨ᱾",
    h1="ᱴᱮᱠᱥ ᱰᱤᱢᱟᱱᱰ ᱥᱩᱫ ᱠᱮᱞᱠᱩᱞᱮᱴᱚᱨ",
    lede="ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱵᱤᱵᱷᱟᱜ ᱠᱷᱚᱱ ᱰᱤᱢᱟᱱᱰ ᱱᱳᱴᱤᱥ (notice of demand) ᱧᱟᱢ ᱠᱮᱫᱟᱢ ᱠᱷᱟᱱ᱾ ᱴᱟᱠᱟ, ᱱᱳᱴᱤᱥ ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ ᱟᱨ ᱟᱢ ᱡᱟᱦᱟᱸ ᱮᱢᱟᱠᱟᱫᱟ ᱚᱱᱟ ᱚᱞ ᱢᱮ᱾ ᱮᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ, ᱛᱟᱭᱚᱢ ᱯᱚᱨᱛᱤ ᱪᱟᱸᱫᱚ ᱨᱮᱭᱟᱜ ᱥᱩᱫ, ᱟᱨ ᱠᱤᱥᱛᱤ, ᱵᱟᱹᱲᱛᱤ ᱚᱠᱛᱚ ᱥᱮ ᱥᱩᱫ ᱢᱟᱯᱷ ᱛᱤᱥ ᱫᱟᱵᱤ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ, ᱧᱮᱞ ᱢᱮ᱾",
    small="1 ᱮᱯᱨᱤᱞ 2026 ᱠᱷᱚᱱ ᱧᱟᱢᱟᱠᱟᱱ ᱰᱤᱢᱟᱱᱰ ᱱᱳᱴᱤᱥ ᱞᱟᱹᱜᱤᱫ, ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱤᱱ, 2025 ᱞᱮᱠᱟᱛᱮ᱾ ᱯᱚᱨᱛᱤ ᱮᱢᱟ ᱱᱳᱴᱤᱥ ᱴᱟᱠᱟ ᱠᱷᱚᱱ ᱠᱟᱹᱢᱚᱜᱼᱟ, ᱢᱟᱨᱮ ᱟᱜᱟᱢ᱾ ᱱᱚᱣᱟ ᱢᱤᱛ ᱠᱟᱢᱤ ᱠᱟᱜᱚᱡ (worksheet) ᱠᱟᱱᱟ: ᱮᱢᱟ ᱞᱟᱹᱠᱛᱤ ᱴᱟᱠᱟ ᱫᱚ ᱤ-ᱯᱷᱟᱭᱤᱞᱤᱝ ᱯᱚᱨᱴᱟᱞ ᱨᱮ ᱩᱫᱩᱜ ᱰᱤᱢᱟᱱᱰ ᱠᱟᱱᱟ᱾" + " " + SHORT,
    secs=[("ᱟᱤᱱ ᱪᱮᱫ ᱢᱮᱱᱟᱜᱼᱟ", [
        f"ᱱᱳᱴᱤᱥ ᱧᱟᱢ ᱫᱤᱱ ᱠᱷᱚᱱ {_N} ᱫᱤᱱ ᱵᱷᱤᱛᱨᱤ ᱮᱢᱟ ᱢᱮ, ᱥᱮ ᱱᱳᱴᱤᱥ ᱨᱮ ᱚᱞᱟᱠᱟᱱ ᱠᱟᱹᱢ ᱚᱠᱛᱚ ᱵᱷᱤᱛᱨᱤ (ᱫᱷᱟᱨᱟ 411(1), ᱢᱟᱨᱮ 220(1))᱾",
        f"ᱛᱟᱭᱚᱢ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱨᱮᱭᱟᱜ ᱛᱟᱭᱚᱢ ᱫᱤᱱ ᱠᱷᱚᱱ ᱮᱢᱟ ᱫᱤᱱ ᱦᱟᱵᱤᱪ, ᱯᱚᱨᱛᱤ ᱪᱟᱸᱫᱚ ᱥᱮ ᱪᱟᱸᱫᱚ ᱨᱮᱭᱟᱜ ᱦᱟᱹᱴᱤᱧ ᱨᱮ {_R} ᱥᱚᱦᱡ ᱥᱩᱫ (ᱫᱷᱟᱨᱟ 411(3), ᱢᱟᱨᱮ 220(2))᱾ ᱪᱟᱸᱫᱚ ᱨᱮᱭᱟᱜ ᱦᱟᱹᱴᱤᱧ ᱯᱩᱨᱟ ᱪᱟᱸᱫᱚ ᱞᱮᱠᱷᱟᱚᱜᱼᱟ (ᱱᱤᱭᱚᱢ 269(b)), ᱟᱨ ᱴᱟᱠᱟ {_RS} ᱨᱮᱭᱟᱜ ᱜᱩᱱᱚ ᱦᱟᱵᱤᱪ ᱞᱟᱛᱟᱨ ᱥᱟᱯᱷᱟᱚᱜᱼᱟ (ᱱᱤᱭᱚᱢ 269(c))᱾",
        "ᱚᱠᱟ ᱪᱟᱸᱫᱚ, ᱱᱚᱣᱟ ᱟᱤᱱ ᱨᱮᱭᱟᱜ ᱚᱞ ᱵᱟᱝ ᱴᱷᱤᱠ ᱮᱟ: ᱱᱚᱣᱟ ᱥᱟᱦᱴᱟ ᱚᱠᱛᱚ ᱮᱛᱚᱦᱚᱵ ᱠᱷᱚᱱ ᱪᱟᱸᱫᱚ ᱞᱮᱠᱷᱟ ᱮᱟ, ᱟᱢ ᱠᱟᱹᱞᱮᱱᱰᱟᱨ ᱪᱟᱸᱫᱚ ᱵᱟᱝ ᱵᱟᱪᱷᱟᱣ ᱦᱟᱵᱤᱪ, ᱟᱨ ᱮᱴᱟᱜ ᱪᱟᱞ ᱨᱮᱭᱟᱜ ᱯᱷᱚᱞ ᱦᱚ ᱩᱫᱩᱜᱟ᱾ ᱯᱚᱨᱛᱤ ᱮᱢᱟ ᱱᱳᱴᱤᱥ ᱴᱟᱠᱟ ᱠᱷᱚᱱ ᱠᱟᱹᱢᱚᱜᱼᱟ, ᱢᱟᱨᱮ ᱟᱜᱟᱢ; ᱵᱤᱵᱷᱟᱜ ᱮᱢᱟ ᱴᱮᱠᱥ ᱟᱨ ᱥᱩᱫ ᱨᱮ ᱪᱮᱫ ᱞᱮᱠᱟ ᱦᱟᱹᱴᱤᱧ ᱮᱟ, ᱱᱚᱣᱟ ᱱᱚᱸᱰᱮ ᱴᱷᱤᱠ ᱵᱟᱝ᱾",
    ]), ("ᱠᱤᱥᱛᱤ, ᱢᱟᱯᱷ ᱟᱨ ᱟᱯᱤᱞ", [
        "ᱵᱟᱹᱲᱛᱤ ᱚᱠᱛᱚ ᱥᱮ ᱠᱤᱥᱛᱤ: ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱞᱟᱦᱟ ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱟᱨ (Assessing Officer) ᱴᱷᱮᱱ ᱫᱚᱨᱚᱠᱷᱚᱥ ᱮᱢ ᱢᱮ (ᱫᱷᱟᱨᱟ 411(5))᱾ ᱛᱟᱭᱚᱢ ᱡᱩᱫᱤ ᱢᱤᱫ ᱠᱤᱥᱛᱤ ᱟᱲᱟᱜᱚᱜ, ᱵᱟᱠᱤ ᱡᱚᱛᱚ ᱴᱟᱠᱟ ᱚᱱᱟ ᱫᱤᱱ ᱠᱷᱚᱱ ᱜᱮ ᱰᱤᱯᱷᱚᱞᱴ ᱨᱮ (ᱫᱷᱟᱨᱟ 411(11))᱾",
        "ᱥᱩᱫ ᱢᱟᱯᱷ: ᱯᱮᱭᱟ ᱥᱚᱨᱛᱚ ᱛᱟᱦᱮᱸ ᱠᱷᱟᱱ ᱫᱚᱨᱚᱠᱷᱚᱥ ᱨᱮ ᱥᱩᱫ ᱠᱟᱹᱢ ᱥᱮ ᱢᱟᱯᱷ ᱦᱩᱭᱩᱜ ᱫᱟᱲᱮᱭᱟᱜᱼᱟ: ᱮᱢᱟ ᱨᱮ ᱥᱟᱹᱨᱤ ᱮᱴᱠᱮ, ᱰᱷᱮᱨ ᱟᱢᱟᱜ ᱥᱟᱹᱠᱷᱭᱟᱹᱛ ᱵᱟᱦᱨᱮ, ᱟᱨ ᱟᱢ ᱮᱥᱮᱥᱢᱮᱱᱴ ᱟᱨ ᱟᱫᱟᱭ ᱨᱮ ᱜᱚᱲᱚ ᱮᱢᱟᱠᱟᱫᱟ (ᱫᱷᱟᱨᱟ 411(7))᱾ ᱫᱚᱨᱚᱠᱷᱚᱥ ᱧᱟᱢ ᱪᱟᱸᱫᱚ ᱪᱟᱵᱟ ᱠᱷᱚᱱ 12 ᱪᱟᱸᱫᱚ ᱵᱷᱤᱛᱨᱤ ᱦᱩᱠᱩᱢ (ᱫᱷᱟᱨᱟ 411(8))᱾",
        "ᱟᱯᱤᱞ ᱠᱟᱫᱟᱢ ᱠᱷᱟᱱ: ᱟᱯᱤᱞ ᱛᱟᱦᱮᱸ ᱚᱠᱛᱚ ᱨᱮ ᱵᱤᱵᱟᱫ ᱴᱟᱠᱟ ᱞᱟᱹᱜᱤᱫ ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱟᱨ ᱟᱢ ᱰᱤᱯᱷᱚᱞᱴ ᱞᱮᱠᱟ ᱵᱟᱝ ᱞᱮᱠᱷᱟ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ (ᱫᱷᱟᱨᱟ 411(12)); ᱱᱚᱣᱟ ᱛᱮ ᱟᱫᱟᱭ ᱛᱤᱝᱜᱩᱜᱼᱟ, ᱥᱩᱫ ᱵᱟᱝ᱾ ᱟᱯᱤᱞ ᱨᱮ ᱰᱤᱢᱟᱱᱰ ᱠᱟᱹᱢᱚᱜ ᱠᱷᱟᱱ ᱥᱩᱫ ᱦᱚ ᱠᱟᱹᱢᱚᱜᱼᱟ, ᱟᱨ ᱵᱟᱹᱲᱛᱤ ᱮᱢᱟᱠᱟᱱ ᱨᱩᱣᱟᱹᱲᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 411(6))᱾ ᱫᱷᱟᱨᱟ 439 ᱡᱚᱨᱤᱢᱟᱱᱟ ᱰᱤᱢᱟᱱᱰ ᱨᱮ ᱟᱯᱤᱞ ᱦᱩᱠᱩᱢ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱵᱤᱪ ᱥᱩᱫ ᱵᱟᱹᱱᱩᱜ (ᱫᱷᱟᱨᱟ 411(3)(b), ᱯᱷᱤᱱᱟᱱᱥ ᱟᱤᱱ, 2026)᱾",
        "1 ᱮᱯᱨᱤᱞ 2026 ᱞᱟᱦᱟ ᱧᱟᱢᱟᱠᱟᱱ ᱱᱳᱴᱤᱥ 1961 ᱟᱤᱱ (ᱫᱷᱟᱨᱟ 220) ᱞᱟᱛᱟᱨ ᱨᱮ ᱦᱤᱡᱩᱜᱼᱟ; ᱚᱱᱟ ᱨᱮᱭᱟᱜ ᱞᱮᱠᱷᱟ ᱱᱚᱸᱰᱮ ᱵᱟᱹᱱᱩᱜ᱾",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "ᱥᱮᱴᱮᱨᱟᱠᱟᱱ ᱠᱟᱹᱞᱮᱱᱰᱟᱨ ᱪᱟᱸᱫᱚ",
    "months from the start date": "ᱮᱛᱚᱦᱚᱵ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱪᱟᱸᱫᱚ",
    "calendar months": "ᱠᱟᱹᱞᱮᱱᱰᱟᱨ ᱪᱟᱸᱫᱚ",
    "months counted from the start date": "ᱮᱛᱚᱦᱚᱵ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱞᱮᱠᱷᱟᱠᱟᱱ ᱪᱟᱸᱫᱚ",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "ᱪᱟᱸᱫᱚ ᱨᱮᱭᱟᱜ ᱦᱟᱹᱴᱤᱧ ᱱᱚᱣᱟ ᱞᱮᱠᱟ ᱞᱮᱠᱷᱟ ᱢᱮ",
    "Each calendar month touched":
        "ᱥᱮᱴᱮᱨᱟᱠᱟᱱ ᱯᱚᱨᱛᱤ ᱠᱟᱹᱞᱮᱱᱰᱟᱨ ᱪᱟᱸᱫᱚ",
    "Months from the start date":
        "ᱮᱛᱚᱦᱚᱵ ᱢᱟᱹᱦᱤᱛ ᱠᱷᱚᱱ ᱪᱟᱸᱫᱚ",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ᱟᱤᱱ ᱨᱮ “every month or part of a month” ᱢᱮᱱᱟᱜᱼᱟ ᱢᱮᱱᱠᱷᱟᱱ ᱚᱠᱟ ᱪᱟᱸᱫᱚ ᱵᱟᱝ᱾ ᱠᱟᱹᱞᱮᱱᱰᱟᱨ ᱪᱟᱸᱫᱚ ᱢᱤᱛ ᱞᱮᱠᱟ ᱥᱮ ᱵᱟᱹᱲᱛᱤ ᱮᱢᱟ᱾",
    "The notice of demand":
        "ᱰᱤᱢᱟᱱᱰ ᱱᱳᱴᱤᱥ",
    "Amount in the notice":
        "ᱱᱳᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱴᱟᱠᱟ",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "ᱰᱤᱢᱟᱱᱰ ᱱᱳᱴᱤᱥ ᱨᱮ ᱫᱟᱵᱤᱟᱠᱟᱱ ᱴᱮᱠᱥ, ᱥᱩᱫ ᱥᱮ ᱡᱚᱨᱤᱢᱟᱱᱟ",
    "Date the notice was served on you":
        "ᱟᱢ ᱱᱳᱴᱤᱥ ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ",
    "The day you received it, not the date printed on it":
        "ᱟᱢ ᱧᱟᱢ ᱫᱤᱱ, ᱚᱱᱟ ᱨᱮ ᱪᱷᱟᱯᱟᱠᱟᱱ ᱢᱟᱹᱦᱤᱛ ᱵᱟᱝ",
    "Days allowed to pay":
        "ᱮᱢᱟ ᱞᱟᱹᱜᱤᱫ ᱮᱢᱟᱠᱟᱱ ᱫᱤᱱ",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"ᱯᱷᱟᱸᱠᱟ ᱠᱷᱟᱱ: {_N}᱾ ᱱᱳᱴᱤᱥ ᱨᱮ ᱠᱟᱹᱢ ᱚᱠᱛᱚ ᱮᱢᱟᱠᱟᱱ ᱠᱷᱟᱱ ᱜᱮᱭᱮ ᱚᱞ ᱢᱮ",
    "What you have paid":
        "ᱟᱢ ᱪᱮᱫ ᱮᱢᱟᱠᱟᱫᱟ",
    "Paid on":
        "ᱮᱢᱟ ᱢᱟᱹᱦᱤᱛ",
    "Blank if nothing is paid yet":
        "ᱱᱤᱛ ᱦᱟᱵᱤᱪ ᱪᱮᱫ ᱦᱚ ᱵᱟᱝ ᱮᱢᱟᱠᱟᱫ ᱠᱷᱟᱱ ᱯᱷᱟᱸᱠᱟ ᱟᱲᱟᱜ ᱢᱮ",
    "Blank if nothing more was paid":
        "ᱟᱨᱦᱚᱸ ᱪᱮᱫ ᱦᱚ ᱵᱟᱝ ᱮᱢᱟᱠᱟᱫ ᱠᱷᱟᱱ ᱯᱷᱟᱸᱠᱟ ᱟᱲᱟᱜ ᱢᱮ",
    "Work out interest up to":
        "ᱱᱚᱣᱟ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱵᱤᱪ ᱥᱩᱫ ᱞᱮᱠᱷᱟ ᱢᱮ",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "ᱵᱟᱠᱤ ᱴᱟᱠᱟ ᱞᱟᱹᱜᱤᱫ: ᱟᱢ ᱮᱢᱟ ᱩᱯᱟᱭ ᱫᱤᱱ᱾ ᱯᱷᱟᱸᱠᱟ ᱠᱷᱟᱱ: ᱛᱮᱦᱮᱧ",
    "Appeal, and counting months":
        "ᱟᱯᱤᱞ, ᱟᱨ ᱪᱟᱸᱫᱚ ᱞᱮᱠᱷᱟ",
    "Have you filed an appeal against this demand?":
        "ᱱᱚᱣᱟ ᱰᱤᱢᱟᱱᱰ ᱵᱤᱨᱩᱫᱷ ᱟᱢ ᱟᱯᱤᱞ ᱠᱟᱫᱟᱢ ᱥᱮ?",
    "Interest on this demand":
        "ᱱᱚᱣᱟ ᱰᱤᱢᱟᱱᱰ ᱨᱮ ᱥᱩᱫ",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "ᱥᱩᱫ ᱧᱮᱞ ᱞᱟᱹᱜᱤᱫ ᱱᱳᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱴᱟᱠᱟ ᱟᱨ ᱚᱱᱟ ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾",
    "Understand the notice":
        "ᱱᱳᱴᱤᱥ ᱵᱩᱡᱷᱟᱹᱣ ᱢᱮ",
    "Check a 143(1) intimation":
        "143(1) ᱠᱷᱚᱵᱚᱨ ᱧᱮᱞ ᱢᱮ",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "ᱨᱮᱴ ᱵᱟᱝ ᱞᱳᱰ ᱮᱱᱟ᱾ ᱥᱟᱦᱴᱟ ᱟᱨᱦᱚᱸ ᱞᱳᱰ ᱢᱮ᱾",
    "Enter the amount in the notice and the date it was served on you.":
        "ᱱᱳᱴᱤᱥ ᱨᱮᱭᱟᱜ ᱴᱟᱠᱟ ᱟᱨ ᱟᱢ ᱚᱱᱟ ᱧᱟᱢ ᱢᱟᱹᱦᱤᱛ ᱚᱞ ᱢᱮ᱾",
    "The amount can’t be below zero.":
        "ᱴᱟᱠᱟ ᱥᱩᱱᱩᱢ ᱠᱷᱚᱱ ᱠᱟᱹᱢ ᱵᱟᱝ ᱦᱩᱭᱩᱜ ᱫᱟᱨᱮᱟᱜᱼᱟ᱾",
    "A payment can’t be below zero.":
        "ᱮᱢᱟ ᱥᱩᱱᱩᱢ ᱠᱷᱚᱱ ᱠᱟᱹᱢ ᱵᱟᱝ ᱦᱩᱭᱩᱜ ᱫᱟᱨᱮᱟᱜᱼᱟ᱾",
    "Each payment needs both an amount and the date it was paid.":
        "ᱯᱚᱨᱛᱤ ᱮᱢᱟ ᱨᱮᱭᱟᱜ ᱴᱟᱠᱟ ᱟᱨ ᱮᱢᱟ ᱢᱟᱹᱦᱤᱛ, ᱵᱟᱨᱭᱟ ᱜᱮ ᱞᱟᱹᱠᱛᱤ᱾",
    "A payment can’t be dated before the notice was served.":
        "ᱮᱢᱟ ᱢᱟᱹᱦᱤᱛ ᱱᱳᱴᱤᱥ ᱧᱟᱢ ᱞᱟᱦᱟ ᱵᱟᱝ ᱦᱩᱭᱩᱜ ᱫᱟᱨᱮᱟᱜᱼᱟ᱾",
    "The payments add up to more than the amount in the notice.":
        "ᱮᱢᱟ ᱠᱚᱣᱟᱜ ᱡᱚᱛᱚ ᱱᱳᱴᱤᱥ ᱴᱟᱠᱟ ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱠᱟᱱᱟ᱾",
    "The date to work out interest up to can’t be before the notice was served.":
        "ᱚᱠᱟ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱵᱤᱪ ᱥᱩᱫ ᱞᱮᱠᱷᱟ ᱦᱩᱭᱩᱜ, ᱚᱱᱟ ᱱᱳᱴᱤᱥ ᱧᱟᱢ ᱞᱟᱦᱟ ᱵᱟᱝ ᱦᱩᱭᱩᱜ ᱫᱟᱨᱮᱟᱜᱼᱟ᱾",
    "As you entered":
        "ᱟᱢ ᱚᱞᱟᱠᱟᱫ ᱞᱮᱠᱟ",
    "Last date to pay, section 411(1)":
        "ᱮᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ, ᱫᱷᱟᱨᱟ 411(1)",
    "Paid by the last date: no interest":
        "ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱵᱤᱪ ᱮᱢᱟᱠᱟᱱᱟ: ᱥᱩᱫ ᱵᱟᱹᱱᱩᱜ",
    "Interest in all, section 411(3)":
        "ᱡᱚᱛᱚ ᱥᱩᱫ, ᱫᱷᱟᱨᱟ 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>ᱟᱯᱤᱞ ᱠᱟᱫᱟᱢ᱾</b> ᱟᱯᱤᱞ ᱛᱟᱦᱮᱸ ᱚᱠᱛᱚ ᱨᱮ ᱵᱤᱵᱟᱫ ᱴᱟᱠᱟ ᱞᱟᱹᱜᱤᱫ ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱟᱨ ᱟᱢ ᱰᱤᱯᱷᱚᱞᱴ ᱞᱮᱠᱟ ᱵᱟᱝ ᱞᱮᱠᱷᱟ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱭ (ᱫᱷᱟᱨᱟ 411(12))᱾ ᱱᱚᱣᱟ ᱛᱮ ᱟᱫᱟᱭ ᱛᱤᱝᱜᱩᱜᱼᱟ, ᱢᱮᱱᱠᱷᱟᱱ ᱥᱩᱫ ᱵᱟᱝ ᱛᱤᱝᱜᱩᱜᱼᱟ᱾ ᱟᱯᱤᱞ ᱨᱮ ᱰᱤᱢᱟᱱᱰ ᱠᱟᱹᱢᱚᱜ ᱠᱷᱟᱱ ᱥᱩᱫ ᱦᱚ ᱠᱟᱹᱢᱚᱜᱼᱟ ᱟᱨ ᱵᱟᱹᱲᱛᱤ ᱮᱢᱟᱠᱟᱱ ᱨᱩᱣᱟᱹᱲ ᱮᱢᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 411(6))᱾",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "ᱡᱩᱫᱤ ᱱᱚᱣᱟ ᱰᱤᱢᱟᱱᱰ ᱫᱷᱟᱨᱟ 439 ᱡᱚᱨᱤᱢᱟᱱᱟ ᱨᱮᱭᱟᱜ ᱠᱟᱱᱟ, ᱟᱯᱤᱞ ᱦᱩᱠᱩᱢ ᱢᱟᱹᱦᱤᱛ ᱦᱟᱵᱤᱪ ᱥᱩᱫ ᱵᱟᱝ ᱞᱟᱜᱟᱣ ᱚᱜᱼᱟ (ᱫᱷᱟᱨᱟ 411(3)(b))᱾",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>ᱢᱟᱯᱷ᱾</b> ᱱᱚᱣᱟ ᱥᱩᱫ ᱮᱢᱟ ᱨᱮ ᱥᱟᱹᱨᱤ ᱮᱴᱠᱮ ᱦᱩᱭᱩᱜ ᱠᱷᱟᱱ, ᱰᱷᱮᱨ ᱟᱢᱟᱜ ᱥᱟᱹᱠᱷᱭᱟᱹᱛ ᱵᱟᱦᱨᱮ ᱛᱟᱦᱮᱸ ᱠᱷᱟᱱ, ᱟᱨ ᱟᱢ ᱮᱥᱮᱥᱢᱮᱱᱴ ᱟᱨ ᱟᱫᱟᱭ ᱨᱮ ᱜᱚᱲᱚ ᱮᱢᱟᱠᱟᱫ ᱠᱷᱟᱱ, ᱱᱚᱣᱟ ᱠᱟᱹᱢ ᱥᱮ ᱢᱟᱯᱷ ᱞᱟᱹᱜᱤᱫ ᱫᱚᱨᱚᱠᱷᱚᱥ ᱮᱢ ᱫᱟᱲᱮᱭᱟᱜᱼᱟᱢ (ᱫᱷᱟᱨᱟ 411(7))᱾",
    "No interest on these dates.":
        "ᱱᱚᱣᱟ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱥᱩᱫ ᱵᱟᱹᱱᱩᱜ᱾",
    "No interest <em>on these dates</em>":
        "<em>ᱱᱚᱣᱟ ᱢᱟᱹᱦᱤᱛ ᱨᱮ</em> ᱥᱩᱫ ᱵᱟᱹᱱᱩᱜ",
    "No interest on these dates": "ᱱᱚᱣᱟ ᱢᱟᱹᱦᱤᱛ ᱨᱮ ᱥᱩᱫ ᱵᱟᱹᱱᱩᱜ",
    "Last date to pay":
        "ᱮᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ",
    "Interest starts":
        "ᱥᱩᱫ ᱮᱛᱚᱦᱚᱵ",
    "Paid":
        "ᱮᱢᱟᱠᱟᱱ",
    "Still unpaid":
        "ᱱᱤᱛ ᱦᱚᱸ ᱵᱟᱠᱤ",
    "Interest":
        "ᱥᱩᱫ",
    "Total with the unpaid amount":
        "ᱵᱟᱠᱤ ᱴᱟᱠᱟ ᱥᱟᱶ ᱡᱚᱛᱚ",
    "Step":
        "ᱥᱟᱨ",
    "How":
        "ᱪᱮᱫ ᱞᱮᱠᱟ",
    "Amount":
        "ᱴᱟᱠᱟ",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "ᱮᱢᱟ $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "ᱥᱩᱫ: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "ᱮᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ: $1᱾ ᱪᱟᱸᱫᱚ ᱞᱮᱠᱷᱟ ᱪᱟᱞ: $2᱾"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "ᱱᱚᱣᱟ ᱟᱨᱡᱟᱣ ᱴᱮᱠᱥ ᱟᱤᱱ, 2025 ᱞᱮᱠᱟᱛᱮ $1 ᱠᱷᱚᱱ ᱧᱟᱢᱟᱠᱟᱱ ᱱᱳᱴᱤᱥ ᱞᱟᱹᱜᱤᱫ ᱠᱟᱱᱟ᱾ ᱢᱟᱨᱮ ᱱᱳᱴᱤᱥ ᱨᱮ ᱚᱱᱟ ᱢᱟᱹᱦᱤᱛ ᱞᱟᱦᱟ ᱚᱠᱛᱚ ᱞᱟᱹᱜᱤᱫ 1961 ᱟᱤᱱ (ᱫᱷᱟᱨᱟ 220) ᱞᱟᱜᱟᱣ ᱚᱜᱼᱟ᱾"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "ᱮᱢᱟ ᱞᱟᱹᱜᱤᱫ ᱮᱢᱟᱠᱟᱱ ᱫᱤᱱ $1 ᱠᱷᱚᱱ ᱵᱟᱹᱲᱛᱤ ᱵᱟᱝ ᱦᱩᱭᱩᱜ ᱫᱟᱨᱮᱟᱜᱼᱟ (ᱫᱷᱟᱨᱟ 411(1))᱾"),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 ᱠᱷᱚᱱ $1 ᱫᱤᱱ, ᱱᱳᱴᱤᱥ ᱧᱟᱢ ᱫᱤᱱ"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 ᱨᱮ $1 ᱮᱢᱟᱠᱟᱱᱟ"),
    (r"^Still unpaid: " + A + r"$",
     "ᱱᱤᱛ ᱦᱚᱸ ᱵᱟᱠᱤ: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 ᱨᱮ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱵᱟᱝ ᱯᱟᱨᱚᱢᱟᱠᱟᱱᱟ: ᱥᱩᱫ ᱵᱟᱹᱱᱩᱜ"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 ᱠᱷᱚᱱ $2 ᱦᱟᱵᱤᱪ: $3 ($4)᱾ $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>ᱞᱮᱠᱷᱟ ᱨᱮᱭᱟᱜ ᱮᱴᱟᱜ ᱪᱟᱞ᱾</b> $1 ᱥᱟᱶ ᱥᱩᱫ $3 ᱵᱚᱫᱚᱞ $2 ᱦᱩᱭᱩᱜᱼᱟ᱾ ᱟᱤᱱ ᱚᱠᱟ ᱪᱟᱸᱫᱚ ᱢᱮᱱᱟᱜᱼᱟ ᱚᱱᱟ ᱵᱟᱝ ᱢᱮᱱᱟᱜᱼᱟ᱾"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "ᱥᱩᱫ ᱞᱮᱠᱷᱟ ᱞᱟᱦᱟ ᱯᱚᱨᱛᱤ ᱴᱟᱠᱟ $1 ᱨᱮᱭᱟᱜ ᱜᱩᱱᱚ ᱦᱟᱵᱤᱪ ᱞᱟᱛᱟᱨ ᱥᱟᱯᱷᱟᱠᱟᱱᱟ (ᱱᱤᱭᱚᱢ 269(c))᱾"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>ᱵᱟᱹᱲᱛᱤ ᱚᱠᱛᱚ ᱥᱮ ᱠᱤᱥᱛᱤ ᱞᱟᱹᱠᱛᱤ?</b> $1 ᱞᱟᱦᱟ ᱮᱥᱮᱥᱤᱝ ᱚᱯᱷᱤᱥᱟᱨ (Assessing Officer) ᱴᱷᱮᱱ ᱫᱚᱨᱚᱠᱷᱚᱥ ᱮᱢ ᱢᱮ (ᱫᱷᱟᱨᱟ 411(5))᱾"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ ᱯᱟᱨᱚᱢᱮᱱᱟ᱾</b> ᱵᱟᱠᱤ ᱴᱟᱠᱟ ᱨᱮ ᱪᱟᱸᱫᱚ ᱨᱮ $1 ᱥᱩᱫ ᱪᱟᱞᱟᱜᱼᱟ, ᱟᱨ ᱟᱢ ᱰᱤᱯᱷᱚᱞᱴ (in default) ᱞᱮᱠᱟ ᱞᱮᱠᱷᱟᱚᱜ ᱠᱟᱱᱟᱢ (ᱫᱷᱟᱨᱟ 411(10))᱾"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "ᱴᱮᱠᱥ ᱰᱤᱢᱟᱱᱰ ᱨᱮ ᱥᱩᱫ: $2 ᱱᱳᱴᱤᱥ ᱨᱮ $1, ᱮᱢᱟ ᱨᱮᱭᱟᱜ ᱢᱩᱪᱟᱹᱫ ᱢᱟᱹᱦᱤᱛ $3᱾ TaxBachat ᱨᱮ ᱞᱮᱠᱷᱟᱟᱠᱟᱱᱟ; ᱥᱟᱞᱦᱟ ᱵᱟᱝ᱾"),
]
