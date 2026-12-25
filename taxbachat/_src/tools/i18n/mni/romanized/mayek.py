"""Romanized Manipuri -> Meetei Mayek (Unicode U+ABC0..U+ABFF).

Only runs of lowercase letters are converted; everything else stays as written: HTML tags, {..} format fields, $n,
«kept text» (the guillemets are dropped), and any word with a capital letter or a digit (ITR-2, 80C, Form, ₹1,000).
Spelling: consonants k kh g gh ng ch j jh t th d dh n p ph b bh m y r l w s h (also sh=s, f=ph, v=bh, z=j); vowels a
(inherent), aa, i, u, e, o, ei, ou. A consonant with no vowel after it closes the syllable (lonsum letter for
k l m p n t ng); two consonants before a vowel at the start of a syllable are joined with apun iyek. ' splits
syllables (n'g = n + g). ~ joins without a space and is dropped (80C~gi). A full stop after Meetei Mayek text becomes ꯫ (cheikhei)."""
import re

CONS = {"k": "ꯀ", "kh": "ꯈ", "g": "ꯒ", "gh": "ꯘ", "ng": "ꯉ", "ch": "ꯆ", "j": "ꯖ", "jh": "ꯓ", "t": "ꯇ", "th": "ꯊ",
        "d": "ꯗ", "dh": "ꯙ", "n": "ꯅ", "p": "ꯄ", "ph": "ꯐ", "b": "ꯕ", "bh": "ꯚ", "m": "ꯃ", "y": "ꯌ", "r": "ꯔ",
        "l": "ꯂ", "w": "ꯋ", "s": "ꯁ", "h": "ꯍ", "sh": "ꯁ", "f": "ꯐ", "v": "ꯚ", "z": "ꯖ"}
LONSUM = {"k": "ꯛ", "l": "ꯜ", "m": "ꯝ", "p": "ꯞ", "n": "ꯟ", "t": "ꯠ", "ng": "ꯡ"}
SIGN = {"a": "", "aa": "ꯥ", "i": "ꯤ", "u": "ꯨ", "e": "ꯦ", "o": "ꯣ", "ei": "ꯩ", "ou": "ꯧ"}
INIT = {"a": "ꯑ", "aa": "ꯑꯥ", "i": "ꯏ", "u": "ꯎ", "e": "ꯑꯦ", "o": "ꯑꯣ", "ei": "ꯑꯩ", "ou": "ꯑꯧ"}
APUN = "꯭"
TOK = re.compile(r"kh|gh|ng|ch|jh|th|dh|ph|bh|sh|aa|ei|ou|[a-z']")
VOW = set(SIGN)


def word(w):
    w = re.sub(r"(?<!a)a([io])(?![aeiou])", r"aa\1", w)  # ai, ao -> aai, aao (ꯥꯏ, ꯥꯎ)
    w = w.replace("aao", "aau").replace("ngi", "n'gi")  # -gi after n: lon-gi; write ng'i for ng + i
    toks = [t for t in TOK.findall(w)]
    assert "".join(toks) == w, w
    out, i, n = [], 0, len(toks)
    prev_vowel = False  # last thing written ends in a vowel (or is a closed syllable boundary)
    while i < n:
        t = toks[i]
        if t == "'":
            i += 1
            prev_vowel = False
            continue
        if t in VOW:
            # a vowel with no consonant before it
            if prev_vowel and t in ("i", "u"):
                out.append("ꯏ" if t == "i" else "ꯎ")
            else:
                out.append(INIT[t])
            prev_vowel = True
            i += 1
            continue
        assert t in CONS, (w, t)
        # a consonant: onset (followed by a vowel), cluster onset (C C V), or coda
        nxt = toks[i + 1] if i + 1 < n else None
        if nxt in VOW:
            out.append(CONS[t] + SIGN[nxt])
            i += 2
            prev_vowel = True
            continue
        nn = toks[i + 2] if i + 2 < n else None
        if nxt in CONS and nn in VOW and (not out or (not prev_vowel and nxt in ("r", "l", "y", "w"))):
            # cluster at the start of a syllable: C + apun + C + vowel
            out.append(CONS[t] + APUN + CONS[nxt] + SIGN[nn])
            i += 3
            prev_vowel = True
            continue
        # coda
        out.append(LONSUM.get(t, CONS[t]))
        prev_vowel = False
        i += 1
        if nxt == "'":
            continue
    return "".join(out)


def prev_vowel_or_coda(out, prev_vowel):
    """True when the consonant can close the syllable before it (there is a vowel right before it)."""
    return prev_vowel


KEEP = {"Form", "Excel", "Schedule", "Act", "Rules", "No"}  # capitalised English words that stay as written
SEG = re.compile(r"(<[^>]*>|\{[^}]*\}|\$\d|«[^»]*»|&[a-z]+;|\.[a-z]{2,4}\b|[A-Z]?[a-z']+(?![A-Za-z0-9])|(?:[A-Za-z0-9₹%/._+\-−×÷,][A-Za-z0-9₹%()/._+\-−×÷,]*)?[A-Z0-9][A-Za-z0-9₹%()/._+\-−×÷]*|[a-z']+)")


def conv(s):
    out = []
    for part in SEG.split(s):
        if not part:
            continue
        if part.startswith("«"):
            out.append(part[1:-1])
        elif re.fullmatch(r"[a-z']+", part) or (re.fullmatch(r"[A-Z][a-z']+", part) and part not in KEEP):
            out.append(word(part.lower()))
        else:
            out.append(part)
    r = "".join(out).replace("~", "")
    return re.sub(r"(?<=[\uabc0-\uabed])\.(?=\s|$|<|\)|”|’)", "꯫", r)


if __name__ == "__main__":
    for t in ["meeteilon", "nahakki masingsing browser asida leiri.", "nattraga", "teks", "amasung", "oire",
              "haapchinbiyu", "ngamkhei", "<b>$1gi</b> ITR-2 80C «lakh» Form 16 ₹12,00,000", "ei", "intarest", "septembar",
              "indiyaa", "khanbiyu", "n'g", "kakthokpa"]:
        print(t, "->", conv(t))
