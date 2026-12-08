"""Wave 58 (C3): the history parameters' declarations (register, const pointer, array) in both
stereo decoders' definitions: a cheap check of whether any of them keeps histL/histR in
variables of their own (see w58C3l's docstring)."""
import os
SCORE = ["fn_803C4ADC", "fn_803C4D3C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
OLD = "s16 *histL, s16 *dstR, s16 *histR,"
def defn(new):
    t = _s
    for n in ("fn_803C4ADC", "fn_803C4D3C"):
        h = "s32 %s(s8 *src, s32 nsmpl, s16 *dstL, %s s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n" % (n, OLD)
        t = t.replace(h, h.replace(OLD, new))
    return t
REPL = {"base": [(_s, _s)]}
REPL["reg"] = [(_s, defn("register s16 *histL, s16 *dstR, register s16 *histR,"))]
REPL["cst"] = [(_s, defn("s16 *const histL, s16 *dstR, s16 *const histR,"))]
REPL["arr"] = [(_s, defn("s16 histL[], s16 *dstR, s16 histR[],"))]
REPL["regall"] = [(_s, defn("register s16 *histL, register s16 *dstR, register s16 *histR,").replace("s8 *src, s32 nsmpl, s16 *dstL, register", "register s8 *src, register s32 nsmpl, register s16 *dstL, register"))]
