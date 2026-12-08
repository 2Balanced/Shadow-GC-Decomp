"""Wave 58 (agent G4): EffectShimmerRW3::vf_0x10 (Draw) on the W58G4h 'v1_px_a0' shape (vRange a
local, row/col/i/count/vertex/px shared by both cases, the quad loop as while; retail's @N count in
the parse and optimizer gaps, 187 rows): the floats declared C style at the top in several orders
(wave 57's ct1 order with uRange and vRange added). 'ct1_u_v' (170 rows) is applied: W58G4h-k
read Draw from the source as it was before (the RenderWare macros in, Draw as in wave 57)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
_h = {"__file__": os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W58G4h.py")}
exec(open(os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W58G4h.py")).read(), _h)
DRAW = _h["DRAW"]
SCORE = _h["SCORE"]
TOP = _h["TOP"]
BASE = _h["REPL"]["v1_px_a0"][0][1]


def ctop(order, d=BASE):
    c1 = d.index("    case 1: {")
    e = d.index("    fn_804951B8(")
    pre, mid, post = d[:c1], d[c1:e], d[e:]
    for n in order:
        if n in ("freq", "phase", "limit", "distance"):
            mid = mid.replace("float %s = " % n, "%s = " % n, 1)
        elif n in ("uEnd", "vEnd"):
            mid = mid.replace("float %s = " % n, "%s = " % n, 1)
        else:
            assert ("float %s = " % n) in pre, n
            pre = pre.replace("float %s = " % n, "%s = " % n, 1)
    d = pre + mid + post
    return d.replace(TOP, "".join("    float %s;\n" % n for n in order) + TOP, 1)


CT1 = ["screenWidth", "screenHeight", "nearZ", "scale", "z", "twoPi", "limit", "distance",
       "freq", "phase", "uEnd", "vEnd", "farPlane", "nearPlane"]
REPL = {"px": [(DRAW, BASE)]}
REPL["ct1"] = [(DRAW, ctop(CT1))]
REPL["ct1_uv"] = [(DRAW, ctop(["uRange", "vRange"] + CT1))]
REPL["ct1_u_v"] = [(DRAW, ctop(["uRange"] + CT1[:2] + ["vRange"] + CT1[2:]))]
REPL["ct1_uvlate"] = [(DRAW, ctop(CT1[:2] + ["uRange", "vRange"] + CT1[2:]))]
REPL["ct1_nf"] = [(DRAW, ctop(CT1[:-2] + ["nearPlane", "farPlane"]))]
REPL["ct1_uv_nf"] = [(DRAW, ctop(["uRange", "vRange"] + CT1[:-2] + ["nearPlane", "farPlane"]))]

CU = ["uRange"] + CT1[:2] + ["vRange"] + CT1[2:]
_cu = ctop(CU)
REPL["d_init0"] = [(DRAW, _cu.replace("    float distance;\n", "    float distance = 0.0f;\n"))]
REPL["d_c1init"] = [(DRAW, _cu.replace("    case 1: {\n", "    case 1: {\n        distance = 0.0f;\n"))]
REPL["d_loopinit"] = [(DRAW, _cu.replace("                    distance = fn_8000FEE4(",
                                         "                    distance = 0.0f;\n                    distance = fn_8000FEE4("))]
REPL["d_sq"] = [(DRAW, _cu.replace("distance = fn_8000FEE4(m_points[offset].x * m_points[offset].x +\n"
                                   "                                                 m_points[offset].y * m_points[offset].y);",
                                   "distance = m_points[offset].x * m_points[offset].x + m_points[offset].y * m_points[offset].y;\n"
                                   "                    distance = fn_8000FEE4(distance);"))]
