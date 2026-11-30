"""Wave 46 (r1): fn_80472A60, the texture loop's pointer (retail r29) and counter (r30)."""
import itertools
SCORE = ["fn_80472A60"]
D = """    char name[32];
    s32 numTextures;
    Rt2dFontGlyph *glyph;
    s32 i;
    Rt2dFontGlyph *glyphs;
"""
L2 = """    for (i = 0; i < numTextures; i++) {
        if (fn_80480D4C(stream, name, 32) != 32) {
            return NULL;
        }
        if ((font->texture[i] = fn_8048D130(name, NULL)) == NULL) {
            return NULL;
        }
    }
"""
REPL = {}
DL = {"n": "    char name[32];\n", "t": "    s32 numTextures;\n", "g": "    Rt2dFontGlyph *glyph;\n", "i": "    s32 i;\n", "s": "    Rt2dFontGlyph *glyphs;\n", "j": "    s32 j;\n"}
for perm in itertools.permutations("tgisj"):
    p = "".join(perm)
    REPL["j_" + p] = [(D, DL["n"] + "".join(DL[c] for c in p)), (L2, L2.replace("i", "j").replace("fjn", "fin").replace("jf (", "if (").replace("namj", "nami"))]
L2P = """    tex = font->texture;
    for (i = 0; i < numTextures; i++) {
        if (fn_80480D4C(stream, name, 32) != 32) {
            return NULL;
        }
        if ((*tex = fn_8048D130(name, NULL)) == NULL) {
            return NULL;
        }
        tex++;
    }
"""
DL["x"] = "    RwTexture **tex;\n"
REPL = {}
for perm in itertools.permutations("tgisx"):
    p = "".join(perm)
    REPL["p_" + p] = [(D, DL["n"] + "".join(DL[c] for c in p)), (L2, L2P)]
L2B = L2P.replace("    tex = font->texture;\n", "    tex = (RwTexture **)font;\n").replace("(*tex = ", "(tex[5] = ")
L2C = L2P.replace("    tex = font->texture;\n", "    tex = (RwTexture **)font;\n").replace("(*tex = ", "(((Rt2dFont *)tex)->texture[0] = ")
REPL = {}
for perm in ("gtxis", "gxist", "tgxis", "gxtis"):
    REPL["b_" + perm] = [(D, DL["n"] + "".join(DL[c] for c in perm)), (L2, L2B)]
    REPL["c_" + perm] = [(D, DL["n"] + "".join(DL[c] for c in perm)), (L2, L2C)]
for t in ("int",):
    for perm in itertools.permutations("tgis"):
        p = "".join(perm)
        REPL["int_" + p] = [(D, DL["n"] + "".join(DL[c] for c in p).replace("s32 i;", "int i;"))]
