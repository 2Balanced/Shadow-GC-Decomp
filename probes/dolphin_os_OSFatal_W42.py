"""Wave 42: ScreenReport under `#pragma opt_propagation off`, with declaration orders."""
import itertools
SCORE = ["ScreenReport"]
F = "static void ScreenReport(void *xfb, u16 xfbW, u16 xfbH, GXColor yuv, s32 x, s32 y, s32 leading,\n"
E = "static void ConfigureVideo(u16 xfbWidth, u16 xfbHeight) {\n"
DECL = """    u32 i;
    s32 xpos;
    u8 *ptr;
    u32 j;
    u32 k;
    u32 texel;
    s32 width;
    u32 n;
"""
D = {"i": "    u32 i;\n", "x": "    s32 xpos;\n", "p": "    u8 *ptr;\n", "j": "    u32 j;\n", "k": "    u32 k;\n",
     "t": "    u32 texel;\n", "w": "    s32 width;\n", "n": "    u32 n;\n"}
PR = [(F, "#pragma opt_propagation off\n" + F), (E, "#pragma opt_propagation reset\n" + E)]
REPL = {"prop": list(PR)}
for o in ("pxijktwn", "xpijktwn", "ijktnxpw", "ixpjktwn", "nptkjxi" + "w", "wnptkjxi"):
    REPL["prop_" + o] = PR + [(DECL, "".join(D[c] for c in o))]
