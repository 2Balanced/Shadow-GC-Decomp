# Wave 43: RtIntersectionSphereTriangle (fn_8047B720): the vector products through inline functions
# (RwV3dDotProduct, a squared length), in the sphere test only or in the whole file, and the edge
# test as an inline function too.
import os, re
SCORE = ["fn_8047B720", "fn_8047BDD0"]
BS = chr(92)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RtIntersection.c"), encoding="utf-8").read()
DOTDEF = "#define R5DOT(a, b) ((a).x * (b).x + (a).y * (b).y + (a).z * (b).z)"
assert DOTDEF in _src
INL = """static inline f32 R5Dot(const RwV3d *a, const RwV3d *b) {
    return a->x * b->x + a->y * b->y + a->z * b->z;
}
#define R5DOT(a, b) R5Dot(&(a), &(b))"""
LSQ_A = _src.index("#define R5LENGTHSQ(len, v)")
LSQ_B = _src.index("#define R5DOT(a, b)")
LSQOLD = _src[LSQ_A:LSQ_B]
LSQNEW = """static inline f32 R5LengthSq(const RwV3d *v) {
    RwV3d sq;

    sq.x = v->x * v->x;
    sq.y = v->y * v->y;
    sq.z = v->z * v->z;
    return sq.x + sq.y + sq.z;
}
#define R5LENGTHSQ(len, v) (len) = R5LengthSq(&(v));

"""
REPL = {
    "dot": [(DOTDEF, INL)],
    "lsq": [(LSQOLD, LSQNEW)],
    "both": [(DOTDEF, INL), (LSQOLD, LSQNEW)],
}
# the inline dot product in the sphere test only, by group of uses
INLONLY = """static inline f32 R5Dot(const RwV3d *a, const RwV3d *b) {
    return a->x * b->x + a->y * b->y + a->z * b->z;
}
""" + DOTDEF
FA = _src.index("RwBool fn_8047B720(")
FB = _src.index("/* An axis-aligned bounding box", FA)
FN = _src[FA:FB]
EA = _src.index("#define R5EDGETEST(p, q, r)")
EB = _src.index("/* RtIntersectionSphereTriangle:", EA)
EDGE = _src[EA:EB]
def inl(txt):
    return re.sub(r"R5DOT\(([^,()]+(?:\([^()]*\))?[^,()]*), ([^()]+?)\)", lambda m: "R5Dot(&(%s), &(%s))" % (m.group(1).strip(), m.group(2).strip()), txt)
for gk in ("edge", "fn", "edgefn"):
    for lk in ("l0", "l1"):
        rep = [(DOTDEF, INLONLY)]
        if "edge" in gk:
            rep.append((EDGE, inl(EDGE)))
        if "fn" in gk:
            rep.append((FN, inl(FN)))
        if lk == "l1":
            rep.append((LSQOLD, LSQNEW))
        REPL["g_%s_%s" % (gk, lk)] = rep
# the pragmas around the sphere test, with and without the inline helpers
FN_SPAN = FN[:FN.rindex("}") + 1]
PR = {"cse": ("opt_common_subs", "off"), "licm": ("opt_loop_invariants", "off"), "life": ("opt_lifetimes", "off"),
      "prop": ("opt_propagation", "off"), "ptr": ("opt_pointer_analysis", "on"), "sr": ("opt_strength_reduction", "off"),
      "dead": ("opt_dead_assignments", "off")}
for pk, (pn, pv) in PR.items():
    wrapped = "#pragma %s %s\n" % (pn, pv) + FN_SPAN + "\n#pragma %s reset" % pn
    REPL["pr_%s" % pk] = [(FN_SPAN, wrapped)]
    REPL["pr_%s_inl" % pk] = [(DOTDEF, INLONLY), (FN_SPAN, "#pragma %s %s\n" % (pn, pv) + inl(FN_SPAN) + "\n#pragma %s reset" % pn), (LSQOLD, LSQNEW)]
    REPL["pr_%s_edge" % pk] = [(DOTDEF, INLONLY), (EDGE, inl(EDGE)), (FN_SPAN, wrapped)]
