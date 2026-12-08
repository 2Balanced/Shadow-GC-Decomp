# Wave 59 R4: fn_8048F1E4's depth-limited call to fn_8048DAC8 (one body for the standalone and
# the expansions). Written against the wave 58 source (fn_8048DAC8 with its own spelling plus the
# static inline PalQuantLeafColour); on the wave 59 source, which keeps variant "arr" (W59R4=6),
# only "base" runs. Variant groups by the environment variable W59R4:
#   (unset) a helper with the channel integers inlined into the body (always_inline or not): the
#           standalone and fn_8048F5D0 match, fn_8048F1E4's second copy calls the helper;
#   2, 4    inline_depth 3/4 with size limits, inline_depth(smart): no split of the helper from
#           fn_8048D85C (siblings in the body are inlined at the same pass);
#   3       dead clears under opt_dead_assignments off scoped to the standalone: integers right,
#           floats rescheduled (26 rows);
#   5       a one-expression conversion inline: right numbers, same depth problem;
#   6       the channel integers in an int array or struct: 0 rows in all three functions.
import re as _re, itertools as _it, os as _os
SCORE = ["fn_8048DAC8", "fn_8048F1E4", "fn_8048F5D0"]
_s = open("src/RenderWare/RwPaletteQuantize.c", "rb").read().decode().replace("\r\n", "\n")
_W58 = "static inline void PalQuantLeafColour(" in _s
DAC = _re.search(r"/\* The colour a leaf stands for\. \*/\nvoid fn_8048DAC8\(RwRGBA \*color, rwPalQuantLeaf \*leaf\) \{\n.*?\n}\n\n", _s, _re.S).group(0) if _W58 else "@@"
PLC = _re.search(r"/\* The same colour as expanded.*?\*/\nstatic inline void PalQuantLeafColour\(RwRGBA \*color, rwPalQuantLeaf \*leaf\) \{\n.*?\n}\n\n", _s, _re.S).group(0) if _W58 else "@@"
CALLS = [("            PalQuantLeafColour(&palette[index], &node->leaf);\n", "            fn_8048DAC8(&palette[index], &node->leaf);\n"),
         ("            PalQuantLeafColour(&palette[i], &pq->Mvol[i]);\n", "            fn_8048DAC8(&palette[i], &pq->Mvol[i]);\n")]
FLOAT = ("    c.red = leaf->r * (1.0f / leaf->weight);\n    c.green = leaf->g * (1.0f / leaf->weight);\n"
         "    c.blue = leaf->b * (1.0f / leaf->weight);\n    c.alpha = leaf->a * (1.0f / leaf->weight);\n")
FLOATR = ("    f32 recip = 1.0f / leaf->weight;\n\n    c.red = leaf->r * recip;\n    c.green = leaf->g * recip;\n"
         "    c.blue = leaf->b * recip;\n    c.alpha = leaf->a * recip;\n")
CLAMP = ("    color->red = 255;\n    if (r < 255) {\n        color->red = r;\n    }\n"
         "    color->green = 255;\n    if (g < 255) {\n        color->green = g;\n    }\n"
         "    color->blue = 255;\n    if (b < 255) {\n        color->blue = b;\n    }\n"
         "    color->alpha = 255;\n    if (a < 255) {\n        color->alpha = a;\n    }\n")
def conv(src):
    return ("    r = (s32)(255.99f * %sred);\n    g = (s32)(255.99f * %sgreen);\n"
            "    b = (s32)(255.99f * %sblue);\n    a = (s32)(255.99f * %salpha);\n") % (src, src, src, src)
def helper(order, ai=True, cls="static inline", sep=True):
    d = "".join("    s32 %s;\n" % x for x in order) if sep else "    s32 %s;\n" % ", ".join(order)
    h = (cls + " void PalQuantStoreColour(RwRGBA *color, RwRGBAReal *c) {\n" + d + "\n" + conv("c->") + "\n" + CLAMP + "}\n\n")
    if ai:
        h = "#pragma push\n#pragma always_inline on\n" + h + "#pragma pop\n"
    return h
def v(order, ai=True, flt=FLOAT, cls="static inline", sep=True):
    body = ("/* The colour a leaf stands for. */\n" + helper(order, ai, cls, sep) +
            "void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {\n    RwRGBAReal c;\n" +
            ("\n" if flt is FLOAT else "") + flt + "    fn_8048D85C(&c);\n    PalQuantStoreColour(color, &c);\n}\n\n")
    return [(DAC, body), (PLC, "")] + CALLS
REPL = {"base": []}
for p in _it.permutations("rgba"):
    n = "".join(p)
    REPL["ai_" + n] = v(p)
REPL["noai_rabg"] = v("rabg", ai=False)
REPL["noai_gbar"] = v("gbar", ai=False)
REPL["air_rabg"] = v("rabg", flt=FLOATR)
REPL["air_gbar"] = v("gbar", flt=FLOATR)
# The helper at depth 3 inside fn_8048F1E4's second copy: depth 3 with size limits that stop
# fn_8048F1E4's own third copy and the third-level leaf colour.
_P0 = "#pragma inline_max_size(800)\n#pragma inline_depth(2)\nint fn_8048F1E4"
if _os.environ.get("W59R4") == "2":
    REPL = {}
    for _d in (3, 4):
        for _m in (30, 50, 75, 100, 150, 200, 300, 400, 600, 800):
            REPL["d%d_m%d" % (_d, _m)] = v("rabg") + [(_P0, "#pragma inline_max_size(%d)\n#pragma inline_depth(%d)\nint fn_8048F1E4" % (_m, _d))]
        for _t in (200, 500, 1000, 1500, 2000, 3000, 4000, 6000, 10000):
            REPL["d%d_t%d" % (_d, _t)] = v("rabg") + [(_P0, "#pragma inline_max_size(800)\n#pragma inline_max_total_size(%d)\n#pragma inline_depth(%d)\nint fn_8048F1E4" % (_t, _d))]
# One body (PalQuantLeafColour's spelling, channels declared r, a, b, g as its expansions want) and
# dead clears of g, b, a ahead of the conversions, kept for the standalone only by
# opt_dead_assignments off around its definition: there the conversions become each variable's
# second web, numbered by the later-web rule (a variable whose first definition comes last is
# numbered lowest); the expansions take their caller's pragma state, drop the clears and keep the
# declaration numbering.
_CONV = ("    r = (s32)(255.99f * c.red);\n    g = (s32)(255.99f * c.green);\n"
         "    b = (s32)(255.99f * c.blue);\n    a = (s32)(255.99f * c.alpha);\n")
def dv(decl, pre, on="#pragma opt_dead_assignments off\n", off="#pragma opt_dead_assignments reset\n", flt=FLOAT):
    b = ("/* The colour a leaf stands for. */\n" + on +
         "void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {\n    RwRGBAReal c;\n" + decl + "\n" + flt +
         "    fn_8048D85C(&c);\n" + pre + _CONV + "\n" + CLAMP + "}\n" + off + "\n")
    return [(DAC, b), (PLC, "")] + CALLS
_RABG = "    s32 r;\n    s32 a;\n    s32 b;\n    s32 g;\n"
if _os.environ.get("W59R4") == "3":
    REPL = {"dead_gba": dv(_RABG, "    g = 0;\n    b = 0;\n    a = 0;\n"),
            "dead_gba_top": dv(_RABG, ""),
            "dead_gba_line": dv(_RABG, "    g = b = a = 0;\n"),
            }
if _os.environ.get("W59R4") == "4":
    REPL = {}
    for _m in (100, 200, 300, 400, 800, 1600):
        REPL["smart_m%d" % _m] = v("rabg") + [(_P0, "#pragma inline_max_size(%d)\n#pragma inline_depth(smart)\nint fn_8048F1E4" % _m)]
        REPL["smartnoai_m%d" % _m] = v("rabg", ai=False) + [(_P0, "#pragma inline_max_size(%d)\n#pragma inline_depth(smart)\nint fn_8048F1E4" % _m)]
# The channel conversions through a one-expression static inline (its results are numbered as
# expanded-inline values, by creation, in the standalone and in every expansion alike); fn_8048F1E4's
# second copy then needs the helper one level deeper than fn_8048D85C: depth 3 with size limits.
_NM = dict(r="red", g="green", b="blue", a="alpha")
_CONVF = "/* A channel's integer. */\nstatic inline s32 PalQuantChannel(f32 x) {\n    return (s32)(255.99f * x);\n}\n\n"
def cv(decl="    s32 r, g, b, a;\n", flt=FLOAT, convf=_CONVF, call="PalQuantChannel(c.%s)"):
    conv = "".join("    %s = %s;\n" % (x, call % _NM[x]) for x in "rgba")
    b = ("/* The colour a leaf stands for. */\n" + convf +
         "void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {\n    RwRGBAReal c;\n" + decl + "\n" + flt +
         "    fn_8048D85C(&c);\n" + conv + "\n" + CLAMP + "}\n\n")
    return [(DAC, b), (PLC, "")] + CALLS
if _os.environ.get("W59R4") == "5":
    REPL = {"cv": cv()}
    for _d in (3,):
        for _m in (2, 4, 6, 8, 10, 12, 15, 20, 30, 50, 75, 100, 150, 200, 300, 400, 800):
            REPL["cv_d%d_m%d" % (_d, _m)] = cv() + [(_P0, "#pragma inline_max_size(%d)\n#pragma inline_depth(%d)\nint fn_8048F1E4" % (_m, _d))]
        for _t in (50, 100, 150, 200, 250, 300, 350, 400, 450, 500, 600, 700, 800, 1000, 1200, 1500, 2000):
            REPL["cv_d%d_t%d" % (_d, _t)] = cv() + [(_P0, "#pragma inline_max_size(800)\n#pragma inline_max_total_size(%d)\n#pragma inline_depth(%d)\nint fn_8048F1E4" % (_t, _d))]
# The channel integers in an int array (or a struct of ints): GC/2.7 splits a local aggregate of
# int (not long) members into scalars, numbered by first assignment in the standalone and in every
# expansion alike, so one body serves fn_8048DAC8 and its copies in fn_8048F1E4 and fn_8048F5D0.
def av(decl="    int q[4];\n", idx=("q[0]", "q[1]", "q[2]", "q[3]"), flt=FLOAT, order="rgba"):
    conv = "".join("    %s = (s32)(255.99f * c.%s);\n" % (idx["rgba".index(ch)], _NM[ch]) for ch in order)
    cl = CLAMP
    for ch, k in zip("rgba", idx):
        cl = cl.replace("(%s <" % ch, "(%s <" % k).replace("= %s;" % ch, "= %s;" % k)
    b = ("/* The colour a leaf stands for. */\n"
         "void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {\n    RwRGBAReal c;\n" + decl + "\n" + flt +
         "    fn_8048D85C(&c);\n" + conv + "\n" + cl + "}\n\n")
    return [(DAC, b), (PLC, "")] + CALLS
if _os.environ.get("W59R4") == "6":
    REPL = {"arr": av(), "arr_recip": av(flt=FLOATR), "arr_first": av(decl="    int q[4];\n"),
            "st": av(decl="    struct {\n        int r, g, b, a;\n    } q;\n", idx=("q.r", "q.g", "q.b", "q.a")),
            "arr_int_cast": av(), }
    REPL["arr_int_cast"] = [(o, n.replace("(s32)(255.99f", "(int)(255.99f")) for o, n in av()]
if not _W58:
    REPL = {"base": []}
