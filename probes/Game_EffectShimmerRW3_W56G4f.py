"""Wave 56 (agent G4): EffectShimmerRW3::vf_0x10 (Draw) on the if/else-column source (W56G4e 'C'):
retail keeps the quad loop's point index, case 0's point offset and case 1's column in r30; one
function-scope variable for all three would be one node. Variants of which uses share it."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
ODD = "            int odd = row % 2;\n"
COL_A = ("                int column = col;\n"
         "                if (odd != 0) {\n"
         "                    column = m_counts[0] - col;\n"
         "                }\n")
COL_C = ("                int column;\n"
         "                if (row % 2 != 0) {\n"
         "                    column = m_counts[0] - col;\n"
         "                } else {\n"
         "                    column = col;\n"
         "                }\n")
AL = "    u8 alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"
FOR4 = "    for (int i = 0; i < 4; i++) {\n        int index;\n"
BASE = DRAW.replace(ODD, "").replace(COL_A, COL_C)


def cases(d):
    c0 = d.index("    case 0: {")
    c1 = d.index("    case 1: {")
    e = d.index("        if (ended) {")
    return d[:c0], d[c0:c1], d[c1:e], d[e:]


def mk(top="    int index;\n", where=FOR4, c0=True, c1=True, alpha=None):
    d = BASE.replace(FOR4, "    for (int i = 0; i < 4; i++) {\n")
    d = d.replace(where if where != FOR4 else "    for (int i = 0; i < 4; i++) {\n", top + (where if where != FOR4 else "    for (int i = 0; i < 4; i++) {\n"), 1)
    h, k0, k1, t = cases(d)
    if c0:
        k0 = k0.replace("int index = row", "int vertex = row").replace("m_vertices[index]", "m_vertices[vertex]")
        k0 = k0.replace("int offset = column", "index = column").replace("m_points[offset]", "m_points[index]")
    if c1:
        k1 = k1.replace("int index = row", "int vertex = row").replace("m_vertices[index]", "m_vertices[vertex]")
        k1 = k1.replace(COL_C, COL_C.replace("int column;\n", "").replace("column =", "index ="))
        k1 = k1.replace("int offset = column +", "int offset = index +")
    d = h + k0 + k1 + t
    if alpha == "int":
        d = d.replace(AL, "    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n")
    return [(DRAW, d)]


REPL = {
    "C": [(DRAW, BASE)],
    "s01": mk(c1=False),
    "s012": mk(),
    "s02": mk(c0=False),
    "s012_a": mk(alpha="int"),
}
