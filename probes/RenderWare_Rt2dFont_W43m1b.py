"""Wave 43: fn_8047149C (METRICS1 reader), declaration orders. Retail: capacity r26, count r25,
items (later the new list size) r24, codes r23, height (later the new list) r22, map r21,
glyphs r20, result r19, texture r18 (over the buffer parameter), the name, the width and the
string base r14; the current dictionary on the stack; code 0x18, left 0x14, top 0xc, right 0x10,
bottom 0x8."""
import os
import random

SCORE = ["fn_8047149C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_8047149C(Rt2dFont *font, RwChar *buffer, void *file, RwChar *line) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
_d0 = FN.index("{\n") + 2
_d1 = FN.index("\n\n", _d0) + 1
DECL = FN[_d0:_d1]
L = {
    "c": "    RwTexDictionary *current;\n",
    "R": "    Rt2dFont *result;\n",
    "n": "    RwChar *name;\n",
    "T": "    RwTexture *texture;\n",
    "I": "    s32 numItems;\n",
    "N": "    s32 numGlyphs;\n",
    "C": "    s32 capacity;\n",
    "D": "    s32 *codes;\n",
    "M": "    s16 *map;\n",
    "G": "    Rt2dFontGlyph *glyphs;\n",
    "w": "    s32 width;\n",
    "H": "    s32 height;\n",
    "l": "    s32 lineHeight;\n",
}
TAIL0 = "    s32 code;\n    s32 left;\n    s32 top;\n    s32 right;\n    s32 bottom;\n    f32 invWidth;\n    f32 invHeight;\n"
TAIL1 = "    s32 code;\n    s32 left;\n    s32 right;\n    s32 top;\n    s32 bottom;\n    f32 invWidth;\n    f32 invHeight;\n"
assert DECL == "".join(L[c] for c in "cRnTINCDMGwHl") + TAIL0, DECL


def order(o, tail=TAIL1):
    return [(FN, FN.replace(DECL, "".join(L[c] for c in o) + tail, 1))]


REPL = {"cur": [], "tail1": order("cRnTINCDMGwHl")}
for o in ["CNIDHMGRTcnwl", "cCNIDHMGRTnwl", "CNIDHMGRTnwlc", "CNIDHMGRcTnwl", "nwlCNIDHMGRTc",
          "CNIDHMGRTwnlc", "lCNIDHMGRTnwc", "CNIDHMGRTlnwc"]:
    REPL["o_" + o] = order(o)
