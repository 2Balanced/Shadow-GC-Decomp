# Wave 43: the path stroke (fn_80476CF8) with `#pragma opt_propagation off` (94 rows to 66) and the
# vertex set through inline helpers (RwIm3DVertexSetPos/RGBA/U/V as functions: their arguments are
# evaluated before the stores).
import os
NL = chr(10)
SCORE = ["fn_80476CF8"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dStroke.c"), encoding="utf-8").read()
HEAD = "Rt2dPath *fn_80476CF8(Rt2dPath *path, Rt2dBrush *brush) {"
_a = _src.index(HEAD)
_b = _src.index(NL + "}" + NL, _a) + 3
OLD = _src[_a:_b]
HELPERS = """static inline void R5VertexSetPos(RwIm3DVertex *vertex, f32 x, f32 y, f32 z) {
    vertex->objVertex.x = x;
    vertex->objVertex.y = y;
    vertex->objVertex.z = z;
}

static inline void R5VertexSetRGBA(RwIm3DVertex *vertex, u8 r, u8 g, u8 b, u8 a) {
    vertex->color.red = r;
    vertex->color.green = g;
    vertex->color.blue = b;
    vertex->color.alpha = a;
}

static inline void R5VertexSetUV(RwIm3DVertex *vertex, f32 u, f32 v) {
    vertex->u = u;
    vertex->v = v;
}

"""
FLAT0 = """                vertex[0].color.red = brush->colorCache.red;
                vertex[0].color.green = brush->colorCache.green;
                vertex[0].color.blue = brush->colorCache.blue;
                vertex[0].color.alpha = brush->colorCache.alpha;
"""
FLAT1 = FLAT0.replace("vertex[0]", "vertex[1]")
assert FLAT0 in OLD and FLAT1 in OLD
SH0 = """                vertex[0].color.red = col.red;
                vertex[0].color.green = col.green;
                vertex[0].color.blue = col.blue;
                vertex[0].color.alpha = col.alpha;
"""
SH1 = SH0.replace("vertex[0]", "vertex[1]")
assert SH0 in OLD and SH1 in OLD
POS0 = """                vertex[0].objVertex.x = pos.x;
                vertex[0].objVertex.y = pos.y;
                vertex[0].objVertex.z = z;
"""
POS1 = POS0.replace("vertex[0]", "vertex[1]")
assert POS0 in OLD and POS1 in OLD
UV0 = """                vertex[0].u = uv.x;
                vertex[0].v = uv.y;
"""
UV1 = UV0.replace("vertex[0]", "vertex[1]")
assert UV0 in OLD and UV1 in OLD
def wrap(text):
    return "#pragma opt_propagation off" + NL + text + "#pragma opt_propagation reset" + NL
REPS = {
 "flat": [(FLAT0, "                R5VertexSetRGBA(&vertex[0], brush->colorCache.red, brush->colorCache.green,\n                                brush->colorCache.blue, brush->colorCache.alpha);\n"),
          (FLAT1, "                R5VertexSetRGBA(&vertex[1], brush->colorCache.red, brush->colorCache.green,\n                                brush->colorCache.blue, brush->colorCache.alpha);\n")],
 "shade": [(SH0, "                R5VertexSetRGBA(&vertex[0], col.red, col.green, col.blue, col.alpha);\n"),
           (SH1, "                R5VertexSetRGBA(&vertex[1], col.red, col.green, col.blue, col.alpha);\n")],
 "pos": [(POS0, "                R5VertexSetPos(&vertex[0], pos.x, pos.y, z);\n"),
         (POS1, "                R5VertexSetPos(&vertex[1], pos.x, pos.y, z);\n")],
 "uv": [(UV0, "                R5VertexSetUV(&vertex[0], uv.x, uv.y);\n"), (UV1, "                R5VertexSetUV(&vertex[1], uv.x, uv.y);\n")],
}
import itertools
REPL = {}
keys = list(REPS)
for n in range(0, len(keys) + 1):
    for combo in itertools.combinations(keys, n):
        for prop in ("p", "n"):
            body = OLD
            for k in combo:
                for o, nw in REPS[k]:
                    body = body.replace(o, nw)
            new = HELPERS + (wrap(body) if prop == "p" else body)
            REPL["%s_%s" % (prop, "+".join(combo) or "none")] = [(OLD, new)]
HELP2 = HELPERS + """static inline void R5VertexSetColor(RwIm3DVertex *vertex, const RwRGBA *color) {
    u8 r = color->red;
    u8 g = color->green;
    u8 b = color->blue;
    u8 a = color->alpha;

    vertex->color.red = r;
    vertex->color.green = g;
    vertex->color.blue = b;
    vertex->color.alpha = a;
}

"""
FLATS = {
 "fc": [(FLAT0, "                R5VertexSetColor(&vertex[0], &brush->colorCache);\n"), (FLAT1, "                R5VertexSetColor(&vertex[1], &brush->colorCache);\n")],
 "fl": [(FLAT0, """                {
                    u8 r = brush->colorCache.red;
                    u8 g = brush->colorCache.green;
                    u8 b = brush->colorCache.blue;
                    u8 a = brush->colorCache.alpha;

                    vertex[0].color.red = r;
                    vertex[0].color.green = g;
                    vertex[0].color.blue = b;
                    vertex[0].color.alpha = a;
                }
"""), (FLAT1, """                {
                    u8 r = brush->colorCache.red;
                    u8 g = brush->colorCache.green;
                    u8 b = brush->colorCache.blue;
                    u8 a = brush->colorCache.alpha;

                    vertex[1].color.red = r;
                    vertex[1].color.green = g;
                    vertex[1].color.blue = b;
                    vertex[1].color.alpha = a;
                }
""")],
 "frev": [(FLAT0, "                R5VertexSetRGBA(&vertex[0], brush->colorCache.red, brush->colorCache.green,\n                                brush->colorCache.blue, brush->colorCache.alpha);\n"),
          (FLAT1, "                R5VertexSetRGBA(&vertex[1], brush->colorCache.red, brush->colorCache.green,\n                                brush->colorCache.blue, brush->colorCache.alpha);\n")],
}
for fk, reps in FLATS.items():
    for sk in ("", "shade"):
        body = OLD
        for o, nw in reps:
            body = body.replace(o, nw)
        if sk:
            for o, nw in REPS["shade"]:
                body = body.replace(o, nw)
        REPL["q_%s_%s" % (fk, sk or "x")] = [(OLD, HELP2 + wrap(body))]
# p_flat with the float locals in every order (the others kept where they are)
DECL_OLD = """        f32 outer;
        f32 inner;
        RwIm3DVertex *vertex;
        s32 count;
        f32 inset;
        f32 scale;
        Rt2dPathNode *node;
        s32 i;
        const Rt2dPath *flat;
        s32 numVertex;
        f32 z;
        RwMatrix *ltm;
        f32 halfwidth;
"""
assert DECL_OLD in OLD
FL = {"o": "        f32 outer;\n", "n": "        f32 inner;\n", "s": "        f32 inset;\n", "c": "        f32 scale;\n",
      "z": "        f32 z;\n", "h": "        f32 halfwidth;\n"}
REST = """        RwIm3DVertex *vertex;
        s32 count;
        Rt2dPathNode *node;
        s32 i;
        const Rt2dPath *flat;
        s32 numVertex;
        RwMatrix *ltm;
"""
FBODY = OLD
for o, nw in REPS["flat"]:
    FBODY = FBODY.replace(o, nw)
for perm in itertools.permutations("onsczh"):
    for where in ("first", "last"):
        fl = "".join(FL[k] for k in perm)
        decl = fl + REST if where == "first" else REST + fl
        REPL["d_%s_%s" % ("".join(perm), where)] = [(OLD, HELPERS + wrap(FBODY.replace(DECL_OLD, decl)))]
# with the best float order, shapes of the side positions
BEST = FBODY.replace(DECL_OLD, "".join(FL[k] for k in "honcsz") + REST)
P0 = """                RwV2d offset;
                RwV2d pos;

                offset.x = node->normal.x * outer;
                offset.y = node->normal.y * outer;
                pos.x = node->pos.x - offset.x;
                pos.y = node->pos.y - offset.y;
                vertex[0].objVertex.x = pos.x;
                vertex[0].objVertex.y = pos.y;
                vertex[0].objVertex.z = z;
"""
P1 = P0.replace("outer", "inner").replace(" - offset", " + offset").replace("vertex[0]", "vertex[1]")
assert P0 in BEST and P1 in BEST
SIDES = {
 "direct": (lambda s, w, v: """                vertex[%d].objVertex.x = node->pos.x %s node->normal.x * %s;
                vertex[%d].objVertex.y = node->pos.y %s node->normal.y * %s;
                vertex[%d].objVertex.z = z;
""" % (v, s, w, v, s, w, v)),
 "offonly": (lambda s, w, v: """                RwV2d offset;

                offset.x = node->normal.x * %s;
                offset.y = node->normal.y * %s;
                vertex[%d].objVertex.x = node->pos.x %s offset.x;
                vertex[%d].objVertex.y = node->pos.y %s offset.y;
                vertex[%d].objVertex.z = z;
""" % (w, w, v, s, v, s, v)),
 "helper": (lambda s, w, v: """                RwV2d offset;
                RwV2d pos;

                offset.x = node->normal.x * %s;
                offset.y = node->normal.y * %s;
                pos.x = node->pos.x %s offset.x;
                pos.y = node->pos.y %s offset.y;
                R5VertexSetPos(&vertex[%d], pos.x, pos.y, z);
""" % (w, w, s, s, v)),
 "scale": (lambda s, w, v: """                RwV2d offset;
                RwV2d pos;

                offset = node->normal;
                offset.x *= %s;
                offset.y *= %s;
                pos.x = node->pos.x %s offset.x;
                pos.y = node->pos.y %s offset.y;
                vertex[%d].objVertex.x = pos.x;
                vertex[%d].objVertex.y = pos.y;
                vertex[%d].objVertex.z = z;
""" % (w, w, s, s, v, v, v)),
}
for sk, sf in SIDES.items():
    REPL["side_" + sk] = [(OLD, HELPERS + wrap(BEST.replace(P0, sf("-", "outer", 0)).replace(P1, sf("+", "inner", 1))))]
