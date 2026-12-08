"""Wave 58 (C3): the stereo decoders defined old-style (K&R): the s16 parameters then arrive
promoted and are converted back in their own registers at the entry (retail's extsh r9,r9 /
extsh r10,r10 before the stmw), which keeps k0/k1 as coalesced parameter nodes live through the
whole function instead of hoisted conversion temps."""
import os
SCORE = ["fn_803C4A78", "fn_803C4ADC", "fn_803C4D3C", "fn_803C502C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
P = "(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add)"
KR = ("(src, nsmpl, dstL, histL, dstR, histR, k0, k1, key, mul, add)\n"
      "s8 *src;\ns32 nsmpl;\ns16 *dstL;\ns16 *histL;\ns16 *dstR;\ns16 *histR;\ns16 k0;\ns16 k1;\ns16 *key;\ns16 mul;\ns16 add;\n")
def kr(names, decl_old):
    t = _s
    for n in names:
        t = t.replace("s32 %s%s {\n" % (n, P), "s32 %s%s{\n" % (n, KR))
        if decl_old:
            t = t.replace("s32 %s%s;\n" % (n, P), "s32 %s();\n" % n)
    return t
REPL = {"base": [(_s, _s)]}
for tag, names in (("a", ["fn_803C4ADC"]), ("d", ["fn_803C4D3C"]), ("ad", ["fn_803C4ADC", "fn_803C4D3C"])):
    for o in (0, 1):
        REPL["kr%s%d" % (tag, o)] = [(_s, kr(names, o))]
