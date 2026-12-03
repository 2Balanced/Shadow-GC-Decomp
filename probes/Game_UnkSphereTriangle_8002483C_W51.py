"""Wave 51 (agent M6): fn_80025E2C under single-function optimizer pragmas, alone and in pairs."""
SCORE = ["fn_80025E2C"]
F = 'extern "C" bool fn_80025E2C(const Vec3f *a, const Vec3f *b, const Vec3f *c, Vec3f *nearest) {'
E = '/* The same through the game\'s vector routines. */'
P = ["opt_propagation off", "opt_common_subs off", "opt_dead_assignments off", "opt_lifetimes off",
     "opt_loop_invariants off", "opt_pointer_analysis on", "opt_strength_reduction off", "peephole off",
     "scheduling off", "opt_dead_code off", "global_optimizer off"]
REPL = {"base": []}
def pr(ps):
    on = "".join("#pragma %s\n" % p for p in ps)
    off = "".join("#pragma %s reset\n" % p.rsplit(" ", 1)[0] for p in ps)
    return [(F, on + F), (E, off + E)]
for i, p in enumerate(P):
    REPL[p.replace(" ", "_")] = pr([p])
    for q in P[i + 1:i + 3] + P[:1]:
        if q != p:
            REPL[(p + "+" + q).replace(" ", "_")] = pr([p, q])
L = ["    float ma = std::max(std::max(Abs(a->x), Abs(a->y)), Abs(a->z));\n",
     "    float mb = std::max(std::max(Abs(b->x), Abs(b->y)), Abs(b->z));\n",
     "    float mc = std::max(std::max(Abs(c->x), Abs(c->y)), Abs(c->z));\n"]
ABS = "inline float Abs(float x) {\n    return x >= 0.0f ? x : -x;\n}\n"
ABSD = ABS + "inline double AbsDF(float x) {\n    return x >= 0.0f ? x : -x;\n}\n"
REPL["absdf_maxf"] = [(ABS, ABSD)] + [(l, l.replace("std::max(", "std::max<float>(").replace("Abs(", "AbsDF(")) for l in L]
ABSD2 = ABS + "inline double AbsDF(float x) {\n    return x >= 0.0f ? (double)x : -(double)x;\n}\n"
REPL["absdf2_maxf"] = [(ABS, ABSD2)] + [(l, l.replace("std::max(", "std::max<float>(").replace("Abs(", "AbsDF(")) for l in L]
def lines(f):
    return [(l, f(l)) for l in L]
REPL["fcast"] = lines(lambda l: l.replace("Abs(a->x)", "float(Abs(a->x))").replace("Abs(", "float(Abs(").replace("float(float(", "float(").replace("x)),", "x))),") )
import re as _re
def wrap(l, w):
    return _re.sub(r"Abs\((\w)->(\w)\)", lambda m: w % ("Abs(%s->%s)" % (m.group(1), m.group(2))), l)
REPL["fcast2"] = lines(lambda l: wrap(l, "float(%s)"))
REPL["ccast"] = lines(lambda l: wrap(l, "(float)%s"))
REPL["plus"] = lines(lambda l: wrap(l, "+%s"))
REPL["absconst"] = [(ABS, ABS.replace("inline float Abs", "inline const float Abs"))]
REPL["absT"] = [(ABS, "template <class T> inline T Abs(T x) {\n    return x >= 0.0f ? x : -x;\n}\n")]
REPL["absT0"] = [(ABS, "template <class T> inline T Abs(T x) {\n    return x >= 0 ? x : -x;\n}\n")]
REPL["fabsd"] = [(ABS, ABS + "inline float AbsX(float x) {\n    return x >= 0.0f ? x : -x;\n}\n")] + lines(lambda l: wrap(l, "(float)(double)%s"))
REPL["cur"] = []
T = "        float t = t0 / (t0 - t1);\n        nearest->x = c->x * Abs(t);\n        nearest->y = c->y * Abs(t);\n        nearest->z = c->z * Abs(t);\n"
SC = "inline Vec3f ScaleV(const Vec3f *v, float s) {\n    Vec3f r;\n    r.x = v->x * s;\n    r.y = v->y * s;\n    r.z = v->z * s;\n    return r;\n}\n"
REPL["scale_fn"] = [(ABS, ABS + SC), (T, "        *nearest = ScaleV(c, Abs(t0 / (t0 - t1)));\n")]
REPL["t_last"] = [(T, "        float t = t0 / (t0 - t1);\n        nearest->x = c->x * Abs(t);\n        nearest->y = c->y * Abs(t);\n        t = Abs(t);\n        nearest->z = c->z * t;\n")]
REPL["t_inl"] = [(T, "        nearest->x = c->x * Abs(t0 / (t0 - t1));\n        nearest->y = c->y * Abs(t0 / (t0 - t1));\n        nearest->z = c->z * Abs(t0 / (t0 - t1));\n")]
SCM = "#define SCALEM(o, v, s) ((o)->x = (v)->x * (s), (o)->y = (v)->y * (s), (o)->z = (v)->z * (s))\n"
REPL["t_param"] = [(ABS, ABS + "inline void ScaleTo(Vec3f *o, const Vec3f *v, float t) {\n    o->x = v->x * Abs(t);\n    o->y = v->y * Abs(t);\n    o->z = v->z * Abs(t);\n}\n"), (T, "        ScaleTo(nearest, c, t0 / (t0 - t1));\n")]
AB = "    float abx = a->x + b->x;\n    float aby = a->y + b->y;\n    float abz = a->z + b->z;\n"
ADD = "inline Vec3f AddV(const Vec3f *a, const Vec3f *b) {\n    Vec3f r;\n    r.x = a->x + b->x;\n    r.y = a->y + b->y;\n    r.z = a->z + b->z;\n    return r;\n}\n"
ADD2 = "inline Vec3f AddV(const Vec3f *a, const Vec3f *b) {\n    Vec3f r = {a->x + b->x, a->y + b->y, a->z + b->z};\n    return r;\n}\n"
U = [("dab = c->x * abx + c->y * aby + c->z * abz", "dab = c->x * ab.x + c->y * ab.y + c->z * ab.z"),
     ("(abx * mx + aby * my + abz * mz)", "(ab.x * mx + ab.y * my + ab.z * mz)")]
REPL["addv"] = [(ABS, ABS + ADD), (AB, "    Vec3f ab = AddV(a, b);\n")] + U
REPL["addv2"] = [(ABS, ABS + ADD2), (AB, "    Vec3f ab = AddV(a, b);\n")] + U
REPL["addv_ref"] = [(ABS, ABS + ADD), (AB, "    const Vec3f &ab = AddV(a, b);\n")] + U
REPL["abvec"] = [(AB, "    Vec3f ab;\n    ab.x = a->x + b->x;\n    ab.y = a->y + b->y;\n    ab.z = a->z + b->z;\n")] + U
SRC = open("src/Game/UnkSphereTriangle_8002483C.cpp").read().replace("\r\n", "\n")
FS = SRC.index('extern "C" bool fn_80025E2C(')
FE = SRC.index("/* The same through the game's vector routines. */")
BODY = SRC[FS:FE]
def vecify(body, names, vname, decl_at):
    import re as r2
    for comp, nm in zip("xyz", names):
        body = r2.sub(r"\b%s\b" % nm, "%s.%s" % (vname, comp), body)
    # first declarations "float n.x = " -> "n.x = "
    body = body.replace("float %s." % vname, "%s." % vname)
    body = body.replace(decl_at, "    Vec3f %s;\n" % vname + decl_at, 1)
    return body
B_n = vecify(BODY, ["nx", "ny", "nz"], "n", "    n.x = c->y * b->z")
B_m = vecify(BODY, ["mx", "my", "mz"], "m", "    m.x = c->y * n")
B_nm = vecify(B_n, ["mx", "my", "mz"], "m", "    m.x = c->y * n.z")
REPL["nvec"] = [(BODY, B_n)]
REPL["mvec"] = [(BODY, vecify(BODY, ["mx", "my", "mz"], "m", "    m.x = c->y * nz"))]
REPL["nmvec"] = [(BODY, B_nm)]
import itertools as _it
M3 = "    float mx = c->y * n.z - c->z * n.y;\n    float my = c->z * n.x - c->x * n.z;\n    float mz = c->x * n.y - c->y * n.x;\n"
EQ = {"x": "c->y * n.z - c->z * n.y", "y": "c->z * n.x - c->x * n.z", "z": "c->x * n.y - c->y * n.x"}
for perm in _it.permutations("xyz"):
    decl = "".join("    float m%s;\n" % k for k in perm)
    REPL["mdecl_" + "".join(perm)] = [(M3, decl + "".join("    m%s = %s;\n" % (k, EQ[k]) for k in "xyz"))]
    REPL["morder_" + "".join(perm)] = [(M3, "".join("    float m%s = %s;\n" % (k, EQ[k]) for k in perm))]
NV = "    Vec3f n;\n"
for perm in _it.permutations("xyz"):
    REPL["mtop_" + "".join(perm)] = [(NV, NV + "".join("    float m%s;\n" % k for k in perm)), (M3, "".join("    m%s = %s;\n" % (k, EQ[k]) for k in "xyz"))]
