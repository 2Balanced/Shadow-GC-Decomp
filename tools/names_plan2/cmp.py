"""Compare two objects modulo a symbol rename map."""
import collections, re
from . import elf as ELF
from .engine import lead


def compare(before_path, after_path, M, pairs):
    """M: old mangled -> set(new mangled); pairs: set of (old ident, new ident) allowed for unmapped names.
    Returns list of differences (empty = same)."""
    a = ELF.read_obj(before_path)
    b = ELF.read_obj(after_path)
    diffs = []
    for s in set(a['secs']) | set(b['secs']):
        if s in ('.comment', '.symtab', '.strtab', '.shstrtab', 'extab'):
            continue
        if a['secs'].get(s) != b['secs'].get(s):
            diffs.append('section %s differs' % s)
    bnames = {x[0] for x in b['syms']}
    for rs in b['relocs'].values():
        bnames |= {x[2] for x in rs}
    cache = {}

    def mp(n):
        if n in cache:
            return cache[n]
        r = n
        th = re.match(r'^(@\d+@(?:\d+@)*)(.+)$', n)
        if th and th.group(2) in M:
            c = M[th.group(2)]
            r = th.group(1) + (next(iter(c)) if len(c) == 1 else next(iter(c)))
        elif n in M:
            c = M[n]
            if len(c) == 1:
                r = next(iter(c))
            else:
                hit = [x for x in c if x in bnames]
                r = hit[0] if hit else next(iter(c))
        elif '$' in n:
            head, _, tail = n.rpartition('$')
            if tail in M and len(M[tail]) == 1:
                r = head + '$' + next(iter(M[tail]))
        if r not in bnames and r == n:
            ld = lead(n)
            for o, nw in pairs:
                if o == ld:
                    cand = nw + n[len(o):]
                    if cand in bnames:
                        r = cand
                        break
        cache[n] = r
        return r
    sa = collections.Counter((mp(x[0]),) + tuple(x[1:]) for x in a['syms'])
    sb = collections.Counter(tuple(x) for x in b['syms'])
    if sa != sb:
        d1 = sa - sb
        d2 = sb - sa
        diffs.append('symbols: before-only %s after-only %s' % (sorted(d1)[:4], sorted(d2)[:4]))
    for s in set(a['relocs']) | set(b['relocs']):
        ra = [(o, t, mp(n), ad) for o, t, n, ad in a['relocs'].get(s, [])]
        rb = b['relocs'].get(s, [])
        if ra != rb:
            k = next((i for i, (x, y) in enumerate(zip(ra, rb)) if x != y), min(len(ra), len(rb)))
            diffs.append('relocs %s differ at %d: %s vs %s' % (s, k, ra[k:k + 1], rb[k:k + 1]))
    return diffs
