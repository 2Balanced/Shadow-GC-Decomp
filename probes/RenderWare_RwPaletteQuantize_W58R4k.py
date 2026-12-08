# Wave 58 R4: one body for fn_8048DAC8 and its expansions (PalQuantLeafColour's spelling; F1E4 and
# F5D0 call fn_8048DAC8): the channel integers' declaration statements (one line, one per line,
# split), every order.
import re as _re, itertools as _it
SCORE = ["fn_8048DAC8", "fn_8048F1E4", "fn_8048F5D0"]
_s = open("src/RenderWare/RwPaletteQuantize.c", "rb").read().decode().replace("\r\n", "\n")
DAC = _re.search(r"/\* The colour a leaf stands for\. \*/\nvoid fn_8048DAC8\(RwRGBA \*color, rwPalQuantLeaf \*leaf\) \{\n.*?\n}\n\n", _s, _re.S).group(0)
PLC = _re.search(r"/\* The same colour as expanded.*?\*/\nstatic inline void PalQuantLeafColour\(RwRGBA \*color, rwPalQuantLeaf \*leaf\) \{\n.*?\n}\n\n", _s, _re.S).group(0)
BODY = PLC[PLC.index("{"):]
_DECL = "    RwRGBAReal c;\n    s32 r;\n    s32 a;\n    s32 b;\n    s32 g;\n"
assert _DECL in BODY
CALLS = [("            PalQuantLeafColour(&palette[index], &node->leaf);\n", "            fn_8048DAC8(&palette[index], &node->leaf);\n"),
         ("            PalQuantLeafColour(&palette[i], &pq->Mvol[i]);\n", "            fn_8048DAC8(&palette[i], &pq->Mvol[i]);\n")]
def v(decl):
    return [(DAC, "/* The colour a leaf stands for. */\nvoid fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) " + BODY.replace(_DECL, decl)),
            (PLC, "")] + CALLS
REPL = {}
for p in _it.permutations("rgba"):
    n = "".join(p)
    REPL["line_" + n] = v("    RwRGBAReal c;\n    s32 %s;\n" % ", ".join(p))
    REPL["sep_" + n] = v("    RwRGBAReal c;\n" + "".join("    s32 %s;\n" % x for x in p))
    REPL["r1_" + n] = v("    RwRGBAReal c;\n    s32 %s;\n    s32 %s;\n" % (p[0], ", ".join(p[1:])))
    REPL["r3_" + n] = v("    RwRGBAReal c;\n    s32 %s;\n    s32 %s;\n" % (", ".join(p[:3]), p[3]))
    REPL["cl_" + n] = v("    s32 %s;\n    RwRGBAReal c;\n" % ", ".join(p))
# Nested block for some of the channel integers (scope lists may number apart).
_TAIL = BODY[BODY.index("    r = (s32)(255.99f * c.red);\n"):]
_HEAD = BODY[:BODY.index("    r = (s32)(255.99f * c.red);\n")].replace(_DECL, "@@D@@")
def _ind(t):
    return "".join(("    " + l if l.strip() else l) for l in t.splitlines(True))
REPL2 = {}
for p in _it.permutations("rgba"):
    for k in range(1, 4):
        O, I = p[:k], p[k:]
        body = _HEAD.replace("@@D@@", "    RwRGBAReal c;\n" + "".join("    s32 %s;\n" % x for x in O))
        tail = _TAIL.rstrip()[:-1]  # drop the closing brace
        body += "    {\n" + "".join("        s32 %s;\n" % x for x in I) + "\n" + _ind(tail) + "    }\n}\n\n"
        REPL2["blk_%s_%s" % ("".join(O), "".join(I))] = [(DAC, "/* The colour a leaf stands for. */\nvoid fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) " + body), (PLC, "")] + CALLS
import os as _os
if _os.environ.get("W58R4K") == "2":
    REPL = REPL2
# The register keyword on some or all of the channel integers.
REPL3 = {}
for p in _it.permutations("rgba"):
    n = "".join(p)
    REPL3["reg_" + n] = v("    RwRGBAReal c;\n" + "".join("    register s32 %s;\n" % x for x in p))
    for k in range(1, 4):
        REPL3["reg%d_%s" % (k, n)] = v("    RwRGBAReal c;\n" + "".join("    register s32 %s;\n" % x for x in p[:k]) + "".join("    s32 %s;\n" % x for x in p[k:]))
if _os.environ.get("W58R4K") == "3":
    REPL = REPL3
# The channel integers as the fields of a local struct (scalarised fields are numbered by field
# order in any context: the first field highest, as fn_8048E748's colour structs showed).
_INTS = ("    r = (s32)(255.99f * c.red);\n    g = (s32)(255.99f * c.green);\n"
         "    b = (s32)(255.99f * c.blue);\n    a = (s32)(255.99f * c.alpha);\n")
assert _INTS in BODY
def vs(fields, tdecl):
    b = BODY.replace(_DECL, "    RwRGBAReal c;\n" + tdecl)
    b = b.replace(_INTS, "".join("    q.%s = (s32)(255.99f * c.%s);\n" % (f, cf) for f, cf in zip("rgba", ("red", "green", "blue", "alpha"))))
    for f in "rgba":
        b = b.replace("if (%s < 255)" % f, "if (q.%s < 255)" % f).replace("= %s;\n" % f, "= q.%s;\n" % f)
    return [(DAC, "/* The colour a leaf stands for. */\nvoid fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) " + b), (PLC, "")] + CALLS
REPL4 = {}
for p in _it.permutations("rgba"):
    n = "".join(p)
    REPL4["st_" + n] = vs(p, "    struct {\n        s32 %s;\n    } q;\n" % ";\n        s32 ".join(p))
if _os.environ.get("W58R4K") == "4":
    REPL = REPL4
