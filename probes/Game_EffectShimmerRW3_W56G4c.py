"""Wave 56 (agent G4): EffectShimmerRW3::vf_0x10 (Draw): retail keeps the quad loop's point index,
case 0's point offset and case 1's column in r30: one function-scope variable for them (and alpha
kept as a node), measured by the saved registers."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
AL = "    u8 alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"
C0 = _src.index("    case 0: {", _a)
C1 = _src.index("    case 1: {", _a)
CASE0 = _src[C0:C1]
FOR4 = "    for (int i = 0; i < 4; i++) {\n        int index;\n"


def c0shared(name="index"):
    c = CASE0.replace("int index = row", "int vertex = row").replace("m_vertices[index]", "m_vertices[vertex]")
    c = c.replace("int offset = column", "%s = column" % name).replace("m_points[offset]", "m_points[%s]" % name)
    return c


def mk(qdecl="    int index;\n    for (int i = 0; i < 4; i++) {\n", c0=True, alpha=None, c1col=False):
    d = DRAW.replace(FOR4, qdecl)
    if c0:
        d = d.replace(CASE0, c0shared())
    if alpha == "int":
        d = d.replace(AL, "    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n")
    if c1col:
        s = d.index("    case 1: {")
        e = d.index("        if (ended) {")
        c1 = d[s:e].replace("int column = col;", "index = col;").replace("column = m_counts[0] - col;", "index = m_counts[0] - col;")
        c1 = c1.replace("int offset = column +", "int offset = index +")
        d = d[:s] + c1 + d[e:]
    return [(DRAW, d)]


REPL = {"base": [],
        "q": mk(c0=False),
        "qc0": mk(),
        "qc0_ai": mk(alpha="int"),
        "qc0c1": mk(c1col=True),
        "qc0c1_ai": mk(c1col=True, alpha="int"),
        }
