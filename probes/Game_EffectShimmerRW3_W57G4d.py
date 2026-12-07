"""Wave 57 (agent G4): EffectShimmerRW3::vf_0x10 (Draw) on the source whose saved GPRs are all
retail's (W57G4c 'ai_rinl2', 189 rows: row/col/i/count/vertex shared by both cases and declared at
the top, alpha an int, the raster read through an inline). The saved floats: the same lever for
the case loops' float locals (shared, so case 1's are later webs) and C-style declaration orders."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
TOP = "    if (!(m_flags & 1) || (m_flags & 8) || m_points == 0 || m_vertices == 0) {\n"
QUAD = "    for (int i = 0; i < 4; i++) {\n"
AL = "    u8 alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"
RA = "    RwRaster *raster = ManagerFields(dynamic_cast<EffectManagerRW3 *>(m_manager))->m_raster;\n"
RINL2 = ("/* The manager's raster copy. */\n"
         "static inline RwRaster *ManagerRaster(EffectManagerRW3 *manager) {\n"
         "    return reinterpret_cast<UnkManagerRW3Fields_804329C4 *>(manager)->m_raster;\n"
         "}\n\n")
INTS = "    int row;\n    int col;\n    int i;\n    int count;\n    int vertex;\n"


def air(d, ints=INTS):
    for v in ("row", "col", "i"):
        d = d.replace("for (int %s = 0;" % v, "for (%s = 0;" % v)
    d = d.replace("int count = m_counts[0] + 1;", "count = m_counts[0] + 1;")
    d = d.replace("int vertex = row *", "vertex = row *")
    d = d.replace("    for (i = 0; i < 4; i++) {\n", QUAD)
    d = d.replace(AL, "    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n")
    d = d.replace(RA, "    RwRaster *raster = ManagerRaster(dynamic_cast<EffectManagerRW3 *>(m_manager));\n")
    return d.replace(TOP, ints + TOP, 1)


BASE = air(DRAW)
_c0 = BASE.index("    case 0: {")
_c1 = BASE.index("    case 1: {")
_end = BASE.index("        if (ended) {")


def share(names, decl, d=None, cases=(0, 1)):
    """Declare `names` at the top (decl text) and drop their declarations in the given cases."""
    d = d or BASE
    c0 = d.index("    case 0: {")
    c1 = d.index("    case 1: {")
    e = d.index("        if (ended) {")
    parts = [d[:c0], d[c0:c1], d[c1:e], d[e:]]
    for k, idx in ((0, 1), (1, 2)):
        if k not in cases:
            continue
        p = parts[idx]
        for n in names:
            p = p.replace("float %s = " % n, "%s = " % n)
            p = p.replace("float %s;" % n, "")
        parts[idx] = p
    d = "".join(parts)
    return d.replace(TOP, decl + TOP, 1)


def R(d, pre=RINL2):
    return [(DRAW, d), ("#pragma pool_data on\nvoid EffectShimmerRW3::vf_0x10() {",
                        pre + "#pragma pool_data on\nvoid EffectShimmerRW3::vf_0x10() {")]


FL = lambda *n: "".join("    float %s;\n" % x for x in n)

REPL = {
    "air": R(BASE),
    "ends": R(share(["uEnd", "vEnd"], FL("uEnd", "vEnd"))),
    "pts": R(share(["fx", "fy", "px", "py", "falloff"], FL("fx", "fy", "px", "py", "falloff"))),
    "pts_ends": R(share(["fx", "fy", "px", "py", "falloff", "uEnd", "vEnd"],
                        FL("uEnd", "vEnd", "fx", "fy", "px", "py", "falloff"))),
}

UR = "    float uRange = u[1] - u[0];\n"
REPL["air_ur"] = R(BASE.replace(UR, "").replace("uRange * (", "(u[1] - u[0]) * ("))

# C-style: case 1's outer floats declared at the top of the function (limit first), so that
# nearPlane/farPlane (declared later) are numbered below them; uRange in place.
AUR = BASE.replace(UR, "").replace("uRange * (", "(u[1] - u[0]) * (")


def c1top(names, d=AUR):
    c1 = d.index("    case 1: {")
    e = d.index("        if (ended) {")
    p = d[c1:e]
    for n in names:
        p = p.replace("float %s = " % n, "%s = " % n)
    d = d[:c1] + p + d[e:]
    return d.replace(TOP, FL(*names) + TOP, 1)


REPL["c1_ldfp"] = R(c1top(["limit", "distance", "freq", "phase", "uEnd", "vEnd"]))
REPL["c1_lfp"] = R(c1top(["limit", "freq", "phase", "uEnd", "vEnd"]))
REPL["c1_fplue"] = R(c1top(["freq", "phase", "limit", "uEnd", "vEnd"]))

NF = "    float nearPlane = camera->nearPlane;\n    float farPlane = camera->farPlane;\n"
REPL["nf_swap"] = R(AUR.replace(NF, "    float farPlane = camera->farPlane;\n    float nearPlane = camera->nearPlane;\n"))
REPL["nf_late"] = R(AUR.replace(NF, "    float nearPlane;\n    float farPlane;\n    nearPlane = camera->nearPlane;\n    farPlane = camera->farPlane;\n"))


def ctop(order, d=AUR):
    """Every float of `order` declared at the top of the function in that order (C style), their
    in-place declarations turned into assignments (case 0 keeps its own uEnd/vEnd)."""
    c1 = d.index("    case 1: {")
    pre, post = d[:c1], d[c1:]
    for n in order:
        if n in ("uEnd", "vEnd", "freq", "phase", "limit", "distance"):
            post = post.replace("float %s = " % n, "%s = " % n, 1)
        else:
            pre = pre.replace("float %s = " % n, "%s = " % n, 1)
    d = pre + post
    return d.replace(TOP, FL(*order) + TOP, 1)


REPL["ct1"] = R(ctop(["screenWidth", "screenHeight", "nearZ", "scale", "z", "twoPi", "limit", "distance",
                      "freq", "phase", "uEnd", "vEnd", "farPlane", "nearPlane"]))
REPL["ct2"] = R(ctop(["screenWidth", "screenHeight", "nearZ", "scale", "z", "twoPi", "limit", "distance",
                      "freq", "phase", "uEnd", "vEnd", "nearPlane", "farPlane"]))
REPL["ct3"] = R(ctop(["screenWidth", "screenHeight", "nearZ", "scale", "z", "twoPi", "limit",
                      "freq", "phase", "uEnd", "vEnd", "farPlane", "nearPlane"]))
