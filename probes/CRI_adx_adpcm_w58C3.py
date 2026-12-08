"""Wave 58 (C3): fn_803C4ADC with the block count as the loop bound's hoisted invariant
(no nblk local), alone and with the R1-style declaration orders."""
import os
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
_d0 = OFN.index("    s32 nblk;\n")
_d1 = OFN.index("\n    nblk = nsmpl / 2;")
def fn(decl, bound="nsmpl / 2", init=True):
    f = OFN[:_d0] + "".join("    %s;\n" % d for d in decl) + OFN[_d1:]
    f = f.replace("    nblk = nsmpl / 2;\n", "")
    f = f.replace("for (i = 0; i < nblk; i++)", "for (i = 0; i < %s; i++)" % bound)
    return f
REPL = {}
D0 = ["s32 i", "s32 j", "s32 s1L", "s32 s2L", "s32 s1R", "s32 s2R", "s32 scaleL", "s32 scaleR", "s32 dL", "s32 dR", "s32 v1R"]
R1 = ["s32 s2L", "s32 s2R", "s32 s1R", "s32 s1L", "s32 i", "s32 dL", "s32 dR", "s32 scaleL", "s32 scaleR", "s32 v1R", "s32 j"]
R2 = ["s32 s2L", "s32 s2R", "s32 s1R", "s32 s1L", "s32 i", "s32 dL", "s32 dR", "s16 scaleL", "s16 scaleR", "s32 v1R", "s32 j"]
for n, d in (("d0", D0), ("r1", R1), ("r2", R2)):
    REPL[n] = [(OFN, fn(d))]
    REPL[n + "w"] = [(OFN, fn(d).replace("for (i = 0; i < nsmpl / 2; i++) {", "i = 0;\n    while (i < nsmpl / 2) {").replace("        src += 0x12;\n    }\n    histL[0]", "        src += 0x12;\n        i++;\n    }\n    histL[0]"))]
REPL["base"] = [(OFN, OFN)]
