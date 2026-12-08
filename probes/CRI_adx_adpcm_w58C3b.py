"""Wave 58 (C3): fn_803C4ADC graph probes: k0/k1 copied into int locals at the top (c0/c1), the
table through a declared pointer, s16 scales, combined with the R1 declaration order."""
import os, itertools
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
_d0 = OFN.index("    s32 nblk;\n")
_d1 = OFN.index("\n    nblk = nsmpl / 2;")
def fn(decl, cc=False, tb=False, s16=False):
    f = OFN[:_d0] + "".join("    %s;\n" % d for d in decl) + OFN[_d1:]
    if cc:
        f = f.replace("    nblk = nsmpl / 2;\n", "    c0 = k0;\n    c1 = k1;\n    nblk = nsmpl / 2;\n")
        f = f.replace("(k0 * ", "(c0 * ").replace(" k1 * ", " c1 * ")
    if tb:
        f = f.replace("    nblk = nsmpl / 2;\n", "    tbl = lbl_80515A00;\n    nblk = nsmpl / 2;\n")
        f = f.replace("lbl_80515A00[", "tbl[")
    if s16:
        for c in "LR":
            f = f.replace("        scale%s = (s16)(((scale%s ^ *key) & 0x1FFF) + 1);\n" % (c, c),
                          "        scale%s = ((scale%s ^ *key) & 0x1FFF) + 1;\n" % (c, c))
    return f
REPL = {}
BASE = ["s32 nblk", "s32 i", "s32 j", "s32 s1L", "s32 s2L", "s32 s1R", "s32 s2R", "s32 scaleL", "s32 scaleR", "s32 dL", "s32 dR", "s32 v1R"]
R1 = ["s32 s2L", "s32 s2R", "s32 s1R", "s32 s1L", "s32 i", "s32 dL", "s32 dR", "s32 scaleL", "s32 scaleR", "s32 v1R", "s32 nblk", "s32 j"]
for dn, d in (("b", BASE), ("r", R1)):
    for cc, tb, s16 in itertools.product((0, 1), (0, 1), (0, 1)):
        dd = list(d)
        if s16:
            dd = [x.replace("s32 scale", "s16 scale") for x in dd]
        if cc:
            dd = ["s32 c0", "s32 c1"] + dd
        if tb:
            dd = dd + ["const s32 *tbl"]
        REPL["%s%d%d%d" % (dn, cc, tb, s16)] = [(OFN, fn(dd, cc, tb, s16))]
        if cc:
            dd2 = [x for x in dd if x not in ("s32 c0", "s32 c1")] + ["s32 c0", "s32 c1"]
            REPL["%s%d%d%dz" % (dn, cc, tb, s16)] = [(OFN, fn(dd2, cc, tb, s16))]
