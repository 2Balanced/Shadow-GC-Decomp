"""Wave 42, RenderWare/RpDMorphGeometry.c: fn_804430B0 (geometry stream read): the point count."""
SCORE = ["fn_804430B0"]
NL = chr(10)
T = ("        if (target->m_numPoints == 0) {" + NL + "            target->m_deltas = NULL;" + NL + "        } else {" + NL +
     "            u32 bytes = R1DMorphStride(target->m_flags) * target->m_numPoints;" + NL)
REPL = {
    "base": [],
    "nz": [(T, "        if (target->m_numPoints != 0) {" + NL + "            u32 bytes = R1DMorphStride(target->m_flags) * target->m_numPoints;" + NL),
           ("                target->m_texCoords = (float *)next;" + NL + "            }" + NL + "        }" + NL,
            "                target->m_texCoords = (float *)next;" + NL + "            }" + NL + "        } else {" + NL + "            target->m_deltas = NULL;" + NL + "        }" + NL)],
    "flagsvar": [(T, "        if (target->m_numPoints == 0) {" + NL + "            target->m_deltas = NULL;" + NL + "        } else {" + NL +
                  "            u32 flags = target->m_flags;" + NL + "            u32 bytes = R1DMorphStride(flags) * target->m_numPoints;" + NL)],
    "tern": [(T, "        if (target->m_numPoints == 0) {" + NL + "            target->m_deltas = NULL;" + NL + "        } else {" + NL +
              "            u32 bytes = (((target->m_flags & 2) ? 12 : 0) + ((target->m_flags & 0x10) ? 12 : 0) + ((target->m_flags & 8) ? 4 : 0) + ((target->m_flags & 4) ? 8 : 0)) * target->m_numPoints;" + NL)],
}
