"""Wave 55 (agent G4): EffectShimmerRW3::Draw floats, on the predeclared-floats source: colsim says
retail's saved floats come out with near/far numbered below uEnd/vEnd (declared after them) and
uRange above the hoisted loads (an expression the optimizer hoists)."""
import os

SCORE = ["Draw__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::Draw() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
NEAR = "    float nearPlane = camera->nearPlane;\n"


def mk(ends=False, uinl=False, ends_case1_only=False):
    d = DRAW
    if ends:
        d = d.replace("        float uEnd = u[0] + u[1];\n", "        uEnd = u[0] + u[1];\n")
        d = d.replace("        float vEnd = v[0] + v[1];\n", "        vEnd = v[0] + v[1];\n")
        d = d.replace(NEAR, "    float uEnd;\n    float vEnd;\n" + NEAR, 1)
    if uinl:
        d = d.replace("    float uRange = u[1] - u[0];\n", "").replace("uRange * ", "(u[1] - u[0]) * ")
    return [(DRAW, d)]


REPL = {"base": [], "ends": mk(1), "uinl": mk(0, 1), "ends_uinl": mk(1, 1)}
