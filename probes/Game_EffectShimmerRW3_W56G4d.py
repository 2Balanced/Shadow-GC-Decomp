"""Wave 56 (agent G4): EffectShimmerRW3::vf_0x10 (Draw) on the index-association source: the floats
declared C-style ahead of nearPlane (wave 55 G4h) with alpha as an int node, by saved registers."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
NEAR = "    float nearPlane = camera->nearPlane;\n"
AL = "    u8 alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"
DECL = {
    "screenWidth": "    float screenWidth = rect.w;", "screenHeight": "    float screenHeight = rect.h;",
    "scale": "    float scale = 1.0f / position.z;", "z": "    float z = farPlane",
    "twoPi": "    float twoPi = 2.0f", "freq": "        float freq = twoPi", "phase": "        float phase = twoPi",
    "limit": "        float limit = (s32)", "distance": "                    float distance = fn_8000FEE4",
    "uRange": "    float uRange = u[1]",
}


def mk(names, where=NEAR, alpha=False):
    d = DRAW
    for n in names:
        t = DECL[n]
        assert t in d, t
        d = d.replace(t, t.replace("float ", "", 1), 1)
    pre = "".join("    float %s;\n" % n for n in names)
    d = d.replace(where, pre + where, 1)
    if alpha:
        d = d.replace(AL, "    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n")
    return [(DRAW, d)]


ALLF = ["screenWidth", "screenHeight", "scale", "z", "twoPi", "limit", "distance", "freq", "phase"]
REPL = {
    "base": [],
    "all": mk(ALLF),
    "all_u": mk(["uRange"] + ALLF),
    "all_ul": mk(ALLF + ["uRange"]),
    "c1": mk(["limit", "distance", "freq", "phase"]),
    "all_a": mk(ALLF, alpha=True),
    "all_ul_a": mk(ALLF + ["uRange"], alpha=True),
}
