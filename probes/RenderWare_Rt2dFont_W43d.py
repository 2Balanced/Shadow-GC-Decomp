"""Wave 43, round 4 of fn_80470C54: declaration orders. Retail: f31 pos, f30 x, f29 recip,
f28 layerDepth; r31 brush, r30 font, r29 the globals, r28 glyphs, ... r19 string, r18 ltm."""
import os

SCORE = ["fn_80470C54"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dBrush *brush) {\n    f32 layerDepth")
_a = _src.index("{\n", _a) + 2
_b = _src.index("\n\n", _a) + 1
DECL = _src[_a:_b]
L = {
    "D": "    f32 layerDepth = lbl_805E1950.layerDepth;\n",
    "G": "    Rt2dFontGlyph *glyphs;\n",
    "M": "    RwMatrix *ltm;\n",
    "V": "    RwIm3DVertex *vert;\n",
    "T": "    RwTexture *texture;\n",
    "N": "    s32 numIndices;\n",
    "x": "    f32 x;\n",
    "p": "    f32 pos;\n",
    "r": "    f32 recip;\n",
    "S": "    s32 step;\n",
    "K": "    u8 mask;\n",
    "H": "    s32 hi;\n",
    "l": "    s32 shiftLo;\n",
    "h": "    s32 shiftHi;\n",
    "C": "    s32 code;\n",
}
assert "".join(L[c] for c in "DGMVTNxprSKHlhC") == DECL, DECL


def order(o):
    return [(DECL, "".join(L[c] for c in o))]


REPL = {"cur": []}
for name, o in [
    ("f_pxrD", "pxrDGMVTNSKHlhC"),
    ("f_pxrD_M_end", "pxrDGVTNSKHlhCM"),
    ("f_pxrD_M_beforeC", "pxrDGVTNSKHlhMC"),
    ("M_end", "DGVTNxprSKHlhCM"),
    ("M_after_h", "DGVTNxprSKHlhMC"),
    ("M_first", "MDGVTNxprSKHlhC"),
    ("f_end", "GMVTNSKHlhCpxrD"),
    ("f_end_M_last", "GVTNSKHlhCpxrDM"),
]:
    REPL[name] = order(o)
