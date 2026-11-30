"""Wave 43: fn_80472A60's texture loop (retail: the texture pointer r29, the counter r30), with a
counter of its own at every declaration position, and the glyph loops' counters."""
import os

SCORE = ["fn_80472A60"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_80472A60(Rt2dFont *font, RwStream *stream) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
DECL = "    char name[32];\n    s32 numTextures;\n    Rt2dFontGlyph *glyph;\n    s32 i;\n    Rt2dFontGlyph *glyphs;\n"
assert DECL in FN
L0 = "    for (i = 0; i < numTextures; i++) {\n"
T0 = "        if ((font->texture[i] = fn_8048D130(name, NULL)) == NULL) {\n"
L2 = "    for (i = 0; i < font->glyphCount; i++) {\n        glyph->texture"
assert L0 in FN and T0 in FN and L2 in FN
PARTS = ["    char name[32];\n", "    s32 numTextures;\n", "    Rt2dFontGlyph *glyph;\n", "    s32 i;\n",
         "    Rt2dFontGlyph *glyphs;\n"]


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {"cur": []}
for k in range(len(PARTS) + 1):
    d = "".join(PARTS[:k]) + "    s32 t;\n" + "".join(PARTS[k:])
    REPL["t%d" % k] = v((DECL, d), (L0, L0.replace("(i = 0; i < numTextures; i++)", "(t = 0; t < numTextures; t++)")),
                        (T0, T0.replace("font->texture[i]", "font->texture[t]")))
    REPL["t%d_last" % k] = v((DECL, d), (L2, L2.replace("(i = 0; i < font->glyphCount; i++)", "(t = 0; t < font->glyphCount; t++)")))

# round 2: the texture slot as a pointer variable at every declaration position
REPL2 = {"cur": []}
for k in range(len(PARTS) + 1):
    d = "".join(PARTS[:k]) + "    RwTexture **slot;\n" + "".join(PARTS[k:])
    for init in ["before", "for"]:
        if init == "before":
            loop = ("    slot = font->texture;\n" + L0)
        else:
            loop = L0.replace("for (i = 0;", "for (i = 0, slot = font->texture;").replace("i++)", "i++, slot++)")
        body_t = T0.replace("font->texture[i]", "*slot")
        pairs = [(DECL, d), (L0, loop), (T0, body_t)]
        if init == "before":
            pairs.append(("            return NULL;\n        }\n    }\n    glyph = glyphs;\n",
                          "            return NULL;\n        }\n        slot++;\n    }\n    glyph = glyphs;\n"))
        REPL2["p%d_%s" % (k, init)] = v(*pairs)
if os.environ.get("ROUND2"):
    REPL = REPL2

# round 3: the texture read's spelling
T1 = "        if ((font->texture[i] = fn_8048D130(name, NULL)) == NULL) {\n            return NULL;\n        }\n"
REPL3 = {
    "cur": [],
    "two": v((T1, "        font->texture[i] = fn_8048D130(name, NULL);\n        if (font->texture[i] == NULL) {\n            return NULL;\n        }\n")),
    "loc": v((T1, "        RwTexture *texture = fn_8048D130(name, NULL);\n\n        font->texture[i] = texture;\n        if (texture == NULL) {\n            return NULL;\n        }\n"))
           if False else v((T1, "        font->texture[i] = fn_8048D130(name, NULL);\n        if (!font->texture[i]) {\n            return NULL;\n        }\n")),
    "loc2": v((DECL, DECL + "    RwTexture *texture;\n"), (T1, "        texture = fn_8048D130(name, NULL);\n        font->texture[i] = texture;\n        if (texture == NULL) {\n            return NULL;\n        }\n")),
    "loc3": v((DECL, "    RwTexture *texture;\n" + DECL), (T1, "        texture = fn_8048D130(name, NULL);\n        font->texture[i] = texture;\n        if (texture == NULL) {\n            return NULL;\n        }\n")),
}
if os.environ.get("ROUND3"):
    REPL = REPL3
