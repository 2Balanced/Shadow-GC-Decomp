"""Wave 43: fn_804724AC (METRICS3 reader), declaration orders. Retail: result r24, code r23,
capacity r22, count r21, the new list size r20, codes r19, path r18, glyphs r17 (map on the
stack)."""
import os
import itertools

SCORE = ["fn_804724AC"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_804724AC(Rt2dFont *font, RwChar *buffer, void *file, RwChar *line) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
_d0 = FN.index("    RwChar name[128];\n")
_d1 = FN.index("\n\n", _d0) + 1
DECL = FN[_d0:_d1]
L = {
    "R": "    Rt2dFont *result;\n",
    "P": "    Rt2dPath *path;\n",
    "C": "    s32 capacity;\n",
    "N": "    s32 numGlyphs;\n",
    "D": "    s32 *codes;\n",
    "M": "    s16 *map;\n",
    "G": "    Rt2dFontGlyph *glyphs;\n",
    "K": "    s32 code;\n",
    "W": "    s32 newCount;\n",
}
HEAD = "    RwChar name[128];\n    f32 x[3];\n    f32 y[3];\n"
assert DECL == HEAD + "".join(L[c] for c in "RKCNWDPGM"), DECL
INNER = "                    s32 newCount = lbl_805E1950.numGlyphCodes + 32;\n"


def order(o, head=HEAD):
    fn = FN.replace(DECL, head + "".join(L[c] for c in o), 1)
    if "W" in o and "s32 newCount = " in fn:
        old = (INNER + "                    s32 *newCodes = (s32 *)RwMalloc(newCount * sizeof(s32), 0x30190);\n"
               "                    s32 k;\n\n")
        new = ("                    s32 *newCodes;\n                    s32 k;\n\n"
               "                    newCount = lbl_805E1950.numGlyphCodes + 32;\n"
               "                    newCodes = (s32 *)RwMalloc(newCount * sizeof(s32), 0x30190);\n")
        assert old in fn
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {"cur": []}
for o in ["RKCNWDPGM", "RKCNWDPMG", "MRKCNWDPG", "RKCNDPGM", "RKCNWDPG" + "M", "RMKCNWDPG",
          "KRCNWDPGM", "RKCNWDGPM", "RKNCWDPGM", "RKCNWPDGM", "RKCNDWPGM", "RCKNWDPGM",
          "RKCNMWDPG", "RKCWNDPGM"]:
    REPL["o_" + o] = order(o)

# round 5 (after the capacity step moved): glyphs and path at every position
REPL2 = {}
base = "RKCNWDPGM"
for who in "GP":
    rest = base.replace(who, "")
    for i in range(len(rest) + 1):
        o = rest[:i] + who + rest[i:]
        REPL2["%s%d_%s" % (who, i, o)] = order(o)
if os.environ.get("ROUND5"):
    REPL = REPL2

# round 6: the arrays after the scalars
REPL3 = {"cur": []}
for o in ["RKCNWDPGM", "RKCNWDGPM"]:
    REPL3["late_" + o] = [(FN, FN.replace(DECL, "".join(L[c] for c in o) + HEAD, 1))]
    REPL3["mid_" + o] = [(FN, FN.replace(DECL, "".join(L[c] for c in o[:4]) + HEAD + "".join(L[c] for c in o[4:]), 1))]
if os.environ.get("ROUND6"):
    REPL = REPL3
