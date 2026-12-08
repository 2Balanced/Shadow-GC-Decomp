"""Wave 58 (agent G4): EffectShimmerRW3::vf_0x10 (Draw): the raster read without ManagerFields (a
reinterpret_cast of the manager, as a member read of EffectManagerRW3 would be: the inline's
expansion costs three optimizer names retail does not have) and the three names given back as
three more variables shared by both cases (declared once at the top: each case-1 web is a new
name), on the W58G4i 'ct1_u_v' shape (row/col/i/count/vertex/px shared, vRange a local, the quad
loop as while, the floats declared C style)."""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
_h = {"__file__": os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W58G4h.py")}
exec(open(os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W58G4h.py")).read(), _h)
_i = {"__file__": os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W58G4i.py")}
exec(open(os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W58G4i.py")).read(), _i)
DRAW = _h["DRAW"]
SCORE = _h["SCORE"]
RA, RAC = _h["RA"], _h["RAC"]
TOP5 = ("row", "col", "i", "count", "vertex")
CU = ["uRange", "screenWidth", "screenHeight", "vRange", "nearZ", "scale", "z", "twoPi", "limit",
      "distance", "freq", "phase", "uEnd", "vEnd", "farPlane", "nearPlane"]


def make(extra, mf=False):
    d = _h["shared"](_h["vr"](DRAW), TOP5 + ("px",) + tuple(extra))
    d = _h["quadw"](d)
    if not mf:
        assert RA in d
        d = d.replace(RA, RAC, 1)
    return _i["ctop"]([n for n in CU if n not in extra], d)


REPL = {"cu": [(DRAW, make((), mf=True))], "nomf": [(DRAW, make(()))]}
for ex in itertools.combinations(("column", "uEnd", "vEnd", "fx", "fy", "py", "falloff"), 3):
    REPL["m_" + "_".join(ex)] = [(DRAW, make(ex))]
