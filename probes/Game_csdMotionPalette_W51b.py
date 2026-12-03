"""Wave 51 (M7): InitTextCast final loop: the (q*4+k)*20 offset as a declared local (colsim: v60 below vt)."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
VT = "            vt = &v[q * 4 + k];\n"
T = "((SVertexT *)cast->m_transformed)[q * 4 + k]"
TB = "((SVertexT *)((u8 *)cast->m_transformed + o))[0]"
REPL = {
    "base": [],
    "boff": [(VT, "            s32 o = (q * 4 + k) * sizeof(SVertexT);\n            vt = (SVertexT *)((u8 *)v + o);\n"), (T, TB)],
    "boff_u": [(VT, "            u32 o = (q * 4 + k) * sizeof(SVertexT);\n            vt = (SVertexT *)((u8 *)v + o);\n"), (T, TB)],
    "boff_tp": [(VT, "            s32 o = (q * 4 + k) * sizeof(SVertexT);\n            vt = (SVertexT *)((u8 *)v + o);\n            SVertexT *t = (SVertexT *)((u8 *)cast->m_transformed + o);\n"), (T, "t[0]")],
    "boff_top": [("    s32 i;\n", "    s32 i;\n    s32 o;\n"), (VT, "            o = (q * 4 + k) * sizeof(SVertexT);\n            vt = (SVertexT *)((u8 *)v + o);\n"), (T, TB)],
    "boff_c": [(VT, "            const s32 o = (q * 4 + k) * sizeof(SVertexT);\n            vt = (SVertexT *)((u8 *)v + o);\n"), (T, TB)],
}
