"""Wave 60 (C3): fn_803C4ADC.  colsim on the direct-index form (lbl_80515A00[...] as in the mono
decoder: the hoisted address is created at the table read, so it is numbered above the inner-loop
temporaries and is pushed after them) gives retail's registers with four changes: the address one
neighbour fewer (any of the coalesced params, hL/hR, physical r0/r3-r8 or add), scaleR numbered
below scaleL, s2L above s2R (declared first), and the k1 product of the fourth prediction created
before the k0 one.  This table: the direct form with those declaration orders and product
orders, before any degree change."""
import os, re
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
DECLS = re.match(r"((?:    [^\n=(]*[ *]\w+( = [^;]*)?;\n)+)\n", OFN[len(HEAD):]).group(1).splitlines(keepends=True)
REST = OFN[len(HEAD) + len("".join(DECLS)):]
D = {re.search(r"(\w+)( = [^;]*)?;", d).group(1): d for d in DECLS}
CUR = [re.search(r"(\w+)( = [^;]*)?;", d).group(1) for d in DECLS]

def make(order=None, tbl="direct", prod=None, rest_fn=None):
    order = order or [n for n in CUR]
    rest = REST
    if tbl == "direct":
        order = [n for n in order if n != "tbl"]
        rest = rest.replace("tbl[", "lbl_80515A00[")
    if prod == "p4":
        rest = rest.replace("k0 * v1R + k1 * s1R", "k1 * s1R + k0 * v1R")
    if rest_fn:
        rest = rest_fn(rest)
    return HEAD + "".join(D[n] for n in order) + rest

def mv(order, name, before):
    o = [n for n in order if n != name]
    o.insert(o.index(before) if before else len(o), name)
    return o

def sw(order, a, b):
    o = order[:]
    i, j = o.index(a), o.index(b)
    o[i], o[j] = o[j], o[i]
    return o

REPL = {"base": [(OFN, OFN)]}
B = [n for n in CUR if n != "tbl"]
O1 = sw(mv(B, "s2L", B[0]), "scaleL", "scaleR")
for prod in (None, "p4"):
    for nm, o in (("cur", B), ("sc", sw(B, "scaleL", "scaleR")), ("s2L", mv(B, "s2L", B[0])), ("both", O1)):
        REPL["d_%s_%s" % (nm, prod or "p0")] = [(OFN, make(o, "direct", prod))]
# RESULTS (wave 60): fn_803C4ADC (wave 59 source, 28 rows): direct-index form d_cur 31, d_sc 39, d_s2L 92, d_both 98;
# p4 builds identically to d_cur. Real-compile declaration climb from the direct form (build/t/climb_adc.py):
# 31, no swap or move improves it.
