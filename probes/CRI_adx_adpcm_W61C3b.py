"""Wave 61 (C3): fn_803C4ADC from W61C3 a_nblk (tbl assigned after nblk: retail's entry order,
25 rows).  colsim on that graph: the address still has the highest index of the final pass and
is pushed after every block-loop local.  These: declaration orders that put s2L first and
scaleR/scaleL either way, with tbl declared at each position."""
import os, re
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
H1 = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
a = SRC.index(H1)
F1 = SRC[a:SRC.index("\n}\n", a) + 3]
NB = "    nblk = nsmpl / 2;\n"
G = F1.replace("    const s32 *tbl = lbl_80515A00;\n", "    const s32 *tbl;\n").replace(NB, NB + "    tbl = lbl_80515A00;\n", 1)
DECLS = re.match(r"((?:    [^\n=(]*[ *]\w+( = [^;]*)?;\n)+)\n", G[len(H1):]).group(1).splitlines(keepends=True)
REST = G[len(H1) + len("".join(DECLS)):]
D = {re.search(r"(\w+)( = [^;]*)?;", d).group(1): d for d in DECLS}
CUR = list(D)
def mk(order):
    return [(F1, H1 + "".join(D[n] for n in order) + REST)]
def mv(o, name, before):
    o = [n for n in o if n != name]
    o.insert(o.index(before) if before else len(o), name)
    return o
REPL = {"base": mk(CUR)}
B0 = mv(CUR, "s2L", "s2R")
B1 = mv(B0, "scaleL", "scaleR")
for bn, B in (("s2", B0), ("s2sc", B1)):
    for k in range(len(B)):
        o = [n for n in B if n != "tbl"]
        o.insert(k, "tbl")
        REPL["%s_t%d" % (bn, k)] = mk(o)
# RESULTS (wave 61): base 25; every s2_* and s2sc_* 88 whatever tbl's position (the pointer is substituted, so its
# declaration does not number the address).
