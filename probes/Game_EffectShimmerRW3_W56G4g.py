"""Wave 56 (agent G4): EffectShimmerRW3::vf_0x10 (Draw) floats on the shared-index source (W56G4f
's012'): uRange written in place (hoisted by the optimizer), distance kept, C-style floats."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "build", "pprobe", "s012", "EffectShimmerRW3.cpp")).read()
_o = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _o.index("void EffectShimmerRW3::vf_0x10() {")
_b = _o.index("\n}\n", _a) + 3
DRAW = _o[_a:_b]
_a2 = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b2 = _src.index("\n}\n", _a2) + 3
S012 = _src[_a2:_b2]


def mk(*reps, all_=()):
    d = S012
    for o, n in reps:
        assert o in d, o
        d = d.replace(o, n, 1)
    for o, n in all_:
        assert o in d, o
        d = d.replace(o, n)
    return [(DRAW, d)]


UIN = [("    float uRange = u[1] - u[0];\n", "")]
UALL = [("uRange * ", "(u[1] - u[0]) * ")]
REPL = {
    "s012": mk(),
    "u": mk(*UIN, all_=UALL),
    "u2": mk(*UIN, all_=[("uRange * ", "(-u[0] + u[1]) * ")]),
}
