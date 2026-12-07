"""Wave 55 (agent G4): EffectShimmerRW3::Draw floats: retail colours near/far last and the case-1
floats in the order limit, distance, freq, phase: locals declared at the top of the function
(without initialisers) ahead of nearPlane/farPlane."""
import os

SCORE = ["Draw__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::Draw() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
NEAR = "    float nearPlane = camera->nearPlane;\n"
DECL = {
    "screenWidth": "    float screenWidth = rect.w;", "screenHeight": "    float screenHeight = rect.h;",
    "scale": "    float scale = 1.0f / position.z;", "z": "    float z = farPlane",
    "twoPi": "    float twoPi = 2.0f", "freq": "        float freq = twoPi", "phase": "        float phase = twoPi",
    "limit": "        float limit = (s32)", "distance": "                    float distance = fn_8000FEE4",
    "uRange": "    float uRange = u[1]",
}


def mk(names, where=NEAR):
    d = DRAW
    for n in names:
        t = DECL[n]
        assert t in d, t
        d = d.replace(t, t.replace("float ", "", 1), 1)
    pre = "".join("    float %s;\n" % n for n in names)
    d = d.replace(where, pre + where, 1)
    return [(DRAW, d)]


ALLF = ["screenWidth", "screenHeight", "scale", "z", "twoPi", "limit", "distance", "freq", "phase"]
REPL = {
    "base": [],
    "all": mk(ALLF),
    "all_u": mk(["uRange"] + ALLF),
    "all_ul": mk(ALLF + ["uRange"]),
    "c1": mk(["limit", "distance", "freq", "phase"]),
    "c1_tw": mk(["twoPi", "limit", "distance", "freq", "phase"]),
    "nodist": mk(["screenWidth", "screenHeight", "scale", "z", "twoPi", "limit", "freq", "phase"]),
}
