"""Manipuri page hi/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.mni.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RS
from tools.partner_pay import RULE as R

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:.4f}".rstrip("0").rstrip(".") + "%"


def _inr(n):
    s = str(int(n))
    if len(s) > 3:
        h, t = s[:-3], s[-3:]
        g = []
        while len(h) > 2:
            g.insert(0, h[-2:])
            h = h[:-2]
        if h:
            g.insert(0, h)
        s = ",".join(g) + "," + t
    return "₹" + s


_d = entity()
_E, _CESS = _d["E"], _d["cess"]
_F, _C, _C2 = _E["firm"], _E["company"], _E["company200"]
_FIRM_R, _C2_R = _pc(_F["rate"]), _pc(_C2["rate"])
_C2_ALL = _pc(round(_C2["rate"] * (1 + _C2["sur"][0][1]) * (1 + _CESS), 6))

PAGE = dict(
    name="ꯃꯄꯨ ꯑꯃ, ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ ꯀꯝꯄꯅꯤ: ꯇꯦꯛꯁ ꯆꯡꯗꯝꯅꯕ",
    title=f"ꯃꯄꯨ ꯑꯃ, ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ ꯀꯝꯄꯅꯤ: ꯇꯦꯛꯁ ꯆꯡꯗꯝꯅꯕ, {Y} | {C.SITE_NAME}",
    desc=f"ꯕꯤꯖꯤꯅꯦꯁꯒꯤ ꯃꯅꯕ ꯄ꯭ꯔꯐꯤꯠꯇ {Y}ꯒꯤ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯌꯦꯡꯕꯤꯌꯨ: ꯃꯄꯨ ꯑꯃ ꯑꯣꯏꯅ, ꯄꯥꯠꯅꯔꯁꯤꯞ ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ LLP ꯑꯣꯏꯅ, ꯑꯃꯁꯨꯡ ꯄ꯭ꯔꯥꯏꯚꯦꯠ ꯀꯝꯄꯅꯤ ꯑꯣꯏꯅ, ꯃꯄꯨꯁꯤꯡꯅ ꯁꯦꯜ ꯂꯧꯊꯣꯛꯄꯒꯤ ꯇꯦꯛꯁ ꯌꯥꯎꯅ꯫"
         "",
    blurb="ꯕꯤꯖꯤꯅꯦꯁꯒꯤ ꯃꯅꯕ ꯄ꯭ꯔꯐꯤꯠꯇ ꯃꯄꯨ ꯑꯃ, ꯄꯥꯠꯅꯔꯁꯤꯞ ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ LLP, ꯑꯃꯁꯨꯡ ꯑꯄꯤꯛꯄ ꯄ꯭ꯔꯥꯏꯚꯦꯠ ꯀꯝꯄꯅꯤꯒꯤ ꯇꯦꯛꯁ, ꯃꯄꯨꯁꯤꯡꯅ ꯁꯦꯜ ꯂꯧꯊꯣꯛꯄꯒꯤ ꯇꯦꯛꯁ ꯌꯥꯎꯅ꯫",
    h1="ꯃꯄꯨ ꯑꯃ, ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ ꯀꯝꯄꯅꯤ: ꯇꯦꯛꯁ ꯆꯡꯗꯝꯅꯕ",
    lede=f"ꯆꯍꯤ ꯑꯃꯒꯤ ꯕꯤꯖꯤꯅꯦꯁ ꯄ꯭ꯔꯐꯤꯠ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯇꯦꯛꯁ ꯆꯍꯤ {Y}ꯒꯤ ꯇꯦꯛꯁ ꯌꯦꯡꯕꯤꯌꯨ: ꯅꯍꯥꯛ ꯃꯁꯥꯅ ꯃꯄꯨ ꯑꯃ (sole proprietor) ꯑꯣꯏꯅ ꯆꯠꯂꯕꯗꯤ, ꯄꯥꯠꯅꯔꯁꯤꯞ ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ LLP ꯑꯣꯏꯅ, ꯅꯠꯇ꯭ꯔꯒ ꯑꯄꯤꯛꯄ ꯄ꯭ꯔꯥꯏꯚꯦꯠ ꯀꯝꯄꯅꯤ ꯑꯣꯏꯅ, ꯃꯄꯨꯁꯤꯡꯅ ꯁꯦꯜ ꯂꯧꯊꯣꯛꯄꯗ ꯀꯛꯄ ꯇꯦꯛꯁ ꯌꯥꯎꯅ꯫ ꯇꯦꯛꯁ ꯈꯛ ꯂꯧꯔꯤ, ꯃꯋꯣꯡ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯈꯔꯆ ꯅꯠꯇꯦ꯫"
         ""
         "",
    small="ꯃꯁꯤ ꯄꯥꯎꯖꯦꯜ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ; ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯗꯤꯄꯥꯔꯠꯃꯦꯟꯠ ꯅꯠꯇ꯭ꯔꯒ ꯁꯔꯀꯥꯔꯒꯤ ꯀꯔꯤ ꯑꯃꯇ ꯅꯠꯇꯦ꯫ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯈꯛ ꯂꯧꯔꯤ: ꯀꯝꯄ꯭ꯂꯤꯌꯦꯟꯁ, ꯑꯣꯗꯤꯠ, ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕ ꯑꯃꯁꯨꯡ ꯂꯥꯌꯕꯤꯂꯤꯇꯤ ꯅꯠꯇꯦ꯫ ꯃꯄꯨ ꯈꯨꯗꯤꯡꯃꯛ ꯔꯦꯁꯤꯗꯦꯟꯠ ꯃꯤ ꯑꯣꯏꯅ, ꯃꯅꯕ ꯁꯔꯨꯛ ꯑꯃꯁꯨꯡ ꯃꯅꯕ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝꯒ ꯂꯣꯏꯅ ꯂꯧꯔꯤ, ꯑꯗꯨꯒ ꯃꯄꯨ ꯈꯨꯗꯤꯡꯃꯛꯅ ꯇꯦꯛꯁ ꯍꯟꯊꯕ ꯔꯦꯖꯤꯝ ꯈꯟꯂꯤ꯫ ꯕꯤꯖꯤꯅꯦꯁꯒꯤ ꯃꯋꯣꯡ ꯈꯟꯕ ꯅꯠꯇ꯭ꯔꯒ ꯍꯣꯡꯕꯒꯤ ꯃꯃꯡꯗ ꯆꯥꯔꯇꯔꯗ ꯑꯀꯥꯎꯟꯇꯦꯟꯠ ꯑꯃꯒ ꯎꯅꯥꯕꯤꯌꯨ꯫ "
          ""
          "" + SHORT,
    secs=[("ꯃꯋꯣꯡ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯍꯤꯁꯥꯕ ꯀꯔꯝꯅ ꯇꯧꯔꯤꯕꯒꯦ", [
        "ꯃꯄꯨ ꯑꯃ: ꯄ꯭ꯔꯐꯤꯠ ꯄꯨꯝꯅꯃꯛ ꯅꯍꯥꯛꯀꯤ ꯕꯤꯖꯤꯅꯦꯁ ꯏꯟꯀꯝꯅꯤ, ꯇꯦꯛꯁ ꯍꯟꯊꯕ ꯔꯦꯖꯤꯝꯗ ꯅꯍꯥꯛꯀꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ꯫ ꯇꯔꯅꯣꯚꯔ ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯁ꯭ꯀꯤꯝꯗ ꯆꯟꯂꯕꯗꯤ ꯑꯃꯁꯨꯡ ꯃꯒꯤ ꯄ꯭ꯔꯐꯤꯠ (ꯇꯔꯅꯣꯚꯔꯒꯤ 6% ꯅꯠꯇ꯭ꯔꯒ 8%, ꯄ꯭ꯔꯣꯐꯦꯁꯟꯒꯤ ꯐꯡꯕꯒꯤ 50%) ꯅꯍꯥꯛꯀꯤ ꯇꯁꯦꯡꯕ ꯄ꯭ꯔꯐꯤꯠꯗꯒꯤ ꯍꯟꯊꯕꯗꯤ, ꯃꯁꯤꯡ ꯑꯗꯨꯁꯨ ꯎꯠꯂꯤ꯫"
        ""
        "",
        f"ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ LLP: ꯐꯔꯝꯅ ꯀ꯭ꯌꯥꯄꯤꯇꯜꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ({R['intMax']}% ꯐꯥꯎꯕ) ꯑꯃꯁꯨꯡ ꯊꯕꯛ ꯇꯧꯕ ꯄꯥꯠꯅꯔꯁꯤꯡꯒꯤ ꯁꯦꯂꯥꯔꯤ ꯁꯦꯛꯁꯟ 35(e)ꯒꯤ ꯉꯝꯈꯩ ꯐꯥꯎꯕ ꯀꯛꯊꯣꯛꯂꯤ: "
        f"ꯕꯨꯛ ꯄ꯭ꯔꯐꯤꯠꯀꯤ ꯑꯍꯟꯕ {_inr(R['slab'])}ꯗ {_inr(R['floor'])} ꯅꯠꯇ꯭ꯔꯒ {R['pct1']}%, ꯀꯅꯥꯒꯤ ꯍꯦꯟꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯂꯦꯝꯂꯤꯕꯒꯤ {R['pct2']}%. "
        f"ꯐꯔꯝꯅ ꯂꯦꯝꯂꯤꯕ ꯁꯦꯜꯗ {_FIRM_R} (ꯑꯃꯁꯨꯡ ꯁꯦꯁ) ꯄꯤꯔꯤ; ꯄꯥꯠꯅꯔꯁꯤꯡꯅ ꯁꯦꯂꯥꯔꯤ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠꯇ ꯃꯈꯣꯏꯒꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯄꯤꯔꯤ (ꯁꯦꯛꯁꯟ 26(2)(g)); ꯄ꯭ꯔꯐꯤꯠꯀꯤ ꯃꯈꯣꯏꯒꯤ ꯁꯔꯨꯛ ꯑꯗꯨ ꯇꯦꯛꯁ ꯂꯩꯇꯦ (Schedule III, ꯑꯃ 2)."
        "",
        f"ꯀꯝꯄꯅꯤ: ꯀꯝꯄꯅꯤꯅ ꯗꯥꯏꯔꯦꯛꯇꯔꯁꯤꯡꯒꯤ ꯁꯦꯂꯥꯔꯤ ꯀꯛꯊꯣꯛꯂꯤ ꯑꯃꯁꯨꯡ ꯂꯦꯝꯂꯤꯕꯗ ꯁꯦꯛꯁꯟ 200ꯒꯤ ꯃꯈꯗ {_C2_R} (ꯁꯦꯁ ꯑꯃꯁꯨꯡ ꯁꯔꯆꯥꯔꯖ ꯌꯥꯎꯅ {_C2_ALL}) ꯄꯤꯔꯤ, ꯅꯠꯇ꯭ꯔꯒ ꯃꯌꯥꯝꯒꯤ ꯔꯦꯠ, ꯃꯗꯨ ꯍꯟꯊꯕꯗꯤ꯫ ꯃꯒꯤ ꯇꯦꯛꯁꯒꯤ ꯃꯇꯨꯡꯗ ꯂꯦꯝꯂꯤꯕ ꯁꯦꯜ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯑꯣꯏꯅ ꯌꯦꯟꯈꯠꯂꯤ ꯅꯠꯇ꯭ꯔꯒ ꯀꯝꯄꯅꯤꯗ ꯂꯩꯔꯤ꯫ ꯗꯥꯏꯔꯦꯛꯇꯔꯁꯤꯡꯅ ꯁꯦꯂꯥꯔꯤ (ꯁ꯭ꯇꯦꯟꯗꯔꯗ ꯗꯤꯗꯦꯛꯁꯟꯒꯤ ꯃꯇꯨꯡꯗ) ꯑꯃꯁꯨꯡ ꯗꯤꯚꯤꯗꯦꯟꯗꯇ ꯃꯈꯣꯏꯒꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯄꯤꯔꯤ꯫ ꯅꯍꯥꯛꯅ ꯁꯦꯂꯥꯔꯤ ꯍꯥꯞꯆꯤꯟꯗ꯭ꯔꯕꯗꯤ, ꯁꯦꯂꯥꯔꯤ ꯂꯩꯇꯕꯗꯒꯤ ꯄ꯭ꯔꯐꯤꯠ ꯄꯨꯝꯅꯃꯛ ꯐꯥꯎꯕ, 1%ꯒꯤ ꯈꯣꯡꯊꯝ ꯈꯨꯗꯤꯡꯃꯛꯇ ꯌꯦꯟꯈꯠꯄ ꯄꯨꯝꯅꯃꯛ ꯌꯦꯡꯁꯤꯜꯂꯤ꯫"
        ""
        ""
        "",
        "ꯆꯡꯗꯝꯅꯕ: ꯑꯄꯨꯟꯕ ꯁꯦꯜ ꯑꯗꯨ ꯕꯤꯖꯤꯅꯦꯁꯇ ꯀꯛꯄ ꯇꯦꯛꯁ ꯑꯃꯁꯨꯡ ꯃꯗꯨꯒꯤ ꯃꯔꯝꯅ ꯃꯄꯨꯁꯤꯡꯗ ꯀꯛꯄ ꯍꯦꯟꯕ ꯇꯦꯛꯁ ꯑꯣꯏꯔꯦ꯫ ꯀꯝꯄꯅꯤꯗ ꯊꯝꯕ ꯁꯦꯜ ꯑꯃꯨꯛ ꯑꯃ ꯈꯛ ꯇꯦꯛꯁ ꯀꯛꯂꯦ, "
        "ꯃꯔꯝ ꯑꯗꯨꯅ ꯇꯣꯉꯥꯟꯅ ꯎꯠꯂꯤ: ꯌꯦꯟꯈꯠꯄ ꯃꯇꯝꯗ ꯍꯦꯟꯅ ꯇꯦꯛꯁ ꯀꯛꯀꯅꯤ꯫"]),
          ("ꯑꯇꯣꯞꯄ ꯈꯡꯅꯕ", [
        "ꯃꯁꯤ ꯏꯟꯀꯝ ꯇꯦꯛꯁꯒꯤ ꯆꯡꯗꯝꯅꯕ ꯈꯛ ꯑꯣꯏꯔꯦ꯫ ꯔꯦꯒꯤꯁꯇ꯭ꯔꯦꯁꯟ, ꯀꯝꯄꯅꯤ ꯅꯠꯇ꯭ꯔꯒ LLPꯒꯤ ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯐꯥꯏꯂꯤꯡ ꯑꯃꯁꯨꯡ ꯑꯣꯗꯤꯠ, ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯐꯤ, GST ꯑꯃꯁꯨꯡ LLP ꯅꯠꯇ꯭ꯔꯒ ꯀꯝꯄꯅꯤꯅ ꯄꯤꯕ ꯂꯤꯃꯤꯇꯦꯗ ꯂꯥꯌꯕꯤꯂꯤꯇꯤ ꯃꯁꯤꯗ ꯌꯥꯎꯗꯦ, ꯑꯃꯁꯨꯡ ꯃꯗꯨꯁꯤꯡ ꯇꯦꯛꯁꯒꯤ ꯈꯦꯟꯅꯕꯗꯒꯤ ꯍꯦꯟꯅ ꯃꯔꯨꯑꯣꯏ꯫"
        "",
        f"ꯀꯝꯄꯅꯤ ꯃꯇꯝ ꯄꯨꯝꯅꯃꯛꯇ ꯇꯦꯛꯁ ꯍꯟꯊꯕ ꯅꯠꯇꯦ: {_C2_ALL}ꯒꯤ ꯔꯦꯠ ꯑꯗꯨ ꯀꯝꯄꯅꯤꯗ ꯊꯝꯕ ꯁꯦꯜꯗ ꯈꯛ ꯑꯣꯏꯔꯦ꯫ ꯗꯤꯚꯤꯗꯦꯟꯗ ꯑꯣꯏꯅ ꯌꯦꯟꯈꯠꯄ ꯃꯇꯝꯗ ꯁꯦꯌꯔꯍꯣꯜꯗꯔꯅ ꯃꯗꯨꯒꯤ ꯃꯊꯛꯇ ꯑꯃꯨꯛ ꯍꯟꯅ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯇꯦꯛꯁ ꯄꯤꯔꯤ (ꯁꯦꯛꯁꯟ 92(2)(a))."
        "",
        "ꯁꯦꯌꯔꯍꯣꯜꯗꯔ ꯗꯥꯏꯔꯦꯛꯇꯔꯒꯤ ꯁꯦꯂꯥꯔꯤ ꯊꯕꯛꯀꯤ ꯃꯥꯄꯥꯟꯅ ꯆꯨꯝꯒꯗꯕꯅꯤ꯫ ꯏꯃꯨꯡ ꯃꯅꯨꯡ ꯑꯣꯏꯕ ꯃꯤ ꯑꯃꯗ ꯄꯤꯕ ꯁꯦꯜ ꯑꯗꯨ ꯑꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔꯅ ꯍꯦꯟꯕ ꯍꯥꯏꯅ ꯈꯟꯂꯕꯗꯤ "
        "ꯃꯗꯨ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯗꯦ (ꯁꯦꯛꯁꯟ 36(2), ꯑꯔꯤꯕ 40A(2)).",
        "ꯁꯦꯛꯁꯟ 200ꯒꯤ ꯑꯣꯞꯁꯟ ꯑꯃꯨꯛ ꯑꯃ ꯂꯧꯈꯔꯕ ꯃꯇꯨꯡꯗ ꯍꯜꯂꯛꯄ ꯌꯥꯗꯦ, ꯑꯗꯨꯒ ꯀꯝꯄꯅꯤꯅ ꯃꯁꯤꯒꯤꯗꯃꯛ ꯁ꯭ꯄꯦꯁꯜ ꯗꯤꯗꯦꯛꯁꯟ ꯀꯌꯥ ꯊꯗꯣꯛꯂꯤ꯫ ꯐꯔꯝ ꯑꯃꯁꯨꯡ ꯀꯝꯄꯅꯤꯒꯤ ꯔꯦꯠꯁꯤꯡ Finance Act, 2026ꯗꯒꯤꯅꯤ꯫"
        "",
        "LLPꯗ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯐꯔꯝꯒꯨꯝꯅ ꯀꯛꯂꯤ꯫ ꯕꯤꯖꯤꯅꯦꯁꯒꯤ ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯁ꯭ꯀꯤꯝ LLPꯒꯤꯗꯃꯛ ꯅꯠꯇꯦ; ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ ꯑꯁꯤꯅ ꯃꯗꯨ ꯃꯄꯨ ꯑꯃ ꯈꯛꯀꯤꯗꯃꯛ ꯎꯠꯂꯤ꯫"
        "",
        "ꯇꯦꯛꯁ ꯈꯛꯀꯤꯗꯃꯛ ꯃꯋꯣꯡ ꯍꯣꯡꯒꯅꯨ: ꯍꯣꯡꯕꯒꯤ ꯃꯁꯥꯒꯤ ꯈꯔꯆ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯁꯒꯤ ꯃꯍꯩ ꯂꯩ꯫ ꯃꯁꯤ ꯑꯍꯟꯕ ꯌꯦꯡꯕ ꯑꯣꯏꯅ ꯂꯧꯕꯤꯌꯨ ꯑꯗꯨꯒ ꯃꯁꯤꯡꯁꯤꯡ ꯆꯥꯔꯇꯔꯗ ꯑꯀꯥꯎꯟꯇꯦꯟꯠ ꯑꯃꯗ ꯄꯨꯔꯛꯂꯨ꯫"
        ""])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Manipuri)
    "Sole proprietor": "ꯃꯄꯨ ꯑꯃ (sole proprietor)", "Sole proprietor (presumptive)": "ꯃꯄꯨ ꯑꯃ (ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ)",
    "Firm or LLP": "ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ LLP", "Private company": "ꯄ꯭ꯔꯥꯏꯚꯦꯠ ꯀꯝꯄꯅꯤ",
    "sole proprietor": "ꯃꯄꯨ ꯑꯃ", "sole proprietor (presumptive)": "ꯃꯄꯨ ꯑꯃ (ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ)",
    "firm or LLP": "ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ LLP", "firm or llp": "ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ LLP", "private company": "ꯄ꯭ꯔꯥꯏꯚꯦꯠ ꯀꯝꯄꯅꯤ",
    "Receipts": "ꯐꯡꯕ ꯁꯦꯜ",
    " with surcharge and marginal relief": " ꯁꯔꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ ꯃꯥꯔꯖꯤꯅꯜ ꯔꯤꯂꯤꯞ ꯌꯥꯎꯅ",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "ꯕꯤꯖꯤꯅꯦꯁ", "Profit a year, before paying the owners": "ꯆꯍꯤ ꯑꯃꯒꯤ ꯄ꯭ꯔꯐꯤꯠ, ꯃꯄꯨꯁꯤꯡꯗ ꯄꯤꯗꯔꯤꯉꯩꯗ",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "ꯐꯡꯕ ꯁꯦꯜꯗꯒꯤ ꯕꯤꯖꯤꯅꯦꯁꯒꯤ ꯈꯔꯆ ꯀꯛꯊꯣꯛꯄ, ꯃꯄꯨꯁꯤꯡꯗ ꯁꯦꯂꯥꯔꯤ, ꯄꯥꯠꯅꯔꯁꯤꯡꯒꯤ ꯄꯦ ꯅꯠꯇ꯭ꯔꯒ ꯏꯟꯇꯔꯦꯁꯠ ꯄꯤꯗꯔꯤꯉꯩꯗ",
    "How many owners": "ꯃꯄꯨ ꯀꯌꯥ",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "ꯐꯔꯝꯒꯤ ꯊꯕꯛ ꯇꯧꯕ ꯄꯥꯠꯅꯔ, ꯅꯠꯇ꯭ꯔꯒ ꯀꯝꯄꯅꯤꯒꯤ ꯁꯦꯌꯔ ꯂꯩꯕ ꯗꯥꯏꯔꯦꯛꯇꯔ꯫ ꯃꯄꯨ ꯑꯃ ꯑꯣꯏꯕ ꯕꯤꯖꯤꯅꯦꯁꯇ ꯃꯇꯝ ꯄꯨꯝꯅꯃꯛꯇ ꯃꯄꯨ ꯑꯃ ꯈꯛ ꯂꯩ꯫",
    "Each owner’s own position": "ꯃꯄꯨ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯃꯁꯥꯒꯤ ꯐꯤꯋꯝ", "Each owner’s other income": "ꯃꯄꯨ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "ꯏꯟꯇꯔꯦꯁꯠ, 30% ꯗꯤꯗꯦꯛꯁꯟꯒꯤ ꯃꯇꯨꯡꯗꯒꯤ ꯚꯥꯔꯥ ꯑꯃꯁꯨꯡ ꯑꯇꯣꯞꯄ꯫ ꯃꯄꯨ ꯈꯨꯗꯤꯡꯃꯛꯀꯤꯗꯃꯛ ꯃꯅꯅ ꯂꯧꯔꯤ",
    "Each owner’s deductions, old regime only": "ꯃꯄꯨ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯗꯤꯗꯦꯛꯁꯟꯁꯤꯡ, ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝꯗ ꯈꯛ",
    "Presumptive tax for the sole proprietor": "ꯃꯄꯨ ꯑꯃꯒꯤꯗꯃꯛ ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "ꯄꯝꯂꯕꯗꯤ ꯈꯛ: ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯁ꯭ꯀꯤꯝ ꯌꯦꯡꯅꯕ (ꯑꯔꯤꯕ 44AD ꯑꯃꯁꯨꯡ 44ADA)",
    "What the business does": "ꯕꯤꯖꯤꯅꯦꯁꯅ ꯀꯔꯤ ꯇꯧꯔꯤꯕꯒꯦ",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "ꯄ꯭ꯔꯣꯐꯦꯁꯟ: ꯂꯤꯁꯠ ꯂꯩꯕ ꯄ꯭ꯔꯣꯐꯦꯁꯟꯁꯤꯡ, ꯗꯣꯛꯇꯔ, ꯂꯋꯌꯔ, ꯏꯟꯖꯤꯅꯤꯌꯔ, ꯑꯥꯔꯀꯤꯇꯦꯛꯠ, ꯑꯀꯥꯎꯟꯇꯦꯟꯠ ꯑꯃꯁꯨꯡ ꯇꯦꯛꯅꯤꯀꯜ ꯀꯟꯁꯜꯇꯦꯟꯠꯒꯨꯝꯕꯁꯤꯡ",
    "Turnover or gross receipts": "ꯇꯔꯅꯣꯚꯔ ꯅꯠꯇ꯭ꯔꯒ ꯑꯄꯨꯟꯕ ꯐꯡꯕ ꯁꯦꯜ", "Of which received in cash": "ꯃꯗꯨꯗꯒꯤ ꯀ꯭ꯌꯥꯁꯇ ꯐꯡꯕ",
    "The firm or LLP": "ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ LLP", "Optional: partners’ pay and interest": "ꯄꯝꯂꯕꯗꯤ ꯈꯛ: ꯄꯥꯠꯅꯔꯁꯤꯡꯒꯤ ꯄꯦ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ",
    "Pay to working partners, all of them": "ꯊꯕꯛ ꯇꯧꯕ ꯄꯥꯠꯅꯔ ꯄꯨꯝꯅꯃꯛꯀꯤ ꯄꯦ",
    "Leave blank to use the most the firm can deduct": "ꯐꯔꯝꯅ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯦꯟꯅ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯕ ꯑꯗꯨ ꯁꯤꯖꯤꯟꯅꯅꯕ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ",
    "Partners’ capital, all of them": "ꯄꯥꯠꯅꯔ ꯄꯨꯝꯅꯃꯛꯀꯤ ꯀ꯭ꯌꯥꯄꯤꯇꯜ", "For interest on capital": "ꯀ꯭ꯌꯥꯄꯤꯇꯜꯒꯤ ꯏꯟꯇꯔꯦꯁꯠꯀꯤꯗꯃꯛ",
    "Interest on capital, % a year": "ꯀ꯭ꯌꯥꯄꯤꯇꯜꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ, ꯆꯍꯤ ꯑꯃꯗ %",
    "The company": "ꯀꯝꯄꯅꯤ", "Optional: salary, dividend or keep it in": "ꯄꯝꯂꯕꯗꯤ ꯈꯛ: ꯁꯦꯂꯥꯔꯤ, ꯗꯤꯚꯤꯗꯦꯟꯗ ꯅꯠꯇ꯭ꯔꯒ ꯀꯝꯄꯅꯤꯗ ꯊꯝꯕ",
    "Salary to directors, all of them, a year": "ꯆꯍꯤ ꯑꯃꯗ ꯗꯥꯏꯔꯦꯛꯇꯔ ꯄꯨꯝꯅꯃꯛꯀꯤ ꯁꯦꯂꯥꯔꯤ",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "ꯁꯦꯂꯥꯔꯤ ꯑꯃꯁꯨꯡ ꯗꯤꯚꯤꯗꯦꯟꯗꯀꯤ ꯌꯦꯟꯈꯠꯄ ꯈꯨꯗꯤꯡꯃꯛ ꯌꯦꯡꯁꯤꯟꯗꯨꯅ ꯇꯦꯛꯁ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯑꯗꯨ ꯁꯤꯖꯤꯟꯅꯅꯕ ꯑꯍꯥꯡꯕ ꯊꯝꯕꯤꯌꯨ",
    "Profit left after the company’s tax": "ꯀꯝꯄꯅꯤꯒꯤ ꯇꯦꯛꯁꯒꯤ ꯃꯇꯨꯡꯗ ꯂꯦꯝꯂꯤꯕ ꯄ꯭ꯔꯐꯤꯠ",
    "Paid out as dividend": "ꯗꯤꯚꯤꯗꯦꯟꯗ ꯑꯣꯏꯅ ꯌꯦꯟꯈꯠꯄ", "Kept in the company": "ꯀꯝꯄꯅꯤꯗ ꯊꯝꯕ",
    "Partner salary and interest a firm can deduct": "ꯐꯔꯝꯅ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯕ ꯄꯥꯠꯅꯔ ꯁꯦꯂꯥꯔꯤ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠ",
    "Presumptive tax calculator": "ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ", "Dividend tax calculator": "ꯗꯤꯚꯤꯗꯦꯟꯗ ꯇꯦꯛꯁ ꯀ꯭ꯌꯥꯜꯀꯨꯂꯦꯇꯔ",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "ꯃꯄꯨꯁꯤꯡꯗ ꯄꯤꯗꯔꯤꯉꯩꯗ ꯆꯍꯤ ꯑꯃꯒꯤ ꯕꯤꯖꯤꯅꯦꯁ ꯄ꯭ꯔꯐꯤꯠ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫ ꯃꯁꯤꯅ ꯄ꯭ꯔꯐꯤꯠꯀꯤ ꯇꯦꯛꯁ ꯆꯡꯗꯝꯅꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯄ꯭ꯔꯐꯤꯠ ꯂꯩꯕ ꯃꯁꯤꯡ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Sole proprietor": "ꯃꯄꯨ ꯑꯃ", "Firm or LLP": "ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ LLP", "Private company": "ꯄ꯭ꯔꯥꯏꯚꯦꯠ ꯀꯝꯄꯅꯤ",
    "Business income": "ꯕꯤꯖꯤꯅꯦꯁ ꯏꯟꯀꯝ", "Money with you": "ꯅꯍꯥꯛꯀꯤ ꯈꯨꯠꯇ ꯂꯩꯕ ꯁꯦꯜ",
    "Firm’s tax": "ꯐꯔꯝꯒꯤ ꯇꯦꯛꯁ", "Partners’ tax": "ꯄꯥꯠꯅꯔꯁꯤꯡꯒꯤ ꯇꯦꯛꯁ", "Money with partners": "ꯄꯥꯠꯅꯔꯁꯤꯡꯒꯤ ꯈꯨꯠꯇ ꯂꯩꯕ ꯁꯦꯜ",
    "Company’s tax": "ꯀꯝꯄꯅꯤꯒꯤ ꯇꯦꯛꯁ", "Directors’ tax": "ꯗꯥꯏꯔꯦꯛꯇꯔꯁꯤꯡꯒꯤ ꯇꯦꯛꯁ", "Money with directors": "ꯗꯥꯏꯔꯦꯛꯇꯔꯁꯤꯡꯒꯤ ꯈꯨꯠꯇ ꯂꯩꯕ ꯁꯦꯜ",
    "Profit": "ꯄ꯭ꯔꯐꯤꯠ", "Owners": "ꯃꯄꯨꯁꯤꯡ",
    "Sole proprietor, on actual profit": "ꯃꯄꯨ ꯑꯃ, ꯇꯁꯦꯡꯕ ꯄ꯭ꯔꯐꯤꯠꯇ", "Sole proprietor, presumptive": "ꯃꯄꯨ ꯑꯃ, ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ",
    "Firm or LLP, firm and partners together": "ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ LLP, ꯐꯔꯝ ꯑꯃꯁꯨꯡ ꯄꯥꯠꯅꯔꯁꯤꯡ ꯄꯨꯟꯅ",
    "Private company, company and directors together": "ꯄ꯭ꯔꯥꯏꯚꯦꯠ ꯀꯝꯄꯅꯤ, ꯀꯝꯄꯅꯤ ꯑꯃꯁꯨꯡ ꯗꯥꯏꯔꯦꯛꯇꯔꯁꯤꯡ ꯄꯨꯟꯅ",
    "Kept in the company, taxed once": "ꯀꯝꯄꯅꯤꯗ ꯊꯝꯕ, ꯑꯃꯨꯛ ꯑꯃ ꯇꯦꯛꯁ ꯀꯛꯄ",
    "Your turnover is less than your profit. Check the two figures.": "ꯅꯍꯥꯛꯀꯤ ꯇꯔꯅꯣꯚꯔ ꯅꯍꯥꯛꯀꯤ ꯄ꯭ꯔꯐꯤꯠꯗꯒꯤ ꯍꯟꯊꯔꯤ꯫ ꯃꯁꯤꯡ ꯑꯅꯤ ꯑꯁꯤ ꯌꯦꯡꯁꯤꯟꯕꯤꯌꯨ꯫",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>ꯃꯄꯨ ꯑꯃ ꯈꯛ ꯂꯩꯕ ꯐꯔꯝ ꯂꯩꯇꯦ꯫</b> ꯄꯥꯠꯅꯔꯁꯤꯞꯇ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕꯗꯤ ꯄꯥꯠꯅꯔ ꯑꯅꯤ ꯃꯊꯧ ꯇꯥꯏ꯫ ꯃꯁꯤ ꯌꯦꯡꯅꯕ ꯃꯄꯨ 2 ꯅꯠꯇ꯭ꯔꯒ ꯍꯦꯟꯅ ꯍꯥꯞꯆꯤꯟꯕꯤꯌꯨ꯫",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯈꯛ ꯂꯧꯔꯤ꯫ ꯔꯦꯒꯤꯁꯇ꯭ꯔꯦꯁꯟ, ꯆꯍꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯐꯥꯏꯂꯤꯡ, ꯑꯣꯗꯤꯠ, ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯐꯤ, GST ꯑꯃꯁꯨꯡ ꯂꯥꯌꯕꯤꯂꯤꯇꯤ ꯂꯧꯍꯟꯗꯦ, ꯑꯗꯨꯒ ꯃꯌꯥꯝꯅ ꯃꯗꯨꯁꯤꯡꯅ ꯈꯟꯕ ꯑꯗꯨ ꯂꯦꯞꯄꯤ꯫",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "ꯄꯥꯎꯖꯦꯜ ꯈꯛ ꯑꯣꯏꯔꯦ, ꯄꯥꯎꯇꯛ ꯅꯠꯇꯦ; ꯃꯁꯤ ꯏꯟꯀꯝ ꯇꯦꯛꯁ ꯗꯤꯄꯥꯔꯠꯃꯦꯟꯠ ꯅꯠꯇꯦ꯫ ꯔꯦꯠꯁꯤꯡ: Finance Act, 2026 ꯑꯃꯁꯨꯡ Income-tax Act, 2025ꯒꯤ ꯁꯦꯛꯁꯟ 200.",
    "Sole proprietor: business income": "ꯃꯄꯨ ꯑꯃ: ꯕꯤꯖꯤꯅꯦꯁ ꯏꯟꯀꯝ", "The whole profit, taxed to one owner": "ꯄ꯭ꯔꯐꯤꯠ ꯄꯨꯝꯅꯃꯛ, ꯃꯄꯨ ꯑꯃꯗ ꯇꯦꯛꯁ ꯀꯛꯄ",
    "Sole proprietor: tax": "ꯃꯄꯨ ꯑꯃ: ꯇꯦꯛꯁ",
    "Sole proprietor, presumptive: profit taken": "ꯃꯄꯨ ꯑꯃ, ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ: ꯂꯧꯕ ꯄ꯭ꯔꯐꯤꯠ",
    "6% of receipts by bank or UPI, 8% of cash": "ꯕ꯭ꯌꯥꯟꯛ ꯅꯠꯇ꯭ꯔꯒ UPIꯗꯒꯤ ꯐꯡꯕꯒꯤ 6%, ꯀ꯭ꯌꯥꯁꯀꯤ 8%",
    "50% of gross receipts": "ꯑꯄꯨꯟꯕ ꯐꯡꯕ ꯁꯦꯜꯒꯤ 50%", "Sole proprietor, presumptive: tax": "ꯃꯄꯨ ꯑꯃ, ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ: ꯇꯦꯛꯁ",
    "Firm: interest on capital": "ꯐꯔꯝ: ꯀ꯭ꯌꯥꯄꯤꯇꯜꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ", "Firm: book profit": "ꯐꯔꯝ: ꯕꯨꯛ ꯄ꯭ꯔꯐꯤꯠ", "Profit less interest": "ꯄ꯭ꯔꯐꯤꯠꯗꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯀꯛꯊꯣꯛꯄ",
    "Firm: limit on partners’ pay": "ꯐꯔꯝ: ꯄꯥꯠꯅꯔꯁꯤꯡꯒꯤ ꯄꯦꯒꯤ ꯉꯝꯈꯩ", "Firm: partners’ pay deducted": "ꯐꯔꯝ: ꯀꯛꯊꯣꯛꯄ ꯄꯥꯠꯅꯔꯁꯤꯡꯒꯤ ꯄꯦ",
    "The most it can deduct, up to the book profit": "ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯦꯟꯅ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯕ, ꯕꯨꯛ ꯄ꯭ꯔꯐꯤꯠ ꯐꯥꯎꯕ",
    "What you entered, up to the limit": "ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕ, ꯉꯝꯈꯩ ꯐꯥꯎꯕ", "Firm: taxable profit": "ꯐꯔꯝ: ꯇꯦꯛꯁ ꯂꯩꯕ ꯄ꯭ꯔꯐꯤꯠ",
    "Book profit less partners’ pay": "ꯕꯨꯛ ꯄ꯭ꯔꯐꯤꯠꯗꯒꯤ ꯄꯥꯠꯅꯔꯁꯤꯡꯒꯤ ꯄꯦ ꯀꯛꯊꯣꯛꯄ", "Firm: tax": "ꯐꯔꯝ: ꯇꯦꯛꯁ",
    "Partners: tax on pay and interest": "ꯄꯥꯠꯅꯔꯁꯤꯡ: ꯄꯦ ꯑꯃꯁꯨꯡ ꯏꯟꯇꯔꯦꯁꯠꯀꯤ ꯇꯦꯛꯁ", "Partners: share of profit": "ꯄꯥꯠꯅꯔꯁꯤꯡ: ꯄ꯭ꯔꯐꯤꯠꯀꯤ ꯁꯔꯨꯛ",
    "Tax-free in their hands": "ꯃꯈꯣꯏꯒꯤ ꯈꯨꯠꯇ ꯇꯦꯛꯁ ꯂꯩꯇꯦ",
    "Company: directors’ salary": "ꯀꯝꯄꯅꯤ: ꯗꯥꯏꯔꯦꯛꯇꯔꯁꯤꯡꯒꯤ ꯁꯦꯂꯥꯔꯤ", "The split with the least tax, of every 1% step": "1%ꯒꯤ ꯈꯣꯡꯊꯝ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ ꯃꯅꯨꯡꯗ ꯇꯦꯛꯁ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕ ꯌꯦꯟꯈꯠꯄ",
    "What you entered": "ꯅꯍꯥꯛꯅ ꯍꯥꯞꯆꯤꯟꯕ", "Company: taxable profit": "ꯀꯝꯄꯅꯤ: ꯇꯦꯛꯁ ꯂꯩꯕ ꯄ꯭ꯔꯐꯤꯠ", "Profit less salary": "ꯄ꯭ꯔꯐꯤꯠꯗꯒꯤ ꯁꯦꯂꯥꯔꯤ ꯀꯛꯊꯣꯛꯄ",
    "Company: tax": "ꯀꯝꯄꯅꯤ: ꯇꯦꯛꯁ", "Normal rate with cess": "ꯃꯌꯥꯝꯒꯤ ꯔꯦꯠ, ꯁꯦꯁ ꯌꯥꯎꯅ",
    "Company: tax at the normal rate, for comparison": "ꯀꯝꯄꯅꯤ: ꯃꯌꯥꯝꯒꯤ ꯔꯦꯠꯇ ꯇꯦꯛꯁ, ꯆꯡꯗꯝꯅꯅꯕ",
    "Company: profit kept after its tax": "ꯀꯝꯄꯅꯤ: ꯇꯦꯛꯁꯒꯤ ꯃꯇꯨꯡꯗ ꯊꯝꯕ ꯄ꯭ꯔꯐꯤꯠ", "Not paid out this year": "ꯆꯍꯤ ꯑꯁꯤꯗ ꯌꯦꯟꯈꯠꯇꯦ",
    "Company: dividend paid out": "ꯀꯝꯄꯅꯤ: ꯌꯦꯟꯈꯠꯄ ꯗꯤꯚꯤꯗꯦꯟꯗ", "All the profit left after its tax": "ꯃꯒꯤ ꯇꯦꯛꯁꯒꯤ ꯃꯇꯨꯡꯗ ꯂꯦꯝꯂꯤꯕ ꯄ꯭ꯔꯐꯤꯠ ꯄꯨꯝꯅꯃꯛ",
    "Directors: tax on salary and dividend": "ꯗꯥꯏꯔꯦꯛꯇꯔꯁꯤꯡ: ꯁꯦꯂꯥꯔꯤ ꯑꯃꯁꯨꯡ ꯗꯤꯚꯤꯗꯦꯟꯗꯀꯤ ꯇꯦꯛꯁ",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 ꯃꯥꯔꯆ $1ꯗ ꯆꯍꯤ"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "ꯄꯨꯝꯅꯃꯛ, ꯇꯦꯛꯁ ꯆꯍꯤ $1ꯒꯤꯗꯃꯛ"),
    (r"^The firm can deduct up to (\d+)% simple$", "ꯐꯔꯝꯅ $1% ꯐꯥꯎꯕ ꯁꯤꯝꯄꯜ ꯏꯟꯇꯔꯦꯁꯠ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯏ"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "$1 ꯑꯣꯏꯅ ꯇꯦꯛꯁ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯅ ꯄꯤꯔꯤ: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 ꯑꯣꯏꯅ ꯇꯦꯛꯁ: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3ꯒꯤ ꯄ꯭ꯔꯐꯤꯠꯇ, $2ꯗꯒꯤ ꯆꯍꯤ ꯑꯃꯗ $1 ꯍꯟꯊꯔꯤ꯫"),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯁ꯭ꯀꯤꯝ ꯐꯡꯗꯦ꯫</b> $2ꯒꯤ $1 ꯁ꯭ꯀꯤꯝꯒꯤ $3ꯒꯤ ꯉꯝꯈꯩꯗꯒꯤ ꯍꯦꯟꯅꯦ꯫"),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>ꯃꯁꯤꯗ ꯄ꯭ꯔꯦꯁꯝꯄꯇꯤꯚ ꯇꯦꯛꯁꯅ ꯀꯥꯅꯕ ꯂꯩꯇꯦ꯫</b> ꯁ꯭ꯀꯤꯝꯅ ꯅꯍꯥꯛꯀꯤ ꯄ꯭ꯔꯐꯤꯠ ꯈ꯭ꯋꯥꯏꯗꯒꯤ ꯍꯟꯊꯕꯗꯤ $1 ꯑꯣꯏꯅ ꯂꯧꯔꯤ, ꯃꯗꯨ ꯅꯍꯥꯛꯀꯤ $2ꯗꯒꯤ ꯍꯦꯟꯅꯦ꯫ ꯃꯗꯨꯗꯒꯤ ꯍꯟꯊꯅ ꯎꯠꯅꯕ ꯍꯤꯁꯥꯕ-ꯀꯤꯇꯥꯕꯀꯤ ꯂꯥꯏꯔꯤꯛ (books of account) ꯃꯊꯧ ꯇꯥꯏ, ꯑꯗꯨꯒ ꯑꯣꯗꯤꯠꯁꯨ ꯃꯊꯧ ꯇꯥꯕ ꯌꯥꯏ꯫"
     ""),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>ꯀꯝꯄꯅꯤꯅ $1 ꯃꯁꯥꯗ ꯊꯝꯂꯤ꯫</b> ꯍꯧꯖꯤꯛ ꯐꯥꯎꯕ ꯃꯒꯤ ꯇꯦꯛꯁ $2 ꯑꯣꯏꯔꯦ, ꯑꯗꯨꯕꯨ ꯁꯦꯜ ꯑꯗꯨ ꯑꯃꯨꯛ ꯑꯃ ꯈꯛ ꯇꯦꯛꯁ ꯀꯛꯂꯦ: ꯗꯤꯚꯤꯗꯦꯟꯗ ꯑꯣꯏꯅ ꯌꯦꯟꯈꯠꯄ ꯃꯇꯝꯗ ꯁꯦꯌꯔꯍꯣꯜꯗꯔꯁꯤꯡꯅ ꯃꯗꯨꯒꯤ ꯇꯦꯛꯁ ꯃꯈꯣꯏꯒꯤ ꯁ꯭ꯂꯥꯕ ꯔꯦꯠꯇ ꯄꯤꯒꯅꯤ꯫ ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯁꯤꯗ ꯀꯝꯄꯅꯤꯕꯨ ꯆꯥꯠꯁꯤꯟꯕ ꯊꯝꯗꯦ꯫"
     ""),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>ꯗꯥꯏꯔꯦꯛꯇꯔꯁꯤꯡꯒꯤ ꯁꯦꯂꯥꯔꯤ ꯆꯨꯝꯒꯗꯕꯅꯤ꯫</b> ꯃꯤ ꯈꯨꯗꯤꯡꯃꯛꯀꯤ $1 ꯀꯛꯊꯣꯛꯄ ꯌꯥꯕ ꯑꯣꯏꯅ ꯂꯧꯔꯤ; ꯑꯁꯦꯁꯤꯡ ꯑꯣꯐꯤꯁꯔꯅ ꯏꯃꯨꯡ ꯃꯅꯨꯡ ꯑꯣꯏꯕ ꯃꯤ ꯑꯃꯗ ꯄꯤꯕ ꯄꯦ ꯑꯗꯨ ꯊꯕꯛꯀꯤ ꯃꯥꯄꯥꯟꯅ ꯍꯦꯟꯅꯦ ꯍꯥꯏꯅ ꯈꯟꯂꯕꯗꯤ, ꯍꯦꯟꯕ ꯁꯔꯨꯛ ꯑꯗꯨ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯗꯦ (ꯁꯦꯛꯁꯟ 36(2))."
     ""),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "ꯃꯄꯨ ꯑꯃ ꯑꯣꯏꯕ ꯕꯤꯖꯤꯅꯦꯁ ꯃꯤ ꯑꯃꯒꯤꯅꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯃꯒꯤ ꯃꯁꯤꯡ ꯑꯗꯨ ꯄ꯭ꯔꯐꯤꯠ ꯄꯨꯝꯅꯃꯛꯀꯤ ꯃꯤ ꯑꯃꯒꯤ ꯇꯦꯛꯁꯅꯤ꯫ ꯐꯔꯝ ꯅꯠꯇ꯭ꯔꯒ ꯀꯝꯄꯅꯤꯗꯒꯤ ꯈꯦꯟꯅꯕ ꯑꯗꯨꯒꯤ ꯁꯔꯨꯛ ꯑꯃ "
     "ꯄ꯭ꯔꯐꯤꯠ ꯑꯗꯨ ꯃꯄꯨ $1ꯒꯤ ꯃꯔꯛꯇ ꯌꯦꯟꯈꯠꯄꯅꯤ꯫"),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "ꯀ꯭ꯌꯥꯄꯤꯇꯜꯒꯤ $1ꯒꯤ ꯏꯟꯇꯔꯦꯁꯠ ꯄ꯭ꯔꯐꯤꯠꯗꯒꯤ ꯍꯦꯟꯅꯦ; $2 ꯈꯛ ꯄꯤꯈꯔꯦ ꯍꯥꯏꯅ ꯂꯧꯔꯤ꯫"),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "ꯆꯍꯤ ꯑꯃꯗ $1%ꯗꯒꯤ ꯍꯦꯟꯕ ꯏꯟꯇꯔꯦꯁꯠ ꯐꯔꯝꯅ ꯀꯛꯊꯣꯛꯄ ꯌꯥꯗꯦ, ꯃꯔꯝ ꯑꯗꯨꯅ $2% ꯂꯧꯔꯤ꯫"),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "ꯄꯥꯠꯅꯔꯁꯤꯡꯒꯤ $1ꯒꯤ ꯄꯦ $2ꯒꯤ ꯉꯝꯈꯩꯗꯒꯤ ꯍꯦꯟꯅꯦ: ꯐꯔꯝꯅ $3 ꯀꯛꯊꯣꯛꯂꯤ, ꯑꯗꯨꯒ ꯂꯦꯝꯂꯤꯕ ꯑꯗꯨ ꯐꯔꯝꯗ ꯇꯦꯛꯁ ꯀꯛꯂꯤ꯫"),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "ꯄꯥꯠꯅꯔꯁꯤꯡꯒꯤ ꯄꯦꯒꯤ ꯃꯇꯨꯡꯗ ꯐꯔꯝꯗ $1ꯒꯤ ꯃꯡꯕ ꯂꯩ: ꯆꯍꯤ ꯑꯁꯤꯗ ꯃꯗꯨꯒꯤ ꯇꯦꯛꯁ ꯂꯩꯇꯦ; ꯃꯡꯕ ꯑꯗꯨ ꯃꯃꯡꯗ ꯄꯨꯊꯣꯛꯄ ꯌꯥꯏ꯫"),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1ꯒꯤ ꯁꯦꯂꯥꯔꯤ ꯄ꯭ꯔꯐꯤꯠꯗꯒꯤ ꯍꯦꯟꯅꯦ; $2 ꯂꯧꯔꯤ, ꯃꯔꯝ ꯑꯗꯨꯅ ꯀꯝꯄꯅꯤꯗ ꯇꯦꯛꯁ ꯂꯩꯕ ꯄ꯭ꯔꯐꯤꯠ ꯂꯩꯇꯦ꯫"),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "ꯁ꯭ꯂꯥꯕ ꯔꯦꯠ, $1, ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ ꯈꯛꯀꯤ ꯇꯦꯛꯁꯒꯤ ꯃꯊꯛꯇ"),
    (r"^Slab rates, " + _RG + r"$", "ꯁ꯭ꯂꯥꯕ ꯔꯦꯠ, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 ꯅꯠꯇ꯭ꯔꯒ ꯕꯨꯛ ꯄ꯭ꯔꯐꯤꯠꯀꯤ $2%, ꯀꯅꯥꯒꯤ ꯍꯦꯟꯕꯒꯦ"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 ꯅꯠꯇ꯭ꯔꯒ $3ꯒꯤ $2%, ꯀꯅꯥꯒꯤ ꯍꯦꯟꯕꯒꯦ, ꯑꯃꯁꯨꯡ ꯂꯦꯝꯂꯤꯕꯒꯤ $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, ꯁꯦꯁ ꯌꯥꯎꯅ"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (ꯈꯨꯗꯤꯡꯃꯛ $3ꯒꯤ ꯇꯦꯛꯁ, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "ꯁꯦꯛꯁꯟ 200: $1%, $2%ꯒꯤ ꯐ꯭ꯂꯥꯠ ꯁꯔꯆꯥꯔꯖ ꯑꯃꯁꯨꯡ ꯁꯦꯁ ꯌꯥꯎꯅ"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 ꯐꯥꯎꯕꯒꯤ ꯇꯔꯅꯣꯚꯔꯗ $1%, ꯁꯦꯁ ꯌꯥꯎꯅ"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (ꯈꯨꯗꯤꯡꯃꯛ: ꯁꯦꯂꯥꯔꯤ $3, ꯗꯤꯚꯤꯗꯦꯟꯗ $4, $5)"),
]
