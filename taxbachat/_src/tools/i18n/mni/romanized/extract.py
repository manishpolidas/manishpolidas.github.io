"""List the Devanagari string literals of each hi/ file with their English context."""
import io, re, sys, tokenize, glob, os, json
HI = sys.argv[1] if len(sys.argv) > 1 else ""
DEV = re.compile('[\u0900-\u097f]')

def literals(src):
    """[(start_off, end_off, text)] for each string literal (f-strings whole) containing Devanagari."""
    lines = src.splitlines(keepends=True)
    offs = [0]
    for l in lines: offs.append(offs[-1] + len(l))
    off = lambda rc: offs[rc[0]-1] + rc[1]
    out, fstart, depth = [], None, 0
    for t in tokenize.generate_tokens(io.StringIO(src).readline):
        if t.type == tokenize.FSTRING_START:
            if depth == 0: fstart = off(t.start)
            depth += 1
        elif t.type == tokenize.FSTRING_END:
            depth -= 1
            if depth == 0:
                s, e = fstart, off(t.end)
                if DEV.search(src[s:e]): out.append((s, e))
        elif t.type == tokenize.STRING and depth == 0:
            s, e = off(t.start), off(t.end)
            if DEV.search(src[s:e]): out.append((s, e))
    return out

def body(lit):
    m = re.match(r'([rRfFbBuU]*)("""|\'\'\'|"|\')', lit)
    pre, q = m.group(1), m.group(2)
    return pre, q, lit[len(pre)+len(q):-len(q)]

if __name__ == "__main__":
    res = {}
    for f in sorted(glob.glob(f'{HI}/*.py') + glob.glob(f'{HI}/calc/*.py')):
        src = open(f).read()
        rel = os.path.relpath(f, HI)
        items, prev = [], 0
        for s, e in literals(src):
            ctx = src[prev:s]
            ctx = re.sub(r'\s+', ' ', ctx).strip(' ,:(')[-260:]
            pre, q, b = body(src[s:e])
            items.append(dict(ctx=ctx, hi=b))
            prev = e
        res[rel] = items
    for rel, items in res.items():
        with open('list_' + rel.replace('/', '__').replace('.py', '.txt'), 'w') as o:
            for i, it in enumerate(items, 1):
                o.write(f"{i}| {it['ctx']}\n   HI: {it['hi']}\n")
