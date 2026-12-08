"""Wave 58 (agent G4): where Draw's optimizer temporaries come from: regions removed one at a time
(not code-preserving; build/t/np2.py splits the numbers by the compiler routine)."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]


def R(d):
    return [(DRAW, d)]


def cut(d, start, end, repl=""):
    a = d.index(start)
    b = d.index(end, a)
    return d[:a] + repl + d[b:]


C0 = "    case 0: {\n"
C1 = "    case 1: {\n"
REPL = {
    "base": R(DRAW + " "),
    "no_quad": R(cut(DRAW, "    for (int i = 0; i < 4; i++) {", "    u8 alpha")),
    "no_c0": R(cut(DRAW, "        float uEnd = u[0] + u[1];\n        float vEnd = v[0] + v[1];\n        for (int row",
                   "        break;\n    }\n    case 1: {")),
    "no_c1": R(cut(DRAW, "        float freq = twoPi", "        if (ended) {")),
    "no_c0_inner": R(cut(DRAW, "                float waveX = m_waveX[column] * scale;\n                for (int i = 0",
                         "            }\n        }\n        break;")),
    "no_c1_inner": R(cut(DRAW, "                for (int i = 0; i < 2; i++) {\n                    if (row != 0 && col == 0 && i == 0) {\n                        continue;\n                    }\n                    int count = m_counts[0] + 1;\n                    int offset",
                         "            }\n        }\n        if (ended)")),
    "no_both": R(cut(DRAW, "    switch (*static_cast<const s32 *>(m_params)) {\n    case 0: {", "    fn_804951B8(")),
}
