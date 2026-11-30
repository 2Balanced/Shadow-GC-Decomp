"""Wave 44: InitTextCast, the textured branch's two quad addresses (retail r5 for the quad, r6 for
the width read-back) and the final loop's registers."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
QE = "            SVertexT *q = &v[nv];\n            SPattern *pat = &scene->m_patterns[pattern];\n"
TL = "            x += spacing + (v[n * 4 + 2].m_pos.m_x - v[n * 4].m_pos.m_x);\n"
TF = "            x += spacing + (first[2].m_pos.m_x - first[0].m_pos.m_x);\n"
VT = "            vt = &v[q * 4 + k];\n"
TR = "((SVertexT *)cast->m_transformed)[q * 4 + k]"
FL = "    for (s32 q = 0; q < n; q++) {\n        for (s32 k = 0; k < 4; k++) {\n"
REPL = {
    "base": [],
    "first_after_q": [(QE, "            SVertexT *q = &v[nv];\n            SVertexT *first = &v[n * 4];\n            SPattern *pat = &scene->m_patterns[pattern];\n"), (TL, TF)],
    "first_before_q": [(QE, "            SVertexT *first = &v[n * 4];\n            SVertexT *q = &v[nv];\n            SPattern *pat = &scene->m_patterns[pattern];\n"), (TL, TF)],
    "first_at_tail": [(TL, "            SVertexT *first = &v[n * 4];\n" + TF)],
    "q_after_pat": [(QE, "            SPattern *pat = &scene->m_patterns[pattern];\n            SVertexT *q = &v[nv];\n")],
    "b_index": [(VT, "            s32 index = q * 4 + k;\n            vt = &v[index];\n"), (TR, "((SVertexT *)cast->m_transformed)[index]")],
    "b_first": [(FL, "    s32 first = 0;\n    for (s32 q = 0; q < n; q++) {\n        for (s32 k = 0; k < 4; k++) {\n"), (VT, "            vt = &v[first + k];\n"), (TR, "((SVertexT *)cast->m_transformed)[first + k]"),
                ("        }\n    }\n    cast->field_0x6C = width;", "        }\n        first += 4;\n    }\n    cast->field_0x6C = width;")],
    "b_qk_top": [("    SVertexT *vt;\n", "    SVertexT *vt;\n    s32 q;\n    s32 k;\n"), (FL, "    for (q = 0; q < n; q++) {\n        for (k = 0; k < 4; k++) {\n")],
    "b_kq_top": [("    SVertexT *vt;\n", "    s32 k;\n    s32 q;\n    SVertexT *vt;\n"), (FL, "    for (q = 0; q < n; q++) {\n        for (k = 0; k < 4; k++) {\n")],
    "b_vt_local": [("    SVertexT *vt;\n", ""), (VT, "            SVertexT *vt = &v[q * 4 + k];\n")],
}
