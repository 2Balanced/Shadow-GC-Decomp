"""Wave 57 (agent G4): EffectShimmerRW3::vf_0x10 (Draw): later webs. Retail colours case 1's loop
values row, col, i, vertex in that order and the ended flag after them, as later webs of
variables case 0 uses first would be numbered (wave 56 R2: a variable's later webs go above the
declared locals, grouped by variable, the latest-first-defined variable lowest). Variants: the
case loops' row/col/i/count/vertex as function-scope variables shared by both cases (and the
quad loop's counter), declared C style at the top of the switch or of the function."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
SW = "    switch (*static_cast<const s32 *>(m_params)) {\n"
TOP = "    if (!(m_flags & 1) || (m_flags & 8) || m_points == 0 || m_vertices == 0) {\n"
QUAD = "    for (int i = 0; i < 4; i++) {\n"


def shared(names, decl, where="switch", quad=False, count=True, vertex=True):
    d = DRAW
    for v in names:
        d = d.replace("for (int %s = 0;" % v, "for (%s = 0;" % v)
    if count:
        d = d.replace("int count = m_counts[0] + 1;", "count = m_counts[0] + 1;")
    if vertex:
        d = d.replace("int vertex = row *", "vertex = row *")
    if not quad:
        d = d.replace("    for (i = 0; i < 4; i++) {\n", QUAD)
    anchor = SW if where == "switch" else TOP
    d = d.replace(anchor, decl + anchor) if where == "switch" else d.replace(anchor, decl + anchor, 1)
    return [(DRAW, d)]


REPL = {
    "base": [],
    # row, col, i, count, vertex shared by case 0 and case 1, declared before the switch
    "sw_rcicv": shared(["row", "col", "i"], "    int row;\n    int col;\n    int i;\n    int count;\n    int vertex;\n"),
    "sw_rci": shared(["row", "col", "i"], "    int row;\n    int col;\n    int i;\n", count=False, vertex=False),
    "top_rcicv": shared(["row", "col", "i"], "    int row;\n    int col;\n    int i;\n    int count;\n    int vertex;\n", where="top"),
    "top_rcicv_q": shared(["row", "col", "i"], "    int i;\n    int row;\n    int col;\n    int count;\n    int vertex;\n", where="top", quad=True),
}
