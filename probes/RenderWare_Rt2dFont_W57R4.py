"""Wave 57 (R4): fn_80471A54 (METRICS2 reader). Variants are whole-function rewrites of the
current draft (OLD), built from (old, new) pairs applied inside the function only."""
SCORE = ["fn_80471A54"]
import re as _re
_s = open("src/RenderWare/Rt2dFont.c", "rb").read().decode().replace("\r\n", "\n")
OLD = _re.search(r"Rt2dFont \*fn_80471A54\(Rt2dFont \*font, RwChar \*buffer, void \*file, RwChar \*line\) \{\n.*?\n}\n", _s, _re.S).group(0)
REPL = {"cur": []}
def v(*pairs, pre="", post=""):
    fn = OLD
    for a, b in pairs:
        assert a in fn, a
        fn = fn.replace(a, b, 1)
    return [(OLD, pre + fn + post)]
ST0 = """                                glyph->width = (f32)(cellWidth - 3) / (f32)(bottom - row - 3);
                                glyph->rect[0] = (2.5f + (f32)start) * invWidth;
                                glyph->rect[1] = top;
                                glyph->rect[2] = ((f32)x - 0.5f) * invWidth;
                                glyph->rect[3] = ((f32)bottom - 0.5f) * invHeight;
                                glyph->texture = texture;
"""
ST1 = """                                glyph->rect[0] = (2.5f + (f32)start) * invWidth;
                                glyph->rect[1] = top;
                                glyph->rect[2] = ((f32)x - 0.5f) * invWidth;
                                glyph->rect[3] = ((f32)bottom - 0.5f) * invHeight;
                                glyph->texture = texture;
                                glyph->width = (f32)(cellWidth - 3) / (f32)(bottom - row - 3);
"""
REPL["ord"] = v((ST0, ST1))
B0 = "                    s32 bottom = row + cellHeight;\n"
G0 = "                                Rt2dFontGlyph *glyph;\n"
REPL["b_in"] = v((ST0, ST1), (B0, ""), (G0, G0 + "                                s32 bottom = row + cellHeight;\n"))
X0 = "                            s32 n;\n"
REPL["b_x"] = v((ST0, ST1), (B0, ""), (X0, X0 + "                            s32 bottom = row + cellHeight;\n"))
T0 = "                    f32 top = (2.5f + (f32)row) * invHeight;\n"
REPL["b_in_t"] = v((ST0, ST1), (B0, ""), (T0, ""), (G0, G0 + "                                s32 bottom = row + cellHeight;\n"), ("glyph->rect[1] = top;", "glyph->rect[1] = (2.5f + (f32)row) * invHeight;"))
BASE = [(ST0, ST1), (B0, ""), (T0, ""), (G0, G0 + "                                s32 bottom = row + cellHeight;\n"), ("glyph->rect[1] = top;", "glyph->rect[1] = (2.5f + (f32)row) * invHeight;")]
GL0 = "                                glyph = &glyphs[numGlyphs++];\n"
REPL["g1"] = v(*BASE, (GL0, "                                glyph = glyphs + numGlyphs++;\n"))
REPL["g2"] = v(*BASE, (GL0, "                                glyph = &glyphs[numGlyphs];\n                                numGlyphs++;\n"))
REPL["g3"] = v(*BASE, (GL0, "                                glyph = &glyphs[numGlyphs];\n"), ("                                if (numGlyphs >= capacity) {", "                                numGlyphs++;\n                                if (numGlyphs >= capacity) {"))
REPL["g4"] = v(*BASE, (GL0, "                                glyph = &glyphs[numGlyphs];\n"), ("                                if (numGlyphs >= capacity) {", "                                if (++numGlyphs >= capacity) {"))
REPL["h1"] = v(*BASE, (G0, ""), ("    s32 lineHeight;\n", "    s32 lineHeight;\n    Rt2dFontGlyph *glyph;\n"))
REPL["h2"] = v(*BASE, (G0, ""), ("    RwTexDictionary *current;\n", "    Rt2dFontGlyph *glyph;\n    RwTexDictionary *current;\n"))
# no break in the x loop
REPL["h3"] = v(*BASE, ("                            if (cellWidth == 1) {\n                                break;\n                            }\n", "                            if (cellWidth == 1) {\n                                x = width;\n                                continue;\n                            }\n"))
DECL0 = """    RwTexDictionary *current;
    Rt2dFont *result;
    RwUInt32 index;
    RwUInt32 numItems;
    s32 capacity;
    s32 numGlyphs;
    s32 *codes;
    s16 *map;
    Rt2dFontGlyph *glyphs;
    RwChar *name;
    RwChar *cursor;
    RwImage *image;
    s32 imageWidth;
    s32 imageHeight;
    s32 lineHeight;
"""
WH0 = """        RwTexture *texture;
        RwRaster *raster;
        s32 width;
        s32 height;
"""
WH1 = """        RwTexture *texture;
        RwRaster *raster;
"""
IB0 = """            s32 cellHeight;
            s32 i;
            u8 *pixels;
            s32 bpp;
"""
IB1 = """            s32 bpp;
            s32 cellHeight;
            s32 i;
            u8 *pixels;
"""
BASE2 = BASE + [(G0, "")]
def dv(decl, *pairs):
    return v(*BASE2, (DECL0, decl), (WH0, WH1), (IB0, IB1), *pairs)
REPL["k1"] = dv("""    Rt2dFontGlyph *glyph;
    RwImage *image;
    s32 imageWidth;
    s32 imageHeight;
    s32 width;
    s32 height;
    RwChar *name;
    RwUInt32 index;
    s32 capacity;
    s16 *map;
    RwTexDictionary *current;
    Rt2dFont *result;
    RwUInt32 numItems;
    s32 numGlyphs;
    s32 *codes;
    Rt2dFontGlyph *glyphs;
    RwChar *cursor;
    s32 lineHeight;
""")
REPL["k2"] = dv("""    Rt2dFontGlyph *glyph;
    RwUInt32 numItems;
    s32 numGlyphs;
    s32 *codes;
    Rt2dFontGlyph *glyphs;
    RwChar *cursor;
    RwImage *image;
    s32 imageWidth;
    s32 imageHeight;
    s32 width;
    s32 height;
    RwChar *name;
    RwUInt32 index;
    s32 capacity;
    s16 *map;
    RwTexDictionary *current;
    Rt2dFont *result;
    s32 lineHeight;
""")
import os as _os
for _n in ["f2", "f3", "f4", "f5", "f6", "f7", "f8", "f9"]:
    if _os.path.exists("build/t/%s.c" % _n):
        REPL[_n] = [(OLD, open("build/t/%s.c" % _n).read())]
def W(name, base, *pairs):
    pairs = [(a.replace('<BS>', chr(92)), b.replace('<BS>', chr(92))) for a, b in pairs]
    t = open("build/t/%s.c" % base).read()
    for a, b in pairs:
        assert a in t, (name, a)
        t = t.replace(a, b, 1)
    REPL[name] = [(OLD, t)]
ULEN = ("if (cursor + len - line == 0xFF)", "if ((RwUInt32)(cursor + len - line) == 0xFF)")
TOP0 = "    result = font;\n    numGlyphs = 0;\n    font->isOutline = 0;\n"
W("p1", "base7", (TOP0, "    result = font;\n    font->isOutline = 0;\n    numGlyphs = 0;\n"))
W("p2", "base7", (TOP0, "    font->isOutline = 0;\n    result = font;\n    numGlyphs = 0;\n"))
W("p3", "base7", (TOP0, "    numGlyphs = 0;\n    result = font;\n    font->isOutline = 0;\n"))
W("u1", "base7", ULEN)
W("u2", "base7", ("if (cursor + len - line == 0xFF)", "if (cursor - line + (RwUInt32)len == 0xFF)"))
W("u3", "base7", ("if (cursor + len - line == 0xFF)", "if ((RwUInt32)len + (cursor - line) == 0xFF)"))
TOP1 = "    result = font;\n    font->isOutline = 0;\n    numGlyphs = 0;\n"
W("q1", "base7", (TOP0, TOP1), ULEN)
D1 = """                                s32 len = rwstrlen(cursor);

                                memcpy(line, cursor, len + 1);"""
W("d1", "base7", (TOP0, TOP1), ULEN, (D1, """                                RwUInt32 len = rwstrlen(cursor);

                                memcpy(line, cursor, len + 1);"""))
W("d2", "base7", (TOP0, TOP1), ULEN, (D1, """                                s32 len;

                                memcpy(line, cursor, (len = rwstrlen(cursor)) + 1);"""))
W("d3", "base7", (TOP0, TOP1), ULEN, (D1, """                                s32 len = (s32)rwstrlen(cursor);

                                memcpy(line, cursor, len + 1);"""))
L1 = ("""                                s32 len = rwstrlen(cursor);

                                if""", """                                len = rwstrlen(cursor);
                                if""")
L2 = (D1, """                                len = rwstrlen(cursor);
                                memcpy(line, cursor, len + 1);""")
for _i, _anchor in enumerate(["    Rt2dFontGlyph *glyphs;\n", "    s32 *codes;\n", "    s32 *newCodes;\n", "    RwChar *cursor;\n", "    s32 x;\n", "    s32 lineHeight;\n"]):
    W("e%d" % _i, "base7", (TOP0, TOP1), ULEN, L1, L2, (_anchor, _anchor + "    s32 len;\n"))
W("e9", "base7", (TOP0, TOP1), ULEN, L1, L2, ("                            s32 n;\n", "                            s32 n;\n                            s32 len;\n"))
Q = [(TOP0, TOP1), ULEN]
NDECL = ("                            s32 n;\n", "                            s32 n;\n                            s32 len2;\n")
W("r1", "base7", *Q, NDECL, (D1, """                                len2 = rwstrlen(cursor);

                                memcpy(line, cursor, len2 + 1);"""), ("""                                if (line[len - 1] == '<BS>n') {
                                    len--;
                                }
                                fn_8047A518(line + len, 0x100 - len, file);
                            }
                            n = """, """                                if (line[len2 - 1] == '<BS>n') {
                                    len2--;
                                }
                                fn_8047A518(line + len2, 0x100 - len2, file);
                            }
                            n = """))
W("r2", "base7", *Q, (D1, """                                s32 len = rwstrlen(cursor);

                                if (1) {
                                memcpy(line, cursor, len + 1);"""), ("""                                fn_8047A518(line + len, 0x100 - len, file);
                            }
                            n = """, """                                fn_8047A518(line + len, 0x100 - len, file);
                                }
                            }
                            n = """))
W("r3", "base7", *Q, (D1, """                                s32 len = rwstrlen(cursor);

                                {
                                memcpy(line, cursor, len + 1);"""), ("""                                fn_8047A518(line + len, 0x100 - len, file);
                            }
                            n = """, """                                fn_8047A518(line + len, 0x100 - len, file);
                                }
                            }
                            n = """))
_t = open("build/t/base7.c").read()
_k = _t.index("} else if (cursor - line >= 0x80) {", _t.index("} else if (cursor - line >= 0x80) {") + 10)
open("build/t/base7b.c", "w").write(_t[:_k] + "} else if (cursor - line >= 0x40) {" + _t[_k + len("} else if (cursor - line >= 0x80) {"):])
W("s1", "base7b", *Q)
W("t1", "base7", *Q, ("    Rt2dFontGlyph *glyph;\n", "    s32 unused;\n    Rt2dFontGlyph *glyph;\n"))
W("t2", "base7", *Q, ("    s32 lineHeight;\n", "    s32 lineHeight;\n    s32 unused;\n"))
W("t3", "base7", *Q, ("    s32 lineHeight;\n", "    s32 lineHeight;\n    s32 unused1;\n    s32 unused2;\n    s32 unused3;\n"))
W("t4", "base7", *Q, L1, L2, ("    s32 lineHeight;\n", "    s32 lineHeight;\n    s32 len;\n    s32 unused1;\n"))
W("t5", "base7", *Q, L1, L2, ("    Rt2dFontGlyph *glyph;\n", "    s32 len;\n    Rt2dFontGlyph *glyph;\n"))
