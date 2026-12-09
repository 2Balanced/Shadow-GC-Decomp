"""Wave 62 (C3): k0/k1 as s32 parameters (in the dispatcher too, which then passes them on unchanged
as retail's does) narrowed where they are used, `(s16)k0 * s1L`: the narrowing is loop-invariant,
so the back end hoists the extsh out of both loops to the entry, and the parameter, used inside the
loop before the hoist, may keep a node of its own that ends at the hoisted extsh: the entry-only
node coalesced into r9/r10 that colsim asks for in both stereo decoders (fn_803C4ADC: k0 and k1,
with one node per history pointer or entry-only history nodes; fn_803C4D3C: add one neighbour more)."""
import os
SCORE = ["fn_803C4ADC", "fn_803C4D3C", "fn_803C4A78"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
def fn(name):
    h = "s32 %s(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n" % name
    a = SRC.index(h)
    return SRC[a:SRC.index("\n}\n", a) + 3]
F1, F2, F0 = fn("fn_803C4ADC"), fn("fn_803C4D3C"), fn("fn_803C4A78")
D1 = F1.replace("    const s32 *tbl;\n", "").replace("    tbl = lbl_80515A00;\n", "").replace("tbl[", "lbl_80515A00[")
D2 = F2.replace("    const s32 *tbl = lbl_80515A00;\n", "").replace("tbl[", "lbl_80515A00[")
def s32k(f):
    return f.replace("s16 k0, s16 k1,", "s32 k0, s32 k1,")
def cast(f):
    return s32k(f).replace("k0 * ", "(s16)k0 * ").replace("k1 * ", "(s16)k1 * ")
PROTO = SRC[SRC.index("s32 fn_803C4ADC(s8 *src"):SRC.index(F0)]
assert PROTO.count("s16 k0, s16 k1,") == 2
BASE = [(PROTO, s32k(PROTO)), (F0, s32k(F0))]
REPL = {
    "c_cur": BASE + [(F1, cast(F1)), (F2, cast(F2))],
    "c_dir": BASE + [(F1, cast(D1)), (F2, cast(D2))],
}
# RESULTS (wave 62): c_cur 25 + 39 + 0 (the same builds as src), c_dir 33 + 120 + 0: the front end makes the casts
# one loop-invariant extsh each straight from r9/r10 (CSE temporaries v74/v75), so k0/k1 still have no node.
# The dispatcher is unchanged with s32 k0/k1 everywhere.
