"""Wave 56 (agent G4): EffectShimmerRW3::vf_0x10 (Draw) as kept at the end of wave 56 (row parity
as an if/else on `row % 2`, one function-scope point index for the quad loop and case 0), and
the wave's last single levers on it: the case-1 column through the shared index (W56G4f s012),
the column as `int column = col; if (row % 2 != 0) ...` (colB) or a conditional expression (colD)
in both cases."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
COL1 = ("                int column;\n"
        "                if (row % 2 != 0) {\n"
        "                    column = m_counts[0] - col;\n"
        "                } else {\n"
        "                    column = col;\n"
        "                }\n")
_c1 = DRAW.index("    case 1: {")
_s012 = DRAW[:_c1] + DRAW[_c1:].replace(COL1, COL1.replace("int column;\n", "").replace("column =", "index =")).replace(
    "int offset = column +", "int offset = index +")

COL_B = ("                int column = col;\n"
         "                if (row % 2 != 0) {\n"
         "                    column = m_counts[0] - col;\n"
         "                }\n")
COL_D = "                int column = row % 2 != 0 ? m_counts[0] - col : col;\n"

REPL = {
    "base": [],
    "s012": [(DRAW, _s012)],
    "colB": [(DRAW, DRAW.replace(COL1, COL_B))],
    "colD": [(DRAW, DRAW.replace(COL1, COL_D))],
}
