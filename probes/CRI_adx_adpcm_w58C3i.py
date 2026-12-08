"""Wave 58 (C3): both stereo decoders with the scales declared s16 as in the mono decoder, with
and without the (s16) cast on the masked scale (w58C3b b001: fn_803C4ADC 113 -> 109 rows)."""
import os
SCORE = ["fn_803C4ADC", "fn_803C4D3C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
def body(name):
    h = "s32 %s(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n" % name
    a = _s.index(h)
    return _s[a:_s.index("\n}\n", a) + 3]
A = body("fn_803C4ADC")
D = body("fn_803C4D3C")
def s16(f, cast):
    f = f.replace("    s32 scaleL;\n    s32 scaleR;\n", "    s16 scaleL;\n    s16 scaleR;\n")
    if not cast:
        for c in "LR":
            f = f.replace("        scale%s = (s16)(((scale%s ^ *key) & 0x1FFF) + 1);\n" % (c, c),
                          "        scale%s = ((scale%s ^ *key) & 0x1FFF) + 1;\n" % (c, c))
    return f
REPL = {"base": [(A, A)]}
REPL["a_c"] = [(A, s16(A, 1))]
REPL["a_n"] = [(A, s16(A, 0))]
REPL["d_c"] = [(D, s16(D, 1))]
REPL["d_n"] = [(D, s16(D, 0))]
REPL["ad_c"] = [(A, s16(A, 1)), (D, s16(D, 1))]
