"""Wave 58 (agent G4): EffectShimmerRW3::vf_0x10 (Draw): spellings meant to leave the code alone,
each measured for its @N cost (parse gap / optimizer gap) on top of wave 57's 'top' shape (loop
counters row, col, i, count, vertex declared at the top; macro source: parse +1, opt +8)."""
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


T = top_vars(DRAW)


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
        assert old in part, old
        part = part.replace(old, new)
    return d[:lo] + part + d[hi:]


def R(d):
    return [(DRAW, d)]


def quadw(d):
    QEND = "        m_quad[i].v = (v[1] - v[0]) * (qy / rect.h) + v[0];\n    }\n"
    return sub(d, [(QUAD, "    int q = 0;\n    while (q < 4) {\n"),
                   (QEND, QEND.replace("    }\n", "        q++;\n    }\n")),
                   ("switch (i) {", "switch (q) {"), ("m_quad[i].", "m_quad[q].")])


def roww(d, case):
    """The case's row loop as while (row declared at the top)."""
    c0 = d.index("    case 0: {")
    c1 = d.index("    case 1: {")
    e = d.index("        if (ended) {") if case == 1 else None
    lo, hi = (c0, c1) if case == 0 else (c1, e)
    part = d[lo:hi]
    part = part.replace("        for (row = 0; row < m_counts[1]; row++) {\n",
                        "        row = 0;\n        while (row < m_counts[1]) {\n")
    k = part.rindex("        }\n")
    part = part[:k] + "            row++;\n        }\n" + part[k + 10:]
    return d[:lo] + part + d[hi:]


def colw(d, case):
    c0 = d.index("    case 0: {")
    c1 = d.index("    case 1: {")
    e = d.index("        if (ended) {")
    lo, hi = (c0, c1) if case == 0 else (c1, e)
    part = d[lo:hi]
    part = part.replace("            for (col = 0; col < m_counts[0] + 1; col++) {\n",
                        "            col = 0;\n            while (col < m_counts[0] + 1) {\n")
    k = part.rindex("            }\n        }\n")
    part = part[:k] + "                col++;\n            }\n        }\n" + part[k + 24:]
    return d[:lo] + part + d[hi:]


TOPOR = ("    if (!(m_flags & 1) || (m_flags & 8) || m_points == 0 || m_vertices == 0) {\n"
         "        return;\n    }\n")
TOPIFS = ("    if (!(m_flags & 1)) {\n        return;\n    }\n    if (m_flags & 8) {\n        return;\n    }\n"
          "    if (m_points == 0) {\n        return;\n    }\n    if (m_vertices == 0) {\n        return;\n    }\n")
NF = ("    if (position.z < nearPlane) {\n        return;\n    }\n"
      "    if (position.z > farPlane) {\n        return;\n    }\n")
NFOR = "    if (position.z < nearPlane || position.z > farPlane) {\n        return;\n    }\n"
COLIF = ("                if (row % 2 != 0) {\n"
         "                    column = m_counts[0] - col;\n"
         "                } else {\n"
         "                    column = col;\n"
         "                }\n")
COLCE = "                column = row % 2 != 0 ? m_counts[0] - col : col;\n"
CONT = ("                    if (row != 0 && col == 0 && i == 0) {\n"
        "                        continue;\n"
        "                    }\n")
ENDED = "        if (ended) {\n            m_flags &= ~1;\n            return;\n        }\n        break;\n"

REPL = {
    "top": R(T),
    "quadw": R(quadw(T)),
    "r0w": R(roww(T, 0)),
    "r1w": R(roww(T, 1)),
    "c0w": R(colw(T, 0)),
    "c1w": R(colw(T, 1)),
    "topifs": R(sub(T, [(TOPOR, TOPIFS)])),
    "nfor": R(sub(T, [(NF, NFOR)])),
    "colce0": R(sub(T, [(COLIF.replace("column =", "int column =", 0), COLCE)], 0)) if False else None,
}
del REPL["colce0"]
_cif0 = "                int column;\n" + COLIF
REPL["colce0"] = R(sub(T, [(_cif0, "                int column = row % 2 != 0 ? m_counts[0] - col : col;\n")], 0))
REPL["colce1"] = R(sub(T, [(_cif0, "                int column = row % 2 != 0 ? m_counts[0] - col : col;\n")], 1))
REPL["cont_nest0"] = R(sub(T, [(CONT, "                    if (row != 0) {\n                        if (col == 0 && i == 0) {\n                            continue;\n                        }\n                    }\n")], 0))
REPL["cont_or0"] = R(sub(T, [(CONT, "                    if (!(row == 0 || col != 0 || i != 0)) {\n                        continue;\n                    }\n")], 0))
REPL["ended_else"] = R(sub(T, [(ENDED, "        if (ended) {\n            m_flags &= ~1;\n            return;\n        } else {\n            break;\n        }\n")]))
