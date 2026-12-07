"""Wave 55 (agent G4): EffectShimmerRW3::Draw floats: retail colours uRange (f31) ahead of the
hoisted screen[1] (f30) and vRange (f29): the ranges as expressions the optimizer hoists."""
import os

SCORE = ["Draw__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::Draw() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]


def mk(u_inline, v_inline):
    d = DRAW
    if u_inline:
        d = d.replace("    float uRange = u[1] - u[0];\n", "").replace("uRange * ", "(u[1] - u[0]) * ")
    if v_inline:
        d = d.replace("    float vRange = v[1] - v[0];\n", "").replace("vRange * ", "(v[1] - v[0]) * ")
    return [(DRAW, d)]


REPL = {"base": [], "u": mk(1, 0), "v": mk(0, 1), "uv": mk(1, 1)}
