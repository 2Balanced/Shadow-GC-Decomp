"""Wave 58 (agent G4): EffectShimmerRW3::vf_0x10 (Draw): named locals for values the optimizer
would otherwise hold in temporaries (IroCSE/IroLinearForm make most of Draw's back-end @N names),
each on top of the 'top' shape with the quad loop as `while` (parse 0, optimizer +7)."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
TOP = "    if (!(m_flags & 1) || (m_flags & 8) || m_points == 0 || m_vertices == 0) {\n"
QUAD = "    for (int i = 0; i < 4; i++) {\n"


def top_vars(d, names=("row", "col", "i", "count", "vertex")):
    for v in ("row", "col", "i"):
        if v in names:
            d = d.replace("for (int %s = 0;" % v, "for (%s = 0;" % v)
    if "count" in names:
        d = d.replace("int count = m_counts[0] + 1;", "count = m_counts[0] + 1;")
    if "vertex" in names:
        d = d.replace("int vertex = row *", "vertex = row *")
    d = d.replace("    for (i = 0; i < 4; i++) {\n", QUAD)
    return d.replace(TOP, "".join("    int %s;\n" % n for n in names) + TOP, 1)


def sub(d, pairs, case=None):
    if case is None:
        lo, hi = 0, len(d)
    else:
        c0 = d.index("    case 0: {")
        c1 = d.index("    case 1: {")
        e = d.index("    fn_804951B8(")
        lo, hi = (c0, c1) if case == 0 else (c1, e)
    part = d[lo:hi]
    for old, new in pairs:
        assert old in part, (old, case)
        part = part.replace(old, new)
    return d[:lo] + part + d[hi:]


def quadw(d):
    QEND = "        m_quad[i].v = (v[1] - v[0]) * (qy / rect.h) + v[0];\n    }\n"
    return sub(d, [(QUAD, "    int q = 0;\n    while (q < 4) {\n"),
                   (QEND, QEND.replace("    }\n", "        q++;\n    }\n")),
                   ("switch (i) {", "switch (q) {"), ("m_quad[i].", "m_quad[q].")])


def R(d):
    return [(DRAW, d)]


B = quadw(top_vars(DRAW))
REPL = {"tq": R(B)}
# case 0: the wave's row
REPL["c0_y"] = R(sub(B, [("                    index = column + count * (row + i);\n",
                          "                    int y = row + i;\n                    index = column + count * y;\n"),
                         ("m_waveY[row + i]", "m_waveY[y]")], 0))
REPL["c1_y"] = R(sub(B, [("                    int offset = column + count * (row + i);\n",
                          "                    int y = row + i;\n                    int offset = column + count * y;\n")], 1))
# the grid point's x read once
REPL["c0_px"] = R(sub(B, [("                    float fx = m_points[index].x / (0.5f * field_0x110.x);\n",
                           "                    float pointX = m_points[index].x;\n                    float fx = pointX / (0.5f * field_0x110.x);\n"),
                          ("                    float px = scale * m_points[index].x + screen[0];\n",
                           "                    float px = scale * pointX + screen[0];\n")], 0))
REPL["c0_half"] = R(sub(B, [("                    float fx = m_points[index].x / (0.5f * field_0x110.x);\n"
                             "                    float fy = m_points[index].y / (0.5f * field_0x110.y);\n",
                             "                    float halfX = 0.5f * field_0x110.x;\n                    float halfY = 0.5f * field_0x110.y;\n"
                             "                    float fx = m_points[index].x / halfX;\n"
                             "                    float fy = m_points[index].y / halfY;\n")], 0))
REPL["c0_fall"] = R(sub(B, [("                    float falloff = (1.0f - fx * fx) * (1.0f - fy * fy);\n",
                             "                    float falloffX = 1.0f - fx * fx;\n                    float falloffY = 1.0f - fy * fy;\n"
                             "                    float falloff = falloffX * falloffY;\n")], 0))
REPL["c0_cnt2"] = R(sub(B, [("vertex = row * (count * 2) + col * 2 + i - row;",
                             "vertex = row * (count + count) + col * 2 + i - row;")], 0))
REPL["vrange"] = R(sub(B, [("    float uRange = u[1] - u[0];\n", "    float uRange = u[1] - u[0];\n    float vRange = v[1] - v[0];\n"),
                           ("(v[1] - v[0]) *", "vRange *")]))
REPL["c1_fallxy"] = R(sub(B, [("                    float falloff = falloffX * falloffY;\n", "")], 1).replace(
    "falloff * (falloffY *", "falloffX * falloffY * (falloffY *"))
REPL["c0_wy"] = R(sub(B, [("falloff * (waveY * scale) + px", "falloff * (m_waveY[row + i] * scale) + px"),
                          ("                    float waveY = m_waveY[row + i];\n", "")], 0))

# uRange / vRange as locals or in place (retail computes both before the quad loop, f31 and f29)
UR = "    float uRange = u[1] - u[0];\n"
_both = sub(B, [(UR, UR + "    float vRange = v[1] - v[0];\n"), ("(v[1] - v[0]) *", "vRange *")])
REPL["ur_in"] = R(sub(B, [(UR, ""), ("uRange * (", "(u[1] - u[0]) * (")]))
REPL["vr_first"] = R(sub(B, [(UR, "    float vRange = v[1] - v[0];\n" + UR), ("(v[1] - v[0]) *", "vRange *")]))
REPL["vr_only"] = R(sub(B, [(UR, "    float vRange = v[1] - v[0];\n"), ("uRange * (", "(u[1] - u[0]) * ("), ("(v[1] - v[0]) *", "vRange *")]))
# vRange used only in the cases (the quad loop in place) and the other way round
_c = B.index("    u8 alpha")
REPL["vr_cases"] = R(B[:_c].replace(UR, UR + "    float vRange = v[1] - v[0];\n") + B[_c:].replace("(v[1] - v[0]) *", "vRange *"))
REPL["vr_quad"] = R(B[:_c].replace(UR, UR + "    float vRange = v[1] - v[0];\n").replace("(v[1] - v[0]) *", "vRange *") + B[_c:])

# the manager's raster without the ManagerFields inline (retail's manager class has the member)
RA = "    RwRaster *raster = ManagerFields(dynamic_cast<EffectManagerRW3 *>(m_manager))->m_raster;\n"
RAC = ("    RwRaster *raster = reinterpret_cast<UnkManagerRW3Fields_804329C4 *>(\n"
       "        dynamic_cast<EffectManagerRW3 *>(m_manager))->m_raster;\n")
T0 = top_vars(DRAW)
_vr = lambda d: sub(d, [(UR, UR + "    float vRange = v[1] - v[0];\n"), ("(v[1] - v[0]) *", "vRange *")])
REPL["t_nomf"] = R(sub(T0, [(RA, RAC)]))
REPL["t_vr"] = R(_vr(T0))
REPL["t_vr_nomf"] = R(sub(_vr(T0), [(RA, RAC)]))
REPL["tq_vr_nomf"] = R(sub(_vr(B), [(RA, RAC)]))
