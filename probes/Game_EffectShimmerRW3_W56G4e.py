"""Wave 56 (agent G4): EffectShimmerRW3::vf_0x10 (Draw): retail's push order says the row parity
is not a declared local (it is coloured right after the case-1 locals, as a hoisted temporary
would be): `row % 2` written in the column loop, in both cases, with alpha and C-style floats."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
NEAR = "    float nearPlane = camera->nearPlane;\n"
AL = "    u8 alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"
ODD = "            int odd = row % 2;\n"
COL_A = ("                int column = col;\n"
         "                if (odd != 0) {\n"
         "                    column = m_counts[0] - col;\n"
         "                }\n")
COL_B = ("                int column = col;\n"
         "                if (row % 2 != 0) {\n"
         "                    column = m_counts[0] - col;\n"
         "                }\n")
COL_C = ("                int column;\n"
         "                if (row % 2 != 0) {\n"
         "                    column = m_counts[0] - col;\n"
         "                } else {\n"
         "                    column = col;\n"
         "                }\n")
COL_D = ("                int column = row % 2 != 0 ? m_counts[0] - col : col;\n")
DECL = {
    "screenWidth": "    float screenWidth = rect.w;", "screenHeight": "    float screenHeight = rect.h;",
    "scale": "    float scale = 1.0f / position.z;", "z": "    float z = farPlane",
    "twoPi": "    float twoPi = 2.0f", "freq": "        float freq = twoPi", "phase": "        float phase = twoPi",
    "limit": "        float limit = (s32)", "distance": "                    float distance = fn_8000FEE4",
    "uRange": "    float uRange = u[1]",
}
ALLF = ["screenWidth", "screenHeight", "scale", "z", "twoPi", "limit", "distance", "freq", "phase"]


def mk(col=COL_B, floats=(), alpha=False):
    d = DRAW
    assert d.count(ODD) == 2 and d.count(COL_A) == 2
    if col is not None:
        d = d.replace(ODD, "").replace(COL_A, col)
    for n in floats:
        t = DECL[n]
        d = d.replace(t, t.replace("float ", "", 1), 1)
    if floats:
        d = d.replace(NEAR, "".join("    float %s;\n" % n for n in floats) + NEAR, 1)
    if alpha:
        d = d.replace(AL, "    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n")
    return [(DRAW, d)]


REPL = {
    "base": [],
    "B": mk(COL_B), "C": mk(COL_C), "D": mk(COL_D),
    "B_a": mk(COL_B, alpha=True), "C_a": mk(COL_C, alpha=True),
    "B_f": mk(COL_B, ALLF), "C_f": mk(COL_C, ALLF),
    "B_fa": mk(COL_B, ALLF, True), "C_fa": mk(COL_C, ALLF, True),
}
