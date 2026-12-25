def _plain_p(ps):
    """Each pattern with a literal <em> in it, followed by a twin without the tags: "Copy result" and WhatsApp send the
    result text with its tags stripped (EM/EM2 patterns already match both)."""
    out = []
    for rx, tpl in ps:
        out.append((rx, tpl))
        if "<em>" in rx and "(<em>|)" not in rx:
            out.append((rx.replace("<em>", "").replace("</em>", ""), tpl.replace("<em>", "").replace("</em>", "")))
    return out


def _plain_e(e):
    """The same for whole texts: an entry with <em> gets a twin key and value without the tags."""
    out = dict(e)
    for k, v in e.items():
        if "<em>" in k:
            out.setdefault(k.replace("<em>", "").replace("</em>", ""), v.replace("<em>", "").replace("</em>", ""))
    return out


TABLE = engine.Table(e_parts=[_plain_e(ui.E)] + [_plain_e(CALC[s].E) for s in SLUGS],
                     w_parts=[words.W] + [CALC[s].W for s in SLUGS],
                     p_parts=[_plain_p(CALC[s].P) for s in P_ORDER] + [_plain_p(runtime.P)])
