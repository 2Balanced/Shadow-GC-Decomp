"""Wave 58 (agent G4): EffectShimmerRW3::vf_0x10 (Draw): combinations of number-moving knobs that
reach retail's @N count, ranked by rows. From the macro source retail needs one label fewer (a
`for` as `while`: parse -1, optimizer -1) and optimizer -3 in all: vRange as a local (-8, the
sibling screen shimmer's Draw has uRange and vRange), the raster read without ManagerFields (-3),
each variable shared by both cases (declared once at the top, C style like the sibling: +1)."""
import os
import itertools

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
TOP = "    if (!(m_flags & 1) || (m_flags & 8) || m_points == 0 || m_vertices == 0) {\n"
QUAD = "    for (int i = 0; i < 4; i++) {\n"
UR = "    float uRange = u[1] - u[0];\n"
RA = "    RwRaster *raster = ManagerFields(dynamic_cast<EffectManagerRW3 *>(m_manager))->m_raster;\n"
RAC = ("    RwRaster *raster = reinterpret_cast<UnkManagerRW3Fields_804329C4 *>(\n"
       "        dynamic_cast<EffectManagerRW3 *>(m_manager))->m_raster;\n")
AL = "    u8 alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"
ALI = "    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"


def parts(d):
    c0 = d.index("    case 0: {")
    c1 = d.index("    case 1: {")
    e = d.index("    fn_804951B8(")
    return d[:c0], d[c0:c1], d[c1:e], d[e:]


INTS = ("row", "col", "i", "count", "vertex", "column")
FLOATS = ("uEnd", "vEnd", "fx", "fy", "px", "py", "falloff")


def shared(d, names, iq=False, idx1=False):
    """Declare `names` once at the top (C style) and assign them in both cases."""
    pre, c0, c1, post = parts(d)
    decl = []
    for n in names:
        if n in ("row", "col", "i"):
            c0 = c0.replace("for (int %s = 0;" % n, "for (%s = 0;" % n)
            c1 = c1.replace("for (int %s = 0;" % n, "for (%s = 0;" % n)
            decl.append("    int %s;\n" % n)
        elif n in ("count", "vertex"):
            c0 = c0.replace("int %s = " % n, "%s = " % n)
            c1 = c1.replace("int %s = " % n, "%s = " % n)
            decl.append("    int %s;\n" % n)
        elif n == "column":
            c0 = c0.replace("                int column;\n", "")
            c1 = c1.replace("                int column;\n", "")
            decl.append("    int column;\n")
        else:
            c0 = c0.replace("float %s = " % n, "%s = " % n)
            c1 = c1.replace("float %s = " % n, "%s = " % n)
            decl.append("    float %s;\n" % n)
    if iq:
        pre = pre.replace(QUAD, "    for (i = 0; i < 4; i++) {\n")
    if idx1:
        c1 = c1.replace("int offset = ", "index = ").replace("m_points[offset]", "m_points[index]")
    d = pre + c0 + c1 + post
    return d.replace(TOP, "".join(decl) + TOP, 1)


def quadw(d):
    QEND = "        m_quad[i].v = (v[1] - v[0]) * (qy / rect.h) + v[0];\n    }\n"
    QE2 = "        m_quad[i].v = vRange * (qy / rect.h) + v[0];\n    }\n"
    qe = QEND if QEND in d else QE2
    hdr = QUAD if QUAD in d else "    for (i = 0; i < 4; i++) {\n"
    newh = "    int q = 0;\n    while (q < 4) {\n" if hdr == QUAD else "    i = 0;\n    while (i < 4) {\n"
    d = d.replace(hdr, newh).replace(qe, qe.replace("    }\n", "        %s++;\n    }\n" % ("q" if hdr == QUAD else "i")))
    if hdr == QUAD:
        d = d.replace("switch (i) {", "switch (q) {").replace("m_quad[i].", "m_quad[q].")
    return d


def loopw(d, case, which):
    pre, c0, c1, post = parts(d)
    p = c0 if case == 0 else c1
    if which == "row":
        hdr = [l for l in p.split("\n") if "for (" in l and "row = 0" in l][0] + "\n"
        decl = "int " if "int row" in hdr else ""
        p = p.replace(hdr, "        %srow = 0;\n        while (row < m_counts[1]) {\n" % decl)
        k = p.rindex("        }\n        ") if case == 0 else p.rindex("        }\n        if (ended)")
        p = p[:k] + "            row++;\n        }\n" + p[k + 10:]
    if case == 0:
        c0 = p
    else:
        c1 = p
    return pre + c0 + c1 + post


def vr(d):
    return d.replace(UR, UR + "    float vRange = v[1] - v[0];\n").replace("(v[1] - v[0]) *", "vRange *")


def R(d):
    return [(DRAW, d)]


REPL = {}
EXTRA = ("column", "iq", "idx1", "uEnd", "vEnd", "fx", "fy", "px", "py", "falloff")
TOP5 = ("row", "col", "i", "count", "vertex")
for ex in EXTRA:
    for al in (0, 1):
        names = TOP5 + ((ex,) if ex in INTS + FLOATS else ())
        d = shared(vr(DRAW), names, iq=(ex == "iq"), idx1=(ex == "idx1"))
        d = quadw(d)
        if al:
            d = d.replace(AL, ALI)
        REPL["v1_%s_a%d" % (ex, al)] = R(d)
