"""Wave 51 (M7): InitTextCast final loop (alloctrace: vt node must number above the (q*4+k)*20 temporary)."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
TOPVT = ("    SVertexT *vt;\n    SFontList *fonts", "    SFontList *fonts")
VT = "            vt = &v[q * 4 + k];\n"
T = "((SVertexT *)cast->m_transformed)[q * 4 + k]"
FL = "    for (s32 q = 0; q < n; q++) {\n"
REPL = {
    "base": [],
    "off_var": [(VT, "            s32 o = q * 4 + k;\n            vt = &v[o];\n"), (T, "((SVertexT *)cast->m_transformed)[o]")],
    "off_var_top": [TOPVT, ("    float x = 0.0f;\n", "    float x = 0.0f;\n    SVertexT *vt;\n"), (VT, "            s32 o = q * 4 + k;\n            vt = &v[o];\n"), (T, "((SVertexT *)cast->m_transformed)[o]")],
    "dst": [(VT, VT + "            SVertexT *dst = &" + T + ";\n"), (T, "(*dst)")],
    "vt_before_loop": [TOPVT, (FL, "    SVertexT *vt;\n" + FL)],
    "vt_after_i": [TOPVT, ("    s32 i;\n", "    s32 i;\n    SVertexT *vt;\n")],
    "vt_after_n": [TOPVT, ("    s32 nv = 0;\n", "    s32 nv = 0;\n    SVertexT *vt;\n")],
    "vt_plus": [(VT, "            vt = v + q * 4 + k;\n")],
    "vt_kq": [(VT, "            vt = &v[k + q * 4];\n"), (T, "((SVertexT *)cast->m_transformed)[k + q * 4]")],
    "tptr": [(T, "((SVertexT *)cast->m_transformed + (q * 4 + k))[0]")],
    "vt_q4": [(VT, "            vt = &v[q * 4] + k;\n")],
}
