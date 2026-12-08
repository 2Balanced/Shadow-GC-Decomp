"""Wave 58 (agent G4): EffectShimmerRW3::vf_0x10 (Draw) step 1, single spelling changes and where
each moves the unit's @N count (build/t/np.py)."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]


def R(d):
    return [(DRAW, d)]


def sub(d, pairs, case=None):
    """Apply (old, new) pairs to the whole function, or to one case (0 or 1) only."""
    if case is None:
        lo, hi = 0, len(d)
    else:
        c0 = d.index("    case 0: {")
        c1 = d.index("    case 1: {")
        e = d.index("    fn_804951B8(")
        lo, hi = (c0, c1) if case == 0 else (c1, e)
    part = d[lo:hi]
    for old, new in pairs:
        assert old in part, old
        part = part.replace(old, new)
    return d[:lo] + part + d[hi:]


COLIF = ("                int column;\n"
         "                if (row % 2 != 0) {\n"
         "                    column = m_counts[0] - col;\n"
         "                } else {\n"
         "                    column = col;\n"
         "                }\n")
COLCE = "                int column = row % 2 != 0 ? m_counts[0] - col : col;\n"

REPL = {
    "base": R(DRAW + " "),
    "col_ce0": R(sub(DRAW, [(COLIF, COLCE)], 0)),
    "col_ce1": R(sub(DRAW, [(COLIF, COLCE)], 1)),
    "col_ce01": R(sub(DRAW, [(COLIF, COLCE)])),
    # case 0's grid offset its own variable again (W56: same rows, two nodes)
    "idx_split": R(sub(DRAW, [("index = column + count", "int offset = column + count"),
                              ("m_points[index]", "m_points[offset]")], 0)),
    # the distance test as a conditional expression
    "dist_ce": R(sub(DRAW, [("                    if (distance > 0.0001f) {\n"
                             "                        amplitude /= distance;\n"
                             "                    } else {\n"
                             "                        amplitude = 0.0f;\n"
                             "                    }\n",
                             "                    amplitude = distance > 0.0001f ? amplitude / distance : 0.0f;\n")], 1)),
    # the quad clamps
    "quad_ce": R(sub(DRAW, [("        if (qx < 0.0f) {\n            qx = 0.0f;\n        }\n",
                             "        qx = qx < 0.0f ? 0.0f : qx;\n")])),
    # the continue test as an if around the body
    "ended_noret": R(sub(DRAW, [("        if (ended) {\n            m_flags &= ~1;\n            return;\n        }\n        break;\n",
                                 "        if (!ended) {\n            break;\n        }\n        m_flags &= ~1;\n        return;\n")])),
    "nocount0": R(sub(DRAW, [("                    int count = m_counts[0] + 1;\n", ""),
                             ("count * (row + i)", "(m_counts[0] + 1) * (row + i)"),
                             ("(count * 2)", "((m_counts[0] + 1) * 2)")], 0)),
    "pos_fields": R(sub(DRAW, [("    RwV3d position = {m_lastPosition.x, m_lastPosition.y, m_lastPosition.z};\n",
                                "    RwV3d position;\n    position.x = m_lastPosition.x;\n"
                                "    position.y = m_lastPosition.y;\n    position.z = m_lastPosition.z;\n")])),
    "twopi_c1": R(sub(DRAW, [("    float twoPi = 2.0f * lbl_805FAD38;\n", "")]).replace(
        "    case 1: {\n", "    case 1: {\n        float twoPi = 2.0f * lbl_805FAD38;\n")),
}

# case 1's amplitude if/else: the t chain as nested ifs with one store each
T_OLD = ("                        if (t > limit) {\n"
         "                            amplitude = 0.0f;\n"
         "                        } else if (t < 0.0f) {\n"
         "                            amplitude = 0.0f;\n"
         "                            ended = false;\n"
         "                        } else {\n"
         "                            amplitude = m_amplitude.x * std::sin(twoPi * t);\n"
         "                            ended = false;\n"
         "                        }\n")
