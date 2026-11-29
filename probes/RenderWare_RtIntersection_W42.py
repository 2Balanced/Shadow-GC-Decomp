# Wave 42: RtIntersection fn_8047B720 (sphere-triangle): the edge test's projection and locals.
import itertools
src = open("src/RenderWare/RtIntersection.c", encoding="utf-8").read().replace("\r\n", "\n")
a = src.index("#define R5EDGETEST(p, q, r)")
b = src.index("    }\n", a) + 6
OLD = src[a:b]


def macro(lines):
    width = 98
    out = ["#define R5EDGETEST(p, q, r)"] + lines
    return "\n".join(l.ljust(width) + "\\" if i < len(out) - 1 else l for i, l in enumerate(out)) + "\n"


DECL = {"e": "RwV3d e;", "n": "RwV3d near;", "t": "f32 t;", "s": "f32 nearSq;", "p": "RwV3d proj;"}
BODY_INPLACE = ["e.x = (q).x - (p).x;", "e.y = (q).y - (p).y;", "e.z = (q).z - (p).z;",
                "t = R5DOT(e, p) / R5DOT(e, e);", "e.x *= t;", "e.y *= t;", "e.z *= t;",
                "near.x = (p).x - e.x;", "near.y = (p).y - e.y;", "near.z = (p).z - e.z;"]
BODY_PROJ = ["e.x = (q).x - (p).x;", "e.y = (q).y - (p).y;", "e.z = (q).z - (p).z;",
             "t = R5DOT(e, p) / R5DOT(e, e);", "proj.x = e.x * t;", "proj.y = e.y * t;", "proj.z = e.z * t;",
             "near.x = (p).x - proj.x;", "near.y = (p).y - proj.y;", "near.z = (p).z - proj.z;"]
TAIL = ["nearSq = R5DOT(near, near);", "if (nearSq > radiusSq && nearSq < R5DOT(near, r)) {",
        "    return 0;", "}"]
BODY_E = ["e.x = (q).x - (p).x;", "e.y = (q).y - (p).y;", "e.z = (q).z - (p).z;",
          "t = R5DOT(e, p) / R5DOT(e, e);", "e.x *= t;", "e.y *= t;", "e.z *= t;",
          "e.x = (p).x - e.x;", "e.y = (p).y - e.y;", "e.z = (p).z - e.z;"]
TAIL_E = ["nearSq = R5DOT(e, e);", "if (nearSq > radiusSq && nearSq < R5DOT(e, r)) {", "    return 0;", "}"]
BODY_PN = ["e.x = (q).x - (p).x;", "e.y = (q).y - (p).y;", "e.z = (q).z - (p).z;",
           "t = R5DOT(e, p) / R5DOT(e, e);", "near.x = e.x * t;", "near.y = e.y * t;", "near.z = e.z * t;",
           "near.x = (p).x - near.x;", "near.y = (p).y - near.y;", "near.z = (p).z - near.z;"]
BODY_TT = ["e.x = (q).x - (p).x;", "e.y = (q).y - (p).y;", "e.z = (q).z - (p).z;",
           "t = R5DOT(e, p);", "t /= R5DOT(e, e);", "proj.x = e.x * t;", "proj.y = e.y * t;", "proj.z = e.z * t;",
           "near.x = (p).x - proj.x;", "near.y = (p).y - proj.y;", "near.z = (p).z - proj.z;"]
REPL = {}
for kind, body, keys, tail in (("in", BODY_INPLACE, "ents", TAIL), ("pr", BODY_PROJ, "entsp", TAIL),
                               ("eo", BODY_E, "ets", TAIL_E), ("pn", BODY_PN, "ents", TAIL),
                               ("tt", BODY_TT, "entsp", TAIL)):
    for perm in itertools.permutations(keys):
        lines = ["    {"] + ["        " + DECL[k] for k in perm] + [""] + ["        " + l for l in body + tail] + ["    }"]
        REPL["%s_%s" % (kind, "".join(perm))] = [(OLD, macro(lines))]
FN = """static RwBool EdgeSeparates(const RwV3d *p, const RwV3d *q, const RwV3d *r, f32 radiusSq) {
DECLS
    e.x = q->x - p->x;
    e.y = q->y - p->y;
    e.z = q->z - p->z;
    t = R5DOT(e, *p) / R5DOT(e, e);
    proj.x = e.x * t;
    proj.y = e.y * t;
    proj.z = e.z * t;
    near.x = p->x - proj.x;
    near.y = p->y - proj.y;
    near.z = p->z - proj.z;
    nearSq = R5DOT(near, near);
RET
}

"""
RETS = {"r1": "    return nearSq > radiusSq && nearSq < R5DOT(near, *r);",
        "r2": "    if (nearSq > radiusSq && nearSq < R5DOT(near, *r)) {\n        return 1;\n    }\n    return 0;"}
CALLS = """    if (EdgeSeparates(&a, &b, &c, radiusSq)) {
        return 0;
    }
    if (EdgeSeparates(&b, &c, &a, radiusSq)) {
        return 0;
    }
    if (EdgeSeparates(&c, &a, &b, radiusSq)) {
        return 0;
    }
"""
OLDCALLS = "    R5EDGETEST(a, b, c)\n    R5EDGETEST(b, c, a)\n    R5EDGETEST(c, a, b)\n"
ANCH = "/* RtIntersectionSphereTriangle:"
for rk, rv in RETS.items():
    for perm in itertools.permutations("entsp"):
        decls = "".join("    " + DECL[k] + "\n" for k in perm)
        REPL["fn_%s_%s" % (rk, "".join(perm))] = [(ANCH, FN.replace("DECLS", decls + "\n").replace("RET", rv) + ANCH),
                                                   (OLDCALLS, CALLS)]
SCORE = ["fn_8047B720"]
# variables at function scope, shared by the three edge tests
FUNCDECL_ANCH = "    f32 cSq;\n\n    a.x = v0->x - sphere->center.x;"
BODY_FN = ["e.x = (q).x - (p).x;", "e.y = (q).y - (p).y;", "e.z = (q).z - (p).z;",
           "t = R5DOT(e, p) / R5DOT(e, e);", "proj.x = e.x * t;", "proj.y = e.y * t;", "proj.z = e.z * t;",
           "near.x = (p).x - proj.x;", "near.y = (p).y - proj.y;", "near.z = (p).z - proj.z;"]
for perm in itertools.permutations("entsp"):
    lines = ["    {"] + ["        " + l for l in BODY_FN + TAIL] + ["    }"]
    decls = "".join("    " + DECL[k] + "\n" for k in perm)
    REPL["fs_%s" % "".join(perm)] = [(OLD, macro(lines)), (FUNCDECL_ANCH, "    f32 cSq;\n" + decls + "\n    a.x = v0->x - sphere->center.x;")]
# statement orders of the projection and the closest point (function-scope variables, order enpst)
for pperm in itertools.permutations("xyz"):
    for nperm in itertools.permutations("xyz"):
        body = ["e.x = (q).x - (p).x;", "e.y = (q).y - (p).y;", "e.z = (q).z - (p).z;",
                "t = R5DOT(e, p) / R5DOT(e, e);"] + ["proj.%s = e.%s * t;" % (c, c) for c in pperm] + [
                "near.%s = (p).%s - proj.%s;" % (c, c, c) for c in nperm]
        lines = ["    {"] + ["        " + l for l in body + TAIL] + ["    }"]
        decls = "".join("    " + DECL[k] + "\n" for k in "enpst")
        REPL["so_%s_%s" % ("".join(pperm), "".join(nperm))] = [(OLD, macro(lines)), (FUNCDECL_ANCH, "    f32 cSq;\n" + decls + "\n    a.x = v0->x - sphere->center.x;")]
# all statement orders of the edge, the projection and the closest point, both declaration scopes
for eperm in itertools.permutations("xyz"):
    for pperm in itertools.permutations("xyz"):
        for nperm in itertools.permutations("xyz"):
            body = ["e.%s = (q).%s - (p).%s;" % (c, c, c) for c in eperm] + [
                    "t = R5DOT(e, p) / R5DOT(e, e);"] + ["proj.%s = e.%s * t;" % (c, c) for c in pperm] + [
                    "near.%s = (p).%s - proj.%s;" % (c, c, c) for c in nperm]
            decls = "".join("    " + DECL[k] + "\n" for k in "enpst")
            lines = ["    {"] + ["        " + l for l in body + TAIL] + ["    }"]
            key = "%s_%s_%s" % ("".join(eperm), "".join(pperm), "".join(nperm))
            REPL["af_" + key] = [(OLD, macro(lines)), (FUNCDECL_ANCH, "    f32 cSq;\n" + decls + "\n    a.x = v0->x - sphere->center.x;")]
            lines2 = ["    {"] + ["        " + DECL[k] for k in "epnts"] + [""] + ["        " + l for l in body + TAIL] + ["    }"]
            REPL["ab_" + key] = [(OLD, macro(lines2))]
