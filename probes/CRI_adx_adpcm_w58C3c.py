"""Wave 58 (C3): fn_803C4ADC: the k1 term written first in the predictions (creation order of the
two products), alone and with the k0/k1 int copies."""
import os
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
P = [("k0 * s1L + k1 * s2L", "k1 * s2L + k0 * s1L"), ("k0 * s1R + k1 * s2R", "k1 * s2R + k0 * s1R"),
     ("k0 * s2L + k1 * s1L", "k1 * s1L + k0 * s2L"), ("k0 * v1R + k1 * s1R", "k1 * s1R + k0 * v1R")]
def sw(f, which):
    for i, (a, b) in enumerate(P):
        if i in which:
            f = f.replace(a, b)
    return f
REPL = {"base": [(OFN, OFN)], "all": [(OFN, sw(OFN, (0, 1, 2, 3)))], "p0": [(OFN, sw(OFN, (0,)))],
        "p3": [(OFN, sw(OFN, (3,)))]}
