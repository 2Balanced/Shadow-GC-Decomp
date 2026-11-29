"""Wave 42, RenderWare/RpDMorphGeometry.c: fn_804430B0 (geometry stream read): the delta block's
size."""
SCORE = ["fn_804430B0"]
NL = chr(10)
B = ("            u32 bytes = R1DMorphStride(target->m_flags) * target->m_numPoints;" + NL + "            u8 *next;" + NL)
REPL = {
    "base": [],
    "swapmul": [(B, "            u32 bytes = target->m_numPoints * R1DMorphStride(target->m_flags);" + NL + "            u8 *next;" + NL)],
    "nextfirst": [(B, "            u8 *next;" + NL + "            u32 bytes = R1DMorphStride(target->m_flags) * target->m_numPoints;" + NL)],
    "nextfirst_swap": [(B, "            u8 *next;" + NL + "            u32 bytes = target->m_numPoints * R1DMorphStride(target->m_flags);" + NL)],
    "stride": [(B, "            u32 stride = R1DMorphStride(target->m_flags);" + NL + "            u32 bytes = stride * target->m_numPoints;" + NL + "            u8 *next;" + NL)],
    "nextfirst_stride": [(B, "            u8 *next;" + NL + "            u32 stride = R1DMorphStride(target->m_flags);" + NL + "            u32 bytes = stride * target->m_numPoints;" + NL)],
}
