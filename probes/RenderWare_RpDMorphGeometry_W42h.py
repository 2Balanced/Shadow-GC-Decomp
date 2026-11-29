"""Wave 42, RenderWare/RpDMorphGeometry.c: fn_804430B0 (geometry stream read): the point count's
register (retail r11)."""
SCORE = ["fn_804430B0"]
NL = chr(10)
T = ("        if (target->m_numPoints == 0) {" + NL + "            target->m_deltas = NULL;" + NL + "        } else {" + NL +
     "            u8 *next;" + NL + "            bytes = R1DMorphStride(target->m_flags) * target->m_numPoints;" + NL)
D = "        u32 bytes;" + NL
REPL = {
    "base": [],
    "npvar": [(D, D + "        u32 numPoints;" + NL), (T, "        numPoints = target->m_numPoints;" + NL + "        if (numPoints == 0) {" + NL + "            target->m_deltas = NULL;" + NL + "        } else {" + NL +
              "            u8 *next;" + NL + "            bytes = R1DMorphStride(target->m_flags) * numPoints;" + NL)],
    "npvar2": [(D, D + "        u32 numPoints;" + NL), (T, "        numPoints = target->m_numPoints;" + NL + "        if (numPoints == 0) {" + NL + "            target->m_deltas = NULL;" + NL + "        } else {" + NL +
              "            u8 *next;" + NL + "            bytes = numPoints * R1DMorphStride(target->m_flags);" + NL)],
    "stride_then": [(T, "        if (target->m_numPoints == 0) {" + NL + "            target->m_deltas = NULL;" + NL + "        } else {" + NL +
              "            u8 *next;" + NL + "            bytes = R1DMorphStride(target->m_flags);" + NL + "            bytes *= target->m_numPoints;" + NL)],
    "stride_then2": [(T, "        if (target->m_numPoints == 0) {" + NL + "            target->m_deltas = NULL;" + NL + "        } else {" + NL +
              "            u8 *next;" + NL + "            bytes = R1DMorphStride(target->m_flags);" + NL + "            bytes = bytes * target->m_numPoints;" + NL)],
}
